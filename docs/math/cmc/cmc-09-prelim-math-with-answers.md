---
title: "第 9 届全国大学生数学竞赛初赛（数学类）试卷及参考解答"
---

# 第 9 届全国大学生数学竞赛初赛（数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-09-prelim-math) / [答案](/math/cmc/cmc-09-prelim-math-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-09-prelim-math-with-answers.pdf) · [⬇️ 下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-09-prelim-math-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-09-prelim-math/cmc-09-prelim-math.tex) · [🗂️ 原合集（第 9 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 118-122 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（本题 15 分）

在空间直角坐标系中，设单叶双曲面 $\Gamma$ 的方程为 $x^2+y^2-z^2=1$. 设 $P$ 为空间中的平面，它交 $\Gamma$ 于一抛物线 $C$. 求该平面 $P$ 的法线与 $z-$轴的夹角.

**【解答】** **【参考解答】**：设平面 $P$ 上的抛物线 $C$ 的顶点为 $X_0=(x_0,y_0,z_0)$. 取平面 $P$ 上 $X_0$ 处相互正交的两单位向量 $\alpha=(\alpha_1,\alpha_2,\alpha_3)$ 和 $\beta=(\beta_1,\beta_2,\beta_3)$，使得 $\beta$ 是抛物线 $C$ 在平面 $P$ 上的对称轴方向，则抛物线的参数方程为

$$
X(t)=X_0+t\alpha+\lambda t^2\beta,\quad t\in\mathbf{R}
$$

$\lambda$ 为不等于 0 的常数.

记 $X(t)=(x(t),\ y(t),\ z(t))$，则

$$
x(t)=x_0+\alpha_1t+\lambda\beta_1t^2,\quad y(t)=y_0+\alpha_2t+\lambda\beta_2t^2,\quad z(t)=z_0+\alpha_3t+\lambda\beta_3t^2
$$

因为 $X(t)$ 落在单叶双曲面 $\Gamma$ 上，代入方程 $x^2+y^2-z^2=1$，得到对任意 $t$ 要满足的方程

$$
\lambda^2\left(\beta_1^2+\beta_2^2-\beta_3^2\right)t^4+2\lambda\left(\alpha_1\beta_1+\alpha_2\beta_2-\alpha_3\beta_3\right)t^3+A_1t^2+A_2t+A_3=0
$$

其中 $A_1,A_2,A_3$ 是与 $X_0,\alpha,\beta$ 相关的常数. 于是得到

$$
\beta_1^2+\beta_2^2-\beta_3^2=0,\quad \alpha_1\beta_1+\alpha_2\beta_2-\alpha_3\beta_3=0
$$

因为 $\{\alpha,\beta\}$ 是平面 $P$ 上正交的两单位向量，则有

$$
\alpha_1^2+\alpha_2^2+\alpha_3^2=1,\quad \beta_1^2+\beta_2^2+\beta_3^2=1,\quad \alpha_1\beta_1+\alpha_2\beta_2+\alpha_3\beta_3=0
$$

于是得到

$$
\beta_1^2+\beta_2^2=\beta_3^2=\frac12,\quad \alpha_1\beta_1+\alpha_2\beta_2=0,\quad \alpha_3=0,\quad \alpha_1^2+\alpha_2^2=1
$$

$$
\alpha=(\alpha_1,\alpha_2,0),\quad \beta=\left(-\frac{\varepsilon}{\sqrt2}\alpha_2,\frac{\varepsilon}{\sqrt2}\alpha_1,\beta_3\right),\quad \varepsilon=\pm1
$$

于是得到平面 $P$ 的法向量为 $n=\alpha\times\beta=\left(A,B,\dfrac{\varepsilon}{\sqrt2}\right)$，它与 $z-$轴方向 $e=(0,0,1)$ 的夹角 $\theta$ 满足 $\cos\theta=n\cdot e=\pm\dfrac1{\sqrt2}$，所以夹角为 $\dfrac\pi4$ 或 $\dfrac{3\pi}4$.

## 二、（本题 15 分）

设 $\{a_n\}$ 是递增数列，$a_1>1$. 求证：级数 $\displaystyle\sum_{n=1}^\infty\frac{a_{n+1}-a_n}{a_n\ln a_{n+1} }$ 收敛的充分必要条件是 $\{a_n\}$ 有界. 又问级数通项分母中的 $a_n$ 是否可以换成 $a_{n+1}$？

**【解答】** **【参考证明】**：充分性：若 $\{a_n\}$ 有界，则可设 $a_n\le M$.

