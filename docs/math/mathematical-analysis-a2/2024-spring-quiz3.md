---
title: "2024 年春季学期数学分析 A2 第三次小测试卷"
---

# 2024 年春季学期数学分析 A2 第三次小测试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a2/2024-spring-quiz3-answers) / [试题+答案](/math/mathematical-analysis-a2/2024-spring-quiz3-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2024-spring-quiz3.pdf) · [⬇️ 下载 PDF（47 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2024-spring-quiz3.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2024-spring-quiz3/2024-spring-quiz3.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2024-spring-quiz3.pdf)

</div>

1. （15 分）计算积分

   $$
   \int_\Gamma(x^2+y^2+z)\,\mathrm{d} s,
   $$

   其中曲线 $\Gamma$ 为 $\begin{cases}x^2+y^2+z^2=R^2,\\x+y+z=R.\end{cases}$

2. （15 分）计算积分

   $$
   \int_\Gamma(y^2+z^2)\,\mathrm{d} x+(x^2+z^2)\,\mathrm{d} y+(x^2+y^2)\,\mathrm{d} z,
   $$

   其中曲线 $\Gamma$ 是曲面 $x^2+y^2+z^2=4x$ 与 $x^2+y^2=2x$ 的交线（$z\ge0$），曲线方向从原点进入第一卦限。

3. （10 分）计算积分

   $$
   \iint_\Sigma x\,\mathrm{d} y\,\mathrm{d} z+y\,\mathrm{d} z\,\mathrm{d} x+z\,\mathrm{d} x\,\mathrm{d} y,
   $$

   其中 $\Sigma$ 为三角形 $\{(x,y,z):x,y,z\ge0,\ x+y+z=1\}$，法向量与 $(1,1,1)$ 同向。

4. （15 分）证明积分

   $$
   \int_{(1,3,5)}^{(2,4,6)}z\left(\frac1{x^2y}-\frac1{x^2+z^2}\right)\,\mathrm{d} x+\frac z{xy^2}\,\mathrm{d} y+\left(\frac x{x^2+z^2}-\frac1{xy}\right)\,\mathrm{d} z
   $$

   的良定性，并计算出结果。

5. （15 分）给定 $\mathbb{R}^3$ 中的向量场 $(z,x,y)$。

   1. 其是否是有势场？若不是，请说明理由；若是，请计算出一个势函数；
   2. 其是否是旋度场？若不是，请说明理由；若是，请计算出一个向量势函数。

6. （10 分）设 $\Sigma$ 为曲面 $z=\frac12(x^2+y^2)$ 在椭球面 $x^2+y^2+4z^2=2$ 内的部分，证明：

   $$
   \iint_\Sigma\sqrt{x+y+2z+1}\,\mathrm{d}\sigma\le\frac{3\pi}2.
   $$

7. （10 分）设函数 $P(x,y,z),\ Q(x,y,z),\ R(x,y,z)$ 在 $\mathbb{R}^3$ 中有一阶连续偏导数，对于任意 $r>0$，任意点 $(x_0,y_0,z_0)\in\mathbb{R}^3$，以其为球心，$r$ 为半径的上半球面 $S$ 上的积分始终满足：

   $$
   \iint_S P\,\mathrm{d} y\,\mathrm{d} z+Q\,\mathrm{d} z\,\mathrm{d} x+R\,\mathrm{d} x\,\mathrm{d} y=0.
   $$

   证明：$\dfrac{\partial P}{\partial x}+\dfrac{\partial Q}{\partial y}=0,\ R=0$ 在 $\mathbb{R}^3$ 中处处成立。

8. （10 分）设 $f(u)$ 是奇函数，且具有连续的一阶导数，$\Sigma$ 由锥面 $z=\sqrt{x^2+y^2}$，两球面 $x^2+y^2+z^2=1,\ x^2+y^2+z^2=2\ (z>0)$ 所围立体的全表面，方向向外，求

   $$
   \iint_\Sigma x^3\,\mathrm{d} y\,\mathrm{d} z+[y^3+f(xy)]\,\mathrm{d} z\,\mathrm{d} x+[z^3+f(yz)]\,\mathrm{d} x\,\mathrm{d} y.
   $$
