# 化学化工专业英语复习提纲 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 按六份课程 PPT 顺序制作《化学化工专业英语复习提纲》的 LaTeX PDF 与离线单文件 HTML，含 33 幅 TikZ 插图与完整核验脚本。

**Architecture:** 以 `content/` 下 25 个 Markdown 文件为唯一正文源；`scripts/build_figures.py` 将 TikZ 源编译为 PDF/SVG；`scripts/build_latex.py` 经 Pandoc 转 LaTeX 并由 XeLaTeX 编译；`scripts/build_html.py` 生成内嵌 KaTeX 与 SVG 的离线 HTML；`scripts/check_deliverables.py` 检查版本一致性、渲染结果与章节顺序。

**Tech Stack:** Python 3、python-pptx、Pandoc 3.8、XeLaTeX（TeX Live 2025）、TikZ/pgfplots、pdftocairo、pypdf、Node.js 与本地 KaTeX。

**Spec:** `docs/superpowers/specs/2026-12-23-chemistry-english-review-design.md`

## Global Constraints

- 正文只修改 `content/` 下的 Markdown 文件，PDF 与 HTML 由同一正文源生成。
- 六份 PPT 的顺序不可改动；`化学化工专业英语第二、三部分-2025.pptx` 为第二部分正文依据。
- 所有插图来自 `figures/src/*.tex`，不得直接截取 PPT 图片。
- 交付物为根目录的 `化学化工专业英语复习提纲.pdf` 与 `化学化工专业英语复习提纲.html`。
- 会话结束前必须运行 `python scripts/check_deliverables.py` 得到 `ALL_CHECKS_PASSED`，并在 `D:/project2` 根目录执行 `pm.py log` 与 `pm.py check`。

## Review Focus

- 重复的两份 111 页 PPT 若同时写入正文会导致 Unit 1 至 6 重复；正文只采用 2025 版。
- 特殊字符（℃、µS·cm⁻¹、ηsp、Γ、κ）在 LaTeX 与 KaTeX 两侧可能缺字或渲染出错；编译后逐项检查。
- 33 幅 TikZ 图若宽度超出 A4 正文宽度会触发 Overfull hbox；每幅图应控制宽度并使用 `\resizebox` 或节点换行。
- 长表格在 LaTeX 中可能溢出；使用 `longtable` 或 `tabularx`，HTML 中允许横向滚动。
- 六个实验的数据表只能按 PPT 给出列名与计算式，不能编造实验数据。

---

### Task 1: 源 PPT 归档与文本提取

**Files:**
- Create: `source_ppt/` 下六份重命名后的 PPT 副本
- Create: `scripts/extract_pptx.py`
- Create: `source/<短名>/slides.json`、`slides.md`
- Create: `work/convert/` 下 LibreOffice 转出的 PDF

**Interfaces:**
- Consumes: 用户提供的六份 PPT 路径
- Produces: 每份 PPT 的逐页文本 JSON（含页码、段落、表格、图片数量），供正文页码映射与内容核对

- [x] **Step 1:** 将六份 PPT 复制到 `source_ppt/`，使用 ASCII 文件名：`main_translation.pptx`、`part2_reading_2025.pptx`、`part2_reading_early.pptx`、`lab_cooling.pptx`、`lab_saponification.pptx`、`lab_waterbath.pptx`。
- [x] **Step 2:** 编写 `scripts/extract_pptx.py`，用 python-pptx 提取每页文本、表格、图片数量与备注，输出 `source/slides_all.json` 及分文件 `slides.md`。
- [x] **Step 3:** 运行 `python scripts/extract_pptx.py`，核对页数分别为 260、111、111、16、19、18，并输出 2025 版与早期版差异清单 `work/part2_diff.txt`。
- [x] **Step 4:** 使用 `C:\Program Files\LibreOffice\program\soffice.exe --headless --convert-to pdf` 将 2025 版第二部分与三个实验 PPT 转为 PDF 存入 `work/convert/`，用于公式与示意图核对。

### Task 2: 项目骨架与构建管线

**Files:**
- Create: `scripts/build_figures.py`、`scripts/build_latex.py`、`scripts/build_html.py`、`scripts/divs.lua`、`scripts/check_content.py`、`scripts/check_deliverables.py`
- Create: `latex/main.tex`、`latex/preamble.tex`
- Create: `tools/katex_render.js`、`tools/package.json`（复制本地 KaTeX 依赖）

**Interfaces:**
- Consumes: `content/` 下的 Markdown、`figures/src/*.tex`、`figures/pdf/*.pdf`、`figures/svg/*.svg`
- Produces: 根目录 PDF 与 HTML，以及 `work/` 下的编译日志与中间文件

- [x] **Step 1:** 以 01-005 项目的构建脚本为基础改写目标文件名、章节目录、封面与标题；正文文件列表固定为 25 个。
- [x] **Step 2:** 写入覆盖“化学化工专业英语复习提纲”、课程三编、六个实验的 LaTeX 封面与页眉。
- [x] **Step 3:** 准备占位版 `content/00_frontmatter.md` 后运行 `build_latex.py` 与 `build_html.py`，确认空骨架可编译并生成两个临时成品。
- [x] **Step 4:** 编写 `check_deliverables.py`，检查 PDF/HTML 存在、章数、图数、KaTeX 错误与 XeLaTeX 日志。

### Task 3: TikZ 插图

**Files:**
- Create: `figures/src/fig00_roadmap.tex` 至 `figures/src/fig30_viscometer.tex` 共 33 个
- Generate: `figures/pdf/*.pdf`、`figures/svg/*.svg`

