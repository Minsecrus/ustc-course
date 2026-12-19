---
title: "2021 年秋季学期算法基础期末试卷（A 卷）"
---

# 2021 年秋季学期算法基础期末试卷（A 卷）

<div class="exam-links">

[下载 PDF（115 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/algorithms/pdf/2021-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/algorithms/latex/2021-fall-final/2021-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>主定理</strong>：令 <span class="tex-math">a\ge 1</span> 和 <span class="tex-math">b&gt;1</span> 是常数，<span class="tex-math">f(n)</span> 是一个函数，<span class="tex-math">T(n)</span> 是定义在非负整数上的递归式： <span class="tex-math tex-display">T(n)=aT(n/b)+f(n)</span> 其中我们将 <span class="tex-math">n/b</span> 解释为 <span class="tex-math">\lfloor n/b\rfloor</span> 或 <span class="tex-math">\lceil n/b\rceil</span>。那么 <span class="tex-math">T(n)</span> 有如下渐进界：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>若对某个常数 <span class="tex-math">\varepsilon&gt;0</span> 有 <span class="tex-math">f(n)=O(n^{\log_b a-\varepsilon})</span>，则 <span class="tex-math">T(n)=\Theta(n^{\log_b a})</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若对整数 <span class="tex-math">k\ge 0</span> 有 <span class="tex-math">f(n)=\Theta(n^{\log_b a}\lg^k n)</span>，则 <span class="tex-math">T(n)=\Theta(n^{\log_b a}\lg^{k+1} n)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>若对某个常数 <span class="tex-math">\varepsilon&gt;0</span> 有 <span class="tex-math">f(n)=\Omega(n^{\log_b a+\varepsilon})</span>，且对某个常数 <span class="tex-math">c&lt;1</span> 和所有足够大的 <span class="tex-math">n</span> 有 <span class="tex-math">af(n/b)\le cf(n)</span>，则 <span class="tex-math">T(n)=\Theta(f(n))</span>。</p>
</dd>
</dl>
</div>

## 一、判断题

<div class="exam-body" v-pre>
<p>（根据表述判断正误，并简要说明理由；每题 5 分，共 30 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) 设 <span class="tex-math">T(1)=O(1)</span>. 递归式 <span class="tex-math">T(n)=2T(\frac{n}{2})+n\log n</span> 的解是 <span class="tex-math">T(n)=\Theta(n^2\log n)</span>。</p>
<p>Set <span class="tex-math">T(1)=O(1)</span>. The solution of the recurrence <span class="tex-math">T(n)=2T(\frac{n}{2})+n\log n</span> is <span class="tex-math">T(n)=\Theta(n^2\log n)</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) 给定 <span class="tex-math">n</span> 个 <span class="tex-math">k</span> 位二进制数，当 <span class="tex-math">k=O(n)</span> 时，计数排序的运行时间为 <span class="tex-math">\Theta(n)</span>。</p>
<p>Given <span class="tex-math">n</span> <span class="tex-math">k</span>-digit binary numbers, counting sort correctly sorts them in <span class="tex-math">\Theta(n)</span> time when <span class="tex-math">k=O(n)</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) 对于最小生成树的 Prim’s 算法，如果使用二叉堆来实现最小优先队列，那么它的时间复杂度是 <span class="tex-math">O(E+V\lg V)</span>，其中 <span class="tex-math">E</span> 是边的个数，<span class="tex-math">V</span> 是顶点个数。</p>
<p>For minimum spanning-tree problem, if Prim’s algorithm uses binary min-heap to implement the min-priority queue, then its time complexity is <span class="tex-math">O(E+V\lg V)</span>, where <span class="tex-math">E</span> is the number of edges and <span class="tex-math">V</span> is the number of vertices.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) 对于一个无负边的有向图，Dijkstra 算法在求单源最短路径时，每条边只需要松弛一次。</p>
<p>For a directed graph with no negative edge weights, Dijkstra’s algorithm only needs to relax each edge once when finding the single-source shortest path.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) 最坏情况下，基于二叉堆的堆排序的时间复杂度为 <span class="tex-math">O(n^2)</span>，其中 <span class="tex-math">n</span> 是输入规模。</p>
<p>In the worst case, the time complexity of heapsort (binary heap) is <span class="tex-math">O(n^2)</span>, where <span class="tex-math">n</span> is the input size.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) KMP 算法的主要思想是比较字符串的哈希值。</p>
<p>The main idea of KMP is comparing the hash value of strings.</p>
</dd>
</dl>
</div>

