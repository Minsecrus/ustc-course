---
title: "2012 年春季学期计算方法（B）期末试卷（第一套）及参考解答"
---

# 2012 年春季学期计算方法（B）期末试卷（第一套）及参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2012-spring-final-1) / [答案](/math/numerical-methods/2012-spring-final-1-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2012-spring-final-1-with-answers.pdf) · [⬇️ 下载 PDF（85 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2012-spring-final-1-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2012-spring-final-1/2012-spring-final-1.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-4.jpg) · [🗂️ 原始文件 5](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-5.jpg) · [🗂️ 原始文件 6](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-6.jpg)

</div>

说明：计算结果保留 4 位小数。

## 一、填空

- (1) （6 分）准确值 $x^*=0.715251828\cdots\cdots$，保留四位有效数字所得的近似值为，相对误差为.

  **【解答】** （说明：本卷解答转录自原卷照片上考生的手写作答，并非官方答案；部分题目未作答或未写完，按原样转录。）

  近似值为 $0.7153$；相对误差为 $6.73497\times10^{-5}$.

- (2) （6 分）设 $A=\begin{pmatrix}-3 & 2 & -1\\ 4 & -1 & 1\\ 0 & 5 & -3\end{pmatrix}$，则 $\|A\|_1=\blank[1.2cm]$，$\|A\|_\infty=\blank[1.2cm]$.

  **【解答】** $\|A\|_1=8$（空内原字有涂改，上方另写 $8$），$\|A\|_\infty=8$.

- (3) （6 分）$n$ 个积分节点的数值积分公式，最高能达到[1.2cm]阶代数精度，达到时称

  **【解答】** $2n-1$；Gauss-Legendre 积分.

- (4) （6 分）解方程 $x^3+x-1=0$，用 Newton 迭代法格式为[4.5cm]；用弦截法格式为[4.5cm].

  **【解答】** Newton 迭代法格式（分子处有涂改后重写）：

  $$
  x_{n+1}=x_n-\frac{x_n^3+x_n-1}{3x_n^2+1};
  $$

  弦截法格式：

  $$
  x_{n+1}=x_n-\frac{x_n^3+x_n-1}{x_n^3+x_n-x_{n-1}^3-x_{n-1} }\cdot(x_n-x_{n-1}).
  $$

- (5) （6 分）给出矩阵的 LU 分解。

  $$
  A=\begin{pmatrix}-2 & 2 & -4\\ 2 & -1 & 1\\ -1 & 2 & -3\end{pmatrix}
  =\begin{pmatrix}1 & 0 & 0\\ \blank[0.8cm] & 1 & 0\\ \blank[0.8cm] & \blank[0.8cm] & 1\end{pmatrix}
  \begin{pmatrix}\blank[0.8cm] & \blank[0.8cm] & \blank[0.8cm]\\ 0 & \blank[0.8cm] & \blank[0.8cm]\\ 0 & 0 & \blank[0.8cm]\end{pmatrix}.
  $$

  **【解答】** 原卷仅在 $U$ 的第 1 行第 1 列填写了 $-2$，其余各空未填。

