---
title: "第 2 届全国大学生数学竞赛初赛（数学类）试卷及参考解答"
---

# 第 2 届全国大学生数学竞赛初赛（数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-02-prelim-math) / [答案](/math/cmc/cmc-02-prelim-math-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-02-prelim-math-with-answers.pdf) · [⬇️ 下载 PDF（94 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-02-prelim-math-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-02-prelim-math/cmc-02-prelim-math.tex) · [🗂️ 原合集（第 2 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 91-94 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（本题共 10 分）

设 $\varepsilon\in(0,1)$，$x_0=a$，$x_{n+1}=a+\varepsilon\sin x_n$（$n=0,1,2\cdots$）. 证明 $\xi=\lim\limits_{n\to+\infty}x_n$ 存在，且 $\xi$ 为方程 $x-\varepsilon\sin x=a$ 的唯一根.

**【解答】** 【证明】注意到 $|(\sin x)'|=|\cos x|\le 1$，由中值定理，有

$$
|\sin x-\sin y|\le|x-y|,\ \forall x,y\in R
$$

所以

$$
|x_{n+2}-x_{n+1}|=|\varepsilon(\sin x_{n+1}-\sin x_n)|\le\varepsilon|x_{n+1}-x_n|,\ n=0,1,2,\cdots
$$

从而可得

$$
|x_{n+1}-x_n|\le\varepsilon^n|x_1-x_0|,\ \forall n=0,1,2,\cdots
$$

于是级数 $\sum\limits_{n=0}^{\infty}(x_{n+1}-x_n)$ 绝对收敛，从而 $\xi=\lim\limits_{n\to+\infty}x_n$ 极限存在.

对于递推式 $x_{n+1}=a+\varepsilon\sin x_n$ 两边取极限即得 $\xi$ 为 $x-\varepsilon\sin x=a$ 的根.

进一步，设 $\eta$ 也为 $x-\varepsilon\sin x=a$ 的根，则

$$
|\xi-\eta|=\varepsilon|\sin\xi-\sin\eta|\le\varepsilon|\xi-\eta|.
$$

所以由 $\varepsilon\in(0,1)$ 可得 $\eta=\xi$，即 $x-\varepsilon\sin x=a$ 的根唯一.

## 二、（本题共 15 分）

设 $B=\begin{pmatrix}0&10&30\\0&0&2010\\0&0&0\end{pmatrix}$. 证明 $X^2=B$ 无解，这里 $X$ 为三阶未知复方阵.

**【解答】** 【证明】反证法. 设方程有解，即存在复矩阵 $A$ 使得 $A^2=B$. 注意到 $B$ 的特征根为 0，且其代数重根为 3.

设 $\lambda$ 为 $A$ 的一个特征根，则 $\lambda^2$ 为 $B$ 的特征根，所以 $\lambda=0$. 从而 $A$ 的特征根为 0. 于是 $A$ 的 Jordan 标准型只可能为

$$
J_1=\begin{pmatrix}0&0&0\\0&0&0\\0&0&0\end{pmatrix},\quad
J_2=\begin{pmatrix}0&1&0\\0&0&0\\0&0&0\end{pmatrix},\quad
J_3=\begin{pmatrix}0&1&0\\0&0&1\\0&0&0\end{pmatrix}
$$

从而 $A^2$ 的 Jordan 标准型只能为 $J_1=J_1^2=J_2^2$ 或 $J_2=J_3^2$. 因此 $A^2$ 的秩不大于 1，与 $B=A^2$ 的秩为 2 矛盾. 所以 $X^2=B$ 无解.

## 三、（本题共 10 分）

设 $D\subset\mathbb{R}^2$ 是凸区域，函数 $f(x,y)$ 是凸函数. 证明或否定：$f(x,y)$ 在 $D$ 上连续.

**注：**函数 $f(x,y)$ 为凸函数的定义是 $\forall\alpha\in(0,1)$ 以及 $(x_1,y_1),(x_2,y_2)\in D$，成立

$$
f(\alpha x_1+(1-\alpha)x_2,\alpha y_1+(1-\alpha)y_2)\le\alpha f(x_1,y_1)+(1-\alpha)f(x_2,y_2).
$$

**【解答】** 【证明】结论成立. 分两步证明结论.

(i) 对于 $\delta>0$ 以及 $[x_0-\delta,x_0+\delta]$ 上的凸函数 $g(x)$，容易验证 $\forall x\in(x_0-\delta,x_0+\delta)$：

