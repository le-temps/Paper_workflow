# Check references against the claims they support

Use the manuscript, bibliography and supplementary files the user specifies. Checking citation order, correcting records, verifying claims and completing a systematic search each require different evidence. When the user asks whether all citations are correct (“全部引用是否正确？”), perform all three checks below and report coverage separately. If you need to locate primary sources first, follow the [literature search guide](literature.md).

## 1. Reconstruct the citations in the finished manuscript

- Collect citations from the text, figure captions, table notes, appendices and supplements, along with reference lists, main source files and compiled outputs. Determine whether the main text and supplement share numbering and whether the journal requires supplementary references in the main list. Read the official style rules, then compare them with the final pages and actual build.
- For numerical styles, record each work's first appearance and its citation group. Check for gaps, duplicate or missing numbers, incorrect ranges and changes in order caused by floating figures and tables. For author–year styles, check same-year letter suffixes, abbreviations at first and later mentions, institutional authors, shared surnames, secondary citations and translated names. Preserve required original-language and romanized fields.
- In Word, update the library and citation fields in a copy with editable fields. In LaTeX, correct the source keys and bibliography database. Avoid manual renumbering in the PDF or generated bibliography. Recheck all affected citations after deleting a passage, moving a figure, changing journals or adding a reference.

The [first-citation checker](../scripts/citation_order.py) reads the main file and recognizable local bibliography declarations by default. Run it from the skill root, replacing `main.tex` with the project file path. This example follows included files and checks a numerical style against the bibliography from the current build.

```sh
python scripts/citation_order.py main.tex --follow-inputs --numeric --bbl main.bbl
```

Use `--numeric` only when numbering must follow first appearance. Use `--follow-inputs` to expand local subfiles in source order. Additional file paths resolve from the main file's directory. To override automatic library discovery, repeat `--bib refs.bib` with each required database. Omit `--bbl` for a handwritten bibliography.

A BibTeX database alone cannot establish typeset order. Inspect the rendered document for macros, conditional compilation, separate bibliographies, automatic sorting, footnotes and changes across build passes. Avoid bulk deletion of records that the checker finds uncited in a shared library.

## 2. Verify the identity and version of each source

1. Build a baseline from the authors' bibliography, an accessible local library or an official export. Locate each source by DOI or another stable identifier. If none is available, search by title, authors, year and venue together. Resolve competing matches using the publication page, proceedings, database version or first page of the work. A close title match alone is insufficient.
2. Verify the title, author order and diacritics, full or standard abbreviated journal name, volume, issue, pages or article number, publication year, identifiers and version. Online and print years can differ. For data, check the publisher, creators, version, time coverage and actual access date. For conference work, verify the official event name, year, format and location. For software and models, check the version actually used.
3. Several indexes may reuse the same metadata. Consult the original publisher and correction notices to distinguish errors, style differences, missing fields and unresolved conflicts. Check for retractions, corrections, expressions of concern, superseded preprints and changes to licenses or data versions. Record which claim each notice affects. A failed lookup cannot establish fabrication. Never replace a record automatically on the basis of a similar title.
4. If the user provides a reference library, read only the entries needed. With authorization and a working connection to a library such as Zotero, save the original values, update verified fields by the existing item key and read back the result. Preserve attachments, notes, tags and collections. Without write access, prepare a list of changes. Avoid creating duplicates or claiming synchronization. Before importing, test whether encoding, item types, institutional authors and key fields survive a round trip.

### Compare metadata in bulk

The [metadata checker](../scripts/check_sources.py) accepts UTF-8 CSV files or arrays of CSL-JSON records. A CSV can use the header `id,doi,title,authors,year,journal,volume,issue,pages,article`. Each row needs a title or DOI. Use a stable, unique `id` where possible. Enter full personal names with given names first and family names last. Separate authors with ASCII semicolons in byline order. Quote CSV fields containing commas. Exclude reviewer quotations and private notes.

Run commands from the skill root with the appropriate project paths. The first example is offline. The other two send DOIs to the named services and require permission for public queries.

```sh
python scripts/check_sources.py references.csv --against catalog.json --report local.json
python scripts/check_sources.py papers.csv --online crossref openalex --report papers-report.json
python scripts/check_sources.py datasets.csv --online datacite --report data-report.json
```

- **Offline comparison.** The default is offline. Repeat `--against` to compare against multiple independent local files. Keep tests offline. Do not transmit identifiers when the user limits the work to local sources, the review is confidential or the identifiers themselves are sensitive.
- **Online comparison.** With `--online`, each selected service receives the relevant DOIs. Consult the service documentation for [Crossref](https://www.crossref.org/documentation/retrieve-metadata/rest-api/), [DataCite](https://support.datacite.org/docs/api-get-doi) and [OpenAlex](https://help.openalex.org/api/). Query records from different registration agencies separately. A missing record in one service does not rule out a match in another.
- **Unresolved records.** Check missing or unusual identifiers manually. Keep service limits, connection failures, conflicting years, author-order differences and retraction flags open for review. Save reports internally under fresh filenames to preserve previous findings.
- **Report fields.** `core-match` means DOI, title, year and authors match after normalization, with no detected differences or notices for that comparison. A field present on only one side appears under `unpaired` and still needs attention. Inspect other statuses individually. Look for initials or reversed name order within individual names and article numbers recorded as page numbers.
- **Exit codes.** `0` means the metadata comparison found no outstanding items, `1` means review is needed and `2` indicates an input or execution error. No exit code can establish that the full text supports a claim.

## 3. Assess the evidence at each citation

Identify the smallest proposition at each citation and the source attached to it. Read the original context. Check the population, definitions, conditions, direction of comparison, magnitude and strength of causal language. When several references follow a compound sentence, map each source to the clause it supports. Evidence that a method exists may leave its effectiveness in this population unresolved. Specific numbers require a direct source.

For weak support, first consider correcting the wording, narrowing the claim or moving the citation. When new evidence is necessary, seek the most direct source you can read and check for contrary results as well. If the authors restrict the search to a journal family or time range, report the restriction and any foundational work it may exclude. When no reliable source is available, remove the unsupported assertion, frame it explicitly as a hypothesis or ask the authors for evidence. Retain the source version, exact location and verified link for each judgment.

Count distinct bibliography entries and citation occurrences separately. State which checks covered metadata alone, which included the full text and which reached only an abstract. After changes, inspect the rendered manuscript and relevant supplements again. Use the [reading and verification records](literature.md) when a decision needs to remain traceable.
