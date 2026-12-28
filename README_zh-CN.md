# Paper Workflow

[English](README.md) · **简体中文**

面向中英文科研论文的 Codex 技能。你可以从研究问题、初稿、审稿意见或出版校样开始，按当前需要使用。

**1.1.0 版**会对照最接近的已有研究，核实论文的主要贡献由哪些证据支持。结果变化时，还会追查哪些表述和文件需要同步。只想改一句话时，也可以直接要求只给修改稿。

**交流语言和成稿语言可以分开指定。** 你可以直接写中文论文、把中文初稿译成学术英语，也可以用中文讨论修改理由，保留英文正文和回复信。

## 安装

将整个 [paper-workflow 目录](skills/paper-workflow) 复制到个人技能目录 `~/.agents/skills/` 或项目内的 `.agents/skills/`。保留目录结构，确认所选技能目录下存在 `paper-workflow/SKILL.md`。

更新已有安装时，请先保留个人修改，再用新版完整替换旧技能目录，避免合并文件夹后残留旧文件。

## 使用前检查更新

每次使用技能时，助手会先比较本机版本与 [GitHub 主分支](https://github.com/le-temps/Paper_workflow/blob/main/skills/paper-workflow/SKILL.md)中的版本。查询只用固定的公开文件路径，不上传稿件、对话或本地文件。发现新版时会提示两个版本号和项目链接，当前任务仍使用本机版本，不会自动安装或覆盖文件。

指定“跳过更新检查”只会跳过版本查询。指定“只用本地材料”会跳过全部外部查询。无法联网或读不到版本号时，助手会继续处理任务，保留“版本未核实”的状态。如需查看检查结果，直接问“当前版本和 GitHub 版本分别是多少”。检查由助手按需使用当前环境工具完成，没有后台进程。

维护者发布主指令、专题指南或模板的任何更新时，请同步递增技能文件头中的 `metadata.version`，使用三段数字版本号。仅更改仓库说明时无需递增。

## 使用示例

在 `$paper-workflow` 后直接说明任务。涉及多个版本或只希望修改一部分时，写明要处理的版本和范围。

~~~text
$paper-workflow 目前只有研究方向和初步观察。帮我提出两个可以验证的问题，说明各自需要什么证据，再和最接近的已有研究对照，判断新意在哪里。
~~~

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

~~~text
$paper-workflow 这轮修回能提交了吗？分别核对科学证据、期刊要求和实际上传的文件，区分必须改的地方和可选建议。
~~~

## 各环节能做什么

| 阶段 | 重点 |
|---|---|
| [研究与文献](skills/paper-workflow/references/literature.md) | 收窄研究问题，对照相近方法和应用，查找原始出处及相反证据。 |
| [论文写作](skills/paper-workflow/references/write.md)与[双语校改](skills/paper-workflow/references/language.md) | 梳理论证，核对公式和单位。翻译时保留作者语气、术语和结论范围。 |
| [研究设计](skills/paper-workflow/references/study.md)与[真实性核查](skills/paper-workflow/references/integrity.md) | 核查独立样本、各阶段可用的信息、复现条件及结论适用范围。 |
| [结果复算](skills/paper-workflow/references/results.md)与[引用核验](skills/paper-workflow/references/citations.md) | 检查分母、比较口径、文献顺序和每个论断的实际依据。 |
| [图表与排版](skills/paper-workflow/references/figures-layout.md)和[期刊规范](skills/paper-workflow/references/journal.md) | 追溯图中数值的来源，区分期刊硬性要求、适用的报告清单和近期论文的写作惯例。 |
| [同行评审](skills/paper-workflow/references/peer-review.md)与[修回](skills/paper-workflow/references/respond.md) | 从七个角度审阅，分开记录问题的严重程度、作者决定及每轮解决情况。 |
| [投稿与校样](skills/paper-workflow/references/deliver.md) | 核查实际交付包、稿件版本、排版、附件及批注，给出提交判断。 |

## 核查方式与隐私

技能内含主指令、12 份专题指南和 3 份可选的 LaTeX 信件模板。无需安装脚本、专用运行环境或其他技能。可以直接使用现有项目。任务较长时，助手会跟踪重要论断的依据和使用位置，检查证据变化对正文、图表、补充材料和回信的影响。遇到影响实质判断的分歧会先向作者核实，优先使用已有的项目记录。只有获得授权才保存私人笔记。

助手按需使用当前会话中可用的检索、表格、计算、编辑和排版工具。查到文献记录后，还要核读原文才能判断引用是否恰当。报告中的数值和独立复算结果、页面上可见的高亮和可编辑的批注也会分开核对。无法完成的检查会明确列出。

私人稿件、实验数据、评审记录和往来信件请保存在仓库外。要求仅查本地材料时，不进行外部检索。联网核查期刊和文献时只使用公开信息，遵守作者指定的访问范围。涉及重要研究决定和声明的事项由作者确认。

[作者:letemps](https://github.com/le-temps) · [GitHub 主页](https://github.com/le-temps/Paper_workflow)

[MIT 许可](LICENSE)
