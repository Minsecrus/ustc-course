---
title: "2008 年秋季学期数学分析 B1 期末试卷（B 卷）及参考解答"
---

# 2008 年秋季学期数学分析 B1 期末试卷（B 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2008-fall-final-b) / [答案](/math/mathematical-analysis-b1/2008-fall-final-b-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2008-fall-final-b-with-answers.pdf) · [⬇️ 下载 PDF（78 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2008-fall-final-b-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2008-fall-final-b/2008-fall-final-b.tex)

</div>

1. **（15分）**概念题。

   - (1) 用 $\varepsilon-N$ 语言描述 $\displaystyle\lim_{x\to+\infty}f(x)=a$。

     **【解答】** 设定义域 $D$ 向上无界。$\lim_{x\to+\infty}f(x)=a$ 是指

     $$
     \forall\varepsilon>0\ \exists N>0\ \forall x\in D:
     \quad x>N\Longrightarrow |f(x)-a|<\varepsilon.
     $$

   - (2) 叙述函数项级数 $\displaystyle\sum_{n=1}^{\infty}a_n(x)$ 在集合 $E$ 上一致收敛于函数 $f(x)$ 的定义。

     **【解答】** 记 $S_n(x)=\sum_{k=1}^na_k(x)$。级数在 $E$ 上一致收敛于 $f$，指

     $$
     \forall\varepsilon>0\ \exists N\in\mathbb N\
     \forall n>N\ \forall x\in E:\quad |S_n(x)-f(x)|<\varepsilon.
     $$

   - (3) 叙述函数 $f(x)$ 在区间 $[a,b]$ 上 Riemann 可积的定义。

     **【解答】** 存在 $I\in\mathbb R$，使对任意 $\varepsilon>0$，可取 $\delta>0$，对于任意分割
     $P:a=x_0<\cdots<x_n=b$，只要 $\max_i(x_i-x_{i-1})<\delta$，任取 $\xi_i\in[x_{i-1},x_i]$ 均有

     $$
     \left|\sum_{i=1}^nf(\xi_i)(x_i-x_{i-1})-I\right|<\varepsilon,
     $$

     则称 $f$ 在 $[a,b]$ 上 Riemann 可积，积分为 $I$。

2. **（15分）**计算下面的积分：

   - (1) $\displaystyle\int x^n\ln x\,\mathrm{d} x$；

     **【解答】** 当 $x>0,n\ne-1$ 时，分部积分得

     $$
     \int x^n\ln x\,\mathrm{d} x
     =\frac{x^{n+1}\ln x}{n+1}-\frac1{n+1}\int x^n\,\mathrm{d} x
     =\boxed{x^{n+1}\left(\frac{\ln x}{n+1}-\frac1{(n+1)^2}\right)+C}.
     $$

     当 $n=-1$ 时，
     $\displaystyle\int\frac{\ln x}{x}\,\mathrm{d} x=\boxed{\frac12\ln^2x+C}$。

   - (2) $\displaystyle\int_0^3\arcsin\sqrt{\frac x{1+x} }\,\mathrm{d} x$；

     **【解答】** 对 $x\ge0$，$\arcsin\sqrt{x/(1+x)}=\arctan\sqrt x$，因为两角都在 $[0,\pi/2)$ 内且正弦相等。令 $t=\sqrt x$，由分部积分，

     $$
     \int_0^3\arctan\sqrt x\,\mathrm dx
     =\int_0^{\sqrt3}2t\arctan t\,\mathrm dt
     =\left[t^2\arctan t-t+\arctan t\right]_0^{\sqrt3}
     =\boxed{\frac{4\pi}{3}-\sqrt3} .
     $$

   - (3) $\displaystyle\int_{-1}^1x^2\sqrt{1-x^2}\,\mathrm{d} x$。

     **【解答】** 被积函数为偶函数，令 $x=\sin\theta$，则

     $$
     \begin{aligned}
     I&=2\int_0^{\pi/2}\sin^2\theta\cos^2\theta\,\mathrm{d}\theta
     =\frac12\int_0^{\pi/2}\sin^2(2\theta)\,\mathrm{d}\theta\\
     &=\frac14\int_0^{\pi/2}(1-\cos4\theta)\,\mathrm{d}\theta
     =\boxed{\frac\pi8}.
     \end{aligned}
     $$

