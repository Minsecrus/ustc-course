---
title: "2020 年秋季学期数学分析 B3 期中试卷"
---

# 2020 年秋季学期数学分析 B3 期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b3/2020-fall-midterm-answers) / [试题+答案](/math/mathematical-analysis-b3/2020-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2020-fall-midterm.pdf) · [⬇️ 下载 PDF（43 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2020-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2020-fall-midterm/2020-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2020-fall-midterm.pdf)

</div>

1. （15 分）设 $\{\lambda_n\}$ 是一个正数列，$\sum_{n=1}^{\infty}\lambda_n=+\infty$，数列 $\{x_n\}$ 收敛到实数 $a$。求如下数列的极限：

   $$
   y_n=\frac{\lambda_1x_1+\lambda_2x_2+\cdots+\lambda_nx_n}{\lambda_1+\lambda_2+\cdots+\lambda_n}.
   $$

2. （15 分）设函数 $f$ 是 $2\pi$ 周期的 $k$ 阶连续可微函数（$k\ge1$），$a_n$（$n\ge0$）、$b_n$（$n\ge1$）是 $f$ 的 Fourier 系数。证明

   $$
   a_n=o\left(\frac1{n^k}\right),\qquad b_n=o\left(\frac1{n^k}\right).
   $$

3. （20 分）设 $f$ 是有界闭区间 $[a,b]$ 上的连续函数且 $f(a)=f(b)=1$。

   - (1) 证明 $f^{-1}(1)=\{x\in[a,b]\mid f(x)=1\}$ 是闭集；

   - (2) 证明集合 $D=[a,b]\setminus f^{-1}(1)$ 是一个开集；

   - (3) 设 $D$ 分解为一列两两无交的开区间（有限或者可数）$\{(a_n,b_n)\mid n=1,2,\ldots\}$ 的并集。证明：数集 $E=\{b_n-a_n\mid n=1,2,\ldots\}$ 有最大元。

4. （20 分）设 $f$ 是区间 $[0,1]$ 上的黎曼可积函数，且 $f$ 在 $x=0$ 连续。定义函数列 $f_n$ 如下：

   $$
   f_n(x)=\int_0^x f(t^n)\,\mathrm{d} t,\qquad x\in[0,1],\ n=1,2,\ldots.
   $$

   - (1) 求函数列 $\{f_n\}$ 的极限（不需要证明）；

   - (2) 证明函数列 $\{f_n\}$ 一致收敛。

5. （15 分）设 $\{x_n\}$ 是一个有界数列，$E$ 是它的极限点集。若 $\lim\limits_{n\to\infty}(x_{n+1}-x_n)=0$，证明 $E$ 是一个闭区间（包含独点集的情形）。

6. （15 分）设幂级数 $\sum_{n=1}^{\infty}a_nx^n$ 的收敛半径是 $1$，且 $na_n\to0$（$n\to\infty$）。记 $f(x)=\sum_{n=1}^{\infty}a_nx^n$，证明：若 $\lim\limits_{x\to1^-}f(x)=A$，则 $\sum_{n=1}^{\infty}a_n=A$。
