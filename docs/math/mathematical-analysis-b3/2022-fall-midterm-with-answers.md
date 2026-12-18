---
title: "2022 年秋季学期数学分析 B3 期中试卷及参考解答"
---

# 2022 年秋季学期数学分析 B3 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2022-fall-midterm) / [答案](/math/mathematical-analysis-b3/2022-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2022-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（99 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2022-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2022-fall-midterm/2022-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2022-fall-midterm.pdf)

</div>

$\mathbb N$ 为正整数集合，$\mathbb Z$ 为整数集合，$\mathbb Q$ 为有理数集合，$\mathbb R$ 为实数集合。

1. （10 分）求极限 $\displaystyle\lim_{x\to0}x^2\sin\frac1{x^2}$ 并用 $\epsilon-\delta$ 语言写出详细过程。

   **【解答】** 极限为 $0$。任给 $\varepsilon>0$，取 $\delta=\sqrt{\varepsilon}>0$。当 $0<|x|<\delta$ 时，

   $$
   \left|x^2\sin\frac1{x^2}-0\right|\le |x|^2<\delta^2=\varepsilon.
   $$

   这正是极限 $\lim_{x\to0}x^2\sin(1/x^2)=0$ 的 $\varepsilon$--$\delta$ 定义。

   原评分：答案对就给 5 分；过程 5 分，按步骤酌情给分。

2. （10 分）直接写出集合 $(0,1)$ 的可数开覆盖，它没有有限子覆盖。

   **【解答】** $(1/3,2/3),(1/4,3/4),(1/5,4/5),\ldots$ 为所求的可数开覆盖。答对就给 10 分，否则零分。

3. （12 分）设 $\varphi:\mathbb N\to\mathbb N$ 为单射。求极限 $\lim\limits_{n\to+\infty}\varphi(n)$ 并说明理由。

   **【解答】** 极限为 $+\infty$。任给实数 $M$，取正整数 $m>M$。因 $\varphi$ 单射，集合

   $$
   F=\{n\in\mathbb N:\varphi(n)\le m\}
   $$

   至多有 $m$ 个元素。令 $N=1+\max(F\cup\{0\})\in\mathbb N$，则 $n\ge N$ 时 $n\notin F$，故 $\varphi(n)>m>M$。因此 $\varphi(n)\to+\infty$。

   原评分：答案对就给 6 分；过程 6 分，按步骤酌情给分。

4. （12 分）设 $f$ 为开区间 $I$ 上的单调增函数并且 $f(I)$ 也是开区间。证明 $f$ 连续。

   **【解答】** （反证法）假设 $x\in I$ 是 $f$ 的不连续点，不妨设 $f$ 单调增。那么必定成立如下关系

   $$
   f(x-0)<f(x+0),\quad f(x)\in[f(x-0),f(x+0)]\quad\text{（6 points）}.
   $$

   又由于 $f$ 单调增，那么

   $$
   f(I)\subset(-\infty,f(x-0)]\cup[f(x+0),+\infty)\cup\{f(x)\}.
   $$

   从而 $f(x)$ 属于开区间 $f(I)$，却找不到 $f(x)$ 的邻域含于 $f(I)$。矛盾！（6 分）

5. （12 分）设 $[a,b]$ 为紧致区间。证明：存在由 $[a,b]$ 上的多项式构成的可数集合 $\mathcal P$，对于任意 $[a,b]$ 上的实值连续函数 $f$，成立

   $$
   \inf\left\{\sup_{x\in[a,b]}|f(x)-Q(x)|:Q\in\mathcal P\right\}=0.
   $$

   **【解答】** 令 $\mathcal P$ 为所有有理系数多项式在 $[a,b]$ 上的限制。每个次数上界 $d$ 对应的集合是可数集 $\mathbb Q^{d+1}$ 的像，故 $\mathcal P$ 为可数个可数集之并，且含全部有理常数，所以可数无限。

   给定 $f\in C[a,b]$ 与 $\varepsilon>0$，由 Weierstrass 定理取 $p(x)=\sum_{j=0}^dc_jx^j$ 使 $\|f-p\|_\infty<\varepsilon/2$；若 $a=b$，直接取常数 $p=f(a)$。令 $M=\max\{1,|a|,|b|\}$，由有理数稠密性取 $q_j\in\mathbb Q$ 使

   $$
   |q_j-c_j|<\frac{\varepsilon}{2(d+1)M^j}.
   $$

   则 $Q=\sum_{j=0}^dq_jx^j\in\mathcal P$，且

   $$
   \|p-Q\|_\infty\le\sum_{j=0}^d|c_j-q_j|M^j<\varepsilon/2.
   $$

   故 $\|f-Q\|_\infty<\varepsilon$。该距离集合的下确界非负且小于任意正数，所以为 $0$。

   原评分：取 $\mathcal P$ 为有理数系数多项式全体，那么它为可数集合（6 分）。利用 Weierstrass 一致逼近定理，证明 $\mathcal P$ 即为所求（6 分）。

