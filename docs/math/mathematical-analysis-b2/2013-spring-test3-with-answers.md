---
title: "2013 年春季学期数学分析 B2 第三次测试试卷及参考解答"
---

# 2013 年春季学期数学分析 B2 第三次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2013-spring-test3) / [答案](/math/mathematical-analysis-b2/2013-spring-test3-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2013-spring-test3-with-answers.pdf) · [⬇️ 下载 PDF（71 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2013-spring-test3-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2013-spring-test3/2013-spring-test3.tex)

</div>

1. （20分，每小题10分）已知向量场 $\boldsymbol v=(2xz,2yz^2,x^2+2y^2z-1)$。

   - (1) 求 $\boldsymbol v$ 的旋度 $\nabla\times\boldsymbol v$；

     **【解答】** 

     $$
     \boxed{\nabla\times\boldsymbol v
     =(4yz-4yz,\ 2x-2x,\ 0-0)=\boldsymbol0}.
     $$

   - (2) 问 $\boldsymbol v$ 是否是一个有势场？若是，求出 $\boldsymbol v$ 的一个势函数。

     **【解答】** $\boldsymbol v$ 在 $\mathbb R^3$ 上光滑且旋度为零。由于 $\mathbb R^3$ 单连通，$\boldsymbol v$ 是有势场。

     令 $\varphi=x^2z+y^2z^2-z+C$。有 $\varphi_x=2xz,\ \varphi_y=2yz^2,\ \varphi_z=x^2+2y^2z-1$，正是题给场。由于定义域 $\mathbb{R}^3$ 连通，所有势函数只相差任意常数 $C$。

2. （30分，每小题15分）

   - (1) 求向量场 $\boldsymbol v=(z,x,y)$ 沿曲线 $\boldsymbol r(t)=(a\cos t,a\sin t,at)$（$t\in[0,2\pi]$）的第二型曲线积分，$t$ 是曲线的正向参数，$a$ 为正常数；

     **【解答】** 沿曲线，
     $\boldsymbol v=(at,a\cos t,a\sin t)$，
     $\boldsymbol r'=(-a\sin t,a\cos t,a)$。故

     $$
     I=a^2\int_0^{2\pi}(-t\sin t+\cos^2t+\sin t)\,\mathrm{d} t.
     $$

     由 $\int_0^{2\pi}t\sin t\,\mathrm{d} t=[-t\cos t+\sin t]_0^{2\pi}=-2\pi$，其余两项积分为 $\pi,0$，得到 $\boxed{I=3\pi a^2}$。

   - (2) 设曲面 $S:\{z=a^2-x^2-y^2\mid x^2+y^2\le a^2\}$，$S$ 的定向与 $z$ 轴正向同向，求积分 $\displaystyle\iint_S\boldsymbol r\cdot\mathrm d\boldsymbol S$，其中 $\boldsymbol r=(x,y,z)$。

     **【解答】** 上侧向量面积元为
     $\,\mathrm{d}\boldsymbol S=(2x,2y,1)\,\mathrm{d} x\,\mathrm{d} y$。在曲面上

     $$
     \boldsymbol r\cdot\,\mathrm{d}\boldsymbol S
     =(2x^2+2y^2+z)\,\mathrm{d} x\,\mathrm{d} y
     =(a^2+x^2+y^2)\,\mathrm{d} x\,\mathrm{d} y.
     $$

     所以

     $$
     I=\int_0^{2\pi}\int_0^{|a|}(a^2+r^2)r\,\mathrm{d} r\,\mathrm{d}\theta
     =\boxed{\frac{3\pi a^4}{2} }.
     $$

     $a=0$ 的退化情形给零。

