---
title: "2005 年秋季学期数学分析 B1 期末试卷参考解答"
---

# 2005 年秋季学期数学分析 B1 期末试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2005-fall-final) / **答案** / [试题+答案](/math/mathematical-analysis-b1/2005-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2005-fall-final-answers.pdf) · [⬇️ 下载 PDF（71 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2005-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2005-fall-final/2005-fall-final.tex) · [🗂️ 原合集（第 2 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

1.

   - (1) 设 $x\ne x_0$，$f$ 在以 $x_0,x$ 为端点的闭区间上有直到 $n$ 阶的连续导数，并在相应开区间内有 $n+1$ 阶导数。则存在严格介于 $x_0,x$ 之间的 $\xi$，使

     $$
     f(x)=\sum_{k=0}^n\frac{f^{(k)}(x_0)}{k!}(x-x_0)^k
     +\frac{f^{(n+1)}(\xi)}{(n+1)!}(x-x_0)^{n+1}.
     $$

     最后一项是 Lagrange 余项。$x=x_0$ 时等式直接成立，无需中间点。

   - (2) 对 $[a,b]$ 的分割 $P:a=x_0<x_1<\cdots<x_m=b$，令
     $\|P\|=\max_i(x_i-x_{i-1})$，并任取 $\xi_i\in[x_{i-1},x_i]$。
     若存在有限实数 $I$，使任给 $\varepsilon>0$ 都能选 $\delta>0$，对所有 $\|P\|<\delta$ 的分割及所有标志点，均有

     $$
     \left|\sum_{i=1}^m f(\xi_i)(x_i-x_{i-1})-I\right|<\varepsilon,
     $$

     则称 $f$ 在 $[a,b]$ 上 Riemann 可积，$I=\displaystyle\int_a^b f(x)\,\mathrm{d} x$ 为其 Riemann 积分。

   - (3) 有限闭区间 $[a,b]$ 上的有界函数 $f$ Riemann 可积，当且仅当其间断点集为 Lebesgue 零测集。零测指任给 $\varepsilon>0$，该集合都可用至多可数个开区间覆盖，且这些区间的总长度小于 $\varepsilon$。

   - (4) 设 $f$ 在 $[a,b]$ 上 Riemann 可积，令 $G(x)=\displaystyle\int_a^x f(t)\,\mathrm{d} t$。则 $G$ 在 $[a,b]$ 上连续，在 $f$ 的任一连续内点 $x$ 有 $G'(x)=f(x)$。特别地，连续函数的变上限积分是其原函数。

     若 $F$ 在 $[a,b]$ 上连续，在 $(a,b)$ 内可导，且在 $(a,b)$ 内 $F'=f$，而 $f$ 在 $[a,b]$ 上 Riemann 可积，则有 Newton--Leibniz 公式

     $$
     \int_a^b f(x)\,\mathrm{d} x=F(b)-F(a).
     $$

     连续函数 $f$ 和它在闭区间上连续的原函数满足这一公式的假设。

2.

   - (1) 

   $$
   0\leqslant\int_{n^2}^{n^2+n}\frac{\arctan x}{x}\,\mathrm{d} x
   \leqslant\frac\pi2\int_{n^2}^{n^2+n}\frac{\mathrm dx}{x}
   \leqslant\frac{\pi}{2n}\longrightarrow0.
   $$

     故极限为零。

   - (2) 因 $p>0$，$t^p$ 在 $[0,1]$ 上连续，所以

     $$
     \frac{\sum_{k=1}^n k^p}{n^{p+1} }
     =\frac1n\sum_{k=1}^n\left(\frac kn\right)^p
     \longrightarrow\int_0^1t^p\,\mathrm{d} t=\frac1{p+1}.
     $$

   - (3) 在 $x>0$ 上，

     $$
     \int x(\ln x)^2\,\mathrm{d} x
     =\frac{x^2}{2}(\ln x)^2-\int x\ln x\,\mathrm{d} x,
     \qquad
     \int x\ln x\,\mathrm{d} x=\frac{x^2}{2}\ln x-\frac{x^2}{4}+C.
     $$

     所以原函数为
     $\dfrac{x^2}{2}(\ln x)^2-\dfrac{x^2}{2}\ln x+\dfrac{x^2}{4}+C$。

   - (4) 令 $u=\sqrt{x/(1+x)}$，则
     $x=\dfrac{u^2}{1-u^2}$，$\mathrm dx=\dfrac{2u}{(1-u^2)^{2} }\,\mathrm{d} u$，且 $\dfrac1{1+x}=1-u^2$。
     因此

     $$
     I=\int_0^{1/2}\frac{2u^2}{1-u^2}\,\mathrm{d} u
     =\left[-2u+\ln\frac{1+u}{1-u}\right]_0^{1/2}
     =\ln3-1.
     $$

