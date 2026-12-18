---
title: "2023 年春季学期数学分析 B2 期末试卷及参考解答"
---

# 2023 年春季学期数学分析 B2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2023-spring-final) / [答案](/math/mathematical-analysis-b2/2023-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2023-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2023-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2023-spring-final/2023-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2023-spring-final.pdf)

</div>

1. （共30分，每小题10分）

   - (1) 计算 $I=\displaystyle\int_L\frac12y^2\,\mathrm{d} x+xy\,\mathrm{d} y$，其中 $L$ 为 $y=\sqrt{2x-x^2}$（$0\le x\le1$），方向为 $x$ 增加的方向。

     **【解答】** 令 $P=\frac12y^2$，$Q=xy$；则 $P,Q$ 在 $\mathbb R^2$ 上有一阶连续偏导数；且 $\dfrac{\partial Q}{\partial x}-\dfrac{\partial P}{\partial y}=0$。设 $L$ 与有向直线段 $\overrightarrow{AB},\overrightarrow{BO}$ 所围成的区域为 $D$，其中 $A(1,1)$，$B(1,0)$，$O(0,0)$。由格林公式：

     $$
     I=\int_L\frac12y^2\,\mathrm{d} x+xy\,\mathrm{d} y=0+\int_0^1y\,\mathrm{d} y=\frac12.
     $$

   - (2) 求曲面积分 $I=\displaystyle\iint_\Sigma4xz\,\mathrm{d} y\,\mathrm{d} z-2yz\,\mathrm{d} z\,\mathrm{d} x+(1-z^2)\,\mathrm{d} x\,\mathrm{d} y$，其中 $\Sigma$ 是由曲线（原文如此）$z=x^2+y^2$（$0\le z\le2$），方向取下侧。

     **【解答】** 补平面 $\Sigma_1$：$z=2$（$x^2+y^2\le2$）取上侧，由高斯公式得：

     $$
     \begin{aligned}
     I&=\left(\iint_{\Sigma+\Sigma_1}-\iint_{\Sigma_1}\right)4xz\,\mathrm{d} y\,\mathrm{d} z-2yz\,\mathrm{d} z\,\mathrm{d} x+(1-z^2)\,\mathrm{d} x\,\mathrm{d} y\\
     &=\iiint_\Omega0\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z+\iint_D3\,\mathrm{d} x\,\mathrm{d} y=3\iint_D\,\mathrm{d} x\,\mathrm{d} y=6\pi.
     \end{aligned}
     $$

   - (3) 求极限：$\displaystyle\lim_{n\to\infty}\int_0^{+\infty}e^{-x^n}\,\mathrm{d} x$。

     **【解答】** $\displaystyle\int_0^{+\infty}e^{-x^n}\,\mathrm{d} x=\frac1n\int_0^{+\infty}t^{\frac1n-1}e^{-t}\,\mathrm{d} t=\frac1n\Gamma\left(\frac1n\right)=\Gamma\left(\frac1n+1\right)$。故：

     $$
     \lim_{n\to\infty}\int_0^{+\infty}e^{-x^n}\,\mathrm{d} x=\lim_{n\to\infty}\Gamma\left(\frac1n+1\right)=\Gamma(1)=1.
     $$

