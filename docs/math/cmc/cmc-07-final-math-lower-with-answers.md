---
title: "第 7 届全国大学生数学竞赛决赛（数学类低年级组）试卷及参考解答"
---

# 第 7 届全国大学生数学竞赛决赛（数学类低年级组）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-07-final-math-lower) / [答案](/math/cmc/cmc-07-final-math-lower-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-07-final-math-lower-with-answers.pdf) · [⬇️ 下载 PDF（78 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-07-final-math-lower-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-07-final-math-lower/cmc-07-final-math-lower.tex) · [🗂️ 原合集（第 44 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 267-269 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（共 4 小题，每小题 5 分，共 20 分）

- (1) 设 $\Gamma$ 为形如下列形式的 2016 阶矩阵全体：矩阵的每行每列只有一个非零元素，且该非零元素为 1，则 $\displaystyle\sum_{A\in\Gamma}|A|=$ ______ .

  **【解答】** $0$.

- (2) 令 $a_n=\displaystyle\int_0^{\frac{\pi}{4} }\tan^n x\,\mathrm{d} x$. 若 $\displaystyle\sum_{n=1}^{\infty}a_n^p$ 收敛，则 $p$ 取值范围 ______ .

  **【解答】** $p>1$.

- (3) 设 $D: x^2+2y^2\leq 2x+4y$，则积分 $I=\displaystyle\iint_D(x+y)\,\mathrm{d} x\,\mathrm{d} y=$ ______ .

  **【解答】** $3\sqrt2\,\pi$.

- (4) 若实向量 $X=(a,b,c)$ 的三个分量 $a,b,c$ 满足 $\begin{pmatrix}a & b\\ 0 & c\end{pmatrix}^{2016}=I_2$，则 $X=$ ______ 或 ______ 或 ______ 或 ______ .

  **【解答】** $(1,0,1)$，$(-1,0,-1)$，$(1,t,-1)$，$(-1,t,1)$，$t\in\mathbb{R}$.

## 二、（本题 15 分）

在空间直角坐标系中，设 $S$ 为椭圆柱面 $x^2+2y^2=1$，$\sigma$ 是空间中的平面，它与 $S$ 的交集为一个圆. 求所有这样平面 $\sigma$ 的法向量.

**【解答】** 由于形如 $\alpha x+\beta y+\gamma=0$ 的平面与 $S$ 只能交于直线或空集，所以可以设平面 $\sigma$ 的方程为 $z=\alpha x+\beta y+\gamma$，它与 $S$ 交线为圆. 令 $x=\cos\theta$，$y=\dfrac{1}{\sqrt2}\sin\theta$，则 $\sigma$ 与 $S$ 的交线可表示为

$$
\Gamma(\theta)=\left(\cos\theta,\frac{1}{\sqrt2}\sin\theta,\alpha\cos\theta+\frac{\beta}{\sqrt2}\sin\theta+\gamma\right),\quad\theta\in[0,2\pi].
$$

由于 $\Gamma(\theta)$ 是一个圆，所以它到一个定点 $P=(a,b,c)$ 的距离为常数 $R$. 于是有恒等式

$$
(\cos\theta-a)^2+\left(\frac{1}{\sqrt2}\sin\theta-b\right)^2+\left(\alpha\cos\theta+\frac{\beta}{\sqrt2}\sin\theta+\gamma-c\right)^2=R^2.
$$

利用 $\cos^2\theta=\dfrac{1+\cos2\theta}{2}$，$\sin^2\theta=\dfrac{1-\cos2\theta}{2}$，可以将上式写成

$$
A\cos2\theta+B\sin2\theta+C\cos\theta+D\sin\theta+E=0,
$$

其中 $A,B,C,D,E$ 为常数. 由于这样的方程对所有的 $\theta\in[0,2\pi]$ 恒成立，所以 $A=B=C=D=E=0$.

特别地，我们得到

$$
A=\frac12\left(\alpha^2+1\right)-\frac14\left(\beta^2+1\right)=0,\quad B=\frac{1}{\sqrt2}\alpha\beta=0.
$$

于是得到 $\alpha=0$，$\beta=\pm1$，平面 $\sigma$ 的法向量为

