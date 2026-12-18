---
title: "2011 年秋季学期数学分析 B1 第一次测试试卷参考解答"
---

# 2011 年秋季学期数学分析 B1 第一次测试试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2011-fall-test1) / **答案** / [试题+答案](/math/mathematical-analysis-b1/2011-fall-test1-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2011-fall-test1-answers.pdf) · [⬇️ 下载 PDF（52 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2011-fall-test1-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2011-fall-test1/2011-fall-test1.tex) · [🗂️ 原合集（第 1 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

1. $\forall\varepsilon>0$，$\exists n_0=\left[\dfrac1{4\varepsilon}+\dfrac12\right]+1$，$\forall n>n_0$，有

   $$
   \left|\frac n{2n+\sin n}-\frac12\right|
   =\frac{\frac12|\sin n|}{2n+\sin n}
   \le\frac1{2(2n-1)}<\varepsilon.
   $$

2. $\displaystyle\lim_{x\to+\infty}f(x)$ 存在且有限的充要条件是：$\forall\varepsilon>0$，$\exists X_0>0$，$\forall x_1,x_2>X_0$，有 $|f(x_1)-f(x_2)|<\varepsilon$。

3.

   - (1) 原式 $\displaystyle=\lim_{n\to\infty}n^{3/2}\frac{\sin\frac1n}{\sqrt{n+\sin\frac1n}+\sqrt n}=\lim_{n\to\infty}n^{3/2}\frac{1/n}{2\sqrt n}=\frac12$。

   - (2) 原式 $\displaystyle=\lim_{x\to1}\frac{x^2(x-1)+2(x-1)}{(x+1)(x-1)}=\lim_{x\to1}\frac{x^2+2}{x+1}=\frac32$。

   - (3) $3\le(2^n+3^n)^{1/n}=3\bigl(1+(2/3)^n\bigr)^{1/n}\le3\cdot2^{1/n}\to3$，由夹逼准则，极限为 $3$。

     （一般地，对任意 $x\ge0$ 有 $\displaystyle\lim_{n\to\infty}(1+x^n)^{1/n}=\max\{1,x\}$。）

   - (4) 原式 $\displaystyle=\lim_{x\to0}\left(1+\frac12x^2\right)^{1/x^2}=\sqrt{\lim_{x\to0}\left(1+\frac{x^2}2\right)^{2/x^2} }=\sqrt{\mathrm{e} }$。

4. 由递推得 $a_n\le b^{n-1}a_1$。于是

   $$
   \left.\begin{gathered}
   S_n\nearrow\quad\text{（单调）},\\
   S_n\le\sum_{k=1}^n b^{k-1}a_1=a_1\frac{1-b^n}{1-b}<\frac{a_1}{1-b}\quad\text{（有界）}
   \end{gathered}\right\}\Longrightarrow\text{收敛}.
   $$

5. 由递推式可归纳得 $0<a_n\le1$，故

   $$
   a_{n+1}<\frac{a_n+a_n}2=a_n.
   $$

   因此 $a_n\downarrow$（单调），$a_n>0$（有界），所以收敛。设 $\displaystyle\lim_{n\to\infty}a_n=A$，则

   $$
   A=\frac{A+\sin A}2\Longrightarrow A=\sin A\Longrightarrow A=0.
   $$

6. 任取 $x_1\in E$。已知 $x_n\in E$ 时，由 $a\notin E$ 知 $x_n<a$，故 $\max\{x_n,a-1/(n+1)\}<a$，由上确界的性质可选 $x_{n+1}\in E$ 严格大于这个最大值。所得数列 $\{x_n\}\subset E$ 严格递增，且 $a-1/n<x_n<a$ 对 $n\ge2$ 成立，故 $x_n\to a$。

7.

   - (1) 对任意非零 $x,y$，用 $|xy|$ 除题设不等式，得

     $$
     \left|\frac{f(x)}x-\frac{f(y)}y\right|\le M\left|\frac1y\right|+M\left|\frac1x\right|.
     $$

     $\forall\varepsilon>0$，$\exists X_0=\dfrac{2M}\varepsilon$，$\forall|x|,|y|>X_0$，有

     $$
     \left|\frac{f(x)}x-\frac{f(y)}y\right|\le M\left(\left|\frac1x\right|+\left|\frac1y\right|\right)<\frac{2M}{X_0}=\varepsilon.
     $$

     由 Cauchy 收敛准则，$\displaystyle\lim_{x\to\infty}\frac{f(x)}x$ 收敛。

   - (2) 由第 (1) 问，取有限极限 $\displaystyle a=\lim_{y\to+\infty}\frac{f(y)}y$。固定任意实数 $x$（包括 $0$），在原不等式中取 $y>0$ 并除以 $y$，得

     $$
     \left|x\frac{f(y)}y-f(x)\right|\le M\left(1+\frac{|x|}y\right).
     $$

     令 $y\to+\infty$，由极限的保号性即得 $|f(x)-ax|\le M$。

     （若另有 $a'$ 也满足结论，则 $|(a-a')x|\le2M$ 对所有 $x$ 成立，因而 $a=a'$。）
