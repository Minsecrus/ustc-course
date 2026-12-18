---
title: "第 3 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答"
---

# 第 3 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-03-prelim-nonmath) / [答案](/math/cmc/cmc-03-prelim-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-03-prelim-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-03-prelim-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-03-prelim-nonmath/cmc-03-prelim-nonmath.tex) · [🗂️ 原合集（第 18-19 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 170-174 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、计算下列各题（本题共 4 个小题，每题 6 分，共 24 分）

- (1) $\displaystyle\lim_{x\to0}\frac{(1+x)^{\frac{2}{x} }-\mathrm{e}^2\bigl(1-\ln(1+x)\bigr)}{x}$.

  **【解答】** 因为

  $$
  \frac{(1+x)^{\frac{2}{x} }-\mathrm{e}^2\bigl(1-\ln(1+x)\bigr)}{x}
  =\frac{\mathrm{e}^{\frac{2}{x}\ln(1+x)}-\mathrm{e}^2\bigl(1-\ln(1+x)\bigr)}{x},
  $$

  $$
  \lim_{x\to0}\frac{\mathrm{e}^2\ln(1+x)}{x}=\mathrm{e}^2,
  $$

  $$
  \begin{aligned}
  \lim_{x\to0}\frac{\mathrm{e}^{\frac{2}{x}\ln(1+x)}-\mathrm{e}^2}{x}
  &=\mathrm{e}^2\lim_{x\to0}\frac{\mathrm{e}^{\frac{2}{x}\ln(1+x)-2}-1}{x}
  =\mathrm{e}^2\lim_{x\to0}\frac{\frac{2}{x}\ln(1+x)-2}{x}\\
  &=2\mathrm{e}^2\lim_{x\to0}\frac{\ln(1+x)-x}{x^2}
  =2\mathrm{e}^2\lim_{x\to0}\frac{\frac{1}{1+x}-1}{2x}=-\mathrm{e}^2.
  \end{aligned}
  $$

  所以 $\displaystyle\lim_{x\to0}\frac{(1+x)^{\frac{2}{x} }-\mathrm{e}^2\bigl(1-\ln(1+x)\bigr)}{x}=0$.

- (2) 设 $a_n=\cos\dfrac{\theta}{2}\cdot\cos\dfrac{\theta}{2^2}\cdot\cdots\cdot\cos\dfrac{\theta}{2^n}$，求 $\displaystyle\lim_{n\to\infty}a_n$.

  **【解答】** 若 $\theta=0$，则 $\displaystyle\lim_{n\to\infty}a_n=1$.

  若 $\theta\neq0$，则当 $n$ 充分大，使得 $0<\left|\dfrac{\theta}{2^n}\right|<\dfrac{\pi}{2}$ 时，

  $$
  \begin{aligned}
  a_n&=\cos\frac{\theta}{2}\cdot\cos\frac{\theta}{2^2}\cdot\cdots\cdot\cos\frac{\theta}{2^n}
  =\cos\frac{\theta}{2}\cdot\cos\frac{\theta}{2^2}\cdot\cdots\cdot\cos\frac{\theta}{2^n}\cdot\sin\frac{\theta}{2^n}\cdot\frac{1}{\sin\frac{\theta}{2^n} }\\
  &=\cos\frac{\theta}{2}\cdot\cos\frac{\theta}{2^2}\cdot\cdots\cdot\cos\frac{\theta}{2^{n-2} }\cdot\frac{1}{2^2}\sin\frac{\theta}{2^{n-2} }\cdot\frac{1}{\sin\frac{\theta}{2^n} }
  =\frac{\sin\theta}{2^n\sin\frac{\theta}{2^n} }.
  \end{aligned}
  $$

  从而有，

  $$
  \lim_{n\to\infty}a_n=\lim_{n\to\infty}\frac{\sin\theta}{2^n\sin\frac{\theta}{2^n} }=\frac{\sin\theta}{\theta}.
  $$

