---
title: "2020 年秋季学期数学分析 A3 期中试卷"
---

# 2020 年秋季学期数学分析 A3 期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a3/2020-fall-midterm-answers) / [试题+答案](/math/mathematical-analysis-a3/2020-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2020-fall-midterm.pdf) · [⬇️ 下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2020-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2020-fall-midterm/2020-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2020-fall-midterm.pdf)

</div>

$\mathbb R$ 为实直线，$\mathbb R^n$ 为 $n$ 维欧氏空间。

1. （18分）判断如下三个级数是否收敛：

   $$
   \sum_{n=0}^{\infty}\frac{(-2)^n+3^n}{4^n},\qquad\sum_{n=1}^{\infty}\frac1{n(n+3)},\qquad\sum_{n=2}^{\infty}\frac1{n\sqrt{\ln n} }.
   $$

   并对其中收敛的级数求和。

2. （8分）设 $\alpha>0$。讨论无穷乘积 $\displaystyle\prod_{n=1}^{\infty}\left(1+\frac1{n^\alpha}\right)$ 的收敛性。

3. （12分）设 $(a,b)\in\mathbb R^2$，写出满足下面条件的 $(a,b)$ 所构成的集合，并说明理由。

   - (A) 级数 $\displaystyle\sum_{n=1}^{\infty}a^n/n^b$ 绝对收敛。

   - (B) 级数 $\displaystyle\sum_{n=1}^{\infty}a^n/n^b$ 条件收敛。

4. （18分）写出幂级数 $\displaystyle\sum_{n=1}^{\infty}\frac{x^n}n$ 在 $\mathbb R$ 上的收敛点集 $D$，在每个 $D$ 中的点处判断其绝对收敛性，讨论该级数在 $D$ 上的一致收敛性。均需说明理由。

5. （10分）设 $f$ 为 $\mathbb R$ 上的实值连续函数，且 $|f(x)|\le1/(1+x^2)$。证明函数

   $$
   g(x):=\sum_{n=-\infty}^{\infty}f(x+n)
   $$

   为 $\mathbb R$ 上周期 $1$ 的连续函数。此处，称级数 $\displaystyle\sum_{n=-\infty}^{\infty}c_n$ 收敛，是指存在实数 $S$，对于任意 $\epsilon>0$，存在正整数 $N$，对于任意 $k,\ell>N$ 成立

   $$
   \left|\sum_{n=-k}^{\ell}c_n-S\right|<\epsilon.
   $$

6. （8分）设 $p\in\mathbb R$，判断级数 $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^n}{n^{p+\frac1n} }$ 的敛散性。若级数收敛，还要判断其绝对收敛性质。

7. （16分）设 $f$ 是 $[0,1]$ 上的有界实值函数并且黎曼可积。

   - (A) 证明 $|f|$ 亦在 $[0,1]$ 上 Riemann 可积。在此引进记号，$\displaystyle[f]=\int_0^1|f(x)|\,\mathrm{d} x$。

   - (B) 证明：任给 $\epsilon>0$，存在 $[0,1]$ 上的连续函数 $g$，使得 $[f-g]<\epsilon$。

   - (C) 证明：任给 $\epsilon>0$，存在 $[0,1]$ 上的多项式 $P$，使得 $[f-P]<\epsilon$。

   - (D) 证明：存在由 $[0,1]$ 区间上的某些多项式构成的可数集合 $\mathcal P$，对于任意 $[0,1]$ 上实值 Riemann 可积函数 $g$ 和任意 $\epsilon>0$，存在 $Q\in\mathcal P$ 使得 $[g-Q]<\epsilon$。

   **注意：**可以使用前面的结论证明后面小问的，每问独立评分。

8. （10分）证明：函数项级数 $\displaystyle\sum_{n=1}^{\infty}\frac{\sin nx}{3^n-2^n}$ 在 $\mathbb R$ 上一致收敛于一光滑函数，将后者记作 $S(x)$。判断 $S(x)$ 在原点附近能否展开成它的 Maclaurin 级数并说明理由。
