---
title: "2016 年秋季学期数学分析 B3 期末试卷（B 卷）参考解答"
---

# 2016 年秋季学期数学分析 B3 期末试卷（B 卷）参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2016-fall-final-b) / **答案** / [试题+答案](/math/mathematical-analysis-b3/2016-fall-final-b-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2016-fall-final-b-answers.pdf) · [⬇️ 下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2016-fall-final-b-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2016-fall-final-b/2016-fall-final-b.tex) · [🗂️ 原合集（第 6-9 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/mathematical-analysis-b3-2016-fall-final-ab.pdf)

</div>

注意：$\mathbb Q,\mathbb R$ 与 $\mathbb R^d$ 分别指全体有理数集合、全体实数集合与 $d$ 维欧氏空间。除问题一、二之外，其他问题的解答要有完整过程。

1. 1A 对，1B 对，1C 对，1D 错，1E 错。每问三分。

2. $A$ 的极限点集与闭包：$[0,1]\times\mathbb R$，内部：$A$，边界：$\{0,1\}\times\mathbb R$，可数稠密子集：$A\cap\mathbb Q\times\mathbb Q$。

   $B$ 的极限点集合、闭包与边界：$\mathbb R^2$，内部为空集，可数稠密子集：$\mathbb Q\times\sqrt2\,\mathbb Q^\star$，这里 $\mathbb Q^\star=\mathbb Q\setminus\{0\}$。

   每问两分。

3. $(-2,0)$。答案对，给四分。说明理由四分，有漏洞至少扣两分。

   **补充证明：**令 $u=x+1$。$u=0$ 时各项均为零，绝对收敛。$u\ne0$ 时绝对值相邻项之比为 $|u|\bigl(n/(n+1)\bigr)^{1/2}$，极限为 $|u|$。所以 $0<|u|<1$ 时绝对收敛；$|u|>1$ 时通项不趋于零。$|u|=1$ 时绝对值级数为 $\sum n^{-1/2}$，发散。故绝对收敛集合为 $(-2,0)$。

4. 证明类似于课程讲义的定理 3.5.1，但是这道题不是该定理的直接推论。

   评分标准：完美解答给满分十分；论理有小的漏洞扣三分；有大的漏洞扣六分；一开始就有严重的逻辑错误而导致整个推理链条断裂得零分。

   **补充证明：**Dirichlet 核 $D_N(y)=\sum_{k=-N}^Ne^{\mathrm iky}$ 为偶函数且 $(2\pi)^{-1}\int_{-\pi}^{\pi}D_N=1$。令

   $$
   h(y)=\frac{f(a-y)+f(a+y)-2f(a)}{2\sin(y/2)},\quad0<y\le\pi.
   $$

   在 $a$ 附近的 Taylor 展开给出分子 $f''(a)y^2+o(y^2)$，故 $h(y)\to0$。补 $h(0)=0$ 后，$h$ 在 $[0,\pi]$ 连续。利用核的偶性，

   $$
   (S_Nf)(a)-f(a)=\frac1\pi\int_0^\pi h(y)\sin\left(\left(N+\tfrac12\right)y\right)\,\mathrm{d} y.
   $$

   由 Riemann--Lebesgue 引理右侧趋于零。具体可用阶梯函数在 $L^1$ 中逼近 $h$，每段正弦积分是 $O\bigl((N+1/2)^{-1}\bigr)$，误差由 $L^1$ 范数控制。这也说明半整数频率无妨。

5. 这是一道作业题的变形。评分标准：完美解答给满分十分；论理有小的漏洞扣三分；有大的漏洞扣六分；一开始就有严重的逻辑错误而导致整个推理链条断裂得零分。

   **补充证明：**定义光滑多项式映射 $F(A)=A^{2017}$，其导数为

   $$
   DF_A(H)=\sum_{j=0}^{2016}A^jHA^{2016-j}.
   $$

   所以 $DF_I(H)=2017H$ 可逆。由反函数定理，存在单位阵邻域 $U,V$，使 $F:U\to V$ 为微分同胚。每个 $M\in V$ 都有唯一 $A\in U$ 满足 $A^{2017}=M$，正是所求局部存在性和唯一性。

