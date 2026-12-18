---
title: "2025 年秋季学期数学分析 B3 期中试卷及参考解答"
---

# 2025 年秋季学期数学分析 B3 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2025-fall-midterm) / [答案](/math/mathematical-analysis-b3/2025-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2025-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（94 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2025-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2025-fall-midterm/2025-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2025-fall-midterm.pdf)

</div>

1. 【30 分】如下三小问每问 10 分。

   - (1) 分别叙述实数列的上极限和实数集的闭包的定义。

     **【解答】** （原参考解答此小问略，以下为补充解答。）

     对实数列 $\{x_n\}$，令 $s_n=\sup_{k\ge n}x_k\in(-\infty,+\infty]$。因 $s_n$ 单调不增，其扩充实数极限存在，定义

     $$
     \limsup_{n\to\infty}x_n=\lim_{n\to\infty}s_n=\inf_{n\ge1}\sup_{k\ge n}x_k\in[-\infty,+\infty].
     $$

     若该值为实数 $L$，等价地：对每个 $\epsilon>0$，最终 $x_n<L+\epsilon$，并且有无穷多个指标满足 $x_n>L-\epsilon$。

     对 $A\subset\mathbb{R}$，闭包定义为包含 $A$ 的所有闭集之交：

     $$
     \overline A=\bigcap\{F\subset\mathbb{R}:F\text{ 闭且 }A\subset F\}.
     $$

     等价地，$x\in\overline A$ 当且仅当对每个 $\epsilon>0$，$(x-\epsilon,x+\epsilon)\cap A\ne\varnothing$。它也是 $A$ 及其全部聚点的并。

   - (2) 设实数列 $\{x_n\}$ 有子列 $\{x_{k_n}\}$ 严格单调收敛于 $a$。证明：$a$ 是集合 $\{x_1,x_2,\cdots\}$ 的聚点。

     **【解答】** （原参考解答此小问略，以下为补充解答。）

     记 $S=\{x_1,x_2,\cdots\}$。若子列严格递增，则每项都小于 $a$：若某项 $x_{k_N}\ge a$，则其后一项 $x_{k_{N+1} }>a$，且之后所有项均不小于该值，与收敛到 $a$ 矛盾。严格递减时同理，每项都大于 $a$。因此总有 $x_{k_n}\ne a$。任给 $\epsilon>0$，子列收敛保证充分大的 $n$ 满足

     $$
     x_{k_n}\in S,\qquad 0<|x_{k_n}-a|<\epsilon.
     $$

     所以 $a$ 是 $S$ 的聚点。

   - (3) 设 $\{x_n\}$ 是有界实数列，记它的极限点集合为 $A$。证明：并集 $A\cup\{x_1,x_2,x_3,\cdots\}$ 是 $\mathbb{R}$ 的闭子集。

     **【解答】** 由于数列 $\{x_n\}$ 有界，那么 $B:=A\cup\{x_1,x_2,\cdots\}$ 是 $\mathbb{R}$ 的有界子集（2 分）。

     任取 $B$ 的聚点 $y$，约化为证明 $y\in A$，i.e. $y$ 是数列 $\{x_n\}$ 的极限点（3 分）。

     事实上，由性质 14.46，存在 $B$ 中一列点 $y_1,y_2,\cdots$ 使得 $y\ne y_n\to y$。下面分两种情况讨论。

     - 若数列 $\{y_n\}$ 包含 $\{x_n\}$ 的无限多项，即包含其一子列，则 $y\in A$（2 分）。
     - 若不然，则存在 $N$，对于任意 $n>N$：$y_n$ 属于 $A\setminus\{x_1,x_2,\ldots\}$。不妨设任意 $y_n$ 都属于 $A\setminus\{x_1,x_2,\ldots\}$。如下通过递推方式构造 $\{x_n\}$ 的收敛于 $y$ 的子列 $\{x_{n_k}\}$（3 分）：

       1. 当 $k=1$ 时，由于 $y_1$ 是 $\{x_n\}$ 的极限点，存在 $x_{n_1}$ 与 $y_1$ 的距离小于 $1$；
       2. 当 $k=2$ 时，由于 $y_2$ 是 $\{x_n\}$ 的极限点，存在 $n_2>n_1$，使得 $x_{n_2}$ 与 $y_2$ 的距离小于 $\frac12$；
       3. 依次类推，对于一般 $k\ge3$，存在 $n_k>n_{k-1}$，使得 $x_{n_k}$ 与 $y_k$ 的距离小于 $\frac1k$。

