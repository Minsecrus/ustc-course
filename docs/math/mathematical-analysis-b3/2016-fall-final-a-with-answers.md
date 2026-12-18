---
title: "2016 年秋季学期数学分析 B3 期末试卷（A 卷）及参考解答"
---

# 2016 年秋季学期数学分析 B3 期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2016-fall-final-a) / [答案](/math/mathematical-analysis-b3/2016-fall-final-a-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2016-fall-final-a-with-answers.pdf) · [⬇️ 下载 PDF（120 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2016-fall-final-a-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2016-fall-final-a/2016-fall-final-a.tex) · [🗂️ 原合集（第 1-4 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/mathematical-analysis-b3-2016-fall-final-ab.pdf)

</div>

注意：$\mathbb Q,\mathbb R$ 与 $\mathbb R^d$ 分别指全体有理数集合、全体实数集合与 $d$ 维欧氏空间。除问题一、二之外，其他问题的解答要有完整过程。

1. （15分）判断如下命题的正误，答案直接写在试卷上，不要写出解答过程。

   **1A**  ______  有理数 Cauchy 列的全体构成可数集合。

   **1B**  ______  设 $\mathbb R$ 上的实值函数 $f$ 在原点 $x=0$ 处存在有限的极限 $A$。那么对于任意 $\epsilon>0$，存在 $\delta>0$，使得对任意实数 $x$，只要 $|x|<\delta$，就有 $|f(x)-A|<\epsilon$。

   **1C**  ______  设 $D$ 是 $\mathbb R$ 的无限子集。那么存在一个单调减函数 $g:\mathbb R\to\mathbb R$，它的不连续点集合恰好是 $D$。

   **1D**  ______  设 $h$ 是定义在开区间 $(0,1)$ 上的一致连续实值函数。那么存在闭区间 $[0,1]$ 上的连续实值函数 $H$，对于任意 $x\in(0,1)$，都有 $h(x)=H(x)$。

   **1E**  ______  设 $G(x)$ 是闭区间 $[0,1]$ 上的 $C^1$ 实值函数。那么存在一列多项式 $P_n(x)$ 具有如下性质：任给 $\epsilon>0$，存在正整数 $N$，任给 $n>N$，任给 $x\in[0,1]$，都有

   $$
   |G(x)-P_n(x)|<\epsilon,\qquad|G'(x)-P_n'(x)|<\epsilon.
   $$

   **【解答】** 1A 错，1B 错，1C 错，1D 对，1E 对。每问三分。

2. （20分）分别写出欧氏平面 $\mathbb R^2$ 的子集 $A$ 和 $B$ 的极限点集合、内部、闭包、边界和一个可数稠密子集，不要解答过程，这里

   $$
   A=(0,1)\times[0,1]=\{(x,y)\in\mathbb R^2:\ 0<x<1,\ 0\le y\le1\},
   $$

   $$
   B=\mathbb R^2\setminus\mathbb Q\times\mathbb Q=\{(x,y)\in\mathbb R^2:\ \text{either}\ \ x\notin\mathbb Q\ \ \text{or}\ \ y\notin\mathbb Q\}.
   $$

   **【解答】** $A$ 的极限点集与闭包：$[0,1]\times[0,1]$，内部：$(0,1)\times(0,1)$，边界：$\{0,1\}\times[0,1]\cup[0,1]\times\{0,1\}$，可数稠密子集：$A\cap\mathbb Q\times\mathbb Q$。

   $B$ 的极限点集合、闭包与边界：$\mathbb R^2$，内部为空集，可数稠密子集：$\mathbb Q\times\sqrt2\,\mathbb Q^\star$，这里 $\mathbb Q^\star=\mathbb Q\setminus\{0\}$。

   每问两分。

3. （8分）写出使得幂级数 $\displaystyle\sum_{n=1}^{\infty}\frac{(x-1)^n}n$ 绝对收敛的所有实数构成的集合，并说明理由。

   **【解答】** $(0,2)$。答案对，给四分。说明理由四分，有漏洞至少扣两分。

   **补充证明：**令 $u=x-1$。$u=0$ 时各项均为零，绝对收敛。$u\ne0$ 时绝对值相邻项之比为 $|u|\cdot\dfrac n{n+1}$，极限为 $|u|$。所以 $0<|u|<1$ 时绝对收敛；$|u|>1$ 时通项不趋于零。$|u|=1$ 时绝对值级数为 $\sum n^{-1}$，发散。故绝对收敛集合为 $(0,2)$。

