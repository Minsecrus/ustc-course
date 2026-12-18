---
title: "2024 年春季学期数学分析 A2 第三次小测试卷及参考解答"
---

# 2024 年春季学期数学分析 A2 第三次小测试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2024-spring-quiz3) / [答案](/math/mathematical-analysis-a2/2024-spring-quiz3-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2024-spring-quiz3-with-answers.pdf) · [⬇️ 下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2024-spring-quiz3-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2024-spring-quiz3/2024-spring-quiz3.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2024-spring-quiz3.pdf)

</div>

1. （15 分）计算积分

   $$
   \int_\Gamma(x^2+y^2+z)\,\mathrm{d} s,
   $$

   其中曲线 $\Gamma$ 为 $\begin{cases}x^2+y^2+z^2=R^2,\\x+y+z=R.\end{cases}$

   **【解答】** 若 $R\ne0$，球面与平面的交线为圆，圆心及半径分别为

   $$
   \mathbf c=(R/3,R/3,R/3),\qquad \rho=\sqrt{2/3}\,|R|.
   $$

   取平面内的正交单位向量 $\mathbf e_1=(1,-1,0)/\sqrt2$ 和 $\mathbf e_2=(-1,-1,2)/\sqrt6$。令
   $\mathbf r(t)=\mathbf c+\rho(\mathbf e_1\cos t+\mathbf e_2\sin t)$，$0\le t\le2\pi$，则 $\,\mathrm{d} s=\rho\,\mathrm{d} t$，且
   $z(t)=R/3+(2|R|/3)\sin t$。
   由此 $z$ 在一周上的平均值为 $R/3$，而 $z^2$ 的平均值为 $R^2/9+(4R^2/9)/2=R^2/3$。
   利用球面等式 $x^2+y^2=R^2-z^2$，可得

   $$
   \int_\Gamma(x^2+y^2+z)\,\mathrm{d} s
   =2\pi\rho\left(R^2-\frac{R^2}{3}+\frac R3\right)
   =\frac{2\sqrt6\,\pi}{9}|R|(2R^2+R).
   $$

   若 $R=0$，交集只剩原点，没有非退化的积分曲线；若约定对长度为零的常值参数曲线计算弧长积分，则积分为零。

2. （15 分）计算积分

   $$
   \int_\Gamma(y^2+z^2)\,\mathrm{d} x+(x^2+z^2)\,\mathrm{d} y+(x^2+y^2)\,\mathrm{d} z,
   $$

   其中曲线 $\Gamma$ 是曲面 $x^2+y^2+z^2=4x$ 与 $x^2+y^2=2x$ 的交线（$z\ge0$），曲线方向从原点进入第一卦限。

   **【解答】** 由 $z^2=2x$ 和 $(x-1)^2+y^2=1$，整条有向曲线可取

   $$
   x=1-\cos t,\quad y=\sin t,\quad z=2\sin(t/2),\qquad 0\le t\le 2\pi.
   $$

   $t$ 取小正数时三坐标均正，故方向正确。在反射 $t\mapsto 2\pi-t$ 下，$x,z$ 不变，$y$ 反号，且 $x',z'$ 反号，所以 $(y^2+z^2)x'$ 和 $(x^2+y^2)z'$ 各自积分为零。余下

   $$
   \int_0^{2\pi}\bigl[(1-\cos t)^2+2(1-\cos t)\bigr]\cos t\,\mathrm{d} t=-4\pi,
   $$

   因为 $\cos t$、$\cos^3t$ 整周期积分为零且 $\int_0^{2\pi}\cos^2t\,\mathrm{d} t=\pi$。故所求积分为 $-4\pi$。

