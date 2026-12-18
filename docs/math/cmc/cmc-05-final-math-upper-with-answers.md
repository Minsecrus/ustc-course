---
title: "第 5 届全国大学生数学竞赛决赛（数学类高年级组）试卷及参考解答"
---

# 第 5 届全国大学生数学竞赛决赛（数学类高年级组）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-05-final-math-upper) / [答案](/math/cmc/cmc-05-final-math-upper-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-05-final-math-upper-with-answers.pdf) · [⬇️ 下载 PDF（137 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-05-final-math-upper-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-05-final-math-upper/cmc-05-final-math-upper.tex) · [🗂️ 原合集（第 39-40 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 247-254 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（本题 15 分）

设 $S$ 为 $\mathbb{R}^3$ 中的抛物面 $z=\dfrac12\left(x^2+y^2\right)$，$P=(a,b,c)$ 为 $S$ 外一固定点，满足 $a^2+b^2>2c$. 过 $P$ 作 $S$ 的所有切线. 证明：这些切线的切点落在同一张平面上.

**【解答】** 设 $l$ 是过 $P$ 点的抛物面 $S$ 的一条切线，它的方向向量为 $V=(u,v,w)$，则切点可以表示为

$$
Q=P+tV=(a+tu,b+tv,c+tw),
$$

其中 $t$ 是二次方程 $2(c+tw)=(a+tu)^2+(b+tv)^2$，也就是

$$
\left(u^2+v^2\right)t^2+2(au+bv-w)t+\left(a^2+b^2-2c\right)=0
$$

的唯一重根.

这时，$(au+bv-w)^2=\left(u^2+v^2\right)\left(a^2+b^2-2c\right)$，得 $t=\dfrac{w-au-bv}{u^2+v^2}=\dfrac{a^2+b^2-2c}{w-au-bv}$. 于是切点 $Q=(X,Y,Z)=(a+tu,b+tv,c+tw)$ 满足

$$
aX+bY-Z=\left(a^2+b^2-c\right)+t(au+bv-w)=c.
$$

于是所有切点 $Q$ 落在平面 $ax+by-z=c$ 上.

## 二、（本题 15 分）

设实二次型 $f(x_1,x_2,x_3,x_4)=x^TAx$，其中

$$
x=\begin{pmatrix}x_1\\x_2\\x_3\\x_4\end{pmatrix},\quad
A=\begin{pmatrix}2&a_0&2&-2\\a&0&b&c\\d&e&0&f\\g&h&k&4\end{pmatrix},
$$

$a_0,a,b,c,d,e,f,g,h,k$ 皆为实数. 已知 $\lambda_1=2$ 是 $A$ 的一个几何重数为 3 的特征值. 试回答以下问题：

- (1) $A$ 能否相似于对角矩阵；若能，请给出证明；若不能，请给出例子；
- (2) 当 $a_0=2$ 时，试求 $f(x_1,x_2,x_3,x_4)$ 在正交变换下的标准型.

**【解答】** (1) 由于 $\operatorname{tr}(A)$ 是 $A$ 的特征值之和，得 $\lambda_1$ 的代数重数也是 3，而 $A$ 的另一特征值 $\lambda_2=0$，且 $\lambda_2=0$ 的代数重数为 1. 结果 $A$ 有四个线性无关的特征向量. 故 $A$ 可对角化.

(2) 由于 $\lambda_1=2$ 的重数为 3，故有

$$
\mathit{rank}(A-2E)=\mathit{rank}\begin{pmatrix}0&2&2&-2\\a&-2&b&c\\d&e&-2&f\\g&h&k&2\end{pmatrix}.
$$

进而 $a/0=-2/2=b/2=c/-2$，得 $a=0,b=-2,c=2$;

$d/0=e/2=-2/2=f/-2$，得 $d=0,e=-2,f=2$;

$g/0=h/2=k/2=2/-2$，得 $g=0,h=-2,k=-2$，

于是 $A=\begin{pmatrix}2&2&2&-2\\0&0&-2&2\\0&-2&0&2\\0&-2&-2&4\end{pmatrix}$. 注意到 $f(x_1,x_2,x_3,x_4)=x^TAx=x^TBx$，其中

