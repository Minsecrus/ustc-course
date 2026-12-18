---
title: "2023 年秋季学期数学分析 B3 期末试卷（A 卷）及参考解答"
---

# 2023 年秋季学期数学分析 B3 期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2023-fall-final) / [答案](/math/mathematical-analysis-b3/2023-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2023-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（112 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2023-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2023-fall-final/2023-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2023-fall-final.pdf)

</div>

1. 【30 分】填空题与判断题。

   - (1) 设 $\mathbb R^3$ 上的线性变换 $\mathscr A$ 将任意的向量 $(x,y,z)$ 映为 $(2x-y,y+z,x)$，则它在 $(0,0,0)$ 处的微分将向量 $(2022,2023,2024)$ 映成 ______ 。

     **【解答】** 线性映射在每一点的微分均等于自身，故

     $$
     \mathrm d\mathscr A_0(2022,2023,2024)
     =(2\cdot2022-2023,\ 2023+2024,\ 2022)
     =\boxed{(2021,4047,2022)}.
     $$

   - (2) 设 $3$ 阶实对称方阵 $\bm A$ 的特征值为 $-1,2,3$，当 $x=(x_1,x_2,x_3)$ 取遍 $\mathbb R^3$ 中所有满足 $x_1^2+x_2^2+x_3^2=2024$ 的向量时，函数 $x\bm Ax^{\mathrm T}$ 的最小值为 ______ 。

     **【解答】** 实对称矩阵可正交对角化。对行向量 $x$ 作相应正交坐标变换得 $u$，则

     $$
     x\bm Ax^{\mathrm T}=-u_1^2+2u_2^2+3u_3^2,\qquad
     u_1^2+u_2^2+u_3^2=2024.
     $$

     因此 $x\bm Ax^{\mathrm T}\ge-2024$，在 $u_2=u_3=0$、$u_1=\pm\sqrt{2024}$ 时取等。最小值为 $\boxed{-2024}$。

   - (3) 记 $B_r=\{(x,y)\in\mathbb R^2:(x-3)^2+(y-4)^2<r^2\}$，$r>0$。那么使得

     $$
     \varphi:B_r\to\varphi(B_r),\qquad(x,y)\mapsto(x^2-y^2,2xy)
     $$

     为同胚的正数 $r$ 的上确界是 ______ 。

     **【解答】** 答案为 $\boxed{5}$。将平面视为复平面，映射是 $z\mapsto z^2$，圆心 $c=3+4\mathrm i$ 且 $|c|=5$。当 $r\le5$ 时 $B(c,r)$ 与 $B(-c,r)$ 两开圆盘不交，且不含零，故平方映射在其上单射；其导数处处非零，局部逆拼成像上的连续逆。若 $r>5$，圆盘含原点的某个邻域，因而含一对互为相反数的非零点，平方映射不再单射。

   - (4) $\mathbb R^n$ 中的连通开集一定道路连通。  

     判断正误： ______

     **【解答】** 判断正确。设非空连通开集为 $U$，固定 $x_0\in U$，令 $V$ 为可在 $U$ 内沿折线连接到 $x_0$ 的点集。它非空。任取 $x\in U$，可取球 $B(x,r)\subset U$；球中任意两点可用直线段连接。因此若球与 $V$ 相交，整个球都在 $V$ 内；否则整个球都在 $U\setminus V$ 内。由此 $V$ 与 $U\setminus V$ 均相对开。连通性及 $V\ne\varnothing$ 给出 $V=U$，所以 $U$ 道路连通。

   - (5) 对 $[0,1]$ 上的实值连续函数空间 $C([0,1])$ 赋予 $\sup$ 范数，那么 $[0,1]$ 上次数低于 $2024$ 的实系数多项式全体是它的闭子集。  

     判断正误： ______

     **【解答】** 判断正确。该集合是

     $$
     \operatorname{span}\{1,x,\ldots,x^{2023}\}\subset C([0,1]),
     $$

     其维数为 $2024$。赋范空间中的有限维线性子空间在诱导范数下完备，而度量空间的完备子集闭，故该多项式子空间在 $\sup$ 范数下闭。

   - (6) 设 $D$ 为 $\mathbb R^2$ 的非空有界子集。那么 $\partial D$ 是 $\mathbb R^2$ 的非空紧致子集。  

     判断正误： ______

     **【解答】** 判断正确。

     $$
     \partial D=\overline D\cap\overline{\mathbb R^2\setminus D}
     $$

     为闭集，又包含于有界集 $\overline D$，故紧致。若 $\partial D=\varnothing$，则 $\overline D=\operatorname{int}D$。由
     $\operatorname{int}D\subset D\subset\overline D$，得 $D$ 既开又闭。$\mathbb R^2$ 连通，故非空的 $D$ 只能是 $\mathbb R^2$，这与有界性矛盾。因此 $\partial D$ 非空。

