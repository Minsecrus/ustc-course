---
title: "2021 年春季学期实用随机过程期末试卷"
---

# 2021 年春季学期实用随机过程期末试卷

<div class="exam-links">

**试题** / [答案](/math/applied-stochastic-processes-stat/2021-spring-final-answers) / [试题+答案](/math/applied-stochastic-processes-stat/2021-spring-final-with-answers) · [下载 PDF（75 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2021-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2021-spring-final/2021-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（总 8 分）试列表判断如下几类过程是否具有独立增量性、平稳增量性、Markov 性质：(1) 齐次 Poisson 过程；(2) 非齐次 Poisson 过程；(3) 标准更新过程；(4) 布朗运动。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（总 12 分，每小题 4 分）设 <span class="tex-math">\{N(t), t \ge 0\}</span> 是以独立同分布的随机变量序列 <span class="tex-math">\{X_n, n \ge 1\}</span> 为间隔的更新过程，其中 <span class="tex-math">\mathsf{P}(X_1 = 1) = p</span>，<span class="tex-math">\mathsf{P}(X_1 = 0) = 1 - p</span>，其中 <span class="tex-math">0 &lt; p &lt; 1</span>。<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求于时刻 <span class="tex-math">0</span> 点发生的更新个数随机变量 <span class="tex-math">N(0)</span> 的概率分布；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求于时刻 <span class="tex-math">2</span> 点发生的更新个数随机变量的概率分布；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">\lim_{t \to \infty} \mathsf{E}[N(t)] / t</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（总 20 分，每小题 10 分）连续抛掷一枚非均匀硬币，每次抛出正面的概率为 <span class="tex-math">p \in (0, 1)</span>，抛出反面的概率为 <span class="tex-math">q = 1 - p</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求直到出现花样“正、反、正、反、正、反、正”时抛掷次数的期望。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求直到抛出上述花样时抛出正面的期望次数。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（总 24 分，每小题 6 分）设 A、B 两盒中共装有 <span class="tex-math">N</span> 个编号分别为 <span class="tex-math">1</span>、<span class="tex-math">2</span>、<span class="tex-math">\cdots</span>、<span class="tex-math">N</span> 的小球。考虑如下试验：先从 <span class="tex-math">N</span> 个小球中随机地取出一个小球（每球被取出的概率等可能），再任意指定一个盒子（A 盒被指定的概率为 <span class="tex-math">p</span>，B 盒被指定的概率为 <span class="tex-math">q = 1 - p</span>），然后把所取出的小球放入指定的盒子中。如此不停地重复试验。记 <span class="tex-math">X_n</span> 为 <span class="tex-math">n</span> 次试验后 A 盒中小球的个数，<span class="tex-math">X_0</span> 表示试验之前 A 盒中小球的个数，则 <span class="tex-math">\{X_n, n \ge 0\}</span> 构成一个 Markov 链。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求该 Markov 链转移概率矩阵 <span class="tex-math">\mathbf{P}</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>试判断此链是否可约？每个状态是否具有常返性？每个状态是否有周期？（其中假定 <span class="tex-math">0 &lt; p &lt; 1</span>）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>当 <span class="tex-math">N = 3</span>，<span class="tex-math">p = 1/2</span> 时，试求该 Markov 链的平稳分布 <span class="tex-math">\pi = (\pi_0, \pi_1, \pi_2, \pi_3)</span>；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>记 <span class="tex-math">\mathbf{P}^{(n)}</span> 为该 Markov 链的 <span class="tex-math">n</span> 步转移概率矩阵。当 <span class="tex-math">N = 3</span>，<span class="tex-math">p = 1/2</span> 时，求 <span class="tex-math">\lim_{n \to \infty} \mathbf{P}^{(n)}</span>，并对结果做出解释。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（总 24 分，前两小题各 10 分，第 3 小题 4 分）一个修理工照看机器 <span class="tex-math">1</span> 和机器 <span class="tex-math">2</span>。每次修复后，机器 <span class="tex-math">i</span> 保持正常运行，运行时间服从参数（失效率）<span class="tex-math">\lambda_i</span> 的指数分布，<span class="tex-math">i = 1, 2</span>。当机器 <span class="tex-math">i</span> 失效时，需要进行修理，修理时间服从参数 <span class="tex-math">\mu_i</span> 的指数分布。机器 <span class="tex-math">1</span> 的修理具有优先权，在机器 <span class="tex-math">1</span> 失效时总是先修理它。例如，若正在修理机器 <span class="tex-math">2</span> 时机器 <span class="tex-math">1</span> 突然失效，则修理工将立刻停止修理机器 <span class="tex-math">2</span>，而开始修理机器 <span class="tex-math">1</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>为该题建立有限状态的连续时间 Markov 链，写成相应的转移强调<a href="#fn2" class="footnote-ref" id="fnref2" role="doc-noteref"><sup>2</sup></a> <span class="tex-math">\mathbf{Q}</span> 矩阵；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\lambda_i = \mu_i = 1 + i</span>，<span class="tex-math">i = 1, 2</span>。若系统长时间运行下去，求机器 <span class="tex-math">2</span> 失效的时间占比；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>每当两台机器同时处于失效状态时，求同时处于失效状态持续的时长分布。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（总 12 分，每小题 6 分）设 <span class="tex-math">\{B(t), t \ge 0\}</span> 是一个标准布朗运动，定义随机变量序列 <span class="tex-math">X_n = B^2(n) - n</span>，<span class="tex-math">n \ge 1</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">\{X_n, n \ge 1\}</span> 为一个鞅；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求如下的概率 <span class="tex-math tex-display">\mathsf{P}\!\left(\max_{0 \le s \le n} B(s) \ge u_{0.05}\sqrt{n}\right).</span></p>
</dd>
</dl>
</dd>
</dl>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原件此处印刷作 <span class="tex-math">o &lt; p &lt; 1</span>，应为 <span class="tex-math">0 &lt; p &lt; 1</span>。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn2"><p>原件作“转移强调”，应为“转移强度”。<a href="#fnref2" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
