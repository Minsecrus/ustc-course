---
title: "第 1 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答"
---

# 第 1 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-01-final-nonmath) / [答案](/math/cmc/cmc-01-final-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-01-final-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（106 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-01-final-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-01-final-nonmath/cmc-01-final-nonmath.tex) · [🗂️ 原合集（第 66-67 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 361-367 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、计算下列各题（共 20 分，每小题各 5 分）

- (1) 求极限 $\displaystyle\lim_{n\to\infty}\sum_{k=1}^{n-1}\Bigl(1+\frac{k}{n}\Bigr)\sin\frac{k\pi}{n^2}$.

  **【解答】** 记 $S_n=\displaystyle\sum_{k=1}^{n-1}\Bigl(1+\frac{k}{n}\Bigr)\sin\frac{k\pi}{n^2}$，则

  $$
  \begin{aligned}
  S_n&=\sum_{k=1}^{n-1}\left(1+\frac{k}{n}\right)\left(\frac{k\pi}{n^2}+o\Bigl(\frac{1}{n^2}\Bigr)\right)\\
  &=\frac{\pi}{n^2}\sum_{k=1}^{n-1}k+\frac{\pi}{n^3}\sum_{k=1}^{n-1}k^2+o\Bigl(\frac{1}{n}\Bigr)\to\frac{\pi}{2}+\frac{\pi}{3}=\frac{5\pi}{6}.
  \end{aligned}
  $$

- (2) 计算 $\displaystyle\iint\limits_{\Sigma}\frac{ax\,\mathrm{d} y\,\mathrm{d} z+(z+a)^2\,\mathrm{d} x\,\mathrm{d} y}{\sqrt{x^2+y^2+z^2} }$，其中 $\Sigma$ 为下半球面 $z=-\sqrt{a^2-y^2-x^2}$ 的上侧，$a$ 为大于 $0$ 的常数.

  **【解答】** 将 $\Sigma$（或分片后）投影到相应坐标平面上化为二重积分逐块计算.

  $$
  I_1=\frac{1}{a}\iint\limits_{\Sigma}ax\,\mathrm{d} y\,\mathrm{d} z=-2\iint\limits_{D_{yz} }\sqrt{a^2-(y^2+z^2)}\,\mathrm{d} y\,\mathrm{d} z,
  $$

  其中 $D_{yz}$ 为 $yOz$ 面上的半圆 $y^2+z^2\le a^2,\ z\le 0$. 用极坐标，得

  $$
  I_1=-2\int_{\pi}^{2\pi}\,\mathrm{d}\theta\int_0^a\sqrt{a^2-r^2}\,r\,\mathrm{d} r=-\frac{2}{3}\pi a^3.
  $$

  $$
  \begin{aligned}
  I_2&=\frac{1}{a}\iint\limits_{\Sigma}(z+a)^2\,\mathrm{d} x\,\mathrm{d} y\\
  &=\frac{1}{a}\iint\limits_{D_{xy} }\Bigl[a-\sqrt{a^2-(x^2+y^2)}\Bigr]^2\,\mathrm{d} x\,\mathrm{d} y,
  \end{aligned}
  $$

  其中 $D_{xy}$ 为 $xOy$ 平面上的圆域 $x^2+y^2\le a^2$. 由极坐标，得

  $$
  I_2=\frac{1}{a}\int_0^{2\pi}\,\mathrm{d}\theta\int_0^a\left(2a^2-2a\sqrt{a^2-r^2}-r^2\right)r\,\mathrm{d} r=\frac{\pi}{6}a^3.
  $$

  因此，

  $$
  I=I_1+I_2=-\frac{\pi}{2}a^3.
  $$

