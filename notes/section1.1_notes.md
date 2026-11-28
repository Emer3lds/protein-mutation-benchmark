## Activity 1
HBB Human: P68871

Involved in oxygen transport from the lung to the various peripheral tissues.
Length: 147 amino acids
Disease and Variants: 
- Sickle cell disease (SKCA): position 7 changes E -> V. Abnormally shaped, stiff red blood cells do not flow as easily as regular round and flexible cells, and can lead to microvasular occlusion thus cutting off the blood supply to nearby tissues. Results in chronic anemia and periodic episodes of pain, serious infectoons, and damage to vital organs.

## Activity 2

- Code: code/week1_sequence.py, function sequence_info(filename, position, mutation)
- Reads a FASTA file, skips the ">" line, joins the rest into one string
  (used .strip() to remove line breaks).
- Results for HBB: length 147. Position 7 (UniProt numbering) is E.
- Built the sickle cell sequence (E7V) and checked it:
  1 position differs, both lengths are 147.
- Bugs I hit:
  - Line breaks were included in the sequence (fixed with .strip()).
  - sequence[position:-1] dropped the last letter (fixed with sequence[position:]).
  - count = 0 was inside the loop, so it reset every time.
- Python counts from 0, UniProt counts from 1, so position 7 = index 6.

## Activity 3

- Entries: 2HHB (normal hemoglobin), 2HBS (sickle cell hemoglobin). Beta chain = chain B.
- Position 6: E (glutamate) in 2HHB, V (valine) in 2HBS.
- In normal hemoglobin, position 6 is on the outside surface.
- In sickle cell hemoglobin, V at position 6 tucks into a pocket on a
  neighboring hemoglobin, so the molecules stick together into long fibers.
- Numbering: UniProt says position 7, the structure says position 6.
  - UniProt shows the gene's sequence, which starts with M (methionine).
  - The body cuts off that first M, so the real protein (in the
    structure) starts with V and every position shifts down by 1.
- Lesson for the project: ClinVar uses gene numbering (with M); Protein
  Data Bank structures often don't. Always check numbering when
  combining sources.

  ## Activity 4

- E (glutamate): polar, negatively charged -> attracted to water.
- V (valine): nonpolar (hydrophobic) -> avoids water.
- Sickle cell mutation = polar to nonpolar swap on the protein's surface.
- Why it sticks: normal E is happy facing water, so hemoglobin stays
  dissolved. V avoids water, so it tucks into a water-avoiding pocket on a
  neighboring hemoglobin.
- Result: hemoglobin forms long stiff fibers, which bend the red blood
  cell into a sickle shape and make it rigid. Sickle cells also lose
  water, which makes the sticking worse.
- Red blood cell = membrane bag full of dissolved hemoglobin, no nucleus.
- Guess for the project: swaps between different groups are usually more
  harmful than swaps within a group. But location also matters: a small
  swap in a critical spot can still be harmful, and a big swap in a
  floppy spot can be harmless.