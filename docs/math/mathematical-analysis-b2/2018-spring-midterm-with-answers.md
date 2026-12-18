---
title: "2018 年春季学期数学分析 B2 期中试卷及参考解答"
---

# 2018 年春季学期数学分析 B2 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2018-spring-midterm) / [答案](/math/mathematical-analysis-b2/2018-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2018-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（96 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2018-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2018-spring-midterm/2018-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2018-spring-midterm.pdf) · [🗂️ 原合集（第 8 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

1. （本题 10 分）设 $\Phi(x,y,z)$ 是三元可微函数且方程 $\Phi(x,y,z)=0$ 能确定可微的隐函数 $x=x(y,z)$，$y=y(z,x)$，$z=z(x,y)$。求 $\dfrac{\partial x}{\partial y}\cdot\dfrac{\partial y}{\partial z}\cdot\dfrac{\partial z}{\partial x}$。

   **【解答】** 根据隐函数求导法则，

   $$
   \frac{\partial x}{\partial y}=-\frac{\partial\Phi}{\partial y}\bigg/\frac{\partial\Phi}{\partial x},\qquad
   \frac{\partial y}{\partial z}=-\frac{\partial\Phi}{\partial z}\bigg/\frac{\partial\Phi}{\partial y},\qquad
   \frac{\partial z}{\partial x}=-\frac{\partial\Phi}{\partial x}\bigg/\frac{\partial\Phi}{\partial z}.
   $$

   故 $\dfrac{\partial x}{\partial y}\cdot\dfrac{\partial y}{\partial z}\cdot\dfrac{\partial z}{\partial x}=-1$。

   **注**  每个偏导数给 3 分，结论给 1 分。

   **补充说明**  也可不假设 $\Phi$ 的三个偏导数非零：记三个隐函数为 $x=X(y,z)$，$y=Y(z,x)$，$z=Z(x,y)$，它们在同一点的公共邻域内描述同一个零集。固定 $z$ 得恒等式 $Z(X(y,z),y)=z$，故 $Z_xX_y+Z_y=0$；固定 $x$ 得 $Y(Z(x,y),x)=y$，故 $Y_zZ_y=1$。联立即得 $X_yY_zZ_x=-1$。

