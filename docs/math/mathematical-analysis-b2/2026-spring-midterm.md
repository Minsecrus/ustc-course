---
title: "2026 年春季学期数学分析 B2 期中试卷"
---

# 2026 年春季学期数学分析 B2 期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b2/2026-spring-midterm-answers) / [试题+答案](/math/mathematical-analysis-b2/2026-spring-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2026-spring-midterm.pdf) · [⬇️ 下载 PDF（51 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2026-spring-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2026-spring-midterm/2026-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2026-spring-midterm.pdf)

</div>

1. （每小题 6 分，共 36 分）计算下列各题。

   1. 求函数 $f(x,y,z)=\left(\dfrac xy\right)^{\frac1z}$ 在 $(1,2,1)$ 处的梯度及沿方向 $\vec e=(1,-2,2)$ 的方向导数。

   2. 设 $z=f(x,y)=\displaystyle\int_1^{xy^2}\frac{\cos t}{t}\,\mathrm{d} t$，求微分 $\,\mathrm{d} z$。

   3. 求方程 $f'_y(x,y)=\sin x+2y$ 满足 $f(x,x^2)=1$ 的解 $f(x,y)$。

   4. 设函数 $z=f(x-y,g(xy))$，其中 $f$ 有二阶连续偏导数，$g$ 有二阶连续导数，求 $\dfrac{\partial^2z}{\partial x\partial y}$。

   5. 计算 $\displaystyle\int_0^{2\pi}x\,\mathrm{d} x\int_x^{2\pi}\frac{\sin^2y}{y^2}\,\mathrm{d} y$。

   6. 计算 $\displaystyle\iint_Dxy\,\mathrm{d} x\,\mathrm{d} y$，其中 $D$ 是由 $y=x^2$ 和 $y=2x$ 所围成的区域。

2. （本题 10 分）设函数 $f(x,y)$ 有二阶连续偏导数，满足 $f_x'^2f''_{yy}-2f'_xf'_yf''_{xy}+f_y'^2f''_{xx}=1$ 且 $f'_y\ne0$，又 $y=y(x,z)$ 是由方程 $z=f(x,y)$ 所确定的函数，求 $\dfrac{\partial^2y}{\partial x^2}$。

3. （本题 10 分）求过点 $(1,1,1)$ 且与直线 $l_1:\ x=\dfrac y2=\dfrac z3$，$l_2:\ \begin{cases}x-2y-5=0\\4y-z+11=0\end{cases}$ 都相交的直线 $L$，及 $L$ 绕 $X$ 轴旋转一周所成的曲面方程。

4. （本题共 12 分）讨论 $f(x,y)$ 在点 $(0,0)$ 处的连续性、任意方向的方向导数的存在性及可微性，其中

   $$
   f(x,y)=\begin{cases}y\arctan\dfrac1{\sqrt{x^2+y^2} },&x^2+y^2\ne0,\\[4pt]0,&x^2+y^2=0.\end{cases}
   $$

5. （本题 15 分）求函数 $f(x,y,z)=\ln x+\ln y+3\ln z$ 在条件 $x^2+y^2+z^2=5r^2$（$r>0$），$x>0$，$y>0$，$z>0$ 下的最大值，并证明对 $\forall a,b,c>0$ 有 $abc^3\le27\left(\dfrac{a+b+c}5\right)^5$。

6. （本题共 10 分）设函数 $f(u,v)$ 具有连续的偏导数，且对实数 $t>0$ 满足 $f(tu,tv)=t^2f(u,v)$，$f(1,2)=0$，$f'_u(1,2)=3$，求极限

   $$
   \lim_{x\to0}\frac{f(x-\sin x+1,\sqrt{1+x^3}+1)}{x^3}.
   $$

7. （本题共 7 分）设 $f(x,y)\ge0$ 在 $D:x^2+y^2\le1$ 上有连续的一阶偏导数，且在边界上取值为 0，证明

   $$
   \left|\iint_Df(x,y)\,\mathrm{d} x\,\mathrm{d} y\right|\le\frac\pi3\max_{(x,y)\in D}\sqrt{\left(\frac{\partial f}{\partial x}\right)^2+\left(\frac{\partial f}{\partial y}\right)^2}.
   $$
