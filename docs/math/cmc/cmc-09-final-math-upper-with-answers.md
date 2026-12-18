---
title: "第 9 届全国大学生数学竞赛决赛（数学类高年级组）试卷及参考解答"
---

# 第 9 届全国大学生数学竞赛决赛（数学类高年级组）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-09-final-math-upper) / [答案](/math/cmc/cmc-09-final-math-upper-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-09-final-math-upper-with-answers.pdf) · [⬇️ 下载 PDF（154 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-09-final-math-upper-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-09-final-math-upper/cmc-09-final-math-upper.tex) · [🗂️ 原合集（第 52-53 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 294-304 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

（前 4 大题为必答题，从 5--10 大题中任选三题）

## 一、填空题（本题满分 20 分，每小题 5 分）

- (1) 设实方阵 $H_1=\begin{pmatrix}0&1\\1&0\end{pmatrix}$，$H_{n+1}=\begin{pmatrix}H_n&I\\I&H_n\end{pmatrix}$，$n\ge 1$，其中 $I$ 是与 $H_n$ 同阶的单位方阵，则 $\operatorname{rank}(H_4)=$ ______ .

  **【解答】** $10$.

  $H_n$ 是 $m=2^n$ 阶对称方阵，存在正交方阵 $P$ 使得 $P^{-1}H_nP=D$ 是对角方阵. 从而，

  $$
  H_{n+1}=\begin{pmatrix}P&O\\O&P\end{pmatrix}\begin{pmatrix}D&I\\I&D\end{pmatrix}\begin{pmatrix}P&O\\O&P\end{pmatrix}^{-1}
  $$

  与 $\begin{pmatrix}D&I\\I&D\end{pmatrix}$ 相似. 设 $H_n$ 的所有特征值是 $\lambda_1,\lambda_2,\cdots,\lambda_m$，则 $H_{n+1}$ 的所有特征值是

  $$
  \lambda_1+1,\ \lambda_1-1,\ \lambda_2+1,\ \lambda_2-1,\ \cdots,\ \lambda_m+1,\ \lambda_m-1.
  $$

  利用数学归纳法容易证明：$H_n$ 的所有不同特征值 $\{n-2k\mid k=0,1,\cdots,n\}$，并且每个特征值 $n-2k$ 的代数重数为 $C_n^k=\dfrac{n!}{k!(n-k)!}$. 因此，$\operatorname{rank}(H_4)=2^4-C_4^2=10$.

- (2) $\displaystyle\lim_{x\to0}\frac{\ln(1+\tan x)-\ln(1+\sin x)}{x^3}=$ ______ .

  **【解答】** $\dfrac12$.

  $$
  \text{原式}=\lim_{x\to0}\frac{\tan x-\sin x}{x^3}=\lim_{x\to0}\frac{1-\cos x}{x^2}=\frac12.
  $$

- (3) 设 $\Gamma$ 为空间曲线 $\begin{cases}x=\pi\sin(t/2)\\ y=t-\sin t\\ z=\sin 2t\end{cases}$，$t:0\to\pi$，则第二型曲线积分

  $$
  \int_\Gamma \mathrm{e}^{\sin x}(\cos x\cos y\,\mathrm{d} x-\sin y\,\mathrm{d} y)+\cos z\,\mathrm{d} z
  $$

  则为 ______ .

  **【解答】** $-2$.

  考虑直接法计算，直接代入参数表达式，得定积分被积函数为

  $$
  \begin{aligned}
  f(t)=2\cos(2t)\cos(\sin(2t))+\mathrm{e}^{\sin\left(\pi\sin\frac t2\right)}\Bigl[&\frac12\pi\cos\frac t2\cos\Bigl(\pi\sin\frac t2\Bigr)\cos(t-\sin t)\\
  &-\sin(t-\sin t)(1-\cos t)\Bigr]
  \end{aligned}
  $$

  可得原函数为

  $$
  F(t)=\sin(\sin(2t))+\mathrm{e}^{\sin\left(\pi\sin\frac t2\right)}\cos(t-\sin t),
  $$

  所以原积分 $=\displaystyle\int_0^\pi f(t)\,\mathrm{d} t=\bigl[F(t)\bigr]_0^\pi=-2$.

- (4) 设二次型 $f(x_1,\dots,x_n)=(x_1,\dots,x_n)A\begin{pmatrix}x_1\\x_2\\\vdots\\x_n\end{pmatrix}$ 的矩阵 $A$ 为 $\begin{pmatrix}
  1&a&a&\cdots&a\\
  a&1&a&\cdots&a\\
  \vdots&\vdots&\vdots&\vdots&\vdots\\
  a&\cdots&a&1&a\\
  a&a&\cdots&a&1
  \end{pmatrix}$，其中 $n>1$，$a\in\mathbb{R}$，则 $f$ 在正交变换下的标准形为 ______ .

  **【解答】** $((n-1)a+1)y_1^2-(a-1)y_2^2-\cdots-(a-1)y_n^2$.

  只需求出 $A$ 全部特征值即可. 显然 $A+(a-1)I$ 的秩 $\le 1$. 故 $A+(a-1)I$ 的零空间的维数为 $\ge n-1$，从而可设 $A$ 的 $n$ 个特征值为 $\lambda_1=1-a,\lambda_2=1-a,\cdots,\lambda_{n-1}=1-a,\lambda_n$. 注意到 $\operatorname{tr}A=n$，故得 $\lambda_n=(n-1)a+1$. 结果，$f$ 在正交变换下的标准形为

  $$
  ((n-1)a+1)y_1^2-(a-1)y_2^2-\cdots-(a-1)y_n^2.
  $$

## 二、（本题 15 分）

在空间直角坐标系下，设有椭球面

$$
S:\ \frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}=1,\quad a,b,c>0
$$

