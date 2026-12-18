---
title: "2025 年秋季学期数学分析 A3 期中试卷及参考解答"
---

# 2025 年秋季学期数学分析 A3 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a3/2025-fall-midterm) / [答案](/math/mathematical-analysis-a3/2025-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/pdf/2025-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（91 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a3/pdf/2025-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/latex/2025-fall-midterm/2025-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a3/raw/2025-fall-midterm.pdf)

</div>

## 一、判别下列级数的敛散性（28 分）

1. 判别级数 $\displaystyle\sum_{n=1}^{\infty}n^2\sin\frac\pi{2^n}$ 的敛散性。

   **【解答】** **（本大题）给分建议：没有说明原因直接给出正确答案至多得3分。**

   记 $a_n=n^2\sin\dfrac\pi{2^n}$，由比值判别法有：

   $$
   \lim_{n\to\infty}\frac{a_{n+1} }{a_n}=\lim_{n\to\infty}\left[\frac{(n+1)^2}{n^2}\cdot\frac{\sin(\pi/2^{n+1})}{\sin(\pi/2^n)}\right]=\frac12<1,
   $$

   因此级数收敛。

2. 判别级数 $\displaystyle\sum_{n=1}^{\infty}\left(e-\left(1+\frac1n\right)^n\right)$ 的敛散性。

   **【解答】** 记 $a_n=e-(1+\frac1n)^n>0$。由 $\displaystyle\sum_{n=1}^{\infty}\frac1n$ 发散和

   $$
   \lim_{n\to\infty}\frac{a_n}{1/n}=\frac e2,
   $$

   因此由比较判别法知级数发散。

3. 判别级数 $\displaystyle\sum_{n=1}^{\infty}\frac{\cos n}{n+\sqrt n}$ 的敛散性。

   **【解答】** 由 Dirichlet 判别法知：$\displaystyle\sum_{n=1}^{\infty}\frac{\cos n}n$ 收敛，注意到

   $$
   \frac{\cos n}{n+\sqrt n}=\frac{\cos n}n\cdot\frac1{1+1/\sqrt n},
   $$

   和 $\dfrac1{1+1/\sqrt n}$ 单调递增收敛于1，因此利用 Abel 判别法知收敛。

4. 判别无穷乘积 $\displaystyle\prod_{n=2}^{\infty}\frac{n^3-1}{n^3+1}$ 的敛散性。

   **【解答】** 记 $\displaystyle a_n=\frac{n^3-1}{n^3+1}=1-\frac2{n^3+1}$。

   法1. 直接计算其值为 $\dfrac23$。

   法2. 考虑

   $$
   \ln a_n=\ln\left(1-\frac2{n^3+1}\right)\sim-\frac2{n^3}\qquad(n\to\infty).
   $$

   因为 $\displaystyle\sum_{n=2}^{\infty}\frac1{n^3}$ 收敛，所以 $\displaystyle\sum_{n=2}^{\infty}\ln a_n$ 绝对收敛，因此无穷乘积收敛（且收敛到非零值）。

## 二、（12 分）

设数列 $\{a_n\}$ 满足 $a_n\ne0$ 且 $\displaystyle\lim_{n\to\infty}\frac n{a_n}=1$，讨论级数 $\displaystyle\sum_{n=1}^{\infty}(-1)^{n+1}\frac{a_n+a_{n+1} }{a_na_{n+1} }$ 的绝对收敛性与条件收敛性。

**【解答】** 注意到 $S_n=\dfrac1{a_1}+(-1)^{n+1}\dfrac1{a_{n+1} }$，利用题目条件可得：$\displaystyle\lim_{n\to\infty}S_n=\frac1{a_1}$，因此级数收敛。（6分）

不妨设 $a_n>0$，注意到

$$
\lim_{n\to\infty}\frac{\dfrac{a_n+a_{n+1} }{a_na_{n+1} } }{1/n}=2,
$$

因此可知级数是条件收敛的。（6分）

## 三、（16 分）

求下列幂级数的收敛域及和函数（其中 $H_n=1+\frac12+\cdots+\frac1n$）：

$$
\sum_{n=1}^{\infty}\frac{x^n}n,\qquad \sum_{n=1}^{\infty}H_nx^n.
$$

**【解答】** 1. 第一个幂级数

$$
S_1(x)=\sum_{n=1}^{\infty}\frac{x^n}n.
$$

收敛半径用根值判别法或比值判别法：

$$
\lim_{n\to\infty}\left|\frac{a_{n+1} }{a_n}\right|=\lim_{n\to\infty}\frac n{n+1}=1,
$$

所以收敛半径 $R=1$。当 $x=1$ 时，级数为 $\sum\frac1n$ 调和级数，发散。当 $x=-1$ 时，级数为 $\sum\frac{(-1)^n}n$ 交错调和级数，收敛。因此收敛域为：$[-1,1)$。（4分）

已知公式（对 $|x|<1$）：$\displaystyle\sum_{n=1}^{\infty}\frac{x^n}n=-\ln(1-x)$。

在 $x=-1$ 时也成立（Abel 定理）：$\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^n}n=-\ln2$。

