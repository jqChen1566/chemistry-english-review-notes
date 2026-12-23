# 第19章 实验二 最大气泡压力法测表面张力

> PPT 页码：`lab_cooling.pptx` 第 7–16 页。英文标题：Determination of Liquid Surface Tension by the Maximum Bubble Pressure Method。

## 19.1 实验目的

1. 理解表面张力的本质与物理意义。
2. 用最大气泡压力法测定乙醇水溶液的表面张力，并计算指定浓度下乙醇分子的表面吸附量与分子截面积。
3. 掌握最大气泡压力法测表面张力的操作，熟悉数字压力计的使用。

## 19.2 实验原理

![图 19-1 最大气泡压力法装置与关联术语](figures/svg/fig25_bubble_apparatus.svg)

### 19.2.1 最大气泡压力与表面张力

当毛细管口在液面下刚好形成气泡时，气泡曲面曲率半径最小，附加压力达到最大。对同一支毛细管，气泡曲率半径可视为定值，因此：

$$\Delta P_{\max}=\frac{2\sigma}{r}$$

式中 $\sigma$ 为待测液体的表面张力，$\Delta P_{\max}$ 为最大附加压力，$r$ 为毛细管半径。以已知表面张力 $\sigma_0$ 的水作标定：

$$\frac{\sigma}{\sigma_0}=\frac{\Delta P_{\max}}{\Delta P_0}\qquad\Rightarrow\qquad \sigma=\sigma_0\frac{\Delta P_{\max}}{\Delta P_0}$$

$\Delta P_{\max}$ 与 $\Delta P_0$ 均由数字压力计测定；水的表面张力 $\sigma_0$ 由实验温度查表获得。

### 19.2.2 Gibbs 吸附方程与分子截面积

![图 19-2 Gibbs 吸附、饱和吸附量与 c/Γ 线性外推](figures/svg/fig26_gibbs_adsorption.svg)

乙醇是表面活性物质，加入水中后使溶液表面张力随浓度升高而降低。根据 Gibbs 吸附方程：

$$\Gamma=-\frac{c}{RT}\frac{d\sigma}{dc}$$

式中 $\Gamma$ 为表面吸附量（mol m$^{-2}$），$c$ 为稀溶液浓度，$R=8.314\ \mathrm{J\,mol^{-1}\,K^{-1}}$，$T$ 为热力学温度（K）。在 $\sigma$–$c$ 曲线上取指定浓度点的切线，斜率即为 $d\sigma/dc$。

以 $c/\Gamma$ 对 $c$ 作图，直线斜率为 $1/\Gamma_\infty$，由此求得饱和吸附量 $\Gamma_\infty$。每个溶质分子在溶液表面所占的截面积 $S_B$ 为：

$$S_B=\frac{1}{L\Gamma_\infty}$$

$L=6.022\times10^{23}\ \mathrm{mol^{-1}}$ 为 Avogadro 常数。

::: {.formula title="单位换算提醒"}
Gibbs 方程中 $c$ 常用 $\mathrm{mol\,m^{-3}}$，而 PPT 给出的浓度单位为 $\mathrm{mol\,L^{-1}}$。计算时先统一单位：$1\ \mathrm{mol\,L^{-1}}=1000\ \mathrm{mol\,m^{-3}}$；$\sigma$ 用 N m$^{-1}$，$R$ 用 J mol$^{-1}$ K$^{-1}$，则 $\Gamma$ 的单位为 mol m$^{-2}$。若沿用 PPT 中“$c$ 以 mol/L 代入、$\Gamma$ 以 mol/m$^2$ 表示”的简写，需要补乘 $1000$ 的换算因子，否则结果会小 1000 倍。
:::

## 19.3 仪器与试剂

| 仪器与试剂 | 英文 | 数量或规格 |
|---|---|---|
| 精密数字压力计 | precision digital manometer | 1 台 |
| 表面张力组合实验装置 | surface tension combination experimental device | 1 套 |
| 毛细管 | capillary tube | 1 支 |
| 大试管、烧杯 | large test tube, beaker | 1000 mL 与 50 mL 烧杯各 1 个 |
| 洗耳球、滴管 | suction bulb, dropper | 各 1 个 |
| 无水乙醇 | ethanol (AR) | 分析纯 |
| 乙醇水溶液 | ethanol aqueous solutions | 5%、15%、25%、35%、45%（体积分数或按实验室配制） |

## 19.4 实验步骤

1. 按装置图装配全套仪器，检查气路与各接口气密性。
2. 将水加入大试管，插入毛细管，使毛细管口恰好接触液面；缓慢打开水活塞放气，使气泡从毛细管口尽可能缓慢、均匀、稳定地释放，约每分钟 8 至 12 个气泡。
3. 在气泡均匀稳定释放时，读取差压计最大值 $\Delta P$，连续读三次，取平均值。
4. 按同样方法，按浓度由小到大的顺序依次测定 5%、15%、25%、35%、45% 乙醇水溶液的 $\Delta P_{\max}$。每次测量前用少量待测液润洗试管与毛细管，保证毛细管内外溶液浓度一致。
5. 实验结束清洗玻璃仪器，关闭电源。

