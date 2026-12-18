---
title: "2012 年春季学期数学分析 B2 第三次测试试卷参考解答"
---

# 2012 年春季学期数学分析 B2 第三次测试试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2012-spring-test3) / **答案** / [试题+答案](/math/mathematical-analysis-b2/2012-spring-test3-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2012-spring-test3-answers.pdf) · [⬇️ 下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2012-spring-test3-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2012-spring-test3/2012-spring-test3.tex)

</div>

1. 散度：

   $$
   \boxed{\nabla\cdot\boldsymbol v
   =\partial_x(yz)+\partial_y(zx)+\partial_z(xy)=0}.
   $$

   旋度：

   $$
   \boxed{\nabla\times\boldsymbol v
   =(\partial_y(xy)-\partial_z(zx),\
   \partial_z(yz)-\partial_x(xy),\
   \partial_x(zx)-\partial_y(yz))
   =(x-x,y-y,z-z)=\boldsymbol0}.
   $$

2. 令 $h=\sqrt{a^2-b^2}$，交线正向参数为
   $(x,y,z)=(b\cos t,b\sin t,h)$，$0\le t\le2\pi$。代入得

   $$
   I=\int_0^{2\pi}
   \bigl[-b^3\sin^3t-bh^2\sin t+bh^2\cos t+b^3\cos^3t\bigr]\,\mathrm{d} t.
   $$

   四项在完整周期内积分均为零，故 $\boxed{I=0}$。

3.

   1. 向量场的散度是 $-3$。抛物面与底面围成的体积为 $2\pi\int_0^{\sqrt2}(2-r^2)r\,\mathrm{d} r=2\pi$。底面外法向朝下，通量为 $-\int_{x^2+y^2\le2}x^2\,\mathrm{d} x\,\mathrm{d} y=-\pi$。因此上侧通量为 $-6\pi-(-\pi)=-5\pi$。

      **另一证法**

      也可把曲面直接投影到圆盘 $x^2+y^2\le2$，其向上向量面积元为 $(2x,2y,1)\,\mathrm dx\,\mathrm dy$。向量场与此向量的点积，在代入 $z=2-x^2-y^2$ 后为

      $$
      2xy^2+2y(2-x^2-y^2)^2-y^2-2.
      $$

      前两项积分因对称性为零，余下积分为 $-\pi-4\pi=-5\pi$。

   2. 令 $\boldsymbol F=(x,y,z)/r^3$，$r=\sqrt{x^2+y^2+z^2}$。当 $r>0$，

      $$
      \nabla\cdot\boldsymbol F=3r^{-3}-3r^2r^{-5}=0.
      $$

      取 $0<\varepsilon<3$，球 $B_\varepsilon$ 完全包含在椭球内。在椭球内挖去该球，散度定理给出椭球外通量等于小球向外通量（挖孔区域的小球边界法向相反）。而在小球上
      $\boldsymbol F\cdot\boldsymbol n_\varepsilon=\varepsilon^{-2}$，故

      $$
      \boxed{I=\varepsilon^{-2}\cdot4\pi\varepsilon^2=4\pi}.
      $$

4. 左段 $x\le0$ 时 $y\ge1$，右段 $x\ge0$，整条曲线避开非正实轴。在其所在割平面内取 $\operatorname{Arg}(x+iy)\in(-\pi,\pi)$，被积式等于其全微分。左段可取 $x=-u^5,y=2u^2+1$ 以避免原参数导数在零点无界。由起点 $(-1,3)$ 到终点 $(1,-1)$，积分为 $-\pi/4-(\pi-\arctan3)=\arctan3-5\pi/4$。

   **另一证法**

   也可分段以连续角计算。左段有 $y\ge1$，角取在 $[\pi/2,\pi)$，从 $\pi-\arctan 3$ 变至 $\pi/2$；可用 $y$ 下降为参数，写作 $x=-((y-1)/2)^{5/2}$，在接点也有正则参数。右段进入 $x>0$ 后角可连续取在 $(-\pi/2,\pi/2)$，由 $\pi/2$ 变至 $-\pi/4$。两段积分分别是相应连续角的改变量，合计同为 $\arctan3-5\pi/4$。