$$
(-\alpha,-\beta,1)=(0,1,1)\text{ 或 }(0,-1,1)\text{ 的非零倍数.}
$$

## 三、（本题 15 分）

设 $A,B$ 为 $n$ 阶实对称矩阵. 证明 $\operatorname{tr}\left((AB)^2\right)\leq\operatorname{tr}\left(A^2B^2\right)$.

**【解答】** 存在可逆方阵 $T$ 使得 $T^{-1}AT=\tilde A$ 为对角阵. 令 $T^{-1}BT=\tilde B$，则

$$
\operatorname{tr}\left((AB)^2\right)=\operatorname{tr}\left(\bigl(\tilde A\tilde B\bigr)^2\right),\quad\operatorname{tr}\left(A^2B^2\right)=\operatorname{tr}\left(\tilde A^2\tilde B^2\right).
$$

令 $\tilde A=\operatorname{diag}(a_{11},\cdots,a_{nn})$，$\tilde B=(b_{ij})_{n\times n}$，则

$$
\begin{aligned}
\operatorname{tr}\left(\bigl(\tilde A\tilde B\bigr)^2\right)&=\sum_{i,j=1}^{n}a_{ii}a_{jj}b_{ij}b_{ji}=\sum_{1\leq i<j\leq n}2a_{ii}a_{jj}b_{ij}^2+\sum_{i=1}^{n}a_{ii}^2b_{ii}^2\\
\operatorname{tr}\left(\tilde A^2\tilde B^2\right)&=\sum_{i,j=1}^{n}a_{ii}^2b_{ij}^2=\sum_{1\leq i<j\leq n}\left(a_{ii}^2+a_{jj}^2\right)b_{ij}^2+\sum_{i=1}^{n}a_{ii}^2b_{ii}^2
\end{aligned}
$$

于是

$$
\operatorname{tr}\left(\bigl(\tilde A\tilde B\bigr)^2\right)-\operatorname{tr}\left(\tilde A^2\tilde B^2\right)=-\sum_{1\leq i<j\leq n}\left(a_{ii}-a_{jj}\right)^2b_{ij}^2\leq0.
$$

## 四、（本题 20 分）

设单位圆 $\Gamma$ 的外切 $n$ 边形 $A_1A_2\cdots A_n$ 各边与 $\Gamma$ 分别切于 $B_1,B_2,\cdots,B_n$. 令 $P_A,P_B$ 分别表示多边形 $A_1A_2\cdots A_n$ 与 $B_1,B_2,\cdots,B_n$ 的周长. 求证：$P_A^{\frac13}P_B^{\frac23}>2\pi$.

**【解答】** 设 $\Gamma$ 的圆心为 $O$，$\alpha_i=\dfrac12\angle B_iOB_{i+1}$，$B_{n+1}=B_1$，则

$$
P_A=2\sum_{i=1}^{n}\tan\alpha_i,\quad P_B=2\sum_{i=1}^{n}\sin\alpha_i.
$$

先证：当 $0<x<\dfrac{\pi}{2}$ 时，有

$$
\tan^{\frac13}x\sin^{\frac23}x>x. \tag{1}
$$

令 $g(x)=\dfrac{\sin x}{\cos^{\frac13}x}-x$，则 $g(0)=0$，

$$
g'(x)=\frac{\cos^{\frac43}x+\frac13\cos^{-\frac23}x\sin^2x}{\cos^{\frac23}x}-1=\frac{2\cos^2x+1}{3\cos^{\frac43}x}-1>\frac{3\sqrt[3]{\cos^2x\cos^2x\cdot1} }{3\cos^{\frac43}x}-1=0
$$

故 $g(x)$ 严格单调递增，因而 $g(x)>g(0)=0$. (1) 得证.

$$
\begin{aligned}
P_A^{\frac13}P_B^{\frac23}&=2\left(\sum_{i=1}^{n}\tan\alpha_i\right)^{\frac13}\left(\sum_{i=1}^{n}\sin\alpha_i\right)^{\frac23}=2\left(\sum_{i=1}^{n}\left(\tan^{\frac13}\alpha_i\right)^3\right)^{\frac13}\left(\sum_{i=1}^{n}\left(\sin^{\frac23}\alpha_i\right)^{\frac32}\right)^{\frac23}\\
&\geq2\sum_{i=1}^{n}\tan^{\frac13}\alpha_i\sin^{\frac23}\alpha_i>2\sum_{i=1}^{n}\alpha_i=2\pi.
\end{aligned}
$$

