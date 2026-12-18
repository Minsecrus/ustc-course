---
title: "2020 年秋季学期量子力学（A）期末试卷（杨焕雄班）"
---

# 2020 年秋季学期量子力学（A）期末试卷（杨焕雄班）

<div class="exam-links">

阅读：**试题** / [答案](/physics/quantum-mechanics/2020-fall-final-answers) / [试题+答案](/physics/quantum-mechanics/2020-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2020-fall-final.pdf) · [⬇️ 下载 PDF（83 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2020-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2020-fall-final/2020-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2020-fall-final.pdf)

</div>

## 一、必做题（共 3 题，总分 52）

1. 某微观粒子的量子态由球坐标系中的波函数

   $$
   \psi(\vec r)=\frac{1}{\sqrt{4\pi} }F(r)\left[\sin\theta\exp(i\phi)+\cos\theta\right]
   $$

   描写，式中 $\theta$ 与 $\phi$ 分别是位置矢量 $\vec r$ 的极角和方位角，$r=|\vec r|$. 假设径向波函数 $F(r)$ 已满足归一化条件：

   $$
   \int_0^\infty\left[F(r)\right]^2r^2dr=1
   $$

   1 （5 分）倘若在 $\psi(\vec r)$ 态下测量粒子的轨道角动量第三分量 $L_z$，请问有哪些可能的测量值？（5 分）各个测量值出现的概率是多少？

   2 （5 分）请计算 $\psi(\vec r)$ 态下 $L_z$ 的系综平均值。

2. 一个电荷为 $q$ 的带电粒子在 $x,y$ 平面运动。沿 $z$ 方向外加匀强磁场。该系统的哈密顿量为，

   $$
   H=\frac{1}{2m}(p_x+qyB/2)^2+\frac{1}{2m}(p_y-qxB/2)^2
   $$

   其中 $B$ 为磁感应强度。

   1（10 分）证明哈密顿量与角动量算符第三分量对易，$[H,\ L_3]=0$，其中

   $$
   L_3=xp_y-yp_x
   $$

   2（10 分）量子态 $|\psi\rangle$ 满足，

   $$
   H|\psi\rangle=\frac12\frac{qB\hbar}{m}|\psi\rangle,\quad L_3|\psi\rangle=\hbar|\psi\rangle
   $$

   求解 $|\psi\rangle$ 的波函数 $\psi(x,y)$（不必归一化）。

3. 考虑一维简谐振子，其哈密顿算符是：

   $$
   \hat H=\frac{\hat p^2}{2m}+\frac12m\omega^2\hat x^2
   $$

   式中 $m$ 与 $\omega$ 分别是振子的质量和角频率。假设 $t=0$ 时刻振子的状态可以表达为波函数

   $$
   \psi(x,0)=\cos\alpha\,\psi_0(x)+i\sin\alpha\,\psi_1(x)
   $$

   此处 $\alpha$ 为一实参数，$\psi_0(x)$ 和 $\psi_1(x)$ 分别是简谐振子基态和第一激发态的归一化能量本征函数。

   3（5 分）求 $t>0$ 时刻的状态波函数 $\psi(x,\ t)$.

   4（10 分）给出 $t>0$ 时刻振子位置坐标与动量的期望值。这两个期望值各自在什么条件下达到它们的最大值？

   5（2 分）描写该量子体系随时间演化过程中的表现行为。

   （本题小问编号 345 原文如此）

## 二、选做题（请在如下 4 题中任选 3 题进行解答，每题 16 分，共 48 分）

1. 两个质量为 $m$、自旋为 $\dfrac12$ 的全同费米子被限制在一维无限深势阱中运动，

   $$
   V(x,\ \vec s_1,\ \vec s_2)=\begin{cases}+\infty, & x\le0\ \&\ x\ge a\\[4pt] -\alpha\dfrac{4\pi^2}{ma^2}\ \vec s_1\cdot\vec s_2, & 0<x<a\end{cases}
   $$

   其中 $\vec s_1$ 和 $\vec s_2$ 分别是二费米子的自旋角动量算符，$\alpha$ 为一无量纲的耦合常数且 $\alpha>0$. 假设对此体系的总自旋角动量的 $z$ 分量进行了一次测量并得到了测量值 $S_z=\hbar$. 请求出本次测量结束瞬间（约定为 $t=0$ 时刻）体系完整的基态波函数（10 分）与基态能量（6 分）。

2. 质量为 $\mu$ 的微观粒子被势能为

   $$
   V(x)=\frac12\mu\omega^2x^2+\alpha\sqrt{\frac{8\mu^3\omega^5}{\hbar} }\ x^3
   $$

   的势场限制在 $x$ 轴上运动并处于束缚态，式中 $\alpha$ 为一无量纲常数且 $0<\alpha\ll1$.

   1 （8 分）已知辅助哈密顿算符

   $$
   \hat H_0=\frac{\hat p^2}{2\mu}+\frac12\mu\omega^2x^2
   $$

   的本征值方程是 $\hat H_0|n\rangle=\left(n+\dfrac12\right)\hbar\omega|n\rangle$，$n=0,\ 1,\ 2,\ \cdots$. 请计算力学量算符 $x^3$ 在 $\hat H_0$ 的任意两个本征态 $|m\rangle$ 与 $|n\rangle$ 之间的矩阵元 $\langle m|x^3|n\rangle$.

   2 （8 分）精确到非简并微扰论的二级近似，求出哈密顿算符

   $$
   \hat H=\frac{\hat p^2}{2\mu}+\frac12\mu\omega^2x^2+\alpha\sqrt{\frac{8\mu^3\omega^5}{\hbar} }\ x^3
   $$

   的本征值。

3. 质量为 $\mu$、动量为 $\hbar\vec k$ 的非相对论微观粒子在中心力场

   $$
   V(r)=\frac{V_0}{\alpha r}\exp(-\alpha r),\qquad V_0>0,\quad\alpha>0
   $$

   中与靶粒子发生了弹性碰撞。请使用波恩一级近似计算散射振幅（10 分）与微分散射截面（6 分）。

4. 假设在自旋为 $\dfrac12$ 的微观粒子的自旋态上相继进行了两次测量。

   1 第一次测量中我们企图测量粒子自旋角动量的笛卡尔直角分量代数和 $S_x+S_z$，请问有哪些可能的测量值（6 分）？

   2 倘若第一次测量结束后粒子处在自旋态

   $$
   \psi_1=\frac12\begin{pmatrix}\sqrt{2+\sqrt2}\\\sqrt{2-\sqrt2}\end{pmatrix}
   $$

   请问 $S_x+S_z$ 的测量值是什么（5 分）？

   3 对于处在 $\psi_1$ 态的粒子我们进行第二次测量，但这次测量的力学量是粒子的自旋角动量直角分量 $S_z$. 请问测量结果为 $\pm\hbar/2$ 的概率分别是多少（5 分）？