- (3) 现要设计一个容积为 $V$ 的一个圆柱体的容器. 已知上下两底的材料费为单位面积 $a$ 元，而侧面的材料费为单位面积 $b$ 元. 试给出最节省的设计方案：即高与上下底的直径之比为何值时所需费用最少？

  **【解答】** 设圆柱容器的高为 $h$，上下底的径为 $r$，则有 $\pi r^2h=V$ 或 $h=\dfrac{V}{\pi r^2}$. 所需费用为

  $$
  F(r)=2a\pi r^2+2b\pi rh=2a\pi r^2+\frac{2bV}{r}.
  $$

  显然，$F'(r)=4a\pi r-\dfrac{2bV}{r^2}$.

  令 $F'(r)=0$，也即 $r^3=\dfrac{bV}{2a\pi}$；这时高与底的直径之比为

  $$
  \frac{h}{2r}=\frac{V}{2\pi r^3}=\frac{a}{b}.
  $$

- (4) 已知 $f(x)$ 在 $\left(\dfrac14,\dfrac12\right)$ 内满足 $f'(x)=\dfrac{1}{\sin^3x+\cos^3x}$，求 $f(x)$.

  **【解答】** 由

  $$
  \sin^3x+\cos^3x=\frac{1}{\sqrt2}\cos\Bigl(\frac{\pi}{4}-x\Bigr)\Bigl[1+2\sin^2\Bigl(\frac{\pi}{4}-x\Bigr)\Bigr],
  $$

  得

  $$
  I=\sqrt2\int\frac{\,\mathrm{d} x}{\cos\bigl(\frac{\pi}{4}-x\bigr)\bigl[1+2\sin^2\bigl(\frac{\pi}{4}-x\bigr)\bigr]},
  $$

  令 $u=\dfrac{\pi}{4}-x$，得

  $$
  \begin{aligned}
  I&=-\sqrt2\int\frac{\,\mathrm{d} u}{\cos u\,(1+2\sin^2u)}\\
  &=-\sqrt2\int\frac{\,\mathrm{d}\sin u}{\cos^2u\,(1+2\sin^2u)}\\
  &\xlongequal{\text{令 }t=\sin u}-\sqrt2\int\frac{\,\mathrm{d} t}{(1-t^2)(1+1t^2)}=-\frac{\sqrt2}{3}\left[\int\frac{\,\mathrm{d} t}{1-t^2}+\int\frac{2\,\mathrm{d} t}{1+2t^2}\right]\\
  &=-\frac{\sqrt2}{3}\left[\frac12\ln\left|\frac{1+t}{1-t}\right|+\sqrt2\arctan\sqrt2t\right]+C\\
  &=-\frac{\sqrt2}{6}\ln\left|\frac{1+\sin\bigl(\frac{\pi}{4}-x\bigr)}{1-\sin\bigl(\frac{\pi}{4}-x\bigr)}\right|-\frac23\arctan\Bigl(\sqrt2\sin\Bigl(\frac{\pi}{4}-x\Bigr)\Bigr)+C.
  \end{aligned}
  $$

  （第三行中的 $(1+1t^2)$ 原文如此，应为 $(1+2t^2)$.）

## 二、（共 10 分，第（1）小题 4 分，第（2）小题 6 分）求下列极限：

- (1) $\displaystyle\lim_{n\to\infty}n\left[\Bigl(1+\frac{1}{n}\Bigr)^n-e\right]$；

  **【解答】** 

  $$
  \begin{aligned}
  \left(1+\frac1n\right)^n-e&=e^{1-\frac{1}{2n}+o(\frac1n)}-e\\
  &=e\left[e^{-\frac{1}{2n}+o(\frac1n)}-1\right]\\
  &=e\left[\Bigl\{1-\frac{1}{2n}+o\Bigl(\frac1n\Bigr)\Bigr\}-1\right]=e\left[-\frac{1}{2n}+o\Bigl(\frac1n\Bigr)\right].
  \end{aligned}
  $$

  因此，$\displaystyle\lim_{n\to\infty}n\Bigl[\Bigl(1+\frac1n\Bigr)^n-e\Bigr]=-\frac{e}{2}$.

