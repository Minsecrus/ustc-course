---
title: "2016 年秋季学期数学分析 B3 期末试卷（B 卷）及参考解答"
---

# 2016 年秋季学期数学分析 B3 期末试卷（B 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2016-fall-final-b) / [答案](/math/mathematical-analysis-b3/2016-fall-final-b-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2016-fall-final-b-with-answers.pdf) · [⬇️ 下载 PDF（111 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2016-fall-final-b-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2016-fall-final-b/2016-fall-final-b.tex) · [🗂️ 原合集（第 6-9 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/mathematical-analysis-b3-2016-fall-final-ab.pdf)

</div>

注意：$\mathbb Q,\mathbb R$ 与 $\mathbb R^d$ 分别指全体有理数集合、全体实数集合与 $d$ 维欧氏空间。除问题一、二之外，其他问题的解答要有完整过程。

1. （15分）判断如下命题的正误，答案直接写在试卷上，不要写出解答过程。

   **1A**  ______  一个有理数 Cauchy 列一定有界。

   **1B**  ______  设 $\mathbb R$ 上的实值函数 $f$ 在点 $x_0$ 处连续。那么对于任意 $\epsilon>0$，存在 $\delta>0$，使得对任意实数 $x$，只要 $|x-x_0|<\delta$，就有 $|f(x)-f(x_0)|<\epsilon$。

   **1C**  ______  设 $D$ 是 $\mathbb R$ 的可数无限子集。那么存在一个单调增函数 $g:\mathbb R\to\mathbb R$，它的不连续点集合恰好是 $D$。

   **1D**  ______  设 $h$ 是定义在闭区间 $[0,1]$ 上的黎曼可积函数。那么 $h$ 的不连续点集合一定是有限集合。

   **1E**  ______  闭区间 $[0,1]$ 上一致有界的连续实值函数列一定有一致收敛子列。

   **【解答】** 1A 对，1B 对，1C 对，1D 错，1E 错。每问三分。

2. （20分）分别写出欧氏平面 $\mathbb R^2$ 的子集 $A$ 和 $B$ 的极限点集合、内部、闭包、边界和一个可数稠密子集，不要解答过程，这里

   $$
   A=(0,1)\times\mathbb R=\{(x,y)\in\mathbb R^2:\ 0<x<1\},
   $$

   $$
   B=\mathbb Q\times(\mathbb R\setminus\mathbb Q)=\{(x,y)\in\mathbb R^2:\ x\in\mathbb Q,\ y\notin\mathbb Q\}.
   $$

   **【解答】** $A$ 的极限点集与闭包：$[0,1]\times\mathbb R$，内部：$A$，边界：$\{0,1\}\times\mathbb R$，可数稠密子集：$A\cap\mathbb Q\times\mathbb Q$。

   $B$ 的极限点集合、闭包与边界：$\mathbb R^2$，内部为空集，可数稠密子集：$\mathbb Q\times\sqrt2\,\mathbb Q^\star$，这里 $\mathbb Q^\star=\mathbb Q\setminus\{0\}$。

   每问两分。

3. （8分）写出使得幂级数 $\displaystyle\sum_{n=1}^{\infty}\frac{(x+1)^n}{\sqrt n}$ 绝对收敛的所有实数构成的集合，并说明理由。

   **【解答】** $(-2,0)$。答案对，给四分。说明理由四分，有漏洞至少扣两分。

   **补充证明：**令 $u=x+1$。$u=0$ 时各项均为零，绝对收敛。$u\ne0$ 时绝对值相邻项之比为 $|u|\bigl(n/(n+1)\bigr)^{1/2}$，极限为 $|u|$。所以 $0<|u|<1$ 时绝对收敛；$|u|>1$ 时通项不趋于零。$|u|=1$ 时绝对值级数为 $\sum n^{-1/2}$，发散。故绝对收敛集合为 $(-2,0)$。

