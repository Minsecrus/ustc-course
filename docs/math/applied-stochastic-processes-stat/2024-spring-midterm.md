---
title: "2024 年春季学期实用随机过程期中试卷"
---

# 2024 年春季学期实用随机过程期中试卷

<div class="exam-links">

**试题** / [答案](/math/applied-stochastic-processes-stat/2024-spring-midterm-answers) / [试题+答案](/math/applied-stochastic-processes-stat/2024-spring-midterm-with-answers) · [下载 PDF（58 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2024-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2024-spring-midterm/2024-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20 分）系统有两个编号为 <span class="tex-math">1, 2</span> 的服务台，第 <span class="tex-math">i</span> 号服务台给顾客提供的服务时间服从失效率为常数 <span class="tex-math">\lambda_i</span> 的指数分布，其中 <span class="tex-math">i = 1, 2</span>，不同顾客的服务时间相互独立. 采用先到先服务、后到排队的规则. 当 <span class="tex-math">\mathrm{A}</span> 到达系统时，发现 <span class="tex-math">\mathrm{B}</span> 和 <span class="tex-math">\mathrm{C}</span> 占据了两个服务台，求 <span class="tex-math">\mathrm{A}</span> 在系统中滞留时间 <span class="tex-math">T</span> 的期望.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（每小题 6 分，总 24 分）考虑一个 <span class="tex-math">M/G/\infty</span> 系统，顾客到达系统的规律可以用齐次 Poisson 过程来描述，单位时间内平均到达的顾客数为 <span class="tex-math">5</span>，每个顾客需要服务员提供的服务时间相互独立，服从区间 <span class="tex-math">(1, 3)</span> 上的均匀分布. 系统有无穷多个服务员（即顾客到达系统后立即能得到服务）.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求于 <span class="tex-math">(0, 4]</span> 到达，且于时刻 <span class="tex-math">5</span> 未被服务完毕的顾客人数 <span class="tex-math">M_1</span> 服从的分布；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求于 <span class="tex-math">(0, 4]</span> 到达，且于 <span class="tex-math">(4, 5]</span> 内被服务完毕的顾客人数 <span class="tex-math">M_2</span> 服从的分布；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求于 <span class="tex-math">(3, 4]</span> 到达，且于时刻 <span class="tex-math">5</span> 未被服务完毕的顾客人数 <span class="tex-math">M_3</span> 服从的分布；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>判断 <span class="tex-math">M_1, M_2, M_3</span> 两两之间的独立性.</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（每小题 4 分，总 16 分）假设一个元件于时刻 <span class="tex-math">0</span> 开始投入使用，该元件易于受到外界的冲击，时间单位按小时计算. 在时间段 <span class="tex-math">(0, 3]</span> 内冲击以每小时 <span class="tex-math">2</span> 个的泊松速率到达，在时间段 <span class="tex-math">(3, 6]</span> 内冲击以每小时 <span class="tex-math">3</span> 个的泊松速率到达，在其后的时间段 <span class="tex-math">(6, +\infty)</span> 内冲击以每小时 <span class="tex-math">1</span> 个的泊松速率到达. 泊松速率到达是指不可能有两个或多个冲击同时到达.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>问冲击到达可以用什么样的过程来描述？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求时间段 <span class="tex-math">(2, 4]</span> 有 <span class="tex-math">1</span> 个冲击发生的概率.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求时间段 <span class="tex-math">(2, 4]</span> 和 <span class="tex-math">(4, 6]</span> 中各有 <span class="tex-math">1</span> 个冲击发生的概率.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求前 <span class="tex-math">10</span> 个小时之内到达冲击期望个数.</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（16 分）以 <span class="tex-math">A(t)</span> 和 <span class="tex-math">Y(t)</span> 记一个更新过程在时刻 <span class="tex-math">t</span> 的年龄和剩余寿命，且假设更新间隔服从参数为 <span class="tex-math">\lambda</span> 的指数分布，求 <span class="tex-math">\mathrm{P}(Y(t) &gt; x \mid A(t+x) &gt; s)</span>，其中 <span class="tex-math">s &lt; t+x</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（每小题 6 分，总 24 分）观察一列独立同分布的离散随机变量序列 <span class="tex-math">\{W_n, n \ge 1\}</span>，已知 <span class="tex-math tex-display">\mathrm{P}(W_1 = 0) = \frac{1}{6}, \qquad
  \mathrm{P}(W_1 = 1) = \frac{1}{3}, \qquad
  \mathrm{P}(W_1 = 2) = \frac{1}{2}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>分别求等待花样“121”和花样“212”首次发生所需要的期望时间.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给定花样“121”已发生，求等待花样“212”首次发生所需要的额外期望时间.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求等待花样“121”或花样“212”首次发生所需要的期望时间.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求花样“121”于花样“212”之前发生的概率.</p>
</dd>
</dl>
</dd>
</dl>
</div>
