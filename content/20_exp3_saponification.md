# 第20章 实验三 电导法测乙酸乙酯皂化速率常数

> PPT 页码：`lab_saponification.pptx` 第 1–10 页。英文标题：Determination of Rate Constant of Saponification of Ethyl Acetate by Conductivity Method。

## 20.1 实验目的

1. 了解 DDS-11A 电导率仪的结构并掌握其使用方法。
2. 掌握用电导法研究化学反应动力学的原理与动力学规律。
3. 掌握二级反应的特征，学会用图解法求二级反应的速率常数。

## 20.2 实验原理

乙酸乙酯皂化反应为二级反应：

$$\mathrm{CH_3COOC_2H_5+NaOH\rightarrow CH_3COONa+C_2H_5OH}$$

以 OH$^-$ 表示：

$$\mathrm{CH_3COOC_2H_5+OH^-\rightarrow CH_3COO^-+C_2H_5OH}$$

两反应物初始浓度相同，设为 $c$。反应进行到 $t$ 时，产物浓度为 $x$，反应物浓度为 $c-x$：

| 时间 | CH$_3$COOC$_2$H$_5$ | OH$^-$ | CH$_3$COO$^-$ | C$_2$H$_5$OH |
|---|---:|---:|---:|---:|
| $t=0$ | $c$ | $c$ | 0 | 0 |
| $t=t$ | $c-x$ | $c-x$ | $x$ | $x$ |
| $t\rightarrow\infty$ | $\rightarrow0$ | $\rightarrow0$ | $\rightarrow c$ | $\rightarrow c$ |

速率方程与积分式：

$$\frac{dx}{dt}=k(c-x)^2\qquad\Rightarrow\qquad kt=\frac{x}{c(c-x)}$$

溶液电导随反应进行而变化。以 $G_0$、$G_\infty$、$G_t$ 分别表示反应开始、终态与 $t$ 时刻的电导，$\beta$ 为比例常数：

$$x=\beta(G_0-G_t),\qquad c=\beta(G_0-G_\infty)$$

代入积分式：

$$ckt=\frac{G_0-G_t}{G_t-G_\infty}$$

以 $R_t$ 对 $t$ 作图，应得到一条通过原点的直线，斜率等于 $ck$。当 $c=0.010\ \mathrm{mol\,L^{-1}}$ 时，$k=\text{slope}/c$，单位为 $\mathrm{min^{-1}\,mol^{-1}\,L}$。

::: {.formula title="电导变化的化学原因"}
OH$^-$ 的摩尔电导率远大于 CH$_3$COO$^-$。反应进行时，OH$^-$ 被 CH$_3$COO$^-$ 取代，溶液电导 $G_t$ 随时间下降；$G_0$ 对应初始 NaOH 溶液，$G_\infty$ 对应终态 CH$_3$COONa 溶液。由于稀释、温度与离子强度都会影响电导，反应物与终态溶液必须在与反应相同总稀释度和温度下测量。
:::

![图 20-1 二级反应电导线性化作图与实验关系](figures/svg/fig27_saponification_plot.svg)

## 20.3 仪器与试剂

| 仪器与试剂 | 英文 | 数量或规格 |
|---|---|---|
| 恒温水浴 | constant-temperature bath | 1 套 |
| DDS-11A 电导率仪 | DDS-11A conductivity meter | 1 套 |
| 移液管 | pipette | 25 mL，3 支 |
| 移液管架 | pipette rack | 1 个 |
| 锥形瓶 | conical flask | 100 mL，4 个 |
| 烧杯 | beaker | 200 mL 1 个；100 mL 3 个 |
| 洗瓶、洗耳球、滤纸条 | wash bottle, suction bulbs, filter paper strips | 适量 |
| NaOH 溶液 | NaOH solution | 0.020 mol L$^{-1}$ |
| 乙酸乙酯溶液 | ethyl acetate solution | 0.020 mol L$^{-1}$ |
| 乙酸钠溶液 | CH$_3$COONa solution | 0.010 mol L$^{-1}$ |
| 蒸馏水 | distilled water | 适量 |

## 20.4 实验步骤

### 20.4.1 仪器预热

1. 打开恒温水浴，调至实验温度 40 $^\circ$C。
2. 打开电导率仪，预热。

### 20.4.2 测定初始电导 G0

在 A 瓶中加入 25.00 mL 0.020 mol/L NaOH 溶液，再加入 25.00 mL 水稀释；将 A 瓶置于恒温水浴恒温约 10 min。用蒸馏水轻轻冲洗铂黑电极，用滤纸轻轻吸干后插入 A 瓶，测电导，读数三次取平均值，记为 $G_0$。

### 20.4.3 测定终态电导

在 B 瓶中加入约 50 mL 0.010 mol/L CH$_3$COONa 溶液，测量方法同 $G_0$，读数三次取平均值，记为 $G_\infty$。

### 20.4.4 测定 t 时刻电导