- (2) $\displaystyle\lim_{n\to\infty}\left(\frac{a^{1/n}+b^{1/n}+c^{1/n} }{3}\right)^n$，其中 $a>0,\ b>0,\ c>0$.

  **【解答】** 由泰勒公式有

  $$
  \begin{aligned}
  a^{1/n}&=e^{\ln a/n}=1+\frac1n\ln a+o\Bigl(\frac1n\Bigr)\quad(n\to+\infty),\\
  b^{1/n}&=e^{\ln b/n}=1+\frac1n\ln b+o\Bigl(\frac1n\Bigr)\quad(n\to+\infty),\\
  c^{1/n}&=e^{\ln c/n}=1+\frac1n\ln c+o\Bigl(\frac1n\Bigr)\quad(n\to+\infty).
  \end{aligned}
  $$

  因此，

  $$
  \frac13\left(a^{1/n}+b^{1/n}+c^{1/n}\right)=1+\frac1n\ln\sqrt[3]{abc}+o\Bigl(\frac1n\Bigr)\quad(n\to+\infty),
  $$

  $$
  \left(\frac{a^{1/n}+b^{1/n}+c^{1/n} }{3}\right)^n=\left[1+\frac1n\ln\sqrt[3]{abc}+o\Bigl(\frac1n\Bigr)\right]^n.
  $$

  令 $\alpha_n=\dfrac1n\ln\sqrt[3]{abc}+o\Bigl(\dfrac1n\Bigr)$，上式可改写成

  $$
  \left(\frac{a^{1/n}+b^{1/n}+c^{1/n} }{3}\right)^n=\left[(1+\alpha_n)^{1/\alpha_n}\right]^{n\alpha_n}.
  $$

  显然，$(1+\alpha_n)^{1/\alpha_n}\to e\ (n\to+\infty)$，

  $$
  n\alpha_n\to\ln\sqrt[3]{abc}\quad(n\to+\infty),
  $$

  所以，

  $$
  \lim_{n\to\infty}\left(\frac{a^{1/n}+b^{1/n}+c^{1/n} }{3}\right)^n=\sqrt[3]{abc}.
  $$

## 三、（10 分）

设 $f(x)$ 在 $x=1$ 点附近有定义，且在 $x=1$ 点可导，并已知 $f(1)=0,\ f'(1)=2$. 求

$$
\lim_{x\to0}\frac{f(\sin^2x+\cos x)}{x^2+x\tan x}.
$$

**【解答】** 由题设可知：

$$
\lim_{y\to1}\frac{f(y)-f(1)}{y-1}=\lim_{y\to1}\frac{f(y)}{y-1}=f'(1)=2.
$$

令 $y=\sin^2x+\cos x$，那么当 $x\to0$ 时，

$$
y=\sin^2x+\cos x\to1,
$$

故由上式有 $\displaystyle\lim_{x\to0}\frac{f(\sin^2x+\cos x)}{\sin^2x+\cos x-1}=2$.

$$
\begin{aligned}
&\lim_{x\to0}\frac{f(\sin^2x+\cos x)}{x^2+x\tan x}\\
={}&\lim_{x\to0}\left(\frac{f(\sin^2x+\cos x)}{\sin^2x+\cos x-1}\times\frac{\sin^2x+\cos x-1}{x^2+x\tan x}\right)\\
={}&2\lim_{x\to0}\frac{\sin^2x+\cos x-1}{x^2+x\tan x}=\frac12.
\end{aligned}
$$

red{【注】}最后一步的极限可用常规的办法——洛比达法则或泰劳展开——求出.

## 四、（10 分）

设 $f(x)$ 在 $[0,+\infty)$ 上连续，并且无穷积分 $\displaystyle\int_0^{\infty}f(x)\,\mathrm{d} x$ 收敛. 求

$$
\lim_{y\to+\infty}\frac{1}{y}\int_0^y xf(x)\,\mathrm{d} x.
$$

**【解答】** 设 $\displaystyle\int_0^{+\infty}f(x)\,\mathrm{d} x=l$，并令

$$
F(x)=\int_0^x f(t)\,\mathrm{d} t,\quad\text{则}\quad F'(x)=f(x),
$$

