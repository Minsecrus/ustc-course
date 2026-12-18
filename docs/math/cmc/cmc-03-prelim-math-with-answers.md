---
title: "第 3 届全国大学生数学竞赛初赛（数学类）试卷及参考解答"
---

# 第 3 届全国大学生数学竞赛初赛（数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-03-prelim-math) / [答案](/math/cmc/cmc-03-prelim-math-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-03-prelim-math-with-answers.pdf) · [⬇️ 下载 PDF（99 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-03-prelim-math-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-03-prelim-math/cmc-03-prelim-math.tex) · [🗂️ 原合集（第 3 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 95-100 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（本题 15 分）

已知四点 $(1,2,7),(4,3,3),(5,-1,6),(\sqrt{7},\sqrt{7},0)$. 试求过这四点的球面方程。

**【解答】** 设所求球面的球心为 $(\bar{x},\bar{y},\bar{z})$，则有

$$
\begin{aligned}
&(\bar{x}-1)^2+(\bar{y}-2)^2+(\bar{z}-7)^2=(\bar{x}-4)^2+(\bar{y}-3)^2+(\bar{z}-3)^2\\
={}&(\bar{x}-5)^2+(\bar{y}+1)^2+(\bar{z}-6)^2=\bigl(\bar{x}-\sqrt{7}\bigr)^2+\bigl(\bar{y}-\sqrt{7}\bigr)^2+(\bar{z})^2
\end{aligned}
$$

即

$$
\begin{cases}
3\bar{x}+\bar{y}-\bar{z}=-10,\ \text{（原文如此）}\\
4\bar{x}-3\bar{y}-\bar{z}=4,\\
\bigl(\sqrt{7}-1\bigr)\bar{x}+\bigl(\sqrt{7}-2\bigr)\bar{y}-7\bar{z}=-20.
\end{cases}
\qquad\Rightarrow\ (\bar{x},\bar{y},\bar{z})=(1,-1,3).
$$

而 $(\bar{x}-1)^2+(\bar{y}-2)^2+(\bar{z}-7)^2=25$. 于是所求球面方程为

$$
(x-1)^2+(y+1)^2+(z-3)^2=25.
$$

## 二、（本题 10 分）

设 $f_1,f_2,\cdots,f_n$ 为 $[0,1]$ 上的非负连续函数，求证：存在 $\xi\in[0,1]$，使得

$$
\prod_{k=1}^{n}f_k(\xi)\le\prod_{k=1}^{n}\int_0^1 f_k(x)\,\mathrm{d} x.
$$

**【解答】** 记 $a_k=\displaystyle\int_0^1 f_k(x)\,\mathrm{d} x,\ \forall k=1,2,\cdots,n$. 当某个 $a_k=0$ 时，结论是平凡的.

下面设 $a_k>0\ (\forall k=1,2,\cdots,n)$. 于是有

$$
\int_0^1\sqrt[n]{\prod_{k=1}^{n}\frac{f_k(x)}{a_k} }\,\mathrm{d} x\le\int_0^1\frac{1}{n}\sum_{k=1}^{n}\frac{f_k(x)}{a_k}\,\mathrm{d} x=1.
$$

由此立即可得存在 $\xi\in[0,1]$，使得 $\displaystyle\sqrt[n]{\prod_{k=1}^{n}\frac{f_k(\xi)}{a_k} }\le 1$. 结论得证.

## 三、（本题 15 分）

设 $F^n$ 是数域 $F$ 上的 $n$ 维列空间，$\sigma: F^n\to F^n$ 是一个线性变换。若

$$
\forall A\in M_n(F),\ \sigma(A\alpha)=A\sigma(\alpha),\ (\forall\alpha\in V),
$$

证明：$\sigma=\lambda\cdot\mathrm{id}_{F^n}$，其中 $\lambda$ 是 $F$ 中的某个数，$\mathrm{id}_{F^n}$ 表示恒同变换。

**【解答】** 设 $\sigma$ 在 $F^n$ 的标准基 $\varepsilon_1,\cdots,\varepsilon_n$ 下的矩阵为 $B$，则