$$
B=\frac{A+A^T}{2},\quad B=\begin{pmatrix}2&1&1&-1\\1&0&-2&0\\1&-2&0&0\\-1&0&0&4\end{pmatrix}.
$$

$B$ 的特征值为 $\lambda_1=2$（二重），$\lambda_{1,2}=1\pm2\sqrt3$（一重）. 故 $f(x_1,x_2,x_3,x_4)$ 在正交变换下的标准型为 $2y_1^2+2y_2^2+\left(1+2\sqrt3\right)y_3^2+\left(1-2\sqrt3\right)y_4^2$.

## 三、（本题 20 分）

设 $f(x)$ 是 $[0,+\infty)$ 上非负可导函数，

$$
f(0)=0,\ f'(x)\le\frac12.
$$

假设 $\displaystyle\int_0^{+\infty}f(x)\,\mathrm{d} x$ 收敛. 求证：对于任意 $\alpha>1$，$\displaystyle\int_0^{+\infty}f^{\alpha}(x)\,\mathrm{d} x$ 也收敛，并且

$$
\int_0^{+\infty}f^{\alpha}(x)\,\mathrm{d} x\le\left(\int_0^{+\infty}f(x)\,\mathrm{d} x\right)^{\beta},\quad \beta=\frac{\alpha+1}{2}.
$$

**【解答】** 令 $g(t)=\left(\displaystyle\int_0^t f(x)\,\mathrm{d} x\right)^{\beta}-\displaystyle\int_0^t f^{\alpha}(x)\,\mathrm{d} x$，则 $g(t)$ 可导，

$$
g'(t)=f(t)\left[\beta\left(\int_0^t f(x)\,\mathrm{d} x\right)^{\beta-1}-f^{\alpha-1}(t)\right].
$$

令 $h(t)=\beta^{\frac{1}{\beta-1} }\displaystyle\int_0^t f(x)\,\mathrm{d} x-f^2(t)$，则有 $h'(t)=f(t)\left[\beta^{\frac{1}{\beta-1} }-2f'(t)\right]$.

由于 $\beta>1$，$f'(x)\le\dfrac12$，我们有 $h'(t)\ge0$. 这说明 $h(t)$ 单调递增，从 $h(0)=0$，得 $h(t)\ge0$. 因而 $g'(t)\ge0$. 从 $g(0)=0$，得 $g(t)\ge0$，即

$$
\int_0^t f^{\alpha}(x)\,\mathrm{d} x\le\left(\int_0^t f(x)\,\mathrm{d} x\right)^{\beta}.
$$

令 $t\to+\infty$，即得所证.

## 四、（本题 20 分）

对多项式 $f(x)$，记 $\mathrm{d}(f)$ 表示其最大和最小实根之间的距离. 设 $n\ge2$ 为自然数. 求最大实数 $C$，使得对任意所有根都是实数的 $n$ 次多项式 $f(x)$，都有

