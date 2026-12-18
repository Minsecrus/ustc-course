---
title: "2026 年春季学期数学分析 A2 期末试卷及参考解答"
---

# 2026 年春季学期数学分析 A2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2026-spring-final) / [答案](/math/mathematical-analysis-a2/2026-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2026-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（160 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2026-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2026-spring-final/2026-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2026-spring-final.pdf)

</div>

### 第1题（20分，每小题10分）

计算累次积分（给出必要的计算步骤）：

- (1) $\displaystyle\int_0^{2\pi}\,\mathrm{d} x\int_x^{2\pi}\frac{x\sin^2y}{y^2}\,\mathrm{d} y$。
- (2) $\displaystyle\int_0^1\,\mathrm{d} x\int_0^x\,\mathrm{d} y\int_0^y e^{(1-z)^3}\,\mathrm{d} z$。

**【解答】** **解。**(1) 记积分区域为 $E=\{(x,y):0\le x\le y\le2\pi\}$。交换积分次序，得

$$
\begin{aligned}I_1&=\int_0^{2\pi}\frac{\sin^2y}{y^2}\left(\int_0^yx\,\mathrm{d} x\right)\,\mathrm{d} y\\
&=\frac12\int_0^{2\pi}\sin^2y\,\mathrm{d} y=\frac12\cdot\pi=\boxed{\frac\pi2}.\end{aligned}
$$

(2) 积分区域为 $E=\{(x,y,z):0\le z\le y\le x\le1\}$。先对 $x,y$ 积分：

$$
\begin{aligned}I_2&=\int_0^1 e^{(1-z)^3}\left(\int_z^1\int_y^1\,\mathrm{d} x\,\mathrm{d} y\right)\,\mathrm{d} z\\
&=\frac12\int_0^1(1-z)^2e^{(1-z)^3}\,\mathrm{d} z.\end{aligned}
$$

令 $u=(1-z)^3$，则 $\,\mathrm{d} u=-3(1-z)^2\,\mathrm{d} z$，从而

$$
I_2=\frac16\int_0^1e^u\,\mathrm{d} u=\boxed{\frac{e-1}6}.
$$

**评论。**交换积分次序正确则得6分，计算结果正确则得4分。另计算错误每处-1分。

### 第2题（15分）

计算二重积分 $\displaystyle\iint_Dr^2\sin\theta\sqrt{1-r^2\cos(2\theta)}\,\mathrm{d} r\,\mathrm{d}\theta$，其中 $(r,\theta)$ 是极坐标，

$$
D=\left\{(r,\theta):0\le r\le\frac1{\cos\theta},\quad0\le\theta\le\frac\pi4\right\}.
$$

**【解答】** **解。**作极坐标到直角坐标的变换 $x=r\cos\theta,y=r\sin\theta$。3分

由 $0\le\theta\le\pi/4$ 及 $r\cos\theta\le1$，区域 $D$ 对应于 $T=\{(x,y):0\le y\le x\le1\}$。3分

又因为 $\,\mathrm{d} x\,\mathrm{d} y=r\,\mathrm{d} r\,\mathrm{d}\theta$，所以

$$
r^2\sin\theta\,\mathrm{d} r\,\mathrm{d}\theta=y\,\mathrm{d} x\,\mathrm{d} y,\qquad1-r^2\cos(2\theta)=1-x^2+y^2.
$$

3分

将重积分化为累次积分，原积分等于

$$
I=\int_0^1\int_0^x y\sqrt{1-x^2+y^2}\,\mathrm{d} y\,\mathrm{d} x=\frac13\int_0^1[1-(1-x^2)^{3/2}]\,\mathrm{d} x.
$$

3分

令 $x=\sin t$，则 $\displaystyle\int_0^1(1-x^2)^{3/2}\,\mathrm{d} x=\int_0^{\pi/2}\cos^4t\,\mathrm{d} t=\frac{3\pi}{16}$。故

$$
I=\boxed{\frac13-\frac\pi{16} }=\boxed{\frac{16-3\pi}{48} }.
$$

3分

**解。（另解）**由三角恒等式 $\cos(2\theta)=\cos^2\theta-\sin^2\theta$，原被积函数中

$$
r^2\cos(2\theta)=(r\cos\theta)^2-(r\sin\theta)^2.
$$

引入三维空间标准球坐标系 $(r,\theta,\varphi)$，设定直角坐标映射关系为：

$$
x=r\sin\theta\cos\varphi,\quad y=r\sin\theta\sin\varphi,\quad z=r\cos\theta,
$$

3分

其三维空间体积元为 $\,\mathrm{d} V=\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z=r^2\sin\theta\,\mathrm{d} r\,\mathrm{d}\theta\,\mathrm{d}\varphi$。由于被积函数与方位角 $\varphi$ 无关，可对方位角 $\varphi\in[0,2\pi]$ 积分，将其转化为三维空间积分：

