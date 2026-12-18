---
title: "2018 年春季学期数学分析 A2 期末试卷及参考解答"
---

# 2018 年春季学期数学分析 A2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2018-spring-final) / [答案](/math/mathematical-analysis-a2/2018-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2018-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（98 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2018-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2018-spring-final/2018-spring-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2018-spring-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2018-spring-final-2.pdf)

</div>

1. （15分）讨论函数

   $$
   f(x,y)=\begin{cases}\dfrac{xy}{\sqrt{x^2+y^2} }, & (x,y)\ne(0,0),\\[2mm] 0, & (x,y)=(0,0)\end{cases}
   $$

   在 $(0,0)$ 处的连续性和可微性。

   **【解答】** 当 $xy=0$ 时函数值为零。若 $xy\ne0$，$\sqrt{x^2+y^2}\ge\sqrt{2|xy|}$，则

   $$
   |f(x,y)-0|\le\frac{|xy|}{\sqrt{2|xy|} }=\frac{\sqrt2}2\sqrt{|xy|}\le\sqrt{|xy|}.
   $$

   则对 $\forall\varepsilon>0$ 存在 $\delta=\varepsilon$，当 $(x,y)\in B_\delta(0,0)$ 时，有 $|f(x,y)|<\varepsilon$，即 $f(x,y)\in B_\varepsilon(0)$。故 $f$ 在 $(0,0)$ 处连续。
   $f$ 在 $(0,0)$ 处不可微。理由如下：若 $f$ 在 $(0,0)$ 处可微，则 $f$ 在 $(0,0)$ 处任意方向的方向导数存在。设一个方向为 $u=(\cos\alpha,\sin\alpha)$，则

   $$
   \frac{\partial f}{\partial u}(0,0)=\lim_{t\to0^+}\frac1t[f(\vec0+t\vec u)-f(0,0)]=\cos\alpha\sin\alpha.
   $$

   而

   $$
   \frac{\partial f}{\partial x}(0,0)=\lim_{t\to0}\frac{f(t,0)-f(0,0)}t=0,\qquad
   \frac{\partial f}{\partial y}(0,0)=\lim_{t\to0}\frac{f(0,t)-f(0,0)}t=0.
   $$

   由 $\dfrac{\partial f}{\partial u}=\dfrac{\partial f}{\partial x}u_1+\dfrac{\partial f}{\partial y}u_2$，知 $\dfrac{\partial f}{\partial u}=0$。而当 $\alpha\notin\frac\pi2\mathbb Z$ 时，$\dfrac{\partial f}{\partial u}\ne0$，矛盾。故 $f$ 在 $(0,0)$ 处不可微。

2. （15分）在椭球面 $2x^2+2y^2+z^2=1$ 上求一点，使函数 $f(x,y,z)=x^2+y^2+z^2$ 在该点沿方向 $\boldsymbol l=\frac{\sqrt2}2\boldsymbol i-\frac{\sqrt2}2\boldsymbol j$ 的方向导数的值最大。

   **【解答】** 指定单位方向 $\boldsymbol l=(1,-1,0)/\sqrt2$，方向导数为 $\nabla f\cdot\boldsymbol l=\sqrt2(x-y)$。在椭球 $2x^2+2y^2+z^2=1$ 上，

   $$
   \sqrt2(x-y)\le\sqrt2\sqrt{2(x^2+y^2)}
   =\sqrt2\sqrt{1-z^2}\le\sqrt2.
   $$

   首个不等式取等要求 $(x,y)$ 是 $(1,-1)$ 的非负倍数，最后一步取等要求 $z=0$。联立约束得唯一取等点 $(1/2,-1/2,0)$，故该点的方向导数最大，最大值为 $\sqrt2$。

