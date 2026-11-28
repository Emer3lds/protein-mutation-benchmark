# Week 1, Task 3: Pick the protein

## Decision
- Project protein: HBB (hemoglobin beta), UniProt P68871.
- Role in the v2 plan: the case study. The main result comes from
  several held-out proteins.

## Candidates considered
| Protein | Diseases | Size | Notes |
| --- | --- | --- | --- |
| HBB | Sickle cell disease, thalassemia | 147 amino acids | Chosen. Small, famous, easy to run on free Colab |
| TP53 (core region) | Many cancers | about 200 amino acids | Not chosen |
| PTEN | Cancers, some developmental disorders | about 400 amino acids | Not chosen; slower to run |

## Why HBB
- Well studied, so results can be checked against known answers.
  If something looks strange, I can tell whether it is a real
  finding or a bug in my code.
- Small, so structure predictions are fast on free Colab.
- Has a famous disease mutation (sickle cell), which is useful for
  testing whether LLMs memorized well-known cases.

## Concerns
- HBB likely has few labeled harmless mutations, so its scores will
  be noisy. Check the counts in task 5.
- It is not novel. A less-studied protein would be more original,
  but harder to check, and may have too few labeled mutations.

## Plan for later
- After finishing the pipeline on HBB, run it on less-studied
  proteins as a follow-up project.