---
title: "2007 年秋季学期计算方法期末试卷参考解答"
---

# 2007 年秋季学期计算方法期末试卷参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2007-fall-final) / **答案** / [试题+答案](/math/numerical-methods/2007-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2007-fall-final-answers.pdf) · [⬇️ 下载 PDF（41 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2007-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2007-fall-final/2007-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2007-fall-final.pdf)

</div>

说明：计算中保留 4 位小数。

## 一、填空题

1. 是（2 分），是（2 分），否（2 分）

2. jacobi（3 分）

3. 2（3 分）

4. 5（3 分）

5. $\dfrac{3}{4}x_k+\dfrac{5}{4x_k^3}$

6. $(x+1)^3$（3 分）

7. $\dfrac{f^{(6)}(\xi)}{6!}(x-\alpha)^2(x)^2(x-\alpha)^2,\ \xi\in[a,c]$（原文如此）（4 分）

## 二、解答题

1. 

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

2. 

   $$
   \begin{aligned}
   &K_1=0\ \text{（2 分）}\\
   &K_2=0.04207\ \text{（2 分）}\\
   &K_3=0.04213\ \text{（2 分）}\\
   &K_4=0.08437\ \text{（2 分）}\\
   &y(0.1)=1.00421\ \text{（2 分）}
   \end{aligned}
   $$

3. 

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

4. 1)（5 分）（原答案未给出迭代格式）

   2)

   $$
   \begin{pmatrix}
   0 & -1/2 & 1/4\\
   0 & 1/10 & -13/20\\
   0 & 3/20 & 1/40
   \end{pmatrix}\quad\text{（5 分）}
   $$

   3) 收敛，对角占优（3 分）

5. 1)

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

6. 

   $$
   \begin{aligned}
   f[x_0,x_{n+1}]&=\frac{f(x_0)-f(x_{n+1})}{x_0-x_{n+1} }\\
   f[x_0,x_1,x_{n+1}]&=\frac{f[x_0,x_1]-f[x_0,x_{n+1}]}{x_1-x_{n+1} }\\
   f[x_0,x_1,x_2,x_{n+1}]&=\frac{f[x_0,x_1,x_2]-f[x_0,x_1,x_{n+1}]}{x_2-x_{n+1} }\\
   &\cdots\\
   f[x_0,x_1,\cdots,x_{n+1}]&=\frac{f[x_0,\cdots,x_n]-f[x_0,\cdots,x_{n-1},x_{n+1}]}{x_n-x_{n+1} }
   \end{aligned}
   $$
