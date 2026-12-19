---
title: "2024 年秋季学期算法基础期末试卷及参考解答"
---

# 2024 年秋季学期算法基础期末试卷及参考解答

<div class="exam-links">

[试题](/cs/algorithms/2024-fall-final) / [答案](/cs/algorithms/2024-fall-final-answers) / **试题+答案** · [下载 PDF（187 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/algorithms/pdf/2024-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/algorithms/latex/2024-fall-final/2024-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>主定理</strong>：令 <span class="tex-math">a\ge1</span> 和 <span class="tex-math">b&gt;1</span> 是常数，<span class="tex-math">f(n)</span> 是一个函数，<span class="tex-math">T(n)</span> 是定义在非负整数上的递归式： <span class="tex-math tex-display">T(n)=aT(n/b)+f(n)</span> 其中我们将 <span class="tex-math">n/b</span> 解释为 <span class="tex-math">\lfloor n/b\rfloor</span> 或 <span class="tex-math">\lceil n/b\rceil</span>。那么 <span class="tex-math">T(n)</span> 有如下渐进界：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>若对某个常数 <span class="tex-math">\varepsilon&gt;0</span> 有 <span class="tex-math">f(n)=O(n^{\log_b a-\varepsilon})</span>，则 <span class="tex-math">T(n)=\Theta(n^{\log_b a})</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若对整数 <span class="tex-math">k\ge0</span> 有 <span class="tex-math">f(n)=\Theta(n^{\log_b a}\lg^k n)</span>，则 <span class="tex-math">T(n)=\Theta(n^{\log_b a}\lg^{k+1}n)</span>。</p>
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
<p>(<strong>T</strong>,<strong>F</strong>) 递归式 <span class="tex-math">T(n)=T\left(\left\lfloor\frac n5\right\rfloor\right)+T\left(\left\lceil\frac{7n}{10}\right\rceil+6\right)+\Theta(n)</span> 的解为 <span class="tex-math">T(n)=\Theta(n\log n)</span>。</p>
<p><strong>【解答】</strong> 错误。<strong>证明：假设 <span class="tex-math">T(n)=\Omega(n\log n)</span>。</strong>若存在常数 <span class="tex-math">c&gt;0</span> 使得 <span class="tex-math">T(n)\ge cn\log n</span> 对足够大 <span class="tex-math">n</span> 成立，则有： <span class="tex-math tex-display">cn\log n\le c\left(\frac n5\log\frac n5\right)+c\left(\frac{7n}{10}\log\frac{7n}{10}\right)+\Theta(n).</span> 注意：<span class="tex-math">\log\frac n5=\log n-\log5</span>，<span class="tex-math">\log\frac{7n}{10}=\log n-\log\frac{10}{7}</span>。代入得： <span class="tex-math tex-display">cn\log n\le cn\left(\frac15(\log n-\log5)+\frac7{10}\Bigl(\log n-\log\frac{10}7\Bigr)\right)+\Theta(n).</span> 合并系数：<span class="tex-math">\frac15+\frac7{10}=0.9</span>。故近似为：<span class="tex-math">cn\log n\le0.9cn\log n+\Theta(n)</span>。这意味着：<span class="tex-math">0.1cn\log n\le\Theta(n)</span>，即对大 <span class="tex-math">n</span> 来说，<span class="tex-math">n\log n</span> 无法由线性项 <span class="tex-math">\Theta(n)</span> 限制。这与假设 <span class="tex-math">T(n)=\Omega(n\log n)</span> 矛盾。因此，<span class="tex-math">T(n)=\Theta(n\log n)</span> 不成立。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) 如果一棵红黑树的所有节点都是黑色的，那么它一定是一棵完美平衡的二叉树。</p>
<p><strong>【解答】</strong> 正确。从任一节点到其每个叶子的所有路径上的黑色节点数相同，每条路径上的节点数量一致，因此树是平衡的，且所有叶子节点的深度相同。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) 对于长度为 <span class="tex-math">m</span> 的模式串，KMP 算法和有限自动机算法的预处理时间均为 <span class="tex-math">\Theta(m)</span>。</p>
<p><strong>【解答】</strong> 错误。有限自动机的预处理时间为 <span class="tex-math">O(m|\Sigma|)</span>，KMP 的预处理时间为 <span class="tex-math">\Theta(m)</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) 经典 0/1 背包问题的动态规划解法有着多项式时间复杂度，因此可以得出该问题属于 P 问题。</p>
<p><strong>【解答】</strong> 错误。0/1 背包问题的动态规划解法属于伪多项式时间复杂度问题，而不是严格的多项式时间复杂度问题。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) 假定在一个权重函数为 <span class="tex-math">w</span> 的有向图 <span class="tex-math">G</span> 上运行 Johnson 算法，如果图 <span class="tex-math">G</span> 包含一条权重为 0 的环路 <span class="tex-math">c</span>，那么对于环路 <span class="tex-math">c</span> 上的每条边 <span class="tex-math">(u,v)</span>，重新赋权后 <span class="tex-math">\hat w(u,v)&gt;0</span>。</p>
<p><strong>【解答】</strong> 错误。任何环的总权重在重新加权过程中保持不变，将环 <span class="tex-math">c</span> 视为一个具有相同起点和终点的路径，<span class="tex-math">\hat w(c)=w(c)+h(v_0)-h(v_k)=w(c)=0</span>，而重新加权后不存在负权边，这必然意味着它们每一条边的权重单独都等于零。重新赋权后 <span class="tex-math">\hat w(u,v)=0</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) 对于同一个输入图，Kruskal 算法返回的最小生成树相同。</p>
<p><strong>【解答】</strong> 错误。Kruskal 算法在处理具有相同权重的边时，选择哪条边加入生成树是不确定的。</p>
</dd>
</dl>
</div>

