---
title: "第 7 届全国大学生数学竞赛初赛（非数学类）试卷参考解答"
---

# 第 7 届全国大学生数学竞赛初赛（非数学类）试卷参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-07-prelim-nonmath) / **答案** / [试题+答案](/math/cmc/cmc-07-prelim-nonmath-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-07-prelim-nonmath-answers.pdf) · [⬇️ 下载 PDF（74 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-07-prelim-nonmath-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-07-prelim-nonmath/cmc-07-prelim-nonmath.tex) · [🗂️ 原合集（第 24 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 187-190 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（共 5 小题，每小题 6 分，共 30 分）

- (1) 由于

  $$
  \frac{1}{n+1}\sum_{i=1}^{n}\sin\frac{i\pi}{n}\leq\sum_{i=1}^{n}\frac{\sin\frac{i\pi}{n} }{n+\frac{i}{n} }\leq\frac1n\sum_{i=1}^{n}\sin\frac{i\pi}{n},
  $$

  $$
  \begin{aligned}
  \lim_{n\to\infty}\frac{1}{n+1}\sum_{i=1}^{n}\sin\frac{i\pi}{n}&=\lim_{n\to\infty}\frac{n}{(n+1)\pi}\frac{\pi}{n}\sum_{i=1}^{n}\sin\frac{i\pi}{n}=\frac1\pi\int_0^{\pi}\sin x\,\mathrm{d} x=\frac2\pi,\\
  \lim_{n\to\infty}\frac1n\sum_{i=1}^{n}\sin\frac{i\pi}{n}&=\lim_{n\to\infty}\frac1\pi\frac\pi n\sum_{i=1}^{n}\sin\frac{i\pi}{n}=\frac1\pi\int_0^{\pi}\sin x\,\mathrm{d} x=\frac2\pi.
  \end{aligned}
  $$

  所以由夹逼准则，可得原极限为 $\dfrac2\pi$.

- (2) 对等式两端关于 $x,y$ 分别求偏导数，有

  $$
  \left(1+\frac1y\frac{\partial z}{\partial x}\right)F_u+\left(\frac1x\frac{\partial z}{\partial x}-\frac{z}{x^2}\right)F_v=0\Rightarrow x\frac{\partial z}{\partial x}=\frac{y\left(zF_v-x^2F_u\right)}{xF_u+yF_v},
  $$

  类似可得 $y\dfrac{\partial z}{\partial y}=\dfrac{x\left(zF_u-y^2F_v\right)}{xF_u+yF_v}$，于是有

  $$
  x\frac{\partial z}{\partial x}+y\frac{\partial z}{\partial y}=\frac{-xy\left(xF_u+yF_v\right)+z\left(xF_u+yF_v\right)}{xF_u+yF_v}=z-xy.
  $$

- (3) 曲面 $z=x^2+y^2+1$ 在点 $M(1,-1,3)$ 切平面：

  $$
  2(x-1)-2(y+1)-(z-3)=0,\ \text{即}\ z=2x-2y-1.
  $$

  联立 $\begin{cases}z=x^2+y^2,\\ z=2x-2y-1.\end{cases}$ 所围区域在 $xOy$ 面上的投影 $D$ 为：

  $$
  D=\left\{(x,y)\,\middle|\,(x-1)^2+(y+1)^2\leq1\right\},
  $$

  所求体积为

  $$
  V=\iint_D\left[(2x-2y-1)-\left(x^2+y^2\right)\right]\mathrm{d}\sigma=\iint_D\left[1-(x-1)^2-(y+1)^2\right]\mathrm{d}\sigma.
  $$

  令 $x-1=r\cos t$，$y+1=r\sin t$，则原积分为

  $$
  V=\int_0^{2\pi}\mathrm{d}t\int_0^1\left(1-r^2\right)r\,\mathrm{d} r=\frac\pi2.
  $$

- (4) 由狄利克雷收敛定理，容易得到 $s(0)=\dfrac32$.

- (5) 由于

  $$
  u^2(x)=\int_0^{+\infty}\mathrm{e}^{-xt^2}\,\mathrm{d} t\int_0^{+\infty}\mathrm{e}^{-xs^2}\,\mathrm{d} s=\iint\limits_{s\geq0,\,t\geq0}\mathrm{e}^{-x\left(t^2+s^2\right)}\,\mathrm{d} s\,\mathrm{d} t,
  $$

  所以

  $$
  u^2(x)=\int_0^{\frac\pi2}\mathrm{d}\varphi\int_0^{+\infty}\mathrm{e}^{-x\rho^2}\rho\,\mathrm{d}\rho=\frac{\pi}{4x}\int_0^{+\infty}\mathrm{e}^{-x\rho^2}\,\mathrm{d}_{\rho}\left(x\rho^2\right)=-\frac{\pi}{4x}\mathrm{e}^{-x\rho^2}\Big|_{\rho=0}^{\rho=+\infty}=\frac{\pi}{4x}.
  $$

  所以有 $u(x)=\dfrac{\sqrt\pi}{2\sqrt x}$.

