---
title: "2022 年春季学期算法基础期中试卷（陈雪班，回忆版）及参考解答"
---

# 2022 年春季学期算法基础期中试卷（陈雪班，回忆版）及参考解答

<div class="exam-links">

[试题](/cs/algorithms/2022-spring-midterm-cx) / [答案](/cs/algorithms/2022-spring-midterm-cx-answers) / **试题+答案** · [下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/algorithms/pdf/2022-spring-midterm-cx-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/algorithms/latex/2022-spring-midterm-cx/2022-spring-midterm-cx.tex)

</div>

## 一、选择题

<div class="exam-body" v-pre>
<p>共五道选择题，考查小引理的简单使用，例如红黑树黑高和节点度的关系，不会很偏。<span class="exam-recall-note">（回忆版注：回忆者未记起具体题目。）</span></p>
<p><strong>【解答】</strong> 不偏不代表不难，这个中心思想贯穿以下全文。</p>
</div>

## 二、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>给定有序序列 <span class="tex-math">a_{1\ldots n}</span>，<span class="tex-math">b_{1\ldots n}</span>，设计算法在 <span class="tex-math">O(\log n)</span> 时间内找到第 <span class="tex-math">n</span> 大元素。即，subject to <span class="tex-math">k = \mathit{Merge}(a,b)[n]</span>。</p>
<p><strong>【解答】</strong> 有递归和二分两种方法。我只想到了二分。假设 <span class="tex-math">a_{n/2} &gt; b_{n/2}</span>，那么最大元素一定介于 <span class="tex-math">a_{n/2\ldots n}</span> 与 <span class="tex-math">b_{1\ldots n/2}</span> 之间，移动指针即可。</p>
<p>由于在两个数组上跑，需要稍微注意一点细节。我是最后想出来的，没太管好像也没怎么扣分。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>给定序列 <span class="tex-math">a</span>，统计 <span class="tex-math tex-display">\text{count } (\mathrm{i},\mathrm{j},\mathrm{k}),\ \text{subject to}\quad
i&lt;j&lt;k \wedge a[i]&lt;a[j] \wedge a[i]&gt;a[k].</span> <span class="exam-recall-note">（回忆版注：回忆者未写明本题的复杂度要求；与之对比的作业题要求 <span class="tex-math">O(N\log N)</span>。）</span></p>
<p><strong>【解答】</strong> 这位更是重量级。</p>
<p>首先是一道作业题供大家欣赏：给定序列 <span class="tex-math">A</span>，在 <span class="tex-math">O(n\log n)</span> 时间内计算逆序数 <span class="tex-math">\sigma(A)</span>。使用归并可以巧妙地解决这道题。对我来说属于是有点有趣，仔细想也许能想出来的地步。</p>
<p>此题还有第二问： <span class="tex-math tex-display">\text{count } (\mathrm{i},\mathrm{j},\mathrm{k}),\ \text{subject to}\quad
i&lt;j&lt;k \wedge a[i]&lt;a[j] \wedge a[j]&gt;a[k],</span> 要求复杂度亦为 <span class="tex-math">O(N\log N)</span>。</p>
<p>作业没写出来，看了答案，大为震撼。具体来说，你需要在归并的时候，统计所有 <span class="tex-math">a[i]&lt;a[j]</span> 以及 <span class="tex-math">a[j]&gt;a[k]</span> 的个数，然后将它们依 <span class="tex-math">j</span> 乘起来，即 <span class="tex-math tex-display">\mathit{count} = \sum_j I(a[i]&lt;a[j]) * I(a[j]&gt;a[k]),</span> <span class="tex-math">I</span> 表示符合这个关系式的个数，我们约定 <span class="tex-math">i&lt;j&lt;k</span>。</p>
<p>现在属于看答案能看懂的范畴。让我们看看考题（即本题）：看仔细了，只有最后一个条件变了一点点，但是问题的性质变了亿点点。</p>
<p>作业题中的<strong>信息</strong>是<em>完全分治</em>的，即你一旦选定 <span class="tex-math">j</span>，所有 <span class="tex-math">i,k</span> 是不是正好就全部被隔开？可是考题变了，现在你不管选定哪个，都无法完全分治，则简单归并彻底失效。</p>
<p>其解决方法很复杂，简单来说，我们统计 <span class="tex-math">I_{i&lt;j}, I_{i&gt;k}, I_{k&lt;j}, I_{k&gt;j}\ldots\ldots</span>，总而言之，统计所有的<em>序对</em>。序对分为<em>顺序对</em>和<em>逆序对</em>，然后我们通过线性组合顺序对和逆序对的方式来表示出上面这个数（被称为领奖台数，因为正好中间最高，左边比右边高）。</p>
<p>此题值得一做。它还能进一步推广至多元序对以及任意序数的统计效率。是否都是 <span class="tex-math">O(n\log n)</span>？我猜测是的，因为可以在有限时间内用二元序对线性组合出任何序，而二元序对可以通过归并求出。</p>
<p>此题还说明了 <span class="tex-math">O(N\log N)</span> 统计数据能力的极限在哪里，对于理解算法大有裨益。</p>
</dd>
<dt><span>3–5.</span></dt>
<dd>
<p>第 3～5 题。<span class="exam-recall-note">（回忆版注：回忆者未记录题干，仅称"好像都是普通的 DP 或者贪心"。）</span></p>
<p><strong>【解答】</strong> 好像都是普通的 DP 或者贪心。Q5 遗憾写错，因本人先入为主想去套作业的贪心思路：先变成 Decision Problem，然后去贪这个判定问题的 Boundary。</p>
<p>这是一个非常有用的方法，顺带一提。在处理很麻烦的问题时（比如某些 NPC 的特例，可用 P 算法解决）很有用。然而考试一般都是 <span class="tex-math">O(N)</span> 的贪心，变成判定问题往往更麻烦了，因为判定问题自己起码是个 <span class="tex-math">O(N)</span>。</p>
<p>一般数组上贪心三条路：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>顺序贪。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>变成前缀和，再顺序贪。子数组和问题。这题比顾乃杰讲得好太多，我之前上 gnj 的课就没弄明白过。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>倒序贪。LCS，schedule 问题（这个算是倒着的顺序贪）。</p>
</dd>
</dl>
<p>然后就是不要死记硬背那个最优性原理。陈雪老师好就好在不纠结这些无聊的细节。有时候过于关注这个会导致妨碍对于问题的本质考量。</p>
<p>最后，前半学期的算法就是，OBS，lemma，key OBS，powerful lemma，再加上一点 trick 和 magic，Bingo，你做出来了。</p>
<p>学会了吗？</p>
</dd>
</dl>
</div>
