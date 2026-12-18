---
title: "第 5 届全国大学生数学竞赛决赛（数学类高年级组）试卷"
---

# 第 5 届全国大学生数学竞赛决赛（数学类高年级组）试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/cmc/cmc-05-final-math-upper-answers) / [试题+答案](/math/cmc/cmc-05-final-math-upper-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-05-final-math-upper.pdf) · [⬇️ 下载 PDF（82 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-05-final-math-upper.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-05-final-math-upper/cmc-05-final-math-upper.tex) · [🗂️ 原合集（第 39-40 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 247-254 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（本题 15 分）

设 $S$ 为 $\mathbb{R}^3$ 中的抛物面 $z=\dfrac12\left(x^2+y^2\right)$，$P=(a,b,c)$ 为 $S$ 外一固定点，满足 $a^2+b^2>2c$. 过 $P$ 作 $S$ 的所有切线. 证明：这些切线的切点落在同一张平面上.

## 二、（本题 15 分）

设实二次型 $f(x_1,x_2,x_3,x_4)=x^TAx$，其中

$$
x=\begin{pmatrix}x_1\\x_2\\x_3\\x_4\end{pmatrix},\quad
A=\begin{pmatrix}2&a_0&2&-2\\a&0&b&c\\d&e&0&f\\g&h&k&4\end{pmatrix},
$$

$a_0,a,b,c,d,e,f,g,h,k$ 皆为实数. 已知 $\lambda_1=2$ 是 $A$ 的一个几何重数为 3 的特征值. 试回答以下问题：

- (1) $A$ 能否相似于对角矩阵；若能，请给出证明；若不能，请给出例子；
- (2) 当 $a_0=2$ 时，试求 $f(x_1,x_2,x_3,x_4)$ 在正交变换下的标准型.

## 三、（本题 20 分）

设 $f(x)$ 是 $[0,+\infty)$ 上非负可导函数，

$$
f(0)=0,\ f'(x)\le\frac12.
$$

假设 $\displaystyle\int_0^{+\infty}f(x)\,\mathrm{d} x$ 收敛. 求证：对于任意 $\alpha>1$，$\displaystyle\int_0^{+\infty}f^{\alpha}(x)\,\mathrm{d} x$ 也收敛，并且

$$
\int_0^{+\infty}f^{\alpha}(x)\,\mathrm{d} x\le\left(\int_0^{+\infty}f(x)\,\mathrm{d} x\right)^{\beta},\quad \beta=\frac{\alpha+1}{2}.
$$

## 四、（本题 20 分）

对多项式 $f(x)$，记 $\mathrm{d}(f)$ 表示其最大和最小实根之间的距离. 设 $n\ge2$ 为自然数. 求最大实数 $C$，使得对任意所有根都是实数的 $n$ 次多项式 $f(x)$，都有

$$
\mathrm{d}(f')\ge C\,\mathrm{d}(f).
$$

## 五、（常微分方程 15 分）

设 $f(x,y)$ 为 $[a,b]\times R$ 上关于 $y$ 单调下降的二元函数. 设 $y=y(x)$，$z=z(x)$ 是可微函数，且满足：

$$
y'=f(x,y),\ z'\le f(x,z),\ x\in[a,b]
$$

已知 $z(a)\le y(a)$. 求证：$z(x)\le y(x)$，$x\in[a,b]$.

## 六、（复变函数 15 分）

设 $D=\{z\in C:|z|<1\}$ 是单位圆盘，非常数函数 $f(z)$ 在 $\bar D$ 上解析，且当 $|z|=1$ 时，$|f(z)|=1$. 证明：$f(D)=D$.

## 七、（实变函数 15 分）

设 $E_k$ 是一列可测集，$f\in L_{\left(\bigcup_{k=1}^{\infty}E_k\right)}$.

1. 令 $A=\varlimsup\limits_{k\to\infty}E_k$，证明 $\displaystyle\int_A f(x)\,\mathrm{d} m=\lim_{n\to\infty}\int_{\bigcup_{k=n}^{\infty}E_k}f(x)\,\mathrm{d} m$.
2. 令 $B=\varliminf\limits_{k\to\infty}E_k$，证明 $\displaystyle\int_B f(x)\,\mathrm{d} m=\lim_{n\to\infty}\int_{\bigcap_{k=n}^{\infty}E_k}f(x)\,\mathrm{d} m$.
3. 如果 $\{E_k\}$ 是单调的. 求证：$\lim\limits_{k\to\infty}E_k=E$ 存在，且有

   $$
   \int_E f(x)\,\mathrm{d} m=\lim_{k\to\infty}\int_{E_k}f(x)\,\mathrm{d} m.
   $$

## 八、（微分几何 15 分）

设 $\Gamma$ 是三维欧氏空间中一张平面上的一条抛物线，$l$ 是 $\Gamma$ 的准线. 将 $\Gamma$ 绕其准线 $l$ 旋转一周，得到旋转曲面 $S$. 求 $S$ 的两个主曲率的比值.

## 九、（概率统计 15 分）

一只盒子中装有标上 1 到 $N$ 的 $N$ 张票券，有放回地一张一张的抽取，若我们想收集 $r$ 张不同的票券，则要期望抽多少次才能得到它们？当然假设取得每张票券是等可能的，各次抽取是独立的.

## 十、（抽象代数 15 分）

设群 $G=AB$，其中 $A,B$ 均为 $G$ 的 Abel 子群，且 $AB=BA$. $\forall g_1,g_2\in G$，用 $[g_1,g_2]$ 表示换位子，即 $[g_1,g_2]=g_1g_2g_1^{-1}g_2^{-1}$，$G'$ 表示 $G$ 的换位子群（即由 $G$ 的换位子所生成的子群）. 证明：

- (a) $\forall a,x\in A$，$\forall b,y\in B$ 有下式成立：

  $$
  \left[x^{-1},y^{-1}\right][a,b]\left[x^{-1},y^{-1}\right]^{-1}=[a,b].
  $$

- (b) $G'$ 为 Abel 群.

## 十一、（数值分析 15 分）

给定多项式序列

$$
\begin{aligned}
&T_0(x)=1,\ T_1(x)=x,\\
&T_{n+1}(x)=2xT_n(x)-T_{n-1}(x),\ n=1,2,\cdots
\end{aligned}
$$

求证：

- (1) 当 $x\in[-1,1]$ 时，$T_n(x)=\cos(n\arccos x)$.
- (2) 设 $C[-1,1]$ 是区间 $[-1,1]$ 上连续函数构成的内积空间，其中内积定义为

  $$
  \langle f,g\rangle:=\int_{-1}^{1}\frac{f(x)g(x)}{\sqrt{1-x^2} }\,\mathrm{d} x,
  $$

  则 $T_n(x)$ 是该内积空间的正交多项式，即当 $n\ne m$ 时，$\langle T_n(x),T_m(x)\rangle=0$.
- (3) 设 $P(x)$ 是次数为 $n$ 的首项系数为 1 的多项式，求证：$\|P(x)\|_\infty\ge\dfrac{1}{2^{n-1} }$ 且等号成立当且仅当 $P(x)=\dfrac{1}{2^{n-1} }T_n(x)$，这里 $\|P(x)\|_\infty=\max\limits_{x\in[-1,1]}|P(x)|$.
