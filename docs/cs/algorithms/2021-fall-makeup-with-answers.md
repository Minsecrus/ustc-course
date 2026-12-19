---
title: "2021 年秋季学期算法基础补考试卷及参考解答"
---

# 2021 年秋季学期算法基础补考试卷及参考解答

<div class="exam-links">

[试题](/cs/algorithms/2021-fall-makeup) / [答案](/cs/algorithms/2021-fall-makeup-answers) / **试题+答案** · [下载 PDF（114 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/algorithms/pdf/2021-fall-makeup-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/algorithms/latex/2021-fall-makeup/2021-fall-makeup.tex)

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
<p>（根据表述判断正误，并简要说明理由；每题 6 分，共 30 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) 递归式 <span class="tex-math">T(n)=3T(\dfrac{n}{2})+n\lg n</span> 的解为 <span class="tex-math">T(n)=\Theta(n^{\lg 3})</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) 对于一个无序的数组，可以在 <span class="tex-math">O(n)</span> 的时间内求出，从这数组的第 <span class="tex-math">\lfloor\sqrt{n}\rfloor</span> 小的数到第 <span class="tex-math">2\lfloor\sqrt{n}\rfloor</span> 小的数的所有数之和。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) 对于最小生成树的 Prim’s 算法，如果使用二叉最小优先队列来实现，那么它的时间复杂度是 <span class="tex-math">O(E+V\lg V)</span>，其中 <span class="tex-math">E</span> 是边的个数，<span class="tex-math">V</span> 是顶点个数。</p>
<p><strong>【解答】</strong> 错误，二叉最小优先队列来实现的时间复杂度是 <span class="tex-math">O(E\lg V)</span>，上述时间复杂度需要用斐波那契堆来实现。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) 对于一个无负边的有向图，Dijkstra 算法在求单源最短路径时，每条边只需要松弛一次。</p>
<p><strong>【解答】</strong> 正确，Dijkstra 只需要计算每条边一次。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) 多项式时间近似模式（PTAS）是这样一种近似算法：它的输入除了该问题的实例外，还有一个值 <span class="tex-math">\varepsilon&gt;0</span>，使得对于任何固定的 <span class="tex-math">\varepsilon</span>，该模式是一个 <span class="tex-math">(1+\varepsilon)</span> 的近似算法并且都以其输入实例规模 <span class="tex-math">n</span> 的多项式时间运行。</p>
</dd>
</dl>
</div>

## 二、简答题

