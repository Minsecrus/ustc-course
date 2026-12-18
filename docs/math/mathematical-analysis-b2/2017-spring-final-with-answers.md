---
title: "2017 年春季学期数学分析 B2 期末试卷及参考解答"
---

# 2017 年春季学期数学分析 B2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2017-spring-final) / [答案](/math/mathematical-analysis-b2/2017-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2017-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（93 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2017-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2017-spring-final/2017-spring-final.tex) · [🗂️ 原合集（第 19 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

1. （12分，每小题6分）

   - (1) 设 $z=f(x,y),\ x=u^2+2v^2,\ y=ue^v$。求 $\displaystyle\frac{\partial z}{\partial u},\ \frac{\partial z}{\partial v}$。

     **【解答】** 由 $x_u=2u,\ y_u=e^v$，链式法则给出

     $$
     z_u=2u f_x(u^2+2v^2,ue^v)+e^v f_y(u^2+2v^2,ue^v).
     $$

     由 $x_v=4v,\ y_v=ue^v$，

     $$
     z_v=4v f_x(u^2+2v^2,ue^v)+ue^v f_y(u^2+2v^2,ue^v).
     $$

   - (2) 求方程组 $\begin{cases}x=\cos v+u\sin v,\\y=\sin v-u\cos v\end{cases}$ 所确定的反函数组的偏导数
     $\displaystyle\frac{\partial u}{\partial x},\ \frac{\partial u}{\partial y},\ \frac{\partial v}{\partial x},\ \frac{\partial v}{\partial y}$。

     **【解答】** 正变换的Jacobian矩阵为

     $$
     J=\begin{pmatrix}\sin v&-\sin v+u\cos v\\-\cos v&\cos v+u\sin v\end{pmatrix},\quad \det J=u.
     $$

     在 $u\ne0$ 的局部分支，

     $$
     J^{-1}=\frac1u\begin{pmatrix}\cos v+u\sin v&\sin v-u\cos v\\\cos v&\sin v\end{pmatrix}.
     $$

     $u=0$ 时不可能有可微局部逆，否则链式法则要求 $J$ 可逆，矛盾。于是在 $u\ne0$ 时：

     $$
     u_x=\frac{\cos v+u\sin v}{u}=\frac xu,\qquad
      u_y=\frac{\sin v-u\cos v}{u}=\frac yu,
     $$

     $$
     v_x=\frac{\cos v}{u},\qquad
      v_y=\frac{\sin v}{u}=\frac{y+ux}{u(x^2+y^2)}.
     $$

     若 $v_x$ 改用 $x,y,u$ 表示，由 $x-uy=(1+u^2)\cos v$ 及 $x^2+y^2=1+u^2$ 得 $v_x=(x-uy)/(u(x^2+y^2))$；$v_y$ 的后一个等式利用 $y+ux=(1+u^2)\sin v$、$x^2+y^2=1+u^2$。

2. （12分）设 $a_j>0,\ b_j>0$（$j=1,2,\ldots,n$）。

   - (1) 用 Lagrange 乘数法求函数 $\displaystyle f(x_1,\ldots,x_n)=\sum_{k=1}^n b_kx_k^2$ 在条件 $\displaystyle\sum_{k=1}^n a_kx_k=1$ 下的极值。

     **【解答】** 记 $S=\sum_{k=1}^n a_k^2/b_k>0$。Lagrange函数

     $$
     \mathcal L=\sum_kb_kx_k^2-\lambda\left(\sum_ka_kx_k-1\right)
     $$

     给出 $2b_kx_k=\lambda a_k$。代入约束得 $\lambda=2/S$，唯一候选点为 $x_k^*=a_k/(b_kS)$。
     任意可行点写成 $x=x^*+h$，有 $\sum a_kh_k=0$，故

     $$
     \sum b_kx_k^2=\frac1S+\frac2S\sum a_kh_k+\sum b_kh_k^2
      =\frac1S+\sum b_kh_k^2.
     $$

     因此唯一最小点为 $x^*$，最小值为 $1/S$。若 $n\ge2$，存在非零 $h$ 满足 $\sum a_kh_k=0$，沿 $x^*+th$ 函数值趋于无穷，故无最大值（严格凸性亦排除局部极大值）。
     若 $n=1$，可行集只有 $x_1=1/a_1$，此点同时取得最大和最小值 $b_1/a_1^2$。

   - (2) 由（1）的结论证明不等式
     $\displaystyle\sum_{i=1}^n b_ix_i^2\sum_{i=1}^n\frac{a_i^2}{b_i}\ge\left(\sum_{i=1}^n a_ix_i\right)^2$。

     **【解答】** 记 $T=\sum a_ix_i$、$S=\sum a_i^2/b_i>0$。若 $T=0$，右端为零，不等式显然成立。若 $T\ne0$，令 $y_i=x_i/T$，则 $\sum a_iy_i=1$。由上一问，

     $$
     \frac1{T^2}\sum b_ix_i^2=\sum b_iy_i^2\ge\frac1S.
     $$

     乘以 $ST^2$ 得所求不等式。等号当且仅当 $x_i=c\,a_i/b_i$ 对同一个实常数 $c$ 成立；$T=0$ 时等号要求全部 $x_i=0$，对应 $c=0$。

