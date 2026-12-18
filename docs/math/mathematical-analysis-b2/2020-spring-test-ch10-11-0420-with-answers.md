---
title: "2020 年春季学期数学分析 B2 第 10–11 章测试试卷（4 月 20 日）及参考解答"
---

# 2020 年春季学期数学分析 B2 第 10–11 章测试试卷（4 月 20 日）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2020-spring-test-ch10-11-0420) / [答案](/math/mathematical-analysis-b2/2020-spring-test-ch10-11-0420-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-test-ch10-11-0420-with-answers.pdf) · [⬇️ 下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-test-ch10-11-0420-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2020-spring-test-ch10-11-0420/2020-spring-test-ch10-11-0420.tex) · [🗂️ 原合集（第 16 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

1. 设 $D=\{(u,v)\mid u\ge0,v\ge0\}$ 为无界区域。求

   $$
   \iint_D e^{-u^2-v^2-2uv\cos\alpha}\,\mathrm{d} u\,\mathrm{d} v,
   $$

   其中 $\alpha\in(0,\pi/2)$ 为常数。

   **【解答】** 令 $c=\cos\alpha$，在第一象限用 $u=r\cos\theta,v=r\sin\theta$，得

   $$
   I=\int_0^{\pi/2}\int_0^\infty e^{-r^2(1+c\sin2\theta)}r\,\mathrm dr\,\mathrm d\theta
    =\frac14\int_0^\pi\frac{\mathrm d\varphi}{1+c\sin\varphi}.
   $$

   再令 $t=\tan(\varphi/2)$，

   $$
   I=\frac12\int_0^\infty\frac{\mathrm dt}{(t+c)^2+\sin^2\alpha}
    =\frac1{2\sin\alpha}\left(\frac\pi2-\arctan(\cot\alpha)\right)
    =\frac{\alpha}{2\sin\alpha}.
   $$

   因 $0<\alpha<\pi/2$，最后的反正切为 $\pi/2-\alpha$。非负性保证换序合法，计算结果有限也证明可积性。

2. 设曲面 $S=\{(x,y,z)\in\mathbb{R}^3\mid x+y+z=1,\ x,y,z\ge0\}$。求 $\displaystyle\iint_S xyz\,\mathrm{d} S$。

   **【解答】** 设 $z=1-x-y$，则 $\,\mathrm{d} S=\sqrt3\,\,\mathrm{d} x\,\mathrm{d} y$。积分为

   $$
   \sqrt3\int_0^1\int_0^{1-x}xy(1-x-y)\,\mathrm{d} y\,\mathrm{d} x
   =\frac{\sqrt3}{6}\int_0^1x(1-x)^3\,\mathrm{d} x=\frac{\sqrt3}{120}.
   $$

   **另一证法**

   也可在投影三角形令 $x=rs,\ y=r(1-s)$，其中 $0\le r,s\le1$，且 $z=1-r$，Jacobi 行列式绝对值为 $r$。于是所求积分为

   $$
   \sqrt3\int_0^1r^3(1-r)\,\mathrm dr
   \int_0^1s(1-s)\,\mathrm ds=\frac{\sqrt3}{120}.
   $$

3. 设 $f\in C^1(\mathbb{R}^2)$，满足 $\displaystyle |\nabla f|^2=\left(\frac{\partial f}{\partial x}\right)^2+\left(\frac{\partial f}{\partial y}\right)^2\equiv1$。

   1. $|f(Q)-f(P)|\le|PQ|$；

      **【解答】** 取 $\gamma(t)=P+t(Q-P)$。链式法则和 $|\nabla f|=1$ 给 $|(f\circ\gamma)'(t)|\le|Q-P|$。沿 $0\le t\le1$ 积分得 $|f(Q)-f(P)|\le|PQ|$。

      **另一证法**

      用同一线段也可直接应用一元中值定理。若 $P\ne Q$，存在 $t_0\in(0,1)$ 使 $f(Q)-f(P)=(f\circ\gamma)'(t_0)$，而此导数绝对值不超过 $|Q-P|$。$P=Q$ 时结论显然。

   2. 设光滑曲线 $\boldsymbol r(t)=x(t)\boldsymbol i+y(t)\boldsymbol j$（$t\in[a,b]$）满足

      $$
      \frac{\mathrm d\boldsymbol r}{\mathrm dt}=\nabla f(\boldsymbol r(t))=\frac{\partial f}{\partial x}(x(t),y(t))\boldsymbol i+\frac{\partial f}{\partial y}(x(t),y(t))\boldsymbol j,
      $$

      证明：$\boldsymbol r(t)$ 是直线。已知：连接两点的最短线是直线。

      **【解答】** 由 $\boldsymbol r'=\nabla f$、$|\nabla f|=1$，有 $|\boldsymbol r'|=1$ 及

      $$
      \frac{\mathrm d}{\mathrm dt}f(\boldsymbol r(t))=1.
      $$

      对任意 $s<t$，上一问给出

      $$
      t-s=|f(\boldsymbol r(t))-f(\boldsymbol r(s))|
       \le|\boldsymbol r(t)-\boldsymbol r(s)|
       \le\int_s^t|\boldsymbol r'(\tau)|\,\mathrm d\tau=t-s.
      $$

      所以每一段弧长等于弦长。若 $a<b$，对 $a\le t\le b$，
      $|\boldsymbol r(t)-\boldsymbol r(a)|+|\boldsymbol r(b)-\boldsymbol r(t)|=b-a=|\boldsymbol r(b)-\boldsymbol r(a)|$。
      三角不等式取等说明三点依次共线，结合长度比例得到

      $$
      \boldsymbol r(t)=\boldsymbol r(a)+\frac{t-a}{b-a}
       (\boldsymbol r(b)-\boldsymbol r(a)).
      $$

      因此为直线段；若 $a=b$ 则退化为一点。
