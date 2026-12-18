---
title: "2011 年秋季学期数学分析 B1 期末试卷参考解答"
---

# 2011 年秋季学期数学分析 B1 期末试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2011-fall-final) / **答案** / [试题+答案](/math/mathematical-analysis-b1/2011-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2011-fall-final-answers.pdf) · [⬇️ 下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2011-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2011-fall-final/2011-fall-final.tex) · [🗂️ 原合集（第 20-21 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf) · [🗂️ 原合集（第 4 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

1.

   - (1) 原式 $\displaystyle=\lim_{x\to0}\frac{\frac12x^2}{x^2}=\frac12$。

   - (2) 原式 $\displaystyle=\lim_{x\to+\infty}\left[\left(1+\frac3{x-1}\right)^{(x-1)/3}\right]^3\left(1+\frac3{x-1}\right)=\mathrm{e}^3$。

   - (3) 由积分中值定理，存在 $\xi\in(n,n+1)$ 使

     $$
     \lim_{n\to\infty}\int_n^{n+1}\frac{\sin^2x}{x}\,\mathrm{d} x=\lim_{n\to\infty}\frac{\sin^2\xi}{\xi}=\lim_{\xi\to+\infty}\frac{\sin^2\xi}{\xi}=0.
     $$

   - (4) 原式 $\displaystyle=\lim_{n\to\infty}\frac1n\sum_{k=1}^n\frac1{1+(k/n)^2}=\int_0^1\frac{\,\mathrm{d} x}{1+x^2}=\arctan x\Big|_0^1=\frac\pi4$。

2.

   - (1) 令 $x=\sin^2t$，得

     $$
     \int_{\pi/4}^{\pi/2}\frac{\,\mathrm{d}(\sin^2t)}{\sqrt{\sin^2t(1-\sin^2t)} }=2\int_{\pi/4}^{\pi/2}\,\mathrm{d} t=\frac\pi2.
     $$

   - (2) 

   $$
   \begin{aligned}
   I&=\lim_{R\to+\infty}\int_0^R\frac12\left(\frac1{1+x}+\frac{1-x}{1+x^2}\right)\,\mathrm{d} x\\
   &=\lim_{R\to+\infty}\frac12\left(\int_0^R\frac{\,\mathrm{d}(1+x)}{1+x}+\int_0^R\frac{\,\mathrm{d} x}{1+x^2}-\frac12\int_0^R\frac{\,\mathrm{d}(1+x^2)}{1+x^2}\right)\\
   &=\frac12\left[\ln(1+x)+\arctan x-\frac12\ln(1+x^2)\right]_0^{+\infty}
   =\frac12\arctan x\Big|_0^{+\infty}=\frac\pi4.
   \end{aligned}
   $$

3.

   - (1) $a_n=\dfrac{n+1}{3n-2}$，$\displaystyle\lim_{n\to\infty}a_n=\frac13\ne0$，故通项不趋于零，级数不收敛（即发散）。

   - (2) 使用带余项的 Stirling 公式（$0<\theta_n<1$）：

     $$
     a_n=\frac{n^{n-1} }{n!\,\mathrm{e}^n}
     =\frac{n^{n-1} }{\sqrt{2\pi n}\,(n/\mathrm{e})^n\mathrm{e}^n\mathrm{e}^{\theta_n/(12n)} }
     =\frac1{n\sqrt{2\pi n}\,\mathrm{e}^{\theta_n/(12n)} }.
     $$

     于是 $\displaystyle\lim_{n\to\infty}\frac{a_n}{n^{-3/2} }=\frac1{\sqrt{2\pi} }$，而 $\sum n^{-3/2}$ 收敛，由比较判别法，原级数收敛。

4. 由 $f''>0$ 知 $f'$ 单调递增，又 $f'>0$ 有下界，故（单调有界 $\Rightarrow$ 收敛）$\displaystyle\lim_{x\to-\infty}f'(x)$ 存在且非负。

   若 $\displaystyle\lim_{x\to-\infty}f'(x)=2a>0$，则任意 $\varepsilon>0$，存在 $x_0<0$，使 $x<x_0$ 时 $|f'(x)-2a|<\varepsilon$。取 $\varepsilon=a$，则 $f'(x)>a$，$x<x_0$。由 $f''>0$ 知 $f'(x)>a$ 对所有 $x\in\mathbb{R}$ 成立。于是 $x<0$ 时

   $$
   f(x)=f(0)+\int_0^xf'(t)\,\mathrm{d} t<f(0)-\int_x^0a\,\mathrm{d} t=f(0)+ax.
   $$

   取 $x_1=-f(0)/a$，则 $f(x_1)<f(0)+ax_1=0$，与 $f>0$ 矛盾。所以 $\displaystyle\lim_{x\to-\infty}f'(x)=0$。

