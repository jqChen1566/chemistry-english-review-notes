# 第23章 实验六 粘度法测水溶性高分子相对分子质量

> PPT 页码：`lab_waterbath.pptx` 第 8–18 页。英文标题：Determination of Relative Molecular Mass of Water-soluble Polymers by the Viscosity Method。

## 23.1 实验目的

1. 掌握用粘度法测定水溶性多糖高分子（葡聚糖，dextran）平均相对分子质量的方法。
2. 掌握用乌氏粘度计（Ubbelohde viscometer）测定高分子溶液相对粘度与特性粘度的原理与计算方法。
3. 了解乌氏粘度计的结构与使用要点。

## 23.2 实验原理

### 23.2.1 粘度定义

纯溶剂中加入高分子化合物形成稀溶液后，溶液粘度 $\eta$ 总是明显大于纯溶剂粘度 $\eta_0$。定义：

$$\eta_r=\frac{\eta}{\eta_0}$$

$$\eta_{sp}=\frac{\eta-\eta_0}{\eta_0}=\eta_r-1$$

$$\eta_{sp}/c=\frac{\eta_r-1}{c}$$

$$[\eta]=\lim_{c\to0}\frac{\eta_{sp}}{c}=\lim_{c\to0}\frac{\ln\eta_r}{c}$$

式中 $\eta_r$ 为相对粘度（relative viscosity），$\eta_{sp}$ 为增比粘度（specific viscosity），$c$ 为溶液浓度（g mL$^{-1}$），$[\eta]$ 为特性粘度（intrinsic viscosity）。

### 23.2.2 稀溶液外推式

稀溶液中有两条经验关系式：

$$\frac{\eta_{sp}}{c}=[\eta]+k_H[\eta]^2 c$$

$$\frac{\ln\eta_r}{c}=[\eta]-k_K[\eta]^2 c$$

以 $\eta_{sp}/c$ 对 $c$ 与 $\ln\eta_r/c$ 对 $c$ 分别作图，外推至 $c=0$，两直线在纵轴上的共同截距即为 $[\eta]$。PPT 将两式均写作加号形式，标准 Kraemer 关系式取负号；两线外推至同一截距的结论不变。

### 23.2.3 流出时间与相对粘度

同一粘度计、同一温度下测定纯溶剂与高分子稀溶液的流出时间 $t_0$ 与 $t$：

$$\frac{\eta}{\eta_0}=\frac{\rho t}{\rho_0 t_0}$$

稀溶液密度与纯溶剂密度近似相等，$\rho\approx\rho_0$，故：

$$\eta_r=\frac{t}{t_0},\qquad \eta_{sp}=\frac{t}{t_0}-1$$

### 23.2.4 Mark–Houwink 方程

特性粘度与粘均相对分子质量 $M_\eta$ 之间满足 Mark–Houwink 方程：

$$[\eta]=K M_\eta^{\alpha}$$

$K$ 与 $\alpha$ 为与溶剂、聚合物和温度有关的经验常数。本实验葡聚糖在 37 $^\circ$C 时 $K=0.141\ \mathrm{cm^3\,g^{-1}}$，$\alpha=0.46$；文献报道葡聚糖相对分子质量范围为 $2\times10^4$ 至 $8\times10^4$。

![图 23-1 乌氏粘度计与稀释外推求特性粘度](figures/svg/fig30_viscometer.svg)

## 23.3 仪器与试剂

| 仪器与试剂 | 英文 | 数量或规格 |
|---|---|---|
| 乌氏粘度计 | Ubbelohde viscometer | 1 支 |
| 移液管 | pipette | 2 mL、5 mL、10 mL |
| 恒温水浴 | thermostatic water bath | 1 套 |
| 吸耳球 | suction bulb / rubber bulb | 1 个 |
| 葡聚糖 | dextran（分析纯） | 适量 |
| 止水夹 | water stop clip | 2 个 |
| 乳胶管 | rubber tube | 2 根 |
| 秒表 | stopwatch | 1 个 |

说明：PPT 仪器表中的“earwax”按中文实验习惯对应“洗耳球”，应为 suction bulb 或 rubber bulb，不是 earwax。PPT 部分页写作 dextrose，数据表与参数对应 dextran（葡聚糖），正文以 dextran 为准。

## 23.4 实验步骤

### 23.4.1 溶液配制

按表配制 5 个浓度的葡聚糖溶液：C1 为 10 mL 葡聚糖溶液；C2 为 10 mL 葡聚糖溶液加 2 mL 水；C3 加 3 mL 水；C4 加 5 mL 水；C5 加 10 mL 水。相应浓度约为 0.020、0.017、0.013、0.010、0.0067 g/mL。

### 23.4.2 恒温槽准备

将恒温水浴调至 37 $^\circ$C，恒温稳定；乌氏粘度计垂直安装，确保液面与恒温槽温度一致。

### 23.4.3 流出时间测定

1. 用移液管将一定体积纯溶剂注入粘度计，恒温后吸起液面至刻度以上，松开，用秒表记录液面通过上下刻度的时间 $t_0$；重复三次，取平均值。
2. 按浓度由小到大的顺序，依次测定各溶液流出时间 $t$；每次换液前用待测液润洗粘度计。
3. 每次测定重复三次，三次结果相差应较小；若偏差过大，应检查气泡、粘度计垂直度与温度。
4. 实验结束清洗粘度计，记录实验温度。

::: {.method title="操作要点"}
- 乌氏粘度计必须垂直，倾斜会改变有效静水压与流出时间。
- 溶液与粘度计必须充分恒温；温度变化 0.1 $^\circ$C 即可显著影响粘度。
- 吸液时液面超过上刻度线，放液时先打开通气管，再开始计时；时间读取以弯月面下缘经过刻度线为准。
- 测定顺序由稀到浓可减少残留高浓度溶液的影响；每次换液应润洗。
- 液体中不得有气泡或颗粒，否则流出时间偏大或重复性差。
:::

