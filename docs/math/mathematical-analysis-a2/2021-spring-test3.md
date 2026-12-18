---
title: "2021 年春季学期数学分析 A2 第三次单元测试试卷"
---

# 2021 年春季学期数学分析 A2 第三次单元测试试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a2/2021-spring-test3-answers) / [试题+答案](/math/mathematical-analysis-a2/2021-spring-test3-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2021-spring-test3.pdf) · [⬇️ 下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2021-spring-test3.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2021-spring-test3/2021-spring-test3.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2021-spring-test3-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2021-spring-test3-2.pdf)

</div>

1. 计算下列各题（每题 10 分，共 50 分）：

   - (a) 设 $\Gamma$ 为椭圆 $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1\ (a,b>0)$ 在第二象限中的部分，计算 $\displaystyle\int_\Gamma xy\,\mathrm{d} s$.

   - (b) $\Gamma$ 是球面 $x^2+y^2+z^2=1$ 与平面 $x+y+z=0$ 交成的圆周，从第一卦限看 $\Gamma$，逆时针方向为正向。计算 $\displaystyle\int_\Gamma\,\mathrm{d} x+y\,\mathrm{d} y$.

   - (c) $\Sigma$ 为第一卦限中的球面 $x^2+y^2+z^2=a^2$，计算 $\displaystyle\int_\Sigma x^2\,\mathrm{d}\sigma$.

   - (d) $\Sigma$ 为椭球面 $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}=1$ 的外侧，计算积分

     $$
     \iint\limits_\Sigma\,\mathrm{d} y\,\mathrm{d} z+y\,\mathrm{d} z\,\mathrm{d} x+y^2\,\mathrm{d} x\,\mathrm{d} y.
     $$

   - (e) 计算 $\displaystyle\int_\Gamma y\,\mathrm{d} x+z\,\mathrm{d} y+x\,\mathrm{d} z$，其中 $\Gamma$ 是平面 $x+y=2$ 和球面 $x^2+y^2+z^2=2(x+y)$ 交成的圆周，从原点看去，顺时针方向是 $\Gamma$ 的正向。

2. 设 $\mathbf v=(P,Q,R)$ 为向量场，各分量具有二阶连续偏导数，证明：

   $$
   \nabla(\nabla\cdot\mathbf v)-\nabla\times(\nabla\times\mathbf v)=\Delta\mathbf v,
   $$

   其中 $\Delta\mathbf v=(\Delta P,\Delta Q,\Delta R)$.（10 分）

3. 证明向量场 $\mathbf v=((2x+y+z)yz,(x+2y+z)zx,(x+y+2z)xy)$ 是有势场，并求出它所有的势函数。（10 分）

4. 设在 $\mathbb R^3$ 空间中光滑曲面 $\Sigma$ 围成闭区域 $\Omega$，外法向 $\mathbf n$ 指向 $S$（原文如此）的正侧。函数 $u,v$ 在 $\Omega$ 上具有二阶的连续偏导数。证明（a--d 每题 5 分，e 题 10 分，共 30 分）

   - (a) $\displaystyle\iiint\limits_\Omega v\Delta u\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z=-\iiint\limits_\Omega\nabla u\cdot\nabla v\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z+\int_\Sigma v\frac{\partial u}{\partial\mathbf n}\,\mathrm{d}\sigma$.

   - (b) $\displaystyle\iiint\limits_\Omega(v\Delta u-u\Delta v)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z=\int_\Sigma\left(v\frac{\partial u}{\partial\mathbf n}-u\frac{\partial v}{\partial\mathbf n}\right)\,\mathrm{d}\sigma$.

   - (c) $u$ 在 $\Omega$ 中满足 $\Delta u=0$（此时称 $u$ 为 $\Omega$ 上的调和函数）当且仅当对于 $\Omega$ 中任意简单闭曲面 $S$ 有 $\displaystyle\int_S\frac{\partial u}{\partial\mathbf n}\,\mathrm{d}\sigma=0$.

   - (d) 若 $u$ 为 $\Omega$ 上的调和函数，则 $u$ 在 $\Omega$ 内部的值由它在 $\Sigma$ 上的值唯一确定。

   - (e) 若 $u$ 为 $\Omega$ 上的调和函数，$(x_0,y_0,z_0)\in\Omega^\circ$，$B_r(x_0,y_0,z_0)$ 表示以 $(x_0,y_0,z_0)$ 为球心，$r>0$ 为半径的球，其包含在 $\Omega$ 中，则有

     $$
     u(x_0,y_0,z_0)=\frac1{4\pi r^2}\int\limits_{\partial B_r(x_0,y_0,z_0)}u(x,y,z)\,\mathrm{d}\sigma.
     $$
