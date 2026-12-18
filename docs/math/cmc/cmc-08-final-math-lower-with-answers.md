---
title: "第 8 届全国大学生数学竞赛决赛（数学类低年级组）试卷及参考解答"
---

# 第 8 届全国大学生数学竞赛决赛（数学类低年级组）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-08-final-math-lower) / [答案](/math/cmc/cmc-08-final-math-lower-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-08-final-math-lower-with-answers.pdf) · [⬇️ 下载 PDF（99 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-08-final-math-lower-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-08-final-math-lower/cmc-08-final-math-lower.tex) · [🗂️ 原合集（第 47 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 276-280 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题

- (1) 设 $x^4+3x^2+2x+1=0$ 的 4 个根为 $\alpha_1,\alpha_2,\alpha_3,\alpha_4$，则

  $$
  \begin{vmatrix}
  \alpha_1 & \alpha_2 & \alpha_3 & \alpha_4\\
  \alpha_2 & \alpha_3 & \alpha_4 & \alpha_1\\
  \alpha_3 & \alpha_4 & \alpha_1 & \alpha_2\\
  \alpha_4 & \alpha_1 & \alpha_2 & \alpha_3
  \end{vmatrix}=\underline{ }.
  $$

  **【解答】** $0$.

  因为该多项式无 3 次项，故 4 个根之和为 0. 行列式的每一列加到第一列即可得到行列式的值为 0.

- (2) 设 $a$ 为实数，关于 $x$ 的方程 $3x^4-8x^3-30x^2+72x+a=0$ 有虚根的充分必要条件是 $a$ 满足 ______ .

  **【解答】** $a>27$ 或 $a<-37$.

  记 $f(x)=3x^4-8x^3-30x^2+72x+a$，则

  $$
  \begin{aligned}
  f'(x)&=12x^3-24x^2-60x+72=12\left(x^3-2x^2-5x+6\right)\\
  &=12(x-1)(x-3)(x+2)
  \end{aligned}
  $$

  $f(x)$ 在 $-2$ 和 $3$ 取得极小值 $-152+a$ 和 $-27+a$. $f(x)$ 在 $1$ 取得极大值 $37+a$. 因此，当且仅当 $a>27$ 或 $a<-37$ 时方程有虚根.

- (3) 计算曲面积分 $I=\displaystyle\iint\limits_S\frac{ax\,\mathrm{d} y\,\mathrm{d} z+(z+a)^2\,\mathrm{d} x\,\mathrm{d} y}{\sqrt{x^2+y^2+z^2} }$（$a>0$ 为常数），其中 $S: z=-\sqrt{a^2-x^2-y^2}$，取上侧，则 $I=$ ______ .

  **【解答】** $-\dfrac\pi2a^3$.

  令曲面 $S_1:\begin{cases}x^2+y^2\leq a^2\\ z=0\end{cases}$ 取下侧，则 $S_1\cup S$ 为闭下半球面的内侧. 设其内部区域为 $\Omega$，令 $D$ 为 $xOy$ 平面上的圆域 $x^2+y^2\leq a^2$，则利用高斯公式，得

  $$
  \begin{aligned}
  I&=\frac1a\left\{\iint\limits_{S\cup S_1}-\iint\limits_{S_1}\left[ax\,\mathrm{d} y\,\mathrm{d} z+(z+a)^2\,\mathrm{d} x\,\mathrm{d} y\right]\right\}\\
  &=\frac1a\left\{-\iiint\limits_{\Omega}(3a+2z)\,\mathrm{d} V+\iint\limits_{D}a^2\,\mathrm{d} x\,\mathrm{d} y\right\}\\
  &=\frac1a\left\{-2\pi a^4-2\iiint\limits_{\Omega}z\,\mathrm{d} V+\pi a^4\right\}\\
  &=-\pi a^3-\frac2a\int_0^{2\pi}\mathrm{d}\theta\int_0^ar\,\mathrm{d} r\int_{-\sqrt{a^2-r^2} }^{0}z\,\mathrm{d} z=-\frac\pi2a^3.
  \end{aligned}
  $$

- (4) 记两个特征值为 1，2 的 2 阶实对称矩阵的全体为 $\Gamma$. $\forall A\in\Gamma$，$a_{12}$（原文如此）表示 $A$ 的 $(2,1)$ 位置元素，则集合 $\bigcup\limits_{A\in\Gamma}\{a_{21}\}$ 的最小元等于 ______ .

  **【解答】** $-\dfrac12$.

  $A=Q\begin{pmatrix}1&0\\0&2\end{pmatrix}Q^T$，$Q$ 可以表示为 $\begin{pmatrix}\cos t&-\sin t\\ \sin t&\cos t\end{pmatrix}$ 或 $\begin{pmatrix}\cos t&\sin t\\ \sin t&-\cos t\end{pmatrix}$，所以 $a_{21}=-\sin t\cos t$，立即得到结果.

