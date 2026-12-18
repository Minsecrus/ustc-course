---
title: "2016 年春季学期数学分析 A2 期末试卷及参考解答"
---

# 2016 年春季学期数学分析 A2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2016-spring-final) / [答案](/math/mathematical-analysis-a2/2016-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2016-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（89 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2016-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2016-spring-final/2016-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2016-spring-final.pdf)

</div>

1. 计算（60 分）：

   - (1) 讨论二元函数

     $$
     f(x,y)=\begin{cases}\dfrac{x^2y}{x^2+y^2}, & (x,y)\ne(0,0),\\[2mm] 0, & (x,y)=(0,0).\end{cases}
     $$

     在原点 $(0,0)$ 处的连续性、方向导数以及可微性。

     **【解答】** **连续性.** 对 $(x,y)\ne(0,0)$，

     $$
     |f(x,y)|=\frac{x^2|y|}{x^2+y^2}\le |y|\le\sqrt{x^2+y^2}.
     $$

     故 $\lim\limits_{(x,y)\to(0,0)}f(x,y)=0=f(0,0)$，即在原点连续。

     **方向导数.** 设单位方向 $\mathbf e=(a,b)$，$a^2+b^2=1$。当 $t\ne0$，

     $$
     \frac{f(ta,tb)-f(0,0)}t=\frac{a^2b}{a^2+b^2}=a^2b.
     $$

     因此所有单位方向导数均存在，$D_{\mathbf e}f(0,0)=a^2b$。若给定非零向量 $(u,v)$，其对应单位方向的导数为 $u^2v/(u^2+v^2)^{3/2}$。

     **可微性.** 因为 $f(h,0)=f(0,h)=0$，所以 $f_x(0,0)=f_y(0,0)=0$。若可微，则微分为零，必须有

     $$
     \frac{|f(h,k)|}{\sqrt{h^2+k^2} }\longrightarrow0.
     $$

     但令 $h=k=t>0$，上述比值恒为 $1/(2\sqrt2)$，矛盾。故在原点不可微。

   - (2) 计算二重积分

     $$
     \iint_D\arctan\frac yx\,\mathrm{d} x\,\mathrm{d} y,
     $$

     其中 $D=\{(x,y):x^2+y^2\le1\text{ 且 }x,y\ge0\}$。

     **【解答】** 在 $x=0$ 的零面积边界上给被积函数赋任意有界值，不改变积分。取 $x=r\cos\theta,y=r\sin\theta$，其中 $0\le r\le1$，$0\le\theta\le\pi/2$。在区域内部 $\arctan(y/x)=\theta$，故

     $$
     \iint_D\arctan\frac yx\,\,\mathrm{d} x\,\mathrm{d} y
     =\int_0^{\pi/2}\int_0^1\theta r\,\,\mathrm{d} r\,\mathrm{d}\theta
     =\frac{\pi^2}{16}.
     $$

   - (3) 求函数 $f(x,y)=\cos y+\sin x+\cos(x-y)$ 在正方形 $[0,\pi/2]^2$ 上的极值。

     **【解答】** 连续函数在闭正方形上取得最大、最小值。内部驻点满足

     $$
     \cos x=\sin(x-y)=\sin y.
     $$

     在给定范围内，正弦在 $[-\pi/2,\pi/2]$ 严格递增，故 $x-y=y$；而 $\cos x=\sin y$ 给出 $x=\pi/2-y$。唯一内部驻点为 $(\pi/3,\pi/6)$，其值为 $3\sqrt3/2$。
     四条边分别给出

     $$
     \begin{array}{c|c|c}
     \text{边界}&f&\text{值域}\\ \hline
     x=0&2\cos y&[0,2]\\
     x=\pi/2&1+\cos y+\sin y&[2,1+\sqrt2]\\
     y=0&1+\sin x+\cos x&[2,1+\sqrt2]\\
     y=\pi/2&2\sin x&[0,2]
     \end{array}
     $$

     又 $3\sqrt3/2>1+\sqrt2$（两边平方后化为 $15>8\sqrt2$）。故最大值为 $3\sqrt3/2$，唯一在 $(\pi/3,\pi/6)$ 取得；最小值为 $0$，唯一在 $(0,\pi/2)$ 取得。

   - (4) 对方程 $e^z-xyz=0$ 叙述隐函数定理，并通过该定理计算 $\dfrac{\partial z}{\partial x}$ 以及 $\dfrac{\partial z}{\partial y}$。

     **【解答】** **隐函数定理.** 令 $F(x,y,z)=e^z-xyz$。若 $F(x_0,y_0,z_0)=0$ 且 $F_z(x_0,y_0,z_0)\ne0$，则因 $F\in C^1$，存在 $(x_0,y_0)$ 的邻域 $V$ 和 $z_0$ 的邻域 $I$，使零集在 $V\times I$ 中恰是唯一 $C^1$ 函数 $z=z(x,y)$ 的图像，且

     $$
     z_x=-\frac{F_x}{F_z},\qquad z_y=-\frac{F_y}{F_z}.
     $$

     本题的非退化条件为 $e^{z_0}-x_0y_0\ne0$。

     **求 $z_x$.** 在上述局部隐函数分支上，对 $F(x,y,z(x,y))=0$ 关于 $x$ 求导，得

     $$
     -yz+(e^z-xy)z_x=0.
     $$

     因此在 $e^z-xy\ne0$ 处，$\displaystyle z_x=\frac{yz}{e^z-xy}$。

     **求 $z_y$.** 对恒等式关于 $y$ 求导，得

     $$
     -xz+(e^z-xy)z_y=0.
     $$

     因此在 $e^z-xy\ne0$ 处，$\displaystyle z_y=\frac{xz}{e^z-xy}$。

   - (5) 求常数 $c$ 使得向量场

     $$
     \mathbf v=(x^2+5cy+3yz,\ 5x+3czx-2,\ (c+2)xy-4z)
     $$

     是有势场，并求出相应的势函数。

     **【解答】** **常数 $c$.** 记 $\mathbf v=(P,Q,R)$，则

     $$
     \nabla\times\mathbf v=
     \bigl(2(1-c)x,\ (1-c)y,\ (1-c)(5-3z)\bigr).
     $$

     有势必使旋度恒为零，因此 $c=1$。反之 $c=1$ 时旋度恒零，且向量场在单连通的 $\mathbb R^3$ 上光滑，所以有势。故唯一取值是 $c=1$。

     **势函数.** 取 $c=1$。由 $\varphi_x=x^2+5y+3yz$，

     $$
     \varphi=\frac{x^3}{3}+5xy+3xyz+g(y,z).
     $$

     比较 $\varphi_y=5x+3xz+g_y=5x+3xz-2$，得 $g=-2y+h(z)$。再比较 $\varphi_z=3xy+h'=3xy-4z$，得 $h=-2z^2+C$。故全部势函数为

     $$
     \boxed{\varphi=\frac{x^3}{3}+5xy+3xyz-2y-2z^2+C}.
     $$

     其梯度逐项等于给定向量场。

