---
title: "2023 年春季学期数学分析 A2 第三次单元测试试卷及参考解答"
---

# 2023 年春季学期数学分析 A2 第三次单元测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2023-spring-test3) / [答案](/math/mathematical-analysis-a2/2023-spring-test3-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2023-spring-test3-with-answers.pdf) · [⬇️ 下载 PDF（110 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2023-spring-test3-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2023-spring-test3/2023-spring-test3.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2023-spring-test3.pdf)

</div>

1. （10 分）
   计算下述积分，其中 $\Gamma$ 为顺时针方向的单位圆周：

   $$
   \int_\Gamma\frac{x\,\mathrm{d} y-y\,\mathrm{d} x}{x^2+y^2}.
   $$

   **【解答】** 取顺时针参数 $x=\cos t,\ y=-\sin t$，$0\le t\le2\pi$。则 $x^2+y^2=1$，$x\,\,\mathrm{d} y-y\,\,\mathrm{d} x=-\,\mathrm{d} t$，故

   $$
   \boxed{\int_\Gamma\frac{x\,\,\mathrm{d} y-y\,\,\mathrm{d} x}{x^2+y^2}=-2\pi}.
   $$

2. （15 分）

   - (1) 设正则曲面 $\Sigma:\vec r=\vec r(u,v),\ (u,v)\in\Delta$，写出曲面 $\Sigma$ 面元和面积的表达式，并证明该面积的定义不依赖于参数方程的选取。

     **【解答】** **面元**：两个参数方向的切向量为 $\vec r_u,\vec r_v$，其张成的小平行四边形面积给出

     $$
     \boxed{\,\mathrm{d}\sigma=\|\vec r_u\times\vec r_v\|\,\,\mathrm{d} u\,\mathrm{d} v
     =\sqrt{EG-F^2}\,\,\mathrm{d} u\,\mathrm{d} v},
     $$

     其中 $E=\vec r_u\cdot\vec r_u,\ F=\vec r_u\cdot\vec r_v,\ G=\vec r_v\cdot\vec r_v$；恒等式 $\|\vec r_u\times\vec r_v\|^2=EG-F^2>0$ 由叉积公式及正则性得到。

     **面积**：在无重复覆盖的参数域 $\Delta$ 上，

     $$
     \boxed{A(\Sigma)=\iint_\Delta\|\vec r_u\times\vec r_v\|\,\,\mathrm{d} u\,\mathrm{d} v
     =\iint_\Delta\sqrt{EG-F^2}\,\,\mathrm{d} u\,\mathrm{d} v}.
     $$

     曲面需多个参数片覆盖时，分片计算并相加，重叠部分只计一次。

     **与参数选取无关**：设另一个正则参数表示为 $\widetilde{\vec r}(s,t)$，$(s,t)\in\widetilde\Delta$，二者由 $C^1$ 微分同胚 $(s,t)=\Phi(u,v)$ 联系，记 $J=s_ut_v-s_vt_u\ne0$。链式法则及叉积的双线性给出

     $$
     \vec r_u\times\vec r_v
     =(s_ut_v-s_vt_u)(\widetilde{\vec r}_s\times\widetilde{\vec r}_t)
     =J\,(\widetilde{\vec r}_s\times\widetilde{\vec r}_t).
     $$

     所以由重积分换元公式，

     $$
     \iint_\Delta\|\vec r_u\times\vec r_v\|\,\,\mathrm{d} u\,\mathrm{d} v
     =\iint_\Delta |J|\,\|\widetilde{\vec r}_s\times\widetilde{\vec r}_t\|\,\,\mathrm{d} u\,\mathrm{d} v
     =\iint_{\widetilde\Delta}\|\widetilde{\vec r}_s\times\widetilde{\vec r}_t\|\,\,\mathrm{d} s\,\mathrm{d} t.
     $$

     取绝对值保证反向的参数变换也不改变面积。分片相加即得一般曲面面积的参数无关性。

   - (2) 求螺旋面的面积，其中 $\Delta=\{(r,\theta):0\le r\le a,\ 0\le\theta\le2\pi\}$，$h$ 为常数，螺旋面的参数方程为

     $$
     \begin{cases}x=r\cos\theta\\ y=r\sin\theta\\ z=h\theta\end{cases}
     $$

     **【解答】** 两个参数切向量的叉积为

     $$
     \vec r_r\times\vec r_\theta=(h\sin\theta,-h\cos\theta,r),
     $$

     其范数为 $\sqrt{h^2+r^2}$。故

     $$
     A=2\pi\int_0^a\sqrt{h^2+r^2}\,\,\mathrm{d} r.
     $$

     当 $h\ne0$ 时，积分得

     $$
     \boxed{A=\pi\left[a\sqrt{a^2+h^2}
     +h^2\ln\frac{a+\sqrt{a^2+h^2} }{|h|}\right]};
     $$

     当 $h=0$ 时为半径 $a$ 的圆盘，$\boxed{A=\pi a^2}$。

