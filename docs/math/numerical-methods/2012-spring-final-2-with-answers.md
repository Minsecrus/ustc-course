---
title: "2012 年春季学期计算方法（B）期末试卷（第二套）及参考解答"
---

# 2012 年春季学期计算方法（B）期末试卷（第二套）及参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2012-spring-final-2) / [答案](/math/numerical-methods/2012-spring-final-2-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2012-spring-final-2-with-answers.pdf) · [⬇️ 下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2012-spring-final-2-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2012-spring-final-2/2012-spring-final-2.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-1.jpg) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-3.jpg) · [🗂️ 原始文件 4](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-4.jpg) · [🗂️ 原始文件 5](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-5.jpg) · [🗂️ 原始文件 6](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-6.jpg) · [🗂️ 原始文件 7](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-7.jpg) · [🗂️ 原始文件 8](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2012-spring-final-2-8.jpg)

</div>

说明：计算结果保留 4 位小数。

## 一、填空

- (1) （6 分）$3.1415$ 作为 $\pi$ 的近似值有[1.2cm]位有效数字，相对误差限为。

  **【解答】** $4$ 位（3 分），$>2.9494\cdot10^{-5}$（3 分）

- (2) （6 分）设 $A=\begin{pmatrix}1 & -1 & 2\\ 6 & -5 & 6\\ -8 & 7 & 9\end{pmatrix}$，则 $\|A\|_1=\blank[1.2cm]$，$\|A\|_\infty=\blank[1.2cm]$.

  **【解答】** $17$（3 分），$24$（3 分）

- (3) （3 分）$f[x_0,x_1,\cdots,x_n]$ 为 $f$ 关于节点 $x_0,x_1,\cdots,x_n$ 的 $n$ 阶差商，将 $f[x_0,x_1,\cdots,x_n]$ 表示为 $f(x_i)\ (0\le i\le n)$ 的组合为[4cm]。

  **【解答】** 

  $$
  \sum_{0\le i\le n}\frac{f(x_i)}{\prod\limits_{j\neq i}(x_i-x_j)}
  $$

- (4) （3 分）设 $f(x)$ 足够光滑，则求 $\int_a^b f(x)\,dx$ 的数值积分公式 $(b-a)f(b)$ 的误差为[3cm]。

  **【解答】** $-\dfrac{1}{2}(b-a)^2f'(\xi),\ \xi\in[a,b]$（3 分）

- (5) （3 分）用复化梯形公式计算某积分，区间等分为 $n$ 份时，得到的值为 $0.3214$；区间等分为 $2n$ 时，得到的值为 $0.3228$，则区间等分为 $2n$ 份时，用复化 Simpson 积分得到的值为。

  **【解答】** $0.3233$（3 分）

- (6) （6 分）给出矩阵的 LU 分解。

  $$
  A=\begin{pmatrix}3 & -1 & 1\\ 6 & 0 & 6\\ -3 & 7 & 13\end{pmatrix}
  =\begin{pmatrix}1 & 0 & 0\\ \blank[0.8cm] & 1 & 0\\ \blank[0.8cm] & \blank[0.8cm] & 1\end{pmatrix}
  \begin{pmatrix}\blank[0.8cm] & \blank[0.8cm] & \blank[0.8cm]\\ 0 & \blank[0.8cm] & \blank[0.8cm]\\ 0 & 0 & \blank[0.8cm]\end{pmatrix}.
  $$

  **【解答】** 

  $$
  A=\begin{pmatrix}1 & 0 & 0\\ 2 & 1 & 0\\ -1 & 3 & 1\end{pmatrix}
  \begin{pmatrix}3 & -1 & 1\\ 0 & 2 & 4\\ 0 & 0 & 2\end{pmatrix}
  $$

