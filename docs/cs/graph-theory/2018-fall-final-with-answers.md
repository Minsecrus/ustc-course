---
title: "2018 年秋季学期图论期末试卷（回忆版）及参考解答"
---

# 2018 年秋季学期图论期末试卷（回忆版）及参考解答

<div class="exam-links">

阅读：[试题](/cs/graph-theory/2018-fall-final) / [答案](/cs/graph-theory/2018-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/graph-theory/pdf/2018-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（66 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/graph-theory/pdf/2018-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/graph-theory/latex/2018-fall-final/2018-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/graph-theory/raw/2018-fall-final.pdf) · [🗂️ 原合集（第 23-29 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/graph-theory/raw/graph-theory-solutions-2018-2020-ppt.pdf) · [🗂️ 原合集（第 8-9 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/graph-theory/raw/graph-theory-solutions-2018-2020-md.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>给了一个带权有向图，求最大流并找一个最小截；把有向边改成无向边，再求一棵最小生成树。</p>
<p><strong>【解答】</strong> <strong>助教复习提要</strong>：考最大流算法，最大流最小截相等；求最小生成树（Kruskal 算法、Prime 算法（原文如此））。</p>
<p>助教复习课讲义所附最小生成树示例图（图 2.10：<span class="tex-math">G</span>）：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/graph-theory/2018-fall-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>已知一个图有 <span class="tex-math">1</span> 个 <span class="tex-math">8</span> 次顶、<span class="tex-math">6</span> 个 <span class="tex-math">6</span> 次顶、<span class="tex-math">8</span> 个 <span class="tex-math">4</span> 次顶，证明它不是平面图。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>举出一个 <span class="tex-math">5</span> 个顶的图，使得它添加任意一条边都是 Euler 图。（这题有问题）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明 <span class="tex-math">n \ge 5</span> 时，圈 <span class="tex-math">C_n</span> 的补图是 Hamilton 图。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>助教复习提要</strong>（针对 (1)、(3)）：考平面图的性质，Hamilton 图的判定。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>定理 6.5 (Dirac)：设 <span class="tex-math">G</span> 是简单图，且 <span class="tex-math">\nu(G) \ge 3</span>，<span class="tex-math">\delta(G) \ge \nu(G)/2</span>，则 <span class="tex-math">G</span> 是 Hamilton 图。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>引理 6.1：设 <span class="tex-math">G = (V, E)</span> 是简单图，<span class="tex-math">u, v</span> 是 <span class="tex-math">G</span> 的两个不相邻的顶点且 <span class="tex-math">\deg(u) + \deg(v) \ge \nu(G)</span>，则 <span class="tex-math">G</span> 是 Hamilton 图，当且仅当 <span class="tex-math">G + uv</span> 是 Hamilton 图。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>定理 6.6：简单图 <span class="tex-math">G</span> 是 Hamilton 图，当且仅当他的（原文如此）闭包 <span class="tex-math">c(G)</span> 是 Hamilton 图。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>定理 6.7：设 <span class="tex-math">\nu(G) \ge 3</span>，对 <span class="tex-math">G</span> 的任意一对顶点，若 <span class="tex-math">\deg(u) + \deg(v) \ge \nu(G)</span>，则 <span class="tex-math">G</span> 是 Hamilton 图。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>课本例 1.11。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设树的 <span class="tex-math">2, 3, \dots, k</span> 次顶的个数为 <span class="tex-math">n_2, n_3, \dots, n_k</span>，求一次顶的个数。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">n</span> 个顶的树的最大度数 <span class="tex-math">\Delta</span> 最小是多少？最大是多少？并求出最小和最大时对应什么树。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明树的最长轨的端点为叶。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>助教复习提要</strong>：考树的性质。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>已知有 <span class="tex-math">8</span> 种药品要用容器运输，给出它们的互斥关系（互斥的药品不能放在同一个容器内），问最少用几个容器？建立图论模型并使用图论知识解决问题。</p>
<p><strong>【解答】</strong> <strong>助教复习提要</strong>：点着色模型。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>二分图 <span class="tex-math">G</span> 满足 <span class="tex-math">|X| = |Y| = n</span>，且最小度数 <span class="tex-math">\delta \ge n/2</span>，证明 <span class="tex-math">G</span> 有完备匹配。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：<span class="tex-math">G</span> 中任意一条边都包含于 <span class="tex-math">G</span> 的一个完备匹配，当且仅当对 <span class="tex-math">X</span> 的任一非空真子集 <span class="tex-math">S</span>，<span class="tex-math">|N(S)| \ge |S| + 1</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>助教复习提要</strong>：考二分图的完备匹配，Hall 定理。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><strong>证明</strong>：任取 <span class="tex-math">S \subseteq X</span>，若 <span class="tex-math">|S| \le n/2</span>，则 <span class="tex-math">|N(S)| \ge n/2 \ge |S|</span>；若 <span class="tex-math">|S| &gt; n/2</span>，则 <span class="tex-math">Y</span> 中的点均与 <span class="tex-math">S</span> 相邻，否则该点的度数小于 <span class="tex-math">\delta</span>，即 <span class="tex-math">|N(S)| = n \ge |S|</span>。由 Hall 定理，得 <span class="tex-math">G</span> 有完备匹配。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><strong>证明</strong>：</p>
<p>“<span class="tex-math">\Leftarrow</span>”：任取 <span class="tex-math">e = uv \in G</span>，令 <span class="tex-math">G' = G - \{u, v\}</span>。只需证 <span class="tex-math">G'</span> 有完备匹配即可。在 <span class="tex-math">G'</span> 中任取 <span class="tex-math">S \subset X'</span>，<span class="tex-math">N'(S)</span> 表示 <span class="tex-math">G'</span> 中 <span class="tex-math">S</span> 的邻顶集合，<span class="tex-math">|N'(S)| \ge |N(S)| - 1 \ge |S|</span>，由 Hall 定理得 <span class="tex-math">G'</span> 有完备匹配。即 <span class="tex-math">G</span> 中任意一条边都包含于 <span class="tex-math">G</span> 的一个完备匹配。</p>
<p>“<span class="tex-math">\Rightarrow</span>”：<span class="tex-math">G</span> 中任意一条边都包含于 <span class="tex-math">G</span> 的一个完备匹配，即任取 <span class="tex-math">e = uv \in G</span>，令 <span class="tex-math">G' = G - \{u, v\}</span>，<span class="tex-math">G'</span> 也有完备匹配。因为 <span class="tex-math">G</span> 有完备匹配，在 <span class="tex-math">G</span> 中任取 <span class="tex-math">S \subset X</span>，<span class="tex-math">|N(S)| \ge |S|</span>，在图中去掉 <span class="tex-math">\{u, v\}</span> 后，<span class="tex-math">S</span> 变为 <span class="tex-math">S'</span>，<span class="tex-math">N(S)</span> 变为 <span class="tex-math">N'(S')</span>，有四种变化可能：<span class="tex-math">|S| = |S'|</span>，<span class="tex-math">|N(S)| = N'(S')</span>；或 <span class="tex-math">|S'| = |S|</span>，<span class="tex-math">|N'(S')| = N(S) - 1</span>；或 <span class="tex-math">|S'| = |S| - 1</span>，<span class="tex-math">|N'(S')| = N(S)</span>；或 <span class="tex-math">|S'| = |S| - 1</span>，<span class="tex-math">|N'(S')| = N(S) - 1</span>（原文如此）。因为 <span class="tex-math">G'</span> 有完备匹配，应有 <span class="tex-math">|N'(S')| \ge |S'|</span>，对上述四种情况均满足，所以 <span class="tex-math">|N(S)| \ge |S| + 1</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
