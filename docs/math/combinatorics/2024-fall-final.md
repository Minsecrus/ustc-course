---
title: "2024 年秋季学期组合学期末试卷"
---

# 2024 年秋季学期组合学期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/combinatorics/pdf/2024-fall-final.pdf) · [⬇️ 下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/combinatorics/pdf/2024-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/combinatorics/latex/2024-fall-final/2024-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/combinatorics/raw/2024-fall-final.pdf) · [🗂️ 原合集（第 4-5 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/combinatorics/raw/combinatorics-collection-2016-2024.pdf)

</div>

## 第一题（15 分）

(1) 将完全图 $K_6$ 的各边划分成四个三角形和一个完美匹配。

(2) 设有一个对称设计 $(v,k,\lambda)$。若 $v>2k$，证明：$k>2\lambda$。

## 第二题（20 分）

设 $\mathcal{F}\subset 2^{[n]}$（$[n]:=\{1,2,\dots,n\}$）是一个集族。同时，不存在 $t+1$ 个集合 $F_i\in\mathcal{F}$ ($\forall i=0,1,2,\dots t$)，让 $F_0\subsetneqq F_1\subsetneqq\ldots\subsetneqq F_t$。设 $\pi$ 是 $[n]$ 的某个循环。

(1) 证明：若

$$
\mathcal{F}_\pi=\{A\in\mathcal{F}\mid A\text{的元素连续地落在循环 }\pi\text{ 上}\},
$$

则

$$
\sum_{A\in\mathcal{F}_\pi}\frac{1}{|A|!\,(n-|A|)!}\le\sum_{i=1}^{t}\frac{n}{k_i!\,(n-k_i)!},
$$

其中 $k_1,\dots,k_t$ 是互不相同且让 $\sum_{i=1}^{t}\binom{n}{k_i}$ 最大的 $t$ 个数。

(2) 证明：

$$
|\mathcal{F}|\le\sum_{i=1}^{t}\binom{n}{k_i}.
$$

## 第三题（20 分）

设集族 $\mathcal{F}\subset\binom{[n]}{3}$，且 $\forall i\in[n]$，$\mathcal{F}$ 中恰好有 $d$ 个集合含有 $i$。证明：存在集合 $A\subset[n]$，让 $|A|\ge\frac{2n}{3\sqrt{d} }$ 且 $A$ 不包含 $\mathcal{F}$ 中任何集合。

## 第四题（15 分）

设 $m(n)$ 为：在 $n$ 维空间的单位球面 $S^{n-1}:=\{z\mid z\in\mathbb{R}^n,\ \|z\|=1\}$ 上满足两两之间的距离属于某个二元集合 $\{a,b\}$ 的点集的最大可能大小。

证明：

$$
m(n)\in\left[\binom{n+1}{2},\frac{n(n+3)}{2}\right].
$$

## 第五题

对所有 $m\ge 2$，判断以下命题对错：

命题：存在偏序集合 $(P,\preceq)$ 让 $P$ 大小为 $m$，且 $P$ 可以划分为两个链 $C_1,C_2$（允许其中一个是空集）的不交并，但不能在划分为两个链 $D_1,D_2$（允许其中一个是空集）的不交并的同时使得 $D_1$ 是 $P$ 的最长链。

## 第六题（10 分）

设 $\mathcal{F}\subset\binom{[n]}{k}$ 是相交集族（也即 $\forall A,B\in\mathcal{F}$，$|A\cap B|\ge 1$，$|A|=|B|=k$），倘若它是极大的（也即：对 $\forall Q\in\binom{[n]}{k}-\mathcal{F}$，都有 $Q\cup\mathcal{F}$ 不是相交集），证明

$$
|\mathcal{F}|\ge\frac{\binom{n}{k} }{1+\binom{n-k}{k} }.
$$

## 第七题（附加题，10 分）

设图 $G$ 满足 $\chi(G)=k\ge 1$，证明：任意的使得同颜色的点互不相连的 $k$ 种颜色的染色下，存在路 $v_1-v_2-\ldots-v_k$，让 $\{v_i\}_{i=1}^{k}$ 被染不同颜色。
