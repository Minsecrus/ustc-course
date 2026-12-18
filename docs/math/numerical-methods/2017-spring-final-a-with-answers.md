---
title: "2017 年春季学期计算方法（B）期末试卷（A 卷）及参考解答"
---

# 2017 年春季学期计算方法（B）期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2017-spring-final-a) / [答案](/math/numerical-methods/2017-spring-final-a-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2017-spring-final-a-with-answers.pdf) · [⬇️ 下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2017-spring-final-a-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2017-spring-final-a/2017-spring-final-a.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2017-spring-final-a.doc)

</div>

（所有计算保留 4 位小数）

## 一．填空题（36 分）

1. 写出 $x=0.000714247$ 的五位有效数字的近似值 [3cm]。

   **【解答】** $x=0.00071425$

2. 已知 $A=\begin{pmatrix} 1 & 7 & -9\\ 0 & -13 & -10\\ 0 & 21 & 16\end{pmatrix}$，则 $\|A\|_1=\blank$，$\|A\|_\infty=\blank$，$\rho(A)=\blank$。

   **【解答】** $\|A\|_1=41$，$\|A\|_\infty=37$，$\rho(A)=2$。

3. 计算矩阵按模最大特征值的方法是，计算矩阵按模最小特征值的方法是，计算实对称矩阵全部特征值的方法是。

   **【解答】** 幂法；反幂法；Jacobi。

4. 设 $l_0(x),l_1(x),l_2(x),l_3(x)$ 是以互异的 $x_0,x_1,x_2,x_3$ 为节点的 Lagrange 插值基函数则

   $$
   \sum_{i=0}^{3} l_i(x)(x_i+2)^3=\blank[3cm]
   $$

   **【解答】** $(x+2)^3$

5. 设 $f(x)$ 为 n 次多项式，$n>5$，由数据 $f(0),\ f'(0),\ f(1),\ f'(1),\ f''(1)$，构造插值多项式的插值余项为[3.5cm]。

   **【解答】** $\dfrac{f^{(5)}(\xi)}{5!}x^2(x-1)^3$

6. n 个节点的数值积分公式至多可以达到 阶代数精度。

   **【解答】** $2n-1$

7. 完成下列差商表

   1.5

   | $i$ | $x_i$ | $f(x_i)$ | $f[x_{i-1},x_i]$ | $f[x_{i-2},x_{i-1},x_i]$ | $f[x_{i-3},x_{i-2},x_{i-1},x_i]$ |
   | --- | --- | --- | --- | --- | --- |
   | 0 | $-1$ | $-5$ |  |  |  |
   | 1 | $0$ | $-7$ |  |  |  |
   | 2 | $1$ | $-3$ |  |  |  |
   | 3 | $2$ | $13$ |  |  |  |

   **【解答】**

   1.5

   | $i$ | $x_i$ | $f(x_i)$ | $f[x_{i-1},x_i]$ | $f[x_{i-2},x_{i-1},x_i]$ | $f[x_{i-3},x_{i-2},x_{i-1},x_i]$ |
   | --- | --- | --- | --- | --- | --- |
   | 0 | $-1$ | $-5$ |  |  |  |
   | 1 | $0$ | $-7$ | $-2$ |  |  |
   | 2 | $1$ | $-3$ | $4$ | $3$ |  |
   | 3 | $2$ | $13$ | $16$ | $6$ | $1$ |

## 二．（12 分）

给出下列数据

1.5

| $x_i$ | 1.10 | 1.20 | 1.30 | 1.50 |
| --- | --- | --- | --- | --- |
| $y_i$ | 1.21 | 2.37 | 3.52 | 4.29 |
| $\ln(y_i)$ | 0.19 | 0.86 | 1.26 | 1.46 |

用最小二乘法求形如 $y(x)=ae^{bx}$ 的经验公式。

**【解答】** 

$$
\begin{pmatrix} 4 & 5.1\\ 5.1 & 6.59\end{pmatrix}
\begin{pmatrix} \ln a\\ b\end{pmatrix}
=\begin{pmatrix} 3.77\\ 5.069\end{pmatrix}
$$

$$
\ln a=-2.8788,\quad b=2.9971,\quad a=e^{-2.8788}=0.0562
$$

$$
y(x)=0.0562e^{2.9971}\ \text{（原文如此，指数中缺 $x$）}
$$

## 三．（12 分）

设函数由下表给出

1.4

| $x$ | 1.20 | 1.25 | 1.30 | 1.50 | 1.70 | 1.75 | 1.80 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $f(x)$ | 3.90 | 4.20 | 3.70 | 4.30 | 5.10 | 5.60 | 4.90 |

写出复化 Simpson（辛普森）公式，并用复化辛普森公式计算 $\displaystyle\int_{1.2}^{1.8} f(x)\,dx$。

