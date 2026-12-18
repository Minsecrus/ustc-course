---
title: "2024 年春季学期实用随机过程期末试卷"
---

# 2024 年春季学期实用随机过程期末试卷

<div class="exam-links">

**试题** / [答案](/math/applied-stochastic-processes-stat/2024-spring-final-answers) / [试题+答案](/math/applied-stochastic-processes-stat/2024-spring-final-with-answers) · [下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2024-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2024-spring-final/2024-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（每小题 6 分，总 30 分）设有一个质点在如图所示的二叉树上（共 <span class="tex-math">m = 3</span> 层）作随机游走：它从顶点 <span class="tex-math">0</span> 出发，每隔单位时间等概率沿边转移到某一个邻点上。以 <span class="tex-math">X_n</span> 表示该质点经过 <span class="tex-math">n</span> 步跳之后所在顶点的编号，则 <span class="tex-math">\{X_n, n \ge 0\}</span> 为一个 Markov 链。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/applied-stochastic-processes-stat/2024-spring-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>试写出 <span class="tex-math">\{X_n, n \ge 0\}</span> 的一步转移概率矩阵 <span class="tex-math">\bm{P}_3</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对任意顶点 <span class="tex-math">k</span>（<span class="tex-math">0 \le k \le 6</span>），讨论其周期性和常返性。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>对任意顶点 <span class="tex-math">k</span>（<span class="tex-math">0 \le k \le 6</span>），求质点从 <span class="tex-math">k</span> 出发后第一次返回到 <span class="tex-math">k</span> 所需平均步数 <span class="tex-math">\mu_k</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>在稳态条件下，该 Markov 链是否都是时间可逆的？证明你的结论。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>对一般的 <span class="tex-math">m</span>（<span class="tex-math">m \ge 1</span>），试求该 Markov 链的平稳分布。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（每小题 7 分，总 21 分）考察一个出租车的车站，出租车与顾客分别按速率为每分钟 <span class="tex-math">1</span> 辆和每分钟 <span class="tex-math">2</span> 人的 Poisson 过程到达。无论有多少辆出租车在那里，新来的出租车都会等待；然而，若顾客到来发现没有出租车就会离去。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求在等待的出租车的平均数；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>问到达的顾客中有多少比例的人能搭到出租车？</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求该出租车的车站从出现没有出租车在等待的时刻开始到再次出现没有出租车在等待时的期望间隔时间。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（每小题 6 分，总 12 分）考虑一个连续时间的生灭过程 <span class="tex-math">\{X(t), t \ge 0\}</span>，出生率为 <span class="tex-math">\{\lambda_i, i \ge 0\}</span>，死亡率为 <span class="tex-math">\{\mu_j, j \ge 1\}</span>。对给定的 <span class="tex-math">k &gt; 0</span>，当系统处于状态 <span class="tex-math">k</span>，等待进入状态 <span class="tex-math">k + 1</span> 的等待时间记为 <span class="tex-math">T_{k, k+1}</span>；当系统处于状态 <span class="tex-math">k</span>，等待进入状态 <span class="tex-math">k - 1</span> 的等待时间记为 <span class="tex-math">T_{k, k-1}</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>问 <span class="tex-math">T_{k, k+1}</span> 和 <span class="tex-math">T_{k, k-1}</span> 分别服从什么分布？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>问 <span class="tex-math">T_{k, k+1}</span> 和 <span class="tex-math">T_{k, k-1}</span> 是否相互独立？</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（第 1 小题 7 分，第 2 小题 12 分，总 19 分）设 <span class="tex-math">\{B(t), t \ge 0\}</span> 为标准 Brown 运动。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对于人员（原文如此，应为“任意”）<span class="tex-math">0 &lt; s &lt; t</span>，证明 <span class="tex-math">B(s) - \dfrac{s}{t} B(t)</span> 与 <span class="tex-math">B(t)</span> 相互独立。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给定 <span class="tex-math">B(1) = 0</span>，<span class="tex-math">B(3) = u \in \Re</span>，求事件 <span class="tex-math">\{B(2) &gt; u, B(4) &gt; u\}</span> 发生的概率。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（每小题 6 分，总 18 分）设 <span class="tex-math">\{Y_n, n \ge 1\}</span> 为独立同分布的随机变量序列，<span class="tex-math">f_0</span> 和 <span class="tex-math">f_1</span> 是两个概率密度函数，且满足对任意 <span class="tex-math">x \in \Re</span>，有 <span class="tex-math">f_0(x) &gt; 0</span>，<span class="tex-math">f_1(x) &gt; 0</span>。定义 <span class="tex-math tex-display">X_n = \prod_{i=1}^{n} \frac{f_1(Y_i)}{f_0(Y_i)}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：如果 <span class="tex-math">f_0</span> 为 <span class="tex-math">Y_1</span> 的概率密度函数，则 <span class="tex-math">\{X_n, n \ge 1\}</span> 为一个鞅序列。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：如果 <span class="tex-math">f_1</span> 为 <span class="tex-math">Y_1</span> 的概率密度函数，则 <span class="tex-math">\{X_n, n \ge 1\}</span> 为一个下鞅序列。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明：如果 <span class="tex-math">f_0</span> 为 <span class="tex-math">Y_1</span> 的概率密度函数，则对任意 <span class="tex-math">a &gt; 0</span>，<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a> <span class="tex-math tex-display">\mathsf{P}\bigl(\max\{X_1, X_2, \dots, X_n\} &gt; a\bigr) \le \frac{1}{a}, \quad n &gt; 1.</span></p>
</dd>
</dl>
</dd>
</dl>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原卷印刷作 <span class="tex-math">\mathsf{P}(\max\{X_1, X_2, \dots, X_n\}) \le \frac{1}{a}</span>，卷面手写补注插入“<span class="tex-math">&gt; a</span>”。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
