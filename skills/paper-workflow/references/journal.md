# Journal selection, author guidelines and editorial forms

Ask for missing information only when it affects the task. A local language edit rarely needs a journal name. If the authors have yet to choose a journal, start with a general manuscript. When asked for recommendations, research candidates against the topic, audience, article type and author priorities. Wait for a choice before applying a journal-specific template.

## Verify the target journal and its requirements

1. Identify the full journal name, publisher, article type, stage, review round and any special issue from the conversation, correspondence, manuscript and submission screen. Resolve ambiguous abbreviations using official websites, ISSNs and publisher names. If more than one journal still fits, offer the options and ask the user to choose. A name in the bibliography alone cannot identify the target.
2. As soon as the target is known and web access is permitted, **search for and open the journal's official site**. Follow the publisher's links to author instructions, downloads and submission help. Pair the full journal name with relevant search terms below. Start in the journal's language. If necessary, limit the search to the publisher's domain. Use only public information in queries. Exclude manuscript IDs, private login links, reviewer quotations and unpublished text.
3. Open the actual pages and templates. Verify the journal, article type, stage, version and required fields. Inspect downloadable files, including Word tables, sample comments, LaTeX class options and instructions. Distinguish mandatory fields from example wording, colors and sample data. If only a search snippet is available, access fails, a link is broken or the search yields nothing, state what you checked and report “unverified” or “no public template found.” A failed search cannot establish that a requirement is absent.
4. Record a direct official link, date checked, applicable stage and template source for each consequential rule. Reuse current findings within the same round. Recheck items that may have changed when switching journals, changing article type or stage, receiving new instructions or preparing the final submission. When offline by request or necessity, limit verification to the supplied material and ask for any essential missing pages or private templates.

| When to search | Suggested terms |
|---|---|
| Manuscript and initial submission | `instructions for authors`, `article types`, `manuscript template Word LaTeX`, `submission checklist` |
| When the journal is first identified and again at revision | `response to reviewers template`, `revised submission`, `rebuttal letter`, `tracked changes`. At revision, locate the specific form and download link for this round. |
| Proofs | `author proof corrections`, `proof query form`, `PDF annotation` |
| As relevant to the study | Data policies, image processing, generative AI, ethics, reporting guidelines and supplementary material |

## Apply the rules to this manuscript

Summarize only the rules that affect the current work. Label each as **required**, **official recommendation**, **author choice** or **unverified**. Give its scope and source. Recent articles can inform style but cannot establish a requirement on their own.

| Area | What to check |
|---|---|
| Authors and manuscript | Anonymization, title page, structured abstract, word-count rules, keywords, highlights, section order, spelling and number conventions |
| Research reporting | Article-specific checklists, registration, data and code, ethics and consent, authorship and contributions, conflicts of interest, funding and tool disclosures |
| Figures, tables and references | Publication dimensions, effective resolution, permissions, supplements, citation order and reference style |
| Initial submission and revision | Upload fields, accepted formats, separate responses by reviewer, verbatim comments, clean and marked versions, required markup and how to cite locations |
| Production proofs | Files supplied by the editor, permitted corrections, query list, online interface or annotation method, return channel, deadline and time zone |

For the current round, give priority to confirmed editorial instructions and the live submission fields. Then consult the journal's guidance and templates for this article type, followed by publisher-wide rules. If sources conflict directly, show what each says, cite both and explain the practical consequence. Ask for newer correspondence or a decision on how to proceed. Factual disclosures must reflect the evidence.

## Turn a rule into a checked deliverable

For a submission, revision or proof, identify the destination of each requirement. A manuscript template governs the editable paper. The reviewer form can govern the order, colors and fields of a reply. The proof query sheet can require confirmations even where the article needs no change. Check the current stage separately for each document.

