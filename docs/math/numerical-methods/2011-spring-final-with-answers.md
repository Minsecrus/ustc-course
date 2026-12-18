---
title: "2011 年春季学期计算方法期末试卷及参考解答"
---

# 2011 年春季学期计算方法期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2011-spring-final) / [答案](/math/numerical-methods/2011-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2011-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（65 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2011-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2011-spring-final/2011-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-spring-final-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-spring-final-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-spring-final-4.jpg) · [🗂️ 原始文件 5](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-spring-final-5.jpg) · [🗂️ 原始文件 6](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-spring-final-6.jpg) · [🗂️ 原始文件 7](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2011-spring-final-7.jpg)

</div>

说明：计算结果保留 4 位小数。

## 一、填空题

1. （6 分）设 $f(x)=2x^7+x^3+1$，则 $f[2^0,2^1]=\blank$，$f[2^0,2^1,\cdots,2^7]=\blank$，$f[2^0,2^1,\cdots,2^8]=\blank$；

   **【解答】** （第一空原答案空缺），2，0

2. （6 分）设 $A=\begin{pmatrix} 1 & 2\\ -1 & 2\end{pmatrix}$，则 $\|A\|_1=\blank$，$\|A\|_\infty=\blank$，$\rho(A)=\blank$。

   **【解答】** 4，3，（第三空原答案空缺）

3. （6 分）做 Dolittle 分解

   $$
   \begin{pmatrix} 3 & 0 & 2\\ 0 & 2 & 1\\ -2 & 1 & 2\end{pmatrix}
   =\begin{pmatrix} 1 & 0 & 0\\ \sblank & 1 & 0\\ \sblank & \sblank & 1\end{pmatrix}
   \begin{pmatrix} \sblank & \sblank & \sblank\\ 0 & \sblank & \sblank\\ 0 & 0 & \sblank\end{pmatrix}
   $$

## 二、解答题

1. （10 分）试对如下数据作出 $y(x)=ax^3+b$ 形式的拟合函数：

   | $x_i$ | 1.0 | 2.0 | 3.0 | 4.0 |
   | --- | --- | --- | --- | --- |
   | $y_i$ | 2.0 | 4.0 | 3.2 | 5.0 |

   **【解答】** 

   $$
   \begin{pmatrix} 4890 & 100\\ 100 & 4\end{pmatrix}
   \begin{pmatrix} a\\ b\end{pmatrix}
   =\begin{pmatrix} 440.4\\ 14.2\end{pmatrix}
   $$

   $$
   \begin{pmatrix} 0.0357\\ 2.6567\end{pmatrix}
   $$

2. （10 分）设 $f(x)=x^5+x+1$，试构造一个最低阶的插值多项式 $q(x)$ 满足条件

   $$
   q(-1)=f(-1),\quad q(0)=f(0),\quad q(1)=f(1),\quad q'(0)=f'(0),
   $$

   并写出误差表达式。

3. （12 分）用幂法求矩阵 $A=\begin{pmatrix} 9 & -29 & 13\\ -2 & 6 & -2\\ -10 & 34 & -14\end{pmatrix}$ 的特征值，以某初值开始，若干步后，得到如下结果，试分析矩阵 $A$ 的按模最大特征值和相应的特征向量。

   | $k$ | $X_k$ |
   | --- | --- |
   | $\cdot\cdot$ | $\cdots$ |
   | 6 | $(-12.8014,\ 6.9905,\ 19.7919)$ |
   | 7 | $(-60.6427,\ 27.962,\ 88.6047)$ |
   | 8 | $(-204.8219,\ 111.8481,\ 316.6699)$ |
   | 9 | $(-970.2823,\ 447.3923,\ 1417.6747)$ |
   | 10 | $(-3277.1495,\ 1789.5697,\ 5066.7192)$ |

   **【解答】** 4，$-4$，（原答案仅此，其后空缺）

4. （14 分）用牛顿迭代求如下的非线性方程组的根，要求误差 $\epsilon<10^{-5}$，取初值为 $(2.006,-2.003)^T$，

   $$
   \begin{cases}
   x^2+y^3+2x=0\\
   x^3+y^2+5y=2
   \end{cases}
   $$

   **【解答】** 

   $$
   \begin{pmatrix} 6.012 & 12.036\\ 12.0721 & 0.994\end{pmatrix},\quad
   \begin{pmatrix} 0\\ 0.0692\end{pmatrix},\quad (2,-2)
   $$

   $$
   \begin{pmatrix} 6.0 & 12.0\\ 12.0 & 1.\end{pmatrix},\quad
   \begin{pmatrix} 0\\ 0.0\end{pmatrix},\quad (2,-2)
   $$

5. （18 分）

   - (1) 讨论用 Jacobi 迭代和 Gauss-Seidel 迭代解 $Ax=b$ 时的收敛性，如果收敛，比较那种方法收敛较快，其中
     $A=\begin{pmatrix} 3 & 0 & 2\\ 0 & 2 & 1\\ -2 & 1 & 2\end{pmatrix}$；
   - (2) 用 Gauss-Seidel 迭代解方程组

     $$
     \begin{cases}
     2x_1-x_2+x_3=-5\\
     x_1+5x_2-x_3=5\\
     x_1-x_2+10x_3=10
     \end{cases}
     $$

     取初值为 $x^{(0)}=(1,1,1)^T$，迭代 2 步。

6. （18 分）对于常微分方程初值问题：

   $$
   \begin{cases}
   \dfrac{dy}{dx}=f(x,y),\ a\leqslant x\leqslant b\\[4pt]
   y(a)=y_0
   \end{cases}
   $$

   其等价形式为：$y(x_{n+1})=y(x_{n-p})+\int_{x_{n-p} }^{x_{n+1} } f(x,y)\,dx$。

   - (1) 对于下列情形，分别推导出该常微分方程的线性多步法格式，

     - (A) $p=0$，积分点取 $x_n,x_{n-1}$；
     - (B) $p=1$，积分点取 $x_{n+1},x_n,x_{n-1}$；

   - (2) 分析 (1) 中格式 (A) 的局部截断误差；
   - (3) 试构造该常微分方程的一种预估－校正格式。