## 第二题（12 分）

显然 $O(0,0,0)$ 为 $M$ 的顶点，$A(1,0,0)$，$B(0,1,0)$，$C(0,0,1)$ 在 $M$ 上。由三点决定的平面 $x+y+z=1$ 与球面 $x^2+y^2+z^2=1$ 的交线 $L$ 是 $M$ 的准线。

设 $P(x,y,z)$ 是 $M$ 上的点，$(u,v,w)$ 是 $M$ 的母线 $OP$ 与 $L$ 的交点，则 $OP$ 的方程为

$$
\frac xu=\frac yv=\frac zw=\frac1t,\ \text{即}\ u=xt,\ v=yt,\ z=zt\text{（原文如此）}.
$$

代入准线方程，得 $\begin{cases}(x+y+z)t=1,\\ \left(x^2+y^2+z^2\right)t^2=1\end{cases}$ 消去 $t$，得圆锥面 $M$ 的方程为 $xy+yz+zx=0$.

## 第三题（12 分）

1. 若 $\beta=0$。对于 $\forall x\in(a,b)$，有

$$
f'(x)=\alpha f(x),\ f''(x)=\alpha f'(x)=\alpha^2f(x),\ \cdots,\ f^{(n)}(x)=\alpha^nf(x).
$$

从而 $f(x)$ 在 $(a,b)$ 内无穷次可导。

2. 若 $\beta\neq0$。对于 $\forall x\in(a,b)$，有

$$
f'(x)=\frac{f'(x)-\alpha f(x)}{\beta}=A_1f'(x)+B_1f(x),\tag{1}
$$

（式 (1) 左端原文如此）其中 $A_1=\dfrac1\beta$，$B_1=\dfrac\alpha\beta$.

因为 (1) 右端可导，从而有

