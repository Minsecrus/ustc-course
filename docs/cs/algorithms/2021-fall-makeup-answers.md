---
title: "2021 年秋季学期算法基础补考试卷参考解答"
---

# 2021 年秋季学期算法基础补考试卷参考解答

<div class="exam-links">

[试题](/cs/algorithms/2021-fall-makeup) / **答案** / [试题+答案](/cs/algorithms/2021-fall-makeup-with-answers) · [下载 PDF（83 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/algorithms/pdf/2021-fall-makeup-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/algorithms/latex/2021-fall-makeup/2021-fall-makeup.tex)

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
</dd>
<dt><span>2.</span></dt>
<dd>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>错误，二叉最小优先队列来实现的时间复杂度是 <span class="tex-math">O(E\lg V)</span>，上述时间复杂度需要用斐波那契堆来实现。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>正确，Dijkstra 只需要计算每条边一次。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
</dd>
</dl>
</div>

## 二、简答题

<div class="exam-body" v-pre>
<p>（根据题目要求写出解答过程；每题 10 分，共 40 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
</dd>
<dt><span>2.</span></dt>
<dd>
</dd>
<dt><span>3.</span></dt>
<dd>
</dd>
<dt><span>4.</span></dt>
<dd>
</dd>
</dl>
</div>

## 三、综合题

<div class="exam-body" v-pre>
<p>（根据题目要求写出解答过程；每题 15 分，共 30 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>1）残存网络：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2021-fall-makeup-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>2）增广路径，不是唯一的：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2021-fall-makeup-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/algorithms/2021-fall-makeup-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p><span class="exam-errata">（勘误：第二张残存网络图中 <span class="tex-math">A</span>、<span class="tex-math">D</span> 间两边的标注与流 6/11 不符：应为 <span class="tex-math">A\to D</span> 残存容量 5、<span class="tex-math">D\to A</span> 为 6）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
</dd>
</dl>
</div>

## 四、附加题

<div class="exam-body" v-pre>
<p>（根据题目要求写出解答过程；每题 10 分，共 10 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>算法：选择任意一个点到集合 <span class="tex-math">S</span> 中。之后当集合 <span class="tex-math">S</span> 中的元素个数小于 <span class="tex-math">k</span> 时，计算所有点到集合 <span class="tex-math">S</span> 的距离，并将距离最远的点添加到集合 <span class="tex-math">S</span> 中。当集合 <span class="tex-math">S</span> 中元素个数为 <span class="tex-math">k</span> 时算法结束。</p>
<p>时间复杂度：<span class="tex-math">O(n^3)</span></p>
<p>近似比：2</p>
<p>证明：对于最优的聚类中心集合，设他的半径为 <span class="tex-math">r^*</span>，可以将他们按照所选的聚类中心集合划分为 <span class="tex-math">k</span> 个类别。那么同一类别中的点，距离不会超过 <span class="tex-math">2r^*</span>。如果我们寻找的 <span class="tex-math">k</span> 个点属于上述不同的类别，那么所有点距离他们的距离不会超过 <span class="tex-math">2r^*</span>。如果我们找到的点中有属于同一类别的两个点，这两个点之间的距离不会超过 <span class="tex-math">2r^*</span>，这也就意味着所有点距离我们所选的聚类中心集合不会超过 <span class="tex-math">2r^*</span> 的距离。</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/algorithms/2021-fall-makeup-answers-fig-04.svg" alt="图 4" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/algorithms/2021-fall-makeup-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></p>
</div>
<p><span class="exam-note">（注：原卷在此附上面两图，未说明其对应的题目）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>算法设计（2）将 <span class="tex-math">m</span> 个路口依次编号为 <span class="tex-math">1,2,\dots,m</span>，第 <span class="tex-math">k</span> 次寻找时，依次在每条路上前进 <span class="tex-math">2^{k-1}</span> 的距离，在前进过程中找到宝藏则算法终止，若未找到宝藏，则原路返回，并从路口进入下一条道路，直到 <span class="tex-math">m</span> 条道路全部寻找结束。第 <span class="tex-math">k</span> 次寻找若未找到宝藏，则开始进行第 <span class="tex-math">k+1</span> 次寻找。所需要的路程最多是 <span class="tex-math">8m</span><span class="exam-errata">（勘误：疑为 <span class="tex-math">8mx</span>，即竞争比为 <span class="tex-math">8m</span>）</span>。</p>
</dd>
</dl>
</div>
