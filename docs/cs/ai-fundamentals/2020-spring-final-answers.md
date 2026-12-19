---
title: "2020 年春季学期人工智能基础期末试卷（A 卷）参考解答"
---

# 2020 年春季学期人工智能基础期末试卷（A 卷）参考解答

<div class="exam-links">

[试题](/cs/ai-fundamentals/2020-spring-final) / **答案** / [试题+答案](/cs/ai-fundamentals/2020-spring-final-with-answers) · [下载 PDF（101 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/ai-fundamentals/pdf/2020-spring-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/ai-fundamentals/latex/2020-spring-final/2020-spring-final.tex)

</div>

## 一、（10 分）是非题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="exam-note">（注：本卷参考答案为学生整理，不一定正确，仅供参考。）</span></p>
<p>对。广度优先搜索可以被看作是代价一致搜索的一种特例，其中每一步的代价都相同，因此选择路径时只考虑节点的深度。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>错。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>错。复杂模型可以有更强的表达能力，但过于复杂的模型可能会过拟合数据，即在训练数据上表现很好，但在测试数据上表现不好。因此，模型复杂度需要适当平衡。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>错。主元分析通过降维保留数据中方差最大的方向，可以有效减少噪声，提高数据质量。 <span class="exam-note">（注：此处所判“错”与其后的解释（PCA 可以减少噪声）相互矛盾，仅供参考。）</span></p>
</dd>
</dl>
</div>

## 二、（10 分）单项选择题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>C。迭代深入深度优先搜索（Iterative Deepening Depth-First Search, IDDFS）在所有单步耗散相同的情况下，结合了深度优先搜索和广度优先搜索的优点，可以找到最优解。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>B。选项 B 用了经典逻辑重写技巧，使语句表达正确。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>C。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>A。任务 T 是对用户的查询返回一个有序的网页列表，这是搜索引擎的主要目标。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>A。判定公式为 <span class="tex-math">\mathbf{w}^{\mathrm{T}}\mathbf{x}+b&gt;0</span>，代入各点进行计算：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>A：<span class="tex-math">(1)(-2)+(2)(-3)+(3)(4)+4=-2-6+12+4=8&gt;0</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>B：<span class="tex-math">(1)(-1)+(2)(-3)+(3)(0)+4=-1-6+0+4=-3&lt;0</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>C：<span class="tex-math">(1)(-4)+(2)(-5)+(3)(3)+4=-4-10+9+4=-1&lt;0</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>D：<span class="tex-math">(1)(-4)+(2)(-3)+(3)(1)+4=-4-6+3+4=-3&lt;0</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>

## 三、（16 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>要使用 A* 搜索求解该问题，状态描述中需要包括以下信息：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>当前的数（当前状态）；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>当前数的上一移动改变的数位（避免两次连续移动同一位）；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>移动的步数（用于计算 <span class="tex-math">g</span> 值）。</p>
</dd>
</dl>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>启发函数 <span class="tex-math">h(n)</span> 为当前数与目标数 G 的每一位的差的绝对值之和，即 <span class="tex-math">h(n)=\sum_{i=1}^{3}|S_i-G_i|</span>。</p>
<p>这是一个可采纳的启发函数，因为它低估了从当前状态到目标状态的最小代价（最小的步数）。每一位上的差的绝对值表示在最理想情况下需要的最小步数。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">f(n)</span>：总代价函数，表示从初始节点 S 到目标节点 G 的总估计代价，<span class="tex-math">f(n)=g(n)+h(n)</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">g(n)</span>：从起始节点 S 到当前节点 <span class="tex-math">n</span> 的实际代价（路径代价）。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">h(n)</span>：启发函数，表示从当前节点 <span class="tex-math">n</span> 到目标节点 G 的估计代价。</p>
</dd>
</dl>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
</dl>
</div>

## 四、（12 分）

<div class="exam-body" v-pre>
<p><span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</div>

## 五、（10 分）

<div class="exam-body" v-pre>
<p><span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</div>