$$
f'''(x)=A_1f''(x)+B_1f'(x).
$$

设 $f^{(n)}(x)=A_1f^{(n-1)}(x)+B_1f^{(n-2)}(x)$，$n>1$，则 $f^{(n+1)}(x)=A_1f^{(n)}(x)+B_1f^{(n-1)}(x)$.
所以 $f(x)$ 在 $(a,b)$ 内无穷次可导。

## 第四题（14 分）

因 $\displaystyle\lim_{n\to\infty}\frac{a_{n+1} }{a_n}=\lim_{n\to\infty}\frac{(n+1)^3+2}{(n+1)\left(n^3+2\right)}=0$. 所以收敛半径为 $R=+\infty$，即收敛域为 $(-\infty,+\infty)$。由

$$
\frac{n^3+2}{(n+1)!}=\frac{(n+1)n(n-1)}{(n+1)!}+\frac{n+1}{(n+1)!}+\frac{1}{(n+1)!}=\frac{1}{(n-2)!}+\frac{1}{(n)!}+\frac{1}{(n+1)!}\quad(n\geq2)
$$

及幂级数 $\displaystyle\sum_{n=2}^{\infty}\frac{(x-1)^n}{(n-2)!}$，$\displaystyle\sum_{n=0}^{\infty}\frac{(x-1)^n}{(n)!}$，$\displaystyle\sum_{n=0}^{\infty}\frac{(x-1)^n}{(n+1)!}$ 的收敛域都为 $(-\infty,+\infty)$，得

$$
\sum_{n=0}^{\infty}\frac{n^3+2}{(n+1)!}(x-1)^n=\sum_{n=2}^{\infty}\frac{(x-1)^n}{(n-2)!}+\sum_{n=0}^{\infty}\frac{(x-1)^n}{(n)!}+\sum_{n=0}^{\infty}\frac{(x-1)^n}{(n+1)!}
$$

用 $S_1(x),S_2(x),S_3(x)$ 分别表示上式右端三个幂级数的和，依据 $\mathrm{e}^x$ 的幂级数展开式可得到

$$
\begin{gathered}
S_1(x)=(x-1)^2\sum_{n=0}^{\infty}\frac{(x-1)^n}{n!}=(x-1)^2\mathrm{e}^{x-1},\quad S_2(x)=\mathrm{e}^{x-1},\\
(x-1)S_3(x)=\sum_{n=0}^{\infty}\frac{(x-1)^{n+1} }{(n+1)!}=\sum_{n=1}^{\infty}\frac{(x-1)^n}{n!}=\mathrm{e}^{x-1}-1,
\end{gathered}
$$

当 $x\neq1$ 时，有 $S_3(x)=\dfrac{\mathrm{e}^{x-1}-1}{x-1}$. 又由于 $S_3(1)=1$.

综合以上讨论，最终幂级数的和函数为

$$
S(x)=\begin{cases}\left(x^2-2x+2\right)\mathrm{e}^{x-1}+\dfrac{1}{x-1}\left(\mathrm{e}^{x-1}-1\right), & x\neq1,\\[2mm] 2, & x=1.\end{cases}
$$

## 第五题（16 分）

(1) 若 $\forall x\in[0,1]$，$|f(x)|\leq4$，则

$$
1=\int_0^1\left(x-\frac12\right)f(x)\,\mathrm{d} x\leq\int_0^1\left|x-\frac12\right||f(x)|\,\mathrm{d} x\leq4\int_0^1\left|x-\frac12\right|\,\mathrm{d} x=1.
$$

因此 $\displaystyle\int_0^1\left|x-\frac12\right||f(x)|\,\mathrm{d} x=1$. 而 $4\displaystyle\int_0^1\left|x-\frac12\right|\,\mathrm{d} x=1$，故 $\displaystyle\int_0^1\left|x-\frac12\right|\left(4-|f(x)|\right)\,\mathrm{d} x=0$. 所以对于任意的 $\forall x\in[0,1]$，$|f(x)|=4$，由连续性知 $f(x)\equiv4$ 或 $f(x)\equiv-4$。这与条件 $\displaystyle\int_0^1f(x)\,\mathrm{d} x=0$ 矛盾。所以 $\exists x_0\in[0,1]$ 使得 $|f(x_0)|>4$.

(2) 先证 $\exists x_2\in[0,1]$ 使得 $|f(x_2)|<4$. 若不然，对于 $\forall x\in[0,1]$，$|f(x)|\geq4$ 成立，则 $f(x)\geq4$ 或 $f(x)\leq-4$ 恒成立，与 $\displaystyle\int_0^1f(x)\,\mathrm{d} x=0$ 矛盾。

再由 $f(x)$ 的连续性及 (1) 的结果，利用介值定理，可得 $\exists x_1\in[0,1]$ 使得 $|f(x_1)|=4$.

## 第六题（16 分）

在点 $(0,0)$ 展开 $f(x,y)$ 得

$$
f(x,y)=\frac12\left(x\frac{\partial}{\partial x}+y\frac{\partial}{\partial y}\right)^2f(\theta x,\theta y)=\frac12\left(x^2\frac{\partial^2}{\partial x^2}+2xy\frac{\partial^2}{\partial x\partial y}+y^2\frac{\partial^2}{\partial y^2}\right)^2f(\theta x,\theta y)
$$

其中 $\theta\in(0,1)$。

记 $(u,v,w)=\left(\dfrac{\partial^2}{\partial x^2},\dfrac{\partial^2}{\partial x\partial y},\dfrac{\partial^2}{\partial y^2}\right)^2f(\theta x,\theta y)$，则 $f(x,y)=\dfrac12\left(ux^2+2vxy+wy^2\right)$.
由于 $\left\|\left(u,\sqrt2u,w\right)\right\|=\sqrt{u^2+2v^2+w^2}\leq\sqrt M$（原文如此）以及 $\left\|\left(x^2,\sqrt2xy,y^2\right)\right\|=x^2+y^2$，于是有

$$
\left|\left(u,\sqrt2u,w\right)\cdot\left(x^2,\sqrt2xy,y^2\right)\right|\leq\sqrt M\left(x^2+y^2\right),
$$

即 $|f(x,y)|\leq\dfrac12\sqrt M\left(x^2+y^2\right)$. 从而

$$
\left|\iint\limits_{x^2+y^2\leq1}f(x,y)\,\mathrm{d} x\,\mathrm{d} y\right|\leq\frac{\sqrt M}{2}\iint\limits_{x^2+y^2\leq1}\left(x^2+y^2\right)\,\mathrm{d} x\,\mathrm{d} y=\frac{\pi\sqrt M}{4}.
$$