3. （15分）设 $a>b>0$，求椭圆盘 $\displaystyle\left\{(x,y)\;\middle|\;\frac{x^2}{a^2}+\frac{y^2}{b^2}\le1\right\}$ 与椭圆盘 $\displaystyle\left\{(x,y)\;\middle|\;\frac{x^2}{b^2}+\frac{y^2}{a^2}\le1\right\}$ 公共部分的面积。

   **【解答】** 区域对坐标轴及 $x=y$ 对称。扇区 $0\le\theta\le\pi/4$ 内，限制半径较小的是 $x^2/b^2+y^2/a^2\le1$，因为两二次型之差为 $(b^{-2}-a^{-2})(x^2-y^2)\ge0$。极坐标和对称性给出

   $$
   |D|=4\int_0^{\pi/4}\frac{d\theta}{\cos^2\theta/b^2+\sin^2\theta/a^2}
   =4\int_0^1\frac{dt}{b^{-2}+a^{-2}t^2}
   =4ab\arctan(b/a),
   $$

   其中 $t=\tan\theta$。分界线 $\theta=\pi/4$ 上两半径相同，对面积无影响。

4. （15分）设 $f$ 是 $(0,+\infty)$ 上的光滑函数，向量场 $\boldsymbol v=f(r)\boldsymbol r$，其中 $\boldsymbol r=(x,y,z),\ r=|\boldsymbol r|$。

   - (1) 证明：$\boldsymbol v$ 是无旋场；

     **【解答】** 在 $r>0$ 上，$\nabla f(r)=f'(r)\boldsymbol r/r$，且 $\nabla\times\boldsymbol r=0$。于是

     $$
     \nabla\times(f(r)\boldsymbol r)=\frac{f'(r)}r\boldsymbol r\times\boldsymbol r+f(r)\nabla\times\boldsymbol r=\boldsymbol0.
     $$

   - (2) 若 $\nabla\cdot\boldsymbol v=0$，求 $f$。

     **【解答】** 逐分量求导并利用 $\nabla r=(x,y,z)/r$，得 $\nabla\cdot\boldsymbol v=3f(r)+rf'(r)$。故 $(r^3 f(r))'=0$，全部解为 $f(r)=C/r^3$，$C\in\mathbb R$。代入即满足散度条件。题设排除原点，因此 $C$ 不受原点处的正则性限制。

5. （10分）设 $\boldsymbol v$ 是定义在区域 $\displaystyle\Omega=\left\{(x,y,z)\;\middle|\;\frac14<x^2+y^2+z^2<\frac54\right\}$ 上的光滑向量场，曲面
   $S=\{(x,y,z)\mid x^2+y^2+z^2=1\}$，正向为外法向。证明：
   $\displaystyle\iint_S\nabla\times\boldsymbol v\cdot\mathrm d\boldsymbol S=0$。

   **【解答】** 把球面拆成上、下闭半球，二者都继承外向定向。分别用 Stokes 定理，两通量等于 $\boldsymbol v$ 沿赤道的环量，但两个半球诱导的赤道方向相反，相加为零。所用曲面连同各自邻域均在给定球壳内，完全不需要把场延伸到球心。

6. （10分）设 $u$ 是定义在 $\mathbb{R}^3$ 上的光滑函数，$\boldsymbol v$ 是 $\mathbb{R}^3$ 上的光滑向量场，$\Omega$ 是 $\mathbb{R}^3$ 的一个有界区域，它的边界 $S=\partial\Omega$ 是光滑曲面，并且函数 $u$ 满足：$u(x,y,z)=C,\ \forall(x,y,z)\in S$，其中 $C$ 为常数。证明：

   $$
   \iiint_\Omega(\nabla\times\boldsymbol v\cdot\nabla u)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z=0.
   $$

   **【解答】** 由光滑性，
   $\nabla\cdot(\nabla\times\boldsymbol v)=0$，所以

   $$
   \nabla\cdot\bigl(u\,\nabla\times\boldsymbol v\bigr)
   =\nabla u\cdot(\nabla\times\boldsymbol v).
   $$

   两次使用散度定理，利用 $u=C$ 于 $S$，得到

   $$
   \begin{aligned}
   \iiint_\Omega(\nabla\times\boldsymbol v)\cdot\nabla u\,\mathrm{d} V
   &=\iint_Su(\nabla\times\boldsymbol v)\cdot\boldsymbol n\,\mathrm{d} S\\
   &=C\iiint_\Omega\nabla\cdot(\nabla\times\boldsymbol v)\,\mathrm{d} V
   =\boxed{0}.
   \end{aligned}
   $$
