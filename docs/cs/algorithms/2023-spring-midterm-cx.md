---
title: "2023 年春季学期算法基础期中试卷（陈雪班）"
---

# 2023 年春季学期算法基础期中试卷（陈雪班）

<div class="exam-links">

**试题** / [答案](/cs/algorithms/2023-spring-midterm-cx-answers) / [试题+答案](/cs/algorithms/2023-spring-midterm-cx-with-answers) · [下载 PDF（57 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/algorithms/pdf/2023-spring-midterm-cx.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/algorithms/latex/2023-spring-midterm-cx/2023-spring-midterm-cx.tex)

</div>

<div class="exam-body" v-pre>
<p>先白送 10 分（加一下可以发现下面的题总分只有 90）。</p>
<dl class="exam-list">
<dt><span>题目 1.</span></dt>
<dd>
<p>下列正确的有（3 分）：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">n2^{\sqrt{\log n}}=n^{1+o(1)}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">n^4=\Omega(n)</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">n^2=O(n^3+2^n)</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">n=\Theta(2^n)</span></p>
</dd>
</dl>
</dd>
<dt><span>题目 2.</span></dt>
<dd>
<p>下列正确的有（3 分）：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">T(n)=2T(n/2)+n\log n\Longrightarrow T(n)=\Theta(n\log^2 n)</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">T(n)=T(n-1)+n^3\Longrightarrow T(n)=\Theta(n^4)</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">T(n)=9T(n/3)+n^2\Longrightarrow T(n)=\Theta(n^3)</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">T(n)=\sqrt{n}\,T(\sqrt{n})+n\Longrightarrow T(n)=\Theta(n\log n)</span></p>
</dd>
</dl>
</dd>
<dt><span>题目 3.</span></dt>
<dd>
<p>往大小为 <span class="tex-math">n</span> 的哈希表中插入元素，当插入元素冲突概率达到 10% 时，对插入元素数量的估计准确的是（2 分）：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\Theta(1)</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\Theta(\sqrt{n})</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\Theta(n/\log n)</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\Theta(n)</span></p>
</dd>
</dl>
</dd>
<dt><span>题目 4.</span></dt>
<dd>
<p>红黑树可在 <span class="tex-math">O(\log n)</span> 内支持的操作有（2 分）：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>查找最大最小值</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>删除指定的元素</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>删除第 <span class="tex-math">k</span> 大的元素</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>合并两棵红黑树</p>
</dd>
</dl>
</dd>
<dt><span>题目 5.</span></dt>
<dd>
<p>证明：对 <span class="tex-math">n</span> 个元素执行快速排序算法递归树的树高为 <span class="tex-math">O(\log n)</span> 级别。（10 分）</p>
</dd>
<dt><span>题目 6.</span></dt>
<dd>
<p>Hadamard 变换：</p>
<p>有一长度为 <span class="tex-math">2^n</span> 的数列 <span class="tex-math">x(0\sim 2^n-1)</span>，对其执行 Hadamard 变换得到 <span class="tex-math">\hat{x}(0\sim 2^n-1)</span>。 <span class="tex-math tex-display">\hat{x}(v)=\sum_{u\in\{0,1\}^n}(-1)^{\langle v,u\rangle}x(u)</span> 其中 <span class="tex-math">\langle v,u\rangle</span> 表示两个向量的内积： <span class="tex-math tex-display">\langle v,u\rangle=\sum_{i=1}^{n}v_i\cdot u_i</span> 设计算法快速执行 Hadamard 变换。（15 分）</p>
</dd>
<dt><span>题目 7.</span></dt>
<dd>
<p>两个长度为 <span class="tex-math">n</span> 的序列 <span class="tex-math">x_1,x_2,\dots,x_n</span> 与 <span class="tex-math">w_1,w_2,\dots,w_n</span>。设计算法求如下两个函数的最小值：（25 分） <span class="tex-math tex-display">\begin{gather*}
f_1(y)=\sum_{i=1}^{n}w_i(y-x_i)^2\\
f_2(y)=\sum_{i=1}^{n}w_i|y-x_i|
\end{gather*}</span></p>
</dd>
<dt><span>题目 8.</span></dt>
<dd>
<p>一棵大小为 <span class="tex-math">n</span> 的树 <span class="tex-math">T</span>，根节点为 root。一个节点 <span class="tex-math">u</span> 的权值为 <span class="tex-math">u.w</span>，孩子序列为 <span class="tex-math">u.child</span>。设计算法求树的最大带权—<span class="tex-math">d</span> 独立集（一个点集合其中两两点距离不小于 <span class="tex-math">d</span>，集合的权值为内部所有点权值之和，要求权值最大的这样的集合）。（15 分）</p>
</dd>
<dt><span>题目 9.</span></dt>
<dd>
<p>一个长度为 <span class="tex-math">n</span> 的序列 <span class="tex-math">a_1,a_2,\dots,a_n</span>，设计算法求长度为 <span class="tex-math">k</span> 的严格递增子序列的个数。（15 分）</p>
</dd>
</dl>
</div>