4. （10分）设 $f$ 为 $\mathbb R$ 上有界实值函数，它的周期为 $2\pi$，并且 $f$ 在闭区间 $[0,2\pi]$ 上黎曼可积且在 $a\in[0,2\pi]$ 处连续。证明 $\lim_{N\to\infty}(\sigma_Nf)(a)=f(a)$，其中

   $$
   (\sigma_Nf)(x):=\frac1{2\pi(N+1)}\int_{-\pi}^{\pi}f(x-y)\left(\frac{\sin\frac{(N+1)y}2}{\sin\frac y2}\right)^2\,\mathrm{d} y.
   $$

   **【解答】** 这是一道作业题。评分标准：完美解答给满分十分；论理有小的漏洞扣三分；有大的漏洞扣六分；一开始就有严重的逻辑错误而导致整个推理链条断裂得零分。

   **补充证明：**设

   $$
   K_N(y)=\frac1{N+1}\left|\sum_{j=0}^Ne^{\mathrm ijy}\right|^2=\frac1{N+1}\left(\frac{\sin((N+1)y/2)}{\sin(y/2)}\right)^2,
   $$

   在零点连续延拓。它非负，展开有限和并积分，利用指数正交性得 $\frac1{2\pi}\int_{-\pi}^{\pi}K_N=1$。故

   $$
   (\sigma_Nf)(a)-f(a)=\frac1{2\pi}\int_{-\pi}^{\pi}(f(a-y)-f(a))K_N(y)\,\mathrm{d} y.
   $$

   设 $|f|\le M$。任给 $\varepsilon>0$，由 $a$ 处连续性选 $\delta>0$，使 $|y|<\delta$ 时差值绝对值小于 $\varepsilon$。近区贡献至多 $\varepsilon$。远区 $\delta\le|y|\le\pi$ 上 $K_N\le[(N+1)\sin^2(\delta/2)]^{-1}$，所以

   $$
   |(\sigma_Nf)(a)-f(a)|\le\varepsilon+\frac{2M}{(N+1)\sin^2(\delta/2)}.
   $$

   先令 $N\to\infty$，再令 $\varepsilon\downarrow0$，即得结论。周期性和题设在 $a$ 的连续性包含端点处的两侧情形。

5. （10分）将 $n$ 阶实方阵全体等同于欧氏空间 $\mathbb R^{n\times n}=\mathbb R^{n^2}$。证明：对每个与 $n$ 阶单位矩阵 $I_n$ 很靠近的 $n$ 阶实方阵 $M$，都存在平方根 $A$（方程 $A^2=M$ 的解）；并且若 $A$ 与 $I_n$ 很靠近，那么方程 $A^2=M$ 的解是唯一的。

   **【解答】** 这是一道作业题。评分标准：完美解答给满分十分；论理有小的漏洞扣三分；有大的漏洞扣六分；一开始就有严重的逻辑错误而导致整个推理链条断裂得零分。

   **补充证明：**在 $\mathbb R^{n^2}$ 上定义 $F(A)=A^2$。此映射光滑，展开 $(A+H)^2$ 得 $DF_A(H)=AH+HA$，故 $DF_I(H)=2H$ 可逆。反函数定理给出 $I$ 的开邻域 $U,V$，使 $F:U\to V$ 为微分同胚。因此每个 $M\in V$ 都存在唯一 $A\in U$ 使 $A^2=M$。这同时证明邻近单位阵的矩阵有平方根，以及根限定在单位阵邻域时的唯一性。

