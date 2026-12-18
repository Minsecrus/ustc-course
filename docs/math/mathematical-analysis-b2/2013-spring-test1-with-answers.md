---
title: "2013 年春季学期数学分析 B2 第一次测试试卷及参考解答"
---

# 2013 年春季学期数学分析 B2 第一次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2013-spring-test1) / [答案](/math/mathematical-analysis-b2/2013-spring-test1-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2013-spring-test1-with-answers.pdf) · [⬇️ 下载 PDF（82 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2013-spring-test1-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2013-spring-test1/2013-spring-test1.tex) · [🗂️ 原合集（第 1-2 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

1. （20分，每小题10分）下面两个函数在原点的连续性如何？偏导数是否存在？是否可微？（要说明理由）

   1. $\displaystyle f(x,y)=\begin{cases}\dfrac{x^3y}{x^6+y^2},&(x,y)\ne(0,0),\\0,&(x,y)=(0,0).\end{cases}$

      **【解答】** **连续性。**沿 $y=x^3$，$x\ne0$ 时 $f(x,x^3)=1/2$；沿 $y=0$ 时 $f(x,0)=0$。故二元极限不存在，特别不等于 $f(0,0)=0$，所以原点不连续。

      **偏导数。**因 $f(h,0)=f(0,h)=0$，按定义

      $$
      f_x(0,0)=\lim_{h\to0}\frac{f(h,0)-f(0,0)}h=0,\qquad
      f_y(0,0)=\lim_{h\to0}\frac{f(0,h)-f(0,0)}h=0.
      $$

      故两个偏导都存在。

      **可微性。**可微必连续，而本函数在原点不连续，故不可微。直接按定义也可检验：偏导为零，唯一候选微分为零，但

      $$
      \frac{f(h,h^3)}{\sqrt{h^2+h^6} }
      =\frac1{2|h|\sqrt{1+h^4} }\to+\infty,
      $$

      不能满足微分余项除以距离趋零的要求。

   2. $\displaystyle f(x,y)=\begin{cases}xy\sin\dfrac{1}{x^2+y^2},&(x,y)\ne(0,0),\\0,&(x,y)=(0,0).\end{cases}$

      **【解答】** **连续性。**记 $r=\sqrt{x^2+y^2}$。有
      $|f(x,y)|\le|xy|\le r^2/2\to0=f(0,0)$，故在原点连续。

      **偏导数。**由于 $f(h,0)=f(0,h)=0$，两偏导差商均为零，故
      $\boxed{f_x(0,0)=f_y(0,0)=0}$。

      **可微性。**由偏导值，取线性映射 $L(x,y)=0$。对 $r>0$，

      $$
      \frac{|f(x,y)-f(0,0)-L(x,y)|}{r}
      \le\frac{|xy|}{r}\le\frac r2\to0.
      $$

      所以原点可微，$\boxed{\,\mathrm{d} f(0,0)=0}$。

2. （15分）设 $D=\{(x,y)\mid x>0,\ y>0\}$。求函数 $\displaystyle f(x,y)=xy+\frac{50}{x}+\frac{20}{y}$ 在区域 $D$ 上的极值，并说明所求极值是否为最值。

   **【解答】** **极值。**驻点满足

   $$
   y-\frac{50}{x^2}=0,\qquad x-\frac{20}{y^2}=0.
   $$

   由 $yx^2=50,xy^2=20$ 得 $x/y=5/2$，故唯一驻点为 $(5,2)$。此处

   $$
   H_f(5,2)=
   \begin{pmatrix}4/5&1\\1&5\end{pmatrix},
   \qquad \det H_f=3>0,
   $$

   正定，故为严格极小值点，极小值 $\boxed{30}$。域内光滑函数的极值点必须是驻点，所以没有其他极值点，尤其没有极大值点。

   **是否为最值。**对 $x,y>0$，由AM--GM，

   $$
   f(x,y)\ge3\sqrt[3]{xy\cdot\frac{50}{x}\cdot\frac{20}{y} }=30.
   $$

   等号当且仅当 $xy=50/x=20/y$，解得 $x=5,y=2$。故该极小值是唯一的全局最小值，最小值为 $\boxed{30}$。结合前问无极大值，也无最大值。

3. （10分）用 Lagrange 乘数法求抛物线 $y=(x-\sqrt{2})^2$ 上的点到原点的最小距离。

   **【解答】** 令 $F=x^2+y^2$，约束 $g=y-(x-\sqrt2)^2=0$。因 $\nabla g\ne0$，Lagrange方程 $\nabla F=\lambda\nabla g$ 为

   $$
   2x=-2\lambda(x-\sqrt2),\qquad2y=\lambda.
   $$

   令 $t=x-\sqrt2$，利用 $y=t^2$，得到

   $$
   2t^3+t+\sqrt2
   =\left(t+\frac1{\sqrt2}\right)(2t^2-\sqrt2t+2)=0.
   $$

   二次因子判别式为 $-14$，故唯一实根为 $t=-1/\sqrt2$，对应 $(x,y)=(1/\sqrt2,1/2)$。
   沿抛物线 $F=x^2+(x-\sqrt2)^4\to\infty$ 当 $|x|\to\infty$，所以最小值存在；唯一候选即最小值点。因此
   $\boxed{d_{\min}=\sqrt{1/2+1/4}=\sqrt3/2}$。

