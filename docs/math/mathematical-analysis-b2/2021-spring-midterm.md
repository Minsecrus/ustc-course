---
title: "2021 年春季学期数学分析 B2 期中试卷"
---

# 2021 年春季学期数学分析 B2 期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b2/2021-spring-midterm-answers) / [试题+答案](/math/mathematical-analysis-b2/2021-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2021-spring-midterm.pdf) · [⬇️ 下载 PDF（54 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2021-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2021-spring-midterm/2021-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2021-spring-midterm.pdf) · [🗂️ 原合集（第 10-12 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

1.

   1. 求极限 $\displaystyle\lim_{x^2+y^2\to\infty}\frac{x^2+y^2}{x^4+y^4}$。

   2. 求 $f(x,y)=(x+y)^3$ 在区域 $D=[-1,1]\times[-1,1]$ 上的积分。

   3. 求向量 $\vec a=\vec i+\vec j+\vec k$ 与 $\vec b=\vec i+2\vec j+3\vec k$ 的叉乘 $\vec a\times\vec b$。

   4. 求 $f(x,y)=\mathrm{e}^{x+y}$ 在原点的 4 阶 Taylor 展开式。

2. 设 $f(x,y)$ 有 2 阶连续偏导数，$\dfrac{\partial f}{\partial y}\ne0$，求 $f(x,y)=0$ 确定的隐函数 $y=\varphi(x)$ 的二阶导数（用 $f$ 的各阶导数表示）。

3. 计算积分 $\displaystyle I=\int_V(x^2+y^2+z^2)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z$，其中 $V=\left\{(x,y,z)\;\middle|\;\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}\le1,\ x,y,z\ge0\right\}$。

4. 设 $x,y,z\ge0$，$x+y+z=1$，试用 Lagrange 乘数法求 $f(x,y,z)=x^ay^bz^c$（$a,b,c>0$）的最大值。

5. 设参数变换 $u=u(x,y)$，$v=v(x,y)$ 有二阶连续的导数，并满足

   $$
   \frac{\partial u}{\partial x}=\frac{\partial v}{\partial y},\qquad\frac{\partial u}{\partial y}=-\frac{\partial v}{\partial x},
   $$

   证明对任意二阶连续可微函数 $z=f(x,y)$，有

   $$
   \frac{\partial^2z}{\partial x^2}+\frac{\partial^2z}{\partial y^2}=\left(\left(\frac{\partial u}{\partial x}\right)^2+\left(\frac{\partial u}{\partial y}\right)^2\right)\left(\frac{\partial^2z}{\partial u^2}+\frac{\partial^2z}{\partial v^2}\right).
   $$

6.

   1. 求椭球 $\dfrac{x^2}9+\dfrac{y^2}{16}+\dfrac{z^2}{25}=1$ 在点 $M_0\left(\sqrt3,\dfrac{4\sqrt3}3,\dfrac{5\sqrt3}3\right)$ 的切平面 $\Pi$；

   2. 设 $V$ 是切平面 $\Pi$ 与三个坐标平面围成的区域，求积分 $\displaystyle I=\iiint_Vx\left(\sqrt3-\frac y4-\frac z5\right)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z$。

7. 设 $A,B,C$ 是平面上不共线的三点，且三角形 $\triangle ABC$ 有一个内角 $\ge120^\circ$。考虑平面上如下函数

   $$
   f(P)=|\overrightarrow{PA}|+|\overrightarrow{PB}|+|\overrightarrow{PC}|.
   $$

   1. 证明函数 $f(P)$ 可以在平面上取到最小值。

   2. 求函数 $f(P)$ 在可微点的梯度。

   3. 证明函数 $f(P)$ 没有驻点，求函数的最小值并说明理由。

8. 设 $f$ 是定义在 $D=\{(x,y)\mid x^2+y^2<1\}$ 上的三阶连续可微函数，且 $f(0,0)=0$。

   1. 证明存在 $D$ 上 2 阶连续可微函数 $g_1,g_2$ 满足 $f(x,y)=xg_1(x,y)+yg_2(x,y)$。

   2. 又设 $\nabla f(0,0)=0$，且

      $$
      \det\begin{pmatrix}\dfrac{\partial^2f}{\partial x^2}&\dfrac{\partial^2f}{\partial x\partial y}\\[2ex]\dfrac{\partial^2f}{\partial x\partial y}&\dfrac{\partial^2f}{\partial y^2}\end{pmatrix}(0,0)<0,
      $$

      证明在原点的一个邻域内存在变换 $x=x(u,v)$，$y=y(u,v)$ 使得 $f(x(u,v),y(u,v))=u^2-v^2$。
