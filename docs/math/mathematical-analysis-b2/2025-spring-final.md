---
title: "2025 年春季学期数学分析 B2 期末试卷"
---

# 2025 年春季学期数学分析 B2 期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b2/2025-spring-final-answers) / [试题+答案](/math/mathematical-analysis-b2/2025-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2025-spring-final.pdf) · [⬇️ 下载 PDF（60 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2025-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2025-spring-final/2025-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2025-spring-final.pdf)

</div>

1. （10分）判断题，正确的用 $\surd$ 表示，错误的用 $\times$ 表示。

   - (1) 设函数 $f(x,y)$ 在点 $(0,0)$ 处可微，则有

     - (A) $f(x,y)$ 在点 $(0,0)$ 处连续；（ ）
     - (B) $f(x,y)$ 在点 $(0,0)$ 的一个邻域内存在偏导数 $\dfrac{\partial f}{\partial x}$、$\dfrac{\partial f}{\partial y}$；（ ）
     - (C) $\dfrac{\partial f}{\partial x}$、$\dfrac{\partial f}{\partial y}$ 在点 $(0,0)$ 处连续。（ ）

   - (2) 设函数 $f(x,y)$ 在 $\mathbb R^2$ 上有定义，且具有一阶连续偏导数。记 $I=[0,1]\times[0,1]$。

     - (A) 存在 $(x_0,y_0)\in I$ 使得 $\displaystyle\iint_If(x,y)\,\mathrm{d} x\,\mathrm{d} y=f(x_0,y_0)$。（ ）
     - (B) 存在 $(x_0,y_0)\in I$ 满足 $f(1,1)-f(0,0)=\dfrac{\partial f}{\partial x}(x_0,y_0)+\dfrac{\partial f}{\partial y}(x_0,y_0)$。（ ）

2. （10分）$\displaystyle\lim_{n\to\infty}\int_0^1\frac1{\sqrt[n]{1-x^n} }\,\mathrm{d} x$。

3. （16分）将函数 $f(x)=x$ 在 $[0,\pi]$ 上展开成余弦级数，并计算

   $$
   \sum_{n=1}^{\infty}\frac1{(2n-1)^2},\qquad\sum_{n=1}^{\infty}\frac1{(2n-1)^4},\qquad\sum_{n=1}^{\infty}\frac{\sin(2n-1)x}{(2n-1)^3}.
   $$

4. （12分）设曲线 $L$ 是由 $y=x$，$y=4x$，$xy=1$，$xy=4$ 在第一象限所围成区域 $D$ 的正向边界，计算

   $$
   \int_L\boldsymbol v\cdot\,\mathrm{d}\boldsymbol r,\qquad\boldsymbol v=\left(0,\frac{f(xy)}y\right),
   $$

   其中函数 $f(x)$ 在 $[1,4]$ 上连续可微且 $f(1)=f(4)$。

5. （12分）设 $\Sigma$ 是曲面 $z=x^2+y^2$，$0\le z\le1$，定向与 $z$ 轴的夹角为锐角，计算

   $$
   I=\iint_\Sigma\boldsymbol F\cdot\,\mathrm{d}\boldsymbol S,\qquad\boldsymbol F=(2x+z,0,4z).
   $$

6. （12分）设函数 $f(x,y)$ 在 $[0,1]\times[0,1]$ 上连续可微，且 $f(0,0)=0$，计算

   $$
   I=\lim_{x\to0^+}\frac{\displaystyle\int_0^{x^2}\,\mathrm{d} t\int_{\sqrt t}^xf(t,u)\,\mathrm{d} u}{1-e^{-\frac{x^4}4} }.
   $$

7. （10分）设定向光滑曲面 $\Sigma$ 的表面积为 $\sigma(\Sigma)$，其边界 $\Gamma$ 是定向封闭光滑曲线。试证：

   $$
   \left|\oint_\Gamma y\,\mathrm{d} x+z\,\mathrm{d} y+x\,\mathrm{d} z\right|\le\sqrt3\,\sigma(\Sigma).
   $$

8. （18分）设函数 $f(x,\alpha)=\dfrac{\arctan(\alpha x)}{x^2\sqrt{x^2-1} }$，令 $\psi(\alpha)=\displaystyle\int_1^{+\infty}f(x,\alpha)\,\mathrm{d} x$。

   - (1) 试证：对每一个给定的 $\alpha\ge0$，广义积分 $\displaystyle\int_1^{+\infty}f(x,\alpha)\,\mathrm{d} x$ 收敛；

   - (2) 试证：含参变量广义积分 $\displaystyle\int_1^{+\infty}\frac{\partial f(x,\alpha)}{\partial\alpha}\,\mathrm{d} x$ 关于 $\alpha$ 在 $\alpha\ge0$ 上一致收敛；

   - (3) 计算 $\psi(\alpha)$，其中 $\alpha\ge0$。
**注：另一版本中，第三题分数为 10 分（本卷为 16 分）；第六题定义域为 $\mathbb R^2$，分母为 $1-e^{-x^4}$（本卷为 $[0,1]\times[0,1]$ 及 $1-e^{-x^4/4}$）。**
