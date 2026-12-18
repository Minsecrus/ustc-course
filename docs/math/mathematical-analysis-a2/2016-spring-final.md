---
title: "2016 年春季学期数学分析 A2 期末试卷"
---

# 2016 年春季学期数学分析 A2 期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a2/2016-spring-final-answers) / [试题+答案](/math/mathematical-analysis-a2/2016-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2016-spring-final.pdf) · [⬇️ 下载 PDF（54 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2016-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2016-spring-final/2016-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2016-spring-final.pdf)

</div>

1. 计算（60 分）：

   - (1) 讨论二元函数

     $$
     f(x,y)=\begin{cases}\dfrac{x^2y}{x^2+y^2}, & (x,y)\ne(0,0),\\[2mm] 0, & (x,y)=(0,0).\end{cases}
     $$

     在原点 $(0,0)$ 处的连续性、方向导数以及可微性。

   - (2) 计算二重积分

     $$
     \iint_D\arctan\frac yx\,\mathrm{d} x\,\mathrm{d} y,
     $$

     其中 $D=\{(x,y):x^2+y^2\le1\text{ 且 }x,y\ge0\}$。

   - (3) 求函数 $f(x,y)=\cos y+\sin x+\cos(x-y)$ 在正方形 $[0,\pi/2]^2$ 上的极值。

   - (4) 对方程 $e^z-xyz=0$ 叙述隐函数定理，并通过该定理计算 $\dfrac{\partial z}{\partial x}$ 以及 $\dfrac{\partial z}{\partial y}$。

   - (5) 求常数 $c$ 使得向量场

     $$
     \mathbf v=(x^2+5cy+3yz,\ 5x+3czx-2,\ (c+2)xy-4z)
     $$

     是有势场，并求出相应的势函数。

2. （15 分）设点 $P_0(x_0,y_0,z_0)$ 在曲面 $F(x,y,z)=1$ 上并满足 $\nabla F|_{P_0}\ne0$。若函数 $F$ 在 $P_0$ 的某邻域 $U$ 内可微且为 $n$ 次齐次，即

   $$
   F(tx,ty,tz)=t^nF(x,y,z),\ \forall t>0,\ (x,y,z)\in U,
   $$

   证明：此曲面在 $P_0$ 处的切平面方程为

   $$
   xF_x'(P_0)+yF_y'(P_0)+zF_z'(P_0)=n.
   $$

3. （15 分）设 $S$ 是 $\mathbb R^3$ 中的定向曲面，$\mathbf n$ 是 $S$ 的正向单位法向量场，$\partial S$ 是简单分段光滑闭曲线。设 $\mathbf e$ 是一个常向量，$\mathbf r=(x,y,z)$ 是空间位置向量，证明

   $$
   \iint_S\mathbf e\cdot\mathbf n\,\mathrm{d}\sigma=\frac12\int_{\partial S}\mathbf e\times\mathbf r\cdot\mathrm d\mathbf r.
   $$

4. （10 分）设 $\Omega\subset\mathbb R^3$ 为有界闭区域，其边界 $\partial\Omega$ 是可定向的光滑曲面，$\mathbf n$ 是 $\partial\Omega$ 的单位外法向量场。试解决以下问题：

   - (i) 设 $f$ 是 $\Omega$ 上的 $C^2$-标量场，证明：

     $$
     \iint_{\partial\Omega}\frac{\partial f}{\partial\mathbf n}\,\mathrm{d}\sigma=\iiint_\Omega\triangle f\,\mathrm{d}\mu.
     $$

   - (ii) 设 $\mathbf u_1,\mathbf u_2$ 是 $\Omega$ 上的光滑向量场，其满足 $\nabla\times\mathbf u_1=\nabla\times\mathbf u_2$ 且 $\nabla\cdot\mathbf u_1=\nabla\cdot\mathbf u_2$，证明：若 $\mathbf u_1|_{\partial\Omega}=\mathbf u_2|_{\partial\Omega}$，则必有 $\mathbf u_1=\mathbf u_2$。