**【解答】** 

$$
S_n(f)=\frac{h}{3}\left[f(a)+4\sum_{i=0}^{m-1}f(x_{2i+1})+2\sum_{i=1}^{m-1}f(x_{2i})+f(b)\right]
$$

$$
\begin{aligned}
\int_{1.2}^{1.8} f(x)\,dx&=\int_{1.2}^{1.3} f(x)\,dx+\int_{1.3}^{1.7} f(x)\,dx+\int_{1.7}^{1.8} f(x)\,dx\\
&=\frac{0.05}{3}[3.90+4\cdot 4.20+3.70]+\frac{0.2}{3}[3.90+4\cdot 4.20+3.70]\\
&\phantom{={} }\ \frac{0.05}{3}[3.90+4\cdot 4.20+3.70]=2.68
\end{aligned}
$$

（原文如此：后两项方括号内的数值照抄了第一项；按表中数据应分别为 $[3.70+4\cdot 4.30+5.10]$ 与 $[5.10+4\cdot 5.60+4.90]$，各项相加结果为 $2.68$。）

## 四．（15 分）

已知方程组

$$
\begin{pmatrix} 1 & -1 & \alpha\\ 1 & 1 & 0\\ \alpha & 0 & 1\end{pmatrix}
\begin{pmatrix} x_1\\ x_2\\ x_3\end{pmatrix}
=\begin{pmatrix} b_1\\ b_2\\ b_3\end{pmatrix}
$$

- (1) 写出解方程组 Jacobi 迭代格式；
- (2) 写出解方程组 Gauss-Seidel 迭代格式；
- (3) 求出 Gauss-Seidel 迭代矩阵；
- (4) 讨论 Gauss-Seidel 迭代收敛的充要条件.

**【解答】** (1)