2. （本题 10 分）设 $F(x,y)$ 是二元可微函数。求证空间中存在一条直线使得由方程 $F(x-ay,z-by)=0$（$a,b$ 是常数）表示的曲面的切平面总与此直线平行。

   **【解答】** **证明**  设 $G(x,y,z)=F(x-ay,z-by)$。则

   $$
   G'_x=F'_1,\quad G'_y=-aF'_1-bF'_2,\quad G'_z=F'_2.
   $$

   因此，切平面的法向为

   $$
   \vec n=(G'_x,G'_y,G'_z)=(F'_1,-aF'_1-bF'_2,F'_2).
   $$

   因为 $\vec n\cdot(a,1,b)=0$，所以切平面法向与常向量 $(a,1,b)$ 垂直。故，切平面与以 $(a,1,b)$ 为方向的直线平行。

   **注**  求出切平面的法向给 5 分，得出结论再给 5 分。

   **补充说明**  记 $\boldsymbol d=(a,1,b)$。对曲面上任一点 $P$，直线 $P+t\boldsymbol d$ 保持 $x-ay$ 与 $z-by$ 不变，因而整条直线都在曲面上，故 $\boldsymbol d$ 总属于切平面的方向空间；这一论证在定义函数梯度为零而曲面仍有切平面时也适用。

3. （本题 15 分）讨论函数

   $$
   f(x,y)=\begin{cases}(x^2+y^2)\sin\dfrac1{\sqrt{x^2+y^2} }, & x^2+y^2\ne0,\\[2mm] 0, & x^2+y^2=0\end{cases}
   $$

   在原点的可微性，以及它在原点的偏导数是否连续？

   **【解答】** 记 $\rho=\sqrt{x^2+y^2}$。则

   $$
   f(x,y)=f(0,0)+\rho^2\sin\frac1\rho=o(\rho)\quad(\rho\to0).
   $$

   这说明 $f$ 在 $(0,0)$ 可微，且 $\dfrac{\partial f}{\partial x}=\dfrac{\partial f}{\partial y}=0$。

   $$
   \begin{aligned}
   \frac{\partial f}{\partial x}&=2x\sin\frac1\rho+\rho^2\cos\frac1\rho\cdot\frac{-x}{\rho^3}=2x\sin\frac1\rho-\frac x\rho\cos\frac1\rho,\\
   \frac{\partial f}{\partial y}&=2y\sin\frac1\rho+\rho^2\cos\frac1\rho\cdot\frac{-y}{\rho^3}=2y\sin\frac1\rho-\frac y\rho\cos\frac1\rho.
   \end{aligned}
   $$

   $(x,y)$ 沿直线 $y=x$ 趋于 $(0,0)$ 时，$\dfrac{\partial f}{\partial x}$，$\dfrac{\partial f}{\partial y}$ 都无极限。故，它们不连续。

   **注**  可微给 5 分，偏导数计算给 5 分，不连续给 5 分。

4. （本题 15 分）设 $a_j>0$（$j=1,2,\cdots,n$）。求函数 $f(x_1,\cdots,x_n)=x_1^2+x_2^2+\cdots+x_n^2$ 在条件 $a_1x_1+a_2x_2+\cdots+a_nx_n=1$ 之下的最小值。

   **【解答】** 因为 $f$ 是非负系数的多项式，所以 $f$ 在所给条件下有最小值，但无最大值。构造函数

   $$
   F(x_1,\cdots,x_n,\lambda)=\sum_{i=1}^n x_i^2-\lambda\left(\sum_{i=1}^n a_ix_i-1\right).
   $$

   根据 Lagrange 乘数法，$f$ 取到极值的点应为 $F$ 的驻点，即有，

   $$
   \begin{aligned}
   2x_i-\lambda a_i&=0,\quad(i=1,2,\cdots,n)\qquad\text{(1)}\\
   \sum_{i=1}^n a_ix_i-1&=0.\qquad\text{(2)}
   \end{aligned}
   $$

   从 (1) 可得 $x_i=\lambda\frac{a_i}2$，代入 (2) 得 $\lambda=\frac2{\sum_{i=1}^n a_i^2}$。因此，得唯一的驻点 $P=\left(\frac{a_1}{Mb_1},\cdots,\frac{a_n}M\right)$（原文如此，第一个分量应为 $\frac{a_1}{M}$），其中 $M=\sum_{i=1}^n a_i^2$。该驻点必为 $f$ 在所给条件下的最小值点。因此，在所给条件下 $f$ 的最小值是

   $$
   \sum_{i=1}^n\left(\frac{a_i}M\right)^2=\frac1M.
   $$

   **注**  构造 $F$ 给 3 分。求出驻点 4 分。判断驻点为最小值点 4 分。求出最小值 4 分。

   **补充说明**  驻点为最小值点也可由 Cauchy--Schwarz 不等式直接看出：$1=\left(\sum_i a_ix_i\right)^2\le M\sum_i x_i^2$，等号当且仅当 $x$ 与 $(a_1,\cdots,a_n)$ 成比例，即 $x=P$。

5. （本题 15 分）求定义在星形区域 $D=\{(x,y)\mid x^{\frac23}+y^{\frac23}\leqslant1\}$ 上满足 $f(1,0)=1$ 的正值连续函数 $f(x,y)$ 使得 $\displaystyle\iint\limits_D\frac{f(x,y)}{f(y,x)}\,\mathrm{d} x\,\mathrm{d} y$ 达到最小，并求出这个最小值。

   **【解答】** 对积分 $I=\iint_D\frac{f(x,y)}{f(y,x)}\,\mathrm{d} x\,\mathrm{d} y$ 作变换 $x\to y$，$y\to x$，由 $D$ 的对称性，知 $I=\iint_D\frac{f(y,x)}{f(x,y)}\,\mathrm{d} x\,\mathrm{d} y$。因而

   $$
   \begin{gathered}
   I=\frac12\iint_D\left(\frac{f(x,y)}{f(y,x)}+\frac{f(y,x)}{f(x,y)}\right)\,\mathrm{d} x\,\mathrm{d} y\geqslant\iint_D1\,\mathrm{d} x\,\mathrm{d} y=\sigma(D).\\
   I-\sigma(D)=\frac12\iint_D\left(\sqrt{\frac{f(x,y)}{f(y,x)} }-\sqrt{\frac{f(y,x)}{f(x,y)} }\right)^2\,\mathrm{d} x\,\mathrm{d} y\geqslant0.
   \end{gathered}
   $$

   $I=\sigma(D)$ 当且仅当 $f(x,y)=f(y,x)$。故，所求函数为所有满足 $f(x,y)=f(y,x)$ 及 $f(1,0)=0$（原文如此，题设为 $f(1,0)=1$）的连续正值函数。（8分）

   $D$ 边界的参数方程为 $x=\cos^3\varphi$，$y=\sin^3\varphi$（$0\leqslant\varphi\leqslant2\pi$）。故，$I$ 的最小值为

   $$
   \sigma(D)=4\iint\limits_{\substack{0\leqslant r\leqslant1\\0\leqslant\varphi\leqslant\frac\pi2} }3r\sin^2\varphi\cos^2\varphi\,\mathrm{d} r\,\mathrm{d}\varphi
   =6\int_0^{\frac\pi2}\sin^2\varphi\cos^2\varphi\,\mathrm{d}\varphi=\frac38\pi.\tag*{（7 分）}
   $$

6. （本题 15 分）计算三重积分 $\displaystyle\iiint\limits_V(x^2+y^2)^5z\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z$，其中 $V$ 是圆柱体 $x^2+y^2\leqslant1$ 被曲面 $z=\sqrt{3x^2+y^2+1}$ 及 $Oxy$ 平面所截下的部分。

   **【解答】** 记所求积分为 $I$，则

   $$
   I=\iint\limits_{x^2+y^2\leqslant1}(x^2+y^2)^5\int_0^{\sqrt{3x^2+y^2} }z\,\mathrm{d} z
   =\frac12\iint\limits_{x^2+y^2\leqslant1}(x^2+y^2)^5(3x^2+y^2+1)\,\mathrm{d} x\,\mathrm{d} y.
   $$

   （原文如此：内层积分上限应为 $\sqrt{3x^2+y^2+1}$。）由对称性，

   $$
   \iint\limits_{x^2+y^2\leqslant1}(x^2+y^2)^5x^2\,\mathrm{d} x\,\mathrm{d} y=\iint\limits_{x^2+y^2\leqslant1}(x^2+y^2)^5y^2\,\mathrm{d} x\,\mathrm{d} y,
   $$

   故，

   $$
   I=\frac12\iint\limits_{x^2+y^2\leqslant1}(x^2+y^2)^5(2x^2+2y^2+1)\,\mathrm{d} x\,\mathrm{d} y
   =\frac12\iint\limits_{\substack{0\leqslant r\leqslant1\\0\leqslant\varphi\leqslant2\pi} }r^{10}(2r^2+1)\,r\,\mathrm{d} r\,\mathrm{d}\varphi=\frac{19}{84}\pi.
   $$

7. （本题 10 分）设 $f(x,y)$ 是定义在 $D=\mathbb R^2\setminus\{(0,0)\}$ 上的一阶连续可微函数，满足 $\nabla f\ne0$ 且 $y\frac{\partial f}{\partial x}+x\frac{\partial f}{\partial y}=0$（$\forall\,(x,y)\in D$）。求 $f(x,y)$ 的等值线方程。

   **【解答】** 设 $x=x(t)$，$y=y(t)$（$0\leqslant t\leqslant1$）是等值线 $f(x,y)=C$ 的参数方程。则

   $$
   f(x(t),y(t))=C.
   $$

   两边对变量 $t$ 求导，得

   $$
   x'(t)\frac{\partial f}{\partial x}+y'(t)\frac{\partial f}{\partial y}=0.
   $$

   结合条件 $y\frac{\partial f}{\partial x}+x\frac{\partial f}{\partial y}=0$ 可得

   $$
   x(t)x'(t)-y(t)y'(t)=0,
   $$

   即，$(x^2(t)-y^2(t))'=0$。故，$x^2-y^2=C_1$ 是常数。也就是说 $f$ 在 $D$ 上的等值线方程为

   $$
   x^2-y^2=C_1\ \text{（常数）}.
   $$

   **补充说明**  等值线按连通分支理解：$x^2-y^2=C_1$ 在 $C_1>0$ 时有左右两支，$C_1<0$ 时有上下两支，$C_1=0$ 时为去掉原点的四条射线；不同连通分支上相同的函数值不必对应同一个 $C_1$。

8. （本题 10 分）设 $P$ 是圆 $(x-a)^2+y^2=a^2$（$a>0$）上的动点。从原点往圆过 $P$ 点的切线作垂线，垂足为 $Q$。当 $P$ 沿圆运动时，点 $Q$ 的轨迹是 $xy$ 平面上一条封闭曲线。求此封闭曲线围成区域的面积。

   **【解答】** 设 $A=(a,0)$，$Q$ 点坐标为 $(x,y)$，$AB$（原文如此，据图应为 $AP$）与 $x$ 轴夹角为 $\theta$。则

   $$
   \begin{aligned}
   OQ&=OB+BQ=a\cos\theta+a\\
   x&=OQ\cos\theta=a\cos\theta(1+\cos\theta)\\
   y&=OQ\sin\theta=a\sin\theta(1+\cos\theta),\ (0\leqslant\theta\leqslant2\pi)
   \end{aligned}
   $$

   故，点 $Q$ 的极坐标方程为

   $$
   r=\sqrt{x^2+y^2}=a(1+\cos\theta).
   $$

   <div class="tikz-fig"><img src="/assets/math/mathematical-analysis-b2/2018-spring-midterm-with-answers-fig-01.svg" alt="图 1" /></div>

   $Q$ 的轨迹所围的区域的面积为

   $$
   S=\int_0^{2\pi}\frac12r^2(\theta)\,\mathrm{d}\theta=\frac{a^2}2\int_0^{2\pi}(1+\cos\theta)^2\,\mathrm{d}\theta=\frac32\pi a^2.
   $$

   **注**  求出 $Q$ 点的坐标给 4 分。求出面积给 6 分。
