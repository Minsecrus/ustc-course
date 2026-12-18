---
title: "第 10 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答"
---

# 第 10 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-10-final-nonmath) / [答案](/math/cmc/cmc-10-final-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-10-final-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-10-final-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-10-final-nonmath/cmc-10-final-nonmath.tex) · [🗂️ 原合集（第 81-82 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 408-412 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（本题满分 30 分，每小题 6 分）

- (1) 设函数 $y=\begin{cases}\dfrac{\sqrt{1-a\sin^2x}-b}{x^2}, & x\neq0\\[2mm] 2, & x=0\end{cases}$ 在点 $x=0$ 处连续，则 $a+b$ 的值为 ______ .

  **【解答】** $a+b=-3$.

- (2) 设 $a>0$，则 $\displaystyle\int_0^{+\infty}\frac{\ln x}{x^2+a^2}\,\mathrm{d} x=$ ______ .

  **【解答】** $I=\dfrac{\pi\ln a}{2a}$.

- (3) 设曲线 $L$ 是空间区域 $0\leq x\leq1,0\leq y\leq1,0\leq z\leq1$ 的表面与平面 $x+y+z=\dfrac{3}{2}$ 的交线，则 $\left|\displaystyle\oint_L\left(z^2-y^2\right)\,\mathrm{d} x+\left(x^2-z^2\right)\,\mathrm{d} y+\left(y^2-x^2\right)\,\mathrm{d} z\right|=$ ______ .

  **【解答】** $I=\dfrac{9}{2}$.

- (4) 设函数 $z=z(x,y)$ 由方程 $F(x-y,z)=0$ 确定，其中 $F(u,v)$ 具有连续二阶偏导数，则 $\dfrac{\partial^2z}{\partial x\partial y}=$ ______ .

  **【解答】** $\dfrac{\partial^2z}{\partial x\partial y}=\dfrac{F_2^2F_{11}-2F_1F_2F_{12}+F_1^2F_{22} }{F_2^3}$.

- (5) 已知二次型 $f\left(x_1,x_2,\cdots,x_n\right)=\displaystyle\sum_{i=1}^{n}\left(x_i-\frac{x_1+x_2+\cdots+x_n}{n}\right)^2$，则 $f$ 的规范形为 ______ .

  **【解答】** $y_1^2+y_2^2+\cdots+y_{n-1}^2$.

## 二、（本题 12 分）

设 $f(x)$ 在区间 $(-1,1)$ 内三阶连续可导，满足

$$
f(0)=0,\ f'(0)=1,\ f''(0)=0,\ f'''(0)=-1;
$$

又设数列 $\left\{a_n\right\}$ 满足

$$
a_1\in(0,1),\ a_{n+1}=f\left(a_n\right)\ (n=1,2,3,\cdots),
$$

严格单调减少且 $\displaystyle\lim_{n\to\infty}a_n=0$. 计算 $\displaystyle\lim_{n\to\infty}na_n^2$.

**【解答】** 由于 $f(x)$ 在区间 $(-1,1)$ 内三阶可导，$f(x)$ 在 $x=0$ 处有 Taylor 公式

$$
f(x)=f(0)+f'(0)x+\frac{f''(0)}{2!}x^2+\frac{f'''(0)}{3!}x^3+o\left(x^3\right)
$$

又 $f(0)=0,f'(0)=1,f''(0)=0,f'''(0)=-1$，所以

$$
f(x)=x-\frac{1}{6}x^3+o\left(x^3\right)
$$

由于 $a_1\in(0,1)$，数列 $\left\{a_n\right\}$ 严格单调且 $\displaystyle\lim_{n\to\infty}a_n=0$，则 $a_n>0$，且 $\left\{\dfrac{1}{a_n^2}\right\}$ 为严格单调增加趋于正无穷的数列，注意到 $a_{n+1}=f\left(a_n\right)$，故由 Stolz 定理及式，有