并有 $\displaystyle\lim_{x\to+\infty}F(x)=l$.

对于任意的 $y>0$，有

$$
\begin{aligned}
\frac1y\int_0^y xf(x)\,\mathrm{d} x&=\frac1y\int_0^y x\,\mathrm{d} F(x)\\
&=\frac1y\,xF(x)\Big|_{x=0}^{x=y}-\frac1y\int_0^yF(x)\,\mathrm{d} x\\
&=F(y)-\frac1y\int_0^yF(x)\,\mathrm{d} x.
\end{aligned}
$$

根据洛比达法则和变上限积分的求导公式，不难看出

$$
\lim_{y\to+\infty}\frac1y\int_0^yF(x)\,\mathrm{d} x=\lim_{y\to+\infty}F(y)=l.
$$

因此，$\displaystyle\lim_{y\to+\infty}\frac1y\int_0^y xf(x)\,\mathrm{d} x=l-l=0$.

## 五、（共 12 分）

设函数 $f(x)$ 在 $[0,1]$ 上连续，在 $(0,1)$ 内可微，且 $f(0)=f(1)=0,\ f\bigl(\frac12\bigr)=1$. 证明：

- (1) 存在一个 $\xi\in\left(\dfrac12,1\right)$ 使得 $f(\xi)=\xi$；
- (2) 存在一个 $\eta\in(0,\xi)$ 使得 $f'(\eta)=f(\eta)-\eta+1$.

**【解答】** (1) 令 $F(x)=f(x)-x$，则 $F(x)$ 在 $[0,1]$ 上连续，且有 $F\left(\dfrac12\right)=\dfrac12>0,\ F(1)=-1<0$，所以，存在一个 $\xi\in\left(\dfrac12,1\right)$，使得 $F(\xi)=0$，即 $f(\xi)=\xi$.

(2) 令 $G(x)=e^{-x}[f(x)-x]$，那么 $G(0)=G(\xi)=0$. 这样，存在一个 $\eta\in(0,\xi)$，使得 $G'(\eta)=0$，即

$$
G'(\eta)=e^{-\eta}[f'(\eta)-1]-e^{-\eta}[f(\eta)-\eta]=0.
$$

也即 $f'(\eta)=f(\eta)-\eta+1$.

## 六、（14 分）

设 $n>1$ 为整数，$F(x)=\displaystyle\int_0^x e^{-t}\Bigl(1+\frac{t}{1!}+\frac{t^2}{2!}+\dots+\frac{t^n}{n!}\Bigr)\,\mathrm{d} t$. 证明：方程 $F(x)=\dfrac{n}{2}$ 在 $\left(\dfrac{n}{2},n\right)$ 内至少有一个根.

**【解答】** 因为

$$
e^{-t}\left(1+\frac{t}{1!}+\frac{t^2}{2!}+\dots+\frac{t^n}{n!}\right)<1,\quad\forall t>0,
$$

故有

$$
F\left(\frac{n}{2}\right)=\int_0^{\frac{n}{2} }e^{-t}\left(1+\frac{t}{1!}+\frac{t^2}{2!}+\dots+\frac{t^n}{n!}\right)\,\mathrm{d} t<\frac{n}{2}.
$$

下面只需证明 $F(n)>\dfrac{n}{2}$ 即可. 由于

$$
\begin{aligned}
F(n)&=\int_0^n e^{-t}\left(1+\frac{t}{1!}+\frac{t^2}{2!}+\dots+\frac{t^n}{n!}\right)\,\mathrm{d} t\\
&=-\int_0^n\left(1+\frac{t}{1!}+\frac{t^2}{2!}+\dots+\frac{t^n}{n!}\right)\,\mathrm{d} e^{-t}\\
&=1-e^{-n}\left(1+\frac{n}{1!}+\frac{n^2}{2!}+\dots+\frac{n^n}{n!}\right)\\
&\qquad+\int_0^n e^{-t}\left(1+\frac{t}{1!}+\frac{t^2}{2!}+\dots+\frac{t^{n-1} }{(n-1)!}\right)\,\mathrm{d} t,
\end{aligned}
$$