## 二、简答题

<div class="exam-body" v-pre>
<p>（根据题目要求写出解答过程；每题 10 分，共 40 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>在一个数据结构上执行 <span class="tex-math">n</span> 次操作。对于第 <span class="tex-math">i</span> 次操作成本 (<span class="tex-math">1\le i\le n</span>) 的定义如下：如果 <span class="tex-math">i</span> 是 2 的幂，那么该次操作成本为 <span class="tex-math">i</span>；否则操作成本为 1。请使用聚合分析 (Aggregate Analysis) 来确定每次操作的摊还成本（Amortized Cost）。</p>
<p>Suppose we perform a sequence of <span class="tex-math">n</span> operations on a data structure in which the <span class="tex-math">i</span>th operation costs <span class="tex-math">i</span> if <span class="tex-math">i</span> is a power of 2, and 1 otherwise. Use aggregate analysis to determine the amortized cost per operation.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对于模式串 <span class="tex-math">aaabbab</span>，计算其对应的前缀函数 (Prefix Function)。</p>
<p>Compute the prefix function <span class="tex-math">\pi</span> for the pattern <span class="tex-math">aaabbab</span>. 对于模式串 <span class="tex-math">aaabbab</span>，画出其串匹配自动机。</p>
<p>Given pattern <span class="tex-math">aaabbab</span>, draw its string matching automata.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>有 <span class="tex-math">n</span> 个文件需存放在一个顺序读写的磁带上，其中第 <span class="tex-math">i</span> 个文件的大小定义为 <span class="tex-math">l_i</span>，读写的频率定义为 <span class="tex-math">f_i</span>。当所有文件均放置在磁带上后，定义第 <span class="tex-math">k</span> 个文件的读写时间为磁带上前 <span class="tex-math">k</span>（包含 <span class="tex-math">k</span>）个文件的大小之和。请设计合理的算法，将 <span class="tex-math">n</span> 个文件按照一定顺序放在磁带上（文件不可切割），使得所有文件平均的读写时间最小。</p>
<p>There are <span class="tex-math">n</span> files to be stored on a sequentially read-write tape, where the size of the <span class="tex-math">i</span>th file is defined as <span class="tex-math">l_i</span>, and the frequency of read and write of the <span class="tex-math">i</span>th file is defined as <span class="tex-math">f_i</span>. When all files are placed on the tape, define the read/write time for the <span class="tex-math">k</span>th file as the sum of the sizes of the first <span class="tex-math">k</span> files on the tape. Design an algorithm to place <span class="tex-math">n</span> files on the tape in a certain order (files are not allowed to be partitioned), so that the average read and write time of all files is minimized.</p>
<p><span class="exam-note">（注：原卷此题题号与上一题重复，均为 2）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>快速排序的平均时间复杂度为 <span class="tex-math">O(n\log n)</span>，但是在最坏情况下其时间复杂度可达到 <span class="tex-math">O(n^2)</span>。</p>
<p>（1）请说明快排的随机化版本并不能降低快速排序在最坏情况下的时间复杂度的原因。</p>
<p>（2）请给出一种改进方法使得快速排序在最坏情况下的时间复杂度为 <span class="tex-math">O(n\log n)</span>，简述你的设计思想。</p>
<p>The expected running time and the worst case running time of quicksort is <span class="tex-math">O(n\log n)</span> and <span class="tex-math">O(n^2)</span>, respectively.</p>
<p>(1) Show that the randomized version of quicksort could not improve the worst case time complexity.</p>
<p>(2) Show how quicksort can be made to run in <span class="tex-math">O(n\log n)</span> time in the worst case.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>请画图描述在下列两种情况下，P、NP、NPC（NP-Complete）、NP-hard 之间的相互关系。</p>
<p>（1）假设 <span class="tex-math">\mathrm{P}\neq\mathrm{NP}</span></p>
<p>（2）假设 <span class="tex-math">\mathrm{P}=\mathrm{NP}</span></p>
<p>Please use diagram to show the relationships among P, NP, NPC (NP-Complete) and NP-hard.</p>
<p>(1) Assume <span class="tex-math">\mathrm{P}\neq\mathrm{NP}</span></p>
<p>(2) Assume <span class="tex-math">\mathrm{P}=\mathrm{NP}</span></p>
</dd>
</dl>
</div>