$$
\begin{aligned}
\lim_{n\to\infty}na_n^2&=\lim_{n\to\infty}\frac{n}{\dfrac{1}{a_n^2} }=\lim_{n\to\infty}\frac{1}{\dfrac{1}{a_{n+1}^2}-\dfrac{1}{a_n^2} }=\lim_{n\to\infty}\frac{a_n^2a_{n+1}^2}{a_n^2-a_{n+1}^2}=\lim_{n\to\infty}\frac{a_n^2f^2\left(a_n\right)}{a_n^2-f^2\left(a_n\right)}\\
&=\lim_{n\to\infty}\frac{a_n^2\left(a_n-\frac{1}{6}a_n^3+o\left(a_n^3\right)\right)^2}{a_n^2-\left(a_n-\frac{1}{6}a_n^3+o\left(a_n^3\right)\right)^2}=\lim_{n\to\infty}\frac{a_n^4-\frac{1}{3}a_n^6+\frac{1}{36}a_n^8+o\left(a_n^4\right)}{\frac{1}{3}a_n^4-\frac{1}{36}a_n^6+o\left(a_n^4\right)}=3
\end{aligned}
$$

## 三、（满分 12 分）

设 $f(x)$ 在 $(-\infty,+\infty)$ 上具有连续导数，且

$$
|f(x)|\leq1,\ f'(x)>0,\ x\in(-\infty,+\infty),
$$

证明：对于 $0<\alpha<\beta$，成立 $\displaystyle\lim_{n\to\infty}\int_\alpha^\beta f'\left(nx-\frac{1}{x}\right)\,\mathrm{d} x=0$.