6. **6A**（6分）证明 $n\ge2$ 维欧氏空间 $\mathbb R^n$ 的子集

   $$
   M=\{x=(x_1,\cdots,x_n)\in\mathbb R^n:\ x_1x_2\cdots x_n=1\}
   $$

   是 $(n-1)$ 维 $C^\infty$ 曲面，具体写出 $M$ 的函数图像表示，并求 $M$ 在点 $(\underbrace{1,1,\cdots,1}_n)$ 处的切空间。

   **【解答】** 这几乎是一道作业题。用隐函数定理证明 $M$ 为 $C^\infty$ 曲面给两分，写出 $M$ 可以表示成定义在 $\mathbb R^{n-1}$ 的开集

   $$
   \{(x_1,\cdots,x_{n-1})\in\mathbb R^{n-1}:\ x_1x_2\cdots x_{n-1}\ne0\}
   $$

   上的 $C^\infty$ 函数 $f(x_1,\cdots,x_{n-1})=\dfrac1{x_1x_2\cdots x_{n-1} }$ 的图像给两分。由后者同时得出 $M$ 为 $C^\infty$ 曲面者直接给四分。写出切空间为满足方程

   $$
   \langle x-(1,1,\cdots,1),(1,1,\cdots,1)\rangle=x_1+\cdots+x_n-n=0
   $$

   的超平面给两分。

   **补充证明：**令 $G(x)=\prod_{i=1}^nx_i-1$。在 $M=G^{-1}(0)$ 上每个坐标非零，且 $\partial_iG=\prod_{j\ne i}x_j=1/x_i\ne0$，所以 $0$ 是正则值，$M$ 是 $(n-1)$ 维 $C^\infty$ 曲面。具体图像可取

   $$
   x_n=\frac1{x_1\cdots x_{n-1} },\qquad(x_1,\ldots,x_{n-1})\in U=\{x_1\cdots x_{n-1}\ne0\}.
   $$

   $U$ 开，图像函数光滑，参数映射含 $(n-1)$ 阶单位子矩阵，秩为 $n-1$；投影为其连续逆。此图像恰为全部 $M$。在 $p=(1,\ldots,1)$ 处，$DG_p(h)=\sum_ih_i$，故

   $$
   T_pM=\Bigl\{h:\sum_ih_i=0\Bigr\}.
   $$

   对应仿射切平面为 $p+T_pM=\{x:\sum_ix_i=n\}$。

   **6B**（6分）设 $f$ 为 $\mathbb R^n$ 上具有紧致支集的实值连续函数。证明：对于任意 $t>0$ 成立

   $$
   \int_{\mathbb R^n}f(tx)\,\mathrm{d} x=t^{-n}\int_{\mathbb R^n}f(x)\,\mathrm{d} x,
   $$

   其中 $tx=(tx_1,\cdots,tx_n)$。

   **【解答】** 这是一道作业题。评分标准：完美解答给满分六分；仅有小的漏洞扣1分；有大的漏洞扣3分；一开始就有严重的逻辑错误而导致整个推理链条断裂得零分。

   **补充证明：**连续紧支集函数及 $x\mapsto f(tx)$ 均绝对可积。取包含各自支集的有界区域，使用换元 $y=tx$，其 Jacobi 行列式绝对值为 $t^n$，得到

   $$
   \int_{\mathbb R^n}f(tx)\,\mathrm{d} x=t^{-n}\int_{\mathbb R^n}f(y)\,\mathrm{d} y.
   $$

7. **（10分）请在 7A 与 7B 中仅选一道进行解答。如果都作答，则根据 7A 判分。**

   **【解答】** 对于 7A 与 7B 两道题都解答的学生，选 7A 进行判分。

   **7A**（10分）设 $f$ 是定义在闭区间 $[0,1]$ 上黎曼可积的有界实值函数。证明 $f$ 的函数图像

   $$
   G(f):=\{(x,f(x))\in\mathbb R^2:\ x\in[0,1]\}
   $$

   在 $\mathbb R^2$ 中的 Jordan 测度等于零。

   **【解答】** 由 $f$ 黎曼可积，任给 $\epsilon>0$，存在 $[0,1]$ 的分割 $\pi$，使得 $\overline S_\pi(f)-\underline S_\pi(f)<\epsilon$（4分）。利用 $\overline S_\pi(f)$，$\underline S_\pi(f)$ 构造出有限个边平行于坐标轴的矩形，它们覆盖 $G(f)$，两两不重叠，并且它们的面积之和恰好等于 $\overline S_\pi(f)-\underline S_\pi(f)$（6分）。

   评分标准：完美解答给满分；仅有小的漏洞扣2分；有大的漏洞扣5分；一开始就有严重的逻辑错误而导致整个推理链条断裂得零分。

   **7B**（10分）判断欧氏平面 $\mathbb R^2$ 的子集 $B=\mathbb R^2\setminus\mathbb Q\times\mathbb Q$ 是否连通并说明理由。

   **【解答】** $B$ 道路连通，从而连通。判断正确得四分。证明占六分。

   证明如下：任取 $B$ 中两个不同的点 $(x_1,y_1)$ 与 $(x_2,y_2)$。只需说明 $B$ 中存在连接它们的折线。事实上，可以不妨设 $x_1\notin\mathbb Q$。如果 $y_2\notin\mathbb Q$，那么从 $(x_1,y_1)$ 到 $(x_1,y_2)$ 的水平线段与从 $(x_1,y_2)$ 到 $(x_2,y_2)$ 的铅直线段（原文如此，应为铅直线段与水平线段）都含于 $B$。如果 $y_2\in\mathbb Q$，那么 $x_2\notin\mathbb Q$。取 $y_3\notin\mathbb Q$，那么从 $(x_1,y_1)$ 到 $(x_1,y_3)$ 的铅直线段，从 $(x_1,y_3)$ 到 $(x_2,y_3)$ 的水平线段，与从 $(x_2,y_3)$ 到 $(x_2,y_2)$ 的铅直线段都含于 $B$。

   证明评分标准：完美解答给满分六分；仅有小的漏洞扣1分；有大的漏洞扣3分；一开始就有严重的逻辑错误而导致整个推理链条断裂得零分。

