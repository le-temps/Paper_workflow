# Verify claims, sources, and disclosures

## Define what the evidence can establish

Use only the materials in scope for this task. A manuscript alone lets you check internal consistency and assess what a reader can infer. Tracing a result to its origin or recomputing it requires the relevant outputs, data, or records. When the user limits review to the paper, stay within that boundary. Keep three questions separate. Is the account consistent? Does the cited source exist? What evidence shows that the reported work took place? Never certify a process you could not inspect.

Start with the title, abstract, highlights, main results, key figures and tables, and conclusions. Prioritize disputed claims and new material. For an item-by-item check or a final audit, cover every item in scope and report how many you checked out of the total. Keep notes in the conversation or an authorized workspace. For one claim, a brief note can replace the table.

| ID and original location | Smallest claim to test | Evidence and version | Check performed and outcome | Wording or open question |
|---|---|---|---|---|
| Section, figure, table, or comment number | Population or object, conditions, comparison, direction, scope | Exact cell, run record, passage, or official link | Recalculated, read in context, checked metadata only, confirmed by author, conflicting, or unverifiable | A sentence the evidence supports or a specific missing fact |

## Trace results back to methods

1. **Follow each conclusion to its source.** Find the reported result, then the data and the code, protocol, records, or proof that produced it. Distinguish plans, actual execution, later interpretation, and author recollection. Use terms such as “prespecified,” “randomized,” “blinded,” “independent,” and “replicated” only with supporting evidence. If versions conflict, list the differences and ask which version underlies the final analysis. The most favorable result is no basis for choosing a version.
2. **Reconstruct the sample.** Identify the study population, independent units, total observations, repeated measurements, and exclusions. Rebuild the denominators and track how observations entered and left the analysis. Check overlap, dependence over time, missingness, and post hoc filtering. Where relevant, trace data use through fitting, selection, preprocessing, threshold setting, and final evaluation. Even with fixed model parameters, choices informed by evaluation data can compromise independence.
3. **Recalculate key comparisons.** Use unrounded values when available. Distinguish percentages from percentage points, relative from absolute changes, pooled results from equally weighted group summaries, and single runs from averages across runs. State the reference value for relative change. Omit relative percentages when that value is zero. Check signs, which direction indicates improvement, unit conversions, and whether rounding accounts for discrepancies.
4. **Check inference against the design.** Examine the estimator, pairing or nesting, unit of inference, interval construction, error bars, tests, and handling of multiple comparisons. Establish what “±” represents. Report effect magnitude and precision. Verify the test behind any claim of statistical significance. Resampling quantifies uncertainty under a particular sampling process. It cannot supply evidence for missing populations or conditions. Failure to detect a difference does not establish equivalence.
5. **Test the interpretation.** Compare the abstract, figures, tables, supplements, response letter, and submission fields. If a conclusion hinges on one choice, look for alternative explanations, results in the opposite direction, selection bias, and comparisons under matched conditions. Distinguish observed associations, theoretical rationale, mechanistic evidence, causal effects under controlled conditions, and generalization to other settings. If the evidence supports only a narrower claim, state that claim directly.
6. **Handle requests for new experiments.** Identify what existing evidence answers and what remains open. When authorized to run the work, use comparable conditions, retain raw outputs and records of deviations, and report the actual results, including failures. Label proposals, partial trial runs, and reused results explicitly. Check the evidence for explanations supplied by the authors as well.

## Choose the strength of a claim

Read the whole proposition, including population, comparator, time, verbs, qualifiers and quantifiers. Test each inference separately. These claims answer different questions. A carefully measured association alone cannot become a causal or universal claim through a change of verb.

| Claim | Wording to test | Evidence needed |
|---|---|---|
| Observation | measured, observed, 检测到 | A defined measurement under the stated conditions, with its units and sampling limits |
| Association | associated with, 相关 | A comparison or model for the relationship, relevant adjustment and uncertainty |
| Interpretation | may reflect, 可能与……有关 | A plausible explanation consistent with the records and any credible alternatives |
| Evidence for an explanation | supports, provides evidence for, 支持 | A test with distinct predictions under competing explanations and an observed result that favors one |
| Causation | caused, leads to, 导致 | A design and analysis supporting the specified causal contrast, with timing, assumptions and major alternative causes addressed |
| Transfer | generalizes to, 可推广至 | Evidence from the claimed populations or settings, with their selection and any development use disclosed |

