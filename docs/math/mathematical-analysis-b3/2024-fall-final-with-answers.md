---
title: "2024 年秋季学期数学分析 B3 期末试卷（A 卷）及参考解答"
---

# 2024 年秋季学期数学分析 B3 期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2024-fall-final) / [答案](/math/mathematical-analysis-b3/2024-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2024-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（118 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2024-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2024-fall-final/2024-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2024-fall-final.pdf)

</div>

1. 【30 分】填空题与判断题。

   **【解答】** 每题 5 分。答案依次为：$(0,0,0)$，$-36$，错误、正确、错误、错误。

   - (1) 设 $\mathbb R^3$ 到自身的映射将 $(x,y,z)$ 映为 $(2x^2-y^2,y^2+z^2,x^2)$，则它在 $(0,0,0)$ 处的微分将 $(2023,2024,2025)$ 映成 ______ 。

     **【解答】** $(0,0,0)$。

   - (2) 设 $3$ 阶实对称方阵 $\bm A$ 的特征值为 $-1,0,1$，且 $(1,1,1)\bm A=(-1,-1,-1)$。那么函数 $x\bm Ax^{\mathrm T}+x_1+x_2+x_3$ 在约束条件 $x_1^2+x_2^2+x_3^2=27$ 下的最小值为 ______ 。

     **【解答】** $-36$。

   - (3) $\mathbb R^2$ 的子集 $\{(x,y)\mid 0\le x,y\le1,\ x\in\mathbb Q,\ y\notin\mathbb Q\}$ 有面积。  

     判断正误： ______

     **【解答】** 错误。

   - (4) $\mathbb R^n$ 中的凸集一定连通。  

     判断正误： ______

     **【解答】** 正确。

   - (5) 对实向量空间 $\mathbb R^n$ 赋予 $\|\cdot\|_p$ 范数得到的度量空间不完备。  

     判断正误： ______

     **【解答】** 错误。

   - (6) $\mathbb R^2$ 的有界连通开集的面积有限。  

     判断正误： ______

     **【解答】** 错误。下面我们构造一个没有面积的平面有界区域。

     - (a) 先构造一个 $(0,1)$ 的开子集 $A$，想法来自于 Cantor 集的构造：取 $\{t_i=8^{-i}\}_{i=1}^{\infty}$，那么 $\sum_{i=1}^{\infty}2^it_i=\frac13<\frac12$。易见如下可数个 $(0,1)$ 中的开区间

       $$
       \left(\frac{2j+1}{2^i}-t_i,\ \frac{2j+1}{2^i}+t_i\right),\quad j=0,1,2,\ldots,2^i-1,\quad i=1,2,\ldots\tag{1}
       $$

       两两不交，且它们的长度之和小于 $\frac12$，记上述开区间的并集为 $A$。（原文如此：$j$ 的范围应为 $0\le j\le 2^{i-1}-1$，区间才都落在 $(0,1)$ 中且长度之和为 $\sum_i 2^it_i=\frac13$；又如 $i=1$ 与 $i=3$、$j=1$ 的两个区间都含 $\frac38$ 附近的点，故这些区间并非两两不交，但下面的论证只用到长度之和小于 $\frac12$。）
     - (b) $\partial A$ 不是 Jordan 零测集。若不然，则存在有限个开区间 $J_1,\ldots,J_m$，它们覆盖 $\partial A=[0,1]\setminus A$，且它们的长度和小于 $\frac12$。于是 $J_1,\ldots,J_m$ 与 (1) 中的可数个开区间 $\{I_k\}$ 构成 $[0,1]$ 的开覆盖，存在有限子覆盖 $J_1,\ldots,J_m,I_1,\ldots,I_N$，但是这有限个开区间的长度之和小于 $\frac12+\frac12=1$。矛盾！
     - (c) 令 $\Omega=A\times(0,1)\cup(0,1)\times A$，那么 $\Omega$ 是 $\mathbb R^2$ 的连通开集。
     - (d) 由于 $\partial\Omega=\bigl([0,1]\times[0,1]\bigr)\setminus\Omega$，注意到 (1) 中的开区间们的长度之和小于 $\frac12$，利用类似于 (b) 里的反证法，可得 $\partial\Omega$ 不是零面积集合。从而 $\Omega$ 没有面积。