$$
\mathrm{d}(f')\ge C\,\mathrm{d}(f).
$$

**【解答】** $C_{\max}=\sqrt{1-\dfrac2n}$. 不妨设 $f(x)$ 的最小实根为 0，最大实根为 $a$. 设

$$
\begin{gathered}
f(x)=(x-x_1)(x-x_2)\cdots(x-x_n),\\
0=x_1\le x_2\le\cdots\le x_n=a.
\end{gathered}
$$

先证以下引理：

***引理***：若存在 $2\le k,m\le n-1$ 使得 $x_k<x_m$，令 $x_k<x_k'\le x_m'<x_m$ 满足 $x_k+x_m=x_k'+x_m'$，令

$$
f_1(x)=(x-x_1')(x-x_2')\cdots(x-x_n'),\quad x_i'=x_i,\ i\ne k,m.
$$

则 $\mathrm{d}(f_1')\le\mathrm{d}(f')$.

***证明***：注意到 $f(x)=f_1(x)-\delta F(x)$，其中

$$
F(x)=\frac{f_1(x)}{(x-x_k')(x-x_m')},\quad \delta=x_k'x_m'-x_kx_m>0.
$$

设 $\alpha,\beta$ 分别为 $f_1'(x)$ 的最大最小实根，则有 $f_1(\alpha)\le0$，$f_1(\beta)(-1)^n\le0$. 由罗尔定理 $\alpha\ge x_m$，$\beta\le x_k$，并且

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
g'(x)=(x-b)^{n-3}\Big(nx^2-\big((n-1)a+2b\big)x+ab\Big),\\
\mathrm{d}(g')=\sqrt{a^2-\frac{2a^2}{n}+\left(\frac{a-2b}{n}\right)^2}\ge\sqrt{1-\frac2n}\,a.
\end{gathered}
$$

于是 $C$ 的最大值 $C_{\max}\ge\sqrt{1-\dfrac2n}$，且当 $f(x)=x(x-a)\left(x-\dfrac a2\right)^{n-2}$ 时，

$$
\mathrm{d}(f')=\sqrt{1-\frac2n}\,\mathrm{d}(f).
$$

## 五、（常微分方程 15 分）

设 $f(x,y)$ 为 $[a,b]\times R$ 上关于 $y$ 单调下降的二元函数. 设 $y=y(x)$，$z=z(x)$ 是可微函数，且满足：

$$
y'=f(x,y),\ z'\le f(x,z),\ x\in[a,b]
$$

已知 $z(a)\le y(a)$. 求证：$z(x)\le y(x)$，$x\in[a,b]$.

**【解答】** 用反证法. 设存在 $x_0\in[a,b]$ 使得 $z(x_0)>y(x_0)$.

令 $M=\{x\in[a,b]\mid z(x)>y(x)\}$，则 $M$ 为 $[a,b]$ 的非空开子集. 故存在开区间 $(\alpha,\beta)\subset M$ 满足

$$
y(\alpha)=z(\alpha),\ z(x)>y(x),\ x\in(\alpha,\beta).
$$

这推出 $z(x)-y(x)$ 单调不增，故 $z(x)-y(x)\le z(a)-y(a)=0$. 矛盾.

## 六、（复变函数 15 分）

设 $D=\{z\in C:|z|<1\}$ 是单位圆盘，非常数函数 $f(z)$ 在 $\bar D$ 上解析，且当 $|z|=1$ 时，$|f(z)|=1$. 证明：$f(D)=D$.

**【解答】** 因为当 $|z|=1$ 时，$|f(z)|=1$，所以根据极大模原理，在 $D$ 上 $|f(z)|<1$，即 $f(D)\subset D$.

若存在 $a\in D$ 使得 $a\notin f(D)$，则函数 $g(z)=\dfrac{1-\bar af(z)}{f(z)-a}$ 以及 $1/g(z)$ 在 $D$ 上解析，并容易验证当 $|z|=1$ 时，$|g(z)|=1$. 因此，根据极大模原理，在 $D$ 上有 $|g(z)|\le1$，$|1/g(z)|\le1$，这说明在 $D$ 上有 $|g(z)|=1$. 因为模为常数的解析函数是常数，所以 $g(z)$ 在 $D$ 上为常数，从而 $f(z)$ 在 $D$ 上为常数，这与题设矛盾. 这就证明了 $f(D)=D$.

## 七、（实变函数 15 分）

设 $E_k$ 是一列可测集，$f\in L_{\left(\bigcup_{k=1}^{\infty}E_k\right)}$.

1. 令 $A=\varlimsup\limits_{k\to\infty}E_k$，证明 $\displaystyle\int_A f(x)\,\mathrm{d} m=\lim_{n\to\infty}\int_{\bigcup_{k=n}^{\infty}E_k}f(x)\,\mathrm{d} m$.
2. 令 $B=\varliminf\limits_{k\to\infty}E_k$，证明 $\displaystyle\int_B f(x)\,\mathrm{d} m=\lim_{n\to\infty}\int_{\bigcap_{k=n}^{\infty}E_k}f(x)\,\mathrm{d} m$.
3. 如果 $\{E_k\}$ 是单调的. 求证：$\lim\limits_{k\to\infty}E_k=E$ 存在，且有

   $$
   \int_E f(x)\,\mathrm{d} m=\lim_{k\to\infty}\int_{E_k}f(x)\,\mathrm{d} m.
   $$

**【解答】** 1) $A=\varlimsup\limits_{k\to\infty}E_k=\bigcap_{n=1}^{\infty}\bigcup_{k=n}^{\infty}E_k=\bigcap_{n=1}^{\infty}F_n$. 其中 $F_n=\bigcup_{k=n}^{\infty}E_k$，则

$$
F_1\supset F_2\supset\cdots\supset F_n\supset F_{n+1}\supset\cdots
$$

因为 $f\in L_{\left(\bigcup_{k=1}^{\infty}E_k\right)}\Rightarrow f\in L_{F_n},\ \forall n\ge1\Rightarrow f\in L_A$. 令

$$
f_n(x)=\begin{cases}f(x),&x\in F_n,\\0,&x\notin F_n.\end{cases}
$$

i) $f_n(x)$ 可测，$\forall n\ge1$;

ii) $\lim\limits_{n\to\infty}f_n(x)=f(x)\chi_A(x)$，$x\in R$;  $x\in R$，若 $x\in A$，则 $f(x)\chi_A(x)=f(x)$，又

$$
x\in A=\bigcap\nolimits_{n=1}^{\infty}F_n,\ \forall n\ge1,\ f_n(x)=f(x).
$$

故 $\lim\limits_{n\to\infty}f_n(x)=f(x)\chi_A(x)$.

若 $x\notin A$，$f(x)\chi_A(x)=0$. 而

$$
\begin{gathered}
x\notin A=\bigcap\nolimits_{n=1}^{\infty}F_n,\ \exists n_0,\ x\notin F_{n_0},\quad \{F_n\}\downarrow,\ \forall n\ge n_0,\ x\notin F_n,\\
f_n(x)=0,\ \text{即}\ \lim_{n\to\infty}f_n(x)=f(x)\chi_A(x).
\end{gathered}
$$

故 $\lim\limits_{n\to\infty}f_n(x)=f(x)\chi_A(x)$.

iii) $|f_n(x)|\le|f(x)|\chi_{F_1}(x),\ \forall n\ge1$，且 $|f(x)|\chi_{F_1}(x)\in L_R$.