2. （10分）求幂级数 $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}2^{2n} }{2n-1}x^{2n}$ 的收敛域及和函数。

   **【解答】** 令 $u_n=\dfrac{(-1)^{n-1}2^{2n} }{2n-1}x^{2n}=\dfrac{(-1)^{n-1} }{2n-1}(2x)^{2n}=\dfrac{(-1)^{n-1} }{2n-1}t^{2n}$（$t=2x$）。即：

   $$
   \lim_{n\to\infty}\frac{|u_{n+1}|}{|u_n|}=\lim_{n\to\infty}\frac{2n-1}{2n+1}t^2=(2x)^2<1.
   $$

   收敛区间为 $\left(-\frac12,\frac12\right)$；当 $x=\pm\frac12$ 时，由莱布尼兹判别法知，级数都收敛，故收敛域为 $\left[-\frac12,\frac12\right]$。

   令 $S(t)=\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1} }{2n-1}t^{2n}=t\sum_{n=1}^{\infty}\frac{(-1)^{n-1} }{2n-1}t^{2n-1}=tS_1(t)$，所以：

   $$
   S_1(t)=\sum_{n=1}^{\infty}\frac{(-1)^{n-1} }{2n-1}t^{2n-1},
   $$

   $$
   S'_1(t)=\sum_{n=1}^{\infty}(-1)^{n-1}t^{2n-2}=\sum_{n=1}^{\infty}(-t^2)^{n-1}=\frac1{1+t^2},\quad t\in(-1,1).
   $$

   所以当 $t\in(-1,1)$ 时，有 $S_1(t)=\displaystyle\int_0^t\frac{\,\mathrm{d} x}{1+x^2}=\arctan t$。由幂级数和函数的连续性可知，$S_1(t)$ 在 $t=-1,1$ 处右左连续。所以 $S(t)=t\arctan t$，$t\in[-1,1]$。故原级数为

   $$
   \sum_{n=1}^{\infty}\frac{(-1)^{n-1}2^{2n} }{2n-1}x^{2n}=2x\arctan2x,\quad x\in\left[-\tfrac12,\tfrac12\right].
   $$

3. （20分）设 $f(x)$ 是以 $2\pi$ 为周期的函数，且 $f(x)=\begin{cases}\pi-x,&0\le x\le\pi,\\\pi+x,&-\pi\le x<0.\end{cases}$
   求 $f(x)$ 的傅里叶级数，并计算 $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1} }{(2n-1)^3}$ 和 $\displaystyle\sum_{n=1}^{\infty}\frac1{(2n-1)^4}$ 的值。

   **【解答】** $f(x)$ 为偶函数，所以 $b_n=0$（$n=1,2,\ldots$）。而

   $$
   \begin{aligned}
   a_n&=\frac2\pi\int_0^\pi f(x)\cos nx\,\mathrm{d} x=\frac2\pi\int_0^\pi(\pi-x)\cos nx\,\mathrm{d} x
   =\frac2{n\pi}\int_0^\pi(\pi-x)\,\mathrm{d}(\sin nx)\\
   &=\left.\frac2{n\pi}(\pi-x)\sin nx\right|_0^\pi+\frac2{n\pi}\int_0^\pi\sin nx\,\mathrm{d} x
   =-\left.\frac2{n^2\pi}\cos nx\right|_0^\pi\\
   &=-\frac2{n^2\pi}\bigl((-1)^n-1\bigr)=\frac2{n^2\pi}\bigl(1-(-1)^n\bigr)
   =\begin{cases}\dfrac4{n^2\pi},&n\text{ 为奇数},\\[1ex]0,&n\text{ 为偶数}.\end{cases}
   \end{aligned}
   $$

   而 $a_0=\dfrac2\pi\displaystyle\int_0^\pi f(x)\,\mathrm{d} x=\frac2\pi\int_0^\pi(\pi-x)\,\mathrm{d} x=\frac2\pi\left(\pi^2-\frac12\pi^2\right)=\pi$。由于函数 $f(x)$ 是连续函数，所以

   $$
   f(x)=\frac\pi2+\frac4\pi\sum_{n=1}^{\infty}\frac1{(2n-1)^2}\cos(2n-1)x,\quad x\in(-\infty,+\infty).
   $$

   在 $\left[0,\frac\pi2\right]$ 上积分：

   $$
   \int_0^{\pi/2}(\pi-x)\,\mathrm{d} x=\frac{\pi^2}4+\left.\frac4\pi\sum_{n=1}^{\infty}\frac1{(2n-1)^3}\sin(2n-1)x\right|_0^{\pi/2},
   $$

   $$
   \frac{3\pi^2}8-\frac{\pi^2}4=\frac4\pi\sum_{n=1}^{\infty}\frac{(-1)^{n-1} }{(2n-1)^3}.
   $$

   所以 $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1} }{(2n-1)^3}=\frac{\pi^3}{32}$。再由巴塞瓦尔等式：有

   $$
   \frac1\pi\int_{-\pi}^{\pi}f^2(x)\,\mathrm{d} x=\frac{\pi^2}2+\frac{16}{\pi^2}\sum_{n=1}^{\infty}\frac1{(2n-1)^4},
   $$

   得

   $$
   \frac{16}{\pi^2}\sum_{n=1}^{\infty}\frac1{(2n-1)^4}=\frac2\pi\int_0^\pi(\pi-x)^2\,\mathrm{d} x-\frac{\pi^2}2.
   $$

   其中 $\displaystyle\int_0^\pi(\pi-x)^2\,\mathrm{d} x=\int_0^\pi(\pi^2-2\pi x+x^2)\,\mathrm{d} x=\frac13\pi^3$。故 $\displaystyle\sum_{n=1}^{\infty}\frac1{(2n-1)^4}=\frac{\pi^4}{96}$。