## 三、综合题

<div class="exam-body" v-pre>
<p>（根据题目要求写出解答过程；每题 15 分，共 30 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>下图是某个有向图的一个网络流，源节点为 <span class="tex-math">A</span>，汇点为 <span class="tex-math">F</span>，请根据 <span class="smallcaps">ford-fulkerson</span> 方法求解下列问题：</p>
<p>1）给出该网络流的残存网络。</p>
<p>2）寻找增广路径，求出一个更大的流，重复这个过程，直到获得原始流网络的一个最大流。（画出每一步的残存网络和网络流图，标明增广路径）</p>
<p>The following figure is a network flow of a directed graph. The source is <span class="tex-math">A</span> and the sink is <span class="tex-math">F</span>. Please solve the following problems according to the <span class="smallcaps">ford-fulkerson</span> method:</p>
<p>1) Give the residual network of this network flow.</p>
<p>2) Find an augmenting path to get a larger flow, and repeat this process until a maximum flow of the original flow network is obtained. (Draw the residual network and flow network of each step, and indicate the augmentation path)</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2021-fall-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>给定一个有向无环图 <span class="tex-math">G=(V,E)</span>，其中的任一条边 <span class="tex-math">(i,j)\in E</span> 的权重定义为实数 <span class="tex-math">w_{ij}</span>。节点 <span class="tex-math">s</span> 到节点 <span class="tex-math">t</span> 的简单路径的权重定义为该简单路径上所有边的权重之和。使用动态规划求解给定起点 <span class="tex-math">s</span> 到终点 <span class="tex-math">t</span> 的权重最大简单路径的权重，请设计一个你认为时间复杂度最优的算法。题目保证至少存在一条从 <span class="tex-math">s</span> 到 <span class="tex-math">t</span> 的简单路径。</p>
<p>（1）请给出算法的主要思想，并给出伪代码。</p>
<p>（2）请分析你给出的算法的时间复杂度。</p>
<p>Given a directed acyclic graph <span class="tex-math">G=(V,E)</span>, the weight of any edge <span class="tex-math">(i,j)\in E</span> is defined as a real number <span class="tex-math">w_{ij}</span>. The weight of a simple path from node <span class="tex-math">s</span> to node <span class="tex-math">t</span> is defined as the sum of the weights of all edges on that simple path. Use dynamic programming to solve the weight of the largest simple path given the starting point <span class="tex-math">s</span> to the end point <span class="tex-math">t</span>, please design an algorithm that you think has the optimal time complexity. Suppose there is at least one simple path from <span class="tex-math">s</span> to <span class="tex-math">t</span>.</p>
<p>(1) Please give the main idea of your algorithm and give the pseudo code.</p>
<p>(2) Please analyze the time complexity of the algorithm you gave.</p>
</dd>
</dl>
</div>

## 四、附加题