3. **弧长：**

   $$
   \boldsymbol r'(t)=\frac1{\sqrt2}(\cos t,1,\sin t),
   \qquad |\boldsymbol r'(t)|^2=\frac12(\cos^2t+1+\sin^2t)=1.
   $$

   故 $L=\displaystyle\int_0^{2\pi}|\boldsymbol r'(t)|\,\mathrm{d} t=2\pi$。

   **曲率：**

   $$
   \boldsymbol r''(t)=\frac1{\sqrt2}(-\sin t,0,\cos t),
   \quad |\boldsymbol r''|=\frac1{\sqrt2},
   \quad \boldsymbol r'\cdot\boldsymbol r''=0.
   $$

   结合 $|\boldsymbol r'|=1$，有
   $|\boldsymbol r'\times\boldsymbol r''|=1/\sqrt2$，从而
   $\kappa=\dfrac{|\boldsymbol r'\times\boldsymbol r''|}{|\boldsymbol r'|^3}=\dfrac1{\sqrt2}$。

4. 令
   $f_e(x)=\big(f(x)+f(-x)\big)/2$、$f_o(x)=\big(f(x)-f(-x)\big)/2$。
   其中 $f_o$ 连续且为奇函数，故可以在题设中取 $g=f_o$，得到

   $$
   0=\int_{-1}^1f f_o\,\mathrm{d} x
   =\int_{-1}^1 f_e f_o\,\mathrm{d} x+\int_{-1}^1 f_o^2\,\mathrm{d} x
   =\int_{-1}^1 f_o^2\,\mathrm{d} x.
   $$

   这里 $f_ef_o$ 为奇函数且可积，其在对称区间上的积分为零。因 $f_o^2$ 连续非负，积分为零迫使其处处为零。所以 $f(x)=f(-x)$，即 $f$ 为偶函数。

5. 设 $F(x)=\displaystyle\int_0^xf(t)\,\mathrm{d} t$，则 $F'=f$ 且 $F(0)=0$。
   原式求导得

   $$
   xf(x)=F(x)+(x-1)f(x),
   \qquad\text{即}\quad F(x)=f(x)=F'(x).
   $$

   因此 $\big(\mathrm{e}^{-x}F(x)\big)'=0$，故 $F(x)=C\mathrm{e}^x$。由 $F(0)=0$ 得 $C=0$，所以 $f=F'\equiv0$。

6. **不等式：**由 $f(0)=f(1)=0$，分部积分给出

   $$
   \int_0^1 f(x)\,\mathrm{d} x=-\int_0^1 \left(x-\tfrac12\right)f'(x)\,\mathrm{d} x.
   $$

   由 Cauchy--Schwarz 不等式与 $\displaystyle\int_0^1\left(x-\tfrac12\right)^2\,\mathrm{d} x=\frac1{12}$ 即得所需估计。

   **另一证法：**由 $f(x)=\displaystyle\int_0^x f'(t)\,\mathrm{d} t$ 并交换积分次序，得

   $$
   \int_0^1 f(x)\,\mathrm{d} x=\int_0^1(1-t)f'(t)\,\mathrm{d} t
   =\int_0^1\left(\tfrac12-t\right)f'(t)\,\mathrm{d} t,
   $$

   其中用到 $\displaystyle\int_0^1 f'(t)\,\mathrm{d} t=0$。对最后一式应用 Cauchy--Schwarz 不等式即得所证。

   **等号条件：**两种证法中的同一恒等式为
   $\displaystyle\int_0^1f(x)\,\mathrm{d} x=\int_0^1\left(\tfrac12-x\right)f'(x)\,\mathrm{d} x$。
   Cauchy--Schwarz 不等式取等号当且仅当存在常数 $\lambda$，使
   $f'(x)=\lambda\left(\tfrac12-x\right)$ 几乎处处成立。由 $f'$ 连续，该关系处处成立。
   积分并用 $f(0)=0$ 得

   $$
   f(x)=\frac{\lambda}{2}x(1-x)=Ax(1-x).
   $$

   反之，对此函数，$\displaystyle\int_0^1f\,\mathrm{d} x=\frac A6$，$\displaystyle\int_0^1|f'|^2\,\mathrm{d} x=\frac{A^2}3$，故不等式两边均为 $\dfrac{A^2}{36}$。因此等号成立当且仅当 $f(x)\equiv Ax(1-x)$。