4. （10分）利用 Dirichlet 积分 $\displaystyle\int_0^{+\infty}\frac{\sin x}x\,\mathrm{d} x=\frac\pi2$ 来计算 $\displaystyle\int_0^{+\infty}\frac{\sin(ax)\sin(bx)}{x^2}\,\mathrm{d} x$，其中 $0<a<b$。

   **【解答】** 令 $f(t)=\displaystyle\int_0^{+\infty}\frac{\sin(tx)\sin(bx)}{x^2}\,\mathrm{d} x$（$0\le t<b$），则 $f'(t)=\displaystyle\int_0^{+\infty}\frac{\cos(tx)\sin(bx)}x\,\mathrm{d} x$（$0\le t<b$）。因为对 $t\in[0,\tau]$，$a<\tau<b$，则：

   $$
   \frac\partial{\partial t}\left(\frac{\sin(tx)\sin(bx)}{x^2}\right)=\frac{\cos(tx)\sin(bx)}x=\frac12\left(\frac{\sin(t+b)x}x+\frac{\sin(b-t)x}x\right).
   $$

   由 Dirichlet 判别法，有 $\left|\displaystyle\int_0^y\sin(t+b)x\,\mathrm{d} x\right|\le\dfrac2{t+b}\le\dfrac2b$，和 $\left|\displaystyle\int_0^y\sin(b-t)x\,\mathrm{d} x\right|\le\dfrac2{b-t}\le\dfrac2{b-\tau}$，且 $\dfrac1x$ 单调趋于 $0$。故推出 $\displaystyle\int_0^{+\infty}\frac12\left(\frac{\sin(t+b)x}x+\frac{\sin(b-t)x}x\right)\,\mathrm{d} x$ 在 $t\in[0,\tau]$ 一致收敛，积分求导可换顺序。即

   $$
   f'(t)=\frac12\int_0^{+\infty}\left(\frac{\sin(t+b)x}x+\frac{\sin(b-t)x}x\right)\,\mathrm{d} x=\frac12\left(\frac\pi2+\frac\pi2\right)=\frac\pi2.
   $$

   且 $f(0)=\displaystyle\int_0^{+\infty}0\,\mathrm{d} x=0$。得 $f(a)=\dfrac{\pi a}2$。

