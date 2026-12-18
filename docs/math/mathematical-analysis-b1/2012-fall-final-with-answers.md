---
title: "2012 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2012 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2012-fall-final) / [答案](/math/mathematical-analysis-b1/2012-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2012-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2012-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2012-fall-final/2012-fall-final.tex) · [🗂️ 原合集（第 22 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf) · [🗂️ 原合集（第 4-5 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

1. （10 分）设函数 $f(x)$ 在 $x>0$ 有定义。请叙述当 $x\to+\infty$ 时，函数 $f(x)$ 存在有限极限的 Cauchy 收敛准则。

   **【解答】** $\displaystyle\lim_{x\to+\infty}f(x)$ 存在且有限的充要条件是：任意 $\varepsilon>0$，存在 $X_0>0$，对所有 $x_1,x_2>X_0$，有 $|f(x_1)-f(x_2)|<\varepsilon$。

2. （20 分，每小题 10 分）求下面的极限。

   - (1) $\displaystyle\lim_{x\to+\infty}\frac1{x^4+|\sin x|}\int_0^{x^2}\frac{t^4+|\cos t|}{1+t^3}\,\mathrm{d} t$；

     **【解答】** 因 $x^4+|\sin x|\sim x^4$（$x\to+\infty$），先以 $x^4$ 为分母，再用 L'Hospital 法则：

     $$
     \text{原式}=\lim_{x\to+\infty}\frac1{4x^3}\cdot\frac{x^8+|\cos x^2|}{1+x^6}\cdot2x
     =\lim_{x\to+\infty}\frac{x^8}{2x^2(1+x^6)}=\frac12.
     $$

   - (2) $\displaystyle\lim_{n\to+\infty}n^{-\frac32}\left(\sqrt{n\ln\left(1+\frac1n\right)}-\sqrt n\right)$。

     **【解答】** 原式 $\displaystyle=\lim_{n\to+\infty}\frac1n\left(\sqrt{\ln\left(1+\frac1n\right)}-1\right)=0\cdot(-1)=0$。

3. （20 分，每小题 10 分）求下列积分。

   - (1) $\displaystyle\int_0^{\frac\pi2}\frac{\sin2x}{1+\cos^2x}\,\mathrm{d} x$；

     **【解答】** 

     $$
     \int_0^{\pi/2}\frac{\sin2x\,\mathrm{d} x}{(3+\cos2x)/2}
     =-\int_0^{\pi/2}\frac{\,\mathrm{d}(\cos2x)}{3+\cos2x}
     =-\ln(3+\cos2x)\Big|_0^{\pi/2}=\ln2.
     $$

   - (2) $\displaystyle\int_0^{+\infty}x^{2n+1}\mathrm{e}^{-x^2}\,\mathrm{d} x$（$n\in\mathbb{N}$）。

     **【解答】** 令 $\displaystyle I_n=\int_0^{+\infty}x^{2n+1}\mathrm{e}^{-x^2}\,\mathrm{d} x$，则

     $$
     \begin{aligned}
     I_n&=-\frac12\int_0^{+\infty}x^{2n}\,\mathrm{d}(\mathrm{e}^{-x^2})
     =-\frac12x^{2n}\mathrm{e}^{-x^2}\Big|_0^{+\infty}
     +\frac12\int_0^{+\infty}\mathrm{e}^{-x^2}\,\mathrm{d}(x^{2n})\\
     &=n\int_0^{+\infty}x^{2n-1}\mathrm{e}^{-x^2}\,\mathrm{d} x=nI_{n-1}=\cdots=n!\,I_0\\
     &=n!\int_0^{+\infty}\left(-\frac12\right)\mathrm{e}^{-x^2}\,\mathrm{d}(-x^2)
     =-\frac12n!\,\mathrm{e}^{-x^2}\Big|_0^{+\infty}=\frac12n!.
     \end{aligned}
     $$

