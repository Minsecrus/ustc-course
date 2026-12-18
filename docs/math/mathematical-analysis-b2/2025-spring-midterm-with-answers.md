---
title: "2025 年春季学期数学分析 B2 期中试卷及参考解答"
---

# 2025 年春季学期数学分析 B2 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2025-spring-midterm) / [答案](/math/mathematical-analysis-b2/2025-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2025-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（102 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2025-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2025-spring-midterm/2025-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2025-spring-midterm.pdf)

</div>

1. 计算题（每题 10 分，共计 50 分）。

   - (1) 设 $u=\sin(x^2+e^{xy})$，求 $\dfrac{\partial u}{\partial x},\ \dfrac{\partial u}{\partial y},\ \dfrac{\partial^2u}{\partial x\partial y}$。

     **【解答】** 

     $$
     \frac{\partial u}{\partial x}=(2x+ye^{xy})\cos(x^2+e^{xy}),\qquad\frac{\partial u}{\partial y}=xe^{xy}\cos(x^2+e^{xy}),
     $$

     $$
     \frac{\partial^2u}{\partial x\partial y}=(1+xy)e^{xy}\cos(x^2+e^{xy})-xe^{xy}(2x+ye^{xy})\sin(x^2+e^{xy}).
     $$

     参考：答案正确，3分+3分+4分。

   - (2) 计算 $\displaystyle\int_0^1\,\mathrm{d} y\int_y^{\sqrt y}\frac{\sin x}x\,\mathrm{d} x$。

     **【解答】** 

     $$
     \int_0^1\,\mathrm{d} y\int_y^{\sqrt y}\frac{\sin x}x\,\mathrm{d} x=\int_0^1\,\mathrm{d} x\int_{x^2}^x\frac{\sin x}x\,\mathrm{d} y=\int_0^1(\sin x-x\sin x)\,\mathrm{d} x=1-\sin1.
     $$

     参考：交换积分次序正确，可得5分；答案正确，再得5分。

   - (3) 求函数 $u=x^2(y+z)$ 在 $\Omega=\left\{(x,y,z)\;\middle|\;\begin{array}{l}x\ge0,\ y\ge0,\ z\ge0\\ x+y+z\le1\end{array}\right\}$ 上的最值。

     **【解答】** 易知：最小值为 0，正确可得3分；正确判断得出函数的最大值只能在边界上，得3分；正确计算得出最大值是 $\dfrac4{27}$，得4分。

     **补充解答：**在 $\Omega$ 上 $0\le x\le1$，且 $0\le u=x^2(y+z)\le x^2(1-x)=h(x)$。
     $h'(x)=x(2-3x)$，故最大值为 $h(2/3)=4/27$。等号要求

     $$
     x=\frac23,\quad y,z\ge0,\quad y+z=\frac13,
     $$

     这些点都可行，故为全部最大值点。最小值为零，达到点为

     $$
     \{(0,y,z):y,z\ge0,\ y+z\le1\}\ \cup\ \{(x,0,0):0\le x\le1\}.
     $$

   - (4) 设 $\Omega$ 是球面 $x^2+y^2+z^2=1$ 与平面 $z=0$ 所围成的上半部分，试求

     $$
     I=\iiint_\Omega(x^3+y^5+z)\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z.
     $$

     **【解答】** 根据对称性，我们有

     $$
     I=\int_\Omega z\,\mathrm{d} V=\frac{\pi abc^2}{4}.
     $$

     （原文如此：本题中 $a=b=c=1$，即 $I=\dfrac\pi4$。）

     参考：方法很多种。如果答案错误，方法有一定的合理性，可以适当给分，但得分建议不超过5分。

     **补充解答：**区域关于 $x=0$ 与 $y=0$ 两平面对称，$x^3$、$y^5$ 分别是 $x$、$y$ 的奇函数，积分为零。高度 $z$ 处截面积为 $\pi(1-z^2)$，故

     $$
     I=\pi\int_0^1z(1-z^2)\,\mathrm{d} z=\frac\pi4.
     $$

   - (5) 求函数 $g(x,y,u,v)=x^2+y^2+u^2+v^2$ 在约束条件 $xu-yv=1$ 下的极值。

     **【解答】** 正确判断得出函数无最大值，得5分；正确计算得出函数的最小值是 2，得5分。

     **补充解答：**取 $p=(x,y)$、$q=(u,-v)$，约束为 $p\cdot q=1$。于是

     $$
     g=2+|p-q|^2\ge2.
     $$

     等号恰为 $p=q$ 且 $|p|^2=1$，即 $(u,v)=(x,-y)$、$x^2+y^2=1$。取 $p=(t,0)$，$q=(t^{-1},0)$，$t\to\infty$，可见上方无界。若将极值理解为局部极值，令 $m=(p+q)/2$，$d=(p-q)/2$，则 $|m|^2=1+|d|^2$，$g=2+4|d|^2$。任一点可把 $d$ 改为附近的 $d'$，再把 $m$ 沿原方向缩放到长度 $\sqrt{1+|d'|^2}$。当 $d\ne0$ 时可令 $|d'|$ 略增或略减，故无局部极值；$d=0$ 是上列全体最小点，也没有局部最大点。

