---
title: "2024 年秋季学期计算物理（B）期末试卷（魏逸丰班）（回忆版）"
---

# 2024 年秋季学期计算物理（B）期末试卷（魏逸丰班）（回忆版）

<div class="exam-links">

阅读：**试题** / [答案](/physics/computational-physics/2024-fall-final-answers) / [试题+答案](/physics/computational-physics/2024-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2024-fall-final.pdf) · [⬇️ 下载 PDF（72 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2024-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2024-fall-final/2024-fall-final.tex) · [🗂️ 原合集（第 21-24 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

### 题 1. 蒙特卡洛方法

取 $a=137,\ c=187,\ m=256,\ x_0=1$，用线性同余法产生伪随机数。令

$$
x_{n+1}=(ax_n+c)\bmod m,\qquad \xi_n=\frac{x_n}{m}.
$$

写出二维点列 $\{(\xi_n,\xi_{n+1})\}_{n\ge0}$ 的生成方法，并给出前若干个点。

### 题 2. 蒙特卡洛方法

描述抽样与估计步骤。

- (1) 抽样指数分布 $f(x)=\lambda e^{-\lambda x},\ x\in[0,\infty),\ \lambda>0$。

- (2) 重要抽样法：用第一问的指数随机数产生器求积分 $\displaystyle\int_0^{+\infty}x^{3/2}e^{-x}\,dx$。

### 题 3. 蒙特卡洛方法

二维 Ising 模型中，设 $H(s)=-J\sum_{\langle i,j\rangle}s_is_j,\ P(s)\propto e^{-H(s)/(k_BT)}$。用 Metropolis 方法求总磁矩 $M=\sum_i s_i$ 的期望。讨论配分函数 $Z$ 未知是否会影响抽样。

### 题 4. 数值微分方程

- (1) 对 $\nabla^2u=f(x,y)$，设二维均匀直角网格步长为 $h_x,h_y$，写出二阶中心差分形式和五点差分格式。

- (2) 比较有限差分法和有限元法的异同。

### 题 5. 分子动力学

设二维正方形周期元胞边长为 $L=10$，均匀划分为 $10\times10$ 个小格，每个小格中心放置一个粒子，目标粒子为右下角粒子。考虑最小像力约定和周期性边界条件，截断距离为 $r_c=3$。判断目标粒子和哪些粒子有相互作用，并写出 Verlet 方法。

### 题 6. 机器学习

判断下列操作可以改善欠拟合还是过拟合：增大正则化系数、减小正则化系数、增加训练样本、添加新特征、增大模型复杂度。

### 题 7. 机器学习

给定 $x,w_1,w_2,w_3,b_1,b_2,b_3,y$，网络结构取为一维前馈链

$$
x\longrightarrow a^{[1]}\longrightarrow a^{[2]}\longrightarrow\hat y,
$$

其中隐藏层 $g(z)=\dfrac{1}{1+e^{-z} }$，输出层 $f(z)=z$，误差函数 $J=\dfrac12(\hat y-y)^2$。

- (1) 求隐藏层和输出层的值 $a^{[1]},a^{[2]},\hat y$。

- (2) 写出反向传播的表达式，并说明其中超参数 $\alpha$ 是什么。

- (3) 计算 $J$ 对 $\hat y,a^{[2]},a^{[1]}$ 的偏导：$\dfrac{\partial J}{\partial\hat y},\dfrac{\partial J}{\partial a^{[2]} },\dfrac{\partial J}{\partial a^{[1]} }$。

- (4) 计算 $J$ 对 $w_1,w_2,w_3,b_1,b_2,b_3$ 的偏导。