所以：（4分）$\displaystyle S_1(x)=-\ln(1-x),\quad x\in[-1,1)$。

2. 第二个幂级数

$$
S_2(x)=\sum_{n=1}^{\infty}H_nx^n,\qquad H_n=1+\frac12+\cdots+\frac1n.
$$

注意到 $\displaystyle\limsup_{n\to\infty}\sqrt[n]{H_n}=1$，因此收敛半径 $R=1$。当 $x=1$ 时，$H_n\to\infty$ 时，一般项不趋于0，发散。当 $x=-1$ 时，$H_n$ 递增趋于 $+\infty$，$(-1)^nH_n$ 不趋于0（因 $H_n$ 不趋于0），所以发散。因此收敛域为：$(-1,1)$。（4分）

注意到

$$
\begin{aligned}
\sum_{n=1}^{\infty}H_nx^n
&=\sum_{n=1}^{\infty}\sum_{k=1}^n\frac1k x^n
=\sum_{k=1}^{\infty}\frac1k\sum_{n=k}^{\infty}x^n\\
&=\sum_{k=1}^{\infty}\frac1k\cdot\frac{x^k}{1-x}
=\frac1{1-x}\sum_{k=1}^{\infty}\frac{x^k}k.
\end{aligned}
$$

所以：（4分）$\displaystyle S_2(x)=\frac{-\ln(1-x)}{1-x},\quad |x|<1$。

## 四、（12 分）

设函数列 $f_n(x)=n^\alpha xe^{-nx}$（$n=1,2,\cdots$，$\alpha\in\mathbb R$），讨论 $\{f_n(x)\}$ 在区间 $[0,1]$ 上的一致收敛性。

**【解答】** 注意到当 $x=0$ 时，$f_n(0)=0$。当 $x>0$ 时，$e^{-nx}\to0$ 的速度快于 $n^\alpha$ 的增长，因此

$$
\lim_{n\to\infty}f_n(x)=0,\qquad\forall x\in[0,1].
$$

故极限函数为（4分）$f(x)\equiv0,\ x\in[0,1]$。

定义（2分）

$$
M_n=\sup_{x\in[0,1]}|f_n(x)-f(x)|=\sup_{x\in[0,1]}n^\alpha xe^{-nx}.
$$

令 $g(x)=xe^{-nx}$，求导：

$$
g'(x)=e^{-nx}-nxe^{-nx}=e^{-nx}(1-nx).
$$

令 $g'(x)=0$，得 $x=1/n$（当 $n\ge2$ 时该点在区间内）。计算：

$$
g\left(\frac1n\right)=\frac1n e^{-1}.
$$

因此 $\displaystyle M_n=n^\alpha\cdot\frac1n e^{-1}=\frac1e n^{\alpha-1}$。

其一致收敛等价于 $\lim_{n\to\infty}M_n=0$，因此函数列 $\{f_n(x)\}$ 在 $[0,1]$ 上当且仅当 $\alpha<1$ 时一致收敛于极限函数 $f(x)\equiv0$。（6分）

## 五、（10 分）

设单调递减数列 $\{a_n\}$ 满足 $\displaystyle\lim_{n\to\infty}a_n=0$ 且 $\displaystyle\left\{\sum_{k=1}^n(a_k-a_n)\right\}$ 有界，证明级数 $\displaystyle\sum_{n=1}^{\infty}a_n$ 收敛。

**【解答】** 证明：由题目条件知，存在 $M>0$ 使得 $0\le S_n-na_n\le M$。对于任意的 $m\le n$，有

$$
M\ge\sum_{k=1}^m(a_k-a_n)+\sum_{k=m+1}^n(a_k-a_n)\ge\sum_{k=1}^m(a_k-a_n)=S_m-ma_n,\qquad(4)
$$

令 $n\to\infty$ 可得 $S_m\le M$。由于 $a_n\ge0$，因此级数 $\displaystyle\sum_{n=1}^{\infty}a_n$ 收敛。（6分）

## 六、（10 分）

设 $\{f_n(x)\}$ 是 $[a,b]$ 上的连续函数列，且对每个 $x\in[a,b]$，数列 $\{f_n(x)\}$ 单调增加收敛于 $f(x)$，证明函数 $f(x)$ 在 $[a,b]$ 上必有最小值。

**【解答】** 证明：**先证：$f(x)$ 有下界且下确界有限。** 由题目中的单调收敛的条件知，对所有 $x$，$f(x)\ge f_1(x)$。而 $f_1(x)$ 连续，在 $[a,b]$ 上有最小值 $m_1$，于是

$$
f(x)\ge m_1>-\infty,
$$

这表明 $f(x)$ 有下界且下确界 $m=\inf_{x\in[a,b]}f(x)>-\infty$。（3分）

**问题转化为证明：存在 $x^*\in[a,b]$ 使得 $f(x^*)=m$ 即可。证明正确（7分）**

**方法一、** 由下确界定义知，存在序列 $\{y_k\}\subset[a,b]$ 使得 $\displaystyle\lim_{k\to\infty}f(y_k)=m$。假设 $f(x)>m$ 对所有 $x$ 成立，那么对每个 $x$，存在自然数 $n_x$ 使得

