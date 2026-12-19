---
title: "2022 年春季学期算法基础期末试卷（陈雪班，回忆版）及参考解答"
---

# 2022 年春季学期算法基础期末试卷（陈雪班，回忆版）及参考解答

<div class="exam-links">

[试题](/cs/algorithms/2022-spring-final-cx) / [答案](/cs/algorithms/2022-spring-final-cx-answers) / **试题+答案** · [下载 PDF（65 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/algorithms/pdf/2022-spring-final-cx-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/algorithms/latex/2022-spring-final-cx/2022-spring-final-cx.tex)

</div>

## 一、选择/判断题

<div class="exam-body" v-pre>
<p><strong>判断题</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>问题 <span class="tex-math">P</span>：给定程序 <span class="tex-math">M</span>，存在 <span class="tex-math">M(x)=1</span> 时输出 <span class="tex-math">1</span>。是否可判定？若可判定，给出计算复杂度。</p>
<p><strong>【解答】</strong> 不可判定，其取反就是 <span class="tex-math">\mathit{EMPTY}</span> 问题的解。</p>
</dd>
</dl>
<p><span class="exam-recall-note">（回忆版注：后面几个判断题回忆者已忘记。）</span></p>
<p><strong>选择题</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>单纯形法的解可能有：</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p>无解；</p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p>有解但无穷大；</p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p>有有限解。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 全选。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>图中有多少连通分量。<span class="exam-recall-note">（回忆版注：回忆者未画出原图。）</span></p>
<p><strong>【解答】</strong> 小心惯性思维，一个点也是一个连通分量，不要数漏。</p>
</dd>
</dl>
</div>

## 二、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>2.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明筛法求素数的复杂度为 <span class="tex-math">O(n\log\log n)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>是否有多项式素数测试算法？说明你的答案。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span>（回忆者：不会，摆也。）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求最小乘积路径，路径长均为正数。</p>
<p><strong>【解答】</strong> 取对数运行 Bellman-Ford。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求二分图上最大独立集。</p>
<p><strong>【解答】</strong> 最大独立集 <span class="tex-math">S</span> = 补图中的 Clique = 原图中的 Vertex Cover 的补（也就是 <span class="tex-math">V-S</span>）= 二分图最大匹配。</p>
<p>作业有后面那部分的算法，我直接用了。不会的可以上网搜。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>二维字符匹配。即给定 <span class="tex-math">T_{n_1\times n_2}</span> 与 <span class="tex-math">P_{m_1\times m_2}</span>。</p>
<p><strong>【解答】</strong> 我猜正解是 R-K，但是考场上怕错，用 KMP 逐行匹配做的。KMP 在这个问题上不是最快的算法，因为无法利用前置匹配的结果。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 Set-Cover 是 NP-Hard。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明 3SAT-TWICE 是 NPC。（3SAT-TWICE：每个文字及其否定文字<em>各自</em>至多出现两次。）</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) <span class="tex-math">\mathit{Vertex}\text{-}\mathit{Cover} \le_P \mathit{Set}\text{-}\mathit{Cover}</span>。</p>
<p>(2) 首先它是一个 NP。其次 <span class="tex-math">\mathit{3SAT} \le_P \mathit{3SAT}\text{-}\mathit{TWICE}</span>。</p>
<p>网上有 Karp 规约的文章，就不班门弄斧了。</p>
</dd>
</dl>
</div>