$$
\sigma(\alpha)=B\alpha,\ (\forall\alpha\in F^n).
$$

由条件：$\forall A\in M_n(F),\ \sigma(A\alpha)=A\sigma(\alpha),\ (\forall\alpha\in F^n)$，有 $BA\alpha=AB\alpha,\ \forall\alpha\in F^n$. 故 $BA=AB\ (\forall A\in M_n(F))$.

设 $B=(b_{ij})$，取 $A=\operatorname{diag}(1,\cdots,1,c,1,\cdots,1)$，其中 $c\ne 0,1$，则由 $AB=BA$ 可得 $b_{ij}=0,\ \forall i\ne j$. 又取

$$
A=I_n-E_{ii}-E_{jj}+E_{ij}+E_{ji},
$$

这里 $E_{st}$ 是 $(s,t)$-位置为 1，其他位置为 0 的矩阵，则由 $AB=BA$ 可得 $a_{ii}=a_{jj}\ (\forall i,j)$. 取 $\lambda=a_{11}$，故 $B=\lambda I_n$，从而 $\sigma=\lambda\cdot\mathrm{id}_{F^n}$.

## 四、（本题 10 分）

对于 $\triangle ABC$，求 $3\sin A+4\sin B+18\sin C$ 的最大值。

**【解答】** 三角形的三个角 $A,B,C$ 的取值范围为

$$
(A,B,C)\in D\equiv\bigl\{(\alpha,\beta,\gamma)\bigm|\alpha+\beta+\gamma=\pi,\ \alpha>0,\ \beta>0,\ \gamma>0\bigr\}.
$$

首先考虑 $3\sin A+4\sin B+18\sin C$ 在 $D$ 的闭包

$$
E=\bigl\{(\alpha,\beta,\gamma)\bigm|\alpha+\beta+\gamma=\pi,\ \alpha\ge 0,\ \beta\ge 0,\ \gamma\ge 0\bigr\}
$$

上的最大值. 有

$$
\begin{aligned}
&\max_{(A,B,C)\in E}\bigl(3\sin A+4\sin B+18\sin C\bigr)\\
={}&\max_{\substack{A+C\le\pi\\ A,C\ge 0} }\bigl(3\sin A+4\sin(A+C)+18\sin C\bigr)\\
={}&\max_{0\le C\le\pi}\ \max_{0\le A\le\pi-C}\Bigl(\bigl(3+4\cos C\bigr)\sin A+4\sin C\cos A+18\sin C\Bigr)\\
={}&\max_{0\le C\le\pi}\Bigl(\sqrt{(3+4\cos C)^2+16\sin^2 C}+18\sin C\Bigr)\\
={}&\max_{0\le C\le\pi}\Bigl(\sqrt{25+24\cos C}+18\sin C\Bigr)
\end{aligned}
$$

考虑 $f(C)=\sqrt{25+24\cos C}+18\sin C,\ 0\le C\le\pi$. 容易知道

$$
f(C)\ge f(\pi-C),\ \forall C\in\Bigl[0,\frac{\pi}{2}\Bigr].
$$

直接计算导数，有

$$
f'(C)=18\cos C-\frac{12\sin C}{\sqrt{25+24\cos C} }.
$$

令 $f'(C)=0$，即 $(8\cos C-1)(27\cos^2C+32\cos C+4)=0$. 从而它在 $\Bigl[0,\dfrac{\pi}{2}\Bigr]$ 范围内的解为 $C=\arccos\dfrac{1}{8}$. 于是

$$
\begin{aligned}
&\max_{0\le C\le\pi}f(C)=\max_{0\le C\le\pi/2}f(C)=\max\Bigl\{f\Bigl(\arccos\frac{1}{8}\Bigr),f(0),f\Bigl(\frac{\pi}{2}\Bigr)\Bigr\}\\
={}&\max\Bigl\{\frac{35\sqrt{7} }{4},7,23\Bigr\}=\frac{35\sqrt{7} }{4}.
\end{aligned}
$$

由此可得

$$
\max_{(A,B,C)\in E}\bigl(3\sin A+4\sin B+18\sin C\bigr)=\frac{35\sqrt{7} }{4}.
$$

