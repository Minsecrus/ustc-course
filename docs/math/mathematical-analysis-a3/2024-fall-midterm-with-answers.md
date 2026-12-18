---
title: "2024 年秋季学期数学分析 A3 期中试卷及参考解答"
---

# 2024 年秋季学期数学分析 A3 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a3/2024-fall-midterm) / [答案](/math/mathematical-analysis-a3/2024-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2024-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2024-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2024-fall-midterm/2024-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2024-fall-midterm.pdf)

</div>

## 一、（每题 6 分，共计 36 分）讨论级数或无穷乘积的敛散性。

- (1) $\displaystyle\sum_{n=2}^\infty n\sin\frac1{n^2}$；

  **【解答】** 对 $n\ge2$，有 $n\sin(1/n^2)>0$，而

  $$
  \frac{n\sin(1/n^2)}{1/n}=\frac{\sin(1/n^2)}{1/n^2}\longrightarrow1.
  $$

  由正项级数极限比较判别法，该级数和调和级数同为发散。

- (2) $\displaystyle\sum_{n=1}^\infty\frac{2^nn!}{n^n}$；

  **【解答】** 设 $a_n=2^nn!/n^n>0$，则

  $$
  \frac{a_{n+1} }{a_n}=2\left(\frac n{n+1}\right)^n
  =\frac2{(1+1/n)^n}\longrightarrow\frac2e<1.
  $$

  由比值判别法，原正项级数收敛。

- (3) $\displaystyle\sum_{n=1}^\infty\frac{\sin n}{3\sqrt n}$；

  **【解答】** 几何和给出
  $\left|\sum_{n=1}^N\sin n\right|\le2/|1-e^i|$。
  因 $1/(3\sqrt n)$ 单调递减趋零，Dirichlet 判别法给出原级数收敛。
  又 $|\sin n|\ge\sin^2n=(1-\cos2n)/2$，故

  $$
  \sum_{n=1}^N\frac{|\sin n|}{3\sqrt n}
  \ge\frac16\sum_{n=1}^N n^{-1/2}
  -\frac16\sum_{n=1}^N\frac{\cos2n}{\sqrt n}.
  $$

  第一部分趋于无穷，第二部分由同一 Dirichlet 判别法收敛。因此绝对值级数发散，原级数条件收敛。

- (4) $\displaystyle\sum_{n=1}^\infty(-1)^n\frac1{\sqrt[n]n}$；

  **【解答】** $n^{-1/n}=e^{-(\ln n)/n}\to1$，所以通项的绝对值趋于1而非零。故级数发散。

- (5) $\displaystyle\sum_{n=1}^\infty(-1)^{n-1}\frac{(1+n)^n}{n^{n+1} }$；

  **【解答】** 设 $a_n=(n+1)^n/n^{n+1}$。则

  $$
  \frac{a_{n+1} }{a_n}=\left(\frac{n(n+2)}{(n+1)^2}\right)^{n+1}
  =\left(1-\frac1{(n+1)^2}\right)^{n+1}<1,\qquad na_n=(1+1/n)^n\longrightarrow e.
  $$

  于是 $a_n\downarrow0$，交错级数由莱布尼茨判别收敛。因 $a_n\sim e/n$，绝对值级数发散，所以是条件收敛。

- (6) $\displaystyle\prod_{n=2}^\infty\left(1-\frac1{n^2}\right)$。

  **【解答】** 

  $$
  P_N=\prod_{n=2}^N\frac{(n-1)(n+1)}{n^2}
  =\left(\frac1N\right)\left(\frac{N+1}{2}\right)
  \longrightarrow\frac12>0.
  $$

  故无穷乘积收敛，值为 $1/2$。

## 二、（14 分）

讨论级数

$$
\sum_{n=1}^\infty(\sqrt{n+1}-\sqrt n)^\beta\cos n
$$

的条件收敛性和绝对收敛性，其中 $\beta\in\mathbb R$。

**【解答】** 令 $b_n=(\sqrt{n+1}+\sqrt n)^{-\beta}$。当 $\beta>0$ 时 $b_n\downarrow0$，且 $\sum_{n=1}^N\cos n$ 由几何级数公式一致有界，故原级数收敛。若 $\beta\le0$，$b_n\ge1$，且 $\cos n$ 不趋零（否则 $\cos 2n=2\cos^2n-1\to-1$ 与其作为子列矛盾），通项不趋零。对于 $\beta>0$，$b_n\sim 2^{-\beta}n^{-\beta/2}$，故 $\beta>2$ 时绝对收敛。若 $0<\beta\le2$，用 $|\cos n|\ge\cos^2n=(1+\cos(2n))/2$；$\sum b_n=\infty$ 而 $\sum b_n\cos(2n)$ 由 Dirichlet 判别法收敛，故绝对值级数发散。综上，$0<\beta\le2$ 条件收敛，$\beta>2$ 绝对收敛，$\beta\le0$ 发散。

## 三、（12 分）

求幂级数 $\displaystyle\sum_{n=2}^\infty(-1)^n\frac{x^{n+1} }{n^2-1}$ 的收敛区域与和函数。

**【解答】** **收敛区域.**
当 $|x|\le1$ 时各项绝对值不超过 $1/(n^2-1)$，可由与 $1/n^2$ 比较知其可和；当 $|x|>1$ 时通项不趋零。故收敛点集为 $[-1,1]$，两端点也绝对收敛。

**和函数.**
当 $|x|<1$ 时，利用
$\frac1{n^2-1}=\frac12(\frac1{n-1}-\frac1{n+1})$ 及对数幂级数，有