由控制收敛定理，$\displaystyle\lim_{n\to\infty}\int_R f_n(x)\,\mathrm{d} m=\int_R\lim_{n\to\infty}f_n(x)\,\mathrm{d} m$. 即

$$
\begin{aligned}
\lim_{n\to\infty}\int_{\bigcup_{k=n}^{\infty}E_k}f(x)\,\mathrm{d} m&=\lim_{n\to\infty}\int_{F_n}f(x)\,\mathrm{d} m\\
&=\int_R f(x)\chi_A(x)\,\mathrm{d} m=\int_A f(x)\,\mathrm{d} m
\end{aligned}
$$

2) $B=\varliminf\limits_{k\to\infty}E_k=\bigcup_{n=1}^{\infty}\bigcap_{k=n}^{\infty}E_k=\bigcup_{n=1}^{\infty}F_n$. 其中 $F_n=\bigcap_{k=n}^{\infty}E_k$，则

$$
\begin{aligned}
&F_1\subset F_2\subset\cdots\subset F_n\subset F_{n+1}\subset\cdots f\in L_{\left(\bigcup_{k=1}^{\infty}E_k\right)}\\
&\Rightarrow f\in L_{F_n},\ \forall n\ge1\Rightarrow f\in L_B.
\end{aligned}
$$

令 $f_n(x)=\begin{cases}f(x),&x\in F_n,\\0,&x\notin F_n.\end{cases}$

i) $f_n(x)$ 可测，$\forall n\ge1$;

ii) $\lim\limits_{n\to\infty}f_n(x)=f(x),\ x\in B$;

iii) $|f_n(x)|\le|f(x)|,\ x\in B$ 且 $|f(x)|\chi_{F_1}(x)\in L_R$.

