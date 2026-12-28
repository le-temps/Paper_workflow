# Check references against the claims they support

Use the manuscript, bibliography and supplementary files the user specifies. Checking citation order, correcting records, verifying claims and completing a systematic search each require different evidence. When the user asks whether all citations are correct (“全部引用是否正确？”), perform all three checks below and report coverage separately. If you need to locate primary sources first, follow the [literature search guide](literature.md).

## Add citations to an existing passage

Identify the smallest statement that can be supported or disputed. Label the evidence needed for each factual clause, such as a definition, mechanism, prior comparison, dataset, standard or external numerical estimate. Leave the authors' own observations attributed to this study. A citation at the end of a long paragraph may support only one clause.

1. Search for the relevant concept, method, comparator and setting without disclosing unpublished text. Follow the [literature guide](literature.md) for retrieval. Respect requested date cutoffs, approved journal lists and language limits. Verify the journal and article type from the publication record. Report an empty result within the defined scope honestly.
2. Open the source and identify exactly what the authors measured or established. Read qualifying conditions and counterexamples before choosing it. Select the smallest group of complementary sources that accounts for the sentence. Preserve a seminal source when a newer review only summarizes it.
3. Place each citation at the clause it supports. If one half is established and the other speculative, split the sentence or state the inference explicitly. For citation-only edits, leave the wording intact and flag any claim that still lacks support. When requested, provide an evidence note with the passage, reference key, supporting location, scope and outstanding mismatch.
4. Merge into the existing library using stable keys. Rebuild the document and check the citation order, reference list and unresolved cross-references. A replacement record can affect other claims that used the old source.

## Convert and reconcile reference libraries

Use a format-aware reader for BibTeX, CSL-JSON, RIS, NBIB or a reference manager export. Preserve the original. Identify article, conference paper, thesis, book chapter, data, software and preprint types before mapping fields. Inspect nested braces, multiline fields, repeated authors, particles, corporate authors, diacritics, protected capitalization, translated titles, page ranges, article numbers and linked identifiers. Preserve stable keys or provide a key map. Keep raw source fields for distinctions the target format cannot represent.

Deduplicate first by verified identifiers, then compare title, byline, year, venue and sample. Treat suspected matches as candidates. Link versions, conference extensions, translations, correction notices and related datasets separately. Preserve notes and attachments. Reimport a sample of difficult records, reconcile total and distinct item counts, and check a compiled citation against the source. Record unresolved differences before a bulk update.

## Assess who cited a study

When asked for independent citations or influential citing work, identify the exact target version and the unit to count. Separate database totals from unique citing works retrieved, unique works with complete author lists and verified citation passages. State the index, access date, limitations and whether preprint and journal versions were merged.

- For a strict shared-author exclusion, compare the complete bylines of both works, including group members when available. Resolve namesakes and variants with persistent identifiers, original publications and affiliations. A clear shared author excludes the citing work. Incomplete or ambiguous identity evidence stays unresolved. Count each eligible work once, even when it cites several versions of the target.
- Reconcile retrieved unique citing works as confirmed independent, confirmed overlap and unresolved. For a truncated list, report the verified count as a lower bound and leave the total unknown. Institutional or collaboration exclusions need separately stated criteria.
- Read the surrounding sentences and locate the cited reference. Distinguish background, use of a method or data, replication, criticism and comparison. The presence of a reference cannot establish endorsement. For a requested profile, verify public appointments and their dates against authoritative records. Do not attribute a coauthored sentence to a particular person without evidence.

## 1. Reconstruct the citations in the finished manuscript

- Collect citations from the text, figure captions, table notes, appendices and supplements, along with reference lists, main source files and compiled outputs. Determine whether the main text and supplement share numbering and whether the journal requires supplementary references in the main list. Read the official style rules, then compare them with the final pages and actual build.
- For numerical styles, record each work's first appearance and its citation group. Check for gaps, duplicate or missing numbers, incorrect ranges and changes in order caused by floating figures and tables. For author–year styles, check same-year letter suffixes, abbreviations at first and later mentions, institutional authors, shared surnames, secondary citations and translated names. Preserve required original-language and romanized fields.
- In Word, update the library and citation fields in a copy with editable fields. In LaTeX, correct the source keys and bibliography database. Avoid manual renumbering in the PDF or generated bibliography. Recheck all affected citations after deleting a passage, moving a figure, changing journals or adding a reference.

### Rebuild the order of first appearance

