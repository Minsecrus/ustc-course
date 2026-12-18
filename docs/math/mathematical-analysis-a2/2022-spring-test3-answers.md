---
title: "2022 年春季学期数学分析 A2 第三次单元考试试卷参考解答"
---

# 2022 年春季学期数学分析 A2 第三次单元考试试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2022-spring-test3) / **答案** / [试题+答案](/math/mathematical-analysis-a2/2022-spring-test3-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2022-spring-test3-answers.pdf) · [⬇️ 下载 PDF（74 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2022-spring-test3-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2022-spring-test3/2022-spring-test3.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2022-spring-test3.pdf)

</div>

1. 计算下列各题（50 分）：

   - (a) 由 $r=1/\theta$、$r'=-1/\theta^2$，

     $$
     \,\mathrm{d} s=\sqrt{r^2+(r')^2}\,\,\mathrm{d}\theta
     =\frac{\sqrt{\theta^2+1} }{\theta^2}\,\,\mathrm{d}\theta.
     $$

     又 $(x^2+y^2)^{3/2}=r^3=\theta^{-3}$，故

     $$
     I=\int_{\sqrt3}^{2\sqrt2}\theta\sqrt{\theta^2+1}\,\,\mathrm{d}\theta
     =\left[\frac{(\theta^2+1)^{3/2} }3\right]_{\sqrt3}^{2\sqrt2}
     =\boxed{\frac{19}3}.
     $$

   - (b) 以 $a,b>0$ 表示椭圆半轴，取 $x=a\cos t,\ y=b\sin t$，$0\le t\le\pi$，方向即逆时针上半弧。于是

     $$
     \begin{aligned}
     I&=\int_0^\pi(a^2b\cos^3t+2ab^2\sin t\cos^2t)\,\,\mathrm{d} t\\
     &=0+2ab^2\left[-\frac{\cos^3t}{3}\right]_0^\pi
     =\boxed{\frac{4ab^2}{3} }.
     \end{aligned}
     $$

   - (c) 图像曲面的面积元为 $\,\mathrm{d}\sigma=\sqrt{1+4x^2+4y^2}\,\,\mathrm{d} x\,\mathrm{d} y$。取极坐标后，

     $$
     I=\int_0^{2\pi}|\sin\theta|\,\,\mathrm{d}\theta
     \int_0^1r^3\sqrt{1+4r^2}\,\,\mathrm{d} r
     =4\int_0^1r^3\sqrt{1+4r^2}\,\,\mathrm{d} r.
     $$

     令 $u=1+4r^2$，则

     $$
     I=\frac18\int_1^5(u^{3/2}-u^{1/2})\,\,\mathrm{d} u
     =\frac18\left[\frac25u^{5/2}-\frac23u^{3/2}\right]_1^5
     =\boxed{\frac{25\sqrt5+1}{30} }.
     $$

   - (d) 以 $a,b,c>0$ 表示椭球半轴，记其内部为 $\Omega$。取 $\mathbf F=(0,0,z)$，则 $\nabla\cdot\mathbf F=1$。由 Gauss 公式（外侧），

     $$
     \iint_Sz\,\,\mathrm{d} x\,\mathrm{d} y
     =\iint_S\mathbf F\cdot\mathbf n\,\,\mathrm{d}\sigma
     =\iiint_\Omega1\,\,\mathrm{d} V
     =\boxed{\frac{4\pi abc}{3} }.
     $$

   - (e) 记 $\mathbf F=(y^2+z^2,z^2+x^2,x^2+y^2)$，则

     $$
     \nabla\times\mathbf F=2(y-z,z-x,x-y).
     $$

     取球面 $(x-2)^2+y^2+z^2=4$ 在柱内 $(x-1)^2+y^2\le1$ 的上半片 $S$，外法向为 $\mathbf n=(x-2,y,z)/2$。设观察点 $Q=(1,0,0)$，则对 $P=(x,y,z)\in S$，

     $$
     \mathbf n(P)\cdot(Q-P)=\frac{-x-2}{2}<0.
     $$

     因此从 $Q$ 看到的是外法向的反侧，外法向诱导的边界方向从该侧观察为顺时针，符合题设。计算得

     $$
     (\nabla\times\mathbf F)\cdot\mathbf n=2(z-y).
     $$

     除原点外，$S$ 投影到圆盘 $D:(x-1)^2+y^2\le1$ 上，且 $\,\mathrm{d}\sigma=2\,\,\mathrm{d} x\,\mathrm{d} y/z$。故由 Stokes 公式，

     $$
     I=\iint_D\left(4-\frac{4y}{z}\right)\,\mathrm{d} x\,\mathrm{d} y.
     $$

     这里 $z^2=4x-x^2-y^2\ge2x$，而 $y^2\le2x-x^2\le2x$，所以 $|y/z|\le1$；原点处投影的奇性不妨碍积分（可先挖去原点附近的小片再取极限，新增边界积分趋于零）。由于 $y/z$ 关于 $y$ 为奇函数且 $D$ 关于 $x$ 轴对称，

     $$
     \boxed{I=4|D|=4\pi}.
     $$

2. （15 分）

   **有势判断**：设 $\mathbf v=(P,Q,R)$，则

   $$
   R_y-Q_z=4yz-4yz=0,\quad
   P_z-R_x=2x-2x=0,\quad
   Q_x-P_y=0.
   $$

   故 $\nabla\times\mathbf v=\mathbf 0$。向量场在单连通的 $\mathbb R^3$ 上光滑，所以是有势场。

   **势函数**：由 $\varphi_x=2xz$，可写 $\varphi=x^2z+g(y,z)$。比较 $\varphi_y=2yz^2$ 得 $g=y^2z^2+h(z)$；再比较

   $$
   \varphi_z=x^2+2y^2z+h'(z)=x^2+2y^2z-1
   $$

   得 $h=-z+C$。由 $\varphi(0,0,0)=0$ 得 $C=0$，故

   $$
   \boxed{\varphi=x^2z+y^2z^2-z}.
   $$

   直接求梯度即为给定向量场。

3. （15 分）

   **无源**：

   $$
   \nabla\cdot(z,x,y)=\frac{\partial z}{\partial x}
   +\frac{\partial x}{\partial y}+\frac{\partial y}{\partial z}=0,
   $$

   因此 $\mathbf v$ 是无源场。

   **向量势**：取

   $$
   \boxed{\mathbf A=\frac13(xz-y^2,\ xy-z^2,\ yz-x^2)}.
   $$

   三个分量均为二次多项式，且

   $$
   \nabla\times\mathbf A
   =\frac13\bigl(z-(-2z),\,x-(-2x),\,y-(-2y)\bigr)
   =(z,x,y)=\mathbf v.
   $$

   故它是所求向量势。

4. （10 分）

   由 $\nabla\cdot(\nabla\times\mathbf v)=0$，

   $$
   \nabla\cdot\bigl(u(\nabla\times\mathbf v)\bigr)
   =\nabla u\cdot(\nabla\times\mathbf v).
   $$

   设 $u|_{\partial\Omega}=C$。两次应用 Gauss 公式（散度定理），

   $$
   \begin{aligned}
   \iiint_\Omega(\nabla\times\mathbf v)\cdot\nabla u\,\,\mathrm{d} V
   &=\iint_{\partial\Omega}u(\nabla\times\mathbf v)\cdot\mathbf n\,\,\mathrm{d}\sigma\\
   &=C\iint_{\partial\Omega}(\nabla\times\mathbf v)\cdot\mathbf n\,\,\mathrm{d}\sigma\\
   &=C\iiint_\Omega\nabla\cdot(\nabla\times\mathbf v)\,\,\mathrm{d} V=0.
   \end{aligned}
   $$

5. （10 分）

   记公共部分为 $D$，其边界由有限段光滑椭圆弧组成，正向取逆时针。Green 公式给出

   $$
   |D|=\frac12\oint_{\partial D}(x\,\,\mathrm{d} y-y\,\,\mathrm{d} x).
   $$

   由对称性，坐标轴与直线 $y=\pm x$ 把 $D$ 分成面积相同的八块。在第一象限 $0\le y\le x$ 的一块中，较强的限制是 $2x^2+y^2\le4$。对这一扇形块用 Green 公式，因径向直线段上 $x\,\,\mathrm{d} y-y\,\,\mathrm{d} x=0$，只需沿从正 $x$ 轴到 $y=x$ 的椭圆弧积分。取参数 $(x,y)=(\sqrt2\cos t,2\sin t)$，$0\le t\le\arctan(1/\sqrt2)$，此时 $x\,\,\mathrm{d} y-y\,\,\mathrm{d} x=2\sqrt2\,\,\mathrm{d} t$，该块面积为 $\sqrt2\arctan\dfrac1{\sqrt2}$。故

   $$
   \boxed{|D|=8\sqrt2\arctan\frac1{\sqrt2} }.
   $$