2. （15 分）设点 $P_0(x_0,y_0,z_0)$ 在曲面 $F(x,y,z)=1$ 上并满足 $\nabla F|_{P_0}\ne0$。若函数 $F$ 在 $P_0$ 的某邻域 $U$ 内可微且为 $n$ 次齐次，即

   $$
   F(tx,ty,tz)=t^nF(x,y,z),\ \forall t>0,\ (x,y,z)\in U,
   $$

   证明：此曲面在 $P_0$ 处的切平面方程为

   $$
   xF_x'(P_0)+yF_y'(P_0)+zF_z'(P_0)=n.
   $$

   **【解答】** 对 $F(tP_0)=t^nF(P_0)$ 在 $t=1$ 处求导，由链式法则得

   $$
   x_0F_x(P_0)+y_0F_y(P_0)+z_0F_z(P_0)=nF(P_0)=n.
   $$

   题设曲面上任一通过 $P_0$ 的可微曲线 $\gamma$ 都满足 $F(\gamma(s))=1$，故 $\nabla F(P_0)\cdot\gamma'(0)=0$。由于 $\nabla F(P_0)\ne0$，它是该曲面的法向量，切平面为

   $$
   F_x(P_0)(x-x_0)+F_y(P_0)(y-y_0)+F_z(P_0)(z-z_0)=0.
   $$

   代入前一恒等式即得 $xF_x(P_0)+yF_y(P_0)+zF_z(P_0)=n$。

