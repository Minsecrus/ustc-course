---
title: "2003 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2003 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2003-fall-final) / [答案](/math/mathematical-analysis-b1/2003-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2003-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（89 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2003-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2003-fall-final/2003-fall-final.tex) · [🗂️ 原合集（第 1 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

1. **（20 分，每小题 5 分）**叙述题。

   - (1) 写出函数 $f(x)$ 在区间 $[a,b]$ 上的 Riemann 积分的定义。

     **【解答】** 设 $P:a=x_0<x_1<\cdots<x_m=b$ 为 $[a,b]$ 的分割，网格宽度为
     $\|P\|=\max_i(x_i-x_{i-1})$，并任取 $\xi_i\in[x_{i-1},x_i]$。
     若存在有限实数 $I$，使对每个 $\varepsilon>0$，都有 $\delta>0$，对所有满足 $\|P\|<\delta$ 的分割及所有标志点选择，均有

     $$
     \left|\sum_{i=1}^m f(\xi_i)(x_i-x_{i-1})-I\right|<\varepsilon,
     $$

     则称 $f$ 在 $[a,b]$ 上 Riemann 可积，并称 $I$ 为其 Riemann 积分，记为 $\displaystyle\int_a^b f(x)\,\mathrm{d} x$。

   - (2) 写出带 Lagrange 余项的 Taylor 定理。

     **【解答】** 设 $x\ne x_0$，$f$ 在以 $x_0,x$ 为端点的闭区间上有直到 $n$ 阶的连续导数，并在相应开区间内有 $n+1$ 阶导数。则存在严格介于 $x_0$ 与 $x$ 之间的 $\xi$，使

     $$
     f(x)=\sum_{k=0}^n\frac{f^{(k)}(x_0)}{k!}(x-x_0)^k
     +\frac{f^{(n+1)}(\xi)}{(n+1)!}(x-x_0)^{n+1}.
     $$

     最后一项为 Lagrange 余项；$x=x_0$ 时等式直接成立，无需选择中间点。

   - (3) 写出关于函数是否 Riemann 可积的 Lebesgue 定理。

     **【解答】** Lebesgue 判别定理：有限闭区间 $[a,b]$ 上的有界实值函数 $f$ Riemann 可积，当且仅当其不连续点集合是 Lebesgue 零测集。
     这里零测指：任给 $\varepsilon>0$，该集合可由至多可数个开区间覆盖，且这些区间的总长度小于 $\varepsilon$。

   - (4) 写出微积分基本定理。

     **【解答】** 设 $f$ 在 $[a,b]$ 上 Riemann 可积，令 $G(x)=\displaystyle\int_a^x f(t)\,\mathrm{d} t$。则 $G$ 在 $[a,b]$ 上连续，在 $f$ 的每个连续内点 $x$ 有 $G'(x)=f(x)$。特别地，若 $f$ 连续，则 $G$ 是 $f$ 的原函数（端点处为相应的单侧导数）。

     Newton--Leibniz 公式：若 $F$ 在 $[a,b]$ 上连续、在 $(a,b)$ 内可导，且在 $(a,b)$ 内 $F'=f$，并且 $f$ 在 $[a,b]$ 上 Riemann 可积，则

     $$
     \int_a^b f(x)\,\mathrm{d} x=F(b)-F(a).
     $$

     特别地，对连续函数 $f$，上式适用于它的任一在闭区间上连续的原函数。