5. （10分）已知函数级数 $f(x)=\displaystyle\sum_{n=1}^{\infty}\frac{\sin(nx)}{n^x}$；
   (1) 证明：函数 $f(x)$ 在 $(0,+\infty)$ 非一致收敛；
   (2) 证明：函数 $f(x)$ 在 $(0,+\infty)$ 连续。

   **【解答】** 证明 (1)：$\lim\limits_{n\to\infty}n^{1/n}=1\Rightarrow\exists\varepsilon_0=\dfrac{\sin1}2>0$，$\exists N$，$\forall n\ge N$，$\exists x_0=\dfrac1n$。有：

   $$
   \left|\sum_{k=n}^nu_k(x_0)\right|=u_n(x_0)=\frac{\sin1}{n^{1/n} }\ge\frac{\sin1}2.
   $$

   由柯西准则可知函数 $f(x)$ 在 $(0,+\infty)$ 非一致收敛。

   证明 (2)：当 $x\ge\pi$ 时，由 $\left|\dfrac{\sin(nx)}{n^x}\right|\le\dfrac1{n^x}\le\dfrac1{n^\pi}$，由 M 判别法可知，函数 $f(x)$ 在 $[\pi,+\infty)$ 一致收敛，故连续。对 $0<\delta<\pi$，当 $\delta<x<\pi$ 时，由和差化积可知：

   $$
   \left|\sum_{k=1}^n\sin(kx)\right|\le\frac2{\sin\frac x2}\le\frac2{\sin\frac\delta2}.
   $$

   且 $\dfrac1{n^x}\le\dfrac1{n^\delta}\to0$，$n\to\infty$。由狄利克雷判别法，函数 $f(x)$ 在 $[\delta,\pi]$ 上一致收敛，在 $[\delta,\pi]$ 上连续。由于 $\delta>0$ 的任意性可知，函数 $f(x)$ 在 $(0,\pi]$ 上连续。综上所述，函数 $f(x)$ 在 $(0,+\infty)$ 上连续。

6. （10分）设 $\varphi(t)=\displaystyle\int_0^{+\infty}\frac{\ln(1+tx)}{x(x+1)}\,\mathrm{d} x$（$t\ge0$）。
   (1) 证明：$\varphi(t)$ 在 $(0,+\infty)$ 上有连续的导函数；
   (2) 计算 $\varphi(1)$ 的值。

   **【解答】** 证明 (1)：$\dfrac{\partial f}{\partial t}=\dfrac1{(x+1)(1+tx)}$（$t>0$），对于 $[\alpha,\beta]\subset(0,+\infty)$，有：$0<\dfrac{\partial f}{\partial t}\le\dfrac1{(x+1)(1+\alpha x)}$（$t\in[\alpha,\beta]$）。因为 $\displaystyle\int_0^{+\infty}\frac{\,\mathrm{d} x}{(x+1)(1+\alpha x)}$ 收敛，所以 $\displaystyle\int_0^{+\infty}\frac{\partial f}{\partial t}\,\mathrm{d} x$ 关于 $t$ 在 $[\alpha,\beta]$ 上一致收敛。于是 $\varphi(t)$ 在 $(0,+\infty)$ 上可导，且 $\varphi'(t)=\displaystyle\int_0^{+\infty}\frac{\,\mathrm{d} x}{(x+1)(1+tx)}$。

   当 $t>0$，$t\ne1$ 时，$\displaystyle\int_0^{+\infty}\frac{\,\mathrm{d} x}{(x+1)(1+tx)}=\frac{\ln t}{t-1}$ (*)，即 $\varphi'(t)=\dfrac{\ln t}{t-1}$。当 $t=1$ 时，$\varphi'(1)=\displaystyle\int_0^{+\infty}\frac{\,\mathrm{d} x}{(1+x)^2}=1$。注意到 $\lim\limits_{t\to1}\dfrac{\ln t}{t-1}=1$；故 $\varphi'(t)$ 在 $(0,+\infty)$ 上连续。

   证明 (2)：由 (*) 式：

   $$
   \begin{aligned}
   \varphi(1)&=\int_0^1\frac{\ln t}{t-1}\,\mathrm{d} t=-\int_0^1\frac{\ln(1-x)}x\,\mathrm{d} x
   =\int_0^1\left(\sum_{n=1}^{\infty}\frac{x^{n-1} }n\right)\,\mathrm{d} x
   =\sum_{n=1}^{\infty}\frac1{n^2}=\frac{\pi^2}6.
   \end{aligned}
   $$

   整理注：解析原文中 $\varphi$ 多处误作 $\psi$；“$0<\frac{\partial f}{\partial t}\le\cdots$”误作等号；控制积分下限误作 $\alpha$；(*) 式积分上限误作 $A$。以上已按上下文改正。