4. （10分）设 $f$ 为 $\mathbb R$ 上连续实值函数，它的周期为 $2\pi$，并且 $f$ 在 $a\in[0,2\pi]$ 处二阶连续可微。证明 $\lim_{N\to\infty}(S_Nf)(a)=f(a)$，其中

   $$
   (S_Nf)(x):=\frac1{2\pi}\int_{-\pi}^{\pi}f(x-y)\frac{\sin\left(N+\frac12\right)y}{\sin\frac y2}\,\mathrm{d} y.
   $$

   **【解答】** 证明类似于课程讲义的定理 3.5.1，但是这道题不是该定理的直接推论。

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

5. （10分）将 $n$ 阶实方阵全体等同于欧氏空间 $\mathbb R^{n\times n}=\mathbb R^{n^2}$。证明：对每个与 $n$ 阶单位矩阵 $I_n$ 很靠近的 $n$ 阶实方阵 $M$，都存在 2017 次方根 $A$（方程 $A^{2017}=M$ 的解）；并且若 $A$ 与 $I_n$ 很靠近，那么方程 $A^{2017}=M$ 的解是唯一的。

   **【解答】** 这是一道作业题的变形。评分标准：完美解答给满分十分；论理有小的漏洞扣三分；有大的漏洞扣六分；一开始就有严重的逻辑错误而导致整个推理链条断裂得零分。

   **补充证明：**定义光滑多项式映射 $F(A)=A^{2017}$，其导数为

   $$
   DF_A(H)=\sum_{j=0}^{2016}A^jHA^{2016-j}.
   $$

   所以 $DF_I(H)=2017H$ 可逆。由反函数定理，存在单位阵邻域 $U,V$，使 $F:U\to V$ 为微分同胚。每个 $M\in V$ 都有唯一 $A\in U$ 满足 $A^{2017}=M$，正是所求局部存在性和唯一性。

6. **6A**（6分）证明 $n\ge2$ 维欧氏空间 $\mathbb R^n$ 的子集

   $$
   M=\{x=(x_1,\cdots,x_n)\in\mathbb R^n:\ x_1+x_2^2+\cdots+x_n^n=n\}
   $$

   是 $(n-1)$ 维 $C^\infty$ 曲面，具体写出 $M$ 的函数图像表示，并求 $M$ 在点 $(\underbrace{1,1,\cdots,1}_n)$ 处的切空间。

   **【解答】** 这几乎是一道作业题。用隐函数定理证明 $M$ 为 $C^\infty$ 曲面给两分，写出 $M$ 可以表示成定义在 $\mathbb R^{n-1}$ 上的 $C^\infty$ 函数 $f(x_2,\cdots,x_n)=n-(x_2^2+\cdots+x_n^2)$（原文如此，应为 $n-(x_2^2+\cdots+x_n^n)$）的图像给两分。由后者同时得出 $M$ 为 $C^\infty$ 曲面者直接给四分。写出切空间为满足方程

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

   **6B**（6分）设 $f$ 为 $\mathbb R^n$ 上具有紧致支集的实值连续函数。证明：对于任意 $t>0$ 成立

   $$
   \int_{\mathbb R^n}f(x/t)\,\mathrm{d} x=t^n\int_{\mathbb R^n}f(x)\,\mathrm{d} x,
   $$

   其中 $x/t=(x_1/t,\cdots,x_n/t)$。

   **【解答】** 这是一道作业题。评分标准：完美解答给满分六分；仅有小的漏洞扣1分；有大的漏洞扣3分；一开始就有严重的逻辑错误而导致整个推理链条断裂得零分。

   **补充证明：**连续紧支集函数及 $x\mapsto f(x/t)$ 均绝对可积。取包含各自支集的有界区域，使用换元 $y=x/t$（$x=ty$），其 Jacobi 行列式绝对值为 $t^n$，得到

   $$
   \int_{\mathbb R^n}f(x/t)\,\mathrm{d} x=t^n\int_{\mathbb R^n}f(y)\,\mathrm{d} y.
   $$

