---
title: "2014 年春季学期数学分析 B2 第三次测试试卷参考解答"
---

# 2014 年春季学期数学分析 B2 第三次测试试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2014-spring-test3) / **答案** / [试题+答案](/math/mathematical-analysis-b2/2014-spring-test3-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2014-spring-test3-answers.pdf) · [⬇️ 下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2014-spring-test3-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2014-spring-test3/2014-spring-test3.tex)

</div>

1. 沿正向参数，

   $$
   \int_L y\,\mathrm dx+z\,\mathrm dy+x\,\mathrm dz
    =\int_0^{2\pi}(-a^2\sin^2t+abt\cos t+ab\cos t)\,\mathrm dt.
   $$

   其中 $\int_0^{2\pi}\sin^2t\,\mathrm dt=\pi$，$\int_0^{2\pi}t\cos t\,\mathrm dt=[t\sin t+\cos t]_0^{2\pi}=0$，且余下余弦积分为零，故答案为 $-\pi a^2$。

2. 曲面投影为单位圆盘。令 $x=r\cos\theta,y=r\sin\theta$，则

   $$
   |y|\sqrt z=r^2|\sin\theta|,\qquad
    \mathrm dS=r\sqrt{1+4r^2}\,\mathrm dr\,\mathrm d\theta.
   $$

   故原积分为 $4\int_0^1r^3\sqrt{1+4r^2}\,\mathrm dr$。令 $s=1+4r^2$，得

   $$
   I=\frac18\int_1^5(s^{3/2}-s^{1/2})\,\mathrm ds
    =\frac18\left[\frac25s^{5/2}-\frac23s^{3/2}\right]_1^5
    =\frac{25\sqrt5+1}{30}.
   $$

3. **保守性.**
   记场为 $(P,Q,R)$，则

   $$
   R_y=Q_z=-2x,\quad P_z=R_x=-2y,\quad Q_x=P_y=-2z.
   $$

   所以旋度为零。该场在单连通区域 $\mathbb R^3$ 上光滑，故是保守场。

   **势函数.**
   由 $\Phi_x=x^2-2yz$ 得
   $\Phi=x^3/3-2xyz+g(y,z)$。再由 $\Phi_y=y^2-2xz$ 得 $g_y=y^2$，故 $g=y^3/3+h(z)$。
   最后 $\Phi_z=3z^2-2xy-1$ 给出 $h'(z)=3z^2-1$，所以

   $$
   \Phi(x,y,z)=\frac{x^3+y^3}{3}+z^3-2xyz-z+C.
   $$

   其梯度确为题中向量场，取任意常数 $C$ 均可。

4. 令 $x=t,\ y=t^2/2-2$，参数从 $-2\sqrt2$ 增至 $2\sqrt2$。曲线不经过原点，积分是沿路径连续选择的辐角 $\theta$ 的改变量。事实上

   $$
   \theta'(t)=\frac{t^2/2+2}{t^2+(t^2/2-2)^2}>0 .
   $$

   设 $\beta=\arctan(1/\sqrt2)$，起点辐角取 $\pi-\beta$。随 $t$ 增大，曲线依次在 $t=-2,0,2$ 越过负 $x$ 轴、负 $y$ 轴、正 $x$ 轴，连续辐角相应为 $\pi,3\pi/2,2\pi$，终点为 $2\pi+\beta$。积分值为 $\pi+2\arctan(1/\sqrt2)$。

5. 设 $\boldsymbol F=r^2\boldsymbol r$，则

   $$
   \nabla\cdot\boldsymbol F
    =\nabla(r^2)\cdot\boldsymbol r+r^2\nabla\cdot\boldsymbol r
    =2r^2+3r^2=5r^2.
   $$

   场光滑，按外法向使用散度定理，

   $$
   \iint_Sr^2\boldsymbol r\cdot\boldsymbol n\,\mathrm dS
    =5\iiint_\Omega r^2\,\mathrm dV.
   $$

   除以 $5$ 即得结论。

6. 由 $\Delta u=0$ 和Green第一公式，

   $$
   \iiint_\Omega|\nabla u|^2\,\mathrm dV
    =\iint_{\partial\Omega}u\,\partial_{\boldsymbol n}u\,\mathrm dS
    =-\alpha\iint_{\partial\Omega}u^2\,\mathrm dS.
   $$

   两边移到一侧后各项非负，故都为零。连续性给出 $\nabla u=0$ 于内部、$u=0$ 于边界。因此 $u$ 在每个连通分支上为常数，且由边界值连续性该常数为零，故 $u\equiv0$。
