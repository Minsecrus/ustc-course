---
title: "2024 年春季学期数学分析 A2 第二次小测试卷"
---

# 2024 年春季学期数学分析 A2 第二次小测试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a2/2024-spring-quiz2-answers) / [试题+答案](/math/mathematical-analysis-a2/2024-spring-quiz2-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2024-spring-quiz2.pdf) · [⬇️ 下载 PDF（49 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2024-spring-quiz2.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2024-spring-quiz2/2024-spring-quiz2.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2024-spring-quiz2.pdf)

</div>

1. 计算累次积分。

   - (1) $\displaystyle\int_0^{2\pi}\,\mathrm{d} x\int_x^{2\pi}\frac{x\sin^2y}{y^2}\,\mathrm{d} y$；
   - (2) $\displaystyle\int_0^2\,\mathrm{d} x\int_0^{\sqrt{2x-x^2} }\,\mathrm{d} y\int_0^{\sqrt{x^2+y^2} }z\sqrt{x^2+y^2}\,\mathrm{d} z$。

2. 设 $B$ 是 $\mathbb{R}^2$ 上的一个零测集，证明集合 $B$ 没有内点。并举例说明此命题的逆命题不成立。

3. 利用二重积分，计算极限 $\displaystyle\lim_{n\to\infty}\frac1n\sum_{i=1}^n\sum_{j=1}^n\frac i{i^2+j^2}$。

4. 计算三重积分 $\displaystyle\iiint_\Omega\frac{xyz}{x^2+y^2}\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z$，其中 $\Omega$ 是由曲面 $(x^2+y^2+z^2)^2=2xy$ 所围成的闭区域在第一卦限部分。

5. 证明：曲面 $z=4+x^2+y^2$ 上任一点处的切平面与曲面 $z=x^2+y^2$ 所围成立体的体积为定值。

6. 设 $f$ 是单变量函数，证明：

   $$
   \int_0^1\,\mathrm{d} x_1\int_0^{x_1}\,\mathrm{d} x_2\cdots\int_0^{x_{n-1} }f(x_n)\,\mathrm{d} x_n
   =\frac1{(n-1)!}\int_0^1f(t)(1-t)^{n-1}\,\mathrm{d} t.
   $$

7. 设函数 $f(x,y)$ 在单位圆盘域上有连续的一阶偏导数，且在圆盘的边界上函数值恒为 $0$，证明

   $$
   \lim_{\varepsilon\to0^+}-\frac1{2\pi}\iint_D\frac{xf_x'+yf_y'}{x^2+y^2}\,\mathrm{d} x\,\mathrm{d} y=f(0,0),
   $$

   其中 $D$ 为圆盘域：$\varepsilon^2\le x^2+y^2\le1$。

8. 证明：

   $$
   \frac{\sqrt\pi}2\bigl(1-\mathrm{e}^{-a^2}\bigr)^{1/2}<\int_0^a\mathrm{e}^{-x^2}\,\mathrm{d} x<\frac{\sqrt\pi}2\bigl(1-\mathrm{e}^{-\frac4\pi a^2}\bigr)^{1/2},
   $$

   其中 $a$ 是任一正数。
