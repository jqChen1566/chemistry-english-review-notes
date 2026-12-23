# 化学化工专业英语复习提纲 项目指南

> 项目编号：01-007 | 目录：`D:/project2/01-007_chemistry-english-review` | 最后更新：2026-12-23
> 本文件是项目的单一入口。新会话先读本文件，再读 `SESSION_LOG.md` 与 `README.md`。

## 项目目标

按六份课程 PPT 的顺序整理化学化工专业英语复习提纲，覆盖科技英语翻译方法第 1 至 9 章、化学专业词汇与无机命名、第二部分 Unit 1 至 6 共 57 个 Lesson、英文摘要写作与六个物理化学实验，产出图文并茂的 LaTeX PDF 与离线单文件 HTML。

## 核心决策（不可推翻，除非用户明确要求）

| 决策 | 内容 |
|---|---|
| 来源与顺序 | 以 `source_ppt/` 六份 PPT 为准。正文顺序为：导读 → 第一编翻译方法（PPT 第 7–252 页，保留第 61–93 页化学专业词汇与命名）→ 第二编专业文章阅读与翻译（Unit 1–6，Lesson 1–57）→ 第三编英文摘要写作（PPT 第 253–260 页）→ 第四编六个实验（冷却与表面张力、皂化与 CMC、水浴与粘度法）→ 附录。 |
| 重复版本 | `part2_reading_early.pptx` 与 `part2_reading_2025.pptx` 同为 111 页，2025 版修订了 28 张幻灯片；正文只采用 2025 版，早期版仅用于 `work/part2_diff.txt` 差异核对。 |
| 正文体例 | 第 1–10 章按 PPT 页码标注，含核心规则、分类表、例句、易错提醒与自测；第 11–16 章按 Lesson 整理 Word Study 与 Sentence Study；第 17 章按摘要结构、技巧、句型库与示例组织；第 18–23 章按目的、原理公式、仪器、步骤、数据表、数据处理、误差与双语表达组织；第 24 文件为附录。 |
| 单一源文件 | `content/` 下 25 个 Markdown 文件为唯一内容源（`00_frontmatter.md`、`01_ch01.md`–`10_ch10.md`、`11_unit1.md`–`16_unit6.md`、`17_writing.md`、`18_exp1_cooling.md`–`23_exp6_viscosity.md`、`24_appendix.md`）；PDF 与 HTML 由同一批正文生成。提示框采用 `::: {.类名 title="标题"}` 语法。 |
| 插图规范 | 33 幅插图均为 TikZ 源码（`figures/src/fig*.tex`），由 `scripts/build_figures.py` 用 XeLaTeX 编译为 PDF，并经 `pdftocairo -svg` 转为 SVG；未直接截取 PPT 图片。 |
| LaTeX 版 | Pandoc + `scripts/divs.lua` 转为 LaTeX 片段，XeLaTeX 使用 `fontset=windows` 编译两遍；ctexbook A4 单栏，144 页，章号连续（第 1–23 章），带目录、彩色提示框、矢量插图与页眉；要求日志无 `!` 错误、无 Overfull hbox、无 Missing character。 |
| HTML 版 | 离线单文件页面，约 20.7 MB；25 个正文区块，694 处 KaTeX 公式由本地 `tools/` 静态预渲染并内嵌字体与 CSS；33 幅 SVG 以 base64 内嵌；支持目录导航、标题搜索、明暗主题与打印。 |
| 交付范围 | 项目根目录交付 `化学化工专业英语复习提纲.pdf` 与 `化学化工专业英语复习提纲.html`；保留 Markdown、TikZ、构建与核验脚本。 |
| 编译核验 | 改稿后依次运行 `python scripts/build_figures.py`、`python scripts/build_latex.py`、`python scripts/build_html.py`、`python scripts/check_deliverables.py`，最后输出 `ALL_CHECKS_PASSED`。 |

## 目录与入口

| 路径 | 用途 |
|---|---|
| `CLAUDE.md` | 项目约定、核心决策与工作指令 |
| `SESSION_LOG.md` | 当前状态、核心结论、待办与时间线 |
| `README.md` | 项目说明、成品清单、内容结构与重新生成方法 |
| `content/` | 25 个 Markdown 正文源文件 |
| `figures/src/` | 33 个 TikZ 插图源文件 |
| `figures/pdf/`、`figures/svg/` | 插图 PDF 与 SVG 成品（由脚本生成） |
| `source_ppt/` | 六份输入 PPT 副本（只读） |
| `source/` | 六份 PPT 的逐页文本、提取图片与 `slides.json` |
| `work/convert/` | LibreOffice 转换得到的 PPT PDF 与实验文本 |
| `scripts/` | PPT 提取、插图构建、LaTeX/HTML 构建与核验脚本 |
| `latex/` | `main.tex`、`preamble.tex`、生成的章节片段与编译输出 |
| `tools/` | 本地 KaTeX 渲染器与依赖 |
| `docs/superpowers/` | 设计文档与实施计划 |

## 给 Agent 的工作指令

1. 先读本文件、`SESSION_LOG.md` 与 `README.md`；修改正文时只改 `content/`。
2. 新增或修改插图时编辑 `figures/src/*.tex`，运行 `python scripts/build_figures.py [名称]`，再重建 PDF 与 HTML。
3. 修改正文后按 `README.md` 的顺序重跑构建与 `python scripts/check_deliverables.py`，确认输出 `ALL_CHECKS_PASSED`。
4. 引用的 PPT 例句与译文须与 `source/part2_reading_2025/`、`source/main_translation/` 或转换文本核对；补充课件以外的延伸内容应注明来源或说明为延伸。
5. 实验数据表只保留列名、单位与计算式，不得编造原始实验数据；公式推导须标明单位与适用条件。
6. 会话结束在 `D:/project2` 根目录运行：
   `python 00-000_索引/scripts/pm.py log 01-007 --summary "<本次完成事项>" --next "<下个会话第一任务>" --status 已完成`
   并运行 `python 00-000_索引/scripts/pm.py check` 确认退出码为 0。

## 快速启动

```bash
cd /d D:/project2/01-007_chemistry-english-review
python scripts/check_deliverables.py
```

完整重建命令见 `README.md` 的“重新生成”一节。