3. （12分）设 $f(x)$ 有连续的导函数，$f(0)=0$，且曲线积分
   $\displaystyle\int_C(e^x+f(x))y\,\mathrm{d} x+f(x)\,\mathrm{d} y$ 与路径无关。求
   $\displaystyle\int_{(0,0)}^{(1,1)}(e^x+f(x))y\,\mathrm{d} x+f(x)\,\mathrm{d} y$。

   **【解答】** 路径无关要求 $P_y=Q_x$，故 $f'-f=e^x$。乘以 $e^{-x}$ 得 $(e^{-x}f)'=1$，由 $f(0)=0$ 得 $f=xe^x$。于是

   $$
   (e^x+f)y\,\mathrm dx+f\,\mathrm dy
    =\mathrm d(xye^x).
   $$

   所求积分为 $1\cdot1\cdot e-0=e$。

4. （14分）设 $a,b,c$ 是正数，求第二型曲面积分

   $$
   \iint_S(by^2+cz^2)\,\mathrm{d} y\,\mathrm{d} z+(cz^2+ax^2)\,\mathrm{d} z\,\mathrm{d} x+(ax^2+by^2)\,\mathrm{d} x\,\mathrm{d} y,
   $$

   其中 $S$ 是上半球面 $x^2+y^2+z^2=1$（$z\ge0$）的上侧。

   **【解答】** 令 $\boldsymbol F=(by^2+cz^2,cz^2+ax^2,ax^2+by^2)$，其散度为零。用底盘 $D:z=0,\ x^2+y^2\le1$ 补成闭上半球，底盘外法向向下。散度定理给出

   $$
   I_S=-I_{D^-}=\iint_D(ax^2+by^2)\,\mathrm dx\,\mathrm dy.
   $$

   极坐标算得 $\iint_Dx^2=\iint_Dy^2=\pi/4$，故 $I_S=\pi(a+b)/4$。

5. （12分）设 $a,b,c$ 不全为零，$L$ 是球面 $S:x^2+y^2+z^2=R^2$（$R>0$）与平面 $\Sigma:ax+by+cz=0$ 的交线，其方向约定为：质点在 $L$ 上运动的正方向与平面 $\Sigma$ 的法向 $(a,b,c)$ 成右手系。计算第二型曲线积分

   $$
   \oint_L(bz+c)\,\mathrm{d} x+(cx+a)\,\mathrm{d} y+(ay+b)\,\mathrm{d} z.
   $$

   **【解答】** 原场 $\boldsymbol F=(bz+c,cx+a,ay+b)$ 的旋度为 $(a,b,c)$。取平面内半径 $R$ 的圆盘，法向为 $\boldsymbol n=(a,b,c)/\sqrt{a^2+b^2+c^2}$。按题设方向应用Stokes公式得

   $$
   I=\iint_D(\nabla\times\boldsymbol F)\cdot\boldsymbol n\,\mathrm dS
    =\pi R^2\sqrt{a^2+b^2+c^2}.
   $$

