# 第12章 Unit Operations（Unit 2）

> PPT 页码：`part2_reading_2025.pptx` 第 50–62 页。覆盖 Lesson 16 至 Lesson 19：传热基础、传热计算与流动方式、干燥基本概念、干燥速率。

## 12.1 Unit 2 概览

Unit 2 从单元操作（unit operations）的角度讨论传热与干燥。Lesson 16 介绍传导、对流与辐射三种传热方式；Lesson 17 讨论平均温差、并流与逆流；Lesson 18 建立干燥、湿度、露点与平衡含水量的概念；Lesson 19 分析恒速干燥与降速干燥的速率控制因素。

阅读化工单元操作文献时，先识别设备名称与传递现象，再确定过程变量（温度、压力、流量、湿度、含水量）之间的关系，最后结合流程图判断并流、逆流与阶段变化。

## 12.2 Lesson 16 Heat Transfer (1)

### Word Study

| 英文 | 中文 | 英文 | 中文 |
|---|---|---|---|
| furnace | 炉 | evaporator | 蒸发器 |
| distillation | 蒸馏 | drier / dryer | 干燥器 |
| reaction vessel | 反应器 | vibrational energy | 振动能 |
| conduction | 传导 | convection | 对流 |
| radiation | 辐射 | electromagnetic wave | 电磁波 |
| reciprocal | 相互的、倒数 | kinetic energy | 动能 |
| fluid | 流体 | gradient | 梯度 |

### Sentence Study

1. In a solid, the flow of heat by conduction is the result of the transfer of vibrational energy from one molecule to another, and in fluids it occurs in addition as a result of the transfer of kinetic energy. 在固体中，传导传热是振动能由一个分子传递给另一个分子的结果；在流体中，传导还通过动能传递进行。
   要点：in addition 除此之外；as a result of 作为……的结果。
2. It is only the fraction that is absorbed that appears as heat in the body. 只有被吸收的那部分能量才以热的形式出现在物体中。
   要点：It is... that... 强调结构；fraction 指入射能量的份额。
3. In the majority of heat exchanger units, the process is complicated in that the heat has to pass through a number of intervening layers before it reaches the material whose temperature is to be raised, and the form of the equation may be complex. 在大多数换热设备中，过程复杂之处在于：热量在到达需要升温的物料之前必须穿过若干中间层，方程形式也可能较复杂。
   要点：in that 引导原因状语，意为“在于”；intervening layers 中间层；whose 引导定语从句修饰 material。
4. As an example, take the problem of transferring heat to oil in a crude oil still from a flame obtained by burning waste refinery gas. 例如，可考虑如下传热问题：利用燃烧炼厂废气产生的火焰，把热量传给原油蒸馏釜中的油。
   要点：take... as an example 以……为例；obtained by burning... 修饰 flame。
5. Equation (7) must be written in terms of one of the area terms A$_1$, A$_2$ and A$_3$, or sometimes in terms of a mean area. 方程 (7) 必须用面积项 A$_1$、A$_2$、A$_3$ 之一表示，有时用平均面积表示。
   要点：in terms of 用……表示；mean area 平均面积。
6. Since Q and ΔT must be independent of the particular area considered, the value of U will vary according to which area is used as the basis. 由于 Q 与 ΔT 必须与所选的具体面积无关，总传热系数 U 的数值会随所选基准面积而变化。
   要点：be independent of 与……无关；according to which area is used as the basis 取决于以哪个面积为基准。

## 12.3 Lesson 17 Heat Transfer (2)

![图 12-1 并流与逆流换热的温度分布及传热方式](figures/svg/fig17_heat_exchanger.svg)

### Word Study

| 英文 | 中文 | 英文 | 中文 |
|---|---|---|---|
| mean temperature difference | 平均温差 | overall temperature difference | 总温差 |
| specific heat | 比热容 | a small element of area dA | 微元面积 dA |
| fluid | 流体 | co-current | 并流 |
| countercurrent | 逆流 | vessel | 容器 |
| coefficient | 系数 | logarithmic | 对数的 |

### Sentence Study

1. Consider a small element of area dA where the temperatures of the streams are T$_1$ and T$_2$. 考虑一微元面积 dA，该处两流股的温度分别为 T$_1$ 与 T$_2$。
   要点：where 引导定语从句修饰 area；streams 指流股。
2. In this case it is possible for the cooling liquid to leave at a higher temperature than the heating liquid. 在这种情况下，冷却液离开时的温度可能高于加热液的温度。
   要点：it is possible for... to do 结构；比较级 higher than 与 heating liquid 对应。

::: {.keypoints title="并流与逆流"}
并流（co-current）时热流体与冷流体同向流动，出口温差较小；逆流（countercurrent）时两流体反向流动，沿程温差较均匀，在相同传热面积下可传递更多热量。计算推动力常用对数平均温差（logarithmic mean temperature difference, LMTD）。
:::

## 12.4 Lesson 18 Basic Concept of Drying

### Word Study