3. （15分）设变换 $\begin{cases}u=x+a\sqrt y,\\v=x+2\sqrt y\end{cases}$ 把方程

   $$
   \frac{\partial^2z}{\partial x^2}-y\frac{\partial^2z}{\partial y^2}-\frac12\frac{\partial z}{\partial y}=0
   $$

   化为 $\dfrac{\partial^2z}{\partial u\partial v}=0$，试确定 $a$ 的值。

   **【解答】** $z=z(u,v)=z(x,y)$。则

   $$
   z_x=z_uu_x+z_vv_x=z_u+z_v.
   $$

   $$
   z_{xx}=z_{uu}u_x+z_{uv}v_x+z_{uv}u_x+z_{vv}v_x=z_{uu}+2\frac{\partial^2z}{\partial u\partial v}+z_{vv}.
   $$

   以下在变换适用的 $y>0$ 区域内用下标表示偏导。

   $$
   z_y=z_uu_y+z_vv_y=\frac a2z_u\frac1{\sqrt y}+z_v\frac1{\sqrt y}.
   $$

   $$
   \begin{aligned}
   z_{yy}&=\frac a2(z_{uu}u_y+z_{uv}v_y)\frac1{\sqrt y}+\frac a2z_u\left(\frac1{\sqrt y}\right)'\\
   &\quad+(z_{uv}u_y+z_{vv}v_y)\frac1{\sqrt y}+z_v\left(\frac1{\sqrt y}\right)'\\
   &=\frac a2\left(z_{uu}\frac a2\frac1{\sqrt y}+z_{uv}\frac1{\sqrt y}\right)\frac1{\sqrt y}-\frac a2\cdot\frac12z_u\frac1{y\sqrt y}\\
   &\quad+\left(z_{uv}\frac a2\frac1{\sqrt y}+z_{vv}\frac1{\sqrt y}\right)\frac1{\sqrt y}-\frac12z_v\frac1{y\sqrt y}\\
   &=\frac{a^2}4z_{uu}\frac1y+\frac a2z_{uv}\frac1y-\frac a4z_u\frac1{y\sqrt y}
   +\frac a2z_{uv}\frac1y+z_{vv}\frac1y-\frac12z_v\frac1{y\sqrt y}.
   \end{aligned}
   $$

   代入：

   $$
   \begin{aligned}
   z_{uu}+2z_{uv}+z_{vv}&-\frac{a^2}4z_{uu}-\frac a2z_{uv}+\frac a4z_u\frac1{\sqrt y}\\
   &-\frac a2z_{uv}-z_{vv}+\frac12z_v\frac1{\sqrt y}
   =\frac a4z_u\frac1{\sqrt y}+\frac12z_v\frac1{\sqrt y}.
   \end{aligned}
   $$

   即 $\left(1-\frac{a^2}4\right)z_{uu}+(2-a)z_{uv}=0$。则 $1-\frac{a^2}4=0$，且 $a\ne2$，解得 $a=-2$。

