---
title: "2018 年秋季学期算法基础期末试卷（回忆版）"
---

# 2018 年秋季学期算法基础期末试卷（回忆版）

<div class="exam-links">

[下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/algorithms/pdf/2018-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/algorithms/latex/2018-fall-final/2018-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<h2 class="unnumbered" id="一简答题4-times-5">一、简答题（4 <span class="tex-math">\times</span> 5%）</h2>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>写出快速排序和归并排序的最坏时间复杂度，说明为什么实际应用更多使用快速排序而不是归并排序。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>对于 <span class="tex-math">n</span> 个元素的二叉堆和二项堆，分别对于哪个操作更具有时间优势？</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>说明动态规划解题的一般过程/步骤。</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>MR 算法对于一般的伪素数检测算法作了哪些改进措施？</p>
</dd>
</dl>
<h2 class="unnumbered" id="二计算题4-times-10">二、计算题（4 <span class="tex-math">\times</span> 10%）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p><span class="tex-math">T(n)=T(2n/3)+1</span>，求解 <span class="tex-math">T(n)</span>。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>求解线性同余方程组：<span class="tex-math">X\equiv 4 \pmod 5</span>，<span class="tex-math">X\equiv 5 \pmod{11}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>用动态规划方法计算下面多段图 <span class="tex-math">s</span> 到 <span class="tex-math">t</span> 的最短路径，给出计算过程。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2018-fall-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>0-1 背包问题中，如果所有物品按价值递增的顺序和按重量递减的顺序是一样的，则可以贪心地选择价值率最高的物品，证明贪心解就是最优解。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>Kruskal 算法的贪心策略是什么？用该算法求下图的最小生成树。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>该算法需要合并操作，应该用我们学过的哪种数据结构来实现？</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2018-fall-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>

## 三、设计题（15% + 15% + 10%）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写出递归版本的二分查找，在 <span class="tex-math">A[1..n]</span> 上查找 <span class="tex-math">x</span>，不存在返回 0，并分析时间复杂度。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">A[1..n]</span> 为数组，其中 <span class="tex-math">1\le A[i]\le n+1</span>，且每个元素都不相同，即数组中缺失了一个数，在使用 <span class="tex-math">O(1)</span> 额外空间的条件下，</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>若数组已有序，设计算法在 <span class="tex-math">O(\lg n)</span> 时间找到这个缺失的数，并写出伪代码；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>若数组无序，设计算法在 <span class="tex-math">O(n)</span> 时间找出缺失的数，只需要说明算法的思想。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对于字符串匹配</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>课堂上学过的最坏时间复杂度为线性时间的算法有哪些？</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>之前的匹配算法都是严格匹配，现在考虑 1-缺陷匹配，即允许最多一个字符不同（海明距离为 1），设计有效算法实现找出所有的 1-缺陷匹配，并给出时间复杂度（有效算法即非朴素算法）。</p>
</dd>
</dl>
</dd>
</dl>
</div>
