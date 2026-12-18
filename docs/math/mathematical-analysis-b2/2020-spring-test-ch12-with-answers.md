---
title: "2020 年春季学期数学分析 B2 第 12 章测试试卷及参考解答"
---

# 2020 年春季学期数学分析 B2 第 12 章测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2020-spring-test-ch12) / [答案](/math/mathematical-analysis-b2/2020-spring-test-ch12-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-test-ch12-with-answers.pdf) · [⬇️ 下载 PDF（50 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-test-ch12-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2020-spring-test-ch12/2020-spring-test-ch12.tex) · [🗂️ 原合集（第 17 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

1. 求函数 $y=|x|,\ x\in[-\pi,\pi]$ 的 Fourier 级数。

   **【解答】** 偶性给出 $b_n=0$，且

   $$
   a_0=\frac2\pi\int_0^\pi x\,\mathrm dx=\pi,\qquad
    a_n=\frac2\pi\left[\frac{x\sin nx}{n}+\frac{\cos nx}{n^2}\right]_0^\pi
    =\frac{2((-1)^n-1)}{\pi n^2}.
   $$

   所以

   $$
   |x|=\frac\pi2-\frac4\pi\sum_{k=0}^\infty\frac{\cos((2k+1)x)}{(2k+1)^2},
    \quad -\pi\le x\le\pi.
   $$

   Dirichlet 定理根据连续的分段光滑周期延拓识别和函数；系数绝对可和还保证一致收敛。

2. 求级数的和：$\displaystyle\frac4\pi\sum_{n=0}^{+\infty}\frac{\sin(2n+1)x}{(2n+1)^3},\ x\in[-\pi,\pi]$。

   **【解答】** 令 $g(x)=x(\pi-|x|)/2$，并作 $2\pi$ 周期延拓。它为连续奇函数，在 $(0,\pi)$ 有 $g''=-1$，且 $g(0)=g(\pi)=0$。两次分部积分给

   $$
   b_n=\frac2\pi\int_0^\pi g(x)\sin(nx)\,\mathrm{d} x
   =\frac{2(1-(-1)^n)}{\pi n^3}.
   $$

   分段光滑的连续周期函数在各点由 Fourier 级数给出原值，所以题给级数等于 $x(\pi-|x|)/2$，含两端点。

   **另一证法**

   也可从第 1 题的余弦展开出发。该展开在 $[-\pi,\pi]$ 上绝对且一致收敛，从 $0$ 到 $x$ 逐项积分可得

   $$
   \frac{x|x|}{2}=\frac{\pi x}{2}-
   \frac4\pi\sum_{n=0}^\infty\frac{\sin((2n+1)x)}{(2n+1)^3}.
   $$

   移项即得到整个闭区间上的同一和函数。

3. 设 $\{b_n\}$ 是单调下降且非负数列，且级数 $\displaystyle\sum_{n=1}^{+\infty}b_n\sin nx$ 在 $[-\pi,\pi]$ 一致收敛。证明：

   $$
   \lim_{n\to\infty}nb_n=0.
   $$

   **【解答】** 一致 Cauchy 准则给出

   $$
   A_n:=\sum_{k=n+1}^{2n}b_k\sin\left(\frac{k\pi}{4n}\right)\to0.
   $$

   在此指标区间正弦不小于 $1/\sqrt2$，且 $b_k\ge b_{2n}\ge0$，所以
   $0\le nb_{2n}/\sqrt2\le A_n$，从而 $2nb_{2n}\to0$。又

   $$
   0\le(2n+1)b_{2n+1}\le\frac{2n+1}{2n}\,(2nb_{2n})\to0.
   $$

   偶、奇两子列均趋零，因此 $nb_n\to0$。
