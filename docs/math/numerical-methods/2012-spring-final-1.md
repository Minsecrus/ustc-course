---
title: "2012 年春季学期计算方法（B）期末试卷（第一套）"
---

# 2012 年春季学期计算方法（B）期末试卷（第一套）

<div class="exam-links">

阅读：**试题** / [答案](/math/numerical-methods/2012-spring-final-1-answers) / [试题+答案](/math/numerical-methods/2012-spring-final-1-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2012-spring-final-1.pdf) · [⬇️ 下载 PDF（67 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2012-spring-final-1.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2012-spring-final-1/2012-spring-final-1.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-4.jpg) · [🗂️ 原始文件 5](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-5.jpg) · [🗂️ 原始文件 6](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-6.jpg)

</div>

说明：计算结果保留 4 位小数。

## 一、填空

- (1) （6 分）准确值 $x^*=0.715251828\cdots\cdots$，保留四位有效数字所得的近似值为，相对误差为.

- (2) （6 分）设 $A=\begin{pmatrix}-3 & 2 & -1\\ 4 & -1 & 1\\ 0 & 5 & -3\end{pmatrix}$，则 $\|A\|_1=\blank[1.2cm]$，$\|A\|_\infty=\blank[1.2cm]$.

- (3) （6 分）$n$ 个积分节点的数值积分公式，最高能达到[1.2cm]阶代数精度，达到时称

- (4) （6 分）解方程 $x^3+x-1=0$，用 Newton 迭代法格式为[4.5cm]；用弦截法格式为[4.5cm].

- (5) （6 分）给出矩阵的 LU 分解。

  $$
  A=\begin{pmatrix}-2 & 2 & -4\\ 2 & -1 & 1\\ -1 & 2 & -3\end{pmatrix}
  =\begin{pmatrix}1 & 0 & 0\\ \blank[0.8cm] & 1 & 0\\ \blank[0.8cm] & \blank[0.8cm] & 1\end{pmatrix}
  \begin{pmatrix}\blank[0.8cm] & \blank[0.8cm] & \blank[0.8cm]\\ 0 & \blank[0.8cm] & \blank[0.8cm]\\ 0 & 0 & \blank[0.8cm]\end{pmatrix}.
  $$

- (6) （6 分）Gauss 顺序消元法能进行的条件为[4.5cm]，解 $n$ 阶线性方程组的计算量大约为[1.2cm].

- (7) （6 分）$f(x)=x^4+2x-1$，满足 $h(-1)=f(-1)$，$h(0)=f(0)$，$h'(0)=f'(0)$，$h(1)=f(1)$ 最低次的插值多项式为[4.5cm]，插值误差为[4.5cm].

## 二、解答题

1. （12 分）下表为 $f(x)=\frac{4}{1+x^2}$ 在 $[0,1]$ 区间等分点上的函数值，分别用复化梯形和复化 Simpson 积分公式计算 $\int_0^1\frac{4}{1+x^2}\,\mathrm{d} x$.

   4pt

   | $x$ | 0 | 0.125 | 0.25 | 0.375 | 0.5 | 0.675 | 0.75 | 0.875 | 1 |
   | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
   | $f(x)$ | 4 | 3.9385 | 3.7647 | 3.5068 | 3.200 | 2.8764 | 2.5600 | 2.2655 | 2 |

   （表中“0.675”原文如此。）

2. （10 分）设有数据

   | $x_i$ | 1 | 4 | 9 | 16 |
   | --- | --- | --- | --- | --- |
   | $f(x_i)$ | 2.96 | 5.04 | 6.88 | 9.24 |

   ，
   求 $y=a+b\sqrt{x}$ 形式的拟合函数。

3. （10 分）对某 3 阶矩阵 $A$ 采用规范化幂法计算其模最大特征值，取初始向量 $x^{(0)}=(1,0,0)^T$ 按照 $x^{(k+1)}=A\frac{x^{(k)} }{\|x^{(k)}\|_\infty}$ 算得向量序列 $\{x^{(i)}\}$ 如下表所示，请根据表格计算矩阵 $A$ 的按模最大特征值和相应的特征向量，并简单说明理由.

   1.25

   | $i$ | $x^{(i)T}$ |
   | --- | --- |
   | 0 | $(1,0,0)$ |
   | 1 | $(-4.625,1.688,-1.125)$ |
   | 2 | $(3.865,-1.095,0.7297)$ |
   | 3 | $(-4.035,1.227,-0.8182)$ |
   | 4 | $(3.991,-1.193,0.7955)$ |
   | 5 | $(-4.002,1.202,-0.8011)$ |
   | 6 | $(3.999,-1.200,0.7997)$ |
   | 7 | $(-4.0,1.200,-0.8001)$ |
   | 8 | $(4.0,-1.200,0.8000)$ |
   | 9 | $(-4.0,1.200,-0.8000)$ |
   | 10 | $(4.0,-1.200,0.8000)$ |

4. （14 分）$A=\begin{bmatrix}1 & 2 & -2\\ 1 & 1 & 1\\ 2 & 2 & 1\end{bmatrix}$，$b=(1,2,3)^T$，用迭代法解方程组 $Ax=b$.

   - (1) 写出 Jacobi 迭代和 Gauss-Seidel 迭代的分量形式.
   - (2) 判断 (1) 中两种方法的收敛性，如果均收敛，说明哪一种方法收敛更快.

5. （12 分）用线性多步法求初值问题 $\left\{\begin{array}{l}y'=f(x,y)\\ y(a)=y_0\end{array}\right.\ (a\le x\le b)$ 的数值解（取等距分割），请构造 $p=1$，$q=2$ 时的显式差分格式，并求出局部截断误差.