由控制收敛定理，$\displaystyle\lim_{n\to\infty}\int_B f_n(x)\,\mathrm{d} m=\int_B f(x)\,\mathrm{d} m$. 即

$$
\begin{aligned}
\lim_{n\to\infty}\int_{\bigcap_{k=n}^{\infty}E_k}f(x)\,\mathrm{d} m&=\lim_{n\to\infty}\int_{F_n}f(x)\,\mathrm{d} m\\
&=\lim_{n\to\infty}\int_B f_n(x)\,\mathrm{d} m=\int_B f(x)\,\mathrm{d} m.
\end{aligned}
$$

3) 若 $\{E_k\}\uparrow\Rightarrow\lim\limits_{k\to\infty}E_k=\varlimsup\limits_{k\to\infty}E_k=\varliminf\limits_{k\to\infty}E_k=\bigcup_{k=1}^{\infty}E_k=E$. 由 2)，$F_n=\bigcap_{k=n}^{\infty}E_k=E_n$，

$$
\int_E f(x)\,\mathrm{d} m=\lim_{n\to\infty}\int_{F_n}f(x)\,\mathrm{d} m=\lim_{n\to\infty}\int_{E_n}f(x)\,\mathrm{d} m.
$$

若 $\{E_k\}\downarrow\Rightarrow\lim\limits_{k\to\infty}E_k=\varlimsup\limits_{k\to\infty}E_k=\varliminf\limits_{k\to\infty}E_k=\bigcap_{k=1}^{\infty}E_k=E$. 由 1) $F_n=\bigcup_{k=n}^{\infty}E_k=E_n$，

$$
\int_E f(x)\,\mathrm{d} m=\lim_{n\to\infty}\int_{F_n}f(x)\,\mathrm{d} m=\lim_{n\to\infty}\int_{E_n}f(x)\,\mathrm{d} m.
$$

## 八、（微分几何 15 分）

设 $\Gamma$ 是三维欧氏空间中一张平面上的一条抛物线，$l$ 是 $\Gamma$ 的准线. 将 $\Gamma$ 绕其准线 $l$ 旋转一周，得到旋转曲面 $S$. 求 $S$ 的两个主曲率的比值.

**【解答】** 在空间选取坐标系，使得准线 $l$ 为 $z$-轴，抛物线 $\Gamma$ 落在 $Oxz$ 平面上，且抛下顶点为 $P=(p,0,0)$，焦点为 $F=(2p,0,0)$. 由于抛物线上的任意点 $X=(x,0,z)$ 满足 $|XF|=x$，我们得到 $(x-2p)^2+z^2=x^2$. 故抛物线方程为 $x=p+\dfrac{1}{4p}z^2$. 记 $f(z)=p+\dfrac{1}{4p}z^2$，这是旋转面 $S$ 的方程可表示为

$$
\begin{aligned}
\gamma&=\gamma(z,\theta)=\big(f(z)\cos\theta,f(z)\sin\theta,z\big),\ \theta\in[0,2\pi],\ z\in R\\
\gamma_\theta&=\big(-f(z)\sin\theta,f(z)\cos\theta,0\big),\\
\gamma_z&=\big(f'(z)\cos\theta,f'(z)\sin\theta,1\big),
\end{aligned}
$$

则 $S$ 的单位法向量为