3. （15 分）设 $S$ 是 $\mathbb R^3$ 中的定向曲面，$\mathbf n$ 是 $S$ 的正向单位法向量场，$\partial S$ 是简单分段光滑闭曲线。设 $\mathbf e$ 是一个常向量，$\mathbf r=(x,y,z)$ 是空间位置向量，证明

   $$
   \iint_S\mathbf e\cdot\mathbf n\,\mathrm{d}\sigma=\frac12\int_{\partial S}\mathbf e\times\mathbf r\cdot\mathrm d\mathbf r.
   $$

   **【解答】** 设 $\mathbf e=(a,b,c)$，则 $\mathbf e\times\mathbf r=(bz-cy,cx-az,ay-bx)$，直接求旋度得

   $$
   \nabla\times(\mathbf e\times\mathbf r)=(2a,2b,2c)=2\mathbf e.
   $$

   令 $\partial S$ 取与 $S$ 相容的边界方向，由 Stokes 公式，

   $$
   \int_{\partial S}(\mathbf e\times\mathbf r)\cdot\,\mathrm{d}\mathbf r
   =\iint_S2\mathbf e\cdot\mathbf n\,\,\mathrm{d}\sigma.
   $$

   两边除以 $2$ 即得所证。

4. （10 分）设 $\Omega\subset\mathbb R^3$ 为有界闭区域，其边界 $\partial\Omega$ 是可定向的光滑曲面，$\mathbf n$ 是 $\partial\Omega$ 的单位外法向量场。试解决以下问题：

   - (i) 设 $f$ 是 $\Omega$ 上的 $C^2$-标量场，证明：

     $$
     \iint_{\partial\Omega}\frac{\partial f}{\partial\mathbf n}\,\mathrm{d}\sigma=\iiint_\Omega\triangle f\,\mathrm{d}\mu.
     $$

     **【解答】** 由于 $f\in C^2$，向量场 $\nabla f$ 为 $C^1$。对其应用散度定理：

     $$
     \iint_{\partial\Omega}\frac{\partial f}{\partial\mathbf n}\,\,\mathrm{d}\sigma
     =\iint_{\partial\Omega}\nabla f\cdot\mathbf n\,\,\mathrm{d}\sigma
     =\iiint_\Omega\nabla\cdot(\nabla f)\,\,\mathrm{d}\mu
     =\iiint_\Omega\Delta f\,\,\mathrm{d}\mu.
     $$

   - (ii) 设 $\mathbf u_1,\mathbf u_2$ 是 $\Omega$ 上的光滑向量场，其满足 $\nabla\times\mathbf u_1=\nabla\times\mathbf u_2$ 且 $\nabla\cdot\mathbf u_1=\nabla\cdot\mathbf u_2$，证明：若 $\mathbf u_1|_{\partial\Omega}=\mathbf u_2|_{\partial\Omega}$，则必有 $\mathbf u_1=\mathbf u_2$。

     **【解答】** 令 $\mathbf w=\mathbf u_1-\mathbf u_2$。题设给出
     $\nabla\cdot\mathbf w=0$、$\nabla\times\mathbf w=\mathbf0$ 和
     $\mathbf w|_{\partial\Omega}=\mathbf0$。
     在区域内部，由混合偏导可交换所得到的恒等式

     $$
     \Delta\mathbf w=\nabla(\nabla\cdot\mathbf w)-
     \nabla\times(\nabla\times\mathbf w)
     $$

     可知 $\Delta\mathbf w=\mathbf0$。因此每个分量 $w_j$ 在内部调和，且在 $\overline\Omega$ 上连续。

     对任一分量，函数 $w_j(x)+\varepsilon|x|^2$ 在内部的 Laplace 算子值为 $6\varepsilon>0$，故不能在内点取得最大值。由于闭区域有界，其最大值在边界取得。设 $M=\max_{x\in\overline\Omega}|x|^2$，边界上 $w_j=0$，便有 $w_j(x)\le\varepsilon M$ 对任意 $x\in\overline\Omega$ 成立。令 $\varepsilon\to0^+$，得 $w_j\le0$。同样应用于 $-w_j$ 得 $w_j\ge0$。各分量都为零，从而 $\mathbf u_1=\mathbf u_2$。
