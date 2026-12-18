---
title: "2025 年春季学期数学分析 B2 期中试卷"
---

# 2025 年春季学期数学分析 B2 期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b2/2025-spring-midterm-answers) / [试题+答案](/math/mathematical-analysis-b2/2025-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2025-spring-midterm.pdf) · [⬇️ 下载 PDF（50 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2025-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2025-spring-midterm/2025-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2025-spring-midterm.pdf)

</div>

1. 计算题（每题 10 分，共计 50 分）。

   - (1) 设 $u=\sin(x^2+e^{xy})$，求 $\dfrac{\partial u}{\partial x},\ \dfrac{\partial u}{\partial y},\ \dfrac{\partial^2u}{\partial x\partial y}$。

   - (2) 计算 $\displaystyle\int_0^1\,\mathrm{d} y\int_y^{\sqrt y}\frac{\sin x}x\,\mathrm{d} x$。

   - (3) 求函数 $u=x^2(y+z)$ 在 $\Omega=\left\{(x,y,z)\;\middle|\;\begin{array}{l}x\ge0,\ y\ge0,\ z\ge0\\ x+y+z\le1\end{array}\right\}$ 上的最值。

   - (4) 设 $\Omega$ 是球面 $x^2+y^2+z^2=1$ 与平面 $z=0$ 所围成的上半部分，试求

     $$
     I=\iiint_\Omega(x^3+y^5+z)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z.
     $$

   - (5) 求函数 $g(x,y,u,v)=x^2+y^2+u^2+v^2$ 在约束条件 $xu-yv=1$ 下的极值。

2. （12分）设 $\alpha$ 为非负常数，试证：函数

   $$
   f(x,y)=\begin{cases}0,&(x,y)=(0,0),\\[2pt]\dfrac{|xy|^\alpha}{x^2+y^2},&(x,y)\ne(0,0),\end{cases}
   $$

   在 $(0,0)$ 处可微当且仅当 $\alpha>\frac32$。

3. （12分）试证：方程 $z^3-2xz+y-2z+1=0$ 在点 $P_0(0,0,1)$ 附近确定隐函数 $z=z(x,y)$，并求该函数在 $(x,y)=(0,0)$ 处的二阶 Taylor 展开式。

4. （8分）设 $S_O$ 表示空间中以 $O$ 为中心、边长为 2 的立方体。平移 $S_O$ 得到立方体 $S_P$，其中 $P$ 是它的中心。记

   $$
   \Omega=\{P\mid S_O\cap S_P\text{ 的体积}\ge4\},
   $$

   试求 $\Omega$ 的体积。

5. （10分）设 $D=[0,1]\times[0,1]$。

   - (1) 设 $g(x,y)=\dfrac14xy(1-x)(1-y)$，求 $\displaystyle\iint_Dg(x,y)\,\mathrm{d} x\,\mathrm{d} y$；

   - (2) 设函数 $f(x,y)$ 在平面 $\mathbb{R}^2$ 上有任意阶连续的偏导数，且

     $$
     f(x,y)=0,\ (x,y)\in\partial D;\qquad\left|\frac{\partial^4f}{\partial x^2\partial y^2}\right|\le1,
     $$

     试证：$\displaystyle\left|\iint_Df(x,y)\,\mathrm{d} x\,\mathrm{d} y\right|\le\frac1{144}$。

6. （8分）设 $u=\varphi(x,y)$，$v=\psi(x,y)$ 是定义在 $(0,0)$ 附近的两个连续可微函数。

   - (1) 若存在一个连续可微函数 $g(t)$ 使得 $\psi(x,y)=g(\varphi(x,y))$，试证：

     $$
     \frac{\partial(\varphi,\psi)}{\partial(x,y)}\equiv0.
     $$

   - (2) 若 $\dfrac{\partial(\varphi,\psi)}{\partial(x,y)}\equiv0$ 且 $\nabla\varphi|_{(0,0)}\ne0$。试证：存在一个连续可微函数 $g(t)$ 使得在 $(0,0)$ 附近有

     $$
     \psi(x,y)=g(\varphi(x,y)).
     $$
