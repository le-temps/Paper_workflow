# Submission files and final checks

## Decide whether the current files are ready

When the user asks whether they can submit, identify the stage and the actual files. Check the following three questions independently. Give one short verdict in the conversation language, followed by only the evidence or action the user needs. Use an appropriate local-language equivalent of the labels below.

| Judgment | Evidence to inspect |
|---|---|
| Scientific support | Primary claims, decisive methods, values, uncertainty, contradictory evidence and conclusions. At revision, check the original requirements against the manuscript and replies. |
| Journal compliance | Current stage, article type, official instructions, mandatory disclosures, editor requests, author confirmations, templates and upload fields. |
| File integrity | Exact deliverables, readable files, correct baseline and versions, standalone build where required, visible rendering, markup, references, package contents and attachment names. |

For each, note what passed, any blocking issue, unverified essentials and the smallest action needed. Use these outcomes in order.

1. **Critical issue / 存在关键问题.** There is a known material defect affecting the core finding, compliance or deliverability. State it even if more evidence is missing. A hypothetical defect alone does not meet this threshold.
2. **Insufficient material / 材料不足，无法完整判断.** An essential check cannot be completed. Identify the exact missing file, rule, evidence or author decision. Do not infer a failure from material outside the agreed scope. Report any known corrections too.
3. **Ready after specified corrections / 修正指定问题后提交.** The remaining required fixes are precise and bounded. Identify each file, location and recheck. When authorized to correct them, make the changes and repeat the affected checks before deciding.
4. **Ready to submit / 可以提交.** The applicable checks are complete and no mandatory issue remains. Keep optional improvements separate. Identify the stage and exact package covered.

A missing raw dataset alone need not block a manuscript-only language review. A PDF-only review cannot establish that an unseen source ZIP compiles. Respect narrower requests by reporting only the asked-for dimension and its limits. Never infer editorial acceptance or upload completion.

## Plan the submission and verify declarations

For this journal, article type and stage, map each portal field or recipient to the requirement level, file or text to paste, source and verification result. Keep initial submission, revision and proofs separate. Check the format and number of files the portal expects. Interpret instructions to compress multiple files in the context of the specific upload field. Follow the screen field by field when it provides separate slots.

- Compare the title, author order, affiliation numbers, official English names of institutions, corresponding author, email addresses, contributor roles, funding and acknowledgments across the manuscript, supplements, portal and letters. The signatory may differ from the corresponding author. For anonymous review, check document properties, revision authors, comments, filenames and identifying language while preserving scientific content needed for review.
- Explain the problem, finding and relevance to the journal's readers briefly in the cover letter. Make statements about originality, duplicate submission, prior versions, approval by all authors, competing interests, ethics and permissions only when supported. Ask the authors to confirm any unclear declaration. Align the portal and manuscript descriptions of tool use and data availability.
- For each dataset, software release and third-party figure, verify the creator, repository, version, identifier, working access route, license scope and required credit. Use actual verification records for access dates. Public visibility alone does not establish permission to republish. Describe the real access procedure and conditions for restricted material.

## Write the cover letter and prepare reviewer suggestions

Check the recipient and fields against the [journal guidelines and forms](journal.md). Open the submission letter with the title, article type and journal. Explain the specific question readers face, how the study differs from the closest prior work, which evidence changes the interpretation and why the work fits this journal. Keep the necessary qualifications. Avoid copying the abstract or listing every metric. Disclose related submissions, preprints, reused material and actual permissions as required. Close with the files actually attached and a confirmed signature. When updating an existing letter, check that any changes to the title, scope of conclusions or contact details carry through.

Prepare lists of suggested or opposed reviewers only when the journal or authors request them. Distinguish potential candidates, author-confirmed candidates and names ready for submission.

