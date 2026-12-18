---
title: "2022 年春季学期热力学与统计物理（A）期末试卷"
---

# 2022 年春季学期热力学与统计物理（A）期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/thermodynamics-statistical-physics/2022-spring-final-answers) / [试题+答案](/physics/thermodynamics-statistical-physics/2022-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2022-spring-final.pdf) · [⬇️ 下载 PDF（69 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2022-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2022-spring-final/2022-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2022-spring-final.pdf)

</div>

【答题中可能用到的数学关系：  

Stirling 公式：当 $N$ 很大时，$\ln N! \simeq N\ln N - N$】

- **一、** 一个系统中有 $N$ 个可分辨粒子，每个粒子可以处于能量是 $0$ 或者 $\varepsilon$ 的两个量子态上。不考虑相互作用。

  1. 求温度为 $T$ 时系统的熵，并写出高温和低温极限。
  2. 求系统平均能量 $U$ 和温度的关系，大体画出 $U$ 随温度变化的曲线。
  3. 求系统的热容 $C$ 和温度的关系，大体画出 $C$ 随温度变化的曲线。

- **二、** 晶格振动可以用声子来描述，声子是化学势为零的玻色子。在简谐近似下，简单晶体的晶格振动能量为

  $$
  E = \sum_{i=1}^{3N} (n_i + 1/2)\hbar\omega_i
  $$

  其中 $N$ 为构成晶格的原子数，$i$ 表示声子的种类，$\hbar\omega_i$ 是一个第 $i$ 种声子的能量，$n_i$ 则是这种声子的数目。假设系统温度为 $T$，

  1. 第 $i$ 种声子的平均数 $\bar{n}_i$。
  2. 假设所有种类的声子能量都是 $\hbar\omega_E$，求晶格振动的能量。
  3. 同上题假设，求晶格振动的热容，并写出高温和低温下的极限。

- **三、** $N$ 型 GaAs 量子阱可以近似为二维系统，动量为 $\mathbf{p} = (p_x, p_y)$ 的电子能量为

  $$
  \varepsilon(\mathbf{p}) = \frac{\mathbf{p}^2}{2m^*} = \frac{p_x^2 + p_y^2}{2m^*}.
  $$

  其中 $m^*$ 是电子的有效质量。阱中电子密度为 $n$。不考虑电子之间的相互作用。

  1. 求单位面积下电子的态密度。
  2. 求 Fermi 能量 $\varepsilon_F$ 和 Fermi 温度 $T_F$。
  3. 写出低温下热容随温度以及电子密度的依赖关系【可以只写出定性关系，并给出理由；也可以严格计算，然后分析计算结果】。

- **四、** 粒子约束在角频率为 $\omega$ 的一维谐振子势中。粒子的本征态可以用量子数 $n$ 表示，相应的本征能量为 $(n + 1/2)\hbar\omega$，$n$ 的取值为所有非负整数：$0, 1, 2, 3, \cdots$。在势阱中心插入一个挡板后，粒子本征态可以用两个 $(n\sigma)$ 表示，相应的本征能量同样为 $(n + 1/2)\hbar\omega$，但是 $n$ 只能取为正的奇数：$n = 1, 3, 5, \cdots$；$\sigma$ 可以取 $L$ 或者 $R$，分别表示粒子在挡板左边或者右边。不考虑粒子之间的相互作用以及粒子全同性，系统的温度为 $T$，并且 $k_B T \gg \hbar\omega$。

  1. 求中心没有挡板时每个粒子的平均自由能、能量和熵。
  2. 求加入挡板前后每个粒子平均自由能、能量和熵的改变量。
  3. 用特殊的方法加入挡板，使得粒子只能在挡板右边，求加入挡板前后每个粒子的平均自由能、内能和熵的改变。

- **五、** 用如下 Curie-Weiss 模型解释顺磁—铁磁相变现象。系统中有 $N$ ($N \gg 1$) 个格点，每个格点上有一个原子，其自旋取值可以为 $\pm 1$。当第 $i$ 个格点上的原子自旋为 $s_i$ 时，系统总能量为

  $$
  \begin{aligned}
  E &= -\frac{J}{N}\sum_{i\neq j=1}^{N} s_i s_j - \mu H\sum_{i=1}^{N} s_i = -\frac{J}{N}\left(\sum_{i=1}^{N} s_i\right)^2 + \frac{J}{N}\sum_{i=1}^{N} s_i^2 - \mu H\sum_{i=1}^{N} s_i \\
    &= -\frac{J}{N}\left(\sum_{i=1}^{N} s_i\right)^2 - \mu H\sum_{i=1}^{N} s_i + J
  \end{aligned}
  $$

  其中 $J$（$J > 0$）为相互作用强度，$\mu$ 为原子的磁矩，$H$ 为外加磁场强度。系统的总磁矩为 $M = \mu\sum_{i=1}^{N} s_i$。

  1. 求系统磁矩为 $M$ 时的微观状态数 $\Omega$。
  2. 求系统磁矩为 $M$ 时的温度。
  3. 求外磁场 $H$ 趋于零时，系统有非零磁矩（即自发磁矩）的温度范围。
