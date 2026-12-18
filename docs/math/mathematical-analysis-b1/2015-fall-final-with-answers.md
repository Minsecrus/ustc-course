---
title: "2015 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2015 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2015-fall-final) / [答案](/math/mathematical-analysis-b1/2015-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2015-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（76 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2015-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2015-fall-final/2015-fall-final.tex) · [🗂️ 原合集（第 24-25 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf) · [🗂️ 原合集（第 5-6 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

1. （10 分，每小题 5 分）求下列极限：

   - (1) $\displaystyle\lim_{n\to\infty}\int_0^1\sqrt n\cos nx\sin x^n\,\mathrm{d} x$；

     **【解答】** 在 $0\le x\le1$ 上有 $|\sin(x^n)|\le x^n$、$|\cos(nx)|\le1$。故积分绝对值不超过 $\sqrt n\int_0^1x^n\,dx=\sqrt n/(n+1)\to0$，所求极限为 $0$。

   - (2) $\displaystyle\lim_{x\to0}\frac{\int_0^{x^2}\sin t\,\mathrm{d} t}{\ln(1+x^4)}$。

     **【解答】** $\displaystyle\lim_{x\to0}\frac{\sin(x^2)\,2x}{4x^3/(1+x^4)}=\lim_{x\to0}\frac{2x^3}{4x^3}=\frac12$。

2. （20 分，每小题 5 分）求下列积分：

   - (1) $\displaystyle\int x^2\arctan x\,\mathrm{d} x$；

     **【解答】** 

     $$
     \begin{aligned}
     I&=\tfrac13\int\arctan x\,\mathrm{d}(x^3)=\tfrac13x^3\arctan x-\tfrac13\int x^3\,\mathrm{d}(\arctan x)\\
     &=\tfrac13x^3\arctan x-\tfrac16\int\frac{x^2}{1+x^2}\,\mathrm{d}(x^2)\\
     &=\tfrac13x^3\arctan x-\tfrac16\int\,\mathrm{d}(x^2)+\tfrac16\int\frac{\,\mathrm{d}(1+x^2)}{1+x^2}\\
     &=\tfrac13x^3\arctan x-\tfrac16x^2+\tfrac16\ln(1+x^2)+C.
     \end{aligned}
     $$

   - (2) $\displaystyle\int\frac1{x(1+x^4)}\,\mathrm{d} x$；

     **【解答】** 作 $x=1/t$：

     $$
     \begin{aligned}
     \int\frac1{(1/t)(1+1/t^4)}\,\mathrm{d}(1/t)&
     =\int\frac{-t^3}{t^4+1}\,\mathrm{d} t=-\tfrac14\int\frac{\,\mathrm{d}(t^4+1)}{t^4+1}
     \\&=-\tfrac14\ln(t^4+1)+C=-\tfrac14\ln(1/x^4+1)+C.
     \end{aligned}
     $$

   - (3) $\displaystyle\int_0^1\frac{(1-x)^2\mathrm{e}^x}{(1+x^2)^2}\,\mathrm{d} x$；

     **【解答】** 令 $I=\int_0^1\frac{(1-x)^2e^x}{(1+x^2)^2}\,\mathrm{d} x$，$J=\int_0^1\frac{(1+x)^2e^x}{(1+x^2)^2}\,\mathrm{d} x$，则

     $$
     \begin{aligned}
     I+J&=\int_0^1\frac{2e^x}{1+x^2}\,\mathrm{d} x,\\
     J-I&=\int_0^1\frac{4xe^x}{(1+x^2)^2}\,\mathrm{d} x=-2\int_0^1e^x\,\mathrm{d}\frac1{1+x^2}\\
     &=-\frac{2e^x}{1+x^2}\bigg|_0^1+2\int_0^1\frac{e^x}{1+x^2}\,\mathrm{d} x=2-e+I+J.
     \end{aligned}
     $$

     故 $I=e/2-1$。

   - (4) $\displaystyle\int_0^{+\infty}\frac1{x^3+1}\,\mathrm{d} x$。

     **【解答】** 对 $x\ge1$，$0<(1+x^3)^{-1}\le x^{-3}$，故积分收敛。部分分式为

     $$
     \frac1{x^3+1}=\frac1{3(x+1)}+\frac{-x+2}{3(x^2-x+1)}.
     $$

     一个原函数为

     $$
     F(x)=\frac16\ln\frac{(x+1)^2}{x^2-x+1}
     +\frac1{\sqrt3}\arctan\frac{2x-1}{\sqrt3}.
     $$

     当 $x\to\infty$，对数项趋零，故 $F(x)\to\pi/(2\sqrt3)$；$F(0)=-\pi/(6\sqrt3)$。于是

     $$
     \boxed{\int_0^\infty\frac{\,\mathrm{d} x}{x^3+1}
     =\frac{\pi}{2\sqrt3}+\frac{\pi}{6\sqrt3}
     =\frac{2\pi}{3\sqrt3} }.
     $$

3. （15 分）设 $f(x)=x\ln(1+x^2)$，求 $f^{(n)}(0)$。

   **【解答】** 由乘积求导写 $f^{(n)}(0)=n[\ln(1+x^2)]^{(n-1)}\big|_{x=0}$。设 $g(x)=\ln(1+x^2)$，则 $g'=2x/(1+x^2)$，$(1+x^2)g'=2x$，

   $$
   (1+x^2)g^{(k+1)}+2kxg^{(k)}+k(k-1)g^{(k-1)}=0,
   $$

   $$
   g^{(k+1)}(0)+k(k-1)g^{(k-1)}(0)=0\quad(k\ge2).
   $$

   而 $g(0)=g'(0)=0,g''(0)=2$。进一步得到

   $$
   g^{(k)}(0)=\begin{cases}0,&k=0\text{ 或 }k\text{ 为奇数},\\2(-1)^{k/2+1}(k-1)!,&k\ge2\text{ 为偶数},\end{cases}
   $$

   $$
   f^{(n)}(0)=\begin{cases}0,&n=1\text{ 或 }n\text{ 为偶数},\\2(-1)^{(n+1)/2}n(n-2)!,&n\ge3\text{ 为奇数}.\end{cases}
   $$

