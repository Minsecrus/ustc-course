---
title: "2021 年春季学期数学分析 A2 第三次单元测试试卷及参考解答"
---

# 2021 年春季学期数学分析 A2 第三次单元测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2021-spring-test3) / [答案](/math/mathematical-analysis-a2/2021-spring-test3-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2021-spring-test3-with-answers.pdf) · [⬇️ 下载 PDF（96 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2021-spring-test3-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2021-spring-test3/2021-spring-test3.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2021-spring-test3-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2021-spring-test3-2.pdf)

</div>

1. 计算下列各题（每题 10 分，共 50 分）：

   - (a) 设 $\Gamma$ 为椭圆 $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1\ (a,b>0)$ 在第二象限中的部分，计算 $\displaystyle\int_\Gamma xy\,\mathrm{d} s$.

     **【解答】** 这是第一型曲线积分。参数形式为 $x=a\cos\theta,\ y=b\sin\theta,\ \theta\in[\frac\pi2,\pi]$，

     $$
     r'(\theta)=(x'(\theta),y'(\theta))=(-a\sin\theta,b\cos\theta).
     $$

     则

     $$
     \begin{aligned}
     \text{原式}&=\int_{\pi/2}^{\pi}ab\sin\theta\cos\theta\sqrt{a^2\sin^2\theta+b^2\cos^2\theta}\,\mathrm{d}\theta\\
     &=\int_{\pi/2}^{\pi}ab\sin\theta\cos\theta\sqrt{b^2+(a^2-b^2)\sin^2\theta}\,\mathrm{d}\theta\\
     &=\int_{\pi/2}^{\pi}\frac12ab\sqrt{b^2+(a^2-b^2)\sin^2\theta}\,\mathrm{d}(\sin^2\theta)\\
     &=-\frac12ab\int_0^1\sqrt{b^2+(a^2-b^2)t}\,\mathrm{d} t\\
     &=-\frac12ab\cdot\frac23\left[b^2+(a^2-b^2)t\right]^{3/2}\bigg|_0^1\cdot\frac1{a^2-b^2}\\
     &=-\frac{ab}3(a^3-b^3)\frac1{a^2-b^2}=-\frac{ab(a^3-b^3)}{3(a^2-b^2)}.
     \end{aligned}
     $$

     以上化简适用于 $a\ne b$。

     **补充（$a=b$ 的情形）.** 当 $a=b>0$ 时，取圆弧参数 $x=a\cos\theta,\ y=a\sin\theta,\ \pi/2\le\theta\le\pi$。于是 $\,\mathrm{d} s=a\,\,\mathrm{d}\theta$，从而

     $$
     \int_\Gamma xy\,\,\mathrm{d} s
     =a^3\int_{\pi/2}^{\pi}\sin\theta\cos\theta\,\,\mathrm{d}\theta
     =\frac{a^3}{2}[\sin^2\theta]_{\pi/2}^{\pi}
     =\boxed{-\frac{a^3}{2} }.
     $$

   - (b) $\Gamma$ 是球面 $x^2+y^2+z^2=1$ 与平面 $x+y+z=0$ 交成的圆周，从第一卦限看 $\Gamma$，逆时针方向为正向。计算 $\displaystyle\int_\Gamma\,\mathrm{d} x+y\,\mathrm{d} y$.

     **【解答】** $\displaystyle\int_\Gamma\,\mathrm{d} x+y\,\mathrm{d} y=\int_\Gamma\,\mathrm{d} x+y\,\mathrm{d} y+0\,\mathrm{d} z$，视为 $\mathbb R^3$ 中的第二型曲线积分，$P=1,Q=y,R=0$。由 Stokes 公式：

     $$
     \text{原式}=\iint_\Sigma\left(\frac{\partial R}{\partial y}-\frac{\partial Q}{\partial z}\right)\,\mathrm{d} y\,\mathrm{d} z+\left(\frac{\partial P}{\partial z}-\frac{\partial R}{\partial x}\right)\,\mathrm{d} z\,\mathrm{d} x+\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)\,\mathrm{d} x\,\mathrm{d} y=0.
     $$

   - (c) $\Sigma$ 为第一卦限中的球面 $x^2+y^2+z^2=a^2$，计算 $\displaystyle\int_\Sigma x^2\,\mathrm{d}\sigma$.

     **【解答】** 这是一个第一型曲面积分。曲面参数表达为

     $$
     x=a\sin\theta\cos\varphi,\quad y=a\sin\theta\sin\varphi,\quad z=a\cos\theta,\qquad\theta\in[0,\pi],\ \varphi\in[0,2\pi].
     $$

     则 $\lVert r_\theta\times r_\varphi\rVert=a^2\sin\theta$。由对称性，整个球面上的积分是所求积分 $A$ 的 $8$ 倍，代入

     $$
     \begin{aligned}
     A\cdot8&=\iint_\Delta a^2\sin^2\theta\cos^2\varphi\,a^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi\\
     &=\iint_\Delta a^4\sin^3\theta\cos^2\varphi\,\mathrm{d}\theta\,\mathrm{d}\varphi
     =a^4\int_0^\pi\sin^3\theta\,\mathrm{d}\theta\int_0^{2\pi}\cos^2\varphi\,\mathrm{d}\varphi\\
     &=a^4\times2\times\frac{2!!}{3!!}\times\pi=\frac43\pi a^4.
     \end{aligned}
     $$

     则积分值为 $A=\frac16\pi a^4$。

   - (d) $\Sigma$ 为椭球面 $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}=1$ 的外侧，计算积分

     $$
     \iint\limits_\Sigma\,\mathrm{d} y\,\mathrm{d} z+y\,\mathrm{d} z\,\mathrm{d} x+y^2\,\mathrm{d} x\,\mathrm{d} y.
     $$

     **【解答】**  1 由 Gauss 公式：

     $$
     \iint_\Sigma\,\mathrm{d} y\,\mathrm{d} z+y\,\mathrm{d} z\,\mathrm{d} x+y^2\,\mathrm{d} x\,\mathrm{d} y
     =\iiint_\Omega\left(\frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}+\frac{\partial R}{\partial z}\right)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z
     =\iiint_\Omega1\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z=\frac43\pi abc.
     $$

      2 椭球面的参数形式为

     $$
     x=a\sin\theta\cos\varphi,\quad y=b\sin\theta\sin\varphi,\quad z=c\cos\theta,\qquad\theta\in[0,\pi],\ \varphi\in[0,2\pi].
     $$

     $$
     \begin{gathered}
     x_\theta=a\cos\theta\cos\varphi,\quad x_\varphi=-a\sin\theta\sin\varphi,\\
     y_\theta=b\cos\theta\sin\varphi,\quad y_\varphi=b\sin\theta\cos\varphi,\\
     z_\theta=-c\sin\theta,\quad z_\varphi=0.
     \end{gathered}
     $$

     则 $r_\theta\times r_\varphi$ 应与椭球外侧相符，代入得

     $$
     \begin{aligned}
     \text{原式}&=\iint\limits_{[0,\pi]\times[0,2\pi]}\left[\frac{\partial(y,z)}{\partial(\theta,\varphi)}+b\sin\theta\sin\varphi\frac{\partial(z,x)}{\partial(\theta,\varphi)}+b^2\sin^2\theta\sin^2\varphi\frac{\partial(x,y)}{\partial(\theta,\varphi)}\right]\,\mathrm{d}\theta\,\mathrm{d}\varphi\\
     &=\iint_\Delta[bc\sin^2\theta\cos\varphi+abc\sin^3\theta\sin^2\varphi+b^2\sin^2\theta\sin^2\varphi\cdot ab\sin\theta\cos\theta]\,\mathrm{d}\theta\,\mathrm{d}\varphi\\
     &=\iint_\Delta[bc\sin^2\theta\cos\varphi+abc\sin^3\theta\sin^2\varphi+ab^3\sin^3\theta\cos\theta\sin^2\varphi]\,\mathrm{d}\theta\,\mathrm{d}\varphi\\
     &=\iint_\Delta abc\sin^3\theta\sin^2\varphi\,\mathrm{d}\theta\,\mathrm{d}\varphi
     =\pi abc\int_0^\pi\sin^3\theta\,\mathrm{d}\theta\\
     &=2\pi abc\int_0^{\pi/2}\sin^3\theta\,\mathrm{d}\theta=2\pi abc\times\frac{2!!}{3!!}=\frac43\pi abc.
     \end{aligned}
     $$

     结果相同，均为 $\frac43\pi abc$。

   - (e) 计算 $\displaystyle\int_\Gamma y\,\mathrm{d} x+z\,\mathrm{d} y+x\,\mathrm{d} z$，其中 $\Gamma$ 是平面 $x+y=2$ 和球面 $x^2+y^2+z^2=2(x+y)$ 交成的圆周，从原点看去，顺时针方向是 $\Gamma$ 的正向。

     **【解答】** $\Gamma$ 是简单封闭曲线，$P=y,Q=z,R=x$。取 $\Sigma$ 为平面 $x+y=2$ 上以 $\Gamma$ 为边界的圆盘，由 Stokes 公式，

     $$
     \begin{aligned}
     \text{原式}&=\iint_\Sigma(R_y-Q_z)\,\mathrm{d} y\,\mathrm{d} z+(P_z-R_x)\,\mathrm{d} z\,\mathrm{d} x+(Q_x-P_y)\,\mathrm{d} x\,\mathrm{d} y\\
     &=-\iint_\Sigma\,\mathrm{d} y\,\mathrm{d} z+\,\mathrm{d} z\,\mathrm{d} x+\,\mathrm{d} x\,\mathrm{d} y.
     \end{aligned}
     $$

     且 $\Sigma$ 的法向量为 $\frac1{\sqrt2}(1,1,0)$。

     $$
     \text{原式}=-\iint_\Sigma(1,1,1)\cdot\frac1{\sqrt2}(1,1,0)\,\mathrm{d}\sigma
     =-\iint_\Sigma\sqrt2\,\mathrm{d}\sigma=-\sqrt2\times\pi(\sqrt2)^2=-2\sqrt2\pi.
     $$

