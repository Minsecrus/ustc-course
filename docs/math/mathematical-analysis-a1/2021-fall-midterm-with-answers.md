---
title: "2021 年秋季学期数学分析 A1 期中试卷及参考解答"
---

# 2021 年秋季学期数学分析 A1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2021-fall-midterm) / [答案](/math/mathematical-analysis-a1/2021-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2021-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（64 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2021-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2021-fall-midterm/2021-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2021-fall-midterm.pdf)

</div>

1. 计算

   $$
   \lim_{x\to0}\left((1+x^2)\sin\frac1x\right).
   $$

   **【解答】** 取 $x_n=(2n\pi+\pi/2)^{-1}$，$y_n=(2n\pi+3\pi/2)^{-1}$。两列均趋于零，但

   $$
   (1+x_n^2)\sin(1/x_n)\to1,\qquad (1+y_n^2)\sin(1/y_n)\to-1.
   $$

   由极限的点列判据，所求极限不存在。

2. 假设

   $$
   f(x)=\begin{cases}x^2,&\mathbb R\setminus\mathbb Q;\\0,&\mathbb Q.\end{cases}
   $$

   问 $f$ 在哪些点可导？（说明理由）

   **【解答】** 在任一 $x_0\ne0$ 处，趋于 $x_0$ 的有理和无理序列分别给出函数值极限 $0$ 和 $x_0^2$，故函数不连续，因而不可导。在 $0$ 处，

   $$
   \left|\frac{f(h)-f(0)}h\right|\le |h|\qquad(h\ne0).
   $$

   故仅在 $0$ 处可导，且 $f'(0)=0$。

3. 假设

   $$
   a_n=|b_1-b_2|+|b_2-b_3|+\cdots+|b_{n-1}-b_n|,\quad\forall n\in\mathbb N.
   $$

   如果数列 $\{a_n\}_{n=1}^{\infty}$ 有界，证明：数列 $\{b_n\}_{n=1}^{\infty}$ 收敛。

   **【解答】** $a_n=\sum_{k=1}^{n-1}|b_k-b_{k+1}|$ 单调不减且有界，故收敛，是 Cauchy 列。任给 $\varepsilon>0$，存在 $N$，使 $m>n\ge N$ 时

   $$
   |b_m-b_n|\le\sum_{k=n}^{m-1}|b_{k+1}-b_k|=a_m-a_n<\varepsilon.
   $$

   于是 $(b_n)$ 是实 Cauchy 列，必收敛。

4. 设函数 $f$ 在 $[a,b]$ 上单调递增，而且

   $$
   a<f(a)<f(b)<b.
   $$

   证明：存在 $\xi\in(a,b)$，使得 $f(\xi)=\xi$。

   **【解答】** 置 $E=\{x\in[a,b]:f(x)\ge x\}$。因 $a\in E$，且对 $a<x<f(a)$ 有 $f(x)\ge f(a)>x$，故 $\xi=\sup E\ge f(a)>a$。又对 $x\in E$，有 $x\le f(x)\le f(b)$，所以 $\xi\le f(b)<b$。任取 $x\in E$，单调性给出 $f(\xi)\ge f(x)\ge x$，取上确界得 $f(\xi)\ge\xi$。对每个 $y\in(\xi,b]$，有 $y\notin E$，故 $f(\xi)\le f(y)<y$；令 $y\downarrow\xi$ 得 $f(\xi)\le\xi$。因此 $f(\xi)=\xi$，且 $\xi\in(a,b)$。

5. 证明函数 $\cos\sqrt x$ 在 $[0,+\infty)$ 一致连续。

   **【解答】** 由中值定理，$|\cos u-\cos v|\le|u-v|$；又对 $x,y\ge0$ 有 $(\sqrt x-\sqrt y)^2\le|x-y|$。因此

   $$
   |\cos\sqrt x-\cos\sqrt y|\le\sqrt{|x-y|}.
   $$

   任给 $\varepsilon>0$，取 $\delta=\varepsilon^2$ 即满足一致连续定义。