及 $S$ 外部一点 $A(x_0,y_0,z_0)$，过 $A$ 点且与 $S$ 相切的所有直线构成锥面 $\Sigma$. 证明：存在平面 $\Pi$，使得交线 $S\cap\Sigma=S\cap\Pi$；同时求出平面 $\Pi$ 的方程.

**【解答】** **【思路一】**因为 $A$ 在 $S$ 的外部，故有

$$
\frac{x_0^2}{a^2}+\frac{y_0^2}{b^2}+\frac{z_0^2}{c^2}-1>0 \tag{1}
$$

对于任意的 $M(x,y,z)\in S\cap\Sigma$，连接 $A,M$ 的直线记为 $l_M$，其参数方程可设为

$$
\begin{cases}
\tilde x=x+t(x-x_0)\\
\tilde y=y+t(y-y_0)\\
\tilde z=z+t(z-z_0)
\end{cases}\ (-\infty<t<+\infty) \tag{2}
$$

代入椭球面的方程得 $\dfrac{(x+t(x-x_0))^2}{a^2}+\dfrac{(y+t(y-y_0))^2}{b^2}+\dfrac{(z+t(z-z_0))^2}{c^2}=1$，整理得

$$
\begin{gathered}
\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}+t^2\left(\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}+\frac{x_0^2}{a^2}+\frac{y_0^2}{b^2}+\frac{z_0^2}{c^2}-2\left(\frac{x_0}{a^2}x+\frac{y_0}{b^2}y+\frac{z_0}{c^2}z\right)\right)\\
+2t\left(\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}-\left(\frac{x_0}{a^2}x+\frac{y_0}{b^2}y+\frac{z_0}{c^2}z\right)\right)=1
\end{gathered}
$$

因为点 $M$ 在椭球面 $S$ 上，$\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}=1$. 上式化为

$$
\begin{gathered}
t^2\left(1+\frac{x_0^2}{a^2}+\frac{y_0^2}{b^2}+\frac{z_0^2}{c^2}-2\left(\frac{x_0}{a^2}x+\frac{y_0}{b^2}y+\frac{z_0}{c^2}z\right)\right)\\
+2t\left(1-\left(\frac{x_0}{a^2}x+\frac{y_0}{b^2}y+\frac{z_0}{c^2}z\right)\right)=0
\end{gathered} \tag{3}
$$

由于 $l_M$ 与 $S$ 在 $M$ 点相切，方程（3）有一个二重根 $t=0$. 故有

$$
\frac{x_0}{a^2}x+\frac{y_0}{b^2}y+\frac{z_0}{c^2}z-1=0 \tag{4}
$$

此时由（1）知，方程（3）的首项系数化为

$$
\frac{x_0^2}{a^2}+\frac{y_0^2}{b^2}+\frac{z_0^2}{c^2}-1>0
$$

特别地，(4) 的系数均不为零因而是一个平面方程，确定的平面记为 $\Pi$. 上述的推导证明了 $S\cap\Sigma\subset\Pi$，从而证明了 $S\cap\Sigma\subset S\cap\Pi$.

反之，对于截线 $S\cap\Pi$ 上的任一点 $M(x,y,z)$，由（3）、（4）两式即知，由 $A,M$ 两点确定的直线 $l_M$ 一定在点 $M$ 与 $S$ 相切. 故由定义，$l_M$ 在锥面 $\Sigma$ 上. 特别地 $M\in\Sigma$，由 $M$ 的任意性，$S\cap\Pi\subset S\cap\Sigma$.

**【思路二】**因为 $A$ 在 $S$ 的外部，故有

$$
\frac{x_0^2}{a^2}+\frac{y_0^2}{b^2}+\frac{z_0^2}{c^2}>1>0 \tag{5}
$$

对于任意的 $M(x_1,y_1,z_1)\in S\cap\Sigma$，椭球面 $S$ 在 $M$ 点的切平面方程可以写为

$$
\frac{x_1}{a^2}x+\frac{y_1}{b^2}y+\frac{z_1}{c^2}z-1=0
$$

因为连接 $M$ 和 $A$ 两点的直线是 $S$ 在点 $M$ 的切线，所以 $A$ 点在上述切平面上. 故

$$
\frac{x_1}{a^2}x_0+\frac{y_1}{b^2}y_0+\frac{z_1}{c^2}z_0-1=0
$$

于是，点 $M(x_1,y_1,z_1)$ 在平面（注意，由（6）式，$x_0,y_0,z_0$ 不全为 $0$）

$$
\Pi:\ \frac{x_0}{a^2}x+\frac{y_0}{b^2}y+\frac{z_0}{c^2}z-1=0
$$

上，即 $M\in S\cap\Pi$. 反之，对于任意 $M(x_1,y_1,z_1)\in S\cap\Pi$，有

$$
\frac{x_0}{a^2}x_1+\frac{y_0}{b^2}y_1+\frac{z_0}{c^2}z_1-1=0
$$

则 $S$ 在 $M$ 点的切平面 $\dfrac{x_1}{a^2}x+\dfrac{y_1}{b^2}y+\dfrac{z_1}{c^2}z-1=0$ 通过点 $A(x_0,y_0,z_0)$，因而 $M,A$ 的连线在点 $M$ 和椭球面 $S$ 相切，它在锥面 $\Sigma$ 上. 故 $M\in S\cap\Sigma$. 结论得证.

## 三、（本题 15 分）

设 $A,B,C$ 均为 $n$ 阶复方阵，且满足

$$
AB-BA=C,\quad AC=CA,\quad BC=CB
$$

- (1) 证明：$C$ 是幂零方阵；
- (2) 证明：$A,B,C$ 同时相似于上三角阵；
- (3) 若 $C\neq 0$，求 $n$ 的最小值.

**【解答】** (1) 设 $C$ 的不同特征值为 $\lambda_1,\dots,\lambda_k$，不妨设 $C$ 具有 Jordan 标准型：$C=\operatorname{diag}(J_1,\dots,J_k)$，其中 $J_i$ 为特征值 $\lambda_i$ 对应的 Jordan 块. 对矩阵 $B$ 做与 $C$ 相同的分块，$B=(B_{ij})_{k\times k}$，由 $BC=CB$ 可得 $J_iB_{ij}=B_{ij}J_j$，$i,j=1,2,\dots,k$.