3. **（15分）**讨论函数项级数 $\displaystyle\sum_{n=1}^{\infty}x^2e^{-nx}$ 在区间 $[0,+\infty)$ 上的一致收敛性。

   **【解答】** 令 $u_n(x)=x^2e^{-nx}$，$x\ge0$，则
   $u_n'(x)=xe^{-nx}(2-nx)$。故 $u_n$ 在 $[0,2/n]$ 递增、在 $[2/n,\infty)$ 递减，

   $$
   0\le u_n(x)\le u_n(2/n)=\frac4{e^2n^2}.
   $$

   因 $\sum_{n=1}^\infty4/(e^2n^2)<\infty$，由 Weierstrass 判别法，原级数在 $[0,+\infty)$ 上一致收敛。

4. **（15分）**求幂级数 $\displaystyle\sum_{n=0}^{\infty}\frac1{2n+1}x^{2n+1}$ 的收敛半径 $R$，并求此幂级数在 $(-R,R)$ 中的和。

   **【解答】** **收敛半径.** 对 $x\ne0$，相邻非零项的绝对值之比趋于 $|x|^2$。因此 $|x|<1$ 时绝对收敛，$|x|>1$ 时通项不趋于零；$x=0$ 时各项为零。故 $\boxed{R=1}$。端点 $x=\pm1$ 的级数为
   $\pm\sum_{n=0}^\infty(2n+1)^{-1}$，发散。

   **和函数.** 在 $|x|<1$ 内幂级数可逐项求导：

   $$
   S'(x)=\sum_{n=0}^\infty x^{2n}=\frac1{1-x^2},\qquad S(0)=0.
   $$

   故

   $$
   \boxed{S(x)=\int_0^x\frac{\,\mathrm{d} t}{1-t^2}
   =\frac12\ln\frac{1+x}{1-x} },\qquad -1<x<1.
   $$

5. **（15分）**求解微分方程：$(x+y)\,\mathrm{d} x+x\,\mathrm{d} y=0$。

   **【解答】** 由于左边是全微分 $\,\mathrm{d}\bigl(x^2/2+xy\bigr)$，每条连通的可微积分曲线都有第一积分

   $$
   \frac{x^2}2+xy=C .
   $$

   反之任意沿该等值集的可微曲线都满足原微分形式。作为 $y=y(x)$，在 $x\ne0$ 的区间上解为 $\boxed{y=\dfrac Cx-\dfrac x2}$。若要求在包含 $0$ 的区间内有连续可微解，则该常数在整个区间为 $0$，故 $y=-x/2$，并由连续性得 $y(0)=0$。若把题目解释为平面参数曲线，等值集 $C=0$ 还包括竖直直线 $x=0$。原式在 $(0,0)$ 处两系数同为零。

6. **（15分）**设 $f(x)$ 是定义在 $(-\infty,+\infty)$ 上满足函数方程

   $$
   \int_0^x tf(t)\,\mathrm{d} t=(x-1)\int_0^x f(t)\,\mathrm{d} t
   $$

   的连续函数。求证：$f(x)\equiv0$。

   **【解答】** 令 $F(x)=\int_0^xf(t)\,\mathrm{d} t$。由连续性，$F'=f$。对原等式求导得

   $$
   xf(x)=F(x)+(x-1)f(x),\qquad f(x)=F(x).
   $$

   因此 $F'=F$，即 $(e^{-x}F(x))'=0$。又 $F(0)=0$，所以 $F\equiv0$，进而 $\boxed{f\equiv0}$。

7. **（10分）**设 $f(x)$ 在区间 $[0,1]$ 上非负连续可微，$f(0)=f(1)=0$，且 $|f'(x)|\le1$。求证：

   $$
   \int_0^1f(x)\,\mathrm{d} x\le\frac14,
   $$

   又问上面的不等式是否可能成为等式，为什么？

   **【解答】** **不等式.** 由微积分基本定理，$f(0)=0$ 和 $|f'|\le1$ 给出 $f(x)\le x$，$f(1)=0$ 又给出 $f(x)\le1-x$。故

   $$
   \int_0^1f(x)\,\mathrm dx
   \le\int_0^{1/2}x\,\mathrm dx+\int_{1/2}^1(1-x)\,\mathrm dx=\frac14.
   $$

   **等号不能成立.** 由上面的点态上界，$g(x)=\min\{x,1-x\}-f(x)$ 连续且非负。若积分取等号，则 $\int_0^1g(x)\,\mathrm{d} x=0$。连续非负函数若在某点为正，则在该点邻域上有正积分，故这里必有 $g\equiv0$。
   于是 $f(x)=\min\{x,1-x\}$，但它在 $1/2$ 处左导数为 $1$、右导数为 $-1$，不可微，与题设矛盾。因此等号不能成立，实际有

   $$
   \boxed{\int_0^1f(x)\,\mathrm{d} x<\frac14}.
   $$
