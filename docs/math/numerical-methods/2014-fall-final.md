---
title: "2014 年秋季学期计算方法（B）期末试卷"
---

# 2014 年秋季学期计算方法（B）期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/numerical-methods/2014-fall-final-answers) / [试题+答案](/math/numerical-methods/2014-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2014-fall-final.pdf) · [⬇️ 下载 PDF（67 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2014-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2014-fall-final/2014-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-4.jpg) · [🗂️ 原始文件 5](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-5.jpg) · [🗂️ 原始文件 6](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-6.jpg) · [🗂️ 原始文件 7](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2014-fall-final-7.jpg)

</div>

说明：计算结果保留 4 位小数。

## 一、填空题（本题有 6 小题，每小题 6 分，共 36 分）

- (1) 设 $\sqrt{20}$ 的近似值 $\bar{x}$ 相对误差为 $0.1\%$，则 $\bar{x}$ 的绝对误差限为，有 位有效数字。

- (2) 设 $A=\begin{pmatrix}1 & 1\\ 3 & 1\end{pmatrix}$，则范数 $\|A\|_2=$，谱半径 $\rho(A)=$。

- (3) 设 $f(x)=8x^8-x^6+3$，则差商 $f[0,1]=$，$f[2^0,2^1,\cdots,2^8]=$。

- (4) 设三次样条函数

  $$
  S(x)=\begin{cases}
  x^3, & 0\le x\le 1,\\[2pt]
  \frac12(x-1)^3+a(x-1)^2+b(x-1)+c, & 1\le x\le 2,
  \end{cases}
  $$

  则 $a=$，$b=$，$c=$。

- (5) 设对称矩阵 $A=\begin{pmatrix}0 & 0 & 1\\ 0 & 1 & 0\\ 1 & 0 & 0\end{pmatrix}$，则 Givens 变换

  $$
  Q(1,3,\theta)=\underline{\left(\vphantom{\begin{matrix}0\\0\\0\end{matrix} } \right)},
  $$

  使得 $Q(1,3,\theta)^TAQ(1,3,\theta)=\begin{pmatrix}1 & 0 & 0\\ 0 & 1 & 0\\ 0 & 0 & 1\end{pmatrix}$。

- (6) 设 $f(x)\in C^4[0,1]$，则满足 $h(0)=f(0)=1$，$h'(0)=f'(0)=3$，$h''(0)=f''(0)=-4$，$h(1)=f(1)=3$ 的最低次插值多项式 $h(x)$ 为[4cm]，插值余项为[4cm]。

## 二、（本题 10 分）

用 Courant 分解法求解线性方程组：

$$
\begin{pmatrix}1 & -3 & 0\\ -3 & 7 & -4\\ 0 & -1 & 2\end{pmatrix}
\begin{pmatrix}x_1\\ x_2\\ x_3\end{pmatrix}
=\begin{pmatrix}-11\\ 29\\ -6\end{pmatrix}
$$

## 三、（本题 10 分）

下表为 $f(x)=e^{2x}$ 在 $[0,1]$ 区间某些等分点上的函数值，分别用复化梯形积分公式和复化 Simpson 积分公式计算 $\displaystyle\int_0^1 e^{2x}\,\mathrm{d} x$。

| $x$ | 0 | 0.125 | 0.25 | 0.375 | 0.5 | 0.675 | 0.75 | 0.875 | 1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $f(x)$ | 1 | 1.2840 | 1.6487 | 2.1170 | 2.7183 | 3.4903 | 4.4817 | 5.7546 | 7.3891 |

（表中 0.675 原文如此。）

## 四、（本题 10 分）

用最小二乘法原理求一个形如 $y=a+bx^2$ 的经验公式，使其与下列数据相拟合：

| $x$ | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- |
| $y$ | 19.0 | 32.3 | 49.0 | 73.3 | 97.8 |

## 五、（本题 12 分）

已知方程 $x^3-x^2-1=0$ 在 $x=1.5$ 附近有实根，

- (1) 用牛顿迭代法求根，取初值 $x_0=1.5$，计算到 $|x_{k+1}-x_k|<0.05$ 时停止；

- (2) 判断迭代序列：$x_{k+1}=1+\dfrac{1}{x_k^2}$ 对初值 $x_0=1.5$ 的收敛性，并简述理由。

## 六、（本题 12 分）

用迭代法解线性方程组 $\begin{pmatrix}1 & 1\\ a & 1\end{pmatrix}\begin{pmatrix}x_1\\ x_2\end{pmatrix}=\begin{pmatrix}b_1\\ b_2\end{pmatrix}$，其中实数 $a\neq 1$。

- (1) 分别写出 Jacobi 迭代公式、Gauss-Seidel 迭代公式及松弛因子为 $\omega$ 的松弛迭代公式；

- (2) 写出 Gauss-Seidel 的迭代矩阵，并求 $a$ 的取值范围使得 Gauss-Seidel 迭代收敛。

## 七、（本题 10 分）

设有线性多步格式：$y_{n+1}=y_n+h[Af(x_n,y_n)+Bf(x_{n-2},y_{n-2})+Cf(x_{n-4},y_{n-4})]$，$n\geqslant 4$，其中 $A,B,C\in\mathbb{R}$ 是常数。当该数值格式应用于常微分方程初值问题

$$
\begin{cases}
\dfrac{dy}{dx}=a+bx+cx^2,\ x\in[x_0,+\infty)\\[6pt]
y(x_0)=y_0.
\end{cases}
$$

时，对于任意给定的 $a,b,c\in\mathbb{R}$ 可以得到该方程的精确解（假定计算过程中无舍入误差），试确定常数 $A,B,C$。
