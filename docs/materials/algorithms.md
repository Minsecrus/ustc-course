---
pageClass: material-page
title: "算法基础期中真题导读"
---

# 算法基础期中真题导读

<div class="exam-links">

[全部资料](/materials/) · [算法基础](/cs/algorithms/) · [下载 PDF（76 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/guides/pdf/algorithms.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/guides/algorithms.tex)

</div>

> **导读**　结合 2023 年春期中卷，推算递归树的代价、红黑树的排名与随机快排的期望树高。 本站按历年试卷编写，题号对应文中链接的版本。

<div class="exam-body" v-pre>
<p>打开 <a href="../cs/algorithms/2023-spring-midterm-cx">2023 年春季期中卷（陈雪班）</a>，先做第 2、4、5 题。每题写下复杂度后，再补一句话说明它为什么成立。三题分别要看递归树每层的代价、树中维护的信息，以及选取主元的方式。</p>
</div>

## 第 2 题　递归树的每一层都一样贵吗？

<div class="exam-body" v-pre>
<p>比较选项 1 和选项 3 时，先算一整层的工作量。假设规模为相应底数的整数次幂，<span class="tex-math">T(1)=\Theta(1)</span>，从第 0 层开始计数。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><strong>选项 1</strong>　<span class="tex-math">T(n)=2T(n/2)+n\log_2 n</span>。第 <span class="tex-math">i</span> 层有 <span class="tex-math">2^i</span> 个子问题，每个规模为 <span class="tex-math">n/2^i</span>，这一层除递归调用外的代价为 <span class="tex-math">n(\log_2 n-i)</span>。逐层相加得到等差数列，总时间为 <span class="tex-math">\Theta(n\log^2 n)</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>选项 3</strong>　<span class="tex-math">T(n)=9T(n/3)+n^2</span>。第 <span class="tex-math">i</span> 层的代价为 <span class="tex-math">9^i(n/3^i)^2=n^2</span>。共有 <span class="tex-math">\log_3 n</span> 层内部结点，叶子总成本为 <span class="tex-math">\Theta(n^2)</span>，所以总时间为 <span class="tex-math">\Theta(n^2\log n)</span>。参考解答对此选项有勘误。</p>
</dd>
</dl>
<p><strong>再练一次。</strong> <a href="../cs/algorithms/2018-fall-midterm">2018 年秋季期中回忆版</a> 的第二大题第 1 小题用了选项 1 的递归式。盖住上面的推导，试着用 <span class="tex-math">n=8</span> 算出三层内部结点的代价，依次应为 24、16、8。</p>
</div>

## 第 4 题　红黑树里怎么找第 k 大？

<div class="exam-body" v-pre>
<p>平衡性保证从根到叶的路径长为 <span class="tex-math">O(\log n)</span>。查最大值可以一直向右走。查第 <span class="tex-math">k</span> 大还需要知道右子树中有多少个元素。</p>
<p>假设键互异，排名从 1 开始，每个结点都维护自己的子树大小。设当前结点的右子树有 <span class="tex-math">r</span> 个结点。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;">条件</th>
<th style="text-align: left;">下一步</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><span class="tex-math">k\le r</span></td>
<td style="text-align: left;">到右子树继续找第 <span class="tex-math">k</span> 大</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">k=r+1</span></td>
<td style="text-align: left;">返回当前结点</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">k&gt;r+1</span></td>
<td style="text-align: left;">到左子树找第 <span class="tex-math">k-r-1</span> 大</td>
</tr>
</tbody>
</table>
</div>
<p>例如，根的右子树有 3 个结点，找第 6 大就要去左子树找第 2 大。删除时还要更新沿途和旋转涉及的结点大小，才能继续支持对数时间的按排名删除。</p>
<p><strong>换个方向。</strong> 再看 <a href="../cs/algorithms/2018-fall-midterm">2018 年秋季期中回忆版第三大题第 1 小题第（2）问</a>。把目标改为第 <span class="tex-math">k</span> 小，并说明数组元素经常变化时，如何维护树中的计数。</p>
</div>

## 第 5 题　快速排序的树高取决于什么？

<div class="exam-body" v-pre>
<p>先用排好序且键互异的数组试一下。如果每次都选首元素为主元，子问题规模会从 <span class="tex-math">n</span> 降到 <span class="tex-math">n-1</span>，再降到 <span class="tex-math">n-2</span>，最坏树高为 <span class="tex-math">\Theta(n)</span>。</p>
<p>若每次都在当前子数组中均匀随机选择主元，键互异时的<strong>期望树高</strong>为 <span class="tex-math">O(\log n)</span>。写证明时，左右子树里较高的一棵决定当前树高。即便知道两棵子树各自的期望高度，也不能直接取其中较大值充当最大高度的期望。</p>
<p><strong>证明提示。</strong> 设树高为 <span class="tex-math">H_n</span>。若能先证 <span class="tex-math">\mathbb E[2^{H_n}]\le Cn^3</span>（<span class="tex-math">n\ge1</span>），利用对数函数的凹性就可以收尾。</p>
<p><span class="tex-math tex-display">\mathbb E[H_n]\le \log_2\mathbb E[2^{H_n}]
\le \log_2 C+3\log_2 n.</span></p>
<p>做完后对照 <a href="../cs/algorithms/2023-spring-midterm-cx-answers">2023 年春季期中参考解答</a>，检查第 4 题是否写出维护的字段，第 5 题是否交代随机性来自哪里。</p>
</div>
