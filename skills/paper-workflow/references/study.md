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

## Recover a study from notes and files

Separate the original account from your interpretation. For handwritten notes, screenshots, recordings or a partly completed spreadsheet, retain the source, page or timestamp. Check ambiguous labels, decimal points, minus signs and units against another record before entering them. Ask about an ambiguity only when it affects the analysis. Mark an undocumented condition as unknown. Do not reconstruct a selection rule solely from the observed sample.

| Record | What to preserve |
|---|---|
| Study and run | Existing identifiers, date and time zone, purpose, protocol version, operator if relevant, planned comparison and status |
| Samples and measurements | Parent sample, batch, independent unit, repeat, instrument or source, calibration, settings, units, exclusions and counts |
| Computation | Input versions, analysis population, code version, environment, parameters, randomization, data splits, selection criteria and resource limits |
| Outcome | Actual outputs and their locations, deviations, failed attempts, quality checks, observations and unresolved discrepancies |

Preserve the project's naming scheme. Link a repeat to its parent and distinguish a repeat measurement from a new independent sample. Keep proposed runs separate from completed ones. If an experiment log is requested, provide a readable chronology and an inventory of inputs and outputs. Store it in the user's existing format and location when authorized. Keep names and restricted identifiers out of public materials.

## Execute and reproduce

1. Establish whether the user wants a plan, an authorized run, a log summary or an independent recalculation. Inspect the procedure, dependencies, input paths, costs and possible overwrites. Use the existing environment and a recoverable output location. For a large run, first confirm that a small representative input yields the expected shape, counts, units and output format.
2. Keep a comparison table of intended conditions, actual inputs, settings held fixed, run status and output. Separate training, tuning, configuration selection and final evaluation. Compare each baseline under comparable access to information and resources. For a component test state whether it involved retraining, removing a component at inference or changing multiple settings together.
3. For a long run, monitor real milestones, log timestamps, output growth and process state. A quiet interval alone cannot establish a stall. Check the expected duration and evidence of active work. On interruption, inspect completed units, the latest valid checkpoint and partial outputs. Resume only when the input, configuration and recovery procedure are compatible. Avoid duplicate runs, silent condition changes and automatic retries of actions with side effects.
4. Verify completion from the actual outputs, expected conditions, valid counts, completion indicators and error records. Keep incomplete and failed conditions visible. Diagnose the first difference between expected and observed counts before treating a new result as final.
5. Reproduce from the earliest authorized input. Fix tolerances and repetition criteria before comparing stochastic outputs. Check input selection, preprocessing, intermediate values and aggregation in order. Distinguish a calculation from summary values, a rerun using the original pipeline, an independent implementation and new observations.
6. Report completed conditions, independent units, estimates, uncertainty and exceptions following the [statistical checks](results.md). If the result weakens the proposed explanation, identify exactly what remains supported. Update the [manuscript](write.md), [reply](respond.md) and [attachments](deliver.md) only within scope.

### Trace information through the study

For a prediction or validation claim, reconstruct when each input became available and what each dataset influenced. Follow one representative unit and one borderline case from collection to the reported score.

- Link repeats, windows, duplicate records and derived samples to the parent unit. Check whether the split protects the independence required by the claim. Test temporal order and overlapping outcome windows when predicting forward in time.
- Trace imputation, feature selection, normalization, augmentation, calibration and threshold choice. Identify the records used to fit each step within each fold. Distinguish fixed transformations from quantities estimated using evaluation data.
- Check which results were seen before choosing the model, checkpoint, run or reporting subset. Separate parameter fitting, development decisions and the final assessment. Identify any outcome or future information unavailable at the intended time of use.
- Describe the affected comparison, the plausible influence and what remains testable. Distinguish demonstrated overlap, selection informed by evaluation and a missing record. If an independent assessment is needed, specify what to freeze and which genuinely unused units could answer it. Never recast the existing split as independent by changing its name.

### Separate sample size, composition and chance

When a reviewer challenges representativeness, first reconstruct all candidate units, eligibility, exclusions, selection dates and partitioning. Report condition coverage by independent units as well as records. A large number of related observations can coexist with a narrow range of conditions.

Match the analysis to the concern. Vary sample size while balancing composition where feasible. Vary composition at a fixed size to examine selection. Use repeat runs at fixed inputs for algorithmic variability. Evaluate on new eligible observations when the question requires additional coverage. Keep the evaluation set and method comparable or state what changed. If size and composition change together, report the joint comparison. Variation among training runs and uncertainty over evaluation units answer separate questions.

Describe how each dataset influenced decisions. Data used to choose a configuration contribute to selection even without parameter fitting. State which results are descriptive of those settings and what independent test would be needed for a broader inference. A sensitivity analysis can assess stability under the tested choices without proving adequate coverage of every population.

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