## 二、简答题（根据题目要求写出解答过程；每题 10 分，共 40 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对哈希表 <span class="tex-math">h</span> 进行研究，哈希表的初始容量为 <span class="tex-math">C</span>，支持以下操作：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><strong>INSERT<span class="tex-math">(x,h)</span> 插入操作</strong>：将 <span class="tex-math">x</span> 插入哈希表 <span class="tex-math">h</span>。然后，当哈希表中的元素数 <span class="tex-math">k&gt;0.5C</span> 时，将触发哈希表扩容，将哈希表容量扩增为原来的 2 倍，然后将原先哈希表里的元素重新插入扩容后的哈希表。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>QUERY<span class="tex-math">(x,h)</span> 查询操作</strong>：查询 <span class="tex-math">x</span> 是否在哈希表 <span class="tex-math">h</span> 中。</p>
</dd>
</dl>
<p>对于 INSERT, QUERY 组成的长度为 <span class="tex-math">n\,(n\gg C)</span> 的操作序列，请你给出它的一个最坏摊还时间复杂度。</p>
<p><strong>【解答】</strong> 采用聚合分析。单个元素插入操作的时间复杂度 <span class="tex-math">O(1)</span>。查询操作的时间复杂度为 <span class="tex-math">O(1)</span>。扩容操作的时间复杂度为 <span class="tex-math">O(n)</span>，但是扩容次数是有限的，为 <span class="tex-math">O(\log n)</span> 次，所有扩容代价的累积应该为 <span class="tex-math">O(n)=O(C)+O(2C)+O(4C)+\dots+O(n)</span>，均摊后，则扩容的代价为常数 <span class="tex-math">O(1)</span>。</p>
<p>因此，摊还代价应该为 <span class="tex-math">O(1)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>给定无向图 <span class="tex-math">G=(V,E)</span>，<span class="tex-math">|V|=n</span>，<span class="tex-math">|E|=m</span>，以及参数 <span class="tex-math">k\le n</span>，选择一个边的集合 <span class="tex-math">E'\subseteq E</span>，使得图 <span class="tex-math">G'=(V,E')</span> 恰好有 <span class="tex-math">k</span> 个连通块。请设计时间复杂度为 <span class="tex-math">O(m\log m)</span> 的算法，判断是否存在一个这样的一个边集 <span class="tex-math">E'</span>。如果存在，则输出 <span class="tex-math">E'</span> 中边的权值和的最小值。请给出伪代码、算法解释以及时间复杂度分析。不需要证明算法的正确性。</p>
<p>例：对于图 <span class="tex-math">G</span>，顶点集合为 <span class="tex-math">V=\{1,2,3,4\}</span>，边的集合为 <span class="tex-math">E=\{(1,2,10),(2,3,20),(3,4,30),(1,4,40)\}</span>，参数 <span class="tex-math">k=3</span>。选择 <span class="tex-math">E'=\{(1,2,10)\}</span> 或 <span class="tex-math">E'=\{(2,3,20)\}</span> 或 <span class="tex-math">E'=\{(3,4,30)\}</span>，或 <span class="tex-math">E'=\{(1,4,40)\}</span>，则图 <span class="tex-math">G'</span> 恰好有 3 个连通块，其中最小的边权值和为 10。</p>
<p><strong>【解答】</strong> 算法分析：参考 kruskal 算法流程，初始 <span class="tex-math">G_0=(V,\emptyset)</span> 有 <span class="tex-math">n</span> 个连通块，需要从小到大添加边，如果某次添加的边会导致图中形成环，则丢弃这条边。如果可以添加 <span class="tex-math">n-k</span> 条这样的边 <span class="tex-math">E'</span>，那么 <span class="tex-math">(V,E')</span> 就恰好有 <span class="tex-math">k</span> 个连通块，且选择的 <span class="tex-math">E'</span> 的权值和是最小的。</p>
<p>时间复杂度分析：给边集排序时间复杂度 <span class="tex-math">O(m\log m)</span>，并查集复杂度 <span class="tex-math">O(m)</span>，所以最终时间复杂度为 <span class="tex-math">O(m\log m+m)=O(m\log m)</span>。</p>
<p>伪代码：</p>
<pre><code>kruskal(V, E, k)
    sort E
    add_edge_count = 0
    sum_edge_value = 0
    for (u, v) in E
        if u and v are not connected in union_find set
            connect u and v in union_find set
            add_edge_count = add_edge_count + 1
            sum_edge_value = sum_edge_value + (u, v)&#39;s value
        if add_edge_count &gt;= k
            output sum_edge_value
    if add_edge_count &lt; k
        output no</code></pre>
