---
title: "2026 年春季学期数学分析 B2 期中试卷及参考解答"
---

# 2026 年春季学期数学分析 B2 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2026-spring-midterm) / [答案](/math/mathematical-analysis-b2/2026-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2026-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2026-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2026-spring-midterm/2026-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2026-spring-midterm.pdf)

</div>

1. （每小题 6 分，共 36 分）计算下列各题。

   1. 求函数 $f(x,y,z)=\left(\dfrac xy\right)^{\frac1z}$ 在 $(1,2,1)$ 处的梯度及沿方向 $\vec e=(1,-2,2)$ 的方向导数。

      **【解答】** 计算在点 $M(1,2,1)$ 处的偏导数：

      $$
      \left.\frac{\partial f}{\partial x}\right|_M=\left.\frac{\,\mathrm{d} }{\,\mathrm{d} x}\Bigl(\frac x2\Bigr)\right|_{x=1}=\frac12,\quad
      \left.\frac{\partial f}{\partial y}\right|_M=\left.\frac{\,\mathrm{d} }{\,\mathrm{d} y}\Bigl(\frac1y\Bigr)\right|_{y=2}=-\frac14,\quad
      \left.\frac{\partial f}{\partial z}\right|_M=\left.\frac{\,\mathrm{d} }{\,\mathrm{d} z}\Bigl(\frac12\Bigr)^{\frac1z}\right|_{z=1}=\frac{\ln2}2.
      $$

      方向向量 $\vec e=(1,-2,2)$，单位化：$\vec e^{\,\circ}=\left(\frac13,-\frac23,\frac23\right)$。

      方向导数：$\dfrac{\partial f}{\partial\vec e}=\nabla f|_M\cdot\vec e^{\,\circ}=\dfrac13+\dfrac{\ln2}3$。

   2. 设 $z=f(x,y)=\displaystyle\int_1^{xy^2}\frac{\cos t}{t}\,\mathrm{d} t$，求微分 $\,\mathrm{d} z$。

      **【解答】** 

      $$
      \,\mathrm{d} z=\frac{\cos(xy^2)}x\,\mathrm{d} x+\frac{2\cos(xy^2)}y\,\mathrm{d} y.
      $$

   3. 求方程 $f'_y(x,y)=\sin x+2y$ 满足 $f(x,x^2)=1$ 的解 $f(x,y)$。

      **【解答】** 对 $y$ 积分得

      $$
      f(x,y)=\int(\sin x+2y)\,\mathrm{d} y=y\sin x+y^2+C(x).
      $$

      代入条件 $f(x,x^2)=1$：$x^2\sin x+(x^2)^2+C(x)=1\Longrightarrow C(x)=1-x^2\sin x-x^4$。

      所以 $f(x,y)=y\sin x+y^2+1-x^2\sin x-x^4$。

   4. 设函数 $z=f(x-y,g(xy))$，其中 $f$ 有二阶连续偏导数，$g$ 有二阶连续导数，求 $\dfrac{\partial^2z}{\partial x\partial y}$。

      **【解答】** 

      $$
      \frac{\partial z}{\partial x}=f'_1\cdot1+f'_2\cdot yg'(xy)=f'_1+yg'(xy)f'_2.
      $$

      $$
      \frac{\partial^2z}{\partial x\partial y}=-f''_{11}+(x-y)g'(xy)f''_{12}+xy[g'(xy)]^2f''_{22}+f'_2\bigl[g'(xy)+xyg''(xy)\bigr].
      $$

   5. 计算 $\displaystyle\int_0^{2\pi}x\,\mathrm{d} x\int_x^{2\pi}\frac{\sin^2y}{y^2}\,\mathrm{d} y$。

      **【解答】** 积分区域为 $0\le x\le2\pi$，$x\le y\le2\pi$，交换积分次序得：

      $$
      \begin{aligned}
      I&=\int_0^{2\pi}\frac{\sin^2y}{y^2}\left(\int_0^yx\,\mathrm{d} x\right)\,\mathrm{d} y\cdots\text{（3分）}\\
      &=\int_0^{2\pi}\frac{\sin^2y}{y^2}\cdot\frac{y^2}2\,\mathrm{d} y=\frac12\int_0^{2\pi}\sin^2y\,\mathrm{d} y=2\int_0^{\frac\pi2}\sin^2y\,\mathrm{d} y=\frac\pi2.
      \end{aligned}
      $$

   6. 计算 $\displaystyle\iint_Dxy\,\mathrm{d} x\,\mathrm{d} y$，其中 $D$ 是由 $y=x^2$ 和 $y=2x$ 所围成的区域。

      **【解答】** 

      $$
      I=\int_0^2x\,\mathrm{d} x\int_{x^2}^{2x}y\,\mathrm{d} y=\int_0^2\frac12x(4x^2-x^4)\,\mathrm{d} x=\left.\left(\frac12x^4-\frac1{12}x^6\right)\right|_0^2=\frac83.
      $$

      **第一步 3 分，后面各 1 分。**

