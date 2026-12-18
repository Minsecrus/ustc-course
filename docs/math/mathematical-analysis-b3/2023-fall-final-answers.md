---
title: "2023 年秋季学期数学分析 B3 期末试卷（A 卷）参考解答"
---

# 2023 年秋季学期数学分析 B3 期末试卷（A 卷）参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2023-fall-final) / **答案** / [试题+答案](/math/mathematical-analysis-b3/2023-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2023-fall-final-answers.pdf) · [⬇️ 下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2023-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2023-fall-final/2023-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2023-fall-final.pdf)

</div>

1. 【30 分】填空题与判断题。

   - (1) 线性映射在每一点的微分均等于自身，故

     $$
     \mathrm d\mathscr A_0(2022,2023,2024)
     =(2\cdot2022-2023,\ 2023+2024,\ 2022)
     =\boxed{(2021,4047,2022)}.
     $$

   - (2) 实对称矩阵可正交对角化。对行向量 $x$ 作相应正交坐标变换得 $u$，则

     $$
     x\bm Ax^{\mathrm T}=-u_1^2+2u_2^2+3u_3^2,\qquad
     u_1^2+u_2^2+u_3^2=2024.
     $$

     因此 $x\bm Ax^{\mathrm T}\ge-2024$，在 $u_2=u_3=0$、$u_1=\pm\sqrt{2024}$ 时取等。最小值为 $\boxed{-2024}$。

   - (3) 答案为 $\boxed{5}$。将平面视为复平面，映射是 $z\mapsto z^2$，圆心 $c=3+4\mathrm i$ 且 $|c|=5$。当 $r\le5$ 时 $B(c,r)$ 与 $B(-c,r)$ 两开圆盘不交，且不含零，故平方映射在其上单射；其导数处处非零，局部逆拼成像上的连续逆。若 $r>5$，圆盘含原点的某个邻域，因而含一对互为相反数的非零点，平方映射不再单射。

   - (4) 判断正确。设非空连通开集为 $U$，固定 $x_0\in U$，令 $V$ 为可在 $U$ 内沿折线连接到 $x_0$ 的点集。它非空。任取 $x\in U$，可取球 $B(x,r)\subset U$；球中任意两点可用直线段连接。因此若球与 $V$ 相交，整个球都在 $V$ 内；否则整个球都在 $U\setminus V$ 内。由此 $V$ 与 $U\setminus V$ 均相对开。连通性及 $V\ne\varnothing$ 给出 $V=U$，所以 $U$ 道路连通。

   - (5) 判断正确。该集合是

     $$
     \operatorname{span}\{1,x,\ldots,x^{2023}\}\subset C([0,1]),
     $$

     其维数为 $2024$。赋范空间中的有限维线性子空间在诱导范数下完备，而度量空间的完备子集闭，故该多项式子空间在 $\sup$ 范数下闭。

   - (6) 判断正确。

     $$
     \partial D=\overline D\cap\overline{\mathbb R^2\setminus D}
     $$

     为闭集，又包含于有界集 $\overline D$，故紧致。若 $\partial D=\varnothing$，则 $\overline D=\operatorname{int}D$。由
     $\operatorname{int}D\subset D\subset\overline D$，得 $D$ 既开又闭。$\mathbb R^2$ 连通，故非空的 $D$ 只能是 $\mathbb R^2$，这与有界性矛盾。因此 $\partial D$ 非空。

2. 展开得

   $$
   \phi(A+H)-\phi(A)=AH^{\mathrm T}+HA^{\mathrm T}+HH^{\mathrm T}.
   $$

   映射 $H\mapsto AH^{\mathrm T}+HA^{\mathrm T}$ 为线性映射。取 Frobenius 范数，有
   $\|HH^{\mathrm T}\|\le\|H\|^2=o(\|H\|)$，因此

   $$
   \boxed{\mathrm d\phi_A(H)=AH^{\mathrm T}+HA^{\mathrm T} }.
   $$

3. 反设某个 $x_0\in U$ 满足 $\operatorname{rank}\mathrm d\phi(x_0)=n$。由反函数定理，存在 $x_0$ 的开邻域 $V\subset U$，使 $\phi|_V$ 为到非空开集 $W=\phi(V)$ 的微分同胚。由 $f\circ\phi=0$，有 $W\subset f^{-1}(0)$。非空开集 $W$ 内含一个非退化闭长方体 $Q$，其 Jordan 体积严格为正；但 $Q\subset f^{-1}(0)$ 与后者为 Jordan 零测集矛盾。因此对每个 $x\in U$，$\operatorname{rank}\mathrm d\phi(x)<n$。