- (3) 求 $\displaystyle\iint\limits_D\operatorname{sgn}(xy-1)\,\mathrm{d} x\,\mathrm{d} y$，其中 $D=\bigl\{(x,y)\bigm|0\le x\le2,\ 0\le y\le2\bigr\}$.

  **【解答】** 设 $D_1=\left\{(x,y)\,\middle|\,0\le x\le\dfrac12,\ 0\le y\le2\right\}$，

  $$
  D_2=\left\{(x,y)\,\middle|\,\frac12\le x\le2,\ 0\le y\le\frac1x\right\},\quad
  D_3=\left\{(x,y)\,\middle|\,\frac12\le x\le2,\ \frac1x\le y\le2\right\},
  $$

  $$
  \iint\limits_{D_1\cup D_2}\,\mathrm{d} x\,\mathrm{d} y=1+\int_{\frac12}^{2}\frac{\,\mathrm{d} x}{x}=1+2\ln2,\qquad
  \iint\limits_{D_3}\,\mathrm{d} x\,\mathrm{d} y=3-2\ln2,
  $$

  $$
  \iint\limits_D\operatorname{sgn}(xy-1)\,\mathrm{d} x\,\mathrm{d} y=\iint\limits_{D_3}\,\mathrm{d} x\,\mathrm{d} y-\iint\limits_{D_1\cup D_2}\,\mathrm{d} x\,\mathrm{d} y=2-4\ln2.
  $$

- (4) 求级数 $\displaystyle\sum_{n=1}^{\infty}\frac{2n-1}{2^n}x^{2n-2}$ 的和函数，并求级数 $\displaystyle\sum_{n=1}^{\infty}\frac{2n-1}{2^{2n-1} }$ 的和。

  **【解答】** 令 $S(x)=\displaystyle\sum_{n=1}^{\infty}\frac{2n-1}{2^n}x^{2n-2}$，定义区间为 $(-\sqrt2,\sqrt2)$. $\forall x\in(-\sqrt2,\sqrt2)$，则

  $$
  \int_0^x S(t)\,\mathrm{d} t=\sum_{n=1}^{\infty}\int_0^x\frac{2n-1}{2^n}t^{2n-2}\,\mathrm{d} t=\sum_{n=1}^{\infty}\frac{x^{2n-1} }{2^n}
  =\frac{x}{2}\sum_{n=1}^{\infty}\left(\frac{x^2}{2}\right)^{n-1}=\frac{x}{2-x^2}.
  $$

  所以有 $S(x)=\left(\dfrac{x}{2-x^2}\right)'=\dfrac{2+x^2}{(2-x^2)^2}$，$x\in(-\sqrt2,\sqrt2)$.

  $$
  \sum_{n=1}^{\infty}\frac{2n-1}{2^{2n-1} }=\sum_{n=1}^{\infty}\frac{2n-1}{2^n}\left(\frac{1}{\sqrt2}\right)^{2n-2}=S\left(\frac{1}{\sqrt2}\right)=\frac{10}{9}.
  $$

## 第二题（本题两问，每问 8 分，共 16 分）

设 $\{a_n\}_{n=0}^{\infty}$ 为数列，$a,\lambda$ 为有限数，求证：

1. 如果 $\displaystyle\lim_{n\to\infty}a_n=a$，则 $\displaystyle\lim_{n\to\infty}\frac{a_1+a_2+\cdots+a_n}{n}=a$；
2. 如果存在正整数 $p$，使得 $\displaystyle\lim_{n\to\infty}(a_{n+p}-a_n)=\lambda$，则 $\displaystyle\lim_{n\to\infty}\frac{a_n}{n}=\frac{\lambda}{p}$.

**【解答】** 1. 由 $\displaystyle\lim_{n\to\infty}a_n=a$，$\exists M>0$ 使得 $|a_n|\le M$，且 $\forall\varepsilon>0$，$\exists N_1\in\mathbf{N}$，当 $n>N_1$ 时，$|a_n-a|<\dfrac{\varepsilon}{2}$. 因为 $\exists N_2>N_1$，当 $n>N_2$ 时，$\dfrac{N_1(M+|a|)}{n}<\dfrac{\varepsilon}{2}$. 于是

$$
\left|\frac{a_1+a_2+\cdots+a_n}{n}-a\right|\le\frac{N_1(M+|a|)}{n}\frac{\varepsilon}{2}+\frac{n-N_1}{n}\frac{\varepsilon}{2}<\varepsilon,
$$

所以 $\displaystyle\lim_{n\to\infty}\frac{a_1+a_2+\cdots+a_n}{n}=a$.

2. 对于 $i=0,1,\cdots,p-1$，令 $A_n^{(i)}=a_{(n+1)p+i}-a_{np+i}$，易知 $\bigl\{A_n^{(i)}\bigr\}$ 为 $\{a_{n+p}-a_n\}$ 的子列。由于 $\displaystyle\lim_{n\to\infty}(a_{n+p}-a_n)=\lambda$，知 $\displaystyle\lim_{n\to\infty}A_n^{(i)}=\lambda$，从而

