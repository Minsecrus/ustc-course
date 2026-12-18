---
title: "2024 年秋季学期组合学期末试卷"
---

# 2024 年秋季学期组合学期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/combinatorics/pdf/2024-fall-final.pdf) · [⬇️ 下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/combinatorics/pdf/2024-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/combinatorics/latex/2024-fall-final/2024-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/combinatorics/raw/2024-fall-final.pdf) · [🗂️ 原合集（第 4-5 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/combinatorics/raw/combinatorics-collection-2016-2024.pdf)

</div>

## 第一题（15 分）

<div class="exam-body" v-pre>
<p>(1) 将完全图 <span class="tex-math">K_6</span> 的各边划分成四个三角形和一个完美匹配。</p>
<p>(2) 设有一个对称设计 <span class="tex-math">(v,k,\lambda)</span>。若 <span class="tex-math">v&gt;2k</span>，证明：<span class="tex-math">k&gt;2\lambda</span>。</p>
</div>

## 第二题（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\mathcal{F}\subset 2^{[n]}</span>（<span class="tex-math">[n]:=\{1,2,\dots,n\}</span>）是一个集族。同时，不存在 <span class="tex-math">t+1</span> 个集合 <span class="tex-math">F_i\in\mathcal{F}</span> (<span class="tex-math">\forall i=0,1,2,\dots t</span>)，让 <span class="tex-math">F_0\subsetneqq F_1\subsetneqq\ldots\subsetneqq F_t</span>。设 <span class="tex-math">\pi</span> 是 <span class="tex-math">[n]</span> 的某个循环。</p>
<p>(1) 证明：若 <span class="tex-math tex-display">\mathcal{F}_\pi=\{A\in\mathcal{F}\mid A\text{的元素连续地落在循环 }\pi\text{ 上}\},</span> 则 <span class="tex-math tex-display">\sum_{A\in\mathcal{F}_\pi}\frac{1}{|A|!\,(n-|A|)!}\le\sum_{i=1}^{t}\frac{n}{k_i!\,(n-k_i)!},</span> 其中 <span class="tex-math">k_1,\dots,k_t</span> 是互不相同且让 <span class="tex-math">\sum_{i=1}^{t}\binom{n}{k_i}</span> 最大的 <span class="tex-math">t</span> 个数。</p>
<p>(2) 证明： <span class="tex-math tex-display">|\mathcal{F}|\le\sum_{i=1}^{t}\binom{n}{k_i}.</span></p>
</div>

## 第三题（20 分）

<div class="exam-body" v-pre>
<p>设集族 <span class="tex-math">\mathcal{F}\subset\binom{[n]}{3}</span>，且 <span class="tex-math">\forall i\in[n]</span>，<span class="tex-math">\mathcal{F}</span> 中恰好有 <span class="tex-math">d</span> 个集合含有 <span class="tex-math">i</span>。证明：存在集合 <span class="tex-math">A\subset[n]</span>，让 <span class="tex-math">|A|\ge\frac{2n}{3\sqrt{d}}</span> 且 <span class="tex-math">A</span> 不包含 <span class="tex-math">\mathcal{F}</span> 中任何集合。</p>
</div>

## 第四题（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">m(n)</span> 为：在 <span class="tex-math">n</span> 维空间的单位球面 <span class="tex-math">S^{n-1}:=\{z\mid z\in\mathbb{R}^n,\ \|z\|=1\}</span> 上满足两两之间的距离属于某个二元集合 <span class="tex-math">\{a,b\}</span> 的点集的最大可能大小。</p>
<p>证明： <span class="tex-math tex-display">m(n)\in\left[\binom{n+1}{2},\frac{n(n+3)}{2}\right].</span></p>
</div>

## 第五题

<div class="exam-body" v-pre>
<p>对所有 <span class="tex-math">m\ge 2</span>，判断以下命题对错：</p>
<p>命题：存在偏序集合 <span class="tex-math">(P,\preceq)</span> 让 <span class="tex-math">P</span> 大小为 <span class="tex-math">m</span>，且 <span class="tex-math">P</span> 可以划分为两个链 <span class="tex-math">C_1,C_2</span>（允许其中一个是空集）的不交并，但不能在划分为两个链 <span class="tex-math">D_1,D_2</span>（允许其中一个是空集）的不交并的同时使得 <span class="tex-math">D_1</span> 是 <span class="tex-math">P</span> 的最长链。</p>
</div>

## 第六题（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\mathcal{F}\subset\binom{[n]}{k}</span> 是相交集族（也即 <span class="tex-math">\forall A,B\in\mathcal{F}</span>，<span class="tex-math">|A\cap B|\ge 1</span>，<span class="tex-math">|A|=|B|=k</span>），倘若它是极大的（也即：对 <span class="tex-math">\forall Q\in\binom{[n]}{k}-\mathcal{F}</span>，都有 <span class="tex-math">Q\cup\mathcal{F}</span> 不是相交集），证明 <span class="tex-math tex-display">|\mathcal{F}|\ge\frac{\binom{n}{k}}{1+\binom{n-k}{k}}.</span></p>
</div>

## 第七题（附加题，10 分）

<div class="exam-body" v-pre>
<p>设图 <span class="tex-math">G</span> 满足 <span class="tex-math">\chi(G)=k\ge 1</span>，证明：任意的使得同颜色的点互不相连的 <span class="tex-math">k</span> 种颜色的染色下，存在路 <span class="tex-math">v_1-v_2-\ldots-v_k</span>，让 <span class="tex-math">\{v_i\}_{i=1}^{k}</span> 被染不同颜色。</p>
</div>