2. 【24 分】设 $f$ 为 $\mathbb{R}$ 上 $2\pi$ 周期实值连续函数。

   - (1) 【8 分】叙述 $f$ 的傅里叶级数

     $$
     \frac{a_0}{2}+\sum_{n=1}^{\infty}\left(a_n\cos nx+b_n\sin nx\right)
     $$

     的定义。

     **【解答】** （原参考解答此小问略，以下为补充解答。）

     定义

     $$
     a_n=\frac1\pi\int_{-\pi}^{\pi}f(t)\cos nt\,\mathrm{d} t\quad(n=0,1,\ldots),\qquad
     b_n=\frac1\pi\int_{-\pi}^{\pi}f(t)\sin nt\,\mathrm{d} t\quad(n=1,2,\ldots).
     $$

     以这些系数组成的形式三角级数

     $$
     \frac{a_0}{2}+\sum_{n=1}^{\infty}(a_n\cos nx+b_n\sin nx)
     $$

     称为 $f$ 的 Fourier 级数。常数项 $a_0/2$ 是 $f$ 在一个周期上的平均值；定义本身不预设该级数收敛于 $f$。

   - (2) 【8 分】设 $f$ 在 $x=0$ 处存在左、右导数。记

     $$
     S_0f(x)=\frac{a_0}{2},\qquad S_nf(x)=\frac{a_0}{2}+\sum_{k=1}^{n}\left(a_k\cos kx+b_k\sin kx\right),\ n=1,2,\cdots.
     $$

     证明：$\lim_{n\to\infty}S_nf(0)=f(0)$。

     **【解答】** 由定理 15.47，只需证明：当 $0<|t|\ll1$ 时，函数

     $$
     \frac{f(t)+f(-t)-2f(0)}{t}
     $$

     有界（4 分）。事实上，记 $f$ 在 $x=0$ 处的左导数和右导数分别为 $A$ 和 $B$，当 $t>0$ 充分小时，

     $$
     \begin{aligned}
     \left|\frac{f(t)+f(-t)-2f(0)}{t}\right|
     &\le\left|\frac{f(t)-f(0)}{t}\right|+\left|\frac{f(-t)-f(0)}{-t}\right|\\
     &=|A|+|B|+\left|\frac{o(t)}{t}\right|\le|A|+|B|+1;
     \end{aligned}
     $$

     当 $-t>0$ 充分小时也成立相同的估计（4 分）。

   - (3) 【8 分】记 $\sigma_nf=\dfrac{S_0f+S_1f+\cdots+S_nf}{n+1}$，$n=1,2,\cdots$。证明：$\sigma_nf$ 在 $\mathbb{R}$ 上一致收敛于 $f$。

     **【解答】** （原参考解答此小问略，以下为补充解答。）

     令

     $$
     D_k(t)=1+2\sum_{j=1}^{k}\cos jt,\qquad F_n(t)=\frac1{n+1}\sum_{k=0}^{n}D_k(t).
     $$

     由系数定义、三角加法公式和周期性，

     $$
     S_kf(x)=\frac1{2\pi}\int_{-\pi}^{\pi}f(x-t)D_k(t)\,\mathrm{d} t,\qquad
     \sigma_nf(x)=\frac1{2\pi}\int_{-\pi}^{\pi}f(x-t)F_n(t)\,\mathrm{d} t.
     $$

     有限三角和给出

     $$
     F_n(t)=\frac1{n+1}\left(\frac{\sin((n+1)t/2)}{\sin(t/2)}\right)^2\quad(t\notin2\pi\mathbb{Z}),
     $$

     在 $2\pi\mathbb{Z}$ 上连续延拓为 $n+1$。因此 $F_n\ge0$，且由每个 $D_k$ 的积分为 $2\pi$，

     $$
     \frac1{2\pi}\int_{-\pi}^{\pi}F_n(t)\,\mathrm{d} t=1.
     $$

     连续周期函数 $f$ 有界且在 $\mathbb{R}$ 上一致连续。令 $M=\sup_{\mathbb{R} }|f|$。给定 $\epsilon>0$，取 $0<\delta<\pi$ 使 $|t|<\delta$ 时，对所有 $x$ 都有 $|f(x-t)-f(x)|<\epsilon/2$。当 $\delta\le|t|\le\pi$ 时，

     $$
     |\sin(t/2)|\ge\sin(\delta/2),\qquad 0\le F_n(t)\le\frac1{(n+1)\sin^2(\delta/2)}.
     $$

     于是对每个 $x$，

     $$
     |\sigma_nf(x)-f(x)|\le\frac1{2\pi}\int_{-\pi}^{\pi}|f(x-t)-f(x)|F_n(t)\,\mathrm{d} t
     \le\frac{\epsilon}{2}+\frac{2M}{(n+1)\sin^2(\delta/2)}.
     $$

     固定 $\delta$ 后取 $n$ 充分大，右端小于 $\epsilon$，且这个选择与 $x$ 无关。所以 $\sigma_nf$ 在 $\mathbb{R}$ 上一致收敛于 $f$。