这样对任意多项式 $p$ 有 $p(J_i)B_{ij}=B_{ij}p(J_j)$. 取 $p$ 为 $J_i$ 的最小多项式，则得

$$
B_{ij}p(J_j)=0.
$$

当 $i\neq j$ 时，$p(J_j)$ 可逆，从而 $B_{ij}=0$. 因此，$B=\operatorname{diag}(B_{11},\dots,B_{kk})$.

同理，$A=\operatorname{diag}(A_{11},\dots,A_{kk})$，由 $AB-BA=C$ 得

$$
A_{ii}B_{ii}-B_{ii}A_{ii}=J_i,\quad i=1,\dots,k.
$$

故 $\operatorname{Tr}(J_i)=\operatorname{Tr}(A_{ii}B_{ii}-B_{ii}A_{ii})=0$，$i=1,2,\dots,k$. 从而 $\lambda_i=0$，即 $C$ 为幂零方阵.

(2) 令 $V_0=\left\{v\in\mathbb{C}^n\mid Cv=0\right\}$. 对任意 $v\in V_0$，由于 $C(Av)=A(Cv)=0$，因此

$$
AV_0\subseteq V_0,\ \text{同理，}\ BV_0\subseteq V_0.
$$

于是存在 $0\neq v\in V_0$ 和 $\lambda\in\mathbb{C}$ 使得 $Av=\lambda v$，记 $V_1=\{v\mid Av=\lambda v\}\subseteq V_0$，由 $AB-BA=C$ 知，对任意 $u\in V_1$，$A(Bu)=B(Au)+Cu=\lambda Bu$. 故 $BV_1\subseteq V_1$. 从而存在 $0\neq v_1\in V_1$ 及 $\mu\in\mathbb{C}$ 使得 $Bv_1=\mu v_1$，同时有 $Av_1=\lambda_1v_1$，$Cv_1=0$.

将 $v_1$ 扩充为 $\mathbb{C}^n$ 的一组基 $\left\{v_1,v_2,\dots,v_n\right\}$，令 $P=(v_1,\dots,v_n)$，则

$$
AP=P\begin{pmatrix}\lambda&x\\0&A_1\end{pmatrix},\quad
BP=P\begin{pmatrix}\mu&y\\0&B_1\end{pmatrix},\quad
CP=P\begin{pmatrix}0&z\\0&C_1\end{pmatrix}
$$

并且 $A_1,B_1,C_1$ 满足 $A_1B_1-B_1A_1=C_1$，$A_1C_1=C_1A_1$，$B_1C_1=C_1B_1$.
由数学归纳法即可得知，$A,B,C$ 同时相似于上三角阵.

(3) 当 $n\ge 3$ 时，取 $A=E_{12}$，$B=E_{23}$，$C=E_{13}$，则 $A,B,C$ 满足题意. 对 $n=2$，不妨设 $C=\begin{pmatrix}0&1\\0&0\end{pmatrix}$，则有 $AC=CA$，得 $A=\begin{pmatrix}a_1&a_2\\0&a_1\end{pmatrix}$. 类似由有 $BC=CB$ 得 $B=\begin{pmatrix}b_1&b_2\\0&b_1\end{pmatrix}$. 于是

$$
AB-BA=0,
$$

这与 $AB-BA=C$ 矛盾！故满足 $C\neq0$ 的 $n$ 最小为 $3$.

## 四、（本题 20 分）

设 $f(x)$ 在 $[0,1]$ 上有二阶连续导函数，且 $f(0)f(1)\ge0$. 求证：

$$
\int_0^1\left|f'(x)\right|\,\mathrm{d} x\le 2\int_0^1|f(x)|\,\mathrm{d} x+\int_0^1\left|f''(x)\right|\,\mathrm{d} x
$$

**【解答】** 设 $M=\max\limits_{x\in[0,1]}\left|f'(x)\right|=\left|f'(x_1)\right|$，$m=\min\limits_{x\in[0,1]}\left|f'(x)\right|=\left|f'(x_0)\right|$，则有

$$
\int_0^1\left|f''(x)\right|\,\mathrm{d} x\ge\left|\int_{x_0}^{x_1}f''(x)\,\mathrm{d} x\right|=\left|f'(x_1)-f'(x_0)\right|\ge M-m
$$

另一方面，有 $\displaystyle\int_0^1\left|f'(x)\right|\,\mathrm{d} x\le M\int_0^1\,\mathrm{d} x=M$. 故，只需证明 $\displaystyle m\le 2\int_0^1|f(x)|\,\mathrm{d} x$.

若 $f'(x)$ 在 $[0,1]$ 中有零点，则 $m=0$. 此时（2）显然成立. 现在假设 $f'(x)$ 在 $[0,1]$ 上无零点，不妨设 $f'(x)>0$，因而 $f(x)$ 严格递增. 下面分两种情形讨论.

**情形 1**  $f(0)\ge0$. 此时 $f(x)\ge0\ (x\in[0,1])$. 由 $f'(x)=\left|f'(x)\right|\ge m$，得

$$
\begin{aligned}
\int_0^1|f(x)|\,\mathrm{d} x&=\int_0^1f(x)\,\mathrm{d} x=\int_0^1(f(x)-f(0))\,\mathrm{d} x+f(0)\\
&\ge\int_0^1(f(x)-f(0))\,\mathrm{d} x=\int_0^1f'(\xi)x\,\mathrm{d} x\ge\int_0^1mx\,\mathrm{d} x=\frac12m
\end{aligned}
$$

故，（2）成立.

**情形 2**  $f(0)<0$. 此时有 $f(1)\le0$，根据 $f$ 的递增性，有 $f(x)\le0\ (x\in[0,1])$

