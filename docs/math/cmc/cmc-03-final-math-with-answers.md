---
title: "第 3 届全国大学生数学竞赛决赛（数学类）试卷及参考解答"
---

# 第 3 届全国大学生数学竞赛决赛（数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-03-final-math) / [答案](/math/cmc/cmc-03-final-math-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-03-final-math-with-answers.pdf) · [⬇️ 下载 PDF（108 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-03-final-math-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-03-final-math/cmc-03-final-math.tex) · [🗂️ 原合集（第 34 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 232-237 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（本题 15 分）

设有空间中五点

$$
A(1,0,1),\ B(1,1,2),\ C(1,-1,-2),\ D(3,1,0),\ E(3,1,2).
$$

试求过点 $E$ 且与 $A,B,C$ 所在平面 $\Sigma$ 平行而与直线 $AD$ 垂直的直线方程.

**【解答】** 平面 $ABC$ 的法向量 $\vec{n}=\overrightarrow{AB}\times\overrightarrow{AC}=(0,1,1)\times(0,-1,-3)=(-2,0,0)$. 设所求直线的方向向量为 $\vec{l}=(a,b,c)$，则由条件得 $\vec{l}\cdot\vec{n}=0$，$\vec{l}\cdot\overrightarrow{AD}=0$. 由此可解得 $\vec{l}=(0,c,c)\ (c\neq 0)$，取 $\vec{l}=(0,1,1)$. 于是所求直线方程为

$$
\frac{x-3}{0}=\frac{y-1}{1}=\frac{z-2}{1}.
$$

## 二、（本题 15 分）

设 $f(x)$ 在 $[a,b]$ 上有两阶导数，且 $f''(x)$ 在 $[a,b]$ 上黎曼可积. 证明：

$$
f(x)=f(a)+f'(a)(x-a)+\int_a^x (x-t)f''(t)\,\mathrm{d} t,\quad \forall x\in[a,b].
$$

**【解答】** **【思路一】**：$\forall x\in[a,b]$，利用牛顿-莱布尼兹公式，得

$$
\begin{aligned}
f(x)&=f(a)+\int_a^x f'(u)\,\mathrm{d} u=f(a)+\int_a^x f'(a)\,\mathrm{d} u+\int_a^x\,\mathrm{d} u\int_a^u f''(t)\,\mathrm{d} t\\
&=f(a)+f'(a)(x-a)+\int_a^x\,\mathrm{d} t\int_t^x f''(t)\,\mathrm{d} u\\
&=f(a)+f'(a)(x-a)+\int_a^x (x-t)f''(t)\,\mathrm{d} t.
\end{aligned}
$$

**【思路二】**：$\forall x\in[a,b]$，利用分部积分公式，得

