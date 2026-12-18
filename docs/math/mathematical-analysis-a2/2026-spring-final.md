---
title: "2026 年春季学期数学分析 A2 期末试卷"
---

# 2026 年春季学期数学分析 A2 期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a2/2026-spring-final-answers) / [试题+答案](/math/mathematical-analysis-a2/2026-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2026-spring-final.pdf) · [⬇️ 下载 PDF（54 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2026-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2026-spring-final/2026-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2026-spring-final.pdf)

</div>

### 第1题（20分，每小题10分）

计算累次积分（给出必要的计算步骤）：

- (1) $\displaystyle\int_0^{2\pi}\,\mathrm{d} x\int_x^{2\pi}\frac{x\sin^2y}{y^2}\,\mathrm{d} y$。
- (2) $\displaystyle\int_0^1\,\mathrm{d} x\int_0^x\,\mathrm{d} y\int_0^y e^{(1-z)^3}\,\mathrm{d} z$。

### 第2题（15分）

计算二重积分 $\displaystyle\iint_Dr^2\sin\theta\sqrt{1-r^2\cos(2\theta)}\,\mathrm{d} r\,\mathrm{d}\theta$，其中 $(r,\theta)$ 是极坐标，

$$
D=\left\{(r,\theta):0\le r\le\frac1{\cos\theta},\quad0\le\theta\le\frac\pi4\right\}.
$$

### 第3题（15分）

求曲面 $\displaystyle\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}=1$ 和 $\displaystyle\frac{x^2}{a^2}+\frac{y^2}{b^2}=\frac{z^2}{c^2}$（$z\ge0,a,b,c>0$）所围成立体的体积。

### 第4题（10分）

求常数 $c$，使向量场

$$
\boldsymbol v=(x^2+5cy+3yz,\;5x+3cxz-2,\;(c+2)xy-4z)
$$

是有势场，并求相应的势函数。

### 第5题（10分）

利用 Green 公式，计算星形线

$$
x=a\cos^3t,\quad y=a\sin^3t,\quad a>0,\quad0\le t\le2\pi
$$

围成的平面图形的面积。

### 第6题（10分）

设 $f$ 是单变量连续函数，计算 $n$ 重累次积分

$$
\int_0^1\,\mathrm{d} x_1\int_0^{x_1}\,\mathrm{d} x_2\cdots\int_0^{x_{n-1} }f(x_n)\,\mathrm{d} x_n.
$$

### 第7题（10分）

设函数 $f(x,y,z)$ 在区域 $\Omega=\{(x,y,z):x^2+y^2+z^2\le1\}$ 上具有连续的二阶偏导数，且满足

$$
\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}+\frac{\partial^2f}{\partial z^2}=\sqrt{x^2+y^2+z^2}.
$$

计算 $\displaystyle\iiint_\Omega\left(x\frac{\partial f}{\partial x}+y\frac{\partial f}{\partial y}+z\frac{\partial f}{\partial z}\right)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z$。

### 第8题（10分）

设 $f(x,y)$ 在矩形 $D=[0,1]\times[0,1]$ 上黎曼可积，且 $0\le f(x,y)\le1$。

- (1) 证明：存在矩形 $D$ 上只取值为0和1的分块（块数有限）函数 $g(x,y)$（即 $g^{-1}(0)$ 是有限块矩形的并集，$g^{-1}(1)$ 也是有限块矩形的并集），使得

  $$
  \iint_Df(x,y)\,\mathrm{d} x\,\mathrm{d} y=\iint_Dg(x,y)\,\mathrm{d} x\,\mathrm{d} y.
  $$

- (2) 证明：对任意 $\varepsilon>0$，存在矩形 $D$ 上只取值为0和1的分块（块数有限）函数 $g(x,y)$，使得对任意 $0\le\alpha\le\beta\le1$，令 $D'=[\alpha,\beta]\times[\alpha,\beta]$，都有

  $$
  \left|\iint_{D'}[f(x,y)-g(x,y)]\,\mathrm{d} x\,\mathrm{d} y\right|<\varepsilon.
  $$
