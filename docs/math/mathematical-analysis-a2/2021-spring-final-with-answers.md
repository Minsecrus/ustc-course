---
title: "2021 年春季学期数学分析 A2 期末试卷及参考解答"
---

# 2021 年春季学期数学分析 A2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2021-spring-final) / [答案](/math/mathematical-analysis-a2/2021-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2021-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（86 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2021-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2021-spring-final/2021-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2021-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2021-spring-final-2.pdf) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2021-spring-final-3.pdf)

</div>

1. （10分）计算二重积分 $\displaystyle\iint_D\frac{2x}{y^2+xy^3}\,\mathrm{d} x\,\mathrm{d} y$，其中 $D$ 为平面曲线 $xy=1,xy=3,y^2=x,y^2=3x$ 所围成的有界闭区域。

   **【解答】** 令 $u=xy,v=\dfrac{y^2}x$，$\dfrac{\partial u}{\partial x}=y,\dfrac{\partial u}{\partial y}=x,\dfrac{\partial v}{\partial x}=-\dfrac{y^2}{x^2},\dfrac{\partial v}{\partial y}=\dfrac{2y}x$。

   $$
   \begin{vmatrix}u_x&u_y\\v_x&v_y\end{vmatrix}=\frac{3y^2}x=3v.
   $$

   $$
   \frac{2x}{xy^3+y^2}=\frac{2x}{xv(1+xy)}=\frac2{v(1+xy)}=\frac2{(1+u)v}.
   $$

   $$
   \begin{aligned}
   \text{原式}&=\iint_{[1,3]^2}\frac2{(1+u)v}\times\frac1{3v}\,\mathrm{d} u\,\mathrm{d} v
   =\int_1^3\frac2{3v^2}\,\mathrm{d} v\int_1^3\frac1{1+u}\,\mathrm{d} u\\
   &=\frac23\left.\left(-\frac1v\right)\right|_1^3\left.\ln(1+u)\right|_1^3
   =\frac23\times\frac23\times\ln2=\frac49\ln2.
   \end{aligned}
   $$

2. （10分）设函数 $u=u(x,y,z)$ 是由方程 $\dfrac{x^2}{a^2+u}+\dfrac{y^2}{b^2+u}+\dfrac{z^2}{c^2+u}=1$ 所确定的隐函数，其中 $a,b,c$ 是实常数。证明：$|\operatorname{grad}u|^2=2\mathbf r\cdot\operatorname{grad}u$，其中 $\operatorname{grad}u=\left(\dfrac{\partial u}{\partial x},\dfrac{\partial u}{\partial y},\dfrac{\partial u}{\partial z}\right)$，$\mathbf r=(x,y,z)$。

   **【解答】** 记 $\operatorname{grad}=\nabla$。

   $$
   \frac{\partial u}{\partial x}=-\frac{\partial F/\partial x}{\partial F/\partial u}
   =+\frac{\dfrac{2x}{a^2+u} }{\left(\dfrac{x}{a^2+u}\right)^2+\left(\dfrac{y}{b^2+u}\right)^2+\left(\dfrac{z}{c^2+u}\right)^2}.
   $$

   同理

   $$
   \begin{gathered}
   \frac{\partial u}{\partial y}=\frac{\dfrac{2y}{b^2+u} }{\left(\dfrac{x}{a^2+u}\right)^2+\left(\dfrac{y}{b^2+u}\right)^2+\left(\dfrac{z}{c^2+u}\right)^2},\\
   |\nabla u|^2=\frac4{\left(\dfrac{x}{a^2+u}\right)^2+\left(\dfrac{y}{b^2+u}\right)^2+\left(\dfrac{z}{c^2+u}\right)^2}.
   \end{gathered}
   $$

   则 $|\operatorname{grad}u|^2=2\vec r\cdot\operatorname{grad}u$。

