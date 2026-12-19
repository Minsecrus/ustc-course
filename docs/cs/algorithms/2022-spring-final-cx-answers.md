---
title: "2022 年春季学期算法基础期末试卷（陈雪班，回忆版）参考解答"
---

# 2022 年春季学期算法基础期末试卷（陈雪班，回忆版）参考解答

<div class="exam-links">

[试题](/cs/algorithms/2022-spring-final-cx) / **答案** / [试题+答案](/cs/algorithms/2022-spring-final-cx-with-answers) · [下载 PDF（47 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/algorithms/pdf/2022-spring-final-cx-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/algorithms/latex/2022-spring-final-cx/2022-spring-final-cx.tex)

</div>

## 一、选择/判断题

<div class="exam-body" v-pre>
<p><strong>判断题</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>不可判定，其取反就是 <span class="tex-math">\mathit{EMPTY}</span> 问题的解。</p>
</dd>
</dl>
<p><span class="exam-recall-note">（回忆版注：后面几个判断题回忆者已忘记。）</span></p>
<p><strong>选择题</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>全选。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>小心惯性思维，一个点也是一个连通分量，不要数漏。</p>
</dd>
</dl>
</div>

## 二、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>2.</span></dt>
<dd>
<p><span class="exam-no-ans">（暂无对应参考解答。）</span>（回忆者：不会，摆也。）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>取对数运行 Bellman-Ford。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>最大独立集 <span class="tex-math">S</span> = 补图中的 Clique = 原图中的 Vertex Cover 的补（也就是 <span class="tex-math">V-S</span>）= 二分图最大匹配。</p>
<p>作业有后面那部分的算法，我直接用了。不会的可以上网搜。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>我猜正解是 R-K，但是考场上怕错，用 KMP 逐行匹配做的。KMP 在这个问题上不是最快的算法，因为无法利用前置匹配的结果。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>(1) <span class="tex-math">\mathit{Vertex}\text{-}\mathit{Cover} \le_P \mathit{Set}\text{-}\mathit{Cover}</span>。</p>
<p>(2) 首先它是一个 NP。其次 <span class="tex-math">\mathit{3SAT} \le_P \mathit{3SAT}\text{-}\mathit{TWICE}</span>。</p>
<p>网上有 Karp 规约的文章，就不班门弄斧了。</p>
</dd>
</dl>
</div>
