# Verify results and report statistical evidence

Read the **original sentence and unit** before opening the data. Identify the population, comparator, inclusions, direction of change, denominator and independent units. Recalculate what the available records permit. Name any missing records. Use [Study design](study.md) to assess the inference separately.

## Establish the evidence

1. Record provenance, access and permissions, input version, analysis code, environment, parameters and run logs. Use de-identified copies in an authorized location. Preserve mappings, filters, joins, unit conversions and counts before and after each exclusion. Join on stable keys. Check for unmatched, duplicated and one-to-many records.
2. Distinguish raw observations, summary rows, independent units and repeated measures. Look for overlapping groups, unknown denominators, missingness, censoring and changed weights. Resolve discrepancies against the plan and the final analysis records. Ask the author if necessary. Do not choose the calculation that happens to match the draft.
3. Transcribe expected values independently from the manuscript, tables, supplement and replies. Keep their locations. Never populate the expected values from the calculation under test. If two versions differ, identify the earliest step at which their results diverge.

## Reproduce an aggregate

Use the authors' analysis environment, an available spreadsheet, a calculator or another suitable local tool. For a small table, show the arithmetic directly. Take observations from the permitted records and expected values from the manuscript independently. Do not ask the author to reformat data you can read.

1. **Define a row.** Record the observation key, group, baseline, comparison and applicable denominator for each condition. Check whether both conditions concern the same units. Look for duplicate keys, unmatched rows, repeated group totals, overlapping populations, missing values, censored outcomes, zero or invalid denominators and conflicting units. Trace each discrepancy before calculating.
2. **Restore the scale.** Keep raw measurements in their units. Multiply a proportion by 100 once when expressing it as a percent. For event proportions with at most one event per observation, confirm integer counts between zero and the denominator. For events per unit of time, use exposure time. Never silently substitute one type of rate for another.
3. **Choose the estimator.** For a pooled proportion, divide the sum of counts by the sum of eligible denominators. For means of disjoint sets, weight each unrounded mean by its number of observations when the aim is an observation-level mean. For equal group weighting, first calculate each group's estimate, then average the group estimates. If the groups or weights differ between conditions, state what changed. A sample count can differ from the number of independent units.
4. **Define the change.** Compute comparison minus baseline, preserving its sign. State whether higher or lower is desirable. A difference of percentages is in percentage points. For a positive baseline on a ratio scale, relative change is 100 times the signed difference divided by the baseline. A zero baseline has no finite relative change. With a negative baseline or arbitrary zero, report an interpretable absolute-scale difference unless a defensible convention is specified.
5. **Preserve precision.** Recalculate from the unrounded inputs. Round once under the documented convention and compare at the precision printed in each document. Check column headings, decimal separators, percentages, signs and rounding ties. If only rounded values survive, derive the range allowed by rounding before diagnosing an error. Retain the original discrepancy and explain what resolves it.

### Worked check with invented values

| Group | Baseline events | Comparison events | Observations per condition |
|---|---:|---:|---:|
| A | 1 | 2 | 2 |
| B | 2 | 2 | 8 |

Pooling yields 3/10 and 4/10, or 30% and 40%. That is 10 percentage points and about 33.3% relative to baseline. Equal weighting of A and B gives (50% + 25%)/2 and (100% + 25%)/2, or 37.5% and 62.5%. That change is 25 percentage points. Both calculations can be correct. A sentence that gives the first denominator and the second change without naming the weighting misleads the reader. Neither comparison establishes significance.

## Audit and write statistical reporting

Choose the checks appropriate to the actual design. For a manuscript-only task, describe what the reader can verify and identify the record needed to confirm the analysis. Preserve the difference between missing reporting and a method known to be wrong.

