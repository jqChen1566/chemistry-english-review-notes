# 化学化工专业英语复习提纲设计

## 目标与用途

面向化学化工专业英语课程期末复习，按六份课程 PPT 的原有顺序整理一份可打印、可检索、图文并茂的复习提纲。提纲保留 PPT 的章节与单元次序，把词汇、构词规则、翻译方法、例句、实验原理与数据处理组织成可逐项复习的知识块。

## 范围与顺序

1. 导读：课程简介、考核构成、PPT 来源、使用方法、复习路线与符号约定。
2. 第一编 科技英语翻译方法：PPT 第 1 至 252 页，按原顺序覆盖第 1 章概论、第 2 章构词法、第 61 至 93 页化学专业词汇与无机命名、第 3 章单词、第 4 章词类转换、第 5 章句子成分转换、第 6 章词序转变、第 7 章被动语态、第 8 章后置定语、第 9 章长句。
3. 第二编 专业文章阅读与翻译：采用 `化学化工专业英语第二、三部分-2025.pptx`，按 Unit 1 至 6、Lesson 1 至 57 的原顺序编排；`化学化工专业英语第二、三部分-3.pptx` 为同页数早期版本，只用于差异核对，正文以 2025 版为准。
4. 第三编 科技论文写作：覆盖 `Specialized English-zhuyi2025.pptx` 第 253 至 260 页的英文摘要写作。
5. 第四编 化学实验英语：按三个实验 PPT 的文件与页内顺序编排六个实验：二组分合金冷却曲线、最大气泡压力法测表面张力、电导法测乙酸乙酯皂化速率常数、电导法测表面活性剂 CMC、恒温水浴性能测试、粘度法测水溶性高分子相对分子质量。
6. 附录：术语总表、构词词缀、翻译句型、实验公式与数据处理、PPT 页码索引、自测参考答案。

## 内容体例

- 各章开头列出 PPT 页码范围与本章复习目标，正文分小节整理规则、分类表、术语表、例句对照与易错提醒。
- 翻译方法章设置“规则要点 + 例句对照 + 句法说明 + 易错提醒 + 本章自测”五类内容；例句保留 PPT 的英文与译文，必要的句法说明采用独立标记。
- 阅读单元以 Lesson 为最小单位，逐项整理 Word Study 术语与 Sentence Study 英文句子、译文和阅读要点；跨 Lesson 合并的 PPT 页按原标题保留。
- 实验章按“实验目的、原理与公式、仪器与试剂、步骤、数据记录表、数据处理、误差与安全、双语表达”统一组织。
- 提示框沿用 `::: {.类名 title="标题"}` 语法，类名限定为 `keypoints`、`formula`、`method`、`example`、`caution`、`note`。

## 单一内容源

`content/` 下的 Markdown 文件是唯一正文源，PDF 与 HTML 均由同一批文件生成。每个文件对应一个章节或一个附录，编号与文件名固定为 `00_frontmatter.md`、`01_ch01.md` 至 `10_ch10.md`、`11_unit1.md` 至 `16_unit6.md`、`17_writing.md`、`18_exp1_cooling.md` 至 `23_exp6_viscosity.md`、`24_appendix.md`。

## 插图

插图全部由 `figures/src/*.tex` 的 TikZ 源码重新绘制，经 XeLaTeX 编译为 PDF 供 LaTeX 嵌入，并经 `pdftocairo -svg` 转为 SVG 供 HTML 内嵌。计划插图 33 幅：

