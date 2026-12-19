---
title: "2020 年秋季学期算法基础期末试卷（A 卷）及参考解答"
---

# 2020 年秋季学期算法基础期末试卷（A 卷）及参考解答

<div class="exam-links">

[试题](/cs/algorithms/2020-fall-final) / [答案](/cs/algorithms/2020-fall-final-answers) / **试题+答案** · [下载 PDF（153 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/algorithms/pdf/2020-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/algorithms/latex/2020-fall-final/2020-fall-final.tex)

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
<p>（根据表述判断正误，并简要说明理由；每题 5 分，共 30 分；每一题判断答案正确得 2 分，解释理由正确得 3 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) 设 <span class="tex-math">T(1)=O(1)</span>. 递归式 <span class="tex-math">T(n)=2T(\frac{n}{2})+n\log n</span> 的解是 <span class="tex-math">T(n)=\Theta(n\log^2 n)</span>。</p>
<p><strong>【解答】</strong> T。由试卷提供的主定理第二条可以计算得知，该递归式正确。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) 在桶排序 (Bucket Sort) 中，若我们将每个桶中的排序算法修改为快速排序，则桶排序的最坏时间复杂度变为 <span class="tex-math">O(n\log n)</span>.</p>
<p><strong>【解答】</strong> F，快速排序最坏时间复杂度是 <span class="tex-math">O(n^2)</span>，所以桶排序的最坏时间复杂度也为 <span class="tex-math">O(n^2)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) 红黑树是一棵二叉搜索树，对于其中每一个结点，其左子树与右子树的高度至多相差为 1。</p>
<p><strong>【解答】</strong> F，红黑树左右子树的高度差是在两倍之内，而不是 1.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) 采用贪心算法能够求得最优解的问题一定符合拟阵属性 (Matroid)。</p>
<p><strong>【解答】</strong> F，拟阵理论不能完全覆盖所有的贪心算法（如赫夫曼编码问题），但它可以覆盖大多数具有实际意义的情况。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) Bellman-Ford 算法和 Dijkstra 算法都可求解单源最短路径问题。Bellman-Ford 算法有两个优点：适用于图中包含权值（weight）为负数的边，并相比于 Dijkstra 算法有更优的时间复杂度。</p>
<p><strong>【解答】</strong> F，没有更小的复杂度。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) 如果 <span class="tex-math">NP=NPC</span>，那么 <span class="tex-math">P=NP</span>。</p>
<p><strong>【解答】</strong> T，如果 <span class="tex-math">NP=NPC</span>，那么所有的 NP 问题都可以多项式时间规约到 NPC 问题，而 P 问题又属于 NP 问题，那么 <span class="tex-math">P=NP=NPC</span>。</p>
</dd>
</dl>
</div>

## 二、简答题

