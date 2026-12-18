---
title: "2021 年秋季学期数学分析 B1 期末试卷"
---

# 2021 年秋季学期数学分析 B1 期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b1/2021-fall-final-answers) / [试题+答案](/math/mathematical-analysis-b1/2021-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2021-fall-final.pdf) · [⬇️ 下载 PDF（52 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2021-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2021-fall-final/2021-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2021-fall-final.pdf)

</div>

1. （10 分）判断下面的函数在 $[0,1]$ 上是否黎曼可积，并说明理由。

   - (1) $f(x)=\begin{cases}\frac{\sin x}x,&x\ne0,\\[2pt]1,&x=0;\end{cases}$
   - (2) $f(x)=\begin{cases}\frac1{x^2}\sin\frac1x,&x\ne0,\\[2pt]1,&x=0.\end{cases}$

2. （10 分）求下面的极限（每小题 5 分）：

   - (1) $\displaystyle\lim_{x\to0}\frac{\int_0^{x^3}\frac1{\sqrt{1+t^2} }\,\mathrm{d} t}{\int_0^x\left(\int_0^u\arctan t\,\mathrm{d} t\right)\,\mathrm{d} u}$；
   - (2) $\displaystyle\lim_{n\to\infty}\frac1{n^2}\prod_{k=1}^n\left(n^2+k^2\right)^{\frac1n}$。

3. （20 分）求下面的定积分或不定积分（每小题 5 分）：

   - (1) $\displaystyle\int_{-2}^2(x+1)\sqrt{4-x^2}\,\mathrm{d} x$；
   - (2) $\displaystyle\int_0^1\frac1{e^x+e^{-x} }\,\mathrm{d} x$；
   - (3) $\displaystyle\int_0^2x\cdot|\sin(\pi x)|\,\mathrm{d} x$；
   - (4) $\displaystyle\int\frac{\arctan x}{x^2(1+x^2)}\,\mathrm{d} x$。

4. （10 分）求方程 $y''+3y'+2y=2x$ 的通解。

5. （10 分）讨论级数 $\displaystyle\sum_{n=1}^\infty\frac{\cos\left(n+\frac1n\right)}n$ 的收敛性和绝对收敛性。

6. （10 分）设 $a_0=1$，$a_1=\frac12$，$a_{n+1}=\dfrac{2(n+1)a_n-na_{n-1} }{n+2}$，$n=1,2,\cdots$。求幂级数 $\displaystyle\sum_{n=0}^\infty a_nx^n$ 的收敛半径，收敛域以及和函数。

7. （10 分）设 $\varphi(x)$ 是 $\mathbb R$ 上周期为 $1$ 的连续函数，且 $\displaystyle\int_0^1\varphi(x)\,\mathrm{d} x=0$。设 $f(x)$ 在 $[0,1]$ 上有连续的导数。试证：

   - (1) 令 $G(x)=\displaystyle\int_0^x\varphi(t)\,\mathrm{d} t$，则 $G(x)$ 在 $(-\infty,+\infty)$ 上有界；
   - (2) 令 $a_n=\displaystyle\int_0^1f(x)\varphi(nx)\,\mathrm{d} x$，则 $\displaystyle\sum_{n=1}^\infty a_n^2$ 收敛。

8. （10 分）设 $\{a_n\}$ 是单调增加的正数列，函数 $f(x)$ 在 $[a_1,+\infty)$ 大于零且单调增加，又 $\displaystyle\int_{a_1}^{+\infty}\frac1{xf(x)}\,\mathrm{d} x<+\infty$。

   - (1) 求证：级数 $\displaystyle\sum_{n=1}^\infty\frac{a_{n+1}-a_n}{a_{n+1}f(a_{n+1})}$ 收敛。
   - (2) 求证：级数 $\displaystyle\sum_{n=1}^\infty\frac{a_{n+1}-a_n}{a_{n+1}f(a_n)}$ 收敛。

9. （10 分）设 $\{a_n\}$ 是实数列，$a_1=1$，且 $\displaystyle\sum_{n=1}^\infty|a_n|$ 收敛。

   - (1) 求证：$\displaystyle\sum_{n=1}^\infty a_n\cos nx$ 在 $(-\infty,+\infty)$ 上一致收敛；
   - (2) 设上面的函数项级数的和函数为 $f(x)$。求证：存在实数 $x$，使得 $|f(x)|>\frac\pi4$。
