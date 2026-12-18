---
title: "2023 年秋季学期拓扑学（H）期末试卷（A 卷）及参考解答"
---

# 2023 年秋季学期拓扑学（H）期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/topology/2023-fall-final-h) / [答案](/math/topology/2023-fall-final-h-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/pdf/2023-fall-final-h-with-answers.pdf) · [⬇️ 下载 PDF（85 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/topology/pdf/2023-fall-final-h-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/latex/2023-fall-final-h/2023-fall-final-h.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/raw/2023-fall-final-h.pdf)

</div>

1. （每题 4 分）请判断下列陈述是否正确：

   - (1) 假设 $U$ 是 $p$ 在 $X$ 中的邻域，$U\subset V\subset X$，那么 $V$ 一定是 $p$ 在 $X$ 中的邻域；

     **【解答】** 对。

   - (2) 根据 Tietze 延拓定理，度量空间 $X$ 的稠密子集 $Y$ 上定义的所有连续实值函数都可以被延拓成为 $X$ 上的连续函数；

     **【解答】** 错（不是稠密是闭）。

   - (3) 紧空间的闭子集一定是紧子集；

     **【解答】** 对。

   - (4) 道路连通空间的商空间一定是连通的；

     **【解答】** 对。

   - (5) $SO(3)$ 和 $\mathbb{RP}^3$ 同胚；

     **【解答】** 对。

   - (6) $\mathbb{R}^2\setminus\{0\}$ 和 Mobius 带同伦；

     **【解答】** 对。

   - (7) 如果 $X$ 和标准的 7 维球面同胚，那么 $X$ 一定是单连通的；

     **【解答】** 对。

   - (8) 如果 $\gamma$ 是从 $S^1$ 到 $\mathbb{R}^2$ 的连续映射，那么 $\mathbb{R}^2$ 去掉 $\gamma$ 的像一定不连通；

     **【解答】** 错，常值映射。

   - (9) 如果 $\pi: X\to Y$ 是复叠映射(covering map)，那么 $\pi_*:\pi_1(X,p)\to\pi_1(Y,\pi(p))$ 一定是单射；

     **【解答】** 对。

   - (10) 环面(torus)和 Klein 瓶的连通和同胚于两个环面的连通和。

     **【解答】** 错。