## 23.5 数据记录

### 表 23-1 溶液浓度

| 编号 | 组成 | 浓度 $c$ / (g mL$^{-1}$) |
|---|---|---:|
| C1 | 10 mL 葡聚糖溶液 | 0.020 |
| C2 | 10 mL 葡聚糖溶液 + 2 mL 水 | 0.017 |
| C3 | 10 mL 葡聚糖溶液 + 3 mL 水 | 0.013 |
| C4 | 10 mL 葡聚糖溶液 + 5 mL 水 | 0.010 |
| C5 | 10 mL 葡聚糖溶液 + 10 mL 水 | 0.0067 |

### 表 23-2 粘度测定数据

| 项目 | 第 1 次 | 第 2 次 | 第 3 次 | 平均值 | $\eta_r$ | $\eta_{sp}$ | $\eta_{sp}/c$ | $\ln\eta_r/c$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 纯溶剂 $t_0$ |  |  |  |  | — | — | — | — |
| C1 |  |  |  |  |  |  |  |  |
| C2 |  |  |  |  |  |  |  |  |
| C3 |  |  |  |  |  |  |  |  |
| C4 |  |  |  |  |  |  |  |  |
| C5 |  |  |  |  |  |  |  |  |

## 23.6 数据处理

1. 计算各溶液的 $\eta_r=t/t_0$、$\eta_{sp}=\eta_r-1$、$\eta_{sp}/c$ 与 $\ln\eta_r/c$。
2. 以 $c$ 为横坐标，分别作 $\eta_{sp}/c$–$c$ 与 $\ln\eta_r/c$–$c$ 图；拟合直线并外推至 $c=0$，求共同截距 $[\eta]$。以 $\mathrm{cm^3\,g^{-1}}$ 或 $\mathrm{mL\,g^{-1}}$ 记录 $[\eta]$。
3. 将 $[\eta]$、$K=0.141\ \mathrm{cm^3\,g^{-1}}$、$\alpha=0.46$ 代入 $[\eta]=K M_\eta^{\alpha}$：

$$M_\eta=\left(\frac{[\eta]}{K}\right)^{1/\alpha}$$

4. 计算 $M_\eta$，并与文献范围 $2\times10^4$ 至 $8\times10^4$ 比较；若超出范围，检查浓度、温度、流出时间与粘度计常数。
5. 比较 Huggins 与 Kraemer 外推的截距；分析两条直线斜率差异与浓度范围选择对 $[\eta]$ 的影响。

## 23.7 误差分析

| 误差来源 | 影响 | 改进 |
|---|---|---|
| 粘度计不垂直 | 有效静水压改变，$t$ 偏差 | 用铅垂线校准安装 |
| 恒温不足或温度波动 | 粘度与流出时间变化 | 水浴稳定在 37 $^\circ$C，待充分恒温 |
| 溶液或粘度计内有气泡 | $t$ 偏大，重复性差 | 静置排气，检查毛细管 |
| 换液未润洗 | 浓度偏高 | 每次用待测液润洗 |
| 计时起点与终点不准 | 随机误差 | 固定弯月面读数位置，重复三次 |
| $c$ 单位与 $[\eta]$ 单位不匹配 | $M_\eta$ 数量级错误 | 统一使用 g mL$^{-1}$ 或 g cm$^{-3}$ 与 cm$^3$ g$^{-1}$ |
| PPT 中 dextrose 与 dextran 混用 | 查错常数 | 按葡聚糖参数 $K$、$\alpha$ 使用 |

## 23.8 双语表达

| 中文 | 英文 |
|---|---|
| 乌氏粘度计 | Ubbelohde viscometer |
| 相对粘度 | relative viscosity |
| 增比粘度 | specific viscosity |
| 特性粘度 | intrinsic viscosity |
| 流出时间 | efflux time / outflow time |
| 恒温水浴 | thermostatic water bath |
| 外推至无限稀释 | extrapolate to infinite dilution |
| 粘均相对分子质量 | viscosity-average molecular weight |
| 经验常数 | empirical constant |
| 稀溶液 | dilute solution |

## 23.9 本章自测

::: {.note title="自测题与参考答案"}
1. 写出 $\eta_r$、$\eta_{sp}$ 与 $[\eta]$ 的定义式。参考答案：$\eta_r=\eta/\eta_0=t/t_0$；$\eta_{sp}=\eta_r-1$；$[\eta]=\lim_{c\to0}\eta_{sp}/c=\lim_{c\to0}\ln\eta_r/c$。
2. 为什么可以用 $t/t_0$ 代替 $\eta/\eta_0$？参考答案：同一粘度计与温度下 $\eta/\eta_0=\rho t/(\rho_0t_0)$；稀溶液密度近似等于溶剂密度，故 $\eta_r=t/t_0$。
3. 如何由作图求 $[\eta]$？参考答案：分别作 $\eta_{sp}/c$–$c$ 与 $\ln\eta_r/c$–$c$ 图，外推至 $c=0$，共同截距即 $[\eta]$。
4. 已知 $[\eta]$、$K$、$\alpha$，如何求 $M_\eta$？参考答案：$M_\eta=([\eta]/K)^{1/\alpha}$。
5. 本实验为什么选择 37 $^\circ$C？参考答案：$K$ 与 $\alpha$ 与温度有关，实验参数在 37 $^\circ$C 下给出，恒温 37 $^\circ$C 才能使用该组常数。
:::