**Interfaces:**
- Consumes: `build_figures.py` 中的 standalone 导言区与 `pdftocairo`
- Produces: 33 对 PDF/SVG 插图，文件名与设计文档一致

- [x] **Step 1:** 编写第一编 13 幅图（路线、EST 特点、翻译流程、构词法、词缀、命名、词类转换、成分转换、词序、被动语态、后置定语、长句、摘要结构）。
- [x] **Step 2:** 编写第二编 13 幅图（周期表趋势、原电池、有机官能团、聚合物、滴定、动力学、换热器、干燥曲线、表面活性剂胶束、洗涤剂、乳状液、香料分离、食品添加剂）。
- [x] **Step 3:** 编写第三编 7 幅图（冷却曲线、最大气泡装置、Gibbs 吸附外推、皂化动力学、CMC 曲线、水浴控温、乌氏粘度计）。
- [x] **Step 4:** 运行 `python scripts/build_figures.py`，核对 33 个 PDF 与 33 个 SVG 均生成且无 XeLaTeX 错误。

### Task 4: 第一编正文

**Files:**
- Create: `content/00_frontmatter.md`、`content/01_ch01.md` 至 `content/10_ch10.md`

**Interfaces:**
- Consumes: `source/main_translation.pptx` 的逐页文本与 PDF 页面
- Produces: 导读、第 1 至 10 章 Markdown，覆盖 PPT 第 1 至 252 页

- [x] **Step 1:** 编写导读，含课程简介、成绩构成、内容总览、六份 PPT 清单、使用方式与符号约定。
- [x] **Step 2:** 编写第 1 至 2 章（概论、构词法）与第 3 章化学专业词汇及无机命名，页码标记为 PPT 7–93。
- [x] **Step 3:** 编写第 4 至 7 章（单词、词类转换、句子成分转换、词序转变），页码标记为 PPT 94–185。
- [x] **Step 4:** 编写第 8 至 10 章（被动语态、后置定语、长句）与第三部分摘要写作，页码标记为 PPT 186–260。
- [x] **Step 5:** 核对每章开头的 PPT 页码范围与 `slides_all.json` 一致，确认第 1 至 9 章标题未遗漏。

### Task 5: 第二编正文

**Files:**
- Create: `content/11_unit1.md` 至 `content/16_unit6.md`、`content/17_writing.md`

**Interfaces:**
- Consumes: `source/part2_reading_2025` 逐页文本
- Produces: Unit 1 至 6 的 Lesson 级整理，覆盖全部 111 页

- [x] **Step 1:** 编写 Unit 1 General Chemistry（Lesson 1–15）。
- [x] **Step 2:** 编写 Unit 2 Unit Operations（Lesson 16–19）与 Unit 3 Surface Active Agents and Detergents（Lesson 20–30）。
- [x] **Step 3:** 编写 Unit 4 Cosmetics and Toiletries（Lesson 31–40）。
- [x] **Step 4:** 编写 Unit 5 Fragrance and Flavor（Lesson 41–49）与 Unit 6 Food Additives（Lesson 51–57）。
- [x] **Step 5:** 逐页核对 111 张幻灯片所属 Lesson，确认 Word Study 关键词与 Sentence Study 例句全部有对应条目。

### Task 6: 第三编实验与附录

**Files:**
- Create: `content/18_exp1_cooling.md` 至 `content/23_exp6_viscosity.md`、`content/24_appendix.md`

**Interfaces:**
- Consumes: 三个实验 PPT 的逐页文本与转换 PDF
- Produces: 六个实验章与附录

- [x] **Step 1:** 编写实验一、二（冷却曲线、最大气泡压力法），核对公式 ΔPmax、Gibbs 吸附与分子截面积。
- [x] **Step 2:** 编写实验三、四（皂化速率常数、CMC），核对二级反应积分式、电导线性化与 κ-c 转折点。
- [x] **Step 3:** 编写实验五、六（恒温水浴、粘度法），核对灵敏度曲线、ηr、ηsp、ηsp/C、ln ηr/C 与 Mark–Houwink 方程。
- [x] **Step 4:** 编写附录，含术语总表、构词词缀、翻译句型、实验公式、PPT 页码索引与自测参考答案。

### Task 7: 编译、核验与会话收尾

**Files:**
- Generate: `化学化工专业英语复习提纲.pdf`、`化学化工专业英语复习提纲.html`
- Modify: `README.md`、`CLAUDE.md`、`SESSION_LOG.md`、`docs/`

**Interfaces:**
- Consumes: 正文、插图与构建脚本
- Produces: 可交付成品与可复现说明

- [x] **Step 1:** 运行 `python scripts/build_figures.py`、`python scripts/build_latex.py`、`python scripts/build_html.py`，根据日志修复所有错误、Overfull hbox、缺字与 KaTeX 错误。
- [x] **Step 2:** 运行 `python scripts/check_deliverables.py`，确认输出 `ALL_CHECKS_PASSED`；记录 PDF 页数、HTML 大小、图数与公式数。
- [x] **Step 3:** 补全 `CLAUDE.md` 核心决策、`README.md` 内容结构与重建命令、`SESSION_LOG.md` 核心结论与时间线。
- [x] **Step 4:** 在 `D:/project2` 运行 `python 00-000_索引/scripts/pm.py log 01-007 --summary "..." --next "..." --status 已完成` 与 `python 00-000_索引/scripts/pm.py check`，确认退出码为 0。
