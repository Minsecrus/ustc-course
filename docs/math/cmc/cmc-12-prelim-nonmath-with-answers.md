---
title: "第 12 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答"
---

# 第 12 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-12-prelim-nonmath) / [答案](/math/cmc/cmc-12-prelim-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-12-prelim-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-12-prelim-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-12-prelim-nonmath/cmc-12-prelim-nonmath.tex) · [🗂️ 原合集（第 29-30 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 214-220 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（每小题 6 分，共 30 分）

1. 极限 $\displaystyle\lim_{x\to 0}\frac{(x-\sin x)\mathrm{e}^{-x^2} }{\sqrt{1-x^3}-1}=$ ______ .

   **【解答】** **【答案】**$-\dfrac{1}{3}$.

   **【参考解答】**由等价无穷小和洛必达法则，得

   $$
   \lim_{x\to 0}\frac{(x-\sin x)\mathrm{e}^{-x^2} }{\sqrt{1-x^3}-1}=-2\lim_{x\to 0}\frac{x-\sin x}{x^3}=-2\lim_{x\to 0}\frac{1-\cos x}{3x^2}=-\frac{1}{3}.
   $$

2. 设函数 $f(x)=(x+1)^n\mathrm{e}^{-x^2}$，则 $f^{(n)}(-1)=$ ______ .

   **【解答】** **【答案】**$\dfrac{n!}{\mathrm{e} }$.

   **【参考解答】****【思路一】**由莱布尼兹公式，得

   $$
   \begin{aligned}
   f^{(n)}(-1)&=\sum_{k=0}^{n}C_n^k\left[(x+1)^n\right]^{(k)}\left(\mathrm{e}^{-x^2}\right)^{(n-k)}\Big|_{x=-1}\\
   &=C_n^n\left[(x+1)^n\right]^{(n)}\left(\mathrm{e}^{-x^2}\right)^{(n-n)}\Big|_{x=-1}=n!\,\mathrm{e}^{-1}.
   \end{aligned}
   $$

   **【思路二】**因为 $\mathrm{e}^{-x^2}=\mathrm{e}^{-1}+\alpha$，其中 $\alpha\to 0\ (x\to -1)$，故

   $$
   f(x)=(x+1)^n\mathrm{e}^{-x^2}=\mathrm{e}^{-1}(x+1)^n+o\big((x+1)^n\big).
   $$

   于是由 $f(x)$ 泰勒公式中泰勒系数的计算公式，得

   $$
   \frac{f^{(n)}(-1)}{n!}=\mathrm{e}^{-1},\ \text{即}\ f^{(n)}(-1)=n!\,\mathrm{e}^{-1}.
   $$

