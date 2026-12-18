---
title: "2022 年秋季学期计算方法期末试卷参考解答"
---

# 2022 年秋季学期计算方法期末试卷参考解答

<div class="exam-links">

阅读：[试题](/math/numerical-methods/2022-fall-final) / **答案** / [试题+答案](/math/numerical-methods/2022-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/pdf/2022-fall-final-answers.pdf) · [⬇️ 下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-methods/pdf/2022-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/latex/2022-fall-final/2022-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2022-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-methods/raw/2022-fall-final-2.pdf)

</div>

## 1  （12 分）填空题

（1）

$\|A\|_1=13$，$\|A\|_\infty=11$，谱半径 $=2+3\sqrt3$；

$$
Q=\begin{pmatrix}1&0&0\\0&0.8&-0.6\\0&-0.6&-0.8\end{pmatrix},\qquad
R=\begin{pmatrix}6&0.5&-2\\0&5&7.2\\0&0&4.6\end{pmatrix}.
$$

（2）

$z=-z'$，$-x_1$ 替代 $x_1$，$x_3=x_4-x_5$，$x_6$ 为松弛变量，标准形式为：

$$
\begin{aligned}
\min_{x_1,x_2,x_4,x_5}\ & z=2x_1+x_2-4x_4+4x_5+0x_6\\
\text{subject to: } & -x_1+x_2+x_4-x_5=4,\\
& 2x_1+x_2-x_4+x_5+x_6=6,\\
& x_1\ge 0,\ x_2\ge 0,\ x_4\ge 0,\ x_5\ge 0
\end{aligned}
$$

## 2  （13 分）

(1) $\dfrac{8}{\pi}-\dfrac{24}{\pi^2}+\Bigl(\dfrac{96}{\pi^3}-\dfrac{24}{\pi^2}\Bigr)x\approx 0.1148+0.6644x$；

(2) $\dfrac{\sqrt{1-(\frac{2}{\pi})^2} }{2}-\dfrac{1}{\pi}\arccos\dfrac{2}{\pi}+\dfrac{2}{\pi}x\approx 0.1053+0.6366x$

## 3  （10 分）

**证明：**Jacobi 迭代法的迭代矩阵为 $M_1=I-D^{-1}A$，JOR 方法的迭代矩阵为 $M_2=I-\omega D^{-1}A$，则 $\rho(M_1)<1\Rightarrow\rho(D^{-1}A)<2\Rightarrow\rho(M_2)<1$。

## 4  （15 分）

（1）

Lagrange 插值形式：

$$
\begin{aligned}
H_3(x)={}&\Bigl(1-2\frac{x-x_0}{x_0-x_1}\Bigr)\Bigl(\frac{x-x_1}{x_0-x_1}\Bigr)^2f(x_0)+\Bigl(1-2\frac{x-x_1}{x_1-x_0}\Bigr)\Bigl(\frac{x-x_0}{x_1-x_0}\Bigr)^2f(x_1)\\
&+(x-x_0)\Bigl(\frac{x-x_1}{x_0-x_1}\Bigr)^2f'(x_0)+(x-x_1)\Bigl(\frac{x-x_0}{x_1-x_0}\Bigr)^2f'(x_1)
\end{aligned}
$$

或 Newton 插值形式：

$$
\begin{aligned}
&H_3(x)=f(x_0)+f[x_0,x_0](x-x_0)+f[x_0,x_0,x_1](x-x_0)^2\\
&\quad+f[x_0,x_0,x_1,x_1](x-x_0)^2(x-x_1)\\
&f[x_0,x_1,\cdots,x_n]=\begin{cases}
\dfrac{f[x_1,x_2,\cdots,x_n]-f[x_0,x_1,\cdots,x_{n-1}]}{x_n-x_0}, & x_0\ne x_n,\\[2ex]
\dfrac{f^n(x_0)}{n!}, & x_0=x_n
\end{cases}
\end{aligned}
$$

（2）

