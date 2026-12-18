---
title: "2023 年秋季学期数学分析 B3 期中试卷"
---

# 2023 年秋季学期数学分析 B3 期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b3/2023-fall-midterm-answers) / [试题+答案](/math/mathematical-analysis-b3/2023-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2023-fall-midterm.pdf) · [⬇️ 下载 PDF（50 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2023-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2023-fall-midterm/2023-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2023-fall-midterm.pdf)

</div>

$\mathbb N$ 为正整数集合，$\mathbb Q$ 为有理数集合，$\mathbb R$ 为实数集合。所有函数均取实值。

1. （10 分）证明：$\mathbb R$ 上的函数 $f(x)=x^2\sin\dfrac1x$ 的导函数在原点处不连续。

2. （12 分）设实数列 $\{x_n\}$ 的任意子列都有收敛子列。判断 $\{x_n\}$ 是否有界，并说明理由。

3. （12 分）写出集合 $[0,1]\setminus\mathbb Q$ 的可数开覆盖，它没有有限子覆盖。

4. （30 分）设 $f,g$ 为 $\mathbb R$ 上的 $2\pi$ 周期函数，且在一个周期上黎曼可积。定义 $f$ 与 $g$ 的周期卷积 $f*g$ 为

   $$
   f*g(x)=\int_{-\pi}^{\pi}f(x-y)g(y)\,\mathrm{d} y.
   $$

   称如下三角函数列

   $$
   1,\ \cos x,\ \sin x,\ \cos2x,\ \sin2x,\ \ldots,\ \cos nx,\ \sin nx,\ \ldots
   $$

   中元素的有限实线性组合为三角多项式。

   - (A) $f$ 与任何三角多项式的周期卷积仍为三角多项式。

   - (B) 写出一列三角多项式 $\{K_n(x)\}_{n=1}^{\infty}$，对于任意 $n$ 以及任意 $0<\delta<\pi$ 成立：

     $$
     \begin{cases}0\le K_n(x),\\[2pt]1=\dfrac1\pi\displaystyle\int_{-\pi}^\pi K_n(x)\,\mathrm{d} x,\\[6pt]0=\displaystyle\lim_{n\to\infty}\int_{\delta\le|y|\le\pi}K_n(y)\,\mathrm{d} y.\end{cases}
     $$

   - (C) 设 $f$ 在 $\mathbb R$ 上连续可微。证明：任给 $\epsilon>0$，存在三角多项式 $T$，对于任意 $x\in\mathbb R$，成立 $|f(x)-T(x)|+|f'(x)-T'(x)|<\epsilon$。

5. （12 分）设 $\{x_n\}$ 为 $[0,1]$ 中的点列，$f$ 为 $[0,1]$ 上的连续函数。证明

   $$
   f\left(\limsup_{n\to\infty}x_n\right)\le\limsup_{n\to\infty}f(x_n)
   $$

   并写出使得严格的不等号成立的例子。

6. （12 分）设 $D$ 为 $\mathbb R$ 的非空子集。设 $D$ 上的函数列 $\{f_n\}$ 逐点收敛于 $D$ 上的函数 $f$，并且对于任意 $x\in D$ 与任意收敛于 $x$ 的点列 $\{x_n\}\subset D$，成立

   $$
   \lim_{n\to\infty}f_n(x_n)=f(x).
   $$

   证明：$f$ 连续。

7. （12 分）设 $f:[0,1]\to[0,1]$ 单调递增。证明：存在 $0\le c\le1$ 使得 $f(c)=c$。
