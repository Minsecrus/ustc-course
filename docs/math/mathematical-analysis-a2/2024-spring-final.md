---
title: "2024 年春季学期数学分析 A2 期末试卷"
---

# 2024 年春季学期数学分析 A2 期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a2/2024-spring-final-answers) / [试题+答案](/math/mathematical-analysis-a2/2024-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2024-spring-final.pdf) · [⬇️ 下载 PDF（47 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2024-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2024-spring-final/2024-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2024-spring-final.pdf)

</div>

1. （20 分）设函数

   $$
   f(x,y)=\begin{cases}
   x^2\arctan\dfrac yx-y^2\arctan\dfrac xy,&xy\ne0,\\[2mm]
   0,&xy=0.
   \end{cases}
   $$

   求 $f'_x(x,y),\ f''_{xy}(x,y)$。

2. （20 分）设 $a>b>0>c$，求函数 $f(x,y)=(ax^2+by^2+cz^2)\mathrm{e}^{-x^2-y^2-z^2}$ 的全部极值。（原文如此，$f(x,y)$ 应为 $f(x,y,z)$）

3. （10 分）设函数 $f(u,v)$ 可微，函数 $z=z(x,y)$ 是由 $(x+1)z-y^2=x^2f(x-z,y)$ 确定的隐函数，求 $\,\mathrm{d} z|_{(0,1)}$。

4. （10 分）求第二型曲线积分

   $$
   \int_{L^+}(y^2+z)\,\mathrm{d} x+(z^2+x)\,\mathrm{d} y+(x^2+y)\,\mathrm{d} z,
   $$

   其中 $L^+$ 为球面 $x^2+y^2+z^2=1$ 与平面 $x+y+z=1$ 的交线，方向为从点 $(1,0,0)\to(0,1,0)\to(0,0,1)\to(1,0,0)$。

5. （10 分）求第二型曲面积分

   $$
   \iint_{\Sigma^+}\frac{x\,\mathrm{d} y\,\mathrm{d} z+y\,\mathrm{d} z\,\mathrm{d} x+z\,\mathrm{d} x\,\mathrm{d} y}{(x^2+y^2+z^2)^{3/2} },
   $$

   其中 $\Sigma^+$ 是曲面 $1-\dfrac z7=\dfrac{(x-2)^2}{25}+\dfrac{(y-1)^2}{16}\ (z\ge0)$ 的<u>上半部分</u>，法方向朝上。

6. （10 分）设函数 $f(x),\ g(x)$ 均为 $[a,b]$ 上的单调增的连续函数，证明：

   $$
   \int_a^b f(x)\,\mathrm{d} x\int_a^b g(x)\,\mathrm{d} x\le(b-a)\int_a^b f(x)g(x)\,\mathrm{d} x.
   $$

7. （10 分）设函数 $f(x,y)$ 在 $\mathbb{R}^2$ 上有一阶连续偏导数，令 $r=\sqrt{x^2+y^2}$，满足 $\lim\limits_{r\to+\infty}(xf'_x+yf'_y)=a>0$，证明：函数 $f(x,y)$ 在 $\mathbb{R}^2$ 上有最小值。

8. （10 分）设 $D$ 是 $\mathbb{R}^2$ 上的<u>有界单连通域</u>，且原点 $(0,0)\in D$，函数 $f(x,y)$ 在 $D$ 上有连续的一阶偏导数，且在 $D$ 的边界上，$f(x,y)\equiv0$，计算

   $$
   \lim_{\varepsilon\to0^+}\iint_{D_\varepsilon}\frac{xf'_x+yf'_y}{x^2+y^2}\,\mathrm{d} x\,\mathrm{d} y,
   $$

   其中 $D_\varepsilon=D\setminus B_\varepsilon((0,0))$。