2. 【16 分】设 $M$ 是 $n$ 维欧氏空间 $\bigl(\mathbb R^n,\langle\cdot,\cdot\rangle\bigr)$ 中的闭子集，且是 $m$ 维 $C^1$ 曲面。取定 $x\in\mathbb R^n$，定义它到 $M$ 的距离为

   $$
   d(x,M):=\inf_{y\in M}\sqrt{\langle x-y,x-y\rangle}=\inf_{y\in M}|x-y|.
   $$

   证明如下两个结论：

   **【解答】** 每小问 8 分。

   - (1) 存在 $x_0\in M$，使得 $d(x,M)=|x-x_0|$；

     **【解答】** 证明只用到 $M$ 是非空闭子集。事实上，取 $z\in M$，那么

     $$
     B=M\cap\{y\in\mathbb R^n:|y|\le|x|+|x-z|\}
     $$

     包含 $z$，并且它紧致（3 分）。由于 $|x-\cdot|:B\to\mathbb R$ 为紧致集上的连续函数，可取到最小值（2 分）。于是，存在 $x_0\in B\subset M$，满足

     $$
     |x-x_0|=\inf_{y\in B}|x-y|=\inf_{y\in M}|x-y|\quad\text{（3 分）}.
     $$

   - (2) 任取 $v\in T_{x_0}M$，成立 $\langle x-x_0,v\rangle=0$。

     **【解答】** 原评分：这是一道作业题（习题 17.5:11），按照步骤给分。

     **补充解答。**取 $v\in T_{x_0}M$。若 $\psi:\Omega\subset\mathbb R^m\to M$ 为 $x_0=\psi(u_0)$ 附近的局部参数，则存在 $h$ 使 $v=D\psi(u_0)h$。由于 $\Omega$ 开，充分小的 $|t|$ 下
     $\gamma(t)=\psi(u_0+th)$ 有定义，且 $\gamma(0)=x_0$、$\gamma'(0)=v$、$\gamma(t)\in M$。
     由第 (1) 问的最近点性质，

     $$
     F(t):=|x-\gamma(t)|^2\ge |x-x_0|^2=F(0).
     $$

     可微函数 $F$ 在内点 $0$ 取极小值，所以

     $$
     0=F'(0)=-2\langle x-x_0,\gamma'(0)\rangle
     =-2\langle x-x_0,v\rangle.
     $$

     故 $\langle x-x_0,v\rangle=0$ 对每个切向量 $v$ 成立。

3. 【12 分】设 $n$ 为正整数、$p$ 为实数，计算如下 $n$ 重积分

   $$
   \int_{1\le x_1^2+\cdots+x_n^2\le R^2}\frac{\mathrm dx_1\cdots\mathrm dx_n}{(x_1^2+\cdots+x_n^2)^{\frac p2} }
   =\int_{\substack{(x_1,\ldots,x_n)\in\mathbb R^n\\1\le x_1^2+\cdots+x_n^2\le R^2} }\frac{\mathrm dx_1\cdots\mathrm dx_n}{(x_1^2+\cdots+x_n^2)^{\frac p2} },
   $$

   当 $R\to+\infty$ 的极限，要有详细过程。

   **【解答】** 利用 $n$ 维极坐标换元公式，将原积分化为如下单变量定积分

   $$
   c_n\int_1^Rr^{n-1-p}\,\mathrm{d} r,
   $$

   其中常数 $c_n=\dfrac{2\pi^{\frac n2} }{\Gamma\bigl(\frac n2\bigr)}$ 为 $\mathbb R^n$ 中单位球面的面积（6 分）。当 $R\to+\infty$ 时，可分如下两种情况讨论极限问题：

   - (a) 当 $p\le n$ 时，极限为 $+\infty$（3 分）；
   - (b) 当 $p>n$ 时，极限为 $\dfrac{c_n}{p-n}$（3 分）。

   备注：如果没有写出 $c_n$ 具体值，只扣 1 分。

