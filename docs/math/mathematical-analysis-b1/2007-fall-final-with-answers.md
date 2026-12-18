---
title: "2007 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2007 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2007-fall-final) / [答案](/math/mathematical-analysis-b1/2007-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2007-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（79 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2007-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2007-fall-final/2007-fall-final.tex) · [🗂️ 原合集（第 3 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

1. **（15分，每小题5分）**概念题。

   - (1) 叙述 $f(x)$ 在区间 $[a,b]$ 上 Riemann 积分的定义。

     **【解答】** 设 $a<b$。若存在 $I\in\mathbb R$，使对任意 $\varepsilon>0$，存在 $\delta>0$，对于任意分割 $P:a=x_0<\cdots<x_n=b$ 及任意介点 $\xi_i\in[x_{i-1},x_i]$，只要 $\|P\|=\max_i(x_i-x_{i-1})<\delta$，就有

     $$
     \left|\sum_{i=1}^nf(\xi_i)(x_i-x_{i-1})-I\right|<\varepsilon,
     $$

     则称 $f$ 在 $[a,b]$ 上 Riemann 可积，记 $I=\int_a^bf(x)\,\mathrm{d} x$。$\delta$ 不得依赖于分割或介点的选择。

   - (2) 叙述函数项级数 $\displaystyle\sum_{n=1}^{\infty}a_n(x)$ 在集合 $E$ 上一致收敛的定义。

     **【解答】** 令 $S_n(x)=\sum_{k=1}^na_k(x)$。若存在函数 $S:E\to\mathbb R$，使

     $$
     \forall\varepsilon>0\ \exists N\in\mathbb N\ \forall n\ge N\ \forall x\in E:
     \quad |S_n(x)-S(x)|<\varepsilon,
     $$

     则称级数在 $E$ 上一致收敛于 $S$。其中 $N$ 仅可依赖 $\varepsilon$，不能依赖 $x$。

   - (3) 叙述函数 $f(x)$ 在区间 $I$ 内一点 $x_0$ 可微的定义。

     **【解答】** 设 $x_0$ 是 $I$ 的内点。若存在实数 $A$，使

     $$
     f(x_0+h)-f(x_0)=Ah+r(h),\qquad
     \lim_{h\to0}\frac{r(h)}h=0,
     $$

     则称 $f$ 在 $x_0$ 可微，微分为 $\,\mathrm{d} f=A\,\mathrm{d} x$。等价地，有限极限
     $\lim_{h\to0}[f(x_0+h)-f(x_0)]/h$ 存在，此时 $A=f'(x_0)$。

2. **（15分，每小题5分）**计算下面的积分：

   - (1) $\displaystyle\int\frac1{\sqrt{x}(1-x)}\,\mathrm{d} x$；

     **【解答】** 实定义域为 $(0,1)\cup(1,+\infty)$。令 $t=\sqrt x$，则

     $$
     \int\frac{\,\mathrm{d} x}{\sqrt x(1-x)}
     =\int\frac{2\,\mathrm{d} t}{1-t^2}
     =\int\left(\frac1{1-t}+\frac1{1+t}\right)\,\mathrm{d} t
     =\boxed{\ln\left|\frac{1+\sqrt x}{1-\sqrt x}\right|+C}.
     $$

     两个连通区间的积分常数可独立选取。

   - (2) $\displaystyle\int_{-\frac\pi2}^{\frac\pi2}\frac{\cos^2x}{1+e^x}\,\mathrm{d} x$；

     **【解答】** 记原积分为 $I$。以 $x=-t$ 换元，由 $\cos^2(-t)=\cos^2t$，

     $$
     I=\int_{-\pi/2}^{\pi/2}\frac{e^t\cos^2t}{1+e^t}\,\mathrm{d} t.
     $$

     与原式相加得
     $2I=\int_{-\pi/2}^{\pi/2}\cos^2t\,\mathrm{d} t=\pi/2$，故 $\boxed{I=\pi/4}$。

   - (3) $\displaystyle\int_0^{+\infty}e^{-x}\sin x\,\mathrm{d} x$。

     **【解答】** 由 $|e^{-x}\sin x|\le e^{-x}$，积分绝对收敛。直接求导有

     $$
     \left[-\frac12e^{-x}(\sin x+\cos x)\right]'=e^{-x}\sin x.
     $$

     故

     $$
     \int_0^\infty e^{-x}\sin x\,\mathrm{d} x
     =\lim_{R\to\infty}\left[-\frac12e^{-x}(\sin x+\cos x)\right]_0^R
     =\boxed{\frac12}.
     $$

3. **（15分）**求幂级数 $\displaystyle\sum_{n=1}^{\infty}\frac n{n+1}x^n$ 在其收敛域内的和函数。

   **【解答】** 由根值判别，收敛半径为 $1$；当 $x=\pm1$ 时通项均不趋于零，收敛域为 $(-1,1)$。对 $0<|x|<1$，由 $\sum_{k=1}^{\infty}x^k/k=-\ln(1-x)$，得

   $$
   \sum_{n=1}^{\infty}\frac{n}{n+1}x^n
    =\sum_{n=1}^{\infty}\left(1-\frac1{n+1}\right)x^n
    =\frac1{1-x}+\frac{\ln(1-x)}x.
   $$

   $x=0$ 时和为 $0$。