$$
\sum_{n=1}^m\frac{a_{n+1}-a_n}{a_n\ln a_{n+1} }\le\sum_{n=1}^m\frac{a_{n+1}-a_n}{a_1\ln a_1}=\frac{a_{m+1}-a_1}{a_1\ln a_1}\le\frac{M}{a_1\ln a_1}
$$

由此可知 $\displaystyle\sum_{n=1}^\infty\frac{a_{n+1}-a_n}{a_n\ln a_{n+1} }$ 收敛.

必要性：设 $\displaystyle\sum_{n=1}^\infty\frac{a_{n+1}-a_n}{a_n\ln a_{n+1} }$ 收敛. 由于

$$
\ln(a_{n+1})-\ln(a_n)=\ln\left(1+\frac{a_{n+1}-a_n}{a_n}\right)\le\frac{a_{n+1}-a_n}{a_n}
$$

所以 $\dfrac{b_{n+1}-b_n}{b_{n+1} }\le\dfrac{a_{n+1}-a_n}{a_n\ln a_{n+1} }$，其中 $b_n=\ln a_n$. 因此，级数 $\displaystyle\sum_{n=0}^\infty\frac{b_{n+1}-b_n}{b_{n+1} }$ 收敛.

由 Cauchy 收敛准则，存在自然数 $m$，使得对一切自然数 $p$，有

$$
\frac12>\sum_{n=m}^{m+p}\frac{b_{n+1}-b_n}{b_{n+1} }\ge\sum_{n=m}^{m+p}\frac{b_{n+1}-b_n}{b_{m+p+1} }=\frac{b_{m+p+1}-b_m}{b_{m+p+1} }=1-\frac{b_m}{b_{m+p+1} }
$$

由此可知 $\{b_n\}$ 有界，因为 $p$ 是任意的，因而 $\{a_n\}$ 有界.

题中级数的分母 $a_n$ 不能换成 $a_{n+1}$. 例如：$a_n=e^{n^2}$ 无界，但 $\displaystyle\sum_{n=1}^\infty\frac{a_{n+1}-a_n}{a_{n+1}\ln a_{n+1} }$ 收敛.

## 三、（本题 15 分）

设 $\Gamma=\{W_1,W_2,\dots,W_r\}$ 为 $r$ 个各不相同的可逆的 $n$ 阶复方阵构成的集合. 若该集合关于矩阵乘法封闭（即 $\forall M,N\in\Gamma$，有 $MN\in\Gamma$）. 证明：$\sum_{i=1}^rW_i=0$ 当且仅当 $\sum_{i=1}^r\operatorname{tr}(W_i)=0$，其中 $\operatorname{tr}(W_i)$ 表示 $W_i$ 的迹.

**【解答】** **【参考证明】**：必要性：由迹的性质直接得.

充分性：首先，对于可逆矩阵 $W\in\Gamma$，有 $WW_1,\dots,WW_r$ 各不相同. 故有

$$
W\Gamma\equiv\{WW_1,WW_2,\dots,WW_r\}=\{W_1,W_2,\dots,W_r\}
$$

即 $W\Gamma=\Gamma,\ \forall W\in\Gamma$.

记 $S=\sum_{i=1}^rW_i$，则 $WS=S,\ \forall W\in\Gamma$. 进而 $S^2=rS$，即 $S^2-rS=0$. 若 $\lambda$ 为 $S$ 的特征值，则 $\lambda^2-r\lambda=0$，即 $\lambda=0$ 或 $r$.

结合条件 $\sum_{i=1}^r\operatorname{tr}(W_i)=0$ 知，$S$ 的特征值只能为 0. 因此有 $S-rI$ 可逆（例如取 $S$ 的约当分解就可以直接看出）.

再次注意到 $S(S-rI)=S^2-rS=0$，此时右乘 $(S-rI)^{-1}$，即得 $S=0$. 证毕.

## 四、（本题 20 分）

给定非零实数 $a$ 及实 $n$ 阶反对称矩阵 $A$（即 $A$ 的转置 $A^T$ 等于 $-A$）. 记矩阵有序对集合 $T$ 为：$T=\left\{(X,Y)\mid X\in\mathbb{R}^{n\times n},Y\in\mathbb{R}^{n\times n},XY=aI+A\right\}$，其中 $I$ 为 $n$ 阶单位阵，$\mathbb{R}^{n\times n}$ 为所有实 $n$ 阶方阵构成的集合. 证明：任取 $T$ 中的两元：$(X,Y)$ 和 $(M,N)$，必有 $XN+Y^TM^T\neq0$.

