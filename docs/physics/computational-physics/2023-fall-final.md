---
title: "2023 年秋季学期计算物理（B）期末试卷（吴雨生班）（回忆版）"
---

# 2023 年秋季学期计算物理（B）期末试卷（吴雨生班）（回忆版）

<div class="exam-links">

阅读：**试题** / [答案](/physics/computational-physics/2023-fall-final-answers) / [试题+答案](/physics/computational-physics/2023-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2023-fall-final.pdf) · [⬇️ 下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2023-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2023-fall-final/2023-fall-final.tex) · [🗂️ 原合集（第 15-21 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

### 题 1. 蒙特卡洛方法

考虑在高能物理中描述不稳定粒子的不变质量谱的 Breit--Wigner 分布

$$
f(x)=\frac{k}{(x^2-m^2)^2+m^2\Gamma^2},\qquad x\in[m,+\infty),
$$

其中 $k$ 为归一化常数。

- (1) 使用第一类舍选法对 $f(x)$ 抽样，给出抽样效率并探讨如何优化抽样范围。

- (2) 使用第二类舍选法对 $f(x)$ 抽样，$h(x)=\dfrac{m}{x^2}$，给出抽样效率并探讨与 (1) 的区别。

### 题 2. 蒙特卡洛方法

- (1) 对 $f(x)=n(1-e^{-x})^{n-1}e^{-x},\ n\in\mathbb{N}^+,\ x\in[0,\infty)$，证明 $x$ 的抽样方法为

  $$
  x=\max\{-\ln\xi_1,-\ln\xi_2,\dots,-\ln\xi_n\},\qquad \xi_i\in[0,1].
  $$

- (2) 利用 (1) 中结论，结合叠加原理，对满足如下分布密度函数的随机变量进行抽样，画出流程框图或写出抽样步骤：

  $$
  f(x)=\frac32\bigl(e^{-x}-2e^{-2x}+e^{-3x}\bigr)+\frac{1}{\sqrt{2\pi} }e^{-x^2/2}.
  $$

### 题 3. 蒙特卡洛方法

在 2D-Ising Model 中，$H(\vec s,\vec J)=-\dfrac12\sum_{i\ne j}J_{ij}s_is_j$。系统在温度 $T$ 下为平衡态，系统态满足 Boltzmann 分布 $\sim\dfrac1Z e^{-H(\vec s,\vec J)/(k_BT)}$。写出用 Metropolis 方法完成系统态抽样的步骤，给出系统总磁矩的期望，探讨其与温度的依赖关系。

### 题 4. 数值微分方程

- (1) 推导二阶 Runge--Kutta 公式。

- (2) 用有限元法求解一类 Poisson 方程

  $$
  \nabla^2\phi=-\frac{\rho}{\epsilon},\qquad \phi|_L=\phi_0,
  $$

  其 $\delta I(\phi)=0$ 的泛函为

  $$
  I(\phi)=\int_D\Bigl[\frac{\epsilon}{2}(\nabla\phi)^2-\rho\phi\Bigr]dS.
  $$

### 题 5. 分子动力学

- (1) 将边长为 $L$ 的正方形区域均匀划分为 100 格子，每格中央有一粒子，$r_c=0.35L$。使用周期性边界条件和最小像力约定，请问多少粒子与最右侧粒子有相互作用。

- (2) 什么是对关联函数？写出 Lennard--Jones 势下对关联函数随距离变化的特征。

- (3) 写出求解 Verlet 速度形式的基本流程。

### 题 6. 变分法与 Mathematica

有球对称势能函数

$$
\hat H=-\frac{\nabla^2}{2\mu}+ar^3,
$$

试探基函数为

$$
\Psi_0(r,\lambda)=\frac{\lambda^{3/2} }{\sqrt{\pi} }e^{-\lambda r},\qquad
\Psi_1(r,\lambda)=\frac{\lambda^{3/2} }{\sqrt{3\pi} }(3-2\lambda r)e^{-\lambda r}.
$$

- (1) 写出 $\lambda$ 与 $a$ 的量纲。

- (2) 写出验证基函数归一化与正交性的 Mathematica 代码。

- (3) 写出用变分法计算系统基态能量上限的 Mathematica 代码。

### 题 7. 机器学习

- (1) 以下哪些选项是正确的：

  - (a) 无监督学习可以预言数据类别。
  - (b) 随机梯度下降法需要更大样本完成训练。
  - (c) 数据个数远多于特征数时为稀疏情形。
  - (d) 逻辑回归可以通过将 Softmax 函数作用线性回归实现。
  - (e) 决策树的末端叶子处 Gini 杂度为 0。
  - (f) 神经元网络反向传播用来计算代价函数梯度。

- (2) 写出决定系数公式，并说明如何用其判断训练优度。

- (3) 有如下数据集，用其训练一神经元网络对数据进行分类。写出具体流程、网络结构、代价函数与传递系数。

  | 数据 $X$ | 标签 |
  | --- | --- |
  | $\{1,2,3\}$ | A |
  | $\{2,3,5\}$ | A |
  | $\{3,4,5\}$ | A |
  | $\{7,8,9\}$ | A |
  | $\{-1,2,3\}$ | B |
  | $\{2,-4,5\}$ | B |
  | $\{3,7,-9\}$ | B |
  | $\{-2,8,-7\}$ | B |
