---
title: "2020 年春季学期数学分析 B2 第 8–9 章测试试卷及参考解答"
---

# 2020 年春季学期数学分析 B2 第 8–9 章测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2020-spring-test-ch8-9) / [答案](/math/mathematical-analysis-b2/2020-spring-test-ch8-9-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-test-ch8-9-with-answers.pdf) · [⬇️ 下载 PDF（75 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-test-ch8-9-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2020-spring-test-ch8-9/2020-spring-test-ch8-9.tex) · [🗂️ 原合集（第 3-5 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

1. （15分）求直线 $L_1:\begin{cases}x+y=0,\\2x-z-1=0\end{cases}$ 绕直线
   $\displaystyle L_2:x=-y=\frac{z-1}{2}$ 旋转所得的旋转面的方程。

   **【解答】** 两直线均以 $\boldsymbol d=(1,-1,2)$ 为方向，分别通过 $(0,0,-1)$ 和 $(0,0,1)$。其距离平方为 $4-16/6=4/3$。绕 $L_2$ 整周旋转得到到该轴距离平方为 $4/3$ 的柱面，即

   $$
   6[x^2+y^2+(z-1)^2]-[x-y+2(z-1)]^2=8.
   $$

2. （15分）设

   $$
   f(x,y)=\begin{cases}\left(a\sqrt{|x|}+x^2+y^2+b\right)\dfrac{\sin(xy^2)}{x^2+y^4},&x^2+y^2\ne0,\\0,&x^2+y^2=0.\end{cases}
   $$

   试问：

   - (1) 当 $a,b$ 为何值时，$f(x,y)$ 在原点处连续？

     **【解答】** 由 $|\sin(xy^2)|\le|x|y^2\le(x^2+y^4)/2$，

     $$
     |f(x,y)|\le\frac12(|a|\sqrt{|x|}+x^2+y^2+|b|).
     $$

     若 $b=0$，右侧趋零，故连续。沿 $x=t^2,y=t$，

     $$
     f(t^2,t)=(a|t|+t^4+t^2+b)\frac{\sin(t^4)}{2t^4}\to b/2.
     $$

     连续要求极限为零，故 $b=0$。因此当且仅当 $b=0$ 连续，$a$ 任意。

   - (2) 当 $a,b$ 为何值时，$f(x,y)$ 在原点处可微？

     **【解答】** 可微先要求 $b=0$。两坐标轴上 $f=0$，故 $f_x(0,0)=f_y(0,0)=0$。可微要求 $f=o(r)$，其中 $r=\sqrt{x^2+y^2}$。
     若 $a=0$，则 $|f|\le r^2/2=o(r)$，可微。
     若 $a\ne0$，沿 $x=t^2,y=t$，

     $$
     \frac{f(t^2,t)}{\sqrt{t^4+t^2} }\to\frac a2\ne0,
     $$

     不可微。因此充要条件为 $a=b=0$，此时微分为零。

3. （10分）设 $z=z(x,y)$ 有二阶连续偏导数，变换 $\begin{cases}u=x+a\sqrt y,\\v=x+2\sqrt y\end{cases}$
   把方程

   $$
   \frac{\partial^2z}{\partial x^2}-y\frac{\partial^2z}{\partial y^2}-\frac12\frac{\partial z}{\partial y}=0
   $$

   化为 $\displaystyle\frac{\partial^2z}{\partial u\partial v}=0$，试确定 $a$ 的值。

   **【解答】** 在 $y>0$ 写 $z=Z(u,v)$。有

   $$
   z_{xx}=Z_{uu}+2Z_{uv}+Z_{vv},\qquad
    z_y=\frac a{2\sqrt y}Z_u+\frac1{\sqrt y}Z_v,
   $$

   $$
   y z_{yy}=\frac{a^2}{4}Z_{uu}+aZ_{uv}+Z_{vv}
    -\frac a{4\sqrt y}Z_u-\frac1{2\sqrt y}Z_v.
   $$

   因此

   $$
   z_{xx}-yz_{yy}-\tfrac12z_y
    =(1-a^2/4)Z_{uu}+(2-a)Z_{uv}.
   $$

   要仅剩非零倍数的 $Z_{uv}$，须 $a=\pm2$。变换Jacobian为 $(2-a)/(2\sqrt y)$，故 $a=2$ 不可取，$a=-2$ 时式子为 $4Z_{uv}$。答案为 $a=-2$。

