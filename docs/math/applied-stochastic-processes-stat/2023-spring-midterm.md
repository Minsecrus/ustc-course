---
title: "2023 年春季学期实用随机过程期中试卷"
---

# 2023 年春季学期实用随机过程期中试卷

<div class="exam-links">

**试题** / [答案](/math/applied-stochastic-processes-stat/2023-spring-midterm-answers) / [试题+答案](/math/applied-stochastic-processes-stat/2023-spring-midterm-with-answers) · [下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2023-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2023-spring-midterm/2023-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（总 18 分，每小题 6 分）设顾客到达某个商店的规律可以用参数 <span class="tex-math">\lambda = 1</span> 的齐次 Poisson 过程 <span class="tex-math">\{N(t), t \ge 0\}</span> 来描述，时间单位为小时。已知前 1 个小时仅有内<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a> 2 位顾客到达。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求第 2 个小时内有 3 位顾客到达的概率；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求这 2 位顾客都是在前 20 分钟到达的概率；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求至少有一位顾客是在前 20 分钟到达的概率。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">\{N(t), t \ge 0\}</span> 是参数为 <span class="tex-math">\lambda = 1</span> 的齐次 Poisson 过程，事件发生时刻序列记为 <span class="tex-math">\{S_n, n \ge 1\}</span>。求 <span class="tex-math tex-display">\mathsf{E}\left[\sum_{k=1}^{N(\pi/2)} \sin(S_k)\right], \qquad \mathsf{Var}\left(\sum_{k=1}^{N(\pi/2)} \sin(S_k)\right).</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（总 38 分，前 3 题每小题 6 分，后 2 小题每题 10 分）假设冲击按参数为 <span class="tex-math">\lambda = 1</span> 的 Poisson 过程发生，且假设每次冲击独立地以概率 <span class="tex-math">p</span> 引起系统失效。以 <span class="tex-math">M_r</span> 记使得系统第 <span class="tex-math">r</span> 次失效的冲击数，<span class="tex-math">T_r</span> 表示系统第 <span class="tex-math">r</span> 次失效的时刻，其中 <span class="tex-math">r \ge 1</span> 为整数。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">M_2</span> 的概率分布；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给定 <span class="tex-math">M_2 = n \ge 2</span>，求 <span class="tex-math">T_2</span> 的条件分布；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathsf{P}(M_2 = n \mid T_2 = t)</span>，其中 <span class="tex-math">n \ge 2</span>；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathsf{P}(M_r = n \mid T_r = t)</span>，其中 <span class="tex-math">n \ge r \ge 3</span>；</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>假设每次冲击造成系统的损失为 <span class="tex-math">c_1</span> 元，若造成系统失效，则还需要额外的 <span class="tex-math">c_2</span> 元维修损失费。记 <span class="tex-math">R(t)</span> 为 <span class="tex-math">(0, t]</span> 时间段冲击造成系统总的损失费，求 <span class="tex-math">\lim_{t \to \infty} R(t)/t</span>。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（14 分）设一个元件的工作过程可以用更新过程 <span class="tex-math">\{N(t), t \ge 0\}</span> 来描述，更新间隔序列 <span class="tex-math">\{X_n, n \ge 1\}</span> 独立同分布，共同分布 <span class="tex-math">F</span> 具有非格子点性质，且满足 <span class="tex-math">\mathsf{E}[X_1] = 1</span>，<span class="tex-math">\mathsf{E}[X_1^3] = 3</span>，记 <span class="tex-math">Y(t)</span> 为元件于时刻 <span class="tex-math">t</span> 的剩余寿命，求 <span class="tex-math">\lim_{t \to \infty} \mathsf{E}[Y^2(t)]</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15 分）观察一列独立同分布的离散随机变量 <span class="tex-math">W_1, W_2, \dots</span>，等待花样“22322”的发生。设 <span class="tex-math tex-display">\mathsf{P}(W_1 = 0) = \mathsf{P}(W_1 = 1) = \frac{1}{8}, \qquad \mathsf{P}(W_1 = 2) = \frac{1}{2}, \qquad \mathsf{P}(W_1 = 3) = \frac{1}{4},</span> 求等待花样“22322”首次发生所需要的期望时间。</p>
</dd>
</dl>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原件此处印刷如此，意为“内仅有”。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