4. **（15分）**求微分方程 $y''=\dfrac{y'}x+x$ 的通解。

   **【解答】** 原式要求 $x\ne0$，所以在不跨零的区间求解。由

   $$
   \left(\frac{y'}x\right)'=\frac1x\left(y''-\frac{y'}x\right)=1
   $$

   得到 $y'=x^2+C_1x$，故

   $$
   y(x)=\frac{x^3}{3}+\frac{C_1}{2}x^2+C_2,
   $$

   其中 $C_1,C_2$ 任意。代回可验证；对定义域两侧允许各取常数。原微分方程在零点无定义。

5. **（15分）**设 $\{a_n\}$ 是正数列且满足 $\displaystyle\lim_{n\to\infty}\frac{a_{n+2} }{a_n}=q<1$。求证：级数 $\displaystyle\sum_{n=1}^{\infty}a_n$ 收敛。

   **【解答】** 由正性知 $q\ge0$。取 $q<r<1$，存在 $N$，使 $n\ge N$ 时 $a_{n+2}\le ra_n$。迭代得

   $$
   a_{N+2j}\le a_Nr^j,\qquad
   a_{N+1+2j}\le a_{N+1}r^j\quad(j\ge0).
   $$

   所有项非负，故

   $$
   \sum_{n=N}^{\infty}a_n
   \le(a_N+a_{N+1})\sum_{j=0}^{\infty}r^j
   =\frac{a_N+a_{N+1} }{1-r}<\infty.
   $$

   加上有限个前项即得原级数收敛。

6. **（15分）**求证：函数项级数 $\displaystyle\sum_{n=1}^{\infty}\sqrt n(1-x)^2x^n$ 在区间 $(-1,1]$ 上收敛，并讨论其和函数在此区间上的连续性。

   **【解答】** **收敛性.** 固定 $|x|<1$。若 $x=0$ 则各项皆零，否则通项绝对值的 $n$ 次根

   $$
   n^{1/(2n)}(1-x)^{2/n}|x|\longrightarrow |x|<1.
   $$

   故 $-1<x<1$ 时绝对收敛。$x=1$ 时因子 $(1-x)^2=0$，所有项均为零，因此级数在 $(-1,1]$ 上逐点收敛。

   **连续性.** 设 $S$ 为该级数的和。任取 $0<r<1$，在 $[-r,r]$ 上有
   $\sqrt n(1-x)^2|x|^n\le4\sqrt n\,r^n$，故局部一致收敛，$S$ 在 $(-1,1)$ 连续。对 $[0,1]$，$(1-x)^2x^n$ 的最大点为 $x=n/(n+2)$（由求导及端点取零），故

   $$
   0\le\sqrt n(1-x)^2x^n\le\frac{4\sqrt n}{(n+2)^2}\le4n^{-3/2}.
   $$

   由一致收敛及每项连续，$S$ 在 $1$ 左连续，$S(1)=0$。因此和函数在 $(-1,1]$ 上连续。

   也可直接估计右端点：当 $1/2\le x<1$ 时，在 $t\in[n,n+1]$ 上有 $\sqrt t\,x^{t-1}\ge\sqrt n\,x^n$，故

   $$
   0\le S(x)\le (1-x)^2x^{-1}\int_0^\infty\sqrt t\,x^t\,\mathrm dt
   \le 2\Gamma(3/2)\sqrt{1-x}\longrightarrow0.
   $$

   这里用了 $-\ln x\ge1-x$。

7. **（10分）**设函数 $f(x)$ 在 $[0,+\infty)$ 上连续且满足

   $$
   |f(x)|\le e^{kx}+k\int_0^x|f(t)|\,\mathrm{d} t,
   $$

   其中 $k$ 是常数。求证：$|f(x)|\le(kx+1)e^{kx}$。

   **【解答】** （此处 $k$ 应为非负常数，见本题末说明。）设 $F(x)=\int_0^x|f(t)|\,\mathrm{d} t$，则 $F'(x)=|f(x)|\le e^{kx}+kF(x)$。于是

   $$
   \bigl(e^{-kx}F(x)\bigr)'=e^{-kx}\bigl(F'(x)-kF(x)\bigr)\le 1,
   $$

   又 $F(0)=0$，故 $e^{-kx}F(x)\le x$，即 $F(x)\le xe^{kx}$。因为 $k\ge0$，代回得 $|f(x)|\le e^{kx}+kF(x)\le e^{kx}+kxe^{kx}=(kx+1)e^{kx}$。

   若允许 $k<0$，取 $f\equiv0$，题设 $0\le e^{kx}$ 成立，但当 $x>-1/k$ 时 $(kx+1)e^{kx}<0$，结论不成立。故原题中的 $k$ 应理解为非负常数。