$$
\begin{aligned}
I&=\frac1{2\pi}\int_0^{2\pi}\,\mathrm{d}\varphi\iint_Dr^2\sin\theta\sqrt{1-(r\cos\theta)^2+(r\sin\theta)^2}\,\mathrm{d} r\,\mathrm{d}\theta\\
&=\frac1{2\pi}\iiint_\Omega\sqrt{1-z^2+x^2+y^2}\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z.
\end{aligned}
$$

3分

由极坐标区域 $D$ 的边界条件，可知三维空间积分区域 $\Omega$ 为：

$$
\Omega=\{(x,y,z):0\le z\le1,\ x^2+y^2\le z^2\}.
$$

3分

对区域 $\Omega$ 采用截面法计算，固定高程 $z\in[0,1]$ 时，水平截面为圆盘 $D_z=\{(x,y):x^2+y^2\le z^2\}$：

$$
I=\frac1{2\pi}\int_0^1\,\mathrm{d} z\iint_{x^2+y^2\le z^2}\sqrt{1-z^2+x^2+y^2}\,\mathrm{d} x\,\mathrm{d} y.
$$

在截面 $D_z$ 上引入平面极坐标 $(\rho,\alpha)$，有 $\,\mathrm{d} x\,\mathrm{d} y=\rho\,\mathrm{d}\rho\,\mathrm{d}\alpha$：

$$
\begin{aligned}
\iint_{x^2+y^2\le z^2}\sqrt{1-z^2+x^2+y^2}\,\mathrm{d} x\,\mathrm{d} y
&=\int_0^{2\pi}\,\mathrm{d}\alpha\int_0^z\rho\sqrt{1-z^2+\rho^2}\,\mathrm{d}\rho\\
&=2\pi\cdot\left[\frac13(1-z^2+\rho^2)^{3/2}\right]_0^z\\
&=\frac{2\pi}3\left(1-(1-z^2)^{3/2}\right).
\end{aligned}
$$

将上述截面积分结果代回得：

$$
I=\int_0^1\frac13\left(1-(1-z^2)^{3/2}\right)\,\mathrm{d} z=\frac13-\frac13\int_0^1(1-z^2)^{3/2}\,\mathrm{d} z.
$$

3分

作三角换元，令 $z=\sin t$，则当 $z$ 由0变至1时，$t$ 由0变至 $\frac\pi2$，且 $\,\mathrm{d} z=\cos t\,\mathrm{d} t$。结合华里士公式（点火公式），可得：

$$
\int_0^1(1-z^2)^{3/2}\,\mathrm{d} z=\int_0^{\pi/2}\cos^4t\,\mathrm{d} t=\frac34\cdot\frac12\cdot\frac\pi2=\frac{3\pi}{16}.
$$

故所求二重积分的值为：$\displaystyle I=\frac13-\frac13\cdot\frac{3\pi}{16}=\frac13-\frac\pi{16}$。3分

**评论。**重积分换元部分，给出映射得3'，被积函数及 Jacobi 行列式计算正确得3'，积分区域变换正确得3'；换元后的累次积分计算办法正确3，最终答案得3'。仅积分区域错误，其他都正确得11分。此外，以 $r=r,x=r\cos\theta$ 为积分变量也可以，其他的换元方法没看到可行的，均给了0分。

### 第3题（15分）

求曲面 $\displaystyle\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}=1$ 和 $\displaystyle\frac{x^2}{a^2}+\frac{y^2}{b^2}=\frac{z^2}{c^2}$（$z\ge0,a,b,c>0$）所围成立体的体积。

**【解答】** **解。**按通常约定，取椭球内部且位于上半锥内部的部分。作线性变换

$$
u=\frac xa,\quad v=\frac yb,\quad w=\frac zc,\quad\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z=abc\,\mathrm{d} u\,\mathrm{d} v\,\mathrm{d} w.
$$

3分

两曲面分别化为 $u^2+v^2+w^2=1,\quad u^2+v^2=w^2,\quad w\ge0$。3分

在 $(u,v,w)$ 空间使用球坐标

$$
u=\rho\sin\varphi\cos\theta,\quad v=\rho\sin\varphi\sin\theta,\quad w=\rho\cos\varphi.
$$

3分

锥内区域满足 $0\le\varphi\le\pi/4$，3分

因此

$$
\begin{aligned}
V&=abc\int_0^{2\pi}\int_0^{\pi/4}\int_0^1\rho^2\sin\varphi\,\mathrm{d}\rho\,\mathrm{d}\varphi\,\mathrm{d}\theta\\
&=abc\cdot2\pi\cdot\left(1-\frac{\sqrt2}2\right)\cdot\frac13=\boxed{\frac{\pi abc}3(2-\sqrt2)}.
\end{aligned}
$$

3分

### 第4题（10分）

求常数 $c$，使向量场

