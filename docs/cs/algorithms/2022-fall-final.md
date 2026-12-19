---
title: "2022 年秋季学期算法基础期末试卷（A 卷）"
---

# 2022 年秋季学期算法基础期末试卷（A 卷）

<div class="exam-links">

**试题** / [答案](/cs/algorithms/2022-fall-final-answers) / [试题+答案](/cs/algorithms/2022-fall-final-with-answers) · [下载 PDF（108 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/algorithms/pdf/2022-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/algorithms/latex/2022-fall-final/2022-fall-final.tex)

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

## 一、判断题（根据表述判断正误，并简要说明理由；每题 5 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>(T,F)</strong> 设 <span class="tex-math">T(1)=O(1)</span>。递归式 <span class="tex-math">T(n)=4T(\frac{n}{2})+n^2\log n</span> 的解是 <span class="tex-math">T(n)=\Theta(n^2\log n)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>(T,F)</strong> 对于红黑树中的每一个结点 <span class="tex-math">x</span>，<span class="tex-math">x</span> 的左子树和右子树的高度差至多为 <span class="tex-math">1</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>(T,F)</strong> 对于最小生成树的 Prim’s 算法，如果使用斐波那契堆来实现最小优先队列，那么它的时间复杂度是 <span class="tex-math">O(E\lg V)</span>，其中 <span class="tex-math">E</span> 是边的个数，<span class="tex-math">V</span> 是顶点个数。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>(T,F)</strong> 相比于动态规划算法，贪心算法不一定能取到最优解，但当问题具有最优子结构时，贪心算法一定取到最优解。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>(T,F)</strong> 求解单源最短路径问题中，Bellman-Ford 算法相较于 Dijkstra 算法有两个优点：适用于图中包含权值（weight）为负数的边，并相比于 Dijkstra 算法有更优的时间复杂度。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>(T,F)</strong> 字符串匹配 KMP 算法需要根据主串和模式串计算出 next 数组。</p>
</dd>
</dl>
</div>

## 二、简答题（根据题目要求写出解答过程；每题 10 分，共 40 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>在一个名为翻转堆栈的数据结构上进行操作，翻转堆栈仅支持 Flipping-Push() 函数。在每次 Flipping-Push() 中，首先压栈，并检查堆栈中的对象数目数是否是 <span class="tex-math">2</span> 的幂（<span class="tex-math">2^i</span>）。如果是，则堆栈中的所有对象将翻转。请使用合适的方法分析 Flipping-Push() 函数的平摊代价。堆栈反转的代价等于堆栈现有对象数目 <span class="tex-math">*2</span>。</p>
<p>例如我们使用 Flipping-Push() 将对象 1,2,3,4 压入堆栈中，堆栈中的内容在每次压栈后为：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2022-fall-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对于一个带权有向图 <span class="tex-math">G=\langle V,E\rangle</span>，当图中没有负边时，Dijkstra 算法能够解决单源最短路径搜索问题。</p>
<p>（1）请分析并举例说明 Dijkstra 算法当图中存在负边时可能出现错误的原因。</p>
<p>（2）请在 Dijkstra 算法的基础上进行改进，使改进后的算法满足：只要图中不存在负边环，算法可以正确搜索有负边的带权有向图中单源最短路径。请给出改进算法的伪代码描述。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>下图是某个有向图的一个网络流，源节点为 <span class="tex-math">s</span>，汇点为 <span class="tex-math">t</span>，请根据 <span class="smallcaps">Ford-Fulkerson</span> 方法求解该图从 <span class="tex-math">s</span> 到 <span class="tex-math">t</span> 的最大流（画出每一步的残存网络和网络流图，标明增广路径）。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2022-fall-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>请画图描述在下列两种情况下，P、NP、NPC（NP-Complete）、NP-hard 之间的相互关系。</p>
<p>（1）假设 <span class="tex-math">\mathrm{P}\ne\mathrm{NP}</span>；</p>
<p>（2）假设 <span class="tex-math">\mathrm{P}=\mathrm{NP}</span>。</p>
</dd>
</dl>
</div>