3. （15 分）
   计算积分

   $$
   \iint_\Sigma4xz\,\mathrm{d} y\,\mathrm{d} z-2yz\,\mathrm{d} z\,\mathrm{d} x+(1-z^2)\,\mathrm{d} x\,\mathrm{d} y,
   $$

   其中 $\Sigma$ 是曲线 $z=e^y,\ 0\le y\le a$，绕 $z$ 轴旋转生成的旋转曲面，正向取为向下。

   **【解答】** 旋转曲面为 $z=e^{\sqrt{x^2+y^2} }$，$x^2+y^2\le a^2$。设 $a>0$，补上平面 $z=e^a$ 上半径为 $a$ 的圆盘 $\Sigma_1$ 作顶盖，取向上。$\Sigma$ 的向下法向正是 $\Sigma\cup\Sigma_1$ 所围立体的外法向；顶点 $(0,0,1)$ 是单点，对通量无贡献。

   向量场 $(4xz,-2yz,1-z^2)$ 的散度为 $4z-2z-2z=0$，由 Gauss 公式，$\Sigma$ 上的通量等于顶盖通量的相反数：

   $$
   \iint_\Sigma=-\iint_{\Sigma_1}(1-z^2)\,\,\mathrm{d} x\,\mathrm{d} y
   =-\pi a^2(1-e^{2a})
   =\boxed{\pi a^2(e^{2a}-1)}.
   $$

   （$a=0$ 时曲面退化为一点，积分为零，与上式一致；$a<0$ 时题给参数集为空，积分为零。）

4. （15 分）
   计算

   - (1) 设向量场

     $$
     \boldsymbol F=xy^2z^2\boldsymbol i+z^2\sin y\,\boldsymbol j+x^2e^y\boldsymbol k,
     $$

     求 $\operatorname{div}\boldsymbol F,\ \operatorname{grad}(\operatorname{div}\boldsymbol F),\ \operatorname{rot}\boldsymbol F$.

     **【解答】** 

     $$
     \boxed{\operatorname{div}\boldsymbol F
     =\partial_x(xy^2z^2)+\partial_y(z^2\sin y)+\partial_z(x^2e^y)
     =z^2(y^2+\cos y)},
     $$

     $$
     \boxed{\operatorname{grad}(\operatorname{div}\boldsymbol F)
     =\bigl(0,\ z^2(2y-\sin y),\ 2z(y^2+\cos y)\bigr)}.
     $$

     记 $\boldsymbol F=(P,Q,R)$，则

     $$
     \boxed{\operatorname{rot}\boldsymbol F
     =(R_y-Q_z,\ P_z-R_x,\ Q_x-P_y)
     =(x^2e^y-2z\sin y,\ 2xy^2z-2xe^y,\ -2xyz^2)}.
     $$

   - (2) 证明下列向量场是有势场，并求出它的势函数。

     $$
     \boldsymbol F=(2x\cos y-y^2\sin x)\boldsymbol i+(2y\cos x-x^2\sin y)\boldsymbol j.
     $$

     **【解答】** **有势**：设 $P=2x\cos y-y^2\sin x$，$Q=2y\cos x-x^2\sin y$。有

     $$
     P_y=-2x\sin y-2y\sin x=Q_x.
     $$

     因为 $P,Q$ 在单连通的 $\mathbb R^2$ 上为 $C^1$，故该向量场是有势场。

     **势函数**：由 $\varphi_x=P$，得

     $$
     \varphi=x^2\cos y+y^2\cos x+C(y).
     $$

     再用 $\varphi_y=Q$，得到 $C'(y)=0$。因此全部势函数为

     $$
     \boxed{\varphi=x^2\cos y+y^2\cos x+C}.
     $$