2. 【12 分】设 $\mathbb M(n)$ 是 $n$ 阶实方阵的全体，定义映射 $\phi:\mathbb M(n)\to\mathbb M(n)$ 为 $\phi(A)=AA^{\mathrm T}$。求 $\mathrm d\phi_A(H)$，其中 $A,H\in\mathbb M(n)$。

   **【解答】** 展开得

   $$
   \phi(A+H)-\phi(A)=AH^{\mathrm T}+HA^{\mathrm T}+HH^{\mathrm T}.
   $$

   映射 $H\mapsto AH^{\mathrm T}+HA^{\mathrm T}$ 为线性映射。取 Frobenius 范数，有
   $\|HH^{\mathrm T}\|\le\|H\|^2=o(\|H\|)$，因此

   $$
   \boxed{\mathrm d\phi_A(H)=AH^{\mathrm T}+HA^{\mathrm T} }.
   $$

3. 【12 分】设 $U$ 是 $\mathbb R^n$ 的非空开子集，$\phi:U\to\mathbb R^n$ 为 $C^1$ 映射。设函数 $f:\mathbb R^n\to\mathbb R$ 满足 $f\circ\phi\equiv0$，且 $f^{-1}(0)$ 为 Jordan 零测集。证明：对于任意 $x\in U$，都有 $\operatorname{rank}\mathrm d\phi(x)<n$。

   **【解答】** 反设某个 $x_0\in U$ 满足 $\operatorname{rank}\mathrm d\phi(x_0)=n$。由反函数定理，存在 $x_0$ 的开邻域 $V\subset U$，使 $\phi|_V$ 为到非空开集 $W=\phi(V)$ 的微分同胚。由 $f\circ\phi=0$，有 $W\subset f^{-1}(0)$。非空开集 $W$ 内含一个非退化闭长方体 $Q$，其 Jordan 体积严格为正；但 $Q\subset f^{-1}(0)$ 与后者为 Jordan 零测集矛盾。因此对每个 $x\in U$，$\operatorname{rank}\mathrm d\phi(x)<n$。

4. 【16 分】设 $D$ 是 $\mathbb R^2$ 的非空子集，设 $\delta>0$。请回答如下关于函数 $f:D\to\mathbb R$ 在 $P\in D$ 处的振幅 $\omega_f(P)$ 的两个问题，每问独立评分。

   - (1) （8 分）设存在 $D$ 中两个收敛到 $P$ 的点列 $\{P_n\}$ 与 $\{Q_n\}$，使得对于任意 $n$ 成立

     $$
     |f(P_n)-f(Q_n)|\ge\delta.
     $$

     证明：$\omega_f(P)\ge\delta$。

     **【解答】** 记

     $$
     \Omega(r)=\sup\{|f(X)-f(Y)|:X,Y\in D\cap B(P,r)\},
     \qquad \omega_f(P)=\inf_{r>0}\Omega(r).
     $$

     对每个 $r>0$，由 $P_n,Q_n\to P$，当 $n$ 充分大时两点都属于该球，故 $\Omega(r)\ge|f(P_n)-f(Q_n)|\ge\delta$。对 $r>0$ 取下确界即得 $\omega_f(P)\ge\delta$，也涵盖振幅无穷的情况。

   - (2) （8 分）设 $\omega_f(P)\ge\delta$。证明：存在 $D$ 中两个收敛到 $P$ 的点列 $\{P_n\}$ 与 $\{Q_n\}$，使得 $\liminf_{n\to\infty}|f(P_n)-f(Q_n)|\ge\delta$。

     **【解答】** **原卷手写提示**（写在第 (1) 问下方，以箭头指向本问）：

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