$$
\begin{aligned}
\int_0^1|f(x)|\,\mathrm{d} x&=-\int_0^1f(x)\,\mathrm{d} x=\int_0^1(f(1)-f(x))\,\mathrm{d} x-f(1)\\
&\ge\int_0^1|f(1)-f(x)|\,\mathrm{d} x=\int_0^1\left|f'(\xi)\right|(1-x)\,\mathrm{d} x\ge\int_0^1m(1-x)\,\mathrm{d} x=\frac12m
\end{aligned}
$$

此时，（2）也成立. 注：由 $f(0)f(1)\ge0$，可不妨设 $f(x)\ge0$，$x\in[0,1]$. 可只考虑情形 1.

## 五、（本题 10 分）（抽象代数）

设 $G$ 为群，且满足：$\forall x,y\in G$，$(xy)^2=(yx)^2$. 证明：$\forall x,y\in G$，元素 $xyx^{-1}y^{-1}$ 的阶不超过 $2$.

**【解答】** 先证 $x^2y=yx^2$. 事实上有 $x^2y=((xy^{-1})y)^2y=(y(xy^{-1}))^2y=yxy^{-1}yx=yx^2$.

再证 $x^{-1}y^{-1}x=xy^{-1}x^{-1}$，这可由 $x^{-1}y^{-1}x=x(x^{-1})^2y^{-1}x=xy^{-1}(x^{-1})^2x=xy^{-1}x^{-1}$ 看出.

最后验证 $(xyx^{-1}y^{-1})^2=e$. 这是因为

$$
\begin{aligned}
&(xyx^{-1}y^{-1})^2=xy(x^{-1}y^{-1}x)yx^{-1}y^{-1}=xy(xy^{-1}x^{-1})yx^{-1}y^{-1}\\
&=(xyx)(y^{-1}x^{-1}y)x^{-1}y^{-1}=xyx(yx^{-1}y^{-1})x^{-1}y^{-1}=(xy)^2(x^{-1}y^{-1})^2=(xy)^2(xy)^{-2}=e
\end{aligned}
$$

证毕.

## 六、（本题 10 分）（实变函数）

设 $E\subset\mathbb{R}^n$ 为可测集满足 $m(E)<\infty$. 设 $f,f_k\in L^2(E)$，在 $E$ 上几乎处处有 $f_k\to f$，且

$$
\limsup_{k\to\infty}\int_E\left|f_k(t)\right|^2\,\mathrm{d} t\le\int_E|f(t)|^2\,\mathrm{d} t<\infty
$$

求证：

$$
\lim_{k\to\infty}\int_E\left|f_k(t)-f(t)\right|^2\,\mathrm{d} t=0
$$

**【解答】** 先证任取 $F\subset E$ 有

$$
\lim_{k\to\infty}\int_F\left|f_k(t)\right|^2\,\mathrm{d} t=\int_F|f(t)|^2\,\mathrm{d} t \tag{$*$}
$$

由 Fatou 引理

$$
\begin{aligned}
\int_F|f(t)|^2\,\mathrm{d} t&=\int_F\liminf_{k\to\infty}\left|f_k(t)\right|^2\,\mathrm{d} t
\le\liminf_{k\to\infty}\int_F\left|f_k(t)\right|^2\,\mathrm{d} t\le\limsup_{k\to\infty}\int_F\left|f_k(t)\right|^2\,\mathrm{d} t\\
&=\limsup_{k\to\infty}\left[\int_E\left|f_k(t)\right|^2\,\mathrm{d} t-\int_{E\setminus F}\left|f_k(t)\right|^2\,\mathrm{d} t\right]\\
&\le\limsup_{k\to\infty}\int_E\left|f_k(t)\right|^2\,\mathrm{d} t-\liminf_{k\to\infty}\int_{E\setminus F}\left|f_k(t)\right|^2\,\mathrm{d} t\\
&\le\int_E|f(t)|^2\,\mathrm{d} t-\int_{E\setminus F}\liminf_{k\to\infty}\left|f_k(t)\right|^2\,\mathrm{d} t\\
&=\int_E|f(t)|^2\,\mathrm{d} t-\int_{E\setminus F}|f(t)|^2\,\mathrm{d} t=\int_F|f(t)|^2\,\mathrm{d} t
\end{aligned}
$$

因此（$*$）成立.

由于 $|f|^2$ 可积，任给 $\epsilon>0$，存在 $\delta>0$ 使得任取可测集 $F\subset E$ 满足 $m(F)<\delta$ 时，有

$$
\int_F|f(t)|^2\,\mathrm{d} t<\frac{\epsilon}{12} \tag{$**$}
$$

由叶果洛夫定理，存在 $E_\delta\subset E$，使得 $m(E\setminus E_\delta)<\delta$，且在 $E_\delta$ 上 $f_k$ 一致地收敛到 $f$. 因此存在 $N_1$，任取 $k\ge N_1$，$t\in E_\delta$，有

$$
\left|f_k(t)-f(t)\right|\le\left[\frac{\epsilon}{3(1+m(E))}\right]^{1/2}
$$

由于 $m(E\setminus E_\delta)<\delta$，利用（$**$）我们有

$$
\int_{E\setminus E_\delta}|f(t)|^2\,\mathrm{d} t<\frac{\epsilon}{12}
$$

由（$*$）我们有

$$
\lim_{k\to\infty}\int_{E\setminus E_\delta}\left|f_k(t)\right|^2\,\mathrm{d} t=\int_{E\setminus E_\delta}|f(t)|^2\,\mathrm{d} t
$$

故存在 $N_2$，使得任取 $k\ge N_2$ 有

$$
\int_{E\setminus E_\delta}\left|f_k(t)\right|^2\,\mathrm{d} t<\frac{\epsilon}{12}
$$

令 $N=\max(N_1,N_2)$，则 $k\ge N$ 当，有

