---
title: "2016 年秋季学期数学分析 A3 期末试卷及参考解答"
---

# 2016 年秋季学期数学分析 A3 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a3/2016-fall-final) / [答案](/math/mathematical-analysis-a3/2016-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2016-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（86 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2016-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2016-fall-final/2016-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2016-fall-final.pdf)

</div>

1. 判断敛散性

   - (1) $\displaystyle\sum_{n=1}^{\infty}n!\left(\frac{x}{n}\right)^n$，$x\ge0$ 敛散性；

     **【解答】** $x=0$ 时各项为零。对 $x>0$，记 $a_n=n!(x/n)^n$，则 $a_{n+1}/a_n=x(1+1/n)^{-n}\to x/e$。因此 $0<x<e$ 收敛、$x>e$ 发散。$x=e$ 时，由 $n\ln(1+1/n)<1$ 知 $a_{n+1}/a_n>1$，所以 $a_n$ 不趋于零，级数发散。收敛集为 $[0,e)$。

   - (2) $\displaystyle\sum_{n=1}^{\infty}(-1)^n\frac{\ln n}{n}$ 的条件收敛和绝对收敛性；

     **【解答】** 令 $b_n=(\ln n)/n$。当 $x>e$ 时，$(\ln x/x)'=(1-\ln x)/x^2<0$，且 $b_n\to0$。故交错级数由 Leibniz 判别法收敛。但 $n\ge3$ 时 $b_n\ge1/n$，所以绝对值级数发散。原级数条件收敛。

   - (3) $\displaystyle\sum_{n=1}^{\infty}x^2e^{-nx}$，$x\ge0$ 的一致收敛性；

     **【解答】** 令 $t=nx$，则 $x^2e^{-nx}=n^{-2}t^2e^{-t}$。在 $t\ge0$ 上 $t^2e^{-t}$ 的最大值为 $4e^{-2}$，在 $t=2$ 取得。因 $\sum_{n\ge1}4e^{-2}/n^2$ 收敛，由 Weierstrass 判别法知原级数在整个 $[0,\infty)$ 上一致绝对收敛，且 $x=0$ 时各项为零。

   - (4) $\displaystyle\prod_{n=1}^{\infty}\left(1+\frac1n\right)^{1/n}$ 敛散性；

     **【解答】** 各因子为正，而

     $$
     \frac1n\ln(1+1/n)\sim\frac1{n^2}.
     $$

     故对数级数收敛到有限实数 $L$。第 $N$ 个部分乘积等于
     $\exp(\sum_{n=1}^N n^{-1}\ln(1+1/n))$，随 $N\to\infty$ 趋于 $e^L>0$。因此无穷乘积收敛。

   - (5) $\displaystyle\int_0^1\frac{\ln x}{\sqrt{1-x^2} }\,\mathrm{d} x$ 敛散性。

     **【解答】** 在 $0<x\le1/2$ 上，

     $$
     \frac{|\ln x|}{\sqrt{1-x^2} }\le\frac2{\sqrt3}|\ln x|,
     \qquad \int_0^{1/2}|\ln x|\,\,\mathrm{d} x<\infty.
     $$

     在 $x\to1^-$ 时，

     $$
     \frac{|\ln x|}{\sqrt{1-x^2} }
     =\frac{-\ln x}{1-x}\sqrt{\frac{1-x}{1+x} }\longrightarrow0.
     $$

     故右端点补值为零后连续，左端点的绝对值积分也收敛。因此所给广义积分绝对收敛。

2. 用幂级数计算 $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^n}{1+3n}$。

   **【解答】** 对 $|x|<1$ 定义

   $$
   F(x)=\sum_{n=1}^{\infty}\frac{(-1)^nx^{3n+1} }{3n+1}.
   $$

   幂级数在收敛区间内可逐项求导，因此

   $$
   F'(x)=-\frac{x^3}{1+x^3},\qquad
   F(x)=-x+\int_0^x\frac{\,\mathrm{d} t}{1+t^3}.
   $$

   目标交错级数由 Leibniz 判别法收敛，Abel 定理给出其和为 $F(1^-)$。分式分解及积分得

   $$
   \frac1{1+t^3}=\frac1{3(t+1)}+\frac{2-t}{3(t^2-t+1)},
   $$

   $$
   \int\frac{\,\mathrm{d} t}{1+t^3}
   =\frac13\ln(t+1)-\frac16\ln(t^2-t+1)
   +\frac1{\sqrt3}\arctan\frac{2t-1}{\sqrt3}+C.
   $$

   故

   $$
   \sum_{n=1}^{\infty}\frac{(-1)^n}{1+3n}
   =-1+\frac{\ln2}{3}+\frac{\pi}{3\sqrt3}.
   $$