**【解答】** **【参考证明】**：反证：若 $XN+Y^TM^T=0$，则 $N^TX^T+MY=0$.

另外，由 $(X,Y)\in T$ 得 $XY+(XY)^T=2aI$，即 $XY+Y^TX^T=2aI$.

类似有 $MN+N^TM^T=2aI$. 因此

$$
\begin{pmatrix}X&Y^T\\M&N^T\end{pmatrix}\begin{pmatrix}Y&N\\X^T&M^T\end{pmatrix}=2a\begin{pmatrix}I&0\\0&I\end{pmatrix}
$$

进而 $\dfrac1{2a}\begin{pmatrix}Y&N\\X^T&M^T\end{pmatrix}\begin{pmatrix}X&Y^T\\M&N^T\end{pmatrix}=\begin{pmatrix}I&0\\0&I\end{pmatrix}$，得 $YY^T+NN^T=0$，所以 $Y=0,N=0$.

导致 $XY=0$，与 $XY=aI+A\neq0$ 矛盾. 证毕.

## 五、（本题 15 分）

设 $f(x)=\arctan x$，$A$ 为常数. 若 $B=\displaystyle\lim_{n\to\infty}\left(\sum_{k=1}^nf\left(\frac kn\right)-An\right)$ 存在，求 $A,B$.

**【解答】** **【参考解答】**：**【思路一】**由定积分的定义，有

$$
\begin{aligned}
A&=\lim_{n\to\infty}\frac1n\sum_{k=1}^nf\left(\frac kn\right)=\int_0^1f(x)\,\mathrm{d} x\\
&=x\arctan x\Big|_0^1-\int_0^1\frac{x}{1+x^2}\,\mathrm{d} x=\frac\pi4-\frac{\ln2}2
\end{aligned}
$$

对于 $x\in\left(\dfrac{k-1}n,\dfrac kn\right)$，$(1\le k\le n)$，由中值定理，存在 $\xi_{n,k}\in\left(\dfrac{k-1}n,\dfrac kn\right)$ 使得

$$
f(x)=f\left(\frac kn\right)+f'\left(\frac kn\right)\left(x-\frac kn\right)+\frac{f''(\xi_{n,k})}2\left(x-\frac kn\right)^2
$$

于是

$$
\begin{aligned}
&\left|\sum_{k=1}^nf\left(\frac kn\right)-nA+\sum_{k=1}^nn\int_{\frac{k-1}n}^{\frac kn}f'\left(\frac kn\right)\left(x-\frac kn\right)\,\mathrm{d} x\right|\\
={}&\left|\sum_{k=1}^nn\int_{\frac{k-1}n}^{\frac kn}\left[f\left(\frac kn\right)+f\left(\frac kn\right)\left(x-\frac kn\right)-f(x)\right]\,\mathrm{d} x\right|\quad\text{（原文如此）}\\
\leqslant{}&M\sum_{k=1}^nn\int_{\frac{k-1}n}^{\frac kn}\left(x-\frac kn\right)^2\,\mathrm{d} x=\frac M{3n}
\end{aligned}
$$

其中 $M=\dfrac12\max_{x\in[0,1]}|f''(x)|$. 因此，

$$
\begin{aligned}
\lim_{n\to\infty}\left(\sum_{k=1}^nf\left(\frac kn\right)-An\right)&=-\lim_{n\to\infty}\sum_{k=1}^nn\int_{\frac{k-1}n}^{\frac kn}f'\left(\frac kn\right)\left(x-\frac kn\right)\,\mathrm{d} x\\
&=\lim_{n\to\infty}\frac1{2n}\sum_{k=1}^nf'\left(\frac kn\right)=\frac12\int_0^1f'(x)\,\mathrm{d} x=\frac\pi8
\end{aligned}
$$

**【思路二】**：由定积分的定义，有

$$
\begin{aligned}
A&=\lim_{n\to\infty}\frac1n\sum_{k=1}^nf\left(\frac kn\right)=\int_0^1f(x)\,\mathrm{d} x\\
&=x\arctan x\Big|_0^1-\int_0^1\frac{x}{1+x^2}\,\mathrm{d} x=\frac\pi4-\frac{\ln2}2
\end{aligned}
$$

对于 $x\in\left(\dfrac{k-1}n,\dfrac kn\right)$，$(1\le k\le n)$，由中值定理，存在 $\xi_{n,k}\in\left(\dfrac{k-1}n,\dfrac kn\right)$ 使得

$$
f\left(\frac kn\right)=f(x)+f'(x)\left(\frac kn-x\right)+\frac{f''(\xi_{n,k})}2\left(\frac kn-x\right)^2
$$

