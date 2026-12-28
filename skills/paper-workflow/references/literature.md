# Research questions and literature searches

## Start with what the authors have

Review the materials the authors can provide, the phenomenon they want to explain and the answers already available. Separate why the question matters, which methods could distinguish competing explanations and what has already been observed. In one sentence, identify the subject, competing explanations, feasible comparison and available evidence. If the direction remains open, ask the authors to choose between two questions with a meaningful trade-off. Explain what each would require. If the question is clear, begin the search.

| What the user wants | How to proceed |
|---|---|
| A quick introduction to a field | Read authoritative overviews, recent primary research and the main contrary evidence. Explain terminology, consensus, disputes, gaps and the boundaries of the search. |
| An in-depth investigation | Break the question into verifiable parts. Cover its origins, current explanations, the closest studies and alternative accounts. Link each conclusion to specific evidence. Add a timeline, comparison table or analysis of research gaps where useful. |
| A close reading of one paper | Identify the version. Explain the question, design, figures, tables, central reasoning, most vulnerable assumption and conditions for reuse. Distinguish what the paper says from your interpretation. |
| A check on one statement | Identify the subject, time, conditions, direction and strength of the claim. Trace the original source and counterevidence. Use the [integrity checks](integrity.md) to assess support and suggest precise wording. |
| A synthesis of several papers | Build a table of comparable evidence. Synthesize areas of agreement, differences and their causes. For manuscript prose, follow the [writing guide](write.md) to select studies that advance the argument. |
| “Help me think this through without drafting” or “只帮我想，不要代写” | Ask focused questions that help the authors compare explanations. Respond to each answer before asking the question most likely to change the next step. Continue until the authors can state a testable question or identify what is still needed. |
| An update to an existing review | Recover the previous cutoff date, search strategy and included studies. Check for omissions, corrections, retractions and newer versions. Record which conclusions change. Describe a one-time update as such. |

## Set the search scope and decide when to stop

1. Define the population or subject, material, setting, comparison and time window. Group synonyms, abbreviations, historical names, Chinese and English terms, and names used in neighboring fields. For example, a search on urban heat islands might include `城市热岛`, `热岛效应`, `urban heat island` and `UHI`. Search subquestions separately where helpful. Keep the effective queries, actual search dates, databases and scope. Respect restrictions to a specific library or supplied attachments.
2. Start with sources that identify key studies. Follow references back to original work and citations forward to subsequent tests. Look for related methods, tests in other settings, failures and results in the opposite direction. Use scholarly search engines and open indexes for discovery. Confirm details with publishers, proceedings, official repositories and correction notices. Include regional databases and local-language literature where the field warrants it. Report restricted coverage and inaccessible full texts.
3. Distinguish preprints, versions of record, multiple reports of one study, reuse of a dataset and independent replication. Deduplicate using identifiers, title, authors, samples and dates while retaining links between versions. Trace each citation chain to the source that carries the finding. Repeated accounts of the same evidence do not add independent support.
4. Read the passages, figures and tables that answer the question, including their conditions of applicability. Record the study population, design, independent units, analysis, central finding, uncertainty or counterexamples, limitations, precise location and narrowest defensible claim. Say when access was limited to a title, abstract, excerpt or metadata. For a detail that requires inaccessible text, ask the authors for the full paper or rely on verifiable evidence.
5. Check whether apparent contradictions reflect differences in definitions, periods, quantities being estimated or study conditions. Lay out supporting evidence, opposing evidence and results that cannot distinguish the explanations. Explain which account currently fits best and why. Paper counts, citation counts and journal prestige cannot decide the question. If a search finds nothing, state where you looked. Avoid claims that no such work has ever existed.

An ordinary search can end once each key question has traceable evidence, the main counterevidence has been examined and further searches no longer change the interpretation. For a comprehensive or systematic search, follow the prespecified scope and report unfinished sources and likely omissions. Read and check new evidence before incorporating it into the manuscript.

