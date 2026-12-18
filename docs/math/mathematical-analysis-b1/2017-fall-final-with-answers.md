---
title: "2017 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2017 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2017-fall-final) / [答案](/math/mathematical-analysis-b1/2017-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2017-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（100 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2017-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2017-fall-final/2017-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2017-fall-final.pdf) · [🗂️ 原合集（第 27-28 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf) · [🗂️ 原合集（第 6 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

1. （本题 10 分）设 $a_0,a_1,\cdots,a_n$ 是 $n+1$ 个实数，$x_0\in\mathbb R$，求 $n$ 次多项式 $P_n(x)$ 满足

   $$
   P_n^{(k)}(x_0)=a_k,\qquad k=0,1,\cdots,n.
   $$

   **【解答】** 由 Taylor 展开，有

   $$
   P_n(x)=\sum_{k=0}^n\frac{P_n^{(k)}(x_0)}{k!}(x-x_0)^k=\sum_{k=0}^n\frac{a_k}{k!}(x-x_0)^k.
   $$

2. （本题 24 分，每小题 6 分）求积分和不定积分

   - (1) 计算 $\displaystyle\int\frac1{\sin x}\,dx$；

     **【解答】** 

     $$
     \begin{aligned}
     \int\frac1{\sin x}\,dx
     &=\int\frac{\sin^2\frac x2+\cos^2\frac x2}{2\sin\frac x2\cos\frac x2}\,dx
     =\frac12\int\left(\frac{\sin\frac x2}{\cos\frac x2}+\frac{\cos\frac x2}{\sin\frac x2}\right)dx\\
     &=-\ln\left|\cos\frac x2\right|+\ln\left|\sin\frac x2\right|+C.
     \end{aligned}
     $$

     **注：**若遗漏 $C$，则扣 1 分。

     **手写解答（孙旭磊）：**

     $$
     \int\frac{dx}{2\sin\frac x2\cos\frac x2}
     =\int\frac{\sec^2\frac x2}{2\tan\frac x2}\,dx
     =\int\frac{d\tan\frac x2}{\tan\frac x2}=\ln\left|\tan\frac x2\right|+C.
     $$

   - (2) 计算 $\displaystyle\int e^{\sqrt[3]x}\,dx$；

     **【解答】** 令 $t=\sqrt[3]x$，$x=t^3$，$dx=3t^2\,dt$，

     $$
     \begin{aligned}
     \int e^{\sqrt[3]x}\,dx
     &=\int e^t3t^2\,dt=3t^2e^t-6\int e^tt\,dt\\
     &=3t^2e^t-6te^t+6e^t+C\\
     &=3\sqrt[3]{x^2}e^{\sqrt[3]x}-6\sqrt[3]x\,e^{\sqrt[3]x}+6e^{\sqrt[3]x}+C.
     \end{aligned}
     $$

     **注：**若遗漏 $C$，则扣 1 分。

     **手写解答（孙旭磊）：**

     $$
     \begin{aligned}
     \int e^t\,d(t^3)&=3\int t^2\,de^t
     =3\left(t^2e^t-\int e^t\,d(t^2)\right)
     =3\left(t^2e^t-2\int t\,de^t\right)\\
     &=3\left(t^2e^t-2te^t+2\int e^t\,dt\right)
     =3(t^2e^t-2te^t+2e^t)+C\\
     &=3\left(x^{\frac23}e^{\sqrt[3]x}-2\sqrt[3]x\,e^{\sqrt[3]x}+2e^{\sqrt[3]x}\right)+C.
     \end{aligned}
     $$

   - (3) 计算 $\displaystyle\int_0^1\frac{x^2\arctan x}{1+x^2}\,dx$；

     **【解答】** 

     $$
     \begin{aligned}
     \int_0^1\frac{x^2\arctan x}{1+x^2}\,dx
     &=\int_0^1\left(\arctan x-\frac{\arctan x}{1+x^2}\right)dx
     =\int_0^1\arctan x\,dx-\int_0^1\frac{\arctan x}{1+x^2}\,dx\\
     &=\left.x\arctan x\right|_0^1-\int_0^1\frac{x}{1+x^2}\,dx
     -\left.\frac12(\arctan x)^2\right|_0^1\\
     &=\frac\pi4-\left.\frac12\ln(1+x^2)\right|_0^1-\frac{\pi^2}{32}
     =\frac\pi4-\frac12\ln2-\frac{\pi^2}{32}.
     \end{aligned}
     $$

     （手写解答将第二项写为 $\int_0^1\arctan x\,d(\arctan x)$，结果相同。）

   - (4) 计算 $\displaystyle I=\int_{-\frac\pi2}^{\frac\pi2}\frac{\sin^2x}{1+e^x}\,dx$。

     **【解答】** 作变换 $x=-t$，

     $$
     \begin{aligned}
     I&=\int_{-\frac\pi2}^{\frac\pi2}\frac{\sin^2x}{1+e^x}\,dx
     =-\int_{\frac\pi2}^{-\frac\pi2}\frac{\sin^2t}{1+e^{-t} }\,dt
     =\int_{-\frac\pi2}^{\frac\pi2}\frac{e^x\sin^2x}{1+e^x}\,dx\\
     &=\int_{-\frac\pi2}^{\frac\pi2}\sin^2x\,dx-
     \int_{-\frac\pi2}^{\frac\pi2}\frac{\sin^2x}{1+e^x}\,dx.
     \end{aligned}
     $$

     所以

     $$
     I=\frac12\int_{-\frac\pi2}^{\frac\pi2}\sin^2x\,dx
     =\int_0^{\frac\pi2}\sin^2x\,dx
     =\int_0^{\frac\pi2}\frac{1-\cos2x}2\,dx=\frac\pi4.
     $$

     **手写解答（孙旭磊）：**

     $$
     \begin{aligned}
     I&=\int_{-\frac\pi2}^0\frac{\sin^2x}{1+e^x}\,dx+\int_0^{\frac\pi2}\frac{\sin^2x}{1+e^x}\,dx
     =\int_0^{\frac\pi2}\sin^2x\left(\frac1{1+e^{-x} }+\frac1{1+e^x}\right)dx\\
     &=\int_0^{\frac\pi2}\sin^2x\,dx
     =\int_0^{\frac\pi2}\frac{1-\cos2x}2\,dx
     =\left.\left(\frac x2-\frac{\sin2x}4\right)\right|_0^{\frac\pi2}=\frac\pi4.
     \end{aligned}
     $$