- (7) （6 分）用规范化的幂法求 $n$ 阶矩阵 $A$ 模最大特征值时，若迭代序列体现的规律为奇偶项分别收敛到 $a=(a_1,a_2,\cdots,a_n)^T$ 和 $(-a_1,-a_2,\cdots,-a_n)^T$，则 $A$ 的模最大特征值为[2.5cm]，相应的特征向量为[2.5cm]。

  **【解答】** $\|A\cdot a\|_\infty$（3 分），$a$（3 分）

## 二、解答题

1. （10 分）设 $f(x)=x^5+x-1$，试构造满足 $h(0)=f(0)$，$h'(0)=f'(0)$，$h(1)=f(1)$，$h'(1)=f'(1)$ 的二重密切 Hermite 插值多项式 $h(x)$，并给出插值误差。

   **【解答】** 解：法一：差商表为：

   1.2

   | $x_i$ | $f(x_i)$ | 一阶差商 | 二阶差商 | 三阶差商 |
   | --- | --- | --- | --- | --- |
   | $0$ | $-1$ |  |  |  |
   | $0$ | $-1$ | $1$ |  |  |
   | $1$ | $1$ | $2$ | $1$ |  |
   | $1$ | $1$ | $6$ | $4$ | $3$ |

   （8 分）

   故所求插值多项式为

   $$
   h(x)=-1+x+x^2+3\cdot x^2\cdot(x-1)=3x^3-2x^2+x-1.
   $$

   法二：基函数法

   $$
   \begin{cases}p_0(0)=1\\ p_0'(0)=0\\ p_0(1)=0\\ p_0'(1)=0\end{cases},\quad
   \begin{cases}p_1(0)=0\\ p_1'(0)=1\\ p_1(1)=0\\ p_1'(1)=0\end{cases},\quad
   \begin{cases}q_0(0)=0\\ q_0'(0)=0\\ q_0(1)=1\\ q_0'(1)=0\end{cases},\quad
   \begin{cases}q_1(0)=0\\ q_1'(0)=0\\ q_1(1)=0\\ q_1'(1)=1\end{cases}
   $$

   可解得：

   $$
   p_0(x)=(x-1)^2(2x+1),\quad p_1(x)=x(x-1)^2,\quad q_0(x)=-x^2(2x-3),\quad q_1(x)=x^2(x-1).
   $$

   故所求为：

   $$
   h(x)=h(0)p_0(x)+h'(0)p_1(x)+h(1)q_0(x)+h'(1)q_1(x)=3x^3-2x^2+x-1.
   $$

   误差为：$5\xi(x)\cdot x^2(x-1)^2,\ \xi\in[0,1]$.（2 分）

2. （12 分）下表为函数 $f$ 在一些节点上的值。分别用复化梯形和复化 simpson 积分计算 $\int_{1.0}^{2.2}f(x)\,dx$.

   | $x$ | 1.0 | 1.2 | 1.4 | 1.6 | 1.8 | 2.0 | 2.2 |
   | --- | --- | --- | --- | --- | --- | --- | --- |
   | $f(x)$ | 2.00 | 2.44 | 2.96 | 3.56 | 4.24 | 5.00 | 5.84 |

   **【解答】** 解：

   $$
   T_6=\frac{0.2}{2}\cdot\bigl(2.00+5.84+2(2.44+2.96+3.56+4.24+5.00)\bigr)=4.4240
   $$

   $$
   S_3=\frac{0.2}{3}\cdot\bigl(2.00+5.84+4(2.44+3.56+5.00)+2(2.96+4.24)\bigr)=4.416
   $$

3. （10 分）设有数据

   | $x_i$ | 0 | 4 | 9 | 25 |
   | --- | --- | --- | --- | --- |
   | $f(x_i)$ | 1 | 3 | 4 | 6 |

   ，
   求其 $a+b\sqrt{x}$ 形式的拟合函数。

   **【解答】** 解：矛盾方程组为：

   $$
   \begin{cases}
   a+b\cdot 0=1\\
   a+b\cdot 2=3\\
   a+b\cdot 3=4\\
   a+b\cdot 5=6
   \end{cases}
   $$

   故得法方程为

   $$
   \begin{pmatrix}4 & 10\\ 10 & 38\end{pmatrix}\begin{pmatrix}a\\ b\end{pmatrix}=\begin{pmatrix}14\\ 48\end{pmatrix}
   \quad\text{（8 分）}
   $$

   故得：$a=1$，$b=1$。（1 分）故所求拟合函数为 $1+\sqrt{(x)}$.（1 分）