用移液管向 C 瓶加入 25.0 mL 0.020 mol/L NaOH 溶液，向 D 瓶加入 25.0 mL 0.020 mol/L 乙酸乙酯溶液。将 C、D 两瓶置于恒温水浴约 10 min。将 C 瓶溶液倒入 D 瓶，混合均匀后立即开始测量电导；每 2 min 记录一次，直至电导基本不变，整个过程约 45 min。

::: {.method title="操作要点"}
- NaOH 与乙酸乙酯溶液必须等体积、等浓度混合；混合后瞬间浓度均为 $0.020/2=0.010\ \mathrm{mol\,L^{-1}}$。
- 混合后立即计时并测量第一个点；加液与混匀操作要迅速。
- 每次测量前电极用蒸馏水冲洗、滤纸吸干；测量时电极不触瓶底与瓶壁。
- 恒温温度直接进入速率常数，必须保持在 40 $^\circ$C；温度波动会引入系统误差。
- 乙酸乙酯易挥发与水解，溶液应现配或密闭保存；NaOH 溶液需标定并防止吸收 CO$_2$。
:::

## 20.5 数据记录

记 $R_t=\dfrac{G_0-G_t}{G_t-G_\infty}$。表中 $G_t$ 的单位为 $\mu$S cm$^{-1}$。

| 时间 $t$ / min | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 | 20 | 22 | 24 | 26 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $G_t$ |  |  |  |  |  |  |  |  |  |  |  |  |  |
| $R_t$ |  |  |  |  |  |  |  |  |  |  |  |  |  |

| 时间 $t$ / min | 28 | 30 | 32 | 34 | 36 | 38 | 40 | 42 | 44 | 46 | 48 | 50 | 52 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $G_t$ |  |  |  |  |  |  |  |  |  |  |  |  |  |
| $R_t$ |  |  |  |  |  |  |  |  |  |  |  |  |  |

| 项目 | 第 1 次 | 第 2 次 | 第 3 次 | 平均值 |
|---|---:|---:|---:|---:|
| NaOH 电导 $G_0$ / ($\mu$S cm$^{-1}$) |  |  |  |  |
| CH$_3$COONa 电导 $G_\infty$ / ($\mu$S cm$^{-1}$) |  |  |  |  |

## 20.6 数据处理

1. 计算各时刻的 $R_t$。
2. 以 $R_t$ 为纵坐标、$t$ 为横坐标作图，拟合直线并求斜率；直线应通过原点或接近原点。
3. 计算 $k=\text{slope}/c$，其中 $c=0.010\ \mathrm{mol\,L^{-1}}$；记录 $k$ 的单位 $\mathrm{min^{-1}\,mol^{-1}\,L}$。
4. 若需要以 L mol$^{-1}$ s$^{-1}$ 表示，将 min 换算为 s（除以 60）。
5. 与文献或同组数据比较，分析温度、浓度、电导率仪校准与混合时间对结果的影响。

## 20.7 误差分析

| 误差来源 | 影响 | 改进 |
|---|---|---|
| 混合后未立即测量 | 最初几个点时间滞后，斜率偏差 | 混合后立即计时并读数 |
| 温度偏离 40 $^\circ$C | $k$ 显著变化 | 恒温槽稳定后操作；记录实际温度 |
| NaOH 吸收 CO$_2$ 或浓度不准 | $c$ 与 $G_0$ 偏差 | 现配、密闭；用基准物质标定 |
| 终态电导未达到 | $G_\infty$ 偏大或偏小 | 延长测量至电导基本不变；核对 $G_\infty$ 测量条件 |
| 电极污染或未吸干 | 电导漂移 | 蒸馏水冲洗、滤纸吸干，电极悬空测量 |
| 乙酸乙酯挥发或水解 | 初始浓度偏低 | 密闭保存、现配、快速移液 |

## 20.8 双语表达

| 中文 | 英文 |
|---|---|
| 皂化反应 | saponification reaction |
| 二级反应 | second-order reaction |
| 速率常数 | rate constant |
| 电导率仪 | conductivity meter |
| 电导 | conductance |
| 恒温水浴 | thermostatic water bath |
| 铂黑电极 | platinum-black electrode |
| 等体积等浓度混合 | mix equal volumes of equal concentrations |
| 图解法 | graphical method |
| 积分速率方程 | integrated rate law |

## 20.9 本章自测

::: {.note title="自测题与参考答案"}
1. 写出乙酸乙酯皂化反应的二级积分式。参考答案：$kt=x/[c(c-x)]$。
2. 如何由电导表示反应进度 $x$ 与初始浓度 $c$？参考答案：$x=\beta(G_0-G_t)$；$c=\beta(G_0-G_\infty)$。
3. 写出作图使用的线性方程，并说明斜率含义。参考答案：$ckt=(G_0-G_t)/(G_t-G_\infty)$；以左式对 $t$ 作图，斜率等于 $ck$。
4. 本实验中混合后的初始浓度为什么是 0.010 mol/L？参考答案：0.020 mol/L NaOH 与 0.020 mol/L 乙酸乙酯等体积混合，总体积加倍，浓度减半。
5. 若温度升高 1 $^\circ$C，速率常数通常如何变化？参考答案：速率常数增大，因为活化能一定时 $k$ 随温度升高呈指数增大。
:::