<p><span class="exam-errata">（勘误：按上文算法分析，伪代码中的判断条件疑应为 <code>add_edge_count &gt;= n-k</code> 与 <code>add_edge_count &lt; n-k</code>）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>下图是一个有向图的网络流，源节点为 <span class="tex-math">s</span>，汇点为 <span class="tex-math">t</span>，请根据 FORD-FULKERSON 方法求解出该图从 <span class="tex-math">s</span> 到 <span class="tex-math">t</span> 的最大流。（画出每一步的残存网络和网络流图，并标明增广路径）。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2024-fall-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 左列为每一步的残存网络（标明增广路径），右列为对应的网络流图：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2024-fall-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p>如图所示，最大流为 23。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>写出 P、NP 问题的定义，并说明如何证明 NP-hard 和 NPC (NP-complete) 问题。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>若 <span class="tex-math">P\ne NP</span>，画出韦恩图描述 P、NP、NP-hard 和 NPC (NP-complete) 问题之间的包含关系。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (a)</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>P 问题是指多项式时间内可解的判定问题。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>NP 问题是指多项式时间内可验证的判定问题。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>证明 NP-hard：如果对于每个问题 <span class="tex-math">A\in NP</span>，都有 <span class="tex-math">A\le_p B</span>，则问题 B 是 NP-hard。（NP-hard 问题不一定是 NP 问题，但是所有 NP 问题都能在多项式时间内规约到该问题。）</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>证明 NPC (NP-complete)：如果 B 是 NP-hard，并且 <span class="tex-math">B\in NP</span>，则 B 是 NP-complete。（NPC 问题具有两个性质：(1) NPC 问题是一个 NP 问题，(2) 所有的 NP 问题都可以在多项式时间内归约为 NPC 问题。）</p>
</dd>
</dl>
<p>(b)</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2024-fall-final-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>

