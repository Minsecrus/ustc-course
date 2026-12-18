---
title: "2009 年秋季学期计算方法（B）期末试卷"
---

# 2009 年秋季学期计算方法（B）期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2009-fall-final.pdf) · [⬇️ 下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2009-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2009-fall-final/2009-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2009-fall-final-1.jpg) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2009-fall-final-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2009-fall-final-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2009-fall-final-4.jpg)

</div>

说明：计算中保留 4 位小数。

## 一、填空（30 分）

1. （6 分）设 $A=\begin{pmatrix} 5 & -2 & 1\\ 4 & 0 & 5\\ -1 & 5 & 2\end{pmatrix}$，则 $\|A\|_1=$ ______ ，$\|A\|_\infty=$ ______ 。

2. （6 分）$n$ 个积分节点的插值型数值积分公式代数精度至少可以达到 ______ 阶，至多可以达到 ______ 阶。

3. （6 分）已知 $f(0)=0,\ f'(0)=-3,\ f(1)=1,\ f'(1)=9$，则 $f$ 的 3 次 Hermite 插值多项式为 ______ ，截断误差为 ______ 。

4. （6 分）对方阵 $A=\begin{pmatrix} 1 & -2 & 3\\ 2 & -3 & 5\\ -1 & 5 & -4\end{pmatrix}$ 进行 Doolittle 分解（即分解为一单位下三角阵与一上三角阵之积）为： ______ 。

5. （6 分）用规范化幂法求矩阵

   $$
   A=\begin{pmatrix} 0.2558 & 1.4884 & 3.4142\\ -1.2558 & 3.5116 & -0.4142\\ 0.8449 & -2.6899 & 3.8284\end{pmatrix}
   $$

   的模最大特征值，取初值 $x^{(0)}=(1,-1,0)^T$ 迭代 20 步后得 $x^{(20)}=(2.7979,-2.7979,5.5958)^T$，则 $A$ 的按模最大特征值为 ______ ，对应的特征向量为 ______ 。

## 二、解答题（70 分）

1. （12 分）设函数由下表给出，分别用复化梯形和复化 simpson 积分公式计算 $\displaystyle\int_{0.6}^{1.8} f(x)\,\mathrm{d} x$。

   | $x$ | 0.6 | 0.8 | 1.0 | 1.2 | 1.4 | 1.6 | 1.8 |
   | --- | --- | --- | --- | --- | --- | --- | --- |
   | $f(x)$ | 5.7 | 4.6 | 3.5 | 3.7 | 4.9 | 5.2 | 5.5 |

2. （12 分）用牛顿迭代法计算 $\sqrt{1+\sqrt{5} }$，初值取 $2.0000$，迭代 3 步。

3. （10 分）用形如 $\dfrac{1}{y}=a+\dfrac{b}{x}$ 的函数拟合下列数据：

   | $x_i$ | 1.00 | 2.00 | 4.00 | 5.00 |
   | --- | --- | --- | --- | --- |
   | $y_i$ | 0.33 | 0.40 | 0.44 | 0.45 |

4. （12 分）设 $A=\begin{pmatrix} 1 & 2 & 0\\ 1 & -1 & t\\ 0 & t & -1\end{pmatrix}$，$b=\begin{pmatrix} 1\\ 2\\ 3\end{pmatrix}$，用 Gauss-seidel 迭代法解线性方程组 $Ax=b$。写出迭代格式与迭代矩阵，并给出迭代收敛的充要条件。

5. （16 分）给定初值问题
   $\begin{cases} \dfrac{\,\mathrm{d} y}{\,\mathrm{d} x}=xy\\[4pt] y(2.0)=1.0\end{cases}$  $(2.0\le x\le 3.0)$，取等距分割且 $h=0.2$。

   1. 构造 $p=0,\ q=2$ 时的显式 Adam's 公式。
   2. 应用三阶的 Runge-kutta 公式求上述差分格式的必需初值，并用上述 Adam's 公式求微分方程的数值解。

      $$
      \begin{cases}
      y_{n+1}=y_n+\dfrac{h}{6}(k_1+4k_2+k_3)\\[4pt]
      k_1=f(x_n,y_n)\\[2pt]
      k_2=f\Bigl(x_n+\dfrac{1}{2}h,\ y_n+\dfrac{1}{2}hk_1\Bigr)\\[4pt]
      k_3=f(x_n+h,\ y_n-hk_1+2hk_2)
      \end{cases}
      $$

6. （8 分）设 $l_0(x),l_1(x),\cdots,l_n(x)$ 是以 $x_0,x_1,\cdots,x_n$ 为节点的 Lagrange 插值基函数，求 $l_0(x)$ 以 $\{x_0,x_1,\cdots,x_n\}$ 为节点的 Newton 插值表达式。
