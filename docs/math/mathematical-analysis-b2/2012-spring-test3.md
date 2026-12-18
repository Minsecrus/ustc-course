---
title: "2012 年春季学期数学分析 B2 第三次测试试卷"
---

# 2012 年春季学期数学分析 B2 第三次测试试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-b2/2012-spring-test3-answers) / [试题+答案](/math/mathematical-analysis-b2/2012-spring-test3-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2012-spring-test3.pdf) · [⬇️ 下载 PDF（52 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2012-spring-test3.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2012-spring-test3/2012-spring-test3.tex)

</div>

1. （10分）求向量场 $\boldsymbol v=(yz,zx,xy)$ 的散度和旋度。

2. （15分）计算第二型曲线积分：

   $$
   \int_L(y^2+z^2)\,\mathrm{d} x+(z^2+x^2)\,\mathrm{d} y+(x^2+y^2)\,\mathrm{d} z,
   $$

   其中曲线 $L$ 是半球面 $\{(x,y,z)\mid x^2+y^2+z^2=a^2,\ z\ge0\}$ 与圆柱面
   $\{(x,y,z)\mid x^2+y^2=b^2\}$（$a>b>0$）的交线，$L$ 的定向与 $z$ 轴正向构成右手系。

3. （30分，每小题15分）计算第二型曲面积分：

   1. 

   $$
   \iint_S(y^2-x)\,\mathrm{d} y\,\mathrm{d} z+(z^2-y)\,\mathrm{d} z\,\mathrm{d} x+(x^2-z)\,\mathrm{d} x\,\mathrm{d} y,
   $$

      其中 $S=\{(x,y,z)\mid z=2-x^2-y^2,\ z\ge0\}$，$S$ 的定向与 $z$ 轴的正向同侧。

   2. 

   $$
   \iint_S\frac{1}{(x^2+y^2+z^2)^{3/2} }(x\,\mathrm{d} y\,\mathrm{d} z+y\,\mathrm{d} z\,\mathrm{d} x+z\,\mathrm{d} x\,\mathrm{d} y),
   $$

      其中曲面
      $\displaystyle S=\left\{(x,y,z)\;\middle|\;\frac{x^2}{9}+\frac{y^2}{16}+\frac{z^2}{25}=1\right\}$，正向是曲面的外法向。

4. （15分）给定平面分段光滑曲线

   $$
   L=\{y=2x^{2/5}+1:x\in[-1,0]\}\cup\{y=-2x^5+1:x\in[0,1]\},
   $$

   $L$ 的正向是参数 $x$ 增加的方向，求积分 $\displaystyle\int_L\frac{-y\,\mathrm{d} x+x\,\mathrm{d} y}{x^2+y^2}$。

5. （15分）设曲面 $S=\{(x,y,z)\mid x^2+y^2+z^2=1,\ z\ge0\}$，它的定向 $\boldsymbol n$ 是与 $z$ 轴正向同侧的单位法向量，函数
   $f=\sin(x^2+y^2+4xy\sqrt z),\ g=x^2+y^2+4z^2$，求积分
   $\displaystyle\iint_S(\nabla f\times\nabla g)\cdot\mathrm d\boldsymbol S$。

6. （15分）讨论如下问题：若两个向量场的散度和旋度相等，这两个向量场是否相等？

   以下设 $\Omega$ 是 $\mathbb{R}^3$ 的有界区域，它的边界 $\partial\Omega$ 是光滑曲面，$\boldsymbol n$ 是 $\partial\Omega$ 的单位外法向量场，涉及到的函数和向量场具有二阶连续偏导数。

   1. （2分）设 $f$ 是 $\overline\Omega$ 的函数，证明：

      $$
      \iint_{\partial\Omega}\frac{\partial f}{\partial\boldsymbol n}\,\mathrm{d} S=\iiint_\Omega\Delta f\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z,
      $$

      其中，$\displaystyle\frac{\partial f}{\partial\boldsymbol n}$ 是 $f$ 沿方向 $\boldsymbol n$ 的方向导数，
      $\displaystyle\Delta f=\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}+\frac{\partial^2f}{\partial z^2}$。

   2. （5分）设定义在 $\overline\Omega$ 上的函数满足 $\Delta f=0,\ \left.f\right|_{\partial\Omega}=0$，证明：$f\equiv0$。

   3. 设 $\boldsymbol v_1,\boldsymbol v_2$ 是定义在 $\overline\Omega$ 上的向量场，满足：
      $\nabla\times\boldsymbol v_1=\nabla\times\boldsymbol v_2,\ \nabla\cdot\boldsymbol v_1=\nabla\cdot\boldsymbol v_2$，问能否推出 $\boldsymbol v_1=\boldsymbol v_2$？若成立，请证明之；若不然，你认为在什么合理条件下有 $\boldsymbol v_1=\boldsymbol v_2$。