<div class="exam-body" v-pre>
<p>（根据题目要求写出解答过程；每题 10 分，共 40 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>假设你已经有了一个最坏情况下是线性时间的用于求解中位数的“黑箱”子程序，设计一个能在线性时间内解决任意顺序统计量的选择问题算法，简要介绍该算法（文字描述算法思想或者伪代码表示），并说明算法的正确性。</p>
<p><strong>【解答】</strong> 使用黑箱程序找到中位数，根据中位数将数组分为两部分。如果要找的顺序统计量小于原始数组的一半长度，则在数据的前一半重复这一过程，如果大于，则在后一半重复这一过程，如果等于原始数组的一半长度，则返回该中位数。</p>
<p>正确性：每次重复该黑箱程序所消耗的时间为 <span class="tex-math">O()</span><span class="exam-errata">（勘误：原文括号内为空）</span>，该程序最多重复至数组长度为 1，因此整个过程的最大时间复杂度是 <span class="tex-math">O(n)+O(2/n)+O(4/n)+\dots+O(1)=O(n)</span><span class="exam-errata">（勘误：疑为 <span class="tex-math">O(n)+O(n/2)+O(n/4)+\dots+O(1)</span>）</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>请用自己的语言简述动态规划 (Dynamic Programming) 和分治法 (Divide &amp; Conquer) 在算法设计思想、适应场景上的异同点。</p>
<p><strong>【解答】</strong> 一、分治法与动态规划主要共同点：</p>
<p>1) 二者都要求原问题具有最优子结构性质，都是将原问题分而治之，分解成若干个规模较小（小到很容易解决的程度）的子问题。然后将子问题的解合并，形成原问题的解。</p>
<p>二、分治法与动态规划实现方法：</p>
<p>① 分治法通常利用递归求解。</p>
<p>② 动态规划通常利用迭代法自底向上求解，但也能用具有记忆功能的递归法自顶向下求解。</p>
<p>三、分治法与动态规划主要区别：</p>
<p>① 分治法将分解后的子问题看成相互独立的。</p>
<p>② 动态规划将分解后的子问题理解为相互间有联系，有重叠部分。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>建立有限自动机（DFA）是字符串匹配的一种方法。请对模式 (Pattern) <span class="tex-math">P=ababba</span> 构造出相应的字符串匹配自动机。</p>
<p><strong>【解答】</strong> 字符串匹配自动机：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2020-fall-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>下图是某个有向图的一个网络流，请根据 <span class="smallcaps">ford-fulkerson</span> 算法，给出基于该流的残存网络，并且寻找增广路径，求出一个更大的流，重复这个过程，直到获得原始流网络的一个最大流。（画出每一步的残存网络和网络流图，标明增广路径）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2020-fall-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span> <span class="exam-note">（注：参考答案中此处（二、4）为另一题，现照录如下：）</span></p>
<p>给定直线上 <span class="tex-math">n</span> 个点，你需要找其中的一对点，使得在 <span class="tex-math">n</span> 个点的所有点对中，该点对的距离最小。请使用分治法来解决这个问题（文字描述算法思想或者伪代码表示），并分析算法的时间复杂性。</p>
<p>分析：将集合 <span class="tex-math">S</span> 分成两个子集 <span class="tex-math">S_1</span> 和 <span class="tex-math">S_2</span>，每个子集中有 <span class="tex-math">n/2</span> 个点。然后在每个子集中递归地求其最接近的点对。之后在合并步骤中，分两种情况：一是集合 <span class="tex-math">S</span> 中最接近的两个点都在子集 <span class="tex-math">S_1</span> 或 <span class="tex-math">S_2</span> 中，二是这两个点分别在 <span class="tex-math">S_1</span> 和 <span class="tex-math">S_2</span> 中。通过观察发现，当合并时，最接近的两个点一定是前一个序列的最大和后一个序列的最小点。时间复杂度：<span class="tex-math">T(2)=1</span>，<span class="tex-math">T(n)=2T(n/2)+O(n)</span>，根据 Master 定理，其时间复杂度为 <span class="tex-math">O(n\log n)</span>。</p>
<p><span class="exam-note">（注：参考答案在三、2 之后另有“2. 最大流问题”：(1) 一个边在残存网络中，当且仅当这个边在原始网络流图中。判断该陈述是否正确并简要说明原因。(2) 同本题。其下所附“答案”实为三、1 的最小生成树图及 (2) 的解答，已移至三、1。）</span></p>
</dd>
</dl>
</div>

## 三、综合题