3. 设 $a>-1$，计算积分 $\displaystyle\int_1^{\infty}\frac{1-e^{-ax} }{xe^x}\,\mathrm{d} x$。

   **【解答】** 拆成两项作换元 $t=(1+a)x$。因 $a>-1$，两项均在无穷处指数衰减、分别绝对可积，故

   $$
   \int_1^\infty\frac{e^{-x}-e^{-(1+a)x} }x\,\mathrm dx
   =\int_1^\infty\frac{e^{-t} }t\,\mathrm dt-\int_{1+a}^\infty\frac{e^{-t} }t\,\mathrm dt
   =\int_1^{1+a}\frac{e^{-t} }t\,\mathrm dt .
   $$

   此有向积分也适用于 $-1<a<0$。

4. 求 $\displaystyle\phi(u):=\int_1^{\infty}\frac{\sin x}{x^u}\,\mathrm{d} x$ 的定义域，并讨论其连续性。

   **【解答】** （按实参数 $u$ 讨论。）对任意 $\delta>0$、$u\ge\delta$ 及 $B>A\ge1$，分部积分有

   $$
   \left|\int_A^B x^{-u}\sin x\,\,\mathrm{d} x\right|
   \le A^{-u}+B^{-u}+u\int_A^B x^{-u-1}\,\,\mathrm{d} x
   =2A^{-u}\le 2A^{-\delta}.
   $$

   因此积分对 $u>0$ 收敛，且在 $[\delta,\infty)$ 一致收敛。有限截断积分关于 $u$ 连续，故 $\phi$ 在整个 $(0,\infty)$ 连续。若 $u\le0$，在 $[2k\pi+\pi/6,2k\pi+5\pi/6]$ 上 $\sin x\ge1/2$ 且 $x^{-u}\ge1$，相应尾积分至少为 $\pi/3$，违反 Cauchy 准则，故定义域恰是 $(0,\infty)$。另有 $u>1$ 时绝对收敛；$0<u\le1$ 时上述半波区间给出常数倍 $k^{-u}$ 的发散下界，故条件收敛。

5. 在 $[-\pi,\pi]$ 上把 $f(x)=1-2x^2$ 展开成傅立叶级数，并计算 $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1} }{n^2}$ 和 $\displaystyle\sum_{n=1}^{\infty}\frac1{n^4}$。

   **【解答】** **Fourier 展开.** $f$ 为偶函数，故 $b_n=0$，并且

   $$
   a_0=\frac2\pi\int_0^\pi(1-2x^2)\,\,\mathrm{d} x=2-\frac{4\pi^2}{3}.
   $$

   当 $n\ge1$ 时，两次分部积分给出

   $$
   \int_0^\pi x^2\cos(nx)\,\,\mathrm{d} x
   =\left[\frac{x^2\sin(nx)}n+\frac{2x\cos(nx)}{n^2}
   -\frac{2\sin(nx)}{n^3}\right]_0^\pi
   =\frac{2\pi(-1)^n}{n^2}.
   $$

   因此 $a_n=-8(-1)^n/n^2$。函数的 $2\pi$ 周期延拓连续且分段光滑，特别是 $f(-\pi)=f(\pi)$，所以在整个 $[-\pi,\pi]$ 上

   $$
   1-2x^2=1-\frac{2\pi^2}{3}
   +8\sum_{n=1}^{\infty}\frac{(-1)^{n+1} }{n^2}\cos(nx).
   $$

   **求 $\sum(-1)^{n-1}/n^2$.** 在上述 Fourier 展开式中令 $x=0$，得

   $$
   1=1-\frac{2\pi^2}{3}
   +8\sum_{n=1}^\infty\frac{(-1)^{n+1} }{n^2}.
   $$

   故 $\displaystyle\sum_{n=1}^\infty\frac{(-1)^{n-1} }{n^2}=\frac{\pi^2}{12}$。

   **求 $\sum1/n^4$.** 由 Parseval 等式及上述系数，

   $$
   \frac1\pi\int_{-\pi}^{\pi}(1-2x^2)^2\,\,\mathrm{d} x
   =\frac12\left(2-\frac{4\pi^2}{3}\right)^2
   +64\sum_{n=1}^{\infty}\frac1{n^4}.
   $$

   左边为 $2-8\pi^2/3+8\pi^4/5$，右边常数部分为
   $2-8\pi^2/3+8\pi^4/9$。相减得到

   $$
   64\sum_{n=1}^\infty\frac1{n^4}
   =\frac{32\pi^4}{45},
   \qquad
   \sum_{n=1}^\infty\frac1{n^4}=\frac{\pi^4}{90}.
   $$

