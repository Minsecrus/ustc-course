---
title: "2019 年秋季学期数学分析 A3 期末试卷"
---

# 2019 年秋季学期数学分析 A3 期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a3/2019-fall-final-answers) / [试题+答案](/math/mathematical-analysis-a3/2019-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2019-fall-final.pdf) · [⬇️ 下载 PDF（52 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2019-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2019-fall-final/2019-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2019-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2019-fall-final-2.pdf)

</div>

1. 计算题：需要写出具体的计算过程和引用的定理。

   1. 设 $\displaystyle f(x):=\sum_{n=1}^{\infty}\frac{\cos nx}{n^2}$，求 $\displaystyle\int_0^{\pi}f(x)\,\mathrm{d} x$。

   2. 设 $\displaystyle f(x)=\int_{\cos x}^{\sin x}e^{t^2+xt}\,\mathrm{d} t$，求 $f'(0)$。

   3. 设 $\displaystyle f(x)=\begin{cases}\cos x,&|x|\le\frac\pi2,\\0,&|x|>\frac\pi2.\end{cases}$ 求 $f$ 的傅立叶级数表示。

   4. 设 $b>a>0$，计算积分 $\displaystyle\int_0^{+\infty}\frac{e^{-ax}-e^{-bx} }x\,\mathrm{d} x$。

   5. 计算极限 $\displaystyle\lim_{n\to\infty}\int_0^{+\infty}e^{-x^n}\,\mathrm{d} x$。

2. 已知 $\displaystyle\phi(u):=\int_1^{+\infty}f(x,u)\,\mathrm{d} x$ 在 $[a,b]$ 上一致收敛，函数 $f$ 在 $[1,+\infty)\times[a,b]$ 上连续。证明：$\phi(u)$ 是连续函数。

3. 设 $0<u<2$，问：反常积分 $\displaystyle\int_0^{+\infty}\frac{\sin x}{x^u}\,\mathrm{d} x$ 何时条件收敛？何时绝对收敛？

4.

   - (1) 计算：$\pi-x$ 在 $[0,\pi]$ 上的正弦傅立叶级数。

   - (2) 计算：$\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1} }{2n-1}$ 和 $\displaystyle\sum_{n=1}^{\infty}\frac1{n^2}$。

     （原卷第一个式子的分母印作 $n$，据原卷勘误应为 $2n-1$。）

   - (3) 问：(1) 中的傅立叶级数在 $(0,\pi)$ 上是否一致收敛？

5. 令 $\displaystyle\phi(u):=\int_0^{+\infty}\frac{\sin ux}{1+x^2}\,\mathrm{d} x$，其中 $u$ 是非负实数。问：$u$ 在什么范围内使得

   - (1) $\phi(u)$ 是连续的？

   - (2) $\phi(u)$ 具有连续的导数？

6. 设 $\displaystyle f_n(x)=\frac{x}{1+n^3x^3}$，$x\ge0$。

   - (1) 证明：$n\to\infty$ 时，$f_n(x)$ 在 $[0,\infty)$ 上一致收敛于 $0$；

   - (2) 证明：$\displaystyle\lim_{n\to\infty}\int_0^{+\infty}f_n(x)\,\mathrm{d} x=0$。

7. 设 $\alpha$ 是无理数，其小数部分记作 $\{\alpha\}$。

   - (1) 对任意正整数 $k$，定义 $P_k(x):=e^{2\pi ikx}$，证明：

     $$
     \lim_{N\to\infty}\frac1N\sum_{n=1}^NP_k(\{n\alpha\})=0.
     $$

   - (2) 设 $f\in C[0,1]$，$f(0)=f(1)$。证明：

     $$
     \lim_{N\to\infty}\frac1N\sum_{n=1}^Nf(\{n\alpha\})=\int_0^1f(x)\,\mathrm{d} x.
     $$