<div class="exam-body" v-pre>
<p>（根据题目要求写出解答过程；<strong>题目二选一，每题 10 分，共 10 分</strong>）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>在 <span class="tex-math">k</span>-中心问题中，给定一个无向完全图 <span class="tex-math">G(V,E)</span>，对图中任意的两点 <span class="tex-math">i,j\in V</span>，他们之间的距离 <span class="tex-math">d_{i,j}\ge 0</span>。我们假定 <span class="tex-math">d_{ii}=0</span>，<span class="tex-math">d_{ij}=d_{ji}</span> 对任意的 <span class="tex-math">i,j\in V</span> 成立，并且图中的距离满足三角不等式。在这个问题中，我们将选取一个点集 <span class="tex-math">S\subseteq V</span>，<span class="tex-math">|S|=k</span> 作为 <span class="tex-math">k</span> 聚类中心。我们定义点 <span class="tex-math">i</span> 到集合 <span class="tex-math">S\subseteq V</span> 的距离为 <span class="tex-math">d(i,S)=\min_{j\in S}d_{ij}</span>。点集 <span class="tex-math">S</span> 的半径为 <span class="tex-math">\max_{i\in V}d(i,S)</span>。我们的目标是找到一个由 <span class="tex-math">k</span> 个点构成的集合来最小化该集合的半径。</p>
<p>设计多项式时间的算法，选取一个由 <span class="tex-math">k</span> 个点构成的集合。尽可能最小化这一集合的半径。分析其时间复杂度，并证明其近似比。</p>
<p>In the <span class="tex-math">k</span>-center problem, we are given as input an undirected, complete graph <span class="tex-math">G=(V,E)</span>, with a distance <span class="tex-math">d_{ij}\ge 0</span> between each pair of vertices <span class="tex-math">i,j\in V</span>. We assume <span class="tex-math">d_{ii}=0</span>, <span class="tex-math">d_{ji}=d_{ij}</span> for each <span class="tex-math">i,j\in V</span>, and that the distances obey the triangle inequality. We are also given a positive integer <span class="tex-math">k</span> as input. In this problem, we will choose a set <span class="tex-math">S\subseteq V</span>, <span class="tex-math">|S|=k</span>, of <span class="tex-math">k</span> cluster centers. Each vertex will assign itself to its closest cluster center, grouping the vertices into <span class="tex-math">k</span> different clusters. For the <span class="tex-math">k</span>-center problem, the objective is to minimize the maximum distance of a vertex to its cluster center. Formally, we define the distance of a vertex <span class="tex-math">i</span> from a set <span class="tex-math">S\subseteq V</span> of vertices to be <span class="tex-math">d(i,S)=\min_{j\in S}d_{ij}</span>. Then the corresponding radius to <span class="tex-math">S</span> is equal to <span class="tex-math">\max_{i\in V}d(i,S)</span>, and the goal of the <span class="tex-math">k</span>-center problem is to find a set of size <span class="tex-math">k</span> of minimum radius.</p>
<p>Design a polynomial-time algorithm that picks a set of <span class="tex-math">k</span> points. Minimize the radius of this set as much as possible. Analyze its time complexity and prove its approximate ratio.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>你站在一个 <span class="tex-math">m</span> 条路的中间汇聚点（如图所示），此处有一标识，告知沿某条路距离此点 <span class="tex-math">x</span> 处有一个海盗宝藏目前无人认领。然而，该标志没有说明宝物在哪条路上或哪个方向上，也没有告诉你这里与宝藏之间的距离。你的目标是找到宝藏，同时尽量减少你所耗费的路程。所以如果你走在正确的道路且正确的方向上永远不转身，你的成本是最优解 <span class="tex-math">x</span>（因为你走了 <span class="tex-math">x</span> 距离后会找到宝藏）。但是，如果你走错了方向，从不转身，那么你的成本将是无限的（因为你会一直走下去）。在这一问题中设 <span class="tex-math">x</span> 为整数。设计一个确定性的竞争比为 <span class="tex-math">O(m)</span> 的算法。并证明这一算法的竞争比。</p>
<p>You are currently standing on a road next to a sign. The road has <span class="tex-math">m</span> directions to choose from. This sign tells you that somewhere along the road there is a pirate treasure that is sitting in plain sight and yet which is currently unclaimed. Unfortunately, the sign does not say whether the treasure is to which direction, and also does not tell you the distance from the treasure. Your goal is to find the treasure while minimizing the amount that you travel. Let <span class="tex-math">x</span> denote the distance from the sign to the treasure (which you do not know). So if you walk in the correct direction and never turn around, your cost will be <span class="tex-math">x</span> (since you will find the treasure after walking distance <span class="tex-math">x</span>). However, if you walk in the incorrect direction and never turn around, then your cost will be infinite (since you will keep walking forever). You may assume that <span class="tex-math">x</span> is an integer. Design a deterministic <span class="tex-math">O(m)</span>-competitive algorithm for this problem (and prove that it is <span class="tex-math">O(m)</span>-competitive).</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2021-fall-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>