2. （本题 10 分）设函数 $f(x,y)$ 有二阶连续偏导数，满足 $f_x'^2f''_{yy}-2f'_xf'_yf''_{xy}+f_y'^2f''_{xx}=1$ 且 $f'_y\ne0$，又 $y=y(x,z)$ 是由方程 $z=f(x,y)$ 所确定的函数，求 $\dfrac{\partial^2y}{\partial x^2}$。

   **【解答】** 由隐函数求导，对 $x$ 求偏导（$z$ 固定）：

   $$
   0=f'_x+f'_y\cdot\frac{\partial y}{\partial x}\quad\Rightarrow\quad\frac{\partial y}{\partial x}=-\frac{f'_x}{f'_y}.
   $$

   再对 $x$ 求导得

   $$
   f''_{xx}+f''_{xy}\frac{\partial y}{\partial x}+\left(f''_{yx}+f''_{yy}\frac{\partial y}{\partial x}\right)\frac{\partial y}{\partial x}+f'_y\frac{\partial^2y}{\partial x^2}=0,
   $$

   $$
   \frac{\partial^2y}{\partial x^2}=-\frac{f''_{xx} }{f'_y}+\frac{f'_xf''_{xy} }{f_y'^2}+\frac{f'_xf''_{xy} }{f_y'^2}-\frac{f_x'^2f''_{yy} }{f_y'^3}
   =-\frac{f_y'^2f''_{xx} }{f_y'^3}+\frac{2f'_xf'_yf''_{xy} }{f_y'^3}-\frac{f_x'^2f''_{yy} }{f_y'^3}.
   $$

   由已知条件得

   $$
   \frac{\partial^2y}{\partial x^2}=-\frac1{f_y'^3}.\cdots\cdots\text{（10分）}
   $$

3. （本题 10 分）求过点 $(1,1,1)$ 且与直线 $l_1:\ x=\dfrac y2=\dfrac z3$，$l_2:\ \begin{cases}x-2y-5=0\\4y-z+11=0\end{cases}$ 都相交的直线 $L$，及 $L$ 绕 $X$ 轴旋转一周所成的曲面方程。

   **【解答】** $l_1$ 过原点，方向 $v_1=(1,2,3)$；$l_2$ 过点 $(1,-2,3)$，方向 $v_2=(2,1,4)$。

   过 $(1,1,1)$ 且包含 $l_1$ 的平面 $\Pi_1$：法向 $\vec n_1=(1,1,1)\times(1,2,3)=(1,-2,1)$，方程为 $(x-1)-2(y-1)+(z-1)=0$。

   过 $(1,1,1)$ 且包含 $l_2$ 的平面 $\Pi_2$：法向 $\vec n_2=(0,3,-2)\times(2,1,4)=(14,-4,-6)$，方程为 $7(x-1)-2(y-1)-3(z-1)=0$。

   所求直线 $L$ 的一般方程是

   $$
   \begin{cases}x-2y+z=0,\\7x-2y-3z=2.\end{cases}
   $$

   消去 $x$ 得 $y=\dfrac{5x-1}4$，$z=\dfrac{3x-1}2$。所求旋转面方程是

   $$
   y^2+z^2=\left(\frac{5x-1}4\right)^2+\left(\frac{3x-1}2\right)^2=\frac{61x^2-34x+5}{16}.
   $$

4. （本题共 12 分）讨论 $f(x,y)$ 在点 $(0,0)$ 处的连续性、任意方向的方向导数的存在性及可微性，其中

   $$
   f(x,y)=\begin{cases}y\arctan\dfrac1{\sqrt{x^2+y^2} },&x^2+y^2\ne0,\\[4pt]0,&x^2+y^2=0.\end{cases}
   $$

   **【解答】** (1) 当 $(x,y)\ne(0,0)$，记 $r=\sqrt{x^2+y^2}$，则

   $$
   |f(x,y)|=|y|\cdot\left|\arctan\frac1r\right|\le r\cdot\frac\pi2\to0\quad(r\to0^+),
   $$

   故 $\lim\limits_{(x,y)\to(0,0)}f(x,y)=0=f(0,0)$，因此 $f$ 在 $(0,0)$ 连续。

   (2) 设方向 $\vec e=(\cos\theta,\sin\theta)$，则

   $$
   \lim_{t\to0}\frac{f(t\cos\theta,t\sin\theta)-0}t=\lim_{t\to0}\sin\theta\arctan\frac1{|t|}=\frac\pi2\sin\theta\Rightarrow\frac{\partial f}{\partial e}=\frac\pi2\sin\theta.
   $$

   (3) $\theta=0$ 时，$f'_x(0,0)=0$，$\theta=\frac\pi2$ 时，$f'_y(0,0)=\frac\pi2$。令 $\rho=\sqrt{x^2+y^2}$，

   $$
   \lim_{\rho\to0}\frac{f(x,y)-0\cdot x-\frac\pi2\cdot y}\rho=\lim_{\rho\to0}\frac{\rho\sin\theta\arctan\frac1\rho-\frac\pi2\rho\sin\theta}\rho=0.
   $$

   所以 $f(x,y)-f(0,0)=f'_x(0,0)x+f'_y(0,0)y+o(\rho)$，$(\rho\to0)$，$f(x,y)$ 在 $(0,0)$ 可微。

5. （本题 15 分）求函数 $f(x,y,z)=\ln x+\ln y+3\ln z$ 在条件 $x^2+y^2+z^2=5r^2$（$r>0$），$x>0$，$y>0$，$z>0$ 下的最大值，并证明对 $\forall a,b,c>0$ 有 $abc^3\le27\left(\dfrac{a+b+c}5\right)^5$。

   **【解答】** 原问题等价于求 $u=xyz^3$ 在条件 $x^2+y^2+z^2=5r^2$，$x,y,z\ge0$ 下的最大值。因为函数 $u=xyz^3$ 在有界闭集 $D=\{x^2+y^2+z^2=5r^2,\ x,y,z\ge0\}$ 上一定有最值，且 $u\ge0$。$u$ 在边界上取最小值零，故最大值一定在 $x,y,z>0$ 时取得。

   作辅助函数 $F(x,y,z)=xyz^3+\lambda(x^2+y^2+z^2-5r^2)$，则有驻点方程组

   $$
   \begin{cases}F'_x=yz^3+2\lambda x=0,&(1)\\F'_y=xz^3+2\lambda y=0,&(2)\\F'_z=3xyz^2+2\lambda z=0,&(3)\\x^2+y^2+z^2-5r^2=0.&(4)\end{cases}
   $$

   将 (1)、(2)、(3) 式分别乘 $x$、$y$、$z$，然后相加，并利用 (4) 得 $xyz^3=-2\lambda r^2$，将其代入 (1)、(2)、(3) 式，解得 $x=y=r$，$z=\sqrt3r$。

   于是 $u_{\max}=3\sqrt3r^5$，则函数 $f$ 的最大值为 $\ln(3\sqrt3r^5)=5\ln r+\frac32\ln3$。

   由上面的结论 $xyz^3\le3\sqrt3r^5$ 两边平方得 $x^2y^2z^6\le27r^{10}$。令 $x^2=a$，$y^2=b$，$z^2=c$，则 $r^2=\dfrac{a+b+c}5$。从而有 $x^2y^2z^6=abc^3\le3^3r^{10}=27\left(\dfrac{a+b+c}5\right)^5$。

6. （本题共 10 分）设函数 $f(u,v)$ 具有连续的偏导数，且对实数 $t>0$ 满足 $f(tu,tv)=t^2f(u,v)$，$f(1,2)=0$，$f'_u(1,2)=3$，求极限

   $$
   \lim_{x\to0}\frac{f(x-\sin x+1,\sqrt{1+x^3}+1)}{x^3}.
   $$

   **【解答】** 两边对 $t$ 求导得：

   $$
   f(tu,tv)=t^2f(u,v)\Longrightarrow uf'_u(tu,tv)+vf'_v(tu,tv)=2tf(u,v).
   $$

   由于 $f(u,v)$ 有连续偏导数，可知 $t=1$ 时上式成立，代入点 $(u,v)=(1,2)$，已知 $f(1,2)=0$，$f'_u(1,2)=3$，得 $f'_v(1,2)=-\frac32$。

   利用函数在 $(1,2)$ 可微

   $$
   f(x-\sin x+1,\sqrt{1+x^3}+1)-f(1,2)=f'_u(1,2)(x-\sin x)+f'_u(1,2)(\sqrt{1+x^3}+1-2)+o(\rho)
   $$

   （原文如此，第二项系数应为 $f'_v(1,2)$），其中 $\rho=\sqrt{(x-\sin x)^2+(\sqrt{1+x^3}-1)^2}$。

   利用 $x\to0$ 时，$x-\sin x\sim\frac16x^3$，$\sqrt{1+x^3}-1\sim\frac12x^3$，因此所求极限

   $$
   \lim_{x\to0}\frac{f(x-\sin x+1,\sqrt{1+x^3}+1)}{x^3}=\lim_{x\to0}\frac{3(x-\sin x)-\frac32(\sqrt{1+x^3}-1)+o(\rho)}{x^3}=-\frac14.
   $$

7. （本题共 7 分）设 $f(x,y)\ge0$ 在 $D:x^2+y^2\le1$ 上有连续的一阶偏导数，且在边界上取值为 0，证明

   $$
   \left|\iint_Df(x,y)\,\mathrm{d} x\,\mathrm{d} y\right|\le\frac\pi3\max_{(x,y)\in D}\sqrt{\left(\frac{\partial f}{\partial x}\right)^2+\left(\frac{\partial f}{\partial y}\right)^2}.
   $$

   **【解答】** **证法1：**记 $u(\rho,\theta)=f(\rho\cos\theta,\rho\sin\theta)$，$M=\max\limits_{(x,y)\in D}\sqrt{\left(\frac{\partial f}{\partial x}\right)^2+\left(\frac{\partial f}{\partial y}\right)^2}$。

   边界条件 $f\big|_{\rho=1}=0$，对任意固定的 $\theta$，由牛顿–莱布尼茨公式有

   $$
   f(r\cos\theta,r\sin\theta)=f(r\cos\theta,r\sin\theta)-f(\cos\theta,\sin\theta)=-\int_r^1\frac{\partial f}{\partial\rho}\,\mathrm{d}\rho.
   $$

   $$
   \left|\frac{\partial f}{\partial\rho}\right|=|(f'_x,f'_y)\cdot(\cos\theta,\sin\theta)|\le\sqrt{\left(\frac{\partial f}{\partial x}\right)^2+\left(\frac{\partial f}{\partial y}\right)^2}.
   $$

   $$
   \text{故}\qquad|f(r\cos\theta,r\sin\theta)|\le\int_r^1\left|\frac{\partial f}{\partial\rho}\right|\,\mathrm{d}\rho\le\int_r^1M\,\mathrm{d}\rho\le M(1-r).
   $$

   于是二重积分可估计为

   $$
   \begin{aligned}
   \left|\iint_Df(x,y)\,\mathrm{d} x\,\mathrm{d} y\right|&=\left|\int_0^{2\pi}\int_0^1f(r\cos\theta,r\sin\theta)\,r\,\mathrm{d} r\,\mathrm{d}\theta\right|\\
   &\le\int_0^{2\pi}\int_0^1M(1-r)r\,\mathrm{d} r\,\mathrm{d}\theta\le\frac\pi3M.
   \end{aligned}
   $$

   **证法2：**由 $f$ 在 $D$ 上有连续一阶偏导数，可知 $M$ 有界。对 $\forall(x,y)\in D$，由 $(0,0)$ 到 $(x,y)$ 引射线，交圆周上点 $(x_0,y_0)$，且 $f$ 边界上取值为零，故由中值定理和 Cauchy 不等式得

   $$
   \begin{aligned}
   f(x,y)&=f(x_0,y_0)+f'_x(\xi,\eta)(x-x_0)+f'_y(\xi,\eta)(y-y_0)\\
   &=f'_x(\xi,\eta)(x-x_0)+f'_y(\xi,\eta)(y-y_0)\cdots\cdots\text{（3 分）}\\
   &\le\sqrt{f_x'^2(\xi,\eta)+f_y'^2(\xi,\eta)}\sqrt{(x-x_0)^2+(y-y_0)^2}\le M\left(1-\sqrt{x^2+y^2}\right).
   \end{aligned}
   $$

   所以

   $$
   \begin{aligned}
   \left|\iint_Df(x,y)\,\mathrm{d} x\,\mathrm{d} y\right|&\le\iint_D|f(x,y)|\,\mathrm{d} x\,\mathrm{d} y\le M\iint_D\left(1-\sqrt{x^2+y^2}\right)\,\mathrm{d} x\,\mathrm{d} y\\
   &=M\int_0^{2\pi}\int_0^1(1-r)r\,\mathrm{d} r\,\mathrm{d}\theta\le\frac\pi3M.
   \end{aligned}
   $$
