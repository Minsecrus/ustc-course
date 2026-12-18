---
title: "2020 年春季学期数学分析 B2 期末试卷"
---

# 2020 年春季学期数学分析 B2 期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b2/2020-spring-final-answers) / [试题+答案](/math/mathematical-analysis-b2/2020-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-final.pdf) · [⬇️ 下载 PDF（60 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2020-spring-final/2020-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2020-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2020-spring-final-2.pdf) · [🗂️ 原合集（第 22-23 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

1. （10分）设 $f(u,v)$ 在 $\mathbb R^2$ 上有连续的偏导数，令 $F(\alpha)=\displaystyle\int_{\sin\alpha}^{\cos\alpha}f(x+\alpha,x-\alpha)\,\mathrm{d} x$，求 $F'(\alpha)$。

2. （10分）计算三重积分 $\displaystyle\iiint\limits_V(x^2+y^2)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z$，其中积分区域 $V$ 由曲面 $z=\frac12(x^2+y^2)$ 与平面 $z=8$ 所围成。

3. （10分）计算积分 $\displaystyle\int_0^{+\infty}\frac{\mathrm e^{-ax}-\mathrm e^{-bx} }x\sin x\,\mathrm{d} x$，其中 $0<a<b$。

4. （10分）设 $n,m>0$，利用 Euler 积分计算积分 $\displaystyle\int_0^1\frac{x^{n-1} }{\sqrt{1-x^m} }\,\mathrm{d} x$。

5. （10分）计算曲面积分 $I=\displaystyle\iint_\Sigma x\,\mathrm{d} y\,\mathrm{d} z+y\,\mathrm{d} z\,\mathrm{d} x+z\,\mathrm{d} x\,\mathrm{d} y$，其中 $\Sigma$ 为圆柱面 $x^2+y^2=1$ 被 $z=0$ 和 $z=3$ 所截部分的外侧。

6. （10分）

   - (1) 将函数 $f(x)=\begin{cases}1, & |x|<\frac\pi2\\[1mm]0, & \frac\pi2\le|x|\le\pi\end{cases}$ 展开成以 $2\pi$ 为周期的 Fourier 级数（须讨论其收敛性）。

   - (2) 分别求级数 $\displaystyle\sum_{n=0}^{\infty}\frac{(-1)^n}{2n+1}$ 和 $\displaystyle\sum_{n=0}^{\infty}\frac1{(2n+1)^2}$ 的值。

7. （6分）试定出正数 $\lambda$，使下列曲面

   $$
   F(x,y,z)=xyz-\lambda=0,\quad G(x,y,z)=\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}-1=0
   $$

   在第一象限某一点相切，即有共同的切平面。

8. （10分）讨论 $f(x,y)=\begin{cases}\dfrac{xy}{\sqrt{x^2+y^2} }, & (x,y)\ne(0,0)\\[2mm]0, & (x,y)=(0,0)\end{cases}$ 在 $(0,0)$ 处的连续性和可微性。

9. （6分）设 $f(x,y),g(x,y)$ 在单位圆盘 $U=\{(x,y):\ x^2+y^2\le1\}$ 上有一阶连续偏导数，且 $\dfrac{\partial f}{\partial y}=\dfrac{\partial g}{\partial x}$，证明：在单位圆周上存在一点 $(\xi,\eta)$，使得 $f(\xi,\eta)\eta=g(\xi,\eta)\xi$。

10. （6分）设函数 $f(x,y,z)$ 在区域 $\Omega=\{(x,y,z):x^2+y^2+z^2\le1\}$ 上具有连续的二阶偏导数，且满足 $\dfrac{\partial^2f}{\partial x^2}+\dfrac{\partial^2f}{\partial y^2}+\dfrac{\partial^2f}{\partial z^2}=\sqrt{x^2+y^2+z^2}$，计算

    $$
    I=\iiint\limits_\Omega\left(x\frac{\partial f}{\partial x}+y\frac{\partial f}{\partial y}+z\frac{\partial f}{\partial z}\right)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z.
    $$

11. （12分）

    1. 设 $u=ax+by$，$v=cx+dy$，其中 $\begin{pmatrix}a&b\\c&d\end{pmatrix}$ 是正交常数矩阵。

       证明：对平面上任意的光滑（至少有二阶连续偏导数）数量场 $f$，有

       $$
       \frac{\partial^2f}{\partial u^2}+\frac{\partial^2f}{\partial v^2}=\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}
       $$

    2. 设变换 $u=u(x,y)$，$v=v(x,y)$ 有二阶连续的偏导数。已知对平面的任意光滑数量场 $f$，下列等式成立

       $$
       \frac{\partial^2f}{\partial u^2}+\frac{\partial^2f}{\partial v^2}=\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}.
       $$

       - (1) 证明：参数变换的 Jacobi 矩阵 $\begin{pmatrix}\frac{\partial u}{\partial x}&\frac{\partial u}{\partial y}\\[1mm]\frac{\partial v}{\partial x}&\frac{\partial v}{\partial y}\end{pmatrix}$ 是正交矩阵。

       - (2) 证明：$\begin{pmatrix}\frac{\partial u}{\partial x}&\frac{\partial u}{\partial y}\\[1mm]\frac{\partial v}{\partial x}&\frac{\partial v}{\partial y}\end{pmatrix}$ 是常值矩阵。
