Main Question: Can certain metrics from protein AI models (ESMFold's predicted shape and ESM language model's scores) be used as predictors to tell whether mutations will result in harmful diseases or not?

Harmful vs Harmless: certain mutations can change the behavior of the protein, leading to some type of disorder in the body = harmful. However some mutations can be relatively harmless and not affect the behavior much = harmless. The labels come from ClinVar, a public database where doctors and researchers have labeled mutations harmful (pathogenic) or harmless (benign), based on patients and lab studies.

Method 1: shape change
metric measuring how much the shape changes due to the mutation. 
Metric = RMSD
- reasoning: if a mutation changes the protein's shape a lot, the protein's behavior may be affected so that it does not work as a normal protein does. So, the larger the difference in structure between the normal and the mutated protein is (larger RMSD), the more harmful it is. However this doesn't account for harmful mutations that don't change the structure significantly.

Method 2: language model surprise
metric measuring how unlikely the model finds the mutated amino acid compared to the original
Number: Log-likelihood ratio = log(prob of new amino acid/prob of original one). basically compares the probability of the new amino acid with the probability of the original one.
    Very negative means very surprising, so more likely harmful.
    Near zero means the model sees the swap as normal.
- reasoning: evolution should have weeded out harmful mutations. So, when looking at how likely the mutation is compared to evolutionary history, very unlikely mutations probably are harmful. 

I expect the second one to catch sickle cell, since the first is won't be as good at catching mutations that don't change the shape much, like sickle cell. 
It's known that the surprise scores work decently well as a harm signal. I will definitely state that. My purpose is to test the known idea on HBB and dig into where and why each method fails. Less-studied proteins and other tools are a follow-up.
We will do HBB first since it's well studied, so we know that any results or ideas we take away from the work will be a real finding rather than a bug. We plan to apply this to less-studied proteins later to see how the predictiveness compares.
Two habits to keep:
    Reusable code: write functions that take the protein’s ID and mutation list as inputs, so the same code runs on any protein.
    Check labels first: before picking a follow-up protein, confirm it has enough labeled mutations, about 20 or more in each group.