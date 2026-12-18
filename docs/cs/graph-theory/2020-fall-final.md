---
title: "2020 年秋季学期图论期末试卷"
---

# 2020 年秋季学期图论期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/graph-theory/2020-fall-final-answers) / [试题+答案](/cs/graph-theory/2020-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/graph-theory/pdf/2020-fall-final.pdf) · [⬇️ 下载 PDF（57 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/graph-theory/pdf/2020-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/graph-theory/latex/2020-fall-final/2020-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/graph-theory/raw/2020-fall-final.pdf) · [🗂️ 原合集（第 2-21 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/graph-theory/raw/graph-theory-solutions-2018-2020-ppt.pdf) · [🗂️ 原合集（第 1-8 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/graph-theory/raw/graph-theory-solutions-2018-2020-md.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span><strong>一、</strong></span></dt>
<dd>
<p>六个城市 <span class="tex-math">c_1,c_2,c_3,c_4,c_5,c_6</span> 之间距离由下侧矩阵给出，其中矩阵的 <span class="tex-math">(i,j)</span> 号元素为 <span class="tex-math">c_i</span> 到 <span class="tex-math">c_j</span> 之间的距离。请用 Dijkstra 算法求 <span class="tex-math">c_1</span> 到其余城市的最短路径。 <span class="tex-math tex-display">\begin{pmatrix}
0 &amp; 50 &amp; \infty &amp; 40 &amp; 25 &amp; 10\\
50 &amp; 0 &amp; 15 &amp; 20 &amp; \infty &amp; 25\\
\infty &amp; 15 &amp; 0 &amp; 10 &amp; 20 &amp; \infty\\
40 &amp; 20 &amp; 10 &amp; 0 &amp; 10 &amp; 25\\
25 &amp; \infty &amp; 20 &amp; 10 &amp; 0 &amp; 55\\
10 &amp; 25 &amp; \infty &amp; 25 &amp; 55 &amp; 0
\end{pmatrix}</span></p>
</dd>
<dt><span><strong>二、</strong></span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>给定 <span class="tex-math">0.05,0.05,0.1,0.1,0.15,0.15,0.2,0.2</span>，请求出 Huffman 树；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>举例说明，存在权值分布，使得 Huffman 树不唯一。</p>
</dd>
</dl>
</dd>
<dt><span><strong>三、</strong></span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明：若 <span class="tex-math">G</span> 是 <span class="tex-math">k</span> 边连通图，<span class="tex-math">E'</span> 是 <span class="tex-math">G</span> 中 <span class="tex-math">k</span> 条边集合，则有 <span class="tex-math">\omega(G-E')\le 2</span>；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>给出一个 <span class="tex-math">k</span> 连通图，及 <span class="tex-math">G</span> 中 <span class="tex-math">k</span> 个定点（原文如此）集合 <span class="tex-math">V'</span>，使得 <span class="tex-math">\omega(g-V')&gt;2</span>（原文如此）。</p>
</dd>
</dl>
</dd>
<dt><span><strong>四、</strong></span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>偶圈可以 2-边正常着色；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对于不是奇圈的欧拉图，存在 2-边着色方案，使得两种颜色，在所有顶点出（原文如此）都出现。</p>
</dd>
</dl>
</dd>
<dt><span><strong>五、</strong></span></dt>
<dd>
<p>若 <span class="tex-math">G</span> 是连通平面图，没有奇圈，且顶点数大于等于 <span class="tex-math">3</span>，证明：<span class="tex-math">\epsilon\le 2v-4</span>（提示：<span class="tex-math">\sum_{f\in F}\deg(f)=2\epsilon</span> 和 <span class="tex-math">v-\epsilon+\varphi=2</span>）。</p>
</dd>
<dt><span><strong>六、</strong></span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求下网络的最大流；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>假定每条有向变（原文如此）的容量都大于 <span class="tex-math">0</span>，证明：网络中存在从源 <span class="tex-math">s</span> 到汇 <span class="tex-math">t</span> 的有向轨道，等价于最大流量大于 <span class="tex-math">0</span>。</p>
</dd>
</dl>
<div class="center">
</div>
</dd>
<dt><span><strong>七、</strong></span></dt>
<dd>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>给出下图的邻接矩阵，并通过邻接矩阵求出可达矩阵，由此给出该图的强连通片；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>假设有向图 <span class="tex-math">D</span> 是单向连通图。证明：任给 <span class="tex-math">S\subseteq V(D)</span>，<span class="tex-math">S\neq\varnothing</span>，都存在顶点 <span class="tex-math">v\in S</span>，使得 <span class="tex-math">v</span> 可达 <span class="tex-math">S</span> 中的任意一个顶点。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/graph-theory/2020-fall-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span><strong>八、</strong></span></dt>
<dd>
<p>若 <span class="tex-math">M</span> 与 <span class="tex-math">M'</span> 都是图 <span class="tex-math">G</span> 的完备匹配，则边导出子图 <span class="tex-math">G[M\oplus M']</span> 的每个连通片都是 <span class="tex-math">M</span> 与 <span class="tex-math">M'</span> 交替出现的偶圈。</p>
</dd>
</dl>
</div>
