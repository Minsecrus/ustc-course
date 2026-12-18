---
title: "2013 年秋季学期计算方法（B）期末试卷"
---

# 2013 年秋季学期计算方法（B）期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2013-fall-final.pdf) · [⬇️ 下载 PDF（60 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2013-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2013-fall-final/2013-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2013-fall-final-1.jpg) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2013-fall-final-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2013-fall-final-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2013-fall-final-4.jpg) · [🗂️ 原始文件 5](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2013-fall-final-5.jpg)

</div>

说明：计算结果保留 4 位小数。

## 一、（40 分）填空

- (1) （10 分）对下列各数字写出具有 5 位有效数字的近似值，

  $123.467$[2cm]，$0.00123722$[2cm]，$8.000034$[2cm]，

  $9.000024\times 10^3$[2cm]，$4.382000$[2cm]

- (2) （10 分）指出下列各数是几位有效数字，

  $3.0004$[2cm]，$-0.00300$[2cm]，$-9000$[2cm]，

  $9\times 10^3$[2cm]，$2\times 10^{-3}$[2cm]

- (3) （10 分）给出矩阵的 LU 分解，

  $$
  A=\begin{pmatrix} 3 & -1 & 4\\[2pt] -1 & 2 & -2\\[2pt] 2 & -3 & -2\end{pmatrix}
  =\begin{pmatrix} \fillblank & 0 & 0\\[2pt] \fillblank & \fillblank & 0\\[2pt] \fillblank & \fillblank & \fillblank\end{pmatrix}
  \begin{pmatrix} 1 & \fillblank & \fillblank\\[2pt] 0 & 1 & \fillblank\\[2pt] 0 & 0 & 1\end{pmatrix},
  $$

  并计算 $\|A\|_1=$，$\|A\|_\infty=$。

- (4) （6 分）数值积分公式具有 $m$ 阶代数精度是指[8cm]

  [14cm]

  $n+1$ 个点的 Newton-Cotes 积分公式的代数精度至少是[2cm]阶，$n+1$ 个点的 Gauss 积分公式的代数精度为[2cm]。

- (5) （4 分）设 $\{l_i(x)\}_{i=0}^{n}\ (n\geqslant 2)$ 是互不相同节点 $\{x_i\}_{i=0}^{n}$ 上的 Lagrange 插值基函数，则
  $\displaystyle\sum_{i=0}^{n} l_i(x)=$[2cm]，$\displaystyle\sum_{i=0}^{n} x_i l_i(x)=$[2cm]。

## 二、（12 分）

给出函数表

| $x_i$ | 0 | 1 | 2 | 4 |
| --- | --- | --- | --- | --- |
| $f(x_i)$ | 0 | 16 | 46 | 88 |

1. 作出差商表，写出 Newton 插值多项式；
2. 计算 $f(1.5)$ 的近似值；
3. 写出该插值多项式的误差表达式。

## 三、（8 分）

给出下列数据用最小二乘原理求形如 $y=a+bx^2$ 的经验公式。

| $x_i$ | $-0.70$ | $-0.50$ | $0.25$ | $0.75$ |
| --- | --- | --- | --- | --- |
| $f(x_i)$ | 0.20 | 1.10 | 1.50 | 2.25 |

## 四、（10 分）

应用 Newton 迭代法求 $x^k-a=0$ 的根，导出 $a>0$ 时开 $k$ 次根式的迭代格式，并计算 $\sqrt[3]{9}$。（取初值为 2，迭代两步）

## 五、（18 分）

已知 $A=\begin{pmatrix} 2 & \alpha\\ 5\alpha & 2\end{pmatrix}$，

1. 分别写出解线性方程组 $Ax=b$ 的 Jacobi 和 Gauss-Seidel 迭代格式和迭代矩阵；
2. 讨论以上两种迭代格式收敛时，$\alpha$ 的取值范围。

## 六、（12 分）

对常微分方程初值问题：

$$
\begin{cases}
\dfrac{\,\mathrm{d} y}{\,\mathrm{d} x}=f(x,y),\quad a\leqslant x\leqslant b\\[6pt]
y(a)=y_0
\end{cases}
$$

其等价形式为：

$$
y(x_{n+1})=y(x_{n-p})+\int_{x_{n-p} }^{x_{n+1} } f(x,y)\,\mathrm{d} x.
$$

推导对于 $p=3$，$q=2$ 的显式线性多步格式。