7. （10分）设 $f$ 是正方形 $[0,1]\times[0,1]=\{(x,y)\in\mathbb R^2:\ 0\le x,y\le1\}$ 上实值连续函数。从定义出发证明 $f$ 在 $[0,1]\times[0,1]$ 上黎曼可积。

   **【解答】** 这是课程讲义的定理 6.2.4 的特例，但是要求学生从原始定义出发重新证明。

   评分标准：完美解答给满分；仅有小的漏洞扣2分；有大的漏洞扣5分；一开始就有严重的逻辑错误而导致整个推理链条断裂得零分。对于引用定理 6.2.4 证明的学生给3分。

   **补充证明：**设 $D=[0,1]^2$。$f$ 在紧集 $D$ 上连续，因而有界且一致连续。给定 $\varepsilon>0$，取 $\delta>0$ 使 $P,Q\in D$ 且 $|P-Q|<\delta$ 时 $|f(P)-f(Q)|<\varepsilon/2$。以边长 $1/m$ 的正方格分割 $D$，其中 $\sqrt2/m<\delta$。每个闭小方格 $C$ 上最大值与最小值之差至多 $\varepsilon/2$，所以

   $$
   U(f,\mathcal P)-L(f,\mathcal P)=\sum_C\bigl(\sup_Cf-\inf_Cf\bigr)|C|\le(\varepsilon/2)|D|<\varepsilon.
   $$

   按 Darboux 上下和判据，$f$ 在 $D$ 上黎曼可积。

- **问题八$^*$** 设 $F$ 是 $\mathbb R^2$ 的闭子集，并且 $F$ 的内部 $\operatorname{Int}(F)$ 与 $F$ 的余集 $F^c:=\mathbb R^2\setminus F$ 都非空。

  **【解答】** 评分标准：第一问五分，第二问十分。第一（二）问完美解答给满分，仅有小的漏洞扣1（2）分；有大的漏洞扣3（5）分；一开始就有严重的逻辑错误而导致整个推理链条断裂得零分。各问的参考解答如下。

  **8A**（5分）证明：任取 $x\in\operatorname{Int}(F)$，任取 $y\in F^c$，证明从 $x$ 到 $y$ 的线段

  $$
  \overline{xy}:=\{tx+(1-t)y\mid t\in[0,1]\}
  $$

  上必定含有 $F$ 的边界点。

  **【解答】** 记 $t_0=\sup\{t:\ tx+(1-t)y\in\operatorname{Int}(F)\}$。那么由于 $x\in\operatorname{Int}(F)$，则 $t_0>0$；由于 $y\in F^c$（开集），得 $0<t_0<1$。那么由 $t_0$ 的定义知 $t_0x+(1-t_0)y$ 必定属于 $\partial F$。

  **补充证明：**写 $\gamma(t)=(1-t)x+ty$，$0\le t\le1$。集合 $E=\gamma^{-1}(F)$ 是 $[0,1]$ 的非空闭子集，包含 $0$。由 $F^c$ 为开集且 $\gamma(1)=y\in F^c$，点 $1$ 的一个相对邻域与 $E$ 不相交。取 $t_0=\max E<1$，则 $\gamma(t_0)\in F$，且右侧任意近的 $\gamma(t)$ 都在 $F^c$ 中。由连续性，$\gamma(t_0)\in\partial F$。

  **8B**（10分）证明：$F$ 的边界集合 $\partial F$ 是不可数集合。

  **提示：**8A 与 8B 独立评分，可以使用 8A 证明 8B。

  **【解答】** 由于 $F^c$ 为非空开集，那么 $F^c$ 包含以 $y\in F^c$ 为心，以某个 $r>0$ 为半径的闭球 $B$。从 $x$ 出发恰有两条射线与 $B$ 分别相切于 $z_1,z_2$。任给圆周 $\partial B$ 上 $z_1$ 与 $z_2$ 之间的劣弧 $\overset{\frown}{z_1z_2}$ 上的一点 $z$，由 8B（原文如此，应为 8A），线段 $\overline{xz}$ 与 $\partial F$ 相交，并且由几何直观得这一族线段 $\{\overline{xz}:z\in\overset{\frown}{z_1z_2}\}$ 除了在端点 $x$ 之外两两不交，从而我们得到从集合 $\overset{\frown}{z_1z_2}$ 到 $\partial F$ 的单射。由于劣弧与区间 $[0,1]$ 同胚，劣弧为不可数集合，从而 $\partial F$ 也不可数。
