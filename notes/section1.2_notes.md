## Activity 1
AlphaFold produces a per-residue estimate of its confidence on a scale from 0 - 100 called pLDDT. pLDDT reflects the local accuracy, not if separate chains are placed correctly relative to each other.
- A residue is one amino acid inside a protein chain. HBB has 147 residues.
It is called a “residue” because when amino acids link together, each one loses a small piece (a water molecule). What is left of each one in the chain is the “residue.”
Very confident prediction on the structure; almost all components dark blue = very high confidence. Only the ends of the chain are progressively less confident.
AlphaFold and ESMFold predict one chain alone, so they may miss harm that comes from molecules sticking together, like sickle cell.

## Activity 2
Comparing structures from RCSB and AlphaFold:
RMSD: 0.49 Å 
- extremely close, less than the width of one atom on average.
Aligned Residues: 146 
- every residue in the real chain was matched. AlphaFold’s model has 147 because it includes the starting M, which the real protein does not have

    Step 1: every protein starts with M

    When a cell builds a protein, it reads the gene, and the “start” signal always codes for M. So every protein is first built with M at the front.

    Step 2: many proteins then have the M cut off

    Right after the protein is built, an enzyme (a protein that does a specific job) often removes that first M.
    Whether it gets removed mostly depends on the amino acid right after M:
    If the second amino acid is small, the enzyme can reach in and cut M off.
    If it is large, M usually stays.
    In HBB, the second amino acid is V (valine), which is small. So M gets removed, and the finished hemoglobin starts with V.

The two shapes just differ a bit at one end of the structure.

## Activity 3
Found a sickle cell mutated version of the B chain on AlphaFold. Verified by looking at the amino acid sequence and saw the mutation. (E -> V at position 6)
https://alphafold.ebi.ac.uk/entry/AF-Q6V0K9-F1
Differences between AlphaFold and ESMFold: AlphaFold takes the sequence, looks at evolutionarily related sequences and structures, and uses those relationships to predict the structure of the sequence. ESMFold is more like an LLM, where it has been trained on many sequences (its structure part was trained on known structures while its language model part was trained on sequences only), and uses the patterns it learned from that to predict structure. AlphaFold is generally more accurate, while ESMFold is faster. 
I predict that the RMSD between normal and sickle cell HBB will still be kinda small (~1 Å?), because the mutation is on the outside of the protein and doesn't change much of the structure. And similarly I think pLDDT will be high too since it should be a prediction similar to the original structure. Since it only measures how confident the tool is about the shape, it may stay high even for a harmful mutation.