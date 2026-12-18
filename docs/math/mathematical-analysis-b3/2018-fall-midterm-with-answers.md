---
title: "2018 年秋季学期数学分析 B3 期中试卷及参考解答"
---

# 2018 年秋季学期数学分析 B3 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2018-fall-midterm) / [答案](/math/mathematical-analysis-b3/2018-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2018-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2018-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2018-fall-midterm/2018-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2018-fall-midterm.pdf)

</div>

**除第一题之外，所有题目的解答要求具备详细的论理过程。**

1. （20分）用$\epsilon-N$或者$\epsilon-\delta$语言重新叙述如下命题。

   **1a.** 实数列$\{x_n\}$收敛于实数$x$。

   **【解答】** **1a.**（补充解答，原参考解答未给出）

   $$
   \forall\varepsilon>0,\ \exists N\in\mathbb N,\ \forall n\ge N:\qquad|x_n-x|<\varepsilon.
   $$

   **1b.** 定义于$D\subset\mathbb R$上的实值函数列$\{f_n\}$不一致收敛。

   **【解答】** **1B.** 存在$\epsilon_0>0$，存在两列严格单调增的正整数$\{n_k\}$与$\{m_k\}$，存在属于$D$的点列$\{x_k\}$，s.t.

   $$
   |f_{n_k}(x_k)-f_{m_k}(x_k)|\ge\epsilon_0.
   $$

2. （10分）设$\{x_n\}$为有界实数列，并且它的任意子列都不是常数数列。设$A$为它的附属集合。证明：集合$A$的聚点集合等于数列$\{x_n\}$的极限点集合。

   **【解答】** 由定义，$A$的聚点一定是$\{x_n\}$的极限点。任给$\{x_n\}$的极限点$x$，存在子列$\{x_{n_k}\}$收敛于$x$。由条件，该子列中等于$x$的项为有限项，从而存在$A$中一列每项都不等于$x$，且收敛于$x$的点列，i.e. $x$是$A$的聚点。

3. （10分）称一个实数$x$为*代数数*，是指$x$是某个以整数为系数的不恒为零的多项式的根。证明：$\mathbb R$中的代数数全体构成可数集合。

   **【解答】** （补充解答，原参考解答未给出）次数不超过$d$的整系数多项式由系数向量$(a_0,\ldots,a_d)\in\mathbb Z^{d+1}$唯一确定，故其全体可数。对$d=0,1,\ldots$取并并去掉零多项式，得到可数集合$\mathcal P$。每个$P\in\mathcal P$仅有有限个实根（非零常数没有根），而代数数集恰为

   $$
   \mathcal A=\bigcup_{P\in\mathcal P}\{x\in\mathbb R:P(x)=0\}.
   $$

   它为可数个有限集的并，因而至多可数；又每个整数$m$是$X-m$的根，所以$\mathbb Z\subset\mathcal A$，从而$\mathcal A$可数无限。

4. （10分）证明无限紧致集合一定有聚点。问同样的结论对无限开集，无限闭集成立吗？说明理由。

   **【解答】** 任取无限紧致集合$A$中的一列两两不同的点列$\{x_n\}$，由紧致性可以不妨设$x_n\to x\in A$。由定义知$x$是$A$的聚点。设$B$是无限开集，那么由开集结构定理知$B$至少包含一个非空开区间$(a,b)$，里面的点都是$B$的聚点。无限闭集可能没有聚点，比如整数集合。

5. （10分）设$f$为紧致区间$[a,b]$上的实值连续函数，并且满足

   $$
   \int_a^bf(x)x^k\,\mathrm{d} x=0,\qquad k=0,1,2,\cdots.
   $$

   证明$f$恒为零。

   **【解答】** （补充解答，原参考解答未给出）按通常积分区间约定$a<b$。由线性性，对每个实多项式$p$均有$\int_a^bfp=0$。Weierstrass逼近定理给出多项式列$p_m$一致收敛于$f$，故

   $$
   0\le\int_a^bf^2=\int_a^bf(f-p_m)\le\|f-p_m\|_\infty\int_a^b|f|\longrightarrow0.
   $$

   因此$\int_a^bf^2=0$。若$f(x_0)\ne0$，连续性给出含$x_0$的正长度区间，在其上$f^2\ge f(x_0)^2/2>0$，这与积分为零矛盾。故$f\equiv0$。

6. （14分）设$\{f_n\}$为紧致区间$[a,b]$上的逐点有界的连续函数列，i.e. 对于任意$x\in[a,b]$，存在正整数$N(x)$使得对于所有的$n$都成立$|f_n(x)|\le N(x)$，再设$\{f_n\}$在$[a,b]$上等度一致连续。证明$\{f_n\}$有一致收敛子列。

   **【解答】** 逐字逐句地照搬讲义中的证明即可。事实上，逐点有界加上等度一致连续蕴含一致有界。

   （补充证明）等度一致连续性给出$\delta_0>0$，使$|x-y|<\delta_0$时对每个$n$均有$|f_n(x)-f_n(y)|<1$。由紧致性取有限个中心$x_1,\ldots,x_r$的$\delta_0$邻域覆盖区间，逐点有界性便给出

   $$
   |f_n(x)|\le1+\max_{1\le j\le r}N(x_j)\qquad(n\ge1,\ x\in[a,b]).
   $$

   取区间内一个可数稠密集$S=\{s_j\}$。在每个$s_j$处逐次取收敛子列，再取对角子列$g_k=f_{n_k}$，使$g_k(s_j)$对每个固定的$j$都收敛。给定$\varepsilon>0$，由等度一致连续性取$\delta>0$，使距离小于$\delta$时函数值差小于$\varepsilon/3$。用$S$中有限个点$s_{j_1},\ldots,s_{j_m}$的$\delta$邻域覆盖区间。它们处的数列均为Cauchy列，故$p,q$充分大时，这些点上$|g_p-g_q|<\varepsilon/3$。对任意$x$选邻近中心$s$，有

   $$
   |g_p(x)-g_q(x)|\le|g_p(x)-g_p(s)|+|g_p(s)-g_q(s)|+|g_q(s)-g_q(x)|<\varepsilon.
   $$

   所以$(g_k)$一致Cauchy，从而一致收敛。这就给出了所求子列。