另一方面，不难看到 $3\sin A+4\sin B+18\sin C$ 在 $E$ 的边界上（$A,B,C$ 之一为 0）的最大值为 22. 所以所求最大值为 $\dfrac{35\sqrt{7} }{4}$.

## 五、（本题 15 分）

对于任何实数 $\alpha$，求证存在取值于 $\{-1,1\}$ 的数列 $\{a_n\}_{n\ge 1}$ 满足

$$
\lim_{n\to+\infty}\Biggl(\sum_{k=1}^{n}\sqrt{n+a_k}-n^{\frac{3}{2} }\Biggr)=\alpha.
$$

**【解答】** 由泰勒展开式，$\forall x\in\Bigl[-\dfrac{1}{2},\dfrac{1}{2}\Bigr]$，存在 $\forall\xi\in\Bigl[-\dfrac{1}{2},\dfrac{1}{2}\Bigr]$ 使得

$$
\sqrt{1+x}=1+\frac{x}{2}-\frac{x^2}{8(1+\xi)^{\frac{3}{2} } }.
$$

从而 $\Bigl|\sqrt{1+x}-\Bigl(1+\dfrac{x}{2}\Bigr)\Bigr|\le x^2,\ \forall x\in\Bigl[-\dfrac{1}{2},\dfrac{1}{2}\Bigr]$. 于是当 $n\ge 2$ 时，不管怎么选取只取值 $\pm1$ 的数列 $\{a_n\}_{n\ge 1}$ 均有

$$
\begin{aligned}
&\sum_{k=1}^{n}\Biggl|\sqrt{n+a_k}-n^{\frac{3}{2} }-\sum_{k=1}^{n}\frac{a_k}{2\sqrt{n} }\Biggr|=\sqrt{n}\sum_{k=1}^{n}\Biggl|\sqrt{1+\frac{a_k}{n} }-\sum_{k=1}^{n}\Bigl(1+\frac{a_k}{2n}\Bigr)\Biggr|\\
\le{}&\sqrt{n}\sum_{k=1}^{n}\Bigl(\frac{a_k}{n}\Bigr)^2\le\frac{1}{\sqrt{n} }.
\end{aligned}
$$

可以有很多种方法选取只取值为 $\pm1$ 的数列 $\{a_n\}_{n\ge 1}$ 使得 $\displaystyle\lim_{n\to+\infty}\sum_{k=1}^{n}\frac{a_k}{2\sqrt{n} }=\alpha$. 此时成立

$$
\lim_{n\to+\infty}\Biggl(\sum_{k=1}^{n}\sqrt{n+a_k}-n^{\frac{3}{2} }\Biggr)=\alpha.
$$

例如，我们可以按以下方式选取：取 $a_1=1$，依次定义

$$
a_{n+1}=\begin{cases}
1,\ \displaystyle\sum_{k=1}^{n}a_k<2\alpha\sqrt{n},\\[2ex]
-1,\ \displaystyle\sum_{k=1}^{n}a_k\ge 2\alpha\sqrt{n}.
\end{cases}
$$

记 $y_n=\dfrac{1}{\sqrt{n} }\displaystyle\sum_{k=1}^{n}a_k,\ n=1,2,\cdots$，我们有 $-\sqrt{n}\le y_n\le\sqrt{n}$. 若 $y_n>2\alpha$，有

$$
y_{n+1}-y_n=\frac{y_n\sqrt{n}-1}{\sqrt{n+1} }-y_n=-\frac{\sqrt{n+1}+\sqrt{n}+y_n}{\sqrt{n+1}\bigl(\sqrt{n+1}+\sqrt{n}\bigr)}
$$

这时 $-\dfrac{2}{\sqrt{n+1} }<y_{n+1}-y_n<0$；而当 $y_n<2\alpha$ 时，我们有

$$
y_{n+1}-y_n=\frac{y_n\sqrt{n}+1}{\sqrt{n+1} }-y_n=\frac{\sqrt{n+1}+\sqrt{n}-y_n}{\sqrt{n+1}\bigl(\sqrt{n+1}+\sqrt{n}\bigr)}
$$

