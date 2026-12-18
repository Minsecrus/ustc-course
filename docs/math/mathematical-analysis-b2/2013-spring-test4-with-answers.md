---
title: "2013 年春季学期数学分析 B2 第四次测试试卷及参考解答"
---

# 2013 年春季学期数学分析 B2 第四次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2013-spring-test4) / [答案](/math/mathematical-analysis-b2/2013-spring-test4-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2013-spring-test4-with-answers.pdf) · [⬇️ 下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2013-spring-test4-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2013-spring-test4/2013-spring-test4.tex)

</div>

1. （20分）将函数 $\displaystyle f(x)=\begin{cases}1,&|x|<1,\\0,&1\le|x|<\pi\end{cases}$ 展开成 Fourier 级数，并求 $\displaystyle\sum_{n=1}^{\infty}\frac{\sin^2n}{n^2}$。

   **【解答】** **Fourier 级数.**
   取 $2\pi$ 周期延拓（$\pm\pi$ 处补值 $0$）。由偶性 $b_n=0$，

   $$
   a_0=\frac2\pi,\qquad a_n=\frac1\pi\int_{-1}^1\cos(nx)\,\mathrm{d} x
   =\frac{2\sin n}{\pi n}.
   $$

   所以Fourier级数为

   $$
   \boxed{\frac1\pi+\frac2\pi\sum_{n=1}^\infty\frac{\sin n}{n}\cos(nx)}.
   $$

   由分段光滑性，连续点处级数和为函数值，在跳点 $\pm1$ 及其周期平移处为 $1/2$。

   **求和.**
   偶函数的系数为 $a_0=2/\pi$，$a_n=2\sin n/(\pi n)$，$b_n=0$。Parseval 等式给

   $$
   \frac2\pi=\frac{a_0^2}2+\sum_{n=1}^\infty a_n^2
   =\frac2{\pi^2}+\frac4{\pi^2}\sum_{n=1}^\infty\frac{\sin^2n}{n^2}.
   $$

   所以所求为 $(\pi-1)/2$。

2. （20分）求函数 $\displaystyle f(x)=\begin{cases}0,&|x|>1,\\1,&|x|<1\end{cases}$ 的 Fourier 变换，并计算 $\displaystyle\int_0^{+\infty}\frac{\sin x\cos(x/2)}{x}\,\mathrm{d} x$。

   **【解答】** **Fourier 变换.**
   采用 $\widehat f(\omega)=\int_{\mathbb R}f(x)e^{-i\omega x}\,\mathrm{d} x$。端点 $x=\pm1$ 的取值不影响积分，故

   $$
   \widehat f(\omega)=\int_{-1}^1e^{-i\omega x}\,\mathrm{d} x
   =\boxed{
   \begin{cases}
   2\sin\omega/\omega,&\omega\ne0,\\
   2,&\omega=0.
   \end{cases} }
   $$

   **积分.**
   因

   $$
   \sin x\cos(x/2)=\tfrac12\{\sin(3x/2)+\sin(x/2)\},
   $$

   在无穷端用Dirichlet判别法、在零点用连续延拓，可知所求普通反常积分收敛。
   矩形窗函数在 $1/2$ 连续，Fourier反演给出

   $$
   1=f(1/2)=\frac1{2\pi}\lim_{R\to\infty}
   \int_{-R}^R\frac{2\sin\omega}{\omega}e^{i\omega/2}\,\mathrm{d}\omega
   =\frac2\pi\int_0^\infty\frac{\sin x\cos(x/2)}x\,\mathrm{d} x.
   $$

   故 $\boxed{I=\pi/2}$。亦可由上述积化和差和
   $\int_0^\infty\sin(ax)/x\,\mathrm{d} x=\pi/2$（$a>0$）直接验证。

3. （15分）研究 $p$ 的取值范围使得广义积分 $\displaystyle\int_0^{+\infty}\frac{\sin x}{x^p}\,\mathrm{d} x$：（1）绝对收敛，（2）条件收敛，并说明原因。

   **【解答】** （1）零端有 $|\sin x|/x^p\sim x^{1-p}$，故可积当且仅当 $p<2$。
   无穷端若 $p>1$，用 $|\sin x|/x^p\le x^{-p}$ 得绝对收敛。
   若 $0<p\le1$，

   $$
   \int_{k\pi}^{(k+1)\pi}\frac{|\sin x|}{x^p}\,\mathrm{d} x
   \ge\frac2{((k+1)\pi)^p},
   $$

   求和发散。若 $p\le0$，在 $x\ge1$ 有 $x^{-p}\ge1$，每个完整半周期绝对积分至少为 $2$，仍发散。
   综合两端，绝对收敛恰为 $\boxed{1<p<2}$。

   （2）在零端 $\sin x\sim x$ 且为正，故收敛当且仅当 $p<2$，并且此时零端绝对收敛。在无穷端，$p>0$ 时 $x^{-p}$ 单调趋零，$\sin x$ 的原函数有界，故 Dirichlet 判别给出收敛。若 $p\le0$，在每个 $[2k\pi+\pi/6,2k\pi+5\pi/6]$ 上 $\sin x\ge1/2$，且对大 $k$ 有 $x^{-p}\ge1$，这些区间的积分不趋零，违反 Cauchy 判据。无穷端绝对收敛当 $p>1$，由与 $x^{-p}$ 比较可知；当 $0<p\le1$，对上述区间求和，下界是一个常数乘 $\sum k^{-p}$，故不绝对收敛。综上条件收敛恰为 $0<p\le1$。