2. 设 $\mathbf v=(P,Q,R)$ 为向量场，各分量具有二阶连续偏导数，证明：

   $$
   \nabla(\nabla\cdot\mathbf v)-\nabla\times(\nabla\times\mathbf v)=\Delta\mathbf v,
   $$

   其中 $\Delta\mathbf v=(\Delta P,\Delta Q,\Delta R)$.（10 分）

   **【解答】** $\nabla\cdot\mathbf v=P_x+Q_y+R_z$。

   $$
   \nabla(P_x+Q_y+R_z)=\big(P_{xx}+Q_{xy}+R_{xz},\ P_{xy}+Q_{yy}+R_{yz},\ P_{xz}+Q_{yz}+R_{zz}\big).
   $$

   $\nabla\times\mathbf v=(R_y-Q_z,P_z-R_x,Q_x-P_y)$。
   $\nabla\times(\nabla\times\mathbf v)$ 第一个分量为

   $$
   \frac{\partial(Q_x-P_y)}{\partial y}-\frac{\partial(P_z-R_x)}{\partial z}=Q_{xy}-P_{yy}-P_{zz}+R_{xz}.
   $$

   同理第二个分量为 $P_{xy}-Q_{xx}-Q_{zz}+R_{yz}$，第三个分量为 $P_{xz}+Q_{yz}-R_{xx}-R_{yy}$。相减即得到 $(\Delta P,\Delta Q,\Delta R)$，得证。$\square$

