---
title: "2020 年秋季学期数学分析 B3 期中试卷参考解答"
---

# 2020 年秋季学期数学分析 B3 期中试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2020-fall-midterm) / **答案** / [试题+答案](/math/mathematical-analysis-b3/2020-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2020-fall-midterm-answers.pdf) · [⬇️ 下载 PDF（77 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2020-fall-midterm-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2020-fall-midterm/2020-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2020-fall-midterm.pdf)

</div>

1. 令 $L_n=\sum_{j=1}^n\lambda_j\to\infty$。给定 $\varepsilon>0$，取 $N$ 使 $j>N$ 时 $|x_j-a|<\varepsilon$，则

   $$
   |y_n-a|\le\frac{\sum_{j=1}^N\lambda_j|x_j-a|}{L_n}
   +\frac{\sum_{j=N+1}^n\lambda_j\varepsilon}{L_n}
   \le\frac{C_N}{L_n}+\varepsilon.
   $$

   先令 $n\to\infty$，再令 $\varepsilon\downarrow0$，得 $\boxed{y_n\to a}$。

2. **关于 $a_n$。**对 $n\ge1$，取 $a_n=\pi^{-1}\int_{-\pi}^{\pi}f(x)\cos nx\,\mathrm dx$。若 $g$ 为 $2\pi$ 周期的 $C^1$ 函数，则分部积分给出

   $$
   \int_{-\pi}^{\pi}g\cos nx=-\frac1n\int_{-\pi}^{\pi}g'\sin nx,\qquad
   \int_{-\pi}^{\pi}g\sin nx=\frac1n\int_{-\pi}^{\pi}g'\cos nx.
   $$

   边界项因正弦端点为零及 $g(\pi)=g(-\pi)$ 消失。$f^{(j)}$ 对 $0\le j\le k$ 均连续且周期，迭代 $k$ 次可得

   $$
   n^ka_n=\frac{\pm1}{\pi}\int_{-\pi}^{\pi}f^{(k)}(x)\,\theta_k(nx)\,\mathrm dx,
   $$

   其中 $k$ 偶时 $\theta_k=\cos$，奇时 $\theta_k=\sin$。由 Riemann--Lebesgue 引理，右端趋于零，故 $a_n=o(n^{-k})$。

   **关于 $b_n$。**取 $b_n=\pi^{-1}\int_{-\pi}^{\pi}f(x)\sin nx\,\mathrm dx$。同样利用周期性反复分部积分 $k$ 次，得

   $$
   n^kb_n=\frac{\pm1}{\pi}\int_{-\pi}^{\pi}f^{(k)}(x)\,\eta_k(nx)\,\mathrm dx,
   $$

   其中 $k$ 偶时 $\eta_k=\sin$，奇时 $\eta_k=\cos$。例如第一步为 $b_n=(\pi n)^{-1}\int f'\cos nx$。$f^{(k)}$ 连续可积，Riemann--Lebesgue 引理给出右端趋于零，故 $b_n=o(n^{-k})$。

3.

   - (1) $\{1\}$ 为 $\mathbb R$ 中闭集，$f$ 连续，所以 $f^{-1}(\{1\})$ 在 $[a,b]$ 中相对闭；又 $[a,b]$ 在 $\mathbb R$ 中闭，故该原像在 $\mathbb R$ 中也闭。
     具体地，若 $x_j$ 属于该原像且 $x_j\to x\in\mathbb R$，则 $x\in[a,b]$，且 $f(x)=\lim_jf(x_j)=1$，所以 $x$ 仍在原像中。

   - (2) 由 $f(a)=f(b)=1$，有 $D\subset(a,b)$。任取 $x\in D$，令 $\eta=|f(x)-1|>0$。由连续性，存在 $\delta_0>0$，使 $y\in[a,b]$ 且 $|y-x|<\delta_0$ 时 $|f(y)-f(x)|<\eta/2$。取

     $$
     0<\delta\le\min\{\delta_0,(x-a)/2,(b-x)/2\}.
     $$

     则 $|y-x|<\delta$ 时 $y\in[a,b]$ 且 $|f(y)-1|>\eta/2$，故 $(x-\delta,x+\delta)\subset D$。因此 $D$ 在 $\mathbb R$ 中开。

   - (3) 对题设分解中的非空区间，记 $\ell_n=b_n-a_n>0$。因各区间不交且含于 $[a,b]$，任意有限个区间的长度之和至多为 $b-a$。取任一区间的长度 $\ell_*>0$，则长度至少为 $\ell_*$ 的区间数至多为 $(b-a)/\ell_*$。这个非空有限集里最大的长度就是全部长度的最大值。若允许空族，即 $f\equiv1$，则 $E=\varnothing$，没有最大元；以上结论在有区间的题设下成立。