## 三、综合题（根据题目要求写出解答过程；每题 15 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>期中考试后，老师为了鼓励小朋友，给大家发糖果。老师让 <span class="tex-math">n</span> 个小朋友站成一排，根据每个小朋友的考试成绩，按照以下要求分发糖果：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>每个小朋友至少分到 <span class="tex-math">1</span> 个糖果。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>相邻两个小朋友中，得分更高的小朋友会获得更多的糖果。</p>
</dd>
</dl>
<p>请给出一个时间复杂度为 <span class="tex-math">O(n)</span> 的算法，说明：老师至少需要准备多少糖果？并说明算法为什么可以给出糖果最小值。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>现有一个长度为 <span class="tex-math">n</span> 的数组 <span class="tex-math">A=[a_0,a_1,\ldots,a_{n-1}]</span>，玩家在每轮中可以选取其中一个元素 <span class="tex-math">a_i</span>，他将会获得本轮收益为 <span class="tex-math">a_{i-1}\times a_i\times a_{i+1}</span>，其中如果 <span class="tex-math">i-1</span> 超出数组边界，则设 <span class="tex-math">a_{i-1}=1</span>，如果 <span class="tex-math">i+1</span> 超出数组边界，则设 <span class="tex-math">a_{i+1}=1</span>。被选择的元素 <span class="tex-math">a_i</span> 会从数组中删除。玩家重复上述操作，直至数组为空。</p>
<p>玩家希望获得最大总收益。请设计一个关于 <span class="tex-math">n</span> 的多项式时间算法解决该问题。</p>
<p>示例：<br />
假设数组 <span class="tex-math">A=[3,1,5,8]</span>，<br />
选择元素 <span class="tex-math">1</span> 后，当轮收益为 <span class="tex-math">3\times1\times5</span>，数组调整为 <span class="tex-math">A=[3,5,8]</span>。<br />
选择元素 <span class="tex-math">5</span> 后，当轮收益为 <span class="tex-math">3\times5\times8</span>，数组调整为 <span class="tex-math">A=[3,8]</span>。<br />
选择元素 <span class="tex-math">3</span> 后，当轮收益为 <span class="tex-math">1\times3\times8</span>，数组调整为 <span class="tex-math">A=[8]</span>。<br />
选择元素 <span class="tex-math">8</span> 后，当轮收益为 <span class="tex-math">1\times8\times1</span>，数组调整为 <span class="tex-math">A=[\,]</span>，游戏结束。<br />
玩家获得的总收益是 <span class="tex-math">3\times1\times5+3\times5\times8+1\times3\times8+1\times8\times1=167</span>。</p>
<p>（1）请给出算法的主要思想，并给出伪代码。</p>
<p>（2）请分析你给出的算法的时间复杂度。</p>
</dd>
</dl>
</div>

## 四、附加题（根据题目要求写出解答过程；题目二选一，每题 10 分，共 10 分）

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：试卷与答案卷中本大题两题的顺序相反，此处按试卷顺序排列）</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>图 <span class="tex-math">G(V,E)</span> 的顶点着色问题（vertex coloring）是指将图 <span class="tex-math">G</span> 中的顶点进行着色，使得图中任意一条边上的两个顶点颜色不同。当且仅当图 <span class="tex-math">G</span> 存在一个不多于 <span class="tex-math">k</span> 种颜色进行着色的方案时，我们称图 <span class="tex-math">G</span> 是可以 <span class="tex-math">k</span>-顶点着色的（<span class="tex-math">k</span>-vertex-colorable）。</p>
<p>（1）证明：一个顶点度数最大值为 <span class="tex-math">\Delta</span> 的图是可以 <span class="tex-math">\Delta+1</span> 着色的。</p>
<p>（2）证明：对于可以 3-顶点着色的图 <span class="tex-math">G(V,E)</span> 中的任意一个顶点 <span class="tex-math">v</span>，他的邻居 <span class="tex-math">N(v)</span> 是可以 2 染色的（邻居指与该顶点间有边的顶点集合）。</p>
<p>（3）图 <span class="tex-math">G(V,E)</span> 中含有 <span class="tex-math">n</span> 条边。给出一个多项式时间的算法，对可以 3-顶点着色的图 <span class="tex-math">G(V,E)</span> 最多使用 <span class="tex-math">O(\sqrt{n})</span> 种颜色对其进行顶点着色。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>考虑如下的 3 维匹配问题（3-Dimensional Matching Problem）。给定不相交的三个集合 <span class="tex-math">X</span>，<span class="tex-math">Y</span> 和 <span class="tex-math">Z</span>，以及有序三元组集合 <span class="tex-math">T\subseteq X\times Y\times Z</span>。对于集合 <span class="tex-math">M\subseteq T</span>，如果 <span class="tex-math">X\cup Y\cup Z</span> 中的任意一个元素在集合 <span class="tex-math">M</span> 的三元组中最多被包含了一次，我们称 <span class="tex-math">M</span> 是一个三维匹配（3-dimensional matching）。最大三维匹配问题是指找到 <span class="tex-math">T</span> 中具有最多元素个数的三维匹配 <span class="tex-math">M</span>（即最大化 <span class="tex-math">|M|</span>）。</p>
<p>请给出一个多项式时间的算法，使得能够找到给定问题的一个三维匹配，使得这个三维匹配的大小至少为该问题最优三维匹配大小的 <span class="tex-math">1/3</span>。</p>
</dd>
</dl>
</div>
