# Recalculate a reported value

Read the **original sentence and unit** before opening the data. Identify the population, comparator, inclusions, direction of change, denominator and independent units. Recalculate what the available records permit. Name any missing records. Use [Study design](study.md) to assess the inference separately.

## Establish the evidence

1. Record provenance, access and permissions, input version, analysis code, environment, parameters and run logs. Use de-identified copies in an authorized location. Preserve mappings, filters, joins, unit conversions and counts before and after each exclusion. Join on stable keys. Check for unmatched, duplicated and one-to-many records.
2. Distinguish raw observations, summary rows, independent units and repeated measures. Look for overlapping groups, unknown denominators, missingness, censoring and changed weights. Resolve discrepancies against the plan and the final analysis records. Ask the author if necessary. Do not choose the calculation that happens to match the draft.
3. Transcribe expected values independently from the manuscript, tables, supplement and replies. Keep their locations. Never populate the expected values from the calculation under test. If two versions differ, identify the earliest step at which their results diverge.

## Reproduce an aggregate

The [local calculator](../scripts/check_results.py) uses the Python 3.10+ standard library. It reads local UTF-8 CSV files with or without a byte order mark and prints results and input SHA-256 digests for version checks. It sends no data. Run the examples from the skill directory, substituting explicit project paths. Both tables below are synthetic.

Save the inputs as `observations.csv`.

~~~csv
id,group,baseline,current,n
1,A,1,2,2
2,B,1,1,4
3,B,1,1,4
~~~

~~~sh
python scripts/check_results.py observations.csv --scale events
~~~

Each `id` must be unique. Use one group name for an unstratified sample. The two conditions in each row share the same observations and denominator. Aggregated rows should cover disjoint records. The weight `n` is a positive integer. Omit the entire column to count one observation per row, except for event counts, where it is required. Use a decimal point, with no separators for thousands, unit labels or percent signs.

| Scale | Values in both columns | Outputs |
|---|---|---|
| `value` | An individual value or row mean | Original unit, labeled `value` |
| `proportion` | Fraction between 0 and 1 | Percent (`%`) and percentage point difference (`pp`) |
| `percent` | Percent between 0 and 100 | Percent and percentage point difference |
| `events` | Integer count from 0 to `n`, at most one event per observation per condition | Counts divided by denominators, expressed in percent, with differences in percentage points |

- `group` weights rows by `n` within each group. `pooled` weights all observations equally. `equal` gives each group mean equal weight. The output `n` is the total observations in that scope. Count independent groups separately. Check against the sample inventory to detect entirely absent rows.
- `change` equals current minus baseline. `distance` is its absolute value. `relative` divides the change by the aggregated baseline and multiplies by 100. The calculator reports `NA` for a zero or negative baseline. The former is undefined and the latter requires a stated convention. A decrease can be an improvement for a lower-is-better metric.
- In the example, pooling gives 30% and 40%, a change of 10 percentage points or roughly 33.33% relative to baseline. Giving the two groups equal weight gives 37.5% and 62.5%, a change of 25 percentage points. State whose outcome the study aims to estimate before choosing the summary.

## Compare against reported values

Each row in the optional `values.csv` checks one reported metric. With `scope=group`, specify the group name. Leave it blank for `pooled` and `equal`. Choose `n`, `baseline`, `current`, `change`, `distance` or `relative` for `metric`. Use `count` for sample size, `%` for relative change, or the units above. Enter the **published or draft value** in `value`, including `NA` if undefined. Set `digits` to 0 through 10, using 0 for counts.

~~~csv
scope,group,metric,unit,value,digits
group,B,n,count,8,0
pooled,,change,pp,10.0,1
pooled,,relative,%,33.33,2
equal,,current,%,62.5,1
~~~

~~~sh
python scripts/check_results.py observations.csv --scale events --reported values.csv --digits 3
~~~

The script calculates exactly from the decimal inputs and rounds once. The `--digits` option controls display precision only and defaults to two places. Each reported row uses its own `digits` for comparison. Trailing zeros are a separate formatting check. The default `--rounding half-up` rounds exact ties away from zero. Use `--rounding half-even` for ties to the nearest even final digit. Follow the analysis convention. Retrieve unrounded inputs before attributing a discrepancy to calculation error.

Exit code 0 means computation completed and any supplied expectations matched. Without expectations it confirms calculation alone. Code 1 indicates reported values differ. Code 2 indicates an input, format or unit problem. The script rejects missing required values, repeated IDs, non-finite values, invalid denominators, incompatible units and duplicate checks. Inspect the meaning of units, hidden overlaps and selection bias separately. Never silently impute, drop records or change weights.

## When to revisit the original analysis

- Different denominators, survey weights, repeated measures, nesting, matching and censoring require the appropriate design. Return to the original observations and estimator for quantiles, nonlinear metrics, adjusted estimates and time-varying risks. Averaging subgroup statistics can change the estimand.
- Check the estimand, effective independent units, standard deviation or error, interval method and confidence level. Preserve pairing for differences. Resample truly independent clusters when appropriate. Two marginal means cannot establish a paired uncertainty estimate or significance. Check repetitions, randomness, assumptions, multiple comparisons and sensitivity analyses.
- Say whether you verified file identity, denominators, arithmetic, a rerun or replication under new conditions. Agreement alone cannot establish data authenticity or scientific validity. For disagreements, retain both sources, calculation, scope and affected locations. Trace the first divergence before applying [integrity checks](integrity.md) to the text, figures and response.