4. （12 分）

   - (1) 简要叙述用迭代法求解非线性方程的基本思想与步骤.
   - (2) 用最常用的一种迭代法——Newton 迭代法，取初值 $x_0=1.2$，求方程 $x^4-x-1=0$ 在 $1.2$ 附近的解，计算 $x_1,x_2$.

   **【解答】** 解：(1)：设待解非线性方程为 $f(x)=0$，构造与之等价的方程 $x=\phi(x)$，取初值 $x_0$ 构造迭代序列 $x_{k+1}=\phi(x_k)$，若迭代序列收敛，则收敛到的数即为方程的解.（5 分）

   (2) Newton 迭代格式为

   $$
   x_{k+1}=x_k-\frac{f(x_k)}{f'(x_k)}
   $$

   （5 分）迭代两次得：$x_1=1.2214$，$x_2=1.2207$.（2 分）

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

   **【解答】** 解：(1)：迭代分量形式为：

   $$
   \begin{cases}
   x_1^{(k+1)}=\dfrac{1}{5}x_2^{(k)}+\dfrac{3}{5}x_3^{(k)}+2\\[2mm]
   x_2^{(k+1)}=\dfrac{1}{6}x_1^{(k+1)}+\dfrac{1}{3}x_3^{(k)}+\dfrac{10}{3}\\[2mm]
   x_3^{(k+1)}=-\dfrac{1}{4}x_1^{(k+1)}-\dfrac{1}{2}x_2^{(k+1)}+\dfrac{15}{2}
   \end{cases}
   \qquad\text{（3 分）}
   $$

   (2)

   $$
   D=\begin{bmatrix}5 & 0 & 0\\ 0 & 6 & 0\\ 0 & 0 & 4\end{bmatrix},\quad
   L=\begin{bmatrix}0 & 0 & 0\\ -1 & 0 & 0\\ 1 & 2 & 0\end{bmatrix},\quad
   U=\begin{bmatrix}0 & -1 & -3\\ 0 & 0 & -2\\ 0 & 0 & 0\end{bmatrix}
   $$

   迭代矩阵

   $$
   G=-(D+L)^{-1}U=\begin{bmatrix}0 & 1/5 & 3/5\\ 0 & 1/30 & \frac{13}{30}\\ 0 & -1/15 & -\frac{11}{30}\end{bmatrix}
   $$

   ，由 $\rho(G)\le\|G\|_1<1$ 知 Gauss-Seidel 迭代收敛（原文如此）.（5 分）

   (3) 将
   $A=\begin{pmatrix}5 & -1 & -3\\ -1 & 6 & -2\\ 1 & 2 & 4\end{pmatrix}$
   拆成 $A=N-P$，则 $Ax=b\iff x=N^{-1}Px+N^{-1}b$. 取定 $N$ 后迭代矩阵为 $N^{-1}P$.（5 分）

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

   **【解答】** 解：常微分方程的数值解为解函数 $y(x)$ 在一些节点上 $\{x_i\}$ 的近似值构成的集合 $\{y_i\}$. 步骤为：先对解函数定义区间进行剖分构造节点 $\{x_i\}$，根据微分方程构造 $y_i$ 的差分方程，再求解出差分方程的解 $y_i$。（3 分）方法：Euler 法，预估校正法，Runge-kutta 法，线性多步法等.（3 分）

   (2) $k_1=1.0000$，$k_2=1.1576$，$k_3=1.1663$，$k_4=1.3511$，$y(1.1)=1.1167$.（4 分）