$$
\begin{aligned}
\vec n&=\frac{1}{\sqrt{f'(z)^2+1} }\big(\cos\theta,\sin\theta,-f'(z)\big),\\
\gamma_{\theta\theta}&=\big(-f(z)\cos\theta,-f(z)\sin\theta,0\big),\\
\gamma_{\theta z}&=\big(-f'(z)\sin\theta,f'(z)\cos\theta,0\big),\\
\gamma_{zz}&=\big(f''(z)\cos\theta,f''(z)\sin\theta,0\big),
\end{aligned}
$$

于是，旋转面的第一基本形式 $I=E\,\mathrm{d}\theta^2+2F\,\mathrm{d}\theta\,\mathrm{d} z+G\,\mathrm{d} z^2$ 和第二基本形式 $\mathit{II}=L\,\mathrm{d}\theta^2+2M\,\mathrm{d}\theta\,\mathrm{d} z+N\,\mathrm{d} z^2$ 为

$$
\begin{gathered}
E=f(x)^2,\ F=0,\ G=f'(z)^2+1\\
L=-\frac{f(z)}{\sqrt{f'(z)^2+1} },\ M=0,\ N=\frac{f''(z)}{\sqrt{f'(z)^2+1} }
\end{gathered}
$$

因为 $k_1=L/E$，$k_2=N/G$，我们得到

$$
\frac{k_1}{k_2}=LG/EN=-\frac{f'(z)^2+1}{f(z)f''(z)}=-2.
$$

**【注】**根据 $k_1,k_2$ 的不同排序，也可以是 $\dfrac{k_1}{k_2}=-\dfrac12$.

## 九、（概率统计 15 分）

一只盒子中装有标上 1 到 $N$ 的 $N$ 张票券，有放回地一张一张的抽取，若我们想收集 $r$ 张不同的票券，则要期望抽多少次才能得到它们？当然假设取得每张票券是等可能的，各次抽取是独立的.

**【解答】** 这个问题可以看作是一种等待时间问题. 我们等待第 $r$ 张新票券出现. 以 $\xi_1,\xi_2,\cdots$ 依次表示对一张新票券的等待时间. 因为第一次抽到的总是新的，所以 $\xi_1=1$. 于是 $\xi_2$ 就是抽到任一张不同于第一张抽出的那张票券的等待时间. 由于这次抽时仍有 $N$ 张票券，但新的只有 $N-1$ 张，因此成功的概率为 $p=\dfrac{N-1}{N}$. 于是 $\xi_2$ 的分布列为

$$
P(\xi_2=n)=\frac{N-1}{N}\left(\frac1N\right)^{n-1},\ n=1,2,\cdots
$$

从而 $E\xi_2=\displaystyle\sum_{n=1}^{\infty}n\frac{N-1}{N}\left(\frac1N\right)^{n-1}=\left(1-\frac1N\right)\cdot\frac{1}{\left(1-\frac1N\right)^2}=\frac{N}{N-1}$.

在收集到这两张不同的票券之后，对第三张新票券的等待时间其成功的概率为 $p=\dfrac{N-2}{N}$. 因此

$$
E\xi_3=\frac{N}{N-2}.
$$

以此类推，对 $1\le r\le N$，有

$$
\begin{aligned}
E(\xi_1+\cdots+\xi_r)&=\frac NN+\frac{N}{N-1}+\cdots+\frac{N}{N-r+1}\\
&=N\left(\frac1N+\cdots+\frac{1}{N-r+1}\right).
\end{aligned}
$$

特别，若 $r=N$ 时，则

$$
E(\xi_1+\cdots+\xi_N)=N\left(1+\frac12+\cdots+\frac1N\right)
$$

当 $N$ 时偶数，$r=N/2$ 时，则

$$
E\left(\xi_1+\cdots+\xi_{\frac N2}\right)=N\left(\frac{1}{\frac N2+1}+\cdots+\frac1N\right)
$$

由欧拉公式 $1+\dfrac12+\cdots+\dfrac1N=\ln N+C+\varepsilon_N$，其中 $C$ 是欧拉常数，$\varepsilon_N$ 为 $N$ 趋于无穷时的无穷小量. 由于 $\displaystyle\lim_{N\to\infty}\frac{1}{\ln N}\left(1+\frac12+\cdots+\frac1N\right)=1$. 于是当 $N$ 充分大时，我们可以近似公式

$$
1+\frac12+\cdots+\frac1N\approx\ln N.
$$

因而 $E(\xi_1+\cdots+\xi_N)=N\left(1+\dfrac12+\cdots+\dfrac1N\right)\approx N\ln N$.

$$
\begin{aligned}
E\left(\xi_1+\cdots+\xi_{\frac N2}\right)&=N\left(\frac{1}{\frac N2+1}+\cdots+\frac1N\right)\\
&=2r\left(\frac{1}{r+1}+\cdots+\frac{1}{2r}+1+\frac12+\cdots+\frac1r\right)-2r\left(1+\frac12+\cdots+\frac1r\right)\\
&\approx2r\ln2r-2r\ln r=N\ln2,
\end{aligned}
$$

即 $E\left(\xi_1+\cdots+\xi_{\frac N2}\right)\approx N\ln2\approx0.69315N$. 这说明如果只要收集一半票券，或只要稍多于票半数的抽取次数即可.

## 十、（抽象代数 15 分）

设群 $G=AB$，其中 $A,B$ 均为 $G$ 的 Abel 子群，且 $AB=BA$. $\forall g_1,g_2\in G$，用 $[g_1,g_2]$ 表示换位子，即 $[g_1,g_2]=g_1g_2g_1^{-1}g_2^{-1}$，$G'$ 表示 $G$ 的换位子群（即由 $G$ 的换位子所生成的子群）. 证明：

- (a) $\forall a,x\in A$，$\forall b,y\in B$ 有下式成立：

  $$
  \left[x^{-1},y^{-1}\right][a,b]\left[x^{-1},y^{-1}\right]^{-1}=[a,b].
  $$

- (b) $G'$ 为 Abel 群.

**【解答】** (a) 在(a)的条件下，要证明结论，既要证明

$$
x^{-1}y^{-1}xyaba^{-1}b^{-1}y^{-1}x^{-1}yx=aba^{-1}b^{-1}.
$$

由已知 $AB=BA$ 可得，存在 $A$ 中的元素 $a^*,x^*$，$B$ 中的元素 $b^*,y^*$ 使得 $ya=a^*y^*$，$xb=b^*x^*$. 于是有

$$
\begin{aligned}
(1)\ yaba^{-1}b^{-1}y^{-1}&=a^*y^*ba^{-1}b^{-1}y^{-1}\quad(\text{由 }ya=a^*y^*)\\
&=a^*by^*a^{-1}b^{-1}y^{-1}=a^*ba^{*-1}yb^{-1}y^{-1}\quad(\text{由 }y^*a^{-1}=a^{*-1}y)\\
&=a^*ba^{*-1}b^{-1}=[a^*,b].
\end{aligned}
$$

(2) 类似可证：$x[a^*,b]x^{-1}=[a^*,b^*]$， $y^{-1}[a^*,b^*]y=[a,b^*]$，$x^{-1}[a,b^*]x=[a,b]$. 如所需(a)获证.

(b) 任取 $G$ 的一个换位子 $[a_1b_1,b_2a_2]$，$a_i\in A$，$b_i\in B$，$i=1,2$，有

$$
\begin{aligned}
[a_1b_1,b_2a_2]&=a_1b_1b_2a_2b_1^{-1}a_1^{-1}a_2^{-1}b_2^{-1}=a_1b_1\underbrace{a_1^{-1}b_1^{-1} }\,\underbrace{b_1a_1}\,b_2a_2b_1^{-1}a_1^{-1}a_2^{-1}b_2^{-1}\\
&=[a_1,b_1]b_1a_1b_2\underbrace{a_1^{-1}b_2^{-1}b_2a_1}\,a_2b_1^{-1}a_1^{-1}a_2^{-1}b_2^{-1}\\
&=[a_1,b_1]b_1a_1b_2a_1^{-1}b_2^{-1}\underbrace{b_1^{-1}b_1}\,b_2a_1a_2b_1^{-1}a_1^{-1}a_2^{-1}b_2^{-1}\\
&=[a_1,b_1][a_1^*,b_2]\underbrace{b_1b_2a_1a_2b_1^{-1} }\,a_1^{-1}a_2^{-1}b_2^{-1}\\
&=[a_1,b_1][a_1^*,b_2]\underbrace{b_1b_2a_1a_2b_1^{-1}a_2^{-1}a_1^{-1}b_1b_1^{-1}b_2^{-1} }\\
&=[a_1,b_1][a_1^*,b_2]\left[(a_1a_2)^*,b_1^{-1}\right]
\end{aligned}
$$

其中 $(a_1a_2)^*$ 为 $A$ 中的某元. 这样，$G'=\big\langle\{[a,b]:a\in A,b\in B\}\big\rangle$，从而由(a)可知，$G'$ 为 Abel 群.

## 十一、（数值分析 15 分）

给定多项式序列

$$
\begin{aligned}
&T_0(x)=1,\ T_1(x)=x,\\
&T_{n+1}(x)=2xT_n(x)-T_{n-1}(x),\ n=1,2,\cdots
\end{aligned}
$$

求证：

- (1) 当 $x\in[-1,1]$ 时，$T_n(x)=\cos(n\arccos x)$.
- (2) 设 $C[-1,1]$ 是区间 $[-1,1]$ 上连续函数构成的内积空间，其中内积定义为

  $$
  \langle f,g\rangle:=\int_{-1}^{1}\frac{f(x)g(x)}{\sqrt{1-x^2} }\,\mathrm{d} x,
  $$

  则 $T_n(x)$ 是该内积空间的正交多项式，即当 $n\ne m$ 时，$\langle T_n(x),T_m(x)\rangle=0$.
- (3) 设 $P(x)$ 是次数为 $n$ 的首项系数为 1 的多项式，求证：$\|P(x)\|_\infty\ge\dfrac{1}{2^{n-1} }$ 且等号成立当且仅当 $P(x)=\dfrac{1}{2^{n-1} }T_n(x)$，这里 $\|P(x)\|_\infty=\max\limits_{x\in[-1,1]}|P(x)|$.

**【解答】** (1) 用归纳法. 当 $n=0,1$ 时，结论显然成立.

设 $n\le k$ 时，$T_n(x)=\cos(n\arccos x)$. 当 $n=k+1$ 时，令 $x=\cos\theta$，则

$$
\begin{aligned}
T_{k+1}(x)&=2xT_k(x)-T_{k-1}(x)=2\cos\theta\cos(k\theta)-\cos\big((k-1)\theta\big)\\
&=\cos\big((k+1)\theta\big)=\cos\big((k+1)\arccos x\big)
\end{aligned}
$$

(2) $\langle T_n(x),T_m(x)\rangle=\displaystyle\int_{-1}^{1}\frac{T_n(x)T_m(x)}{\sqrt{1-x^2} }\,\mathrm{d} x$. 令 $x=\cos\theta$，上述积分化为

$$
\int_{\pi}^{0}\frac{\cos(n\theta)\cos(m\theta)}{\sin\theta}\,\mathrm{d}(\cos\theta)=\int_0^{\pi}\cos(n\theta)\cos(m\theta)\,\mathrm{d}\theta
$$

当 $n\ne m$ 时，上述积分为 0.

(3) 注意以下事实：$T_n(x)$ 是首项系数为 $2^{n-1}$ 的 $n$ 次多项式，$\|T_n(x)\|_\infty=1$，且 $T_n(x)$ 在 $x_k=\cos\left(\dfrac{k\pi}{n}\right)$ 处达到极值，即 $T_n(x_k)=(-1)^k$，$k=0,1,\cdots,n$.

现假设 $\|p(x)\|_\infty<\dfrac{1}{2^{n-1} }$，考虑函数 $q(x)=p(x)-\dfrac{1}{2^{n-1} }T_n(x)$，则 $q(x)$ 在 $x_k$ 处的符号与 $T_n(x)$ 在 $x_k$ 处的符号相反，即为 $(-1)^{k+1}$，$k=0,1,\cdots,n$. 于是 $q(x)$ 至少有 $n$ 个零点. 但 $q(x)$ 次数小于 $n$，这是不可能的！因此，

$$
\|p(x)\|_\infty\ge\frac{1}{2^{n-1} }.
$$

当 $\|p(x)\|_\infty=\dfrac{1}{2^{n-1} }$ 时，可证 $q(z)$ 至少有 $n$ 个零点，从而 $q(x)\equiv0$，即

$$
p(x)=\frac{1}{2^{n-1} }T_n(x).
$$
