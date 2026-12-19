---
title: "2021 年秋季学期算法基础补考试卷"
---

# 2021 年秋季学期算法基础补考试卷

<div class="exam-links">

**试题** / [答案](/cs/algorithms/2021-fall-makeup-answers) / [试题+答案](/cs/algorithms/2021-fall-makeup-with-answers) · [下载 PDF（93 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/algorithms/pdf/2021-fall-makeup.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/algorithms/latex/2021-fall-makeup/2021-fall-makeup.tex)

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
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(<strong>T</strong>,<strong>F</strong>) 对于一个无负边的有向图，Dijkstra 算法在求单源最短路径时，每条边只需要松弛一次。</p>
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
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2021-fall-makeup-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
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
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="exam-note">（注：原卷此处未印题干，仅给出解答）</span></p>
</dd>
</dl>
</div>