4. （15分）设 $f,g$ 为 $(-\infty,+\infty)$ 上的连续可微函数，$f(0)=g(0)=1$，且第二型曲线积分

   $$
   \int_A^B yf(x)\,\mathrm{d} x+(f(x)+zg(y))\,\mathrm{d} y+g(y)\,\mathrm{d} z
   $$

   在整个空间区域上与路径无关，只与起点 $A$ 与终点 $B$ 有关。求出向量场 $\boldsymbol F(x,y,z)=(yf(x),f(x)+zg(y),g(y))$ 的势函数。

   **【解答】** 从第二型曲线积分与路径无关可知 $\boldsymbol F$ 是保守场。由 $\boldsymbol F$ 定义在 $\mathbb R^3$ 上，$\mathbb R^3$ 是单连通区域，则 $\boldsymbol F$ 还是有势场、无旋场。

   $$
   P=yf(x),\quad Q=f(x)+zg(y),\quad R=g(y).
   $$

   $\dfrac{\partial R}{\partial y}=\dfrac{\partial Q}{\partial z}$，即 $g(y)=g'(y)$，且 $g(0)=1$。构造 $G(y)=e^{-y}g(y)$，$G'(y)=e^{-y}(g'(y)-g(y))=0$。则 $G(y)=e^{-y}g(y)=C$，$g(y)=Ce^y$，代入 $g(0)=1$ 得 $C=1$，即 $g(y)=e^y$。
   且 $\dfrac{\partial P}{\partial y}=\dfrac{\partial Q}{\partial x}$，即 $f(x)=f'(x),f(0)=1$，同理可得 $f(x)=e^x$。则 $P=ye^x,Q=e^x+ze^y,R=e^y$。
   先设 $ab\ne0$。$\boldsymbol F=(P,Q,R)$ 的一个势函数为

   $$
   \begin{aligned}
   \varphi_0(a,b,c)&=\int_{(0,0,0)}^{(a,b,c)}ye^x\,\mathrm{d} x+(e^x+ze^y)\,\mathrm{d} y+e^y\,\mathrm{d} z\\
   &=\int_0^a\left[\frac bat e^t+\left(e^t+\frac cat e^{\frac bat}\right)\frac ba+e^{\frac bat}\frac ca\right]\,\mathrm{d} t\\
   &=\int_0^a\left[\frac ba(t+1)e^t+\frac ca\left(\frac bat+1\right)e^{\frac bat}\right]\,\mathrm{d} t\\
   &=\frac ba te^t\bigg|_0^a+\frac cbte^t\bigg|_0^b=be^a+ce^b.
   \end{aligned}
   $$

   所得表达式在全空间都有定义，直接求偏导得 $\nabla(ye^x+ze^y)=(ye^x,e^x+ze^y,e^y)$，也覆盖 $a=0$ 或 $b=0$ 的情形。则所有的势函数为 $\varphi(x,y,z)=ye^x+ze^y+C$，$C$ 为常数。

5. （10分）计算第二型曲线积分 $\displaystyle\int_{L^+}\frac{(x-y)\,\mathrm{d} x+(x+4y)\,\mathrm{d} y}{x^2+4y^2}$，其中 $L$ 为不通过原点的简单光滑闭曲线，$L^+$ 为逆时针方向。

   **【解答】**  1 若 $L$ 围成的区域不含原点，$P=\dfrac{x-y}{x^2+4y^2},Q=\dfrac{x+4y}{x^2+4y^2}$。由 Green 公式：

   $$
   \int_{L^+}\frac{(x-y)\,\mathrm{d} x+(x+4y)\,\mathrm{d} y}{x^2+4y^2}=\iint_\Sigma\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)\,\mathrm{d} x\,\mathrm{d} y.
   $$

   $$
   \begin{aligned}
   \frac{\partial Q}{\partial x}&=\frac{x^2+4y^2-(x+4y)2x}{(x^2+4y^2)^2}=\frac{4y^2-8xy-x^2}{(x^2+4y^2)^2},\\
   \frac{\partial P}{\partial y}&=\frac{-(x^2+4y^2)-(x-y)8y}{(x^2+4y^2)^2}=\frac{4y^2-8xy-x^2}{(x^2+4y^2)^2}.
   \end{aligned}
   $$

   则该第二型曲线积分为 $0$。

    2 若 $L$ 围成的区域包含原点，则取 $\varepsilon$ 足够小，使得 $B:\{(x,y)\mid x^2+4y^2=\varepsilon^2\}\subseteq\Omega$（$\Omega$ 为 $L$ 围成的区域）。则

   $$
   \begin{aligned}
   \int_{L^+}P\,\mathrm{d} x+Q\,\mathrm{d} y&=\int_{B^+}P\,\mathrm{d} x+Q\,\mathrm{d} y\\
   &=\int_{B^+}\frac1{\varepsilon^2}[(x-y)\,\mathrm{d} x+(x+4y)\,\mathrm{d} y]\\
   &=\frac1{\varepsilon^2}\int_{B^+}(x-y)\,\mathrm{d} x+(x+4y)\,\mathrm{d} y.
   \end{aligned}
   $$

   曲线 $B$ 的参数形式为 $x=\varepsilon\cos\theta,y=\frac\varepsilon2\sin\theta,\theta\in[0,2\pi]$。

   $$
   \begin{aligned}
   \text{原式}&=\frac1{\varepsilon^2}\int_0^{2\pi}\Big[(\varepsilon\cos\theta-\tfrac\varepsilon2\sin\theta)(-\varepsilon\sin\theta)\\
   & +(\varepsilon\cos\theta+2\varepsilon\sin\theta)(\tfrac\varepsilon2\cos\theta)\Big]\,\mathrm{d}\theta\\
   &=\int_0^{2\pi}\left[(\cos\theta-\tfrac12\sin\theta)(-\sin\theta)+(\cos\theta+2\sin\theta)(\tfrac12\cos\theta)\right]\,\mathrm{d}\theta\\
   &=\int_0^{2\pi}\left(\tfrac12\sin^2\theta-\sin\theta\cos\theta+\tfrac12\cos^2\theta+\sin\theta\cos\theta\right)\,\mathrm{d}\theta\\
   &=\int_0^{2\pi}\frac12\,\mathrm{d}\theta=\pi.
   \end{aligned}
   $$