2. **（20 分，每小题 5 分）**求下列极限：

   - (1) $\displaystyle\lim_{x\to\infty}\frac{\int_0^{x^2}\arctan t\,\mathrm{d} t}{\sqrt{x^4+1} }$；

     **【解答】** 分部积分得分子为 $x^2\arctan(x^2)-\frac12\ln(1+x^4)$。分子、分母同除以 $x^2$，由 $\ln(1+x^4)/x^2\to0$、$\arctan(x^2)\to\pi/2$，得极限为 $\dfrac\pi2$。

     原表达式仅依赖于 $x^2$，所以 $x\to+\infty$ 与 $x\to-\infty$ 时都得到 $\pi/2$。

   - (2) $\displaystyle\lim_{x\to0}\frac{\cos x-\mathrm{e}^{-\frac{x^2}{2} } }{x^4}$；

     **【解答】** 

     $$
     \cos x=1-\frac{x^2}{2}+\frac{x^4}{24}+O(x^6),
     \qquad
     \mathrm{e}^{-x^2/2}=1-\frac{x^2}{2}+\frac{x^4}{8}+O(x^6).
     $$

     因此 $\cos x-\mathrm{e}^{-x^2/2}=-x^4/12+O(x^6)$，除以 $x^4$ 后取极限，结果为 $-\dfrac1{12}$。

   - (3) $\displaystyle\lim_{n\to\infty}\int_{n^2}^{n^2+n}\frac{\sin x}x\,\mathrm{d} x$；

     **【解答】** 

     $$
     \left|\int_{n^2}^{n^2+n}\frac{\sin x}{x}\,\mathrm{d} x\right|
     \leqslant\int_{n^2}^{n^2+n}\frac{\mathrm dx}{x}
     \leqslant\frac{n}{n^2}=\frac1n\longrightarrow0.
     $$

     故极限为零。

   - (4) $\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac{\cos\frac{(k-1)\pi}{2n}-\cos\frac{(k+1)\pi}{2n} }{1+\cos\frac{k\pi}{2n} }$。

     **【解答】** 令 $h=\pi/(2n)$。第 $k$ 项可化为

     $$
     \frac{\cos(kh-h)-\cos(kh+h)}{1+\cos(kh)}
     =2\sin h\,\tan\frac{kh}2.
     $$

     所以原和为

     $$
     2n\sin\frac{\pi}{2n}\cdot
     \frac1n\sum_{k=1}^n\tan\frac{k\pi}{4n}.
     $$

     第一因子趋于 $\pi$，第二因子是连续函数 $\tan(\pi t/4)$ 在 $[0,1]$ 上的 Riemann 和，趋于

     $$
     \int_0^1\tan\frac{\pi t}4\,\mathrm{d} t
     =-\frac4\pi\Big[\ln\cos\frac{\pi t}4\Big]_0^1=\frac{2\ln2}{\pi}.
     $$

     故所求极限为 $2\ln2$。

3. **（20 分，每小题 5 分）**求下列积分：

   - (1) $\displaystyle\int\sqrt x\ln^2x\,\mathrm{d} x$；

     **【解答】** 在 $x>0$ 上，两次分部积分得

     $$
     \int\sqrt x\,\ln^2x\,\mathrm{d} x
     =\frac23x^{3/2}\ln^2x-\frac43\int\sqrt x\,\ln x\,\mathrm{d} x,
     $$

     $$
     \int\sqrt x\,\ln x\,\mathrm{d} x
     =\frac23x^{3/2}\ln x-\frac49x^{3/2}+C.
     $$

     故原函数为

     $$
     x^{3/2}\left(\frac23\ln^2x-\frac89\ln x+\frac{16}{27}\right)+C.
     $$

   - (2) $\displaystyle\int\frac{\cos x\sin x}{(1+\sin^2x)^n}\,\mathrm{d} x$；

     **【解答】** 令 $u=1+\sin^2x$，则 $\mathrm du=2\sin x\cos x\,\mathrm{d} x$，于是

     $$
     \int\frac{\cos x\sin x}{(1+\sin^2x)^n}\,\mathrm{d} x
     =\frac12\int u^{-n}\,\mathrm{d} u
     =\begin{cases}
     \dfrac{(1+\sin^2x)^{1-n} }{2(1-n)}+C,&n\ne1,\\[8pt]
     \dfrac12\ln(1+\sin^2x)+C,&n=1.
     \end{cases}
     $$

   - (3) $\displaystyle\int_0^3\arcsin\sqrt{\frac{x}{1+x} }\,\mathrm{d} x$；

     **【解答】** 令 $x=\tan^2t$，则 $0\leqslant t\leqslant\pi/3$，且
     $\arcsin\sqrt{x/(1+x)}=\arcsin(\sin t)=t$。
     因此

     $$
     I=\int_0^{\pi/3}2t\tan t\sec^2t\,\mathrm{d} t
     =\big[t\tan^2t\big]_0^{\pi/3}-\int_0^{\pi/3}\tan^2t\,\mathrm{d} t
     =\pi-\big[\tan t-t\big]_0^{\pi/3}
     =\frac{4\pi}{3}-\sqrt3.
     $$

   - (4) $\displaystyle\int_0^{+\infty}\mathrm{e}^{-\sqrt x}\,\mathrm{d} x$。

     **【解答】** 令 $t=\sqrt x$，得到

     $$
     \int_0^{+\infty}\mathrm{e}^{-\sqrt x}\,\mathrm{d} x
     =2\int_0^{+\infty}t\mathrm{e}^{-t}\,\mathrm{d} t
     =2\Big[-(t+1)\mathrm{e}^{-t}\Big]_0^{+\infty}=2.
     $$

     这里 $(t+1)\mathrm{e}^{-t}\to0$（$t\to+\infty$），所以广义积分确实收敛。