| Question | Evidence to recover | Consequence for writing |
|---|---|---|
| What is independent? | Assignment and sampling units, subjects or clusters, repeated readings, technical replicates, batches and independent runs | State the number per condition at the correct level. Describe aggregation and dependence. Pairing requires matched unit identifiers. |
| Who was included? | Eligible, excluded, randomized, lost and analyzed counts, missing outcomes, planned exclusions and deviations | Reconcile sample flow, analysis populations and denominators. Report randomization, blinding and sample-size rationale as documented. Ask when the records are silent. |
| What comparison was tested? | Primary estimand, outcome scale, design, contrast, model, assumptions, reference categories, adjustment and planned subgroup tests | Name the test or model and why it fits. Check distribution, residuals, dependence and assumptions with the actual records. Distinguish a direct interaction test from two separate subgroup tests. |
| How precise is the estimate? | Effect size, interval type and level, variance estimate, degrees of freedom, resampling unit and repetitions where applicable | Identify what each interval or error bar describes. A distribution across model runs and sampling uncertainty answer different questions. Do not turn non-significance into equivalence. |
| What choices could affect inference? | Analysis plan, stopping, repeated looks, number and family of comparisons, selection of thresholds and exploratory analyses | Distinguish planned from exploratory comparisons and adjusted from unadjusted results. Name the applicable procedure. Do not retrofit a correction, direction or hypothesis. |

For paired data, reconstruct the within-unit difference before estimating uncertainty. For clustered observations, preserve the design and pairing in resampling or model the dependence. For time-to-event analyses check the time origin, risk set, censoring and interpretation of the reported effect. For prediction, check the unit of splitting, selection history, discrimination, calibration and uncertainty where relevant. For Bayesian work, recover the model, priors, checks, interval meaning and sensitivity. Use only the branches the study requires.

**Methods.** Explain which observations contributed to each analysis, the estimator or test, handling of dependence and missingness, uncertainty method, sidedness and multiplicity where relevant, software actually used and consequential settings. Keep unsupported details in an author query outside the paper.

**Results.** Start with the comparison, estimate, unit and uncertainty. Supply the statistic, degrees of freedom and exact or bounded p-value where applicable and available. Preserve inequalities and thresholds. A display rounded to zero does not establish a zero probability. Explain the practical size of the effect separately from the statistical decision.

**Figure and table notes.** Define one dot, line, box or band, the number of independent units, center, spread or interval, and the specific groups compared by each marker. If stars are present, map each to its threshold, test, comparison and adjustment. Check each actual panel against the source data. Report differences in sample size by panel.

### Check selection across repeated analyses

Reconcile the planned conditions with the runs actually attempted, completed, excluded and summarized. Inspect selection criteria, stopping points and failure reasons before comparing the reported estimate with its alternatives. Separate an average over all eligible runs from the result of one chosen run. Check whether the headline, error bars and paired comparisons use the same set. Retain the distinction between variation across runs and uncertainty over independent observations.

For a component comparison, verify the matched conditions, inputs, tuning budget and actual change. Compare like units using the same metric and direction. If two components changed at once, report the joint difference. A switch applied to a fitted model measures its behavior under that intervention. A claim about learning without the component requires evidence from the corresponding training comparison.

## Reconcile repeated values

Use a table with one row per *occurrence*. Record the claim ID, file version, exact location, reported value, unit, denominator, comparator, aggregation, precision, independently obtained value and disposition. Separate matched entries, explainable presentation differences, real conflicts and unverifiable entries. Count each group and reconcile with the expected number of occurrences. A value near the right number can still refer to the wrong outcome.

When a value changes, inspect all occurrences including the abstract, highlights, translations, figures, supplements, replies and upload fields. Recheck the [interpretation](integrity.md#follow-a-claim-across-files) even if the rounded value stays the same. Leave inaccessible data explicitly unverified.

## When to revisit the original analysis

- Different denominators, survey weights, repeated measures, nesting, matching and censoring require the appropriate design. Return to the original observations and estimator for quantiles, nonlinear metrics, adjusted estimates and time-varying risks. Averaging subgroup statistics can change the estimand.
- Check the estimand, effective independent units, standard deviation or error, interval method and confidence level. Preserve pairing for differences. Resample truly independent clusters when appropriate. Two marginal means cannot establish a paired uncertainty estimate or significance. Check repetitions, randomness, assumptions, multiple comparisons and sensitivity analyses.
- Say whether you verified file identity, denominators, arithmetic, a rerun or replication under new conditions. Agreement alone cannot establish data authenticity or scientific validity. For disagreements, retain both sources, calculation, scope and affected locations. Trace the first divergence before applying [integrity checks](integrity.md) to the text, figures and response.