由此推出

$$
\begin{aligned}
F(n)&=\int_0^n e^{-t}\left(1+\frac{t}{1!}+\frac{t^2}{2!}+\dots+\frac{t^n}{n!}\right)\,\mathrm{d} t\\
&=1-e^{-n}\left(1+\frac{n}{1!}+\frac{n^2}{2!}+\dots+\frac{n^n}{n!}\right)\\
&\qquad+1-e^{-n}\left(1+\frac{n}{1!}+\frac{n^2}{2!}+\dots+\frac{n^{n-1} }{(n-1)!}\right)\\
&\qquad+\dots+1-e^{-n}\left(1+\frac{n}{1!}\right)+1-e^{-n}.
\end{aligned}
$$

记 $a_i=\dfrac{n^i}{i!}$，那么 $a_0=1<a_1<a_2<\dots<a_n$. 观察下面的方阵

$$
\begin{aligned}
&\begin{pmatrix}
a_0 & 0 & \cdots & 0\\
a_0 & a_1 & \cdots & 0\\
\dots & \dots & \ddots & 0\\
a_0 & a_1 & \cdots & a_n
\end{pmatrix}
+
\begin{pmatrix}
a_0 & a_1 & \cdots & a_n\\
0 & a_1 & \cdots & a_n\\
0 & \dots & \ddots & \dots\\
0 & 0 & 0 & a_n
\end{pmatrix}\\
={}&\begin{pmatrix}
2a_0 & a_1 & \cdots & a_n\\
a_0 & 2a_1 & \cdots & a_n\\
\dots & \dots & \dots & \dots\\
a_0 & a_1 & \cdots & 2a_n
\end{pmatrix}.
\end{aligned}
$$

整个矩阵的所有元素之和为

$$
\begin{aligned}
&(n+2)(1+a_1+a_2+\cdots+a_n)\\
={}&(n+2)\left(1+\frac{n}{1!}+\frac{n^2}{2!}+\dots+\frac{n^n}{n!}\right).
\end{aligned}
$$

基于上述观察，由（*）式我们便得到

$$
\begin{aligned}
F(n)&>n+1-\frac{(n+2)}{2}e^{-n}\left(1+\frac{n}{1!}+\frac{n^2}{2!}+\dots+\frac{n^n}{n!}\right)\\
&>n+1-\frac{(n+2)}{2}=\frac{n}{2}.
\end{aligned}
$$

## 七、（12 分）

是否存在 $\mathbb{R}^1$ 中的可微函数 $f(x)$ 使得 $f(f(x))=1+x^2+x^4-x^3-x^5$？若存在，请给出一个例子；若不存在，请给出证明.

**【解答】** **【思路一】**：不存在. 假设存在 $\mathbb{R}^1$ 中的可微函数 $f(x)$ 使得

$$
f(f(x))=1+x^2+x^4-x^3-x^5.
$$

考虑方程 $f(f(x))=x$，即

$$
1+x^2+x^4-x^3-x^5=x,\quad\text{或}\quad(x-1)(x^4+x^2+1)=0.
$$

此方程有惟一实数根 $x=1$，即 $f(f(x))$ 有惟一不动点 $x=1$.

下面说明 $x=1$ 也是 $f(x)$ 的不动点.

事实上，令 $f(1)=t$，则

$$
f(t)=f(f(1))=1,\quad f(f(t))=f(1)=t,
$$

因此 $t=1$. 如所需. 记 $g(x)=f(f(x))$，则一方面，

$$
\bigl[g(x)\bigr]'=\bigl[f(f(x))\bigr]'\Rightarrow g'(1)=\bigl(f'(1)\bigr)^2\ge0.
$$

另一方面，

$$
\begin{aligned}
g'(x)&=\left(1+x^2+x^4-x^3-x^5\right)'\\
&=2x+4x^3-3x^2-5x^4,
\end{aligned}
$$

