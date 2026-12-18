---
title: "2019 年秋季学期数学分析 A3 期末试卷及参考解答"
---

# 2019 年秋季学期数学分析 A3 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a3/2019-fall-final) / [答案](/math/mathematical-analysis-a3/2019-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2019-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（94 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2019-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2019-fall-final/2019-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2019-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2019-fall-final-2.pdf)

</div>

1. 计算题：需要写出具体的计算过程和引用的定理。

   1. 设 $\displaystyle f(x):=\sum_{n=1}^{\infty}\frac{\cos nx}{n^2}$，求 $\displaystyle\int_0^{\pi}f(x)\,\mathrm{d} x$。

      **【解答】** 由 $|\cos(nx)/n^2|\le1/n^2$ 及 $\sum n^{-2}<\infty$，Weierstrass 判别法保证级数在 $\mathbb R$ 上一致收敛。故在 $[0,\pi]$ 上可逐项积分：

      $$
      \int_0^\pi f(x)\,\mathrm{d} x
      =\sum_{n=1}^\infty\frac1{n^2}\left[\frac{\sin(nx)}n\right]_0^\pi=0.
      $$

   2. 设 $\displaystyle f(x)=\int_{\cos x}^{\sin x}e^{t^2+xt}\,\mathrm{d} t$，求 $f'(0)$。

      **【解答】** 被积函数与其 $x$ 偏导连续，可用 Leibniz 公式（含有向积分）：

      $$
      f'(x)=e^{\sin^2x+x\sin x}\cos x
      +e^{\cos^2x+x\cos x}\sin x+\int_{\cos x}^{\sin x}t e^{t^2+xt}\,\mathrm{d} t.
      $$

      所以 $f'(0)=1+\int_1^0 t e^{t^2}\,\mathrm{d} t=(3-e)/2$。

   3. 设 $\displaystyle f(x)=\begin{cases}\cos x,&|x|\le\frac\pi2,\\0,&|x|>\frac\pi2.\end{cases}$ 求 $f$ 的傅立叶级数表示。

      **【解答】** 取通常的 $2\pi$ 傅立叶级数，即展开 $f|_{[-\pi,\pi]}$ 的周期延拓。偶性给出 $b_n=0$，

      $$
      a_n=\frac2\pi\int_0^{\pi/2}\cos x\cos(nx)\,\mathrm{d} x .
      $$

      于是 $a_0=2/\pi,\ a_1=1/2$，其余奇指标的系数为零。积化和差得 $a_{2k}=2(-1)^{k-1}/[\pi(4k^2-1)]$。周期延拓连续且分段光滑，故它处处等于

      $$
      \frac1\pi+\frac12\cos x+\frac2\pi\sum_{k=1}^\infty \frac{(-1)^{k-1} }{4k^2-1}\cos(2kx).
      $$

   4. 设 $b>a>0$，计算积分 $\displaystyle\int_0^{+\infty}\frac{e^{-ax}-e^{-bx} }x\,\mathrm{d} x$。

      **【解答】** 对 $x>0$，

      $$
      \frac{e^{-ax}-e^{-bx} }x=\int_a^b e^{-tx}\,\mathrm{d} t.
      $$

      因 $b>a>0$，二重被积函数非负，Tonelli 定理允许交换积分次序。因此

      $$
      \int_0^\infty\frac{e^{-ax}-e^{-bx} }x\,\mathrm{d} x
      =\int_a^b\left(\int_0^\infty e^{-tx}\,\mathrm{d} x\right)\,\mathrm{d} t
      =\int_a^b\frac{\,\mathrm{d} t}t=\ln\frac ba.
      $$

      右边有限，亦证明原积分收敛；被积函数在零端补值为 $b-a$。

   5. 计算极限 $\displaystyle\lim_{n\to\infty}\int_0^{+\infty}e^{-x^n}\,\mathrm{d} x$。

      **【解答】** 当 $0\le x<1$ 时 $e^{-x^n}\to1$，当 $x>1$ 时 $e^{-x^n}\to0$；点 $x=1$ 不影响积分值。在 $[0,1]$ 上有上界 $1$，而 $x\ge1,n\ge1$ 时有 $e^{-x^n}\le e^{-x}$。对两段分别应用支配收敛定理，得到

      $$
      \lim_{n\to\infty}\int_0^\infty e^{-x^n}\,\mathrm{d} x=\int_0^1 1\,\mathrm{d} x=1.
      $$

2. 已知 $\displaystyle\phi(u):=\int_1^{+\infty}f(x,u)\,\mathrm{d} x$ 在 $[a,b]$ 上一致收敛，函数 $f$ 在 $[1,+\infty)\times[a,b]$ 上连续。证明：$\phi(u)$ 是连续函数。

   **【解答】** 固定 $u_0\in[a,b]$ 和 $\varepsilon>0$。由一致收敛，取 $B>1$ 使所有 $u\in[a,b]$ 满足
   $\left|\int_B^\infty f(x,u)\,\mathrm{d} x\right|<\varepsilon/3$。
   由 $f$ 在紧矩形 $[1,B]\times[a,b]$ 上一致连续，可取 $\delta>0$，使 $|u-u_0|<\delta$ 时
   $\sup_{1\le x\le B}|f(x,u)-f(x,u_0)|<\varepsilon/[3(B-1)]$。
   于是

   $$
   |\phi(u)-\phi(u_0)|
   \le\int_1^B|f(x,u)-f(x,u_0)|\,\mathrm{d} x
   +\left|\int_B^\infty f(x,u)\,\mathrm{d} x\right|
   +\left|\int_B^\infty f(x,u_0)\,\mathrm{d} x\right|
   <\varepsilon.
   $$

   这对端点按相对定义同样成立，故 $\phi\in C[a,b]$。

