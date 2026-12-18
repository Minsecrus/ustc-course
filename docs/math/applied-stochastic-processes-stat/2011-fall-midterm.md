---
title: "2011 年秋季学期实用随机过程期中试卷"
---

# 2011 年秋季学期实用随机过程期中试卷

<div class="exam-links">

**试题** / [答案](/math/applied-stochastic-processes-stat/2011-fall-midterm-answers) / [试题+答案](/math/applied-stochastic-processes-stat/2011-fall-midterm-with-answers) · [下载 PDF（67 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2011-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2011-fall-midterm/2011-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">\{N(t), t \ge 0\}</span> 是速率为 <span class="tex-math">\lambda</span> 的 Poisson 过程。以 <span class="tex-math">S_n</span> 记第 <span class="tex-math">n</span> 个事件发生的时刻，<span class="tex-math">s, t &gt; 0</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathbb{E}[S_4 \mid N(1) = 2]</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathbb{E}[N(4) - N(2) \mid N(1) = 3]</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>在条件 <span class="tex-math">N(s + t) = n</span> 下，求 <span class="tex-math">N(s)</span> 的分布律。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathrm{Cov}(N(s), N(s + t))</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15 分）设随机变量 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 独立同分布于参数为 <span class="tex-math">\lambda</span> 的指数分布。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>问 <span class="tex-math">\max(X, Y) - \min(X, Y)</span> 服从什么分布？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>问 <span class="tex-math">\max(X, Y) - \min(X, Y)</span> 和 <span class="tex-math">\min(X, Y)</span> 是否独立？请证明你的结论。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>试用 Poisson 过程的背景解释上面的结果。</p>
</dd>
</dl>
<p>（注：允许直接利用 Poisson 过程去求解 (1) 和 (2)）。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（16 分）以 <span class="tex-math">S_n</span> 记速率为 <span class="tex-math">\lambda</span> 的 Poisson 过程 <span class="tex-math">\{N(t), t \ge 0\}</span> 的第 <span class="tex-math">n</span> 个事件发生的时刻。对任意一元函数 <span class="tex-math">g</span>，对任意 <span class="tex-math">t &gt; 0</span>，试求 <span class="tex-math tex-display">Y(t) = \sum_{i=1}^{N(t)} g(S_i)</span> 的期望和方差。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15 分）设更新过程 <span class="tex-math">\{N(t), t \ge 0\}</span> 的更新区间长度为一列独立同分布于 <span class="tex-math">U(0, 1)</span> 的随机变量。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对任意 <span class="tex-math">0 &lt; t \le 1</span>，证明更新函数 <span class="tex-math">m(t)</span> 满足函数方程 <span class="tex-math tex-display">m(t) = t + \int_0^t m(y)\,\mathrm{d}y.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用 (1) 中的结论证明对任意 <span class="tex-math">0 &lt; t \le 1</span>，<span class="tex-math">m(t) = \mathrm{e}^t - 1</span>。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（16 分）考虑连续地投掷一枚均匀硬币，以 <span class="tex-math">\mathrm{H}</span> 和 <span class="tex-math">\mathrm{T}</span> 分别记正面和反面。对花样 <span class="tex-math">\mathrm{TTHTT}</span> 和 <span class="tex-math">\mathrm{HTHTHT}</span>，利用更新过程的知识分别求它们各自</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>相继出现的平均间隔时间；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>首次出现的平均时间。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（18 分）从数 <span class="tex-math">1, 2, \cdots, N</span>（<span class="tex-math">N \ge 2</span>）中随机取一个数作为 <span class="tex-math">X_1</span>，然后依次对每个 <span class="tex-math">n \ge 2</span>，从数 <span class="tex-math">1, 2, \cdots, X_{n-1}</span> 中随机取一个数作为 <span class="tex-math">X_n</span>。则 <span class="tex-math">\{X_n, n \ge 1\}</span> 为一个 Markov 链。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>试写出该 Markov 链的转移概率矩阵 <span class="tex-math">P</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对该 Markov 链进行状态分类（讨论分几个等价类，周期性，是否常返，是否正常返）。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>极限 <span class="tex-math">\lim\limits_{n \to \infty} P^{(n)}</span> 是否存在？为什么？</p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（附加题，10 分）某个保险公司对参保人的收费率在 <span class="tex-math">r_1</span> 和 <span class="tex-math">r_0</span> 之中交替（<span class="tex-math">r_0 &lt; r_1</span>）。一个新的参保人开始时收费率为每个单位时间 <span class="tex-math">r_1</span>。当一个收费率为 <span class="tex-math">r_1</span> 的参保人在最近的 <span class="tex-math">s</span> 个单位时间内没有理赔，那么他的收费率变成单位时间 <span class="tex-math">r_0</span>。收费率保持在 <span class="tex-math">r_0</span> 直到作了一次理赔，这时收费率回转到 <span class="tex-math">r_1</span>。假定给定的一个参保人永远活着，而且按速率为 <span class="tex-math">\lambda</span> 的 Poisson 过程要求理赔。在很长一段时间内，求该参保人</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>以收费率 <span class="tex-math">r_i</span> 付费的时间的比例 <span class="tex-math">P_i</span>，<span class="tex-math">i = 0, 1</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>在单位时间所付的平均金额。</p>
</dd>
</dl>
</dd>
</dl>
</div>
