---
title: "2020 年秋季学期数学分析 A3 期中试卷及参考解答"
---

# 2020 年秋季学期数学分析 A3 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a3/2020-fall-midterm) / [答案](/math/mathematical-analysis-a3/2020-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2020-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（100 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2020-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2020-fall-midterm/2020-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2020-fall-midterm.pdf)

</div>

$\mathbb R$ 为实直线，$\mathbb R^n$ 为 $n$ 维欧氏空间。

1. （18分）判断如下三个级数是否收敛：

   $$
   \sum_{n=0}^{\infty}\frac{(-2)^n+3^n}{4^n},\qquad\sum_{n=1}^{\infty}\frac1{n(n+3)},\qquad\sum_{n=2}^{\infty}\frac1{n\sqrt{\ln n} }.
   $$

   并对其中收敛的级数求和。

   **【解答】** **第一个级数.** 两公比分别为 $-1/2$、$3/4$，绝对值均小于 $1$，因此两几何级数绝对收敛且可相加：

   $$
   \sum_{n=0}^\infty\frac{(-2)^n+3^n}{4^n}
   =\frac1{1+1/2}+\frac1{1-3/4}=\frac{14}{3}.
   $$

   **第二个级数.** 因为 $\frac1{n(n+3)}=\frac13(\frac1n-\frac1{n+3})$，所以

   $$
   S_N=\frac13\left(1+\frac12+\frac13-\frac1{N+1}-\frac1{N+2}-\frac1{N+3}\right)
   \longrightarrow\frac{11}{18}.
   $$

   原级数为正项级数，故亦绝对收敛。

   **第三个级数.** $h(x)=1/(x\sqrt{\ln x})$ 在 $x\ge2$ 连续、为正且单调递减，而

   $$
   \int_2^A h(x)\,\mathrm{d} x=2\sqrt{\ln A}-2\sqrt{\ln2}\longrightarrow+\infty.
   $$

   由积分判别法，原正项级数发散。

2. （8分）设 $\alpha>0$。讨论无穷乘积 $\displaystyle\prod_{n=1}^{\infty}\left(1+\frac1{n^\alpha}\right)$ 的收敛性。

   **【解答】** 因 $\alpha>0$，有 $\ln(1+n^{-\alpha})\sim n^{-\alpha}$，故对数级数与 $p$ 级数 $\sum n^{-\alpha}$ 同敛散。部分乘积为该对数部分和的指数：当 $\alpha>1$ 时趋于有限正数；当 $0<\alpha\le1$ 时趋于 $+\infty$。因此乘积收敛当且仅当 $\alpha>1$。

3. （12分）设 $(a,b)\in\mathbb R^2$，写出满足下面条件的 $(a,b)$ 所构成的集合，并说明理由。

   - (A) 级数 $\displaystyle\sum_{n=1}^{\infty}a^n/n^b$ 绝对收敛。

     **【解答】** $a=0$ 时所有项为零。若 $0<|a|<1$，绝对项的相邻比值为
     $|a|(n/(n+1))^b\to|a|<1$，故对所有实数 $b$ 绝对收敛。
     当 $|a|=1$ 时，绝对级数为 $\sum n^{-b}$，恰在 $b>1$ 时收敛。
     当 $|a|>1$ 时，$n\ln|a|-b\ln n\to+\infty$，通项绝对值不趋于零。
     故所求集合为

     $$
     \{(a,b):|a|<1,\ b\in\mathbb R\}
     \cup\{(a,b):|a|=1,\ b>1\}.
     $$

   - (B) 级数 $\displaystyle\sum_{n=1}^{\infty}a^n/n^b$ 条件收敛。

     **【解答】** $|a|<1$ 时绝对收敛，$|a|>1$ 时发散；$a=1$ 时为正项级数，不可能条件收敛。
     当 $a=-1$ 时，$b>0$ 保证 $n^{-b}$ 单调趋零，Leibniz 判别法给出收敛；$b\le0$ 时通项不趋零。其绝对级数恰在 $b>1$ 收敛。因此条件收敛集合为
     $\{(-1,b):0<b\le1\}$。

