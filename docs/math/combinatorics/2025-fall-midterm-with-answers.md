---
title: "2025 年秋季学期组合学期中试卷（回忆版）及参考解答"
---

# 2025 年秋季学期组合学期中试卷（回忆版）及参考解答

<div class="exam-links">

阅读：[试题](/math/combinatorics/2025-fall-midterm) / [答案](/math/combinatorics/2025-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/combinatorics/pdf/2025-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（52 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/combinatorics/pdf/2025-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/combinatorics/latex/2025-fall-midterm/2025-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/combinatorics/raw/2025-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>算两个简单的组合数表达式，其中一个是 <span class="tex-math">\sum_{k=0}^{n}k^2\binom{n}{k}</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>？（回忆版此题内容缺失）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>计算圆周上 <span class="tex-math">n</span> 个点 non-crossing 配对的个数.</p>
<p><strong>【解答】</strong> 卡特兰数.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>计数将 <span class="tex-math">[n]</span> 排成一列且在排列中不出现 <span class="tex-math">(i,i+1)</span> 的排列数.</p>
<p><strong>【解答】</strong> 使用容斥原理，在有 <span class="tex-math">k</span> 对 <span class="tex-math">(i,i+1)</span> 时，相当于对 <span class="tex-math">n-k</span> 个对象进行排列.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>一族集合每一个大小都是 <span class="tex-math">k</span>，两两之间有交，并且这些两两之交互相没有包含关系，求证集合数至多是 <span class="tex-math">1+\binom{k}{[k/2]}</span>.</p>
<p><strong>【解答】</strong> 取出一个集合 <span class="tex-math">A</span>，对剩下集合与 <span class="tex-math">A</span> 的交集使用 Sperner 定理.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">PG(q)</span> 中无三点共线的集合至多为 <span class="tex-math">q+2</span> 元，进一步当 <span class="tex-math">q</span> 为奇数时，无三点共线的集合最多为 <span class="tex-math">q+1</span> 元的.</p>
<p><strong>【解答】</strong> 根据 Design 的定义就能得到 <span class="tex-math">q+2</span>. 对于 <span class="tex-math">q</span> 为奇数，假设有 <span class="tex-math">q+2</span> 元，考虑计数 <span class="tex-math tex-display">r=\#\{(a_1,a_2,b): a_1,a_2\in S,\ b\notin S,\ \text{三点共线}\},</span> 会有 <span class="tex-math tex-display">\binom{q+2}{2}(q-1)\le r\le\left[\frac{q+2}{2}\right](q^2-1).</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>给出两族不同的的显式构造，使得图是 <span class="tex-math">C_4</span>-free 的并且 <span class="tex-math">|E(G)|\sim\frac{1}{2}n^{3/2}</span>.</p>
<p><strong>【解答】</strong> 一个构造 <span class="tex-math">\mathbb{F}_p^{*}\times\mathbb{F}_p</span> 在讲义 Turan Type Problem 一节，其中提及 There are several other constructions by using projective planes and Sidon sets.</p>
</dd>
</dl>
</div>
