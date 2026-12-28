# Paper Workflow

[English](README.md) · **简体中文**

面向中英文科研论文的 Codex 技能。你可以从研究问题、初稿、审稿意见或出版校样开始，按当前需要使用。

**交流语言和成稿语言可以分开指定。** 你可以直接写中文论文、把中文初稿译成学术英语，也可以用中文讨论修改理由，保留英文正文和回复信。

## 安装

将整个 [paper-workflow 目录](skills/paper-workflow) 复制到个人技能目录 `~/.agents/skills/` 或项目内的 `.agents/skills/`。保留目录结构，确认所选技能目录下存在 `paper-workflow/SKILL.md`。

## 使用示例

在 `$paper-workflow` 后直接说明任务。涉及多个版本或只希望修改一部分时，写明要处理的版本和范围。

~~~text
$paper-workflow 根据我的实验结果拟一份中文论文提纲。先核对目标期刊的要求，证据不足以确定的主张请向我核实。
~~~

~~~text
$paper-workflow 把这段中文摘要译成学术英语。保留数值、引用和结论中的不确定性，用中文解释关键改动。
~~~

~~~text
$paper-workflow 审阅全文和图表，先不改文件。指出最有力的质疑，以及足以解决它的最小改动。
~~~

~~~text
$paper-workflow 逐条对照审稿意见、修订稿和回复信，找出漏答、依据不足和页码不符的地方。
~~~

## 各环节能做什么

| 阶段 | 重点 |
|---|---|
| [研究与文献](skills/paper-workflow/references/literature.md) | 明确研究问题，查找原始出处和相反证据。 |
| [论文写作](skills/paper-workflow/references/write.md)与[双语校改](skills/paper-workflow/references/language.md) | 组织论证，逐段修改，核对中英文中的事实与结论范围。 |
| [结果复算](skills/paper-workflow/references/results.md)与[引用核验](skills/paper-workflow/references/citations.md) | 检查分母、比较口径、文献顺序和每个论断的实际依据。 |
| [同行评审](skills/paper-workflow/references/peer-review.md)与[修回](skills/paper-workflow/references/respond.md) | 按明确标准审阅稿件，逐条核对回信承诺的修改是否落实。 |
| [投稿与校样](skills/paper-workflow/references/deliver.md) | 核实目标期刊要求、文件版本、排版、附件与批注。 |

## 可选工具与隐私

随附的批量核查工具需要 Python 3.10 或更高版本。提取 PDF 文字和批注还需 `pypdf` 或 `PyMuPDF`。工具默认输出英文。将环境变量设为 `PAPER_WORKFLOW_LANG=zh`，即可让结果复算、首引顺序、文献记录、复审轮次及位置核对工具显示中文诊断信息。已有的中文记录仍可使用。

[书目比对工具](skills/paper-workflow/scripts/check_sources.py) 默认离线运行。只有指定 `--online` 才会向选定服务查询 DOI。允许联网时，期刊与文献检索会使用公开信息。请将私人稿件、数据、评审记录和核查报告保存在仓库之外。

书目信息相符仍需进一步核读原文，才能判断引文是否支持相应论断。技能会区分作者确认、原始来源核对和实际复算。科学结论、署名与声明由作者最终确认。

[MIT 许可](LICENSE)