这时 $0<y_{n+1}-y_n<\dfrac{2}{\sqrt{n+1} }$；于是当 $y_{n+1}-2\alpha,\ y_n-2\alpha$ 同号时，

$$
|y_{n+1}-2\alpha|\le|y_n-2\alpha|,
$$

当 $y_{n+1}-2\alpha,\ y_n-2\alpha$ 异号时，

$$
|y_{n+1}-2\alpha|\le|y_{n+1}-y_n|\le\frac{2}{\sqrt{n+1} }.
$$

一般地有 $|y_{n+1}-2\alpha|\le\max\Bigl(|y_n-2\alpha|,\dfrac{2}{\sqrt{n+1} }\Bigr)$.

注意到对任何 $N>0$，总有 $m\ge N$，使得 $y_{m+1}-2\alpha,\ y_m-2\alpha$ 异号. 由上面的讨论可以得到

$$
|y_k-2\alpha|\le\frac{2}{\sqrt{m+1} }\le\frac{2}{\sqrt{N+1} },\ \forall k=m+1,m+2,\cdots.
$$

因此，有 $\displaystyle\lim_{n\to+\infty}y_n=2\alpha$.

## 六、（本题 20 分）

设 $A$ 是数域 $F$ 上的 $n$ 阶方阵。证明：$A$ 相似于 $\begin{pmatrix}B&0\\0&C\end{pmatrix}$，其中 $B$ 是可逆矩阵，$C$ 是幂零阵，即存在 $m$ 使得 $C^m=0$.

**【解答】** 设 $V$ 是 $F$ 上 $n$ 维线性空间，$\sigma$ 是 $V$ 上的线性变换，它在 $V$ 的一组基下的矩阵为 $A$. 下面证明存在 $\sigma$-不变子空间 $V_1,V_2$ 满足 $V=V_1\oplus V_2$，且 $\sigma|_{V_1}$ 是同构，$\sigma|_{V_2}$ 是幂零变换.

首先有子空间升链：$\operatorname{Ker}\sigma\subseteq\operatorname{Ker}\sigma^2\subseteq\cdots\subseteq\operatorname{Ker}\sigma^k$，从而存在正整数 $m$ 使得 $\operatorname{Ker}\sigma^m=\operatorname{Ker}\sigma^{m+i}\ (i=1,2,\cdots)$. 进而有 $\operatorname{Ker}\sigma^m=\operatorname{Ker}\sigma^{2m}$.

下面证明 $V=\operatorname{Ker}\sigma^m\oplus\operatorname{Im}\sigma^m$.

$\forall\alpha\in\operatorname{Ker}\sigma^m\cap\operatorname{Im}\sigma^m$，由 $\alpha\in\operatorname{Im}\sigma^m$，存在 $\beta\in V$，使得 $\alpha=\sigma^m(\beta)$. 由此 $0=\sigma^m(\alpha)=\sigma^{2m}(\beta)$，所以 $\beta\in\operatorname{Ker}\sigma^{2m}$，从而 $\beta\in\operatorname{Ker}\sigma^m=\operatorname{Ker}\sigma^{2m}$. 故

$$
\alpha=\sigma^m(\beta)=0,\ \operatorname{Ker}\sigma^m\cap\operatorname{Im}\sigma^m=(0),
$$

从而 $V=\operatorname{Ker}\sigma^m\oplus\operatorname{Im}\sigma^m$.

由 $\sigma(\operatorname{Ker}\sigma^m)\subseteq\operatorname{Ker}\sigma^m,\ \sigma(\operatorname{Im}\sigma^m)\subseteq\operatorname{Im}\sigma^m$，知 $\operatorname{Ker}\sigma^m,\operatorname{Im}\sigma^m$ 是 $\sigma$-不变子空间. 又由 $\sigma^m(\operatorname{Ker}\sigma^m)=(0)$ 知 $\sigma|_{\operatorname{Ker}\sigma^m}$ 是幂零变换. 由 $\sigma(\operatorname{Im}\sigma^m)\subseteq\operatorname{Im}\sigma^m$ 知 $\sigma|_{\operatorname{Im}\sigma^m}$ 是满线性变换，从而可逆.