3. 设 $0<u<2$，问：反常积分 $\displaystyle\int_0^{+\infty}\frac{\sin x}{x^u}\,\mathrm{d} x$ 何时条件收敛？何时绝对收敛？

   **【解答】** 在零点附近 $\sin x/x^u\sim x^{1-u}$，$0<u<2$ 保证绝对可积。在无穷处 $x^{-u}\downarrow0$ 且 $\sin x$ 的原函数有界，故由 Dirichlet 判别法收敛。$u>1$ 时与 $x^{-u}$ 比较得绝对收敛；$0<u\le1$ 时，在 $[k\pi+\pi/6,k\pi+5\pi/6]$ 上 $|\sin x|\ge1/2$，绝对积分下界为正的常数乘 $\sum_{k\ge1}(k+1)^{-u}=\infty$。故 $0<u\le1$ 时条件收敛，$1<u<2$ 时绝对收敛。

4.

   - (1) 计算：$\pi-x$ 在 $[0,\pi]$ 上的正弦傅立叶级数。

     **【解答】** 正弦系数为

     $$
     b_n=\frac2\pi\int_0^\pi(\pi-x)\sin(nx)\,\mathrm{d} x
     =\frac2\pi\left(\frac{\pi(1-(-1)^n)}n
     +\frac{\pi(-1)^n}n\right)=\frac2n.
     $$

     对奇延拓再作 $2\pi$ 周期延拓，由分段光滑函数的 Fourier 收敛定理，

     $$
     \pi-x=2\sum_{n=1}^\infty\frac{\sin(nx)}n\qquad(0<x<\pi).
     $$

     在 $x=0,\pi$，级数和均为零；$x=\pi$ 时等于原函数值，$x=0$ 时等于奇延拓的左右极限平均。

   - (2) 计算：$\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1} }{2n-1}$ 和 $\displaystyle\sum_{n=1}^{\infty}\frac1{n^2}$。

     （原卷第一个式子的分母印作 $n$，据原卷勘误应为 $2n-1$。）

     **【解答】** 在 (1) 中令 $x=\pi/2$，偶数项为零，奇数项符号交替，因此

     $$
     \frac\pi2
     =2\sum_{n=1}^\infty\frac{\sin(n\pi/2)}n
     =2\sum_{k=1}^\infty\frac{(-1)^{k-1} }{2k-1}.
     $$

     所以 $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1} }{2n-1}=\frac\pi4$。

     由正弦级数的 Parseval 等式，

     $$
     4\sum_{n=1}^\infty\frac1{n^2}
     =\frac2\pi\int_0^\pi(\pi-x)^2\,\mathrm{d} x
     =\frac{2\pi^2}{3}.
     $$

     故 $\displaystyle\sum_{n=1}^\infty \frac1{n^2}=\frac{\pi^2}6$。

   - (3) 问：(1) 中的傅立叶级数在 $(0,\pi)$ 上是否一致收敛？

     **【解答】** 由 (1)，$b_n=2/n$，奇延拓的周期函数分段光滑，故由 Fourier 收敛定理，$S_N(x)=\sum_{n=1}^N(2/n)\sin(nx)$ 在 $0<x<\pi$ 逐点趋于 $\pi-x$。每个固定 $N$ 都满足 $\lim_{x\downarrow0}S_N(x)=0$，于是 $\sup_{0<x<\pi}|S_N(x)-(\pi-x)|\ge\pi$。故在 $(0,\pi)$ 上不一致收敛。

