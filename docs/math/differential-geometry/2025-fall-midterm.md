---
title: "2025 年秋季学期微分几何期中试卷"
---

# 2025 年秋季学期微分几何期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/differential-geometry/2025-fall-midterm-answers) / [试题+答案](/math/differential-geometry/2025-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/pdf/2025-fall-midterm.pdf) · [⬇️ 下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differential-geometry/pdf/2025-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/latex/2025-fall-midterm/2025-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2025-fall-midterm.pdf)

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

   - (b) 求圆滚线的 Frenet 标架和曲率。

2. [15 分] 设曲面 $S$ 在 $p$ 点处的主曲率为 $\kappa_1,\kappa_2$，对应的主方向为 $e_1,e_2\in T_pS$。记 $v(\theta)=\rot_\theta e_1\in T_pS$ 为切平面上将 $e_1\in T_pS$ 逆时针旋转 $\theta\in(0,\pi)$ 角得到的单位切向量，$\kappa_n(\theta)=\kappa_n(v(\theta)$ 为沿着 $v(\theta)\in T_pS$ 方向的法曲率。

   - (a) 证明：$\kappa_n(\theta)=\kappa_1\cos^2\theta+\kappa_2\sin^2\theta$；

   - (b) 证明曲面在 $p$ 点处的平均曲率 $H$ 满足 $H=\dfrac1\pi\displaystyle\int_0^\pi\kappa_n(\theta)\,d\theta$。

3. [25 分] 设 $\br:I\to\mathbb E^3$ 是正则曲线，以 $s$ 为弧长参数，其曲率 $\kappa(s)\ne0$，挠率 $\tau(s)\ne0$，$\forall s\in I$。如果存在另一条曲线 $\alpha:I\to\mathbb E^3$ 满足 $\forall s\in I$，$\alpha(s)$ 的主法线与 $\br(s)$ 的主法线重合，则称曲线 $\br$ 为 Bertrand 曲线。此时，$\alpha$ 称为 $\br$ 的 Bertrand mate，可表示为

   $$
   \alpha(s)=\br(s)+\rho(s)\bn(s),\qquad s\in I,
   $$

   其中 $\bn(s)$ 为曲线 $\br$ 的主法向量。若 $\br$ 为 Bertrand 曲线，证明：

   - (a) $\rho(s)=\rho$ 是与 $s$ 无关的常数；

   - (b) $\alpha$ 的单位切向量 $\tilde\bt$ 与 $\br$ 的单位切向量 $\bt$ 和副法向量 $\bb$ 满足 $\langle\tilde\bt,\bt\rangle=$ 常数，$\langle\tilde\bt,\bb\rangle=$ 常数；

   - (c) 存在常数 $C$ 使得 $1-\rho\kappa(s)=C\rho\tau(s)$，$\forall s\in I$。

   - (d) 若 $\br$ 有至少两条不同的 Bertrand mate，则 $\br$ 为圆柱螺线。

4. [20 分] 设曲面 $S$ 有等温参数表示 $\br(u,v)$，即第一基本形式满足 $E=G$，$F=0$。

   - (a) 证明：$\br_{uu}+\br_{vv}=2EH\bn$，其中 $\bn$ 为曲面的单位法向量。

   - (b) 证明悬链面 $\br(u,v)=(a\cosh v\cos u,\,a\cosh v\sin u,\,av)$，$u\in(0,2\pi)$，$v\in\mathbb{R}$ 和正螺面 $\tilde\br(u,v)=(-a\sinh v\sin u,\,a\sinh v\cos u,\,-au)$，$u,v\in\mathbb{R}$ 均为极小曲面。

   - (c) 证明 $\br_u=\tilde\br_v$，$\br_v=-\tilde\br_u$。即悬链面和正螺面为共轭极小曲面。

   - (d) 对任意 $t\in\mathbb{R}$，证明 $\br^t=(\cos t)\br+(\sin t)\tilde\br$ 为极小曲面，其第一基本形式与 $t$ 无关。

5. [25 分] 设 $xz$ 平面上一条正则曲线 $C:(f(u),g(u))$ 以 $u$ 为弧长参数，$f>0$，将 $C$ 绕 $z$ 轴旋转一圈生成旋转曲面 $S$，其参数表示为 $\br(u,v)=(f(u)\cos v,\,f(u)\sin v,\,g(u))$。

   - (a) 证明曲面 $S$ 的主曲率为 $\kappa_1=f'(u)g''(u)-f''(u)g'(u)$，$\kappa_2=\dfrac{g'(u)}{f(u)}$；

   - (b) 证明若 $g'(u)\ne0$，$\kappa_1$ 可简化为 $\kappa_1=-\dfrac{f''(u)}{g'(u)}$；

   - (c) 证明若 $S$ 为旋转极小曲面，则 $S$ 为平面或悬链面（即 $C$ 为悬链线 $x=a\cosh\dfrac za$，$a>0$）。
