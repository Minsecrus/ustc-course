---
title: "2012 年春季学期计算方法（B）期末试卷（第二套）"
---

# 2012 年春季学期计算方法（B）期末试卷（第二套）

<div class="exam-links">

阅读：**试题** / [答案](/math/numerical-methods/2012-spring-final-2-answers) / [试题+答案](/math/numerical-methods/2012-spring-final-2-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2012-spring-final-2.pdf) · [⬇️ 下载 PDF（64 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2012-spring-final-2.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2012-spring-final-2/2012-spring-final-2.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-1.jpg) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-4.jpg) · [🗂️ 原始文件 5](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-5.jpg) · [🗂️ 原始文件 6](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-6.jpg) · [🗂️ 原始文件 7](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-7.jpg) · [🗂️ 原始文件 8](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-8.jpg)

</div>

说明：计算结果保留 4 位小数。

## 一、填空

- (1) （6 分）$3.1415$ 作为 $\pi$ 的近似值有[1.2cm]位有效数字，相对误差限为。

- (2) （6 分）设 $A=\begin{pmatrix}1 & -1 & 2\\ 6 & -5 & 6\\ -8 & 7 & 9\end{pmatrix}$，则 $\|A\|_1=\blank[1.2cm]$，$\|A\|_\infty=\blank[1.2cm]$.

- (3) （3 分）$f[x_0,x_1,\cdots,x_n]$ 为 $f$ 关于节点 $x_0,x_1,\cdots,x_n$ 的 $n$ 阶差商，将 $f[x_0,x_1,\cdots,x_n]$ 表示为 $f(x_i)\ (0\le i\le n)$ 的组合为[4cm]。

- (4) （3 分）设 $f(x)$ 足够光滑，则求 $\int_a^b f(x)\,dx$ 的数值积分公式 $(b-a)f(b)$ 的误差为[3cm]。

- (5) （3 分）用复化梯形公式计算某积分，区间等分为 $n$ 份时，得到的值为 $0.3214$；区间等分为 $2n$ 时，得到的值为 $0.3228$，则区间等分为 $2n$ 份时，用复化 Simpson 积分得到的值为。

- (6) （6 分）给出矩阵的 LU 分解。

  $$
  A=\begin{pmatrix}3 & -1 & 1\\ 6 & 0 & 6\\ -3 & 7 & 13\end{pmatrix}
  =\begin{pmatrix}1 & 0 & 0\\ \blank[0.8cm] & 1 & 0\\ \blank[0.8cm] & \blank[0.8cm] & 1\end{pmatrix}
  \begin{pmatrix}\blank[0.8cm] & \blank[0.8cm] & \blank[0.8cm]\\ 0 & \blank[0.8cm] & \blank[0.8cm]\\ 0 & 0 & \blank[0.8cm]\end{pmatrix}.
  $$

- (7) （6 分）用规范化的幂法求 $n$ 阶矩阵 $A$ 模最大特征值时，若迭代序列体现的规律为奇偶项分别收敛到 $a=(a_1,a_2,\cdots,a_n)^T$ 和 $(-a_1,-a_2,\cdots,-a_n)^T$，则 $A$ 的模最大特征值为[2.5cm]，相应的特征向量为[2.5cm]。

## 二、解答题

1. （10 分）设 $f(x)=x^5+x-1$，试构造满足 $h(0)=f(0)$，$h'(0)=f'(0)$，$h(1)=f(1)$，$h'(1)=f'(1)$ 的二重密切 Hermite 插值多项式 $h(x)$，并给出插值误差。

2. （12 分）下表为函数 $f$ 在一些节点上的值。分别用复化梯形和复化 simpson 积分计算 $\int_{1.0}^{2.2}f(x)\,dx$.

   | $x$ | 1.0 | 1.2 | 1.4 | 1.6 | 1.8 | 2.0 | 2.2 |
   | --- | --- | --- | --- | --- | --- | --- | --- |
   | $f(x)$ | 2.00 | 2.44 | 2.96 | 3.56 | 4.24 | 5.00 | 5.84 |

3. （10 分）设有数据

   | $x_i$ | 0 | 4 | 9 | 25 |
   | --- | --- | --- | --- | --- |
   | $f(x_i)$ | 1 | 3 | 4 | 6 |

   ，
   求其 $a+b\sqrt{x}$ 形式的拟合函数。

4. （12 分）

   - (1) 简要叙述用迭代法求解非线性方程的基本思想与步骤.
   - (2) 用最常用的一种迭代法——Newton 迭代法，取初值 $x_0=1.2$，求方程 $x^4-x-1=0$ 在 $1.2$ 附近的解，计算 $x_1,x_2$.

5. （13 分）已知方程

   $$
   \begin{cases}
   5x_1-x_2-3x_3=10\\
   -x_1+6x_2-2x_3=20\\
   x_1+2x_2+4x_3=30
   \end{cases}
   $$

   - (1) 用 Gauss-Seidel 迭代法求解，写出迭代格式的分量形式.
   - (2) 写出迭代矩阵并分析收敛性.
   - (3) 试构造一种不同于 Jacobi 迭代，Gauss-seidel 迭代和松弛迭代的迭代方法求解上述线性方程组，并写出迭代矩阵。

6. （10 分）

   - (1) 简要叙述何为常微分方程的数值解，求数值解的步骤，并试给出三种数值方法.
   - (2) 用如下的 4 阶 Runge-Kutta 公式求解初值问题
     $\begin{cases}\dfrac{dy}{dx}=x^2y\\ y(1)=1.0\end{cases}\ (1\le x\le 2)$ 的数值解.

     $$
     \begin{cases}
     y_{n+1}=y_n+\dfrac{h}{6}(k_1+2k_2+2k_3+k_4)\\[1mm]
     k_1=f(x_n,y_n)\\
     k_2=f\bigl(x_n+\tfrac{1}{2}h,\ y_n+\tfrac{1}{2}hk_1\bigr)\\
     k_3=f\bigl(x_n+\tfrac{1}{2}h,\ y_n+\tfrac{1}{2}hk_2\bigr)\\
     k_4=f(x_n+h,\ y_n+hk_3)
     \end{cases}
     $$

     取 $h=0.1$，计算 $y(1.1)$ 的近似值。