::: {.caution title="操作要点"}
- 气泡释放过快会导致最大压力读数波动或偏低，必须保持稳定慢速。
- 毛细管口必须刚好接触液面；插入过深会改变气泡曲率半径与静水压，插入过浅则气泡不稳定。
- 每次换液应充分润洗；温度变化会改变表面张力，应记录实验温度。
- 读取最大值时避免手压管路或触碰仪器，防止压力读数漂移。
:::

## 19.5 数据记录

浓度 $c$ 的单位为 mol L$^{-1}$；压力读数与平均值的单位为 $\times10^3$ Pa；表面张力 $\sigma$ 的单位为 N m$^{-1}$。

| 乙醇体积分数 | 浓度 | 三次压力读数 | 平均压力 | 表面张力 |
|---:|---:|---:|---:|---:|
| 0（水） |  |  /  /  |  | $\sigma_0$ |
| 0.05 |  |  /  /  |  |  |
| 0.15 |  |  /  /  |  |  |
| 0.25 |  |  /  /  |  |  |
| 0.35 |  |  /  /  |  |  |
| 0.45 |  |  /  /  |  |  |

## 19.6 数据处理

1. 由水的 $\Delta P_0$ 与各溶液的 $\Delta P_{\max}$ 计算 $\sigma=\sigma_0\Delta P_{\max}/\Delta P_0$。
2. 将乙醇体积分数换算为物质的量浓度：$c=\rho V_\text{ethanol}/M_\text{ethanol}$，再按溶液体积换算为 mol/L；实验室若已给出浓度，直接使用给定值。
3. 作 $\sigma$–$c$ 曲线，在指定浓度 $c$ 处作切线，求斜率 $d\sigma/dc$。
4. 代入 Gibbs 方程求该浓度下的 $\Gamma$；以 $c/\Gamma$ 对 $c$ 作图，直线斜率 $=1/\Gamma_\infty$，求 $\Gamma_\infty$。
5. 由 $S_B=1/(L\Gamma_\infty)$ 计算分子的截面积，并与文献值比较。

## 19.7 误差分析

| 误差来源 | 影响 | 改进 |
|---|---|---|
| 气泡释放过快 | $\Delta P_{\max}$ 读数偏低或波动 | 控制活塞使气泡 8–12 个/分钟 |
| 毛细管口位置不当 | 曲率半径改变，$\Delta P$ 系统偏差 | 调节毛细管口恰好接触液面 |
| 换液未润洗 | 实际浓度偏低，$\sigma$ 偏高 | 每次用待测液润洗试管与毛细管 |
| 温度波动 | 表面张力与饱和蒸气压变化 | 恒温操作，记录温度 |
| 浓度换算错误 | Gibbs 吸附量偏差 1000 倍 | 统一 c 与 $\Gamma$ 单位 |
| 切线斜率读取误差 | $\Gamma$ 误差放大 | 采用多点拟合或数值微分，标明取值点 |

## 19.8 双语表达

| 中文 | 英文 |
|---|---|
| 表面张力 | surface tension |
| 最大气泡压力法 | maximum bubble pressure method |
| 附加压力 | additional pressure |
| 毛细管 | capillary tube |
| 数字压力计 | digital manometer |
| 表面吸附量 | surface adsorption capacity |
| 饱和吸附量 | saturated adsorption |
| 分子截面积 | cross-sectional area of a molecule |
| 切线斜率 | slope of the tangent |
| 稀溶液 | dilute solution |

## 19.9 本章自测

::: {.note title="自测题与参考答案"}
1. 写出最大气泡压力法计算表面张力的关系式。参考答案：$\sigma=\sigma_0\Delta P_{\max}/\Delta P_0$。
2. 为什么每换一种溶液都要润洗毛细管？参考答案：避免残留液改变毛细管内外溶液浓度，保证测量对象为当前浓度溶液。
3. 写出 Gibbs 吸附方程，并说明各项含义。参考答案：$\Gamma=-(c/RT)(d\sigma/dc)$；$\Gamma$ 为表面吸附量，$c$ 为浓度，$R$ 为气体常数，$T$ 为热力学温度，$d\sigma/dc$ 为表面张力对浓度的斜率。
4. 如何由 $c/\Gamma$–$c$ 图求 $\Gamma_\infty$ 与 $S_B$？参考答案：直线斜率为 $1/\Gamma_\infty$，取倒数得 $\Gamma_\infty$；再由 $S_B=1/(L\Gamma_\infty)$ 求截面积。
5. 判断：在 $d\sigma/dc<0$ 时，$\sigma$–$c$ 曲线切线斜率的绝对值越大，Gibbs 吸附量越大。参考答案：正确；由 $\Gamma=-(c/RT)(d\sigma/dc)$ 可知，$c$ 与 $T$ 一定时，负斜率绝对值越大，$\Gamma$ 越大。
:::
