---
title: "2017 年春季学期计算方法（B）期末试卷（A 卷）"
---

# 2017 年春季学期计算方法（B）期末试卷（A 卷）

<div class="exam-links">

阅读：**试题** / [答案](/math/numerical-methods/2017-spring-final-a-answers) / [试题+答案](/math/numerical-methods/2017-spring-final-a-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2017-spring-final-a.pdf) · [⬇️ 下载 PDF（58 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2017-spring-final-a.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2017-spring-final-a/2017-spring-final-a.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2017-spring-final-a.doc)

</div>

（所有计算保留 4 位小数）

## 一．填空题（36 分）

1. 写出 $x=0.000714247$ 的五位有效数字的近似值 [3cm]。

2. 已知 $A=\begin{pmatrix} 1 & 7 & -9\\ 0 & -13 & -10\\ 0 & 21 & 16\end{pmatrix}$，则 $\|A\|_1=\blank$，$\|A\|_\infty=\blank$，$\rho(A)=\blank$。

3. 计算矩阵按模最大特征值的方法是，计算矩阵按模最小特征值的方法是，计算实对称矩阵全部特征值的方法是。

4. 设 $l_0(x),l_1(x),l_2(x),l_3(x)$ 是以互异的 $x_0,x_1,x_2,x_3$ 为节点的 Lagrange 插值基函数则

   $$
   \sum_{i=0}^{3} l_i(x)(x_i+2)^3=\blank[3cm]
   $$

5. 设 $f(x)$ 为 n 次多项式，$n>5$，由数据 $f(0),\ f'(0),\ f(1),\ f'(1),\ f''(1)$，构造插值多项式的插值余项为[3.5cm]。

6. n 个节点的数值积分公式至多可以达到 阶代数精度。

7. 完成下列差商表

   1.5

   | $i$ | $x_i$ | $f(x_i)$ | $f[x_{i-1},x_i]$ | $f[x_{i-2},x_{i-1},x_i]$ | $f[x_{i-3},x_{i-2},x_{i-1},x_i]$ |
   | --- | --- | --- | --- | --- | --- |
   | 0 | $-1$ | $-5$ |  |  |  |
   | 1 | $0$ | $-7$ |  |  |  |
   | 2 | $1$ | $-3$ |  |  |  |
   | 3 | $2$ | $13$ |  |  |  |

## 二．（12 分）

给出下列数据

1.5

| $x_i$ | 1.10 | 1.20 | 1.30 | 1.50 |
| --- | --- | --- | --- | --- |
| $y_i$ | 1.21 | 2.37 | 3.52 | 4.29 |
| $\ln(y_i)$ | 0.19 | 0.86 | 1.26 | 1.46 |

用最小二乘法求形如 $y(x)=ae^{bx}$ 的经验公式。

## 三．（12 分）

设函数由下表给出

1.4

| $x$ | 1.20 | 1.25 | 1.30 | 1.50 | 1.70 | 1.75 | 1.80 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $f(x)$ | 3.90 | 4.20 | 3.70 | 4.30 | 5.10 | 5.60 | 4.90 |

写出复化 Simpson（辛普森）公式，并用复化辛普森公式计算 $\displaystyle\int_{1.2}^{1.8} f(x)\,dx$。

## 四．（15 分）

已知方程组

$$
\begin{pmatrix} 1 & -1 & \alpha\\ 1 & 1 & 0\\ \alpha & 0 & 1\end{pmatrix}
\begin{pmatrix} x_1\\ x_2\\ x_3\end{pmatrix}
=\begin{pmatrix} b_1\\ b_2\\ b_3\end{pmatrix}
$$

- (1) 写出解方程组 Jacobi 迭代格式；
- (2) 写出解方程组 Gauss-Seidel 迭代格式；
- (3) 求出 Gauss-Seidel 迭代矩阵；
- (4) 讨论 Gauss-Seidel 迭代收敛的充要条件.

## 五．（15 分）

常微分方程初值问题

$$
\left\{\begin{aligned}
&\frac{dy}{dx}=f(x,y),\quad (a\le x\le b)\\
&y(a)=y_0
\end{aligned}\right.
$$

用线性多步法构造 $p=3,\ q=2$ 的显式格式的求解公式。

## 六．（5 分）

推导用 Doolittle 分解求解线性方程组 $Ax=b$ 的公式，其中 $A$ 是 $n$ 阶方阵，$A=LU$，$L$ 是单位下三角阵，$U$ 是上三角阵。

## 七．（5 分）

证明：求非线性方程 $f(x)=0$ 的根的牛顿迭代法是二阶方法。
