# Paper Workflow

[English](README.md) · **简体中文**

面向中英文科研论文的 Codex 技能。你可以从研究问题、初稿、审稿意见或出版校样开始，按当前需要使用。

**交流语言和成稿语言可以分开指定。** 你可以直接写中文论文、把中文初稿译成学术英语，也可以用中文讨论修改理由，保留英文正文和回复信。

## 安装

将整个 [paper-workflow 目录](skills/paper-workflow) 复制到个人技能目录 `~/.agents/skills/` 或项目内的 `.agents/skills/`。保留目录结构，确认所选技能目录下存在 `paper-workflow/SKILL.md`。

更新已有安装时，请先保留个人修改，再用新版完整替换旧技能目录，避免合并文件夹后残留旧文件。

## 使用前检查更新

每次使用技能时，助手会先比较本机版本与 [GitHub 主分支](https://github.com/le-temps/Paper_workflow/blob/main/skills/paper-workflow/SKILL.md)中的版本。查询只用固定的公开文件路径，不上传稿件、对话或本地文件。发现新版时会提示两个版本号和项目链接，当前任务仍使用本机版本，不会自动安装或覆盖文件。

你可以指定“跳过更新检查”或“只用本地材料”。无法联网或读不到版本号时，助手会继续处理任务，保留“版本未核实”的状态。如需查看检查结果，直接问“当前版本和 GitHub 版本分别是多少”。检查由助手按需使用当前环境工具完成，没有后台进程。

维护者发布主指令、专题指南或模板的任何更新时，请同步递增技能文件头中的 `metadata.version`，使用三段数字版本号。仅更改仓库说明时无需递增。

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
| [研究设计](skills/paper-workflow/references/study.md)与[真实性核查](skills/paper-workflow/references/integrity.md) | 核查实验记录、独立样本、复现条件、数据可用性与声明。 |
| [结果复算](skills/paper-workflow/references/results.md)与[引用核验](skills/paper-workflow/references/citations.md) | 检查分母、比较口径、文献顺序和每个论断的实际依据。 |
| [图表与排版](skills/paper-workflow/references/figures-layout.md)和[期刊规范](skills/paper-workflow/references/journal.md) | 追溯图中数据，检查最终尺寸，核对期刊官方模板。 |
| [同行评审](skills/paper-workflow/references/peer-review.md)与[修回](skills/paper-workflow/references/respond.md) | 按明确标准审阅稿件，逐条核对回信承诺的修改是否落实。 |
| [投稿与校样](skills/paper-workflow/references/deliver.md) | 核实目标期刊要求、文件版本、排版、附件与批注。 |

## 核查方式与隐私

技能内含主指令、12 份专题指南和 3 份可选的 LaTeX 信件模板。无需安装脚本、专用运行环境或其他技能。可以直接使用现有项目。任务较长时，助手会跟踪重要论断的依据和使用位置，检查证据变化对正文、图表、补充材料和回信的影响。

助手按需使用当前会话中可用的检索、表格、计算、编辑和排版工具。查到文献记录后，还要核读原文才能判断引用是否恰当。报告中的数值和独立复算结果、页面上可见的高亮和可编辑的批注也会分开核对。无法完成的检查会明确列出。

私人稿件、实验数据、评审记录和往来信件请保存在仓库外。要求仅查本地材料时，不进行外部检索。联网核查期刊和文献时只使用公开信息，遵守作者指定的访问范围。涉及重要研究决定和声明的事项由作者确认。

[作者:letemps](https://github.com/le-temps) · [GitHub 主页](https://github.com/le-temps/Paper_workflow)

[MIT 许可](LICENSE)