4. （15分）设 $f(x)$ 在 $[0,1]$ 连续且 $f(x)>0$，研究函数 $\displaystyle g(y)=\int_0^1\frac{yf(x)}{x^2+y^2}\,\mathrm{d} x$ 的连续性。

   **【解答】** 当 $y_0\ne0$ 时，在其充分小闭邻域内核对 $(x,y)$ 联合连续，分母有正下界，故 $g$ 在 $y_0$ 连续。
   在 $y=0$ 时，核对 $x>0$ 恒为零；按忽略单点或补定义的积分意义，$g(0)=0$。对 $y>0$，令 $x=yt$，得

   $$
   g(y)=\int_0^{1/y}\frac{f(yt)}{1+t^2}\,\mathrm{d} t.
   $$

   将核在 $t>1/y$ 补零，便由 $M/(1+t^2)$ 控制，其中 $M=\max_{[0,1]}f$。控制收敛给出
   $g(0^+)=f(0)\int_0^\infty(1+t^2)^{-1}\,\mathrm{d} t=\pi f(0)/2$。
   又 $g(-y)=-g(y)$，所以 $g(0^-)=-\pi f(0)/2$。
   因 $f(0)>0$，两侧极限不同。故 $g$ 在非零处连续，在零点为跳跃间断；无论怎样给零点赋值都不能使之连续。

5. （10分）计算（过程中要说明原因）：$\displaystyle\int_0^{+\infty}\frac{e^{-x}-e^{-2x} }{x}\cos x\,\mathrm{d} x$。

   **【解答】** 对 $x>0$，
   $\displaystyle (e^{-x}-e^{-2x})/x=\int_1^2e^{-tx}\,\mathrm{d} t$。并且

   $$
   \int_0^\infty\int_1^2|e^{-tx}\cos x|\,\mathrm{d} t\,\mathrm{d} x
   \le\int_0^\infty e^{-x}\,\mathrm{d} x=1,
   $$

   故可用Fubini换序。对 $t\in[1,2]$，

   $$
   \int_0^\infty e^{-tx}\cos x\,\mathrm{d} x
   =\left[\frac{e^{-tx}(-t\cos x+\sin x)}{t^2+1}\right]_0^\infty
   =\frac{t}{t^2+1}.
   $$

   因此

   $$
   I=\int_1^2\frac{t}{1+t^2}\,\mathrm{d} t
   =\boxed{\frac12\ln\frac52}.
   $$

6. （10分）试利用 Euler 积分计算：$\displaystyle\int_0^{+\infty}\frac{x^{1/4} }{(1+x)^2}\,\mathrm{d} x$。

   **【解答】** 零端被积函数为 $O(x^{1/4})$，无穷端为 $O(x^{-7/4})$，积分收敛。令 $x=t/(1-t)$，

   $$
   I=\int_0^1t^{1/4}(1-t)^{-1/4}\,\mathrm{d} t
   =B(5/4,3/4)
   =\frac{\Gamma(5/4)\Gamma(3/4)}{\Gamma(2)}.
   $$

   由递推及反射公式，

   $$
   I=\frac14\Gamma(1/4)\Gamma(3/4)
   =\frac14\frac{\pi}{\sin(\pi/4)}
   =\boxed{\frac{\pi\sqrt2}{4} }.
   $$

7. （10分）设

   - (a) $f(x)$ 在 $[a,+\infty)$ 上可微且单调递减趋于0；
   - (b) $\displaystyle\int_a^{+\infty}f(x)\,\mathrm{d} x<+\infty$；
   - (c) $f'(x)$ 在 $[a,+\infty)$ 上可积。

   求证：$\displaystyle\int_a^{+\infty}xf'(x)\,\mathrm{d} x$ 收敛。

   **【解答】** 由递减趋零得 $f\ge0,f'\le0$。当 $R$ 足够大，使 $R>0,R/2\ge a$，

   $$
   0\le Rf(R)\le2\int_{R/2}^Rf(x)\,\mathrm{d} x
   \le2\int_{R/2}^\infty f(x)\,\mathrm{d} x\longrightarrow0.
   $$

   在有限区间上条件(c)允许分部积分：

   $$
   \int_a^Rxf'(x)\,\mathrm{d} x=Rf(R)-af(a)-\int_a^Rf(x)\,\mathrm{d} x.
   $$

   右端有有限极限，故积分收敛，且

   $$
   \boxed{\int_a^\infty xf'(x)\,\mathrm{d} x=-af(a)-\int_a^\infty f(x)\,\mathrm{d} x}.
   $$