$$
\frac{g(x_0)-g(x_0-\delta)}{\delta}\le\frac{g(x)-g(x_0)}{x-x_0}\le\frac{g(x_0+\delta)-g(x_0)}{\delta}
$$

从而

$$
\left|\frac{g(x)-g(x_0)}{x-x_0}\right|\le\left|\frac{g(x_0+\delta)-g(x_0)}{\delta}\right|+\left|\frac{g(x_0)-g(x_0-\delta)}{\delta}\right|,\ \forall\in(x_0-\delta,x_0+\delta).
$$

由此即得 $g(x)$ 在 $x_0$ 连续. 一般地，可得开区间上的一元凸函数连续.

<div class="tikz-fig"><img src="/assets/math/cmc/cmc-02-prelim-math-with-answers-fig-01.svg" alt="图 1" /></div>

(ii) 设 $(x_0,y_0)\in D$，则有 $\delta>0$ 使得

$$
E_\delta\equiv[x_0-\delta,x_0+\delta]\times[y_0-\delta,y_0+\delta]\subset D.
$$

注意到固定 $x$ 或 $y$ 时，$f(x,y)$ 作为一元函数都是凸函数，由 (i) 的结论，$f(x,y_0),f(x,y_0+\delta),f(x,y_0-\delta)$ 都是 $x\in[x_0-\delta,x_0+\delta]$ 上的连续函数，从而它们有界，即存在常数 $M_\delta>0$ 使得

$$
\begin{gathered}
\frac{|f(x,y_0+\delta)-f(x,y_0)|}{\delta}+\frac{|f(x,y_0)-f(x,y_0-\delta)|}{\delta}+\\
\frac{|f(x_0+\delta,y_0)-f(x_0,y_0)|}{\delta}+\frac{|f(x_0,y_0)-f(x_0-\delta,y_0)|}{\delta}\le M_\delta,\\
\forall x\in[x_0-\delta,x_0+\delta]
\end{gathered}
$$

进一步，由 (i) 的结论，对于 $(x,y)\in E_\delta$，

$$
\begin{aligned}
|f(x,y)-f(x_0,y_0)|&\le|f(x,y)-f(x,y_0)|+|f(x,y_0)-f(x_0,y_0)|\\
&\le\left(\frac{|f(x,y_0+\delta)-f(x,y_0)|}{\delta}+\frac{|f(x,y_0)-f(x,y_0-\delta)|}{\delta}\right)|y-y_0|+{}\\
&\phantom{\le{} }\left(\frac{|f(x_0+\delta,y_0)-f(x_0,y_0)|}{\delta}+\frac{|f(x_0,y_0)-f(x_0-\delta,y_0)|}{\delta}\right)|x-x_0|\\
&\le M_\delta|y-y_0|+M_\delta|x-x_0|.
\end{aligned}
$$

于是 $f(x,y)$ 在 $(x_0,y_0)$ 连续.

## 四、（本题共 10 分）

设 $f(x)$ 在 $[0,1]$ 上黎曼 (Riemann) 可积，在 $x=1$ 可导，$f(1)=0$，$f'(1)=a$. 证明：

$$
\lim_{n\to+\infty}n^2\int_0^1x^nf(x)\,\mathrm{d} x=-a.
$$

**【解答】** 【证明】记 $M=\sup\limits_{x\in[0,1]}|f(x)|<+\infty$，令

$$
r(x)=f(x)-f(1)-f'(1)(x-1)=f(x)-a(x-1).
$$

由 Peano 型的泰勒展开式可得 $\forall\varepsilon>0,\exists\delta\in(0,1)$，使得当 $\delta<x\le1$ 时，$|r(x)|\le\varepsilon(1-x)$. 于是有

$$
\begin{aligned}
\int_0^1x^nf(x)dx&=\int_0^\delta x^nf(x)\,\mathrm{d} x+\int_\delta^1ax^n(x-1)\,\mathrm{d} x+\int_\delta^1x^nr(x)\,\mathrm{d} x\\
&=R_1+R_2+R_3.
\end{aligned}
$$

注意到

$$
|R_1|\le M\int_0^\delta x^ndx=M\frac{\delta^{n+1} }{n+1},\quad R_2=-\frac{a}{(n+1)(n+2)}+a\left(\frac{\delta^{n+1} }{n+1}-\frac{\delta^{n+2} }{n+2}\right)
$$