6. （10分）计算第二型曲面积分 $\displaystyle\iint_\Sigma z\,\mathrm{d} x\,\mathrm{d} y+y\,\mathrm{d} z\,\mathrm{d} x+x\,\mathrm{d} y\,\mathrm{d} z$，其中 $\Sigma$ 为圆柱面 $x^2+y^2=1$ 被 $z=0$ 和 $z=3$ 所截部分的外侧。

   **【解答】** 记面 $\{x^2+y^2\le1,z=0\}$ 和 $\{x^2+y^2\le1,z=3\}$ 分别为 $\Sigma_1,\Sigma_2$，外侧。则

   $$
   \iint_{\Sigma+\Sigma_1+\Sigma_2}x\,\mathrm{d} y\,\mathrm{d} z+y\,\mathrm{d} z\,\mathrm{d} x+z\,\mathrm{d} x\,\mathrm{d} y=\iiint_\Omega3\,\mathrm{d} x\,\mathrm{d} y\,\mathrm{d} z=3\times\pi\times3=9\pi.
   $$

   且

   $$
   \iint_{\Sigma_1}x\,\mathrm{d} y\,\mathrm{d} z+y\,\mathrm{d} z\,\mathrm{d} x+z\,\mathrm{d} x\,\mathrm{d} y=0,\qquad
   \iint_{\Sigma_2}x\,\mathrm{d} y\,\mathrm{d} z+y\,\mathrm{d} z\,\mathrm{d} x+z\,\mathrm{d} x\,\mathrm{d} y=3\pi.
   $$

   则 $\displaystyle\iint_\Sigma x\,\mathrm{d} y\,\mathrm{d} z+y\,\mathrm{d} z\,\mathrm{d} x+z\,\mathrm{d} x\,\mathrm{d} y=6\pi$。