从 $V_1=\operatorname{Im}\sigma^m,\ V_2=\ker\sigma^m$ 中各找一组基 $\alpha_1,\cdots,\alpha_s;\ \beta_1,\cdots,\beta_t$，合并成 $V$ 的一组基，$\sigma$ 在此基下的矩阵为 $\begin{pmatrix}B&0\\0&C\end{pmatrix}$，其中 $B$ 是 $\sigma|_{V_1}$ 在基 $\alpha_1,\cdots,\alpha_s$ 下的矩阵，从而可逆；$C$ 是 $\sigma|_{V_2}$ 在基 $\beta_1,\cdots,\beta_t$ 下的矩阵，是幂零矩阵. 从而 $A$ 相似于 $\begin{pmatrix}B&0\\0&C\end{pmatrix}$，其中 $B$ 是可逆矩阵，$C$ 是幂零矩阵.

【注】如果视 $F$ 为复数域直接用若当标准型证明，证明正确可给 10 分：

存在可逆矩阵 $P$，使得

$$
P^{-1}AP=\operatorname{diag}\bigl(J(\lambda_1,n_1),\cdots,J(\lambda_s,n_s),J(0,m_1),\cdots,J(0,m_t)\bigr)
$$

其中 $J(\lambda_i,n_i)$ 是特征值为 $\lambda_i$ 的阶为 $n_i$ 的若当块，$\lambda_i\ne 0$；$J(0,m_j)$ 是特征值为 0 的阶为 $m_j$ 的若当块. 令

$$
B=\operatorname{diag}\bigl(J(\lambda_1,n_1),\cdots,J(\lambda_s,n_s)\bigr),\quad C=\operatorname{diag}\bigl(J(0,m_1),\cdots,J(0,m_t)\bigr)
$$

则 $B$ 为可逆矩阵，$C$ 为幂零矩阵，$A$ 相似于 $\begin{pmatrix}B&0\\0&C\end{pmatrix}$.

## 七、（本题 15 分）

设 $F(x)$ 是 $[0,+\infty)$ 上的单调递减函数，$\displaystyle\lim_{x\to+\infty}F(x)=0$，且

$$
\lim_{n\to+\infty}\int_0^{+\infty}F(t)\sin\frac{t}{n}\,\mathrm{d} t=0.
$$

证明：(i) $\displaystyle\lim_{x\to+\infty}xF(x)=0$；(ii) $\displaystyle\lim_{x\to 0}\int_0^{+\infty}F(t)\sin(xt)\,\mathrm{d} t=0$.

**【解答】** 首先对于任何 $x\in R$，不难由关于无穷积分收敛性的 Dirichlet 判别法得到 $\displaystyle\int_0^{+\infty}F(t)\sin(xt)\,\mathrm{d} t$ 收敛. 记

$$
f(x)=\int_0^{+\infty}F(t)\sin(xt)\,dt,\ \forall x\in R.
$$

由于 $F$ 单调下降，

$$
\begin{aligned}
&\int_{2k\pi}^{(2k+2)\pi}F(nt)\sin(t)\,\mathrm{d} t\\
={}&\int_0^{\pi}\bigl(F(2nk\pi+nt)-F(2nk\pi+2n\pi-nt)\bigr)\sin(t)\,\mathrm{d} t\ge 0,\ \forall k=0,1,2,\cdots
\end{aligned}
$$

从而

$$
\begin{aligned}
f\Bigl(\frac{1}{n}\Bigr)&=\int_0^{+\infty}F(t)\sin\frac{t}{n}\,\mathrm{d} t=\int_0^{+\infty}nF(nt)\sin t\,\mathrm{d} t\\
&=\sum_{k=0}^{\infty}\int_{2k\pi}^{(2k+2)\pi}nF(nt)\sin(t)\,\mathrm{d} t\\
&\ge\int_0^{2\pi}nF(nt)\sin(t)\,\mathrm{d} t=\int_0^{\pi}n\bigl(F(nt)-F(2n\pi-nt)\bigr)\sin(t)\,\mathrm{d} t\\
&\ge\int_0^{\pi/2}n\bigl(F(nt)-F(2n\pi-nt)\bigr)\sin(t)\,\mathrm{d} t\\
&\ge n\Bigl[F\Bigl(\frac{n\pi}{2}\Bigr)-F\Bigl(\frac{3n\pi}{2}\Bigr)\Bigr]\int_0^{\pi/2}\sin(t)\,\mathrm{d} t=n\Bigl[F\Bigl(\frac{n\pi}{2}\Bigr)-F\Bigl(\frac{3n\pi}{2}\Bigr)\Bigr]\ge 0.
\end{aligned}
$$

