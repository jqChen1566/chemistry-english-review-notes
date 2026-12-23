# 化学化工专业英语复习提纲

> 项目编号：01-007 | 状态：已完成 | 目录：`01-007_chemistry-english-review`

按六份课程 PPT 顺序整理的化学化工专业英语复习提纲。正文三编二十三章，覆盖科技英语翻译方法第 1 至 9 章、化学专业词汇与无机命名、第二部分 Unit 1 至 6 共 57 个 Lesson、英文摘要写作与六个物理化学实验；含 33 幅 TikZ 矢量插图、694 处 KaTeX 公式、63 个提示框与附录自测卷。

## 成品文件

| 文件 | 说明 |
|---|---|
| `化学化工专业英语复习提纲.pdf` | XeLaTeX 排版，A4 单栏，144 页，约 2.5 MB；含封面、目录、三编二十三章、附录与 33 幅矢量插图；编译日志 0 错误、0 Overfull hbox、0 缺字 |
| `化学化工专业英语复习提纲.html` | 离线单文件交互页面，约 20.7 MB；25 个正文区块、33 幅内嵌 SVG、694 处 KaTeX 静态渲染公式（0 渲染错误）、63 个提示框；支持目录导航、标题搜索、明暗主题与打印 |

HTML 版不依赖网络与外部 CDN，可直接用浏览器双击打开。

## 内容结构

| 部分 | 内容 |
|---|---|
| 导读 | 课程信息与考核、六份 PPT 与正文对应、内容总览、复习路线、提示框与符号约定 |
| 第一编 科技英语翻译方法（第 1–10 章） | 概论；科技英语构词法；化学专业词汇与无机命名；单词的译法；词类转换；句子成分转换；词序转变；被动语态；后置定语；长句 |
| 第二编 专业文章阅读与翻译（第 11–16 章） | Unit 1 General Chemistry（Lesson 1–15）；Unit 2 Unit Operations（Lesson 16–19）；Unit 3 Surface Active Agents and Detergents（Lesson 20–30）；Unit 4 Cosmetics and Toiletries（Lesson 31–40）；Unit 5 Fragrance and Flavor（Lesson 41–49）；Unit 6 Food Additives（Lesson 51–57） |
| 第三编 科技论文写作（第 17 章） | 英文摘要的作用与组成、五句话框架、撰写技巧、句型库与示例 |
| 第四编 化学实验英语（第 18–23 章） | 二组分合金冷却曲线；最大气泡压力法测表面张力；电导法测乙酸乙酯皂化速率常数；电导法测表面活性剂 CMC；恒温水浴性能测试；粘度法测水溶性高分子相对分子质量 |
| 附录 | 翻译方法速查、词缀与术语总表、阅读单元核心术语、实验公式与数据处理、PPT 页码索引、综合自测卷 |

每章开头标注对应的 PPT 页码范围。翻译方法章按规则、例句与易错点组织；阅读单元按 Lesson 整理 Word Study 与 Sentence Study；实验章按目的、原理与公式、仪器与试剂、步骤、数据记录、数据处理、误差分析、双语表达与自测组织。

## 目录

| 路径 | 用途 |
|---|---|
| `CLAUDE.md` | 项目约定、核心决策与工作指令 |
| `SESSION_LOG.md` | 状态、核心结论、待办与时间线 |
| `README.md` | 本文件：成品说明、内容结构与重建方法 |
| `content/` | 25 个 Markdown 正文源文件（唯一内容源） |
| `figures/src/` | 33 幅 TikZ 插图源文件 |
| `figures/pdf/`、`figures/svg/` | 插图 PDF 与 SVG 成品（由脚本生成） |
| `source_ppt/` | 六份输入 PPT 副本（只读，ASCII 文件名） |
| `source/` | 逐页文本、图片与 `slides.json` |
| `work/convert/` | LibreOffice 转出的六份 PPT PDF 与实验结果文本 |
| `scripts/` | 提取、插图构建、LaTeX/HTML 构建与核验脚本 |
| `latex/` | 主文件、版式、生成的章节片段与编译输出 |
| `tools/` | 本地 KaTeX 渲染器与依赖 |
| `docs/superpowers/` | 设计文档与实施计划 |

## 重新生成

在项目根目录 `D:/project2/01-007_chemistry-english-review` 依次执行：

```bash
python scripts/extract_pptx.py
python scripts/build_figures.py
python scripts/build_latex.py
python scripts/build_html.py
python scripts/check_deliverables.py
```

构建依赖：Python（`python-pptx`、`markdown`、`pypdf`、`Pillow`）、Node.js 与本地 `tools/` 下的 KaTeX、Pandoc 3.8、TeX Live 2025 XeLaTeX、LibreOffice、Poppler `pdftocairo` 与 `pdftotext`。

## 来源与版本

六份输入 PPT 原件位于用户提供的 `化专英` 目录，已以 ASCII 文件名复制到 `source_ppt/`。第一部分与第三部分使用 `main_translation.pptx`（原 `Specialized English-zhuyi2025.pptx`，260 页）；第二部分使用 `part2_reading_2025.pptx`（原 `化学化工专业英语第二、三部分-2025.pptx`，111 页）；`part2_reading_early.pptx`（原 `...-3.pptx`，111 页）为早期版本，与 2025 版差异涉及 28 张幻灯片，仅作核对，不重复进入正文。六个实验来自 `lab_cooling.pptx`（16 页）、`lab_saponification.pptx`（19 页）与 `lab_waterbath.pptx`（18 页）。

三份实验 PPT 内嵌公式与部分表格在原 PPT 文本层不可直接读取，实验章节按转换后的 PDF 文本与标准物理化学关系式整理；PPT 中的明显笔误在正文校勘说明中注明。插图全部为 TikZ 重绘，未直接截取 PPT 图片。

## GitHub 发布范围

GitHub 仓库 `jqChen1566/chemistry-english-review-notes` 只发布自编内容与成品，不包含原始参考资料：

| 发布内容 | 本地保留、不上传 |
|---|---|
| `content/`、`docs/`、`figures/src/`、`figures/pdf/`、`figures/svg/` | `source_ppt/`（六份原始 PPT 副本） |
| `scripts/`、`latex/main.tex`、`latex/preamble.tex` | `source/`（PPT 提取文本、图片与 JSON） |
| `tools/katex_render.js`、`package.json`、`package-lock.json` | `work/`（转换 PDF、实验文本、编译日志与页面预览） |
| 根目录 PDF 与 HTML 成品、项目文档 | `tools/node_modules/`、`latex/chapters/` 与 LaTeX 中间文件 |

克隆仓库后，运行 `cd tools && npm ci` 安装本地 KaTeX，再按“重新生成”一节运行 `build_figures.py`、`build_latex.py`、`build_html.py` 与 `check_deliverables.py`。`extract_pptx.py` 需要本地原始 PPT，只有重新提取课件内容时才需要使用。

## 状态

- 类型：教学资料与排版
- 创建日期：2026-12-23
- 最后活动：2026-12-23
- 状态：已完成
- 下一步：无进行中任务；后续修订按本 README 重新生成并运行核验脚本。