## Conduct a systematic review or quantitative synthesis

- **Review design.** Establish whether the task calls for a narrative review, scoping review, systematic review or quantitative synthesis. Check current reporting guidance and journal rules. Verify the preregistration or protocol, actual division of work, eligibility criteria, primary outcomes, time points, search coverage and recorded deviations. Identify post hoc decisions when no advance plan exists. Report registration and independent screening by two reviewers only if the records confirm them.
- **Selection and counts.** For each database, retain the actual query, date, limits and number exported. Reconcile counts through deduplication, title and abstract screening, full-text retrieval, exclusions by reason, final reports and distinct studies. Link multiple reports of the same study. Account separately for independent screening, resolution of disagreements, reasons for exclusion and unavailable texts. Draw the flow diagram from those records.
- **Extraction and appraisal.** Extract the design, population, groups, overlapping samples, intervention or exposure, outcomes, time points, effect definitions, units, variances and adjustment variables. Choose a risk-of-bias tool suited to the design. Explain the evidence and implications for each judgment. Assess bias in individual studies separately from the certainty of the overall evidence.
- **Pooling.** Check that the questions, effects and units are comparable before combining estimates. Review effect directions, scales, zero events, shared controls, dependent effects and multiple time points. Explain the model choice and report each study's contribution, the pooled estimate and its interval. Where applicable, report heterogeneity, prediction intervals, individual study influence, sensitivity to risk of bias and small-study effects. A nonsignificant test cannot rule out bias. If pooling is unjustified, synthesize findings in comparable groups.
- **Reporting.** Trace conclusions to included sources and preserve inconsistent results. Use future tense for a protocol alone. Describe methods as completed and report counts only after verifying the execution records.

## Record author reading and recheck claims

Use the current conversation, an author-designated library or existing project records. Keep three judgments separate. What did the author personally read? What material did the tool inspect? How well does that source support the claim? Only an explicit author confirmation establishes that the author read a particular version. Access, retrieval or citation cannot establish this. Preserve the history if the author withdraws a confirmation.

Track each combination of source version and claim. When the user requests another check, a source changes or is corrected, the cited sentence changes or the evidence moves, mark the affected judgment as pending. Record a new verdict after verification. Carry forward unrelated checks.

When the user wants progress saved, use the [source notes tool](../scripts/source_notes.py) with an internal project CSV. Leave the formal reference library unchanged. Run the commands from the skill root, substituting actual project paths, source keys, versions and claim IDs. These examples illustrate separate actions.

```sh
python scripts/source_notes.py notes.csv show
python scripts/source_notes.py notes.csv read S01 v2 --note "Author confirmed reading this version"
python scripts/source_notes.py notes.csv verify S01 v2 --claim C01 --result partial --where "Table 2, row 4"
python scripts/source_notes.py notes.csv recheck S01 v2 --claim C01 --note "The cited sentence changed"
python scripts/source_notes.py notes.csv withdraw S01 v2
```

- Use `show` to inspect the current state of each version in an existing notes file.
- Use `read` or `withdraw` with a source key and version only when the author explicitly confirms or withdraws that reading record. Add `--note` if useful.
- Use `verify` after inspecting the source. Supply the key, version, `--claim`, `--result` and `--where` with the original evidence location. Select the result below that fits the claim.
- Use `recheck` with the key, version and a required `--note` explaining why the previous judgment is stale. Set `--claim` to reopen one claim or omit it to reopen all existing judgments for that version. The source and author reading history remain intact.

| `--result` | Legacy Chinese alias | Meaning |
|---|---|---|
| `supported` | `支持` | The source supports the claim as written. |
| `partial` | `部分支持` | The source supports only part of the claim or a narrower claim. |
| `background` | `仅背景` | The source provides context only. |
| `contradicted` | `相反` | The evidence runs counter to the claim. |
| `unverified` | `无法核实` | Available material is insufficient to verify the claim. |
