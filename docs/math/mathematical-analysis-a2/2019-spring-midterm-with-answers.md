---
title: "2019 年春季学期数学分析 A2 期中试卷及参考解答"
---

# 2019 年春季学期数学分析 A2 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2019-spring-midterm) / [答案](/math/mathematical-analysis-a2/2019-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2019-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2019-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2019-spring-midterm/2019-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2019-spring-midterm.pdf)

</div>

1. （每小题 10 分）计算题（给出必要的计算步骤）

   1. 求曲面 $\mathbf r=(u\cos v,u\sin v,v)$ 在点 $\left(\sqrt2,\sqrt2,\dfrac\pi4\right)$ 处的切平面和法线方程。

      **【解答】** 给定点对应 $u=2,v=\pi/4$。在该处

      $$
      \mathbf r_u=(\sqrt2/2,\sqrt2/2,0),\qquad
      \mathbf r_v=(-\sqrt2,\sqrt2,1),
      $$

      故非零法向量 $\mathbf n=\mathbf r_u\times\mathbf r_v=(\sqrt2/2,-\sqrt2/2,2)$。切平面为

      $$
      \boxed{\sqrt2(x-y)+4z-\pi=0}.
      $$

      法线为 $\displaystyle (x,y,z)=(\sqrt2,\sqrt2,\pi/4)+t(\sqrt2/2,-\sqrt2/2,2)$，$t\in\mathbb R$。

   2. 计算映射 $\mathbf f=(\cos(x^2+y^2),\sin(xy))^T$ 在点 $(1,1)$ 处的 Jacobi 矩阵。

      **【解答】** 对两个分量逐个求偏导：

      $$
      J\mathbf f(x,y)=\begin{pmatrix}
      -2x\sin(x^2+y^2)&-2y\sin(x^2+y^2)\\
      y\cos(xy)&x\cos(xy)
      \end{pmatrix}.
      $$

      故 $\displaystyle J\mathbf f(1,1)=
      \begin{pmatrix}-2\sin2&-2\sin2\\\cos1&\cos1\end{pmatrix}$。

   3. 将函数 $f(x,y)=e^{x^2+y^2}\sin(x^2+y^2)$ 在点 $(1,1)$ 处泰勒展开到二次项。

      **【解答】** 令 $h=x-1,k=y-1$，$r=\sqrt{h^2+k^2}$，$\rho=2(h+k)+h^2+k^2$，并设 $g(s)=e^s\sin s$。则

      $$
      g'(2)=e^2(\sin2+\cos2),\qquad g''(2)=2e^2\cos2.
      $$

      因 $\rho=O(r)$，$\rho^2=4(h+k)^2+O(r^3)$，一元 Taylor 公式给出

      $$
      \begin{aligned}
      f(x,y)={}&e^2\sin2+2e^2(\sin2+\cos2)(h+k)\\
      &+e^2(\sin2+\cos2)(h^2+k^2)
      +4e^2\cos2\,(h+k)^2+o(h^2+k^2).
      \end{aligned}
      $$

2. （12 分）
   设函数 $y=y(x)$ 是由方程 $F(x,y)=0$ 所确定的隐函数。

   - (1) 计算 $\dfrac{\mathrm d^2y}{\mathrm dx^2}$。

     **【解答】** 设 $F$ 二阶连续可微且 $F_y\ne0$。从 $F_x+F_y y'=0$ 得 $y'=-F_x/F_y$，再求导得 $F_{xx}+2F_{xy}y'+F_{yy}(y')^2+F_y y''=0$，故

     $$
     y''=-\frac{F_{xx}F_y^2-2F_{xy}F_xF_y+F_{yy}F_x^2}{F_y^3}.
     $$

   - (2) 求出曲线 $F(x,y)=0$ 是直线的充要条件（需说明理由）。

     **【解答】** 沿所选分支 $F_{xx}F_y^2-2F_{xy}F_xF_y+F_{yy}F_x^2\equiv0$ 即为所求充要条件：它等价于 $y''\equiv0$，在连通区间上又等价于 $y(x)=mx+b$，常值分支也包括在内。

3. （18 分）
   设 $\alpha$ 是实数，

   $$
   f(x,y)=\begin{cases}\dfrac{|xy|^\alpha}{x^2+y^2}, & (x,y)\ne(0,0),\\[2mm] 0, & (x,y)=(0,0),\end{cases}
   $$

   - (1) 证明：当且仅当 $\alpha>1$ 时，$f(x,y)$ 在 $(0,0)$ 处连续。

     **【解答】** 令 $r=\sqrt{x^2+y^2}$。当 $\alpha>0$ 时，由 $|xy|\le r^2/2$ 得 $|f|\le2^{-\alpha}r^{2\alpha-2}$，故 $\alpha>1$ 时 $f$ 在原点连续。沿 $x=y=t\ne0$，$f(t,t)=|t|^{2\alpha-2}/2$，当 $\alpha\le1$ 时它不趋于 $0$，故不可能连续。（$\alpha\le0$ 时轴上的零幂或负幂不能一律按通常规则定义；上述对角线检验表明，任意补定义这些轴值也不可能使它在原点连续。）

   - (2) 问当且仅当 $\alpha$ 取何值时，$f(x,y)$ 在 $(0,0)$ 处可微（需说明理由）？

     **【解答】** 可微必先连续，故只需考虑 $\alpha>1$。此时坐标轴上 $f=0$，原点两偏导均为零。由 $|f|\le2^{-\alpha}r^{2\alpha-2}$，当 $\alpha>3/2$ 时 $f=o(r)$，可微。当 $1<\alpha\le3/2$ 时，$f(t,t)/(\sqrt2|t|)=|t|^{2\alpha-3}/(2\sqrt2)$ 不趋于零，故不可微。所以当且仅当 $\alpha>3/2$ 时 $f$ 在 $(0,0)$ 处可微。