4. （18分）写出幂级数 $\displaystyle\sum_{n=1}^{\infty}\frac{x^n}n$ 在 $\mathbb R$ 上的收敛点集 $D$，在每个 $D$ 中的点处判断其绝对收敛性，讨论该级数在 $D$ 上的一致收敛性。均需说明理由。

   **【解答】** **收敛点集.** 系数满足
   $\lim_{n\to\infty}(1/n)^{1/n}=1$，故收敛半径为 $1$。
   $|x|<1$ 时绝对收敛，$|x|>1$ 时通项不趋零。
   $x=1$ 时为发散的调和级数；$x=-1$ 时为收敛的交错调和级数。因此 $D=[-1,1)$。

   **绝对收敛性.** 当 $|x|<1$ 时比较几何级数得绝对收敛；$x=-1$ 时为交错调和级数，仅条件收敛。

   **一致收敛性.** 在 $0<x<1$，令 $x\uparrow1$ 可得

   $$
   \sup_{x\in D}\left|\sum_{n=N+1}^{2N}\frac{x^n}{n}\right|
   \ge\sum_{n=N+1}^{2N}\frac1n\ge\tfrac12 .
   $$

   由一致 Cauchy 准则，级数在 $D$ 上不一致收敛。

5. （10分）设 $f$ 为 $\mathbb R$ 上的实值连续函数，且 $|f(x)|\le1/(1+x^2)$。证明函数

   $$
   g(x):=\sum_{n=-\infty}^{\infty}f(x+n)
   $$

   为 $\mathbb R$ 上周期 $1$ 的连续函数。此处，称级数 $\displaystyle\sum_{n=-\infty}^{\infty}c_n$ 收敛，是指存在实数 $S$，对于任意 $\epsilon>0$，存在正整数 $N$，对于任意 $k,\ell>N$ 成立

   $$
   \left|\sum_{n=-k}^{\ell}c_n-S\right|<\epsilon.
   $$

   **【解答】** 固定 $M>0$。对 $|x|\le M$、$|n|\ge\max(1,2M)$，

   $$
   |x+n|\ge|n|/2,\qquad |f(x+n)|\le4/n^2.
   $$

   正负两侧的控制级数均收敛。因此 $\sum_{n\in\mathbb Z}f(x+n)$ 绝对收敛，并且两端尾部在 $[-M,M]$ 上分别一致趋零。这正保证按题给的独立截断 $k,\ell\to\infty$ 定义一致收敛。有限部分和连续，故 $g$ 在该区间连续；$M$ 任意，所以 $g\in C(\mathbb R)$。
   最后，

   $$
   \sum_{n=-k}^{\ell}f(x+1+n)
   =\sum_{m=-k+1}^{\ell+1}f(x+m).
   $$

   让 $k,\ell$ 独立趋于无穷，两边分别趋于 $g(x+1)$ 和 $g(x)$，故 $g(x+1)=g(x)$。

6. （8分）设 $p\in\mathbb R$，判断级数 $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^n}{n^{p+\frac1n} }$ 的敛散性。若级数收敛，还要判断其绝对收敛性质。

   **【解答】** **敛散性.** 令 $b_n=n^{-p}e^{-(\ln n)/n}$。若 $p=0$，则 $b_n\to1$；若 $p<0$，则 $b_n\to+\infty$，所以均发散。若 $p>0$，$b_n\to0$，且

   $$
   h(x)=(p+1/x)\ln x,\qquad
   h'(x)=\frac{px+1-\ln x}{x^2}>0
   $$

   对充分大的 $x$ 成立。故 $b_n=e^{-h(n)}$ 最终单调递减，Leibniz 判别法给出收敛。收敛当且仅当 $p>0$。

   **绝对收敛性.** 因 $b_n/n^{-p}=e^{-(\ln n)/n}\to1$，绝对级数与 $\sum n^{-p}$ 同敛散。综上：$p>1$ 绝对收敛，$0<p\le1$ 条件收敛，$p\le0$ 发散。

