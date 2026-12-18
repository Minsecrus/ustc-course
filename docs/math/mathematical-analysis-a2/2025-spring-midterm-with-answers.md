---
title: "2025 年春季学期数学分析 A2 期中试卷及参考解答"
---

# 2025 年春季学期数学分析 A2 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2025-spring-midterm) / [答案](/math/mathematical-analysis-a2/2025-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2025-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2025-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2025-spring-midterm/2025-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2025-spring-midterm.pdf)

</div>

1. （20分）计算题，给出必要的计算步骤。

   - (1) 计算曲面 $\mathbf r=(u\sin v,u\cos v,v)$ 在点 $(\sqrt2,\sqrt2,\pi/4)$ 点处的切平面和法线方程。

     **【解答】** 点对应 $(u,v)=(2,\pi/4)$。在此处

     $$
     \mathbf r_u=(\sqrt2/2,\sqrt2/2,0),\quad
     \mathbf r_v=(\sqrt2,-\sqrt2,1),\quad
     \mathbf r_u\times\mathbf r_v=(\sqrt2/2,-\sqrt2/2,-2).
     $$

     因此切平面为

     $$
     \boxed{\sqrt2(x-y)-4z+\pi=0}.
     $$

     取法向量 $(\sqrt2,-\sqrt2,-4)$，法线为

     $$
     \boxed{(x,y,z)=(\sqrt2,\sqrt2,\pi/4)+t(\sqrt2,-\sqrt2,-4),\quad t\in\mathbb R}.
     $$

   - (2) 计算映射 $\mathbf f=(\sin(xy),\cos(x^2+y^2))^{\top}$ 在点 $(1,1)$ 处的 Jacobi 矩阵。

     **【解答】** 

     $$
     J_{\mathbf f}(x,y)=
     \begin{pmatrix}y\cos(xy)&x\cos(xy)\\
     -2x\sin(x^2+y^2)&-2y\sin(x^2+y^2)\end{pmatrix}.
     $$

     故

     $$
     \boxed{J_{\mathbf f}(1,1)=
     \begin{pmatrix}\cos1&\cos1\\-2\sin2&-2\sin2\end{pmatrix} }.
     $$

2. （15分）计算 $z=\dfrac1{1+xy}$ 在 $(0,0)$ 处的泰勒展开（带 Peano 余项），并计算 $\dfrac{\partial^{n+m}z}{\partial x^n\partial y^m}(0,0)$ 的值。

   **【解答】** **Taylor 展开.** 记 $\rho=\sqrt{x^2+y^2}$。当 $|xy|<1$，

   $$
   \frac1{1+xy}=\sum_{k=0}^{\infty}(-1)^kx^ky^k.
   $$

   给定总阶数 $N\ge0$，取 $m=\lfloor N/2\rfloor$。有限几何级数恒等式给出

   $$
   \frac1{1+xy}=\sum_{k=0}^m(-1)^k(xy)^k+
   \frac{(-1)^{m+1}(xy)^{m+1} }{1+xy}.
   $$

   余项为 $O(\rho^{2m+2})=o(\rho^N)$，故

   $$
   \boxed{\frac1{1+xy}=\sum_{k=0}^{\lfloor N/2\rfloor}(-1)^kx^ky^k+o(\rho^N)}.
   $$

   **混合高阶偏导.** 级数中 $x^ny^m$ 的系数在 $n=m$ 时为 $(-1)^n$，否则为 $0$，所以

   $$
   \boxed{\frac{\partial^{n+m}z}{\partial x^n\partial y^m}(0,0)=
   \begin{cases}(-1)^n(n!)^2,&n=m,\\0,&n\ne m.\end{cases} }
   $$

3. （20分）研究函数

   $$
   f(x,y)=\begin{cases}xy\sin\left(\dfrac1{\sqrt{x^2+y^2} }\right),&(x,y)\ne(0,0),\\0,&x=y=0\end{cases}
   $$

   在原点处的连续性、可微性，以及偏导数的存在性、连续性。

   **【解答】** **连续性.** 令 $r=\sqrt{x^2+y^2}$，则 $|f(x,y)|\le|xy|\le r^2/2\to0=f(0,0)$，所以原点连续。

   **可微性.** 沿两轴 $f(h,0)=f(0,h)=0$，故原点偏导均为零。而

   $$
   \frac{|f(h,k)-f(0,0)|}{\sqrt{h^2+k^2} }
   \le\frac{|hk|}{\sqrt{h^2+k^2} }
   \le\frac12\sqrt{h^2+k^2}\longrightarrow0.
   $$

   所以原点可微，$\boxed{\,\mathrm{d} f(0,0)=0}$。

   **偏导存在性.** 原点处 $f_x(0,0)=f_y(0,0)=0$。在 $r=\sqrt{x^2+y^2}>0$ 处，

   $$
   f_x=y\sin(1/r)-\frac{x^2y}{r^3}\cos(1/r),\qquad
   f_y=x\sin(1/r)-\frac{xy^2}{r^3}\cos(1/r).
   $$

   所以两偏导处处存在。

   **偏导连续性.** 非原点处两偏导光滑。沿 $x=y=t>0$，

   $$
   f_x(t,t)=f_y(t,t)
   =t\sin\frac1{\sqrt2t}-\frac1{2\sqrt2}\cos\frac1{\sqrt2t}.
   $$

   取 $t_n=1/(2\sqrt2\pi n)$，上述值为 $-1/(2\sqrt2)$；取 $s_n=1/(\sqrt2(2n+1)\pi)$，上述值为 $1/(2\sqrt2)$。两列均趋于零却给出不同极限。因此 $f_x,f_y$ 在原点均不连续。