3. 证明向量场 $\mathbf v=((2x+y+z)yz,(x+2y+z)zx,(x+y+2z)xy)$ 是有势场，并求出它所有的势函数。（10 分）

   **【解答】** $P=(2x+y+z)yz,\ Q=(x+2y+z)zx,\ R=(x+y+2z)xy$。$\mathbf v$ 定义域为 $\mathbb R^3$，是单连通的，故只需证 $\mathbf v$ 是无旋场。
   $R_y=xy+x(x+y+2z)$，$Q_z=zx+(x+2y+z)x$。则 $R_y-Q_z=0$，其余分量同理也为 $0$。故 $\mathbf v$ 是无旋场，也是有势场。

   沿直线段从原点积分到 $(a,b,c)$（先取 $a\ne0$，参数 $x=t,\ y=\frac bat,\ z=\frac cat$）：

   $$
   \begin{aligned}
   \varphi_0(a,b,c)&=\int_{(0,0,0)}^{(a,b,c)}P\,\mathrm{d} x+Q\,\mathrm{d} y+R\,\mathrm{d} z\\
   &=\int_0^a\Big[\left(2t+\frac bat+\frac cat\right)\frac{bc}{a^2}t^2
   +\left(t+\frac{2b}at+\frac cat\right)\frac{bc}{a^2}t^2\\
   & +\left(t+\frac bat+\frac{2c}at\right)\frac{bc}{a^2}t^2\Big]\,\mathrm{d} t\\
   &=\int_0^a\left(4t+\frac{4b}at+\frac{4c}at\right)\frac{bc}{a^2}t^2\,\mathrm{d} t
   =\frac{4bc}{a^3}\int_0^a(a+b+c)t^3\,\mathrm{d} t\\
   &=\frac{4bc}{a^3}(a+b+c)\frac{a^4}4=abc(a+b+c).
   \end{aligned}
   $$

   即 $\varphi_0(x,y,z)=xyz(x+y+z)$。所有的势函数为 $\varphi(x,y,z)=xyz(x+y+z)+C$。

   （补充验证：所得多项式在全空间光滑，故结论可延拓到 $a=0$；且可直接验证
   $\dfrac{\partial\varphi}{\partial x}=yz(x+y+z)+xyz=(2x+y+z)yz$，另两个分量同理，即所求正是 $\mathbf v$ 的势函数。）