4. （20 分，每小题 10 分）求下面微分方程的通解或初值问题的解。

   - (1) $(x+y)\,\mathrm{d} x+x\,\mathrm{d} y=0$。

     **【解答】** 左端是 $\,\mathrm{d}\left(xy+\dfrac{x^2}2\right)$，故通积分为 $xy+\dfrac{x^2}2=C$。在不含零的区间上，$y=\dfrac Cx-\dfrac x2$。

     若解作为可微函数 $y(x)$ 经过 $x=0$，由守恒式必有 $C=0$，故在零点两侧均有 $y=-\dfrac x2$，连续性给出 $y(0)=0$，且该解确实可过零点。若将题式理解为微分形式，则零水平集还包含竖直直线 $x=0$，它不是 $y(x)$ 的图像。

   - (2) $\begin{cases}y''+(y')^2=y',\\ y(0)=y'(0)=1.\end{cases}$

     **【解答】** 令 $u=\mathrm{e}^y$。在任何包含 $0$ 的解区间上，

     $$
     u''=\mathrm{e}^y\bigl(y''+(y')^2\bigr)=\mathrm{e}^yy'=u',
     $$

     且 $u(0)=u'(0)=\mathrm{e}$。由 $(\mathrm{e}^{-x}u')'=0$ 得 $u'=\mathrm{e}^{x+1}$，再由初值得 $u=\mathrm{e}^{x+1}$。因此唯一解为

     $$
     y=x+1,
     $$

     且可定义于全实轴。将其代回，方程和两个初值条件均成立。

5. （12 分）求级数 $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}(x+1)x^n}{n}$ 的收敛域、和函数，并讨论在收敛域内是否一致收敛。

   **【解答】** (1) **收敛域**：$|x|<1$ 时与几何级数比较知绝对收敛；$x=-1$ 时每项为零，绝对收敛；$x=1$ 时为两倍交错调和级数，条件收敛；$|x|>1$ 时 $x+1\ne0$ 且 $|x|^n/n$ 不趋于 $0$，故发散。收敛域是 $[-1,1]$。

   (2) **和函数**：当 $|x|<1$ 时，在 $0$ 到 $x$ 的闭线段上对一致收敛的几何级数 $\sum_{k\ge0}(-t)^k=\dfrac1{1+t}$ 逐项积分，得 $\displaystyle\sum_{n\ge1}\frac{(-1)^{n-1}x^n}n=\ln(1+x)$。当 $x=1$ 时，交错级数余项对 $0\le x\le1$ 一致地以 $\dfrac1{N+1}$ 为界，可令 $x\to1^-$ 得和为 $\ln2$，原级数和为 $2\ln2$。当 $x=-1$ 时，原级数各项均为零。故和函数为

   $$
   S(x)=(1+x)\ln(1+x)\quad(-1<x\le1),\qquad S(-1)=0,
   $$

   $S(-1)=0$ 也是 $S$ 在 $-1$ 处的右极限。

   (3) **一致收敛**：对 $0\le x\le1$，$x^n/n$ 关于 $n$ 单调趋于 $0$，交错级数余项乘以 $x+1$ 后不超过 $\dfrac2{N+1}$。对 $-1<x<0$，令 $t=-x\in(0,1)$，则余项绝对值

   $$
   (1-t)\sum_{n>N}\frac{t^n}{n}\le \frac{1-t}{N+1}\cdot\frac{t^{N+1} }{1-t}\le \frac1{N+1}.
   $$

   $x=-1$ 时余项恒为零。上述一致估计表明级数在收敛域 $[-1,1]$ 上一致收敛。

6. （10 分）设 $f(x)$ 在 $[a,b]$ 上连续，在 $(a,b)$ 上可导，且 $f(a)=f(b)=0$。求证：对任意实数 $c$，都存在 $\xi\in(a,b)$，使得 $f'(\xi)+cf(\xi)=0$。

   **【解答】** 令 $g(x)=\mathrm{e}^{cx}f(x)$，则 $g$ 在 $[a,b]$ 上连续、在 $(a,b)$ 内可导，且 $g(a)=g(b)=0$。由 Rolle 定理，存在 $\xi\in(a,b)$ 使

   $$
   g'(\xi)=\mathrm{e}^{c\xi}\bigl(f'(\xi)+cf(\xi)\bigr)=0,
   $$

   即 $f'(\xi)+cf(\xi)=0$。

7. （8 分）设 $f(x)$ 是在 $[0,1]$ 上非负单调递增的连续函数，$0<\alpha<\beta<1$。求证：

   $$
   \int_0^1f(x)\,\mathrm{d} x\ge\frac{1-\alpha}{\beta-\alpha}\int_\alpha^\beta f(x)\,\mathrm{d} x,
   $$

   且 $\dfrac{1-\alpha}{\beta-\alpha}$ 不能换为更大的数。

   **【解答】** (1) 由 $f\ge0$ 知 $\displaystyle\int_0^1f\,\mathrm{d} x\ge\int_\alpha^1f\,\mathrm{d} x$，故只需证（反向推导）

   $$
   (\beta-\alpha)\int_\alpha^\beta f(x)\,\mathrm{d} x+(\beta-\alpha)\int_\beta^1f(x)\,\mathrm{d} x
   \ge(1-\alpha)\int_\alpha^\beta f(x)\,\mathrm{d} x,
   $$

   后式等价于

   $$
   \frac1{1-\beta}\int_\beta^1f(x)\,\mathrm{d} x\ge\frac1{\beta-\alpha}\int_\alpha^\beta f(x)\,\mathrm{d} x.
   $$

   由积分中值定理，左右两端分别等于 $f(\xi_2)$ 与 $f(\xi_1)$，其中 $\xi_1\in(\alpha,\beta)$，$\xi_2\in(\beta,1)$；由 $\xi_2\ge\xi_1$ 及 $f$ 单调递增得 $f(\xi_2)\ge f(\xi_1)$，从而不等式成立。

   (2) 取 $0<\varepsilon<\beta-\alpha$，令 $f_\varepsilon$ 在 $[0,\alpha]$ 上为零，在 $[\alpha,\alpha+\varepsilon]$ 上从 $0$ 线性升至 $1$，在 $[\alpha+\varepsilon,1]$ 上恒为 $1$。两积分之比为

   $$
   \frac{\int_0^1f_\varepsilon\,\mathrm{d} x}{\int_\alpha^\beta f_\varepsilon\,\mathrm{d} x}=\frac{1-\alpha-\varepsilon/2}{\beta-\alpha-\varepsilon/2}\to\frac{1-\alpha}{\beta-\alpha}\quad(\varepsilon\to0^+),
   $$

   故任何更大的常数都不能使不等式对所有这样的 $f$ 成立。若要求严格递增，可用 $f_\varepsilon(x)+\varepsilon x$ 代替，极限比值相同。
