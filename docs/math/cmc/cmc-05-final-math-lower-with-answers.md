---
title: "第 5 届全国大学生数学竞赛决赛（数学类低年级组）试卷及参考解答"
---

# 第 5 届全国大学生数学竞赛决赛（数学类低年级组）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-05-final-math-lower) / [答案](/math/cmc/cmc-05-final-math-lower-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-05-final-math-lower-with-answers.pdf) · [⬇️ 下载 PDF（90 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-05-final-math-lower-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-05-final-math-lower/cmc-05-final-math-lower.tex) · [🗂️ 原合集（第 37-38 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 243-246 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（本题 15 分）

设 $S$ 为 $\mathbb{R}^3$ 中的抛物面 $z=\dfrac{1}{2}\left(x^2+y^2\right)$，$P=(a,b,c)$ 为 $S$ 外一固定点，满足 $a^2+b^2>2c$. 过 $P$ 作 $S$ 的所有切线. 证明：这些切线的切点落在同一张平面上.

**【解答】** 设 $l$ 是过 $P$ 点的抛物面 $S$ 的一条切线，它的方向向量为 $V=(u,v,w)$，则切点可以表示为

$$
Q=P+tV=(a+tu,\,b+tv,\,c+tw),
$$

其中 $t$ 是二次方程 $2(c+tw)=(a+tu)^2+(b+tv)^2$，也就是

$$
\left(u^2+v^2\right)t^2+2(au+bv-w)t+\left(a^2+b^2-2c\right)=0
$$

的唯一重根.

这时，$(au+bv-w)^2=\left(u^2+v^2\right)\left(a^2+b^2-2c\right)$，得 $t=\dfrac{w-au-bv}{u^2+v^2}=\dfrac{a^2+b^2-2c}{w-au-bv}$. 于是切点

$$
Q=(X,Y,Z)=(a+tu,\,b+tv,\,c+tw)
$$

满足

$$
aX+bY-Z=\left(a^2+b^2-c\right)+t(au+bv-w)=c.
$$

于是所有切点 $Q$ 落在平面 $ax+by-z=c$ 上.

## 二、（本题 15 分）

设实二次型 $f(x_1,x_2,x_3,x_4)=x^TAx$，其中

$$
x=\begin{pmatrix}x_1\\ x_2\\ x_3\\ x_4\end{pmatrix},\quad
  A=\begin{pmatrix}2 & a_0 & 2 & -2\\ a & 0 & b & c\\ d & e & 0 & f\\ g & h & k & 4\end{pmatrix},
$$

$a_0,a,b,c,d,e,f,g,h,k$ 皆为实数. 已知 $\lambda_1=2$ 是 $A$ 的一个几何重数为 3 的特征值. 试回答以下问题：

- (1) $A$ 能否相似于对角矩阵；若能，请给出证明；若不能，请给出例子；
- (2) 当 $a_0=2$ 时，试求 $f(x_1,x_2,x_3,x_4)$ 在正交变换下的标准型.

**【解答】** (1) 由于 $\operatorname{tr}(A)$ 是 $A$ 的特征值之和，得 $\lambda_1$ 的代数重数也是 3，而 $A$ 的另一特征值 $\lambda_2=0$，且 $\lambda_2=0$ 的代数重数为 1. 结果 $A$ 有四个线性无关的特征向量. 故 $A$ 可对角化.

(2) 由于 $\lambda_1=2$ 的重数为 3，故有

$$
\operatorname{rank}(A-2E)=\operatorname{rank}\begin{pmatrix}0 & 2 & 2 & -2\\ a & -2 & b & c\\ d & e & -2 & f\\ g & h & k & 2\end{pmatrix}.
$$

进而 $a/0=-2/2=b/2=c/{-2}$，得 $a=0,\ b=-2,\ c=2$；

$d/0=e/2=-2/2=f/{-2}$，得 $d=0,\ e=-2,\ f=2$；

$g/0=h/2=k/2=2/{-2}$，得 $g=0,\ h=-2,\ k=-2$，

于是 $A=\begin{pmatrix}2 & 2 & 2 & -2\\ 0 & 0 & -2 & 2\\ 0 & -2 & 0 & 2\\ 0 & -2 & -2 & 4\end{pmatrix}$. 注意到 $f(x_1,x_2,x_3,x_4)=x^TAx=x^TBx$，其中

$$
B=\frac{A+A^T}{2},\quad
  B=\begin{pmatrix}2 & 1 & 1 & -1\\ 1 & 0 & -2 & 0\\ 1 & -2 & 0 & 0\\ -1 & 0 & 0 & 4\end{pmatrix}.
$$

$B$ 的特征值为 $\lambda_1=2$（二重），$\lambda_{1,2}=1\pm2\sqrt{3}$（一重）. 故 $f(x_1,x_2,x_3,x_4)$ 在正交变换下的标准型为

$$
2y_1^2+2y_2^2+\left(1+2\sqrt{3}\right)y_3^2+\left(1-2\sqrt{3}\right)y_4^2.
$$

