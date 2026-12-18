---
title: "2018 年春季学期数学分析 A2 期末试卷"
---

# 2018 年春季学期数学分析 A2 期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a2/2018-spring-final-answers) / [试题+答案](/math/mathematical-analysis-a2/2018-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2018-spring-final.pdf) · [⬇️ 下载 PDF（54 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2018-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2018-spring-final/2018-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2018-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2018-spring-final-2.pdf)

</div>

1. （15分）讨论函数

   $$
   f(x,y)=\begin{cases}\dfrac{xy}{\sqrt{x^2+y^2} }, & (x,y)\ne(0,0),\\[2mm] 0, & (x,y)=(0,0)\end{cases}
   $$

   在 $(0,0)$ 处的连续性和可微性。

2. （15分）在椭球面 $2x^2+2y^2+z^2=1$ 上求一点，使函数 $f(x,y,z)=x^2+y^2+z^2$ 在该点沿方向 $\boldsymbol l=\frac{\sqrt2}2\boldsymbol i-\frac{\sqrt2}2\boldsymbol j$ 的方向导数的值最大。

3. （15分）设变换 $\begin{cases}u=x+a\sqrt y,\\v=x+2\sqrt y\end{cases}$ 把方程

   $$
   \frac{\partial^2z}{\partial x^2}-y\frac{\partial^2z}{\partial y^2}-\frac12\frac{\partial z}{\partial y}=0
   $$

   化为 $\dfrac{\partial^2z}{\partial u\partial v}=0$，试确定 $a$ 的值。

4. （15分）设 $f,g$ 为 $(-\infty,+\infty)$ 上的连续可微函数，$f(0)=g(0)=1$，且第二型曲线积分

   $$
   \int_A^B yf(x)\,\mathrm{d} x+(f(x)+zg(y))\,\mathrm{d} y+g(y)\,\mathrm{d} z
   $$

   在整个空间区域上与路径无关，只与起点 $A$ 与终点 $B$ 有关。求出向量场 $\boldsymbol F(x,y,z)=(yf(x),f(x)+zg(y),g(y))$ 的势函数。

5. （10分）计算第二型曲线积分 $\displaystyle\int_{L^+}\frac{(x-y)\,\mathrm{d} x+(x+4y)\,\mathrm{d} y}{x^2+4y^2}$，其中 $L$ 为不通过原点的简单光滑闭曲线，$L^+$ 为逆时针方向。

6. （10分）计算第二型曲面积分 $\displaystyle\iint_\Sigma z\,\mathrm{d} x\,\mathrm{d} y+y\,\mathrm{d} z\,\mathrm{d} x+x\,\mathrm{d} y\,\mathrm{d} z$，其中 $\Sigma$ 为圆柱面 $x^2+y^2=1$ 被 $z=0$ 和 $z=3$ 所截部分的外侧。

7. （10分）设函数 $f(x,y)$ 在原点附近有直到二阶的各种形式的连续偏导数，$S$ 是球面 $x^2+y^2+z^2=r^2\ (r>0)$，求

   $$
   \lim_{r\to0^+}\frac{\iint_S[f(x,y)-f(0,0)]\,\mathrm{d}\sigma}{r^4}
   $$

   的值。

8. （10分）设 $f(x,y)$ 为具有二阶连续偏导数的二元齐次函数，即对任意 $x,y,t$ 成立 $f(tx,ty)=t^2f(x,y)$。

   - (1) 证明：$xf_x'(x,y)+yf_y'(x,y)=2f(x,y)$。

   - (2) 设 $D$ 是由 $L:x^2+y^2=4$ 所围成的闭区域，证明：

     $$
     \int_Lf(x,y)\,\mathrm{d} s=\iint_D\left(\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}\right)\,\mathrm{d} x\,\mathrm{d} y.
     $$
