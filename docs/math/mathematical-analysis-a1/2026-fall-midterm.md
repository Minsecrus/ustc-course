---
title: "2026 年秋季学期数学分析 A1 期中试卷"
---

# 2026 年秋季学期数学分析 A1 期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a1/2026-fall-midterm-answers) / [试题+答案](/math/mathematical-analysis-a1/2026-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2026-fall-midterm.pdf) · [⬇️ 下载 PDF（47 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2026-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2026-fall-midterm/2026-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2026-fall-midterm.pdf)

</div>

本试卷共 10 题，每题 10 分. 全卷满分 100 分.

1. $A\subseteq\mathbb{R}$. 设 $d(x)=\inf\limits_{a\in A}|x-a|$.

   - (1) （6 分）求证 $\forall x,y\in\mathbb{R}$，$|d(x)-d(y)|\leqslant|x-y|$.
   - (2) （4 分）求证 $\forall x$, $d(x)=0$ 的充要条件为存在数列 $(a_n)_n$, $a_n\in A$, $\lim\limits_{n\to\infty}a_n=x$.

2. 数列 $\{x_n\}$ 有 $\limsup\limits_{n\to\infty}x_n=\alpha$, $\liminf\limits_{n\to\infty}x_n=\beta$. 求证：$\limsup\limits_{n\to\infty}|x_n|=\max\{\alpha,-\beta\}$.

3. 数列 $\{x_n\}$ 满足 $x_1=0$, $x_{n+1}=x_n+\dfrac{(1-x_n)^2}{2}$.

   - (1) 求证：$x_n$ 收敛且单调增，收敛于 1.
   - (2) 求 $\lim\limits_{n\to\infty}n(1-x_n)$.

4. 设 $f(x)$ 在 $(0,1)$ 一致连续，求证 $f(x)$ 在 0 处右极限和 1 处左极限都存在且有限。进而 $f$ 在 $[0,1]$ 有唯一连续延拓.

5. $f$ 在 $[0,1]$ 连续. 记

   $$
   M=\max_{x\in[0,1]}f(x),\quad m=\min_{x\in[0,1]}f(x).
   $$

   并令 $G(x)=\max\limits_{t\in[0,1]}|f(t)-f(x)|$.

   - (1) 证明 $G(x)$ 连续.
   - (2) 证明 $\min\limits_{x\in[0,1]}G(x)=\dfrac{M+m}{2}$（原文如此）.

6. $f$ 连续. 若 $\forall n\in\mathbb{N}^+$,

   $$
   f(x)=f\left(x+\frac{1}{n}\right)\qquad\forall x\in\left[0,1-\frac{1}{n}\right].
   $$

   求证 $f$ 是常函数.

   若只对 $n=2$ 成立上式，可以推出 $f$ 是常函数吗？

7. 函数

   $$
   f(x)=\begin{cases} x^2\sin\dfrac{1}{x}, & x\ne0\\[4pt] 0, & x=0 \end{cases}
   $$

   求证：$f$ 在 $\mathbb{R}$ 可导，但 $f'$ 在 0 不连续.

8. 求 $y=\dfrac{\ln x}{x}$ 的 $n$ 阶导.

9. $f$ 连续且一阶可导，$f(0)=f(1)=0$. 求证：存在 $c\in(0,1)$ 使得 $f'(c)+\dfrac{f(c)}{1+c}=0$.

   是否存在 $d\in(0,1)$ 使得 $f'(d)+\dfrac{f(d)}{2+d}=0$？

10. 对于任意的 $x\in(0,1)$

    $$
    \lim_{y\to0}\frac{f(x+y)+f(x-y)-2f(y)}{y}\quad\text{（原文如此）}
    $$

    总存在. 求证：任给 $0<a<b<1$，在 $(a,b)$ 上总有一点可导.