6. 用傅立叶积分公式证明：

   $$
   \int_0^{\infty}\frac{\sin u\pi\,\sin ux}{1-u^2}\,\mathrm{d} u=
   \begin{cases}\dfrac\pi2\sin x,&|x|\le\pi;\\0,&|x|>\pi.\end{cases}
   $$

   **【解答】** 令 $F(t)=\sin t$（$|t|\leq\pi$），其余取零。$F$ 连续、分段光滑、绝对可积且为奇函数。对 $u\ne1$，积化和差得

   $$
   b(u)=\int_0^\pi\sin t\sin(ut)\,\mathrm dt
   =\frac12\left(\frac{\sin((u-1)\pi)}{u-1}-\frac{\sin((u+1)\pi)}{u+1}\right)
   =\frac{\sin(\pi u)}{1-u^2}.
   $$

   在 $u=1$ 处按连续延拓取 $b(1)=\int_0^\pi\sin^2 t\,\mathrm dt=\pi/2$。又 $b(u)=O(u^{-2})$（$u\to+\infty$），所以反演积分绝对收敛。傅里叶正弦积分反演给出 $F(x)=\frac2\pi\int_0^\infty b(u)\sin(ux)\,\mathrm du$（$x\geq0$），由奇性推广至 $x<0$。所求积分即 $\pi F(x)/2$，在 $x=\pm\pi$ 处为零。

7. 设 $f(x)\in C^1[0,\infty)$ 且单调递减趋于0。证明：

   - (1) 若 $\displaystyle\int_0^{\infty}f(x)\,\mathrm{d} x$ 收敛，则 $\displaystyle\lim_{x\to\infty}xf(x)=0$。
   - (2) 求证：$\displaystyle\int_0^{\infty}f(x)\,\mathrm{d} x$ 收敛，当且仅当 $\displaystyle\int_0^{\infty}xf'(x)\,\mathrm{d} x$ 收敛。

   **【解答】** (1) 由 $f$ 单调递减且趋于零，知 $f(x)\ge0$。对 $x>0$，

   $$
   0\le\frac x2 f(x)\le\int_{x/2}^x f(t)\,\,\mathrm{d} t
   \le\int_{x/2}^{\infty}f(t)\,\,\mathrm{d} t.
   $$

   最右边是收敛非负积分的尾部，趋于零。夹逼即得 $xf(x)\to0$。

   (2) 对 $R>0$，分部积分得

   $$
   \int_0^R xf'(x)\,\,\mathrm{d} x=Rf(R)-\int_0^R f(x)\,\,\mathrm{d} x. \tag{*}
   $$

   若 $\int_0^\infty f$ 收敛，由 (1) 有 $Rf(R)\to0$，代入 $(*)$ 即得另一积分收敛。
   反之，若 $\int_0^\infty xf'(x)\,\,\mathrm{d} x$ 收敛，则因 $f'\le0$，
   $\int_0^\infty x|f'(x)|\,\,\mathrm{d} x<\infty$。由基本定理及 $f(\infty)=0$，

   $$
   f(R)=\int_R^\infty(-f'(t))\,\,\mathrm{d} t,\qquad
   0\le Rf(R)\le\int_R^\infty t|f'(t)|\,\,\mathrm{d} t\longrightarrow0.
   $$

   再由 $(*)$，$\int_0^R f$ 有有限极限。两个积分同时收敛，且其和等于零。

8. 设 $\{f_n(x)\}$ 是一列关于 $x\in[0,1]$ 单调递增的函数，$\lim_{n\to\infty}f_n(x)=f(x)$，$x\in[0,1]$，且 $f(x)$ 连续。证明上述收敛是一致收敛。

   **【解答】** 任给 $\varepsilon>0$。由 $f$ 在 $[0,1]$ 上一致连续，可取有限分点
   $0=x_0<x_1<\cdots<x_m=1$，使每个小区间内 $f$ 的任意两值相差小于 $\varepsilon/3$。
   由这些分点处的逐点收敛，存在同一 $N$，使 $n\ge N$ 时，对所有 $j$ 都有
   $|f_n(x_j)-f(x_j)|<\varepsilon/3$。
   任取 $x\in[x_j,x_{j+1}]$。单调性给出
   $f_n(x_j)\le f_n(x)\le f_n(x_{j+1})$，故

   $$
   f_n(x)-f(x)
   \le f_n(x_{j+1})-f(x_{j+1})+f(x_{j+1})-f(x)<2\varepsilon/3,
   $$

   $$
   f_n(x)-f(x)
   \ge f_n(x_j)-f(x_j)+f(x_j)-f(x)>-2\varepsilon/3.
   $$

   于是 $\sup_{x\in[0,1]}|f_n(x)-f(x)|\le2\varepsilon/3<\varepsilon$，即一致收敛。
