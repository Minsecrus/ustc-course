---
title: "2015 年秋季学期数学分析 B1 第一次测试试卷及参考解答"
---

# 2015 年秋季学期数学分析 B1 第一次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2015-fall-test1) / [答案](/math/mathematical-analysis-b1/2015-fall-test1-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2015-fall-test1-with-answers.pdf) · [⬇️ 下载 PDF（54 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2015-fall-test1-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2015-fall-test1/2015-fall-test1.tex) · [🗂️ 原合集（第 7 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf)

</div>

1. （10 分）用函数极限的定义证明：$\displaystyle\lim_{x\to1}\left(\frac1{x-1}-\frac{x^2+x+2}{x^3+x^2-x-1}\right)=\frac14$。

   **【解答】** 设所给函数为 $g$。在 $x\ne\pm1$ 时，

   $$
   g(x)=\frac{(x+1)^2-(x^2+x+2)}{(x-1)(x+1)^2}=\frac1{(x+1)^2}.
   $$

   若 $0<|x-1|<1/2$，则 $x+1>3/2$、$|x+3|<9/2$，所以

   $$
   \left|g(x)-\frac14\right|
   =\frac{|x-1|\,|x+3|}{4(x+1)^2}<\frac12|x-1|.
   $$

   任给 $\varepsilon>0$，取 $\delta=\min\{1/2,2\varepsilon\}$，则
   $0<|x-1|<\delta$ 蕴含 $|g(x)-1/4|<\varepsilon$。由定义，
   $\boxed{\lim_{x\to1}g(x)=1/4}$。

2. （10 分）数列 $\{\sqrt n(\sqrt{n+(-1)^n}-\sqrt n)\}$ 是否收敛？说明理由。

   **【解答】** 有理化后，原数列为 $\displaystyle\frac{(-1)^n}{\sqrt{1+(-1)^n/n}+1}$。分母趋于 $2$，所以偶数子列趋于 $1/2$，奇数子列趋于 $-1/2$，全数列不收敛。

3. （20 分，每小题 10 分）求下面数列的极限：

   - (1) $\displaystyle\lim_{n\to\infty}\frac{(n!)^k}{n^n}$（$k\in\mathbb N^*$）；

     **【解答】** 记 $a_n=(n!)^k/n^n$，$k$ 为固定正整数。相邻项比值为

     $$
     \frac{a_{n+1} }{a_n}=(n+1)^{k-1}\left(1+\frac1n\right)^{-n}.
     $$

     当 $k=1$，比值趋于 $e^{-1}<1$，从某项起可由比值小于固定 $q<1$ 推出 $a_n\to0$。当 $k\ge2$，比值趋于 $+\infty$，从某项起大于 $2$，故 $a_n\to+\infty$。

   - (2) $\displaystyle\lim_{n\to\infty}\left(1+2\sin\frac1n\right)^n$。

     **【解答】** 原式

     $$
     \begin{aligned}
     &=\exp\left[\lim_{n\to\infty}n\ln\left(1+2\sin\frac1n\right)\right]\\
     &=\exp\left[\lim_{n\to\infty}n\ln\left(1+\frac2n+o\left(\frac1n\right)\right)\right]
     =\exp\left[\lim_{n\to\infty}n\left(\frac2n+o\left(\frac1n\right)\right)\right]=e^2.
     \end{aligned}
     $$

4. （20 分，每小题 10 分）求下面函数的极限：

   - (1) $\displaystyle\lim_{x\to1}\frac{x^2+2x-3}{2x^2+8x-10}$；

     **【解答】** 原式 $\displaystyle=\lim_{x\to1}\frac{(x+3)(x-1)}{2(x-1)(x+5)}=\lim_{x\to1}\frac{x+3}{2(x+5)}=\frac13$。

   - (2) $\displaystyle\lim_{x\to0}\frac{\cos x-\cos2x}{x^2}$。

     **【解答】** 原式 $\displaystyle=\lim_{x\to0}\frac{1-\frac12x^2-1+\frac12(2x)^2}{x^2}=\frac32$。

5. （10 分）函数 $x\sin x$ 在 $(0,+\infty)$ 是否有界，当 $x\to+\infty$ 时是否为无穷大量？说明理由。

   **【解答】** 沿 $x=2n\pi+\pi/2$ 函数值为 $x\to+\infty$，沿 $x=2n\pi+3\pi/2$ 为 $-x\to-\infty$，故无上界也无下界，即无界。沿 $x=n\pi$ 的值却恒为 $0$，所以绝对值不趋于无穷，既不是无穷大量，也不趋于任一符号的无穷。

6. （10 分）求数列 $\left\{\dfrac{n+1}{2n-1}\sin\dfrac{n\pi}2\right\}$ 的上极限和下极限。

   **【解答】** $\displaystyle\varlimsup_{n\to\infty}\frac{n+1}{2n-1}\sin\frac{n\pi}2=\frac12$，$\displaystyle\varliminf_{n\to\infty}\frac{n+1}{2n-1}\sin\frac{n\pi}2=-\frac12$。

7. （10 分）设数列 $\{a_n\}$ 由 $a_1=1$，$a_{n+1}=a_n+\dfrac1{a_n}$（$n\geqslant1$）定义。判断数列 $\left\{\dfrac{a_n}{\sqrt n}\right\}$ 是否收敛，若收敛，则求其极限。

   **【解答】** 递推保证 $a_n>0$，且 $a_{n+1}^2-a_n^2=2+1/a_n^2\ge2$，所以 $a_n^2\ge2n-1$，从而 $1/a_n^2\to0$。由 Stolz 定理，

   $$
   \lim_{n\to\infty}\frac{a_n^2}{n}=\lim_{n\to\infty}(a_{n+1}^2-a_n^2)=2.
   $$

   取正平方根得 $\lim a_n/\sqrt n=\sqrt2$。

8. （10 分）设 $a_1=1$，$a_2=2$，$\displaystyle a_{n+1}=\frac{3n-1}{2n}a_n-\frac{n-1}{2n}a_{n-1}$（$n=2,3,\cdots$）。求证：数列 $\{a_n\}$ 收敛。

   **【解答】** 

   $$
   a_{n+1}-a_n=\frac12\left(1-\frac1n\right)(a_n-a_{n-1})>0,
   $$

   $$
   a_{n+1}-a_n<\frac12(a_n-a_{n-1})\le\frac1{2^{n-1} }.
   $$

   因此 $\displaystyle a_n<1+1+\frac12+\frac1{2^2}+\cdots+\frac1{2^{n-1} }<3$。单调有界，所以收敛。
