---
title: "2020 年秋季学期图论期末试卷及参考解答"
---

# 2020 年秋季学期图论期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/cs/graph-theory/2020-fall-final) / [答案](/cs/graph-theory/2020-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/graph-theory/pdf/2020-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（109 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/graph-theory/pdf/2020-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/graph-theory/latex/2020-fall-final/2020-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/graph-theory/raw/2020-fall-final.pdf) · [🗂️ 原合集（第 2-21 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/graph-theory/raw/graph-theory-solutions-2018-2020-ppt.pdf) · [🗂️ 原合集（第 1-8 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/graph-theory/raw/graph-theory-solutions-2018-2020-md.pdf)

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
<p><strong>【解答】</strong> <strong>助教复习提要</strong>：考最短路径算法，Dijkstra 算法。</p>
<p>转化为图模型：在下图（图二）中求 <span class="tex-math">c_1</span> 到其他顶点的最短路径。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/graph-theory/2020-fall-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p>图二.</p>
</div>
<p>以 <span class="tex-math">c_1</span> 为起点在图二上跑 Dijkstra 算法（<span class="tex-math">v_i</span> 即 <span class="tex-math">c_i</span>）。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">迭代次数 <span class="tex-math">i</span></th>
<th style="text-align: center;"><span class="tex-math">l(v_2)</span></th>
<th style="text-align: center;"><span class="tex-math">l(v_3)</span></th>
<th style="text-align: center;"><span class="tex-math">l(v_4)</span></th>
<th style="text-align: center;"><span class="tex-math">l(v_5)</span></th>
<th style="text-align: center;"><span class="tex-math">l(v_6)</span></th>
<th style="text-align: left;"><span class="tex-math">S</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">50</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;">40</td>
<td style="text-align: center;">25</td>
<td style="text-align: center;">10</td>
<td style="text-align: left;"><span class="tex-math">v_1</span></td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">50（原文如此）</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;">50（原文如此）</td>
<td style="text-align: center;">25</td>
<td style="text-align: center;">10</td>
<td style="text-align: left;"><span class="tex-math">v_1,v_6</span></td>
</tr>
<tr>
<td style="text-align: center;">2</td>
<td style="text-align: center;">35</td>
<td style="text-align: center;">45</td>
<td style="text-align: center;">35</td>
<td style="text-align: center;">25</td>
<td style="text-align: center;">10</td>
<td style="text-align: left;"><span class="tex-math">v_1,v_5,v_6</span></td>
</tr>
<tr>
<td style="text-align: center;">3</td>
<td style="text-align: center;">35</td>
<td style="text-align: center;">45</td>
<td style="text-align: center;">35</td>
<td style="text-align: center;">25</td>
<td style="text-align: center;">10</td>
<td style="text-align: left;"><span class="tex-math">v_1,v_2,v_5,v_6</span></td>
</tr>
<tr>
<td style="text-align: center;">4</td>
<td style="text-align: center;">35</td>
<td style="text-align: center;">45</td>
<td style="text-align: center;">35</td>
<td style="text-align: center;">25</td>
<td style="text-align: center;">10</td>
<td style="text-align: left;"><span class="tex-math">v_1,v_2,v_4,v_5,v_6</span></td>
</tr>
<tr>
<td style="text-align: center;">5</td>
<td style="text-align: center;">35</td>
<td style="text-align: center;">45</td>
<td style="text-align: center;">35</td>
<td style="text-align: center;">25</td>
<td style="text-align: center;">10</td>
<td style="text-align: left;"><span class="tex-math">v_1,v_2,v_3,v_4,v_5,v_6</span></td>
</tr>
</tbody>
</table>
</div>
<p>路径的答案不止一种：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">v_2</span>：<span class="tex-math">v_1\to v_6\to v_2</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">v_3</span>：<span class="tex-math">v_1\to v_5\to v_3</span>；或 <span class="tex-math">v_1\to v_5\to v_4\to v_3</span>；或 <span class="tex-math">v_1\to v_6\to v_4\to v_3</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">v_4</span>：<span class="tex-math">v_1\to v_5\to v_4</span>；或 <span class="tex-math">v_1\to v_6\to v_4</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">v_5</span>：<span class="tex-math">v_1\to v_5</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">v_6</span>：<span class="tex-math">v_1\to v_6</span></p>
</dd>
</dl>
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
<p><strong>【解答】</strong> <strong>助教复习提要</strong>：考 Huffman 算法，构造 Huffman 树。</p>
<p>(1)</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/graph-theory/2020-fall-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p>(2) 权值分布：<span class="tex-math">1,1,2,2</span>。它有如下两棵不同的 Huffman 树：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/graph-theory/2020-fall-final-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/graph-theory/2020-fall-final-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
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
<p><strong>【解答】</strong> <strong>助教复习提要</strong>：考顶连通和边连通。</p>
<p>1. 证明：反证法：假设 <span class="tex-math">w(G-E')\ge 3</span>，则 <span class="tex-math">G-E'</span> 至少存在三个连通片 <span class="tex-math">G_1,G_2,G_3</span>。由于 <span class="tex-math">G</span> 是 <span class="tex-math">k</span> 边连通的。所以子图 <span class="tex-math">G_1</span> 与 <span class="tex-math">G-G_1</span> 之间至少有 <span class="tex-math">k</span> 条边。又因为 <span class="tex-math">|E'|=k</span>，所以 <span class="tex-math">E'</span> 中的边必与 <span class="tex-math">G_1</span> 相邻，才能使 <span class="tex-math">G_1</span> 是一个联通片。所以除 <span class="tex-math">G_1</span> 外其它连通片之间无边，且 <span class="tex-math">G_1</span> 与其他联通片之间均有边。同理分析 <span class="tex-math">G_2</span>，除 <span class="tex-math">G_2</span> 外其它连通片之间无边，<span class="tex-math">G_2</span> 与其他联通片之间均有边。矛盾。</p>
<p>2. 示例：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/graph-theory/2020-fall-final-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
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
<p><strong>【解答】</strong> <strong>助教复习提要</strong>：考边着色。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">k</span>-边着色，正常 <span class="tex-math">k</span>-边着色，边色数，最佳 <span class="tex-math">k</span>-边着色；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>定理 7.3：若 <span class="tex-math">G</span> 是二分图，则 <span class="tex-math">\chi'(G)=\Delta(G)</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>定理 7.4（Vizing）：若 <span class="tex-math">G</span> 是简单图，则 <span class="tex-math">\chi'(G)=\Delta(G)</span> 或 <span class="tex-math">\chi'(G)=\Delta(G)+1</span>。</p>
</dd>
</dl>
<p>1. 证明：设偶圈 <span class="tex-math">C</span> 有 <span class="tex-math">2n</span> 条边，将偶圈上的边按顺时针从 <span class="tex-math">1\sim 2n</span> 编号。奇序号和偶序号的边各着一种颜色。由编号规则知，无相邻边同奇偶，即无相邻边同色。所以偶圈可以 2-边正常着色。</p>
<p>2. 证明：<span class="tex-math">G</span> 是欧拉图，则 <span class="tex-math">G</span> 可以表示成若干个无公共边的圈之并。</p>
<p>（1）若 <span class="tex-math">G</span> 没有度数大于等于 <span class="tex-math">4</span> 的点，则 <span class="tex-math">G</span> 是一个圈，且是偶圈。由第一问的着色方法，可以证明。</p>
<p>（2）若 <span class="tex-math">G</span> 有度数大于等于 <span class="tex-math">4</span> 的点 <span class="tex-math">v_i</span>。则从该顶点开始，选择一个该顶点所在的圈 <span class="tex-math">C_i</span>，使用两种颜色，交替边着色。若 <span class="tex-math">C_i</span> 是偶圈，则 <span class="tex-math">C_i</span> 上的顶点已满足条件。若 <span class="tex-math">C_i</span> 是奇圈，则 <span class="tex-math">C_i</span> 中只有 <span class="tex-math">v_i</span> 目前只有一种颜色。</p>
<p>（3）对剩余的圈，从圈上一个度数大于 <span class="tex-math">4</span> 的顶点开始交替着色。若该顶点未被着色，起始色任选；若该顶点已满足条件，起始色任选；若该顶点临边只有一种颜色，则其实色（原文如此）使用另一种颜色。</p>
</dd>
<dt><span><strong>五、</strong></span></dt>
<dd>
<p>若 <span class="tex-math">G</span> 是连通平面图，没有奇圈，且顶点数大于等于 <span class="tex-math">3</span>，证明：<span class="tex-math">\epsilon\le 2v-4</span>（提示：<span class="tex-math">\sum_{f\in F}\deg(f)=2\epsilon</span> 和 <span class="tex-math">v-\epsilon+\varphi=2</span>）。</p>
<p><strong>【解答】</strong> <strong>助教复习提要</strong>：考平面图性质。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>定理 4.3：任给平面图 <span class="tex-math">G</span>，<span class="tex-math">\sum_{f\in F(G)}\deg(f)=2|E(G)|</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>定理 4.4：设 <span class="tex-math">G</span> 是连通平图，<span class="tex-math">\nu-\epsilon+\phi=2</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>推论 4.2：若 <span class="tex-math">G</span> 是 <span class="tex-math">v\ge 3</span> 的连通简单平面图，则 <span class="tex-math">\epsilon\le 3v-6</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>推论 4.3：若 <span class="tex-math">G</span> 是连通简单平面图，则 <span class="tex-math">\delta\le 5</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>推论：<span class="tex-math">K_{3,3}</span>，<span class="tex-math">K_5</span> 是非平面图。</p>
</dd>
</dl>
<p>证明：（类比书上定理）</p>
<p><span class="tex-math">G</span> 是平面图，所以 <span class="tex-math">\sum_{f\in F}\deg(f)=2\epsilon</span>，且 <span class="tex-math">v-\epsilon+\varphi=2</span>。</p>
<p><span class="tex-math">G</span> 没有奇圈，所以 <span class="tex-math">\forall f\in F</span>，<span class="tex-math">\deg(f)\ge 4</span>。</p>
<p>所以 <span class="tex-math">2\epsilon\ge 4\varphi</span>，<span class="tex-math">\varphi=2+\epsilon-v</span>，</p>
<p>得 <span class="tex-math">\epsilon\le 2v-4</span>。</p>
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
<p><strong>【解答】</strong> <strong>助教复习提要</strong>：考网络流算法，2F 算法。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>无向轨道 <span class="tex-math">P(s,t)</span>，正向边，反向边；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">e</span> 的可增载量 <span class="tex-math">l(e)=\begin{cases} c(e)-f(e), &amp; e \text{ 是正向边},\\ f(e), &amp; e \text{ 是反向边};\end{cases}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">P</span> 的可增载量 <span class="tex-math">l(P)=\min_{e\in E(P)} l(e)</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>可增载轨道。</p>
</dd>
</dl>
<p>1. 2F 算法（图中黑色数字为容量，红色数字为流量）：</p>
<p>取初始流函数 <span class="tex-math">f_0</span>：</p>
<div class="center">
</div>
<p>计算出一条可增载轨道 <span class="tex-math">P_0(S,T)=Sv_3v_4T</span>，且 <span class="tex-math">l(P_0)=3</span>。</p>
<p>更新流函数得 <span class="tex-math">f_1</span>：</p>
<div class="center">
</div>
<p>计算出一条可增载轨道 <span class="tex-math">P_1(S,T)=Sv_1v_3v_4v_2T</span>，且 <span class="tex-math">l(P_1)=2</span>。</p>
<p>更新流函数得 <span class="tex-math">f_2</span>：</p>
<div class="center">
</div>
<p>此时无可增载轨道。得 <span class="tex-math">Var(f^*)=Var(f_2)=6</span>。</p>
<p>2. 证明：</p>
<p>网络中存在从源 <span class="tex-math">s</span> 到汇 <span class="tex-math">t</span> 的有向轨道 <span class="tex-math">\Longrightarrow</span> 最大流量大于 <span class="tex-math">0</span>：</p>
<p>网络中存在从源 <span class="tex-math">s</span> 到汇 <span class="tex-math">t</span> 的有向轨道 <span class="tex-math">P(s,t)</span>，设轨道上的边的容量的最小值为 <span class="tex-math">b</span>，则 <span class="tex-math">b&gt;0</span>。设 <span class="tex-math">f_0</span> 表示每条边载量为 <span class="tex-math">0</span> 的流函数，<span class="tex-math">Var(f_0)=0</span>，<span class="tex-math">l(P)\ge b</span>，所以将 <span class="tex-math">P(s,t)</span> 上每条边增载 <span class="tex-math">b</span> 之后得流函数 <span class="tex-math">f_1</span>，有 <span class="tex-math">Var(f^*)\ge Var(f_1)=b&gt;0</span>。即最大流量大于 <span class="tex-math">0</span>。</p>
<p>最大流量大于 <span class="tex-math">0</span> <span class="tex-math">\Longrightarrow</span> 网络中存在从源 <span class="tex-math">s</span> 到汇 <span class="tex-math">t</span> 的有向轨道：</p>
<p>使用反证法：假设网络中不存在存在从源 <span class="tex-math">s</span> 到汇 <span class="tex-math">t</span> 的有向轨道。设 <span class="tex-math">f_0</span> 表示每条边载量为 <span class="tex-math">0</span> 的流函数，对于任意一条无向轨道 <span class="tex-math">P(s,t)</span>，存在反向边 <span class="tex-math">e_0</span>，且 <span class="tex-math">f_0(e_0)=0</span>，所以 <span class="tex-math">l(P)\le l(e_0)=f(e_0)=0</span>。所以无可增载轨道。所以 <span class="tex-math">Var(f^*)=Var(f_0)=0</span>，这与最大流量大于零矛盾。</p>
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
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/graph-theory/2020-fall-final-with-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> <strong>助教复习提要</strong>：考邻接矩阵的表示，可达性算法，可达性矩阵含义。</p>
<p>解答资料所附图中，<span class="tex-math">v_2</span> 与 <span class="tex-math">v_4</span> 之间的边被用红笔改为由 <span class="tex-math">v_4</span> 指向 <span class="tex-math">v_2</span>（如下图），以下邻接矩阵按此计算：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/graph-theory/2020-fall-final-with-answers-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
<p>1. 邻接矩阵：<span class="tex-math">\begin{pmatrix}0&amp;1&amp;0&amp;0\\0&amp;0&amp;1&amp;0\\0&amp;0&amp;0&amp;1\\0&amp;1&amp;0&amp;0\end{pmatrix}</span>。</p>
<p>Warshall 算法计算可达性矩阵：<span class="tex-math">\nu=4</span>。 <span class="tex-math tex-display">R^0=\begin{pmatrix}0&amp;1&amp;0&amp;0\\0&amp;0&amp;1&amp;0\\0&amp;0&amp;0&amp;1\\0&amp;1&amp;0&amp;0\end{pmatrix},\ \text{计算 } R_1 \text{ 得，}\
R^1=\begin{pmatrix}0&amp;1&amp;0&amp;0\\0&amp;0&amp;1&amp;0\\0&amp;0&amp;0&amp;1\\0&amp;1&amp;0&amp;0\end{pmatrix},\ \text{计算 } R^2 \text{ 得 }
R^2=\begin{pmatrix}0&amp;1&amp;1&amp;0\\0&amp;0&amp;1&amp;0\\0&amp;0&amp;0&amp;1\\0&amp;1&amp;1&amp;0\end{pmatrix},</span> 再计算 <span class="tex-math">R^3</span> 得 <span class="tex-math tex-display">R^3=\begin{pmatrix}0&amp;1&amp;1&amp;1\\0&amp;0&amp;1&amp;1\\0&amp;0&amp;0&amp;1\\0&amp;1&amp;1&amp;1\end{pmatrix},\ \text{再计算 } R^4 \text{ 得 }
R^4=\begin{pmatrix}0&amp;1&amp;1&amp;1\\0&amp;1&amp;1&amp;1\\0&amp;1&amp;1&amp;1\\0&amp;1&amp;1&amp;1\end{pmatrix}.</span> 即可达性矩阵为 <span class="tex-math">R(D)=\begin{pmatrix}0&amp;1&amp;1&amp;1\\0&amp;1&amp;1&amp;1\\0&amp;1&amp;1&amp;1\\0&amp;1&amp;1&amp;1\end{pmatrix}</span>。</p>
<p>强连通片为 <span class="tex-math">v_2,v_3,v_4</span> 的顶点导出子图。</p>
<p>2. 证明：由于有向图 <span class="tex-math">D</span> 是单向连通图，所以可达性矩阵满足 <span class="tex-math">r_{ij}\vee r_{ji}=1</span>。</p>
<p>不妨设 <span class="tex-math">S=\{v_1,v_2,\dots,v_s\}</span>。下面只考虑可达性矩阵的前 <span class="tex-math">s</span> 行的前 <span class="tex-math">s</span> 列即可，记为 <span class="tex-math">A</span>。</p>
<p>证明存在顶点 <span class="tex-math">v\in S</span>，使得 <span class="tex-math">v</span> 可达 <span class="tex-math">S</span> 中的任意一个顶点。即证，<span class="tex-math">A</span> 中存在一行，除对角线位置外全为 <span class="tex-math">1</span>。</p>
<p>考虑第 <span class="tex-math">i</span> 行，若除对角线位置外全为 <span class="tex-math">1</span>，得证。否则不妨设 <span class="tex-math">a_{ij}=0</span>，则 <span class="tex-math">v_i</span> 可达的顶点，均不可达 <span class="tex-math">v_j</span>，即若 <span class="tex-math">a_{ix}=1</span> 则 <span class="tex-math">a_{xj}=0</span>，则 <span class="tex-math">a_{jx}=1</span>。又 <span class="tex-math">\because a_{ij}=0</span>，<span class="tex-math">\therefore a_{ji}=1</span>。至此得到第 <span class="tex-math">j</span> 行的 <span class="tex-math">1</span> 至少比第 <span class="tex-math">i</span> 行多一个。若第 <span class="tex-math">j</span> 行不是除对角线位置外全为 <span class="tex-math">1</span>，则可重复上述分析，找到比第 <span class="tex-math">j</span> 行还多的行，依次类推，<span class="tex-math">s-1</span> 步之内可得必有一行除对角线位置外全为 <span class="tex-math">1</span>。得证。</p>
</dd>
<dt><span><strong>八、</strong></span></dt>
<dd>
<p>若 <span class="tex-math">M</span> 与 <span class="tex-math">M'</span> 都是图 <span class="tex-math">G</span> 的完备匹配，则边导出子图 <span class="tex-math">G[M\oplus M']</span> 的每个连通片都是 <span class="tex-math">M</span> 与 <span class="tex-math">M'</span> 交替出现的偶圈。</p>
<p><strong>【解答】</strong> <strong>助教复习提要</strong>：考匹配，完备匹配的含义。</p>
<p>证明：考虑 <span class="tex-math">G</span> 的子图 <span class="tex-math">G'=M\cup M'</span>。在 <span class="tex-math">G'</span> 中对边着色，属于 <span class="tex-math">M</span> 中的边着红色，<span class="tex-math">M'</span> 中的边着蓝色，去掉染了两种颜色的边，再去掉度数为 <span class="tex-math">0</span> 的点，得到的图即是 <span class="tex-math">G[M\oplus M']</span>。</p>
<p>在 <span class="tex-math">M</span> 中每个点的度数均为 <span class="tex-math">1</span>，即每个点只有一条邻边。在 <span class="tex-math">M'</span> 中同样。所以在 <span class="tex-math">G'</span> 中每个点的邻边最多为 <span class="tex-math">2</span>，即 <span class="tex-math">G'</span> 中顶点度数最大为 <span class="tex-math">2</span>。</p>
<p>不妨设 <span class="tex-math">\deg_{G'}(u)=1</span>，<span class="tex-math">u</span> 关联的边为 <span class="tex-math">e=uv</span>。则 <span class="tex-math">e\in M</span> 且 <span class="tex-math">e\in M'</span>，<span class="tex-math">\therefore \deg_{G'}(v)=1</span>，<span class="tex-math">e</span> 被着两种颜色，所以 <span class="tex-math">u,v,e</span> 被从 <span class="tex-math">G'</span> 中去掉。由 <span class="tex-math">u</span> 的任意性。所以 <span class="tex-math">G[M\oplus M']</span> 中点的度数均为 <span class="tex-math">2</span>，所以 <span class="tex-math">G[M\oplus M']</span> 的每个连通片均是圈。</p>
<p>由于 <span class="tex-math">G[M\oplus M']</span> 中每个顶点的两个邻边分别来自 <span class="tex-math">M,M'</span>，所以被染了两种不同颜色。所以 <span class="tex-math">G[M\oplus M']</span> 可以 2-边正常着色，所以 <span class="tex-math">G[M\oplus M']</span> 不含奇圈，所以 <span class="tex-math">G[M\oplus M']</span> 的每个连通片均是偶圈。</p>
<p>又由染色结果可知，<span class="tex-math">G[M\oplus M']</span> 的每个连通片都是 <span class="tex-math">M</span> 与 <span class="tex-math">M'</span> 交替出现的偶圈。</p>
</dd>
</dl>
</div>