$$
\lim_{n\to\infty}\frac{A_1^{(i)}+A_2^{(i)}+\cdots+A_n^{(i)} }{n}=\lambda,
$$

而 $A_1^{(i)}+A_2^{(i)}+\cdots+A_n^{(i)}=a_{(n+1)p+i}-a_{p+i}$，所以

$$
\lim_{n\to\infty}\frac{a_{(n+1)p+i}-a_{p+i} }{n}=\lambda.
$$

由 $\displaystyle\lim_{n\to\infty}\frac{a_{p+i} }{n}=0$，知 $\displaystyle\lim_{n\to\infty}\frac{a_{(n+1)p+i} }{n}=\lambda$. 从而

$$
\lim_{n\to\infty}\frac{a_{(n+1)p+i} }{(n+1)p+i}=\lim_{n\to\infty}\frac{n}{(n+1)p+i}\cdot\frac{a_{(n+1)p+i} }{n}=\frac{\lambda}{p}.
$$

$\forall m\in\mathbf{N}$，$\exists n,p,i\in\mathbf{N}$，$(0\le i\le p-1)$，使得 $m=np+i$，且当 $m\to\infty$ 时，$n\to\infty$，所以有 $\displaystyle\lim_{m\to\infty}\frac{a_m}{m}=\frac{\lambda}{p}$.

## 第三题（15 分）

设函数 $f(x)$ 在闭区间 $[-1,1]$ 上具有连续的三阶导数，且 $f(-1)=0$，$f(1)=1$，$f'(0)=0$，求证：在开区间 $(-1,1)$ 内至少存在一点 $x_0$，使得 $f'''(x_0)=3$.

**【解答】** 由麦克劳林公式，得 $f(x)=f(0)+\dfrac{1}{2!}f''(0)x^2+\dfrac{1}{3!}f'''(\eta)x^3$，$\eta$ 介于 $0$ 和 $x$ 之间，$x\in[-1,1]$. 分别取 $x=1$，$x=-1$，得

$$
1=f(1)=f(0)+\frac{1}{2!}f''(0)+\frac{1}{3!}f'''(\eta_1),\quad 0<\eta_1<1.
$$

$$
0=f(-1)=f(0)+\frac{1}{2!}f''(0)-\frac{1}{3!}f'''(\eta_2),\quad -1<\eta_2<0.
$$

两式相减，得 $f'''(\eta_1)+f'''(\eta_2)=6$.

由于 $f'''(x)$ 在闭区间 $[-1,1]$ 上连续，因此 $f'''(x)$ 在闭区间 $[\eta_2,\eta_1]$ 上有最大值 $M$ 和最小值 $m$，从而有 $m\le\dfrac{f'''(\eta_1)+f'''(\eta_2)}{2}\le M$.

再由闭区间上连续函数的介值定理，至少存在一点 $x_0\in[\eta_2,\eta_1]\subset(-1,1)$，使得

$$
f'''(x_0)=\frac{f'''(\eta_1)+f'''(\eta_2)}{2}=3.
$$

## 第四题（15 分）

在平面上，有一条从点 $(a,0)$ 向右的射线，线密度为 $\rho$。在点 $(0,h)$ 处（其中 $h>0$）有一质量为 $m$ 的质点。求射线对该质点的引力。

**【解答】** 在 $x$ 轴的 $x$ 处取一小段 $\,\mathrm{d} x$，其质量为 $\rho\,\mathrm{d} x$，到质点的距离为 $\sqrt{h^2+x^2}$，这一小段与质点的引力是 $\,\mathrm{d} F=\dfrac{Gm\rho\,\mathrm{d} x}{h^2+x^2}$（其中 $G$ 为引力常数），则有

$$
\begin{aligned}
F_x&=\int_a^{+\infty}\,\mathrm{d} F_x=\int_a^{+\infty}\frac{Gm\rho x\,\mathrm{d} x}{(h^2+x^2)^{3/2} }=\frac{Gm\rho}{2}\int_a^{+\infty}\frac{\,\mathrm{d}(x^2)}{(h^2+x^2)^{3/2} }\\
&=-Gm\rho(h^2+x^2)^{-1/2}\Big|_a^{+\infty}=\frac{Gm\rho}{\sqrt{h^2+a^2} }.
\end{aligned}
$$

类似有