$$
\left\{\begin{aligned}
x_1^{(k+1)}&=x_2^{(k)}-\alpha x_3^{(k)}+b_1\\
x_2^{(k+1)}&=-x_1^{(k)}+b_2\\
x_3^{(k+1)}&=-\alpha x_1^{(k)}+b_3
\end{aligned}\right.\qquad\text{（3 分）}
$$

(2)

$$
\left\{\begin{aligned}
x_1^{(k+1)}&=x_2^{(k)}-\alpha x_3^{(k)}+b_1\\
x_2^{(k+1)}&=-x_1^{(k+1)}+b_2\\
x_3^{(k+1)}&=-\alpha x_1^{(k+1)}+b_3
\end{aligned}\right.\qquad\text{（3 分）}
$$

(3)

$$
S=\begin{pmatrix} 0 & 1 & -\alpha\\ 0 & -1 & \alpha\\ 0 & -\alpha & \alpha^2\end{pmatrix}\qquad\text{（4 分）}
$$

(4) $\rho(S)=|1-\alpha^2|$，  $|1-\alpha^2|<1$， （5 分）

$$
|\alpha|<\sqrt{2},\quad \alpha\neq 0
$$

## 五．（15 分）

常微分方程初值问题

$$
\left\{\begin{aligned}
&\frac{dy}{dx}=f(x,y),\quad (a\le x\le b)\\
&y(a)=y_0
\end{aligned}\right.
$$

用线性多步法构造 $p=3,\ q=2$ 的显式格式的求解公式。

**【解答】** 按题意，积分区间为 $[x_{n-3},x_{n+1}]$；积分节点为 $\{x_n,x_{n-1},x_{n-2}\}$。

$$
\begin{aligned}
y_{n+1}=y_{n-3}+\int_{x_{n-3} }^{x_{n+1} }\big[&l_0(x)f(x_n,y(x_n))+l_1(x)f(x_{n-1},y(x_{n-1}))\\
&+l_1(x)f(x_{n-1},y(x_{n-1}))\big]dx
\end{aligned}
$$

（原文如此：第三项应为 $l_2(x)f(x_{n-2},y(x_{n-2}))$。）

$$
y_{n+1}=y_{n-3}+h[a_0f(x_n,y_n)+a_1f(x_{n-1},y_{n-1})+a_2f(x_{n-2},y_{n-2})]\qquad\text{（5 分）}
$$

积分系数：

$$
\begin{aligned}
a_0h&=\int_{x_{n-3} }^{x_{n+1} }\frac{(x-x_{n-1})(x-x_{n-2})}{(x_n-x_{n-1})(x_n-x_{n-2})}\,dx=\frac{8}{3}h\\[4pt]
a_1h&=\int_{x_{n-1} }^{x_{n+1} }\frac{(x-x_n)(x-x_{n-2})}{(x_{n-1}-x_n)(x_{n-1}-x_{n-2})}\,dx=-\frac{4}{3}h\\[4pt]
a_2h&=\int_{x_{n-1} }^{x_{n+1} }\frac{(x-x_n)(x-x_{n-1})}{(x_{n-2}-x_n)(x_{n-2}-x_{n-1})}\,dx=\frac{8}{3}h
\end{aligned}\qquad\text{（9 分）}
$$

（原文如此：$a_1h$、$a_2h$ 的积分下限应为 $x_{n-3}$。）

计算格式：

$$
\begin{aligned}
y_{n+1}&=y_{n-3}+\frac{h}{3}[8f(x_n,y_n)-4f(x_{n-1},y_{n-1})+8f(x_{n-2},y_{n-2})]\\
y_{n+1}&=y_{n-3}+\frac{4h}{3}[2f(x_n,y_n)-f(x_{n-1},y_{n-1})+2f(x_{n-2},y_{n-2})]
\end{aligned}\qquad\text{（1 分）}
$$

## 六．（5 分）

推导用 Doolittle 分解求解线性方程组 $Ax=b$ 的公式，其中 $A$ 是 $n$ 阶方阵，$A=LU$，$L$ 是单位下三角阵，$U$ 是上三角阵。

**【解答】** 推导：计算 U 的第 k 行元素 $u_{kk},u_{k,k+1},\cdots,u_{k,n}$

$$
a_{kj}=\sum_{r=1}^{n}l_{kr}u_{rj}
=\begin{pmatrix} l_{k1} & l_{k2} & \cdots & l_{k,k-1} & 1 & 0\cdots 0\end{pmatrix}
\begin{pmatrix} u_{1j}\\ \vdots\\ u_{jj}\\ 0\\ \vdots\\ 0\end{pmatrix}
=\sum_{r=1}^{k}l_{kr}u_{rj}=\sum_{r=1}^{k-1}l_{kr}u_{rj}+u_{kj}
$$

$$
u_{kj}=a_{kj}-\sum_{r=1}^{k-1}l_{kr}u_{rj},\quad j=k,k+1,\cdots,n
$$

计算 L 的第 k 列元素 $l_{k+1,k},l_{k+2,k},\cdots,l_{n,k}$

$$
a_{ik}=\sum_{r=1}^{n}l_{ir}u_{rk}
=(l_{i1},\cdots,l_{i,i-1},1,0,\cdots,0)
\begin{pmatrix} u_{1k}\\ \vdots\\ u_{kk}\\ 0\\ \vdots\\ 0\end{pmatrix}
=\sum_{r=1}^{k-1}l_{ir}u_{rk}+l_{ik}u_{kk}
$$

$$
l_{ik}=\Big(a_{ik}-\sum_{r=1}^{k-1}l_{ir}u_{rk}\Big)\Big/u_{kk},\quad i=k+1,k+2,\cdots,n
$$

$$
Ax=LUx=b,\qquad Ly=b,\ Ux=y
$$

解方程组 $LY=b$：

$$
y_i=b_i-\sum_{j=1}^{i-1}l_{ij}y_j,\quad i=1,2,\cdots,n
$$

解方程组 $UX=Y$：

$$
x_i=\Big(y_i-\sum_{j=i+1}^{n}u_{ij}x_j\Big)\Big/u_{ii},\quad i=n,n-1,\cdots,1
$$

## 七．（5 分）

证明：求非线性方程 $f(x)=0$ 的根的牛顿迭代法是二阶方法。

**【解答】** 证明：

$$
x_{k+1}=x_k-\frac{f(x_k)}{f'(x_k)},\quad k=1,2,\cdots
$$

迭代方程是 $\varphi(x)=x-\dfrac{f(x)}{f'(x)}$，

$$
\varphi'(x)=\frac{f(x)f''(x)}{(f'(x))^2}\qquad\text{（1 分）}
$$

$$
\begin{aligned}
x_{k+1}-\alpha&=\phi(x_k)-\phi(\alpha)\\
&=\phi(\alpha)+(x_k-\alpha)\phi'(\alpha)+\frac{(x_k-\alpha)^2}{2!}\phi''(\xi)-\phi(\alpha)\\
&=\frac{(x_k-\alpha)^2}{2!}\varphi''(\xi)
\end{aligned}\qquad\text{（3 分）}
$$

$$
\Big(\ \lim_{k\to\infty}\frac{|e_{k+1}|}{|e_k|^n}=\lim_{k\to\infty}\frac{|x_{k+1}-\alpha|}{|x_k-\alpha|^n}=M\ \Big)
$$

$$
\lim_{k\to\infty}\frac{|x_{k+1}-\alpha|}{|x_k-\alpha|^2}=\lim_{k\to\infty}\frac{|e_{k+1}|}{|e_k|^2}=\varphi''(\alpha)\qquad\text{（1 分）}
$$

求单根牛顿迭代是二阶迭代方法.