7. （10分）设函数 $f(x,y)$ 在原点附近有直到二阶的各种形式的连续偏导数，$S$ 是球面 $x^2+y^2+z^2=r^2\ (r>0)$，求

   $$
   \lim_{r\to0^+}\frac{\iint_S[f(x,y)-f(0,0)]\,\mathrm{d}\sigma}{r^4}
   $$

   的值。

   **【解答】** 球面为 $x^2+y^2+z^2=r^2$。由 Taylor 展开公式，

   $$
   f(x,y)-f(0,0)=xf_x+yf_y+\frac12x^2f_{xx}+xyf_{xy}+\frac12y^2f_{yy}+\text{余项}.
   $$

   余项记为 $\beta(x,y)$，其满足 $\beta=o(x^2+y^2)$。因球面上 $x^2+y^2\leq r^2$，有一致估计 $|\beta|\leq\eta(r)r^2$，其中 $\eta(r)\to0$；球面面积为 $4\pi r^2$，故余项的曲面积分为 $o(r^4)$。则

   $$
   \begin{aligned}
   &\lim_{r\to0^+}\frac{\iint_S[f(x,y)-f(0,0)]\,\mathrm{d}\sigma}{r^4}\\
   &=\lim_{r\to0}\frac1{r^4}\iint_S\Big[xf_x(0,0)+yf_y(0,0)+\tfrac12x^2f_{xx}(0,0)\\
   & +\tfrac12y^2f_{yy}(0,0)+xyf_{xy}(0,0)+o(r^2)\Big]\,\mathrm{d}\sigma\\
   &=\lim_{r\to0}\frac{\iint_S[xf_x+yf_y+\frac12x^2f_{xx}+\frac12y^2f_{yy}+xyf_{xy}]\,\mathrm{d}\sigma+o(r^4)}{r^4}\\
   &=\lim_{r\to0}\frac{\iint_S[xf_x(0,0)+yf_y(0,0)+\frac12x^2f_{xx}(0,0)+\frac12y^2f_{yy}(0,0)+xyf_{xy}(0,0)]\,\mathrm{d}\sigma}{r^4}.
   \end{aligned}
   $$

   记 $a=f_x(0,0),b=f_y(0,0),c=f_{xx}(0,0),d=f_{yy}(0,0),e=f_{xy}(0,0)$。原式

   $$
   =\lim_{r\to0}\frac{\iint_S(ax+by+\frac c2x^2+\frac d2y^2+exy)\,\mathrm{d}\sigma}{r^4}
   =\lim_{r\to0}\frac{\iint_S(\frac c2x^2+\frac d2y^2)\,\mathrm{d}\sigma}{r^4}.
   $$

   参数形式：$x=r\sin\theta\cos\varphi,y=r\sin\theta\sin\varphi,z=r\cos\theta$，$\theta\in[0,\pi],\varphi\in[0,2\pi]$，$\lVert r_\theta\times r_\varphi\rVert=r^2\sin\theta$。则

   $$
   \iint_S\left(\frac c2x^2+\frac d2y^2\right)\,\mathrm{d}\sigma
   =\iint_\Delta\left(\frac c2r^2\sin^2\theta\cos^2\varphi+\frac d2r^2\sin^2\theta\sin^2\varphi\right)r^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi.
   $$

   原极限

   $$
   \begin{aligned}
   &=\iint_\Delta\left(\frac c2\sin^2\theta\cos^2\varphi+\frac d2\sin^2\theta\sin^2\varphi\right)\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi\\
   &=\frac c2\iint_\Delta\sin^3\theta\cos^2\varphi\,\mathrm{d}\theta\,\mathrm{d}\varphi+\frac d2\iint_\Delta\sin^3\theta\sin^2\varphi\,\mathrm{d}\theta\,\mathrm{d}\varphi\\
   &=\frac c2\times2\times\frac{2!!}{3!!}\times\pi+\frac d2\times2\times\frac{2!!}{3!!}\times\pi\\
   &=\frac23\pi(c+d)=\frac23\pi\left(\frac{\partial^2f}{\partial x^2}(0,0)+\frac{\partial^2f}{\partial y^2}(0,0)\right).
   \end{aligned}
   $$

8. （10分）设 $f(x,y)$ 为具有二阶连续偏导数的二元齐次函数，即对任意 $x,y,t$ 成立 $f(tx,ty)=t^2f(x,y)$。

   - (1) 证明：$xf_x'(x,y)+yf_y'(x,y)=2f(x,y)$。

     **【解答】** 由 $f(tx,ty)=t^2f(x,y)$，对 $t$ 求导，$x\dfrac{\partial f}{\partial x}(tx,ty)+y\dfrac{\partial f}{\partial y}(tx,ty)=2tf(x,y)$。代入 $t=1$，得 $xf_x'(x,y)+yf_y'(x,y)=2f(x,y)$。$\square$

   - (2) 设 $D$ 是由 $L:x^2+y^2=4$ 所围成的闭区域，证明：

     $$
     \int_Lf(x,y)\,\mathrm{d} s=\iint_D\left(\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}\right)\,\mathrm{d} x\,\mathrm{d} y.
     $$

     **【解答】** 

     $$
     \int_Lf(x,y)\,\mathrm{d} s=\int_L\left(\frac12x\frac{\partial f}{\partial x}+\frac12y\frac{\partial f}{\partial y}\right)\,\mathrm{d} s
     =\int_L\left(-\frac{\partial f}{\partial y},\frac{\partial f}{\partial x}\right)\cdot\left(-\frac12y,\frac12x\right)\,\mathrm{d}\sigma.
     $$

     且 $x,y$ 满足 $x^2+y^2=4$，则 $(\frac12x,\frac12y)$ 为单位法向量，则 $(-\frac12y,\frac12x)$ 为单位切向量且绕 $L$ 逆时针旋转。

     $$
     \int_Lf(x,y)\,\mathrm{d} s=\int_L\left(-\frac{\partial f}{\partial y},\frac{\partial f}{\partial x}\right)\cdot\vec t\,\mathrm{d}\sigma
     =\iint_D\left(\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}\right)\,\mathrm{d} x\,\mathrm{d} y.
     $$

     其中最后一个等号是由 Green 公式得出。$\square$