4. 【12 分】设 $\mathbb M_n$ 为 $n$ 阶实方阵的全体，将它等同于 $\mathbb R^{n^2}$。设 $\mathbb S_n$ 为 $n$ 阶实对称方阵的全体，将它等同于 $\mathbb R^{\frac{n(n+1)}2}$。定义映射 $F:\mathbb M_n\to\mathbb S_n$ 为 $F(X)=XX^{\mathrm T}$。

   **【解答】** 本题是作业题（习题 17.5:10）改编而来，每问 6 分。

   - (1) 任给 $X,H\in\mathbb M_n$，求 $F$ 在 $X$ 处的微分下 $H$ 的像 $\mathrm dF_X(H)$。

     **【解答】** $\mathrm dF_X(H)=HX^T+XH^T$。按步骤给分。

   - (2) 任给 $n$ 阶正交阵 $A$，证明 $F$ 在其处的微分 $\mathrm dF_A:\mathbb R^{n^2}\to\mathbb R^{\frac{n(n+1)}2}$ 为满射。

     **【解答】** 任取 $2S\in\mathbb S_n$，令 $H=SA$（3 分），那么由第一问得

     $$
     \mathrm dF_A(SA)=SAA^T+A(SA)^T=S+S^T=2S\quad\text{（3 分）}.
     $$

5. 【18 分】将 $2$ 阶实方阵的全体 $\mathbb M_2$ 等同于四维欧氏空间 $\mathbb R^4$，设 $S=\{X\in\mathbb M_2:|\det X|=1\}$。

   **【解答】** 第一问 6 分，第二问 12 分。

   - (1) 证明 $S$ 不连通。

     **【解答】** 记 $S_{\pm}=\{X\in S:\det X=\pm1\}$，那么 $S_{\pm}$ 都非空（2 分）。由于行列式函数 $\det:S\to\mathbb R$ 连续，

     $$
     S_-=(\det)^{-1}(-1.5,\,-0.5),\qquad S_+=(\det)^{-1}(0,5,\,1.5)
     $$

     （原文如此，应为 $(0.5,\,1.5)$）都是 $S$ 的非空不交开子集（2 分）。因此 $S$ 不连通（2 分）。

   - (2) 讨论 $\mathbb M_2$ 上的函数 $f(A)=\operatorname{trace}\bigl(AA^T\bigr)$ 在约束 $\det A=1$ 下的极值问题。

     **【解答】** 首先陈述结论：行列式 $1$ 的 $X\in\mathbb M_2$ 是 $f$ 的条件极值点当且仅当 $XX^T=I_2$；此时，$X$ 是 $f$ 的最小值点。答案写对就给 4 分。问题的讨论分如下四个部分，分值分别为 $4,4,2,2$。

     - (1) 设 $f(A)=\operatorname{tr}AA^T$，$\Phi(A)=\det A-1$。记 $A=(a_{ij})$，记 $A_{ij}$ 为 $a_{ij}$ 的代数余子式。对于任意 $A\in\{\Phi=0\}$，

       $$
       \frac{\partial\Phi}{\partial a_{ij} }=A_{ij},
       $$

       可以将 $\nabla\Phi(A)$ 等同于 $A$ 的伴随 $A^*$。由于 $\det A=1$，$A^*=A^{-1}$ 不是零矩阵。由隐函数定义，$\{\Phi=0\}$ 是 $\mathbb M_2=\mathbb R^4$ 中的 $3$ 维 $C^1$ 曲面。
     - (2) 设 $A$ 为 $f|_{\{\Phi=0\} }$ 的极值点。那么由 Lagrange 乘数法的几何意义，存在 $\lambda\in\mathbb R$，使得对于任意 $1\le i,j\le2$，$a_{ij}=\lambda A_{ij}$，i.e. $A=\lambda(A^*)^T$。由于 $\det A=1$，我们有 $A^*=A^{-1}$ 以及

       $$
       AA^T=\lambda AA^*=\lambda AA^{-1}=\lambda I_2.
       $$

       对上式两边取 trace 得，$0<\operatorname{tr}AA^T=2\lambda$，从而 $\lambda>0$。对上式两边取行列式得 $\lambda^2=1$，所以 $\lambda=1$，从而 $AA^T=I_2$，此时 $f(A)=2$。
     - (3) $f(A)$ 的几何意义是零矩阵 $\mathbf 0$（原点）到 $A$ 的距离的平方。由于 $\{\Phi=0\}\subset\mathbb M_n$ 为闭子集，$f$ 在 $\{\Phi=0\}$ 上一定取到最小值，也是极小值。由第 2 步知道 $f|_{\{\Phi=0\} }$ 的所有极小值点构成集合 $\mathrm{SO}(2):=\{A\in\mathbb M_2:\det A=1,\ AA^T=I_2\}$，且极小值为 $2$。
     - (4) 若能证明 $\mathrm{SO}(2)$ 是 $\mathbb M_2$ 的 $1$ 维 $C^1$ 曲面，那么 $f|_{\mathrm{SO}(2)}$ 为常值 $2$，从而第 3 步中的极小值点都不是严格的。由于 $\mathrm O(2)=\{A\in\mathbb M_2:AA^T=I_2\}$ 是 $\mathbb M_2$ 的 $1$ 维曲面。任取 $A\in\mathrm{SO}(2)\subset\mathrm O(2)$，存在 $4$ 维开球 $B_\delta(A)$ 使得 $B_\delta(A)\cap\mathrm O(2)$ 可以表达成 $1$ 维开集上的 $C^1$ 映射的图像。当 $0<\delta\ll1$ 时，由 $\det$ 的连续性，$B_\delta(A)\cap\mathrm O(2)$ 中的矩阵的行列式等于 $1$，从而 $B_\delta(A)\cap\mathrm O(2)\subset\mathrm{SO}(\mathrm n)$（原文如此，应为 $\mathrm{SO}(2)$）。即证 $\mathrm{SO}(2)$ 是 $\mathbb M_2$ 的 $1$ 维子流形。事实上，$\mathrm O(2)$ 恰好有两个相同维数的连通分支：$\mathrm{SO}(2)$ 和 $\mathrm{NO}(2)=\{A\in\mathrm O(2):\det A=-1\}$。

