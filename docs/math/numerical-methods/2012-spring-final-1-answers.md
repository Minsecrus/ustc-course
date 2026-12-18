---
title: "2012 年春季学期计算方法（B）期末试卷（第一套）参考解答"
---

# 2012 年春季学期计算方法（B）期末试卷（第一套）参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2012-spring-final-1) / **答案** / [试题+答案](/math/numerical-methods/2012-spring-final-1-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2012-spring-final-1-answers.pdf) · [⬇️ 下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2012-spring-final-1-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2012-spring-final-1/2012-spring-final-1.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-4.jpg) · [🗂️ 原始文件 5](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-5.jpg) · [🗂️ 原始文件 6](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-1-6.jpg)

</div>

说明：计算结果保留 4 位小数。

## 一、填空

- (1) （说明：本卷解答转录自原卷照片上考生的手写作答，并非官方答案；部分题目未作答或未写完，按原样转录。）

  近似值为 $0.7153$；相对误差为 $6.73497\times10^{-5}$.

- (2) $\|A\|_1=8$（空内原字有涂改，上方另写 $8$），$\|A\|_\infty=8$.

- (3) $2n-1$；Gauss-Legendre 积分.

- (4) Newton 迭代法格式（分子处有涂改后重写）：

  $$
  x_{n+1}=x_n-\frac{x_n^3+x_n-1}{3x_n^2+1};
  $$

  弦截法格式：

  $$
  x_{n+1}=x_n-\frac{x_n^3+x_n-1}{x_n^3+x_n-x_{n-1}^3-x_{n-1} }\cdot(x_n-x_{n-1}).
  $$

- (5) 原卷仅在 $U$ 的第 1 行第 1 列填写了 $-2$，其余各空未填。

- (6) $a_{ii}^{(k)}\neq 0$；$O(n^3)$.

- (7)

## 二、解答题

1.
2. 原卷仅写出如下式子，未写完：

   $$
   \begin{pmatrix}1 & 1\\ 1 & 2\\ 1 & 3\\ 1 & 4\end{pmatrix}
   \begin{pmatrix}a\\ b\end{pmatrix}
   =\left(\begin{array}{c}2.96\\ \phantom{0}\\ \phantom{0}\\ \phantom{0}\end{array}\right.
   $$

   （系数矩阵第 1 行第 2 列原写 $4$，划去后改为 $1$；右端只写了左括号和 $2.96$。）

3. 奇偶分别收敛于相反的向量。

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

4. （原卷只写了 Jacobi 迭代部分，且未写完；Gauss-Seidel 迭代未作答。）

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

5. （原卷作答未完成，按原样转录。）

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