3. （本题 14 分，每小题 7 分）求解下面的微分方程：

   - (1) 求 $y'''+y''+y'+y=0$ 实的通解。

     **【解答】** 特征方程为 $\lambda^3+\lambda^2+\lambda+1=(\lambda+1)(\lambda^2+1)=0$。有特征根 $\lambda=-1,i,-i$。（1分）

     因此原方程有实函数解 $y_1(x)=e^{-x}$，和一对复函数解 $e^{ix},e^{-ix}$。（2分）

     因而 $y_2(x)=\sin x=\dfrac{e^{ix}-e^{-ix} }{2i}$ 和 $y_3(x)=\cos x=\dfrac{e^{ix}+e^{-ix} }2$ 是实函数解。（2分）

     由于 $\{e^{-x},\sin x,\cos x\}$ 线性无关，故，它是原方程的基本解组。于是原方程的通解为

     $$
     y(x)=C_1e^{-x}+C_2\sin x+C_3\cos x,
     $$

     其中 $C_1,C_2,C_3$ 是独立常数。（2分）

   - (2) 求 $\begin{cases}y'+2xy=4x,\\y(0)=0\end{cases}$ 的解。

     **【解答】** 因为

     $$
     (e^{x^2}y)'=e^{x^2}(y'+2xy)=4xe^{x^2},
     $$

     （2分）
     所以

     $$
     e^{x^2}y=\int4xe^{x^2}\,dx=2e^{x^2}+C.
     $$

     （3分）
     由此 $y(x)=2+Ce^{-x^2}$。因为 $y(0)=0$，所以 $C=-2$。故，$y=2-2e^{-x^2}$。（2分）

     **手写解答（孙旭磊，常数变易法）：**$y'+2xy=0\Rightarrow y=Ce^{-x^2}$。将 $y=ue^{-x^2}$ 代入，得 $u'e^{-x^2}=4x\Rightarrow u=\int2e^{x^2}\,dx^2=2e^{x^2}+C$，$\therefore y=2+Ce^{-x^2}$。由 $y(0)=0\Rightarrow C=-2\Rightarrow y=2-2e^{-x^2}$。

4. （本题 10 分）设 $f(x)$ 是在 $\left[0,\frac\pi2\right]$ 上非负单调递增的连续函数。求证：

   $$
   x\int_0^xf(t)\sin t\,dt\ge(1-\cos x)\int_0^xf(t)\,dt,\qquad\left(0\le x\le\frac\pi2\right).
   $$

   **【解答】** **证明**  设 $g(x)=\dfrac{1-\cos x}{x}$。令

   $$
   h(x)=\int_0^xf(t)\sin t\,dt-g(x)\int_0^xf(t)\,dt.
   $$

   只需证明 $h(x)\ge0$。（2分）

   显然 $h(x)$ 在 $\left(0,\frac\pi2\right]$ 上可导，且

   $$
   h'(x)=f(x)\sin x-g'(x)\int_0^xf(t)\,dt-g(x)f(x).
   $$

   易知 $g(x)$ 在 $\left[0,\frac\pi2\right]$ 上单调递增可导，且，$xg'(x)+g(x)=\sin x$。由 $f$ 的递增性，有

   $$
   g'(x)\int_0^xf(t)\,dt+g(x)f(x)
   \le g'(x)xf(x)+g(x)f(x)=f(x)\sin x.
   $$

   故，$h'(x)\ge0$。这说明 $h(x)$ 在 $\left[0,\frac\pi2\right]$ 上递增。因为 $h(0)=0$，所以 $h(x)\ge0$。（8分）

   **手写解答（孙旭磊）：**注意 $\sin t\,dt=2\,d\bigl(\sin^2\frac t2\bigr)$，$1-\cos x=2\sin^2\frac x2$，

   $$
   \begin{gathered}
   \Longleftarrow\quad x\int_0^xf(t)\,d\sin^2\frac t2\ge\sin^2\frac x2\int_0^xf(t)\,dt\\
   \Longleftarrow\ \text{（分部积分）}\quad xf(x)\sin^2\frac x2-x\int_0^x\sin^2\frac t2\,df(t)\ge xf(x)\sin^2\frac x2-\sin^2\frac x2\int_0^xt\,df(t)\\
   \Longleftarrow\quad \int_0^x\frac tx\,df(t)\ge\int_0^x\frac{\sin^2\frac t2}{\sin^2\frac x2}\,df(t)\\
   \Longleftarrow\quad\int_0^x\left(\frac tx-\frac{\sin^2\frac t2}{\sin^2\frac x2}\right)f'(t)\,dt\ge0\ \text{（若 $f(x)$ 可导即证）}.
   \end{gathered}
   $$

   （因 $\sin^2\frac t2$ 在 $\left[0,\frac\pi2\right]$ 上下凸，其图像不高于两端点的弦，括号内非负；$f$ 递增，故 $f'\ge0$。）

   **（不可导的证法）**

   $$
   \begin{gathered}
   \Longleftarrow\quad x\int_0^xf(t)\,d\sin^2\frac t2\ge\sin^2\frac x2\int_0^xf(t)\,dt
   \quad\Longleftarrow\quad\int_0^xf(t)\,d\frac{\sin^2\frac t2}{\sin^2\frac x2}\ge\int_0^xf(t)\,d\frac tx\\
   \left(\text{设 } g(t)=\sin^2\frac t2\Big/\sin^2\frac x2,\ h(t)=\frac tx\right)\\
   \Longleftarrow\quad\int_0^1f(g^{-1}(x))\,dx\ge\int_0^1f(h^{-1}(x))\,dx
   \quad\Longleftarrow\quad g^{-1}(x)\ge h^{-1}(x),\ \forall x\in[0,1]\\
   \Longleftarrow\quad g(t)\le h(t),\ \forall t\in[0,x]
   \quad\Longleftarrow\quad g(t)\text{ 为下凸函数}.
   \end{gathered}
   $$

   **另证（Chebyshev 不等式）：**若函数 $f(x),g(x)$ 是 $[a,b]$ 上的连续函数，且 $f(x),g(x)$ 在 $[a,b]$ 上单调性一致，则有

   $$
   \int_a^bf(x)\,dx\int_a^bg(x)\,dx\le(b-a)\int_a^bf(x)g(x)\,dx.
   $$

   $f(t)$ 与 $\sin t$ 在 $[0,x]\subseteq\left[0,\frac\pi2\right]$ 上均递增，故

   $$
   \int_0^xf(t)\,dt\cdot\underbrace{\int_0^x\sin t\,dt}_{=1-\cos x}\le x\int_0^xf(t)\sin t\,dt.
   $$

5. （本题 12 分）设 $u_n(x)=(-1)^nxe^{-nx}$。证明：

   - (1) $\displaystyle\sum_{n=1}^\infty u_n(x)$ 在 $[0,1]$ 上一致收敛；
   - (2) 对于任何 $x\in[0,1]$，$\displaystyle\sum_{n=1}^\infty|u_n(x)|$ 收敛；
   - (3) $\displaystyle\sum_{n=1}^\infty|u_n(x)|$ 在 $[0,1]$ 上不一致收敛。

   **【解答】** **注：**(1) 5 分，(2) 2 分，(3) 5 分。

   **证明**  (1) 因为 $\sum_{n=1}^m(-1)^n$ 一致有界（2 分），对任意 $x\in[0,1]$，数列 $\{xe^{-nx}\}$ 单调递减，且 $xe^{-nx}$ 的最大值是 $\frac1ne^{-1}$，这说明函数列 $\{xe^{-nx}\}$ 在 $[0,1]$ 上一致趋于 $0$，所以由一致收敛的 Dirichlet 判别法，可知 $\sum_{n=1}^\infty u_n(x)$ 在 $[0,1]$ 上一致收敛（3 分）。

   (2) $x=0$ 时，$\sum_{n=1}^\infty|u_n(x)|$ 显然收敛；当 $x\in(0,1]$ 时，$0<e^{-x}<1$，故，$\sum_{n=1}^\infty|u_n(x)|$ 也收敛。

   (3) 计算可得

   $$
   S(x)=\sum_{n=1}^\infty|u_n(x)|=
   \begin{cases}0,&x=0,\\\dfrac{x}{e^x-1},&x\in(0,1].\end{cases}
   $$

   （2分）
   因为 $|u_n(x)|$ 连续，而 $S(x)$ 不连续，所以 $\sum_{n=1}^\infty|u_n(x)|$ 在 $[0,1]$ 上不一致收敛。（3分）

   **手写解答（孙旭磊）：**(1) $a_n=(-1)^n$ 部分和有界，$b_n=xe^{-nx}$ 单调递减；$x>0$ 时，$b_n\le\dfrac x{nx}=\dfrac1n\to0$；$x=0$ 时，$b_n=0$。$\therefore$ 一致收敛。

   (2) $|u_n(x)|=\dfrac x{(e^x)^n}$。$x>0$ 时，$\because e^x>1$，$\therefore$ 收敛；$x=0$ 时，级数 $=0$，$\therefore$ 收敛。

   (3) 若其一致收敛，则 $\displaystyle\sum_{n=1}^\infty|u_n(x)|=\frac x{e^x}\cdot\frac1{1-\frac1{e^x} }=\frac x{e^x-1}\triangleq f(x)$，$x\in(0,1]$。由连续性知 $\displaystyle\lim_{x\to0}f(x)\overset{\text{L'H} }{=}\lim_{x\to0}\frac1{e^x}=1$，而 $\sum_{n=1}^\infty|u_n(0)|=0$，矛盾。$\therefore$ 不一致收敛。

6. （本题 10 分）求函数 $f(x)=\ln(1+x)$ 在 $x=2$ 处的 Taylor 级数展开，并指出收敛集合。

   **【解答】** Taylor 展开部分给 4 分。一种硬算，求在 $x=2$ 处的高阶导数，另一种方法如下：令 $x=2+y$，

   $$
   \begin{aligned}
   \ln(1+x)&=\ln(3+y)=\ln3+\ln\left(1+\frac y3\right)=\ln3+\sum_{n=1}^\infty(-1)^{n-1}\frac1n\left(\frac y3\right)^n\\
   &=\ln3+\sum_{n=1}^\infty\frac{(-1)^{n-1} }{n\cdot3^n}(x-2)^n.
   \end{aligned}
   $$

   收敛半径为 3。（2 分）  在右端点 $x=5$ 处收敛。（2 分）  在左端点 $x=-1$ 处发散。（2 分）

   **手写解答（孙旭磊）：**设 $x-2=3y$，则

   $$
   \begin{aligned}
   f(x)&=\ln(3y+3)=\ln3+\ln(1+y)
   =\ln3+\sum_{n=1}^\infty(-1)^{n+1}\frac{y^n}n\qquad(-1<y\le1)\\
   &=\ln3+\sum_{n=1}^\infty(-1)^{n+1}\frac{(x-2)^n}{n\cdot3^n}\qquad(-1<x\le5).
   \end{aligned}
   $$

7. （本题 10 分）已知函数 $f(x)$ 在区间 $(a,b)$ 上可导，$x_0\in(a,b)$。定义函数

   $$
   g(x)=\begin{cases}\dfrac{f(x)-f(x_0)}{x-x_0},&x\in(a,b)\setminus\{x_0\},\\[2mm]f'(x_0),&x=x_0.\end{cases}
   $$

   设 $g(x)$ 在 $x_0$ 可导，且 $f(x)$ 在 $x_0$ 二阶可导。求证：$g'(x)$ 在 $x_0$ 连续。

   **【解答】** **证明**  函数 $g(x)$ 在 $x\ne x_0$ 时可导，且由

   $$
   f(x)=f(x_0)+g(x)(x-x_0),\quad(x\ne x_0)
   $$

   可得

   $$
   \begin{cases}f'(x)=g'(x)(x-x_0)+g(x),&(x\ne x_0)\\f'(x_0)=g(x_0).\end{cases}
   $$

   （3分）
   依定义

   $$
   f''(x_0)=\lim_{x\to x_0}\frac{f'(x)-f'(x_0)}{x-x_0}
   =\lim_{x\to x_0}\frac{g'(x)(x-x_0)+g(x)-g(x_0)}{x-x_0}.
   $$

   由此及 $g$ 在 $x_0$ 可导，可推出 $\lim\limits_{x\to x_0}g'(x)$ 存在。（3分）

   由中值定理，

   $$
   g'(x_0)=\lim_{x\to x_0}\frac{g(x)-g(x_0)}{x-x_0}
   =\lim_{x\to x_0}g'(\xi)\quad(\xi\in(x_0,x))\qquad
   =\lim_{x\to x_0}g'(x).
   $$

   证毕。（4分）

   **另证（据手写解答整理）：**置 $h=x-x_0$。由 $f$ 在 $x_0$ 二阶可导，

   $$
   f(x_0+h)=f(x_0)+f'(x_0)h+\tfrac12 f''(x_0)h^2+o(h^2),\qquad
    f'(x_0+h)=f'(x_0)+f''(x_0)h+o(h).
   $$

   于是

   $$
   g'(x_0)=\lim_{h\to0}\frac{g(x_0+h)-g(x_0)}h=\lim_{h\to0}\frac{f(x_0+h)-f(x_0)-f'(x_0)h}{h^2}=\frac12f''(x_0),
   $$

   且当 $h\ne0$ 时，

   $$
   g'(x_0+h)=\frac{h f'(x_0+h)-f(x_0+h)+f(x_0)}{h^2}
    \longrightarrow f''(x_0)-\tfrac12 f''(x_0)=\tfrac12 f''(x_0).
   $$

   从而 $\lim\limits_{x\to x_0}g'(x)=g'(x_0)$，$g'$ 在 $x_0$ 连续。

8. （本题 10 分）设 $f(x)$ 在 $[0,1]$ 上有二阶连续导函数，且 $f(0)f(1)\ge0$。求证：

   $$
   \int_0^1|f'(x)|\,dx\le2\int_0^1|f(x)|\,dx+\int_0^1|f''(x)|\,dx.
   $$

   **【解答】** **证明**  设 $M=\max\limits_{x\in[0,1]}|f'(x)|=|f'(x_1)|$，$m=\min\limits_{x\in[0,1]}|f'(x)|=|f'(x_0)|$。则有

   $$
   \int_0^1|f''(x)|\,dx\ge\left|\int_{x_0}^{x_1}f''(x)\,dx\right|
   =|f'(x_1)-f'(x_0)|\ge M-m.
   $$

   另一方面，有 $\int_0^1|f'(x)|\,dx\le M\int_0^1dx=M$。故，只需证明

   $$
   m\le2\int_0^1|f(x)|\,dx.\tag{2}
   $$

   （2分）
   若 $f'(x)$ 在 $[0,1]$ 中有零点，则 $m=0$。此时 (2) 显然成立。现在假设 $f'(x)$ 在 $[0,1]$ 上无零点，不妨设 $f'(x)>0$，因而 $f(x)$ 严格递增。下面分两种情形讨论。

   情形 1. $f(0)\ge0$。此时 $f(x)\ge0$（$x\in[0,1]$）。由 $f'(x)=|f'(x)|\ge m$，得

   $$
   \begin{aligned}
   \int_0^1|f(x)|\,dx&=\int_0^1f(x)\,dx=\int_0^1(f(x)-f(0))\,dx+f(0)\\
   &\ge\int_0^1(f(x)-f(0))\,dx=\int_0^1f'(\xi)x\,dx\ge\int_0^1mx\,dx=\frac12m.
   \end{aligned}
   $$

   故，(2) 成立。（4分）

   情形 2. $f(0)<0$。此时有 $f(1)\le0$，根据 $f$ 的递增性，有 $f(x)\le0$（$x\in[0,1]$）。

   $$
   \begin{aligned}
   \int_0^1|f(x)|\,dx&=-\int_0^1f(x)\,dx=\int_0^1(f(1)-f(x))\,dx-f(1)\\
   &\ge\int_0^1|f(1)-f(x)|\,dx=\int_0^1|f'(\xi)|(1-x)\,dx\ge\int_0^1m(1-x)\,dx=\frac12m.
   \end{aligned}
   $$

   此时，(2) 也成立。（4分）

   **手写解答（孙旭磊）：**设 $|f'(x_1)|=M=\max|f'(x)|$，$|f'(x_2)|=m=\min|f'(x)|$。则 $\int_0^1|f'(x)|\,dx\le M$，

   $$
   \int_0^1|f''(x)|\,dx\ge\int_{x_2}^{x_1}|f''(x)|\,dx\ge\left|\int_{x_2}^{x_1}f''(x)\,dx\right|=|f'(x_1)-f'(x_2)|\ge M-m,
   $$

   $\therefore$ 只需证 $\int_0^1|f(x)|\,dx\ge\dfrac m2$。$f(0)f(1)\ge0\Rightarrow$ 不妨设 $f(0),f(1)\ge0$。若 $\exists x_0\in[0,1]$，s.t. $f'(x_0)=0$，则 $m=0$，显然成立。若不存在，不妨设 $\forall x\in[0,1]$，$f'(x)>0\Rightarrow m=\min f'(x)$。则

   $$
   f(x)\ge f(0)+\int_0^xf'(t)\,dt\ge f(0)+mx,\qquad
   \int_0^1|f(x)|\,dx\ge\int_0^1mx\,dx=\left.m\cdot\frac{x^2}2\right|_0^1=\frac m2.
   $$

   $\therefore$ 得证。