2. （12分）设 $\alpha$ 为非负常数，试证：函数

   $$
   f(x,y)=\begin{cases}0,&(x,y)=(0,0),\\[2pt]\dfrac{|xy|^\alpha}{x^2+y^2},&(x,y)\ne(0,0),\end{cases}
   $$

   在 $(0,0)$ 处可微当且仅当 $\alpha>\frac32$。

   **【解答】** 按照定义计算得出 $f'_x(0,0)=f'_y(0,0)=0$，得2分。当且仅当两部分证明都正确，各给5分。

   **补充证明：**设 $\alpha>0$，则沿两坐标轴 $f=0$，故原点的两个偏导数均为零。记 $r=\sqrt{x^2+y^2}$。因 $|xy|\le r^2/2$，得 $|f|/r\le2^{-\alpha}r^{2\alpha-3}$；若 $\alpha>3/2$，此量趋于零，可微且微分为零。反之，沿 $x=y=t\ne0$ 有 $|f|/r=|t|^{2\alpha-3}/(2\sqrt2)$，故在 $0<\alpha\le3/2$ 时不可微。$\alpha=0$ 时沿该直线函数值已趋于无穷，也不可微，此判定不依赖坐标轴上 $0^0$ 的具体赋值。

3. （12分）试证：方程 $z^3-2xz+y-2z+1=0$ 在点 $P_0(0,0,1)$ 附近确定隐函数 $z=z(x,y)$，并求该函数在 $(x,y)=(0,0)$ 处的二阶 Taylor 展开式。

   **【解答】** 记 $F(x,y,z)=z^3-2xz+y-2z+1$。注意到

   $$
   F(0,0,1)=0,\quad F'_z(0,0,1)=1\ne0,\quad F\in C^\infty,
   $$

   由隐函数定理知道，在点 $P_0(1,1,1)$（原文如此，应为 $P_0(0,0,1)$）附近确定一个光滑的隐函数 $z=z(x,y)$ 使得 $z(0,0)=1$。 4分

   **方法1.** 计算1、2阶偏导数（部分正确可以适当给分，如一个偏导数1分，但不超过4分），代入公式得到正确结果得8分。

   **方法2.** 设 $z=1+\varphi_1(x,y)+\varphi_2(x,y)+o(x^2+y^2)$，其中 $\varphi_1(x,y),\varphi_2(x,y)$ 分别是关于 $x$ 和 $y$ 的齐1、2次多项式，代入方程可以得到

   $$
   \varphi_1+\varphi_2+3\varphi_1^2-2x\varphi_1-2x+y+o(x^2+y^2)=0,
   $$

   从而有：$\varphi_1(x,y)=2x-y$，$\varphi_2(x,y)=10xy-8x^2-3y^2$。也就是说：

   $$
   z=1+2x-y+10xy-8x^2-3y^2+o(x^2+y^2).
   $$

4. （8分）设 $S_O$ 表示空间中以 $O$ 为中心、边长为 2 的立方体。平移 $S_O$ 得到立方体 $S_P$，其中 $P$ 是它的中心。记

   $$
   \Omega=\{P\mid S_O\cap S_P\text{ 的体积}\ge4\},
   $$

   试求 $\Omega$ 的体积。

   **【解答】** 建立坐标系使得：立方体的中心 $O(0,0,0)$，顶点坐标为 $(\pm1,\pm1,\pm1)$。

   $$
   \Omega=\{P(x,y,z)\in\mathbb{R}^3\mid(2-|x|)(2-|y|)(2-|z|)\ge4,\ 0\le|x|,|y|,|z|<2\}.
   $$

   因此有 $\Omega$ 的体积可表示为：**（给出正确的表示，可给4分）**

   $$
   \mu(\Omega)=8\int_{\Omega_1}\,\mathrm{d}\mu,
   $$

   这里 $\Omega_1=\{P(x,y,z)\in\mathbb{R}^3\mid(2-x)(2-y)(2-z)\ge4,\ 0\le x,y,z<2\}$。

   $$
   \begin{aligned}
   \int_{\Omega_1}\,\mathrm{d}\mu&=\int_0^1\,\mathrm{d} z\iint_D\,\mathrm{d} x\,\mathrm{d} y
   =\int_0^1\,\mathrm{d} z\int_0^{2-\frac2{2-z} }\,\mathrm{d} y\int_0^{2-\frac4{(2-y)(2-z)} }\,\mathrm{d} x\\
   &=\int_0^1\,\mathrm{d} z\int_0^{2-\frac2{2-z} }\left[2-\frac4{(2-y)(2-z)}\right]\,\mathrm{d} y\\
   &=4\int_0^1\left(1-\frac1{2-z}-\frac{\ln(2-z)}{2-z}\right)\,\mathrm{d} z\\
   &=4-4\ln2-2\ln^22,
   \end{aligned}
   $$

   这里 $D=\left\{(x,y)\;\middle|\;(2-x)(2-y)\ge\dfrac4{2-z},\ 0\le x,y<2\right\}$。因此 $\Omega$ 的体积为

   $$
   \mu(\Omega)=32-32\ln2-16\ln^22.
   $$