5. 【12 分】设 $D=[0,1]\times[0,1]$，定义 $D$ 上的函数 $f(x,y)$ 为

   $$
   f(x,y)=\begin{cases}1&\text{如果 }x+y\in\mathbb Q;\\0&\text{否则}.\end{cases}
   $$

   判断 $f$ 是否为 $D$ 上的黎曼可积函数，并说明理由。

   **【解答】** $f$ 不是 $D$ 上的黎曼可积函数。在任意非退化分割子矩形内固定一个纵坐标，让横坐标遍历其中的一个非空开区间，则 $x+y$ 遍历一个区间，既有有理值又有无理值。因此每个这样的子矩形上 $\sup f=1$、$\inf f=0$。任一矩形分割的 Darboux 上和恒为 $1$、下和恒为 $0$，故 $f$ 不是黎曼可积函数。

6. 【18 分】设 $C^1$ 函数 $f:\mathbb R^3\to\mathbb R$ 的像集合包含长度大于零的开区间 $(a,b)$，并且对于任意 $P\in f^{-1}(a,b)$ 都有

   $$
   \nabla f(P)=\left(\frac{\partial f}{\partial x},\frac{\partial f}{\partial y},\frac{\partial f}{\partial z}\right)(P)\ne0.
   $$

   如下四小问独立评分，解答时可用前面小问结论。

   - (1) （5 分）任取 $t_0\in(a,b)$，任取 $P_0=(x_0,y_0,z_0)\in f^{-1}(t_0)$，设 $\nabla f(P_0)$ 的第三个分量 $\dfrac{\partial f}{\partial z}(P_0)\ne0$。证明：存在充分小的正数 $\delta$，存在 $\mathbb R^2$ 中以 $(x_0,y_0)$ 为心的小开圆盘 $V_0$，存在 $P_0\in\mathbb R^3$ 的 Jordan 可测开邻域 $U_0$ 以及 $C^1$ 参数变换

     $$
     \Phi_0:V_0\times(t_0-\delta,t_0+\delta)\to U_0,\quad(x,y,t)\mapsto(x,y,\varphi_0(x,y,t)),
     $$

     使得 $f(x,y,\varphi_0(x,y,t))=t$；并求 $\Phi_0$ 的 Jacobi 行列式。

     **提示：**若 $f(P_0)$（原文如此，应为 $\nabla f(P_0)$）的第一或者第二个分量不等于零，那么成立类似结论。

     **【解答】** 令 $G(x,y,z)=(x,y,f(x,y,z))$。在 $P_0$ 处 $\det DG=f_z\ne0$，由逆函数定理存在开邻域间的 $C^1$ 逆。在其像内取闭包仍含于该像的细圆柱 $V_0\times(t_0-\delta,t_0+\delta)$，使其包含 $G(P_0)$。记逆在圆柱上的限制为 $\Phi_0=(x,y,\varphi_0(x,y,t))$，其开像为 $U_0$。则 $f\circ\Phi_0=t$，

     $$
     \det D\Phi_0=\frac{\partial\varphi_0}{\partial t}=\frac1{f_z\circ\Phi_0}.
     $$

     圆柱闭包紧含于逆图定义域，逆在其邻域局部 Lipschitz；用有限张 Lipschitz 块覆盖分片光滑的圆柱边界，其像为零测集。紧闭包与同胚性给出 $\partial U_0=\Phi_0(\partial\text{圆柱})$（取上述邻域中的延拓），故 $U_0$ 有界且 Jordan 可测。

   - (2) （5 分）设 $g$ 是 $U_0$ 上的有界实值连续函数，用重积分换元公式证明

     $$
     \int_{U_0}g\,\mathrm{d} x\mathrm dy\mathrm dz=\int_{t_0-\delta}^{t_0+\delta}\mathrm dt\int_{f^{-1}(t)\cap U_0}\frac g{|\nabla f|}\,\mathrm{d}\sigma_t,
     $$

     这里 $|\cdot|$ 为欧氏范数，$\mathrm d\sigma_t$ 是二维 $C^1$ 曲面 $f^{-1}(t)$ 上的面积元。

     **【解答】** 固定 $t$ 的截面是图 $z=\varphi_0(x,y,t)$。在图上 $\varphi_x=-f_x/f_z$、$\varphi_y=-f_y/f_z$，故

     $$
     \mathrm d\sigma_t=\sqrt{1+\varphi_x^2+\varphi_y^2}\,\mathrm dx\,\mathrm dy
      =\frac{|\nabla f|}{|f_z|}\,\mathrm dx\,\mathrm dy.
     $$

     在圆柱中作体积分换元，体积元为 $|f_z\circ\Phi_0|^{-1}\mathrm dx\,\mathrm dy\,\mathrm dt$。按 $t$ 分层，以上图面积元即给出题中的等式。有界连续被积函数在内部连续；边界零测，故这些积分有定义。

   - (3) （3 分）设长度大于零的有界闭区间 $[c,d]\subset(a,b)$，且 $f^{-1}([c,d])$ 是 $\mathbb R^3$ 中的紧致 Jordan 可测集。证明存在有限个点 $P_1,\ldots,P_n\in f^{-1}([c,d])$，使得由 (1) 得到的 $P_1$ 的可测开邻域 $U_1$，$\ldots$，$P_n$ 的可测开邻域 $U_n$ 构成 $f^{-1}([c,d])$ 的开覆盖。

     **【解答】** 令 $K=f^{-1}([c,d])$。各点均有至少一个非零偏导，必要时调换坐标，按 (1) 取得可测坐标邻域。它们覆盖紧集 $K$，取有限子覆盖 $U_1,\ldots,U_n$。

   - (4) （5 分）证明：$D_1:=f^{-1}([c,d])\cap U_1$，$\ldots$，$D_n:=f^{-1}([c,d])\cap U_n$ 都是 Jordan 可测集，并且成立余面积公式：

     $$
     \int_{f^{-1}([c,d])}\mathrm dx\mathrm dy\mathrm dz=\int_c^d\mathrm dt\int_{f^{-1}(t)}\frac{\mathrm d\sigma_t}{|\nabla f|}.
     $$

     **提示：**存在 $U_i$ 上连续紧支集函数 $g_i\ge0$，使得在 $f^{-1}([c,d])$ 上成立 $\sum_{i=1}^n g_i\equiv1$。

     **【解答】** $\partial(K\cap U_i)\subseteq\partial K\cup\partial U_i$，故每个 $D_i=K\cap U_i$ 有界且边界零测，因而 Jordan 可测。取提示中的 $g_i$，各自延零到 $U_i$ 外。在各坐标柱中把 (2) 的积分限制到 $c\le t\le d$，得

     $$
     \int_{D_i}g_i\,\mathrm dx\,\mathrm dy\,\mathrm dz=
      \int_c^d\!\mathrm dt\int_{f^{-1}(t)\cap U_i}\frac{g_i}{|\nabla f|}\,\mathrm d\sigma_t .
     $$

     截取后的端面为曲面零体积；离开该柱的 $t$ 取空截面。最后对有限个 $i$ 求和，$\sum_i g_i=1$ 在 $K$ 以及每个相应水平集上成立，因而得到所求的余面积公式。