## 三、综合题（根据题目要求写出解答过程；每题 15 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设有一行 <span class="tex-math">n</span> 个方格，每个方格中包含 4 个正整数。游戏开始时，你将一个标记（token）放在最左边的方格上。每一步，你都需要从标记所在的方格中选取其中一个整数（该格内的 4 个正整数可任选其一），根据选定的整数，将标记向右移动相应的格数。如果标记在移动中越过了最右侧的方格，则游戏结束。你的目标是使得游戏的移动步数尽可能多。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2024-fall-final-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
<p>这是一个允许六步移动的示例。（这不是最长的合法移动序列。）</p>
</div>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明一个显而易见的贪心策略（即每一步总是选择该格中最小的整数进行移动）并不总能给出最多的移动步数。你的证明应给出一个小的反例，并说明一个优于该贪心策略的移动序列。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>描述并分析一个高效的算法来确定在给定的实例下能获得的最大合法移动次数。理想情况下，该算法的时间复杂度应为 <span class="tex-math">O(n)</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (a) 反例示意： <span class="tex-math tex-display">\text{方格序列: }[\{1,2,3,4\},\{10,10,10,10\},\{1,1,1,1\},\{1,1,1,1\},\{1,1,1,1\},\{1,1,1,1\},\{1,1,1,1\}]</span> 在此例中，假设标记从最左格开始。如果使用贪心策略，只能走 2 步，但如果第一个选别的数字，均多于两步。</p>
<p>(b1) 向前搜索：利用动态规划的思想来解决该问题，可以将状态定义为：“从第 <span class="tex-math">i</span> 个格子开始，最多能走多少步（包括从该格出发的这一步）”。记 <span class="tex-math">dp[i]</span> 表示当标记位于第 <span class="tex-math">i</span> 个方格时所能实现的最大移动次数（包括当前这一步）。如果从第 <span class="tex-math">i</span> 个方格选定的数字使得下一步越过了最后的方格，那么从 <span class="tex-math">i</span> 出发的移动次数为 1（因为这一步直接结束游戏）。否则，从 <span class="tex-math">i</span> 出发的最大移动次数为 <span class="tex-math">1+dp[i+k]</span>，这里 <span class="tex-math">k</span> 是从当前格子所选的移动步数中的一个。</p>
<p>为了方便计算，可以从后往前计算 <span class="tex-math">dp</span> 数组。当 <span class="tex-math">i</span> 大于 <span class="tex-math">n</span> 时，没有格子可走，因此 <span class="tex-math">dp[i]=0</span>。当 <span class="tex-math">i\le n</span> 时，我们根据格子 <span class="tex-math">i</span> 中的 4 个数字，找到所有可能的下一步位置 <span class="tex-math">i+k</span>，并取这些可能性中能使 <span class="tex-math">dp[i]</span> 最大的路径。</p>
<p>复杂度分析：该算法只需对每一个方格进行一次处理，并在每个方格中进行常数（4 次）操作来更新状态，因此时间复杂度为 <span class="tex-math">O(n)</span>。空间复杂度为 <span class="tex-math">O(n)</span> 用于存储 <span class="tex-math">dp</span> 数组。</p>
<p>(b2) 向后搜索 1. 从左到右依次处理方格并记录“到达该方格时，已经能够实现的最大移动次数”。2. 对于每一个方格 <span class="tex-math">i</span> 和该格中的 4 个数值 <span class="tex-math">a_{i,1},a_{i,2},a_{i,3},a_{i,4}</span>，计算跳转位置 <span class="tex-math">j=i+a_{i,x}</span>。如果 <span class="tex-math">j</span> 超出了最右的方格，则从此结束游戏；否则根据 <span class="tex-math">i</span> 的最优结果更新 <span class="tex-math">j</span> 的状态。3. 由于你从左到右一次遍历并更新，且每个格的后继状态只需 <span class="tex-math">O(1)</span> 时间（4 个数的跳转），整个过程可在 <span class="tex-math">O(n)</span> 时间内完成。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在一个虚拟商品交易市场中，不同商品之间存在交换比率。例如，1 单位的商品 <span class="tex-math">A</span> 可以交换成 2 单位的商品 <span class="tex-math">B</span>，1 单位的商品 <span class="tex-math">B</span> 可以交换成 0.5 单位的商品 <span class="tex-math">C</span>。通过商品之间的多次交换，有可能通过一系列循环交易从初始商品获得更多的收益。</p>
<p>假设市场中有 <span class="tex-math">n</span> 种商品 <span class="tex-math">\{g_1,g_2,\dots,g_n\}</span> 和一个 <span class="tex-math">n\times n</span> 的交易比率矩阵 <span class="tex-math">E</span>，其中 <span class="tex-math">E[i,j]</span> 表示 1 单位商品 <span class="tex-math">g_i</span> 可以交换得到的商品 <span class="tex-math">g_j</span> 的数量。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>请设计一个有效（多项式时间复杂度）算法，判断是否存在一个商品序列 <span class="tex-math tex-display">\langle g_{i_1},g_{i_2},\dots,g_{i_k}\rangle,</span> 使得： <span class="tex-math tex-display">E[i_1,i_2]\cdot E[i_2,i_3]\cdot\ldots\cdot E[i_{k-1},i_k]\cdot E[i_k,i_1]&gt;1.</span> 换句话说，是否存在一个交易路径可以使初始商品经过若干轮交易后获得收益。请给出伪代码，并分析算法的时间复杂度。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>如果存在这样的商品序列，请设计一个多项式时间复杂度的算法输出这个序列（即使初始商品获得最大收益的循环路径）。给出伪代码，并分析算法的时间复杂度。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (a) 将交易比率矩阵 <span class="tex-math">E</span> 转换为加法图中的权重矩阵 <span class="tex-math">W</span>，定义： <span class="tex-math tex-display">W[i,j]=-\log(E[i,j]).</span> 则原问题变为：<strong>判断图中是否存在一个负权环。</strong></p>
<p><strong>解决方法：</strong>利用 <strong>Bellman-Ford 算法</strong>检测负权环：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>将距离数组 dist 和前驱数组 pred 初始化。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>迭代 <span class="tex-math">n-1</span> 次，松弛所有边。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>如果在第 <span class="tex-math">n</span> 次迭代仍存在可以被松弛的边，则图中存在负权环。</p>
</dd>
</dl>
<p><strong>时间复杂度：</strong><span class="tex-math">O(n^3)</span>，其中 <span class="tex-math">n</span> 是商品个数。</p>
<p>(b) <strong>算法思路：</strong>当检测到负权环时，沿着前驱节点回溯，提取该环的路径。</p>
<p><strong>步骤：</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>在检测到负权环时，从某个被松弛的节点开始逆向追踪前驱节点，直到回到相同节点。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>输出该路径作为商品序列。</p>
</dd>
</dl>
<p><strong>时间复杂度：</strong></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>转换矩阵 <span class="tex-math">E\to W</span>：<span class="tex-math">O(n^2)</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>Bellman-Ford 检测负权环：<span class="tex-math">O(n^3)</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>路径追踪：<span class="tex-math">O(n)</span>。</p>
</dd>
</dl>
<p>总时间复杂度为：<span class="tex-math">O(n^3)</span>。</p>
<p><strong>输出：</strong>如果存在盈利循环，算法会输出具体的商品序列 <span class="tex-math">\langle g_{i_1},g_{i_2},\dots,g_{i_k}\rangle</span>。</p>
</dd>
</dl>
</div>