结合 $\displaystyle\lim_{n\to+\infty}f\Bigl(\frac{1}{n}\Bigr)=0$ 得 $\displaystyle\lim_{n\to+\infty}n\Bigl[F\Bigl(\frac{n\pi}{2}\Bigr)-F\Bigl(\frac{3n\pi}{2}\Bigr)\Bigr]=0$.

这样，任取 $\delta>0$，有 $N>0$ 使得当 $n>N$ 时，有

$$
n\Bigl|F\Bigl(\frac{n\pi}{2}\Bigr)-F\Bigl(\frac{3n\pi}{2}\Bigr)\Bigr|\le\delta.
$$

从而对于任何 $m>0,\ n>N$ 有

$$
\begin{aligned}
0\le nF\Bigl(\frac{n\pi}{2}\Bigr)&\le\sum_{k=0}^{m}n\Bigl|F\Bigl(\frac{3^kn\pi}{2}\Bigr)-F\Bigl(\frac{3^{k+1}n\pi}{2}\Bigr)\Bigr|+nF\Bigl(\frac{3^{m+1}n\pi}{2}\Bigr)\\
&\le\sum_{k=0}^{m}\frac{\delta}{3^k}+nF\Bigl(\frac{3^{m+1}n\pi}{2}\Bigr)\le\frac{3\delta}{2}+nF\Bigl(\frac{3^{m+1}n\pi}{2}\Bigr).
\end{aligned}
$$

上式中令 $m\to+\infty$，由 $\displaystyle\lim_{x\to+\infty}F(x)=0$ 得到

$$
0\le nF\Bigl(\frac{n\pi}{2}\Bigr)\le\frac{3\delta}{2},\ \forall n>N.
$$

所以 $\displaystyle\lim_{n\to+\infty}nF\Bigl(\frac{n\pi}{2}\Bigr)=0$. 进一步利用单调性，当 $x>\dfrac{\pi}{2}$ 时，有

$$
0\le xF(x)\le\pi\Bigl[\frac{2x}{\pi}\Bigr]F\Bigl(\Bigl[\frac{2x}{\pi}\Bigr]\cdot\frac{\pi}{2}\Bigr),
$$

其中 $[s]$ 表示实数 $s$ 的整数部分. 于是可得 $\displaystyle\lim_{x\to+\infty}xF(x)=0$.

从而又知 $xF(x)$ 在 $[0,+\infty)$ 上有界，设上界为 $M\ge 0$. $\forall\varepsilon\in(0,\pi)$，当 $x>0$ 时有

$$
\begin{aligned}
0\le f(x)=\int_0^{+\infty}x^{-1}F(x^{-1}t)\sin t\,\mathrm{d} t&\le\int_0^{\pi}x^{-1}tH(x^{-1}t)\frac{\sin t}{t}\,\mathrm{d} t\\
&\le x^{-1}\varepsilon H\bigl(x^{-1}\varepsilon\bigr)\int_{\varepsilon}^{\pi}\frac{\sin t}{t}\,\mathrm{d} t+M\varepsilon,\ \forall x>0.
\end{aligned}
$$

于是 $0\le\displaystyle\varlimsup_{x\to 0^+}f(x)\le M\varepsilon$. 由 $\varepsilon\in(0,\pi)$ 的任意性，可得 $\displaystyle\lim_{x\to 0^+}f(x)=0$. 进而因 $f$ 是奇函数推得 $\displaystyle\lim_{x\to 0}f(x)=0$.