$$
\begin{aligned}
&\int_E\left|f_k(t)-f(t)\right|^2\,\mathrm{d} t=\int_{E_\delta}\left|f_k(t)-f(t)\right|^2\,\mathrm{d} t+\int_{E\setminus E_\delta}\left|f_k(t)-f(t)\right|^2\,\mathrm{d} t\\
&\le\frac{\epsilon}{3(1+m(E))}m(E_\delta)+4\int_{E\setminus E_\delta}\left|f_k(t)\right|^2\,\mathrm{d} t+4\int_{E\setminus E_\delta}|f(t)|^2\,\mathrm{d} t\\
&<\frac{\epsilon}{3}+\frac{\epsilon}{3}+\frac{\epsilon}{3}=\epsilon
\end{aligned}
$$

## 七、（本题 10 分）（微分几何）

已知椭圆柱面 $S$：

$$
r(u,v)=\{a\cos u,b\sin u,v\},\quad -\pi\le u\le\pi,\quad -\infty<v<+\infty
$$

- (1) 求 $S$ 上任意测地线的方程；
- (2) 设 $a=b$. 取

  $$
  P=(a,0,0),\ Q=(a\cos u_0,a\sin u_0,v_0)\ (-\pi<u_0<\pi,\ -\infty<v_0<+\infty).
  $$

  写出 $S$ 上连接 $P,Q$ 两点的最短曲线的方程.

**【解答】** (1) 求 $S$ 上任意测地线的方程

**【思路一】**$\mathbf r_u=\{-a\sin u,b\cos u,0\}$，$\mathbf r_v=\{0,0,1\}$.

所以，$S$ 的单位法向量为

$$
\begin{aligned}
\mathbf n&=\frac{\mathbf r_u\times\mathbf r_v}{\left|\mathbf r_u\times\mathbf r_v\right|}\\
&=\left(a^2\sin^2u+b^2\cos^2u\right)^{-\frac12}\{b\cos u,a\sin u,0\}
\end{aligned} \tag{1}
$$

设 $\gamma$ 是 $S$ 上的任意测地线，其曲纹坐标参数方程暂设为

$$
u=u(t),\quad v=v(t),\quad t\in\mathbb{R} \tag{2}
$$

首先，由于任意曲面上的直线（如果存在的话）都是测地线，$S$ 上的直母线（即 $u=$ 常数）均为测地线. 于是只需求满足条件 $u'(t)\neq0$ 的测地线. 此时，可作 $\gamma$ 的参数变换使得它可以用显式函数 $v=f(u)\ (u\in[-\pi,\pi])$ 来表示. 于是，$\gamma$ 的向量式参数方程化为

$$
\mathbf r(u)=\{a\cos u,b\sin u,f(u)\},\quad u\in[-\pi,\pi] \tag{3}
$$

关于参数 $u$ 求导，得

$$
\begin{aligned}
\mathbf r'(u)&=\left\{-a\sin u,b\cos u,f'(u)\right\},\\
\mathbf r''(u)&=\left\{-a\cos u,-b\sin u,f''(u)\right\}
\end{aligned} \tag{4}
$$

所以，$\gamma$ 的单位切向量为

$$
\begin{aligned}
\mathbf T(u)&=\left|\mathbf r'(u)\right|^{-1}\mathbf r'(u)\\
&=\left|\mathbf r'\right|^{-1}\left\{-a\sin u,b\cos u,f'(u)\right\}
\end{aligned} \tag{5}
$$

如果 $s$ 是曲线 $\gamma$ 的弧长，则有 $\dfrac{\,\mathrm{d} s}{\,\mathrm{d} u}=\left|\mathbf r'(u)\right|$. 于是曲率向量为

$$
\begin{aligned}
\frac{\mathrm d\mathbf T}{\,\mathrm{d} s}&=\frac{\mathrm d\mathbf T}{\,\mathrm{d} t}\cdot\frac{\,\mathrm{d} t}{\,\mathrm{d} s}=\left(\mathbf r''\left|\mathbf r'(u)\right|^{-1}+\mathbf r'\frac{\mathrm d}{\mathrm dt}\left(\left|\mathbf r'\right|^{-1}\right)\right)\frac{\,\mathrm{d} t}{\,\mathrm{d} s}\\
&=\mathbf r''\left|\mathbf r'\right|^{-2}-\mathbf r'\left|\mathbf r'\right|^{-3}\cdot\left|\mathbf r'\right|'
\end{aligned} \tag{6}
$$

因此，曲线 $\gamma$ 在曲面 $S$ 上的测地曲率为

$$
\kappa_g=\left(\frac{\mathrm d\mathbf T}{\,\mathrm{d} s},\mathbf n,\mathbf T\right)=\left|\mathbf r'\right|^{-2}\left(\mathbf r'',\mathbf n,\mathbf T\right)
$$

所以，$\gamma$ 是测地线当且仅当 $\left(\mathbf r'',\mathbf n,\mathbf T\right)\equiv0$. 再由（1），（4）和（5），此式等价于

$$
\begin{vmatrix}
-a\cos u&-b\sin u&f''(u)\\
b\cos u&a\sin u&0\\
-a\sin u&b\cos u&f'(u)
\end{vmatrix}\equiv0
$$

上式等价于

$$
f''\left(a^2\sin^2u+b^2\cos^2u\right)=f'\left(a^2-b^2\right)\sin u\cos u \tag{12}
$$

1) $f'\equiv0$，则 $v=f(u)\equiv c$ 是常数，曲线 $\gamma$ 是 $S$ 上的正截线，即椭圆

$$
\frac{x^2}{a^2}+\frac{y^2}{b^2}=1,\quad z=c
$$

2) $f'\neq0$，则（7）等价于微分方程