3. 【20 分】设 $f:[-1,1]\to\mathbb{R}$ 可微。

   - (1) 设导函数 $f'$ 在 $[-1,1]$ 上连续。证明：$f$ 在 $[-1,1]$ 上一致可微，即任取 $\epsilon>0$，存在 $\delta>0$，对于任意 $x,y\in[-1,1]$，只要 $0<|x-y|<\delta$，就有

     $$
     \left|f'(x)-\frac{f(x)-f(y)}{x-y}\right|<\epsilon.
     $$

     **【解答】** 由于 $f'$ 在 $[-1,1]$ 上连续，从而一致连续，i.e. 对于任意 $\epsilon>0$，存在 $\delta>0$，对于任意 $x,z\in[-1,1]$ 且 $|x-z|<\delta$，成立 $|f'(x)-f'(z)|<\epsilon$（5 分）。对于任意 $x,y\in[-1,1]$ 且 $0<|x-y|<\delta$，由微分中值定理，存在 $x$ 与 $y$ 之间的数 $z$，使得

     $$
     \begin{aligned}
     0<|x-z|&<|x-y|<\delta,\\
     \left|f'(x)-\frac{f(x)-f(y)}{x-y}\right|&=|f'(x)-f'(z)|<\epsilon\quad\text{（5 分）}.
     \end{aligned}
     $$

   - (2) 在 (1) 中去掉“$f'$ 在 $[-1,1]$ 上连续”之条件，请问 $f$ 仍在 $[-1,1]$ 上一致可微吗？若成立，请给证明；若否，请举反例。

     **【解答】** 存在反例如下：设 $f(x)=x^2\sin\frac1x$，$x\in[-1,1]$（5 分）。事实上，$f'(0)=0$，且当 $x\ne0$ 时我们有

     $$
     f'(x)=2x\sin\frac1x-\cos\frac1x\quad\text{（2 分）}.
     $$

     令 $x_n=\frac1{2n\pi}$，$y_n=-\frac1{2n\pi}$，$n=1,2,\cdots$，那么 $|x_n-y_n|\to0$ 但

     $$
     \left|f'(x_n)-\frac{f(x_n)-f(y_n)}{x_n-y_n}\right|=1\quad\text{（3 分）}.
     $$

