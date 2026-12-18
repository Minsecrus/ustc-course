---
title: "2023 年秋季学期数学分析 B3 期中试卷及参考解答"
---

# 2023 年秋季学期数学分析 B3 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2023-fall-midterm) / [答案](/math/mathematical-analysis-b3/2023-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2023-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（82 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2023-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2023-fall-midterm/2023-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2023-fall-midterm.pdf)

</div>

$\mathbb N$ 为正整数集合，$\mathbb Q$ 为有理数集合，$\mathbb R$ 为实数集合。所有函数均取实值。

1. （10 分）证明：$\mathbb R$ 上的函数 $f(x)=x^2\sin\dfrac1x$ 的导函数在原点处不连续。

   **【解答】** 计算得

   $$
   f'(x)=\begin{cases}2x\sin\dfrac1x-\cos\dfrac1x,&x\ne0,\\[4pt]0,&x=0\end{cases}\quad\text{（4 points）},
   $$

   从而 $f'(x)$ 在 $x=0$ 的极限不存在（3 分），故它在该点不连续（3 分）。

2. （12 分）设实数列 $\{x_n\}$ 的任意子列都有收敛子列。判断 $\{x_n\}$ 是否有界，并说明理由。

   **【解答】** $\{x_n\}$ 必定有界（6 分）。至少有如下两种证明方法。

   **法一** 用反证法。若不然，不妨设它有子列发散到 $+\infty$，那么这个子列没有收敛子列，矛盾（6 分）。

   **法二** 还可用上、下极限证明。取 $\{x_n\}$ 的子列 $\{x_{n_k}\}$ 使得

   $$
   \lim_{k\to\infty}x_{n_k}=\limsup_{n\to\infty}x_n.
   $$

   另一方面，由于 $\{x_{n_k}\}$ 有收敛子列，从而它本身收敛，从而 $\limsup_{n\to\infty}x_n$ 属于 $\mathbb R$（4 分）。类似可证 $\liminf_{n\to\infty}x_n$ 属于 $\mathbb R$，因此 $\{x_n\}$ 有界（2 分）。

3. （12 分）写出集合 $[0,1]\setminus\mathbb Q$ 的可数开覆盖，它没有有限子覆盖。

   **【解答】** 构造可数开覆盖的方法不唯一。造对了就给全分，否则零分。可如下构造：

   $$
   (-\infty,1/2-1/n)\cup(1/2+1/n,+\infty),\qquad n=1,2,\ldots.
   $$

4. （30 分）设 $f,g$ 为 $\mathbb R$ 上的 $2\pi$ 周期函数，且在一个周期上黎曼可积。定义 $f$ 与 $g$ 的周期卷积 $f*g$ 为

   $$
   f*g(x)=\int_{-\pi}^{\pi}f(x-y)g(y)\,\mathrm{d} y.
   $$

   称如下三角函数列

   $$
   1,\ \cos x,\ \sin x,\ \cos2x,\ \sin2x,\ \ldots,\ \cos nx,\ \sin nx,\ \ldots
   $$

   中元素的有限实线性组合为三角多项式。

   **【解答】** 4A、4B 分别是 8 分，4C 为 14 分。证明概要如下。

   - (A) $f$ 与任何三角多项式的周期卷积仍为三角多项式。

     **【解答】** 将三角函数的和角公式代入周期卷积的被积函数里即可（8 分）。

   - (B) 写出一列三角多项式 $\{K_n(x)\}_{n=1}^{\infty}$，对于任意 $n$ 以及任意 $0<\delta<\pi$ 成立：

     $$
     \begin{cases}0\le K_n(x),\\[2pt]1=\dfrac1\pi\displaystyle\int_{-\pi}^\pi K_n(x)\,\mathrm{d} x,\\[6pt]0=\displaystyle\lim_{n\to\infty}\int_{\delta\le|y|\le\pi}K_n(y)\,\mathrm{d} y.\end{cases}
     $$

     **【解答】** Fejér 核

     $$
     \left\{K_n(t)=\frac1{2n+2}\left(\frac{\sin\frac{(n+1)t}2}{\sin\frac t2}\right)^2\right\}_{n=1}^{\infty}
     $$

     即为所求（8 分），分母为零处按连续延拓取值。

   - (C) 设 $f$ 在 $\mathbb R$ 上连续可微。证明：任给 $\epsilon>0$，存在三角多项式 $T$，对于任意 $x\in\mathbb R$，成立 $|f(x)-T(x)|+|f'(x)-T'(x)|<\epsilon$。

     **【解答】** 原评分要点：由 Fejér 定理，$T_n:=f*K_n$ 为一致收敛于 $f$ 的三角多项式（3 分）。模仿课本定理 15.44 的证明，得到 $T_n'$ 等于 $f'*K_n$（8 分）。又由 Fejér 定理知 $T_n'(x)=f'*K_n(x)$ 一致收敛于 $f'(x)$（3 分）。

     详细证明（按 4B 中的归一化）：令 $T_n=\pi^{-1}(f*K_n)$。由 4A 知 $T_n$ 是三角多项式。对任意连续 $2\pi$ 周期函数 $g$，有

     $$
     \pi^{-1}(g*K_n)(x)-g(x)
     =\pi^{-1}\int_{-\pi}^{\pi}[g(x-y)-g(x)]K_n(y)\,\mathrm dy.
     $$

     在 $|y|<\delta$ 部分，利用 $g$ 的一致连续性、$K_n\ge0$ 和 $\pi^{-1}\int K_n=1$，其绝对值可一致控制为任意小量。其余部分的绝对值至多为

     $$
     \frac{2\|g\|_\infty}{\pi}\int_{\delta\le|y|\le\pi}K_n(y)\,\mathrm dy\longrightarrow0
     $$

     （4B）。取 $g=f$ 即得 $T_n$ 一致收敛于 $f$（3 分）。由 $f'$ 连续且周期，$f$ 的差商在平移积分区间内一致趋于 $f'$，可对积分号内求导，故

     $$
     T_n'=\pi^{-1}(f'*K_n)
     $$

     （8 分）。再对 $g=f'$ 使用上述估计，得 $T_n'$ 一致收敛于 $f'$，选 $n$ 使两项一致误差之和小于 $\epsilon$（3 分）。