6. （18 分）设 $D$ 为 $\mathbb R$ 的不可数子集，设函数列 $\{f_k\}_{k=1}^{\infty}$ 满足：

   - （逐点有界）对任意 $x\in D$，存在实数 $M(x)$ 使得 $\sup_{k\in\mathbb N}|f_k(x)|\le M(x)$；
   - （逐点等度连续）对于任意 $x\in D$ 与任意 $\epsilon>0$，存在与 $x$ 和 $\epsilon$ 都有关系的 $\delta>0$，使得对于所有 $k$ 和 $D$ 中与 $x$ 距离小于 $\delta$ 的 $y$，都有 $|f_k(y)-f_k(x)|<\epsilon$。

   证明如下两个结论：

   - (a) $D$ 有可数稠密子集 $E$；

     **【解答】** 对每个与 $D$ 相交的有理端点开区间 $(p,q)$，任选一点 $e_{p,q}\in D\cap(p,q)$。这些点组成的集合 $E$ 至多可数。任给 $x\in D$ 及 $\varepsilon>0$，可取 $p,q\in\mathbb Q$ 使 $x\in(p,q)\subset(x-\varepsilon,x+\varepsilon)$，故有 $e_{p,q}\in E\cap(x-\varepsilon,x+\varepsilon)$。因此 $E$ 在 $D$ 中稠密。（6 分）

     原提示：(a) 是习题 14.4:5(2)。

   - (b) 存在 $\{f_k\}$ 的子列 $\{f_{n_k}\}$ 在 $D$ 上逐点收敛。

     **【解答】** 由 (a) 取可数稠密集 $E=\{e_1,e_2,\ldots\}\subset D$。逐点有界性保证每个 $\{f_k(e_j)\}$ 有收敛子列。逐次取嵌套子列，再取对角子列 $\{f_{n_k}\}$（$n_k$ 严格增加），使其在每个 $e_j$ 处收敛。

     固定 $x\in D$ 和 $\varepsilon>0$。逐点等度连续性给出 $\delta=\delta(x,\varepsilon/3)>0$，使对一切原列指标 $l$ 及 $y\in D$，$|y-x|<\delta$ 蕴含 $|f_l(y)-f_l(x)|<\varepsilon/3$。由稠密性取 $e_j$ 满足 $|e_j-x|<\delta$。该点上的收敛性给出 $K$，使 $p,q\ge K$ 时 $|f_{n_p}(e_j)-f_{n_q}(e_j)|<\varepsilon/3$。于是

     $$
     \begin{aligned}
     |f_{n_p}(x)-f_{n_q}(x)|
     &\le |f_{n_p}(x)-f_{n_p}(e_j)|
     +|f_{n_p}(e_j)-f_{n_q}(e_j)|\\
     &\quad+|f_{n_q}(e_j)-f_{n_q}(x)|<\varepsilon .
     \end{aligned}
     $$

     实数完备性保证该子列在 $x$ 处收敛。由于 $x$ 任意，所取同一个子列在 $D$ 上逐点收敛。（12 分）

     原提示：(b) 是习题 15.2:31 的改编。

7. （16 分）设 $f$ 是 $\mathbb R$ 上的 $2\pi$ 周期、实值连续函数，它的傅立叶级数为

   $$
   \frac{a_0}2+\sum_{n=1}^{\infty}\bigl(a_n\cos nx+b_n\sin nx\bigr).
   $$

   称实数列 $\{x_n\}$ 速降，是指对于任意 $A>0$，都有

   $$
   \lim_{n\to\infty}n^Ax_n=0.
   $$

   证明：$f$ 在 $\mathbb R$ 上任意次连续可微当且仅当 $\{a_n\}$ 与 $\{b_n\}$ 均为速降数列。

   **【解答】** 原评分要点：当 $f\in C^\infty$，利用分部积分可证 $a_n,b_n$ 具有速降性质（6 分）。具体地，设 $f$ 为 $2\pi$ 周期 $C^\infty$ 函数，其复傅里叶系数为

   $$
   c_n(f)=\frac1{2\pi}\int_{-\pi}^{\pi}f(x)e^{-inx}\,\mathrm dx.
   $$

   各阶导函数均为 $2\pi$ 周期，故分部积分的边界项为零。对任意整数 $m\ge1$ 和 $n\ne0$，

   $$
   c_n(f^{(m)})=(in)^m c_n(f),\qquad
   |c_n(f)|\le \|f^{(m)}\|_\infty |n|^{-m}.
   $$

   实系数满足 $a_n=c_n+c_{-n}$、$b_n=i(c_n-c_{-n})$，故二者绝对值均不超过 $2\|f^{(m)}\|_\infty n^{-m}$。任给 $A>0$，取整数 $m>A$ 即得 $n^Aa_n\to0$、$n^Ab_n\to0$。

   设 $a_n,b_n$ 速降。那么当 $n\to\infty$ 时它们都是 $O(1/n^2)$；由 Weierstrass 判别法 $f$ 的傅立叶级数在 $\mathbb R$ 上一致收敛于 $2\pi$ 周期连续函数 $\tilde f$。（3 分）
   由一致收敛性以及 $a_n,b_n$ 的积分表达，得 $f$ 与 $\tilde f$ 有公共的傅立叶级数，从而它们相等。（3 分）
   再由 $a_n,b_n$ 速降，利用 Weierstrass 判别法以及求导与级数求和的交换性质，我们得到：对于任意 $k\in\mathbb N$，$f^{(k)}(x)$ 是三角级数

   $$
   \sum_{n=1}^{\infty}n^k\bigl(a_n\cos^{(k)}nx+b_n\sin^{(k)}nx\bigr)
   $$

   的一致极限。（4 分）

