---
title: "2016 年春季学期数学分析 B2 第三次测试试卷及参考解答"
---

# 2016 年春季学期数学分析 B2 第三次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2016-spring-test3) / [答案](/math/mathematical-analysis-b2/2016-spring-test3-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2016-spring-test3-with-answers.pdf) · [⬇️ 下载 PDF（86 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2016-spring-test3-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2016-spring-test3/2016-spring-test3.tex) · [🗂️ 原合集（第 13-14 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

1. （50分，每小题10分）计算题。

   - (1) 求第二型曲线积分 $\displaystyle\oint_{L^+}y\,\mathrm{d} x+|y-x|\,\mathrm{d} y+z\,\mathrm{d} z$，其中 $L^+$ 为球面 $x^2+y^2+z^2=1$ 与球面 $x^2+y^2+z^2=2z$ 的交线，其方向为与 $z$ 轴正向满足右手法则。

     **【解答】** 两球面相交于 $z=1/2,\ x^2+y^2=3/4$。取正向参数
     $x=r\cos t,y=r\sin t,z=1/2$，$r=\sqrt3/2$，$0\le t\le2\pi$。
     $\mathrm dz=0$，而

     $$
     \oint y\,\mathrm dx=-r^2\int_0^{2\pi}\sin^2t\,\mathrm dt=-\frac{3\pi}4.
     $$

     另一个积分为 $r^2\int_0^{2\pi}|\sin t-\cos t|\cos t\,\mathrm dt$；其被积函数在 $t\mapsto t+\pi$ 下变号，故为零。总积分为 $-3\pi/4$。

   - (2) 利用第二型曲线积分计算心脏线 $\begin{cases}x=a(2\cos t-\cos2t),\\y=a(2\sin t-\sin2t)\end{cases}$ 所围成的平面图形的面积。

     **【解答】** 先设 $a>0$，取 $t\in[0,2\pi]$。平移到尖点 $(a,0)$，记 $X=x-a$、$Y=y$，则

     $$
     X+iY=-a(e^{it}-1)^2=2a(1-\cos t)e^{it}.
     $$

     设 $r(t)=2a(1-\cos t)$。因为 $r(t)>0$ 于 $(0,2\pi)$，曲线在每个这样的极角恰有一个点，并在两端同归于尖点，故是正向的简单闭曲线。为处理尖点，对 $0<\varepsilon<\pi$，取 $\varepsilon\le t\le2\pi-\varepsilon$ 的曲线段，以两条径向线段与尖点相连。这个分段光滑边界围成的区域随 $\varepsilon\downarrow0$ 穷尽原区域的内部。两径向线段上 $X\,dY-Y\,dX=0$，曲线段上 $X\,dY-Y\,dX=r(t)^2dt$。于是应用 Green 公式并取极限，

     $$
     |D|=\frac12\oint (X\,dY-Y\,dX)
     =2a^2\int_0^{2\pi}(1-2\cos t+\cos^2t)\,dt=6\pi a^2.
     $$

     当 $a<0$ 时，曲线是参数 $|a|$ 对应曲线旋转 $\pi$ 的结果，面积仍为 $6\pi a^2$；$a=0$ 时退化为一点，面积为零。

   - (3) 求第二型曲面积分

     $$
     \iint_{S^+}(f(x,y,z)+x)\,\mathrm{d} y\,\mathrm{d} z+(2f(x,y,z)+y)\,\mathrm{d} z\,\mathrm{d} x+(f(x,y,z)+z)\,\mathrm{d} x\,\mathrm{d} y,
     $$

     其中 $f(x,y,z)$ 为连续函数，$S^+$ 是平面 $x-y+z=1$ 在第四卦限部分的上侧。

     **【解答】** 取通常的第四卦限 $x\ge0,y\le0,z\ge0$。写 $z=1-x+y$，向上的有向面积元为 $(1,-1,1)\,dx\,dy$。点乘后 $f-2f+f=0$，其余为 $x-y+z=1$。投影三角形为 $0\le x\le1,\ x-1\le y\le0$，所以积分为 $\int_0^1(1-x)\,dx=1/2$。

   - (4) 求第二型曲面积分

     $$
     \iint_{S^+}(x+y^2)\,\mathrm{d} y\,\mathrm{d} z+(y+z^2)\,\mathrm{d} z\,\mathrm{d} x+(z+x^2)\,\mathrm{d} x\,\mathrm{d} y,
     $$

     其中 $S^+$ 为柱面 $x^2+y^2=1$ 被平面 $z=0$ 和 $z=3$ 所截部分的外侧。

     **【解答】** 圆柱闭体的体积为 $3\pi$，题给场的散度是3，总外向通量 $9\pi$。上底与下底的通量之和为 $\int_{x^2+y^2\le1}[(3+x^2)-x^2]\,\mathrm{d} x\,\mathrm{d} y=3\pi$。侧面通量为 $6\pi$。

   - (5) 求第二型曲面积分

     $$
     \iint_{S^+}\frac{x\,\mathrm{d} y\,\mathrm{d} z+y\,\mathrm{d} z\,\mathrm{d} x+z\,\mathrm{d} x\,\mathrm{d} y}{(x^2+y^2+z^2)^{3/2} },
     $$

     其中 $S^+$ 是有界光滑闭曲面的外侧，且原点不在曲面 $S^+$ 上。

     **【解答】** 令 $\boldsymbol F=\boldsymbol r/r^3$，在 $r>0$ 有
     $\nabla\cdot\boldsymbol F=3r^{-3}-3r^{-5}r^2=0$。
     若原点在所围区域 $\Omega$ 外，散度定理直接给积分 $0$。
     若原点在内，取闭小球 $\overline B_\varepsilon(0)\subset\Omega$。在挖球区域应用散度定理，内边界法向为 $-\boldsymbol r/\varepsilon$，其通量为
     $-\varepsilon^{-2}\cdot4\pi\varepsilon^2=-4\pi$。
     因此外边界通量为 $4\pi$。答案为原点在内 $4\pi$、在外 $0$。

