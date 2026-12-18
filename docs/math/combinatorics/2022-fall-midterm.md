---
title: "2022 年秋季学期组合学期中试卷"
---

# 2022 年秋季学期组合学期中试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/combinatorics/pdf/2022-fall-midterm.pdf) · [⬇️ 下载 PDF（53 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/combinatorics/pdf/2022-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/combinatorics/latex/2022-fall-midterm/2022-fall-midterm.tex) · [🗂️ 原合集（第 1 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/combinatorics/raw/combinatorics-collection-2016-2024.pdf)

</div>

1. 证明如下的恒等式：

   - (1) $\displaystyle \sum_{i=0}^{n} \binom{n}{i}^{2} = \binom{2n}{n}$.
   - (2) $\displaystyle \sum_{i=0}^{20} (-1)^i \binom{50}{i}\binom{50-i}{20-i} = 0$.

2. 某校的数学系有 $n$ 位教授和 $2n$ 门课程。每一个学期中每一位教授负责教授两门课。在秋季学期，有多少种分配课程的办法？在次年的春季学期，若教授们都不想教与秋季完全相同的两门课，有多少种分配课程的办法？

3. 设 $\Omega$ 是背景集合，令 $A_1, A_2, \cdots, A_n$ 是 $n$ 个任意子集。令 $T$ 是以 $[n]$ 为顶点集的任意树。证明如下的等式恒成立：

   $$
   \left|\bigcup_{i=1}^{n} A_i\right| \leqslant \sum_{i=1}^{n} |A_i| - \sum_{ij \in E(T)} \Bigl|A_i \bigcap A_j\Bigr|.
   $$

   此处 $ij \in E(T)$ 指的是 $T$ 上连接点 $i$ 和 $j$ 的边。

4. 证明对任意的 $k \geqslant 2$，存在 $n_0 = n_0(k)$ 使得任意 $[n_0]$ 的 $k-$ 染色包含三个不同的数字 $1 \leqslant a, b, c \leqslant n_0$，其同色并满足 $a \cdot b = c$。

5. 证明如下陈述：

   - (1) 证明任意的二部图存在一个能够覆盖一个部中最大度数点的配对。
   - (2) 一个 $n \times n$ 的表格填满了 $0$ 和 $1$，且这填法满足：任选 $n$ 个两两不同行且两两不同列的格子，则至少有一个格子含有 $1$。证明：可以找到 $i$ 个行，$j$ 个列，使得 $i + j \geqslant n + 1$ 且它们的交只含有 $1$。

6. $n$ 元集合 $X$ 的子集族 $\mathcal{B}$ 称为是 Cross-Cut 的，若任意 $X$ 的子集可以和 $\mathcal{B}$ 中至少一个元素比较（即：包含或被包含）。设 $\mathcal{B}$ 是极小 Cross-Cut（即：$\mathcal{B}$ 是一个 Cross-cut 但任意真子集都不是 Cross-Cut），证明：

   $$
   |\mathcal{B}| \leqslant \binom{n}{\lfloor \frac{n}{2} \rfloor}.
   $$

   提示：基于 $\mathcal{B}$ 构造独立系。
