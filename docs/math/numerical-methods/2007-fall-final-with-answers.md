---
title: "2007 年秋季学期计算方法期末试卷及参考解答"
---

# 2007 年秋季学期计算方法期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2007-fall-final) / [答案](/math/numerical-methods/2007-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2007-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2007-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2007-fall-final/2007-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2007-fall-final.pdf)

</div>

说明：计算中保留 4 位小数。

## 一、填空题

1. （6 分）设 $X=(x_1,x_2,x_3)^T$，则如下的三种公式能否成为向量范数，

   $|x_1|+2|x_2|+4|x_3|$ ______ ，$|x_1|+3|x_2+x_1|+2|x_3|$ ______ ，$|x_1|+3|x_2|$ ______ 。

   **【解答】** 是（2 分），是（2 分），否（2 分）

2. （3 分）设 $A$ 为实的对称阵，则 ______ 方法可以求出它的所有特征值。

   **【解答】** jacobi（3 分）

3. （3 分）设 $f(x)=2x^4-6x^2+1$，则 $f[-1,0,2,4,9]=$ ______ 。

   **【解答】** 2（3 分）

4. （3 分）设 $A=\begin{pmatrix} 1 & 2\\ -3 & 3\end{pmatrix}$，则 $\|A\|_1=$ ______ 。

   **【解答】** 5（3 分）

5. （3 分）给出用 Newton 迭代求 $\sqrt[4]{5}$ 的格式 ______ 。

   **【解答】** $\dfrac{3}{4}x_k+\dfrac{5}{4x_k^3}$

6. （6 分）设 $l_0(x)$，$l_1(x)$，$l_2(x)$，$l_3(x)$ 是以互异的 $x_0,x_1,x_2,x_3$ 为节点的 Lagrange 插值基函数，则 $\displaystyle\sum_{j=0}^{3} l_j(x)(x_j+1)^3=$ ______ 。

   **【解答】** $(x+1)^3$（3 分）

7. （6 分）写出以 $(-\alpha,f(-\alpha),f'(-\alpha))$，$(0,f(0),f'(0))$，$(\alpha,f(\alpha),f'(\alpha))$ 为插值点构造的插值多项式的截断误差：

   ______ 。

   **【解答】** $\dfrac{f^{(6)}(\xi)}{6!}(x-\alpha)^2(x)^2(x-\alpha)^2,\ \xi\in[a,c]$（原文如此）（4 分）

## 二、解答题

1. （10 分）设有数据
   $\begin{array}{c|ccc}
   x_i & -1 & 1 & 2\\ \hline
   f(x_i) & 0 & 3 & 2
   \end{array}$，
   求其形如 $a+bx^2$ 的拟合多项式。

   **【解答】** 

   $$
   \begin{pmatrix} 3 & \sum x_i^2\\ \sum x_i^2 & \sum x_i^4\end{pmatrix}
   \begin{pmatrix} a\\ b\end{pmatrix}
   =\begin{pmatrix} \sum y_i\\ \sum x_i^2 y_i\end{pmatrix}
   $$

   $$
   \begin{pmatrix} 3 & 6\\ 6 & 18\end{pmatrix}
   \begin{pmatrix} a\\ b\end{pmatrix}
   =\begin{pmatrix} 5\\ 11\end{pmatrix}\quad\text{（6 分）}
   $$

   $$
   \begin{pmatrix} a\\ b\end{pmatrix}
   =\begin{pmatrix} 9\\ 10\end{pmatrix}\quad\text{（原文如此）（4 分）}
   $$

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

   **【解答】** 

   $$
   \begin{aligned}
   &K_1=0\ \text{（2 分）}\\
   &K_2=0.04207\ \text{（2 分）}\\
   &K_3=0.04213\ \text{（2 分）}\\
   &K_4=0.08437\ \text{（2 分）}\\
   &y(0.1)=1.00421\ \text{（2 分）}
   \end{aligned}
   $$

3. （15 分）用 $LDL^T$ 分解求解下列方程组

   $$
   \begin{cases}
   -6x_1+3x_2+2x_3=-5\\
   3x_1+5x_2+x_3=20\\
   2x_1+x_2+6x_3=1
   \end{cases}
   $$

   **【解答】** 

   $$
   L=\begin{pmatrix} 1 & & \\ -1/2 & 1 & \\ -1/3 & 4/13 & 1\end{pmatrix},\quad
   D=\begin{pmatrix} -6 & & \\ & 13/2 & \\ & & 236/39\end{pmatrix}
   $$

   或

   $$
   L=\begin{pmatrix} 1 & & \\ -0.5 & 1 & \\ -0.3333 & 0.3077 & 1\end{pmatrix},\quad
   D=\begin{pmatrix} -6 & & \\ & 6.5 & \\ & & 6.0513\end{pmatrix}\quad\text{（6 分）}
   $$

   $$
   \begin{cases}
   Ly=b\\
   Dz=y\\
   L^Tx=z
   \end{cases}
   \Longrightarrow
   y=\begin{pmatrix} -5\\ 35/2\\ -236/39\end{pmatrix},\quad
   z=\begin{pmatrix} 5/6\\ 35/13\\ -1\end{pmatrix},\quad
   x=\begin{pmatrix} 2\\ 3\\ -1\end{pmatrix}
   $$

   或

   $$
   y=\begin{pmatrix} -5\\ 17.5\\ -6.0513\end{pmatrix},\quad
   z=\begin{pmatrix} 0.8333\\ 2.6923\\ -1.0\end{pmatrix},\quad
   x=\begin{pmatrix} 2.0\\ 3.0\\ -1.0\end{pmatrix}\quad\text{（9 分）}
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

   **【解答】** 1)（5 分）（原答案未给出迭代格式）

   2)

   $$
   \begin{pmatrix}
   0 & -1/2 & 1/4\\
   0 & 1/10 & -13/20\\
   0 & 3/20 & 1/40
   \end{pmatrix}\quad\text{（5 分）}
   $$

   3) 收敛，对角占优（3 分）