3. 设 $y=f(x)$ 是由方程 $\arctan\dfrac{x}{y}=\ln\sqrt{x^2+y^2}-\dfrac{1}{2}\ln 2+\dfrac{\pi}{4}$ 确定的隐函数，且满足 $f(1)=1$，则曲线 $y=f(x)$ 在点 $(1,1)$ 处的切线方程为 ______ .

   **【解答】** **【答案】**$y=1$.

   **【参考解答】**等式两端关于 $x$ 求导，得

   $$
   \frac{\dfrac{y-xy'}{y^2} }{1+\left(\dfrac{x}{y}\right)^2}=\frac{x+yy'}{x^2+y^2},
   $$

   即 $(x+y)y'=y-x$，所以 $f'(1)=0$. 故曲线 $y=f(x)$ 在点 $(1,1)$ 处的切线方程为 $y=1$.

4. 已知 $\displaystyle\int_0^{+\infty}\frac{\sin x}{x}\,\mathrm{d} x=\frac{\pi}{2}$，则 $\displaystyle\int_0^{+\infty}\!\!\int_0^{+\infty}\frac{\sin x\sin(x+y)}{x(x+y)}\,\mathrm{d} x\,\mathrm{d} y=$ ______ .

   **【解答】** **【答案】**$\dfrac{\pi^2}{8}$.

   **【参考解答】**令 $u=x+y$，则

   $$
   \begin{aligned}
   I&=\int_0^{+\infty}\frac{\sin x}{x}\,\mathrm{d} x\int_0^{+\infty}\frac{\sin(x+y)}{x+y}\,\mathrm{d} y=\int_0^{+\infty}\frac{\sin x}{x}\,\mathrm{d} x\int_x^{+\infty}\frac{\sin u}{u}\,\mathrm{d} u\\
   &=\int_0^{+\infty}\frac{\sin x}{x}\,\mathrm{d} x\left(\int_0^{+\infty}\frac{\sin u}{u}\,\mathrm{d} u-\int_0^{x}\frac{\sin u}{u}\,\mathrm{d} u\right)\\
   &=\left(\int_0^{+\infty}\frac{\sin x}{x}\,\mathrm{d} x\right)^2-\int_0^{+\infty}\frac{\sin x}{x}\,\mathrm{d} x\int_0^{x}\frac{\sin u}{u}\,\mathrm{d} u
   \end{aligned}
   $$

   令 $F(x)=\displaystyle\int_0^{x}\frac{\sin u}{u}\,\mathrm{d} u$，则 $F'(x)=\dfrac{\sin x}{x}$，$\displaystyle\lim_{x\to+\infty}F(x)=\frac{\pi}{2}$，代入可得

   $$
   I=\frac{\pi^2}{4}-\int_0^{+\infty}F(x)F'(x)\,\mathrm{d} x=\frac{\pi^2}{4}-\frac{1}{2}[F(x)]^2\Big|_0^{+\infty}=\frac{\pi^2}{4}-\frac{1}{2}\left(\frac{\pi}{2}\right)^2=\frac{\pi^2}{8}.
   $$

5. 设 $f(x),g(x)$ 在 $x=0$ 的某一邻域 $U$ 内有定义，对任意 $x\in U$，$f(x)\ne g(x)$，且 $\displaystyle\lim_{x\to 0}f(x)=\lim_{x\to 0}g(x)=a>0$，则

   $$
   \lim_{x\to 0}\frac{[f(x)]^{g(x)}-[g(x)]^{g(x)} }{f(x)-g(x)}=\underline{ }.
   $$

   **【解答】** **【答案】**$a^a$.

   **【参考解答】**由极限的保号性，存在一个去心邻域 $U_1(0)$，当 $x\in U_1$ 时，$f(x)>0$，$g(x)>0$. 当 $x\to 0$ 时，$\mathrm{e}^x-1\sim x$，$\ln(1+x)\sim x$，故

   $$
   \begin{aligned}
   \text{原式}&=\lim_{x\to 0}[g(x)]^{g(x)}\frac{\left[\dfrac{f(x)}{g(x)}\right]^{g(x)}-1}{f(x)-g(x)}
   =a^a\lim_{x\to 0}\frac{\mathrm{e}^{g(x)\ln\frac{f(x)}{g(x)} }-1}{f(x)-g(x)}\\
   &=a^a\lim_{x\to 0}\frac{g(x)\ln\dfrac{f(x)}{g(x)} }{f(x)-g(x)}
   =a^a\lim_{x\to 0}\frac{g(x)\ln\left[1+\left(\dfrac{f(x)}{g(x)}-1\right)\right]}{f(x)-g(x)}\\
   &=a^a\lim_{x\to 0}\frac{g(x)\left[\dfrac{f(x)}{g(x)}-1\right]}{f(x)-g(x)}=a^a.
   \end{aligned}
   $$

## 二、（10 分）

设数列 $\{a_n\}$ 满足：$a_1=1$，$a_{n+1}=\dfrac{a_n}{(n+1)(a_n+1)}$，$n\ge 1$. 求极限 $\displaystyle\lim_{n\to\infty}n!\,a_n$.

**【解答】** 由题设可知 $a_n>0\ (n\ge 1)$. 由于

$$
\begin{aligned}
\frac{1}{a_{n+1} }&=(n+1)\left(1+\frac{1}{a_n}\right)=(n+1)+(n+1)\frac{1}{a_n}\\
&=(n+1)+(n+1)\left(n+n\frac{1}{a_{n-1} }\right)\\
&=(n+1)+(n+1)n+(n+1)n\frac{1}{a_{n-1} }
\end{aligned}
$$

如此递推可得 $\dfrac{1}{a_{n+1} }=(n+1)!\left(\displaystyle\sum_{k=1}^{n}\frac{1}{k!}+\frac{1}{a_1}\right)=(n+1)!\displaystyle\sum_{k=0}^{n}\frac{1}{k!}$. 于是可得

$$
\lim_{n\to\infty}n!\,a_n=\frac{1}{\displaystyle\lim_{n\to\infty}\sum_{k=0}^{n-1}\frac{1}{k!} }=\frac{1}{\mathrm{e} }.
$$

## 三、（12 分）

设 $f(x)$ 在 $[0,1]$ 上连续，$f(x)$ 在 $(0,1)$ 内可导，且 $f(0)=0$，$f(1)=1$. 证明：

(1) 存在 $x_0\in(0,1)$ 使得 $f(x_0)=2-3x_0$；

(2) 存在 $\xi,\eta\in(0,1)$，且 $\xi\ne\eta$，使得 $[1+f'(\xi)][1+f'(\eta)]=4$.

**【解答】** (1) 令 $F(x)=f(x)-2+3x$，则 $F(x)$ 在 $[0,1]$ 上连续，且 $F(0)=-2$，$F(1)=2$. 于是由介值定理，存在 $x_0\in(0,1)$，使得 $F(x_0)=0$，即

$$
f(x_0)=2-3x_0.
$$

(2) 在区间 $[0,x_0]$，$[x_0,1]$ 上利用拉格朗日中值定理，存在 $\xi,\eta\in(0,1)$ 且 $\xi\ne\eta$ 使得

$$
\frac{f(x_0)-f(0)}{x_0-0}=f'(\xi),\quad\frac{f(x_0)-f(1)}{x_0-1}=f'(\eta)
$$

整理即得 $[1+f'(\xi)][1+f'(\eta)]=4$.

## 四、（12 分）

已知 $z=xf\left(\dfrac{y}{x}\right)+2y\varphi\left(\dfrac{x}{y}\right)$，其中 $f,\varphi$ 均为二阶可微函数.

(1) 求 $\dfrac{\partial z}{\partial x}$，$\dfrac{\partial^2 z}{\partial x\partial y}$；

(2) 当 $f=\varphi$，且 $\left.\dfrac{\partial^2 z}{\partial x\partial y}\right|_{x=a}=-by^2$ 时，求 $f(y)$.

**【解答】** (1) 由复合函数求导法则，得

$$
\begin{aligned}
\frac{\partial z}{\partial x}&=f\left(\frac{y}{x}\right)+xf'\left(\frac{y}{x}\right)\left(-\frac{y}{x^2}\right)+2y\varphi'\left(\frac{x}{y}\right)\cdot\frac{1}{y}=f\left(\frac{y}{x}\right)-\frac{y}{x}f'\left(\frac{y}{x}\right)+2\varphi'\left(\frac{x}{y}\right)\\
\frac{\partial^2 z}{\partial x\partial y}&=f'\left(\frac{y}{x}\right)\cdot\frac{1}{x}-\frac{1}{x}f'\left(\frac{y}{x}\right)-\frac{y}{x}f''\left(\frac{y}{x}\right)\cdot\frac{1}{x}+2\varphi''\left(\frac{x}{y}\right)\left(-\frac{x}{y^2}\right)\\
&=-\frac{y}{x^2}f''\left(\frac{y}{x}\right)-\frac{2x}{y^2}\varphi''\left(\frac{x}{y}\right)
\end{aligned}
$$

(2) 由 (1) 得 $\dfrac{y}{a^2}f''\left(\dfrac{y}{a}\right)+\dfrac{2a}{y^2}f''\left(\dfrac{a}{y}\right)=by^2$. 令 $\dfrac{y}{a}=u$，得

$$
\frac{u}{a}f''(u)+\frac{2}{au^2}f''\left(\frac{1}{u}\right)=a^2bu^2
$$

即 $u^3f''(u)+2f''\left(\dfrac{1}{u}\right)=a^3bu^4$. 令 $u=\dfrac{1}{u}$，得 $2f''\left(\dfrac{1}{u}\right)+4u^3f''(u)=2a^3b\dfrac{1}{u}$. 两式求解得 $f''(u)=\dfrac{a^3b}{3}\left(\dfrac{2}{u^4}-u\right)$. 两次积分得

$$
f(u)=\frac{a^3b}{3}\left(\frac{1}{3u^2}-\frac{u^3}{6}\right)+C_1u+C_2
$$

由变量符号描述的无关性，即 $f(y)=\dfrac{a^3b}{3}\left(\dfrac{1}{3y^2}-\dfrac{y^3}{6}\right)+C_1y+C_2$.

## 五、（12 分）

计算 $I=\displaystyle\oint_{\Gamma}\left|\sqrt{3}y-x\right|\,\mathrm{d} x-5z\,\mathrm{d} z$，其中 $\Gamma:\begin{cases}x^2+y^2+z^2=8,\\ x^2+y^2=2z\end{cases}$ 从 $z$ 轴正向往坐标原点看去取逆时钟方向.

**【解答】** **【思路一】**改写曲线方程可得参数方程为

$$
\begin{cases}z=2\\ x^2+y^2=4\end{cases}\Rightarrow\begin{cases}x=2\cos\theta\\ y=2\sin\theta\\ z=2\end{cases}
$$

其中 $\theta:0\to 2\pi$. 由于曲线上 $z=2$，积分定义在积分曲线上，故 $\,\mathrm{d} z=0$. 于是由曲线积分的直接参数方程计算方法，得

$$
\begin{aligned}
I&=\oint_{\Gamma}\left|\sqrt{3}y-x\right|\,\mathrm{d} x=-\int_0^{2\pi}\left|2\sqrt{3}\sin\theta-2\cos\theta\right|2\sin\theta\,\mathrm{d}\theta\\
&=-8\int_0^{2\pi}\left|\frac{\sqrt{3} }{2}\sin\theta-\frac{1}{2}\cos\theta\right|\sin\theta\,\mathrm{d}\theta-8\int_0^{2\pi}\left|\cos\left(\theta+\frac{\pi}{3}\right)\right|\sin\theta\,\mathrm{d}\theta\ \text{（原文如此）}
\end{aligned}
$$

令 $\theta+\dfrac{\pi}{3}=t$，根据周期函数的积分性质，得

$$
\begin{aligned}
I&=-8\int_{\frac{\pi}{3} }^{2\pi+\frac{\pi}{3} }|\cos t|\sin\left(t-\frac{\pi}{3}\right)\,\mathrm{d} t=-8\int_{-\pi}^{\pi}|\cos t|\sin\left(t-\frac{\pi}{3}\right)\,\mathrm{d} t\\
&=-4\int_{-\pi}^{\pi}|\cos t|\left(\sin t-\sqrt{3}\cos t\right)\,\mathrm{d} t=8\sqrt{3}\int_0^{\pi}|\cos t|\cos t\,\mathrm{d} t\quad\left(u=t-\frac{\pi}{2}\right)\\
&=-8\sqrt{3}\int_{-\frac{\pi}{2} }^{\frac{\pi}{2} }|\sin u|\sin u\,\mathrm{d} u=0
\end{aligned}
$$

**【思路二】**积分曲线方程可表示为 $\begin{cases}z=2\\ x^2+y^2=4\end{cases}$. 由于曲线上 $z=2$，积分定义在积分曲线上，故 $\,\mathrm{d} z=0$. 于是

$$
I=\oint_{\Gamma}\left|\sqrt{3}y-x\right|\,\mathrm{d} x=\oint_{C}\left|\sqrt{3}y-x\right|\,\mathrm{d} x
$$

其中 $C$ 为 $xOy$ 面上的圆 $x^2+y^2=4$，方向取逆时钟方向. $C$ 上 $(x,y)$ 处的法向量为 $\vec{n}=\{x,y\}$，$\vec{t}=\{-y,x\}$，且 $\vec{t}^{\,0}=\left\{-\dfrac{y}{2},\dfrac{x}{2}\right\}$. 于是由两类曲线积分之间的关系，得

$$
I=\oint_{C}\left|\sqrt{3}y-x\right|\left(-\frac{y}{2}\right)\,\mathrm{d} s
$$

由于积分曲线关于原点对称，且被积函数

$$
f(x,y)=\left|\sqrt{3}y-x\right|\left(-\frac{y}{2}\right)
$$

关于 $x,y$ 变量为奇函数，即 $f(-x,-y)=-f(x,y)$，故由对弧长的曲线积分偶倍奇零的计算性质，得 $I=0$.

## 六、（12 分）

证明 $f(n)=\displaystyle\sum_{m=1}^{n}\int_0^m\cos\frac{2\pi n[x+1]}{m}\,\mathrm{d} x$ 等于 $n$ 的所有因子（包 1 和 $n$ 本身）之和，其中 $[x+1]$ 表示不超过 $x+1$ 的最大整数，并计算 $f(2021)$.

**【解答】** 由积分对区间的可加性，有

$$
\begin{aligned}
\int_0^m\cos\frac{2\pi n[x+1]}{m}\,\mathrm{d} x&=\sum_{k=1}^{m}\int_{k-1}^{k}\cos\frac{2\pi n[x+1]}{m}\,\mathrm{d} x\\
&=\sum_{k=1}^{m}\int_{k-1}^{k}\cos\frac{2\pi nk}{m}\,\mathrm{d} x=\sum_{k=1}^{m}\cos k\frac{2\pi n}{m}
\end{aligned}
$$

如果 $m$ 是 $n$ 的因子，则 $\displaystyle\int_0^m\cos\frac{2\pi n[x+1]}{m}\,\mathrm{d} x=m$；否则，由三角恒等式，有

$$
\sum_{k=1}^{m}\cos kt=\cos\frac{m+1}{2}t\cdot\frac{\sin\dfrac{mt}{2} }{\sin\dfrac{t}{2} }
$$

于是得

$$
\int_0^m\cos\frac{2\pi n[x+1]}{m}\,\mathrm{d} x=\cos\left(\frac{m+1}{2}\cdot\frac{2\pi n}{m}\right)\cdot\frac{\sin\left(\dfrac{m}{2}\cdot\dfrac{2\pi n}{m}\right)}{\sin\dfrac{2\pi n}{2m} }=0
$$

由此得 $f(2021)=1+43+47+2021=2112$.

## 七、（14 分）

设 $u_n=\displaystyle\int_0^1\frac{\,\mathrm{d} t}{(1+t^4)^n}\quad(n\ge 1)$.

(1) 证明数列 $\{u_n\}$ 收敛，并求极限 $\displaystyle\lim_{n\to\infty}u_n$；

(2) 证明级数 $\displaystyle\sum_{n=1}^{\infty}(-1)^nu_n$ 条件收敛；

(3) 证明当 $p\ge 1$ 时级数 $\displaystyle\sum_{n=1}^{\infty}\frac{u_n}{n^p}$ 收敛，并求级数 $\displaystyle\sum_{n=1}^{\infty}\frac{u_n}{n}$ 的和.

**【解答】** (1) 对任意 $\varepsilon>0$，取 $0<a<\dfrac{\varepsilon}{2}$，将积分区间分成两段，得

$$
u_n=\int_0^1\frac{\,\mathrm{d} t}{(1+t^4)^n}=\int_0^a\frac{\,\mathrm{d} t}{(1+t^4)^n}+\int_a^1\frac{\,\mathrm{d} t}{(1+t^4)^n}
$$

由于

$$
\int_a^1\frac{\,\mathrm{d} t}{(1+t^4)^n}\le\frac{1-a}{(1+a^4)^n}<\frac{1}{(1+a^4)^n}\to 0\ (n\to\infty)
$$

所以存在正整数 $N$，当 $n>N$ 时，$\displaystyle\int_a^1\frac{\,\mathrm{d} t}{(1+t^4)^n}<\frac{\varepsilon}{2}$，从而

$$
0\le u_n<a+\int_a^1\frac{\,\mathrm{d} t}{(1+t^4)^n}<\frac{\varepsilon}{2}+\frac{\varepsilon}{2}=\varepsilon
$$

所以 $\displaystyle\lim_{n\to\infty}u_n=0$.

(2) 显然 $0<u_{n+1}=\displaystyle\int_0^1\frac{\,\mathrm{d} t}{(1+t^4)^{n+1} }\le\int_0^1\frac{\,\mathrm{d} t}{(1+t^4)^n}=u_n$，即 $u_n$ 单调递减，又 $\displaystyle\lim_{n\to\infty}u_n=0$，故由莱布尼兹判别法知，$\displaystyle\sum_{n=1}^{\infty}(-1)^nu_n$ 收敛. 又当 $n\ge 2$ 时，有

$$
u_n=\int_0^1\frac{\,\mathrm{d} t}{(1+t^4)^n}\ge\int_0^1\frac{\,\mathrm{d} t}{(1+t)^n}=\frac{1}{n-1}\left(1-2^{1-n}\right)
$$

由于 $\displaystyle\sum_{n=2}^{\infty}\frac{1}{n-1}$ 发散，$\displaystyle\sum_{n=2}^{\infty}\frac{1}{n-1}\frac{1}{2^{n-1} }$ 收敛，所以 $\displaystyle\sum_{n=2}^{\infty}\frac{1}{n-1}\left(1-\frac{1}{2^{n-1} }\right)$ 发散，从而 $\displaystyle\sum_{n=1}^{\infty}u_n$ 发散. 因此级数 $\displaystyle\sum_{n=1}^{\infty}(-1)^nu_n$ 条件收敛.

(3) 先求 $\displaystyle\sum_{n=1}^{\infty}\frac{u_n}{n}$ 的和. 因为

$$
\begin{aligned}
u_n&=\int_0^1\frac{\,\mathrm{d} t}{(1+t^4)^n}=\frac{t}{(1+t^4)^n}\bigg|_0^1+n\int_0^1\frac{4t^4}{(1+t^4)^{n+1} }\,\mathrm{d} t\\
&=\frac{1}{2^n}+4n\int_0^1\frac{t^4}{(1+t^4)^{n+1} }\,\mathrm{d} t=\frac{1}{2^n}+4n\int_0^1\frac{1+t^4-1}{(1+t^4)^{n+1} }\,\mathrm{d} t\\
&=\frac{1}{2^n}+4n\left(u_n-u_{n+1}\right)
\end{aligned}
$$

所以

$$
\sum_{n=1}^{\infty}\frac{u_n}{n}=\sum_{n=1}^{\infty}\frac{1}{n2^n}+4\sum_{n=1}^{\infty}\left(u_n-u_{n+1}\right)=\sum_{n=1}^{\infty}\frac{1}{n2^n}+4u_1
$$

由 $\ln(1+x)=\displaystyle\sum_{n=1}^{\infty}(-1)^{n-1}\frac{x^n}{n}$，取 $x=-\dfrac{1}{2}$，得 $\displaystyle\sum_{n=1}^{\infty}\frac{1}{n2^n}=\ln 2$，又

$$
u_1=\int_0^1\frac{\,\mathrm{d} t}{1+t^4}=\frac{\sqrt{2} }{8}\left[\pi+2\ln(1+\sqrt{2})\right]
$$

故得

$$
\sum_{n=1}^{\infty}\frac{u_n}{n}=\ln 2+\frac{\sqrt{2} }{2}\left[\pi+2\ln(1+\sqrt{2})\right].
$$

由于当 $p\ge 1$ 时，有 $\dfrac{u_n}{n^p}\le\dfrac{u_n}{n}$，又 $\displaystyle\sum_{n=1}^{\infty}\frac{u_n}{n}$ 收敛，所以级数 $\displaystyle\sum_{n=1}^{\infty}\frac{u_n}{n^p}$ 收敛.