6. 【12 分】设 $U\subset\mathbb R^n$ 是开集，设 $\varphi:U\to\mathbb R^m$ 是 $C^1$ 映射。设 $\mathbb R^m$ 上的连续实值函数 $f$ 满足：$f\circ\varphi\equiv0$，且 $f^{-1}(0)\subset\mathbb R^m$ 无内点。

   **【解答】** 每问 6 分。

   - (1) 证明：$\varphi$ 在任意 $x\in U$ 处的微分的秩都小于 $m$。

     **【解答】** 由于 $\varphi(U)\subset f^{-1}(0)$ 以及后者没有内点，那么 $\varphi(U)\subset\mathbb R^m$ 也没有内点（1 分）。
     （反证法）假设存在 $x^0\in U$，$\varphi$ 在 $x^0$ 处的微分的秩序等于 $m$，不妨设 $n\ge m$（1 分）。由于 $\varphi$ 的微分的秩取得最大值 $m$ 是一个开性质，存在 $x^0$ 的邻域 $V\subset U$，使得 $\mathrm d\varphi$ 在 $V$ 上的秩恒为 $m$（2 分）。利用秩定理，略去参数变换，在 $x^0=(0,\ldots,0)\in\mathbb R^n$ 的附近我们可把 $\varphi$ 看成 $(x_1,\ldots,x_n)\mapsto(x_1,\ldots,x_m)$。于是 $(0,\ldots,0)\in\mathbb R^m$ 是 $\varphi(V)\subset\varphi(U)$ 的内点，矛盾（2 分）。

   - (2) 证明：$\varphi(U)\subset\mathbb R^m$ 是 Lebesgue 零测集。

     **【解答】** 证明分如下三步，分值均为 2 分。

     - (a) 任取 $U$ 的紧致子集 $K$，利用 $\operatorname{rk}\mathrm d\varphi$ 恒小于 $m$，模仿例 18.1.2 的证明，可以证得 $\varphi(K)\subset\mathbb R^m$ 是 Jordan 零测集，从而也是 Lebesgue 零测集。
     - (b) 断言：存在一列紧致集合 $\{K_n\}$，使得 $U=\bigcup_{n=1}^{\infty}K_n$。事实上，先不妨设 $U\ne\mathbb R^n$，那么可以如下构造 $K_n$：

       $$
       K_n=\left\{x\in U:|x|\le n,\ |x-y|\ge\frac1n\text{ as }y\notin U\right\}.
       $$

     - (c) 注意到可数个 Lebesgue 零测集之并也是 Lebesgue 零测集，以及 $\varphi(U)=\bigcup_{n=1}^{\infty}\varphi(K_n)$，得证。

     **整理者注。**步骤 (a) 的论证在 $n\le m$ 时成立（$n<m$ 时 $C^1$ 像本身零测；$n=m$ 时即 $C^1$ 情形的 Sard 定理）。当 $n>m$ 时，$C^1$ 映射即使处处降秩，其像也可能有正测度（$C^1$ 光滑性下 Sard 定理一般不成立），故此步需要更多条件。旧整理稿据此认为本问在所给条件下一般不成立，并称可用嵌套 Cantor 构造给出 $n=4$、$m=2$ 的反例；此说法本稿未予核实，仅供参考。
