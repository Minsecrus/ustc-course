---
title: "2023 年春季学期算法基础期末试卷（陈雪班）"
---

# 2023 年春季学期算法基础期末试卷（陈雪班）

<div class="exam-links">

[下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/algorithms/pdf/2023-spring-final-cx.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/algorithms/latex/2023-spring-final-cx/2023-spring-final-cx.tex)

</div>

<div class="exam-body" v-pre>
<p>提示：可以直接使用如下定理不用证明：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>判断无向图 <span class="tex-math">G</span> 是否有大小为 <span class="tex-math">k</span> 的匹配是属于 P 的。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>判断三正则无向图 <span class="tex-math">G</span>（即每个点度数都恰为三）是否有大小为 <span class="tex-math">k</span> 的独立集是属于 NPC 的。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>裴蜀定理。</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>题目 1.</span></dt>
<dd>
<p>将下列问题与算法匹配（5 分）：</p>
<p>问题为：最大流，最小生成树，最短路径。</p>
<p>算法为：Dijkstra，BFS，Prim，Kruskal，Floyd-Warshall，Ford-Fulkerson。</p>
</dd>
<dt><span>题目 2.</span></dt>
<dd>
<p>问题 <span class="tex-math">A</span> 可以 Karp 归约到问题 <span class="tex-math">B</span>，则下列说法正确的有（5 分）：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>若 <span class="tex-math">B\in\mathrm{P}</span>，则 <span class="tex-math">A\in\mathrm{P}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若 <span class="tex-math">B\in\mathrm{NP}</span>，则 <span class="tex-math">A\in\mathrm{NP}</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>若 <span class="tex-math">B\in\mathrm{NPC}</span>，则 <span class="tex-math">A\in\mathrm{NPC}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>若 <span class="tex-math">B\notin\mathrm{NPC}</span>，则 <span class="tex-math">A\notin\mathrm{NPC}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>题目 3.</span></dt>
<dd>
<p>给定一张无向简单图 <span class="tex-math">G</span>，边带权 <span class="tex-math">w(e)&gt;0</span>，求图权重最小的非平凡环（环的权值定义为环上所有边权值相加）（18 分）。</p>
</dd>
<dt><span>题目 4.</span></dt>
<dd>
<p>给定一张有向图 <span class="tex-math">G</span>，点编号从 <span class="tex-math">1</span> 到 <span class="tex-math">|V|</span>。对每个 <span class="tex-math">i</span> 求 <span class="tex-math">r_i=\max\{j \mid \text{存在 } j \text{ 到 } i \text{ 路径}\}</span>（18 分）。</p>
</dd>
<dt><span>题目 5.</span></dt>
<dd>
<p>给定一张二分图 <span class="tex-math">G=(U,V,E)</span>（<span class="tex-math">U,V,E</span> 分别为左右部点集与边集），而边有边权 <span class="tex-math">w(e)</span>，将下列问题写成对应的规划问题（<span class="tex-math">6+6+7</span> 分）。</p>
<p>（1）求 <span class="tex-math">G</span> 权值和最大的匹配，用 <span class="tex-math">0-1</span> 整数规划问题来写。</p>
<p>（2）在匹配边最多的情况下，求 <span class="tex-math">G</span> 权值和最大的匹配，用 <span class="tex-math">0-1</span> 整数规划问题来写。注意你不能直接使用 <span class="tex-math">G</span> 的最大匹配数，你能使用的只有 <span class="tex-math">w(e)</span> 的一些组合（如 <span class="tex-math">\sum</span>，<span class="tex-math">\max</span>）。而且目标函数也不一定要是权值和，只要通过这个问题解得的对应变量可以还原回 <span class="tex-math">G</span> 的满足要求的一个匹配即可。</p>
<p>（3）在（2）的条件下把每个变量的取值范围放宽到 <span class="tex-math">[0,1]</span>，使其变为一般的线性规划问题，写出这个问题的对偶问题。</p>
</dd>
<dt><span>题目 6.</span></dt>
<dd>
<p>给定整数 <span class="tex-math">a,b,c</span>，令 <span class="tex-math">d=\gcd(a,b,c)</span>，解决如下问题（<span class="tex-math">5+10</span> 分）。</p>
<p>（1）证明存在整数 <span class="tex-math">x,y,z</span> 使得 <span class="tex-math">ax+by+cz=d</span>。</p>
<p>（2）给出一个算法，输入整数 <span class="tex-math">a,b,c</span>，求出对应的 <span class="tex-math">x,y,z</span> 与 <span class="tex-math">d=\gcd(a,b,c)</span>。</p>
</dd>
<dt><span>题目 7.</span></dt>
<dd>
<p>给定一张二分图 <span class="tex-math">G=(U,V,E)</span>，而 <span class="tex-math">F</span> 是边集 <span class="tex-math">E</span> 的一个子集，解决如下这些问题（<span class="tex-math">5+5+10</span> 分）。</p>
<p>（1）问题为：判断是否存在大小至少为 <span class="tex-math">k</span> 的集合 <span class="tex-math">F</span>，使得 <span class="tex-math">U</span> 中的每个点至多与 <span class="tex-math">F</span> 中的一条边有连接，而 <span class="tex-math">V</span> 中的每个点至多与 <span class="tex-math">F</span> 中的两条边有连接。证明这个判断问题是属于 P 的。</p>
<p>（2）问题为：判断是否存在大小至少为 <span class="tex-math">k</span> 的集合 <span class="tex-math">F</span>，使得 <span class="tex-math">U</span> 中的每个点至多与 <span class="tex-math">F</span> 中的一条边有连接，而 <span class="tex-math">V</span> 中的每个点与 <span class="tex-math">F</span> 中要么两条边有连接要么没有边有连接。证明这个判断问题是属于 P 的。</p>
<p>（2）<span class="exam-errata">（勘误：原卷此小问重复编号为“（2）”，应为“（3）”）</span>问题为：判断是否存在大小至少为 <span class="tex-math">k</span> 的集合 <span class="tex-math">F</span>，使得 <span class="tex-math">U</span> 中的每个点至多与 <span class="tex-math">F</span> 中的一条边有连接，而 <span class="tex-math">V</span> 中的每个点与 <span class="tex-math">F</span> 中要么三条边有连接要么没有边有连接。证明这个判断问题是属于 NPC 的。</p>
</dd>
</dl>
</div>
