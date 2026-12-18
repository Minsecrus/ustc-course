---
title: "2022 年秋季学期数学分析 B3 期中试卷"
---

# 2022 年秋季学期数学分析 B3 期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b3/2022-fall-midterm-answers) / [试题+答案](/math/mathematical-analysis-b3/2022-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2022-fall-midterm.pdf) · [⬇️ 下载 PDF（58 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2022-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2022-fall-midterm/2022-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2022-fall-midterm.pdf)

</div>

$\mathbb N$ 为正整数集合，$\mathbb Z$ 为整数集合，$\mathbb Q$ 为有理数集合，$\mathbb R$ 为实数集合。

1. （10 分）求极限 $\displaystyle\lim_{x\to0}x^2\sin\frac1{x^2}$ 并用 $\epsilon-\delta$ 语言写出详细过程。

2. （10 分）直接写出集合 $(0,1)$ 的可数开覆盖，它没有有限子覆盖。

3. （12 分）设 $\varphi:\mathbb N\to\mathbb N$ 为单射。求极限 $\lim\limits_{n\to+\infty}\varphi(n)$ 并说明理由。

4. （12 分）设 $f$ 为开区间 $I$ 上的单调增函数并且 $f(I)$ 也是开区间。证明 $f$ 连续。

5. （12 分）设 $[a,b]$ 为紧致区间。证明：存在由 $[a,b]$ 上的多项式构成的可数集合 $\mathcal P$，对于任意 $[a,b]$ 上的实值连续函数 $f$，成立

   $$
   \inf\left\{\sup_{x\in[a,b]}|f(x)-Q(x)|:Q\in\mathcal P\right\}=0.
   $$

6. （18 分）设 $D$ 为 $\mathbb R$ 的不可数子集，设函数列 $\{f_k\}_{k=1}^{\infty}$ 满足：

   - （逐点有界）对任意 $x\in D$，存在实数 $M(x)$ 使得 $\sup_{k\in\mathbb N}|f_k(x)|\le M(x)$；
   - （逐点等度连续）对于任意 $x\in D$ 与任意 $\epsilon>0$，存在与 $x$ 和 $\epsilon$ 都有关系的 $\delta>0$，使得对于所有 $k$ 和 $D$ 中与 $x$ 距离小于 $\delta$ 的 $y$，都有 $|f_k(y)-f_k(x)|<\epsilon$。

   证明如下两个结论：

   - (a) $D$ 有可数稠密子集 $E$；

   - (b) 存在 $\{f_k\}$ 的子列 $\{f_{n_k}\}$ 在 $D$ 上逐点收敛。

7. （16 分）设 $f$ 是 $\mathbb R$ 上的 $2\pi$ 周期、实值连续函数，它的傅立叶级数为

   $$
   \frac{a_0}2+\sum_{n=1}^{\infty}\bigl(a_n\cos nx+b_n\sin nx\bigr).
   $$

   称实数列 $\{x_n\}$ 速降，是指对于任意 $A>0$，都有

   $$
   \lim_{n\to\infty}n^Ax_n=0.
   $$

   证明：$f$ 在 $\mathbb R$ 上任意次连续可微当且仅当 $\{a_n\}$ 与 $\{b_n\}$ 均为速降数列。

8. （10 分）设 $1$ 是实直线上函数 $(x)$ 的周期，且 $(x)$ 还满足

   $$
   (x):=\begin{cases}x&\text{if }-1/2<x<1/2;\\0&\text{if }x=1/2.\end{cases}
   $$

   - (a) 对于 $k\in\mathbb N$，求函数 $(kx)$ 的不连续点集合并求它在每个不连续点处的左右极限。

   - (b) 记 $\mathcal O$ 为所有奇整数的集合。证明黎曼函数

     $$
     R(x)=\sum_{n=1}^{\infty}\frac{(nx)}{n^2}
     $$

     的不连续点集合恰为 $D:=\left\{\dfrac p{2k}:k\in\mathbb N,\ p\in\mathcal O\right\}$，并求它在每个不连续点处的跳跃。

     **提示：**$1+\dfrac19+\dfrac1{25}+\cdots=\dfrac{\pi^2}8$。