7. （16分）设 $f$ 是 $[0,1]$ 上的有界实值函数并且黎曼可积。

   - (A) 证明 $|f|$ 亦在 $[0,1]$ 上 Riemann 可积。在此引进记号，$\displaystyle[f]=\int_0^1|f(x)|\,\mathrm{d} x$。

     **【解答】** 任意子区间 $J$ 上，由 $||f(x)|-|f(y)||\le|f(x)-f(y)|$ 得
     $\operatorname{osc}_J|f|\le\operatorname{osc}_J f$。故每个分割 $\mathcal D$ 都有

     $$
     U(|f|,\mathcal D)-L(|f|,\mathcal D)
     \le U(f,\mathcal D)-L(f,\mathcal D).
     $$

     由 $f$ 黎曼可积，右边可任意小；$|f|$ 有界，所以 Darboux 判据保证其黎曼可积。

   - (B) 证明：任给 $\epsilon>0$，存在 $[0,1]$ 上的连续函数 $g$，使得 $[f-g]<\epsilon$。

     **【解答】** 取 $M\ge1$ 使 $|f|\le M$。由 Darboux 判据选分割
     $0=x_0<\cdots<x_m=1$，使上下和之差小于 $\varepsilon/2$。在每个开子区间上，令阶梯函数 $s$ 等于该闭子区间内 $f$ 的下确界；分点赋任意有界值，不影响积分。则

     $$
     \int_0^1|f-s|\,\mathrm{d} x\le U(f)-L(f)<\varepsilon/2.
     $$

     在各内分点附近选互不相交的小闭区间，总长度 $L<\varepsilon/(4M)$。在这些区间内，用直线连接 $s$ 的左右常值；其余位置令 $g=s$，端点取相邻常值。所得 $g$ 连续且 $|g|\le M$，因此

     $$
     \int_0^1|s-g|\,\mathrm{d} x\le2ML<\varepsilon/2.
     $$

     由三角不等式，$[f-g]<\varepsilon$。以上绝对值函数的可积性由 7A 保证。

   - (C) 证明：任给 $\epsilon>0$，存在 $[0,1]$ 上的多项式 $P$，使得 $[f-P]<\epsilon$。

     **【解答】** 由 7B 取连续 $g$ 使 $[f-g]<\varepsilon/2$。Weierstrass 逼近定理给出多项式 $P$，满足
     $\|g-P\|_{\infty,[0,1]}<\varepsilon/2$。故

     $$
     [f-P]\le[f-g]+\int_0^1|g-P|\,\mathrm{d} x
     \le[f-g]+\|g-P\|_\infty<\varepsilon.
     $$

   - (D) 证明：存在由 $[0,1]$ 区间上的某些多项式构成的可数集合 $\mathcal P$，对于任意 $[0,1]$ 上实值 Riemann 可积函数 $g$ 和任意 $\epsilon>0$，存在 $Q\in\mathcal P$ 使得 $[g-Q]<\epsilon$。

     **【解答】** 取 $\mathcal P$ 为所有有理系数多项式在 $[0,1]$ 上的限制。每个有限次数的有理系数组成可数集，而次数集合也可数，故 $\mathcal P$ 可数。
     给定黎曼可积的 $g$ 及 $\varepsilon>0$，由 7C 选实多项式
     $P(x)=\sum_{j=0}^d c_jx^j$，使 $[g-P]<\varepsilon/2$。
     取有理数 $q_j$ 满足 $|q_j-c_j|<\varepsilon/[2(d+1)]$。令 $Q(x)=\sum_{j=0}^d q_jx^j$，则

     $$
     \|P-Q\|_{\infty,[0,1]}
     \le\sum_{j=0}^d|c_j-q_j|<\varepsilon/2,
     \qquad [g-Q]<\varepsilon.
     $$

     且 $Q\in\mathcal P$，得证。

   **注意：**可以使用前面的结论证明后面小问的，每问独立评分。

8. （10分）证明：函数项级数 $\displaystyle\sum_{n=1}^{\infty}\frac{\sin nx}{3^n-2^n}$ 在 $\mathbb R$ 上一致收敛于一光滑函数，将后者记作 $S(x)$。判断 $S(x)$ 在原点附近能否展开成它的 Maclaurin 级数并说明理由。

   **【解答】** **光滑性.** 由 $3^n-2^n\ge3^{n-1}$，对每个整数 $k\ge0$，

   $$
   \left|\frac{\mathrm d^k}{\mathrm dx^k}\frac{\sin(nx)}{3^n-2^n}\right|
   \le\frac{3n^k}{3^n}\qquad(x\in\mathbb R).
   $$

   对固定 $k$，右侧数值级数由比值判别法收敛。因此原级数和每阶形式导数级数均在 $\mathbb R$ 上一致收敛。逐次应用逐项求导定理，得到 $S\in C^\infty(\mathbb R)$。

   **原点的展开.** 可以。固定 $0<r<\ln3$，当 $|x|\le r$ 时，把每个 $\sin(nx)$ 展为 Maclaurin 级数，所有展开项的绝对值之和不超过

   $$
   \sum_{n=1}^\infty\frac{e^{nr} }{3^n-2^n}
   \le3\sum_{n=1}^\infty(e^r/3)^n<\infty .
   $$

   因此可按 $x$ 的幂重新求和，得到在 $|x|<\ln3$ 表示 $S(x)$ 的幂级数。由幂级数逐项求导，其系数为 $S^{(j)}(0)/j!$，即该幂级数就是 $S$ 的 Maclaurin 级数。
