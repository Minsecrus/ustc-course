---
title: "2025 年秋季学期拓扑学期中试卷及参考解答"
---

# 2025 年秋季学期拓扑学期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/topology/2025-fall-midterm) / [答案](/math/topology/2025-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/pdf/2025-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/topology/pdf/2025-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/latex/2025-fall-midterm/2025-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/topology/raw/2025-fall-midterm.pdf)

</div>

1. （30 分）判断以下命题的对错：

   - (a) 投射 $f : X \times Y \to Y$，$f(x, y) = y$，为闭映射。 ______

     **【解答】** $\times$

   - (b) 二维球面与四面体表面同胚。 ______

     **【解答】** $\checkmark$

   - (c) 满足 $T_4$ 公理的拓扑空间也满足 $T_1$ 公理。 ______

     **【解答】** $\times$

   - (d) 度量空间是 C1 空间。 ______

     **【解答】** $\checkmark$

   - (e) 若 $X$ 局部道路连通，它的连通分支为 $X$ 的开子集。 ______

     **【解答】** $\checkmark$

   - (f) $n$ 维连通流形的边界是 $n-1$ 维连通流形。 ______

     **【解答】** $\times$

   - (g) 若 $\Delta = \{(x, x) \in X \times X \mid x \in X\}$ 为 $X \times X$ 的闭集，则 $X$ 满足 $T2$ 公理。 ______

     **【解答】** $\checkmark$

   - (h) 若 $X$ 满足 $T4$ 公理，$A$ 为 $X$ 的闭子集，则 $A$ 上的连续函数可以延拓到 $X$ 上。 ______

     **【解答】** $\checkmark$

   - (i) 紧致空间是列紧的。 ______

     **【解答】** $\checkmark$

   - (j) 射影空间为闭流形  ______

     **【解答】** $\checkmark$

2. （10 分）若 $A \subset X$ 连通，它的内部非空，则它的内部连通吗？说明你的理由或给出反例。

   **【解答】**

   <div class="tikz-fig"><img src="/assets/math/topology/2025-fall-midterm-with-answers-fig-01.svg" alt="图 1" /></div>

   - 不连通 （3分）
   - 反例（如上图） （7分）

3. （8 分）证明：若 $X, Y$ 道路连通，则 $X \times Y$ 道路连通。

   **【解答】**

   - $X, Y$ 道路连通 $\Rightarrow \exists\, \gamma_1, \gamma_2$ （2分）
   - 令 $\gamma = (\gamma_1, \gamma_2)$ （4分）
   - $\gamma$ 连续 （2分）

4. （10 分）若 $A \subset X$，$X$ 到 $A$ 的一个收缩是一个连续映射 $r : X \to A$，并满足条件：任意 $a \in A$，$r(a) = a$，证明，收缩是商映射。

   **【解答】**

   - $B = r^{-1}(B) \cap A$，$\forall B \subseteq A$ （7分）
   - 连续 $+$ 满 （3分）

5. （8 分）证明：$S^1$ 与 $\mathbb{P}^2$ 不同胚。

   **【解答】**

   - 挖两点 （2分）
   - $S^1$ 挖两点不连通 （2分）
   - $\mathbb{P}^2$ 挖两点连通 （2分）
   - 证明 $\mathbb{P}^2$ 挖两点连通 （2分）

6. （14 分）设拓扑空间 $X$ 紧致，$Y$ 满足 T2 公理，$f : X \to Y$ 为局部同胚（即任何 $x \in X$ 有开领域 $V$，$f$ 同胚的把 $V$ 映为 $f(x)$ 的开领域（原文如此）），则

   - (a) （7 分）任意 $y \in Y$，$f^{-1}(y)$ 有限。

     **【解答】**

     - $f$ 逆紧：$\forall K \subseteq Y$ 紧，$Y$ $T_2 \Rightarrow K$ 闭，$f^{-1}(K)$ 闭 $\Rightarrow f^{-1}(K) \subseteq X$ 紧（由 $X$ 紧） （2分）
     - 由 $f$ 局部同胚，$f^{-1}(y)$ 离散 （3分）
     - 紧 $+$ 离散 $\Rightarrow$ 有限 （2分）

   - (b) （7 分）若 $Y$ 连通，则 $f$ 为满射。

     **【解答】** $U = \{y \mid \# f^{-1}(y) > 0\}$. 证 $U$ 开 $+$ 闭：

     - $U$ 闭由闭映射定理（$U = f(X)$） （3分）
     - $U$ 开由局部同胚 （3分）
     - $Y$ 连通 $\Rightarrow f(X) = Y$ （1分）

7. （20 分）设 $\mathcal{F} = \{[a, b) \subset \mathbb{R} \mid a < b\}$，$\tau = \overline{\mathcal{F} }$，拓扑空间 $(\mathbb{R}, \tau)$ 是以 $\mathcal{F}$ 为基的拓扑空间。

   - (a) （4 分）证明：$(\mathbb{R}, \tau)$ 满足 T2，T3 公理；

     **【解答】**

     - T2 （1分）
     - T3 （3分）

   - (b) （4 分）证明：$(\mathbb{R}, \tau)$ 满足 C1 公理；

     **【解答】**

     - $\{[a, a + q) \mid q \in \mathbb{Q}\}$ （4分）
     - 验证（原卷此处所标分值已被划去）

   - (c) （4 分）证明：$(\mathbb{R}, \tau)$ 不满足 C2；

     **【解答】** $\{U_n\}$ 邻域基：

     - $a \in U_i \subseteq [a, a + q) \Rightarrow \min U_i = a$ （3分）
     - $\Rightarrow U_n$ 不可数 （1分）

   - (d) （4 分）求 $(\mathbb{R}, \tau)$ 的连通分支。

     **【解答】**

     - $B$ 连通，$\# B > 1$，取 $b_1 < b_2 \in B$，则 $b_1 \in (-\infty, b_2) \cap B$ 与 $b_2 \in [b_2, +\infty) \cap B$ 为 $B$ 中开集（均 $\neq \emptyset$），矛盾 （3分）
     - $\Rightarrow B$ 完全不连通 （1分）

   - (e) （4 分）证明：$(\mathbb{R}, \tau)$ 不可度量化；

     **【解答】** **证 1.**

     - Lindel\"{o}f $+$ 可度量化 $\Rightarrow C_2$ （2分）
     - Lindel\"{o}f （2分）

     **证 2.**

     - $\mathbb{Q}$ 是稠密集 $\Rightarrow$ 可分 （2分）
     - 但可分 $+$ 可度量化 $\Rightarrow C_2$，矛盾 （2分）