3. （10 分）计算积分

   $$
   \iint_\Sigma x\,\mathrm{d} y\,\mathrm{d} z+y\,\mathrm{d} z\,\mathrm{d} x+z\,\mathrm{d} x\,\mathrm{d} y,
   $$

   其中 $\Sigma$ 为三角形 $\{(x,y,z):x,y,z\ge0,\ x+y+z=1\}$，法向量与 $(1,1,1)$ 同向。

   **【解答】** 曲面上 $\mathbf n=(1,1,1)/\sqrt3$，故 $(x,y,z)\cdot\mathbf n=1/\sqrt3$。三角形三边长均为 $\sqrt2$，面积为 $\sqrt3/2$，故通量为 $(1/\sqrt3)(\sqrt3/2)=1/2$。

4. （15 分）证明积分

   $$
   \int_{(1,3,5)}^{(2,4,6)}z\left(\frac1{x^2y}-\frac1{x^2+z^2}\right)\,\mathrm{d} x+\frac z{xy^2}\,\mathrm{d} y+\left(\frac x{x^2+z^2}-\frac1{xy}\right)\,\mathrm{d} z
   $$

   的良定性，并计算出结果。

   **【解答】** 被积形式的自然定义域为 $xy\ne0$，两端点同在分支 $x>0,y>0$ 中，任何允许的连续路径都在这一分支内。在该分支上取

   $$
   U(x,y,z)=\arctan\frac zx-\frac{z}{xy}.
   $$

   直接微分得

   $$
   \,\mathrm{d} U=z\left(\frac1{x^2y}-\frac1{x^2+z^2}\right)\,\mathrm{d} x+
   \frac{z}{xy^2}\,\mathrm{d} y+\left(\frac{x}{x^2+z^2}-\frac1{xy}\right)\,\mathrm{d} z,
   $$

   故积分与路径无关（良定），对任意连接两端点的分段光滑路径，积分都等于

   $$
   U(2,4,6)-U(1,3,5)=\frac{11}{12}+\arctan 3-\arctan 5
   =\frac{11}{12}-\arctan\frac18.
   $$

   最后一步用到两反正切之差在 $(-\pi/2,0)$ 内。

5. （15 分）给定 $\mathbb{R}^3$ 中的向量场 $(z,x,y)$。

   1. 其是否是有势场？若不是，请说明理由；若是，请计算出一个势函数；
   2. 其是否是旋度场？若不是，请说明理由；若是，请计算出一个向量势函数。

   **【解答】** 1. 对 $\mathbf F=(z,x,y)$，

   $$
   \nabla\times\mathbf F
   =(\partial_y y-\partial_z x,\ \partial_z z-\partial_x y,\ \partial_x x-\partial_y z)=(1,1,1)\ne\mathbf 0.
   $$

   光滑有势场的旋度必须为零，故该场不是有势场。

   2. 是旋度场（$\nabla\cdot\mathbf F=0$）。取

   $$
   \mathbf A(x,y,z)=\left(-\frac{y^2}{2},-\frac{z^2}{2},-\frac{x^2}{2}\right).
   $$

   按旋度的分量定义，$\nabla\times\mathbf A=(z,x,y)$。故给定场为旋度场，上式是一个向量势。

6. （10 分）设 $\Sigma$ 为曲面 $z=\frac12(x^2+y^2)$ 在椭球面 $x^2+y^2+4z^2=2$ 内的部分，证明：

   $$
   \iint_\Sigma\sqrt{x+y+2z+1}\,\mathrm{d}\sigma\le\frac{3\pi}2.
   $$

   **【解答】** 记 $r^2=x^2+y^2$。投影区域由 $r^2+r^4\le2$ 给出，即单位圆盘 $D$，面积元为 $\sqrt{1+r^2}\,\mathrm{d} x\,\mathrm{d} y$。设 $A=1+r^2+x+y$，$B=1+r^2$。因

   $$
   A\ge 1+r^2-\sqrt2\,r=\Bigl(r-\frac1{\sqrt2}\Bigr)^2+\frac12>0,
   $$

   由算术--几何均值不等式，$\sqrt{AB}\le 1+r^2+(x+y)/2$。在 $D$ 上积分，线性项由中心对称抵消，故

   $$
   \iint_\Sigma\sqrt{x+y+2z+1}\,\mathrm{d}\sigma
   \le\int_0^{2\pi}\int_0^1(1+r^2)r\,\mathrm{d} r\,\mathrm{d}\theta
   =\frac{3\pi}{2}.
   $$