$$
f_{n_x}(x)>m.
$$

因为 $f_{n_x}$ 连续，存在开邻域 $U_x$ 使得

$$
f_{n_x}(y)>m\qquad\forall y\in U_x\cap[a,b].
$$

由 $f_n(y)$ 单调增，当 $n\ge n_x$ 时，$f_n(y)\ge f_{n_x}(y)>m$，所以

$$
f(y)=\lim_{n\to\infty}f_n(y)\ge f_{n_x}(y)>m.
$$

由于 $[a,b]$ 被这些 $U_x$ 覆盖，存在有限子覆盖 $U_{x_1},\ldots,U_{x_r}$。令

$$
N=\max\{n_{x_1},\ldots,n_{x_r}\}.
$$

则对任意 $y\in[a,b]$，$y$ 属于某个 $U_{x_j}$，于是

$$
f_N(y)\ge f_{n_{x_j} }(y)>m.
$$

由于 $f_N$ 连续，在紧集 $[a,b]$ 上有最小值 $\mu_N=\min_{[a,b]}f_N$，那么 $\mu_N>m$。

由 $f_n\uparrow f$，有 $f(y)\ge f_N(y)\ge\mu_N>m$ 对所有 $y$ 成立。于是 $\inf_{[a,b]}f\ge\mu_N>m$，这与 $m=\inf f$ 矛盾。矛盾说明假设“$f(x)>m$ 对所有 $x$”错误，因此存在 $x^*\in[a,b]$ 使得 $f(x^*)=m$，即 $f$ 在 $[a,b]$ 上取得最小值。

**方法二、** 由下确界定义知，存在序列 $\{y_k\}\subset[a,b]$ 使得 $\lim_{k\to\infty}f(y_k)=m$。由于 $\{y_k\}\subset[a,b]$，因此存在收敛子列 $\{y_{k_j}\}$ 使得 $\lim_{j\to\infty}y_{k_j}=x^*\in[a,b]$。断言：$f(x^*)=m$。

由 $m$ 的定义显然知：$f(x^*)\ge m$。由于 $\lim_{n\to\infty}f_n(x^*)=f(x^*)$，于是 $\forall\epsilon>0,\ \exists N\in\mathbb N^*$ 使得当 $n\ge N$ 时，有

$$
f(x^*)-f_n(x^*)<\frac\epsilon2.
$$

特别地，$f_N(x^*)>f(x^*)-\epsilon/2$。又函数 $f_N(x)$ 连续，因此 $\exists\delta>0$ 使得当 $|x-x^*|<\delta$ 时有

$$
f_N(x)>f_N(x^*)-\frac\epsilon2>f(x^*)-\epsilon.
$$

从而有：$f(x)\ge f_N(x)>f_N(x^*)-\epsilon/2>f(x^*)-\epsilon$。

特别地有，$f(y_{k_j})\ge f(x^*)-\epsilon$，和 $m\ge f(x^*)-\epsilon$，由 $\epsilon$ 的任意性可知成立。

## 七、（12 分）

设定义在 $\mathbb R$ 上的函数 $f(x)$ 满足：1. $f(x)$ 在 $x=0$ 处连续；2. $g(x)=f(2x)-f(x)$ 在 $\mathbb R$ 上连续可导。

证明 $f(x)$ 在 $\mathbb R$ 上连续可导。

**【解答】** 证明：注意到：（3分）

$$
S(x)=\sum_{n=1}^{\infty}g\left(\frac x{2^n}\right)=\sum_{n=1}^{\infty}\left[f\left(\frac x{2^{n-1} }\right)-f\left(\frac x{2^n}\right)\right]=f(x)-f(0).
$$

$\forall a>0$，考察区间 $[-a,a]$，则 $g(x)\in C^1([-a,a])$。从而存在常数 $M>0$ 使得 $|g'(x)|\le M,\ x\in[-a,a]$ 上成立。进一步注意到 $g(0)=0$，并利用微分中值定理得

$$
\left|g\left(\frac x{2^n}\right)\right|=\left|g\left(\frac x{2^n}\right)-g(0)\right|=\left|g'(\xi)\cdot\frac x{2^n}\right|\le M\left|\frac x{2^n}\right|\le M\frac a{2^n},\quad x\in[-a,a].
$$

由 Weierstrass M-判别法，$\sum_{n=1}^{\infty}g(x/2^n)$ 在 $[-a,a]$ 上一致收敛。（3分）

考虑导数项：

$$
\frac{\mathrm d}{\mathrm dx}\left[g\left(\frac x{2^n}\right)\right]=\frac1{2^n}g'\left(\frac x{2^n}\right),
$$

并且 $\left|\frac1{2^n}g'(x/2^n)\right|\le M/2^n$，所以 $\sum_{n=1}^{\infty}\frac1{2^n}g'(x/2^n)$ 在 $[-a,a]$ 上一致收敛。（3分）

从而有 $S(x)=f(x)-f(0)$ 在 $[-a,a]$ 上连续可微。由 $a$ 的任意性可知，$f(x)$ 在 $\mathbb R$ 上连续可微。（3分）
