---
title: "2014 年春季学期数学分析 B2 期末试卷及参考解答"
---

# 2014 年春季学期数学分析 B2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2014-spring-final) / [答案](/math/mathematical-analysis-b2/2014-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2014-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（78 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2014-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2014-spring-final/2014-spring-final.tex)

</div>

1. （20分，每小题10分）计算下列各题：

   - (1) 计算 $\mathbb{R}^3$ 上的向量场 $\boldsymbol V=(x^2+2y,z^3-2x,y^2+z)$ 的旋度和散度；

     **【解答】** **旋度.**
     记 $\nabla\times\boldsymbol V=(C_1,C_2,C_3)$。逐分量有

     $$
     \begin{aligned}
     C_1&=\partial_y(y^2+z)-\partial_z(z^3-2x)=2y-3z^2,\\
     C_2&=\partial_z(x^2+2y)-\partial_x(y^2+z)=0,\\
     C_3&=\partial_x(z^3-2x)-\partial_y(x^2+2y)=-4.
     \end{aligned}
     $$

     故 $\nabla\times\boldsymbol V=(2y-3z^2,0,-4)$。

     **散度.**
     按题面所列三个分量依次求偏导，

     $$
     \operatorname{div}\boldsymbol V=
     \frac{\partial(x^2+2y)}{\partial x}+
     \frac{\partial(z^3-2x)}{\partial y}+
     \frac{\partial(y^2+z)}{\partial z}=2x+1 .
     $$

   - (2) 计算二重积分 $\displaystyle\iint_D\arctan\frac yx\,\mathrm{d} x\,\mathrm{d} y$，其中 $D$ 为 $x^2+y^2=4$（$x,y>0$），$x^2+y^2=1$（$x,y>0$），与直线 $y=x$ 和 $x=0$ 所围成的闭区域。

     **【解答】** 第一象限内被积函数为极角 $\theta$，两条射线给出 $\pi/4\le\theta\le\pi/2$，两圆给出 $1\le r\le2$。在 $x=0$ 上可按内部极限赋值 $\pi/2$；这条线段不影响二重积分。因此

     $$
     \int_{\pi/4}^{\pi/2}\int_1^2\theta r\,\mathrm dr\,\mathrm d\theta
     =\frac32\cdot\frac{(\pi/2)^2-(\pi/4)^2}{2}=\frac{9\pi^2}{64}.
     $$

2. （20分）已知螺旋面 $S$ 的方程
   $\displaystyle\begin{cases}x=u\cos v,\\y=u\sin v,\\z=v\end{cases}$（$0\le u\le5,\ 0\le v\le2\pi$），试求：

   - (1) 过 $S$ 上一点 $M\left(\dfrac12,\dfrac{\sqrt3}{2},\dfrac\pi3\right)$ 的切平面方程；

     **【解答】** $M$ 对应 $(u,v)=(1,\pi/3)$。两个切向量为

     $$
     \boldsymbol r_u=(\cos v,\sin v,0),\qquad
     \boldsymbol r_v=(-u\sin v,u\cos v,1),
     $$

     故 $\boldsymbol r_u\times\boldsymbol r_v=(\sin v,-\cos v,u)$，在 $M$ 处为 $(\sqrt3/2,-1/2,1)\ne0$。切平面为

     $$
     \frac{\sqrt3}{2}(x-\tfrac12)-\frac12(y-\tfrac{\sqrt3}{2})+(z-\tfrac\pi3)=0,
     $$

     即 $\boxed{\sqrt3x-y+2z=2\pi/3}$。

   - (2) 计算曲线积分 $\displaystyle\int_L\frac{z^2}{x^2+y^2}\,\mathrm{d} l$，其中 $L$ 是 $S$ 上参数 $u=5$ 对应的曲线。

     **【解答】** 曲线参数为 $(5\cos v,5\sin v,v)$，$0\le v\le2\pi$。
     有 $\,\mathrm{d} l=\sqrt{26}\,\mathrm{d} v$，且 $x^2+y^2=25$。故

     $$
     \int_L\frac{z^2}{x^2+y^2}\,\mathrm{d} l
     =\frac{\sqrt{26} }{25}\int_0^{2\pi}v^2\,\mathrm{d} v
     =\boxed{\frac{8\sqrt{26}\pi^3}{75} }.
     $$