5. 令 $\displaystyle\phi(u):=\int_0^{+\infty}\frac{\sin ux}{1+x^2}\,\mathrm{d} x$，其中 $u$ 是非负实数。问：$u$ 在什么范围内使得

   - (1) $\phi(u)$ 是连续的？

     **【解答】** 对任意 $M>0$，截断积分 $\phi_M(u)=\int_0^M\sin(ux)/(1+x^2)\,\mathrm{d} x$ 关于 $u$ 连续，且

     $$
     \sup_{u\ge0}|\phi(u)-\phi_M(u)|\le \int_M^\infty\frac{\,\mathrm{d} x}{1+x^2}\longrightarrow0.
     $$

     因此 $\phi$ 是连续函数的一致极限，在 $[0,\infty)$ 连续，$0$ 点按右连续理解。

   - (2) $\phi(u)$ 具有连续的导数？

     **【解答】** 对任意 $0<\alpha<\beta$，函数 $g(x)=x/(1+x^2)$ 在 $x\ge1$ 单调递减趋于零，并且

     $$
     \left|\int_A^B\cos(ux)\,\mathrm{d} x\right|\le\frac2\alpha
     \qquad(u\in[\alpha,\beta]).
     $$

     因此 $\int_0^\infty g(x)\cos(ux)\,\mathrm{d} x$ 在该参数区间一致收敛。有限截断积分可求导，原积分在每个参数点收敛，所以含参积分求导定理给出

     $$
     \phi'(u)=\int_0^\infty\frac{x\cos(ux)}{1+x^2}\,\mathrm{d} x
     \quad(u>0),
     $$

     且导数连续。
     在 $u=0$，$\phi(0)=0$，换元 $t=ux$ 得

     $$
     \frac{\phi(u)}u=\int_0^\infty\frac{\sin t}{u^2+t^2}\,\mathrm{d} t
     \qquad(0<u<1).
     $$

     在 $[0,u]$ 上积分非负；在 $[u,1]$ 上，$\sin t\ge(\sin1)t$ 且 $u^2+t^2\le2t^2$，故

     $$
     \int_u^1\frac{\sin t}{u^2+t^2}\,\mathrm{d} t
     \ge\frac{\sin1}{2}\ln\frac1u.
     $$

     其余尾部满足
     $\left|\int_1^\infty\sin t/(u^2+t^2)\,\mathrm{d} t\right|
     \le\int_1^\infty t^{-2}\,\mathrm{d} t=1$。
     因此 $\phi(u)/u\to+\infty$，零端无有限右导数。连续可微范围恰为 $(0,\infty)$。

6. 设 $\displaystyle f_n(x)=\frac{x}{1+n^3x^3}$，$x\ge0$。

   - (1) 证明：$n\to\infty$ 时，$f_n(x)$ 在 $[0,\infty)$ 上一致收敛于 $0$；

     **【解答】** 有

     $$
     f_n'(x)=\frac{1-2n^3x^3}{(1+n^3x^3)^2}.
     $$

     其符号在 $x_n=2^{-1/3}/n$ 前为正、后为负，故

     $$
     0\le f_n(x)\le f_n(x_n)=\frac{2^{2/3} }{3n}\longrightarrow0.
     $$

     于是 $\sup_{x\ge0}|f_n(x)|\to0$，即一致收敛于零。

   - (2) 证明：$\displaystyle\lim_{n\to\infty}\int_0^{+\infty}f_n(x)\,\mathrm{d} x=0$。

     **【解答】** 令 $t=nx$，则

     $$
     \int_0^\infty f_n(x)\,\mathrm{d} x
     =\frac1{n^2}\int_0^\infty\frac{t}{1+t^3}\,\mathrm{d} t.
     $$

     右端积分有限，因为在 $[0,1]$ 上被积函数不超过 $t$，在 $[1,\infty)$ 上不超过 $t^{-2}$。故其值为某个有限常数 $C$，原积分等于 $C/n^2\to0$。

7. 设 $\alpha$ 是无理数，其小数部分记作 $\{\alpha\}$。

   - (1) 对任意正整数 $k$，定义 $P_k(x):=e^{2\pi ikx}$，证明：

     $$
     \lim_{N\to\infty}\frac1N\sum_{n=1}^NP_k(\{n\alpha\})=0.
     $$

     **【解答】** 记 $q=e^{2\pi i k\alpha}$。因 $\alpha$ 无理且 $k$ 是正整数，$q\ne1$，并且 $|q|=1$。整数部分不影响指数，故

     $$
     P_k(\{n\alpha\})=q^n,\qquad
     \left|\frac1N\sum_{n=1}^N P_k(\{n\alpha\})\right|
     =\left|\frac{q(1-q^N)}{N(1-q)}\right|
     \le\frac2{N|1-q|}\longrightarrow0.
     $$

   - (2) 设 $f\in C[0,1]$，$f(0)=f(1)$。证明：

     $$
     \lim_{N\to\infty}\frac1N\sum_{n=1}^Nf(\{n\alpha\})=\int_0^1f(x)\,\mathrm{d} x.
     $$

     **【解答】** 由 $f(0)=f(1)$，可将 $f$ 连续地作 $1$ 周期延拓。任给 $\varepsilon>0$，由三角多项式一致逼近定理，取

     $$
     T(x)=\sum_{k=-m}^m c_k e^{2\pi i kx},
     \qquad \|f-T\|_{\infty,[0,1]}<\varepsilon/3.
     $$

     (1) 对正频率成立；负频率取共轭也成立。因此对有限项求和，

     $$
     \frac1N\sum_{n=1}^N T(\{n\alpha\})
     \longrightarrow c_0=\int_0^1T(x)\,\mathrm{d} x.
     $$

     取 $N$ 足够大，使上式两端之差小于 $\varepsilon/3$。则

     $$
     \left|\frac1N\sum_{n=1}^Nf(\{n\alpha\})-\int_0^1 f(x)\,\mathrm{d} x\right|
     \le 2\|f-T\|_\infty
     +\left|\frac1N\sum_{n=1}^N T(\{n\alpha\})-\int_0^1T\right|
     <\varepsilon.
     $$

     所求极限得证。