4. 【26 分】设 $\{f_n\}_{n=1}^{\infty}$ 为定义在 $\mathbb{R}$ 的紧致子集 $D$ 上的连续实值函数列，且在 $D$ 上一致收敛。设 $\sum_{n=1}^{\infty}a_n$ 为绝对收敛实级数。

   - (1) 【4 分】设实数列 $\{b_n\}$ 满足对于任意 $n$ 都有 $|b_n|\le|a_n|$。证明：函数项级数 $\sum_{n=1}^{\infty}b_nf_n$ 在 $D$ 上一致收敛。

     **【解答】** 先证明“$\{f_n\}$ 一致有界”。事实上，由一致收敛的 Cauchy 准则，存在 $N$，对于任意 $k>N$，对于任意 $x\in D$，都有

     $$
     |f_k(x)-f_N(x)|<1\quad\text{（1 分）}.
     $$

     由于 $|f_1|,\cdots,|f_N|$ 为紧致集合 $D$ 上的连续函数，它们都有界，记它们公共的界为 $M'$（2 分）。那么函数列 $\{f_n\}$ 的界为 $1+M'$（1 分）。由于 $\sum_{n=1}^{\infty}|a_n|<\infty$ 与 Weierstrass 判别法，函数项级数 $\sum_{n=1}^{\infty}b_nf_n$ 在 $D$ 上一致收敛（2 分）。

   - (2) 【4 分】证明：函数族 $\displaystyle\mathcal F:=\left\{\sum_{n=1}^{\infty}b_nf_n:|b_n|\le|a_n|\right\}$ 一致有界，即存在正数 $M$，对于任意 $f\in\mathcal F$ 和任意 $x\in D$，都有 $|f(x)|\le M$。

     **【解答】** $\mathcal F$ 的任意函数都有公共界

     $$
     M:=1+(1+M')\sum_{n=1}^{\infty}|a_n|\quad\text{（4 分）}.
     $$

   - (3) 【8 分】证明：函数族 $\mathcal F$ 一致等度连续，即任取 $\epsilon>0$，存在 $\delta>0$，对于任意 $x,y\in D$ 且 $|x-y|<\delta$，对于任意 $f\in\mathcal F$，都有 $|f(x)-f(y)|<\epsilon$。

     **【解答】** 任取 $\epsilon>0$，存在 $N$，使得 $\sum_{n=N+1}^{\infty}|a_n|<\frac{\epsilon}{4(1+M')}$。那么任取 $f=\sum_{n=1}^{\infty}b_nf_n$，对于任意 $x,y\in D$，都有

     $$
     \left|\sum_{n=N+1}^{\infty}b_nf_n(x)-\sum_{n=N+1}^{\infty}b_nf_n(y)\right|\le2(1+M')\cdot\sum_{n=N+1}^{\infty}|a_n|<\frac\epsilon2\quad\text{（2 分）}.
     $$

     由于紧致集合 $D$ 上连续函数族 $\{f_1,\cdots,f_N\}$ 一致等度连续，i.e. 存在 $\delta>0$，对于任意 $x,y\in D$ 且 $|x-y|<\delta$，都有对于任意 $g\in\{f_1,\cdots,f_N\}$ 都有，

     $$
     |g(x)-g(y)|\le\frac{\epsilon}{2\left(1+\sum_{n=1}^{\infty}|a_n|\right)}\quad\text{（3 分）}.
     $$

     于是我们有

     $$
     \begin{aligned}
     |f(x)-f(y)|&\le\left|\sum_{n=1}^{N}b_n\bigl(f_n(x)-f_n(y)\bigr)\right|+\left|\sum_{n=N+1}^{\infty}b_n\bigl(f_n(x)-f_n(y)\bigr)\right|\\
     &\le\sum_{n=1}^{N}|a_n|\,|f_n(x)-f_n(y)|+\frac\epsilon2\\
     &\le\frac{\epsilon\cdot\sum_{n=1}^{N}|a_n|}{2\left(1+\sum_{n=1}^{\infty}|a_n|\right)}+\frac\epsilon2<\epsilon\quad\text{（3 分）}.
     \end{aligned}
     $$

   - (4) 【10 分】证明：任意 $\mathcal F$ 中的函数列 $\{g_m:D\to\mathbb{R}\}$ 都有一致收敛子列，且极限函数属于 $\mathcal F$。

     **【解答】** 任取 $\mathcal F$ 中的函数列 $\{g_m=\sum_{n=1}^{\infty}b_n^{(m)}f_n\}$，由于对于任意 $n$，诸数列 $\{b_n^{(m)}\}_{m=1}^{\infty}$ 一致有界，利用 Bolzano--Weierstrass 定理与对角线论证法，存在 $\{g_m\}$ 的子列，不妨设即为 $\{g_m\}$ 自身，使得对于任意 $n$，数列 $\{b_n^{(m)}\}_{m=1}^{\infty}$ 收敛于 $b_n$，且 $|b_n|\le|a_n|$（4 分）。令 $g=\sum_{n=1}^{\infty}b_nf_n$，那么 $g\in\mathcal F$（2 分）。任取 $\epsilon>0$，存在 $N$，使得

     $$
     \sum_{n=N+1}^{\infty}|b_n^{(m)}-b_n|\cdot|f_n|\le2(1+M')\sum_{n=N+1}^{\infty}|a_n|<\frac\epsilon2\quad\text{（2 分）}.
     $$

     对于 $n=1,2,\cdots,N$，有 $\lim_{m\to\infty}b_n^{(m)}=b_n$，那么当 $m$ 充分大时，成立

     $$
     |b_n^{(m)}-b_n|<\frac{\epsilon}{2N(1+M')},
     $$

     从而有

     $$
     \sum_{n=1}^{N}|b_n^{(m)}-b_n|\cdot|f_n|\le(1+M')\sum_{n=1}^{N}|b_n^{(m)}-b_n|<\frac\epsilon2.
     $$

     综上，我们得到

     $$
     |g_m-g|\le\sum_{n=1}^{\infty}|b_n^{(m)}-b_n|\cdot|f_n|<\epsilon\quad\text{（2 分）}.
     $$