6. 假设

   $$
   f(x)=\lim_{n\to+\infty}\frac{x^2e^{n(x-1)}+ax+b}{e^{n(x-1)}+1}.
   $$

   如果 $f(x)$ 在 $x=1$ 可导，求 $a,b$ 的值。

   **【解答】** 按 $x$ 与 $1$ 的大小，

   $$
   f(x)=\begin{cases}ax+b,&x<1,\\(1+a+b)/2,&x=1,\\x^2,&x>1.\end{cases}
   $$

   可导必连续，所以 $a+b=1$，此时 $f(1)=1$。左右导数分别为 $a$ 和 $2$，故 $a=2,\ b=-1$。反之代入这两个值，函数在 $1$ 连续且左右导数同为 $2$，确实可导。因此 $\boxed{a=2,\ b=-1}$。

7. 假设函数 $f:\mathbb R\to(0,+\infty)$ 满足

   $$
   \lim_{x\to0}\left(f(x)+\frac1{f(x)}\right)=2.
   $$

   证明：$\lim_{x\to0}f(x)$ 存在。

   **【解答】** 由 $f(x)>0$ 且 $f(x)+1/f(x)\to2$，有 $0<f(x)\le3$ 对充分接近 $0$ 的 $x\ne0$ 成立。因此

   $$
   0\le(f(x)-1)^2=f(x)\bigl(f(x)+1/f(x)-2\bigr)\le3\bigl(f(x)+1/f(x)-2\bigr)\to0.
   $$

   故 $\lim_{x\to0}f(x)=1$，特别地极限存在。

8. 假设函数 $f$ 在 $[a,b]$ 上连续，在 $(a,b)$ 二阶可导，且 $f(a)=f(b)=0$，$f\left(\frac{a+b}2\right)>0$，证明：存在 $\xi\in(a,b)$ 使得 $f''(\xi)<0$。

   **【解答】** 设 $m=(a+b)/2$。在 $[a,m]$ 和 $[m,b]$ 分别应用中值定理，得 $u\in(a,m)$、$v\in(m,b)$，满足

   $$
   f'(u)=\frac{f(m)}{m-a}>0,\qquad f'(v)=-\frac{f(m)}{b-m}<0.
   $$

   $f'$ 在 $[u,v]$ 连续并在其内部可导。再对 $f'$ 应用中值定理，得 $\xi\in(u,v)$ 满足 $f''(\xi)=(f'(v)-f'(u))/(v-u)<0$。

9. 设 $f(x)$ 在 $[0,+\infty)$ 上二阶可导，$f(0)=1$，$f'(0)\le1$，$f''(x)<f(x)$。证明：当 $x>0$ 时，$f(x)<e^x$。

   **【解答】** 令 $v(x)=e^x(f'(x)-f(x))$，则在 $x>0$ 时

   $$
   v'(x)=e^x(f''(x)-f(x))<0.
   $$

   由中值定理，$v$ 严格递减。由二阶可导性，$f'$ 在零点右连续，故 $v(x)<v(0)=f'(0)-1\le0$。于是

   $$
   \bigl(e^{-x}f(x)\bigr)'=e^{-x}(f'(x)-f(x))<0\quad(x>0).
   $$

   再由中值定理得 $e^{-x}f(x)<f(0)=1$，即 $f(x)<e^x$。

10. 假设 $f(x)$ 是 $\mathbb R$ 上的严格凸的二阶可导函数，证明：$\forall\xi\in\mathbb R$，$\exists x_1,x_2\in\mathbb R$ 使得

    $$
    f'(\xi)=\frac{f(x_1)-f(x_2)}{x_1-x_2}.
    $$

    **【解答】** 固定 $\xi\in\mathbb R$，设 $g(x)=f(x)-f(\xi)-f'(\xi)(x-\xi)$。由可导凸函数的支持线不等式，$g(x)\ge0$ 且 $g(\xi)=0$。若另有 $x\ne\xi$ 使 $g(x)=0$，严格凸性会使两点之间的 $g$ 为负，矛盾。取 $u<\xi<v$，再取 $0<c<\min(g(u),g(v))$。由连续性，存在 $x_1\in(u,\xi)$、$x_2\in(\xi,v)$，使 $g(x_1)=g(x_2)=c$。移项即得 $[f(x_1)-f(x_2)]/(x_1-x_2)=f'(\xi)$。
