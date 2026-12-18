---
title: "2023 年秋季学期组合学期中试卷"
---

# 2023 年秋季学期组合学期中试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/combinatorics/pdf/2023-fall-midterm.pdf) · [⬇️ 下载 PDF（52 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/combinatorics/pdf/2023-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/combinatorics/latex/2023-fall-midterm/2023-fall-midterm.tex) · [🗂️ 原合集（第 1-2 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/combinatorics/raw/combinatorics-collection-2016-2024.pdf)

</div>

1. 证明：（20分）

   $$
   n\binom{2n-1}{n-1} = \sum_{k=1}^{n} k\binom{n}{k}^{2}.
   $$

2. 命数列 $\{h(n)\}$ 为长 $n$ 的、完全由 $A, B, C$ 组成的字符串的个数，且其中没有任何的 $B$ 紧跟在 $A$ 后面（即不存在字段 $AB$）。求 $h(n)$ 的闭式生成函数。（20分）

3. 设 $G$ 是简单图，$K_n$ 是 $n-$ 完全图。（20分）

   - (1) 若 $|V(G)| = 5$，证明 $G$ 或其补图至少有一个有圈。
   - (2) 对 $K_n$ 的边集以红蓝两色染色，证明其存在纯色的生成树。

4. 对 $[n]$ 的一排列 $p \in S_n$，称 $p$ 在第 $i$ 个位置上“下降”，当且仅当 $p(i) > p(i+1)$。给定 $1 \leqslant a_1 < a_2 < \cdots < a_m \leqslant n$，利用**容斥原理**计算 $[n]$ 的在且仅在所有 $a_i$ 处“下降”排列的数量。（20分）

5. 回忆：Konig 定理指的是在二部图 $G$ 中，最大的匹配数等于最小的顶点覆盖数。用 Hall 定理证明 Konig 定理。（20分）

6. （Bonus，10 分）集合 $P \subseteq S_n$ 称为是**逐对完备**的，若任意的二元组 $(i, j)$，$i \neq j$，$i, j \in [n]$，都存在 $\sigma \in P$ 使得在 $\sigma$ 的循环表示中，$i$ 在 $j$ 前面。（$i$ 在 $j$ 前面的意思指的是，比如 $(1324) \in S_4$，则 $3$ 在 $2$ 前面，$4$ 在 $1$ 前面）进一步，$P$ 称为极小的，若 $P$ 的任意真子集不是逐对完备的。证明：对任意的极小逐对完备集合 $P \subseteq S_n$，有 $|P| \leqslant \left\lfloor \dfrac{n^2}{4} \right\rfloor$，$\forall n \geqslant 4$。