4. **（20 分）**求参数方程

   $$
   \begin{cases}x=a(\cos t+t\sin t),\\ y=a(\sin t-t\cos t)\end{cases}
   $$

   （$0\leqslant t\leqslant2\pi$ 为参数，$a>0$ 为常数）所表示的曲线的弧长和曲率。

   **【解答】** **弧长：**

   $$
   x'(t)=at\cos t,\qquad y'(t)=at\sin t,
   \qquad \sqrt{x'^2+y'^2}=at\quad(0\leqslant t\leqslant2\pi).
   $$

   故弧长 $L=\displaystyle\int_0^{2\pi}at\,\mathrm{d} t=2\pi^2a$。

   **曲率：**

   $$
   x''=a(\cos t-t\sin t),\qquad
   y''=a(\sin t+t\cos t),
   $$

   从而 $x'y''-y'x''=a^2t^2$，$x'^2+y'^2=a^2t^2$。因此

   $$
   \kappa(t)=\frac{|x'y''-y'x''|}{(x'^2+y'^2)^{3/2} }
   =\frac1{at}\qquad(0<t\leqslant2\pi).
   $$

   在 $t=0$ 处，该参数的速度为零，通常正则参数曲率公式不适用；$t\to0^+$ 时曲率趋于 $+\infty$，没有有限的连续延拓。

5. **（10 分）**求满足函数方程

   $$
   \int_0^x tf(t)\,\mathrm{d} t=\frac12x\int_0^x f(t)\,\mathrm{d} t
   $$

   的连续函数 $f(x)$。

   **【解答】** 设 $F(x)=\displaystyle\int_0^xf(t)\,\mathrm{d} t$。因 $f$ 连续，$F'=f$。对原等式求导得

   $$
   xf(x)=\tfrac12F(x)+\tfrac12xf(x),
   \qquad\text{即}\quad F(x)=xf(x).
   $$

   对 $x\ne0$，

   $$
   \left(\frac{F(x)}x\right)'
   =\frac{xF'(x)-F(x)}{x^2}=0.
   $$

   因此 $f=F/x$ 在正、负半轴上各为常数。由零点处的连续性，两常数均等于 $f(0)$，故 $f\equiv C$。
   反之，每个常数函数使原等式两边均为 $Cx^2/2$，所以全部连续解为常数函数 $f(x)\equiv C$。若题目在含零的区间上理解，同一论证限制于该区间即可。

6. **（10 分）**设函数 $f(x)$ 在区间 $[0,1]$ 上有连续的导函数，且 $f(0)=0$。求证：

   $$
   \int_0^1|f(x)|^2\,\mathrm{d} x\leqslant\frac12\int_0^1(1-x^2)|f'(x)|^2\,\mathrm{d} x,
   $$

   等号成立当且仅当 $f(x)\equiv cx$，其中 $c$ 为常数。

   **【解答】** **不等式：**由 $f(0)=0$ 及 Cauchy--Schwarz 不等式，

   $$
   f(x)=\int_0^xf'(t)\,\mathrm{d} t,\qquad
   |f(x)|^2\leqslant x\int_0^x|f'(t)|^2\,\mathrm{d} t.
   $$

   对 $x\in[0,1]$ 积分，并在三角区域 $0\leqslant t\leqslant x\leqslant1$ 上交换积分次序，得

   $$
   \int_0^1|f(x)|^2\,\mathrm{d} x
   \leqslant\int_0^1|f'(t)|^2\left(\int_t^1x\,\mathrm{d} x\right)\mathrm dt
   =\frac12\int_0^1(1-t^2)|f'(t)|^2\,\mathrm{d} t.
   $$

   换序可由被积函数的连续性（或非负函数积分的 Tonelli 定理）保证。

   **等号条件：**记 $D(x)=x\displaystyle\int_0^x|f'(t)|^2\,\mathrm{d} t-|f(x)|^2\geqslant0$。上面的证明表明，若取等号，则连续非负函数 $D$ 在 $[0,1]$ 上的积分为零，故 $D$ 处处为零。在 $x=1$ 处应用 Cauchy--Schwarz 不等式的等号条件，$f'$ 几乎处处等于某常数 $c$；由连续性，处处有 $f'=c$，因此 $f(x)=cx$。反之每个这样的函数都使 $D\equiv0$，从而等号成立。