| 英文 | 中文 | 英文 | 中文 |
|---|---|---|---|
| evaporation | 蒸发 | filtration | 过滤 |
| crystallisation / crystallization | 结晶 | vaporisation / vaporization | 汽化 |
| adsorption | 吸附 | moisture | 水分、湿分 |
| moisture content | 含水量 | vapor pressure | 蒸气压 |
| corrosion | 腐蚀 | humidity | 湿度 |
| equilibrium | 平衡 | dew point | 露点 |
| contamination | 污染 | condensation | 冷凝 |
| saturated | 饱和的 | wet-bulb temperature | 湿球温度 |
| cell wall | 细胞壁 | — | — |

### Sentence Study

1. By drying, the final removal of water is meant, and the operation often follows evaporation, filtration or crystallization. 干燥指最终除去水分，该操作常紧随蒸发、过滤或结晶之后。
   要点：by drying... is meant 意为“所谓干燥是指”；follow 在……之后。
2. With the exception of the partial drying of a material by squeezing in a press or the removal of water by adsorption, almost all drying processes involve the removal of water by vaporization and thus require the addition of heat. 除压榨使物料部分干燥或吸附除水外，几乎所有干燥过程都通过汽化除水，因此需要加入热量。
   要点：with the exception of 除……以外；involve 包含；thus 因此。
3. The ability of these gases to pick up water will be determined by their temperature and humidity. 这些气体带走水分的能力取决于其温度与湿度。
   要点：pick up 携带、吸收；be determined by 取决于。
4. This is water retained in such a way that it exerts a vapor pressure less than that of free water at the same temperature. 这是以某种方式保留在物料中的水，其蒸气压低于同温度下自由水的蒸气压。
   要点：such... that... 如此……以至于；that of free water 中 that 指代 vapor pressure。
5. In designing dryers using air, it is necessary to have available the properties of the air–water system in a convenient form. 设计采用空气的干燥器时，需要以方便使用的形式获得空气—水体系的物性数据。
   要点：it is necessary to have available... 有必要获得可用的……；using air 修饰 dryers。
6. Consider the volume of unit mass of dry air and associated vapor. 考虑单位质量干空气及其所携带水蒸气的体积。
   要点：unit mass 单位质量；associated vapor 伴随的水蒸气。

## 12.5 Lesson 19 Rate of Drying

![图 12-2 干燥速率曲线与三个特征含水量](figures/svg/fig18_drying_curve.svg)

### Word Study

| 英文 | 中文 | 英文 | 中文 |
|---|---|---|---|
| interior | 内部 | diffusion | 扩散 |
| velocity | 速度 | vapor pressure | 蒸气压 |
| saturation pressure | 饱和蒸气压 | water vapor | 水蒸气 |
| diffusional transfer coefficient | 扩散传质系数 | power | 功率、能力 |
| surface area | 表面积 | — | — |

### Sentence Study

1. To calculate the rate of drying under these conditions, the relationships for diffusion of a vapor from a liquid surface into a gas may be used. 为计算这些条件下的干燥速率，可使用蒸气从液面扩散进入气体的关系式。
   要点：To calculate... 目的状语；relationships for diffusion... 扩散关系式。
2. During the constant-rate period, it is assumed that drying takes place from a saturated surface of the material by diffusion of the water vapor through a stationary air film into the air stream. 在恒速干燥阶段，假定干燥发生在物料被水饱和的表面，水蒸气通过静止空气膜扩散进入气流。
   要点：constant-rate period 恒速阶段；it is assumed that 假定；stationary air film 静止空气膜。
3. Then $p_w$ may easily reach a value corresponding to saturation of the air. 此时水的分压 $p_w$ 很容易达到与空气饱和相对应的数值。
   要点：corresponding to 与……对应；saturation of the air 空气饱和。
4. Under these conditions, the real factor influencing the rate of drying is the mechanism by which the moisture from inside the material is transferred to the surface. 在这些条件下，影响干燥速率的真正因素是湿分从物料内部传递到表面的机理。
   要点：the mechanism by which... 引导定语从句，by which 作方式状语；moisture from inside the material 物料内部的水分。

::: {.caution title="干燥英语易错点"}
- vapor pressure 蒸气压；saturation pressure 饱和蒸气压；二者不能混为同一概念。
- humidity 湿度；moisture content 含水量；wet-bulb temperature 湿球温度。
- constant-rate period 恒速阶段；falling-rate period 降速阶段；critical moisture content 临界含水量；equilibrium moisture content 平衡含水量。
- “干燥”在英文中常用 drying，工业设备用 dryer 或 drier；干燥过程的推动力是物料表面蒸气压与气流中水蒸气分压之差。
:::

## 12.6 本章自测

::: {.note title="自测题与参考答案"}
1. 写出三种传热方式的英文名称。参考答案：conduction、convection、radiation。
2. 翻译：In a solid, conduction is the transfer of vibrational energy from one molecule to another. 参考答案：在固体中，传导是振动能由一个分子传递给另一个分子的过程。
3. 比较 co-current 与 countercurrent。参考答案：并流是两流体同向流动，沿程温差逐渐减小；逆流是两流体反向流动，沿程温差较均匀，传热推动力更大。
4. 写出 dew point、wet-bulb temperature、moisture content 的中文。参考答案：露点、湿球温度、含水量。
5. 恒速干燥阶段的控制因素是什么？参考答案：物料表面被水饱和，干燥速率主要由水蒸气通过静止空气膜的扩散控制；进入降速阶段后，内部水分扩散成为控制因素。
:::
