---
title: "2019 年春季学期热力学与统计物理（A）期末试卷"
---

# 2019 年春季学期热力学与统计物理（A）期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/physics/thermodynamics-statistical-physics/2019-spring-final-answers) / [试题+答案](/physics/thermodynamics-statistical-physics/2019-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2019-spring-final.pdf) · [⬇️ 下载 PDF（75 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2019-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2019-spring-final/2019-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2019-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2019-spring-final-2.pdf)

</div>

【答题中可能用到的数学关系：

$$
\int_{-\infty}^{\infty} e^{-x^2}dx=\sqrt{\pi}\,;\qquad
\int_0^{\infty} x^2e^{-x^2}dx=\frac{\sqrt{\pi} }{4}\,;\qquad
\int_0^{\infty} x^pe^{-x}dx=\Gamma(p+1);
$$

$$
\int_0^{\infty} x^{p-1}\ln[1\pm\lambda e^{-x}]dx=\pm\Gamma(p)\sum_{n=1}^{\infty}n^{-(p+1)}(\mp\lambda)^n;
$$

其中 $\Gamma(p)$ 是欧拉 $\Gamma$ 函数。$\Gamma(p+1)=p\Gamma(p)$；当 $p$ 是整数时 $\Gamma(p+1)=p!$；$\Gamma(1/2)=\sqrt{\pi}$。物理常数：电子电荷 $e=1.602\times10^{-19}$ 库仑；Boltzmann 常数 $k_B=1.3806\times10^{-23}$ J/K。】

- **一、** 考虑恒星里的中性碳原子。碳原子的电子基态能量为零，简并度为 9；第一激发态能量 $\varepsilon=0.82$~eV，简并度为 5。更高能级的能量太大，可以忽略不计。恒星里的碳原子粒子数密度比较小，相互作用以及全同性不重要。

  1. 求恒星的温度为 $T$ 时，碳原子的单粒子配分函数。
  2. 求温度为 $T$ 时处于基态和第一激发态时的碳原子数目之比。
  3. 通过光谱测量，发现某个恒星有 10% 的碳原子处于第一激发态，求该恒星的温度。

- **二、** $N$ 个质量为 $m$ 的原子处于约束势 $V(\mathbf{r})=a|\mathbf{r}|$ 中，其中 $\mathbf{r}$ 是原子位置，$a>0$ 是约束强度。不考虑原子之间的相互作用。

  1. 求温度为 $T$ 时单粒子配分函数。
  2. 求温度为 $T$ 时的内能和热容。
  3. 绝热地把约束强度 $a$ 减低到 $a'$，求末态的最低温度 $T'$。

- **三、** 处于磁场 $B$ 中自旋为 1 的玻色子能量为 $\varepsilon_s(\mathbf{p})=\mathbf{p}^2/2m-\mu_BBs$，其中 $m$ 是粒子质量，$\mu_B$ 是 Bohr 磁矩，$s$ 是自旋量子数，可能取值为 $0,\pm1$。假设粒子数密度为 $n$，且粒子间的相互作用很弱。

  1. 求高温下单位体积内磁矩 $\bar{M}=n\mu\langle s\rangle$ 和线性磁化率 $\chi=\displaystyle\lim_{B\to0}\frac{\bar{M} }{B}$。
  2. 外磁场比较小的情况下（$\mu_BB\ll k_BT$）发生玻色--爱因斯坦凝聚的温度 $T_c$。
  3. 求低温下（$T<T_c$）的单位体积磁矩。

- **四、** $N$ 个无相互作用的自旋为 $1/2$ 的费米子处在一个截面积为 $A$，高度为 $L$ 的柱形容器里。考虑重力场的作用，动量为 $\mathbf{p}$ 位置在 $\mathbf{r}$ 的粒子能量为 $\varepsilon(\mathbf{r},\mathbf{p})=\mathbf{p}^2/2m+mgz$，其中 $m$ 为粒子质量，$g$ 为重力加速度，$0<z<L$。

  1. 求费米能 $\varepsilon_F$，保留到 $mgL$ 的最低非零项。
  2. 求零温下的内能。
  3. 求粒子数密度和高度 $z$ 的关系 $n(z)$。

- **五、** 用如下简化模型考虑 DNA。一条 DNA 由 $N$ 对碱基组成，它只能从一头打开，即只有前面的 $p-1$ 个碱基对相继打开后，第 $p$ 个才能打开。碱基对只能以一种方式结合在一起，此时能量为零；打开一个碱基对需要消耗能量 $\varepsilon$（$>0$），打开后每个碱基可能处于 $G$（$G>1$）个不同的状态。

  1. 求打开 $p$ 个碱基对时需要的能量 $E_p$ 和简并度 $\Omega_p$。
  2. 求温度为 $T$ 时，DNA 的正则配分函数。
  3. 求打开的碱基对的平均个数 $\bar{p}$ 和涨落。
  4. 在热力学极限下，即 $N\to\infty$，体系能否发生相变？如果可以发生相变，求发生相变的温度 $T_c$ 和相变潜热。
