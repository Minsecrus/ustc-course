---
title: "2026 年春季学期数学分析 B2 期末试卷"
---

# 2026 年春季学期数学分析 B2 期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b2/2026-spring-final-answers) / [试题+答案](/math/mathematical-analysis-b2/2026-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2026-spring-final.pdf) · [⬇️ 下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2026-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2026-spring-final/2026-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2026-spring-final.pdf)

</div>

1. （每小题 6 分，共 24 分）计算下列各题。

   1. 计算曲线积分 $\displaystyle\int_L(3xy+4y^2+5x^2)\,\mathrm{d} s$，其中 $L:\ \dfrac{x^2}4+\dfrac{y^2}5=1$，其周长为 $a$。

   2. 验证积分与路径无关，并计算 $\displaystyle\int_{(1,1,1)}^{(2,2,2)}\left(1-\frac1y+\frac yz\right)\,\mathrm{d} x+\left(\frac xz+\frac x{y^2}\right)\,\mathrm{d} y-\frac{xy}{z^2}\,\mathrm{d} z$。

   3. 利用 Euler 积分计算积分 $\displaystyle\int_0^{+\infty}\frac{e^{-2t} }{\sqrt{\pi t} }\,\mathrm{d} t$。

   4. 设 $L$ 为 $|x|+|y|=1$ 所围成的正向曲线，计算 $\displaystyle\oint_L\frac{x\,\mathrm{d} y-y\,\mathrm{d} x}{|x|+|y|}$。

2. （本题 10 分）计算曲面积分 $\displaystyle\iint_S(xy+yz+zx)\,\mathrm{d} S$，其中 $S$ 为锥面 $z=\sqrt{x^2+y^2}$ 被柱面 $x^2+y^2=2x$ 所截下部分。

3. （本题 12 分）设向量场 $\boldsymbol F=(x-z,\ x^3+yz,\ -3xy^2)$，计算曲面积分

   $$
   \iint_\Sigma(\nabla\times\boldsymbol F)\cdot\boldsymbol n\,\mathrm{d} S,
   $$

   其中 $\Sigma$ 是锥面 $z=2-\sqrt{x^2+y^2}$ 在 $xOy$ 平面上方的部分，取上侧。

4. （本题共 14 分）设 $f(x)=\begin{cases}\dfrac{\pi-1}2x,&0\le x\le1,\\[4pt]\dfrac{\pi-x}2,&1<x\le\pi.\end{cases}$

   (1) 将 $f(x)$ 展开为正弦级数； (2) 求级数 $\displaystyle\sum_{n=1}^{\infty}\left(\frac{\sin n}n\right)^2$ 和 $\displaystyle\sum_{n=1}^{\infty}\frac{\sin^2n}{n^4}$ 的和。

5. （本题 15 分）(1) 设函数 $u(x,y,z)$，$v(x,y,z)$ 在闭区域 $\Omega$ 上有二阶连续偏导数，证明

   $$
   \oiint_Su\frac{\partial v}{\partial\boldsymbol n}\,\mathrm{d} S=\iiint_\Omega(u\Delta v+\nabla u\cdot\nabla v)\,\mathrm{d} V,
   $$

   其中 $S$ 是 $\Omega$ 的整个边界曲面，$\boldsymbol n$ 是 $S$ 的单位外法向。

   (2) 设函数 $f(x,y,z)$ 在区域 $\Omega=\{(x,y,z)\mid x^2+y^2+z^2\le1\}$ 上有二阶连续偏导数，且满足

   $$
   \Delta f=\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}+\frac{\partial^2f}{\partial z^2}=x^2+y^2+z^2.
   $$

   计算三重积分

   $$
   I=\iiint_\Omega\left(x\frac{\partial f}{\partial x}+y\frac{\partial f}{\partial y}+z\frac{\partial f}{\partial z}\right)\,\mathrm{d} V.
   $$

6. （本题共 15 分）设 $F(t)=\displaystyle\int_1^{+\infty}\frac{\arctan(tx)}{x^2\sqrt{x^2-1} }\,\mathrm{d} x$。

   (1) 证明对任何 $t$ 积分收敛，且可微； (2) 计算 $F'(t)$ 及 $F(t)$。

7. （本题共 10 分）设 $D$ 是平面有界区域，边界 $\partial D$ 分段光滑，$f(x,y)$，$\varphi(x,y)$ 在 $\overline D$ 上有二阶连续偏导数，且满足

   $$
   \Delta f-2\nabla\varphi\cdot\nabla f=f\qquad(x,y)\in D.
   $$

   (1) 设 $w(x,y)$ 在 $\overline D$ 上有一阶连续偏导数，且 $w(x,y)>0$，计算 $\nabla\cdot(wf\nabla f)$，并求出使

   $$
   \nabla\cdot(wf\nabla f)=w\left(|\nabla f|^2+f^2\right)
   $$

   成立的 $w(x,y)$。

   (2) 证明：当 $f(x,y)$ 在 $\partial D$ 恒为 0 时，则它在 $D$ 内也恒为 0。
