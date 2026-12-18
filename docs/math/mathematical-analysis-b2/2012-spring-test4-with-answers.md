---
title: "2012 年春季学期数学分析 B2 第四次测试试卷及参考解答"
---

# 2012 年春季学期数学分析 B2 第四次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2012-spring-test4) / [答案](/math/mathematical-analysis-b2/2012-spring-test4-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2012-spring-test4-with-answers.pdf) · [⬇️ 下载 PDF（79 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2012-spring-test4-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2012-spring-test4/2012-spring-test4.tex)

</div>

1. （15分）设函数 $f(x)=\arcsin(\cos x)$，将 $f(x)$ 在 $[-\pi,\pi]$ 上展开成 Fourier 级数，讨论此 Fourier 级数的收敛性，并利用此求级数 $\displaystyle\sum_{n=1}^{\infty}\frac{1}{(2n-1)^2}$ 的和。

   **【解答】** **Fourier 展开。**在 $[-\pi,\pi]$，$\arcsin(\cos x)=\pi/2-|x|$，是偶函数，故 $b_n=0$。又

   $$
   a_0=\frac2\pi\int_0^\pi(\pi/2-x)\,\mathrm{d} x=0,
   \quad
   a_n=-\frac2\pi\int_0^\pi x\cos(nx)\,\mathrm{d} x
   =\frac{2(1-(-1)^n)}{\pi n^2}.
   $$

   因此Fourier级数为

   $$
   \boxed{\frac4\pi\sum_{k=1}^\infty\frac{\cos((2k-1)x)}{(2k-1)^2} }.
   $$

   **收敛性。**函数在 $0$ 两侧及周期接缝均连续，在每段上光滑，因此Dirichlet定理给出处处收敛到原函数。又

   $$
   \left|\frac4\pi\frac{\cos((2k-1)x)}{(2k-1)^2}\right|
   \le\frac4{\pi(2k-1)^2},
   $$

   右端级数收敛，故Fourier级数在 $\mathbb R$ 上绝对且一致收敛。特别在 $\pm\pi$ 收敛到 $-\pi/2$。

   **求和。**在Fourier展开式取 $x=0$：

   $$
   \frac\pi2=\frac4\pi\sum_{k=1}^\infty\frac1{(2k-1)^2}.
   $$

   所以 $\boxed{\sum_{k=1}^\infty(2k-1)^{-2}=\pi^2/8}$。

2. （15分）求函数 $f(x)=e^{-|x|}\sin2x$ 的 Fourier 变换。

   **【解答】** 沿用本卷第7题逆变换的归一化，正变换取 $\widehat f(u)=\int_{\mathbb R} f(x)e^{-iux}\,\mathrm dx$。将积分在零点分开，

   $$
   H(u)=\int_{\mathbb R}e^{-|x|}e^{-iux}\,\mathrm dx=\frac1{1+iu}+\frac1{1-iu}=\frac2{1+u^2}.
   $$

   两个积分绝对收敛。展开正弦，得到

   $$
   \widehat f(u)=\frac{H(u-2)-H(u+2)}{2i}
   =\frac{-8iu}{(1+(u-2)^2)(1+(u+2)^2)} .
   $$

   若把正变换定义为上述积分的 $1/(2\pi)$ 倍，结果也乘 $1/(2\pi)$。

3. （16分）判断下面反常积分的敛散性：

   1. $\displaystyle\int_1^{+\infty}\cos x^2\,\mathrm{d} x$。

      **【解答】** 令 $u=x^2$，则

      $$
      \int_1^\infty\cos(x^2)\,\mathrm{d} x=\frac12\int_1^\infty u^{-1/2}\cos u\,\mathrm{d} u.
      $$

      $u^{-1/2}\downarrow0$，且 $\int_1^A\cos u\,\mathrm{d} u$ 有界，由Dirichlet判别法收敛。对整数 $k\ge1$，

      $$
      \int_{2k\pi}^{2k\pi+\pi/2}\frac{|\cos u|}{\sqrt u}\,\mathrm{d} u
      \ge\frac1{\sqrt{2k\pi+\pi/2} }\int_0^{\pi/2}\cos v\,\mathrm{d} v
      =\frac1{\sqrt{2k\pi+\pi/2} }.
      $$

      各区间互不重叠，右端对 $k$ 求和发散，故原积分不绝对收敛，即为条件收敛。

   2. $\displaystyle\int_0^1\frac{\,\mathrm{d} x}{\sqrt{(1-x^2)(1-x^2/2)} }$。

      **【解答】** 被积函数在 $[0,1)$ 连续，且当 $x\uparrow1$，

      $$
      \frac1{\sqrt{(1-x^2)(1-x^2/2)} }
      =\frac1{\sqrt{1-x} }\frac1{\sqrt{(1+x)(1-x^2/2)} }
      \sim(1-x)^{-1/2}.
      $$

      因 $\int_0^1(1-x)^{-1/2}\,\mathrm{d} x=2$，由极限比较判别法，原积分收敛。

4. （10分）计算积分：$\displaystyle\int_0^{\pi/2}\frac{\arctan(\tan x)}{\tan x}\,\mathrm{d} x$。

   **【解答】** 在 $0<x<\pi/2$ 上 $\arctan(\tan x)=x$；$x\cot x$ 在两端极限分别为 $1,0$，故积分存在。由于 $\ln\sin x=\ln x+O(x^2)$ 于 $0^+$，其积分收敛且 $x\ln\sin x\to0$。分部积分得

   $$
   I=-J,\qquad J=\int_0^{\pi/2}\ln\sin x\,\mathrm{d} x.
   $$

   由 $x\mapsto\pi/2-x$，

   $$
   2J=\int_0^{\pi/2}\ln(\sin x\cos x)\,\mathrm{d} x
   =\frac12\int_0^\pi\ln\sin u\,\mathrm{d} u-\frac\pi2\ln2
   =J-\frac\pi2\ln2.
   $$

   故 $\boxed{I=(\pi/2)\ln2}$。