4. 设在 $\mathbb R^3$ 空间中光滑曲面 $\Sigma$ 围成闭区域 $\Omega$，外法向 $\mathbf n$ 指向 $S$（原文如此）的正侧。函数 $u,v$ 在 $\Omega$ 上具有二阶的连续偏导数。证明（a--d 每题 5 分，e 题 10 分，共 30 分）

   - (a) $\displaystyle\iiint\limits_\Omega v\Delta u\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z=-\iiint\limits_\Omega\nabla u\cdot\nabla v\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z+\int_\Sigma v\frac{\partial u}{\partial\mathbf n}\,\mathrm{d}\sigma$.

     **【解答】** 

     $$
     \int_\Sigma v\frac{\partial u}{\partial\vec n}\,\mathrm{d}\sigma
     =\int_\Sigma v(\nabla u\cdot\vec n)\,\mathrm{d}\sigma
     =\int_\Sigma(v\nabla u)\cdot\vec n\,\mathrm{d}\sigma,\qquad v\nabla u=(vu_x,vu_y,vu_z).
     $$

     则

     $$
     \begin{aligned}
     \int_\Sigma(v\nabla u)\cdot\vec n\,\mathrm{d}\sigma
     &=\int_\Sigma vu_x\,\mathrm{d} y\,\mathrm{d} z+vu_y\,\mathrm{d} z\,\mathrm{d} x+vu_z\,\mathrm{d} x\,\mathrm{d} y\\
     &=\iiint_\Omega\big[\partial_x(vu_x)+\partial_y(vu_y)+\partial_z(vu_z)\big]\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z\\
     &=\iiint_\Omega[v_xu_x+vu_{xx}+v_yu_y+vu_{yy}+v_zu_z+vu_{zz}]\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z\\
     &=\iiint_\Omega[(u_x,u_y,u_z)\cdot(v_x,v_y,v_z)+v(u_{xx}+u_{yy}+u_{zz})]\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z\\
     &=\iiint_\Omega\nabla u\cdot\nabla v\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z+\iiint_\Omega v\Delta u\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z.\quad\square
     \end{aligned}
     $$

   - (b) $\displaystyle\iiint\limits_\Omega(v\Delta u-u\Delta v)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z=\int_\Sigma\left(v\frac{\partial u}{\partial\mathbf n}-u\frac{\partial v}{\partial\mathbf n}\right)\,\mathrm{d}\sigma$.

     **【解答】** 由(a)：

     $$
     \begin{aligned}
     \iiint_\Omega v\Delta u\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z&=-\iiint_\Omega\nabla u\cdot\nabla v\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z+\int_\Sigma v\frac{\partial u}{\partial\vec n}\,\mathrm{d}\sigma,\quad\textcircled{\small 1}\\
     \iiint_\Omega u\Delta v\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z&=-\iiint_\Omega\nabla v\cdot\nabla u\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z+\int_\Sigma u\frac{\partial v}{\partial\vec n}\,\mathrm{d}\sigma.\quad\textcircled{\small 2}
     \end{aligned}
     $$

      1$-$ 2，即 $\displaystyle\iiint_\Omega(v\Delta u-u\Delta v)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z=\int_\Sigma\left(v\frac{\partial u}{\partial\vec n}-u\frac{\partial v}{\partial\vec n}\right)\,\mathrm{d}\sigma$。$\square$

   - (c) $u$ 在 $\Omega$ 中满足 $\Delta u=0$（此时称 $u$ 为 $\Omega$ 上的调和函数）当且仅当对于 $\Omega$ 中任意简单闭曲面 $S$ 有 $\displaystyle\int_S\frac{\partial u}{\partial\mathbf n}\,\mathrm{d}\sigma=0$.

     **【解答】** 在(a)中代入 $v=1$，得 $\displaystyle\iiint\Delta u\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z=\int_S\frac{\partial u}{\partial\vec n}\,\mathrm{d}\sigma$（三重积分取在 $S$ 所围区域上）。
     当 $\Delta u\equiv0$ 时，则 $\displaystyle\int_S\frac{\partial u}{\partial\vec n}\,\mathrm{d}\sigma=0$。若对 $\forall S$，$\displaystyle\int_S\frac{\partial u}{\partial\vec n}\,\mathrm{d}\sigma=0$，则 $\Delta u\equiv0$，得证。$\square$

   - (d) 若 $u$ 为 $\Omega$ 上的调和函数，则 $u$ 在 $\Omega$ 内部的值由它在 $\Sigma$ 上的值唯一确定。

     **【解答】** 先证明如下等式成立：

     $$
     u(p_0)=\frac1{4\pi}\iint_\Sigma\left(u\frac{\cos(p,n)}{p^2}+\frac1p\frac{\partial u}{\partial\vec n}\right)\,\mathrm{d}\sigma.
     $$

     其中 $\vec p$ 是连接 $\Sigma$ 上的点与 $p_0$ 的向量，$p=\lVert\vec p\rVert$。首先 $v=1/p$ 是 $\mathbb R^3\setminus\{p_0\}$ 上的调和函数。取 $\varepsilon$ 足够小，$B_\varepsilon(p_0)\subset\Omega$。由(b)：

     $$
     \iiint_\Omega(v\Delta u-u\Delta v)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z=\int_\Sigma\left(v\frac{\partial u}{\partial\vec n}-u\frac{\partial v}{\partial\vec n}\right)\,\mathrm{d}\sigma.
     $$

     则

     $$
     \iiint_{\Omega\setminus B_\varepsilon(p_0)}(v\Delta u-u\Delta v)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z
     =0=\int_{\partial(\Omega\setminus B_\varepsilon(p_0))}\left(v\frac{\partial u}{\partial\vec n}-u\frac{\partial v}{\partial\vec n}\right)\,\mathrm{d}\sigma.
     $$

     则

     $$
     \int_\Sigma\left(v\frac{\partial u}{\partial\vec n}-u\frac{\partial v}{\partial\vec n}\right)\,\mathrm{d}\sigma
     =\int_{\partial B_\varepsilon(p_0)}\left(v\frac{\partial u}{\partial\vec n}-u\frac{\partial v}{\partial\vec n}\right)\,\mathrm{d}\sigma.
     $$

     且

     $$
     \begin{aligned}
     \int_\Sigma\left(v\frac{\partial u}{\partial\vec n}-u\frac{\partial v}{\partial\vec n}\right)\,\mathrm{d}\sigma
     &=\int_\Sigma\left(\frac1p\frac{\partial u}{\partial\vec n}-u\nabla v\cdot\vec n\right)\,\mathrm{d}\sigma\\
     &=\int_\Sigma\left(\frac1p\frac{\partial u}{\partial\vec n}+u\frac{\cos(p,n)}{p^2}\right)\,\mathrm{d}\sigma\\
     &=\int_{\partial B_\varepsilon(p_0)}\left(\frac1p\frac{\partial u}{\partial\vec n}+u\frac1{p^2}\right)\,\mathrm{d}\sigma\\
     &=\frac1{\varepsilon^2}\int_{\partial B_\varepsilon(p_0)}u\,\mathrm{d}\sigma=4\pi u|_\xi.
     \end{aligned}
     $$

     当 $\varepsilon\to0$ 时，$\displaystyle\int_{\partial B_\varepsilon(p_0)}\left(\frac1p\frac{\partial u}{\partial\vec n}+u\frac1{p^2}\right)\,\mathrm{d}\sigma=4\pi u(p_0)$。即

     $$
     u(p_0)=\frac1{4\pi}\int_\Sigma\left(u\frac{\cos(p,n)}{p^2}+\frac1p\frac{\partial u}{\partial\vec n}\right)\,\mathrm{d}\sigma.
     $$

     故可看出 $u(p_0)$ 完全由 $u$ 在 $\Sigma$ 上的取值决定。$\square$

     **补充.** 上式同时使用边界函数值和法向导数。要只用边界函数值证明唯一性，设 $u_1,u_2$ 为具有相同边界值的调和函数，置 $w=u_1-u_2$。则 $\Delta w=0$ 且 $w|_\Sigma=0$。在 (a) 中令两个函数都等于 $w$，得 $\iiint_\Omega |\nabla w|^2\,\mathrm{d} V=0$。由连续性，$\nabla w=0$；$w$ 在每个连通分支为常数，由零边值该常数为零。故 $u_1=u_2$。$\square$

   - (e) 若 $u$ 为 $\Omega$ 上的调和函数，$(x_0,y_0,z_0)\in\Omega^\circ$，$B_r(x_0,y_0,z_0)$ 表示以 $(x_0,y_0,z_0)$ 为球心，$r>0$ 为半径的球，其包含在 $\Omega$ 中，则有

     $$
     u(x_0,y_0,z_0)=\frac1{4\pi r^2}\int\limits_{\partial B_r(x_0,y_0,z_0)}u(x,y,z)\,\mathrm{d}\sigma.
     $$

     **【解答】** 由(d)，$\displaystyle u(p_0)=\frac1{4\pi}\int_\Sigma\left(u\frac{\cos(p,n)}{p^2}+\frac1p\frac{\partial u}{\partial\vec n}\right)\,\mathrm{d}\sigma$。
     取 $\Sigma$ 为 $\partial B_r(x_0,y_0,z_0)$。则 $\vec p$ 与 $\vec n$ 平行，$\cos(p,n)=1,\ \lVert\vec p\rVert=r$。则

     $$
     \begin{aligned}
     u(x_0,y_0,z_0)&=\frac1{4\pi}\int_{\partial B_r(x_0,y_0,z_0)}\left(u\frac1{r^2}+\frac1r\frac{\partial u}{\partial\vec n}\right)\,\mathrm{d}\sigma\\
     &=\frac1{4\pi r^2}\int_{\partial B_r(x_0,y_0,z_0)}u(x,y,z)\,\mathrm{d}\sigma+\frac1{4\pi r}\int_{\partial B_r(x_0,y_0,z_0)}\frac{\partial u}{\partial\vec n}\,\mathrm{d}\sigma\\
     &=\frac1{4\pi r^2}\int_{\partial B_r(x_0,y_0,z_0)}u(x,y,z)\,\mathrm{d}\sigma+\frac1{4\pi r}\iiint_{B_r(x_0,y_0,z_0)}\Delta u\,\mathrm{d}\mu\\
     &=\frac1{4\pi r^2}\int_{\partial B_r(x_0,y_0,z_0)}u(x,y,z)\,\mathrm{d}\sigma.
     \end{aligned}
     $$

     即 $\displaystyle u(x_0,y_0,z_0)=\frac1{4\pi r^2}\int_{\partial B_r(x_0,y_0,z_0)}u(x,y,z)\,\mathrm{d}\sigma$，得证。$\square$
