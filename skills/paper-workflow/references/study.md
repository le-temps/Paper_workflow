# Study design, follow-up analyses and replication

## Identify what the added evidence could distinguish

Start with the author's or reviewer's exact question. State the claim, current support, strongest viable alternative, smallest analysis that distinguishes the two and the limits on the inference. Check for an existing result first. A measurement clarification or narrower conclusion may suffice. If the reviewer requests both an analysis and a limitation, address each separately.

| Concern | Informative check | Remaining limit |
|---|---|---|
| Sample selection | Reconstruct eligibility and the distribution of independent units. Vary sample size, composition, period or source while holding other conditions constant. Separate size from composition where possible. | Resampling the original data tests internal stability. Coverage of new conditions requires observations of those conditions. |
| Fair comparison | Align information available at the time, baseline implementations, processing, resources and tuning opportunities. Check preparation records. | Simultaneous changes make attribution to one component difficult. |
| Mechanism | Look for direct measurements, negative controls, counterexamples or competing predictions. Distinguish changes during training from substitutions at inference. | Correlation, a conceptual diagram and a runtime perturbation support different inferences. |
| Transfer | Track which participants, data and conditions informed development, selection and evaluation. Report relevant subgroups and external settings. | Evaluation data can influence model choice even if they were never used to fit parameters. |
| Robustness | Recalculate key results. Examine missing values, outliers, thresholds, model assumptions, clustering and alternative analyses. | Stability under one choice does not establish robustness in untested conditions. |

## Specify a plan that can be checked

1. Identify the study population, question, comparator, outcomes, independent unit, sampling and exclusion rules, primary and secondary endpoints, and required precision or effect size. For sample size calculations, report sources, assumptions, repeated measures, cluster variation and feasibility. For fixed data, describe attainable precision. Never invent a prior power calculation.
2. Before data collection or analysis, specify allocation, controls, stopping rules, missing data handling and multiple comparisons. Separate planned and exploratory analyses. Retain dated registrations and protocols and account for deviations. Stay within the scope the author authorized. Ask about substantive changes to the question, costs, resources or acquisition of new data.
3. When working with human participants or restricted material, use the minimum de-identified information needed. Verify the institution, applicable policy, approval scope, consent, retention and sharing conditions. Base approvals, exemptions and amendments on real documentation. Distinguish approved work from proposed changes in protocols, data dictionaries, document inventories, timelines and committee replies. Do not proceed with restricted work without authorization.
4. For qualitative studies, cover sampling, interviews or texts, analytic framework, coding disagreements, counterexamples, researcher positionality and anonymity. For mixed methods, identify where the two evidence streams inform each other. For theory, check assumptions, derivations, counterexamples and necessary conditions.

## Execute and reproduce

- Establish whether the request is for a plan, a run, a summary of existing logs or an independent recalculation. Before execution, inspect the actual scripts, parameters, input paths, dependencies, compute requirements and risk of overwriting files. Use the existing environment and a recoverable output location. Keep prior results. Run only authorized, inspected steps.
- Record run ID, date, inputs and splits, code and environment versions, material parameters, randomization, comparison conditions, outputs and deviations. When appropriate, try a small run to check readability, record counts and units. For the full run, verify exit status, valid counts, missing or duplicate records and completion indicators. A launch message, prior output or partial run cannot substantiate a new result.
- Diagnose failures and correct recoverable environment issues without changing scientific conditions. Document any change to samples, models or parameters and assess its impact on comparability. Keep unsuccessful combinations. During long runs, distinguish completed and outstanding work.
- For independent checks, start at the earliest authorized input. Compare intermediate quantities, key statistics and final outputs on fixed inputs. Set tolerances and repetitions for stochastic results in advance. Identify the first divergence. Summary tables allow an arithmetic check only.
- Report completed conditions, independent units, effect sizes, uncertainty and exceptions. If a result contradicts the proposed claim, explain the implications. Keep the [manuscript](write.md), [reply](respond.md) and [attachments](deliver.md) consistent.

## Interpret the evidence

| Check | Error to catch |
|---|---|
| Unit of analysis | Counting repeated observations or technical replicates as independent samples |
| Eligibility and missingness | Changing the denominator through exclusions, attrition or unfinished runs without disclosure |
| Change | Mixing absolute and relative differences, ratios, percentages and percentage points |
| Aggregation | Switching between a pooled estimate and a mean of groups, possibly concealing a reversal |
| Error bars | Substituting SD, SE, confidence intervals, prediction intervals or run-to-run variation for one another |
| Practical relevance | Treating significance as a large effect or a p-value as the probability a hypothesis is true |
| Equivalence | Claiming equality after a null test without examining precision and prespecified equivalence margins |
| Selection | Reporting only the best endpoint, model, subgroup or stopping time |
| Subgroups | Inferring a difference from one significant result and one nonsignificant result without a direct comparison or interaction test |
| Attribution | Converting associations, proxies or retrospective explanations into causes, mechanisms or demonstrated utility |
| Extrapolation | Extending stability in observed conditions to new populations, times or settings without evidence |

Apply the checks relevant to the study. Explain whether a problem changes the sign, magnitude or scope of a conclusion. Use [Results](results.md) for calculations and [Research integrity](integrity.md) for provenance. If evidence is missing, ask for the specific record and state which judgment depends on it.
