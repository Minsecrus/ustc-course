---
title: "2025 年秋季学期微分几何期中试卷及参考解答"
---

# 2025 年秋季学期微分几何期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/differential-geometry/2025-fall-midterm) / [答案](/math/differential-geometry/2025-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/pdf/2025-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（90 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differential-geometry/pdf/2025-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/latex/2025-fall-midterm/2025-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2025-fall-midterm.pdf)

</div>

**提示：**

1. 若曲面 $S$ 的参数表示为 $\br(u,v)$，$(u,v)\in D\subset\mathbb{R}^2$，则第一、第二基本形式的系数矩阵为

   $$
   I=\begin{pmatrix} E & F\\ F & G\end{pmatrix},\qquad II=\begin{pmatrix} L & M\\ M & N\end{pmatrix}.
   $$

   其中 $E=\langle\br_u,\br_u\rangle$，$F=\langle\br_u,\br_v\rangle$，$G=\langle\br_v,\br_v\rangle$；$L=\langle\br_{uu},\bn\rangle$，$M=\langle\br_{uv},\bn\rangle$，$N=\langle\br_{vv},\bn\rangle$。高斯曲率为 $K=\det II\cdot I^{-1}$，平均曲率为 $H=\frac12 tr(II\cdot I^{-1})$。
2. 三角函数二倍角公式：$\sin2\theta=2\sin\theta\cos\theta$，$\cos2\theta=2\cos^2\theta-1=1-2\sin^2\theta$。
3. 可能会用到下面这个不定积分

   $$
   \int\frac{a}{\sqrt{u^2+a^2} }\,du=a\cdot\arcsinh\frac{u}{a}+C.
   $$

## 试卷正文（共五题，总分 100 分）

