---
title: "2024 年秋季学期数学分析 B3 期中试卷参考解答"
---

# 2024 年秋季学期数学分析 B3 期中试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2024-fall-midterm) / **答案** / [试题+答案](/math/mathematical-analysis-b3/2024-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2024-fall-midterm-answers.pdf) · [⬇️ 下载 PDF（73 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2024-fall-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2024-fall-midterm/2024-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2024-fall-midterm.pdf)

</div>

1.

   - (1) （原参考解答此小问略，以下为补充解答。）

     实数 $a$ 是数列 $\{x_n\}$ 的极限点，是指

     $$
     \forall\epsilon>0,\ \forall N\in\mathbb{N},\ \exists n\ge N,\qquad |x_n-a|<\epsilon.
     $$

     等价地，存在严格递增指标子列 $x_{n_k}\to a$；这里允许 $x_{n_k}=a$。

     实数 $a$ 是集合 $A\subset\mathbb{R}$ 的聚点，是指

     $$
     \forall\epsilon>0,\ \exists y\in A,\qquad 0<|y-a|<\epsilon.
     $$

     即 $a$ 的每个去心邻域都与 $A$ 相交，且不要求 $a\in A$。

   - (2) （原参考解答此小问略，以下为补充解答。）

     令 $S=\{x_1,x_2,\cdots\}$。任给 $\epsilon>0$，由 $y_n\to a$，存在 $N$ 使 $n\ge N$ 时 $|y_n-a|<\epsilon$。由于 $y_n$ 两两不同，至多一项等于 $a$，故可取 $n_0\ge N$ 使 $y_{n_0}\ne a$。于是

     $$
     y_{n_0}\in S,\qquad 0<|y_{n_0}-a|<\epsilon.
     $$

     所以 $a$ 的每个去心邻域都与 $S$ 相交，$a$ 是 $S$ 的聚点。

   - (3) 设数列 $\{x_n\}$ 的上极限为 $b$，下极限为 $a$。如果 $a=b$，那么数列收敛，自明。（2 分）以下设 $a<b$，并用反证法。设存在 $c\in(a,b)$ 不是该数列的极限点。那么存在 $\epsilon>0$ 使得：

     - $[c-\epsilon,c+\epsilon]\subset(a,b)$；
     - 当 $n$ 充分大时，数列 $\{x_n\}$ 中仅有限多项落在区间 $(c-\epsilon,c+\epsilon)$ 里，不妨设数列的每一项都不在该区间里；
     - 当 $n$ 充分大时，$|x_n-x_{n+1}|<\epsilon$。（4 分）

     回忆数列的上极限为 $b>c-\epsilon$，下极限为 $a<c-\epsilon$。对于任意 $n$，要么 $x_n\le c-\epsilon$，要么 $x_n\ge c+\epsilon$；并且这两个条件给出下标集 $\mathbb{N}$ 的由两个无限子集构成的分拆（2 分）。于是可取严格单调增的正整数列 $\{n_k\}$，使得对于任意 $k$，成立 $x_{n_k}\le c-\epsilon$ 与 $x_{n_k+1}\ge c+\epsilon$。于是 $|x_{n_k}-x_{n_k+1}|\ge2\epsilon$，矛盾（2 分）。