2. （15分）已知 $\boldsymbol a,\boldsymbol b$ 是常向量，且 $\boldsymbol a\times\boldsymbol b=(1,1,1)$，$\boldsymbol r=(x,y,z)$。求向量场 $\boldsymbol A=(\boldsymbol a\cdot\boldsymbol r)\boldsymbol b$ 沿闭曲线 $L^+$ 的环量，其中 $L^+$ 为球面 $x^2+y^2+z^2=1$ 与平面 $x+y+z=0$ 的交线，其方向为与 $z$ 轴正向满足右手法则。

   **【解答】** 因为 $\boldsymbol a,\boldsymbol b$ 恒定，

   $$
   \nabla\times((\boldsymbol a\cdot\boldsymbol r)\boldsymbol b)
    =\boldsymbol a\times\boldsymbol b=(1,1,1).
   $$

   交圆为半径 $1$ 的大圆。取其平面圆盘 $D$，与正向相配的单位法向为 $(1,1,1)/\sqrt3$。Stokes公式给出

   $$
   \oint_L\boldsymbol A\cdot\mathrm d\boldsymbol r
    =\iint_D\sqrt3\,\mathrm dS=\sqrt3\pi.
   $$

3. （15分）设 $f,g$ 为有连续导数的函数，$f(0)=g(0)=1$，且向量场

   $$
   \boldsymbol F(x,y,z)=(yf(x),f(x)+zg(y),g(y))
   $$

   是保守场，求 $f,g$ 以及向量场 $\boldsymbol F(x,y,z)$ 的势函数。

   **【解答】** 旋度为零给出 $g'(y)=g(y)$、$f'(x)=f(x)$。由初值 $f(0)=g(0)=1$ 得 $f(x)=e^x,\ g(y)=e^y$。代入后原场为 $\nabla(ye^x+ze^y)$，故确实保守，所得函数满足全部条件。

   求导核对 $\varphi=ye^x+ze^y$ 的三个偏导分别为 $ye^x,e^x+ze^y,e^y$，故全部势为 $\varphi+C$。

4. （20分）设函数 $\varphi(x)$ 有连续的导数，在围绕原点的任意逐段光滑的简单闭曲线 $C$ 上，曲线积分
   $\displaystyle\oint_{C^+}\frac{2xy\,\mathrm{d} x+\varphi(x)\,\mathrm{d} y}{x^4+y^2}$ 的值为常数。

   - (1) 设 $L^+$ 为正向闭曲线 $(x-2)^2+y^2=1$，在不求出 $\varphi(x)$ 的情况下，求

     $$
     \oint_{L^+}\frac{2xy\,\mathrm{d} x+\varphi(x)\,\mathrm{d} y}{x^4+y^2};
     $$

     **【解答】** 记 $\omega=P\,\mathrm dx+Q\,\mathrm dy$，$H=Q_x-P_y$。它在原点外连续。
     若某 $p\ne0$ 有 $H(p)\ne0$，取不含原点的小圆盘 $D$，使 $H$ 在 $D$ 上严格同号。可以作两条包围原点的正向简单闭曲线，它们在 $D$ 外重合，在 $D$ 内的两条弧围成正面积小区域 $E$。这种局部改弧保持原点在内部。由题设，两条曲线积分相等，公共部分抵消后由Green公式得
     $0=\pm\iint_EH\,\mathrm dx\,\mathrm dy$，与严格同号矛盾。因此 $H=0$。
     目标圆 $(x-2)^2+y^2=1$ 的闭圆盘不含原点，故Green公式直接给其积分为 $0$。全过程无需求出 $\varphi$。

   - (2) 求函数 $\varphi(x)$；

     **【解答】** 闭性给出

     $$
     \varphi'(x)(x^4+y^2)-4x^3\varphi(x)=2x(x^4-y^2).
     $$

     对每个 $x$ 比较 $y^2$ 系数得 $\varphi'=-2x$，故 $\varphi=-x^2+C$。代回得到 $-4Cx^3=0$，所以 $C=0$，即 $\varphi(x)=-x^2$。
     此函数确实满足原题条件：在原点外，微分式等于全局连续辐角函数 $\arg(y+ix^2)$ 的微分（取值在 $[0,\pi]$，局部在非零实轴处光滑延拓），故任意闭曲线积分均为零。

   - (3) 设 $C^+$ 是围绕原点的正向光滑简单闭曲线，求

     $$
     \oint_{C^+}\frac{2xy\,\mathrm{d} x+\varphi(x)\,\mathrm{d} y}{x^4+y^2}.
     $$

     **【解答】** 用第(2)问的 $\varphi(x)=-x^2$。在去原点平面上 $x^2+iy$ 避开非正实轴，故 $\theta=\operatorname{Arg}(x^2+iy)$ 可取光滑单值分支，并有

     $$
     \,\mathrm{d}\theta=\frac{x^2\,\mathrm{d} y-2xy\,\mathrm{d} x}{x^4+y^2}.
     $$

     被积形式为 $-\,\mathrm{d}\theta$。其沿任意闭合曲线积分为零，特别对题给 $C^+$ 也为零。