7. （10 分）设函数 $P(x,y,z),\ Q(x,y,z),\ R(x,y,z)$ 在 $\mathbb{R}^3$ 中有一阶连续偏导数，对于任意 $r>0$，任意点 $(x_0,y_0,z_0)\in\mathbb{R}^3$，以其为球心，$r$ 为半径的上半球面 $S$ 上的积分始终满足：

   $$
   \iint_S P\,\mathrm{d} y\,\mathrm{d} z+Q\,\mathrm{d} z\,\mathrm{d} x+R\,\mathrm{d} x\,\mathrm{d} y=0.
   $$

   证明：$\dfrac{\partial P}{\partial x}+\dfrac{\partial Q}{\partial y}=0,\ R=0$ 在 $\mathbb{R}^3$ 中处处成立。

   **【解答】** 任取球心 $p$，记半径 $r$ 的上半球体为 $V_r$，赤道圆盘为 $E_r$。半球面的通量为零，而赤道圆盘的外法向向下，故由 Gauss 公式，

   $$
   \iiint_{V_r}(P_x+Q_y+R_z)\,\mathrm{d} V=-\iint_{E_r}R\,\mathrm{d} x\,\mathrm{d} y.
   $$

   在 $p$ 的固定小邻域内散度有界，左侧为 $O(r^3)$；右侧由连续性为 $-\pi r^2R(p)+o(r^2)$。两边除以 $r^2$ 并令 $r\to0^+$，得 $R(p)=0$。球心任意，所以 $R\equiv0$，亦有 $R_z\equiv0$。于是

   $$
   \iiint_{V_r}(P_x+Q_y)\,\mathrm{d} V=0.
   $$

   再除以 $|V_r|=2\pi r^3/3$，由 $P_x+Q_y$ 连续，左边平均值趋于 $(P_x+Q_y)(p)$，故它为零。综上，在 $\mathbb{R}^3$ 中处处有

   $$
   R\equiv0,\qquad \frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}\equiv0.
   $$

8. （10 分）设 $f(u)$ 是奇函数，且具有连续的一阶导数，$\Sigma$ 由锥面 $z=\sqrt{x^2+y^2}$，两球面 $x^2+y^2+z^2=1,\ x^2+y^2+z^2=2\ (z>0)$ 所围立体的全表面，方向向外，求

   $$
   \iint_\Sigma x^3\,\mathrm{d} y\,\mathrm{d} z+[y^3+f(xy)]\,\mathrm{d} z\,\mathrm{d} x+[z^3+f(yz)]\,\mathrm{d} x\,\mathrm{d} y.
   $$

   **【解答】** 所围立体是锥内的上半球壳，球坐标范围为 $1\le r\le\sqrt2,\ 0\le\theta\le\pi/4$，方位角取满周。散度为 $3r^2+xf'(xy)+yf'(yz)$。$f'$ 为偶函数，后二项的积分分别由关于 $x=0$ 和 $y=0$ 的反射对称性消失。以外法向用 Gauss 公式，通量为

   $$
   6\pi\int_1^{\sqrt2}r^4\,\mathrm{d} r\int_0^{\pi/4}\sin\theta\,\mathrm{d}\theta
   =\frac{3\pi}{5}(9\sqrt2-10).
   $$

   **注：**若把立体理解为锥面外侧的上半球壳（$\pi/4\le\theta\le\pi/2$），则还需添加赤道平面上的环带作为边界，此时全表面外侧通量为 $\dfrac{6\pi}{5}(4\sqrt2-1)\cos\dfrac\pi4$。
