---
title: "2020 年春季学期数学分析 A2 期末试卷及参考解答"
---

# 2020 年春季学期数学分析 A2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2020-spring-final) / [答案](/math/mathematical-analysis-a2/2020-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2020-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（101 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2020-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2020-spring-final/2020-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2020-spring-final.pdf)

</div>

1. 极限 $\displaystyle\lim_{(x,y)\to(0,0)}\frac{x^2y^2}{x^4+y^4}$ 是否存在？

   **【解答】** 沿 $y=0,x\ne0$，原式恒为 $0$；沿 $y=x,x\ne0$，原式恒为 $1/2$。两条趋于原点的路径给出不同极限，故原二元极限不存在。

2. 泰勒展开 $e^{x-y}$ 到二次项。

   **【解答】** 在 $(x_0,y_0)$ 处令 $h=x-x_0,\ k=y-y_0$。由指数函数的一元 Taylor 公式，

   $$
   e^{x-y}=e^{x_0-y_0}\!\left(1+h-k+\frac12(h-k)^2\right)+O\bigl((|h|+|k|)^3\bigr).
   $$

   在通常的原点展开时取 $x_0=y_0=0$ 即可。

3. 计算 $\displaystyle\int_\Gamma xz^2\,\mathrm{d} x+yx^2\,\mathrm{d} y+zy^2\,\mathrm{d} z$，其中 $\Gamma=\{(x,y,z):x=t,y=t^2,z=t^3,0\le t\le1\}$。

   **【解答】** 取题设参数方向 $0\le t\le1$，有 $\,\mathrm{d} x=\,\mathrm{d} t,\,\mathrm{d} y=2t\,\mathrm{d} t,\,\mathrm{d} z=3t^2\,\mathrm{d} t$，因此

   $$
   \int_\Gamma xz^2\,\mathrm{d} x+yx^2\,\mathrm{d} y+zy^2\,\mathrm{d} z
   =\int_0^1(t^7+2t^5+3t^9)\,\,\mathrm{d} t
   =\frac18+\frac13+\frac3{10}=\boxed{\frac{91}{120} }.
   $$

4. 计算积分 $\displaystyle\iint_{0\le x\le y\le1}xy\,\mathrm{d} x\,\mathrm{d} y$。

   **【解答】** 

   $$
   \iint_{0\le x\le y\le1}xy\,\,\mathrm{d} x\,\mathrm{d} y
   =\int_0^1\int_0^yxy\,\,\mathrm{d} x\,\mathrm{d} y
   =\frac12\int_0^1y^3\,\,\mathrm{d} y=\boxed{\frac18}.
   $$

5. 且（原文如此，疑为“求”）$x^2+2y^2+3z^2=21$ 上与 $x+4y+6z=0$ 平行的切平面。

   **【解答】** 切点 $(x_0,y_0,z_0)$ 满足

   $$
   (2x_0,4y_0,6z_0)=\lambda(1,4,6),
   $$

   故 $(x_0,y_0,z_0)=(\lambda/2,\lambda,\lambda)$。代入椭球方程得 $(21/4)\lambda^2=21$，即 $\lambda=\pm2$。两个切点为 $(1,2,2)$、$(-1,-2,-2)$，相应切平面为

   $$
   \boxed{x+4y+6z=21},\qquad \boxed{x+4y+6z=-21}.
   $$

6. 设 $I=[0,1]\times[0,1]$，函数 $f$ 满足 $\displaystyle\int_I f\,\mathrm{d} x\,\mathrm{d} y>1$。证明：存在非零面积的矩形，$f$ 在这上面恒大于 1。

   **【解答】** 按教材二重 Riemann 积分的定义，令 $g=f-1$。因为 $I=[0,1]^2$ 的面积为 $1$，所以
   $\iint_I g(x,y)\,dx\,dy=\iint_I f(x,y)\,dx\,dy-1>0$。
   可积函数的积分等于其下和的上确界，故存在一个矩形分割，使 $g$ 的下和严格大于零。记各小矩形为 $Q_j$，令 $m_j=\inf_{Q_j}g$，则该下和为 $\sum_j m_j\,\operatorname{area}(Q_j)>0$。至少一项严格为正，于是相应的 $Q_j$ 面积非零且 $m_j>0$。在整个 $Q_j$ 上都有 $f=g+1>1$，这就是所求矩形。

7. 计算曲线 $x^2+y^2-2z=0$，$x^2+xy+y^2-1=0$ 上与原点距离的极值。

   **【解答】** 令 $u=(x+y)/\sqrt2,v=(x-y)/\sqrt2$，则约束为 $3u^2+v^2=2$，且

   $$
   s=x^2+y^2=u^2+v^2=2-2u^2\in[2/3,2],\qquad z=s/2.
   $$

   距离平方为 $\rho^2=s+s^2/4$，在 $s\ge0$ 严格递增。故

   $$
   \boxed{\rho_{\min}=\sqrt7/3},\qquad
   \boxed{\rho_{\max}=\sqrt3}.
   $$

   最小值在 $(1/\sqrt3,1/\sqrt3,1/3)$、$(-1/\sqrt3,-1/\sqrt3,1/3)$ 取得；最大值在 $(1,-1,1)$、$(-1,1,1)$ 取得。

