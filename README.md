# Paper Workflow

面向中英文科研论文的 Codex 技能。可以从选题、初稿、同行评审、返修或出版校样中的任意一步开始。

## 安装

将 [paper-workflow](skills/paper-workflow) 整个目录放入个人技能目录 `~/.agents/skills/` 或项目的 `.agents/skills/`。保留目录结构，确保 `paper-workflow/SKILL.md` 可见。

## 使用

~~~text
$paper-workflow 根据我的材料拟一份论文提纲。先查目标期刊的作者指南和模板，证据不足时问我。
$paper-workflow 只评审全文和图表，指出最影响结论的问题、具体位置和改法，暂不修改。
$paper-workflow 按原始意见逐项对照修订稿和回复信，标出漏答、证据不足与错误页码。
~~~

技能会区分作者确认、原文支持、实际复算和仍待核实的内容。需要批量检查时可使用随附的 Python 3.10+ 工具。PDF 文字与批注提取需要 `pypdf` 或 `PyMuPDF`。书目比对脚本默认离线，只在指定 `--online` 时向选定服务查询 DOI。

请将实际稿件、数据、评审记录和核查报告保存在自己的研究目录。提交前由作者核实科学结论、作者信息和声明。

[MIT 许可](LICENSE)