5. （10分）设 $D=[0,1]\times[0,1]$。

   - (1) 设 $g(x,y)=\dfrac14xy(1-x)(1-y)$，求 $\displaystyle\iint_Dg(x,y)\,\mathrm{d} x\,\mathrm{d} y$；

     **【解答】** $\displaystyle\iint_Dg(x,y)\,\mathrm{d} x\,\mathrm{d} y=\frac1{144}$。 2分

   - (2) 设函数 $f(x,y)$ 在平面 $\mathbb{R}^2$ 上有任意阶连续的偏导数，且

     $$
     f(x,y)=0,\ (x,y)\in\partial D;\qquad\left|\frac{\partial^4f}{\partial x^2\partial y^2}\right|\le1,
     $$

     试证：$\displaystyle\left|\iint_Df(x,y)\,\mathrm{d} x\,\mathrm{d} y\right|\le\frac1{144}$。

     **【解答】** 注意到 $f|_{\partial D}=0$ 和 $\left.\dfrac{\partial^2g}{\partial x^2}\right|_{y=0\text{ or }1}=0$，从而有

     $$
     \begin{aligned}
     \iint_Df(x,y)\,\mathrm{d} x\,\mathrm{d} y&=\iint_Df(x,y)\frac{\partial^4g}{\partial x^2\partial y^2}\,\mathrm{d} x\,\mathrm{d} y
     =\int_0^1\,\mathrm{d} x\int_0^1f\,\mathrm{d}\frac{\partial^3g}{\partial x^2\partial y}\\
     &=-\int_0^1\,\mathrm{d} x\int_0^1\frac{\partial^3g}{\partial x^2\partial y}\frac{\partial f}{\partial y}\,\mathrm{d} y
     =-\int_0^1\,\mathrm{d} x\int_0^1\frac{\partial f}{\partial y}\,\mathrm{d}\frac{\partial^2g}{\partial x^2}\\
     &=\iint_D\frac{\partial^2g}{\partial x^2}\frac{\partial^2f}{\partial y^2}\,\mathrm{d} x\,\mathrm{d} y.\quad\cdots\cdots\text{3分}
     \end{aligned}
     $$

     进一步注意到

     $$
     \begin{aligned}
     \int_0^1\left.\left(\frac{\partial^2f}{\partial y^2}\frac{\partial g}{\partial x}\right)\right|_{x=0}\,\mathrm{d} y
     &=\frac14\int_0^1y(1-y)\,\mathrm{d}\frac{\partial f(0,y)}{\partial y}
     =-\frac14\int_0^1(1-2y)\frac{\partial f(0,y)}{\partial y}\,\mathrm{d} y\\
     &=-\frac14\int_0^1(1-2y)\,\mathrm{d} f(0,y)=0,\qquad\text{这里注意到 }f(0,y)=0.
     \end{aligned}
     $$

     同理可证：

     $$
     \int_0^1\left.\left(\frac{\partial^2f}{\partial y^2}\frac{\partial g}{\partial x}\right)\right|_{x=1}\,\mathrm{d} y=0.\quad\cdots\cdots\text{3分}
     $$

     **注意：若学生从 $f(0,y)=f(1,y)=0$ 给出结论：$\left.\dfrac{\partial^2f}{\partial y^2}\right|_{x=0\text{ or }1}=0$，也可以。**

     从而有

     $$
     \begin{aligned}
     \iint_D\frac{\partial^2g}{\partial x^2}\frac{\partial^2f}{\partial y^2}\,\mathrm{d} x\,\mathrm{d} y
     &=\int_0^1\,\mathrm{d} y\int_0^1\frac{\partial^2f}{\partial y^2}\frac{\partial^2g}{\partial x^2}\,\mathrm{d} x
     =\int_0^1\,\mathrm{d} y\int_0^1\frac{\partial^2f}{\partial y^2}\,\mathrm{d}\frac{\partial g}{\partial x}\\
     &=\int_0^1\left.\left(\frac{\partial^2f}{\partial y^2}\frac{\partial g}{\partial x}\right)\right|_{x=0}^{x=1}\,\mathrm{d} y
     -\int_0^1\,\mathrm{d} y\int_0^1\frac{\partial^3f}{\partial x\partial y^2}\frac{\partial g}{\partial x}\,\mathrm{d} x\\
     &=-\int_0^1\,\mathrm{d} y\int_0^1\frac{\partial^3f}{\partial x\partial y^2}\,\mathrm{d} g
     =\int_0^1\,\mathrm{d} y\int_0^1\frac{\partial^4f}{\partial x^2\partial y^2}g\,\mathrm{d} x
     =\iint_Dg\frac{\partial^4f}{\partial x^2\partial y^2}\,\mathrm{d} x\,\mathrm{d} y.
     \end{aligned}
     $$

     因此可得

     $$
     \left|\iint_Df(x,y)\,\mathrm{d} x\,\mathrm{d} y\right|=\left|\iint_Dg\frac{\partial^4f}{\partial x^2\partial y^2}\,\mathrm{d} x\,\mathrm{d} y\right|\le\iint_Dg(x,y)\,\mathrm{d} x\,\mathrm{d} y=\frac1{144}.
     $$

     到此为止，我们完成了证明。 2分

     **注记.** 如果没有证明：$\displaystyle\int_0^1\left.\left(\frac{\partial^2f}{\partial y^2}\frac{\partial g}{\partial x}\right)\right|_{x=0}^{x=1}\,\mathrm{d} y=0$ 或者 $\left.\dfrac{\partial^2f}{\partial y^2}\right|_{x=0\text{ or }1}=0$，直接给出

     $$
     \iint_Df\frac{\partial^4g}{\partial x^2\partial y^2}\,\mathrm{d} x\,\mathrm{d} y=\iint_Dg\frac{\partial^4f}{\partial x^2\partial y^2}\,\mathrm{d} x\,\mathrm{d} y
     $$

     至少要扣3分。