5. 在 $z>0$ 处令 $H=x^2+y^2+4xy\sqrt z$，有
   $\nabla f\times\nabla g=\nabla\times(f\nabla g)$。
   取 $0<\varepsilon<1$，$S_\varepsilon=S\cap\{z\ge\varepsilon\}$，则其边界圆上
   $g=1+3\varepsilon^2$ 为常数。Stokes公式给出

   $$
   \iint_{S_\varepsilon}(\nabla f\times\nabla g)\cdot\boldsymbol n\,\mathrm{d} S
   =\oint_{\partial S_\varepsilon}f\,\,\mathrm{d} g=0.
   $$

   为处理赤道处的 $\sqrt z$，在单位球面上 $\boldsymbol n=(x,y,z)$，直接计算得

   $$
   (\nabla f\times\nabla g)\cdot\boldsymbol n
   =24(x^2-y^2)z^{3/2}\cos H\quad(z>0).
   $$

   该标量通量密度在赤道连续延拓为 $0$，有界。故 $\varepsilon\downarrow0$ 时，截去带状曲面的积分趋于零，所求积分（按此延拓，等价于截断极限）为 $\boxed{0}$。

6.

   1. 对 $C^1$ 向量场 $\nabla f$ 使用散度定理：

      $$
      \boxed{\iint_{\partial\Omega}\frac{\partial f}{\partial\boldsymbol n}\,\mathrm{d} S
      =\iint_{\partial\Omega}\nabla f\cdot\boldsymbol n\,\mathrm{d} S
      =\iiint_\Omega\nabla\cdot\nabla f\,\mathrm{d} V
      =\iiint_\Omega\Delta f\,\mathrm{d} V}.
      $$

   2. 由Green第一恒等式及题设，

      $$
      \iiint_\Omega|\nabla f|^2\,\mathrm{d} V
      =\iint_{\partial\Omega}f\frac{\partial f}{\partial\boldsymbol n}\,\mathrm{d} S
      -\iiint_\Omega f\Delta f\,\mathrm{d} V=0.
      $$

      因 $|\nabla f|^2$ 连续且非负，必处处为零。故 $f$ 在各连通分支为常数；每个有界分支有边界，连续边值为零，故这些常数均为零，即 $\boxed{f\equiv0}$。

   3. **反例。**不能推出。令 $\boldsymbol v_1=\boldsymbol0,\boldsymbol v_2=(1,0,0)$。两个光滑场的散度和旋度均为零，但在非空区域内不相等。

      **另一证法**

      另一反例是 $\boldsymbol v_1=\boldsymbol0$ 与 $\boldsymbol v_2=\nabla(x^2-y^2)=(2x,-2y,0)$。函数 $x^2-y^2$ 调和，故后一场散度为零，梯度场的旋度也为零。它在任何非空开区域内都不恒为零。

      **充分条件。**一个充分条件是 $\Omega$ 单连通，且
      $(\boldsymbol v_1-\boldsymbol v_2)\cdot\boldsymbol n=0$ 于 $\partial\Omega$。
      令 $\boldsymbol w=\boldsymbol v_1-\boldsymbol v_2$，则 $\nabla\times\boldsymbol w=0$、$\nabla\cdot\boldsymbol w=0$。由单连通性存在势 $\varphi$，使 $\nabla\varphi=\boldsymbol w$；在题设的光滑边界及正则性下，势可局部延至边界。于是

      $$
      \Delta\varphi=0,\qquad
      \frac{\partial\varphi}{\partial\boldsymbol n}=0.
      $$

      Green第一恒等式给出

      $$
      \iiint_\Omega|\boldsymbol w|^2\,\mathrm{d} V
      =\iint_{\partial\Omega}\varphi\frac{\partial\varphi}{\partial\boldsymbol n}\,\mathrm{d} S
      -\iiint_\Omega\varphi\Delta\varphi\,\mathrm{d} V=0.
      $$

      连续性推出 $\boldsymbol w\equiv0$，即 $\boxed{\boldsymbol v_1=\boldsymbol v_2}$。
