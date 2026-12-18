---
title: "2013 年春季学期数学分析 B2 第二次测试试卷及参考解答"
---

# 2013 年春季学期数学分析 B2 第二次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2013-spring-test2) / [答案](/math/mathematical-analysis-b2/2013-spring-test2-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2013-spring-test2-with-answers.pdf) · [⬇️ 下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2013-spring-test2-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2013-spring-test2/2013-spring-test2.tex) · [🗂️ 原合集（第 7 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

1. （10分，每小题5分）简答题。

   1. 设 $\displaystyle\int_I f\,\mathrm{d}\sigma>0$，其中 $I$ 为闭矩形，$f$ 在 $I$ 上连续。证明：在 $I$ 的内部存在闭矩形 $J$，使得 $f>0$ 在 $J$ 上成立。

      **【解答】** 积分为正说明矩形非退化，且存在 $p\in I$ 使 $f(p)>0$。连续性给出一个相对邻域 $U$，使 $f>f(p)/2>0$ 于 $U$。矩形内点在 $I$ 中稠密，故可取 $q\in U\cap I^\circ$。再取以 $q$ 为中心的充分小非退化闭矩形 $J\subset U\cap I^\circ$，则 $f>0$ 于 $J$，满足要求。

   2. 构造一个 $D=[-1,1]^2$ 上的非负函数 $f(x,y)$，使得 $f$ 在 $D$ 上积分为零，但是 $f(x,0)$ 关于 $x$ 不可积，而对任意 $y\ne0$，$f(x,y)$ 关于 $x$ 可积。请说明理由。

      **【解答】** 令 $f$ 在 $y=0$ 且 $x$ 为有理数时等于1，其余处等于0。任何有正面积的子矩形下确界为零。把 $y=0$ 纳入宽 $2\delta$ 的水平带，上和可取至多 $4\delta$，故二重黎曼积分为零。零截线为 Dirichlet 函数，在任意非退化区间上下确界分别为1和0而不可积。其余截线恒零。

      **另一证法**

      还可用黎曼可积的 Lebesgue 判据说明二重可积。该有界函数在 $y\ne0$ 处连续，间断点集包含于零测的横轴线段，故它在矩形上黎曼可积。各子矩形下确界均为零，因此二重积分为零。

2. （40分，每小题10分）计算下列积分：

   1. $\displaystyle\iint_{x^2+y^2\le x+y}\sqrt{x^2+y^2}\,\mathrm{d} x\,\mathrm{d} y$。

      **【解答】** 用极坐标，区域为
      $-\pi/4\le\theta\le3\pi/4,\ 0\le r\le\cos\theta+\sin\theta$。故

      $$
      I=\frac13\int_{-\pi/4}^{3\pi/4}(\cos\theta+\sin\theta)^3\,\mathrm{d}\theta
      =\frac{2\sqrt2}{3}\int_{-\pi/2}^{\pi/2}\cos^3u\,\mathrm{d} u
      =\boxed{\frac{8\sqrt2}{9} }.
      $$

   2. $\displaystyle\int_0^1\,\mathrm{d} x\int_0^{\sqrt{1-x^2} }\,\mathrm{d} y\int_{\sqrt{x^2+y^2} }^{\sqrt{2-x^2-y^2} }z^2\,\mathrm{d} z$。

      **【解答】** 在第一象限投影用极坐标，$0\le r\le1,\ 0\le\theta\le\pi/2$，$r\le z\le\sqrt{2-r^2}$。故积分为

      $$
      \frac{\pi}{6}\int_0^1r\big((2-r^2)^{3/2}-r^3\big)\,\mathrm{d} r
      =\frac{\pi}{6}\left(\frac{2^{5/2}-1}{5}-\frac15\right)
      =\frac{(2\sqrt2-1)\pi}{15}.
      $$

      **另一证法**

      球坐标的方位角 $0\le\theta\le\pi/2$，自正 $z$ 轴量的极角 $0\le\varphi\le\pi/4$，半径 $0\le\rho\le\sqrt2$。因此亦可计算为

      $$
      \frac{\pi}{2}\int_0^{\sqrt2}\rho^4\,\mathrm d\rho
      \int_0^{\pi/4}\cos^2\varphi\sin\varphi\,\mathrm d\varphi
      =\frac{(2\sqrt2-1)\pi}{15}.
      $$

   3. $\displaystyle\int_0^1\,\mathrm{d} y\int_y^1\frac{y}{\sqrt{1+x^3} }\,\mathrm{d} x$。

      **【解答】** 

      $$
      I=\int_0^1\frac1{\sqrt{1+x^3} }\int_0^xy\,\mathrm{d} y\,\mathrm{d} x
      =\frac12\int_0^1\frac{x^2}{\sqrt{1+x^3} }\,\mathrm{d} x
      =\frac16\int_1^2u^{-1/2}\,\mathrm{d} u
      =\boxed{\frac{\sqrt2-1}{3} }.
      $$

   4. $\displaystyle\iiint_{x^2+y^2+z^2\le1}\frac{z\ln(x^2+y^2+z^2+1)}{x^2+y^2+z^2+1}\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z$。

      **【解答】** 被积函数在单位闭球连续，关于 $z$ 为奇函数；球域在 $(x,y,z)\mapsto(x,y,-z)$ 下不变，体积Jacobian绝对值为 $1$。因此积分等于其相反数，所求值为 $\boxed{0}$。