5. （15 分）

   1. （10 分）确定参数 $A$，$B$，$C$ 和 $\alpha$，使得数值积分公式

      $$
      \int_{-2}^{2} f(x)\,dx\approx Af(\alpha)+Bf(0)+Cf(-\alpha)
      $$

      具有尽可能高的代数精度，并求这个代数精度。
   2. （5 分）若 $f(x)$ 足够光滑，求这个数值积分公式的误差

   **【解答】** 1)

   $$
   \begin{cases}
   A+B+C=\int_{-2}^{2}x^0\,dx=4\\[0.5ex]
   A(-\alpha)+C(\alpha)=\int_{-2}^{2}x^1\,dx=0\\[0.5ex]
   A(-\alpha)^2+C(\alpha)^2=\int_{-2}^{2}x^2\,dx=\dfrac{16}{3}\\[0.5ex]
   A(-\alpha)^3+C(\alpha)^3=\int_{-2}^{2}x^3\,dx=0\\[0.5ex]
   A(-\alpha)^4+C(\alpha)^4=\int_{-2}^{2}x^4\,dx=\dfrac{64}{5}
   \end{cases}
   \qquad
   \begin{cases}
   A=\dfrac{10}{9}\\[1ex]
   B=\dfrac{16}{9}\\[1ex]
   C=\dfrac{10}{9}\\[1ex]
   \alpha=\sqrt{\dfrac{12}{5} }
   \end{cases}
   $$

   2)

   $$
   \int_{-2}^{2}\frac{f^{(6)}(\xi)}{6!}(x+\alpha)^2x^2(x-\alpha)^2
   =\frac{1024}{175}\,\frac{f^{(6)}(\xi)}{6!}=\frac{64}{7875}f^{(6)}(\xi)
   $$

6. （5 分）在做 Newton 插值时，已知节点组 $\{x_0,x_1,\cdots,x_n\}$ 和各阶差商
   $\{f(x_0),\allowbreak f[x_0,x_1],\allowbreak f[x_0,x_1,x_2],\allowbreak \cdots,\allowbreak f[x_0,x_1,x_2,\cdots,x_n]\}$；现增加了节点 $(x_{n+1},f(x_{n+1}))$，试给出求差商 $f[x_0,x_1,\cdots,x_n,x_{n+1}]$ 的算法。

   **【解答】** 

   $$
   \begin{aligned}
   f[x_0,x_{n+1}]&=\frac{f(x_0)-f(x_{n+1})}{x_0-x_{n+1} }\\
   f[x_0,x_1,x_{n+1}]&=\frac{f[x_0,x_1]-f[x_0,x_{n+1}]}{x_1-x_{n+1} }\\
   f[x_0,x_1,x_2,x_{n+1}]&=\frac{f[x_0,x_1,x_2]-f[x_0,x_1,x_{n+1}]}{x_2-x_{n+1} }\\
   &\cdots\\
   f[x_0,x_1,\cdots,x_{n+1}]&=\frac{f[x_0,\cdots,x_n]-f[x_0,\cdots,x_{n-1},x_{n+1}]}{x_n-x_{n+1} }
   \end{aligned}
   $$