3. （20分）设 $L$ 是起点为原点、终点为 $(a,b,c)$（$a>0,b>0,c>0$）的有向直线段，且 $(a,b,c)$ 是椭球面 $x^2+\dfrac{y^2}3+\dfrac{z^2}6=1$ 上的点，问 $a,b,c$ 取何值时，第二型曲线积分 $\displaystyle\int_Lyz\,\mathrm{d} x+zx\,\mathrm{d} y+xy\,\mathrm{d} z$ 的值最大，并求出此最大值。

   **【解答】** $L$ 的参数为 $x=t,y=\dfrac bat,z=\dfrac cat$，$t:0\to a$。

   $$
   \begin{aligned}
   \text{原式}&=\int_0^a\left(\frac{bc}{a^2}t^2+\frac ca t^2\times\frac ba+\frac ba t^2\times\frac ca\right)\,\mathrm{d} t\\
   &=\int_0^a\frac{3bc}{a^2}t^2\,\mathrm{d} t=abc.
   \end{aligned}
   $$

   即 $a^2+\dfrac{b^2}3+\dfrac{c^2}6=1$ 时，求 $abc$ 最大值，即求 $a^2(\dfrac b{\sqrt3})^2(\dfrac c{\sqrt6})^2$ 最大。

   $$
   x+y+z=1\ge3\sqrt[3]{xyz},\quad xyz\le\frac1{27},\quad a\frac b{\sqrt3}\frac c{\sqrt6}\le\frac1{3\sqrt3},\quad abc\le\frac{\sqrt6}3.
   $$

   当且仅当 $a=\dfrac b{\sqrt3}=\dfrac c{\sqrt6}=\dfrac1{\sqrt3}$ 时，最大值取到。

4. （20分）设点 $P$ 是椭球面 $S:x^2+y^2+z^2-yz=1$ 上的动点，$S$ 在点 $P$ 处的切平面与坐标平面 $oxy$ 垂直，求点 $P$ 的轨迹 $L$，并计算曲面积分

   $$
   \iint_\Sigma\frac{(x+3)|y-2z|}{\sqrt{4+y^2+z^2-4yz} }\,\mathrm{d}\sigma,
   $$

   其中 $\Sigma$ 是椭球面 $S$ 位于曲线 $L$ 上方的部分。（原卷分子印作 $(x+3)\sqrt{|y-2z|}$，后更正：分子应当没有根号。）

   **【解答】** $F(x,y,z)=x^2+y^2+z^2-yz-1=0$，$F_x=2x,F_y=2y-z,F_z=2z-y$。
   则切平面为

   $$
   (x-x_0,y-y_0,z-z_0)\cdot(2x_0,2y_0-z_0,2z_0-y_0)=0,
   $$

   即 $2x_0(x-x_0)+(2y_0-z_0)(y-y_0)+(2z_0-y_0)(z-z_0)=0$。

   $$
   (0,0,1)\cdot(2x_0,2y_0-z_0,2z_0-y_0)=0.
   $$

   即 $2z_0=y_0$，轨迹为 $y=2z$。
   $\begin{cases}x^2+y^2+z^2-yz=1,\\y=2z\end{cases}$ 为 $L$ 的表达式。

   $$
   \iint_\Sigma\frac{(x+3)|y-2z|}{\sqrt{4+y^2+z^2-4yz} }\,\mathrm{d}\sigma
   =\iint_\Sigma\frac{(x+3)(2z-y)}{\sqrt{4+y^2+z^2-4yz} }\,\mathrm{d}\sigma.
   $$

   且

   $$
   \begin{aligned}
   \sqrt{4x_0^2+(2y_0-z_0)^2+(2z_0-y_0)^2}
   &=\sqrt{4x_0^2+4y_0^2+4z_0^2+y_0^2+z_0^2-8y_0z_0}\\
   &=\sqrt{4+y_0^2+z_0^2-4y_0z_0},
   \end{aligned}
   $$

   即为外法向的长度。

   $$
   \vec n=\frac1{\sqrt{4+y_0^2+z_0^2-4y_0z_0} }(2x_0,2y_0-z_0,2z_0-y_0).
   $$

   则记 $\vec F=(0,0,x+3)$，$\displaystyle\vec F\cdot\vec n=\frac{(x+3)(2z_0-y_0)}{\sqrt{4+y_0^2+z_0^2-4y_0z_0} }$。

   $$
   \text{原式}=\iint_\Sigma\vec F\cdot\vec n\,\mathrm{d}\sigma=\iint_\Sigma(x+3)\,\mathrm{d} x\,\mathrm{d} y.
   $$

   且 $\begin{cases}x^2+y^2+z^2-yz=1,\\y=2z,\end{cases}$，代入得 $x^2+\dfrac34y^2=1$。

   $$
   \text{原式}=3\iint_\Delta\,\mathrm{d} x\,\mathrm{d} y=3\times\pi\times1\times\frac2{\sqrt3}=2\sqrt3\pi.
   $$