$$
\begin{aligned}
F_y&=\int_a^{+\infty}\,\mathrm{d} F_y=\int_a^{+\infty}\frac{Gm\rho h\,\mathrm{d} x}{(h^2+x^2)^{3/2} }=\int_{\arctan\frac{a}{h} }^{\frac{\pi}{2} }\frac{Gm\rho h^2\sec^2t\,\mathrm{d} t}{h^3\sec^3t}\\
&=\frac{Gm\rho}{h}\int_{\arctan\frac{a}{h} }^{\frac{\pi}{2} }\cos t\,\mathrm{d} t=\frac{Gm\rho}{h}\left(1-\sin\arctan\frac{a}{h}\right)
\end{aligned}
$$

所求引力向量为 $\vec{F}=(F_x,F_y)$.

## 第五题（15 分）

设 $z=z(x,y)$ 是由方程 $F\left(z+\dfrac1x,\ z-\dfrac1y\right)=0$ 确定的隐函数，且具有连续的二阶偏导数，求证：

$$
x^2\frac{\partial z}{\partial x}-y^2\frac{\partial z}{\partial y}=1\ \text{和}\
x^3\frac{\partial^2z}{\partial x^2}+xy(x-y)\frac{\partial^2z}{\partial x\partial y}-y^3\frac{\partial^2z}{\partial y^2}+2=0.
$$

**【解答】** 对方程两边分别关于 $x,y$ 求导，

$$
\frac{\partial z}{\partial x}F_u'-\frac{1}{x^2}F_u'+\frac{\partial z}{\partial x}F_v'=0,\qquad
F_u'\frac{\partial z}{\partial y}+F_v'\frac{\partial z}{\partial y}+F_v'\frac{1}{y^2}=0
$$

由此可得 $\dfrac{\partial z}{\partial x}=\dfrac{F_u'}{x^2(F_u'+F_v')}$，$\dfrac{\partial z}{\partial y}=\dfrac{-F_v'}{y^2(F_u'+F_v')}$，所以 $x^2\dfrac{\partial z}{\partial x}-y^2\dfrac{\partial z}{\partial y}=1$. 对该式再关于 $x,y$ 求导，有

$$
2x\frac{\partial z}{\partial x}+x^2\frac{\partial^2z}{\partial x^2}-y^2\frac{\partial^2z}{\partial y\partial x}=0,\qquad
x^2\frac{\partial^2z}{\partial x\partial y}-2y\frac{\partial z}{\partial y}-y^2\frac{\partial^2z}{\partial y^2}=0
$$

第一个等式乘以 $x$，第二个等式乘以 $y$，相加借助于第一个等式的结论可得

$$
x^3\frac{\partial^2z}{\partial x^2}+xy(x-y)\frac{\partial^2z}{\partial x\partial y}-y^3\frac{\partial^2z}{\partial y^2}+2=0.
$$

## 第六题（15 分）

设函数 $f(x)$ 连续，$a,b,c$ 为常数，$\Sigma$ 是单位球面 $x^2+y^2+z^2=1$。记第一型曲面积分

$$
I=\iint\limits_{\Sigma}f(ax+by+cz)\,\mathrm{d} S.
$$

求证：$I=2\pi\displaystyle\int_{-1}^{1}f\left(\sqrt{a^2+b^2+c^2}\,u\right)\,\mathrm{d} u$.

**【解答】** 由 $\Sigma$ 的面积为 $4\pi$。当 $a,b,c$ 都为零时，等式显然成立。当它们不全为 $0$ 时，可知原点到平面 $ax+by+cz+d=0$ 的距离是 $\dfrac{|d|}{\sqrt{a^2+b^2+c^2} }$。

设平面 $P_u:u=\dfrac{ax+by+cz}{\sqrt{a^2+b^2+c^2} }$ 其中 $u$ 固定，则 $|u|$ 是原点到平面 $P_u$ 的距离，从而 $-1\le u\le1$。两平面 $P_u$ 和 $P_{u+\,\mathrm{d} u}$ 截单位球 $\Sigma$ 的截下的部分上，被积函数取值为 $f\left(\sqrt{a^2+b^2+c^2}\,u\right)$。这部分摊开可以看成是一个细长条，这个细长条的长是 $2\pi\sqrt{1-u^2}$，宽是 $\dfrac{\,\mathrm{d} u}{\sqrt{1-u^2} }$，它的面积为 $2\pi\,\mathrm{d} u$，故得证。
