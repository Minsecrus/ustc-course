---
title: "2023 年春季学期热力学与统计物理（A）期中试卷"
---

# 2023 年春季学期热力学与统计物理（A）期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/thermodynamics-statistical-physics/2023-spring-midterm-answers) / [试题+答案](/physics/thermodynamics-statistical-physics/2023-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2023-spring-midterm.pdf) · [⬇️ 下载 PDF（83 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2023-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2023-spring-midterm/2023-spring-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2023-spring-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2023-spring-midterm-2.pdf)

</div>

- **一、** Stirling 热机使用回热器（regenerator）临时存放热，其工作循环包括如下四个过程。

  - 等温膨胀：气体和温度为 $T_1$ 的高温热源接触，体积从 $V_1$ 膨胀到 $V_2$；
  - 等容降温：保持体积 $V_2$ 不变，气体向回热器释放热量 $Q_r$ 温度降低到 $T_2$；
  - 等温压缩：气体和温度为 $T_2$ 的低温热源接触，体积从 $V_2$ 压缩到 $V_1$；
  - 等容升温：保持体积 $V$ 不变，从回热器回收热，温度升高到 $T_1$。

  以 N 摩尔理想气体为工作物质，其热容 $C_V$ 是不依赖于温度的常数。

  1. 求每个过程系统对外做功和吸热大小。
  2. 计算理想的 Stirling 热机的效率。
  3. 如果回热器的效率是 $\eta_R$，即每个循环系统从回热器回收热量最大值为 $\eta_RQ_r$，剩余部分需要从高温热源吸热来补充，求这种热机的效率。

- **二、** 在面积为 A、距离为 $a$ 的平行金属板之间有温度为 $T$ 的热辐射，金属板的尺寸远大于二者的距离（$\sqrt{A}\gg a$）。在考虑 Casimir 效应（即零点振动的影响）后，辐射对于金属板的压强 $p_1$ 和对侧面的压强 $p_2$ 不同。热辐射的内能密度 $u=U/(Aa)$ 以及压强在经典极限（$k_BT\gg 2\pi\hbar c/a$）下的表达式为

  $$
  u=\frac{\pi^2(k_BT)^4}{15(\hbar c)^3},\qquad p_1=\frac{\pi^2(k_BT)^4}{45(\hbar c)^3}-\frac{\zeta_3k_BT}{4\pi a^3},\qquad p_2=\frac{\pi^2(k_BT)^4}{45(\hbar c)^3}+\frac{\zeta_3k_BT}{8\pi a^3}\text{；}
  $$

  在量子极限下（$k_BT\ll 2\pi\hbar c/a$）相应的表达式为

  $$
  u=\frac{\zeta_3(k_BT)^3}{\pi(\hbar c)^2a}-\frac{\pi^2\hbar c}{720a^4},\qquad p_1=-\frac{\pi^2\hbar c}{240a^4},\qquad p_2=\frac{\zeta_3(k_BT)^3}{2\pi(\hbar c)^2a}+\frac{\pi^2\hbar c}{720a^4}\text{。}
  $$

  式中 $k_B$，$\hbar$ 和 $c$ 分别是 Boltzmann，Planck 常数和光速，$\zeta_3=\sum_{n=1}^\infty n^{-3}$。

  1. 证明系统对外做功的元功表达式为 $dW=p_1Ada+p_2adA$。【提示：为简便计算，可以假设金属板为圆形或者正方形。】
  2. 在经典极限下，计算 Gibbs 函数 $G_1(T,p_1,A)=U-TS+p_1Aa$ 和 $G_2(T,a,p_2)=U-TS+p_2Aa$。
  3. 分别求在经典、量子极限下的等容热容 $C_{A,a}(T)$。比较二者的不同之处，猜测导致这种不同的来源。
  4. 求在量子极限下 Casimir 熵 $S=S(U,A,a)$ 的表达式。

- **三、** 磁系统的元功（系统对外做功）为 $dW=-HdM$，$H$ 为磁场，$M$ 为磁矩。

  1. 证明在稳定的磁系统中，$C_M\ge 0$。
  2. 在临界点（$T=T_c$，$H=0$），系统的热力学量具有奇异性，$\chi_T(T,H=0)=\bigl(\frac{\partial M}{\partial H}\bigr)_T=C|T-T_c|^{-\gamma}$，$M(T,H=0)=M_0|T-T_c|^{\beta}$，其中 $C$ 和 $D$ 为常数，$\beta$ 和 $\gamma$ 为临界指数，求 $T\simeq T_c$，$H=0$ 时 $C_H-C_M$。
  3. 在临界点附近，$C_H(T,H=0)=A|T-T_c|^{-\alpha}$，$A$ 为常数，$\alpha$ 是另一个临界指数。假设这些临界指数均大于零，利用系统的稳定条件，证明 Rushbrook 关系：$\alpha+2\beta+\gamma\ge 2$。

- **四、** 考虑潮湿空气在大气层中上升的问题。地面上有一团空气，其温度 $T_0=300$ K，压强 $p_0$ 为一个大气压，水蒸汽的摩尔百分比为 $x$。把此气体当成是理想气体，其摩尔质量为 $m$，等压热容和等容热容的比值为 $\gamma=5/3$。在同等条件下，潮湿空气的密度低于干燥空气，因此潮湿空气会上升。假设气体上升过程是绝热的，且不考虑水蒸汽凝结成水，求此气体的压强和温度随高度的变化。（15 分）

- **五、** 温度为 $100^\circ$C 时，水的饱和蒸汽压为一个大气压。水变为蒸汽的潜热 $L=4\times10^4\,\mathrm{J/mol}$，$L$ 随温度变化可以忽略。假设水蒸汽为理想气体，并且水的摩尔体积远远小于水蒸汽的摩尔体积。（25 分）

  1. 求温度为 $T$ 时水的饱和蒸汽压为 $p^*(T)$。
  2. 把空气当成理想混合气体，在温度为 $T$，压强为 $p$ 时，空气中水蒸汽的化学势为 $\mu_v(T,p,x)=\mu_v^0(T,p)+RT\ln x$，其中 $x$ 是空气中水蒸汽的摩尔百分比。求能够凝结成水的压强和温度的关系。【提示：因为水摩尔体积很小，水的化学势 $\mu_w(T,p)\simeq\mu_w(T,p^*(T))$。】
  3. 利用第四题的结果，求绝热上升的潮湿空气中水蒸汽凝结为雨的高度。可以只列出方程，不求解。
  4. 同上一小题，有部分水蒸汽凝结为雨掉落后。如果这团空气下降到地面出，那么其温度会高于初始的温度 $T_0$。请解释这一现象。