| 编号 | 文件名 | 内容 |
|---|---|---|
| 1 | `fig00_roadmap` | 课程三部分与六个实验的复习路线 |
| 2 | `fig01_est_landscape` | 科技英语四多、词汇特点与翻译标准 |
| 3 | `fig01_translation_process` | 理解、表达、校对三阶段流程 |
| 4 | `fig02_word_formation` | 转化、派生、合成、压缩、混成、符号、字母象形七类构词法 |
| 5 | `fig02_chemistry_affixes` | 烃类、含氧衍生物与常见词尾词根 |
| 6 | `fig03_nomenclature_flow` | 二元化合物、含氧酸、含氧酸根与盐的命名路线 |
| 7 | `fig04_pos_conversion` | 名词、动词、形容词、副词、介词的转译关系 |
| 8 | `fig05_component_conversion` | 主语、谓语、宾语、表语、定语、状语的转换关系 |
| 9 | `fig06_word_order` | 后置定语前移与状语、宾语词序调整 |
| 10 | `fig07_passive_flow` | 被动语态保留被动、转为主动、无主语句等路径 |
| 11 | `fig08_postmodifier` | 介词短语、形容词、非限定动词、定语从句四类后置定语 |
| 12 | `fig09_long_sentence` | 长句拆分、主干识别、顺译倒译分译流程 |
| 13 | `fig10_abstract_structure` | 摘要目的、方法、结果、结论与关键词结构 |
| 14 | `fig11_periodic_trends` | 周期表原子半径、电离能、电负性与金属性趋势 |
| 15 | `fig12_redox_cell` | 原电池、半反应、电极电势与歧化反应关系 |
| 16 | `fig13_organic_map` | 烷烃、烯烃、醇、醛酮、羧酸、酯的命名与转化 |
| 17 | `fig14_polymer_architectures` | 线形、支化、交联与网状聚合物 |
| 18 | `fig15_titration` | 滴定装置、基准物质与浓度计算流程 |
| 19 | `fig16_kinetics_orders` | 零级、一级、二级反应的线性作图 |
| 20 | `fig17_heat_exchanger` | 并流与逆流换热温度分布 |
| 21 | `fig18_drying_curve` | 恒速干燥与降速干燥阶段曲线 |
| 22 | `fig19_surfactant_micelle` | 表面活性剂结构、CMC 与胶束形成 |
| 23 | `fig20_detergent_action` | 助洗剂螯合、沉淀与去污过程 |
| 24 | `fig21_emulsion_types` | 水包油、油包水与乳化剂取向 |
| 25 | `fig22_fragrance_isolation` | 水蒸气蒸馏与香料分离流程 |
| 26 | `fig23_food_additives` | 食品添加剂功能分类与协同作用 |
| 27 | `fig24_cooling_curve` | 二元合金冷却曲线与 Bi-Sn 相图 |
| 28 | `fig25_bubble_apparatus` | 最大气泡压力法装置 |
| 29 | `fig26_gibbs_adsorption` | σ-c 切线、Γ-c 与 c/Γ-c 外推 |
| 30 | `fig27_saponification_plot` | 二级反应积分式与电导线性化作图 |
| 31 | `fig28_cmc_curve` | 电导率-浓度曲线转折点与 CMC |
| 32 | `fig29_waterbath_control` | 继电器控温框图与灵敏度曲线 |
| 33 | `fig30_viscometer` | 乌氏粘度计与稀释外推作图 |

## 版式与交互

- LaTeX 版使用 ctexbook A4 单栏、Pandoc 转换、XeLaTeX 编译，章号连续，目录、书签、彩色提示框与矢量插图齐全。
- HTML 版为单文件离线页面，公式由本地 KaTeX 静态预渲染并内嵌字体与 CSS，SVG 插图以 base64 内嵌，支持目录、标题搜索、自测检查表、明暗主题与打印。
- 根目录交付 `化学化工专业英语复习提纲.pdf` 与 `化学化工专业英语复习提纲.html`。

## 核验标准

- XeLaTeX 日志无错误、无 Overfull hbox、无 Missing character、无未解析引用。
- HTML 无 KaTeX 渲染错误，33 幅插图全部内嵌，章节顺序与 PPT 顺序一致。
- PDF 文本抽取确认 23 章与附录齐全，关键章节标题按顺序出现。
- `scripts/check_deliverables.py` 输出 `ALL_CHECKS_PASSED`。