4. （10 分）设函数 $u=u(x,y,z)$ 是由方程

   $$
   \frac{x^2}{a^2+u}+\frac{y^2}{b^2+u}+\frac{z^2}{c^2+u}=1
   $$

   所确定的隐函数，其中 $a,b,c$ 是实常数。证明：$|\operatorname{grad}u|^2=2\mathbf r\cdot\operatorname{grad}u$，其中 $\operatorname{grad}u=\left(\dfrac{\partial u}{\partial x},\dfrac{\partial u}{\partial y},\dfrac{\partial u}{\partial z}\right)$，$\mathbf r=(x,y,z)$。

   **【解答】** 记

   $$
   S=\frac{x^2}{(a^2+u)^2}+\frac{y^2}{(b^2+u)^2}+\frac{z^2}{(c^2+u)^2}.
   $$

   在题设方程有意义的点，三个分母非零，且 $(x,y,z)\ne0$（否则左边为零），故 $S>0$。方程左边减 $1$ 对 $u$ 的偏导为 $-S\ne0$，可应用隐函数定理。逐项求导得

   $$
   \nabla u=\frac2S\left(\frac{x}{a^2+u},\frac{y}{b^2+u},\frac{z}{c^2+u}\right).
   $$

   因此

   $$
   |\nabla u|^2=\frac4S,\qquad
   \mathbf r\cdot\nabla u
   =\frac2S\left(\frac{x^2}{a^2+u}+\frac{y^2}{b^2+u}+\frac{z^2}{c^2+u}\right)=\frac2S.
   $$

   从而 $|\nabla u|^2=2\mathbf r\cdot\nabla u$。

5. （10 分）在区间 $[0,1]$ 内用线性函数 $ax+b$ 近似代替函数 $x^2$，使得平方误差 $\displaystyle\int_0^1|x^2-(ax+b)|^2\,\mathrm{d} x$ 最小，试确定函数 $ax+b$。

   **【解答】** 令 $E(a,b)=\int_0^1(x^2-ax-b)^2\,\,\mathrm{d} x$。对任意非零 $(s,t)$，$\int_0^1(sx+t)^2\,\,\mathrm{d} x>0$，故 $E$ 为严格凸二次函数，其驻点必为唯一全局最小点。求偏导得到

   $$
   \frac a3+\frac b2=\frac14,\qquad \frac a2+b=\frac13.
   $$

   联立解得 $a=1,b=-1/6$，故所求函数是 $\boxed{x-\frac16}$。

6. （10 分）设光滑封闭曲面 $S$ 的方程为 $F(x,y,z)=0$，证明：$S$ 上任何两个相距最远点处的切平面互相平行，且垂直于这两点的连线。

   **【解答】** 光滑封闭曲面 $S$ 是紧致无边曲面，故距离平方在 $S\times S$ 上取得最大值。设最远点为 $p,q$，则 $p\ne q$。
   在 $p$ 附近，光滑曲面可用一个局部正则方程 $G=0$ 表示，$\nabla G(p)\ne0$；即使原写出的 $F$ 梯度退化，也可选取这样的 $G$。固定 $q$，在 $G=0$ 上对 $|x-q|^2$ 应用 Lagrange 乘数法，得到

   $$
   2(p-q)=\lambda\nabla G(p).
   $$

   所以 $p-q$ 是 $S$ 在 $p$ 处的法向量。同理在 $q$ 附近取局部正则方程 $H=0$，得到 $2(q-p)=\mu\nabla H(q)$。两处法向量均平行于连线 $pq$，因此两切平面互相平行，且都垂直于该连线。

7. （10 分）设 $D$ 是 $n$ 维欧氏空间 $\mathbf R^n$ 中的有界闭集，映射 $\mathbf f:D\to D$，且映射 $\mathbf f$ 满足：对任意 $\mathbf x,\mathbf y\in D$，有 $\|\mathbf f(\mathbf x)-\mathbf f(\mathbf y)\|=\|\mathbf x-\mathbf y\|$。证明：$\mathbf f(D)=D$。

   **【解答】** 若 $D=\varnothing$，结论显然。否则等距条件保证 $\mathbf f$ 连续，故 $\mathbf f(D)$ 是非空紧集。若存在 $p\in D\setminus\mathbf f(D)$，则

   $$
   \delta=\operatorname{dist}(p,\mathbf f(D))>0.
   $$

   令 $x_k=\mathbf f^k(p)\in D$。对 $m>n\ge0$，由迭代保持距离，

   $$
   \|x_m-x_n\|=\|\mathbf f^{m-n}(p)-p\|\ge\delta,
   $$

   因为 $\mathbf f^{m-n}(p)\in\mathbf f(D)$。但紧集中的点列有收敛子列，该子列应为 Cauchy 列，与任意两项距离至少为 $\delta$ 矛盾。故 $\mathbf f(D)=D$。