## 三、（本题 15 分）

设 $n$ 阶实方阵

$$
A=\begin{pmatrix}
    a_1 & b_1 & 0 & \cdots & 0\\
    * & \ddots & \ddots & \ddots & 0\\
    * & \ddots & \ddots & \ddots & 0\\
    * & \ddots & \ddots & \ddots & b_{n-1}\\
    * & \cdots & \cdots & \cdots & a_n
  \end{pmatrix}
$$

有 $n$ 各线性无关的特征向量，$b_1,\cdots,b_{n-1}$ 均不为 0. 记 $W=\left\{X\in\mathbb{R}^{n\times n}\mid XA=AX\right\}$. 证明：$W$ 是实数域 $\mathbb{R}$ 上的向量空间，且 $I,A,\cdots,A^{n-1}$ 为其一组基，其中 $I$ 为 $n$ 阶单位阵.

**【解答】** (1) $A$ 有 $n$ 各线性无关的特征向量，故 $A$ 可对角化. 设 $\lambda_0$ 是 $A$ 的一个特征值，考察 $A-\lambda_0I$，它有一个 $n-1$ 阶子式不为 0，结果 $\mathit{rand}(A-\lambda_0I)=n-1$（原文如此）. 故 $\lambda_0$ 的重数为 1，从而 $A$ 有 $n$ 个各不相同的特征值：$\lambda_1,\lambda_2,\cdots,\lambda_n$.

(2) $\forall X_1,X_2\in W,\ \forall\mu\in\mathbb{R}$，显然 $X_1+\mu X_2\in W$，故 $W$ 为 $\mathbb{R}$ 上的向量空间. 让

$$
A=P\Dg P^{-1},
$$

于是

$$
\begin{aligned}
XA=AX &\Leftrightarrow XP\Dg P^{-1}=P\Dg P^{-1}X\\
  &\Leftrightarrow P^{-1}XP\Dg=\Dg P^{-1}XP.
\end{aligned}
$$

故若记

$$
V=\left\{Y\in\mathbb{R}^{n\times n}\;\middle|\; Y\Dg=\Dg Y\right\},
$$

则 $W$ 与 $V$ 有线性同构 $\sigma: X\to P^{-1}XP$. 从而

$$
\dim V=\dim W.
$$

注意到 $V=\left\{\begin{pmatrix}d_1 & 0 & 0\\ 0 & \ddots & 0\\ 0 & 0 & d_n\end{pmatrix}\;\middle|\; d_1,\cdots,d_n\in\mathbb{R}\right\}$，故

$$
\dim V=\dim W=n.
$$

(3) 显然，$I,A,\cdots,A^{n-1}\in W$. 下面证 $I,A,\cdots,A^{n-1}$ 线性无关. 事实上，若

$$
x_0I+x_1A+\cdots+x_{n-1}A^{n-1}=0,
$$

则得

$$
\begin{aligned}
    &x_0+x_1\lambda_1+\cdots+x_{n-1}\lambda_1 = 0\\
    &\cdots\cdots\\
    &x_0+x_1\lambda_n+\cdots+x_{n-1}\lambda_n^{n-1} = 0
  \end{aligned}
$$

其系数行列式为范德蒙行列式，由 $\lambda_1,\lambda_2,\cdots,\lambda_n$ 各不相同，故 $I,A,\cdots,A^{n-1}$ 线性无关，即 $I,A,\cdots,A^{n-1}$ 为其一组基.

## 四、（本题 15 分）

设 $f(x,y)$ 为 $[a,b]\times\mathbb{R}$ 上关于 $y$ 单调下降的二元函数. 设 $y=y(x)$，$z=z(x)$ 是可微函数，且满足：

$$
y'=f(x,y),\quad z'\le f(x,z),\quad x\in[a,b].
$$

已知 $z(a)\le y(a)$. 求证：$z(x)\le y(x)$，$x\in[a,b]$.

**【解答】** 用反证法. 设存在 $x_0\in[a,b]$ 使得 $z(x_0)>y(x_0)$. 令

$$
M=\left\{x\in[a,b]\mid z(x)>y(x)\right\},
$$

则 $M$ 为 $[a,b]$ 的非空开子集. 故存在开区间 $(\alpha,\beta)\subset M$ 满足

$$
y(\alpha)=z(\alpha),\quad z(x)>y(x),\quad x\in(\alpha,\beta).
$$

这推出 $z(x)-y(x)$ 单调不增，故 $z(x)-y(x)\le z(a)-y(a)=0$. 矛盾.

## 五、（本题 20 分）

设 $f(x)$ 是 $[0,+\infty)$ 上非负可导函数，

$$
f(0)=0,\quad f'(x)\le\frac{1}{2}.
$$

假设 $\displaystyle\int_0^{+\infty}f(x)\,\mathrm{d} x$ 收敛. 求证：对于任意 $\alpha>1$，$\displaystyle\int_0^{+\infty}f^{\alpha}(x)\,\mathrm{d} x$ 也收敛，并且