从而 $g'(1)=-2$. 矛盾. 所以，不存在 $\mathbb{R}^1$ 中的可微函数 $f(x)$ 使得

$$
f(f(x))=1+x^2+x^4-x^3-x^5.
$$

**【思路二】**：满足条件的函数不存在. 理由如下：

首先，不存在 $x_k\to+\infty$，使 $f(x_k)$ 有界，否则

$$
f(f(x_k))=1+x_k^2+x_k^4-x_k^3-x_k^5
$$

有界，矛盾. 因此 $\displaystyle\lim_{x\to+\infty}f(x)=\infty$. 从而由连续函数的介值性有 $\displaystyle\lim_{x\to+\infty}f(x)=+\infty$ 或 $\displaystyle\lim_{x\to+\infty}f(x)=-\infty$.

若 $\displaystyle\lim_{x\to+\infty}f(x)=+\infty$，则

$$
\lim_{x\to+\infty}f(f(x))=\lim_{y\to+\infty}f(y)=-\infty,\ \text{矛盾}.
$$

若 $\displaystyle\lim_{x\to+\infty}f(x)=-\infty$，则

$$
\lim_{x\to+\infty}f(f(x))=\lim_{y\to-\infty}f(y)=+\infty,\ \text{矛盾}.
$$

因此，无论哪种情况都不可能.

## 八、（12 分）

设 $f(x)$ 在 $[0,\infty)$ 上一致连续，且对于固定的 $x\in[0,\infty)$，当自然数 $n\to\infty$ 时 $f(x+n)\to0$. 证明函数序列 $\{f(x+n):n=1,2,\dots\}$ 在 $[0,1]$ 上一致收敛于 $0$.

**【解答】** 由于 $f(x)$ 在 $[0,\infty)$ 上一致连续，故对于任意给定的 $\varepsilon>0$，存在一个 $\delta>0$ 使得

$$
\left|f(x_1)-f(x_2)\right|<\frac{\varepsilon}{2},\quad\text{只要}\ \left|x_1-x_2\right|<\delta\quad(x_1\ge0,\ x_2\ge0).
$$

取一个充分大的自然数 $m$，使得 $m>\delta^{-1}$，并在 $[0,1]$ 中取 $m$ 个点：

$$
x_1=0<x_2<\dots<x_m=1,
$$

其中 $x_j=\dfrac{j}{m}\ (j=1,2,\dots,m)$. 这样，对于每一个 $j$，

$$
\left|x_{j+1}-x_j\right|=\frac{1}{m}<\delta.
$$

又由于 $\displaystyle\lim_{n\to\infty}f(x+n)=0$，故对于每一个 $x_j$，存在一个 $N_j$ 使得 $\left|f(x_j+n)\right|<\dfrac{\varepsilon}{2}$，只要 $n>N_j$，这里的 $\varepsilon$ 是前面给定的.

令 $N=\max\{N_1,\dots,N_m\}$，那么只要 $n>N$，则

$$
\left|f(x_j+n)\right|<\frac{\varepsilon}{2},
$$

其中 $j=1,2,\dots,m$. 设 $x\in[0,1]$ 是任意一点，这时总有一个 $x_j$ 使得 $x\in[x_j,x_{j+1}]$.

由 $f(x)$ 在 $[0,+\infty)$ 上一致连续性及 $\left|x-x_j\right|<\delta$，可知，

$$
\left|f(x_j+n)-f(x+n)\right|<\frac{\varepsilon}{2}\quad(\forall n=1,2,\dots);
$$

另一方面，只要 $n>N$，则 $\left|f(x_j+n)\right|<\dfrac{\varepsilon}{2}$.

这样，由后面证得的两个式子就得到：只要

$$
n>N,\ x\in[0,1],\quad\text{则}\quad\left|f(x+n)\right|<\varepsilon,
$$

注意到这里的 $N$ 的选取与点 $x$ 无关，这就证实了函数序列 $\{f(x+n):n=1,2,\dots\}$ 在 $[0,1]$ 上一致收敛于 $0$.