1. Verify the required count, conflict lookback period, institutional and geographic rules, contact details and where to enter them. Unless the journal requests names in the letter, use the designated portal fields. Keep internal assessments out of the public manuscript.
2. Seek complementary expertise relevant to the paper's questions. Cross-check recent relevant publications against public institutional profiles for name, current affiliation, professional email and subject expertise. Resolve namesakes. Never guess an address from an institutional naming pattern. Limit public searches to subject keywords. Do not send the manuscript or invitations to potential reviewers.
3. Apply the journal's policy to relationships between each candidate and every author. Check coauthorship, shared affiliations, supervision in either direction, joint projects, financial interests and other ties that might affect impartiality. Ask the authors about relationships public sources cannot rule out. Exclude candidates with unresolved conflicts or mark them pending. Avoid guarantees of independence and predictions about a reviewer's position.
4. For requests to exclude a reviewer, state only neutral, substantiated reasons that may be disclosed. Avoid speculation about motives, disparagement and requests based on anticipated criticism. Retain verification links and dates internally. Submit only the details the journal asks for.

## Check figures, tables and supplements across files

For new figures, fresh exports from editable originals, obscured labels, excess whitespace or build errors, follow the [figure and layout guide](figures-layout.md) from the claim through publication size. At final review, check how the files fit together.

- State in one sentence what readers should learn from each figure. Trace every panel to its data, samples and processing record. Plot statistics from the underlying values. Label schematics explicitly. Never substitute generated imagery for observations or alter the evidence through undisclosed replacement, cropping or interpolation. When changing an example, apply the selection criteria and check every related panel and number.
- Export again from the latest version of the author's chosen editable source. Standardize fonts, symbols, units, method colors, legends, color-scale direction and panel letters. At final size, inspect proportions and detail. Check for obscured text and make sure readers can distinguish line styles and grayscale values. For each axis, divide the native pixel count after cropping by the final size in inches to check the journal's resolution target, often stated in dpi. Include photographs embedded in vector files. Metadata changes and interpolation cannot recover detail.
- Check order of first mention, coverage of every panel in the captions, table headings, error bars and footnotes. Reconcile the analysis populations, statistical methods, units and rounding across the main text and supplement, or explain differences. Use supplementary material for details, reproducibility information and additional evidence. Avoid duplicating the main text. Match the inventory to every numbered item and follow the journal's rules for supplementary references.
- After replacing a figure, confirm the new asset appears in the manuscript, marked copy, source archive and any separately submitted figures. Open the delivered PDF to verify the replacement even when the working image is current.

## Build and test the submission package

Create a file list from the current portal screen. Record purpose, accepted formats, size limits and anonymity requirements for each attachment. Distinguish manuscript sources, review PDF, marked copy, supplements for publication, editor-only material and response letter. Combine files only when the journal or editor requires it. Read separate upload fields alongside any instructions for multi-file archives.

Starting from the confirmed main file, follow actual references to collect manuscript components, figures, reference databases or generated bibliographies, and redistributable class and style files. Use relative paths. Check capitalization, duplicate names, links outside the package and machine-specific absolute paths. Build a fresh archive from the file list and preserve the originals. Exclude private notes, build caches, unrelated assets and earlier drafts.

For anonymous review, also inspect PDF metadata, Word revisions and comments, hidden spreadsheet content, image metadata and comments in source files. Preserve proof marks the editor explicitly requires.

Reopen the archive and verify members, names, directory structure, readability and size. Before extraction, check for unusual or absolute paths, directory traversal and untrusted links. Test the build in a separate location and compare the result with the original and the actual attachments. A completed upload progress bar confirms only the transfer status. Check content, numbering and file roles separately.

## Inspect the exact files to be delivered

