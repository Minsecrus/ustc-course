---
title: "2024 年秋季学期算法基础期末试卷"
---

# 2024 年秋季学期算法基础期末试卷

<div class="exam-links">

**试题** / [答案](/cs/algorithms/2024-fall-final-answers) / [试题+答案](/cs/algorithms/2024-fall-final-with-answers) · [下载 PDF（118 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/algorithms/pdf/2024-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/algorithms/latex/2024-fall-final/2024-fall-final.tex)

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
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) 如果一棵红黑树的所有节点都是黑色的，那么它一定是一棵完美平衡的二叉树。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) 对于长度为 <span class="tex-math">m</span> 的模式串，KMP 算法和有限自动机算法的预处理时间均为 <span class="tex-math">\Theta(m)</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) 经典 0/1 背包问题的动态规划解法有着多项式时间复杂度，因此可以得出该问题属于 P 问题。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) 假定在一个权重函数为 <span class="tex-math">w</span> 的有向图 <span class="tex-math">G</span> 上运行 Johnson 算法，如果图 <span class="tex-math">G</span> 包含一条权重为 0 的环路 <span class="tex-math">c</span>，那么对于环路 <span class="tex-math">c</span> 上的每条边 <span class="tex-math">(u,v)</span>，重新赋权后 <span class="tex-math">\hat w(u,v)&gt;0</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) 对于同一个输入图，Kruskal 算法返回的最小生成树相同。</p>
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
</dd>
<dt><span>2.</span></dt>
<dd>
<p>给定无向图 <span class="tex-math">G=(V,E)</span>，<span class="tex-math">|V|=n</span>，<span class="tex-math">|E|=m</span>，以及参数 <span class="tex-math">k\le n</span>，选择一个边的集合 <span class="tex-math">E'\subseteq E</span>，使得图 <span class="tex-math">G'=(V,E')</span> 恰好有 <span class="tex-math">k</span> 个连通块。请设计时间复杂度为 <span class="tex-math">O(m\log m)</span> 的算法，判断是否存在一个这样的一个边集 <span class="tex-math">E'</span>。如果存在，则输出 <span class="tex-math">E'</span> 中边的权值和的最小值。请给出伪代码、算法解释以及时间复杂度分析。不需要证明算法的正确性。</p>
<p>例：对于图 <span class="tex-math">G</span>，顶点集合为 <span class="tex-math">V=\{1,2,3,4\}</span>，边的集合为 <span class="tex-math">E=\{(1,2,10),(2,3,20),(3,4,30),(1,4,40)\}</span>，参数 <span class="tex-math">k=3</span>。选择 <span class="tex-math">E'=\{(1,2,10)\}</span> 或 <span class="tex-math">E'=\{(2,3,20)\}</span> 或 <span class="tex-math">E'=\{(3,4,30)\}</span>，或 <span class="tex-math">E'=\{(1,4,40)\}</span>，则图 <span class="tex-math">G'</span> 恰好有 3 个连通块，其中最小的边权值和为 10。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>下图是一个有向图的网络流，源节点为 <span class="tex-math">s</span>，汇点为 <span class="tex-math">t</span>，请根据 FORD-FULKERSON 方法求解出该图从 <span class="tex-math">s</span> 到 <span class="tex-math">t</span> 的最大流。（画出每一步的残存网络和网络流图，并标明增广路径）。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2024-fall-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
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
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2024-fall-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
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
</dd>
<dt><span>2.</span></dt>
<dd>
<p>NP-hard</p>
<p>已知 3SAT 问题为 NP-hard 问题，证明哈密顿回路问题是 NP-hard 问题。</p>
<p>哈密顿回路问题的定义：给定一个无向图 <span class="tex-math">G=(V,E)</span>，判断是否存在一条经过图中每个顶点恰好一次的回路。</p>
</dd>
</dl>
</div>