## 六、（16 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>C。分析：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>A. <span class="tex-math">\mathbf{P}(I,L)=\mathbf{P}(I)\mathbf{P}(L)</span>：这意味着 <span class="tex-math">I</span> 和 <span class="tex-math">L</span> 是独立的。从图中可以看出，<span class="tex-math">I</span> 和 <span class="tex-math">L</span> 之间没有直接的边，因此它们是独立的。因此这条是正确的。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>B. <span class="tex-math">\mathbf{P}(E\mid P,L)=\mathbf{P}(E\mid P,L,H)</span>：节点 <span class="tex-math">E</span> 直接依赖于 <span class="tex-math">P</span>，而不依赖于 <span class="tex-math">L</span> 或 <span class="tex-math">H</span>，这意味着给定 <span class="tex-math">P</span> 时 <span class="tex-math">L</span> 和 <span class="tex-math">H</span> 不影响 <span class="tex-math">E</span>。所以这条也是正确的。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>C. <span class="tex-math">\mathbf{P}(P\mid I,H)=\mathbf{P}(P\mid I,H,L)</span>：节点 <span class="tex-math">P</span> 直接依赖于 <span class="tex-math">I</span>、<span class="tex-math">H</span> 和 <span class="tex-math">L</span>，所以给定 <span class="tex-math">I</span> 和 <span class="tex-math">H</span>，<span class="tex-math">P</span> 仍然依赖于 <span class="tex-math">L</span>。因此这条是不正确的。</p>
</dd>
</dl>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>根据贝叶斯网络的定义， <span class="tex-math tex-display">P(i,h,\neg l,p,\neg e)=P(i)\,P(h)\,P(\neg l\mid h)\,P(p\mid i,h,\neg l)\,P(\neg e\mid p).</span> 从 CPT 表中查得 <span class="tex-math">P(i)=0.5</span>，<span class="tex-math">P(h)=0.1</span>，<span class="tex-math">P(\neg l\mid h)=0.7</span>，<span class="tex-math">P(p\mid i,h,\neg l)=0.4</span>，<span class="tex-math">P(\neg e\mid p)=0.4</span>，代入得 <span class="tex-math tex-display">P(i,h,\neg l,p,\neg e)=0.5\times0.1\times0.7\times0.4\times0.4=0.0056.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>需要计算 <span class="tex-math">P(I=i\mid H=h,L=\neg l,E=e)</span>。由贝叶斯公式 <span class="tex-math tex-display">P(i\mid h,\neg l,e)=\frac{P(i,h,\neg l,e)}{P(h,\neg l,e)}.</span> 分子： <span class="tex-math tex-display">P(i,h,\neg l,e)=\sum_{P}P(i)\,P(h)\,P(\neg l\mid h)\,P(P\mid i,h,\neg l)\,P(e\mid P),</span> 其中 <span class="tex-math">P(i)=0.5</span>，<span class="tex-math">P(h)=0.1</span>，<span class="tex-math">P(\neg l\mid h)=0.7</span>；<span class="tex-math">P(p\mid i,h,\neg l)=0.4</span>，<span class="tex-math">P(e\mid p)=0.6</span>；<span class="tex-math">P(\neg p\mid i,h,\neg l)=0.6</span>，<span class="tex-math">P(e\mid\neg p)=0.1</span>。所以 <span class="tex-math tex-display">\begin{aligned}
P(i,h,\neg l,e)&amp;=0.5\times0.1\times0.7\times(0.4\times0.6+0.6\times0.1)\\
&amp;=0.5\times0.1\times0.7\times(0.24+0.06)=0.5\times0.1\times0.7\times0.3=0.0105.
\end{aligned}</span> 分母： <span class="tex-math tex-display">P(h,\neg l,e)=\sum_{I}P(I)\sum_{P}P(h)\,P(\neg l\mid h)\,P(P\mid I,h,\neg l)\,P(e\mid P).</span> 对于 <span class="tex-math">I=\neg i</span>，<span class="tex-math">P(\neg i)=0.5</span>，对应的概率值为 <span class="tex-math tex-display">\begin{aligned}
P(h,\neg l,e\mid \neg i)&amp;=0.5\times0.1\times0.9\times(0.8\times0.6+0.2\times0.1)\\
&amp;=0.5\times0.1\times0.9\times(0.48+0.02)=0.5\times0.1\times0.9\times0.5=0.0225.
\end{aligned}</span> <span class="exam-errata">（勘误：按 CPT 应有 <span class="tex-math">P(\neg l\mid h)=0.7</span>、<span class="tex-math">P(p\mid\neg i,h,\neg l)=0.3</span>，此项应为 <span class="tex-math">0.5\times0.1\times0.7\times(0.3\times0.6+0.7\times0.1)=0.00875</span>，从而 <span class="tex-math">P(h,\neg l,e)=0.01925</span>，所求概率约为 <span class="tex-math">0.545</span>）</span></p>
<p>所以 <span class="tex-math">P(h,\neg l,e)=0.0105+0.0225=0.033</span>，因此 <span class="tex-math tex-display">P(i\mid h,\neg l,e)=\frac{0.0105}{0.033}=0.318,</span> 即聪明的概率为 0.318。</p>
</dd>
</dl>
</div>