<div class="exam-body" v-pre>
<p>（根据题目要求写出解答过程；每题 15 分，共 30 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(1) 使用克鲁斯卡尔 (Kruskal) 或者普利姆 (Prim) 算法求从顶点 <span class="tex-math">A</span> 开始的一颗最小生成树，给出最终结果即可。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2020-fall-final-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p><span class="exam-note">（注：原图中 C–F 边未标权值）</span></p>
<p>(2) 给定无向带权图 <span class="tex-math">G=(V,E)</span> 以及图 <span class="tex-math">G</span> 的最小生成树 <span class="tex-math">T</span>。若减小图 <span class="tex-math">G</span> 中某条边 <span class="tex-math">e</span> (<span class="tex-math">e\in E</span>) 的权值，<span class="tex-math">G</span> 的最小生成树可能发生变化。请给出在 <span class="tex-math">O(|V|)</span> 时间内更新 <span class="tex-math">T</span> 的算法。</p>
<p><strong>【解答】</strong> (1)</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2020-fall-final-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
<p><span class="exam-errata">（勘误：原题图中无 C–D 边；按原题图，权为 4 的连接边应为 D–F 或 F–G，总权值同为 16）</span></p>
<p>(2) 如果减小了 <span class="tex-math">T</span> 中的边，那么 <span class="tex-math">T</span> 不变；如果减小了 <span class="tex-math">G-T</span> 中的边，那么把减小的边加入 <span class="tex-math">T</span>，肯定会形成环。我们把环中最大的边删除。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>给定一个整数数组 <span class="tex-math">A[1:n]</span>，找到一个具有最大和的连续子数组（子数组最少包含一个元素），比如数组 <span class="tex-math">[-1,7,-2,3]</span> 的一个具有最大和的连续子数组为 <span class="tex-math">[7,-2,3]</span>.</p>
<p>(1) 基于分治思想设计算法，并分析其时间复杂度（算法时间复杂度不得超过 <span class="tex-math">O(n\log n)</span>）。</p>
<p>(2) 用动态规划的方法在 <span class="tex-math">O(n)</span> 时间内求解该问题，根据你的思路列出你用到的边界条件和状态转移方程。</p>
<p><strong>【解答】</strong> (1) 算法思想：将数组分为两个相等子数组，则最大子数组要么出现在左边的数组里，要么出现在右边的子数组里，要么横跨左右数组。所以每个子数组分别递归求得的最大子数组为 <span class="tex-math">S_1</span>，<span class="tex-math">S_2</span>，从原数组的中间出发，沿向数组首尾方向分别累加求和，分别找出左右两边的最大和 <span class="tex-math">S_3</span>，比较 <span class="tex-math">S_1,S_2,S_3</span> 的大小，最大的值对应的子数组即为所求。时间复杂度的递归方程为 <span class="tex-math">T(n)=2T(n/2)+O(n)</span>，可以求得时间复杂度为 <span class="tex-math">O(n)</span><span class="exam-errata">（勘误：由该递归式应得 <span class="tex-math">O(n\log n)</span>）</span>。</p>
<p>(2) 我们用 <span class="tex-math">f(i)</span> 代表以第 <span class="tex-math">i</span> 个数结尾的连续子数组的最大和，我们要求的答案就是 <span class="tex-math">\max_{1\le i\le n}\{f(i)\}</span>，而状态转移方程是 <span class="tex-math">f(i)=\max\{f(i-1)+A[i],A[i]\}</span>. 我们在计算 <span class="tex-math">f(i)</span> 的时候，更新 <span class="tex-math">f(i)</span> 对应的子数组开始和结束的位置即可。</p>
</dd>
</dl>
</div>

## 四、附加题

