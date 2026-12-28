# Paper Workflow

**English** · [简体中文](README_zh-CN.md)

A Codex skill for writing, reviewing and revising research papers in English and Chinese. Start with a research question, a draft, a reviewer report or a publisher's proof.

Choose the language of the conversation and the language of the manuscript independently. You can draft directly in Chinese, translate a Chinese paper into academic English, or discuss edits in Chinese while keeping the paper and correspondence in English.

## Install

Copy the entire [paper-workflow directory](skills/paper-workflow) into `~/.agents/skills/` for personal use or `.agents/skills/` in a project. Keep the directory structure intact. The entry point should be `paper-workflow/SKILL.md` inside the chosen skills directory.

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
| [Results](skills/paper-workflow/references/results.md) and [citations](skills/paper-workflow/references/citations.md) | Check denominators, comparisons, reference order and the evidence behind each claim. |
| [Peer review](skills/paper-workflow/references/peer-review.md) and [revision](skills/paper-workflow/references/respond.md) | Assess a draft against explicit criteria and verify the changes promised in each reply. |
| [Submission and proofs](skills/paper-workflow/references/deliver.md) | Check the target journal's requirements, file versions, layout, attachments and annotations. |

## Optional tools and privacy

The bundled checks use Python 3.10 or later. PDF text and annotation checks also need `pypdf` or `PyMuPDF`. The tools default to English. Set `PAPER_WORKFLOW_LANG=zh` for Chinese diagnostic messages in the calculation, citation-order, source-note, review-round and location tools. Existing Chinese records remain usable.

The [bibliography checker](skills/paper-workflow/scripts/check_sources.py) works offline by default. Only `--online` sends DOI identifiers to the selected services. Journal and literature searches use public information when online research is allowed. Keep private drafts, data, reviews and reports outside this repository.

A metadata match cannot establish that a citation supports a claim. The skill distinguishes author confirmation, source checks and recalculation. Authors retain responsibility for scientific conclusions, authorship and disclosures.

[MIT License](LICENSE)
