---
title: "2007 年秋季学期计算方法期末试卷"
---

# 2007 年秋季学期计算方法期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/numerical-methods/2007-fall-final-answers) / [试题+答案](/math/numerical-methods/2007-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2007-fall-final.pdf) · [⬇️ 下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2007-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2007-fall-final/2007-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2007-fall-final.pdf)

</div>

说明：计算中保留 4 位小数。

## 一、填空题

1. （6 分）设 $X=(x_1,x_2,x_3)^T$，则如下的三种公式能否成为向量范数，

   $|x_1|+2|x_2|+4|x_3|$ ______ ，$|x_1|+3|x_2+x_1|+2|x_3|$ ______ ，$|x_1|+3|x_2|$ ______ 。

2. （3 分）设 $A$ 为实的对称阵，则 ______ 方法可以求出它的所有特征值。

3. （3 分）设 $f(x)=2x^4-6x^2+1$，则 $f[-1,0,2,4,9]=$ ______ 。

4. （3 分）设 $A=\begin{pmatrix} 1 & 2\\ -3 & 3\end{pmatrix}$，则 $\|A\|_1=$ ______ 。

5. （3 分）给出用 Newton 迭代求 $\sqrt[4]{5}$ 的格式 ______ 。

6. （6 分）设 $l_0(x)$，$l_1(x)$，$l_2(x)$，$l_3(x)$ 是以互异的 $x_0,x_1,x_2,x_3$ 为节点的 Lagrange 插值基函数，则 $\displaystyle\sum_{j=0}^{3} l_j(x)(x_j+1)^3=$ ______ 。

7. （6 分）写出以 $(-\alpha,f(-\alpha),f'(-\alpha))$，$(0,f(0),f'(0))$，$(\alpha,f(\alpha),f'(\alpha))$ 为插值点构造的插值多项式的截断误差：

   ______ 。

## 二、解答题

1. （10 分）设有数据
   $\begin{array}{c|ccc}
   x_i & -1 & 1 & 2\\ \hline
   f(x_i) & 0 & 3 & 2
   \end{array}$，
   求其形如 $a+bx^2$ 的拟合多项式。

2. （10 分）考虑常微分方程初值问题
   $\begin{cases}
   y'=x^2\sin y\,,\ 0\leqslant x\leqslant 1\\
   y(0)=1
   \end{cases}$
   用 4 阶经典的 Runge-Kutta 公式求 $y(0.1)$ 的近似，取步长 $h=0.1$

   $$
   \begin{cases}
   y_{n+1}=y_n+\dfrac{h}{6}\left(K_1+2K_2+2K_3+K_4\right)\\[1ex]
   K_1=f(x_n,y_n)\\[1ex]
   K_2=f(x_n+\dfrac{1}{2}h,\ y_n+\frac{1}{2}hK_1)\\[1ex]
   K_3=f(x_n+\dfrac{1}{2}h,\ y_n+\frac{1}{2}hK_2)\\[1ex]
   K_4=f(x_n+h,\ y_n+hK_3)
   \end{cases}
   $$

3. （15 分）用 $LDL^T$ 分解求解下列方程组

   $$
   \begin{cases}
   -6x_1+3x_2+2x_3=-5\\
   3x_1+5x_2+x_3=20\\
   2x_1+x_2+6x_3=1
   \end{cases}
   $$

4. （15 分）用 Gauss-Seidel 方法求解下列方程组

   $$
   \begin{cases}
   4x_1+2x_2-x_3=5\\
   x_1+5x_2+3x_3=-4\\
   2x_1+x_2+6x_3=2
   \end{cases}
   $$

   1) 写出迭代格式，2) 求迭代矩阵；3) 讨论迭代矩阵是否收敛？

5. （15 分）

   1. （10 分）确定参数 $A$，$B$，$C$ 和 $\alpha$，使得数值积分公式

      $$
      \int_{-2}^{2} f(x)\,dx\approx Af(\alpha)+Bf(0)+Cf(-\alpha)
      $$

      具有尽可能高的代数精度，并求这个代数精度。
   2. （5 分）若 $f(x)$ 足够光滑，求这个数值积分公式的误差

6. （5 分）在做 Newton 插值时，已知节点组 $\{x_0,x_1,\cdots,x_n\}$ 和各阶差商
   $\{f(x_0),\allowbreak f[x_0,x_1],\allowbreak f[x_0,x_1,x_2],\allowbreak \cdots,\allowbreak f[x_0,x_1,x_2,\cdots,x_n]\}$；现增加了节点 $(x_{n+1},f(x_{n+1}))$，试给出求差商 $f[x_0,x_1,\cdots,x_n,x_{n+1}]$ 的算法。
