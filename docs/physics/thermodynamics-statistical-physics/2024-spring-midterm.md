---
title: "2024 年春季学期热力学与统计物理（A）期中试卷"
---

# 2024 年春季学期热力学与统计物理（A）期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/thermodynamics-statistical-physics/2024-spring-midterm-answers) / [试题+答案](/physics/thermodynamics-statistical-physics/2024-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2024-spring-midterm.pdf) · [⬇️ 下载 PDF（95 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2024-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2024-spring-midterm/2024-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2024-spring-midterm.pdf)

</div>

1. 天然气的运输和存储通常需要降温变为液化天然气以减小体积。用如下简化模型考虑天然气液化过程的能量消耗问题。常压下天然气的沸点 $T_l \simeq 110\ \mathrm{K}$（约为 $-160\,^\circ\mathrm{C}$），汽化热 $L = 8.19 \times 10^3\ \mathrm{J/mol}$。一个大气压下天然气的等压比热可近似为

   $$
   C_p = 18.13 + 8.34 \times 10^{-2} T\ (\mathrm{J/mol\cdot K})\text{。}
   $$

   1. 理想制冷机的工作过程可以看成是理想热机的逆过程，求一个理想制冷机把热量 $Q$ 从温度为 $T_2$ 的冷源转移到温度为 $T_1$ 的热源需要的作工量 $W$。

      <div class="tikz-fig"><img src="/assets/physics/thermodynamics-statistical-physics/2024-spring-midterm-fig-01.svg" alt="图 1" /></div>

   2. 如果液化天然气的制冷过程是单级的，即天然气直接和温度为 $T_l$ 的冷源进行热交换，制冷机把这部分热从冷源转移到温度为 $T_o$ 的环境中去。取 $T_o$ 为室温（$300\ \mathrm{K}$），求这种情况下，把一摩尔天然气液化需要做功的最小值。

   3. 如果液化天然气的制冷过程是两级的，即有两个制冷机，一个工作于 $T_o$ 和 $T_2$ 之间，另一个工作于 $T_2$ 和 $T_l$ 之间。先把天然气和 $T_2$ 冷源接触，当温度降到 $T_2$ 后，再把天然气和 $T_l$ 的冷源接触。取 $T_2$ 为 $240\ \mathrm{K}$（丙烷的沸点），求在理想情况下，和单级过程相比，两级制冷过程能够节省多少作工量？

2. 节流过程是一个非常重要的制冷过程。其原理是：一个多孔塞把容器分为左右两个部分。左右两边各有一个活塞，一个推一个拉，使得左、右两边气体温度和压强分别保持在 $T_1$，$p_1$ 和 $T_2$，$p_2$。整个容器对外绝热。

   1. 证明理想的节流过程是等焓过程。

   2. 已知气体的状态方程 $V = V(T, p)$ 和等压热容 $C_p = C_p(T, p)$，求该气体的 Joule-Thomson 系数 $\mu_{\mathrm{JT} }$，即

      $$
      \mu_{\mathrm{JT} } = \lim_{p_2 \to p_1} \frac{T_2 - T_1}{p_2 - p_1}
      $$

   3. 求理想气体的 Joule-Thomson 系数。

   4. 如果实际气体的状态方程可以用如下方程近似，

      $$
      p = \frac{RT}{V} + \frac{c(T - T_b)}{V^2}
      $$

      其中 $c$ 和 $T_b$ 为大于零的常数。求该气体的 Joule-Thomson 系数。

3. 高温下的固体表面能对固体生长具有重要影响。用如下简化模型讨论高温下固体表面能的测量。假设在高温下，固体可以改变形状，但是体积保持不变。【提示：外力 $\mathcal{F}$ 和表面张力对外做元功表达式：$\dbar W = -\mathcal{F}dL - \sigma dA$】

   1. 单位表面能只和温度有关，和总表面积 $A$ 无关。已知表面张力系数 $\sigma(T)$，求单位表面的内能 $u(T)$、自由能 $f(T)$ 和熵 $s(T)$。

   2. 在不施加外力的情况下，达到平衡时固体的形状是什么？

   3. 施加一个外力后固体被拉成一个圆柱体，其底面垂直于外力。当外力为 $\mathcal{F}$ 时，达到平衡后圆柱体的底面半径为 $R$，高度为 $L$。请计算表面张力系数 $\sigma$。

4. 用两流体模型讨论超流 ${}^4\mathrm{He}$ 的热力效应（也称为喷泉效应）。在两流体模型中，$\lambda$ 相变后液氦可以看成是超流液氦和正常液氦共存的系统。这是一种特殊的两相共存系统，二者共存于同一容器中并且达到相平衡。其中超流液氦可以看成是宏观量子系统，其熵和占据体积可以视为零。

   <div class="tikz-fig"><img src="/assets/physics/thermodynamics-statistical-physics/2024-spring-midterm-fig-02.svg" alt="图 2" /></div>

   1. 如图，用一个细管把两个液氦连接起来。管子很细，只有超流液氦可以通过，正常液氦无法通过。如果两边温度相同，两边的液面高度保持相同。请解释这个现象，即为何两边的正常液氦没有直接接触但液面仍然等高。

   2. 如果把右边液氦加热，温度提高 $\Delta T$，两边液面的高度会发生什么变化（不考虑液氦的蒸发）？假设液氦的摩尔体积随温度变化很小，重力加速度为 $g \simeq 10\,\mathrm{m/^2}$（原文如此），那么达到新的平衡后，两边液面高度相差多少？

   3. 低温常压下，液氦的等压比热 $c_p \simeq C T^{6.2}$，其中 $C = 2\ \mathrm{J/(mol\cdot K)}$，质量密度 $\rho \simeq 125\ \mathrm{kg/m^3}$，摩尔质量为 $4\ \mathrm{g}$。利用这些数据估计左右两个容器的温度分别是 $1\ \mathrm{K}$ 和 $1.5\ \mathrm{K}$ 时两边液面的高度差。

5. 为了更好地描述实际气体，有人提出把 van der Waals 方程推广为更一般的两参数状态方程

   $$
   p(T, V) = \frac{RT}{V - b} - \frac{a(T)}{(V - b)^2}
   $$

   其中 $b$ 为常数，反映气体分子之间的排斥作用；$a(T)$ 是温度的函数，反映分子间的吸引作用。由于物理上的考虑，$b$ 和 $a(T)$ 需要满足一些条件。例如在相同条件下，排斥作用应该使得压强变大，因此 $b > 0$。

   1. 在相同条件下，吸引作用应该使得压强减小。请问这一要求对 $a(T)$ 或者其一阶导数 $a'(T)$、二阶导数 $a''(T)$ 的符号有何约束？

   2. 计算实际气体和理想气体的熵的差别 $\Delta S(T, V)$。

   3. 考虑吸引相互作用后，系统更加微观有序，因此相同温度和体积时，吸引作用导致实际气体的熵低于理想气体的熵。利用这个条件判断 $a$、$a'(T)$ 或者 $a''(T)$ 的正负号。

   4. 实验发现在相同温度下，实际气体的等容热容随压强增加变大。利用这个条件判断 $a$、$a'(T)$ 或者 $a''(T)$ 的正负号。