5. （15 分）

   - (1) 记 $\vec p=(x,y,z)$，$p=\|\vec p\|_2$，$\Sigma$ 是球面 $\{(x,y,z):x^2+y^2+z^2=r^2\}$，方向向外，计算积分

     $$
     \iint_\Sigma\frac{x\,\mathrm{d} y\,\mathrm{d} z+y\,\mathrm{d} z\,\mathrm{d} x+z\,\mathrm{d} x\,\mathrm{d} y}{p^3}.
     $$

     **【解答】** 在半径 $r>0$ 的球面上，$p=r$，外单位法向 $\vec n=\vec p/r$。故

     $$
     \frac{\vec p}{p^3}\cdot\vec n=\frac1{r^2}.
     $$

     原积分等于 $r^{-2}\cdot\operatorname{Area}(\Sigma)=r^{-2}\cdot4\pi r^2=\boxed{4\pi}$。

   - (2) 设 $D=\mathbb R^3\setminus\{\vec0\}$，判断 $\dfrac{\vec p}{p^3}$ 是否是 $D$ 上的旋度场。若是，求出它的一个向量势函数；若否，详细说明原因。

     **【解答】** **不是**。反设存在 $D$ 上的 $C^1$ 向量场 $\vec A$，使 $\nabla\times\vec A=\vec p/p^3$。取单位球面，分成（外向的）上、下两个半球面。对两个半球面分别用 Stokes 公式，公共边界赤道上的诱导方向相反，两条曲线积分抵消，所以

     $$
     \iint_{S^2}(\nabla\times\vec A)\cdot\vec n\,\,\mathrm{d}\sigma=0.
     $$

     但由 (1)，球面上 $\dfrac{\vec p}{p^3}\cdot\vec n=1$，通量为 $4\pi\ne0$，矛盾。因此 $\vec p/p^3$ 不是 $D$ 上的旋度场，不存在 $D$ 上的全局 $C^1$ 向量势。

6. （10 分）
   设 $\rho(x,y,z)$ 是原点到椭球面

   $$
   S:\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}=1
   $$

   上的任一点 $(x,y,z)$ 处的切平面的距离，计算积分：

   $$
   \int_S\frac{\,\mathrm{d}\sigma}{\rho(x,y,z)}.
   $$

   **【解答】** 设 $p=(x,y,z)\in S$，记

   $$
   \boldsymbol V(p)=\left(\frac{x}{a^2},\frac{y}{b^2},\frac{z}{c^2}\right).
   $$

   椭球面在 $p$ 处的切平面方程为 $\boldsymbol V(p)\cdot q=1$，其外法向单位向量为 $\boldsymbol n(p)=\boldsymbol V(p)/|\boldsymbol V(p)|$。由点到平面的距离公式，

   $$
   \frac1{\rho(p)}=|\boldsymbol V(p)|=\boldsymbol V(p)\cdot\boldsymbol n(p).
   $$

   令 $E$ 为椭球面围成的立体。用 Gauss 公式及三重积分换元 $(x,y,z)=(a\xi,b\eta,c\zeta)$（体积伸缩因子为 $|abc|$），

   $$
   \int_S\frac{\,\mathrm{d}\sigma}{\rho}
   =\iiint_E\operatorname{div}\boldsymbol V\,\,\mathrm{d} V
   =\boxed{\left(\frac1{a^2}+\frac1{b^2}+\frac1{c^2}\right)\frac{4\pi}{3}|abc|}.
   $$

