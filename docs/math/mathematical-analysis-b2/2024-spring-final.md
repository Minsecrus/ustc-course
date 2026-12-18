---
title: "2024 年春季学期数学分析 B2 期末试卷（A 卷）"
---

# 2024 年春季学期数学分析 B2 期末试卷（A 卷）

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b2/2024-spring-final-answers) / [试题+答案](/math/mathematical-analysis-b2/2024-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2024-spring-final.pdf) · [⬇️ 下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2024-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2024-spring-final/2024-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2024-spring-final.pdf)

</div>

1. 计算下列各题（每小题6分，共42分）。

   - (1) 设 $f(x)=1-\dfrac x\pi$（$0\le x\le\pi$）的余弦级数的和函数为 $S(x)$，求 $S(-3)$，$S(12)$。

   - (2) 计算曲线积分 $I=\displaystyle\int_L\sqrt y\,\mathrm{d} s$，其中 $L:x=t-\sin t$，$y=1-\cos t$，$0\le t\le\pi$。

   - (3) 计算曲面积分 $I=\displaystyle\iint_Sz\,\mathrm{d} S$，这里 $S$ 是螺旋面：$\boldsymbol r=(u\cos v,u\sin v,v)$，其中 $0\le u\le1$，$0\le v\le2\pi$。

   - (4) 计算 $\displaystyle\iint_\Omega(x+1)\,\mathrm{d} y\,\mathrm{d} z+(y+2)\,\mathrm{d} z\,\mathrm{d} x+(z+3)\,\mathrm{d} x\,\mathrm{d} y$，其中 $\Omega$ 为上半球面 $z=\sqrt{R^2-x^2-y^2}$，方向取上侧。

   - (5) 计算 $\displaystyle\oint_Ly\,\mathrm{d} x+z\,\mathrm{d} y+x\,\mathrm{d} z$，其中 $L$ 是 $x^2+y^2+z^2=9$ 与 $x+z=0$ 的交线，从 $z$ 轴正向往负向看 $L$ 为逆时针方向。

   - (6) 设 $f(x)$ 可微且具有连续导数，$F(x)=\displaystyle\int_0^x\left[\int_0^tuf(u^2+t^2)\,\mathrm{d} u\right]\,\mathrm{d} t$，求 $F''(x)$。

   - (7) 计算积分 $I=\displaystyle\int_0^{+\infty}\frac{\,\mathrm{d} x}{1+x^4}$。

2. （12分）设函数 $f(x)=\begin{cases}\dfrac12(\pi-1)x,&0\le x\le1,\\[1ex]\dfrac12(\pi-x),&1<x\le\pi.\end{cases}$
   试将函数 $f(x)$ 在区间 $[-\pi,\pi]$ 上展开成正弦级数并指出其收敛性，并由此证明 $\displaystyle\sum_{n=1}^{\infty}\frac{\sin^2n}{n^4}=\frac{(\pi-1)^2}6$。

3. （8分）证明向量场 $\boldsymbol v=\left(x^2,yz,\dfrac{y^2}2\right)$ 是全空间的有势场，并求其势函数。

4. （12分）设广义积分为 $\displaystyle\int_1^{+\infty}\frac{e^{\sin x}\cos x}{x^p}\left(1+\frac1x\right)^x\,\mathrm{d} x$（$p>0$）。请分别指出并证明该广义积分绝对收敛和条件收敛时参数 $p$ 的取值范围。

5. （10分）计算 $I=\displaystyle\oint_L\frac{(x-y)\,\mathrm{d} x+(x+4y)\,\mathrm{d} y}{x^2+4y^2}$，其中 $L$ 为单位圆 $x^2+y^2=1$，取逆时针方向。

6. （8分）设 $P(x,y,z)$ 和 $R(x,y,z)$ 在三维空间上有连续偏导数，记上半球面 $S:z=z_0+\sqrt{r^2-(x-x_0)^2-(y-y_0)^2}$，且方向向上。若对任意点 $(x_0,y_0,z_0)$ 和 $r>0$，第二型曲面积分 $\displaystyle\iint_SP\,\mathrm{d} y\,\mathrm{d} z+R\,\mathrm{d} x\,\mathrm{d} y=0$。求证：$\dfrac{\partial P}{\partial x}\equiv0$。

7. （8分）设 $\varphi(t)=\displaystyle\int_0^{+\infty}\frac{\ln(1+tx)}{1+x^2}\,\mathrm{d} x$，其中 $t>0$。

   - (1) （3分）求证：对于任何 $T>0$，广义积分 $\displaystyle\int_0^{+\infty}\frac{\ln(1+tx)}{1+x^2}\,\mathrm{d} x$ 在 $(0,T]$ 上一致收敛。

   - (2) （5分）求证：对任何 $t>0$，有 $\varphi(t)=\varphi\left(\dfrac1t\right)+\dfrac\pi2\ln t$。