5. （10分）计算第二型曲面积分 $\displaystyle\iint_\Sigma4xz\,\mathrm{d} y\,\mathrm{d} z-2yz\,\mathrm{d} z\,\mathrm{d} x+(x^2-z^2)\,\mathrm{d} x\,\mathrm{d} y$，其中 $\Sigma$ 是曲线 $z=e^y,0\le y\le1$ 绕 $z$ 轴旋转生成的旋转曲面，取下侧。

   **【解答】** （原解答注：取外向为正。）

   法一：将现有曲面补成封闭曲面。$\Sigma':\begin{cases}x^2+y^2\le1,\\z=e.\end{cases}$

   $$
   \begin{aligned}
   &\iint_{\Sigma+\Sigma'}4xz\,\mathrm{d} y\,\mathrm{d} z-2yz\,\mathrm{d} z\,\mathrm{d} x+(x^2-z^2)\,\mathrm{d} x\,\mathrm{d} y\\
   &=\iiint_\Omega\left(\frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}+\frac{\partial R}{\partial z}\right)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z=0.
   \end{aligned}
   $$

   且

   $$
   \begin{aligned}
   &\iint_{\Sigma'}4xz\,\mathrm{d} y\,\mathrm{d} z-2yz\,\mathrm{d} z\,\mathrm{d} x+(x^2-z^2)\,\mathrm{d} x\,\mathrm{d} y\\
   &=\iint_{\Sigma'}(x^2-z^2)\,\mathrm{d} x\,\mathrm{d} y=\iint_{\Sigma'}x^2\,\mathrm{d} x\,\mathrm{d} y-e^2\pi.
   \end{aligned}
   $$

   $x=r\cos\theta,y=r\sin\theta,\theta\in[0,2\pi],r\in[0,1]$，$\left|\dfrac{\partial(x,y)}{\partial(r,\theta)}\right|=r$。

   $$
   \iint_{\Sigma'}x^2\,\mathrm{d} x\,\mathrm{d} y=\iint_{[0,1]\times[0,2\pi]}r^2\cos^2\theta\times r\,\mathrm{d} r\,\mathrm{d}\theta=\frac14\pi.
   $$

   则 $\displaystyle\iint_\Sigma4xz\,\mathrm{d} y\,\mathrm{d} z-2yz\,\mathrm{d} z\,\mathrm{d} x+(x^2-z^2)\,\mathrm{d} x\,\mathrm{d} y=(e^2-\frac14)\pi$。

   法二，直接法：曲面的参数形式为 $x=r\cos\theta,y=r\sin\theta,z=e^r$。

   $$
   \begin{array}{lll}
   \dfrac{\partial x}{\partial\theta}=-r\sin\theta,&\dfrac{\partial y}{\partial\theta}=r\cos\theta,&\dfrac{\partial z}{\partial\theta}=0,\\[5pt]
   \dfrac{\partial x}{\partial r}=\cos\theta,&\dfrac{\partial y}{\partial r}=\sin\theta,&\dfrac{\partial z}{\partial r}=e^r.
   \end{array}
   $$

   $r_\theta\times r_r$ 是正向。

   $$
   \begin{aligned}
   \text{原式}&=\iint_{[0,1]\times[0,2\pi]}\left[4re^r\cos\theta\frac{\partial(y,z)}{\partial(\theta,r)}-2re^r\sin\theta\frac{\partial(z,x)}{\partial(\theta,r)}\right.\\
   & \left.+(r^2\cos^2\theta-e^{2r})\frac{\partial(x,y)}{\partial(\theta,r)}\right]\,\mathrm{d} r\,\mathrm{d}\theta\\
   &=\iint_{[0,1]\times[0,2\pi]}[4r^2e^{2r}\cos^2\theta-2r^2e^{2r}\sin^2\theta-r^3\cos^2\theta+re^{2r}]\,\mathrm{d} r\,\mathrm{d}\theta\\
   &=\iint_\Delta[4r^2e^{2r}\cos^2\theta-2r^2e^{2r}+2r^2e^{2r}\cos^2\theta-r^3\cos^2\theta+re^{2r}]\,\mathrm{d} r\,\mathrm{d}\theta\\
   &=\iint_\Delta[6r^2e^{2r}\cos^2\theta-2r^2e^{2r}-r^3\cos^2\theta+re^{2r}]\,\mathrm{d} r\,\mathrm{d}\theta\\
   &=\int_0^1\,\mathrm{d} r\int_0^{2\pi}[6r^2e^{2r}\cos^2\theta-2r^2e^{2r}-r^3\cos^2\theta+re^{2r}]\,\mathrm{d}\theta\\
   &=\int_0^1[6\pi r^2e^{2r}-4\pi r^2e^{2r}-\pi r^3+2\pi re^{2r}]\,\mathrm{d} r\\
   &=\int_0^1[2\pi r^2e^{2r}+2\pi re^{2r}-\pi r^3]\,\mathrm{d} r\\
   &=2\pi\int_0^1(r^2e^{2r}+re^{2r})\,\mathrm{d} r-\frac14\pi.
   \end{aligned}
   $$

   $$
   \begin{aligned}
   \int_0^1re^{2r}\,\mathrm{d} r&=\frac12\int_0^1e^{2r}\,\mathrm{d}(r^2)
   =\frac12\left(\left.e^{2r}r^2\right|_0^1-\int_0^1r^2\,\mathrm{d}(e^{2r})\right)\\
   &=\frac12\left(e^2-2\int_0^1r^2e^{2r}\,\mathrm{d} r\right)
   =\frac12e^2-\int_0^1r^2e^{2r}\,\mathrm{d} r.
   \end{aligned}
   $$

   则原式 $=(e^2-\frac14)\pi$。

6. （10分）计算由三个圆柱体 $x^2+y^2\le a^2,x^2+z^2\le a^2$ 和 $y^2+z^2\le a^2$（$a>0$）交成的几何体的体积。

   **【解答】** $\displaystyle V=\iiint_\Omega1\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z$。

   $$
   V=\iiint_\Omega1\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z=48\iiint_{\substack{x,y,z\ge0\\x\ge y\ge z\\x^2+y^2\le a^2} }1\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z.
   $$

   其中 $y\le\sqrt{a^2-x^2}$ 与 $y\le x$。

   $$
   \begin{aligned}
   V&=48\int_0^a\,\mathrm{d} x\int_0^{\min\{x,\sqrt{a^2-x^2}\} }\,\mathrm{d} y\int_0^y\,\mathrm{d} z\\
   &=48\int_0^{(\sqrt2/2)a}\,\mathrm{d} x\int_0^x\,\mathrm{d} y\int_0^y\,\mathrm{d} z
   +48\int_{(\sqrt2/2)a}^a\,\mathrm{d} x\int_0^{\sqrt{a^2-x^2} }\,\mathrm{d} y\int_0^y\,\mathrm{d} z\\
   &=48\int_0^{(\sqrt2/2)a}\,\mathrm{d} x\int_0^xy\,\mathrm{d} y
   +48\int_{(\sqrt2/2)a}^a\,\mathrm{d} x\int_0^{\sqrt{a^2-x^2} }y\,\mathrm{d} y\\
   &=48\int_0^{(\sqrt2/2)a}\frac12x^2\,\mathrm{d} x+24\int_{(\sqrt2/2)a}^a(a^2-x^2)\,\mathrm{d} x\\
   &=8(2-\sqrt2)a^3.
   \end{aligned}
   $$

7. （10分）设在上半平面 $D=\{(x,y):y>0\}$ 内，函数 $f(x,y)$ 具有连续的一阶偏导数，且对任意的 $t>0$ 都有 $f(tx,ty)=t^{-2}f(x,y)$。证明：对 $D$ 内的任意分段光滑的有向简单闭曲线 $L$，都有

   $$
   \oint_Lyf(x,y)\,\mathrm{d} x-xf(x,y)\,\mathrm{d} y=0.
   $$

   **【解答】** 设 $\Omega$ 是 $L$ 围成的区域，则其闭包仍在上半平面内。先按 $L$ 为正向讨论，反向积分仅改变符号。由 $f(tx,ty)=t^{-2}f(x,y)$，对 $t$ 求导

   $$
   xf_x(tx,ty)+yf_y(tx,ty)=-2t^{-3}f(x,y).
   $$

   代入 $t=1$，$x\dfrac{\partial f}{\partial x}+y\dfrac{\partial f}{\partial y}=-2f(x,y)$。

   $$
   \begin{aligned}
   \oint_Lyf(x,y)\,\mathrm{d} x-xf(x,y)\,\mathrm{d} y
   &\overset{\text{Green公式} }=\iint_\Omega\left[\frac{\partial(-xf(x,y))}{\partial x}-\frac{\partial(yf(x,y))}{\partial y}\right]\,\mathrm{d} x\,\mathrm{d} y\\
   &=\iint_\Omega\left[-f(x,y)-x\frac{\partial f}{\partial x}-f(x,y)-y\frac{\partial f}{\partial y}\right]\,\mathrm{d} x\,\mathrm{d} y\\
   &=\iint_\Omega0\,\mathrm{d} x\,\mathrm{d} y=0,\quad\text{得证。}\quad\square
   \end{aligned}
   $$

8. （10分）设 $f(x)$ 和 $g(x)$ 在 $\mathbf R$ 上，$K(x,y)$ 在 $\mathbf R^2$ 上都是连续的正值函数，且满足

   $$
   \int_0^1f(y)K(x,y)\,\mathrm{d} y=g(x),\qquad\int_0^1g(y)K(x,y)\,\mathrm{d} y=f(x).
   $$

   - (1) 证明：若 $\displaystyle m=\min_{0\le x\le1}\frac{f(x)}{g(x)},\ M=\max_{0\le x\le1}\frac{f(x)}{g(x)}$，则 $mM=1$。

     **【解答】** 

     $$
     \begin{aligned}
     g&=\int_0^1f(y)K(x,y)\,\mathrm{d} y=\int_0^1g(y)\frac fgK(x,y)\,\mathrm{d} y\\
     &\le\int_0^1Mg(y)K(x,y)\,\mathrm{d} y=Mf.
     \end{aligned}
     $$

     即 $M\ge\dfrac gf$ 对 $\forall x$ 成立，$\dfrac fg\ge\dfrac1M$ 对 $\forall x$ 成立，即 $m\ge\dfrac1M,Mm\ge1$。

     $$
     \begin{aligned}
     f&=\int_0^1g(y)K(x,y)\,\mathrm{d} y=\int_0^1f(y)\left(\frac fg\right)^{-1}K(x,y)\,\mathrm{d} y\\
     &\le\frac1m\int_0^1f(y)K(x,y)\,\mathrm{d} y=\frac1mg.
     \end{aligned}
     $$

     $\dfrac fg\le\dfrac1m$ 对 $\forall x$ 成立，即 $M\le\dfrac1m,Mm\le1$。故 $Mm=1$。

   - (2) 证明：当 $0\le x\le1$ 时，$f(x)=g(x)$。

     **【解答】** 令 $h=\dfrac fg$，

     $$
     \begin{cases}\displaystyle\int_0^1g(y)h(y)K(x,y)\,\mathrm{d} y=g(x),\\[5pt]\displaystyle\int_0^1g(y)K(x,y)\,\mathrm{d} y=g(x)h(x).\end{cases}
     $$

     $\displaystyle g\ge m\int_0^1g(y)K(x,y)\,\mathrm{d} y$，则 $\displaystyle Mg(x)\ge\int_0^1g(y)K(x,y)\,\mathrm{d} y=g(x)h(x)$。
     当 $x$ 使得 $h(x)$ 最大时，$Mg(x)=g(x)h(x)$。
     若 $h(y)\not\equiv m$，则 $\displaystyle g>m\int_0^1g(y)K(x,y)\,\mathrm{d} y$，即 $Mg(x)>g(x)h(x)$，矛盾。
     故 $h(y)\equiv m,M=m$，则 $M=m=1$。即 $f=g$，证毕。$\square$