7. （14分）实直线$\mathbb R$上的黎曼函数$S(x)$的定义为：

   当$x$为无理数时，$S(x):=0$；  当$x=0$时，$S(x):=1$；

   当$x$为非零有理数且写成$x=\frac pq$（其中$p$为整数，$q$为与$p$互素的正整数），$S(x):=\frac1q$。

   证明：对于任意$x\in\mathbb R$，黎曼函数$S$在$x$处的极限等于0。

   **【解答】** 任取实数$x$，任取正整数$n$。观察到$x$到$\mathbb R$的不包含$x$的闭子集

   $$
   A:=\{k/m:k\in\mathbb Z,\quad1\le m\le n\}-\{x\}
   $$

   的距离$\inf_{y\in A}|x-y|$大于零，记作$d=d_{x,n}$。任取小于$d$的正数$\delta$，任取开区间$(x-\delta,x+\delta)$中不等于$x$的数$y$，要么$y$为无理数则$f(y)=0$，要么$y$为有理数，则由$\delta$的取法与$f$的定义知$|f(y)|\le\frac1{n+1}<\frac1n$。于是总成立$|f(y)|<\frac1n$。得证。（解答中的$f$即题中的黎曼函数$S$，原文如此。）

8. （12分）设$f$为$(0,\infty)$上的连续函数，并且对于任意$x>0$都有$\lim_{n\to\infty}f(nx)=0$，此处$n$为正整数。证明

   $$
   \lim_{x\to\infty}f(x)=0.
   $$

   **【解答】** 设$[a,b]$为有限闭区间，设$\alpha>0$，那么将$[\alpha a,\alpha b]$记作$\alpha[a,b]$。假设存在$\epsilon_0>0$与发散到$\infty$的正数列$\{x_n\}$使得对所有的$n$成立$f(x_n)>2\epsilon_0$。那么由$f$连续，存在$0<\delta_1<x_1$使得$f$在闭区间$I_1:=[x_1-\delta_1,x_1+\delta_1]$上的取值都大于$\epsilon_0$。存在$N_1$，对于任意$n\ge N_1$都有

   $$
   (1+n)(x_1-\delta_1)<n(x_1+\delta_1).
   $$

   于是成立

   $$
   \bigcup_{k=N_1+1}^{\infty}\operatorname{Int}(kI_1)=\bigl((N_1+1)(x_1-\delta_1),\infty\bigr).
   $$

   由于$x_n\to\infty$，当$n$充分大时，$x_n$属于$\bigl((N_1+1)(x_1-\delta_1),+\infty\bigr)$。不妨设为$x_2$属于$\bigl((N_1+1)(x_1-\delta_1),+\infty\bigr)$，从而存在$N_2>N_1$使得$x_2\in\operatorname{Int}(N_2I_1)$。由$f$连续，存在$0<\delta_2<x_2$使得$f$在$[x_2-\delta_2,x_2+\delta_2]$上的取值都大于$\epsilon_0$，并且

   $$
   I_2:=\frac1{N_2}[x_2-\delta_2,x_2+\delta_2]\subset I_1.
   $$

   存在$k_2>N_2$使得$x_3,x_4,\ldots$中充分往后的项都属于

   $$
   \bigcup_{k=k_2}^{\infty}\operatorname{Int}(kI_2)=\bigl(k_2(x_2-\delta_2),\infty\bigr).
   $$

   （原文如此；按$I_2$的定义，右端应为$\bigl(\frac{k_2(x_2-\delta_2)}{N_2},\infty\bigr)$。）不妨设为$x_3\in\operatorname{Int}(N_3I_2)$，其中$N_3$为某个大于等于$k_2$的整数。于是存在$0<\delta_3<x_3$使得$f$在$[x_3-\delta_3,x_3+\delta_3]$上的取值大于$\epsilon_0$，并且

   $$
   I_3:=\frac1{N_3}[x_3-\delta_3,x_3+\delta_3]\subset I_2.
   $$

   一直延续下去。我们得到闭（紧致）区间套$I_1\supset I_2\supset I_3\cdots$，并且对于任意$k\ge2$与任意$x\in I_k$，都有$|f(N_kx)|>\epsilon_0$。由闭区间套定理，存在$0<z\in\bigcap_{k=2}^{\infty}I_k$，故对所有$k\ge2$都有$|f(N_kz)|>\epsilon_0$，这与$\lim_{n\to\infty}f(nz)=0$矛盾。