## 五、（本题 15 分）

设 $a(x),f(x)$ 为 $\mathbb{R}$ 上的连续函数，且对任意 $x\in\mathbb{R}$ 有 $a(x)>0$. 已知

$$
\int_0^{\infty}a(x)\,\mathrm{d} x=+\infty,\quad\lim_{x\to+\infty}\frac{f(x)}{a(x)}=0,\quad y'(x)+a(x)y(x)=f(x),\ x\in\mathbb{R}
$$

求证：$\lim\limits_{x\to+\infty}y(x)=0$.

**【解答】** 令 $F(x)=\displaystyle\int_0^xa(t)\,\mathrm{d} t$，则

$$
y(x)=C\mathrm{e}^{-F(x)}+\int_0^xf(t)\mathrm{e}^{F(t)-F(x)}\,\mathrm{d} t.
$$

对于任意 $\varepsilon>0$，存在 $x_0$，当 $t\geq x_0$ 时，有 $|f(t)|\leq\varepsilon a(t)$.

$$
\int_0^xf(t)\mathrm{e}^{F(t)-F(x)}\,\mathrm{d} t=\mathrm{e}^{-F(x)}\int_0^{x_0}f(t)\mathrm{e}^{F(t)}\,\mathrm{d} t+\mathrm{e}^{-F(x)}\int_{x_0}^{x}f(t)\mathrm{e}^{F(t)}\,\mathrm{d} t.
$$

注意到

$$
\begin{aligned}
\left|\mathrm{e}^{-F(x)}\int_{x_0}^{x}f(t)\mathrm{e}^{F(t)}\,\mathrm{d} t\right|&\leq\mathrm{e}^{-F(x)}\int_{x_0}^{x}\varepsilon a(t)\mathrm{e}^{F(t)}\,\mathrm{d} t\\
&=\varepsilon\mathrm{e}^{-F(x)}\mathrm{e}^{F(t)}\Big|_{t=x_0}^{t=x}=\varepsilon\left(1-\mathrm{e}^{F(x_0)-F(x)}\right)<\varepsilon.
\end{aligned}
$$

所以 $\varlimsup\limits_{x\to+\infty}|y(x)|\leq\lim\limits_{x\to+\infty}C\mathrm{e}^{-F(x)}+\lim\limits_{x\to+\infty}\mathrm{e}^{-F(x)}\displaystyle\int_0^{x_0}|f(t)|\mathrm{e}^{-F(t)}\,\mathrm{d} t+\varepsilon=\varepsilon$. 由 $\varepsilon$ 的任意性，知 $\lim\limits_{x\to+\infty}|y(x)|=0$.

## 六、（本题 15 分）

设 $f(x)$ 是定义在 $\mathbb{R}$ 上的连续函数，且满足方程

$$
xf(x)=2\int_{\frac x2}^{x}f(t)\,\mathrm{d} t+\frac{x^2}{4}.
$$

求 $f(x)$.

**【解答】** 令 $g(x)=f(x)-x$，则有

$$
xg(x)=2\int_{\frac x2}^{x}g(t)\,\mathrm{d} t.
$$

对于 $x>0$，根据积分平均值定理，存在 $x_1\in(0,x)$，使得 $\displaystyle\int_{\frac x2}^{x}g(t)\,\mathrm{d} t=g(x_1)\frac x2$. 因而

$$
g(x)=g(x_1).
$$

设 $x_0=\inf\left\{t\in(0,x)\mid f(x)=f(t)\right\}$，则有 $g(x_0)=g(x)$.

若 $x_0>0$，则重复上面的过程，可知存在 $y_0\in(0,x_0)$，使得 $g(y_0)=g(x_0)=g(x)$. 这与 $x_0$ 的取法矛盾. 因此，必有 $x_0=0$. 这说明 $g(x)=g(0)$.

同理，对 $x<0$，也可以证明 $g(x)=g(0)$.

总之，$g(x)$ 是常数. 于是 $f(x)=x+C$，$C$ 是常数.
