---
title: "2021 年春季学期数学分析 A2 第二次单元测试试卷"
---

# 2021 年春季学期数学分析 A2 第二次单元测试试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a2/2021-spring-test2-answers) / [试题+答案](/math/mathematical-analysis-a2/2021-spring-test2-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2021-spring-test2.pdf) · [⬇️ 下载 PDF（49 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2021-spring-test2.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2021-spring-test2/2021-spring-test2.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2021-spring-test2.pdf)

</div>

1. 计算下列积分（每题 10 分，共 40 分）：

   - (a) $\displaystyle\int_0^1\,\mathrm{d} x\int_0^{\sqrt{1-x^2} }\sqrt{x^2+y^2}\,\mathrm{d} y$；

   - (b) $\displaystyle\iint\limits_{x^2+y^2\le ax}xy^2\,\mathrm{d} x\,\mathrm{d} y$，其中常数 $a>0$；

   - (c) $\displaystyle\iiint\limits_\Omega\frac{\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z}{(1+x+y+z)^3}$，其中 $\Omega$ 为平面 $z=0$，$y=0$，$z=0$（原文如此）和平面 $x+y+z=1$ 所围成的四面体；

   - (d) $\displaystyle\iiint\limits_{x^2+y^2+z^2\le1}\cos x\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z$.

2. 证明：（10 分）

   $$
   1\le\iint\limits_{[0,1]^2}(\sin x^2+\cos y^2)\,\mathrm{d} x\,\mathrm{d} y\le\sqrt2.
   $$

3. 计算由 $(x^2+y^2+z^2)^{2021}=z^{4041}$ 围成的区域的体积，结果中的大整数乘积不必算出。（15 分）

4. 计算下列 $n$ 重积分（15 分）

   $$
   \int\!\cdots\!\int\limits_\Omega\sqrt{x_1+x_2+\cdots+x_n}\,\mathrm{d} x_1\,\mathrm{d} x_2\cdots\,\mathrm{d} x_n,
   $$

   其中 $\Omega=\{(x_1,x_2,\ldots,x_n)\mid x_1+x_2+\cdots+x_n\le1,\ x_i\ge0,\ i=1,2,\ldots,n\}$。

5. 设函数 $f(x,y)$ 定义在有界矩形 $[a,b]\times[c,d]$ 上。对于任意 $x\in[a,b]$，$f(x,y)$ 关于 $y$ 在 $[c,d]$ 上为单调增函数，对于任意 $y\in[c,d]$，$f(x,y)$ 关于 $x$ 在 $[a,b]$ 上为单调增函数，证明 $f$ 在 $[a,b]\times[c,d]$ 上的间断点全体是二维零测集。（10 分）

6. 设 $D$ 是 $\mathbb R^2$ 中有界闭区域，其面积为 $\mu$。$u(x,y)>0$ 在 $D$ 上连续，其最大值和最小值分别为 $M$ 和 $m$。定义

   $$
   f_p(u)=\left(\frac1\mu\iint\limits_Du^p(x,y)\,\mathrm{d} x\,\mathrm{d} y\right)^{1/p},
   $$

   证明：（10 分）

   - (a) $\displaystyle\lim_{p\to+\infty}f_p(u)=M$，$\displaystyle\lim_{p\to-\infty}f_p(u)=m$；

   - (b) $\displaystyle\lim_{p\to0}f_p(u)=\exp\left(\frac1\mu\iint\limits_D\ln u(x,y)\,\mathrm{d} x\,\mathrm{d} y\right)$.
