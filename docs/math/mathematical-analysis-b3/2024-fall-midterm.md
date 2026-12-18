---
title: "2024 年秋季学期数学分析 B3 期中试卷"
---

# 2024 年秋季学期数学分析 B3 期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b3/2024-fall-midterm-answers) / [试题+答案](/math/mathematical-analysis-b3/2024-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2024-fall-midterm.pdf) · [⬇️ 下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2024-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2024-fall-midterm/2024-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2024-fall-midterm.pdf)

</div>

1. 【30 分】如下三小问每问 10 分。

   - (1) 叙述实数列的极限点与 $\mathbb{R}$ 的子集的聚点的定义。

   - (2) 设 $a$ 是实数列 $\{x_n\}$ 的极限点，设 $\{x_n\}$ 有子列 $\{y_n\}$ 收敛于 $a$，并且对于任意 $n\ne m$ 成立 $y_n\ne y_m$。证明：$a$ 是数集 $\{x_1,x_2,\cdots\}$ 的聚点。

   - (3) 设 $\{x_n\}$ 是一个各项两两不同的有界实数列，且 $\displaystyle\lim_{n\to\infty}\bigl(x_{n+1}-x_n\bigr)=0$。证明：$\{x_n\}$ 的极限点集合是一个闭区间，规定独点集合为退化闭区间。

2. 【30 分】设 $f$ 是有界闭区间 $[a,b]$ 上不恒为零的实值连续函数，设 $f(a)=f(b)=0$，且 $f^{-1}(0)=\{x\in[a,b]:f(x)=0\}$ 为可数无限集合。如下四小问独立评分，且可用前面小问的结论。

   - (1) 【5 分】证明：集合 $B=\{x\in[a,b]:f(x)\ne0\}$ 是开集。

   - (2) 【10 分】证明：$B$ 可以表为一列两两不交的非空开区间之并 $\displaystyle B=\bigcup_{n=1}^{\infty}(a_n,b_n)$，且  
 ${\displaystyle\lim_{n\to\infty}(b_n-a_n)=0}$。

   - (3) 【5 分】证明：正数列 $\{(b_n-a_n)\}$ 里有最大项，将其记作 $c$。

   - (4) 【10 分】证明：对于任意 $\lambda\in(0,c)$，方程 $f(x)=f(x+\lambda)$ 在 $[a,b]$ 里有解。

3. 【40 分】设 $\gamma\in\mathbb{R}$ 是无理数，设 $0<a<b<1$。设 $\chi_{(a,b)}(x)$ 为开区间 $(a,b)$ 的特征函数，即，它在 $(a,b)$ 上取值 $1$，在 $[0,1)\setminus(a,b)$ 上取值 $0$；将之延拓为周期为 $1$ 的函数，且仍记作 $\chi_{(a,b)}(x)$。如下四小问独立评分，每小问 10 分，解答时可用前面小问结论。

   - (1) 回忆欧拉公式：对于任意 $x\in\mathbb{R}$，成立 $e^{\mathrm{i} x}=\cos x+\mathrm{i}\sin x$，其中 $\mathrm{i}=\sqrt{-1}$。证明：对于任意非零整数 $k$，成立

     $$
     \lim_{N\to\infty}\frac1N\sum_{n=1}^{N}e^{2\pi\mathrm{i} k\cdot n\gamma}=0.
     $$

   - (2) 证明：对于任意 $\epsilon>0$，存在两个连续非负周期为 $1$ 的函数 $f_\epsilon^+,f_\epsilon^-$，使得 $f_\epsilon^-\le\chi_{(a,b)}\le f_\epsilon^+$ 以及

     $$
     b-a-2\epsilon\le\int_0^1f_\epsilon^-(x)\,\mathrm{d} x,\qquad\int_0^1f_\epsilon^+(x)\,\mathrm{d} x\le b-a+2\epsilon.
     $$

   - (3) 证明：对于任意周期为 $1$ 的连续函数 $f$，成立

     $$
     \lim_{N\to\infty}\frac1N\sum_{n=1}^{N}f(n\gamma)=\int_0^1f(x)\,\mathrm{d} x.
     $$

     **提示**  利用 Fejér 定理。

   - (4) 证明

     $$
     \lim_{N\to\infty}\frac{\sharp\{1\le n\le N:\langle n\gamma\rangle\in(a,b)\} }{N}=b-a.
     $$

     这里 $\langle\gamma\rangle=\gamma-[\gamma]$ 是 $\gamma$ 的小数部分，$\sharp A$ 表示有限集合 $A$ 的元素个数。

     **提示**  等价于证明

     $$
     \lim_{N\to\infty}\frac1N\sum_{n=1}^{N}\chi_{(a,b)}(n\gamma)=\int_0^1\chi_{(a,b)}(x)\,\mathrm{d} x.
     $$