## 七、（14 分）

<div class="exam-body" v-pre>
<p>将目标函数表示成矩阵形式。定义：<span class="tex-math">\mathbf{X}</span> 是 <span class="tex-math">n\times d</span> 的数据矩阵，其中每一行是一个数据点 <span class="tex-math">\mathbf{x}_i^{\mathrm{T}}</span>；<span class="tex-math">\mathbf{y}</span> 是 <span class="tex-math">n\times1</span> 的标签向量，其中每个元素是 <span class="tex-math">y_i</span>；<span class="tex-math">\mathbf{R}</span> 是对角权重矩阵，其对角元素是 <span class="tex-math">r_i</span>。则目标函数 <span class="tex-math tex-display">J(\mathbf{w})=\sum_i r_i(y_i-\mathbf{w}^{\mathrm{T}}\mathbf{x}_i)^2=(\mathbf{y}-\mathbf{X}\mathbf{w})^{\mathrm{T}}\mathbf{R}(\mathbf{y}-\mathbf{X}\mathbf{w}).</span> 对 <span class="tex-math">\mathbf{w}</span> 求导并令导数为零以找到最小值。由 <span class="tex-math tex-display">\nabla_{\mathbf{w}}J(\mathbf{w})=\nabla_{\mathbf{w}}\bigl[\mathbf{y}^{\mathrm{T}}\mathbf{R}\mathbf{y}-2\mathbf{y}^{\mathrm{T}}\mathbf{R}\mathbf{X}\mathbf{w}+\mathbf{w}^{\mathrm{T}}\mathbf{X}^{\mathrm{T}}\mathbf{R}\mathbf{X}\mathbf{w}\bigr],</span> 分三部分求导：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\mathbf{y}^{\mathrm{T}}\mathbf{R}\mathbf{y}</span> 不依赖于 <span class="tex-math">\mathbf{w}</span>，其导数为零；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\nabla_{\mathbf{w}}(-2\mathbf{y}^{\mathrm{T}}\mathbf{R}\mathbf{X}\mathbf{w})=-2\mathbf{X}^{\mathrm{T}}\mathbf{R}\mathbf{y}</span>；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\nabla_{\mathbf{w}}(\mathbf{w}^{\mathrm{T}}\mathbf{X}^{\mathrm{T}}\mathbf{R}\mathbf{X}\mathbf{w})=2\mathbf{X}^{\mathrm{T}}\mathbf{R}\mathbf{X}\mathbf{w}</span>。</p>
</dd>
</dl>
<p>于是 <span class="tex-math tex-display">\nabla_{\mathbf{w}}J(\mathbf{w})=-2\mathbf{X}^{\mathrm{T}}\mathbf{R}\mathbf{y}+2\mathbf{X}^{\mathrm{T}}\mathbf{R}\mathbf{X}\mathbf{w}=0
\ \Longrightarrow\
\mathbf{X}^{\mathrm{T}}\mathbf{R}\mathbf{X}\mathbf{w}=\mathbf{X}^{\mathrm{T}}\mathbf{R}\mathbf{y}.</span> 假设 <span class="tex-math">\mathbf{X}^{\mathrm{T}}\mathbf{R}\mathbf{X}</span> 可逆，得 <span class="tex-math tex-display">\mathbf{w}=(\mathbf{X}^{\mathrm{T}}\mathbf{R}\mathbf{X})^{-1}\mathbf{X}^{\mathrm{T}}\mathbf{R}\mathbf{y}.</span></p>
</div>

## 八、（12 分）

<div class="exam-body" v-pre>
<p>K-means 聚类算法在每次迭代中都会减少（或至少不增加）聚类的总内距离，因此它必然会收敛到某个状态。</p>
</div>