7. （10 分）
   设 $\Gamma$ 是 $\mathbb R^2$ 上的光滑的简单封闭曲线，其外法向为 $\vec n$，$G$ 是由 $\Gamma$ 围成的有界区域，若 $\Delta u=0$ 在 $G$ 上成立，并记 $r=\sqrt{x^2+y^2}$，计算下列积分，需要写出详细过程和每一步的依据。

   $$
   \int_\Gamma u\frac{\partial\ln r}{\partial\vec n}-\ln r\frac{\partial u}{\partial\vec n}\,\mathrm{d} s.
   $$

   **【解答】** 以下取题式所需的经典正则性：$u$ 在 $\overline G$ 上一阶连续可微，在 $G$ 内二阶连续可微且调和。依据是 Green 第二公式：对边界分段光滑的有界区域 $\Omega$，

   $$
   \iint_\Omega(u\Delta v-v\Delta u)\,\,\mathrm{d} x\,\mathrm{d} y
   =\oint_{\partial\Omega}\left(u\frac{\partial v}{\partial\vec n}-v\frac{\partial u}{\partial\vec n}\right)\,\mathrm{d} s,
   $$

   以及 $\ln r$ 在 $r>0$ 处调和：$\Delta\ln r=0$。

   **(i) 原点在 $\overline G$ 外**：$\ln r$ 在 $\overline G$ 上光滑且调和，Green 第二公式给出原积分 $=\boxed{0}$。

   **(ii) 原点在 $G$ 内**：先挖去半径为 $\varepsilon$ 的小圆盘，在 $G_\varepsilon=G\setminus\overline{B_\varepsilon(0)}$ 上用 Green 第二公式，左端为零。内边界 $r=\varepsilon$ 上 $G_\varepsilon$ 的外法向指向圆心，故 $\dfrac{\partial\ln r}{\partial\vec n}=-\dfrac1\varepsilon$，$\dfrac{\partial u}{\partial\vec n}=-u_r$，于是外边界上的积分等于

   $$
   \int_0^{2\pi}\bigl[u(\varepsilon,\theta)-\varepsilon\ln\varepsilon\,u_r(\varepsilon,\theta)\bigr]\,\mathrm{d}\theta
   \longrightarrow 2\pi u(0,0)\quad(\varepsilon\to0^+),
   $$

   这里用到 $u$ 连续、$u_r$ 有界及 $\varepsilon\ln\varepsilon\to0$。故原积分 $=\boxed{2\pi u(0,0)}$。

   **(iii) 原点在 $\Gamma$ 上**：核在该点无定义；采用截去 $B_\varepsilon(0)$ 后取极限的瑕积分约定时，同一公式中的小圆弧只取位于 $G$ 内的部分。$\Gamma$ 光滑，局部缩放后趋于切线所界的半平面，故圆弧张角趋于 $\pi$。第二项一致趋于零，第一项趋于 $\pi u(0,0)$，故原积分 $=\boxed{\pi u(0,0)}$。

8. （10 分）
   设圆周 $L$ 的方程是 $(x-1)^2+(y-1)^2=1$，方向为逆时针方向，$f$ 是一元正值连续函数，且满足

   $$
   \int_L-\frac y{f(x)}\,\mathrm{d} x+xf(y)\,\mathrm{d} y=2\pi.
   $$

   求 $f$ 的表达式。

   **【解答】** 令 $D$ 为 $L$ 所围闭圆盘，$P(x,y)=-y/f(x)$，$Q(x,y)=xf(y)$（$f$ 仅连续，故逐方向用微积分基本定理代替 Green 公式）。对固定 $x$，令 $y_\pm(x)=1\pm\sqrt{1-(x-1)^2}$。逆时针方向下，下弧由左向右、上弧由右向左，故

   $$
   \oint_L P\,\,\mathrm{d} x
   =\int_0^2[P(x,y_-(x))-P(x,y_+(x))]\,\,\mathrm{d} x
   =-\iint_D P_y\,\,\mathrm{d} x\,\mathrm{d} y .
   $$

   对固定 $y$，令 $x_\pm(y)=1\pm\sqrt{1-(y-1)^2}$。右弧由下向上、左弧由上向下，故

   $$
   \oint_L Q\,\,\mathrm{d} y
   =\int_0^2[Q(x_+(y),y)-Q(x_-(y),y)]\,\,\mathrm{d} y
   =\iint_D Q_x\,\,\mathrm{d} x\,\mathrm{d} y .
   $$

   于是原积分等于 $\displaystyle\iint_D\left(\frac1{f(x)}+f(y)\right)\,\mathrm{d} x\,\mathrm{d} y$。交换 $x,y$ 保持圆盘不变，且 $|D|=\pi$，题设等式给出

   $$
   0=\iint_D\left(\frac1{f(x)}+f(x)-2\right)\,\mathrm{d} x\,\mathrm{d} y
   =\iint_D\frac{(f(x)-1)^2}{f(x)}\,\,\mathrm{d} x\,\mathrm{d} y .
   $$

   连续非负被积函数在圆盘内部必为零。每个 $x\in(0,2)$ 都在圆盘内部的投影中，故 $f(x)=1$，由连续性 $f(0)=f(2)=1$。反之 $f\equiv1$ 时，上述面积分为 $2|D|=2\pi$。故

   $$
   \boxed{f(x)\equiv1\quad(0\le x\le2)}.
   $$

   注：积分只涉及坐标区间 $[0,2]$，题设不能确定 $f$ 在该区间以外的值；若 $f$ 的定义域更大，区间外可取任意正值连续延拓（特别地 $f\equiv1$ 满足条件）。
