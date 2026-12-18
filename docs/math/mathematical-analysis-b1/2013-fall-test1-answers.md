---
title: "2013 年秋季学期数学分析 B1 第一次测试试卷参考解答"
---

# 2013 年秋季学期数学分析 B1 第一次测试试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2013-fall-test1) / **答案** / [试题+答案](/math/mathematical-analysis-b1/2013-fall-test1-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2013-fall-test1-answers.pdf) · [⬇️ 下载 PDF（52 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2013-fall-test1-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2013-fall-test1/2013-fall-test1.tex) · [🗂️ 原合集（第 5 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

1. $\forall\varepsilon>0$，$\exists N=\left[\dfrac{\sqrt2}{2\varepsilon}\right]+1$，$\forall n>N$，有

   $$
   \left|\frac n{2n+(-1)^n\sqrt2}-\frac12\right|=\left|\frac{(-1)^n\sqrt2}{2(2n+(-1)^n\sqrt2)}\right|\le\frac{\sqrt2}{2n}<\varepsilon.
   $$

2.

   - (1) 不收敛。记 $f(x)=(-1)^{[x]}\dfrac x{x+1}$，取 $a_n=2n-1$，$b_n=2n$。有 $\displaystyle\lim_{n\to\infty}a_n=\lim_{n\to\infty}b_n=+\infty$，但

     $$
     \lim_{n\to\infty}f(a_n)=-1,\qquad\lim_{n\to\infty}f(b_n)=1.
     $$

     所以不收敛。

   - (2) 收敛。记 $u_k=\dfrac{\ln k}{k^3}$，则 $u_{k+1}<u_k$（$k\ge2$），且 $u_k\to0$。由交错级数审敛法（Leibniz 判别法）知收敛。

3.

   - (1) 

   $$
   \sum_{k=1}^n\frac1{n+(-1)^k\sqrt k}>\sum_{k=1}^n\frac1{n+\sqrt k}\ge\sum_{k=1}^n\frac1{n+\sqrt n}=\frac n{n+\sqrt n}.
   $$

     而 $\displaystyle\lim_{n\to\infty}\frac n{n+\sqrt n}=1\Longrightarrow$ 原式 $\ge1$。同理，原式 $\le1$，故原式 $=1$。

   - (2) 原式 $\displaystyle=\lim_{x\to0}(1+2x)^{1/x}=\left[\lim_{x\to0}(1+2x)^{1/(2x)}\right]^2=e^2$。

   - (3) 原式 $\displaystyle=\lim_{x\to0}\frac{\frac1nx+1-1}x=\frac1n$。

   - (4) 

   $$
   \begin{aligned}
   \text{原式}&=\lim_{n\to\infty}n^\alpha\left[\left(1+\frac{\ln n}n\right)^\alpha-1\right]
   =\lim_{n\to\infty}n^\alpha\cdot\frac{\alpha\ln n}n
   =\lim_{n\to\infty}\frac{\alpha\ln n}{n^{1-\alpha} }\\
   &=\lim_{x\to+\infty}\frac{\alpha\ln x}{x^{1-\alpha} }
   =\lim_{x\to+\infty}\frac{\alpha/x}{(1-\alpha)x^{-\alpha} }=0.
   \end{aligned}
   $$

4. 不妨设 $g$ 单调递增，递减情形可考虑 $-g$。

   任取 $a<x_0$，集合 $A=\{g(x)\mid a<x<x_0\}$ 有上界 $g(x_0)$，故有上确界 $\beta$。$\forall\varepsilon>0$，$\exists x_1\in(a,x_0)$，有 $\beta-\varepsilon<g(x_1)\le\beta$。取 $\delta=x_0-x_1>0$。
   $\forall0<x_0-x<\delta$，有 $x_1<x<x_0$，

   $$
   \beta-\varepsilon<g(x_1)\le g(x)\le\beta,\quad\text{即 }|g(x)-\beta|<\varepsilon.
   $$

   因此 $g(x_0^-)=\beta$。同理 $g(x_0^+)$ 也存在。

   由 $\sin$ 连续，单侧极限与连续函数的复合 $\Longrightarrow f(x_0^-)=\sin g(x_0^-)$，$f(x_0^+)=\sin g(x_0^+)$ 存在。

5. $\forall\varepsilon>0$，$\exists N>0$，$\forall n>N$，有 $|a_n-a|<\varepsilon$。于是 $\forall n_1,n_2>N$，

   $$
   |a_{n_1}-a|<\varepsilon,\quad |a_{n_2}-a|<\varepsilon\Longrightarrow |a_{n_1}-a_{n_2}|\le|a_{n_1}-a|+|a_{n_2}-a|<2\varepsilon.
   $$

   取 $\varepsilon=\dfrac12$，则 $|a_{n_1}-a_{n_2}|<1$，而 $a_{n_1}-a_{n_2}$ 为整数，故 $a_{n_1}=a_{n_2}$，即 $\forall n>N$，有 $a_n=C$（常数）。
   故 $\displaystyle\lim_{n\to\infty}a_n=C\Longrightarrow a=C$，因此 $\exists N>0$，$\forall n>N$，有 $a_n=a$。

6. (1)  1 $a_1\ge1$。 2 假设 $a_k\ge1$，则 $a_{k+1}=1+\dfrac2{a_k}\ge1$。因此 $a_n\ge1$，$\forall n$，故 $\displaystyle a_n=1+\frac2{a_{n-1} }\le3$。

   $$
   a_{n+1}-a_n=\frac2{a_n}-\frac2{a_{n-1} }=\frac{2(a_{n-1}-a_n)}{a_na_{n-1} }.
   $$

   所以 $a_{n+1}-a_n$ 与 $a_{n-1}-a_{n-2}$ 同号，故 $a_{2k-1}<a_{2k}$，$a_{2k}>a_{2k+1}$。

   $$
   a_n-a_{n-2}=\frac2{a_{n-1} }-\frac2{a_{n-3} }=\frac{2(a_{n-3}-a_{n-1})}{a_{n-1}a_{n-3} }.
   $$

   所以 $a_n-a_{n-2}$ 与 $a_{n-3}-a_{n-1}$ 同号，故 $a_n-a_{n-2}$ 与 $a_{n-2}-a_{n-4}$ 同号。
   而 $a_1=1$，$a_2=3$，$a_3=\dfrac53$，$a_4=\dfrac{11}5$，故 $a_1<a_3$，$a_2>a_4$。
   因此 $a_{2k-1}<a_{2k+1}$，$a_{2k}>a_{2k+2}$，即 $\{a_{2k-1}\}$ 单调递增，$\{a_{2k}\}$ 单调递减。单调有界，所以两个子列都收敛。

   (2) 由递推式，$a_{n+2}=\dfrac{3a_n+2}{a_n+2}$，于是

   $$
   |a_{n+2}-2|=\frac{|a_n-2|}{a_n+2}\le \tfrac13|a_n-2|.
   $$

   分别迭代可知奇、偶两个子列都趋于 $2$，故 $\displaystyle\lim_{n\to\infty}a_n=2$（亦可在 $a=1+\dfrac2a$ 中解得 $a=2$）。