5. 设 $z=y'$，$z'=y''$，则 $z'-z=(2x+2)\mathrm{e}^x$。齐次方程 $z'-z=0$ 给出 $z=C\mathrm{e}^x$。将 $z=u\mathrm{e}^x$ 代入得 $u'\mathrm{e}^x=(2x+2)\mathrm{e}^x$，所以 $u=x^2+2x+C_1$，$y'=(x^2+2x+C_1)\mathrm{e}^x$。

   $$
   \begin{aligned}
   y&=\int(x^2+2x+C_1)\mathrm{e}^x\,\mathrm{d} x=\int(x^2+2x)\,\mathrm{d}(\mathrm{e}^x)+C_1\mathrm{e}^x\\
   &=(x^2+2x)\mathrm{e}^x-\int\mathrm{e}^x(2x+2)\,\mathrm{d} x+C_1\mathrm{e}^x\\
   &=(x^2+2x)\mathrm{e}^x-(2x+2)\mathrm{e}^x+\int2\mathrm{e}^x\,\mathrm{d} x+C_1\mathrm{e}^x\\
   &=x^2\mathrm{e}^x+C_1\mathrm{e}^x+C_2,\qquad C_1,C_2\in\mathbb{R}.
   \end{aligned}
   $$

6.

   - (1) 由 $\displaystyle\lim_{n\to\infty}\frac{a_{n+1} }{a_n}=\lim_{n\to\infty}\frac{n}{n+1}\mathrm{e}^{-(2n+1)x}$，当 $x>0$ 时极限为 $0<1$，级数收敛；当 $x<0$ 时比值趋于 $+\infty$，级数发散；$x=0$ 时为调和级数，发散。因此收敛域为 $(0,+\infty)$。

   - (2) 在 $(0,+\infty)$ 上不一致收敛。对任意正整数 $N$ 取 $x_N=\dfrac1{4N^2}$，则当 $N<k\le2N$ 时 $k^2x_N\le1$，故

     $$
     \sum_{k=N+1}^{2N}\frac{\mathrm{e}^{-k^2x_N} }{k}\ge\sum_{k=N+1}^{2N}\frac{\mathrm{e}^{-1} }{2N}=\frac{1}{2\mathrm{e} }.
     $$

     即 Cauchy 片段不能一致趋于零，由 Cauchy 准则，级数不一致收敛。

   - (3) 连续。任给 $x_0>0$，在 $[x_0/2,+\infty)$ 上，各连续项满足 $\dfrac{\mathrm{e}^{-n^2x} }{n}\le\mathrm{e}^{-nx_0/2}$，而 $\sum\mathrm{e}^{-nx_0/2}$ 收敛。由 Weierstrass 判别法，级数在该区间上一致收敛，故和函数在 $x_0$ 处连续。由 $x_0$ 的任意性，和函数在 $(0,+\infty)$ 上连续。

7. 由 Cauchy 准则，任意 $\varepsilon>0$，存在 $N>0$，使 $n>N$，$p>0$ 时

   $$
   \sum_{i=n+1}^{n+p}\left(\frac{a_{i+1} }{a_i}-1\right)=\sum_{i=n+1}^{n+p}\frac{a_{i+1}-a_i}{a_i}<\varepsilon.
   $$

   又由 $\{a_n\}$ 单调递增，

   $$
   \mathrm{LHS}\ge\frac1{a_{n+p+1} }\sum_{i=n+1}^{n+p}(a_{i+1}-a_i)
   =\frac{a_{n+p+1}-a_{n+1} }{a_{n+p+1} }=1-\frac{a_{n+1} }{a_{n+p+1} }.
   $$

   取 $\varepsilon=\dfrac12$ 得 $a_{n+p+1}<2a_{n+1}$。选定 $n$，变动 $p$，可知 $\{a_n\}$ 有界。

8. 

   $$
   \mathrm{LHS}=\int_0^1\bigl|(\mathrm{e}^xf(x))'\mathrm{e}^{-x}\bigr|\,\mathrm{d} x\ge\frac1\mathrm{e}\int_0^1\,\mathrm{d}\bigl(\mathrm{e}^xf(x)\bigr)=\frac1\mathrm{e}\,\mathrm{e}^xf(x)\Big|_0^1=1.
   $$