7. （10分）设 $D$ 是由简单光滑闭曲线 $L$ 围成的区域，$f(x,y)$ 在 $D$ 上具有连续的偏导数。记 $d=\max\limits_{(x,y)\in D}\sqrt{x^2+y^2}$。

   - (1) 证明：$\displaystyle\iint_Df(x,y)\,\mathrm{d} x\,\mathrm{d} y=\int_Lxf(x,y)\,\mathrm{d} y-\iint_Dx\frac{\partial f}{\partial x}\,\mathrm{d} x\,\mathrm{d} y$。

     **【解答】** 由格林公式可知 $\displaystyle\int_Lxf\,\mathrm{d} y=\iint_D\left(x\frac{\partial f}{\partial x}+f\right)\,\mathrm{d} x\,\mathrm{d} y$，即证出：$\displaystyle\iint_Df(x,y)\,\mathrm{d} x\,\mathrm{d} y=\int_Lxf\,\mathrm{d} y-\iint_Dx\frac{\partial f}{\partial x}\,\mathrm{d} x\,\mathrm{d} y$。

   - (2) $\forall(x,y)\in L$，$f(x,y)=0$，证：$\displaystyle\iint_Df^2(x,y)\,\mathrm{d}\sigma\le d^2\iint_D\left(\left(\frac{\partial f}{\partial x}\right)^2+\left(\frac{\partial f}{\partial y}\right)^2\right)\,\mathrm{d}\sigma$。

     **【解答】** 由 (1) 的思路，得：

     $$
     \int_Lxf^2\,\mathrm{d} y=\iint_D\left(2xf\frac{\partial f}{\partial x}+f^2\right)\,\mathrm{d} x\,\mathrm{d} y,
     $$

     以及：

     $$
     \int_Lyf^2\,\mathrm{d} x=-\iint_D\left(2yf\frac{\partial f}{\partial y}+f^2\right)\,\mathrm{d} x\,\mathrm{d} y.
     $$

     又由于 $\forall(x,y)\in L$，$f(x,y)=0\Rightarrow\displaystyle\int_Lxf^2\,\mathrm{d} y=\int_Lyf^2\,\mathrm{d} x=0$。可得：

     $$
     \iint_D\left(2xf\frac{\partial f}{\partial x}+f^2\right)\,\mathrm{d} x\,\mathrm{d} y=-\iint_D\left(2yf\frac{\partial f}{\partial y}+f^2\right)\,\mathrm{d} x\,\mathrm{d} y.
     $$

     由柯西不等式：

     $$
     \begin{aligned}
     \iint_Df^2\,\mathrm{d}\sigma&\le\iint_D|xff'_x+yff'_y|\,\mathrm{d}\sigma
     \le\iint_D|(x,y)|\,|(f'_x,f'_y)|\,|f|\,\mathrm{d}\sigma\\
     &=\iint_D\sqrt{x^2+y^2}\sqrt{f_x'^2+f_y'^2}\,|f|\,\mathrm{d}\sigma
     \le d\iint_D\sqrt{f_x'^2+f_y'^2}\,|f|\,\mathrm{d}\sigma\\
     &\le d\left(\iint_Df^2\,\mathrm{d} x\,\mathrm{d} y\iint_D(f_x'^2+f_y'^2)\,\mathrm{d} x\,\mathrm{d} y\right)^{1/2}.
     \end{aligned}
     $$

     即 $\left(\displaystyle\iint_Df^2\,\mathrm{d} x\,\mathrm{d} y\right)^{1/2}\le d\left(\displaystyle\iint_D(f_x'^2+f_y'^2)\,\mathrm{d} x\,\mathrm{d} y\right)^{1/2}$。故

     $$
     \iint_Df^2(x,y)\,\mathrm{d}\sigma\le d^2\iint_D\left(\left(\frac{\partial f}{\partial x}\right)^2+\left(\frac{\partial f}{\partial y}\right)^2\right)\,\mathrm{d}\sigma.
     $$