$$
\begin{aligned}
|R_3|&\le\int_\delta^1x^n|r(x)|\,\mathrm{d} x\le\varepsilon\int_\delta^1x^n(1-x)\,\mathrm{d} x\\
&\le\varepsilon\int_0^1x^n(1-x)\,\mathrm{d} x=\frac{\varepsilon}{(n+1)(n+2)}.
\end{aligned}
$$

有 $\lim\limits_{n\to+\infty}\left|n^2R_1\right|=0,\ \lim\limits_{n\to+\infty}\left|n^2R_2+a\right|=0,\ \varlimsup\limits_{n\to+\infty}\left|n^2R_3\right|\le\varepsilon$. 所以

$$
\varlimsup_{n\to+\infty}\left|n^2\int_0^1x^nf(x)\,\mathrm{d} x+a\right|\le\varepsilon.
$$

由上式及 $\varepsilon>0$ 的任意性即得 $\lim\limits_{n\to+\infty}n^2\displaystyle\int_0^1x^nf(x)\,\mathrm{d} x=-a$.

## 五、（本题共 15 分）

已知二次曲面 $\Sigma$（非退化）过以下九点：

$$
\begin{gathered}
A(1,0,0),B(1,1,2),C(1,-1,-2),D(3,0,0),E(3,1,2),\\
F(3,-2,-4),G(0,1,4),H(3,-1,-2),I(5,2\sqrt2,8).
\end{gathered}
$$

问 $\Sigma$ 是哪一类曲面？

**【解答】** 【证明】容易知道 $A,B,C$ 共线，$D,E,F$ 共线. 而只有两种二次曲面上可能存在共线的三点：单叶双曲面和双曲抛物面. 然后，可以看到直线 $ABC$ 和直线 $DEF$ 是平行的，且不是同一条直线. 这就又排除了双曲抛物面的可能（双曲抛物面的同族直母线都异面，不同族直母线都相交），所以只可能是单叶双曲面.

【注】曲面方程是 $(x-2)^2+y^2-\dfrac{z^2}{4}=1$（不要求写）.

## 六、（本题共 20 分）

设 $A$ 为 $n\times n$ 实矩阵（未必对称），对任一 $n$ 维实向量 $\alpha=(\alpha_1,\dots,\alpha_n)$，$\alpha A\alpha^{\mathrm{T} }\ge0$（这里 $\alpha^{\mathrm{T} }$ 表示 $\alpha$ 的转置），且存在 $n$ 维实向量 $\beta$ 使得 $\beta A\beta^{\mathrm{T} }=0$. 同时对任意 $n$ 维实向量 $x$ 和 $y$，当 $xAy^{\mathrm{T} }\ne0$ 时有 $xAy^{\mathrm{T} }+yAx^{\mathrm{T} }\ne0$. 证明：对任意 $n$ 维实向量 $v$，都有 $vA\beta^{\mathrm{T} }=0$.

**【解答】** 【证明】取任意实数 $r$，由题设知 $(v+r\beta)A(v+r\beta)^T\ge0$，即

$$
vAv^T+rvA\beta^T+r\beta Av^T+r^2\beta A\beta^T\ge0.
$$

亦即 $vAv^T+r\left(vA\beta^T+\beta Av^T\right)+r^2\beta A\beta^T\ge0$.

若 $vA\beta^T\ne0$，则有 $vA\beta^T+\beta Av^T\ne0$，因此可取适当的实数 $r$ 使得

$$
vAv^T+r\left(vA\beta^T+\beta Av^T\right)+r^2\beta A\beta^T<0
$$

矛盾.

## 七、（本题共 10 分）

设 $f$ 在区间 $[0,1]$ 上黎曼 (Riemann) 可积，$0\le f\le1$. 求证：对任何 $\varepsilon>0$，存在只取值为 0 和 1 的分段（段数有限）常值函数 $g(x)$，使得 $\forall[\alpha,\beta]\subseteq[0,1]$，

$$
\left|\int_\alpha^\beta\big(f(x)-g(x)\big)dx\right|<\varepsilon.
$$

**【解答】** 【证明】取定 $n>\dfrac{2}{\varepsilon}$，定义

$$
A_m=\left[\frac mn,\frac mn+\int_{\frac mn}^{\frac{m+1}{n} }f(t)dt\right),\quad
g(x)=\begin{cases}1,x\in\bigcup\limits_{m=0}^{n-1}A_m,\\[2pt] 0,x\notin\bigcup\limits_{m=0}^{n-1}A_m.\end{cases}
$$