4. （15分）设函数 $z=z(x,y)$ 是由方程 $F(z+\frac1x,z-\frac1y)=0$ 所确定的隐函数，且具有连续二阶偏导数，证明：

   $$
   x^3\partial_x^2z+xy(x-y)\partial_x\partial_yz-y^3\partial_y^2z+2=0.
   $$

   **【解答】** 题式要求 $xy\ne0$。置 $s=1/x,\ t=1/y$，把 $z$ 写成这两个变量的函数。沿 $(s,t)\mapsto(s+h,t-h)$ 取 $z\mapsto z-h$，则 $z+s,\ z-t$ 都保持不变，仍满足原方程。由隐函数分支的局部唯一性，$z_s-z_t=-1$，即 $x^2z_x-y^2z_y=1$。对此式施以 $x\partial_x+y\partial_y$，再用一次原恒等式，得

   $$
   x^3z_{xx}+xy(x-y)z_{xy}-y^3z_{yy}+2=0 .
   $$

5. （10分）设点集 $D\subset\mathbb R^n$。证明：$D$ 是紧集当且仅当 $D$ 上的每个连续函数都有界。

   **【解答】** **紧集 $\Rightarrow$ 有界.** 证明由 $D\subset\mathbb{R}^n$ 为紧集推出每个连续实值函数 $f:D\to\mathbb{R}$ 有界。若 $D=\varnothing$，结论成立。若 $D\ne\varnothing$，相对开集 $f^{-1}((-m,m))$（$m=1,2,\ldots$）覆盖 $D$。由紧性选出有限子覆盖，取其中最大的指标 $M$，则对一切 $x\in D$ 都有 $|f(x)|<M$。

   **有界 $\Rightarrow$ 紧集.** 若 $D=\varnothing$ 则紧致。否则 $x\mapsto\|x\|$ 在 $D$ 上连续，故有界，因而 $D$ 有界。若有 $p\in\overline D\setminus D$，则

   $$
   h(x)=\frac1{\|x-p\|}\quad(x\in D)
   $$

   连续，但取 $x_k\in D$ 趋于 $p$ 时 $h(x_k)\to+\infty$，矛盾。所以 $D$ 也闭。由 $\mathbb R^n$ 中闭有界集紧致，$D$ 为紧集。

6. （10分）设光滑封闭曲面 $S$ 的方程是 $F(x,y,z)=0$。证明：$S$ 上任意两个相距最远的点处的切平面相互平行，且垂直于这两点之间的连线。

   **【解答】** 设 $P,Q$ 为最远点，通常的紧致无边界光滑曲面意义下，最远点对存在且 $P\ne Q$。对任意 $v\in T_P S$，取曲面上的光滑曲线 $\gamma(0)=P,\gamma'(0)=v$。由于 $t=0$ 是 $|\gamma(t)-Q|^2$ 的极大点，

   $$
   2(P-Q)\cdot v=0.
   $$

   同理固定 $P$，任取 $w\in T_QS$ 得 $(P-Q)\cdot w=0$。两个切空间均为二维，均为 $(P-Q)^\perp$，故所求成立。若用方程 $F=0$ 构造切空间，需要相应点 $\nabla F\ne0$；上述证明直接使用曲面光滑性，不依赖所给方程是否为正则定义函数。

   两切平面也确实不重合：在 $P$ 处切平面的方程 $(X-P)\cdot(P-Q)=0$ 中代入 $X=Q$，左边为 $-|P-Q|^2\ne0$。

7. （10分）设 $\mathbf f:[0,1]\to[0,1]\times[0,1]$ 是满射，且存在常数 $C,\gamma>0$，使得对任意 $x,y\in[0,1]$ 都有 $\|\mathbf f(x)-\mathbf f(y)\|\le C|x-y|^\gamma$ 成立。证明：$\gamma\le\frac12$。

   **【解答】** 把 $[0,1]$ 分成 $N$ 个长度 $1/N$ 的闭区间 $I_k$。由 Hölder 条件，每个 $\mathbf f(I_k)$ 的直径不超过 $CN^{-\gamma}$。从像集中取一点为圆心，可用半径 $CN^{-\gamma}$ 的圆盘覆盖它。满射性保证这 $N$ 个圆盘覆盖单位正方形，因此

   $$
   1\le N\pi C^2N^{-2\gamma}=\pi C^2N^{1-2\gamma}.
   $$

   若 $\gamma>1/2$，令 $N\to\infty$ 右端趋于零，矛盾。故 $\boxed{\gamma\le1/2}$。
