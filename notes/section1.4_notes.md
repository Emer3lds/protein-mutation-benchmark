## Activity 1
!nvidia-smi

Sat Nov 14 06:36:50 2026       
+-----------------------------------------------------------------------------------------+
| NVIDIA-SMI 580.82.07              Driver Version: 580.82.07      CUDA Version: 13.0     |
+-----------------------------------------+------------------------+----------------------+
| GPU  Name                 Persistence-M | Bus-Id          Disp.A | Volatile Uncorr. ECC |
| Fan  Temp   Perf          Pwr:Usage/Cap |           Memory-Usage | GPU-Util  Compute M. |
|                                         |                        |               MIG M. |
|=========================================+========================+======================|
|   0  Tesla T4                       Off |   00000000:00:04.0 Off |                    0 |
| N/A   46C    P8             10W /   70W |       0MiB /  15360MiB |      0%      Default |
|                                         |                        |                  N/A |
+-----------------------------------------+------------------------+----------------------+

+-----------------------------------------------------------------------------------------+
| Processes:                                                                              |
|  GPU   GI   CI              PID   Type   Process name                        GPU Memory |
|        ID   ID                                                               Usage      |
|=========================================================================================|
|  No running processes found                                                             |
+-----------------------------------------------------------------------------------------+

- Got a Tesla T4 GPU with about 15 GB of memory.

## Activity 2

Run ESMFold on normal HBB. 
1. load ESMFold through Hugging Face
2. give it HBB sequence

section1.4_esmfold.ipynb

!pip install -q transformers accelerate
    - transformers is Hugging Face's library for AI models. (-q just hides most of the install messages)

import torch
from transformers import AutoTokenizer, EsmForProteinFolding

tokenizer = AutoTokenizer.from_pretrained("facebook/esmfold_v1")
model = EsmForProteinFolding.from_pretrained("facebook/esmfold_v1", low_cpu_mem_usage=True)

model = model.cuda()            # move the model onto the GPU
model.esm = model.esm.half()    # store the language model part with less precision, to save memory
model.eval()                    # tell the model we are predicting, not training

    - load ESMFold. HOWEVER this version of the code crashed since it used up too much RAM and caused Colab to restart the notebook. Loading ESMFold normally first puts the whole model into RAM (~14 GB) but free Colab only gives about 12 GB. 

Fix: load model straight onto the GPU at half size
import torch
from transformers import AutoTokenizer, EsmForProteinFolding

tokenizer = AutoTokenizer.from_pretrained("facebook/esmfold_v1")

# Load every weight at half precision directly onto the GPU, skipping RAM.
model = EsmForProteinFolding.from_pretrained(
    "facebook/esmfold_v1",
    torch_dtype=torch.float16,
    device_map="cuda",
)

# The folding parts work best at full precision; only the big language model stays at half.
for name, part in model.named_children():
    if name != "esm":
        part.float()

model.eval()

    - now it goes straight to the GPU at half size (about 7 GB) and only the smaller folding parts are switched back to full precision.

# Switch every number outside the language model ("esm") to full precision,
# including loose numbers attached directly to the model.
for name, param in model.named_parameters():
    if not name.startswith("esm."):
        param.data = param.data.float()

# Buffers are stored numbers that are not trained. Only switch the decimal ones;
# some are whole numbers (like position labels) and must stay as they are.
for name, buf in model.named_buffers():
    if not name.startswith("esm.") and buf.dtype == torch.float16:
        buf.data = buf.data.float()

# Check: count the numbers at each precision, outside the language model.
from collections import Counter
print(Counter(str(p.dtype) for n, p in model.named_parameters() if not n.startswith("esm.")))

    - some stray numbers not inside any part weren't switched back to full precision when the next code was expecting that. so this code fixes that

%%time
hbb_seq = "MVHLTPEEKSAVTALWGKVNVDEVGGEALGRLLVVYPWTQRFFESFGDLSTPDAVMGNPKVKAHGKKVLGAFSDGLAHLDNLKGTFATLSELHCDKLHVDPENFRLLGNVLVCVLAHHFGKEFTPPVQAAYQKVVAGVANALAHKYH"
assert len(hbb_seq) == 147