- **问题八$^*$** 设 $f:\mathbb R^n\to\mathbb R^n$ 为 $C^1$ 映射。对于给定实数 $t$，定义映射

  $$
  \Phi_t:\mathbb R^n\to\mathbb R^n,\qquad\Phi_t(x)=x-t\,f(x).
  $$

  **【解答】** 评分标准：每问五分，一共三问。完美解答给满分五分；仅有小的漏洞扣1分；有大的漏洞扣3分；一开始就有严重的逻辑错误而导致整个推理链条断裂得零分。各问的参考解答如下。

  **8A**（5分）证明：对于任意紧致子集 $K\subset\mathbb R^n$，当 $|t|$ 充分小时，$\Phi_t:K\to\mathbb R^n$ 为单射。

  **【解答】** 取 $R>0$ 充分使得 $B_R=\{x\in\mathbb R^n:|x|\le R\}$ 包含 $K$，记 $c=\sup_{x\in B_R}\|df(x)\|$。当 $|t|$ 充分小时，$|t|c<1/2$。那么任给 $x,y\in K\subset B_R$，由拟微分中值定理，成立 $|tf(x)-tf(y)|\le|x-y|/2$。从而 $|\Phi_t(x)-\Phi_t(y)|\ge|x-y|-|tf(x)-tf(y)|\ge|x-y|/2$，即证 $\Phi_t:K\to\mathbb R^n$ 为单射。

  以下还假设 $f$ 满足如下条件：

  - $\langle f(x),x\rangle=0$，其中 $\langle\cdot,\cdot\rangle$ 为 $\mathbb R^n$ 上的欧氏内积；
  - $|f(x)|=|x|$ if $|x|=1$，其中 $|x|$ 为 $x\in\mathbb R^n$ 的欧氏范数，即 $|x|=\sqrt{\langle x,x\rangle}$；
  - $f(rx)=r\,f(x)$ for all $x\in\mathbb R^n$ and $r\ge0$。

  对于 $r>0$，用 $S(r)=\{x\in\mathbb R^n:|x|=r\}$ 表示 $\mathbb R^n$ 中以原点为心，以 $r$ 为半径的球面。

  **8B**（5分）证明：对于任意 $r>0$，当 $|t|$ 充分小时，$\Phi_t$ 是从 $S(r)$ 到 $S\bigl(r\sqrt{1+t^2}\bigr)$ 的满射。

  **【解答】** 由 $\Phi_t$ 的齐次性，只需证明 $r=1$ 的情形。另外，由 $f$ 满足的三个补充条件得知 $|\Phi_t(x)|=\sqrt{1+t^2}|x|$，从而 $\Phi_t$ 将 $S(r)$ 映到 $S(\sqrt{1+t^2}r)$。下面证明 $\Phi_t:S(1)\to S(\sqrt{1+t^2})$ 为满射。取紧致子集 $K=\{x\in\mathbb R^n:1/2\le|x|\le3/2\}$。那么类似 8A，当 $|t|$ 充分小时，成立 $|tf(x)-tf(y)|\le|x-y|/2$ for all $x,y\in K$，并且还成立 $|tf(x)|\le3|t|/2\le1/2$ for all $x\in K$。任取 $x_0\in S(1)$，容易看出辅助映射 $x\mapsto x_0+tf(x)$ 将 $K$ 映到自身，为压缩因子为 $1/2$ 的压缩映射。由压缩映射原理，存在唯一的 $x\in K$ 使得 $x=x_0+tf(x)$，i.e. $\Phi_t(x)=x_0$。将 $x$ 与 $x_0$ 同时乘以 $\sqrt{1+t^2}$，得证 $\Phi_t:S(1)\to S(\sqrt{1+t^2})$ 为满射。

  **8C**（5分）证明：对于任意 $0<a<b$，当 $|t|$ 充分小时，

  $$
  \Phi_t:A=\{x\in\mathbb R^n:\ a<|x|<b\}\to\sqrt{1+t^2}\,A=\left\{x\in\mathbb R^n:\ a\sqrt{1+t^2}<|x|<b\sqrt{1+t^2}\right\}
  $$

  是同胚。

  **提示：**8B 可以使用压缩映照原理证明。8C 的证明可以使用 8A 与 8B 的结论。8A，8B 与 8C 单独判分。

  **【解答】** 首先由 8B 知，当 $|t|$ 充分小时，$\Phi_t:A\to\sqrt{1+t^2}A$ 为满射。由 8A 知，当 $|t|$ 充分小时，它为单射。另一方面，当 $|t|$ 充分小时，$\sup_{x\in A}\|d\Phi_t(x)-I\|=\sup_{x\in A}|t|\|df(x)\|$ 亦然，那么 $d\Phi_t$ 在 $A$ 上处处可逆。由逆映射定理的推论知 $\Phi_t:A\to\sqrt{1+t^2}A$ 为开映射，所以为同胚。