$$
\sum_{n=2}^\infty\frac{(-1)^nx^{n+1} }{n-1}=x^2\ln(1+x),
$$

$$
\sum_{n=2}^\infty\frac{(-1)^nx^{n+1} }{n+1}
=\ln(1+x)-x+\frac{x^2}{2}.
$$

因此

$$
S(x)=\frac{x^2-1}{2}\ln(1+x)+\frac x2-\frac{x^2}{4}.
$$

在 $[-1,1]$ 上，各项绝对值不超过 $1/(n^2-1)$，且
$\sum_{n=2}^\infty1/(n^2-1)=3/4$，所以一致收敛、和函数连续。
于是 $S(1)=1/4$，并由 $(1+x)\ln(1+x)\to0$ 得 $S(-1)=-3/4$。
上式适用于 $-1<x\le1$，在 $x=-1$ 取该连续延拓值。

## 四、（8 分）

求函数 $f(x)=\ln^2(1+x)$ 在 $x=0$ 处的幂级数展开式。

**【解答】** 设 $H_m=\sum_{k=1}^m1/k$。对 $|x|<1$，对两个绝对收敛的对数级数作 Cauchy 乘积，第 $n\ge2$ 项系数为

$$
(-1)^n\sum_{k=1}^{n-1}\frac1{k(n-k)}
=(-1)^n\frac{2H_{n-1} }{n}.
$$

因而

$$
\ln^2(1+x)=\sum_{n=2}^\infty(-1)^n\frac{2H_{n-1} }n x^n \qquad (|x|<1).
$$

令 $a_n=2H_{n-1}/n$，则 $2/n\le a_n\le2(1+\ln n)/n$，两界的 $n$ 次方根均趋于 $1$，故收敛半径为 $1$。在 $x=-1$ 时各项均为 $a_n\ge2/n$，发散。在 $x=1$ 时 $a_n\to0$，且 $a_n-a_{n+1}=2(H_{n-1}-1)/(n(n+1))\ge0$，故条件收敛。对 $0\le x\le1$，$a_n x^n$ 同样关于 $n$ 单调递减，交错余项被 $a_{N+1}$ 一致控制。因此由连续性延拓，端点 $x=1$ 的和为 $\ln^2 2$。实收敛区间为 $(-1,1]$。

## 五、（10 分）

设函数 $f(x)$ 在 $[0,1]$ 上连续，且

$$
\int_0^1x^nf(x)\,\mathrm{d} x=0,\quad n=0,1,2,\cdots,
$$

则 $f(x)=0$。

**【解答】** 由矩条件和线性性，对任意多项式 $P$ 都有 $\int_0^1P(x)f(x)\,\mathrm{d} x=0$。
Weierstrass 定理给出 $P_m\rightrightarrows f$，于是

$$
0\le\int_0^1f(x)^2\,\mathrm{d} x
=\int_0^1(f(x)-P_m(x))f(x)\,\mathrm{d} x
\le\|f-P_m\|_\infty\int_0^1|f(x)|\,\mathrm{d} x\longrightarrow0.
$$

故 $\int_0^1f^2=0$。若某点 $f$ 非零，连续性将在其一个相对邻域给出 $f^2$ 的正下界，使积分为正，矛盾。因此 $f\equiv0$。

## 六、（10 分）

试证：存在 $\xi\in(0,1)$ 使得 $\displaystyle\sum_{n=1}^\infty\frac{\xi^{n-1} }{n+1}=1$。

**【解答】** 令 $H(x)=\sum_{n=1}^\infty x^{n-1}/(n+1)$（$0\le x<1$）。任取 $r<1$，该级数在 $[0,r]$ 上由几何级数控制而一致收敛，故 $H$ 连续。它严格递增，因为各项不减且 $n=2$ 的项严格递增。$H(0)=1/2$。对任意 $M>0$，可选 $N$ 使 $\sum_{n=1}^N1/(n+1)>M$，由有限部分和的连续性，$x<1$ 充分接近 $1$ 时 $H(x)\ge\sum_{n=1}^N x^{n-1}/(n+1)>M$。故 $H(x)\to\infty$（$x\uparrow1$），介值定理及严格单调性给出唯一 $\xi\in(0,1)$ 满足 $H(\xi)=1$。

## 七、（10 分）

设连续函数列 $\{f_n(x)\}$ 在 $[0,1]$ 上一致收敛于 $f(x)$。试证：对于 $\forall\varepsilon>0$，$\exists\delta=\delta(\varepsilon)>0$，使得只要 $|x_1-x_2|<\delta$ 且 $x_1,x_2\in[0,1]$ 时，均有

$$
|f_n(x_1)-f_n(x_2)|<\varepsilon
$$

对所有的 $n=0,1,2,\cdots$ 都成立。

**【解答】** 给定 $\varepsilon>0$。一致极限 $f$ 在紧区间上连续，因此一致连续；取 $\eta>0$，使 $|x-y|<\eta$ 时 $|f(x)-f(y)|<\varepsilon/3$。
由一致收敛，取 $N$ 使 $n>N$ 时 $\|f_n-f\|_\infty<\varepsilon/3$。于是

$$
|f_n(x)-f_n(y)|
\le|f_n(x)-f(x)|+|f(x)-f(y)|+|f(y)-f_n(y)|<\varepsilon
$$

对 $n>N$ 和 $|x-y|<\eta$ 成立。
每个 $f_j$（$0\le j\le N$）也在紧区间上一致连续，分别选 $\eta_j>0$ 使其误差小于 $\varepsilon$。取
$\delta=\min(\eta,\eta_0,\ldots,\eta_N)>0$，即可使所需不等式对所有 $n\ge0$ 同时成立。