于是

$$
\begin{aligned}
&\left|\sum_{k=1}^nf\left(\frac kn\right)-nA-\sum_{k=1}^nn\int_{\frac{k-1}n}^{\frac kn}f'(x)\left(\frac kn-x\right)\,\mathrm{d} x\right|\\
={}&\left|\sum_{k=1}^nn\int_{\frac{k-1}n}^{\frac kn}\left[f\left(\frac kn\right)-f(x)-f'(x)\left(\frac kn-x\right)\right]\,\mathrm{d} x\right|\\
\le{}&M\sum_{k=1}^nn\int_{\frac{k-1}n}^{\frac kn}\left(\frac kn-x\right)^2\,\mathrm{d} x=\frac M{3n}
\end{aligned}
$$

其中 $M=\dfrac12\max_{x\in[0,1]}|f''(x)|$. 因此，

$$
\begin{aligned}
\lim_{n\to\infty}\left(\sum_{k=1}^nf\left(\frac kn\right)-An\right)&=\lim_{n\to\infty}\sum_{k=1}^nn\int_{\frac{k-1}n}^{\frac kn}f'(x)\left(\frac kn-x\right)\,\mathrm{d} x\\
&=\lim_{n\to\infty}\sum_{k=1}^nnf'(\eta_{n,k})\int_{\frac{k-1}n}^{\frac kn}\left(\frac kn-x\right)\,\mathrm{d} x\\
&=\lim_{n\to\infty}\frac1{2n}\sum_{k=1}^nf'(\eta_{n,k})=\frac12\int_0^1f'(x)\,\mathrm{d} x=\frac\pi8
\end{aligned}
$$

其中 $\eta_{n,k}\in\left(\dfrac{k-1}n,\dfrac kn\right)$.

**【思路三】**由定积分的定义，有

$$
\begin{aligned}
A&=\lim_{n\to\infty}\frac1n\sum_{k=1}^nf\left(\frac kn\right)=\int_0^1f(x)\,\mathrm{d} x\\
&=x\arctan x\Big|_0^1-\int_0^1\frac{x}{1+x^2}\,\mathrm{d} x=\frac\pi4-\frac{\ln2}2
\end{aligned}
$$

对于 $x\in\left(\dfrac{k-1/2}n,\dfrac{k+1/2}n\right)$，$(1\le k\le n)$，由中值定理，存在

$$
\xi_{n,k}\in\left(\frac{k-1/2}n,\frac{k+1/2}n\right)
$$

使得 $f(x)=f\left(\dfrac kn\right)+f'\left(\dfrac kn\right)\left(x-\dfrac kn\right)+\dfrac{f''(\xi_{n,k})}2\left(x-\dfrac kn\right)^2$. 于是

$$
\begin{aligned}
&\left|\sum_{k=1}^nf\left(\frac kn\right)-nA-n\int_1^{1+\frac1{2n} }f(x)\,\mathrm{d} x+n\int_0^{\frac1{2m} }f(x)\,\mathrm{d} x\right|\quad\text{（原文如此）}\\
={}&\left|\sum_{k=1}^nn\int_{\frac{k-\frac12}n}^{\frac{k+\frac12}n}\left[f\left(\frac kn\right)-f(x)+f'\left(\frac kn\right)\left(\frac kn-x\right)\right]\,\mathrm{d} x\right|\\
\le{}&M\sum_{k=1}^nn\int_{\frac{k-1}n}^{\frac kn}\left(\frac kn-x\right)^2\,\mathrm{d} x=\frac M{3n}
\end{aligned}
$$

其中 $M=\dfrac12\max_{x\in[0,1]}|f''(x)|$. 因此

$$
\begin{aligned}
\lim_{n\to\infty}\left(\sum_{k=1}^nf\left(\frac kn\right)-An\right)&=\lim_{n\to\infty}n\int_1^{1+\frac1{2n} }f(x)\,\mathrm{d} x-\lim_{n\to\infty}n\int_0^{\frac1{2n} }f(x)\,\mathrm{d} x\\
&=\frac{f(1)}2-\frac{f(0)}2=\frac\pi8.
\end{aligned}
$$

## 六、（本题 20 分）

设 $f(x)=1-x^2+x^3\ (x\in[0,1])$，计算以下极限并说明理由：

$$
\lim_{n\to\infty}\frac{\displaystyle\int_0^1f^n(x)\ln(x+2)\,\mathrm{d} x}{\displaystyle\int_0^1f^n(x)\,\mathrm{d} x}.
$$

**【解答】** **【参考解答】**：容易知道 $f(x)$ 连续，注意到 $f(x)=1-x^2(1-x)$，于是有

$$
0<f(x)<1=f(0)=f(1),\quad\forall x\in(0,1)
$$

任取 $\delta\in\left(0,\dfrac12\right)$，有 $\eta=\eta_\delta\in(0,\delta)$ 使得

$$
m_\eta\equiv\min_{x\in[0,\eta]}f(x)>M_\delta\equiv\max_{x\in[\delta,1-\delta]}f(x)
$$

于是当 $n\ge\dfrac1{\delta^2}$ 时，

$$
\begin{aligned}
0\le\frac{\int_\delta^1f^n(x)\,\mathrm{d} x}{\int_0^\delta f^n(x)\,\mathrm{d} x}
&=\frac{\int_{1-\delta}^1f^n(x)\,\mathrm{d} x}{\int_0^\delta f^n(x)\,\mathrm{d} x}+\frac{\int_\delta^{1-\delta}f^n(x)\,\mathrm{d} x}{\int_0^\delta f^n(x)\,\mathrm{d} x}\\
&=\frac{\int_0^\delta\left(1-x(1-x)^2\right)^n\,\mathrm{d} x}{\int_0^\delta\left(1-x^2(1-x)\right)^n\,\mathrm{d} x}+\frac{\int_\delta^{1-\delta}f^n(x)\,\mathrm{d} x}{\int_0^\delta f^n(x)\,\mathrm{d} x}\\
&\le\frac{\int_0^\delta\left(1-\frac x4\right)^n\,\mathrm{d} x}{\int_0^\delta\left(1-x^2\right)^n\,\mathrm{d} x}+\frac{\int_\delta^{1-\delta}f^n(x)\,\mathrm{d} x}{\int_0^\eta f^n(x)\,\mathrm{d} x}\\
&\le\frac{\int_0^\delta\left(1-\frac x4\right)^n\,\mathrm{d} x}{\int_0^{\frac1{\sqrt n} }\left(1-\frac x{\sqrt n}\right)^n\,\mathrm{d} x}+\frac{(1-2\delta)M_\delta^n}{\eta m_\eta^n}\\
&=\frac{\dfrac4{n+1}\left(1-\left(1-\dfrac\delta4\right)^{n+1}\right)}{\dfrac{\sqrt n}{n+1}\left(1-\left(1-\dfrac1n\right)^{n+1}\right)}+\frac{(1-\delta)}{\eta}\left(\frac{M_\delta}{m_\eta^n}\right)^n\quad\text{（原文如此）}
\end{aligned}
$$

从而 $\displaystyle\lim_{n\to\infty}\frac{\int_\delta^1f^n(x)\,\mathrm{d} x}{\int_0^\delta f^n(x)\,\mathrm{d} x}=0$.

对于 $\varepsilon\in\left(0,\ln\dfrac54\right)$，取 $\delta=2\left(e^\varepsilon-1\right)$，则 $\delta\in\left(0,\dfrac12\right)$，$\ln\dfrac{2+\delta}2=\varepsilon$.

另一方面，由前述结论，存在 $N\ge1$ 使得当 $n\ge N$ 时，有 $\dfrac{\int_\delta^1f^n(x)\,\mathrm{d} x}{\int_0^\delta f^n(x)\,\mathrm{d} x}\le\varepsilon$.

从而又有

$$
\begin{aligned}
\left|\frac{\int_0^1f^n(x)\ln(x+2)\,\mathrm{d} x}{\int_0^1f^n(x)\,\mathrm{d} x}-\ln2\right|
&=\frac{\int_0^1f^n(x)\ln\frac{x+2}2\,\mathrm{d} x}{\int_0^1f^n(x)\,\mathrm{d} x}\\
&\le\frac{\int_0^\delta f^n(x)\ln\frac{x+2}2\,\mathrm{d} x}{\int_0^\delta f^n(x)\,\mathrm{d} x}+\frac{\int_\delta^1f^n(x)\ln\frac{x+2}2\,\mathrm{d} x}{\int_0^\delta f^n(x)\,\mathrm{d} x}\\
&\le\ln\frac{\delta+2}2+\frac{\ln2\int_\delta^1f^n(x)\,\mathrm{d} x}{\int_0^\delta f^n(x)\,\mathrm{d} x}\le\varepsilon(1+\ln2)
\end{aligned}
$$

因此 $\displaystyle\lim_{n\to\infty}\frac{\int_0^1f^n(x)\ln(x+2)\,\mathrm{d} x}{\int_0^1f^n(x)\,\mathrm{d} x}=\ln2$.
