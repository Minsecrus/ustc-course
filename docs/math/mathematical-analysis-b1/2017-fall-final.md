---
title: "2017 年秋季学期数学分析 B1 期末试卷"
---

# 2017 年秋季学期数学分析 B1 期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b1/2017-fall-final-answers) / [试题+答案](/math/mathematical-analysis-b1/2017-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2017-fall-final.pdf) · [⬇️ 下载 PDF（47 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2017-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2017-fall-final/2017-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2017-fall-final.pdf) · [🗂️ 原合集（第 27-28 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf) · [🗂️ 原合集（第 6 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

1. （本题 10 分）设 $a_0,a_1,\cdots,a_n$ 是 $n+1$ 个实数，$x_0\in\mathbb R$，求 $n$ 次多项式 $P_n(x)$ 满足

   $$
   P_n^{(k)}(x_0)=a_k,\qquad k=0,1,\cdots,n.
   $$

2. （本题 24 分，每小题 6 分）求积分和不定积分

   - (1) 计算 $\displaystyle\int\frac1{\sin x}\,dx$；

   - (2) 计算 $\displaystyle\int e^{\sqrt[3]x}\,dx$；

   - (3) 计算 $\displaystyle\int_0^1\frac{x^2\arctan x}{1+x^2}\,dx$；

   - (4) 计算 $\displaystyle I=\int_{-\frac\pi2}^{\frac\pi2}\frac{\sin^2x}{1+e^x}\,dx$。

3. （本题 14 分，每小题 7 分）求解下面的微分方程：

   - (1) 求 $y'''+y''+y'+y=0$ 实的通解。

   - (2) 求 $\begin{cases}y'+2xy=4x,\\y(0)=0\end{cases}$ 的解。

4. （本题 10 分）设 $f(x)$ 是在 $\left[0,\frac\pi2\right]$ 上非负单调递增的连续函数。求证：

   $$
   x\int_0^xf(t)\sin t\,dt\ge(1-\cos x)\int_0^xf(t)\,dt,\qquad\left(0\le x\le\frac\pi2\right).
   $$

5. （本题 12 分）设 $u_n(x)=(-1)^nxe^{-nx}$。证明：

   - (1) $\displaystyle\sum_{n=1}^\infty u_n(x)$ 在 $[0,1]$ 上一致收敛；
   - (2) 对于任何 $x\in[0,1]$，$\displaystyle\sum_{n=1}^\infty|u_n(x)|$ 收敛；
   - (3) $\displaystyle\sum_{n=1}^\infty|u_n(x)|$ 在 $[0,1]$ 上不一致收敛。

6. （本题 10 分）求函数 $f(x)=\ln(1+x)$ 在 $x=2$ 处的 Taylor 级数展开，并指出收敛集合。

7. （本题 10 分）已知函数 $f(x)$ 在区间 $(a,b)$ 上可导，$x_0\in(a,b)$。定义函数

   $$
   g(x)=\begin{cases}\dfrac{f(x)-f(x_0)}{x-x_0},&x\in(a,b)\setminus\{x_0\},\\[2mm]f'(x_0),&x=x_0.\end{cases}
   $$

   设 $g(x)$ 在 $x_0$ 可导，且 $f(x)$ 在 $x_0$ 二阶可导。求证：$g'(x)$ 在 $x_0$ 连续。

8. （本题 10 分）设 $f(x)$ 在 $[0,1]$ 上有二阶连续导函数，且 $f(0)f(1)\ge0$。求证：

   $$
   \int_0^1|f'(x)|\,dx\le2\int_0^1|f(x)|\,dx+\int_0^1|f''(x)|\,dx.
   $$