$$
\begin{aligned}
\int_a^x (x-t)f''(t)\,\mathrm{d} t&=\Bigl[(x-t)f'(t)\Bigr]_a^x+\int_a^x f'(t)\,\mathrm{d} t\\
&=-f'(a)(x-a)+f(x)-f(a),
\end{aligned}
$$

即 $f(x)=f(a)+f'(a)(x-a)+\displaystyle\int_a^x (x-t)f''(t)\,\mathrm{d} t$.

## 三、（本题 10 分）

设 $k_0<k_1<\cdots<k_n$ 为给定的正整数，$A_1,A_2,\cdots,A_n$ 为实参数，指出函数

$$
f(x)=\sin k_0x+A_1\sin k_1x+\cdots+A_n\sin k_nx
$$

在 $[0,2\pi]$ 上零点的个数（当 $A_1,A_2,\cdots,A_n$ 变化时）的最小可能值并加以证明.

**【解答】** 当 $A_1=A_2=\cdots=A_n=0$ 时，函数 $f(x)$ 在 $[0,2\pi]$ 上恰有 $2k_0$ 个零点，下面证明无论 $A_1,A_2,\cdots,A_n$ 取什么值，$f(x)$ 在 $[0,2\pi]$ 上都至少有 $2k_0$ 个零点.

考虑函数 $F_1(x)=-\dfrac{1}{k_0^2}\left(\sin k_0x+\displaystyle\sum_{i=1}^n\frac{A_ik_0^2}{k_i^2}\sin k_ix\right)$，容易得到

$$
F_1(0)=F_1(2\pi)=0,\quad F_1''(x)=f(x).
$$

设 $F_1(x)$ 在 $[0,2\pi)$ 上的零点个数为 $N$，则由罗尔定理知 $F_1'(x)$ 在 $(0,2\pi)$ 上的至少有 $N$ 个零点；从而 $F_1''(x)$ 在 $(0,2\pi)$ 上的至少有 $N-1$ 个零点，于是 $F_1''(x)$ 在 $[0,2\pi)$ 上至少有 $N$ 个零点. 记 $F_0(x)=f(x)$. 重复上面的过程，得到一系列函数

$$
F_s(x)=\frac{(-1)^s}{k_0^{2s} }\left(\sin k_0x+\sum_{i=1}^n\frac{A_ik_0^{2s} }{k_i^{2s} }\sin k_ix\right)
$$

满足 $F_{s+1}''(x)=F_s(x)$，$s=0,1,2,\cdots$，从而若 $F_s(x)$ 在 $[0,2\pi)$ 上零点个数为 $N$，则 $f(x)$ 在 $[0,2\pi)$ 上的零点个数至少为 $N$. 令

$$
g(x)=\sin k_0x+\sum_{i=1}^n\frac{A_ik_0^{2s} }{k_i^{2s} }\sin k_ix,
$$

则 $F_s(x)=\dfrac{(-1)^s}{k_0^{2s} }g(x)$. 由于 $k_0<k_1<\cdots<k_n$，可取充分大的正整数 $s$，使得 $\displaystyle\sum_{i=1}^n\frac{|A_i|k_0^{2s} }{k_i^{2s} }<\frac{\sqrt2}{2}$，从而有

$$
\left|\sum_{i=1}^n\frac{A_ik_0^{2s} }{k_i^{2s} }\sin k_ix\right|\le\sum_{i=1}^n\frac{|A_i|k_0^{2s} }{k_i^{2s} }<\frac{\sqrt2}{2}.
$$

因此，当 $m=1,2,\cdots,2k_0-1$ 时，或者

$$
\begin{aligned}
g\left(\frac{m\pi+\frac{\pi}{4} }{k_0}\right)&\ge\frac{\sqrt2}{2}-\sum_{i=1}^n\frac{|A_i|k_0^{2s} }{k_i^{2s} }>0,\\
g\left(\frac{m\pi-\frac{\pi}{4} }{k_0}\right)&\le-\frac{\sqrt2}{2}+\sum_{i=1}^n\frac{|A_i|k_0^{2s} }{k_i^{2s} }<0,
\end{aligned}
$$

成立，或者

$$
\begin{aligned}
g\left(\frac{m\pi-\frac{\pi}{4} }{k_0}\right)&\ge\frac{\sqrt2}{2}-\sum_{i=1}^n\frac{|A_i|k_0^{2s} }{k_i^{2s} }>0,\\
g\left(\frac{m\pi+\frac{\pi}{4} }{k_0}\right)&\le-\frac{\sqrt2}{2}+\sum_{i=1}^n\frac{|A_i|k_0^{2s} }{k_i^{2s} }<0,
\end{aligned}
$$

成立. 不论何种情形，都存在 $x_m\in\left(\dfrac{m\pi-\frac{\pi}{4} }{k_0},\dfrac{m\pi+\frac{\pi}{4} }{k_0}\right)$，使得

$$
g(x_m)=0,\quad m=1,2,\cdots,2k_0-1.
$$

由此可知，$F_s(x)$ 在 $[0,2\pi)$ 上零点个数为 $N\ge 2k_0$，故 $f(x)$ 零点个数的最小可能值为 $2k_0$.

## 四、（本题 10 分）

设正数列 $a_n$ 满足

$$
\lim_{n\to\infty}a_n=1,\quad \lim_{n\to\infty}a_n<+\infty,\quad \lim_{n\to\infty}\sqrt[n]{a_1a_2\cdots a_n}=1.
$$

求证：$\displaystyle\lim_{n\to\infty}\frac{a_1+a_2+\cdots+a_n}{n}=1$.
**（原文如此。按题意及解答，前两式应分别为下极限 $\varliminf\limits_{n\to\infty}a_n=1$ 与上极限 $\varlimsup\limits_{n\to\infty}a_n<+\infty$，原排版中极限号上、下的横线缺失。）**
**【解答】** 令 $x_n=\ln a_n$，则由题设条件有

$$
\lim_{n\to\infty}x_n=0\quad \lim_{n\to\infty}x_n<+\infty,\quad \lim_{n\to\infty}\frac1n\sum_{k=1}^n x_k=0.
$$

**（原文如此，前两式同样应分别为下极限与上极限.）**
首先假设所有的 $x_n\ge 0$. 由上面第二式可知存在 $A>0$，使得所有的 $x_n\le A$. 容易知道 $0\le x\le\ln 2$ 时，成立不等式 $\mathrm{e}^x\le 1+2x$. 对于固定的 $n$，令

$$
S_n=\{\,i\in Z\mid 1\le i\le n,\ x_i\le\ln 2\,\},
$$

有 $\dfrac1n\displaystyle\sum_{k=1}^n x_k\le\frac1n\sum_{k\in T_n}x_k>\frac{|T_n|}{n}\ln 2\ge 2$（原文如此），因此 $\displaystyle\lim_{n\to\infty}\frac{|T_n|}{n}=0$. 由于

$$
\begin{aligned}
\frac1n\sum_{k=1}^n \mathrm{e}^{x_k}&=\frac1n\sum_{k\in S_n}\mathrm{e}^{x_k}+\frac1n\sum_{k\in T_n}\mathrm{e}^{x_k}\le\frac1n\sum_{k\in S_n}(1+2x_k)+\frac{|T_n|}{n}\mathrm{e}^A\\
&\le 1-\frac{|T_n|}{n}(1-\mathrm{e}^A)+\frac2n\sum_{k=1}^n x_k
\end{aligned}
$$

并且 $\dfrac1n\displaystyle\sum_{k=1}^n \mathrm{e}^{x_k}\ge \mathrm{e}^{\frac1n\sum_{k=1}^n x_k}$，由夹逼准则得

$$
\lim_{n\to\infty}\frac1n\sum_{k=1}^n a_k=\lim_{n\to\infty}\frac1n\sum_{k=1}^n \mathrm{e}^{x_k}=1.
$$

对于一般情形，作数列 $z_n=\begin{cases}-x_n, & x_n<0\\ 0, & x_n\ge 0\end{cases}$，$n=1,2,\cdots$ 则 $\displaystyle\lim_{n\to\infty}z_n=0$.

令 $y_n=x_n+z_n$，则 $y_n\ge 0$，且

$$
\lim_{n\to\infty}y_n=0\quad \lim_{n\to\infty}y_n<+\infty,\quad \lim_{n\to\infty}\frac1n\sum_{k=1}^n y_k=0.
$$

由上面已经证明的结论，有 $\displaystyle\lim_{n\to\infty}\frac1n\sum_{k=1}^n \mathrm{e}^{y_k}=1$. 又因为 $z_n\ge 0$，从而 $x_n\le y_n$，于是有

$$
\mathrm{e}^{\frac1n\sum_{k=1}^n x_k}\le\frac1n\sum_{k=1}^n \mathrm{e}^{x_k}\le\frac1n\sum_{k=1}^n \mathrm{e}^{y_k}.
$$

再由夹逼准则，得到 $\displaystyle\lim_{n\to\infty}\frac1n\sum_{k=1}^n a_k=\lim_{n\to\infty}\frac1n\sum_{k=1}^n \mathrm{e}^{x_k}=1$.

## 五、（本题 15 分）

设 $A,B$ 分别是 $3\times 2$，$2\times 3$ 实矩阵，若有

$$
AB=\begin{pmatrix} 8 & 0 & -4\\[2pt] -\dfrac32 & 9 & -6\\[2pt] -2 & 0 & 1\end{pmatrix},
$$

求 $BA$.

**【解答】** 可得 $AB$ 的特征多项式为 $\lambda(\lambda-9)^2$. 由于 $AB$ 和 $BA$ 有相同的非零特征值（并且重数也相同），可知 $BA$ 的特征值均为 $9$. 由此可知 $BA$ 可逆，即存在 $2$ 阶矩阵 $C$，使得 $CBA=BAC=I_2$，$AB$ 的最小多项式为 $\lambda(\lambda-9)$，从而

$$
A(BA-9I_2)B=ABAB-9AB=AB(AB-9I_3)=0,
$$

于是有 $BA-9I_2=CB\cdot A(BA-9I_2)B\cdot AC=0$，即

$$
BA=9I_2=\begin{pmatrix}9 & 0\\ 0 & 9\end{pmatrix}.
$$

## 六、（本题 20 分）

设 $\{A_i\}_{i\in I}$，$\{B_i\}_{i\in I}$ 是数域 $F$ 上两个矩阵几何（原文如此），称他们在 $F$ 上相似，如果存在 $F$ 上与 $i\in I$ 无关的可逆矩阵 $P$，使得 $P^{-1}A_iP=B_i$，$\forall i\in I$. 证明：有理数域 $Q$ 上两个矩阵集合 $\{A_i\}_{i\in I}$，$\{B_i\}_{i\in I}$，如果它们在实数域 $R$ 上相似，则它们在有理数域 $Q$ 上也相似.

**【解答】** $\forall i\in I$，考虑 $M_n(R)$ 的子空间

$$
U_{i,R}=\{\,T\in M_n(R)\mid A_iT=TB_i\,\}
$$

以及 $M_n(Q)$ 的子空间

$$
U_{i,Q}=\{\,T\in M_n(Q)\mid A_iT=TB_i\,\}
$$

其中 $M_n(R)$ 和 $M_n(Q)$ 分别表示实数域 $R$ 和有理数域 $Q$ 上全体 $n$ 阶矩阵构成的向量空间.

令 $U_R=\displaystyle\bigcap_{i\in I}U_{i,R}$，$U_Q=\displaystyle\bigcap_{i\in I}U_{i,Q}$，由题意 $U_R\neq 0$. 由于所涉及的向量空间的维数都不超过 $n^2$，因此 $U_R,U_Q$ 实际上都只能是有限个 $U_{i,R},U_{i,Q}$ 的交集. 求 $U_{i,R},U_{i,Q}$ 的基底实际上就是解线性方程组（这些方程组由 $A_iT=TB_i$ 给出），并且求它们的基础解系的步骤相同，因此可以去到一组公共基底，设为 $T_1,T_2,\cdots,T_l$. 考虑多项式

$$
f(t_1,t_2,\cdots,t_l)=\det\left(\sum_{k=1}^l t_kT_k\right),
$$

由 $U_R\neq 0$ 可知，存在一组实数 $s_1,s_2,\cdots,s_l$ 满足 $f(s_1,s_2,\cdots,s_l)\neq 0$，从而可知 $f$ 作为 $Q$ 上的多项式不是零多项式，因此存在一组有理数 $r_1,r_2,\cdots,r_l$ 满足 $f(r_1,r_2,\cdots,r_l)\neq 0$，此时矩阵 $P=\displaystyle\sum_{k=1}^l r_kT_k\in U_Q$ 且可逆，即 $\forall i\in I$，都有 $P^{-1}A_iP=B_i$.

## 七、（本题 15 分）

设 $F(x),G(x)$ 是 $[0,+\infty)$ 上的两个非负单调递减函数，

$$
\lim_{x\to+\infty}x\bigl(F(x)+G(x)\bigr)=0.
$$

- (1) 证明：$\forall\varepsilon>0$，$\displaystyle\lim_{x\to+\infty}\int_\varepsilon^{+\infty}xF(xt)\cos t\,\mathrm{d} t=0$.

  **【解答】** 由条件知，$\displaystyle\lim_{x\to+\infty}xF(x)=0$. 从而 $\forall\varepsilon>0$，当 $x\to+\infty$，

  $$
  \left|\int_\varepsilon^{\frac{\pi}{2} }xF(xt)\cos t\,\mathrm{d} t\right|\le xF(\alpha x)\int_\alpha^\beta|\cos t|\,\mathrm{d} t\to 0,
  $$

  取 $\alpha=\min\left\{\varepsilon,\dfrac{\pi}{2}\right\}$，$\beta=\max\left\{\varepsilon,\dfrac{\pi}{2}\right\}$. 因此下面只需证明

  $$
  \lim_{x\to+\infty}\int_{\frac{\pi}{2} }^{+\infty}xF(xt)\cos t\,\mathrm{d} t=0.
  $$

  由 Dirichlet 判别法可知这个反常积分收敛. 将这个积分做如下变形，有

  $$
  \begin{aligned}
  \int_{\frac{\pi}{2} }^{+\infty}xF(xt)\cos t\,\mathrm{d} t&=\sum_{k=0}^\infty\int_{\frac{\pi}{2}+k\pi}^{\frac{\pi}{2}+(k+1)\pi}xF(xt)\cos t\,\mathrm{d} t\\
  &=x\sum_{k=0}^\infty(-1)^k\int_{\frac{\pi}{2} }^{\frac{3\pi}{2} }F\bigl(x(t+k\pi)\bigr)\cos t\,\mathrm{d} t.
  \end{aligned}
  $$

  这是一个收敛的交错级数，因此

  $$
  \left|\int_{\frac{\pi}{2} }^{+\infty}xF(xt)\cos t\,\mathrm{d} t\right|\le x\left|\int_{\frac{\pi}{2} }^{\frac{3\pi}{2} }F(xt)\cos t\,\mathrm{d} t\right|\le 2xF\Bigl(\frac{\pi x}{2}\Bigr)\to 0,\ x\to+\infty
  $$

  于是得到 $\displaystyle\lim_{x\to+\infty}\int_\varepsilon^{+\infty}xF(xt)\cos t\,\mathrm{d} t=0$.

- (2) 若进一步有 $\displaystyle\lim_{n\to\infty}\int_0^{+\infty}\bigl(F(t)-G(t)\bigr)\cos\frac{t}{n}\,\mathrm{d} t=0$，证明

  $$
  \lim_{x\to 0}\int_0^{+\infty}\bigl(F(t)-G(t)\bigr)\cos(xt)\,\mathrm{d} t=0.
  $$

  **【解答】** 只需要考虑 $x\to 0+$ 的情形，这等价于证明

  $$
  \lim_{x\to+\infty}\int_0^{+\infty}x\bigl(F(xt)-G(xt)\bigr)\cos t\,\mathrm{d} t=0.
  $$

  由（1）的结论，这又只需证明

  $$
  \lim_{x\to+\infty}\int_0^{\varepsilon_0}x\bigl(F(xt)-G(xt)\bigr)\cos t\,\mathrm{d} t=0,\quad 0<\varepsilon_0\le\frac{\pi}{2}.
  $$

  下面先证明

  $$
  \lim_{n\to\infty}\int_0^{\varepsilon_0}n\bigl(G(nt)-G((n+1)t)\bigr)\cos t\,\mathrm{d} t=0.
  $$

  事实上，有

  $$
  \begin{aligned}
  &\int_0^{\varepsilon_0}n\bigl(G(nt)-G((n+1)t)\bigr)\cos t\,\mathrm{d} t\\
  ={}&\int_0^{n\varepsilon_0}G(u)\cos\frac{u}{n}\,\mathrm{d} u-\frac{n}{n+1}\int_0^{(n+1)\varepsilon_0}G(u)\cos\frac{u}{n+1}\,\mathrm{d} u\\
  ={}&\frac{1}{n+1}\int_0^{n\varepsilon_0}G(u)\cos\frac{u}{n}\,\mathrm{d} u+\frac{n}{n+1}\int_0^{n\varepsilon_0}G(u)\left(\cos\frac{u}{n}-\cos\frac{u}{n+1}\right)\,\mathrm{d} u\\
  &-\frac{n}{n+1}\int_{n\varepsilon_0}^{(n+1)\varepsilon_0}G(u)\cos\frac{u}{n+1}\,\mathrm{d} u\\
  ={}&I_1+I_2-I_3,
  \end{aligned}
  $$

  由题设条件知 $\displaystyle\lim_{x\to+\infty}xG(x)=0$，$\displaystyle\lim_{x\to+\infty}G(x)=0$，从而有

  $$
  \begin{aligned}
  |I_1|&=\frac{1}{n+1}\int_0^{n\varepsilon_0}G(u)\cos\frac{u}{n}\,\mathrm{d} u\le\int_0^{\varepsilon_0}G(nu)\cos u\,\mathrm{d} u\\
  &=\int_0^{\frac{1}{\sqrt n} }G(nu)\cos u\,\mathrm{d} u+\int_{\frac{1}{\sqrt n} }^{\varepsilon_0}G(nu)\cos u\,\mathrm{d} u\\
  &\le\frac{G(0)}{\sqrt n}+G(\sqrt n)\int_{\frac{1}{\sqrt n} }^{\varepsilon_0}\cos u\,\mathrm{d} u\to 0,\ n\to\infty;\\
  |I_2|&=\frac{n}{n+1}\sum_{k=1}^n\int_{(k-1)\varepsilon_0}^{k\varepsilon_0}G(u)\left(\cos\frac{u}{n+1}-\cos\frac{u}{n}\right)\,\mathrm{d} u\\
  &\le\frac{n}{n+1}\sum_{k=1}^n G((k-1)\varepsilon_0)\int_{(k-1)\varepsilon_0}^{k\varepsilon_0}\frac{u}{n(n+1)}\,\mathrm{d} u\\
  &=\frac{\varepsilon_0}{(n+1)^2}\sum_{k=1}^n(k-1)\varepsilon_0G((k-1)\varepsilon_0)+\frac{\varepsilon_0^2}{2(n+1)^2}\sum_{k=1}^n G((k-1)\varepsilon_0)\\
  &=\frac{n\varepsilon_0}{(n+1)^2}\cdot\frac1n\sum_{k=1}^n(k-1)\varepsilon_0G((k-1)\varepsilon_0)+\frac{n\varepsilon_0^2G(0)}{2(n+1)^2}\to 0,\ n\to\infty;\\
  |I_3|&=n\int_{\frac{n}{n+1}\varepsilon_0}^{\varepsilon_0}G((n+1)u)\cos u\,\mathrm{d} u\le nG(n\varepsilon_0)\int_{\frac{n}{n+1}\varepsilon_0}^{\varepsilon_0}\cos u\,\mathrm{d} u\\
  &\le\frac{n\varepsilon_0G(n\varepsilon_0)}{n+1}\to 0,\ n\to\infty.
  \end{aligned}
  $$

  于是得到

  $$
  \lim_{n\to\infty}\int_0^{\varepsilon_0}n\bigl(G(nt)-G((n+1)t)\bigr)\cos t\,\mathrm{d} t=0.\tag{$*$}
  $$

  现在用类似于估计 $I_1$ 的方法易知

  $$
  \lim_{x\to+\infty}\int_0^{\varepsilon_0}\bigl(F(xt)-G(xt)\bigr)\cos t\,\mathrm{d} t=0.
  $$

  从而只需证明 $\displaystyle\lim_{x\to+\infty}[x]\int_0^{\varepsilon_0}\bigl(F(xt)-G(xt)\bigr)\cos t\,\mathrm{d} t=0$.

  这里 $[x]$ 表示不超过 $x$ 的最大整数. 记 $[x]=n$，由 $F(x),G(x)$ 的非负递减性以及 $n\le x\le n+1$，可得

  $$
  \begin{aligned}
  &n\int_0^{\varepsilon_0}\bigl(F(xt)-G(xt)\bigr)\cos t\,\mathrm{d} t\\
  \le{}&n\int_0^{\varepsilon_0}\bigl(F(nt)-G(nt)\bigr)\cos t\,\mathrm{d} t+n\int_0^{\varepsilon_0}\bigl(G(nt)-G((n+1)t)\bigr)\cos t\,\mathrm{d} t\\
  &n\int_0^{\varepsilon_0}\bigl(F(xt)-G(xt)\bigr)\cos t\,\mathrm{d} t\\
  \ge{}&n\int_0^{\varepsilon_0}\bigl(F((n+1)t)-G((n+1)t)\bigr)\cos t\,\mathrm{d} t-n\int_0^{\varepsilon_0}\bigl(G(nt)-G((n+1)t)\bigr)\cos t\,\mathrm{d} t
  \end{aligned}
  $$

  而由题设条件可知

  $$
  \lim_{n\to\infty}n\int_0^{+\infty}\bigl(F(nt)-G(nt)\bigr)\cos t\,\mathrm{d} t=0.
  $$

  再由（1）的结论得

  $$
  \lim_{n\to\infty}n\int_0^{\varepsilon_0}\bigl(F(nt)-G(nt)\bigr)\cos t\,\mathrm{d} t=0.
  $$

  结合 $(*)$ 式，由夹逼准则得

  $$
  \lim_{x\to+\infty}n\int_0^{\varepsilon_0}\bigl(F(xt)-G(xt)\bigr)\cos t\,\mathrm{d} t=0.
  $$