8. （10 分）设 $1$ 是实直线上函数 $(x)$ 的周期，且 $(x)$ 还满足

   $$
   (x):=\begin{cases}x&\text{if }-1/2<x<1/2;\\0&\text{if }x=1/2.\end{cases}
   $$

   - (a) 对于 $k\in\mathbb N$，求函数 $(kx)$ 的不连续点集合并求它在每个不连续点处的左右极限。

     **【解答】** $(kx)$ 的不连续点集合为 $\left\{\frac p{2k}:p\in\mathcal O\right\}$，并且 $(kx)$ 在每个不连续点处的值为 $0$，左极限为 $1/2$，右极限为 $-1/2$。（2 分）

   - (b) 记 $\mathcal O$ 为所有奇整数的集合。证明黎曼函数

     $$
     R(x)=\sum_{n=1}^{\infty}\frac{(nx)}{n^2}
     $$

     的不连续点集合恰为 $D:=\left\{\dfrac p{2k}:k\in\mathbb N,\ p\in\mathcal O\right\}$，并求它在每个不连续点处的跳跃。

     **提示：**$1+\dfrac19+\dfrac1{25}+\cdots=\dfrac{\pi^2}8$。

     **【解答】** 由 Weierstrass 判别法，得定义黎曼函数 $R(x)$ 的函数项级数在 $\mathbb R$ 上一致收敛。（2 分）
     任取 $x_0\notin D$，由于每个 $(kx)$ 都在 $x_0$ 处连续，所以 $R(x)$ 亦在 $x_0$ 处连续。（2 分）
     任取 $x_0=\frac p{2k}$（$p\in\mathcal O$、$k\in\mathbb N$ 且 $p$ 与 $k$ 互素），那么成立如下两个等式，

     $$
     \begin{aligned}
     R(x_0+0)&=R(x_0)-\frac1{2k^2}\left(1+\frac19+\frac1{25}+\cdots\right)=R(x_0)-\frac{\pi^2}{16k^2},\\
     R(x_0-0)&=R(x_0)+\frac1{2k^2}\left(1+\frac19+\frac1{25}+\cdots\right)=R(x_0)+\frac{\pi^2}{16k^2},
     \end{aligned}
     $$

     从而得到黎曼函数 $R$ 在 $x_0$ 处的跳跃等于 $\frac{\pi^2}{8k^2}$。我们只证明第二个等式。任取正整数 $\ell$，由 (a) 容易观察到：$(\ell x)$ 在 $x_0$ 跳跃当且仅当 $\ell$ 是 $k$ 的奇数倍。设 $\ell=nk$，$n\in\mathbb N$，那么成立

     $$
     (\ell x_0)=0,\qquad\lim_{x\to x_0-0}(\ell x)=\begin{cases}1/2&\text{if }n\in\mathcal O;\\0&\text{otherwise}.\end{cases}
     $$

     因为定义黎曼函数 $R(x)$ 的函数项级数一致收敛，我们有

     $$
     \begin{aligned}
     R(x_0-0)&=\sum_{\substack{\ell\in\mathbb N,\,k\nmid\ell} }\frac{(\ell x_0)}{\ell^2}+\sum_{\substack{\ell\in\mathbb N,\,k\mid\ell} }\frac1{\ell^2}\lim_{x\to x_0-0}(\ell x)\quad\text{(Exercise 15.2:9)}\\
     &=\sum_{\ell\in\mathbb N}\frac{(\ell x_0)}{\ell^2}+\sum_{\substack{\ell\in\mathbb N,\,\ell/k\in\mathcal O} }\frac1{2\ell^2}\\
     &=R(x_0)+\frac1{2k^2}\left(1+\frac19+\frac1{25}+\cdots\right)\\
     &=R(x_0)+\frac{\pi^2}{16k^2}\quad\text{（4 points）}.
     \end{aligned}
     $$