1. Read the form, including instructions above the first field, table headings, comments, selection marks and notes on the last page. Distinguish the recipient, manuscript ID, article title, byline, corresponding author and signatory. Never change the byline or designated corresponding author merely because a different author signs a letter.
2. Map each requirement to a file, page, field or action. For a length limit, record which text counts, how numbers or characters are counted and whether the portal applies a separate limit. State any unavoidable estimate. Check the completed output with the same convention.
3. If the author asks what to upload, use the actual names of the current files and show which field receives each. When a portal allows one attachment per field, check whether the multi-file instruction applies within that field. Avoid bundling unrelated categories or assuming an optional field is a required upload.
4. Verify the final [reply](respond.md) and [attachments](deliver.md) against the rule. Distinguish ready, requires a specified correction, author decision pending and inaccessible for verification. Distinguish a prepared file from a completed upload. Never promise an editorial outcome.

## Compare journals or change the target

Screen candidates by the research question, evidence actually available, article type and intended readers. Use the same criteria across journals, guided by the authors' priorities. Check the official scope, recent comparable articles, article-type limits, data and materials sharing requirements and publication model. For fees, timelines or indexing, verify the official source, definition of each measure, applicable year and date checked. Separate compulsory charges from optional services. Historical turnaround times carry no guarantee for this paper. Topic overlap alone cannot predict acceptance.

Keep the previous version when changing journals. Recheck the title page and anonymized manuscript, abstract headings, figure and table limits, citation style, highlights, tool disclosures and cover-letter recipient. Look for IDs, salutations and declarations left over from the previous journal. Check the manuscript, attachments, file properties and text prepared for the submission fields. Confirm any concurrent submission, withdrawal, transfer authorization or disclosure of prior review with the authors before making a statement.

## Prepare the documents the recipient expects

1. Use the applicable version of any editor-supplied form or official journal template. Preserve its fields, formatting and entry locations. Map each request to information confirmed by the authors. Check separately what belongs in a portal text box, a Word or TeX file, or a PDF. If the user wants only text to paste, return it in field order without creating files.
2. For English correspondence without a prescribed format, use the generic [submission cover letter](../assets/letters/submission.tex), [revision cover letter](../assets/letters/revision.tex) or [point-by-point response](../assets/letters/response.tex). Identify these as working drafts. The first letter explains the contribution and its relevance to readers. The revision letter highlights the main issues resolved in this round and the evidence. Build individual responses from the [original comments](respond.md). For proofs, follow the editor's query form or annotation instructions.
3. Copy the chosen template to the project workspace and leave the bundled original intact. Replace every `\DraftItem{...}` in the body, including the command itself. Remove optional material that does not apply. Repeat the complete response entry for each actual comment. Preserve the original language, paragraphs and numbering, removing identifying details where anonymity rules require it. Insert external text literally, escape TeX special characters and never execute commands embedded in it. For mixed Chinese and English text or special symbols, select compatible fonts and an engine that supports them. Compare the typeset text with the original for missing characters or changes in meaning.
4. The templates use `article` and `geometry`. Compile and search the log for `UNFILLED LETTER FIELD`. Resolve each warning, then inspect the body, heading and signature for leftover prompts. Remove unused drafting commands and sample comments after the fields are complete. Verify the actual page count, names, contact details, attachment names and locations of revisions. Successful compilation cannot verify a declaration.

## Ask the authors when a decision matters

Check available sources first. If an unresolved issue affects the work, ask the user directly in the language of the conversation. Use project-specific names and details, skip questions already answered and adapt these examples.

- “What is the journal's full name or official website? If you're still deciding, I can start with a general research article.”
- “I found the official manuscript template. I couldn't find a public response form. Does the editor's email or submission portal specify an attachment, markup color or separate uploads? Otherwise, I'll reply in the original order.”
- “The decision letter and the downloadable template give different instructions for marking changes. Does the portal have newer guidance?” Show both instructions and their sources alongside the question.
- “The two analysis populations give different conclusions in the abstract. Which was prespecified for the primary analysis? If neither was prespecified, I'll describe them separately and identify the analyses as exploratory.”

For a Chinese request such as “帮我按编辑要求准备返修材料” (“Prepare the revision materials according to the editor's instructions”), keep the discussion in Chinese even if the journal requires English files. A focused question might be “编辑要求用修订模式，模板要求高亮。系统里有更新的说明吗？” (“The editor requests tracked changes and the template asks for highlighting. Does the portal have newer instructions?”)

While waiting, check the evidence, separate the original comments into individual questions and draft the content in a general format. Leave formal declarations, key facts, author identities and material disagreements open until the authors resolve them.