对于 $0\le\alpha<\beta\le1$，设非负整数 $k\le l$ 满足 $\dfrac kn\le\alpha<\dfrac{k+1}{n},\dfrac ln\le\beta<\dfrac{l+1}{n}$，则

$$
\begin{aligned}
\left|\int_\alpha^\beta\big(f(x)-g(x)\big)\,\mathrm{d} x\right|&\le\int_\alpha^{\frac{k+1}{n} }\big|f(x)-g(x)\big|\,\mathrm{d} x\\
&\quad+\left|\int_{\frac{k+1}{n} }^{\frac ln}\big(f(x)-g(x)\big)\,\mathrm{d} x\right|+\int_{\frac ln}^\beta\big|f(x)-g(x)\big|\,\mathrm{d} x\\
&\le\int_\alpha^{\frac{k+1}{n} }1\,\mathrm{d} x+0+\int_{\frac ln}^\beta1\,\mathrm{d} x\le\frac2n<\varepsilon.
\end{aligned}
$$

## 八、（10 分）

已知 $\varphi:(0,+\infty)\to(0,+\infty)$ 是一个严格单调下降的连续函数，满足 $\lim\limits_{t\to0^+}\varphi(t)=+\infty$，且

$$
\int_0^{+\infty}\varphi(t)\,\mathrm{d} t=\int_0^{+\infty}\varphi^{-1}(t)\,\mathrm{d} t=a<+\infty,
$$

其中 $\varphi^{-1}$ 表示 $\varphi$ 的反函数. 求证：

$$
\int_0^{+\infty}\left[\varphi(t)\right]^2\,\mathrm{d} t+\int_0^{+\infty}\left[\varphi^{-1}(t)\right]^2\,\mathrm{d} t\ge\frac12a^{\frac32}.
$$

**【解答】** 【证明】令 $P=\displaystyle\int_p^{+\infty}\varphi(t)\,\mathrm{d} t,\ Q=\int_q^{+\infty}\varphi^{-1}(t)\,\mathrm{d} t,\ I=a-P-Q$，其中 $pq=a$.

则

$$
\begin{aligned}
\int_0^{+\infty}\left[\varphi^{-1}(t)\right]^2\,\mathrm{d} t&\ge\int_0^q\left[\varphi^{-1}(t)\right]^2\,\mathrm{d} t\\
&\ge\frac1q\left(\int_0^q\varphi^{-1}(t)\,\mathrm{d} t\right)^2=\frac1q(a-Q)^2=\frac1q(I+P)^2,
\end{aligned}
$$

$$
\int_0^{+\infty}\left[\varphi(t)\right]^2dt\ge\int_0^p\left[\varphi(t)\right]^2dt\ge\frac1p\left(\int_0^p\varphi(t)dt\right)^2=\frac1p(a-P)^2=\frac1p(I+Q)^2.
$$

因此，

$$
\begin{aligned}
&\int_0^{+\infty}\left[\varphi(t)\right]^2\,\mathrm{d} t+\int_0^{+\infty}\left[\varphi^{-1}(t)\right]^2\,\mathrm{d} t\ge\frac1p(I+Q)^2+\frac1q(I+P)^2\\
\ge{}&\frac{2}{\sqrt{pq} }(I+P)(I+Q)=\frac{2}{\sqrt a}(QP+aI).
\end{aligned}
$$

易见，可取到适当的 $p,q$ 满足 $P=Q=\dfrac{a-I}{2}$，从而

$$
\begin{aligned}
\int_0^{+\infty}\left[\varphi(t)\right]^2\,\mathrm{d} t+\int_0^{+\infty}\left[\varphi^{-1}(t)\right]^2\,\mathrm{d} t&\ge\frac1a\left[\frac{(a-I)^2}{4}I+aI\right]\\
&=\frac{2}{\sqrt2}\frac{(a+I)^2}{4}\ge\frac12a^{\frac32}.
\end{aligned}
$$

（原文如此. 按上一步 $\frac{2}{\sqrt a}(QP+aI)$，此处应为 $\frac{2}{\sqrt a}\Big[\frac{(a-I)^2}{4}+aI\Big]=\frac{2}{\sqrt a}\frac{(a+I)^2}{4}$，原文的 $\frac1a$、方括号内多出的因子 $I$ 及 $\frac{2}{\sqrt2}$ 应为笔误.）
