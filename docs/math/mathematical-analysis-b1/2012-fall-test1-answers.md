---
title: "2012 年秋季学期数学分析 B1 第一次测试试卷参考解答"
---

# 2012 年秋季学期数学分析 B1 第一次测试试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2012-fall-test1) / **答案** / [试题+答案](/math/mathematical-analysis-b1/2012-fall-test1-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2012-fall-test1-answers.pdf) · [⬇️ 下载 PDF（58 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2012-fall-test1-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2012-fall-test1/2012-fall-test1.tex) · [🗂️ 原合集（第 11 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b-past-exams-collection-2025.pdf) · [🗂️ 原合集（第 3 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

1.

   - (1) 伪（$\times$）。反例：$a_n=(-1)^n$，$a=1$。

   - (2) 真（$\checkmark$）。
     $\forall\varepsilon>0$，$\exists N>0$，$\forall n_1>N,\ n_2>N$，

     $$
     |a_{n_1}-a_N|<\frac\varepsilon2,\quad |a_{n_2}-a_N|<\frac\varepsilon2\Longrightarrow |a_{n_1}-a_{n_2}|<\varepsilon.
     $$

     由 Cauchy 收敛准则，$\{a_n\}$ 收敛。

   - (3) 真（$\checkmark$）。令 $g(x)=f(x)-x$，则

     $$
     g(-2)\ge-1-(-2)=1>0,\qquad g(2)\le1-2=-1<0.
     $$

     由零点定理，$\exists x_0\in[-2,2]$，$f(x_0)=x_0$。

   - (4) 伪（$\times$）。反例：$f(x)=x$。

2.

   - (1) 原式 $=1$。（$1\le(1+1/n)^{1/n}\le2^{1/n}\to1$。）

   - (2) 原式

     $$
     \begin{aligned}
     &=\lim_{n\to\infty}\left(n-\frac{(n-1)^{3/2} }{\sqrt n}\right)
     =\lim_{n\to\infty}n\left[1-\left(1-\frac1n\right)^{3/2}\right]\\
     &=\lim_{n\to\infty}n\left[1-\left(1-\frac3{2n}\right)\right]=\frac32.
     \end{aligned}
     $$

   - (3) 原式 $\displaystyle=\lim_{x\to+\infty}\left[\left(1+\frac2{x+1}\right)^{(x+1)/2}\right]^4\bigg/\left(1+\frac2{x+1}\right)^2=\mathrm{e}^4$。

   - (4) 原式 $\displaystyle=\lim_{x\to0}\frac{\tan x\cdot\frac12\sin x}{\frac12\sin^2x}=\lim_{x\to0}\frac1{\cos x}=1$。

3. 当 $x>0$ 时，$\displaystyle f(x)=\lim_{nx\to+\infty}\frac{1+x^2\mathrm{e}^{nx} }{x+\mathrm{e}^{nx} }=x^2$；
   当 $x=0$ 时，$f(x)=1$；
   当 $x<0$ 时，$\displaystyle f(x)=\lim_{nx\to-\infty}\frac{1+x^2\mathrm{e}^{nx} }{x+\mathrm{e}^{nx} }=\frac1x$。

   $$
   f(x)=\begin{cases}x^2,&x>0,\\1,&x=0,\\1/x,&x<0.\end{cases}
   $$

   而 $\displaystyle\lim_{x\to0^+}f(x)=0$，$\displaystyle\lim_{x\to0^-}f(x)=-\infty$，
   所以 $f(x)$ 在 $x=0$ 处不连续，其他地方连续。

   注：点态极限按“固定自变量后分式最终有定义”理解；个别负自变量可能使某一个下标的分母为零，舍去有限项不影响该极限。

4. $f(x)=f(x^{1/2})=f(x^{1/4})=\cdots=f(x^{1/2^n})$。因为 $f(x)$ 在 $x=1$ 处连续，故

   $$
   f(x)=\lim_{n\to\infty}f(x^{1/2^n})=f\left(\lim_{n\to\infty}x^{1/2^n}\right)=f(1).
   $$

   因此 $f(x)\equiv f(1)$ 为常数。

5. 令 $T(x)=\alpha(1+x)/(\alpha+x)$，则 $T$ 在 $(0,\infty)$ 上严格递增且取正值。令 $r=\sqrt{\alpha}$，有 $T(r)=r$，且

   $$
   T(x)-x=\frac{\alpha-x^2}{\alpha+x}.
   $$

   若 $x_1<r$，则 $x<T(x)<r$ 对所有 $0<x<r$ 成立，序列递增且以 $r$ 为上界；若 $x_1>r$，则 $r<T(x)<x$ 对所有 $x>r$ 成立，序列递减且以 $r$ 为下界；若 $x_1=r$ 则恒为 $r$。各情形下序列单调有界，且有下界 $\min\{x_1,r\}>0$，所以极限 $L>0$ 存在。由 $T$ 连续，$L=T(L)$，故

   $$
   \lim_{n\to\infty}x_n=\sqrt\alpha.
   $$

6. 收敛。由 $1/k$ 单调递减趋于 $0$，按交错级数审敛法（Leibniz 定理），该数列收敛（$\{a_{2n}\}$ 单调递增有上界，$a_{2n+1}-a_{2n}\to0$）。

7. 给定 $\varepsilon>0$，取 $N$ 使 $k>N$ 时 $|a_k|\le k\varepsilon$。令 $M=\max_{1\le k\le N}|a_k|$。对 $n>N$，

   $$
   \left|\frac1n\max_{1\le k\le n}a_k\right|
    \le \frac1n\max_{1\le k\le n}|a_k|\le\max\left\{\frac Mn,\varepsilon\right\}.
   $$

   先令 $n\to\infty$，再令 $\varepsilon\to0^+$，即得结论。