4. （20分）求常数 $c$ 使得变换 $\begin{cases}u=2x+y,\\v=x+cy\end{cases}$ 将方程

   $$
   2\frac{\partial^2z}{\partial x^2}-5\frac{\partial^2z}{\partial x\partial y}+2\frac{\partial^2z}{\partial y^2}=0
   $$

   简化为 $\displaystyle\frac{\partial^2z}{\partial u\partial v}=0$，其中二阶偏导数都连续。

   **【解答】** 变换的Jacobian为 $2c-1$，必须非零。链式法则给出

   $$
   z_{xx}=4z_{uu}+4z_{uv}+z_{vv},\qquad
   z_{xy}=2z_{uu}+(2c+1)z_{uv}+cz_{vv},
   $$

   $$
   z_{yy}=z_{uu}+2cz_{uv}+c^2z_{vv}.
   $$

   代入后原式为

   $$
   (3-6c)z_{uv}+(2c^2-5c+2)z_{vv}=0.
   $$

   需 $(2c-1)(c-2)=0$ 且 $3-6c\ne0$，故 $\boxed{c=2}$。此时变换可逆，方程等价于 $-9z_{uv}=0$，即 $z_{uv}=0$。

5. （15分）设 $f(x,y)$ 在区域 $D$ 上有二阶偏导数，且二阶偏导数都为0。求证：$f(x,y)$ 是至多一次函数，即存在常数 $a,b,c$，使得 $f(x,y)=ax+by+c$。

   **【解答】** “区域”按开连通集理解。在任意含于 $D$ 的开矩形内，对 $h=f_x$ 有 $h_x=h_y=0$，沿水平和竖直线分别用一元中值定理，知 $h$ 为常数。同理 $f_y$ 局部为常数。因此 $f_x,f_y$ 在 $D$ 上局部常值；连通性使其全域分别为常数 $a,b$。
   再令 $g=f-ax-by$，则 $g_x=g_y=0$，同一局部常值及连通性论证给出 $g\equiv c$。故
   $\boxed{f(x,y)=ax+by+c}$。

6. （10分）设 $z=z(x,y)$ 是由方程 $ax+by+cz=\varphi(x^2+y^2+z^2)$ 所确定的隐函数，其中 $\varphi$ 是一个可微的一元函数，$a,b,c$ 是常数。求证：

   $$
   (cy-bz)\frac{\partial z}{\partial x}+(az-cx)\frac{\partial z}{\partial y}=bx-ay.
   $$

   **【解答】** 记 $s=x^2+y^2+z^2$、$\Phi=\varphi'(s)$、$D_0=c-2z\Phi$。在题设隐函数可求偏导处，对方程求导得

   $$
   D_0z_x=2x\Phi-a,\qquad D_0z_y=2y\Phi-b.
   $$

   若 $D_0\ne0$，则

   $$
   \begin{aligned}
   D_0\bigl[(cy-bz)z_x+(az-cx)z_y\bigr]
   &=(cy-bz)(2x\Phi-a)+(az-cx)(2y\Phi-b)\\
   &=(bx-ay)(c-2z\Phi)=D_0(bx-ay).
   \end{aligned}
   $$

   除以 $D_0$ 得目标等式。
   若 $D_0=0$，上述求导关系给出
   $a=2x\Phi,\ b=2y\Phi,\ c=2z\Phi$，故
   $cy-bz=az-cx=bx-ay=0$，目标等式仍成立。
   因此

   $$
   \boxed{(cy-bz)z_x+(az-cx)z_y=bx-ay}.
   $$

7. （10分）设 $P_n=(x_n,y_n),\ n=1,2,\ldots$ 是平面上的一个有界点列。求证：$\{P_n\}$ 有收敛的子列。

   **【解答】** 点列有界，故实数列 $x_n,y_n$ 均有界。由一维Bolzano--Weierstrass定理，取 $x_{n_k}\to x_*$。再从有界列 $y_{n_k}$ 中取子列 $y_{n_{k_j} }\to y_*$；同时 $x_{n_{k_j} }\to x_*$。因此

   $$
   \|P_{n_{k_j} }-(x_*,y_*)\|
   \le|x_{n_{k_j} }-x_*|+|y_{n_{k_j} }-y_*|\to0.
   $$

   故原点列有收敛子列。