3. （20分）试将函数
   $\displaystyle f(x)=\begin{cases}1,&|x|\le\pi/2,\\0,&\pi/2<|x|\le\pi\end{cases}$
   展开成 Fourier 级数，并求 $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1} }{2n-1}$。

   **【解答】** **Fourier 级数.**
   由偶性 $b_n=0$，且

   $$
   a_0=\frac1\pi\int_{-\pi/2}^{\pi/2}1\,\mathrm{d} x=1,\qquad
   a_n=\frac2\pi\int_0^{\pi/2}\cos(nx)\,\mathrm{d} x
   =\frac{2\sin(n\pi/2)}{\pi n}.
   $$

   故Fourier级数为

   $$
   \boxed{\frac12+\frac2\pi\sum_{k=1}^\infty
   \frac{(-1)^{k-1}\cos((2k-1)x)}{2k-1} }.
   $$

   由Dirichlet定理，连续点处和为 $f(x)$，跳点 $\pm\pi/2$ 处和为 $1/2$；周期端点 $\pm\pi$ 处和为 $0$。

   **求和.**
   在连续点 $x=0$ 代入Fourier展开：

   $$
   1=\frac12+\frac2\pi\sum_{k=1}^\infty\frac{(-1)^{k-1} }{2k-1}.
   $$

   故 $\boxed{\sum_{k=1}^\infty(-1)^{k-1}/(2k-1)=\pi/4}$。

4. （20分，每小题10分）

   - (1) 计算积分 $\displaystyle\int_0^{+\infty}\frac{e^{-ax^2}-e^{-bx^2} }{x^2}\,\mathrm{d} x$，其中常数 $b>a>0$；

     **【解答】** 对 $x>0$，

     $$
     \frac{e^{-ax^2}-e^{-bx^2} }{x^2}=\int_a^be^{-tx^2}\,\mathrm{d} t.
     $$

     由非负性，Tonelli定理允许换序：

     $$
     I=\int_a^b\int_0^\infty e^{-tx^2}\,\mathrm{d} x\,\mathrm{d} t
     =\frac{\sqrt\pi}{2}\int_a^bt^{-1/2}\,\mathrm{d} t
     =\boxed{\sqrt\pi(\sqrt b-\sqrt a)}.
     $$

     由于 $b>a>0$，结果有限，原积分收敛。

   - (2) 利用 Euler 积分计算：$\displaystyle\int_0^2 x^2\sqrt{4-x^2}\,\mathrm{d} x$。

     **【解答】** 令 $x=2\sqrt t$，则所求为 $8\int_0^1 t^{1/2}(1-t)^{1/2}\,\mathrm{d} t=8B(3/2,3/2)$。因 $\Gamma(3/2)=\sqrt\pi/2$ 且 $\Gamma(3)=2$，结果是 $\pi$。

5. （20分）给定 $\mathbb{R}^3$ 中 $n$ 个固定点 $M_i,\ i=1,2,\ldots,n$，考察向量函数

   $$
   \boldsymbol F(x,y,z)=\sum_{i=1}^n\nabla\left(-\frac{\gamma_i}{4\pi r_i}\right),
   $$

   其中 $\gamma_i>0$ 为正的常数，$r_i$ 为点 $M(x,y,z)$ 到固定的 $M_i$ 的距离。已知光滑封闭曲面 $S$ 所围成的区域的内部包含了这 $n$ 个固定点，试求：$\boldsymbol F$ 穿过曲面 $S$ 的通量。

   **【解答】** 按外法向计算。记 $\boldsymbol r_i=M-M_i$，则

   $$
   \boldsymbol F_i=\nabla\left(-\frac{\gamma_i}{4\pi r_i}\right)
   =\frac{\gamma_i}{4\pi}\frac{\boldsymbol r_i}{r_i^3},
   \qquad \nabla\cdot\boldsymbol F_i=0\quad(r_i>0).
   $$

   对每个 $i$，取以 $M_i$ 为中心、完全含于 $\Omega$ 的小球 $B_\varepsilon(M_i)$。对 $\boldsymbol F_i$ 在挖去此球的区域用散度定理，得 $S$ 上外向通量等于小球向外通量。球面上
   $\boldsymbol F_i\cdot\boldsymbol n=\gamma_i/(4\pi\varepsilon^2)$，故通量为 $\gamma_i$。按线性性相加，

   $$
   \boxed{\iint_S\boldsymbol F\cdot\boldsymbol n\,\mathrm{d} S=\sum_{i=1}^n\gamma_i}.
   $$

   各项分别挖孔的证明也适用于固定点重合的情形；等价地可先把重合点的系数相加。