$$
\int_0^{+\infty}f^{\alpha}(x)\,\mathrm{d} x\le\left(\int_0^{+\infty}f(x)\,\mathrm{d} x\right)^{\beta},\quad \beta=\frac{\alpha+1}{2}.
$$

**【解答】** 令 $g(t)=\left(\displaystyle\int_0^t f(x)\,\mathrm{d} x\right)^{\beta}-\displaystyle\int_0^t f^{\alpha}(x)\,\mathrm{d} x$，则 $g(t)$ 可导，

$$
g'(t)=f(t)\left[\beta\left(\int_0^t f(x)\,\mathrm{d} x\right)^{\beta-1}-f^{\alpha-1}(t)\right].
$$

令 $h(t)=\beta^{\frac{1}{\beta-1} }\displaystyle\int_0^t f(x)\,\mathrm{d} x-f^2(t)$，则有 $h'(t)=f(t)\left[\beta^{\frac{1}{\beta-1} }-2f'(t)\right]$. 由于 $\beta>1$，$f'(x)\le\dfrac{1}{2}$，我们有 $h'(t)\ge0$. 这说明 $h(t)$ 单调递增，从 $h(0)=0$，得 $h(t)\ge0$. 因而 $g'(t)\ge0$. 从 $g(0)=0$，得 $g(t)\ge0$，即

$$
\int_0^t f^{\alpha}(x)\,\mathrm{d} x\le\left(\int_0^t f(x)\,\mathrm{d} x\right)^{\beta}.
$$

令 $t\to+\infty$，即得所证.

## 六、（本题 20 分）

对多项式 $f(x)$，记 $\mathrm{d}(f)$ 表示其最大和最小实根之间的距离. 设 $n\ge2$ 为自然数. 求最大实数 $C$，使得对任意所有根都是实数的 $n$ 次多项式 $f(x)$，都有

$$
\mathrm{d}(f')\ge C\,\mathrm{d}(f).
$$

**【解答】** $C_{\max}=\sqrt{1-\dfrac{2}{n} }$. 不妨设 $f(x)$ 的最小实根为 0，最大实根为 $a$. 设

$$
\begin{gathered}
    f(x)=(x-x_1)(x-x_2)\cdots(x-x_n),\\
    0=x_1\le x_2\le\cdots\le x_n=a.
  \end{gathered}
$$

先证以下引理：

**引理：**若存在 $2\le k,m\le n-1$ 使得 $x_k<x_m$，令

$$
x_k<x_k'\le x_m'<x_m \text{ 满足 } x_k+x_m=x_k'+x_m',
$$

令 $f_1(x)=(x-x_1')(x-x_2')\cdots(x-x_n')$，$x_i'=x_i$，$i\ne k,m$. 则 $\mathrm{d}(f_1')\le\mathrm{d}(f')$.

**证明：**注意到 $f(x)=f_1(x)-\delta F(x)$，其中

$$
F(x)=\frac{f_1(x)}{(x-x_k')(x-x_m')},\quad \delta=x_k'x_m'-x_kx_m>0.
$$

设 $\alpha,\beta$ 分别为 $f_1'(x)$ 的最大最小实根，则有

$$
f_1(\alpha)\le0,\quad f_1(\beta)(-1)^n\le0.
$$

由罗尔定理 $\alpha\ge x_m$，$\beta\le x_k$，并且

$$
f'(\alpha)=\delta\frac{(2\alpha-x_k'-x_m')}{(\alpha-x_k')^2(\alpha-x_m')^2}f_1(\alpha).
$$

则 $f'(\alpha)f_1(\alpha)\ge0$，故 $f'(\alpha)\le0$. 这表明 $f'(x)=0$ 的最大实根大于或等于 $\alpha$. 同理，$f'(x)=0$ 最小实根小于或等于 $\beta$. 引理证毕. 令

$$
g(x)=x(x-a)(x-b)^{n-2},\quad b=\frac{x_2+x_3+\cdots+x_{n-1} }{n-2}.
$$

由引理得到 $\mathrm{d}(f')\ge\mathrm{d}(g')$. 由于

$$
\begin{gathered}
g'(x)=(x-b)^{n-3}\left(nx^2-\big((n-1)a+2b\big)x+ab\right),\\
  \mathrm{d}(g')=\sqrt{a^2-\frac{2a^2}{n}+\left(\frac{a-2b}{n}\right)^2}\ge\sqrt{1-\frac{2}{n} }\,a.
\end{gathered}
$$

于是 $C$ 的最大值 $C_{\max}\ge\sqrt{1-\dfrac{2}{n} }$，且当 $f(x)=x(x-a)\left(x-\dfrac{a}{2}\right)^{n-2}$ 时，$\mathrm{d}(f')=\sqrt{1-\dfrac{2}{n} }\,\mathrm{d}(f)$.