$$
\boldsymbol v=(x^2+5cy+3yz,\;5x+3cxz-2,\;(c+2)xy-4z)
$$

是有势场，并求相应的势函数。

**【解答】** **解。**记

$$
P=x^2+5cy+3yz,\quad Q=5x+3cxz-2,\quad R=(c+2)xy-4z.
$$

在 $\mathbb R^3$ 中向量场为有势场的充要条件是旋度为零，即

$$
P_y=Q_x,\quad P_z=R_x,\quad Q_z=R_y.
$$

4分

逐项计算：$5c+3z=5+3cz,\quad3y=(c+2)y,\quad3cx=(c+2)x$。这些恒等式对所有 $(x,y,z)$ 成立，当且仅当 $\boxed{c=1}$。2分

此时 $P=x^2+5y+3yz$。设势函数为 $\Phi$，由 $\Phi_x=P$ 得

$$
\Phi=\frac{x^3}3+5xy+3xyz+h(y,z).
$$

再由 $\Phi_y=Q=5x+3xz-2$，得到 $h_y=-2$，故 $h(y,z)=-2y+k(z)$。
最后由 $\Phi_z=R=3xy-4z$，得 $k'(z)=-4z$，所以

$$
\boxed{\Phi(x,y,z)=\frac{x^3}3+5xy+3xyz-2y-2z^2+C}.
$$

4分

**评论。**势函数缺少常数的扣一分。

### 第5题（10分）

利用 Green 公式，计算星形线

$$
x=a\cos^3t,\quad y=a\sin^3t,\quad a>0,\quad0\le t\le2\pi
$$

围成的平面图形的面积。

**【解答】** **解。**曲线按 $t$ 增大的方向为逆时针方向。由 Green 公式，面积为

$$
S=\frac12\oint_C(x\,\mathrm{d} y-y\,\mathrm{d} x).
$$

4分

由参数方程 $\,\mathrm{d} x=-3a\cos^2t\sin t\,\mathrm{d} t,\quad\,\mathrm{d} y=3a\sin^2t\cos t\,\mathrm{d} t$，故

$$
x\,\mathrm{d} y-y\,\mathrm{d} x=3a^2(\cos^4t\sin^2t+\sin^4t\cos^2t)\,\mathrm{d} t=3a^2\sin^2t\cos^2t\,\mathrm{d} t.
$$

3分

于是

$$
S=\frac{3a^2}2\int_0^{2\pi}\sin^2t\cos^2t\,\mathrm{d} t=\frac{3a^2}2\cdot\frac\pi4=\boxed{\frac{3\pi a^2}8}.
$$

3分

**解。（另解）**注意到星形线所围区域可用如下方式重新参数化：设

$$
x=r\cos^3t,\quad y=r\sin^3t,\quad0\le r\le a,\quad0\le t\le2\pi.
$$

$$
S=\int_0^{2\pi}\int_0^a\left|\frac{\partial(x,y)}{\partial(r,t)}\right|\,\mathrm{d} r\,\mathrm{d} t.
$$

4分

计算 Jacobi 行列式：由

$$
x_r=\cos^3t,\quad x_t=-3r\cos^2t\sin t,\quad y_r=\sin^3t,\quad y_t=3r\sin^2t\cos t,
$$

得 $\displaystyle\frac{\partial(x,y)}{\partial(r,t)}=3r\sin^2t\cos^2t\ge0$。3分

代入并积分：$\displaystyle S=\int_0^{2\pi}\int_0^a3r\sin^2t\cos^2t\,\mathrm{d} r\,\mathrm{d} t=\boxed{\frac{3\pi a^2}8}$。3分

### 第6题（10分）

设 $f$ 是单变量连续函数，计算 $n$ 重累次积分

$$
\int_0^1\,\mathrm{d} x_1\int_0^{x_1}\,\mathrm{d} x_2\cdots\int_0^{x_{n-1} }f(x_n)\,\mathrm{d} x_n.
$$

**【解答】** **解。**积分区域为 $0\le x_n\le x_{n-1}\le\cdots\le x_2\le x_1\le1$。固定 $x_n=t$。其余变量组成的 $(n-1)$ 维单纯形为 $t\le x_{n-1}\le\cdots\le x_1\le1$，体积等于 $\dfrac{(1-t)^{n-1} }{(n-1)!}$。因此交换积分次序后得到

$$
\boxed{\int_0^1\,\mathrm{d} x_1\int_0^{x_1}\,\mathrm{d} x_2\cdots\int_0^{x_{n-1} }f(x_n)\,\mathrm{d} x_n=\frac1{(n-1)!}\int_0^1(1-t)^{n-1}f(t)\,\mathrm{d} t}.
$$

**解。（另解）**最内层开始逐个交换积分次序，逐步积分掉 $x_{n-1},x_{n-2},\ldots,x_1$

