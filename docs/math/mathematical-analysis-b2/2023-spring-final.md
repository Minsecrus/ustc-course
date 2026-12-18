---
title: "2023 年春季学期数学分析 B2 期末试卷"
---

# 2023 年春季学期数学分析 B2 期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b2/2023-spring-final-answers) / [试题+答案](/math/mathematical-analysis-b2/2023-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2023-spring-final.pdf) · [⬇️ 下载 PDF（47 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2023-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2023-spring-final/2023-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2023-spring-final.pdf)

</div>

1. （共30分，每小题10分）

   - (1) 计算 $I=\displaystyle\int_L\frac12y^2\,\mathrm{d} x+xy\,\mathrm{d} y$，其中 $L$ 为 $y=\sqrt{2x-x^2}$（$0\le x\le1$），方向为 $x$ 增加的方向。

   - (2) 求曲面积分 $I=\displaystyle\iint_\Sigma4xz\,\mathrm{d} y\,\mathrm{d} z-2yz\,\mathrm{d} z\,\mathrm{d} x+(1-z^2)\,\mathrm{d} x\,\mathrm{d} y$，其中 $\Sigma$ 是由曲线（原文如此）$z=x^2+y^2$（$0\le z\le2$），方向取下侧。

   - (3) 求极限：$\displaystyle\lim_{n\to\infty}\int_0^{+\infty}e^{-x^n}\,\mathrm{d} x$。

2. （10分）求幂级数 $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1}2^{2n} }{2n-1}x^{2n}$ 的收敛域及和函数。

3. （20分）设 $f(x)$ 是以 $2\pi$ 为周期的函数，且 $f(x)=\begin{cases}\pi-x,&0\le x\le\pi,\\\pi+x,&-\pi\le x<0.\end{cases}$
   求 $f(x)$ 的傅里叶级数，并计算 $\displaystyle\sum_{n=1}^{\infty}\frac{(-1)^{n-1} }{(2n-1)^3}$ 和 $\displaystyle\sum_{n=1}^{\infty}\frac1{(2n-1)^4}$ 的值。

4. （10分）利用 Dirichlet 积分 $\displaystyle\int_0^{+\infty}\frac{\sin x}x\,\mathrm{d} x=\frac\pi2$ 来计算 $\displaystyle\int_0^{+\infty}\frac{\sin(ax)\sin(bx)}{x^2}\,\mathrm{d} x$，其中 $0<a<b$。

5. （10分）已知函数级数 $f(x)=\displaystyle\sum_{n=1}^{\infty}\frac{\sin(nx)}{n^x}$；
   (1) 证明：函数 $f(x)$ 在 $(0,+\infty)$ 非一致收敛；
   (2) 证明：函数 $f(x)$ 在 $(0,+\infty)$ 连续。

6. （10分）设 $\varphi(t)=\displaystyle\int_0^{+\infty}\frac{\ln(1+tx)}{x(x+1)}\,\mathrm{d} x$（$t\ge0$）。
   (1) 证明：$\varphi(t)$ 在 $(0,+\infty)$ 上有连续的导函数；
   (2) 计算 $\varphi(1)$ 的值。

7. （10分）设 $D$ 是由简单光滑闭曲线 $L$ 围成的区域，$f(x,y)$ 在 $D$ 上具有连续的偏导数。记 $d=\max\limits_{(x,y)\in D}\sqrt{x^2+y^2}$。

   - (1) 证明：$\displaystyle\iint_Df(x,y)\,\mathrm{d} x\,\mathrm{d} y=\int_Lxf(x,y)\,\mathrm{d} y-\iint_Dx\frac{\partial f}{\partial x}\,\mathrm{d} x\,\mathrm{d} y$。

   - (2) $\forall(x,y)\in L$，$f(x,y)=0$，证：$\displaystyle\iint_Df^2(x,y)\,\mathrm{d}\sigma\le d^2\iint_D\left(\left(\frac{\partial f}{\partial x}\right)^2+\left(\frac{\partial f}{\partial y}\right)^2\right)\,\mathrm{d}\sigma$。