4.

   - (1) 所求极限为 $xf(0)$（$0\le x\le1$）。事实上，固定 $n$ 时 $f(t^n)$ 黎曼可积：在 $[a,1]$（$a>0$）上，从 $[a^n,1]$ 拉回分割，因逆函数 $s^{1/n}$ 在该区间 Lipschitz，所得 Darboux 上下和之差不超过常数倍的原差；$[0,a]$ 可用有界性控制。令 $M=\sup_{[0,1]}|f|$。对任意 $\varepsilon>0$，取 $0<\eta<1$ 使 $0\le u\le\eta$ 时 $|f(u)-f(0)|<\varepsilon$。对所有 $x\in[0,1]$，

     $$
     |f_n(x)-xf(0)|\le\int_0^x|f(t^n)-f(0)|\,\mathrm dt
     \le\varepsilon+2M(1-\eta^{1/n}).
     $$

     令 $n\to\infty$，再令 $\varepsilon\downarrow0$，得到所求极限。

   - (2) $f$ 黎曼可积，故有界，设 $|f|\le M$。每个 $t\mapsto f(t^n)$ 在 $[0,1]$ 上仍黎曼可积：在任意 $[\rho,1]$（$\rho>0$）上，换元 $s=t^n$ 的逆映射导数有界，将 $f$ 的零测不连续点集拉回仍是零测集；在 0 点，由 $f$ 在 0 连续，复合函数也连续。因此积分有定义。
     给定 $\varepsilon>0$，取 $0<\delta<1$ 使 $0\le s<\delta$ 时 $|f(s)-f(0)|<\varepsilon$。令 $c_n=\delta^{1/n}\to1$。对一切 $x\in[0,1]$，

     $$
     |f_n(x)-f(0)x|
     \le\int_0^1|f(t^n)-f(0)|\,\mathrm dt
     \le\varepsilon c_n+2M(1-c_n)
     \le\varepsilon+2M(1-c_n).
     $$

     分割端点的单点值不影响积分。右端与 $x$ 无关，先令 $n\to\infty$ 再令 $\varepsilon\downarrow0$，得到 $f_n\to f(0)x$ 一致。

5. 有界性保证极限点集 $E$ 非空且有界。若 $y_j\in E$ 且 $y_j\to y$，可递归取 $n_j>n_{j-1}$ 使 $|x_{n_j}-y_j|<1/j$，故 $x_{n_j}\to y$，即 $E$ 闭。因此 $E$ 为非空紧集，设 $\alpha=\min E$、$\beta=\max E$。

   任取 $\alpha<c<\beta$。对每个 $\varepsilon>0$，充分大的 $j$ 均有 $|x_{j+1}-x_j|<\varepsilon$。由于 $\alpha,\beta$ 都是子列极限，在任意大的指标后可先取 $x_p<c$，再取 $x_q>c$，其中 $q>p$。令 $m$ 是从 $p$ 之后首次满足 $x_m\ge c$ 的指标，则

   $$
   x_{m-1}<c\le x_m,\qquad 0\le x_m-c<|x_m-x_{m-1}|<\varepsilon.
   $$

   依次取 $\varepsilon=1/k$，并让每次起点晚于上一次所取指标，得到趋于 $c$ 的子列。因此 $(\alpha,\beta)\subset E$，结合端点及最大最小性，$E=[\alpha,\beta]$；$\alpha=\beta$ 时为独点集。

6. 令 $S_N=\sum_{n=1}^N a_n$，$r_N=1-1/N$（$N\ge2$）。收敛半径为 1 保证 $f(r_N)$ 绝对收敛，可写

   $$
   S_N-f(r_N)=\sum_{n=1}^Na_n(1-r_N^n)-\sum_{n>N}a_nr_N^n.
   $$

   利用 $1-r_N^n\le n/N$，第一项绝对值至多
   $\frac1N\sum_{n=1}^N|na_n|\to0$，这是趋零数列的 Cesàro 平均。
   令 $\eta_N=\sup_{n>N}|na_n|\to0$，第二项绝对值至多

   $$
   \eta_N\sum_{n>N}\frac{r_N^n}{n}
   \le\frac{\eta_N}{N+1}\frac{r_N^{N+1} }{1-r_N}
   \le\eta_N\longrightarrow0.
   $$

   因此 $S_N-f(r_N)\to0$，再由 $r_N\to1^-$ 和题设 $f(r_N)\to A$，得 $S_N\to A$，即 $\sum_{n=1}^\infty a_n=A$。