1. [15 分] 圆滚线是一个单位圆周在一条直线上滚动时，圆周上一个定点的轨迹。其参数表示为 $\br(t)=(t-\sin t,\,1-\cos t)$，$t\in\mathbb{R}$。

   - (a) 计算圆周滚动一圈时，圆滚线的弧长。

     **【解答】** 圆滚线滚动一圈，对应 $t\in[0,2\pi]$。$\br(t)$ 的切向量为 $\br'(t)=(1-\cos t,\sin t)$，有模长

     $$
     |\br'(t)|=\sqrt{(1-\cos t)^2+\sin^2t}=2\sin\frac t2,\qquad t\in[0,2\pi].
     $$

     从而滚动一圈的长度为

     $$
     L=\int_0^{2\pi}|\br'(t)|\,dt=2\int_0^{2\pi}\sin\frac t2\,dt=8.
     $$

   - (b) 求圆滚线的 Frenet 标架和曲率。

     **【解答】** 单位切向量为

     $$
     \bt=\frac{\br'(t)}{|\br'(t)|}=\frac{1}{2\sin\frac t2}(1-\cos t,\sin t)=\left(\sin\frac t2,\cos\frac t2\right).
     $$

     单位法向量为

     $$
     \bn=\rot_{\frac\pi2}\bt=\left(-\cos\frac t2,\sin\frac t2\right).
     $$

     记 $s$ 为曲线的弧长参数，则 $\frac{ds}{dt}=|\br'(t)|$。曲率为

     $$
     \begin{aligned}
     \kappa&=\langle\frac{d\bt}{ds},\bn\rangle=\langle\frac{d\bt}{dt}\frac{dt}{ds},\bn\rangle\\
     &=\frac{1}{|\br'(t)|}\langle\frac{d\bt}{dt},\bn\rangle\\
     &=\frac{1}{2\sin\frac t2}\langle(\frac12\cos\frac t2,-\frac12\sin\frac t2),(-\cos\frac t2,\sin\frac t2\rangle\\
     &=-\frac{1}{4\sin\frac t2}.
     \end{aligned}
     $$

2. [15 分] 设曲面 $S$ 在 $p$ 点处的主曲率为 $\kappa_1,\kappa_2$，对应的主方向为 $e_1,e_2\in T_pS$。记 $v(\theta)=\rot_\theta e_1\in T_pS$ 为切平面上将 $e_1\in T_pS$ 逆时针旋转 $\theta\in(0,\pi)$ 角得到的单位切向量，$\kappa_n(\theta)=\kappa_n(v(\theta)$ 为沿着 $v(\theta)\in T_pS$ 方向的法曲率。

   - (a) 证明：$\kappa_n(\theta)=\kappa_1\cos^2\theta+\kappa_2\sin^2\theta$；

     **【解答】** $e_1,e_2$ 为主方向，因此满足

     $$
     \mathcal W(e_1)=\kappa_1e_1,\qquad\mathcal W(e_2)=\kappa_2e_2.
     $$

     设 $v(\theta)=e_1\cos\theta+e_2\sin\theta$。则法曲率为

     $$
     \begin{aligned}
     \kappa_n(\theta)&=\langle\mathcal W(v(\theta)),v(\theta)\rangle\\
     &=\langle\mathcal W(e_1\cos\theta+e_2\sin\theta),\,e_1\cos\theta+e_2\sin\theta\rangle\\
     &=\langle\kappa_1e_1\cos\theta+\kappa_2e_2\sin\theta,\,e_1\cos\theta+e_2\sin\theta\rangle\\
     &=\kappa_1\cos^2\theta+\kappa_2\sin^2\theta.
     \end{aligned}
     $$

   - (b) 证明曲面在 $p$ 点处的平均曲率 $H$ 满足 $H=\dfrac1\pi\displaystyle\int_0^\pi\kappa_n(\theta)\,d\theta$。

     **【解答】** 直接计算

     $$
     \begin{aligned}
     \int_0^\pi\kappa_n(\theta)\,d\theta&=\int_0^\pi\left(\kappa_1\cos^2\theta+\kappa_2\sin^2\theta\right)d\theta\\
     &=\int_0^\pi\left(\kappa_1\frac{1+\cos2\theta}{2}+\kappa_2\frac{1-\cos2\theta}{2}\right)d\theta\\
     &=\frac{\kappa_1+\kappa_2}{2}\pi+\frac{\kappa_1-\kappa_2}{2}\underbrace{\int_0^\pi\cos2\theta\,d\theta}_{=0}\\
     &=H\pi.
     \end{aligned}
     $$

3. [25 分] 设 $\br:I\to\mathbb E^3$ 是正则曲线，以 $s$ 为弧长参数，其曲率 $\kappa(s)\ne0$，挠率 $\tau(s)\ne0$，$\forall s\in I$。如果存在另一条曲线 $\alpha:I\to\mathbb E^3$ 满足 $\forall s\in I$，$\alpha(s)$ 的主法线与 $\br(s)$ 的主法线重合，则称曲线 $\br$ 为 Bertrand 曲线。此时，$\alpha$ 称为 $\br$ 的 Bertrand mate，可表示为

   $$
   \alpha(s)=\br(s)+\rho(s)\bn(s),\qquad s\in I,
   $$

   其中 $\bn(s)$ 为曲线 $\br$ 的主法向量。若 $\br$ 为 Bertrand 曲线，证明：

   - (a) $\rho(s)=\rho$ 是与 $s$ 无关的常数；

     **【解答】** 求导

     $$
     \alpha'(s)=\bt(s)+\rho'(s)\bn(s)+\rho(s)\left(-\kappa(s)\bt(s)+\tau(s)\bb(s)\right).
     $$

     由于 $\alpha(s)$ 的主法向 $\tilde\bn$ 平行于 $\br(s)$ 的主法向 $\bn(s)$，因此

     $$
     \rho'(s)=\langle\alpha'(s),\bn(s)\rangle=\langle\alpha'(s),\tilde\bn(s)\rangle=0.
     $$

     因此，$\rho(s)=\rho$ 与 $s$ 无关。

   - (b) $\alpha$ 的单位切向量 $\tilde\bt$ 与 $\br$ 的单位切向量 $\bt$ 和副法向量 $\bb$ 满足 $\langle\tilde\bt,\bt\rangle=$ 常数，$\langle\tilde\bt,\bb\rangle=$ 常数；

     **【解答】** 设 $\tilde s$ 为 $\alpha$ 的弧长参数，则 $\frac{d\tilde s}{ds}=|\alpha'(s)|$。

     $$
     \begin{aligned}
     \frac{d}{ds}\langle\tilde\bt,\bt\rangle&=\langle\frac{d}{ds}\tilde\bt,\bt\rangle+\langle\tilde\bt,\frac{d}{ds}\bt\rangle\\
     &=\langle\frac{d}{d\tilde s}\tilde\bt\frac{d\tilde s}{ds},\bt\rangle+\langle\tilde\bt,\frac{d}{ds}\bt\rangle\\
     &=|\alpha'(s)|\langle\tilde\kappa\tilde\bn,\bt\rangle+\langle\tilde\bt,\kappa\bn\rangle=0,
     \end{aligned}
     $$

     其中 $\tilde\kappa$ 为曲线 $\alpha$ 的曲率，最后一个等式是因为 $\tilde\bn(s)=\bn(s)$。因此，$\langle\tilde\bt,\bt\rangle$ 是与 $s$ 无关的常数。由于 $\langle\tilde\bt,\bn\rangle=0$，进而有 $\langle\tilde\bt,\bb\rangle=$ 常数。

   - (c) 存在常数 $C$ 使得 $1-\rho\kappa(s)=C\rho\tau(s)$，$\forall s\in I$。

     **【解答】** 由 (b) 和

     $$
     \tilde\bt=\frac{\alpha'(s)}{|\alpha'(s)|}=\frac{(1-\rho\kappa(s))\bt(s)+\rho\tau(s)\bb(s)}{|\alpha'(s)|},
     $$

     可得

     $$
     \frac{1-\rho\kappa(s)}{\rho\tau(s)}=\text{常数}.
     $$

   - (d) 若 $\br$ 有至少两条不同的 Bertrand mate，则 $\br$ 为圆柱螺线。

     **【解答】** 若 $\br$ 有两条不同的 Bertrand 偶 $\alpha(s),\beta(s)$，则存在常数 $\rho_\alpha\ne\rho_\beta$ 以及 $C_\alpha\ne C_\beta$ 使得

     $$
     1-\rho_\alpha\kappa(s)=C_\alpha\rho_\alpha\tau(s),\qquad1-\rho_\beta\kappa(s)=C_\beta\rho_\beta\tau(s).
     $$

     对 $s$ 求导后消去 $\rho_\alpha,\rho_\beta$ 后得

     $$
     -\kappa'(s)=C_\alpha\tau'(s),\qquad-\kappa'(s)=C_\beta\tau'(s).
     $$

     因此 $\kappa'(s)=\tau'(s)\equiv0$，曲线为圆柱螺线。

4. [20 分] 设曲面 $S$ 有等温参数表示 $\br(u,v)$，即第一基本形式满足 $E=G$，$F=0$。

   - (a) 证明：$\br_{uu}+\br_{vv}=2EH\bn$，其中 $\bn$ 为曲面的单位法向量。

     **【解答】** 由 $E=G$，$F=0$，

     $$
     II\cdot I^{-1}=\begin{pmatrix}L&M\\M&N\end{pmatrix}\begin{pmatrix}E&0\\0&E\end{pmatrix}^{-1}=\frac1E\begin{pmatrix}L&M\\M&N\end{pmatrix}
     $$

     平均曲率 $H=\frac12tr(II\cdot I^{-1})=\dfrac{L+N}{2E}$。由此得

     $$
     \langle\br_{uu}+\br_{vv},\bn\rangle=2EH.
     $$

     对 $E=G$，$F=0$ 求偏导，

     $$
     \begin{aligned}
     E_u=G_u&\Rightarrow2\langle\br_{uu},\br_u\rangle=2\langle\br_{vu},\br_v\rangle\\
     F_v=0&\Rightarrow\langle\br_{uv},\br_v\rangle+\langle\br_u,\br_{vv}\rangle=0.
     \end{aligned}
     $$

     结合两式得 $\langle\br_{uu}+\br_{vv},\br_u\rangle=0$。类似可得 $\langle\br_{uu}+\br_{vv},\br_v\rangle=0$。因此，$\br_{uu}+\br_{vv}\parallel\bn$。从而由 (1)，

     $$
     \br_{uu}+\br_{vv}=2EH\bn.
     $$

   - (b) 证明悬链面 $\br(u,v)=(a\cosh v\cos u,\,a\cosh v\sin u,\,av)$，$u\in(0,2\pi)$，$v\in\mathbb{R}$ 和正螺面 $\tilde\br(u,v)=(-a\sinh v\sin u,\,a\sinh v\cos u,\,-au)$，$u,v\in\mathbb{R}$ 均为极小曲面。

     **【解答】** 计算

     $$
     \begin{aligned}
     \br_u&=(-a\cosh v\sin u,\,a\cosh v\cos u,\,0)\\
     \br_v&=(a\sinh v\cos u,\,a\sinh v\sin u,\,a)\\
     \tilde\br_u&=(-a\sinh v\cos u,\,-a\sinh v\sin u,\,-a)\\
     \tilde\br_v&=(-a\cosh v\sin u,\,a\cosh v\cos u,\,0).
     \end{aligned}
     $$

     悬链面和正螺面的第一基本形式满足

     $$
     \begin{gathered}
     E=a^2\cosh^2v,\quad F=0,\quad G=a^2\sinh^2v+a^2=E.\\
     \tilde E=a^2\sinh^2v+a^2,\quad\tilde F=0,\quad\tilde G=a^2\cosh^2v=\tilde E.
     \end{gathered}
     $$

     因此均为等温参数表示。可验证 $\br_{uu}+\br_{vv}=0$ 和 $\tilde\br_{uu}+\tilde\br_{vv}=0$，从而均为极小曲面。

   - (c) 证明 $\br_u=\tilde\br_v$，$\br_v=-\tilde\br_u$。即悬链面和正螺面为共轭极小曲面。

     **【解答】** 由 (b) 可得 $\br_u=\tilde\br_v$，$\br_v=-\tilde\br_u$。

   - (d) 对任意 $t\in\mathbb{R}$，证明 $\br^t=(\cos t)\br+(\sin t)\tilde\br$ 为极小曲面，其第一基本形式与 $t$ 无关。

     **【解答】** 由

     $$
     \br^t_{uu}+\br^t_{vv}=\cos t\left(\br_{uu}+\br_{vv}\right)+\sin t\left(\tilde\br_{uu}+\tilde\br_{vv}\right)=0,
     $$

     知 $\br^t$ 为极小曲面。其第一基本形式系数为

     $$
     \begin{aligned}
     E^t=\langle\br^t_u,\br^t_u\rangle&=\langle\cos t\,\br_u+\sin t\,\tilde\br_u,\cos t\,\br_u+\sin t\,\tilde\br_u\rangle\\
     &=\cos^2t\langle\br_u,\br_u\rangle+\sin^2t\langle\tilde\br_u,\tilde\br_u\rangle+2\cos t\sin t\langle\br_u,\tilde\br_u\rangle\\
     &=\cos^2t\langle\br_u,\br_u\rangle+\sin^2t\langle-\br_v,-\br_v\rangle+2\cos t\sin t\langle\br_u,-\br_v\rangle\\
     &=\cos^2t\,E+\sin^2t\,G-2\cos t\sin t\,F\\
     &=\left(\cos^2t+\sin^2t\right)E=E.
     \end{aligned}
     $$

     类似计算得 $G^t=G=E$，$F^t=0$。因此 $\br^t$ 的第一基本形式与 $t$ 无关。

5. [25 分] 设 $xz$ 平面上一条正则曲线 $C:(f(u),g(u))$ 以 $u$ 为弧长参数，$f>0$，将 $C$ 绕 $z$ 轴旋转一圈生成旋转曲面 $S$，其参数表示为 $\br(u,v)=(f(u)\cos v,\,f(u)\sin v,\,g(u))$。

   - (a) 证明曲面 $S$ 的主曲率为 $\kappa_1=f'(u)g''(u)-f''(u)g'(u)$，$\kappa_2=\dfrac{g'(u)}{f(u)}$；

     **【解答】** 对 $\br$ 求偏导

     $$
     \begin{aligned}
     \br_u&=\left(f'\cos v,\,f'\sin v,\,g'\right)\\
     \br_v&=(-f\sin v,\,f\cos v,\,0)\\
     \br_{uu}&=\left(f''\cos v,\,f''\sin v,\,g''\right)\\
     \br_{uv}&=\left(-f'\sin v,\,f'\cos v,\,0\right)\\
     \br_{vv}&=(-f\cos v,\,-f\sin v,\,0).
     \end{aligned}
     $$

     单位法向量为

     $$
     \bn=\frac{\br_u\wedge\br_v}{|\br_u\wedge\br_v|}=\frac{(-g'\cos v,-g'\sin v,f')}{\sqrt{(f')^2+(g')^2} }=\left(-g'\cos v,-g'\sin v,f'\right),
     $$

     这里用到了 $(f')^2+(g')^2=1$，这是因为 $u$ 为曲线 $C$ 的弧长参数。由此可计算第一、第二基本形式的系数矩阵为

     $$
     I=\begin{pmatrix}1&0\\0&f^2\end{pmatrix},\qquad II=\begin{pmatrix}f'g''-f''g'&0\\0&fg'\end{pmatrix}.
     $$

     Weingarten 变换的矩阵为

     $$
     \mathcal W=II\cdot I^{-1}=\begin{pmatrix}f'g''-f''g'&0\\0&\frac{g'}{f}\end{pmatrix}.
     $$

     主曲率为 Weingarten 变换的特征值，

     $$
     \kappa_1=f'g''-f''g',\qquad\kappa_2=\frac{g'}{f}.
     $$

   - (b) 证明若 $g'(u)\ne0$，$\kappa_1$ 可简化为 $\kappa_1=-\dfrac{f''(u)}{g'(u)}$；

     **【解答】** 若 $g'(u)\ne0$，对 $\kappa_1$ 可进一步化简：对 $(f')^2+(g')^2=1$ 求导得 $f'f''+g'g''=0$，从而

     $$
     \kappa_1=f'g''-f''g'=-f'\frac{f'f''}{g'}-f''g'=-\frac{f''}{g'}\left((f')^2+(g')^2\right)=-\frac{f''}{g'}.
     $$

   - (c) 证明若 $S$ 为旋转极小曲面，则 $S$ 为平面或悬链面（即 $C$ 为悬链线 $x=a\cosh\dfrac za$，$a>0$）。

     **【解答】** 若 $g'(u)\equiv0$，则 $g(u)\equiv z_0$ 为常数。从而旋转曲面为平面。因此，不妨设 $g'(u)\ne0$，由连续性，这在一个开区间内成立。由 (a) 可得平均曲率

     $$
     H=\frac{\kappa_1+\kappa_2}{2}=\frac12\left(-\frac{f''}{g'}+\frac{g'}{f}\right).
     $$

     $H\equiv0$ 等价于 $ff''=(g')^2=1-(f')^2$。进而有 $(f^2)''=(2ff')'=2(ff''+(f')^2)=2$。积分得

     $$
     f^2(u)=u^2+Au+B=\left(u+\frac A2\right)^2+B-\frac{A^2}{4},\qquad A,B\text{ 为常数}.
     $$

     由 $|f'(u)|^2=1-|g'(u)|^2<1$ 知 $B-\frac{A^2}{4}>0$。对 $u$ 做变换后，可设 $f^2(u)=u^2+a^2$，其中 $a>0$。则

     $$
     g'(u)=\pm\sqrt{1-(f')^2}=\pm\frac{a}{\sqrt{u^2+a^2} }.
     $$

     积分得

     $$
     g(u)=\int\pm\frac{a}{\sqrt{u^2+a^2} }=\pm a\cdot\arcsinh\frac ua+b.
     $$

     其中 $b$ 为常数，通过沿 $z$ 轴平移曲线可设 $b=0$。即曲线 $C$ 满足

     $$
     x=\sqrt{u^2+a^2},\qquad z=\pm a\cdot\arcsinh\frac ua
     $$

     消去 $u$ 后 $x=a\cdot\cosh\frac za$。即曲线 $C$ 为悬链线。
