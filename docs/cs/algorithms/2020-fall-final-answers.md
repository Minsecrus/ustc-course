---
title: "2020 年秋季学期算法基础期末试卷（A 卷）参考解答"
---

# 2020 年秋季学期算法基础期末试卷（A 卷）参考解答

<div class="exam-links">

[试题](/cs/algorithms/2020-fall-final) / **答案** / [试题+答案](/cs/algorithms/2020-fall-final-with-answers) · [下载 PDF（117 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/algorithms/pdf/2020-fall-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/algorithms/latex/2020-fall-final/2020-fall-final.tex)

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
<p>T。由试卷提供的主定理第二条可以计算得知，该递归式正确。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>F，快速排序最坏时间复杂度是 <span class="tex-math">O(n^2)</span>，所以桶排序的最坏时间复杂度也为 <span class="tex-math">O(n^2)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>F，红黑树左右子树的高度差是在两倍之内，而不是 1.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>F，拟阵理论不能完全覆盖所有的贪心算法（如赫夫曼编码问题），但它可以覆盖大多数具有实际意义的情况。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>F，没有更小的复杂度。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>T，如果 <span class="tex-math">NP=NPC</span>，那么所有的 NP 问题都可以多项式时间规约到 NPC 问题，而 P 问题又属于 NP 问题，那么 <span class="tex-math">P=NP=NPC</span>。</p>
</dd>
</dl>
</div>

## 二、简答题

<div class="exam-body" v-pre>
<p>（根据题目要求写出解答过程；每题 10 分，共 40 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>使用黑箱程序找到中位数，根据中位数将数组分为两部分。如果要找的顺序统计量小于原始数组的一半长度，则在数据的前一半重复这一过程，如果大于，则在后一半重复这一过程，如果等于原始数组的一半长度，则返回该中位数。</p>
<p>正确性：每次重复该黑箱程序所消耗的时间为 <span class="tex-math">O()</span><span class="exam-errata">（勘误：原文括号内为空）</span>，该程序最多重复至数组长度为 1，因此整个过程的最大时间复杂度是 <span class="tex-math">O(n)+O(2/n)+O(4/n)+\dots+O(1)=O(n)</span><span class="exam-errata">（勘误：疑为 <span class="tex-math">O(n)+O(n/2)+O(n/4)+\dots+O(1)</span>）</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>一、分治法与动态规划主要共同点：</p>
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
<p>字符串匹配自动机：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2020-fall-final-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="exam-no-ans">（暂无对应参考解答。）</span> <span class="exam-note">（注：参考答案中此处（二、4）为另一题，现照录如下：）</span></p>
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
<p>(1)</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2020-fall-final-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p><span class="exam-errata">（勘误：原题图中无 C–D 边；按原题图，权为 4 的连接边应为 D–F 或 F–G，总权值同为 16）</span></p>
<p>(2) 如果减小了 <span class="tex-math">T</span> 中的边，那么 <span class="tex-math">T</span> 不变；如果减小了 <span class="tex-math">G-T</span> 中的边，那么把减小的边加入 <span class="tex-math">T</span>，肯定会形成环。我们把环中最大的边删除。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(1) 算法思想：将数组分为两个相等子数组，则最大子数组要么出现在左边的数组里，要么出现在右边的子数组里，要么横跨左右数组。所以每个子数组分别递归求得的最大子数组为 <span class="tex-math">S_1</span>，<span class="tex-math">S_2</span>，从原数组的中间出发，沿向数组首尾方向分别累加求和，分别找出左右两边的最大和 <span class="tex-math">S_3</span>，比较 <span class="tex-math">S_1,S_2,S_3</span> 的大小，最大的值对应的子数组即为所求。时间复杂度的递归方程为 <span class="tex-math">T(n)=2T(n/2)+O(n)</span>，可以求得时间复杂度为 <span class="tex-math">O(n)</span><span class="exam-errata">（勘误：由该递归式应得 <span class="tex-math">O(n\log n)</span>）</span>。</p>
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
<p><strong>Analysis</strong></p>
<p>Consider the job that finishes as the last one, suppose it was started at time <span class="tex-math">t</span> and its running time is <span class="tex-math">T</span>.</p>
<p>At all times before <span class="tex-math">t</span>, all the machines are busy, as otherwise the last job would be scheduled earlier. Hence the optimal makespan <span class="tex-math">T_{opt}</span> is at least <span class="tex-math">T_{opt}\ge t+\frac{T}{m}</span>, as the optimal schedule has to schedule all the jobs.</p>
<p>We certainly have <span class="tex-math">T_{opt}\ge T</span>, as the optimal schedule takes time <span class="tex-math">T</span> to process even this single job.</p>
<p>Combining these two inequalities we get that the makespan of the on-line solution, which is <span class="tex-math">t+T</span>, is bounded by <span class="tex-math tex-display">t+T=t+\frac{T}{m}+\Bigl(1-\frac{1}{m}\Bigr)T\le\Bigl(2-\frac{1}{m}\Bigr)T_{opt}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>简单起见，假设不存在某一个弹出操作，在执行完毕后动态表为空。</p>
<p>弹出算法：当占用的内存空间小于容量 <span class="tex-math">1/4</span> 的，减半容量。证明：无论是减半或者是加倍，修改容量的之后容量和大小的比值都是 2。因此我们以大小为 <span class="tex-math">k</span>，容量为 <span class="tex-math">2k</span> 为基础，考虑下一次变换时容量变为 <span class="tex-math">4k</span> 或者 <span class="tex-math">k</span> 的平摊复杂度即可。在两次转移之间，最短的操作序列是只有增长或者只有减少，这两种最短的情况摊还复杂度都是常数。</p>
</dd>
</dl>
</div>