For “first”, “better”, “significant” or “all”, identify the necessary search, comparator, statistical evidence or universe. Separate statistical significance from practical importance. A hedge cannot rescue a mechanism with no supporting evidence. Conversely, report a directly established finding plainly. If the same scope is stated three times, retain the clearest description and any qualification needed in a standalone passage. Apply the [language checks](language.md#cut-defensive-prose-and-retain-meaningful-limits) to remove only redundant defenses.

## Check each citation in context

Apply the [citation checks](citations.md) to distinguish bibliographic identity, version and notices, direct support for each clause, and correct numbering. Record the reference key, evidence location, any access limit and the correction. Count unique works separately from occurrences. Verify the strongest claim made with a repeatedly cited source even when earlier uses were correct.

## Check provenance and image integrity

Match original images and data to the published or proposed panels, redrawn material, citations, acknowledgments, and permissions. Distinguish schematics, simulations, and original observations. Trace image edits to their sources. Check for misplaced or repeated panels and assess how cropping, contrast adjustments, or color scales affect interpretation.

Textual overlap or visual similarity warrants further review. Describe any reliable checks actually performed and their limits. Never claim a manuscript passed a similarity check you did not run or that the absence of a match rules out fabrication.

## Verify author information and prepare declarations

Check the target journal’s current instructions and the authors’ original records. Identify which declarations apply and ask about genuinely missing facts together where practical. An absent record is no basis for declaring “none.”

- **Authorship and support.** Preserve name order and affiliation mapping. Match actual contributions to the journal’s roles. Distinguish performing the work, supplying resources, co-writing, and approving the final version. Confirm approval by all authors and any other submissions. Verify funder names, grant numbers, recipients, funder involvement, and competing interests separately.
- **Ethics, consent, and access.** Check ethics review, the scope of informed consent, rights to use the data, terms and time limits for accessing data and code, and third-party permissions.
- **Tools and disclosures.** Check the journal’s policy. Verify tool names, versions, and actual uses against records and author confirmation. Distinguish language editing, translation, analysis, content generation, and figure processing. If use conflicts with a proposed disclosure, describe the conflict, ask the user to clarify, and report the verified facts under the journal’s rules.
- **Consistency across documents.** Compare the scope of manuscript declarations, submission questions, correspondence, and acknowledgments. Explain legitimate differences and preserve all applicable disclosures. Put unconfirmed details on a separate list for the authors. Keep guesses, example values, and unfilled prompts out of formal attachments.

## Follow a claim across files

Use one row per consequential proposition. Start with the author's actual draft, source files and decisions. If private notes are allowed, reuse existing tables. For read-only work keep the record in the conversation. Never place it in the submission.

| Claim | Supporting record | Meaning and boundary | Where it appears | What would reopen it |
|---|---|---|---|---|
| Stable ID and precise wording | Input version and rows, source version and passage, author decision or proof step | Unit, direction, comparator, weights, uncertainty, eligible population and strongest competing explanation | Section, exact sentence, panel, table cell, supplement, reply, translation or form | Changed source, selection, calculation, scope, wording, file or review request |

1. **Start independently at both ends.** Read the manuscript and record what it reports before recalculating. Separately reconstruct the result from the original inputs or read the cited passage. Keep an evidence location distinct from a location that merely repeats the claim. Six copies of the same number are one assertion.
2. **Connect the rows.** Link each interpretation to the observations it needs. Give a causal explanation or a proposed application its own row. With several supporting sources, identify whether they establish separate parts, offer independent corroboration or reuse one sample. Record the strongest conflicting result.
3. **Check the chain in both directions.** From a sentence, walk back to the result, analysis population, source and method. From a changed record, walk forward to every claim that uses it and to all dependent conclusions. Check the actual archive alongside the working files. A caption can stay numerically correct after a change in the population and still mislead readers.
4. **Separate an invalidated check from an error.** When a dependency changes, mark the affected decision for review. Recover the earlier version, locate the first substantive difference and repeat the relevant [calculation](results.md), [source check](citations.md) or [review](peer-review.md). Retain unrelated findings. Page reflow reopens locations. A different comparator reopens the comparison and interpretations even if the displayed number stays the same.
5. **Find every affected use.** Search for the old and new value, rounded variants, translated wording, terms and comparative claims such as “higher” or “unchanged”. Check title, abstract, highlights, text, conclusion, panels, tables, legends, supplements, clean and marked copies, reviewer and editor letters, the actual source archive and relevant submission fields. Skip inapplicable destinations. Mark inaccessible or out-of-scope material separately. Do not alter historical submissions or silently expand an editing request.
6. **Close only the checked items.** Read each affected sentence in context, including translated versions, table footnotes, highlights and correspondence. Confirm direction, units and scope in addition to the number. State the old and new meaning and any open question. A matching string alone never establishes support.

For example, if the proportion changed from 40% to 45%, a caption giving a five-percentage-point increase and a reply giving a 12.5% relative increase can agree. A title claiming a 5% relative increase conflicts with both. If 40% and 45% were calculated on different populations, check comparability before describing any change. Treat these numbers as an illustration only.

## Prepare a data or code availability statement

Work backward from each main figure and table. Identify the minimum observations, processing instructions, source data, software version and parameters needed to rebuild it. Separate data collected by the authors, derived tables, reusable third-party inputs, software, protocols and restricted records. Establish who controls each one.

| Actual access | Information the reader needs | Verify before writing |
|---|---|---|
| Public deposit | Repository, creators, record title, version, persistent identifier and applicable terms | Open the record without owner privileges where permitted. Match files to the analyzed release. Distinguish a reserved identifier, private reviewer link or embargo from a released dataset. |
| Files in the paper or supplement | Exact file, table or sheet, column definitions and coverage | Recover the values for a key panel. A figure image alone rarely supplies the data behind it. |
| Reused or mixed material | Cite the original providers and versions, give access routes and distinguish newly shared derivatives | Check redistribution rights, required credits and the reproducible selection procedure. Do not promise to redistribute another party's data. |
| Controlled access | Reason for restriction, eligible applicants, decision maker, application process and conditions | Confirm the access procedure and authority with the authors. Never invent a review period, approval, contact, or promise of access on request. |
| No new data | Explain what material was analyzed or developed, as applicable | Check for generated simulations, annotations, extracted review tables or derived data before making this statement. |

For a repository request, compare discipline-specific and general repositories with the journal's actual requirements. Check versioning, preservation, ownership, access controls and the ability to cite the release. Prepare an inventory with filenames, formats, units, missing-value meanings, provenance, variable definitions, links between files, software requirements and a minimal reproduction example. Test that a reader can find, access, interpret and reuse the permitted material. Deposit, publish or change permissions only when explicitly authorized.

Check the final statement against the Methods, data citations, acknowledgments, supplements, availability fields and editor's forms. For “可以申请获取”, establish who can apply, who decides and what can be released before translating it. A working private reviewer link belongs only in the permitted channel.

## Recheck claims after revision

For each claim, read the original wording, revised wording, and supporting evidence in that order. Look for the precise basis of “all,” “first,” “independent,” “significant,” “proves,” “generalizable,” and “no effect.” Check whether narrowing the wording also removed a valid finding. Recommend retaining the claim, obtaining evidence, narrowing it, withdrawing it, or leaving it open for verification. Identify the passages affected. Resolve material conflicts in values or sources before polishing the prose.

## Report findings the author can act on

Lead with issues that could change the main conclusion or block submission. Follow with wording and formatting fixes. Give the location, conflicting statements or evidence, consequence, and smallest adequate correction. Distinguish conflicting evidence, missing materials, restricted access, and facts only the author can confirm.

For a final audit, give separate coverage counts for core claims, bibliography entries, citation locations, results recalculated, figures, tables, and declarations. State what you read, what you recomputed, and what rests solely on author confirmation. List each disputed or unverifiable item. If you sampled, give the selection rationale and denominator. An overall score cannot establish research integrity. After corrections, recheck affected claims, cross-references, and deliverables.