1. Read the main document in its actual reading order. In LaTeX, follow the active inputs at the point they occur. Distinguish executable citations from examples, comments, unused branches, verbatim blocks, manual references and entries included without an in-text citation. Identify bibliographies with their own numbering. In Word, inspect fields, endnotes, captions and text boxes. Use the accepted text for the clean copy.
2. For each occurrence record its printed location, key or identifier, displayed label and first appearance. Expand numeric ranges to their individual labels. Within a group, distinguish sorted output from the order of keys in the source. Treat simultaneous first mentions under the venue's rules. Repeated mentions retain the original label.
3. Match occurrence to entry and entry back to occurrence. Find missing keys, duplicate records, one key assigned to different works, gaps and unused entries. Exclude intentionally uncited entries when permitted. For first-appearance styles, compare the sequence of distinct works with the final numbered list and locate the first divergence. Under alphabetical or author–year styles, apply the prescribed sorting and disambiguation instead.
4. Check the active reference databases, generated bibliography, handwritten items and rendered output. A floating caption can appear on an earlier page than its source location. Identify the applicable convention. Repair the cause, rebuild, then verify the first mismatch and the rest of the sequence. Never delete unused entries from a shared library as a side effect.

## 2. Verify the identity and version of each source

1. Build a baseline from the authors' bibliography, an accessible local library or an official export. Locate each source by DOI or another stable identifier. If none is available, search by title, authors, year and venue together. Resolve competing matches using the publication page, proceedings, database version or first page of the work. A close title match alone is insufficient.
2. Verify the title, author order and diacritics, full or standard abbreviated journal name, volume, issue, pages or article number, publication year, identifiers and version. Online and print years can differ. For data, check the publisher, creators, version, time coverage and actual access date. For conference work, verify the official event name, year, format and location. For software and models, check the version actually used.
3. Several indexes may reuse the same metadata. Consult the original publisher and correction notices to distinguish errors, style differences, missing fields and unresolved conflicts. Check for retractions, corrections, expressions of concern, superseded preprints and changes to licenses or data versions. Record which claim each notice affects. A failed lookup cannot establish fabrication. Never replace a record automatically on the basis of a similar title.
4. If the user provides a reference library, read only the entries needed. With authorization and a working connection to a library such as Zotero, save the original values, update verified fields by the existing item key and read back the result. Preserve attachments, notes, tags and collections. Without write access, prepare a list of changes. Avoid creating duplicates or claiming synchronization. Before importing, test whether encoding, item types, institutional authors and key fields survive a round trip.

### Compare a bibliography in bulk

Start from an independent catalog, library export or publication record. Comparing a table to a copy of itself gives no independent evidence. Use a spreadsheet, reference manager or available computation tool. Preserve originals and compare normalized copies.

- Strip an identifier's resolver prefix and surrounding whitespace for matching. Preserve punctuation that belongs to the identifier. Match verified DOI or another stable identifier first. For title matches without an identifier, compare authors, publication details and version before accepting. Keep multiple candidates unresolved.
- Use appropriate public sources when online checks are permitted. Crossref can help match article metadata, DataCite can help identify datasets and OpenAlex can help locate related records. Check the publication itself, including any updates. For local-only work, describe exactly which records were compared. Never send private references, comments, unpublished text or access tokens.
- Compare a field at a time. Normalize harmless spaces and page-range separators. Preserve the order of authors, superscripts in formulas, diacritics and corporate names. Distinguish initial-only names from a different author. Separate article numbers from page numbers, publication years from event years and final versions from advance versions. Keep missing fields separate from conflicts.
- Record one outcome per entry with the source and date. Distinguish matched records, formatting differences, confirmed errors, missing metadata, conflicting versions, notices and unresolved lookups. A lookup limit or service failure leaves that comparison open. Reconcile the sum of mutually exclusive outcomes with the bibliography size. Give the original value, supported correction and supporting link for substantive changes.

A correct title, author list, DOI and year establish which work is being cited. They leave the next question open.

## 3. Assess the evidence at each citation

Identify the smallest proposition at each citation and the source attached to it. Read the original context. Check the population, definitions, conditions, direction of comparison, magnitude and strength of causal language. When several references follow a compound sentence, map each source to the clause it supports. Evidence that a method exists may leave its effectiveness in this population unresolved. Specific numbers require a direct source.

For a [novelty claim](literature.md#test-what-is-new), read the nearest prior method and the nearest application side by side. Check dates and versions before claiming priority. Identify shared cohorts, reused datasets and related preprints so repeated reports of one result do not count as independent corroboration. Cite the predecessor at the point of overlap and state the precise difference the evidence permits. A source that does not mention an approach cannot by itself establish that nobody tried it.

For weak support, first consider correcting the wording, narrowing the claim or moving the citation. When new evidence is necessary, seek the most direct source you can read and check for contrary results as well. If the authors restrict the search to a journal family or time range, report the restriction and any foundational work it may exclude. When no reliable source is available, remove the unsupported assertion, frame it explicitly as a hypothesis or ask the authors for evidence. Retain the source version, exact location and verified link for each judgment.

Count distinct bibliography entries and citation occurrences separately. State which checks covered metadata alone, which included the full text and which reached only an abstract. After changes, inspect the rendered manuscript and relevant supplements again. Use the [reading and verification records](literature.md) when a decision needs to remain traceable.