**【解答】** 令 $y=x-\dfrac{1}{nx}$，则 $y'=1+\dfrac{1}{nx^2}>0$ 故函数 $y(x)$ 在 $[\alpha,\beta]$ 上严格单调增加. 记 $y(x)$ 的反函数为 $x(y)$，则定义在 $\left[\alpha-\dfrac{1}{n\alpha},\beta-\dfrac{1}{n\beta}\right]$ 上，且 $x'(y)=\dfrac{1}{y'(x)}=\dfrac{1}{1+\dfrac{1}{nx^2} }>0$. 于是

$$
\int_\alpha^\beta f'\left(nx-\frac{1}{x}\right)\,\mathrm{d} x=\int_{\alpha\frac{1}{n\alpha} }^{\beta\frac{1}{n\beta} }f'(ny)x'(y)\,\mathrm{d} y\ \text{（积分限原文如此）}.
$$

根据积分中值定理，存在 $\xi_n\in\left[\alpha-\dfrac{1}{n\alpha},\beta-\dfrac{1}{n\beta}\right]$，使得

$$
\begin{aligned}
\int_{\alpha\frac{1}{n\alpha} }^{\beta-\frac{1}{n\beta} }f'(ny)x'(y)\,\mathrm{d} y&=x'\left(\xi_n\right)\int_{\alpha\frac{1}{n\alpha} }^{\beta-\frac{1}{n\beta} }f'(ny)\,\mathrm{d} y\ \text{（下限原文如此）}\\
&=\frac{x'\left(\xi_n\right)}{n}\left[f\left(n\beta-\frac{1}{\beta}\right)-f\left(n\alpha-\frac{1}{\alpha}\right)\right]
\end{aligned}
$$

因此 $\left|\displaystyle\int_a^\beta f'\left(nx-\frac{1}{x}\right)\,\mathrm{d} x\right|\leq\dfrac{\left|x'\left(\xi_n\right)\right|}{n}\left[\left|f\left(n\beta-\dfrac{1}{\beta}\right)\right|+\left|f\left(n\alpha-\dfrac{1}{\alpha}\right)\right|\right]\leq\dfrac{2\left|x'\left(\xi_n\right)\right|}{n}$（下限 $a$ 原文如此）.

注意到 $0<x'\left(\xi_n\right)=\dfrac{1}{1+\dfrac{1}{n\xi_n^2} }<1$，则

$$
\left|\int_\alpha^\beta f'\left(nx-\frac{1}{x}\right)\,\mathrm{d} x\right|\leq\frac{2}{n},\ \text{即}\ \lim_{n\to\infty}\int_\alpha^\beta f'\left(nx-\frac{1}{x}\right)\,\mathrm{d} x=0
$$

## 四、（满分 12 分）

计算三重积分 $\displaystyle\iiint\limits_{\Omega}\frac{\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z}{\left(1+x^2+y^2+z^2\right)^2}$，其中，

$$
\Omega:0\leq x\leq1,0\leq y\leq1,0\leq z\leq1
$$

**【解答】** 采用“先二后一”法，并利用对称性，得

$$
I=2\int_0^1\,\mathrm{d} z\iint\limits_D\frac{\,\mathrm{d} x\,\mathrm{d} y}{\left(1+x^2+y^2+z^2\right)^2},\ \text{其中 }D:0\leq x\leq1,0\leq y\leq x
$$

交换积分次序，得

$$
\begin{aligned}
I&=\int_0^{\frac{\pi}{4} }\,\mathrm{d}\theta\int_0^1\left(\frac{1}{1+z^2}-\frac{1}{1+\sec^2\theta+z^2}\right)\,\mathrm{d} z\\
&=\frac{\pi^2}{16}-\int_0^{\frac{\pi}{4} }\,\mathrm{d}\theta\int_0^1\frac{1}{1+\sec^2\theta+z^2}\,\mathrm{d} z
\end{aligned}
$$

作变量代换：$z=\tan t$，并利用对称性，得

$$
\begin{aligned}
\int_0^{\frac{\pi}{4} }\,\mathrm{d}\theta\int_0^1\frac{1}{1+\sec^2\theta+z^2}\,\mathrm{d} z&=\int_0^{\frac{\pi}{4} }\,\mathrm{d}\theta\int_0^{\frac{\pi}{4} }\frac{\sec^2t}{\sec^2\theta+\sec^2t}\,\mathrm{d} t\\
&=\int_0^{\frac{\pi}{4} }\,\mathrm{d}\theta\int_0^{\frac{\pi}{4} }\frac{\sec^2\theta}{\sec^2\theta+\sec^2t}\,\mathrm{d} t=\frac{1}{2}\int_0^{\frac{\pi}{4} }\,\mathrm{d}\theta\int_0^{\frac{\pi}{4} }\frac{\sec^2\theta+\sec^2t}{\sec^2\theta+\sec^2t}\,\mathrm{d} t\\
&=\frac{1}{2}\times\frac{\pi^2}{16}=\frac{\pi^2}{32}
\end{aligned}
$$

所以，$I=\dfrac{\pi^2}{16}-\dfrac{1}{2}\,\dfrac{\pi^2}{16}=\dfrac{\pi^2}{32}$.

## 五、（满分 12 分）

求级数 $\displaystyle\sum_{n=1}^{\infty}\frac{1}{3}\cdot\frac{2}{5}\cdot\frac{3}{7}\cdots\frac{n}{2n+1}\cdot\frac{1}{n+1}$ 之和.

**【解答】** 级数通项 $a_n=\dfrac{1}{3}\cdot\dfrac{2}{5}\cdot\dfrac{3}{7}\cdots\cdot\dfrac{n}{2n+1}\cdot\dfrac{1}{n+1}=\dfrac{2(2n)!!}{(2n+1)!(n+1)}\left(\dfrac{1}{\sqrt{2} }\right)^{2n+2}$（分母中 $(2n+1)!$ 原文如此），令

$$
f(x)=\sum_{n=0}^{\infty}\frac{(2n)!!}{(2n+1)!!(n+1)}x^{2n+2},
$$

则收敛区间为 $(-1,1)$，则 $\displaystyle\sum_{n=1}^{\infty}a_n=2\left[f\left(\frac{1}{\sqrt{2} }\right)-\frac{1}{2}\right]$，由逐项可导性质，得

$$
f'(x)=2\sum_{n=0}^{\infty}\frac{(2n)!!}{(2n+1)!!}x^{2n+1}=2g(x),
$$

其中 $g(x)=\displaystyle\sum_{n=0}^{\infty}\frac{(2n)!!}{(2n+1)!!}x^{2n+1}$，因为

$$
\begin{aligned}
g'(x)&=1+\sum_{n=1}^{\infty}\frac{(2n)!!}{(2n-1)!!}x^{2n}=1+x\sum_{n=1}^{\infty}\frac{(2n-2)!!}{(2n-1)!!}2nx^{2n-1}\\
&=1+x\frac{\mathrm{d} }{\mathrm{d}x}\left(\sum_{n=1}^{\infty}\frac{(2n-2)!!}{(2n-1)!!}x^{2n}\right)=1+x\frac{\mathrm{d} }{\mathrm{d}x}[xg(x)]
\end{aligned}
$$

所以 $g(x)$ 满足 $g(0)=0$，$g'(x)-\dfrac{x}{1-x^2}g(x)=\dfrac{1}{1-x^2}$. 解这个一阶线性方程，得

$$
g(x)=e^{\int\frac{x}{1-x^2}\,\mathrm{d} x}\left(\int\frac{1}{1-x^2}e^{-\int\frac{x}{1-x^2}\,\mathrm{d} x}\,\mathrm{d} x+C\right)=\frac{\arcsin x}{\sqrt{1-x^2} }+\frac{C}{\sqrt{1-x^2} }
$$

由 $g(0)=0$ 得 $C=0$，故 $g(x)=\dfrac{\arcsin x}{\sqrt{1-x^2} }$，所以

$$
f(x)=(\arcsin x)^2,\quad f\left(\frac{1}{\sqrt{2} }\right)=\frac{\pi^2}{16}
$$

且 $\displaystyle\sum_{n=1}^{\infty}a_n=2\left(\frac{\pi^2}{16}-\frac{1}{2}\right)=\frac{\pi^2-8}{8}$.

## 六、（满分 11 分）

设 $A$ 是 $n$ 阶幂零矩阵，即满足 $A^2=O$. 证明：若 $A$ 的秩为 $r$，且 $1\leq r<\dfrac{n}{2}$，则存在 $n$ 阶可逆矩阵 $P$，使得 $P^{-1}AP=\begin{pmatrix}O & I_r & O\\ O & O & O\end{pmatrix}$，其中 $I_r$ 为 $r$ 阶单位矩阵。

**【解答】** 存在 $n$ 阶可逆矩阵 $H,Q$，使得 $A=H\begin{pmatrix}I_r & O\\ O & O\end{pmatrix}Q$，因为 $A^2=O$，所以

$$
A^2=H\begin{pmatrix}I_r & O\\ O & O\end{pmatrix}QH\begin{pmatrix}I_r & O\\ O & O\end{pmatrix}Q=O
$$

对 $QH$ 作相应分块为 $QH=\begin{pmatrix}R_{11} & R_{12}\\ R_{21} & R_{22}\end{pmatrix}$，则有

$$
\begin{pmatrix}I_r & O\\ O & O\end{pmatrix}QH\begin{pmatrix}I_r & O\\ O & O\end{pmatrix}=\begin{pmatrix}I_r & O\\ O & O\end{pmatrix}\begin{pmatrix}R_{11} & R_{12}\\ R_{21} & R_{22}\end{pmatrix}\begin{pmatrix}I_r & O\\ O & O\end{pmatrix}=\begin{pmatrix}R_{11} & O\\ O & O\end{pmatrix}=O
$$

因此，$R_{11}=O$. 而 $Q=\begin{pmatrix}O & R_{12}\\ R_{21} & R_{22}\end{pmatrix}H^{-1}$，所以

$$
A=H\begin{pmatrix}I_r & O\\ O & O\end{pmatrix}Q=H\begin{pmatrix}I_r & O\\ O & O\end{pmatrix}\begin{pmatrix}O & R_{12}\\ R_{21} & R_{22}\end{pmatrix}H^{-1}=H\begin{pmatrix}O & R_{12}\\ O & O\end{pmatrix}H^{-1}
$$

显然，$r(A)=r\left(R_{12}\right)=r$，所以 $R_{12}$ 为行满秩矩阵.

因为 $r<\dfrac{n}{2}$，所以存在可逆矩阵 $S_1,S_2$，使得 $S_1R_{12}S_2=\left(I_r,O\right)$，令 $P=H\begin{pmatrix}S_1^{-1} & O\\ O & S_2\end{pmatrix}$，则有

$$
P^{-1}AP=\begin{pmatrix}S_1 & O\\ O & S_2^{-1}\end{pmatrix}H^{-1}AH\begin{pmatrix}S_1^{-1} & O\\ O & S_2\end{pmatrix}=\begin{pmatrix}O & I_r & O\\ O & O & O\end{pmatrix}
$$

## 七、（满分 11 分）

设 $\left\{u_n\right\}_{n=1}^{\infty}$ 为单调递减的正实数列，$\displaystyle\lim_{n\to\infty}u_n=0$，$\left\{a_n\right\}_{n=1}^{\infty}$，为一实数列，级数 $\displaystyle\sum_{n=1}^{\infty}a_nu_n$ 收敛，证明：$\displaystyle\lim_{n\to\infty}\left(a_1+a_2+\ldots+a_n\right)u_n=0$

**【解答】** $\displaystyle\sum_{n=1}^{\infty}a_nu_n$ 收敛，所以对任意给定 $\varepsilon>0$，存在自然数 $N_1$，使得当 $n>N_1$ 时，有

$$
-\frac{\varepsilon}{2}<\sum_{k=N_1}^{n}a_ku_k<\frac{\varepsilon}{2}.
$$

因为 $\left\{u_n\right\}_{n=1}^{\infty}$ 单调递减的正数列，所以 $0<\dfrac{1}{u_{N_1} }\leq\dfrac{1}{u_{N_1+1} }\leq\cdots\leq\dfrac{1}{u_n}$. 注意到当 $m<n$ 时，有

$$
\sum_{k=m}^{n}\left(A_k-A_{k-1}\right)b_k=A_nb_n-A_{m-1}b_m+\sum_{k=m}^{n-1}\left(b_k-b_{k+1}\right)A_k
$$

令 $A_0=0$，$A_k=\displaystyle\sum_{i=1}^{k}a_i\quad(k=1,2,\cdots,n)$，得到

$$
\sum_{k=1}^{n}a_kb_k=A_nb_n+\sum_{k=1}^{n-1}\left(b_k-b_{k+1}\right)A_k
$$

下面证明：对于任意自然数 $n$，如果 $\left\{a_n\right\},\left\{b_n\right\}$ 满足

$$
b_1\geq b_2\geq\cdots\geq b_n\geq0,\ m\leq a_1+a_2+\cdots+a_n\leq M
$$

则有 $b_1m\leq\displaystyle\sum_{k=1}^{n}a_kb_k=b_1M$（原文如此）.

事实上，$m\leq A_k\leq M$，$b_k-b_{k+1}\geq0$，即得到

$$
mb_1=mb_n+\sum_{k=1}^{n-1}\left(b_k-b_{k+1}\right)m\leq\sum_{k=1}^{n}a_kb_k\leq Mb_n+\sum_{k=1}^{n-1}\left(b_k-b_{k+1}\right)M=Mb_1
$$

令 $b_1=\dfrac{1}{u_n},b_2=\dfrac{1}{u_{n-1} },\cdots$ 可以得到

$$
-\frac{\varepsilon}{2}u_n^{-1}<\sum_{k=N_1}^{n}a_k<\frac{\varepsilon}{2}u_n^{-1},
$$

即 $\left|\displaystyle\sum_{k=N_1}^{n}a_ku_n\right|<\dfrac{\varepsilon}{2}$. 又由 $\displaystyle\lim_{n\to\infty}u_n=0$ 知，存在自然数 $N_2$，使得 $n>N_2$，

$$
\left|\left(a_1+a_2+\cdots+a_{N_1-1}\right)u_n\right|<\frac{\varepsilon}{2}
$$

取 $N=\max\left\{N_1,N_2\right\}$，则当 $n>N$ 时，有

$$
\left|\left(a_1+a_2+\cdots+a_n\right)u_n\right|<\frac{\varepsilon}{2}+\frac{\varepsilon}{2}=\varepsilon
$$

因此 $\displaystyle\lim_{n\to\infty}\left(a_1+a_2+\ldots+a_n\right)u_n=0$.