8. 设 $\Phi(x,y)=(e^x\cos y,e^x\sin y)$。

   - (1) 证明：$\Phi$ 局部为单射且为开映射，但整体不是单射。

     **【解答】** **局部单射.**

     $$
     D\Phi(x,y)=
     \begin{pmatrix}e^x\cos y&-e^x\sin y\\mathrm{e}^x\sin y&e^x\cos y\end{pmatrix},
     \qquad \det D\Phi=e^{2x}>0.
     $$

     由反函数定理，每一点均有邻域使 $\Phi$ 成为到其像开集的微分同胚，特别地是单射。

     **开映射.** 由 $\det D\Phi=e^{2x}\ne0$，对任意开集 $U$ 及 $p\in U$，反函数定理允许在 $U$ 内选择 $p$ 的开邻域 $V_p$，使 $\Phi(V_p)$ 是开集。因此

     $$
     \Phi(U)=\bigcup_{p\in U}\Phi(V_p)
     $$

     为开集，故 $\Phi$ 是开映射。

     **非整体单射.** 由于 $\Phi(0,0)=(1,0)=\Phi(0,2\pi)$，而 $(0,0)\ne(0,2\pi)$，所以 $\Phi$ 不是整体单射。

   - (2) 设区域 $D=\{(x,y)\mid(x-1)^2+y^2<1\}$。求 $\Psi$ 的显式表达式使得 $\Psi(1,0)=(0,0)$，且在 $D$ 上有 $\Phi\circ\Psi=\mathrm{Id}$。

     **【解答】** 在 $D$ 上有 $x>0$。定义

     $$
     \boxed{\Psi(x,y)=\left(\frac12\ln(x^2+y^2),\arctan\frac yx\right)},
     $$

     其中反正切取 $(-\pi/2,\pi/2)$ 内的主值。若 $r=\sqrt{x^2+y^2}$，$\theta=\arctan(y/x)$，则 $\cos\theta=x/r,\sin\theta=y/r$，从而 $\Phi(\Psi(x,y))=(x,y)$。并且 $\Psi(1,0)=(0,0)$，符合要求。

9. 设 $\Sigma$ 为圆心在 $(1,0,0)$、半径为 2 的球面，$\mathbf n$ 为其单位外法向量，向量场

   $$
   \mathbf E=\frac1{(x^2+y^2+z^2)^{3/2} }(x,y,z).
   $$

   计算 $\displaystyle\int_\Sigma\mathbf E\cdot\mathbf n\,\mathrm{d} S$。

   **【解答】** 令 $r=\sqrt{x^2+y^2+z^2}$。在 $r>0$ 上直接求导得 $\nabla\cdot(\mathbf r/r^3)=3r^{-3}-3r^2r^{-5}=0$。原点位于大球内部，取 $0<\varepsilon<1$，以原点为心的小闭球包含于大球内部。在挖去小球后的区域用散度定理，内边界的区域外法向为 $-\mathbf r/\varepsilon$，故

   $$
   0=\iint_\Sigma\mathbf E\cdot\mathbf n\,\,\mathrm{d} S
   +\iint_{r=\varepsilon}-\varepsilon^{-2}\,\,\mathrm{d} S
   =\iint_\Sigma\mathbf E\cdot\mathbf n\,\,\mathrm{d} S-4\pi.
   $$

   因此所求通量为 $\boxed{4\pi}$。

10. 设 $A,B$ 为 $\mathbb R^3\setminus\{0\}$ 上给定的两点，向量场 $\displaystyle\mathbf F=\frac1{x^2+y^2+z^2}(x,y,z)$，计算 $\displaystyle\int_A^B\mathbf F\cdot\mathrm d\mathbf r$。

    **【解答】** 在 $\mathbb R^3\setminus\{0\}$ 上，

    $$
    \nabla\ln|\mathbf r|=\frac{\mathbf r}{|\mathbf r|^2}=\mathbf F.
    $$

    因此对任意避开原点、从 $A$ 到 $B$ 的分段光滑路径，

    $$
    \boxed{\int_A^B\mathbf F\cdot\,\mathrm{d}\mathbf r=\ln|B|-\ln|A|
    =\ln\frac{|B|}{|A|} }.
    $$

11. 证明流形上的黎曼可积是良好定义的，黎曼可积函数的积分值也是良好定义的。

    **【解答】** 要积分标量函数，先固定体积密度 $\mu$。嵌入欧氏空间的正则子流形可用诱导度量的密度；抽象流形可给定黎曼度量。在坐标 $x$ 内 $\mu=\rho_x(x)|\mathrm dx|$，换用 $y$ 时有 $\rho_y(y)=\rho_x(x(y))|\det(\partial x/\partial y)|$。因此对支撑紧含于二图重叠处的有界函数 $h$，欧氏黎曼积分的换元定理保证：$h\rho_x$ 可积当且仅当 $h\rho_y$ 可积，且二图中所得数值相同（光滑换元及其逆在局部紧集上保持零测集；也可由黎曼可积的间断点判据得可积性）。

    对紧支撑的局部黎曼可积 $f$，用有限个坐标图及从属于它们的光滑单位分解 $\{\chi_i\}$，在各图中积分 $\chi_i f$ 后求和。另一组选取 $\{\psi_j\}$ 给出的两种和，用 $\chi_i\psi_j$ 作共同细分；每个双指标项在两张图中相等，再用 $\sum_i\chi_i=\sum_j\psi_j=1$ 得两和相同。反向用同一细分并有限求和也得到任意图中可积，故可积性和积分值均与所用坐标与分解无关。非紧支撑的绝对可积情形可用局部有限分解，绝对收敛允许重排。若流形仅给光滑结构而未指定密度，则一般标量函数没有规范积分值：即使在同一坐标中，将密度乘二也会将积分乘二。
