# Paper Workflow

**English** · [简体中文](README_zh-CN.md)

A Codex skill for writing, reviewing and revising research papers in English and Chinese. Start with a research question, a draft, a reviewer report or a publisher's proof.

Choose the language of the conversation and the language of the manuscript independently. You can draft directly in Chinese, translate a Chinese paper into academic English, or discuss edits in Chinese while keeping the paper and correspondence in English.

## Install

Copy the entire [paper-workflow directory](skills/paper-workflow) into `~/.agents/skills/` for personal use or `.agents/skills/` in a project. Keep the directory structure intact. The entry point should be `paper-workflow/SKILL.md` inside the chosen skills directory.

To update an existing installation, replace the old skill folder with a fresh copy after preserving any local edits. Merging the folders can leave retired files behind.

## Update checks

At the start of each request, the skill asks the assistant to compare the installed version with the public version on [main](https://github.com/le-temps/Paper_workflow/blob/main/skills/paper-workflow/SKILL.md). The lookup uses only the public file path. If an update is available, the assistant shows both versions and continues with the installed copy. It never installs an update on its own.

For offline work, ask to skip the update check or use only local materials. Without access, the version remains unverified and the task continues. Ask for the version status if you want to see the result. This check runs through the assistant's available tools. There is no background process.

For maintainers, increment `metadata.version` in the skill header with every published change to its instructions, guides or templates, including changes confined to a guide. Use three numeric components. README-only edits do not require a bump.

## Try it

Use `$paper-workflow` followed by your request. Specify the manuscript version and the scope of edits when they matter.

~~~text
$paper-workflow Turn my results into a paper outline. Check the target journal's instructions and ask me about any claims the evidence cannot settle.
~~~

~~~text
$paper-workflow Translate this Chinese abstract into academic English. Preserve the numbers, citations and uncertainty. Explain important edits in Chinese.
~~~

~~~text
$paper-workflow Review the paper and figures without changing any files. Identify the strongest objection and the smallest change that would address it.
~~~

~~~text
$paper-workflow Compare the revised manuscript and response letter against every original comment. Flag missing answers, unsupported claims and incorrect page references.
~~~

## What it checks

| Stage | What to expect |
|---|---|
| [Research](skills/paper-workflow/references/literature.md) | Establish the question, inspect primary sources and identify conflicting evidence. |
| [Writing](skills/paper-workflow/references/write.md) and [translation](skills/paper-workflow/references/language.md) | Organize the argument, revise paragraphs and preserve claims across languages. |
| [Study design](skills/paper-workflow/references/study.md) and [integrity](skills/paper-workflow/references/integrity.md) | Examine study records, independent units, reproducibility, data access and disclosures. |
| [Results](skills/paper-workflow/references/results.md) and [citations](skills/paper-workflow/references/citations.md) | Check denominators, comparisons, reference order and the evidence behind each claim. |
| [Figures](skills/paper-workflow/references/figures-layout.md) and [journal requirements](skills/paper-workflow/references/journal.md) | Trace panels to source data, check publication size and verify venue templates. |
| [Peer review](skills/paper-workflow/references/peer-review.md) and [revision](skills/paper-workflow/references/respond.md) | Assess a draft against explicit criteria and verify the changes promised in each reply. |
| [Submission and proofs](skills/paper-workflow/references/deliver.md) | Check the target journal's requirements, file versions, layout, attachments and annotations. |

## How the checks work

The skill contains instructions, 12 focused guides and three optional LaTeX letter templates. No scripts, separate runtime or companion skills are required. You can use your existing project directly. For a large job, the assistant tracks which records support each claim and which passages, figures, supplements and responses depend on it.

The assistant uses the search, spreadsheet, calculation, editing and rendering tools available in the current session. It distinguishes a metadata match from a verified citation, a reported number from a recalculation and visible highlighting from an editable annotation. If a check cannot be completed, it identifies the specific gap.

Keep private drafts, data, review reports and correspondence outside this repository. A local-only request stays local. For journal and literature searches, use public information and respect the author's access limits. Authors confirm material research decisions and disclosures.

[Author: letemps](https://github.com/le-temps) · [Project home](https://github.com/le-temps/Paper_workflow)

[MIT License](LICENSE)
