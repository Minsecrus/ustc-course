---
title: "2022 年秋季学期算法基础期末试卷（A 卷）及参考解答"
---

# 2022 年秋季学期算法基础期末试卷（A 卷）及参考解答

<div class="exam-links">

[试题](/cs/algorithms/2022-fall-final) / [答案](/cs/algorithms/2022-fall-final-answers) / **试题+答案** · [下载 PDF（160 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/algorithms/pdf/2022-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/algorithms/latex/2022-fall-final/2022-fall-final.tex)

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
<p><strong>【解答】</strong> F，<span class="tex-math">T(n)=\Theta(n^2\log^2 n)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>(T,F)</strong> 对于红黑树中的每一个结点 <span class="tex-math">x</span>，<span class="tex-math">x</span> 的左子树和右子树的高度差至多为 <span class="tex-math">1</span>。</p>
<p><strong>【解答】</strong> F，错误。每一个结点的左子树高度不会超过右子树高度的两倍，右子树的高度也不会超过左子树高度的两倍。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>(T,F)</strong> 对于最小生成树的 Prim’s 算法，如果使用斐波那契堆来实现最小优先队列，那么它的时间复杂度是 <span class="tex-math">O(E\lg V)</span>，其中 <span class="tex-math">E</span> 是边的个数，<span class="tex-math">V</span> 是顶点个数。</p>
<p><strong>【解答】</strong> F，最小优先队列用二叉堆来实现的时间复杂度是 <span class="tex-math">O(E\lg V)</span>，斐波那契堆来实现的时间复杂度是 <span class="tex-math">O(E+V\lg V)</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>(T,F)</strong> 相比于动态规划算法，贪心算法不一定能取到最优解，但当问题具有最优子结构时，贪心算法一定取到最优解。</p>
<p><strong>【解答】</strong> F，贪心问题取最优解的需要问题具有贪心选择性质，即全局最优解可以由局部最优解推出。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>(T,F)</strong> 求解单源最短路径问题中，Bellman-Ford 算法相较于 Dijkstra 算法有两个优点：适用于图中包含权值（weight）为负数的边，并相比于 Dijkstra 算法有更优的时间复杂度。</p>
<p><strong>【解答】</strong> F，没有更小的复杂度。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>(T,F)</strong> 字符串匹配 KMP 算法需要根据主串和模式串计算出 next 数组。</p>
<p><strong>【解答】</strong> F，不需要主串。</p>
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
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2022-fall-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 例如聚集分析：对第 <span class="tex-math">i</span> 次操作，若 <span class="tex-math">i=2^m</span>，则进行堆反转，<span class="tex-math">c(i)=i+i</span>。否则 <span class="tex-math">c(i)=1</span>，则平摊代价总和 <span class="tex-math">\le n+(4n-1)\le 5n</span>。平摊代价为 <span class="tex-math">5</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对于一个带权有向图 <span class="tex-math">G=\langle V,E\rangle</span>，当图中没有负边时，Dijkstra 算法能够解决单源最短路径搜索问题。</p>
<p>（1）请分析并举例说明 Dijkstra 算法当图中存在负边时可能出现错误的原因。</p>
<p>（2）请在 Dijkstra 算法的基础上进行改进，使改进后的算法满足：只要图中不存在负边环，算法可以正确搜索有负边的带权有向图中单源最短路径。请给出改进算法的伪代码描述。</p>
<p><strong>【解答】</strong> （1）说明：Dijkstra 是基于贪心思想设计的算法，每次扩展都在找局部最优解，负边权会破坏此过程中的最优性，从而使 Dijkstra 发生错误。</p>
<p>举例：<span class="tex-math">G</span> 如下图所示，<span class="tex-math">1</span> 为源点，则最小优先队列 <span class="tex-math">Q=\{1,2,3,4\}</span>，<br />
取出 <span class="tex-math">u\leftarrow 1</span>，<span class="tex-math">d(3)=1</span>，<span class="tex-math">d(2)=2</span>，此时 <span class="tex-math">Q=\{3,2,4\}</span>，<br />
取出 <span class="tex-math">u\leftarrow 3</span>，<span class="tex-math">d(4)=2</span>，此时 <span class="tex-math">Q=\{2,4\}</span>，<br />
取出 <span class="tex-math">u\leftarrow 2</span>，<span class="tex-math">d(3)=0</span>，此时 <span class="tex-math">Q=\{4\}</span>，<br />
取出 <span class="tex-math">u\leftarrow 4</span>，<span class="tex-math">4</span> 出度为 <span class="tex-math">0</span>，不进行任何更新，则此时的结果 <span class="tex-math">d(4)=2</span>，路径为 <span class="tex-math">1\to 3\to 4</span>。<br />
但显然如果路径是 <span class="tex-math">1\to 2\to 3\to 4</span> 的话 <span class="tex-math">d(4)</span> 才是最小，为 <span class="tex-math">1</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2022-fall-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p>（2）改进后的算法如下：</p>
<p><span class="smallcaps">ModifiedDijkstra</span><span class="tex-math">(G,w,s)</span><br />
</p>
<table>
<tbody>
<tr>
<td style="text-align: right;">1.</td>
<td style="text-align: left;"><span class="smallcaps">Initialize-Single-Source</span><span class="tex-math">(G,s)</span></td>
</tr>
<tr>
<td style="text-align: right;">2.</td>
<td style="text-align: left;"><span class="tex-math">S=\emptyset</span></td>
</tr>
<tr>
<td style="text-align: right;">3.</td>
<td style="text-align: left;"><span class="tex-math">Q=G.V</span></td>
</tr>
<tr>
<td style="text-align: right;">4.</td>
<td style="text-align: left;"><strong>while</strong> <span class="tex-math">Q\ne\emptyset</span> <strong>do</strong></td>
</tr>
<tr>
<td style="text-align: right;">5.</td>
<td style="text-align: left;"><span class="tex-math">u={}</span><span class="smallcaps">Extract-Min</span><span class="tex-math">(Q)</span></td>
</tr>
<tr>
<td style="text-align: right;">6.</td>
<td style="text-align: left;"><span class="tex-math">S=S\cup\{u\}</span></td>
</tr>
<tr>
<td style="text-align: right;">7.</td>
<td style="text-align: left;"><strong>for</strong> each vertex <span class="tex-math">v\in G.\mathit{Adj}[u]</span></td>
</tr>
<tr>
<td style="text-align: right;">8.</td>
<td style="text-align: left;"><strong>if</strong> <span class="tex-math">v.d&gt;u.d+w(u,v)</span></td>
</tr>
<tr>
<td style="text-align: right;">9.</td>
<td style="text-align: left;"><span class="tex-math">v.d=u.d+w(u,v)</span></td>
</tr>
<tr>
<td style="text-align: right;">10.</td>
<td style="text-align: left;"><span class="tex-math">v.\pi=u</span></td>
</tr>
<tr>
<td style="text-align: right;">11.</td>
<td style="text-align: left;"><strong>if</strong> <span class="tex-math">v\in Q</span>, <strong>then</strong> <span class="smallcaps">Decrease-Key</span><span class="tex-math">(Q,v,v.d)</span></td>
</tr>
<tr>
<td style="text-align: right;">12.</td>
<td style="text-align: left;"><strong>else</strong> <span class="smallcaps">Insert</span><span class="tex-math">(Q,v)</span> and <span class="tex-math">S=S\setminus\{v\}</span>.</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>下图是某个有向图的一个网络流，源节点为 <span class="tex-math">s</span>，汇点为 <span class="tex-math">t</span>，请根据 <span class="smallcaps">Ford-Fulkerson</span> 方法求解该图从 <span class="tex-math">s</span> 到 <span class="tex-math">t</span> 的最大流（画出每一步的残存网络和网络流图，标明增广路径）。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2022-fall-final-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> （残存网络略）</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/algorithms/2022-fall-final-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/algorithms/2022-fall-final-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/algorithms/2022-fall-final-with-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></p>
</div>
<p><span class="exam-errata">（勘误：第三幅图中 <span class="tex-math">v_1\to v_3</span> 的标注 3/20 与流量守恒不符（<span class="tex-math">s\to v_1</span> 流入 3，<span class="tex-math">v_1\to v_2</span> 流出 1），疑为 2/20）</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>请画图描述在下列两种情况下，P、NP、NPC（NP-Complete）、NP-hard 之间的相互关系。</p>
<p>（1）假设 <span class="tex-math">\mathrm{P}\ne\mathrm{NP}</span>；</p>
<p>（2）假设 <span class="tex-math">\mathrm{P}=\mathrm{NP}</span>。</p>
<p><strong>【解答】</strong> </p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2022-fall-final-with-answers-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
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
<p><strong>【解答】</strong> 规则定义：设学生 A 和学生 B 左右相邻，A 在 B 左边；<br />
左规则：当 <span class="tex-math">\mathit{Score}_B&gt;\mathit{Score}_A</span> 时，B 的糖比 A 的糖数量多。<br />
右规则：当 <span class="tex-math">\mathit{Score}_A&gt;\mathit{Score}_B</span> 时，A 的糖比 B 的糖数量多。<br />
相邻的学生中，评分高的学生必须获得更多的糖果等价于所有学生满足左规则且满足右规则。</p>
<p>算法流程：先从左至右遍历学生成绩，按照以下规律，并记录在数组 left 中：<br />
先给所有学生 <span class="tex-math">1</span> 颗糖；<br />
若 <span class="tex-math">\mathit{Score}_{i+1}&gt;\mathit{Score}_i</span>，则第 <span class="tex-math">i+1</span> 个小朋友比第 <span class="tex-math">i</span> 个小朋友多一颗糖。<br />
若 <span class="tex-math">\mathit{Score}_{i+1}\le\mathit{Score}_i</span>，则第 <span class="tex-math">i+1</span> 个小朋友的糖数量不变。<br />
同理，在此规则下从右至左遍历学生成绩并记录在 right 中，可以保证所有学生糖数量满足右规则。<br />
最终，取以上 2 轮遍历 left 和 right 对应学生糖果数的最大值，这样则同时满足左规则和右规则，即得到每个同学的最少糖果数量。</p>
<p>可行性说明：设学生 A 和学生 B 左右相邻，A 在 B 左边；<span class="tex-math">A=B</span> 的情况不用考虑两人糖果的多少。假设 <span class="tex-math">A&lt;B</span>，此时设 <span class="tex-math">\mathit{left}[A]=x</span>，<span class="tex-math">\mathit{left}[B]=\mathit{left}[A]+1=x+1</span>，<span class="tex-math">\mathit{right}[A]=1</span>，<span class="tex-math">\mathit{right}[B]=y\ge 1</span>，因此 <span class="tex-math">\max\{x,1\}&lt;\max\{x+1,y\}</span>。<span class="tex-math">A&gt;B</span> 的情况同理。</p>
<p>另一边需要说明糖果数目不能取得更少，由于学生 <span class="tex-math">i</span> 的糖果至少要比 <span class="tex-math">\mathit{left}[i]</span> 和 <span class="tex-math">\mathit{right}[i]</span> 都大，才能同时满足左规则和右规则。否则，不满足某一边规则，就无法满足评分高的学生必须获得更多的糖果。</p>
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
<p><strong>【解答】</strong> 基于递归思想，我们可以假设有两个元素 <span class="tex-math">(i,j)</span>，在这两个元素间内最后一次取走的是元素 <span class="tex-math">k</span>（<span class="tex-math">i&lt;k&lt;j</span>）的话（说明取走 <span class="tex-math">k</span> 之后 <span class="tex-math">i</span> 和 <span class="tex-math">j</span> 变成相邻状态），那么这次取走之后就会在之前计算的最大值基础上继续加上 <code>a[i]*a[k]*a[j]</code>。</p>
<p>以此延伸，假如 <span class="tex-math">(i,j)</span> 之间有不止一个元素，也就是除 <span class="tex-math">k</span> 以外还有元素，那么如何求这个区间 <span class="tex-math">(i,j)</span> 的最大乘积呢？</p>
<p>定义 <code>dp[i][j]</code> 为在区间 <span class="tex-math">(i,j)</span> 上只能取走 <span class="tex-math">(i,j)</span> 中间的数，但不能取走 <span class="tex-math">i,j</span>，最后得到的最大乘积和。继续假设有一个 <span class="tex-math">k</span>，这个 <span class="tex-math">k</span> 是 <span class="tex-math">[i,j]</span> 最后一个取走的数字，那么在取走 <span class="tex-math">k</span> 之前已经进行了数个步骤确定了这些步骤的最大值，也就是说在取走 <span class="tex-math">k</span> 后的最大乘积</p>
<pre><code>sum = dp[i][j] = max(dp[i][j], (dp[i][k] + dp[k][j] + a[i] * a[k] * a[j]));</code></pre>
<p>对公式进行解释就是取走 <span class="tex-math">k</span> 右边的所有数字得到的 <code>dp[i][k]</code> 和取走 <span class="tex-math">k</span> 左边的所有数字得到的最大值 <code>dp[k][j]</code>。<span class="exam-note">（注：原答案未给出伪代码与第（2）问的复杂度分析）</span></p>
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
<p><strong>【解答】</strong> 1) 假定 <span class="tex-math">N(v)</span> 不是二分图。那么他存在一个奇圈，每一个点都与点 <span class="tex-math">v</span> 相邻。可以发现这样的一个图不能被三染色，与假设矛盾。</p>
<p>2）逐个对图中的点进行染色即可完成。具体过程，对于一个尚未染色的点，将其染色为与他的邻居均不相同的颜色，重复上述过程直至所有的点都被染色为止。证明：由于顶点度数最大值为 <span class="tex-math">\Delta</span>，因此需要的颜色数量不会超过 <span class="tex-math">\Delta+1</span>。</p>
<p><span class="exam-errata">（勘误：原答案 1)、2) 的内容与题目（1）（2）对调：1) 实为第（2）问的解答，2) 实为第（1）问的解答）</span></p>
<p>3) 1. 考虑集合 <span class="tex-math">S=\{v\in V \mid d(v)\ge\sqrt{n}\}</span>。将其中的点 <span class="tex-math">v\in S</span> 染色为 <span class="tex-math">c_{v1}</span>，<span class="tex-math">v</span> 的邻居染色为 <span class="tex-math">c_{v2}</span> 与 <span class="tex-math">c_{v3}</span>。2. 剩余的点最大度数小于 <span class="tex-math">\sqrt{n}</span>。根据第二问所述方式进行染色。</p>
<p>上述算法多项式时间内可解。两个部分所用的颜色数均为 <span class="tex-math">O(\sqrt{n})</span>。因此所需要的颜色数为 <span class="tex-math">O(\sqrt{n})</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>考虑如下的 3 维匹配问题（3-Dimensional Matching Problem）。给定不相交的三个集合 <span class="tex-math">X</span>，<span class="tex-math">Y</span> 和 <span class="tex-math">Z</span>，以及有序三元组集合 <span class="tex-math">T\subseteq X\times Y\times Z</span>。对于集合 <span class="tex-math">M\subseteq T</span>，如果 <span class="tex-math">X\cup Y\cup Z</span> 中的任意一个元素在集合 <span class="tex-math">M</span> 的三元组中最多被包含了一次，我们称 <span class="tex-math">M</span> 是一个三维匹配（3-dimensional matching）。最大三维匹配问题是指找到 <span class="tex-math">T</span> 中具有最多元素个数的三维匹配 <span class="tex-math">M</span>（即最大化 <span class="tex-math">|M|</span>）。</p>
<p>请给出一个多项式时间的算法，使得能够找到给定问题的一个三维匹配，使得这个三维匹配的大小至少为该问题最优三维匹配大小的 <span class="tex-math">1/3</span>。</p>
<p><strong>【解答】</strong> （答案卷中附有题例：<span class="tex-math">X=\{x_1,x_2,x_3,x_4\}</span>，<span class="tex-math">Y=\{y_1,y_2,y_3,y_4\}</span>，<span class="tex-math">Z=\{z_1,z_2,z_3,z_4\}</span>，<span class="tex-math">T=\{(x_1,y_1,z_1),(x_1,y_2,z_2),(x_2,y_2,z_3)\}</span>。<span class="tex-math">M=\{(x_1,y_1,z_1),(x_2,y_2,z_3)\}</span> 是 <span class="tex-math">T</span> 中的一个三维匹配，而 <span class="tex-math">N=\{(x_1,y_2,z_2),(x_2,y_2,z_3)\}</span> 不是 <span class="tex-math">T</span> 中的一个三维匹配。这是因为 <span class="tex-math">N</span> 中的两个元素同时包含了 <span class="tex-math">y_2</span>。）</p>
<p>在 3D-matching 中，每一个匹配中的边是一个三角形，类似于最大化二匹配问题。我们逐个添加三角形直到不能再添加三角形为止。</p>
<p>证明：每一个使用上述算法获得的三维匹配，至多占用最优解中的 3 个三维匹配的点。可以通过反证法证明近似比。</p>
</dd>
</dl>
</div>