4. （15 分）求在 $[0,+\infty)$ 上连续可微函数 $f(x)$，$f(0)=1$，使得对任意 $t>0$，曲线段 $L:y=f(x)$，$x\in[0,t]$ 的弧长恰好等于 $L$ 与两个坐标轴及垂线 $x=t$ 所围成的区域的面积。并求 $L$ 绕 $x$ 轴旋转所得的旋转体的体积。

   **【解答】** 弧长与面积相等，故对每个 $t>0$ 有

   $$
   \int_0^t\sqrt{1+f'(x)^2}\,dx=\int_0^t|f(x)|\,dx.
   $$

   求导得 $|f|=\sqrt{1+(f')^2}\ge1$。由 $f(0)=1$ 及连续性，$f\ge1$。在开集 $\{x:f(x)>1\}$ 的任一连通分支 $(c,d)$ 上，$f'$ 不为零且由连续性同号。因 $f(c)=1$（$c=0$ 时亦然），只能有 $f'>0$；于是 $(\operatorname{arcosh} f)'=1$，从左端积分得 $f(x)=\cosh(x-c)$。它不可能在有限右端回到 $1$，故一旦离开常数分支，便在整个右半轴上保持此式。

   全部解为恒等于 $1$，或任选 $c\ge0$，在 $0\le x\le c$ 取 $1$，在 $x>c$ 取 $\cosh(x-c)$。接合处一阶导数均为零，且各分支满足原积分等式。对应旋转体积为 $\pi\int_0^t f(x)^2dx$：若恒为 $1$ 或 $t\le c$，则 $V=\pi t$；若 $t>c$，则

   $$
   V=\pi\left(c+\frac{t-c}{2}+\frac{\sinh(2(t-c))}{4}\right).
   $$

5. （20 分，每小题 10 分）求微分方程的通解。

   - (1) $(\sin x)y''-(\cos x)y'=\sin^2x+1$。

     **【解答】** 在 $\sin x\ne0$ 的连通区间，

     $$
     \left(\frac{y'}{\sin x}\right)'=1+\csc^2x,
     $$

     积分得 $y'=(x+C)\sin x-\cos x$，再积分得 $y=-(x+C)\cos x+D$。此式在全实轴上二阶可导，代入得左侧 $2\sin^2x+\cos^2x=1+\sin^2x$。

     若一个二阶可导解的定义区间跨过 $x_0=k\pi$，由原方程有 $y'(x_0)=-\cos x_0$。在左右两支分别对 $y'(x)=(x+C_\pm)\sin x-\cos x$ 取以 $x_0$ 为基点的差商，得到极限 $(x_0+C_\pm)\cos x_0$，均须等于 $y''(x_0)$，故 $C_-=C_+$。再由 $y$ 连续知 $D_-=D_+$。因此经过奇点也没有额外的分段自由度。

   - (2) $y''-3y'+2y=2x$。

     **【解答】** 设 $z=y'-y$，则 $z'-2z=2x$，$z=-x-1/2+Ce^{2x}$。因此 $y=x+3/2+C_1e^{2x}+C_2e^x$。

6. （12 分）设 $f(x)$ 在 $\mathbb R$ 上连续，且满足方程 $f(x+a)=-f(x)$。求证：

   $$
   \int_0^{2a}xf(x)\,\mathrm{d} x=-a\int_0^af(x)\,\mathrm{d} x.
   $$

   **【解答】** 

   $$
   \begin{aligned}
   \mathrm{LHS}&=\int_0^axf(x)\,\mathrm{d} x+\int_a^{2a}xf(x)\,\mathrm{d} x\\
   &=\int_0^axf(x)\,\mathrm{d} x+\int_0^a(x+a)f(x+a)\,\mathrm{d} x\\
   &=\int_0^axf(x)\,\mathrm{d} x-\int_0^a(x+a)f(x)\,\mathrm{d} x=-a\int_0^af(x)\,\mathrm{d} x.
   \end{aligned}
   $$

7. （8 分）设 $f(x)$ 在 $[0,1]$ 上连续，且 $0\leqslant f(x)\leqslant1$。求证：

   $$
   2\int_0^1xf(x)\,\mathrm{d} x\geqslant\left(\int_0^1f(x)\,\mathrm{d} x\right)^2,
   $$

   并求使上式成为等式的连续函数。

   **【解答】** 令 $m=\int_0^1 f\in[0,1]$，令 $g$ 为 $[0,m]$ 的示性函数，则 $\int_0^1(f-g)=0$。对 $x<m$，$f-g\le0$，对 $x>m$，$f-g\ge0$，因此

   $$
   \int_0^1 x(f-g)\,dx=\int_0^1(x-m)(f-g)\,dx\ge0,
   $$

   而 $\int_0^1xg\,dx=m^2/2$，故 $2\int_0^1xf\,dx\ge m^2$。若 $0<m<1$ 且取等号，被积函数在 $(0,m)$ 与 $(m,1)$ 内分别连续非负且积分均为零，故左侧 $f\equiv1$、右侧 $f\equiv0$，与 $f$ 在 $m$ 连续矛盾。$m=0$ 时连续性与非负性强制 $f\equiv0$，$m=1$ 时同理 $f\equiv1$。这两个函数都取等号，即使等式成立的连续函数为 $f\equiv0$ 与 $f\equiv1$。