4. （20分）设

   $$
   f(x,y)=\begin{cases}\dfrac{x^5}{(y-x^2)^2+x^6},&x^2+y^2\ne0,\\0,&x^2+y^2=0.\end{cases}
   $$

   - (1) 设 $\boldsymbol e=\cos\alpha\boldsymbol i+\sin\alpha\boldsymbol j$，试求使得方向导数
     $\displaystyle\left.\frac{\partial f}{\partial\boldsymbol e}\right|_{(0,0)}\ne0$ 为最大值的 $\alpha_0$；

     **【解答】** 令 $c=\cos\alpha,s=\sin\alpha$。方向差商为

     $$
     \frac{f(tc,ts)}t=\frac{t^2c^5}{(s-tc^2)^2+t^4c^6}.
     $$

     $s\ne0$ 时极限为零；$s=0$ 时 $c=\pm1$，差商化为 $c/(1+t^2c^2)$，极限为 $c$。最大方向导数为 $1$，在 $\alpha_0=0\pmod{2\pi}$ 取得；作为后问夹角取 $\alpha_0=0$。

   - (2) 试求过点 $M(2,-1,3)$ 与直线 $L:x-1=-y=z+2$ 相交，且与平面 $\Pi:3x-2y+z+5=0$ 的夹角为 $\alpha_0$ 的直线方程。

     **【解答】** 由第(1)问，作为线面夹角取 $\alpha_0=0$。写 $L$ 上的交点为 $Q=(1+t,-t,t-2)$。所求方向 $Q-M=(t-1,1-t,t-5)$ 应与法向量 $(3,-2,1)$ 垂直，故 $6t-10=0$。唯一解为 $t=5/3$，所得直线为

     $$
     (x,y,z)=(2,-1,3)+s(1,-1,-5),\qquad s\in\mathbb R.
     $$

5. （20分）设椭球面 $\Sigma:x^2+3y^2+z^2=1$，$\Pi$ 为椭球面在第一卦限的切平面。试求：

   - (1) 使 $\Pi$ 与三个坐标平面所围成的四面体的体积最小的切点的坐标；

     **【解答】** 切点 $(u,v,w)$ 的三个坐标为正，且 $u^2+3v^2+w^2=1$。切平面为 $ux+3vy+wz=1$，四面体体积为 $1/(18uvw)$。由算术几何平均不等式，$3u^2v^2w^2\le(1/3)^3$，等号仅在 $u^2=3v^2=w^2=1/3$ 取得。故切点为 $(1/\sqrt3,1/3,1/\sqrt3)$，最小体积为 $1/2$。

   - (2) 使 $\Pi$ 与三个坐标平面截出的三角形面积最小的切点坐标。

     **【解答】** 设切点 $(x_0,y_0,z_0)>0$。切平面为 $x_0X+3y_0Y+z_0Z=1$，截距为 $A=1/x_0,B=1/(3y_0),C=1/z_0$，三角形面积满足 $4S^2=A^2B^2+B^2C^2+C^2A^2$。
     令 $p=x_0^2,q=3y_0^2,r=z_0^2$，则 $p+q+r=1$，且

     $$
     4S^2=\frac{1+2q}{3pqr}.
     $$

     固定 $q$ 时 $pr\le(1-q)^2/4$，等号当且仅当 $p=r=(1-q)/2$。因此只需最小化 $h(q)=(1+2q)/(q(1-q)^2)$，$0<q<1$。

     $$
     \frac{h'(q)}{h(q)}=\frac2{1+2q}-\frac1q+\frac2{1-q}
      =\frac{4q^2+3q-1}{q(1-q)(1+2q)}.
     $$

     唯一临界点为 $q=1/4$，两端 $h\to\infty$，故此点给全局最小值。于是 $p=r=3/8$，所求切点为

     $$
     (x_0,y_0,z_0)=\left(\frac{\sqrt6}4,\frac{\sqrt3}6,\frac{\sqrt6}4\right).
     $$

6. （10分）设 $f(x,y,z)$ 在球体 $S:x^2+y^2+z^2\le9$ 上有连续的偏导数，且满足 $|\nabla f|\le1$ 和 $f(0,0,0)=1$。试证：

   $$
   |f(x,y,z)|\le4,\qquad(x,y,z)\in S.
   $$

   **【解答】** 设 $P$ 在题给球体内。线段 $tP$ 在球体内，故

   $$
   |f(P)-1|\le\int_0^1|\nabla f(tP)\cdot P|\,\mathrm{d} t\le|P|\le3.
   $$

   从而 $|f(P)|\le4$。

7. （10分）设 $f(x,y)$ 有连续的偏导数，且 $f(0,1)=f(1,0)$。试证：在单位圆 $x^2+y^2=1$ 上，至少存在两个不同的点满足方程

   $$
   y\frac{\partial f}{\partial x}=x\frac{\partial f}{\partial y}.
   $$

   **【解答】** 令 $g(t)=f(\cos t,\sin t)$。则
   $g'(t)=-\sin t\,f_x+\cos t\,f_y$，所以 $g'(t)=0$ 等价于 $yf_x=xf_y$。
   题设给出 $g(0)=g(\pi/2)=g(2\pi)$。分别在 $[0,\pi/2]$ 和 $[\pi/2,2\pi]$ 用Rolle定理，得
   $t_1\in(0,\pi/2)$、$t_2\in(\pi/2,2\pi)$，使两处导数均零。
   二者属于 $(0,2\pi)$ 且不同，故对应圆周上的两个不同点，均满足所求等式。