2.

   - (1) 由 $f(a)=f(b)=0$ 得 $B\subset(a,b)$（1 分）。记 $f$ 在 $(a,b)$ 上的限制函数为 $g$，则 $g$ 连续（2 分）。$B$ 等于开集 $\mathbb{R}\setminus\{0\}$ 在 $g$ 下的原像，所以 $B$ 是开集（2 分）。

   - (2) 由开集结构定理，$B$ 可以写成至多可数个两两不交的开区间之并（3 分）。

     以下用反证法证明 $B$ 一定是可数个两两不交的开区间之并：$B=\bigcup_{n=1}^{\infty}(a_n,b_n)$。假设 $B$ 是有限个两两不交的开区间的并，不妨设 $B=(a_1,b_1)\cup(a_2,b_2)$，其中 $a\le a_1<b_1\le a_2<b_2\le b$。如果 $b_1<a_2$，那么不可数集合 $[b_1,a_2]$ 包含于 $f^{-1}(0)$，矛盾。类似可得，$a=a_1$ 与 $b_2=b$，那么 $f^{-1}(0)$ 为有限集合 $\{a,b_1,b\}$，亦矛盾。（4 分）

     因 $B$ 包含于 $(a,b)$，得 $\sum_{n=1}^{\infty}(b_n-a_n)\le b-a$，从而 $b_n-a_n\to0$（3 分）。

   - (3) 约化为证明“收敛于零的正数列 $\{c_n\}$ 有最大项”。事实上，存在 $N$，对于任意 $n>N$，成立 $c_n<c_1$（3 分）。那么数列 $\{c_n\}$ 里的最大项等于 $\max\bigl(c_1,\ldots,c_N\bigr)$（2 分）。

   - (4) 不妨设 $c=b_1-a_1$ 是数列 $\{b_n-a_n\}$ 的最大项。由 $B$ 的定义，$f(a_1)=f(b_1)=0$，且 $f$ 在开区间 $(a_1,b_1)$ 上恒正或者恒负，不妨设为恒正（4 分）。任取 $\lambda\in(0,c)$，易见

     $$
     f(a_1)-f(a_1+\lambda)=-f(a_1+\lambda)<0,\qquad f(b_1-\lambda)-f(b_1)=f(b_1-\lambda)>0\quad\text{（3 分）}.
     $$

     利用介值定理，存在 $x\in(a_1,b_1-\lambda)$，使得 $f(x)-f(x+\lambda)=0$（3 分）。

3. 此题由 Weyl 等分布原理改编而成。

   - (1) 由 $\gamma$ 为无理数，对于任意非零整数 $k$，都有 $1-e^{2\pi\mathrm{i} k\gamma}\ne0$（5 分）。再由等比级数求和公式得证（5 分）。

   - (2) 构造过程如下图所示，酌情给分。

     <div class="tikz-fig"><img src="/assets/math/mathematical-analysis-b3/2024-fall-midterm-answers-fig-01.svg" alt="图 1" /></div>

   - (3) 称集合 $\{e^{2\pi\mathrm{i} kx}:k\in\mathbb{Z}\}$ 中函数的有限线性组合为三角多项式。任给 $\epsilon>0$，由 Fejér 定理，存在三角多项式 $P(x)$，使得对于任意 $x\in\mathbb{R}$ 成立 $|f(x)-P(x)|<\epsilon/3$（4 分）。经计算知，恒等式对三角多项式成立；当 $N$ 充分大时，有

     $$
     \left|\frac1N\sum_{n=1}^{N}P(n\gamma)-\int_0^1P(x)\,\mathrm{d} x\right|<\frac\epsilon3\quad\text{（3 分）}.
     $$

     最后，由三角不等式得

     $$
     \begin{aligned}
     \left|\frac1N\sum_{n=1}^{N}f(n\gamma)-\int_0^1f(x)\,\mathrm{d} x\right|
     &\le\frac1N\sum_{n=1}^{N}|f(n\gamma)-P(n\gamma)|+{}\\
     &\quad+\left|\frac1N\sum_{n=1}^{N}P(n\gamma)-\int_0^1P(x)\,\mathrm{d} x\right|+{}\\
     &\quad+\int_0^1|P(x)-f(x)|\,\mathrm{d} x\\
     &<\epsilon,
     \end{aligned}
     $$

     （3 分）。

   - (4) 记 $S_N=\dfrac1N\displaystyle\sum_{n=1}^{N}\chi_{(a,b)}(n\gamma)$。任给 $\epsilon>0$，由 (2) 得

     $$
     \frac1N\sum_{n=1}^{N}f_\epsilon^-(n\gamma)\le S_N\le\frac1N\sum_{n=1}^{N}f_\epsilon^+(n\gamma)\quad\text{（3 分）}.
     $$

     利用 (2--3) 得 $b-a-2\epsilon\le\liminf_{N\to\infty}S_N$，$\limsup_{N\to\infty}S_N\le b-a+2\epsilon$（5 分）。由 $\epsilon>0$ 的任意性，得 $\lim_{N\to\infty}S_N=b-a$（2 分）。