由于 $\{x_i\}_{i=0}^n$ 为 $R(x)$ 的根，可以设 $R(x)=k(x)\prod_{i=0}^n(x-x_i)$，引入

$$
\varphi(t)=f(t)-H(t)-k(x)\prod_{i=0}^{n}(t-x_i)
$$

则 $\varphi(t)$ 在 $[a,b]$ 上至少有 n+2 个零点（不要忘了 x），由于 f 充分光滑，有 Rolle 定理，$\varphi'(t)$ 在相邻的两个零点之间至少有一个零点，即 $\varphi'(t)$ 至少有 n+1 个不同于 $\{x_i\}_{i=0}^n$ 的零点，也即 $\varphi'(t)$ 至少有 2n+2 个不同的零点，反复利用 Rolle 定理可得：$\varphi^{2n+2}(t)$ 至少有一个零点 $\xi$，于是：

$$
\varphi^{(2n+2)}(t)=f^{(2n+2)}(t)-k(x)(2n+2)!
$$

令 $t=\xi$，有：$k(x)=\frac{f^{(2n+2)}(\xi)}{(2n+2)!}$，于是原结论得证。

## 5  （10 分）

**分析：**仍采用课本上分析 Newton 迭代格式时采用的 Taylor 展开的方法。

**解答：**

$$
\begin{aligned}
x_{k+1}-s&=\varphi(x_k)-\varphi(s)\\
&=(x_k-s)\varphi'(s)+\frac{(x_k-s)^2}{2!}\varphi''(s)+\frac{(x_k-s)^3}{3!}\varphi'''(s)+\ldots
\end{aligned}
$$

由于要求至少三阶收敛，可以得到关系式：

$$
\begin{aligned}
&\begin{cases}\varphi'(s)&=0\\ \varphi''(s)&=0\end{cases}
\Rightarrow
\begin{cases}a(s)f'(s)&=1\\ -(2a'(s)f'(s)+a(s)f''(s))+2b(s)f'(s)^2&=0\end{cases}\\
&\qquad\Rightarrow
\begin{cases}a(x)&=\frac{1}{f'(x)}\\[0.5ex] b(x)&=-\frac{f''(x)}{f'(x)^3}\end{cases}
\text{（注意这只是一组容易得到的解）}
\end{aligned}
$$

## 6  （15 分）

（1）

（2）

**分析：**本题的关键是注意到对 $A$ 进行一步 Gauss 消去后剩下待处理的 $(n-1)\times(n-1)$ 矩阵仍为严格列对角占优，这自然也保证了每步 Gauss 消去需要寻找的“列主元”就是对角线上的元素，于是归纳法保证了原结论成立，另外有一个去年考试很多同学犯的错误是只证明了对 $A$ 的第一列进行一步 Gauss 消去后第二列仍满足严格对角占优，并没有点出剩下待处理的 $(n-1)\times(n-1)$ 矩阵是严格列对角占优（虽然它们之间只差了一个“依此类推”），这样归纳法实际上是进行不下去的。

**证明：**首先证明一个引理：若 $A$ 严格列对角占优，则对 $A$ 进行一步 Gauss 消去后剩下待处理的 $(n-1)\times(n-1)$ 矩阵仍为严格列对角占优。

