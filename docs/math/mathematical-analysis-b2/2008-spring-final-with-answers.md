---
title: "2008 年春季学期数学分析 B2 期末试卷及参考解答"
---

# 2008 年春季学期数学分析 B2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2008-spring-final) / [答案](/math/mathematical-analysis-b2/2008-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2008-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（78 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2008-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2008-spring-final/2008-spring-final.tex)

</div>

1. （20 分）设 $u,v$ 是由方程组 $\begin{cases}xu-yv=0\\yu+xv=1\end{cases}$ 所确定的隐函数组，求 $\dfrac{\partial(u,v)}{\partial(x,y)}$。

   **【解答】** 设 $s=x^2+y^2$。在 $s>0$ 时方程唯一解为 $u=y/s,\ v=x/s$。对两式微分，令

   $$
   A=\begin{pmatrix}x&-y\\ y&x\end{pmatrix},\qquad B=\begin{pmatrix}u&-v\\ v&u\end{pmatrix},
   $$

   得到 $D(u,v)=-A^{-1}B$，从而

   $$
   \frac{\partial(u,v)}{\partial(x,y)}=\frac{u^2+v^2}{s}=\frac{1}{(x^2+y^2)^2}.
   $$

   在 $(0,0)$ 第二方程无解，故定义域为穿孔平面。

2. （20 分）计算曲面积分 $\displaystyle\iint_S xyz\,\mathrm{d} S$，其中 $S$ 是平面 $x+y+z=1$ 在第一卦限的部分。

   **【解答】** 平面为 $z=1-x-y$，投影域 $D=\{x,y\ge0:x+y\le1\}$，且 $\,\mathrm{d} S=\sqrt3\,\mathrm{d} x\,\mathrm{d} y$。故

   $$
   \begin{aligned}
   \iint_Sxyz\,\mathrm{d} S
   &=\sqrt3\int_0^1x\int_0^{1-x}y(1-x-y)\,\mathrm{d} y\,\mathrm{d} x\\
   &=\frac{\sqrt3}{6}\int_0^1x(1-x)^3\,\mathrm{d} x
   =\frac{\sqrt3}{6}\left(\frac12-1+\frac34-\frac15\right)
   =\boxed{\frac{\sqrt3}{120} }.
   \end{aligned}
   $$

3. （10 分）计算第二型曲面积分

   $$
   \iint_S(y^2+z^2)\,\mathrm{d} y\,\mathrm{d} z+(z^2+x^2)\,\mathrm{d} z\,\mathrm{d} x+(x^2+y^2)\,\mathrm{d} x\,\mathrm{d} y,
   $$

   其中 $S$ 是上半球面 $x^2+y^2+z^2=a^2$ $(z\geqslant0)$ 的上侧。

   **【解答】** 记 $\boldsymbol F=(y^2+z^2,z^2+x^2,x^2+y^2)$，则 $\nabla\cdot\boldsymbol F=0$。以上半球体为区域，其底圆盘 $D$ 外法向为 $(0,0,-1)$；球面的外侧即题设上侧。散度定理给出

   $$
   \iint_S\boldsymbol F\cdot\boldsymbol n\,\mathrm{d} S
   =-\iint_D\boldsymbol F\cdot(0,0,-1)\,\mathrm{d} S
   =\iint_{x^2+y^2\le a^2}(x^2+y^2)\,\mathrm{d} x\,\mathrm{d} y.
   $$

   以极坐标计算得
   $\displaystyle 2\pi\int_0^ar^3\,\mathrm{d} r=\boxed{\pi a^4/2}$。

4. （20 分）求证：向量场

   $$
   \boldsymbol F=(x^2-yz,\,y^2-zx,\,z^2-xy)
   $$

   是 $\mathbb{R}^3$ 中的有势场（即曲线积分与路径无关），并求 $\boldsymbol F$ 的势函数（即求函数 $\varphi$，使其梯度为 $\boldsymbol F$）。

   **【解答】** （有势性）记 $\boldsymbol F=(P,Q,R)$。其分量均为多项式，且

   $$
   R_y=Q_z=-x,\qquad P_z=R_x=-y,\qquad Q_x=P_y=-z.
   $$

   故 $\nabla\times\boldsymbol F=\boldsymbol0$。定义域 $\mathbb R^3$ 单连通，因而该 $C^1$ 向量场有势，分段光滑曲线积分只依赖端点。

   （势函数）取 $\varphi=(x^3+y^3+z^3)/3-xyz$。三个偏导依次为 $x^2-yz,\ y^2-zx,\ z^2-xy$，等于题给场的三个分量。任意两个势函数之差梯度为零，在连通的 $\mathbb{R}^3$ 上为常数，故全部势函数为 $\varphi+C$。