2.

   - (1) （10 分）假设 $X$ 是拓扑空间，$K_1$ 和 $K_2$ 为 $X$ 的紧子集。证明 $K_1\cup K_2$ 也是 $X$ 的紧子集。

     **【解答】** （证明题判分标准：完整答案 100%，有微小的错误 80%，有重大步骤缺失 60%，没做出来但完成了部分重大步骤 40%，说了与题目相关的正确的定义 20%，完全无关或白卷 0%。）

     假设 $U_i,\ i\in I$ 是 $K_1\cup K_2$ 的开覆盖。那么它们也是 $K_1$ 和 $K_2$ 的开覆盖，从而存在有限子覆盖 $J_1\subset I$ 和 $J_2\subset I$。那么 $U_i,\ i\in J_1\cup J_2$ 就是 $K_1\cup K_2$ 的有限子覆盖。

   - (2) （10 分）假设 $X$ 是不紧致的 Hausdorff 空间。定义 $Y=X\cup\{\infty\}$ 为 $X$ 的单点紧化(compactification)。定义 $Y$ 的子集 $O$ 为开集当且仅当 $O$ 为 $X$ 中的开集，或者 $O=(X\setminus K)\cup\{\infty\}$，其中 $K$ 为紧集。证明 $Y$ 是拓扑空间。

     **【解答】** 首先 $\emptyset$ 和 $Y$ 都是开集。接下来证有限交为开集。将相交的开集写成两部分。第一部分为 $U=\cap_{i=1}^m U_i$，其中 $U_i$ 为 $X$ 中开集。此时 $U$ 也是 $X$ 中开集，从而是 $Y$ 中开集；第二部分为 $V=\cap_{i=1}^n(X\setminus K_i)\cup\{\infty\}$，其中 $K_i$ 为 $X$ 中紧集。那么 $V=(X\setminus\cup_{i=1}^n K_i)\cup\{\infty\}$。由第一小问加归纳法知，$K=\cup_{i=1}^n K_i$ 也为紧集。因此 $V$ 也是 $Y$ 中开集。如果相交的里面全是第一部分或者全是第二部分，那么由于 $U$ 和 $V$ 均为 $Y$ 中开集，我们得到开集。如果两部分都有，那么 $U\cap V=U\cap(X\setminus K)$。由于 $K$ 为紧集，在 Hausdorff 空间中为闭集，所以 $X\setminus K$ 为开集，从而 $U\cap V$ 也为 $Y$ 中开集。

     最后证明 $Y$ 中开集的任意并也是开集。将取并的开集写成两部分。第一部分为 $U=\cup_{i\in I}U_i$，其中 $U_i$ 为 $X$ 中开集。此时 $U$ 也是 $X$ 中开集，从而是 $Y$ 中开集；第二部分为 $V=\cup_{i\in J}((X\setminus K_i)\cup\{\infty\})=(X\setminus\cap_{i\in J}K_i)\cup\{\infty\}$。由于 Hausdorff 空间中的紧集为闭集，$K_i$ 均为 $X$ 中闭集，所以 $K=\cap_{i\in J}K_i$ 也是 $X$ 中闭集。从而它也是紧集的闭子集，所以也是紧集。从而 $V$ 也是 $Y$ 中开集。如果取并的里面全是第一部分或者全是第二部分，那么由于 $U$ 和 $V$ 均为 $Y$ 中开集，我们得到开集。如果两部分都有，那么 $U\cup V=(X\setminus(K\cap(X\setminus U))\cup\{\infty\}$。由于 $X\setminus U$ 为闭集，$K\cap(X\setminus U)$ 为紧集的闭子集，也是紧集。从而 $U\cap V$ 也为 $Y$ 中开集。

     （注：若未说 $U$ 或 $V$ 为 $Y$ 中开集，视为本题有微小的错误，若只证两个开集的交，必须分三种情况讨论，缺任何一种情况均视为有重大步骤缺失）

3. 定义 $S^1$ 为模长为 1 的复数的集合。

   - (1) （5 分）写出 $T^2=S^1\times S^1$ 的基本群、万有覆叠空间(universal cover)和从万有覆叠空间到 $T^2$ 的覆叠映射。本小题无需证明。

     **【解答】** 基本群为 $\mathbb{Z}\oplus\mathbb{Z}$（2 分），万有覆叠空间为 $\mathbb{R}^2$（2 分），映射为 $\pi(x,y)=(e^{2\pi ix},e^{2\pi iy})$。（1 分）

   - (2) （5 分）我们将 $T^2$ 上的点 $(1,1)$ 称为 $p$。假设 $f$ 是从 $T^2$ 到 $T^2$ 的连续映射。如果 $f$ 诱导的映射 $f_*:\pi_1(p,T^2)\to\pi_1(f(p),T^2)$ 和常值映射(constant map)诱导的映射相同，证明 $f$ 同伦于常值映射。

     **【解答】** 由映射提升引理，存在 $F:T^2\to\mathbb{R}^2$ 使得 $f=\pi\circ F$。那么 $\pi(t\cdot F)$ 给出了一个从 $T^2\times[0,1]$ 到 $T^2$ 的连续映射。当 $t=0$ 时，该映射为常值映射，当 $t=1$ 时，该映射为 $f$。

     （注：若未答该小题，直接引用第四小题，算作第四小题一半的分数。提到映射提升引理但未完成视为由重大步骤缺失，将条件和结论均正确写为同伦条件但未做出来视为完成部分重大步骤，基本群，同伦的定义视为与本题相关的定义）

   - (3) （5 分）$T^2$ 是不是拓扑群？本小题只需回答是或不是，无需证明。

     **【解答】** 是（5 分）

   - (4) （10 分）假设 $f$ 和 $g$ 都是从 $T^2$ 到 $T^2$ 的连续映射，而且 $f(p)=g(p)$。如果 $f$ 诱导的映射 $f_*:\pi_1(p,T^2)\to\pi_1(f(p),T^2)$ 等于 $g$ 诱导的映射 $g_*:\pi_1(p,T^2)\to\pi_1(g(p),T^2)$，证明 $f$ 和 $g$ 同伦。

     **【解答】** 假设 $n:T^2\to T^2$ 为拓扑群中的逆映射，$m:T^2\times T^2\to T^2$ 为拓扑群中的乘法映射。定义 $h:T^2\to T^2$ 为 $h(x)=m(i(f(x)),g(x))$。那么 $h$ 为连续映射。现在假设 $\gamma:[0,1]\to T^2$ 为以 $x$ 为起点和终点的圈，那么 $f\circ\gamma$ 和 $g\circ\gamma$ 定端同伦。假设 $F:[0,1]\times[0,1]$ 为 $f\circ\gamma$ 和 $g\circ\gamma$ 之间的定端同伦映射。定义 $H:[0,1]\times[0,1]$ 为 $H(x,t)=m(i(f(\gamma(x))),F(x,t))$。那么 $H$ 是连续的，$H(x,0)$ 为常值映射，$H(x,1)$ 为 $h\circ\gamma$。而且 $H(0,t)=H(1,t)=e$。所以 $h\circ\gamma$ 定端同伦到常值映射。根据 (2)，$h$ 同伦到常值映射。假设 $G(x,t)$ 为 $h$ 和常值映射之间的同伦，那么 $m(f(x),G(x,t))$ 给出了 $g$ 和 $f$ 之间的同伦。

     （提到映射提升引理或用拓扑群转化为第二小问但未完成视为由重大步骤缺失，将条件和结论均正确写为同伦条件但未做出来视为完成部分重大步骤，拓扑群，基本群，同伦的定义视为与本题相关的定义）

   - (5) （5 分）假设 $f$ 是从 $T^2$ 到 $T^2$ 的连续映射，而且 $f(p)=p$。定义 $M_f$ 为 $[0,1]\times T^2$ 商掉额外的等价关系 $(0,x)\sim(1,f(x)),\ \forall x\in T^2$。证明存在从 $S^1$ 到 $M_f$ 的连续映射 $i$ 和从 $M_f$ 到 $S^1$ 的连续映射 $j$ 使得 $j\circ i$ 等于恒等映射(identity map)。

     **【解答】** 定义 $\Pi$ 为从 $[0,1]\times T^2$ 到 $M_f$ 的商映射。定义 $J:[0,1]\times T^2\to S^1$ 为 $J(t,x)=e^{2\pi it}$。那么当 $(0,x)\sim(1,f(x))$ 时，$J(0,x)=J(1,f(x))$。所以 $J$ 可以自然分解成为 $J=j\circ\Pi$。由商映射性质知，$j$ 为连续映射。而从 $[0,1]$ 到 $T^2$ 的映射可以定义为 $I(t)=\Pi(t,e)$。由于 $f(e)=e$，我们知道 $I(0)=I(1)$。所以 $I$ 诱导了 $i:S^1\to M_f$ 的连续映射 $i$。显然，$j\circ i$ 为恒等映射。

     （商映射视为与题目相关的定义）

   - (6) （10 分）证明两个 $M_f$ 的连通和不是单连通的。

     **【解答】** 首先证明 $M_f$ 不是单连通的。如果是，那么 $j_*\circ i_*$ 等于 0，但它也是恒等映射。矛盾。然后利用 Van Kampen 定理，$U$ 和 $M_f$ 同伦，$V$ 也和 $M_f$ 同伦。$U\cap V$ 同胚于 $(-1,1)\times S^2$。它是单连通的。所以 Van Kampen 定理里面没有商掉任何东西，从而保持了非平凡的基本群。

     （注：使用 Van-Kampen 定理，以及 $S^2$ 单连通来证明只需证明 $M_f$ 单连通视为有重大步骤缺失，仅提到只需证 $M_f$ 单连通视为完成部分重大步骤，单连通、Van-Kampen 定理视为与题目相关的定义）