设 $A=A^{(0)}=(a_{ij}^{(0)})_{i,j=1}^n$，一步 Gauss 消去后得到的矩阵为 $A^{(1)}=(a_{ij}^{(1)})_{i,j=1}^n$，则我们需要证明 $\forall i=2,3,\cdots,n$，有 $|a_{jj}^{(1)}|>\sum_{i=2,i\ne j}^n|a_{ij}((1)|$（原文如此），事实上，

$$
\begin{aligned}
&|a_{jj}^{(1)}|>\sum_{i=2,i\ne j}^{n}|a_{ij}^{(1)}|\\
\Leftrightarrow{}&\Bigl|a_{jj}^{(0)}-a_{1j}^{(0)}\frac{a_{j1}^{(0)} }{a_{11}^{(0)} }\Bigr|>\sum_{i=2,i\ne j}^{n}\Bigl|a_{ij}^{(0)}-a_{1j}^{(0)}\frac{a_{i1}^{(0)} }{a_{11}^{(0)} }\Bigr|\\
\Leftarrow{}&|a_{jj}^{(0)}|-\Bigl|a_{1j}^{(0)}\frac{a_{j1}^{(0)} }{a_{11}^{(0)} }\Bigr|>\sum_{i=2,i\ne j}^{n}\Bigl(|a_{ij}^{(0)}|+\Bigl|a_{1j}^{(0)}\frac{a_{i1}^{(0)} }{a_{11}^{(0)} }\Bigr|\Bigr)\\
\Leftrightarrow{}&|a_{jj}^{(0)}|>\sum_{i=2,i\ne j}^{n}|a_{ij}^{(0)}|+\sum_{i=1,i\ne j}\Bigl|a_{1j}^{(0)}\frac{a_{i1}^{(0)} }{a_{11}^{(0)} }\Bigr|\\
\Leftarrow{}&|a_{jj}^{(0)}|>\sum_{i=1,i\ne j}^{n}|a_{ij}^{(0)}|
\end{aligned}
$$

于是由归纳法可以保证原结论成立（考试时不要这样省略）。

## 7  （15 分）

（1）计算可得 $\omega(x)$ 下的正交多项式为：

$$
\begin{aligned}
g_0(x)&=1\\
g_1(x)&=x-\frac{\int_{-2}^{2}\frac{x}{\sqrt{4-x^2} }dx}{\int_{-2}^{2}\frac{1}{\sqrt{4-x^2} }dx}=x\\
g_2(x)&=\Biggl(x-\frac{\int_{-2}^{2}\frac{x^3}{\sqrt{4-x^2} }dx}{\int_{-2}^{2}\frac{x^2}{\sqrt{4-x^2} }dx}\Biggr)x-\frac{\int_{-2}^{2}\frac{x^2}{\sqrt{4-x^2} }dx}{\int_{-2}^{2}\frac{1}{\sqrt{4-x^2} }dx}=x^2-2
\end{aligned}
$$

于是 $x_0=-\sqrt2$，$x_1=\sqrt2$，$A=\int_{-2}^{2}\frac{1}{\sqrt{4-x^2} }\frac{x-\sqrt2}{-2\sqrt2}dx=\frac{\pi}{2}$，$B=\int_{-2}^{2}\frac{1}{\sqrt{4-x^2} }\frac{x+\sqrt2}{2\sqrt2}dx=\frac{\pi}{2}$，验证可得：此时代数精度为 3。（考试时最好验证一下）

（2）由 Gauss 公式的积分余项可得：$E=\frac{f^{(4)}(\epsilon)}{4!}\int_{-2}^{2}\frac{1}{\sqrt{4-x^2} }(x^2-2)^2dx=\frac{\pi}{12}f^{(4)}(\epsilon)$，$\epsilon\in(-2,2)$

## 8  （10 分）

（1）$y_{n+1}=y_n+hf(x_n,y_n)$

（2）设 $e_n=|y(x_n)-y_n|$，则 $e_0=0$

$$
\begin{aligned}
e_n&=\Bigl|y(x_{n-1})+hf(x_{n-1},y(x_{n-1}))+\frac{h^2}{2}f''(\epsilon)-y_{n-1}-hf(x_{n-1},y_{n-1})\Bigr|\\
&\le(1+hL)e_{n-1}+\frac{h^2M}{2}\\
&\le\cdots\\
&\le(1+hL)^ne_0+\sum_{i=0}^{n-1}\frac{h^2M}{2}(1+hL)^i\\
&=\frac{hM}{2L}\bigl((1+hL)^n-1\bigr)\\
&\le\frac{hM}{2L}\bigl(e^{nhL}-1\bigr)\\
&=\frac{hM}{2L}\bigl(e^{L(b-a)}-1\bigr)
\end{aligned}
$$
