---
title: "2022 年秋季学期算法基础期末试卷（A 卷）参考解答"
---

# 2022 年秋季学期算法基础期末试卷（A 卷）参考解答

<div class="exam-links">

[试题](/cs/algorithms/2022-fall-final) / **答案** / [试题+答案](/cs/algorithms/2022-fall-final-with-answers) · [下载 PDF（134 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/algorithms/pdf/2022-fall-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/algorithms/latex/2022-fall-final/2022-fall-final.tex)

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
<p>F，<span class="tex-math">T(n)=\Theta(n^2\log^2 n)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>F，错误。每一个结点的左子树高度不会超过右子树高度的两倍，右子树的高度也不会超过左子树高度的两倍。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>F，最小优先队列用二叉堆来实现的时间复杂度是 <span class="tex-math">O(E\lg V)</span>，斐波那契堆来实现的时间复杂度是 <span class="tex-math">O(E+V\lg V)</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>F，贪心问题取最优解的需要问题具有贪心选择性质，即全局最优解可以由局部最优解推出。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>F，没有更小的复杂度。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>F，不需要主串。</p>
</dd>
</dl>
</div>

## 二、简答题（根据题目要求写出解答过程；每题 10 分，共 40 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>例如聚集分析：对第 <span class="tex-math">i</span> 次操作，若 <span class="tex-math">i=2^m</span>，则进行堆反转，<span class="tex-math">c(i)=i+i</span>。否则 <span class="tex-math">c(i)=1</span>，则平摊代价总和 <span class="tex-math">\le n+(4n-1)\le 5n</span>。平摊代价为 <span class="tex-math">5</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（1）说明：Dijkstra 是基于贪心思想设计的算法，每次扩展都在找局部最优解，负边权会破坏此过程中的最优性，从而使 Dijkstra 发生错误。</p>
<p>举例：<span class="tex-math">G</span> 如下图所示，<span class="tex-math">1</span> 为源点，则最小优先队列 <span class="tex-math">Q=\{1,2,3,4\}</span>，<br />
取出 <span class="tex-math">u\leftarrow 1</span>，<span class="tex-math">d(3)=1</span>，<span class="tex-math">d(2)=2</span>，此时 <span class="tex-math">Q=\{3,2,4\}</span>，<br />
取出 <span class="tex-math">u\leftarrow 3</span>，<span class="tex-math">d(4)=2</span>，此时 <span class="tex-math">Q=\{2,4\}</span>，<br />
取出 <span class="tex-math">u\leftarrow 2</span>，<span class="tex-math">d(3)=0</span>，此时 <span class="tex-math">Q=\{4\}</span>，<br />
取出 <span class="tex-math">u\leftarrow 4</span>，<span class="tex-math">4</span> 出度为 <span class="tex-math">0</span>，不进行任何更新，则此时的结果 <span class="tex-math">d(4)=2</span>，路径为 <span class="tex-math">1\to 3\to 4</span>。<br />
但显然如果路径是 <span class="tex-math">1\to 2\to 3\to 4</span> 的话 <span class="tex-math">d(4)</span> 才是最小，为 <span class="tex-math">1</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2022-fall-final-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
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
<p>（残存网络略）</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/algorithms/2022-fall-final-answers-fig-02.svg" alt="图 2" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/algorithms/2022-fall-final-answers-fig-03.svg" alt="图 3" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/algorithms/2022-fall-final-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></p>
</div>
<p><span class="exam-errata">（勘误：第三幅图中 <span class="tex-math">v_1\to v_3</span> 的标注 3/20 与流量守恒不符（<span class="tex-math">s\to v_1</span> 流入 3，<span class="tex-math">v_1\to v_2</span> 流出 1），疑为 2/20）</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2022-fall-final-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>

## 三、综合题（根据题目要求写出解答过程；每题 15 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>规则定义：设学生 A 和学生 B 左右相邻，A 在 B 左边；<br />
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
<p>基于递归思想，我们可以假设有两个元素 <span class="tex-math">(i,j)</span>，在这两个元素间内最后一次取走的是元素 <span class="tex-math">k</span>（<span class="tex-math">i&lt;k&lt;j</span>）的话（说明取走 <span class="tex-math">k</span> 之后 <span class="tex-math">i</span> 和 <span class="tex-math">j</span> 变成相邻状态），那么这次取走之后就会在之前计算的最大值基础上继续加上 <code>a[i]*a[k]*a[j]</code>。</p>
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
<p>1) 假定 <span class="tex-math">N(v)</span> 不是二分图。那么他存在一个奇圈，每一个点都与点 <span class="tex-math">v</span> 相邻。可以发现这样的一个图不能被三染色，与假设矛盾。</p>
<p>2）逐个对图中的点进行染色即可完成。具体过程，对于一个尚未染色的点，将其染色为与他的邻居均不相同的颜色，重复上述过程直至所有的点都被染色为止。证明：由于顶点度数最大值为 <span class="tex-math">\Delta</span>，因此需要的颜色数量不会超过 <span class="tex-math">\Delta+1</span>。</p>
<p><span class="exam-errata">（勘误：原答案 1)、2) 的内容与题目（1）（2）对调：1) 实为第（2）问的解答，2) 实为第（1）问的解答）</span></p>
<p>3) 1. 考虑集合 <span class="tex-math">S=\{v\in V \mid d(v)\ge\sqrt{n}\}</span>。将其中的点 <span class="tex-math">v\in S</span> 染色为 <span class="tex-math">c_{v1}</span>，<span class="tex-math">v</span> 的邻居染色为 <span class="tex-math">c_{v2}</span> 与 <span class="tex-math">c_{v3}</span>。2. 剩余的点最大度数小于 <span class="tex-math">\sqrt{n}</span>。根据第二问所述方式进行染色。</p>
<p>上述算法多项式时间内可解。两个部分所用的颜色数均为 <span class="tex-math">O(\sqrt{n})</span>。因此所需要的颜色数为 <span class="tex-math">O(\sqrt{n})</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（答案卷中附有题例：<span class="tex-math">X=\{x_1,x_2,x_3,x_4\}</span>，<span class="tex-math">Y=\{y_1,y_2,y_3,y_4\}</span>，<span class="tex-math">Z=\{z_1,z_2,z_3,z_4\}</span>，<span class="tex-math">T=\{(x_1,y_1,z_1),(x_1,y_2,z_2),(x_2,y_2,z_3)\}</span>。<span class="tex-math">M=\{(x_1,y_1,z_1),(x_2,y_2,z_3)\}</span> 是 <span class="tex-math">T</span> 中的一个三维匹配，而 <span class="tex-math">N=\{(x_1,y_2,z_2),(x_2,y_2,z_3)\}</span> 不是 <span class="tex-math">T</span> 中的一个三维匹配。这是因为 <span class="tex-math">N</span> 中的两个元素同时包含了 <span class="tex-math">y_2</span>。）</p>
<p>在 3D-matching 中，每一个匹配中的边是一个三角形，类似于最大化二匹配问题。我们逐个添加三角形直到不能再添加三角形为止。</p>
<p>证明：每一个使用上述算法获得的三维匹配，至多占用最优解中的 3 个三维匹配的点。可以通过反证法证明近似比。</p>
</dd>
</dl>
</div>
