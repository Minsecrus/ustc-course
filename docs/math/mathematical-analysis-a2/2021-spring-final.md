---
title: "2021 年春季学期数学分析 A2 期末试卷"
---

# 2021 年春季学期数学分析 A2 期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a2/2021-spring-final-answers) / [试题+答案](/math/mathematical-analysis-a2/2021-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2021-spring-final.pdf) · [⬇️ 下载 PDF（54 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2021-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2021-spring-final/2021-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2021-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2021-spring-final-2.pdf) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2021-spring-final-3.pdf)

</div>

1. （10分）计算二重积分 $\displaystyle\iint_D\frac{2x}{y^2+xy^3}\,\mathrm{d} x\,\mathrm{d} y$，其中 $D$ 为平面曲线 $xy=1,xy=3,y^2=x,y^2=3x$ 所围成的有界闭区域。

2. （10分）设函数 $u=u(x,y,z)$ 是由方程 $\dfrac{x^2}{a^2+u}+\dfrac{y^2}{b^2+u}+\dfrac{z^2}{c^2+u}=1$ 所确定的隐函数，其中 $a,b,c$ 是实常数。证明：$|\operatorname{grad}u|^2=2\mathbf r\cdot\operatorname{grad}u$，其中 $\operatorname{grad}u=\left(\dfrac{\partial u}{\partial x},\dfrac{\partial u}{\partial y},\dfrac{\partial u}{\partial z}\right)$，$\mathbf r=(x,y,z)$。

3. （20分）设 $L$ 是起点为原点、终点为 $(a,b,c)$（$a>0,b>0,c>0$）的有向直线段，且 $(a,b,c)$ 是椭球面 $x^2+\dfrac{y^2}3+\dfrac{z^2}6=1$ 上的点，问 $a,b,c$ 取何值时，第二型曲线积分 $\displaystyle\int_Lyz\,\mathrm{d} x+zx\,\mathrm{d} y+xy\,\mathrm{d} z$ 的值最大，并求出此最大值。

4. （20分）设点 $P$ 是椭球面 $S:x^2+y^2+z^2-yz=1$ 上的动点，$S$ 在点 $P$ 处的切平面与坐标平面 $oxy$ 垂直，求点 $P$ 的轨迹 $L$，并计算曲面积分

   $$
   \iint_\Sigma\frac{(x+3)|y-2z|}{\sqrt{4+y^2+z^2-4yz} }\,\mathrm{d}\sigma,
   $$

   其中 $\Sigma$ 是椭球面 $S$ 位于曲线 $L$ 上方的部分。（原卷分子印作 $(x+3)\sqrt{|y-2z|}$，后更正：分子应当没有根号。）

5. （10分）计算第二型曲面积分 $\displaystyle\iint_\Sigma4xz\,\mathrm{d} y\,\mathrm{d} z-2yz\,\mathrm{d} z\,\mathrm{d} x+(x^2-z^2)\,\mathrm{d} x\,\mathrm{d} y$，其中 $\Sigma$ 是曲线 $z=e^y,0\le y\le1$ 绕 $z$ 轴旋转生成的旋转曲面，取下侧。

6. （10分）计算由三个圆柱体 $x^2+y^2\le a^2,x^2+z^2\le a^2$ 和 $y^2+z^2\le a^2$（$a>0$）交成的几何体的体积。

7. （10分）设在上半平面 $D=\{(x,y):y>0\}$ 内，函数 $f(x,y)$ 具有连续的一阶偏导数，且对任意的 $t>0$ 都有 $f(tx,ty)=t^{-2}f(x,y)$。证明：对 $D$ 内的任意分段光滑的有向简单闭曲线 $L$，都有

   $$
   \oint_Lyf(x,y)\,\mathrm{d} x-xf(x,y)\,\mathrm{d} y=0.
   $$

8. （10分）设 $f(x)$ 和 $g(x)$ 在 $\mathbf R$ 上，$K(x,y)$ 在 $\mathbf R^2$ 上都是连续的正值函数，且满足

   $$
   \int_0^1f(y)K(x,y)\,\mathrm{d} y=g(x),\qquad\int_0^1g(y)K(x,y)\,\mathrm{d} y=f(x).
   $$

   - (1) 证明：若 $\displaystyle m=\min_{0\le x\le1}\frac{f(x)}{g(x)},\ M=\max_{0\le x\le1}\frac{f(x)}{g(x)}$，则 $mM=1$。

   - (2) 证明：当 $0\le x\le1$ 时，$f(x)=g(x)$。