<div class="exam-body" v-pre>
<p>（根据题目要求写出解答过程；<strong>题目二选一，每题 10 分，共 10 分</strong>）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>在经典任务调度中，有 <span class="tex-math">m</span> 台相同的机器，<span class="tex-math">n</span> 个不同的任务，任务 <span class="tex-math">i\,(1\le i\le n)</span> 的计算时间为 <span class="tex-math">c_i</span>。每个任务都必须调度到某一台机器上执行计算，计算任务开始后不可中断。</p>
<p>设 <span class="tex-math">A_j</span> 是被调度到机器 <span class="tex-math">j</span> 上的任务的集合，<span class="tex-math">L_j=\sum_{i\in A_j}c_i</span> 为机器 <span class="tex-math">j</span> 的负载。那么，所有机器的最大负载 (makespan) 则定义为 <span class="tex-math tex-display">\max_j L_j.</span></p>
<p>问题：现假设有 <span class="tex-math">m</span> 台相同的机器，<span class="tex-math">n</span> 个不同的任务，每个任务的时间为 <span class="tex-math">c_i\,(1\le i\le n)</span>，设计多项式时间的算法，将每一个任务调度到某一台机器上，并且尽可能最小化最大负载。分析其时间复杂度，并证明其近似比。</p>
<p><strong>【解答】</strong> <strong>Analysis</strong></p>
<p>Consider the job that finishes as the last one, suppose it was started at time <span class="tex-math">t</span> and its running time is <span class="tex-math">T</span>.</p>
<p>At all times before <span class="tex-math">t</span>, all the machines are busy, as otherwise the last job would be scheduled earlier. Hence the optimal makespan <span class="tex-math">T_{opt}</span> is at least <span class="tex-math">T_{opt}\ge t+\frac{T}{m}</span>, as the optimal schedule has to schedule all the jobs.</p>
<p>We certainly have <span class="tex-math">T_{opt}\ge T</span>, as the optimal schedule takes time <span class="tex-math">T</span> to process even this single job.</p>
<p>Combining these two inequalities we get that the makespan of the on-line solution, which is <span class="tex-math">t+T</span>, is bounded by <span class="tex-math tex-display">t+T=t+\frac{T}{m}+\Bigl(1-\frac{1}{m}\Bigr)T\le\Bigl(2-\frac{1}{m}\Bigr)T_{opt}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>以 C 语言的数组为例，固定长度的列表在添加新元素时可能会面临空间不足的问题，因此产生了动态长度的列表技术（简称动态表）。动态表具有容量（capacity）和大小（size）两个属性，容量代表其管理的内存大小，容量为 <span class="tex-math">k</span> 则意味着内存最多可以保存 <span class="tex-math">k</span> 个元素；大小则表示内部实际保存的元素数量。动态表的大小一定不大于其容量，如下图所示。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2020-fall-final-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
<p>在动态表的<strong>尾部</strong>插入或者删除一个元素（分别称为插入和弹出操作）只花费常数 1 的时间。但是在执行插入操作时，如果当前动态表的大小和容量相等，缺少新元素的存储空间，通常将采用申请两倍容量的<strong>连续内存空间</strong>，复制原始的数据到新内存空间中，再释放原有内存空间的方法。假如当前动态表的容量和大小都是 <span class="tex-math">k</span>，简单起见，申请 <span class="tex-math">2k</span> 大小的内存视为花费 <span class="tex-math">2k</span> 时间，复制数量为 <span class="tex-math">k</span> 的数据视为花费 <span class="tex-math">k</span> 的时间，释放大小为 <span class="tex-math">k</span> 内存则花费 <span class="tex-math">k</span> 的时间。这意味着，在动态表装满之后，插入新元素花费 <span class="tex-math">4k+1</span> 的时间，因此插入操作最坏情形的时间代价是线性的。假设只存在插入操作，那么上述插入管理动态表方法的均摊复杂度为 <span class="tex-math">O(1)</span>，而且使得容量和大小的比值在 <span class="tex-math">[1,2]</span> 之间，确保了较高的内存利用率。</p>
<p>问题：我们设定动态表初始情况下容量和大小都为 1，并且动态表始终非空（始终至少包含一个元素）。假设操作是由插入和弹出操作混合的序列，以伪代码的形式设计动态表的插入和弹出算法。证明对于任意操作序列，操作的均摊复杂度均为 <span class="tex-math">O(1)</span>；并且在任一时刻，动态表的容量和大小之比都在 <span class="tex-math">[1,c]</span> 之间，其中 <span class="tex-math">c</span> 为常数。</p>
<p><strong>【解答】</strong> 简单起见，假设不存在某一个弹出操作，在执行完毕后动态表为空。</p>
<p>弹出算法：当占用的内存空间小于容量 <span class="tex-math">1/4</span> 的，减半容量。证明：无论是减半或者是加倍，修改容量的之后容量和大小的比值都是 2。因此我们以大小为 <span class="tex-math">k</span>，容量为 <span class="tex-math">2k</span> 为基础，考虑下一次变换时容量变为 <span class="tex-math">4k</span> 或者 <span class="tex-math">k</span> 的平摊复杂度即可。在两次转移之间，最短的操作序列是只有增长或者只有减少，这两种最短的情况摊还复杂度都是常数。</p>
</dd>
</dl>
</div>