4.

   - (1) 记

     $$
     \Omega(r)=\sup\{|f(X)-f(Y)|:X,Y\in D\cap B(P,r)\},
     \qquad \omega_f(P)=\inf_{r>0}\Omega(r).
     $$

     对每个 $r>0$，由 $P_n,Q_n\to P$，当 $n$ 充分大时两点都属于该球，故 $\Omega(r)\ge|f(P_n)-f(Q_n)|\ge\delta$。对 $r>0$ 取下确界即得 $\omega_f(P)\ge\delta$，也涵盖振幅无穷的情况。

   - (2) **原卷手写提示**（写在第 (1) 问下方，以箭头指向本问）：

     $$
     \begin{gathered}
     \omega_f(P,r)\ge\delta\quad(\forall r);\\
     n\in\mathbb N,\ \omega_f\Bigl(P,\frac1n\Bigr)\ge\delta
     \ \Longrightarrow\ \exists\,P_n,Q_n\in B_{\frac1n}(P),\quad
     f(P_n)-f(Q_n)\ge\delta-\frac1n.
     \end{gathered}
     $$

     **补充解答。**用上问的 $\Omega(r)$ 记号。由 $\omega_f(P)\ge\delta$，对每个 $n$ 有 $\Omega(1/n)\ge\delta$。按上确界的定义（即使为 $+\infty$ 也成立），可选 $P_n,Q_n\in D\cap B(P,1/n)$，使

     $$
     |f(P_n)-f(Q_n)|>\delta-\frac1n.
     $$

     于是 $P_n,Q_n\to P$，并且
     $\liminf_{n\to\infty}|f(P_n)-f(Q_n)|\ge\delta$。

5. $f$ 不是 $D$ 上的黎曼可积函数。在任意非退化分割子矩形内固定一个纵坐标，让横坐标遍历其中的一个非空开区间，则 $x+y$ 遍历一个区间，既有有理值又有无理值。因此每个这样的子矩形上 $\sup f=1$、$\inf f=0$。任一矩形分割的 Darboux 上和恒为 $1$、下和恒为 $0$，故 $f$ 不是黎曼可积函数。

6.

   - (1) 令 $G(x,y,z)=(x,y,f(x,y,z))$。在 $P_0$ 处 $\det DG=f_z\ne0$，由逆函数定理存在开邻域间的 $C^1$ 逆。在其像内取闭包仍含于该像的细圆柱 $V_0\times(t_0-\delta,t_0+\delta)$，使其包含 $G(P_0)$。记逆在圆柱上的限制为 $\Phi_0=(x,y,\varphi_0(x,y,t))$，其开像为 $U_0$。则 $f\circ\Phi_0=t$，

     $$
     \det D\Phi_0=\frac{\partial\varphi_0}{\partial t}=\frac1{f_z\circ\Phi_0}.
     $$

     圆柱闭包紧含于逆图定义域，逆在其邻域局部 Lipschitz；用有限张 Lipschitz 块覆盖分片光滑的圆柱边界，其像为零测集。紧闭包与同胚性给出 $\partial U_0=\Phi_0(\partial\text{圆柱})$（取上述邻域中的延拓），故 $U_0$ 有界且 Jordan 可测。

   - (2) 固定 $t$ 的截面是图 $z=\varphi_0(x,y,t)$。在图上 $\varphi_x=-f_x/f_z$、$\varphi_y=-f_y/f_z$，故

     $$
     \mathrm d\sigma_t=\sqrt{1+\varphi_x^2+\varphi_y^2}\,\mathrm dx\,\mathrm dy
      =\frac{|\nabla f|}{|f_z|}\,\mathrm dx\,\mathrm dy.
     $$

     在圆柱中作体积分换元，体积元为 $|f_z\circ\Phi_0|^{-1}\mathrm dx\,\mathrm dy\,\mathrm dt$。按 $t$ 分层，以上图面积元即给出题中的等式。有界连续被积函数在内部连续；边界零测，故这些积分有定义。

   - (3) 令 $K=f^{-1}([c,d])$。各点均有至少一个非零偏导，必要时调换坐标，按 (1) 取得可测坐标邻域。它们覆盖紧集 $K$，取有限子覆盖 $U_1,\ldots,U_n$。

   - (4) $\partial(K\cap U_i)\subseteq\partial K\cup\partial U_i$，故每个 $D_i=K\cap U_i$ 有界且边界零测，因而 Jordan 可测。取提示中的 $g_i$，各自延零到 $U_i$ 外。在各坐标柱中把 (2) 的积分限制到 $c\le t\le d$，得

     $$
     \int_{D_i}g_i\,\mathrm dx\,\mathrm dy\,\mathrm dz=
      \int_c^d\!\mathrm dt\int_{f^{-1}(t)\cap U_i}\frac{g_i}{|\nabla f|}\,\mathrm d\sigma_t .
     $$

     截取后的端面为曲面零体积；离开该柱的 $t$ 取空截面。最后对有限个 $i$ 求和，$\sum_i g_i=1$ 在 $K$ 以及每个相应水平集上成立，因而得到所求的余面积公式。