6. 这几乎是一道作业题。用隐函数定理证明 $M$ 为 $C^\infty$ 曲面给两分，写出 $M$ 可以表示成定义在 $\mathbb R^{n-1}$ 上的 $C^\infty$ 函数 $f(x_2,\cdots,x_n)=n-(x_2^2+\cdots+x_n^2)$（原文如此，应为 $n-(x_2^2+\cdots+x_n^n)$）的图像给两分。由后者同时得出 $M$ 为 $C^\infty$ 曲面者直接给四分。写出切空间为满足方程

   $$
   \langle x-(1,1,\cdots,1),(1,2,\cdots,n)\rangle=x_1+\cdots+x_n-\frac{n(n+1)}2=0
   $$

   （原文如此，应为 $x_1+2x_2+\cdots+nx_n-\frac{n(n+1)}2=0$）的超平面给两分。

   **补充证明：**令 $G(x)=x_1+\sum_{j=2}^nx_j^j-n$。因 $\partial_1G=1$，零是正则值，所以 $M$ 为 $(n-1)$ 维 $C^\infty$ 曲面。其全局图像为

   $$
   x_1=n-\sum_{j=2}^nx_j^j,\qquad(x_2,\ldots,x_n)\in\mathbb R^{n-1}.
   $$

   图像参数映射的后 $(n-1)$ 行为单位阵，秩为 $n-1$，与曲面维数一致。$p=(1,\ldots,1)$ 处 $\nabla G(p)=(1,2,\ldots,n)$，因此

   $$
   T_pM=\{h:\ h_1+2h_2+\cdots+nh_n=0\}.
   $$

   仿射切平面为 $p+T_pM$。

   这是一道作业题。评分标准：完美解答给满分六分；仅有小的漏洞扣1分；有大的漏洞扣3分；一开始就有严重的逻辑错误而导致整个推理链条断裂得零分。

   **补充证明：**连续紧支集函数及 $x\mapsto f(x/t)$ 均绝对可积。取包含各自支集的有界区域，使用换元 $y=x/t$（$x=ty$），其 Jacobi 行列式绝对值为 $t^n$，得到

   $$
   \int_{\mathbb R^n}f(x/t)\,\mathrm{d} x=t^n\int_{\mathbb R^n}f(y)\,\mathrm{d} y.
   $$

7. 这是课程讲义的定理 6.2.4 的特例，但是要求学生从原始定义出发重新证明。

   评分标准：完美解答给满分；仅有小的漏洞扣2分；有大的漏洞扣5分；一开始就有严重的逻辑错误而导致整个推理链条断裂得零分。对于引用定理 6.2.4 证明的学生给3分。

   **补充证明：**设 $D=[0,1]^2$。$f$ 在紧集 $D$ 上连续，因而有界且一致连续。给定 $\varepsilon>0$，取 $\delta>0$ 使 $P,Q\in D$ 且 $|P-Q|<\delta$ 时 $|f(P)-f(Q)|<\varepsilon/2$。以边长 $1/m$ 的正方格分割 $D$，其中 $\sqrt2/m<\delta$。每个闭小方格 $C$ 上最大值与最小值之差至多 $\varepsilon/2$，所以

   $$
   U(f,\mathcal P)-L(f,\mathcal P)=\sum_C\bigl(\sup_Cf-\inf_Cf\bigr)|C|\le(\varepsilon/2)|D|<\varepsilon.
   $$

   按 Darboux 上下和判据，$f$ 在 $D$ 上黎曼可积。

- **问题八$^*$** 评分标准：第一问五分，第二问十分。第一（二）问完美解答给满分，仅有小的漏洞扣1（2）分；有大的漏洞扣3（5）分；一开始就有严重的逻辑错误而导致整个推理链条断裂得零分。各问的参考解答如下。

  记 $t_0=\sup\{t:\ tx+(1-t)y\in\operatorname{Int}(F)\}$。那么由于 $x\in\operatorname{Int}(F)$，则 $t_0>0$；由于 $y\in F^c$（开集），得 $0<t_0<1$。那么由 $t_0$ 的定义知 $t_0x+(1-t_0)y$ 必定属于 $\partial F$。

  **补充证明：**写 $\gamma(t)=(1-t)x+ty$，$0\le t\le1$。集合 $E=\gamma^{-1}(F)$ 是 $[0,1]$ 的非空闭子集，包含 $0$。由 $F^c$ 为开集且 $\gamma(1)=y\in F^c$，点 $1$ 的一个相对邻域与 $E$ 不相交。取 $t_0=\max E<1$，则 $\gamma(t_0)\in F$，且右侧任意近的 $\gamma(t)$ 都在 $F^c$ 中。由连续性，$\gamma(t_0)\in\partial F$。

  由于 $F^c$ 为非空开集，那么 $F^c$ 包含以 $y\in F^c$ 为心，以某个 $r>0$ 为半径的闭球 $B$。从 $x$ 出发恰有两条射线与 $B$ 分别相切于 $z_1,z_2$。任给圆周 $\partial B$ 上 $z_1$ 与 $z_2$ 之间的劣弧 $\overset{\frown}{z_1z_2}$ 上的一点 $z$，由 8B（原文如此，应为 8A），线段 $\overline{xz}$ 与 $\partial F$ 相交，并且由几何直观得这一族线段 $\{\overline{xz}:z\in\overset{\frown}{z_1z_2}\}$ 除了在端点 $x$ 之外两两不交，从而我们得到从集合 $\overset{\frown}{z_1z_2}$ 到 $\partial F$ 的单射。由于劣弧与区间 $[0,1]$ 同胚，劣弧为不可数集合，从而 $\partial F$ 也不可数。