1. **Versions and inventory.** Identify the single working source for this round, comparison baseline, target files and recoverable history. Generate clean and marked copies from the same manuscript content, along with required supplements and letters. Exclude working notes, examples and earlier versions. Match filenames exactly to the attachment list.
2. **LaTeX.** Open the final ZIP in an isolated directory. Check the main file, paths and capitalization, journal-supplied dependencies, bibliography and figures. Use the available editor build tools or local engine to compile from that package until cross-references stabilize. Inspect the logs for unresolved references, missing glyphs, overflow and missing figures. If the only build ran in the original workspace, leave standalone compilation of the archive unverified.
3. **Word.** Preserve required styles, original tables, footnotes, fields and citation structure. Toggle revision views to inspect insertions, deletions and comments. Review the text as it would appear after accepting changes, preserving the marked original. Render the document to check pagination and tables. Colored text alone cannot meet an explicit request for tracked changes.
4. **PDF.** Reopen the final attachment. Check page count, visible text, beginning and end, thumbnails of every page and key pages at actual size. Look for large gaps, stranded headings, missing images, split tables, fine lines, equations, manuscript IDs, font sizes and annotations. When needed, read the annotations directly and render their surrounding regions. Compare the source, PDF and response letter item by item. If only text extraction was possible, state that visual review remains outstanding.
5. **Multiple review rounds.** Follow the [revision and proof guide](respond.md) to match this round's actual comments, subquestions and answers. Verify each new location. Say “revised” only when the delivered version contains the change. Check for leftover material from earlier rounds, draft markers, unfilled examples, question marks in place of references, internal comments and unrelated attachments. Retain required production marks.
6. **Handoff.** Provide local file links, each file's purpose and the checks actually performed. Identify any blocker and how to resolve it. Distinguish suggestions from completed work. If the user asks only for an email body, provide copy-ready text with the real attachment names. Without authorization to send or upload, finish with the prepared files and drafts.

## Check page, line and annotation references in bulk

Work from the promised changes in the response letter, original queries and actual attachments. Construct a list with one location per row, including request ID, file version, expected change, locator, observed content and judgment. Take the expectation from the original request or reply, independently of the target document. Check each unique item. Avoid saving any extra file for a read-only task.

| Material | How to locate the promised change | Check separately |
|---|---|---|
| Editable text or LaTeX | Open the designated source and included files. Locate a stable phrase or label and count the actual source lines. | Comments, disabled branches, generated bibliography and what reached the PDF. |
| PDF | Compare the physical page index with the printed page label and use the printed margin numbers where provided. | The first and last line of the range, captions, columns, table cells, formulas and any reflow after rebuilding. |
| Native PDF notes | Use the annotation list in a viewer or an available document tool. Check page, type, text, location and the mark on the rendered page. | A link or form field is not a proof comment. An empty highlight has a position but no response text. Printed highlighting may contain no annotation object. |
| Word | Open the paragraph, section, table cell, footnote or comment in the correct revision view. Inspect both original and accepted text where relevant. | Deleted and moved content, headers, text boxes, comment replies, hidden revisions, numbering and true printed lines after rendering. |
| Archive | Open the exact archive, resolve the member path including case, then inspect that member. | Duplicate entries, an outdated asset inside a current archive and accidental private attachments. |

For long reports, use available document search, extraction or table tools. Normalize spacing and line wrapping for candidate matches. Confirm the complete passage in context, including negation, signs, subscripts, decimal places and figure labels. An isolated number can occur on the right page in the wrong comparison. Inspect the rendered location where extraction is unreliable. Record matched, mismatched and unverified locations with reasons. Reconcile the total with the original location list and investigate unlinked changes.

For proofs, reopen a copy of each final attachment and toggle visibility of annotations or tracked changes. Check that the recipient can find the marked corrections and separate confirmations using the instructions in the reply. When a tool can only display a flattened page, state that native annotations remain unverified. An annotation count does not measure [coverage of editorial queries](respond.md#publication-proofs). Check the clean version independently and match every filename in the message to the intended attachment.

Where clean and marked copies should contain the same corrections, compare the underlying text, figures and corrected values with markup hidden. Inspect any remaining visible marks against the annotation list and page content. Minor rendering differences can occur even with identical text. A pixel difference alone cannot establish a textual change or a missing annotation.
