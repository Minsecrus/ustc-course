---
title: "2018 年秋季学期算法基础期中试卷（回忆版）"
---

# 2018 年秋季学期算法基础期中试卷（回忆版）

<div class="exam-links">

[下载 PDF（64 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/algorithms/pdf/2018-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/algorithms/latex/2018-fall-midterm/2018-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<h2 class="unnumbered" id="一简答题2times-5">一、简答题（<span class="tex-math">2\times 5\%</span>）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>动态规划是一种分治方法，解释其时间性能优势体现在哪些方面？</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>构造一棵有 8 个（内部）结点的红黑树，使该红黑树的高度达到极大值。</p>
</dd>
</dl>
<h2 class="unnumbered" id="二计算题3times-10">二、计算题（<span class="tex-math">3\times 10\%</span>）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求解递归式 <span class="tex-math">T(n)=2T(n/2)+n\log n</span> 的上界。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>Tom 教授为 <span class="tex-math">n\times n</span> 矩阵 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 相乘设计了一个分治算法，他将矩阵分解为 <span class="tex-math">a</span> 次 <span class="tex-math">4\times 4</span> 阶子矩阵相乘，其时间成本递归式为 <span class="tex-math">T(n)=aT(n/4)+O(n^2)</span>。如果要好于 Strassen 算法，<span class="tex-math">a</span> 应该小于多少？</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求 <span class="tex-math">\langle G,T,T,A,C,G\rangle</span> 和 <span class="tex-math">\langle C,T,G,A,C,T,G,T\rangle</span> 的一个 LCS（最长公共子序列），并给出其动态规划矩阵和用于构造解的附加信息矩阵和相关说明。</p>
</dd>
</dl>
<h2 class="unnumbered" id="三算法设计与分析题4times-15">三、算法设计与分析题（<span class="tex-math">4\times 15\%</span>）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>在无序数组 <span class="tex-math">A[1..n]</span> 中找第 <span class="tex-math">k</span> 小元素问题有许多实际需求考虑，试：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>如果需要 <span class="tex-math">m</span> 次找不同的第 <span class="tex-math">k</span> 小元素，可以先用 <span class="tex-math">O(n\log n)</span> 的时间的算法排序，然后再返回不同的第 <span class="tex-math">k</span> 小元素，分析 <span class="tex-math">m</span> 大于多少时，好于 <span class="tex-math">m</span> 次线性时间的基本算法单独调用代价？</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>如果数组元素经常有变动，用什么样数据结构来代替数组，并给出该数据结构设计。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对于可能有重复元素的有序数值数组 <span class="tex-math">A[1..n]</span>，要求在 <span class="tex-math">O(\log n)</span> 时间内完成：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>给出数组中所有等于 <span class="tex-math">x</span> 元素的下标范围并写出伪代码；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>查找数组元素在开区间 <span class="tex-math">(a,b)</span> 内的元素下标范围，并给出其伪代码。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>组合数 <span class="tex-math">C_n^m</span> 表示从 <span class="tex-math">n</span> 个物品中选出 <span class="tex-math">m</span> 的方式数，对计算公式 <span class="tex-math">C_n^m=C_{n-1}^m+C_{n-1}^{m-1}</span>，试完成：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求 <span class="tex-math">C_n^m</span> 值的时间 <span class="tex-math">T(n)=O(n*m)</span> 和空间 <span class="tex-math">S(n)=O(n*m)</span> 的动态规划算法及伪代码。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>如何将空间降为 <span class="tex-math">O(m)</span> 或 <span class="tex-math">O(n)</span>，请说明改进思想及其相应修改的伪代码。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>找出两个长度分别为 <span class="tex-math">m</span> 和 <span class="tex-math">n</span> 字符串序列的最长公共子串（子串为下标连续的子序列），试：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>先给出朴素算法的算法思想、伪代码及计算时间复杂度；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>再给出算法改进思路或一个更有效的算法。</p>
</dd>
</dl>
</dd>
</dl>
</div>