with torch.no_grad():           # no training, so skip the extra memory training needs
    pdb_text = model.infer_pdb(hbb_seq)

with open("hbb_esmfold.pdb", "w") as f:
    f.write(pdb_text)

print(pdb_text[:800])

    - %%time reports how long the cell took to run. will be useful later for speed comparison

Output:
PARENT N/A
ATOM      1  N   MET A   1       7.226   7.700 -13.698  1.00  0.70           N  
ATOM      2  CA  MET A   1       6.019   7.136 -14.295  1.00  0.72           C  
ATOM      3  C   MET A   1       6.064   5.612 -14.276  1.00  0.75           C  
ATOM      4  CB  MET A   1       5.844   7.636 -15.730  1.00  0.64           C  
ATOM      5  O   MET A   1       7.137   5.016 -14.394  1.00  0.71           O  
ATOM      6  CG  MET A   1       4.421   7.519 -16.250  1.00  0.58           C  
ATOM      7  SD  MET A   1       4.254   8.110 -17.980  1.00  0.60           S  
ATOM      8  CE  MET A   1       3.998   9.883 -17.688  1.00  0.48           C  
ATOM      9  N   VAL A   2       4.934   5.047 -13.960  1.00  0.84           N  
ATOM     10  CA  VAL A   2       4.845   3.591 -13.966  1.00
CPU times: user 3.66 s, sys: 1.81 s, total: 5.47 s
Wall time: 5.67 s
    - goes atom by atom: number of atom in file, which atom in the amino acid (CA = central carbon, O = oxygen, etc.), the amino acid its part of, the chain its part of, the number of the amino acid in the sequence, then the X Y Z coordinates in angstroms, then the occupancy (always 1.00 in predictions), then pLDDT score (confidence for this atom, 0 to 1 scale, 0.7 = 70/100), lastly chemical element
    - one thing to notice: the first amino acid (M) has pLDDT around 0.6 to 0.7, which is lower than most of what we saw for AlphaFold's model. This makes sense because the ends of chains are less predictable so tools are less confident there
    - Watch out later: AlphaFold files store pLDDT on a 0 to 100 scale, but this file uses 0 to 1. make sure to have consistent scale later when we compare or plot pLDDT


## Activity 3

Method 1: ESMFold shape change -> RMSD + change in pLDDT near each mutation
Learning to view the shape and pull pLDDT out of the file with our own code. This code will be reused in the future for every mutation.

Average pLDDT 94.2; position 7 pLDDT 94.0.
pLDDT is lowest at the ends, which makes sense bc the ends have less holding them in place and have variable positionings in real life.
I think the pLDDT will be significantly lower than its neighbors at position 7 for the mutated hemoglobin. 
    - Claude: pLDDT will stay high since its only one AA change. pLDDT answers the question "How sure am I about where these atoms sit" not whether a mutation is normal or harmful.
plt.plot(x, y) makes the graph, x and y have to be same length lists
plt.xlabel, plt.ylabel labels the axes
plt.title makes title
plt.savefig saves the graph as png
plt.show shows graph

## Activity 4
Part A: compare ESMFold's predicted structure to the one from the PDB using rcsb.org
Part B: write our own code to compare two structures using Biopython. We will use this later to compare ESMFold's predicted normal structures to ESMFold's predicted mutated structures

Using Bio.PDB in Biopython
- Bio.PDB is one of the modules in Biopython, used to work with 3D protein structures
- When you download a protein structure, you might get a .pdb or .cif file. These files contain information about the protein's 3D coordinates: where its atoms are located in three-dimensional space. Biopython organizes this information into a hierarchy of Python objects:

    Structure -> Model -> Chain -> Residue -> Atom

section1.4_rmsd.ipynb

Part A: compared 2HHB from the PDB with the ESMFold predicted structure. got RMSD of 0.62

Part B: wrote code using Biopython to compare the same two structures. need this code so that later we can use it to run many different comparisions of ESMFold's predictions of the regular structure vs the mutated structure. Got the same RMSD of 0.62.