$$
\begin{aligned}
\text{原式}&=\int_0^1\,\mathrm{d} x_1\cdots\int_0^{x_{n-2} }\,\mathrm{d} x_{n-1}\int_0^{x_{n-1} }f(x_n)\,\mathrm{d} x_n\\
&=\int_0^1\,\mathrm{d} x_1\cdots\int_0^{x_{n-3} }\,\mathrm{d} x_{n-2}\int_0^{x_{n-2} }(x_{n-2}-x_n)f(x_n)\,\mathrm{d} x_n\\
&=\int_0^1\,\mathrm{d} x_1\cdots\int_0^{x_{n-4} }\,\mathrm{d} x_{n-3}\int_0^{x_{n-3} }\frac{(x_{n-3}-x_n)^2}{2!}f(x_n)\,\mathrm{d} x_n\\
&\quad\vdots\\
&=\int_0^1\frac{(1-x_n)^{n-1} }{(n-1)!}f(x_n)\,\mathrm{d} x_n=\frac1{(n-1)!}\int_0^1(1-t)^{n-1}f(t)\,\mathrm{d} t.
\end{aligned}
$$

**解。（另解）**数学归纳法。

**评论。**本题明确声明“交换积分次序：$(x_1,x_2,\ldots,x_n)\to(x_n,x_1,\ldots,x_{n-1})$”的得6分（仅给出积分区域得3分），单纯形体积计算正确则得3分，结论1分。用数学归纳法但结论错误的，视结论相关程度得0分或5分。

### 第7题（10分）

设函数 $f(x,y,z)$ 在区域 $\Omega=\{(x,y,z):x^2+y^2+z^2\le1\}$ 上具有连续的二阶偏导数，且满足

$$
\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}+\frac{\partial^2f}{\partial z^2}=\sqrt{x^2+y^2+z^2}.
$$

计算 $\displaystyle\iiint_\Omega\left(x\frac{\partial f}{\partial x}+y\frac{\partial f}{\partial y}+z\frac{\partial f}{\partial z}\right)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z$。

**【解答】** **解。**记 $\rho=\sqrt{x^2+y^2+z^2},\quad\boldsymbol X=(x,y,z)$，并设所求积分为 $I$。由散度定理，且在单位球面 $\partial\Omega$ 上 $\boldsymbol X\cdot\boldsymbol n=1$，有

$$
\begin{aligned}
I&=\iiint_\Omega\boldsymbol X\cdot\nabla f\,\mathrm{d} V
=\iiint_\Omega[\nabla\cdot(f\boldsymbol X)-3f]\,\mathrm{d} V\\
&=\iint_{\partial\Omega}f\,\mathrm{d} S-3\iiint_\Omega f\,\mathrm{d} V.
\end{aligned}
$$

4分

若能找到函数 $\psi$ 满足 $\Delta\psi=-3,\quad\left.\psi\right|_{\partial\Omega}=0,\quad\left.\dfrac{\partial\psi}{\partial n}\right|_{\partial\Omega}=-1$。由 Green 第二恒等式，

$$
\iiint_\Omega(\psi\Delta f-f\Delta\psi)\,\mathrm{d} V=\iint_{\partial\Omega}\left(\psi\frac{\partial f}{\partial n}-f\frac{\partial\psi}{\partial n}\right)\,\mathrm{d} S=\iint_{\partial\Omega}f\,\mathrm{d} S.
$$

经移项变形后即可得到 $\displaystyle I=\iiint_\Omega\psi\Delta f\,\mathrm{d} V$。虽然这是一个超定方程，但容易验证 $\psi=\dfrac{1-\rho^2}2$ 满足题意。3分

因此 $\displaystyle I=\iiint_\Omega\psi\Delta f\,\mathrm{d} V=\frac12\iiint_\Omega(1-\rho^2)\rho\,\mathrm{d} V$。使用球坐标，得到

$$
I=2\pi\int_0^1(1-\rho^2)\rho^3\,\mathrm{d}\rho=2\pi\left(\frac14-\frac16\right)=\boxed{\frac\pi6}.
$$

3分

**解。（另解）**设 $r=\sqrt{x^2+y^2+z^2}$，位置矢量记为 $\boldsymbol r=(x,y,z)$。由方程 $\Delta f=r$ 的径向对称性，可先构造一径向特解 $f_0(r)$。