6. （18分，每小题6分）

   - (1) 求周期为 $2\pi$ 的函数 $\displaystyle f(x)=\begin{cases}-1,&-\pi<x<0,\\1,&0\le x\le\pi\end{cases}$ 的 Fourier 级数；

     **【解答】** 除有限个取值点外 $f$ 为奇函数，故 $a_n=0$（含 $a_0$）。并且

     $$
     b_n=\frac2\pi\int_0^\pi\sin nx\,\mathrm dx
      =\frac{2(1-(-1)^n)}{\pi n}.
     $$

     Fourier级数为 $\frac4\pi\sum_{k=1}^\infty\sin((2k-1)x)/(2k-1)$。由Dirichlet定理，连续点收敛于周期延拓的 $f$，各 $k\pi$ 处收敛于左右极限平均值 $0$。

   - (2) 求级数 $\displaystyle\sum_{n=1}^{\infty}\frac1{(2n-1)^2}$；

     **【解答】** 由Parseval等式及 $|f|=1$（个别点不影响积分），

     $$
     2=\frac1\pi\int_{-\pi}^{\pi}|f|^2
      =\frac{16}{\pi^2}\sum_{n=1}^\infty\frac1{(2n-1)^2}.
     $$

     故和为 $\pi^2/8$。

   - (3) 由（1）的结论求级数 $\displaystyle\sum_{n=1}^{\infty}\frac{\cos(2n-1)x}{(2n-1)^2}$（$0\le x\le\pi$）。

     **【解答】** 方波 $f\in L^2[-\pi,\pi]$，其Fourier部分和 $S_N$ 在 $L^2$ 中收敛于 $f$。对 $0\le x\le\pi$，

     $$
     \left|\int_0^x(S_N-f)\,\mathrm dt\right|
      \le\sqrt\pi\,\|S_N-f\|_{L^2[-\pi,\pi]}\to0.
     $$

     因此逐项积分合法，得到

     $$
     x=\frac4\pi\sum_{n=1}^\infty
      \frac{1-\cos((2n-1)x)}{(2n-1)^2}.
     $$

     用 $\sum(2n-1)^{-2}=\pi^2/8$，得

     $$
     \sum_{n=1}^\infty\frac{\cos((2n-1)x)}{(2n-1)^2}
      =\frac{\pi^2}{8}-\frac{\pi x}{4},\qquad0\le x\le\pi.
     $$

7. （12分）证明：由含参变量的广义积分
   $\displaystyle F(t)=\int_0^{+\infty}\frac{\sin x}{x^2}\ln(1+tx)\,\mathrm{d} x$ 定义的函数 $F(t)$ 是 $[0,+\infty)$ 上的可导函数。

   **【解答】** 对每个 $t\ge0$，零点处被积函数连续延拓为 $t$；无穷远由 $O_t(\log(1+x)/x^2)$ 控制，故原积分收敛。形式偏导为

   $$
   \frac{\sin x}{x(1+tx)},
   $$

   在 $x=0$ 连续延拓为 $1$。当 $x\ge A>0$ 时，$h_t(x)=1/[x(1+tx)]$ 单调趋零，且 $h_t(A)\le1/A$。由分部积分或Dirichlet估计，

   $$
   \left|\int_A^B h_t(x)\sin x\,\mathrm dx\right|\le\frac2A
    \quad(B>A,\ t\ge0).
   $$

   因此导数积分尾部一致收敛。在任意 $0\le t\le T$ 上，有限积分及其导数连续，原积分在 $t=0$ 收敛，故含参积分求导定理适用：

   $$
   F'(t)=\int_0^\infty\frac{\sin x}{x(1+tx)}\,\mathrm dx.
   $$

   零点理解为右导数，且 $F'_+(0)=\pi/2$。任意 $T$ 给出整个半轴结论。

8. （8分）设 $D$ 是由光滑封闭曲线 $L$ 所围的区域，函数 $f(x,y)$ 在 $\overline D$ 上有二阶连续偏导数，且满足
   $\displaystyle e^y\frac{\partial^2 f}{\partial x^2}+e^x\frac{\partial^2 f}{\partial y^2}=0$，并且 $f$ 在 $L$ 上恒为零。

   - (1) 求证：存在有连续一阶导数的函数 $P(x,y),Q(x,y)$，使得

     $$
     \frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}=e^y\left(\frac{\partial f}{\partial x}\right)^2+e^x\left(\frac{\partial f}{\partial y}\right)^2,\qquad(x,y)\in D;
     $$

     **【解答】** 取 $P=-e^xff_y,\ Q=e^yff_x$，由 $f\in C^2(\overline D)$ 可知 $P,Q\in C^1$。计算

     $$
     Q_x-P_y=e^yf_x^2+e^xf_y^2+
      f(e^yf_{xx}+e^xf_{yy})=e^yf_x^2+e^xf_y^2,
     $$

     最后一步使用题中方程。

   - (2) 证明：$f$ 在 $D$ 上恒为零。

     **【解答】** Green公式给出

     $$
     \iint_D(e^yf_x^2+e^xf_y^2)\,\mathrm dx\,\mathrm dy
      =\oint_LP\,\mathrm dx+Q\,\mathrm dy=0,
     $$

     因为边界上 $f=0$，从而 $P=Q=0$。被积函数连续非负，故处处为零。指数权重严格正，推出 $f_x=f_y=0$。于是 $f$ 在 $D$ 的每个连通分支上为常数；由连续到边界且零边界值，常数均为零。