## 第二题

在空间直角坐标系中设旋转抛物面 $\Gamma$ 的方程为 $z=\dfrac12\left(x^2+y^2\right)$. 设 $P$ 为空间中的平面，它交抛物面 $\Gamma$ 于交线 $C$. 问：$C$ 是何种类型的曲线？证明你的结论.

**【解答】** 交线为抛物线或椭圆.

(1) 如果平面 $P$ 平行于 $z$-轴，则相交曲线 $C=\Gamma\cap P$ 可以经过以 $z$-为旋转轴的旋转，使得 $P$ 平行于 $yz$-平面，$C$ 的形式不变. 所以可不妨设 $P$ 的方程为 $x=c$，交线 $C$ 的方程为

$$
z=\frac12\left(c^2+y^2\right).
$$

将 $C$ 投影到 $yz$-平面上，得到抛物线 $z-\dfrac{c^2}{2}=\dfrac12y^2$. 由于平面 $P$ 平行于 $yz$-平面，故交线为抛物线.

(2) 如果平面 $P$ 不平行于 $z$-轴，设 $P$ 的方程为 $z=ax+by+c$. 代入 $\Gamma$ 的方程 $z=\dfrac12\left(c^2+y^2\right)$（原文如此），得

$$
(x-a)^2+(y-b)^2=a^2+b^2+2c:=R^2
$$

将 $C=\Gamma\cap P$ 垂直投影到 $xy$-平面，得到圆周

$$
(x-a)^2+(y-b)^2=R^2
$$

令 $Q$ 是以这个圆为底的圆柱，则 $C$ 也是圆柱 $Q$ 与平面 $P$ 的交线. 在圆柱 $Q$ 中从上或从下放置半径为 $R$ 的球体，它与平面 $P$ 相切于 $F_1,F_2$，与圆柱 $Q$ 相交于圆 $D_1,D_2$. 对 $C=Q\cap P$ 上的任意一点 $A$，过 $A$ 点的圆柱母线交圆 $D_1$ 于 $B_1$，交圆 $D_2$ 于 $B_2$，则线段 $B_1B_2$ 为定长. 这时，由于球的切线长相等，得到 $|AF_1|+|AF_2|=|AB_1|+|AB_2|=|B_1B_2|$ 为常数，故曲线 $C$ 为椭圆.

## 第三题

证明题：设 $n$ 阶方阵 $A,B$ 满足：秩 $(ABA)=$ 秩 $(B)$. 证明：$AB$ 与 $BA$ 相似.

**【解答】** 设 $A=P\begin{pmatrix}I_r&O\\O&O\end{pmatrix}Q$，$B=Q^{-1}\begin{pmatrix}B_1&B_2\\B_3&B_4\end{pmatrix}P^{-1}$. 其中 $P$，$Q$ 为可逆方阵，$B_1$ 为 $r$ 阶方阵，则有

$$
AB=P\begin{pmatrix}B_1&B_2\\O&O\end{pmatrix}P^{-1},\quad BA=Q^{-1}\begin{pmatrix}B_1&O\\B_3&O\end{pmatrix}Q,\quad ABA=P\begin{pmatrix}B_1&O\\O&O\end{pmatrix}Q
$$

由 $\operatorname{rank} ABA=\operatorname{rank} B_1=\operatorname{rank} B$ 可得，存在矩阵 $X,Y$ 使得 $B_2=B_1X$，$B_3=YB_1$，从而有

$$
\begin{gathered}
AB=P\begin{pmatrix}I&-X\\O&I\end{pmatrix}\begin{pmatrix}B_1&O\\O&O\end{pmatrix}\begin{pmatrix}I&X\\O&I\end{pmatrix}P^{-1}\\
BA=Q^{-1}\begin{pmatrix}I&O\\Y&I\end{pmatrix}\begin{pmatrix}B_1&O\\O&O\end{pmatrix}\begin{pmatrix}I&O\\-Y&I\end{pmatrix}Q
\end{gathered}
$$

因此，$AB$ 与 $BA$ 相似.

## 第四题

对 $R$ 上无穷次可微的（复值）函数 $\varphi(x)$，称 $\varphi\in\mathscr{S}$，如果 $\forall m,k\geq0$ 成立

$$
\sup_{x\in R}\left|x^m\varphi^{(k)}(x)\right|<+\infty.
$$

若 $f\in\mathscr{S}$，可定义 $\hat f(x)=\displaystyle\int_Rf(y)\mathrm{e}^{-2\pi ixy}\,\mathrm{d} y\ (\forall x\in R)$. 证明：$\hat f\in\mathscr{S}$，且 $f(x)=\displaystyle\int_R\hat f(y)\mathrm{e}^{2\pi ixy}\,\mathrm{d} y\ (\forall x\in R)$.