$$
\begin{aligned}
\left(\log\left|f'\right|\right)'&=\frac{f''}{f'}=\frac{\left(a^2-b^2\right)\sin u\cos u}{a^2\sin^2u+b^2\cos^2u}=\frac12\cdot\frac{\left(a^2-b^2\right)\left(\sin^2u\right)'}{\left(a^2-b^2\right)\sin^2u+b^2}\\
&=\left(\log\left(a^2\sin^2u+b^2\cos^2u\right)^{\frac12}\right)'
\end{aligned}
$$

两边关于 $u$ 进行积分，得

$$
f'=c\left(a^2\sin^2u+b^2\cos^2u\right)^{\frac12},\quad 0\neq c\in\mathbb{R}.
$$

再积分即得

$$
f=c\int\left(a^2\sin^2u+b^2\cos^2u\right)^{\frac12}\,\mathrm{d} u,\quad 0\neq c\in\mathbb{R} \tag{13}
$$

所以，$S$ 上的测地线为如下三类曲线：

(i) $S$ 上的直母线（$v=$ 常数）；

(ii) $S$ 上的横截椭圆（$u=$ 常数）；

(iii) 曲线（3），其中函数 $f$ 由（8）确定.

**【思路二】**把椭圆柱面沿一条直母线剪开展为平面上的一个带形区域：

$$
s_1<s<s_2,\quad -\infty<v<+\infty
$$

其中 $s=s(u)$ 是椭圆

$$
\mathbf r(u)=\{a\cos u,b\sin u,0\},\quad -\pi\le u\le\pi
$$

的弧长函数.

因为把柱面展开为平面对应的变换保持曲面上曲线的弧长不变，而保长变换（即等距）把测地线变为测地线，所以已知椭圆柱面上的测地线对应于上述带形区域中的测地线即直线.

根据平面上直线的方程，带形区域中直线方程为

$$
As+Bv+C=0
$$

另一方面，由弧长微分公式知：

$$
\,\mathrm{d} s=\left|\mathbf r'(u)\right|\,\mathrm{d} u=\left(a^2\sin^2u+b^2\cos^2u\right)^{\frac12}\,\mathrm{d} u
$$

故得

$$
s=\int\left(a^2\sin^2u+b^2\cos^2u\right)^{\frac12}\,\mathrm{d} u
$$

所以，已知椭球面上所求的测地线方程为

$$
A\int\left(a^2\sin^2u+b^2\cos^2u\right)^{\frac12}\,\mathrm{d} u+Bv+C=0,
$$

$A,B$ 不全为 $0$.

i) 如果 $A=0$，则有 $v=$ 常数，对应椭圆柱面上的横截椭圆；

ii) 如果 $B=0$，则有 $\displaystyle\int\left(a^2\sin^2u+b^2\cos^2u\right)^{\frac12}\,\mathrm{d} u=$ 常数；

iii) 如果 $A\neq0$，$B\neq0$，则有

$$
v\equiv f(u)=c\int\left(a^2\sin^2u+b^2\cos^2u\right)^{\frac12}\,\mathrm{d} u,\quad c\neq0
$$

(2) 由于 $b=a$，由（8）确定的测地线方程（3）简化为

$$
\mathbf r(u)=\left\{a\cos u,a\sin u,c_1u+c_2\right\},\quad c_1,c_2\in\mathbb{R},\ c_1\neq0 \tag{9}
$$

因此，对于给定的点 $Q\left(a\cos u_0,a\sin u_0,v_0\right)$

i) 如果 $u_0=0$，则所求的最短曲线为连接 $P,Q$ 的直母线段：$0\le v\le v_0$；

ii) 如果 $u_0=0$（原文如此），则所求的最短曲线为连接 $P,Q$ 的正截椭圆劣弧段：
$u_0\le u\le0$（如果 $u_0<0$）或 $0\le u\le u_0$（如果 $u_0>0$）；

iii) 如果 $u_0\neq0$，$v_0\neq0$，则当测地线通过点 $P$ 时，可设 $c_2=0$. 再令 $c_1u_0=v_0$ 得 $c_1=u_0^{-1}v_0$. 从而所求的最短曲线方程为 $\mathbf r(u)=\left\{a\cos u,a\sin u,\left(u_0^{-1}v_0\right)u\right\}$，其中当 $u_0<0$ 时，$u\in\left[u_0,0\right]$；当 $u_0>0$ 时，$u\in\left[0,u_0\right]$.

## 八、（本题 10 分）（数值分析）

推导求解线性方程组的共梯度法（原文如此）的计算格式，并证明该格式经有限步迭代后收敛.

**【解答】** 考虑 $n$ 阶线性方程组 $Ax=b$，这里 $A$ 为 $n$ 阶实对称正定方阵，$b$ 为 $n$ 维列向量. 求解该方程组等价于求二次函数 $f(x):=\dfrac12x^TAx-b^Tx$ 的最小值. 迭代法求解该问题的一般格式为：

$$
x_{i+1}=x_i+\alpha_i\mathbf d_i,\quad i=0,1,2,\dots
$$

其中 $x_0$ 为给定初值，$x_i$ 是 $x$ 的第 $i$ 步迭代值，$\mathbf d_i$ 是第 $i$ 步前进方向，$\alpha_i$ 为步长. 选取 $\alpha_i$ 使得 $f\left(x_i+\alpha_i\mathbf d_i\right)$ 达到最下，易得

$$
\alpha_i=\frac{\mathbf d_i^T\mathbf r_i}{\mathbf d_i^TA\mathbf d_i}
$$

其中 $\mathbf r_i=b-Ax_i$ 为残差. 显然残差满足递推关系

$$
\mathbf r_{i+1}=b-A\left(x_i+\alpha_i\mathbf d_i\right)=\mathbf r_i-\alpha_iA\mathbf d_i
$$

在共扼梯度法中，我们要求迭代方向彼此 $A$-正交，即 $\mathbf d_i^TA\mathbf d_j=0$，$i\neq j$，并且 $\mathbf r_i$ 与 $\mathbf r_j\,(i\neq j)$ 彼此正交，因此，可以构造共轭方向 $\mathbf d_i$ 如下：