5. （16分，每小题8分）证明：

   1. 含参变量积分 $\displaystyle\int_0^{+\infty}e^{-bx}\sin x\,\mathrm{d} x$ 在 $0<b<+\infty$ 上收敛，但不一致收敛；

      **【解答】** 固定 $b>0$ 时由 $|e^{-bx}\sin x|\le e^{-bx}$ 绝对收敛。原函数计算给 $\int_T^\infty e^{-bx}\sin x\,\mathrm{d} x=e^{-bT}(b\sin T+\cos T)/(1+b^2)$。取 $T=2n\pi$，令 $b\downarrow0$，余项趋于1，故余项不可能在 $b>0$ 上一致趋零。

   2. 对任意正实数 $\varepsilon>0$，$\displaystyle\int_0^{+\infty}e^{-bx}\sin x\,\mathrm{d} x$ 在 $0<\varepsilon\le b<+\infty$ 上一致收敛。

      **【解答】** 固定 $\varepsilon>0$。对 $b\ge\varepsilon$ 及 $B>A\ge0$，

      $$
      \left|\int_A^Be^{-bx}\sin x\,\mathrm{d} x\right|
      \le\int_A^Be^{-\varepsilon x}\,\mathrm{d} x
      \le\frac{e^{-\varepsilon A} }{\varepsilon}.
      $$

      此界与 $b,B$ 无关并随 $A\to\infty$ 趋零。由一致Cauchy准则，积分在 $b\in[\varepsilon,\infty)$ 上一致收敛。

6. （10分）设 $f(x)$ 是 $\mathbb{R}$ 上的连续周期函数，而其导函数 $f'(x)$ 在 $\mathbb{R}$ 上逐段光滑，证明：函数 $f(x)$ 的 Fourier 系数 $a_n$ 和 $b_n$ 满足：当 $n\to\infty$ 时，有 $n\cdot\max\{a_n,b_n\}\to0$。

   **【解答】** 设周期为 $T>0$，$\omega_n=2\pi n/T$。对一周期逐段分部积分，因 $f$ 连续，内部端点项相消；周期性又消去周期两端项。因此

   $$
   a_n=-\frac{2}{T\omega_n}\int_{-T/2}^{T/2}f'(x)\sin(\omega_nx)\,\mathrm{d} x,\qquad
   b_n=\frac{2}{T\omega_n}\int_{-T/2}^{T/2}f'(x)\cos(\omega_nx)\,\mathrm{d} x.
   $$

   $f'$ 逐段光滑，故在一周期可积。Riemann--Lebesgue引理给出上述两积分趋零，从而 $na_n\to0,nb_n\to0$。最后

   $$
   |n\max\{a_n,b_n\}|
   \le\max\{|na_n|,|nb_n|\}\longrightarrow0.
   $$

7. （18分）利用 $\displaystyle\int_0^{+\infty}e^{-x^2}\,\mathrm{d} x=\frac{\sqrt\pi}{2}$，分别解决下列问题：

   1. 计算 $\displaystyle\int_0^{+\infty}x^2e^{-nx^2}\,\mathrm{d} x$（$n$ 是正整数）；

      **【解答】** 作 $u=\sqrt n\,x$，再分部积分：

      $$
      \begin{aligned}
      \int_0^\infty x^2e^{-nx^2}\,\mathrm{d} x
      &=n^{-3/2}\int_0^\infty u^2e^{-u^2}\,\mathrm{d} u\\
      &=n^{-3/2}\left(
      \left[-\frac u2e^{-u^2}\right]_0^\infty+
      \frac12\int_0^\infty e^{-u^2}\,\mathrm{d} u\right)
      =\boxed{\frac{\sqrt\pi}{4n^{3/2} } }.
      \end{aligned}
      $$

   2. 对固定的参数 $t>0$，求函数 $F(\lambda)=e^{-t\lambda^2}$ 的 Fourier 逆变换。

      **【解答】** 采用逆变换
      $f(x)=(2\pi)^{-1}\int_{\mathbb R}F(\lambda)e^{i\lambda x}\,\mathrm{d}\lambda$。
      固定 $t>0$，由偶性令

      $$
      G(x)=\int_0^\infty e^{-t\lambda^2}\cos(\lambda x)\,\mathrm{d}\lambda,\qquad f(x)=G(x)/\pi.
      $$

      因 $\lambda e^{-t\lambda^2}$ 可积，允许对 $x$ 在积分号下求导。分部积分且边界项为零，得

      $$
      G'(x)=-\int_0^\infty\lambda e^{-t\lambda^2}\sin(\lambda x)\,\mathrm{d}\lambda
      =-\frac{x}{2t}G(x).
      $$

      又由给定积分 $G(0)=\sqrt\pi/(2\sqrt t)$，故

      $$
      G(x)=\frac{\sqrt\pi}{2\sqrt t}e^{-x^2/(4t)},\qquad
      \boxed{f(x)=\frac1{\sqrt{4\pi t} }e^{-x^2/(4t)} }.
      $$