**【解答】** 由于 $f\in\mathscr{S}$，因此存在 $M_1>0$ 使得

$$
\left|2\pi ixf(x)\right|\leq\frac{M_1}{x^2+1},\ \forall x\in R\tag{1}
$$

这样 $\displaystyle\int_R(-2\pi iy)f(y)\mathrm{e}^{-2\pi ixy}\,\mathrm{d} y$ 关于 $x\in R$ 一致收敛，从而可得

$$
\frac{\mathrm{d}\hat f(x)}{\mathrm{d}x}=\int_R-2\pi iyf(y)\mathrm{e}^{-2\pi ixy}\,\mathrm{d} y.\tag{2}
$$

同理可得

$$
\frac{\mathrm{d}^n\hat f(x)}{\mathrm{d}x^n}=\int_R(-2\pi iy)^nf(y)\mathrm{e}^{-2\pi ixy}\,\mathrm{d} y.\tag{3}
$$

利用分部积分法可得

$$
\left(f^{(n)}\right)^{\wedge}(x)=(2\pi ix)^n\hat f(x),\ \forall n\geq0\tag{4}
$$

结合 (3)(4) 并利用 $f\in\mathscr{S}$，可得对任何 $m,k\geq0$，有

$$
x^m\frac{\mathrm{d}^k\hat f(x)}{\mathrm{d}x^k}=\frac{1}{(2\pi i)^m}\int_R\frac{\mathrm{d}^m\left((-2\pi iy)^kf(y)\right)}{\mathrm{d}y^m}\mathrm{e}^{-2\pi ixy}\,\mathrm{d} y
$$

在 $R$ 上有界. 从而 $\hat f\in\mathscr{S}$. 于是 $\displaystyle\int_{-\infty}^{+\infty}\hat f(y)\mathrm{e}^{2\pi ixy}\,\mathrm{d} y$ 收敛，

$$
\begin{aligned}
\int_{-A}^{A}\hat f(y)\mathrm{e}^{2\pi ixy}\,\mathrm{d} y&=\int_{-A}^{A}\mathrm{d}y\int_{-\infty}^{+\infty}f(t)\mathrm{e}^{2\pi i(x-t)y}\,\mathrm{d} t\\
&=\int_{-A}^{A}\mathrm{d}y\int_{-\infty}^{+\infty}f(x-t)\mathrm{e}^{2\pi ity}\,\mathrm{d} t\\
&=\int_{-\infty}^{+\infty}\mathrm{d}t\int_{-A}^{A}f(x-t)\mathrm{e}^{2\pi ity}\,\mathrm{d} t=\int_{-\infty}^{+\infty}f(x-t)\frac{\sin(2\pi At)}{\pi t}\,\mathrm{d} t\\
&=\int_{-\infty}^{+\infty}\frac{f(x-t)-f(x)}{\pi t}\sin(2\pi At)\,\mathrm{d} t+f(x)\qquad\text{(5)}
\end{aligned}
$$

由于 $f\in\mathscr{S}$ 易得积分 $\displaystyle\int_{-\infty}^{+\infty}\left|\frac{f(x-t)-f(x)}{\pi t}\right|\,\mathrm{d} t$ 收敛，从而由黎曼引理可得

$$
\lim_{A\to+\infty}\int_{-\infty}^{+\infty}\frac{f(x-t)-f(x)}{\pi t}\sin(2\pi At)\,\mathrm{d} t=0.\tag{6}
$$

组合 (5)(6) 即得结论成立.

## 第五题

设 $n>1$ 为正整数，令 $S_n=\left(\dfrac1n\right)^n+\left(\dfrac2n\right)^n+\cdots+\left(\dfrac{n-1}{n}\right)^n$.

1. 证明：数列 $S_n$ 单调增加且有界，从而极限 $\lim\limits_{n\to\infty}S_n$ 存在；
2. 求极限 $\lim\limits_{n\to\infty}S_n$.

**【解答】** 1. 先证

$$
\left(\frac kn\right)^n<\left(\frac{k+1}{n+1}\right)^{n+1},\ k=1,2,\cdots,n-1.
$$

由均值不等式，有 $k+1<\dfrac kn+\cdots+\dfrac kn+1>(n+1)\sqrt[n+1]{\left(\dfrac kn\right)^n}$（原文如此），因此，有

$$
\left(\frac kn\right)^n<\left(\frac{k+1}{n+1}\right)^{n+1},\ k=1,2,\cdots,n-1.
$$

于是

$$
\begin{aligned}
S_{n+1}&=\left(\frac{1}{n+1}\right)^{n+1}+\left(\frac{2}{n+1}\right)^{n+1}+\cdots+\left(\frac{n}{n+1}\right)^{n+1}\\
&>\left(\frac{1}{n+1}\right)^{n+1}+\left(\frac1n\right)^n+\cdots+\left(\frac{n-1}{n}\right)^n>S_n
\end{aligned}
$$

