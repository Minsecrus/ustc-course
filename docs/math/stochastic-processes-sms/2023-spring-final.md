---
title: "2023 年春季学期随机过程期末试卷"
---

# 2023 年春季学期随机过程期末试卷

<div class="exam-links">

[下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/stochastic-processes-sms/pdf/2023-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/stochastic-processes-sms/latex/2023-spring-final/2023-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<p>（原文为英文）</p>
<dl class="exam-list">
<dt><span><strong>、</strong></span></dt>
<dd>
<p><strong>(<span class="tex-math">15'</span>)</strong> 设 <span class="tex-math">\{N_t\}</span> 为强度为 <span class="tex-math">\lambda</span> 的泊松过程，<span class="tex-math">T_k</span> 是事件第 <span class="tex-math">k</span> 次发生的时刻。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">P(T_1 \le t)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对给定 <span class="tex-math">t &gt; 0</span>，<span class="tex-math">0 &lt; t_1 &lt; t_2 \le t</span>，求 <span class="tex-math">P(T_1 \le t_1,\, T_2 \le t_2 \mid N_t = 2)</span>。</p>
</dd>
</dl>
</dd>
<dt><span><strong>、</strong></span></dt>
<dd>
<p><strong>(<span class="tex-math">20'</span>)</strong> 设 <span class="tex-math">\{B_t\}</span> 为布朗运动，<span class="tex-math">B_0 = 0</span>。求证： <span class="tex-math tex-display">\lim_{n \to \infty} \frac{\sup\limits_{t \in [n, n+1]} B_t}{n} = 0 \quad \text{a.s.}</span> （提示：可能用到事实 <span class="tex-math">S_t</span> 与 <span class="tex-math">|B_t|</span> 同分布，其中 <span class="tex-math">S_t = \sup\limits_{0 \le s \le t} B_s</span>。）</p>
</dd>
<dt><span><strong>、</strong></span></dt>
<dd>
<p><strong>(<span class="tex-math">10'</span>)</strong> 设 <span class="tex-math">(\Omega, \mathcal{F}, \mathcal{F}_t, P)</span> 为一个概率空间；<span class="tex-math">S, T</span> 是两个停时。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证若 <span class="tex-math">S \le T</span>，则 <span class="tex-math">\mathcal{F}_S \subset \mathcal{F}_T</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求证 <span class="tex-math">\mathcal{F}_{S \wedge T} = \mathcal{F}_S \cap \mathcal{F}_T</span>。</p>
</dd>
</dl>
</dd>
<dt><span><strong>、</strong></span></dt>
<dd>
<p><strong>(<span class="tex-math">15'</span>)</strong> 设 <span class="tex-math">(X_t)</span> 为一个具有右连续路径的非负上鞅，求证 <span class="tex-math">\exists\, X_\infty \in L^1</span> s.t. <span class="tex-math">X_t \to X_\infty\ \text{a.s.}</span>，并且 <span class="tex-math">E[X_\infty \mid \mathcal{F}_t] \le X_t</span>。</p>
</dd>
<dt><span><strong>、</strong></span></dt>
<dd>
<p><strong>(<span class="tex-math">20'</span>)</strong> 设 <span class="tex-math">\{B_t\}</span> 为布朗运动，<span class="tex-math">B_0 = 0</span>。设停时 <span class="tex-math">T = \inf\{B_t \ge 1 - 2t,\ t \ge 0\}</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证 <span class="tex-math">T &lt; +\infty\ \text{a.s.}</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">E\big[e^{-\lambda T}\big]</span>。</p>
</dd>
</dl>
</dd>
<dt><span><strong>、</strong></span></dt>
<dd>
<p><strong>(<span class="tex-math">20'</span>)</strong> 设 <span class="tex-math">(X_t^x)</span> 为 Markov 过程，<span class="tex-math">(Q_t)_{t \ge 0}</span> 为 Feller 半群，预解式为 <span class="tex-math">R_\lambda</span>，生成子（generator）为 <span class="tex-math">L</span>。<span class="tex-math">X_0^x = x</span>。<u><span class="tex-math">u, h \in C_0(E)</span></u>。求证 <span class="tex-math tex-display">M_t^x = e^{-\int_0^t u(X_s^x)\,\mathrm{d}x} h(X_t^x)</span> 是鞅<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a>，因此 <span class="tex-math">h \in D(L)</span>，并且 <span class="tex-math">\forall\, y \in E</span>，<span class="tex-math">Lh(y) = u(y)h(y)</span>。</p>
<p><span> <strong>【原稿批注】</strong> 对“预解式为 <span class="tex-math">R_\lambda</span>”（原稿画波浪线）注：“这句似是废话”；对“<span class="tex-math">u, h \in C_0(E)</span>”（原稿画横线）注：“这里不太记得是过强还是过弱，请自行决断”。</span></p>
</dd>
</dl>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原手写稿中积分变量写作 <span class="tex-math">\mathrm{d}x</span>，依上下文应为 <span class="tex-math">\mathrm{d}s</span>。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