拉普拉斯算子的球坐标分解为 $\Delta=\dfrac1{r^2}\partial_r(r^2\partial_r)+\dfrac1{r^2}\Delta_{\mathbb S^2}$。对于径向特解，$\Delta_{\mathbb S^2}f_0=0$。于是 $\dfrac1{r^2}(r^2f'_0(r))'=r$ 连续积分即得 $f_0(r)=\dfrac1{12}r^3$。4分

令 $f(x,y,z)=\dfrac1{12}r^3+u(x,y,z)$，代入原方程可知 $\Delta u=0$，即 $u(x,y,z)$ 为区域 $\Omega$ 内的调和函数。

将 $f$ 分解后代入待求积分 $I$，利用欧拉齐次函数定理（对 $f_0=r^3/12$ 可得 $\boldsymbol r\cdot\nabla f_0=3f_0$）、高斯散度定理以及在单位球面 $\partial\Omega$ 上外法向单位矢量 $\boldsymbol n=\boldsymbol r$（此时 $\boldsymbol r\cdot\boldsymbol n=r^2=1$），得：

$$
\begin{aligned}
I&=\iiint_\Omega\boldsymbol r\cdot\nabla f\,\mathrm{d} V
=\iiint_\Omega\boldsymbol r\cdot\nabla\left(\frac1{12}r^3\right)\,\mathrm{d} V+\iiint_\Omega\boldsymbol r\cdot\nabla u\,\mathrm{d} V\\
&=\iiint_\Omega3\cdot\frac1{12}r^3\,\mathrm{d} V+\iiint_\Omega[\nabla\cdot(u\boldsymbol r)-u(\nabla\cdot\boldsymbol r)]\,\mathrm{d} V\\
&=4\pi\int_0^1\frac14r^5\,\mathrm{d} r+\left[\iint_{\partial\Omega}u(\boldsymbol r\cdot\boldsymbol n)\,\mathrm{d} S-3\iiint_\Omega u\,\mathrm{d} V\right]\\
&=\frac\pi6+\left[\iint_{\partial\Omega}u\,\mathrm{d} S-3\iiint_\Omega u\,\mathrm{d} V\right].
\end{aligned}
$$

3分

由于 $u(x,y,z)$ 为 $\Omega$ 内的调和函数，根据调和函数的球面平均值公式与体积分平均值公式，有

$$
\iint_{\partial\Omega}u\,\mathrm{d} S=4\pi u(0,0,0),\qquad\iiint_\Omega u\,\mathrm{d} V=\dfrac{4\pi}3u(0,0,0).
$$

代入上式后调和函数部分恰好完全消去：

$$
I=\frac\pi6+\left[4\pi u(0,0,0)-3\cdot\frac{4\pi}3u(0,0,0)\right]=\frac\pi6+0=\frac\pi6.
$$

故所求三重积分的值为 $\dfrac\pi6$。3分

**解。（另解）**采用球坐标变换 $(r,\theta,\phi)$ 计算该空间积分。对于具有连续二阶偏导数的函数 $f(x,y,z)$，其 Laplace 算子 $\Delta f=\dfrac{\partial^2f}{\partial x^2}+\dfrac{\partial^2f}{\partial y^2}+\dfrac{\partial^2f}{\partial z^2}$ 可进行径向-角向分解，写为

$$
\Delta f=\frac1{r^2}\frac\partial{\partial r}\left(r^2\frac{\partial f}{\partial r}\right)+\frac1{r^2}\Delta_{\mathbb S^2}f=r,
$$

其中 $\Delta_{\mathbb S^2}f$ 为单位球面 $\mathbb S^2$ 上的 Laplace-Beltrami 算子。

由于角向算子 $\Delta_{\mathbb S^2}f$ 本质上对应于球面切空间上切向梯度场 $\nabla_{\mathbb S^2}f$ 的散度，由无边界封闭曲面上的散度定理可知，其在单位球面上的角向积分恒等于零，即 $\displaystyle\iint_{\mathbb S^2}\Delta_{\mathbb S^2}f\,\mathrm{d} S=0$。

记 $F(r)=\iint_{\mathbb S^2}f(r,\theta,\phi)\,\mathrm{d} S$ 为函数的角向积分（以单位球面的面积元计），对微分方程 $\Delta f=r$ 两边同时进行角向积分，并在等式左侧利用偏导数与积分交换次序，可得

$$
\frac1{r^2}\frac{\,\mathrm{d} }{\,\mathrm{d} r}\left(r^2\frac{\,\mathrm{d} F}{\,\mathrm{d} r}\right)=\iint_{\mathbb S^2}r\,\mathrm{d} S=4\pi r.
$$

将上述等式两边同乘以 $r^2$ 并在区间 $[0,r]$ 上积分，由二阶偏导数连续性可知偏导数在球心处有界，因而得 $r^2\dfrac{\,\mathrm{d} F}{\,\mathrm{d} r}=\pi r^4$，化简即有 $\displaystyle\iint_{\mathbb S^2}\frac{\partial f}{\partial r}\,\mathrm{d} S=\frac{\,\mathrm{d} F}{\,\mathrm{d} r}=\pi r^2$。

注意到待求积分中的被积函数利用复合函数求导法则可化为径向导数，即 $x\dfrac{\partial f}{\partial x}+y\dfrac{\partial f}{\partial y}+z\dfrac{\partial f}{\partial z}=r\dfrac{\partial f}{\partial r}$，球坐标系下的体积元素为 $\,\mathrm{d} V=r^2\,\mathrm{d} r\,\mathrm{d} S$，故原三重积分可利用累次积分转化为

$$
\iiint_\Omega\left(x\frac{\partial f}{\partial x}+y\frac{\partial f}{\partial y}+z\frac{\partial f}{\partial z}\right)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z=\int_0^1r^3\left(\iint_{\mathbb S^2}\frac{\partial f}{\partial r}\,\mathrm{d} S\right)\,\mathrm{d} r.
$$

将前述求得的球面积分表达式代入，即得最终结果为 $\displaystyle\int_0^1r^3(\pi r^2)\,\mathrm{d} r=\pi\int_0^1r^5\,\mathrm{d} r=\frac\pi6$。

**评论。**我们熟知 Dirichlet 边值问题

$$
\begin{cases}\Delta u=f,&x\in\Omega,\\u=g,&x\in\partial\Omega,\end{cases}
$$

其对任意连续边界数据 $g$ 存在古典解，等价于 $\Omega$ 的所有边界点均满足 Wiener 电容准则；Neumann 边值问题

$$
\begin{cases}\Delta u=f,&x\in\Omega,\\\dfrac{\partial u}{\partial n}=g,&x\in\partial\Omega,\end{cases}
$$

在 $\Omega$ 为有界连通区域且边界足够光滑时，其解存在的充分必要条件是满足相容性条件 $\int_\Omega f=\int_{\partial\Omega}g$。那么超定问题

$$
\begin{cases}\Delta u=f,&x\in\Omega,\\u=g,&x\in\partial\Omega,\\\dfrac{\partial u}{\partial n}=h,&x\in\partial\Omega,\end{cases}
$$

的解不一定存在。但是，对特殊的问题

$$
\begin{cases}\Delta u=-1,&x\in\Omega,\\u=0,&x\in\partial\Omega,\\\dfrac{\partial u}{\partial n}=c\text{（常数）},&x\in\partial\Omega,\end{cases}
$$

Serrin(1971) 证明了：若该方程存在解，则 $\Omega$ 必然是一个球，且解必然关于球心为径向解。其证明使用了移动平面法。Gidas-Ni-Nirenberg(1979) 研究了半线性椭圆方程正解的对称性，所得结论依赖于方程和边界条件等假设。对于 Serrin 问题的更多信息，可以参考张翼老师的https://zhuanlan.zhihu.com/p/2050467438538633920{专栏}。

**评论。**给出思路而未做具体计算的，得4分。

### 第8题（10分）

设 $f(x,y)$ 在矩形 $D=[0,1]\times[0,1]$ 上黎曼可积，且 $0\le f(x,y)\le1$。

- (1) 证明：存在矩形 $D$ 上只取值为0和1的分块（块数有限）函数 $g(x,y)$（即 $g^{-1}(0)$ 是有限块矩形的并集，$g^{-1}(1)$ 也是有限块矩形的并集），使得

  $$
  \iint_Df(x,y)\,\mathrm{d} x\,\mathrm{d} y=\iint_Dg(x,y)\,\mathrm{d} x\,\mathrm{d} y.
  $$

- (2) 证明：对任意 $\varepsilon>0$，存在矩形 $D$ 上只取值为0和1的分块（块数有限）函数 $g(x,y)$，使得对任意 $0\le\alpha\le\beta\le1$，令 $D'=[\alpha,\beta]\times[\alpha,\beta]$，都有

  $$
  \left|\iint_{D'}[f(x,y)-g(x,y)]\,\mathrm{d} x\,\mathrm{d} y\right|<\varepsilon.
  $$

**【解答】** **解。**网格边界上的函数值按相邻块的固定半开分区规则指定，不影响黎曼积分。下文中的矩形块可按半开矩形理解，以避免边界重复。

(1) 令 $\displaystyle m=\iint_Df(x,y)\,\mathrm{d} x\,\mathrm{d} y$。因为 $0\le f\le1$ 且 $D$ 的面积为1，故 $0\le m\le1$。当 $m=0$ 或 $m=1$ 时取相应常函数；当 $0<m<1$ 时定义

$$
g(x,y)=\begin{cases}1,&0\le x<m,\\0,&m\le x\le1.\end{cases}
$$

则 $g$ 只取0,1两个值，且两个原像均为有限个矩形块的并。并且

$$
\iint_Dg(x,y)\,\mathrm{d} x\,\mathrm{d} y=m=\iint_Df(x,y)\,\mathrm{d} x\,\mathrm{d} y.
$$

(2) 给定 $\varepsilon>0$，取正整数 $N$ 使 $\dfrac4N<\varepsilon,\quad h=\dfrac1N$。用边长为 $h$ 的正方形网格划分 $D$。记

$$
Q_{ij}=[(i-1)h,ih]\times[(j-1)h,jh],\quad1\le i,j\le N,
$$

并令 $\displaystyle m_{ij}=\iint_{Q_{ij} }f(x,y)\,\mathrm{d} x\,\mathrm{d} y$。由 $0\le f\le1$，有 $0\le m_{ij}\le h^2$。置 $\ell_{ij}=\dfrac{m_{ij} }h\in[0,h]$，并在每个 $Q_{ij}$ 内取竖直小矩形

$$
E_{ij}=[(i-1)h,(i-1)h+\ell_{ij}]\times[(j-1)h,jh].
$$

定义 $g=\boldsymbol1_{\bigcup_{i,j}E_{ij} }$。则 $g$ 是只取0,1的有限分块函数，且对每个网格块都有

$$
\iint_{Q_{ij} }g\,\mathrm{d} x\,\mathrm{d} y=h\ell_{ij}=m_{ij}=\iint_{Q_{ij} }f\,\mathrm{d} x\,\mathrm{d} y.
$$

现任取 $D'=[\alpha,\beta]^2$。完全包含于 $D'$ 的网格块上，$f-g$ 的积分为零；完全位于 $D'$ 外的网格块没有贡献。只有与 $\partial D'$ 相交但未完全包含于 $D'$ 的网格块可能有贡献。这些网格块至多位于两列和两行中，故总数不超过 $4N$。又因 $|f-g|\le1$，所以

$$
\left|\iint_{D'}(f-g)\,\mathrm{d} x\,\mathrm{d} y\right|\le4Nh^2=\frac4N<\varepsilon.
$$

该估计对所有 $0\le\alpha\le\beta\le1$ 同时成立。

**解。（另解）**对任意给定的 $\varepsilon>0$，取正整数 $m>\dfrac6\varepsilon$，将 $[0,1]^2$ 均匀分成 $m^2$ 个长宽均为 $\dfrac1m$ 的小矩形。对每个行下标 $j\in\{0,1,\ldots,m-1\}$，我们通过递归方式从左到右构造函数 $g(x,y)$ 的取值：首先在最左侧小矩形 $[0,\frac1m]\times[\frac jm,\frac{j+1}m]$ 上定义 $g(x,y)=0$；接着对 $i=1,2,\ldots,m-1$，若前 $i$ 列积累的函数积分满足

$$
\iint_{[0,i/m]\times[j/m,(j+1)/m]}g(x,y)\,\mathrm{d} x\,\mathrm{d} y\le\iint_{[0,i/m]\times[j/m,(j+1)/m]}f(x,y)\,\mathrm{d} x\,\mathrm{d} y,
$$

则定义 $g(x,y)$ 在第 $i+1$ 个小矩形 $[\frac im,\frac{i+1}m]\times[\frac jm,\frac{j+1}m]$ 上取值为1，否则取值为0。由上述贪心递归构造可得，在每一行中，任意前 $i$ 个小矩形联并区域上的积分误差始终不超过单块小矩形的面积，即对任意 $i\in\{1,2,\ldots,m\}$ 都有

$$
\left|\iint_{[0,i/m]\times[j/m,(j+1)/m]}[f(x,y)-g(x,y)]\,\mathrm{d} x\,\mathrm{d} y\right|\le\frac1{m^2}.
$$

利用积分差分的三角不等式，对于任意水平区间 $[\frac im,\frac{i'}m]$ 对应的区域，积分误差满足

$$
\left|\iint_{[i/m,i'/m]\times[j/m,(j+1)/m]}[f(x,y)-g(x,y)]\,\mathrm{d} x\,\mathrm{d} y\right|\le\frac2{m^2}.
$$

进而将其在任意若干连续行（至多 $m$ 行）上累加，对任意网格端点构成的内部矩形 $I_1=[\frac im,\frac{i'}m]\times[\frac jm,\frac km]$，其积分误差满足

$$
\left|\iint_{I_1}[f(x,y)-g(x,y)]\,\mathrm{d} x\,\mathrm{d} y\right|\le m\times\frac2{m^2}=\frac2m.
$$

现对任意 $0\le\alpha\le\beta\le1$ 以及对应的正方形区域 $D'=[\alpha,\beta]\times[\alpha,\beta]$，选取完全包含于 $D'$ 内部的最大网格矩形记为 $I_1$，并记边界残留区域为 $I_2=D'\setminus I_1$。由于 $D'$ 的四条边界线每条至多与 $m$ 个边长为 $\frac1m$ 的网格小矩形相交，覆盖区域 $I_2$ 的网格小矩形总数不超过 $4m$ 个，因而在区域 $I_2$ 上的积分误差受其面积有界性控制，满足

$$
\left|\iint_{I_2}[f(x,y)-g(x,y)]\,\mathrm{d} x\,\mathrm{d} y\right|\le\iint_{I_2}1\,\mathrm{d} x\,\mathrm{d} y\le4m\times\frac1{m^2}=\frac4m.
$$

综合内部与边界两部分误差，便可得出总积分误差满足

$$
\begin{aligned}
\left|\iint_{D'}[f(x,y)-g(x,y)]\,\mathrm{d} x\,\mathrm{d} y\right|
&\le\left|\iint_{I_1}[f(x,y)-g(x,y)]\,\mathrm{d} x\,\mathrm{d} y\right|\\
&\quad+\left|\iint_{I_2}[f(x,y)-g(x,y)]\,\mathrm{d} x\,\mathrm{d} y\right|\\
&\le\frac2m+\frac4m=\frac6m<\varepsilon,
\end{aligned}
$$

结论得证。

**解。（另解）**将非负函数 $f(x,y)$ 视为定义在 $D$ 上的某种未归一化的二维联立概率密度函数。引入其对应的二维累积分布函数（CDF）：

$$
F(x,y)=\iint_{[0,x]\times[0,y]}f(u,v)\,\mathrm{d} u\,\mathrm{d} v,\quad(x,y)\in D.
$$

对于正整数 $n$，将 $D$ 均匀划分为 $n\times n$ 个边长为 $\frac1n$ 的正方形网格 $R_{i,j}=[\frac{i-1}n,\frac in]\times[\frac{j-1}n,\frac jn]$。设 $f$ 落在网格 $R_{i,j}$ 内的局部概率测度为

$$
p_{i,j}=\iint_{R_{i,j} }f(u,v)\,\mathrm{d} u\,\mathrm{d} v\in\left[0,\frac1{n^2}\right].
$$

我们在每个 $R_{i,j}$ 内部构建一个面积恰为 $p_{i,j}$ 的子矩形区域并赋概率密度为1（其余区域赋0），从而构造出分块二值分布函数 $g(x,y)$：

$$
g(x,y)=\begin{cases}
1,&x\in\left[\dfrac{i-1}n,\dfrac{i-1}n+n\cdot p_{i,j}\right]\text{且}y\in\left[\dfrac{j-1}n,\dfrac jn\right],\\[6pt]
0,&x\in\left(\dfrac{i-1}n+n\cdot p_{i,j},\dfrac in\right]\text{且}y\in\left[\dfrac{j-1}n,\dfrac jn\right].
\end{cases}
$$

设 $G(x,y)=\iint_{[0,x]\times[0,y]}g(u,v)\,\mathrm{d} u\,\mathrm{d} v$ 为 $g(x,y)$ 的累积分布函数。由于 $g$ 与 $f$ 在每一个网格 $R_{i,j}$ 内的局部测度精确相等，根据分布函数的累加性质，两者的 CDF 在所有网格顶点处完全相等：

$$
G\left(\frac in,\frac jn\right)=F\left(\frac in,\frac jn\right),\quad\forall\,0\le i,j\le n.
$$

因 $f,g\ge0$，概率累积函数 $F$ 与 $G$ 在 $x,y$ 方向上均单调非减。对于任意点 $(x,y)\in R_{i,j}$，利用单调性可得：

$$
F\left(\frac{i-1}n,\frac{j-1}n\right)\le F(x,y)\le F\left(\frac in,\frac jn\right),
$$

$$
G\left(\frac{i-1}n,\frac{j-1}n\right)\le G(x,y)\le G\left(\frac in,\frac jn\right).
$$

由于这两组单调界在顶点处重合，两分布函数在全域上的最大范数距离（上确界）被网格对角顶点的积分增量所控制：

$$
\begin{aligned}
\sup_{(x,y)\in D}|F(x,y)-G(x,y)|
&\le\max_{i,j}\left[F\left(\frac in,\frac jn\right)-F\left(\frac{i-1}n,\frac{j-1}n\right)\right]\\
&\le\frac in\cdot\frac jn-\frac{i-1}n\cdot\frac{j-1}n\le\frac2n.
\end{aligned}
$$

最后，在二维概率论中，任意矩形区域 $D'=[\alpha,\beta]\times[\alpha,\beta]$ 的测度可由分布函数的容斥原理（四顶点公式）精确表达：

$$
\iint_{D'}f(x,y)\,\mathrm{d} x\,\mathrm{d} y=F(\beta,\beta)-F(\alpha,\beta)-F(\beta,\alpha)+F(\alpha,\alpha).
$$

同理对 $g(x,y)$ 展开并应用三角不等式，矩形上的积分误差被 CDF 的一致误差严格限制：

$$
\left|\iint_{D'}[f-g]\,\mathrm{d} x\,\mathrm{d} y\right|\le4\sup_{(x,y)\in D}|F(x,y)-G(x,y)|\le4\cdot\frac2n=\frac8n.
$$

对任意给定的 $\varepsilon>0$，只需选取正整数 $n>\dfrac8\varepsilon$，即可保证上述积分差小于 $\varepsilon$，第二问得证。

**评论。**和2025年期中最后一题很像啊，很像啊，几乎一模一样吧。