6. （8分）设 $u=\varphi(x,y)$，$v=\psi(x,y)$ 是定义在 $(0,0)$ 附近的两个连续可微函数。

   - (1) 若存在一个连续可微函数 $g(t)$ 使得 $\psi(x,y)=g(\varphi(x,y))$，试证：

     $$
     \frac{\partial(\varphi,\psi)}{\partial(x,y)}\equiv0.
     $$

     **【解答】** 直接计算有：$\psi'_x=g'\varphi'_x$，$\psi'_y=g'\varphi'_y$，从而知结论成立。 2分

   - (2) 若 $\dfrac{\partial(\varphi,\psi)}{\partial(x,y)}\equiv0$ 且 $\nabla\varphi|_{(0,0)}\ne0$。试证：存在一个连续可微函数 $g(t)$ 使得在 $(0,0)$ 附近有

     $$
     \psi(x,y)=g(\varphi(x,y)).
     $$

     **【解答】** 记：$\varphi(0,0)=a$，$\psi(0,0)=b$。注意到 $\nabla\varphi\ne0$，不妨设 $\varphi'_x\ne0$，于是由隐函数定理可知 $u=\varphi(x,y)$，在 $(0,0,a)$ 附近可以确定连续可微函数 $x=f(y,u)$ 使得 $x(0,a)=0$，且有 2分

     $$
     x=f(y,\varphi(x,y)),\qquad\frac{\partial f}{\partial y}=-\frac{\varphi'_y}{\varphi'_x}.
     $$

     令 $g(y,u)=\psi(f(y,u),y)$，则有

     $$
     \frac{\partial g}{\partial y}=\frac{\partial\psi}{\partial x}\frac{\partial f}{\partial y}+\frac{\partial\psi}{\partial y}=-\frac{\varphi'_y}{\varphi'_x}\psi'_x+\psi'_y=\frac1{\varphi'_x}\frac{\partial(\varphi,\psi)}{\partial(x,y)}=0.
     $$

     这表明 $g=g(u)$，从而 $g(\varphi(x,y))=\psi(f(y,\varphi(x,y)),y)=\psi(x,y)$。 4分