3. （15分）计算由 $\sqrt{|x|}+\sqrt{|y|}=1$ 所围成闭区域的面积。

   **【解答】** 第一象限的区域为 $0\le x\le1,\ 0\le y\le(1-\sqrt x)^2$，其余三象限由反射得到，坐标轴零面积。总面积为 $4\int_0^1(1-\sqrt x)^2\,\mathrm{d} x=4(1-4/3+1/2)=2/3$。

   **另一证法**

   在第一象限另可令 $x=u^2,\ y=v^2$。这把区域变为 $u,v\ge0,\ u+v\le1$，Jacobi 因子为 $4uv$。由对称性，总面积为

   $$
   4\int_0^1\int_0^{1-u}4uv\,\mathrm dv\,\mathrm du
   =8\int_0^1u(1-u)^2\,\mathrm du=\tfrac23.
   $$

4. （15分）计算由 $(x^2+y^2+z^2)^2=z^3$ 围成立体的体积。

   **【解答】** 曲面在 $z\ge0$。球坐标下除原点外边界为 $\rho=\cos^3\varphi$，$0\le\varphi\le\pi/2$；原点也在边界。所围区域径向为 $0\le\rho\le\cos^3\varphi$，故

   $$
   V=\int_0^{2\pi}\int_0^{\pi/2}\int_0^{\cos^3\varphi}
   \rho^2\sin\varphi\,\mathrm{d}\rho\,\mathrm{d}\varphi\,\mathrm{d}\theta
   =\frac{2\pi}{3}\int_0^1u^9\,\mathrm{d} u
   =\boxed{\frac\pi{15} }.
   $$

5. （10分）设 $f(x)$ 在 $[a,b]$ 上连续，试证：对任意 $x\in(a,b)$，有

   $$
   \int_a^x\,\mathrm{d} x_1\int_a^{x_1}\,\mathrm{d} x_2\cdots\int_a^{x_n} f(x_{n+1})\,\mathrm{d} x_{n+1}
   =\frac{1}{n!}\int_a^x(x-y)^nf(y)\,\mathrm{d} y,\qquad n=1,2,\ldots.
   $$

   **【解答】** 记左边为 $I_n(x)$。当 $n=1$，交换次序得

   $$
   I_1(x)=\int_a^xf(y)\int_y^x\,\mathrm{d} x_1\,\mathrm{d} y
   =\int_a^x(x-y)f(y)\,\mathrm{d} y.
   $$

   若公式对 $n$ 成立，则因连续性可交换积分，

   $$
   \begin{aligned}
   I_{n+1}(x)&=\int_a^xI_n(s)\,\mathrm{d} s\\
   &=\frac1{n!}\int_a^xf(y)\int_y^x(s-y)^n\,\mathrm{d} s\,\mathrm{d} y
   =\frac1{(n+1)!}\int_a^x(x-y)^{n+1}f(y)\,\mathrm{d} y.
   \end{aligned}
   $$

   归纳即得所有 $n\ge1$ 的目标公式。

6. （10分）计算下述积分：

   1. $\displaystyle\iiint_V\cos x\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z$。
   2. $\displaystyle\iiint_V\cos(ax+by+cz)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z$。

   其中 $V$ 是单位球体 $x^2+y^2+z^2\le1$，$a,b,c$ 为常数，满足 $a^2+b^2+c^2=1$。

   **【解答】** (1) 对固定 $x\in[-1,1]$，球的截面面积为 $\pi(1-x^2)$。因此

   $$
   I=\pi\int_{-1}^1(1-x^2)\cos x\,\mathrm{d} x
   =\pi\left[(3-x^2)\sin x-2x\cos x\right]_{-1}^1
   =\boxed{4\pi(\sin1-\cos1)}.
   $$

   (2) 令 $\boldsymbol a=(a,b,c)$，$|\boldsymbol a|=1$，取正交矩阵 $Q$ 使 $Q\boldsymbol a=e_1$。令 $Y=QX$，则
   $\boldsymbol a\cdot X=(Q\boldsymbol a)\cdot Y=Y_1$，单位球及体积元不变。所求积分即第 (1) 问的积分，故
   $\boxed{4\pi(\sin1-\cos1)}$。