## 四、附加题（根据题目要求写出解答过程；题目二选一，每题 10 分，共 10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>重走西游路之最佳打卡路线</p>
<p>你手中有一张山西省的交通地图 <span class="tex-math">G=(V,E,w)</span>（加权有向图），其中每个节点 <span class="tex-math">v\in V</span> 表示一个景点，每条边 <span class="tex-math">(u,v)\in E</span> 表示从景点 <span class="tex-math">u</span> 到景点 <span class="tex-math">v</span> 的一条路线，<span class="tex-math">w_{uv}</span> 则表示经过边 <span class="tex-math">(u,v)</span> 所需的时间。重走西游路的最佳打卡路线为依次游览 <span class="tex-math">v_0,v_1,\dots,v_k</span> 共 <span class="tex-math">k\,(k&lt;|V|)</span> 个景点。</p>
<p>你的目标是在图 <span class="tex-math">G</span> 中找到一条最短路径，该路径依次访问 <span class="tex-math">v_0,v_1,\dots,v_k</span>，可以选择多次访问顶点。（路径必须包含 <span class="tex-math">v_0,v_1,\dots,v_k</span> 作为子序列；路径可以多次访问某个顶点。例如，路径 <span class="tex-math">v_0,v_3,v_1,u_4,v_2,v_3,\dots,v_k</span> 是合法的。）</p>
<p>幸运的是，你在 ChatGPT 上发现了一个山西旅行规划助手，名为 Paths Wukong，它可以计算在给定加权图中从给定起点 <span class="tex-math">s</span> 到目标点 <span class="tex-math">t</span> 的最短路径，每次调用 API 仅需支付 1 元的费用。显然你可以通过支付 <span class="tex-math">k</span> 元（调用 <span class="tex-math">k</span> 次）来解决此问题，调用 Paths Wukong <span class="tex-math">(v_0,v_1,G),(v_1,v_2,G),\dots,(v_{k-1},v_k,G)</span> 并将它们的结果拼接在一起。但为了节约 API 调用成本，请描述如何通过调用 Paths Wukong 仅支付 1 元来解决此问题。</p>
<p><strong>【解答】</strong> 为了构造图 <span class="tex-math">G'</span>，我们从原始图 <span class="tex-math">G</span> 的 <span class="tex-math">k</span> 个拷贝的不交并集开始，使用上标来表示这些不同的拷贝 <span class="tex-math">G^1,G^2,\dots,G^k</span>。具体来说，对于 <span class="tex-math">V</span> 中的每个顶点 <span class="tex-math">v</span>，我们在 <span class="tex-math">V'</span> 中创建 <span class="tex-math">v^1,v^2,\dots,v^k</span> 的拷贝；对于每条边 <span class="tex-math">(u,v)\in E</span>，我们在 <span class="tex-math">E'</span> 中构造边 <span class="tex-math">(u^1,v^1),(u^2,v^2),\dots,(u^k,v^k)</span>，它们的权重为 <span class="tex-math">w(u,v)</span>。然后，我们添加边 <span class="tex-math">(v_2^1,v_2^2),(v_3^2,v_3^3),\dots,(v_k^{k-1},v_k^k)</span>，这些边的权重为 0，来完成图 <span class="tex-math">G'</span>。最后，我们设置起点 <span class="tex-math">s=v_0^1</span> 和目标点 <span class="tex-math">t=v_k^k</span>，并调用 Paths Wukong <span class="tex-math">(s,t,G')</span>。</p>
<p>直观上，子图 <span class="tex-math">G^i</span> 表示路径在访问 <span class="tex-math">v_0,v_1,\dots,v_{i-1}</span> 的情形，并且当前目标是访问 <span class="tex-math">v_i</span>。一旦路径访问了 <span class="tex-math">v_i</span>，它可以沿着权重为 0 的边 <span class="tex-math">(v_i^i,v_i^{i+1})</span>，表示 <span class="tex-math">v_i</span> 已被访问。（路径可以选择不沿着这些边前进，但最终必须如此才能到达 <span class="tex-math">G^k</span> 中的目标顶点 <span class="tex-math">t</span>。）</p>
<p>一旦我们在 <span class="tex-math">G'</span> 中找到了最短路径，我们可以将其转换为 <span class="tex-math">G</span> 中的路径，只需将每个顶点 <span class="tex-math">u^i\in V'</span> 替换为 <span class="tex-math">u\in V</span>，然后移除任何循环边 <span class="tex-math">(v_i,v_i)</span>（由于权重为 0 的边 <span class="tex-math">(v_i^i,v_i^{i+1})</span> 造成的）。直观上，我们只需要将 <span class="tex-math">G</span> 的 <span class="tex-math">k</span> 个拷贝压平为一个单一图即可。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>NP-hard</p>
<p>已知 3SAT 问题为 NP-hard 问题，证明哈密顿回路问题是 NP-hard 问题。</p>
<p>哈密顿回路问题的定义：给定一个无向图 <span class="tex-math">G=(V,E)</span>，判断是否存在一条经过图中每个顶点恰好一次的回路。</p>
<p><strong>【解答】</strong> <strong>规约</strong></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>3SAT 实例：<span class="tex-math">X=\{x_1,x_2,\dots,x_n\}</span>，<span class="tex-math">C=\{C_1,C_2,\dots,C_m\}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>哈密顿回路实例：<span class="tex-math">G=(V,E)</span></p>
</dd>
</dl>
<p>(1) 对于每个变量 <span class="tex-math">x_i</span>，创建 <span class="tex-math">3m+3</span> 个顶点，命名为 <span class="tex-math">v_{i,1},v_{i,2},\dots,v_{i,3m+3}</span>，并且对于每个 <span class="tex-math">1\le j\le 3m+2</span>，添加边 <span class="tex-math">(v_{i,j},v_{i,j+1})</span> 和 <span class="tex-math">(v_{i,j+1},v_{i,j})</span>，如图 1 所示。对于构成的路径左右往返，如果从左往右，则 <span class="tex-math">x_i=1</span>，如果从右往左，则 <span class="tex-math">x_i=0</span>。</p>
<p>(2) 对于每个 <span class="tex-math">1\le i\le n-1</span>，添加边 <span class="tex-math">(v_{i,1},v_{i+1,1})</span>、<span class="tex-math">(v_{i,1},v_{i+1,3m+3})</span>、<span class="tex-math">(v_{i,3m+3},v_{i+1,1})</span>、<span class="tex-math">(v_{i,3m+3},v_{i+1,3m+3})</span>。</p>
<p>(3) 添加两个节点 <span class="tex-math">s,t</span>，添加边 <span class="tex-math">(s,v_{1,1})</span>、<span class="tex-math">(s,v_{1,3m+3})</span>、<span class="tex-math">(v_{3m+3,3m+3},t)</span>、<span class="tex-math">(v_{3m+3,1},t)</span>。<span class="exam-errata">（勘误：后两条边的下标疑为 <span class="tex-math">(v_{n,3m+3},t)</span>、<span class="tex-math">(v_{n,1},t)</span>）</span></p>
<p>(4) 添加边 <span class="tex-math">(t,s)</span>。</p>
<p>目前为止构造了图 2。</p>
<p>设现在构造的图为 <span class="tex-math">G'</span>，我们可以看出其中有哈密顿回路，且从 <span class="tex-math">t</span> 出发到达 <span class="tex-math">s</span>，再经过各个 <span class="tex-math">v</span>，最后到达 <span class="tex-math">t</span>，记为 <span class="tex-math">A</span>。</p>
<p>现在开始子句约束：</p>
<p>(5) 对于每个子句 <span class="tex-math">C_a</span>，创建一个节点 <span class="tex-math">c_a</span>，假设 <span class="tex-math">C_a=z_i\vee z_j\vee z_k</span>，则如果 <span class="tex-math tex-display">z_i=x_i</span> 则添加边 <span class="tex-math">(v_{i,3a},c_a)</span> 和 <span class="tex-math">(c_a,v_{i,3a+1})</span> <span class="tex-math tex-display">z_i=\bar{x}_i</span> 则添加边 <span class="tex-math">(v_{i,3a+1},c_a)</span> 和 <span class="tex-math">(c_a,v_{i,3a})</span></p>
<p>我们能看到，如果 <span class="tex-math">x_i=1</span> 使得 <span class="tex-math">C_a=1</span>，则说明可以将 <span class="tex-math">c_a</span> 加入哈密顿回路中。因此图 <span class="tex-math">G</span> 中的回路当且仅当 <span class="tex-math">C_a=1</span>。</p>
<p><strong>证明多项式时间规约</strong></p>
<p><span class="tex-math">G</span> 中有 <span class="tex-math">(3m+3)\times n+2</span> 个顶点，<span class="tex-math">(3m+2)\times2\times n+4(n-1)+5</span> 条边，因此多项式规约。</p>
<p><strong>结论</strong></p>
<p>如果有一个真值赋值，则说明每个 <span class="tex-math">C_a=1</span>，因此可加入点，使用构造得 <span class="tex-math">G</span> 中有 <span class="tex-math">HC</span>。如果 <span class="tex-math">G</span> 中有 <span class="tex-math">HC</span>，则表示 <span class="tex-math">HC</span> 经过去每个 <span class="tex-math">c_a</span>，因此每个 <span class="tex-math">C_a</span> 真值赋值：如果从左到右，则 <span class="tex-math">x_i=1</span>，否则 <span class="tex-math">x_i=0</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2024-fall-final-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2024-fall-final-with-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2024-fall-final-with-answers-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>