- (6) （6 分）Gauss 顺序消元法能进行的条件为[4.5cm]，解 $n$ 阶线性方程组的计算量大约为[1.2cm].

  **【解答】** $a_{ii}^{(k)}\neq 0$；$O(n^3)$.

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

   **【解答】** 原卷仅写出如下式子，未写完：

   $$
   \begin{pmatrix}1 & 1\\ 1 & 2\\ 1 & 3\\ 1 & 4\end{pmatrix}
   \begin{pmatrix}a\\ b\end{pmatrix}
   =\left(\begin{array}{c}2.96\\ \phantom{0}\\ \phantom{0}\\ \phantom{0}\end{array}\right.
   $$

   （系数矩阵第 1 行第 2 列原写 $4$，划去后改为 $1$；右端只写了左括号和 $2.96$。）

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

   **【解答】** 奇偶分别收敛于相反的向量。

   按模最大的特征值只有一个，为负实数。

   特征向量

   $$
   (4.0,\ -1.200,\ 0.8000)
   $$

   $$
   \lambda_1=4.0
   $$

   $$
   \lambda_1\approx\|x^{(k)}\|_\infty
   $$

4. （14 分）$A=\begin{bmatrix}1 & 2 & -2\\ 1 & 1 & 1\\ 2 & 2 & 1\end{bmatrix}$，$b=(1,2,3)^T$，用迭代法解方程组 $Ax=b$.

   - (1) 写出 Jacobi 迭代和 Gauss-Seidel 迭代的分量形式.
   - (2) 判断 (1) 中两种方法的收敛性，如果均收敛，说明哪一种方法收敛更快.

   **【解答】** （原卷只写了 Jacobi 迭代部分，且未写完；Gauss-Seidel 迭代未作答。）

   $$
   \begin{aligned}
   x_1+2x_2-2x_3&=1\\
   x_1+x_2+x_3&=2\\
   2x_1+x_2+x_3&=3\quad\text{（原文如此）}
   \end{aligned}
   $$

   Jacobi：

   $$
   \begin{aligned}
   x_1^{(k+1)}&=-2x_2^{(k)}+2x_3^{(k)}+1\\
   x_2^{(k+1)}&=-x_1^{(k)}-x_3^{(k)}+2\\
   x_3^{(k+1)}&=-2x_1^{(k)}-x_2^{(k)}+3
   \end{aligned}
   $$

   $R=I-D^{-1}A$，

   $$
   R=\begin{pmatrix}0 & -2 & 2\\ -1 & 0 & -1\\ -2 & -2 & 0\end{pmatrix},\qquad S=-\ \text{（未写完）}
   $$

   $$
   \begin{aligned}
   \begin{vmatrix}\lambda & 2 & -2\\ 1 & \lambda & 1\\ 2 & 2 & \lambda\end{vmatrix}
   &=\lambda\begin{vmatrix}\lambda & 1\\ 2 & \lambda\end{vmatrix}
   -2\begin{vmatrix}1 & 1\\ 2 & \lambda\end{vmatrix}
   -2\begin{vmatrix}1 & \lambda\\ 2 & 2\end{vmatrix}\\
   &=\lambda^3-2\lambda-2\lambda+\cancel{4}-\cancel{4}+4\lambda\\
   &=\lambda^3,\qquad \lambda=0,\quad \rho\ \text{（未写完）}
   \end{aligned}
   $$

5. （12 分）用线性多步法求初值问题 $\left\{\begin{array}{l}y'=f(x,y)\\ y(a)=y_0\end{array}\right.\ (a\le x\le b)$ 的数值解（取等距分割），请构造 $p=1$，$q=2$ 时的显式差分格式，并求出局部截断误差.

   **【解答】** （原卷作答未完成，按原样转录。）

   $$
   y_{n+1}=y_{n-p}+\int_{x_{n-p} }^{x_{n+1} }f(x,y)\,\mathrm{d} x
   $$

   积分节点 $\{x_n,\ x_{n-1},\ x_{n-2}\}$，

   $$
   \int_{x_{n-1} }^{x_{n+1} }f(x,y)\,\mathrm{d} x
   $$

   $$
   l_0(x)=\frac{(x-x_{n-1})(x-x_{n-2})}{(x_n-x_{n-1})(x_n-x_{n-2})}=\frac{(x-x_{n-1})(x-x_{n-2})}{2h^2}
   $$

   （旁注：Simpson 公式；另写 $y_{n+1}=y_{n-1}+$，有涂改，未写完。）

   $$
   \begin{aligned}
   \int_{x_{n-1} }^{x_{n+1} }l_0(x)\,\mathrm{d} x
   &=\int_{x_{n-1} }^{x_{n+1} }\frac{(x-x_{n-1})(x-x_{n-2})}{2h^2}\,\mathrm{d} x
   \qquad\left(\frac{x-x_{n-1} }{4h^2}\,\mathrm{d}(x-x_{n-2})^2\right)\\
   &=\left.\frac{(x-x_{n-1})(x-x_{n-2})^2}{4h^2}\right|_{x_{n-1} }^{x_{n+1} }
   -\int_{x_{n-1} }^{x_{n+1} }\frac{(x-x_{n-2})^2}{4h^2}\,\mathrm{d} x\\
   &=\left(\frac{2h\cdot(3h)^2}{4h^2}-0\right)-\frac{1}{12h^2}\left[(3h)^3-h^3\right]\\
   &=\frac{9}{2}h-\frac{13}{6}h\\
   &=\frac{14}{6}\qquad\boxed{\frac{7}{3}h}\ \text{（原卷圈出）}
   \end{aligned}
   $$

   （页边草算：$26$，$\frac{26}{12}$，$\frac{13}{6}$，$27-13$；下方另写 $-\frac{2}{3}h$。）

   $$
   T_n(x)=f'\ \text{（未写完）}
   $$