即 $S_n$ 单调递增. 另一方面，$\dfrac{S_n}{n}<\displaystyle\int_0^1x^n\,\mathrm{d} x=\frac{1}{n+1}$，故有 $S_n<\dfrac{n}{n+1}<1$，即 $S_n$ 有界. 所以 $S_n$ 单调递增有上界，所以 $\lim\limits_{n\to\infty}S_n$ 存在.

2. 当 $x\neq0$ 时，$\mathrm{e}^x>1+x$，则 $\left(1-\dfrac kn\right)^n<\mathrm{e}^{n\cdot(-k/n)}=\mathrm{e}^{-k}$，从而有

$$
S_n=\sum_{k=1}^{n-1}\left(\frac{n-k}{n}\right)^n<\sum_{k=1}^{n-1}\mathrm{e}^{-k}<\sum_{k=1}^{\infty}\mathrm{e}^{-k}=\frac{1}{\mathrm{e}-1}
$$

因此，$\lim\limits_{n\to\infty}S_n=S\leq\dfrac{1}{\mathrm{e}-1}$.

另外，对任意正整数 $n>m$，则 $S_n\geq\displaystyle\sum_{k=1}^{m}\left(1-\frac kn\right)^n$，令 $n\to\infty$，则有

$$
S\geq\lim_{m\to\infty}\sum_{k=1}^{m}\mathrm{e}^{-k}\geq\frac{1}{\mathrm{e}-1}.
$$

所以可得 $\lim\limits_{n\to\infty}S_n=S=\dfrac{1}{\mathrm{e}-1}$.

## 第六题

求证：常微分方程 $\dfrac{\mathrm{d}y}{\mathrm{d}x}=-y^3+\sin x$，$x\in[0,2\pi]$ 有唯一的满足 $y(0)=y(2\pi)$ 的解.

**【解答】** 令 $y(x,y_0)$ 为方程满足初值条件 $y(0,y_0)=y_0$ 的解. 由常微分方程解的存在唯一性定理，这样的解局部存在并且唯一. 首先证明：

引理：对任意 $r\in R$ 函数 $y(x,r)$ 在 $x\in[0,2\pi]$ 上有定义，且对任意 $r\geq2$ 有

$$
y(x,r)\leq r\ \text{和}\ y(x,-r)\geq-r.
$$

引理的证明：反证法. 设存在 $x_0\in[0,2\pi]$，$r\geq2$ 使得 $y(x_0,r)>r$，则 $x_0>0$. 记

$$
t=\inf\left\{s\in[0,x_0]\mid y(x,r)\geq r,\ \forall x\in[s,x_0]\right\}
$$

则 $y(t,r)=r$，$y_x'(t,r)\geq0$.

但 $y_x'(t,r)=-y(t,r)^3+\sin t<0$，矛盾. 同理可证，对于任意的 $x\in[0,2\pi]$，$r\geq2$ 有

$$
y(x,-r)\geq-r.
$$

所以引理成立.

考虑函数 $f(r)=y(2\pi,r)$，$r\in R$，则连续函数 $f$ 满足 $f([-2,2])\subset[-2,2]$，故存在 $y_0\in[-2,2]$，使得

$$
f(y_0)=y_0.
$$

对恒等式

$$
\frac{\mathrm{d}y(x,r)}{\mathrm{d}x}=-y(x,r)^3+\sin x.
$$

两边对 $r$ 求导，得到

$$
\frac{\mathrm{d} }{\mathrm{d}x}\left(\frac{\partial y(x,r)}{\partial r}\right)=-3y(x,r)^2\frac{\partial y(x,r)}{\partial r},
$$

故有 $\dfrac{\partial y(x,r)}{\partial r}=\mathrm{e}^{-3\int_0^xy(s,r)^2\,\mathrm{d} s}$ 于是有

$$
f'(r)=\mathrm{e}^{-3\int_0^{2\pi}y(s,r)^2\,\mathrm{d} s}<1.
$$

所以 $f$ 至多只有一个不动点.

唯一性的另一种证明方法：设 $y_1(x),y_2(x)$ 是方程的两个满足边值条件的解. 由存在唯一性定理，

$$
y_1(x)\neq y_2(x),\ \forall x\in[0,2\pi]
$$

不妨设 $y_1(x)>y_2(x)$，$\forall x\in[0,2\pi]$.

令 $y=y_1-y_2>0$，则 $y(0)=y(2\pi)$，

$$
\dot y=-\left(y_1^2+y_1y_2+y_2^2\right)y<0\Rightarrow y(0)<y(2\pi)\text{（原文如此）}.
$$

矛盾.