<div class="exam-body" v-pre>
<p>（根据题目要求写出解答过程；每题 10 分，共 40 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>分治策略（Divide-and-Conquer）是我们在算法设计中经常用到的方法。同时，递归式与分治方法紧密相关，它可以用来刻画分治算法的运行时间。请说明何为分治策略以及你所知道的求解递归式的方法。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>数据库中存储了大小为 <span class="tex-math">n</span>，取值范围在 0 到 750 区间的整数数组，要求数据库对该数组做某种线性时间的预处理，使得对于任意的统计某个区间 <span class="tex-math">[a,b]</span>，<span class="tex-math">a,b\in[0,k]</span><span class="exam-errata">（勘误：疑为 <span class="tex-math">a,b\in[0,750]</span>）</span> 元素个数的查询需求，该数据库可以在 <span class="tex-math">O(1)</span> 时间内返回结果。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对于 <span class="tex-math">n</span> 件物品，背包容量为 <span class="tex-math">W</span> 的 0/1 背包问题，其中第 <span class="tex-math">i</span> 件物品的价值为 <span class="tex-math">v_i</span>，重量为 <span class="tex-math">w_i</span>。请写出用动态规划求解该问题的时间复杂度，并解释为什么该算法被称为伪多项式时间算法。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>计算 KMP 算法中对应于模式 <span class="tex-math">P=ababbabbabbababbabb</span> 的前缀函数 <span class="tex-math">\pi</span>.</p>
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
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2021-fall-makeup-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 1）残存网络：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2021-fall-makeup-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p>2）增广路径，不是唯一的：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2021-fall-makeup-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2021-fall-makeup-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
<p><span class="exam-errata">（勘误：第二张残存网络图中 <span class="tex-math">A</span>、<span class="tex-math">D</span> 间两边的标注与流 6/11 不符：应为 <span class="tex-math">A\to D</span> 残存容量 5、<span class="tex-math">D\to A</span> 为 6）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>给定一个无向图 <span class="tex-math">G=(V,E)</span>，假设其所有边的权重各不相同。我们定义一个第二小生成树：假设 <span class="tex-math">\mathscr{T}</span> 是图 <span class="tex-math">G</span> 的所有生成树的集合，<span class="tex-math">T</span> 是图 <span class="tex-math">G</span> 的最小生成树，那么图 <span class="tex-math">G</span> 的第二小生成树 <span class="tex-math">T_2</span> 满足 <span class="tex-math">w(T_2)=\min_{T'\in\mathscr{T}-T}w(T')</span>，其中 <span class="tex-math">w(T')</span> 代表了生成树 <span class="tex-math">T'</span> 的权重之和。</p>
<p>（1）请给出一个例子，说明第二小生成树不是唯一的。</p>
<p>（2）请证明，存在边 <span class="tex-math">(u,v)\in T</span> 和边 <span class="tex-math">(x,y)\notin T</span> 满足 <span class="tex-math">T-(u,v)+(x,y)</span> 是图 <span class="tex-math">G</span> 的一棵第二小生成树。</p>
</dd>
</dl>
</div>

## 四、附加题

<div class="exam-body" v-pre>
<p>（根据题目要求写出解答过程；每题 10 分，共 10 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="exam-note">（注：原卷此处未印题干，仅给出解答）</span></p>
<p><strong>【解答】</strong> 算法：选择任意一个点到集合 <span class="tex-math">S</span> 中。之后当集合 <span class="tex-math">S</span> 中的元素个数小于 <span class="tex-math">k</span> 时，计算所有点到集合 <span class="tex-math">S</span> 的距离，并将距离最远的点添加到集合 <span class="tex-math">S</span> 中。当集合 <span class="tex-math">S</span> 中元素个数为 <span class="tex-math">k</span> 时算法结束。</p>
<p>时间复杂度：<span class="tex-math">O(n^3)</span></p>
<p>近似比：2</p>
<p>证明：对于最优的聚类中心集合，设他的半径为 <span class="tex-math">r^*</span>，可以将他们按照所选的聚类中心集合划分为 <span class="tex-math">k</span> 个类别。那么同一类别中的点，距离不会超过 <span class="tex-math">2r^*</span>。如果我们寻找的 <span class="tex-math">k</span> 个点属于上述不同的类别，那么所有点距离他们的距离不会超过 <span class="tex-math">2r^*</span>。如果我们找到的点中有属于同一类别的两个点，这两个点之间的距离不会超过 <span class="tex-math">2r^*</span>，这也就意味着所有点距离我们所选的聚类中心集合不会超过 <span class="tex-math">2r^*</span> 的距离。</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/algorithms/2021-fall-makeup-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/algorithms/2021-fall-makeup-with-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></p>
</div>
<p><span class="exam-note">（注：原卷在此附上面两图，未说明其对应的题目）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="exam-note">（注：原卷此处未印题干，仅给出解答）</span></p>
<p><strong>【解答】</strong> 算法设计（2）将 <span class="tex-math">m</span> 个路口依次编号为 <span class="tex-math">1,2,\dots,m</span>，第 <span class="tex-math">k</span> 次寻找时，依次在每条路上前进 <span class="tex-math">2^{k-1}</span> 的距离，在前进过程中找到宝藏则算法终止，若未找到宝藏，则原路返回，并从路口进入下一条道路，直到 <span class="tex-math">m</span> 条道路全部寻找结束。第 <span class="tex-math">k</span> 次寻找若未找到宝藏，则开始进行第 <span class="tex-math">k+1</span> 次寻找。所需要的路程最多是 <span class="tex-math">8m</span><span class="exam-errata">（勘误：疑为 <span class="tex-math">8mx</span>，即竞争比为 <span class="tex-math">8m</span>）</span>。</p>
</dd>
</dl>
</div>