5. （20 分）设 $f(x)$ 是以 $2\pi$ 为周期的函数，且

   $$
   f(x)=x^2,\qquad x\in[-\pi,\pi).
   $$

   - (1) 求 $f(x)$ 的 Fourier 级数；

     **【解答】** 由偶性 $b_n=0$，且

     $$
     a_0=\frac2\pi\int_0^\pi x^2\,\mathrm{d} x=\frac{2\pi^2}{3}.
     $$

     对 $n\ge1$，两次分部积分给出

     $$
     \int_0^\pi x\sin(nx)\,\mathrm{d} x=-\frac{\pi(-1)^n}{n},\qquad
     \int_0^\pi x^2\cos(nx)\,\mathrm{d} x=\frac{2\pi(-1)^n}{n^2},
     $$

     所以 $a_n=4(-1)^n/n^2$。周期延拓在接缝两侧均取值 $\pi^2$，连续且分段光滑，故

     $$
     \boxed{f(x)=\frac{\pi^2}{3}+4\sum_{n=1}^\infty\frac{(-1)^n\cos(nx)}{n^2} }
     $$

     对全部实数 $x$ 成立。系数绝对可和还保证此级数一致收敛。

   - (2) 求级数 $\displaystyle\sum_{n=1}^{\infty}\frac{1}{n^4}$ 和 $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1} }{(2n-1)^3}$ 的值。

     **【解答】** 由 Parseval 等式，

     $$
     \frac1\pi\int_{-\pi}^{\pi}x^4\,\mathrm{d} x
     =\frac12\left(\frac{2\pi^2}{3}\right)^2
     +\sum_{n=1}^\infty\frac{16}{n^4}.
     $$

     因此 $16\sum n^{-4}=2\pi^4/5-2\pi^4/9=8\pi^4/45$，
     $\boxed{\textstyle\sum_{n=1}^\infty n^{-4}=\pi^4/90}$。

     上述 Fourier 级数一致收敛，可在 $[0,x]\subset[0,\pi]$ 逐项积分：

     $$
     \frac{x^3}{3}=\frac{\pi^2x}{3}
     +4\sum_{n=1}^\infty\frac{(-1)^n\sin(nx)}{n^3}.
     $$

     取 $x=\pi/2$，偶数项为零，奇数 $n=2k-1$ 时符号为 $-(-1)^{k-1}$，故

     $$
     \frac{\pi^3}{24}=\frac{\pi^3}{6}
     -4\sum_{k=1}^\infty\frac{(-1)^{k-1} }{(2k-1)^3}.
     $$

     整理得 $\boxed{\textstyle\sum_{k=1}^\infty(-1)^{k-1}/(2k-1)^3=\pi^3/32}$。

6. （10 分）设 $f(x,y,z)$ 在闭球 $(x-x_0)^2+(y-y_0)^2+(z-z_0)^2\leqslant R^2$ 上有二阶连续偏导数，且

   $$
   \Delta f=\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}+\frac{\partial^2f}{\partial z^2}=0.
   $$

   令 $S$ 是以 $(x_0,y_0,z_0)$ 为中心，以 $r$ $(0\leqslant r\leqslant R)$ 为半径的球面。证明：积分

   $$
   \frac{1}{4\pi r^2}\iint_S f(x,y,z)\,\mathrm{d} S
   $$

   与 $r$ 无关。

   **【解答】** 记球心为 $p_0$，单位球面为 $\mathbb S^2$，则

   $$
   M(r)=\frac1{4\pi}\int_{\mathbb S^2}f(p_0+r\omega)\,\mathrm{d}\sigma(\omega).
   $$

   对 $0<r<R$，连续偏导允许积分号下求导，且面积缩放给出

   $$
   M'(r)=\frac1{4\pi r^2}\iint_{S_r}\nabla f\cdot\boldsymbol n\,\mathrm{d} S
   =\frac1{4\pi r^2}\iiint_{B_r}\Delta f\,\mathrm{d} V=0.
   $$

   故 $M$ 在 $(0,R)$ 上为常数；由连续性延至 $R$，在 $(0,R]$ 上与 $r$ 无关。又 $r\downarrow0$ 时由连续性得该常数为 $f(p_0)$。