5. （12 分）设 $\{x_n\}$ 为 $[0,1]$ 中的点列，$f$ 为 $[0,1]$ 上的连续函数。证明

   $$
   f\left(\limsup_{n\to\infty}x_n\right)\le\limsup_{n\to\infty}f(x_n)
   $$

   并写出使得严格的不等号成立的例子。

   **【解答】** 证明不等式 8 分，举例 4 分。

   - 取子列 $\{x_{n_k}\}$ 收敛于 $\limsup_{n\to\infty}x_n\in[0,1]$。由 $f$ 连续，要证的不等式左边等于 $\lim_{k\to\infty}f(x_{n_k})$（4 分）。由上极限的定义得

     $$
     f\left(\limsup_{n\to\infty}x_n\right)=\lim_{k\to\infty}f(x_{n_k})\le\limsup_{n\to\infty}f(x_n)\quad\text{（4 points）}.
     $$

   - 取 $f(x)=1-x$，取 $\{x_n\}$ 形如 $0,1,0,1,\ldots$，那么 $0<1$（4 分）。

6. （12 分）设 $D$ 为 $\mathbb R$ 的非空子集。设 $D$ 上的函数列 $\{f_n\}$ 逐点收敛于 $D$ 上的函数 $f$，并且对于任意 $x\in D$ 与任意收敛于 $x$ 的点列 $\{x_n\}\subset D$，成立

   $$
   \lim_{n\to\infty}f_n(x_n)=f(x).
   $$

   证明：$f$ 连续。

   **【解答】** 这题从课本定理 15.36 的证明改编而来，以下叙述证明概要。
   任给 $x\in D$，任给 $D\ni x_n\to x$（2 分）。任给 $\{f_n\}$ 的子列 $\{f_{n_k}\}$，成立 $f_{n_k}(x_n)\to f(x)$（原文如此，应为 $f_{n_k}(x_k)\to f(x)$）（4 分）。选正整数列 $k_1<k_2<\cdots\nearrow+\infty$，对于任意 $n$，成立

   $$
   |f_{k_n}(x_n)-f(x_n)|<\frac1n\quad\text{（3 point）}.
   $$

   最后，$|f(x_n)-f(x)|\le|f(x_n)-f_{n_k}(x_n)|+|f_{k_n}(x_n)-f(x)|\to0$（原文如此，第一项应为 $|f(x_n)-f_{k_n}(x_n)|$）（3 分）。

7. （12 分）设 $f:[0,1]\to[0,1]$ 单调递增。证明：存在 $0\le c\le1$ 使得 $f(c)=c$。

   **【解答】** 不妨设 $f(0)>0$，令 $c:=\sup\{x\in[0,1]:f(x)\ge x\}$，断言 $f(c)=c$（6 分）。
   事实上，取 $\{x_n\}\subset[0,1]$，使得 $f(x_n)\ge x_n$ 且 $x_n\nearrow c-0$。由 $f$ 单调增，得

   $$
   c\leftarrow x_n\le f(x_n)\nearrow f(c-0)\le f(c),
   $$

   从而得 $f(c)\ge c$（3 分）。
   若 $f(c)>c$，因为 $f(1)\le1$，知 $c<1$。由 $f$ 单调增，存在 $f(c)-c>\delta>0$，对于任意 $x\in(c,c+\delta)$，成立 $f(x)\ge f(c)>c+\delta>x$，矛盾（3 分）。

   **另一写法。**令 $A=\{x\in[0,1]:f(x)\ge x\}$。因 $0\in A$，可令 $c=\sup A$。任取 $x\in A$，由 $x\le c$ 和 $f$ 的单调性，$x\le f(x)\le f(c)$。故 $f(c)$ 是 $A$ 的上界，$f(c)\ge c$。若 $f(c)>c$，取 $c<t<f(c)\le1$，则 $f(t)\ge f(c)>t$，故 $t\in A$，与 $t>c=\sup A$ 矛盾。因此 $f(c)=c$。