$$
\mathbf d_0=\mathbf r_0,\quad \mathbf d_{i+1}=\mathbf r_{i+1}+\beta_{i+1}\mathbf d_i,\quad i=0,1,2,\dots
$$

由 $\mathbf d_i$ 与 $\mathbf d_{i+1}$ $A$-正交得

$$
\mathbf d_i^TA\mathbf d_{i+1}=\mathbf d_i^TA\left(\mathbf r_{i+1}+\beta_{i+1}\mathbf d_i\right)=0,\quad i=0,1,2,\dots
$$

故 $\beta_{i+1}=-\dfrac{\mathbf d_i^TA\mathbf r_{i+1} }{\mathbf d_i^TA\mathbf d_i}$. 由于

$$
\mathbf d_i^TA\mathbf r_{i+1}=\mathbf r_{i+1}^TA\mathbf d_i=\frac{1}{\alpha_i}\mathbf r_{i+1}^T\left(\mathbf r_i-\mathbf r_{i+1}\right)=-\frac{1}{\alpha_i}\mathbf r_{i+1}^T\mathbf r_{i+1}
$$

以及 $\mathbf d_i^T\mathbf r_i=\left(\mathbf r_i+\beta_i\mathbf d_{i-1}\right)^T\mathbf r_i=\mathbf r_i^T\mathbf r_i$，其中用到了 $\mathbf d_{i-1}^T\mathbf r_i=0$. 将以上两式代入 $\beta_{i+1}$ 的表达式即可得

$$
\beta_{i+1}=\frac{\mathbf r_{i+1}^T\mathbf r_{i+1} }{\mathbf r_i^T\mathbf r_i}
$$

于是求解线性方程组 $Ax=b$ 的共扼梯度法如下：

$$
\begin{gathered}
\mathbf d_0=\mathbf r_0=b-Ax_0,\quad \alpha_i=\frac{\mathbf r_i^T\mathbf r_i}{\mathbf d_i^TA\mathbf d_i}\\
x_{i+1}=x_i+\alpha_i\mathbf d_i,\quad \mathbf r_{i+1}=\mathbf r_i-\alpha_iA\mathbf d_i\\
\beta_{i+1}=\frac{\mathbf r_{i+1}^T\mathbf r_{i+1} }{\mathbf r_i^T\mathbf r_i},\quad \mathbf d_{i+1}=\mathbf r_{i+1}+\beta_{i+1}\mathbf d_i
\end{gathered}
$$

$i=0,1,2,\dots,n$

下面证明，共梯度法最多在 $n$ 步得到解的精确值.

实际上，由 $Ax_{i+1}=Ax_i+\alpha_iA\mathbf d_i$；有，

$$
Ax_n=Ax_0+\alpha_1A\mathbf d_1+\dots+\alpha_{n-1}A\mathbf d_{n-1}
$$

这样

$$
\mathbf d_i^T\left(Ax_n-\mathbf b\right)=\mathbf d_i^T\left(Ax_0-\mathbf b\right)+\alpha_i\mathbf d_i^TA\mathbf d_i,\quad i=0,1,\dots,n-1
$$

下面我们说明上式右边为零. 实际上，

$$
\begin{aligned}
&\alpha_i\mathbf d_i^TA\mathbf d_i=\mathbf d_i^T\left(b-Ax^i\right)=\mathbf d_i^T\left(b-Ax_0\right)+\sum_{k=1}^{i}\mathbf d_i^T\left(Ax_{k-1}-Ax_k\right)\\
&=\mathbf d_i^T\left(b-Ax_0\right)-\sum_{k=1}^{i}\alpha_{k-1}\mathbf d_i^TA\mathbf d_{k-1}=\mathbf d_i^T\left(b-Ax_0\right)
\end{aligned}
$$

也就是说，$Ax_n-b$ 与所有 $\mathbf d_i$ 正交，$i=0,1,\dots,n-1$. 从而 $Ax_n=b$.

## 九、（本题 10 分）（复变函数）

设函数 $f(z)$ 在单位圆 $|z|<1$ 内解析，在其边界上连续. 若在 $|z|=1$ 上 $|f(z)|=1$. 证明 $f(z)$ 为有理函数.

**【解答】** 因函数 $f(z)$ 在单位圆 $|z|<1$ 内解析，在 $|z|=1$ 上 $|f(z)|=1$，则 $f(z)$ 在单位圆 $|z|<1$ 内的零点只有有限多个，设为 $z_1,z_2,\dots,z_n$（$k$ 重零点算 $k$ 个单零点）.

做变换 $f_k(z)=\mathrm{e}^{\mathrm{i}\alpha_k}\dfrac{z-z_k}{1-\bar z_kz}\ (1\le k\le n)$，$\alpha_k$ 为实数，则 $f_k(z)$ 把 $|z|<1$ 保形映射为 $\left|f_k(z)\right|<1$，且当 $|z|=1$ 时，$|f(z)|=1$，$f_k\left(z_k\right)=0\ (1\le k\le n)$. 作函数

$$
F(z)=\Pi_{k=1}^nf_k^{-1}(z)f(z)=f(z)\mathrm{e}^{-\mathrm{i}\alpha}\Pi_{k=1}^n\frac{1-\bar z_kz}{z-z_k}
$$

其中 $\alpha=\sum\limits_{k=1}^n\alpha_k$. 则函数 $F(z)$ 在单位圆 $|z|<1$ 内解析，没有零点，在 $|z|=1$ 上 $|F(z)|=1$.

由解析函数的最大最小模原理，在在 $|z|\le1$ 上 $F(z)=C$（常数），且 $|C|=1$. 于是

$$
f(z)=C\mathrm{e}^{\mathrm{i}\alpha}\Pi_{k=1}^n\frac{z-z_k}{1-\bar z_kz}=C'\Pi_{k=1}^n\frac{z-z_k}{1-\bar z_kz}
$$

为有理函数.

## 十、（本题 10 分）（概率统计）

设 $X_1,X_2,\cdots,X_n$ 是独立同分布的随机变量，其有共同的分布函数 $F(x)$ 和密度函数 $f(x)$. 现对随机变量 $X_1,X_2,\cdots,X_n$ 按大小顺序重新排列为 $X_{n1}\le X_{n2}\le\cdots\le X_{nn}$.

- (1) 求随机变量 $(X_{n1},X_{nn})$ 的联合概率密度函数 $f_{1n}(x,y)$；
- (2) 如果 $X_i\ (i=1,2,\cdots,n)$ 服从区间 $[0,1]$ 上的均匀分布，求随机变量 $U=X_{nn}+X_{n1}$ 的密度函数 $f_U(u)$.

**【解答】** (1) 记 $\left(X_{n1},X_{nn}\right)$ 的联合分布函数为 $F_{X_{n1}X_{nn} }(x,y)$，若 $x<y$，则

$$
\begin{aligned}
F_{X_{n1}X_{nn} }(x,y)&=P\left(X_{n1}\le x,X_{nn}\le y\right)=P\left(X_{nn}\le y\right)-P\left(X_{n1}>x,X_{nn}\le y\right)\\
&=P\left(X_1\le y,X_2\le y,\cdots,X_n\le y\right)-P\left(x<X_1\le y,x<X_2\le y,\cdots,x<X_n\le y\right)\\
&=[F(y)]^n-[F(y)-F(x)]^n
\end{aligned}
$$

若 $x\ge y$，则

$$
F_{X_{n1}X_{nn} }(x,y)=P\left(X_{n1}\le x,X_{nn}\le y\right)=P\left(X_{nn}\le y\right)=[F(y)]^n
$$

故 $\left(X_{n1},X_{nn}\right)$ 的联合密度函数为

$$
f_{1n}(x,y)=\begin{cases}
n(n-1)[F(y)-F(x)]^{n-2}f(x)f(y), & x<y\\
0, & \text{其他}
\end{cases}
$$

(2) 由于 $X_i$ 服从区间 $[0,1]$ 上的均匀分布，所以

$$
f(x)=\begin{cases}1, & 0<x<1\\ 0, & \text{其他}\end{cases},\qquad
F(x)=\begin{cases}0, & x\le0\\ x, & 0<x<1\\ 1, & x\ge1\end{cases}
$$

于是由 (1) 得的联合密度函数为

$$
f_{1n}(x,y)=\begin{cases}
n(n-1)(y-x)^{n-2}, & 0<x<y<1\\
0, & \text{其他}
\end{cases}
$$

**【思路一】**记 $v=x_{nn}-x_{n1}$，则

$$
\begin{cases}
u=x_{nn}+x_{n1}\\
v=x_{nn}-x_{n1}
\end{cases}
\Leftrightarrow
\begin{cases}
x_{n1}=\dfrac{u-v}{2}\\[2mm]
x_{nn}=\dfrac{u+v}{2}
\end{cases},
$$

该变换雅可比行列式 $J=\dfrac{\partial\left(x_{n1},x_{nn}\right)}{\partial(u,v)}=\dfrac12$，则由 $\left(X_{n1},X_{nn}\right)$ 的联合密度得 $(U,V)$ 的联合密度为

$$
\begin{aligned}
f_{UV}(u,v)&=f_{1n}\left(\frac{u-v}{2},\frac{u+v}{2}\right)|J|\\
&=\begin{cases}
\dfrac{n(n-1)}{2}v^{n-2}, & 0<v<1,\ 0<u-v<2,\ 0<u+v<2\\
0, & \text{其他}
\end{cases}
\end{aligned}
$$

则 $U=X_{nn}+X_{n1}$ 的密度函数

$$
f_U(u)=\int_{-\infty}^{\infty}f_{UV}(u,v)\,\mathrm{d} v=
\begin{cases}
\dfrac{n(n-1)}{2}\displaystyle\int_0^uv^{n-2}dv=\frac n2u^{n-1}, & 0<u<1\\[3mm]
\dfrac{n(n-1)}{2}\displaystyle\int_0^{2-u}v^{n-2}dv=\frac n2(2-u)^{n-1}, & 1<u<2\\[3mm]
0, & \text{其他}
\end{cases}
$$

**【思路二】**求 $U$ 的分布函数 $F_U(u)$. 显然 $U$ 的取值范围是 $[0,2]$. 所以，当 $u\le0$ 时，

$$
F_U(u)=P(U\le u)=0;
$$

当 $u\ge2$ 时，$F_U(u)=1$；当 $0<u<1$ 时，

$$
\begin{aligned}
F_U(u)&=P(U\le u)=\iint_{x+y\le u}f_{1n}(x,y)\,\mathrm{d} x\,\mathrm{d} y\\
&=\int_0^{u/2}\,\mathrm{d} x\int_x^{u-x}n(n-1)(y-x)^{n-2}\,\mathrm{d} y=\frac12u^n
\end{aligned}
$$

当 $1<u<2$ 时，

$$
\begin{aligned}
F_U(u)&=P(U\le u)=\iint_{x+y\le u}f_{1n}(x,y)\,\mathrm{d} x\,\mathrm{d} y\\
&=\int_0^{u-1}\,\mathrm{d} x\int_x^1n(n-1)(y-x)^{n-2}\,\mathrm{d} y+\int_{u-1}^{u/2}\,\mathrm{d} x\int_x^{u-x}n(n-1)(y-x)^{n-2}\,\mathrm{d} y\\
&=1-\frac12(2-u)^n
\end{aligned}
$$

故 $U=X_{nn}+X_{n1}$ 的密度函数

$$
f_U(u)=\begin{cases}
nu^{n-1}/2, & 0<u<1\\
n(2-u)^{n-1}/2, & 1<u<2\\
0, & \text{其他}
\end{cases}
$$
