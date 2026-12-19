---
title: "2022 年秋季学期高等概率论期中试卷（回忆版）"
---

# 2022 年秋季学期高等概率论期中试卷（回忆版）

<div class="exam-links">

[下载 PDF（60 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/advanced-probability/pdf/2022-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/advanced-probability/latex/2022-fall-midterm/2022-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>随机变量</strong></p>
<p><span class="tex-math">\{X_n\}_{n \in \mathbb{N}}</span> 为随机变量，求证以下的均为随机变量。 <span class="tex-math tex-display">\sup_{n \in \mathbb{N}} X_n,\quad \inf_{n \in \mathbb{N}} X_n,\quad \limsup_{n \in \mathbb{N}} X_n,\quad \liminf_{n \in \mathbb{N}} X_n</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>Riemann-Lebesgue 定理</strong></p>
<p>设 <span class="tex-math">g</span> 连续，证明 <span class="tex-math tex-display">\lim_{n \to \infty} \int g(x) \cos(nx)\,\mathrm{d}x = 0</span> <span class="exam-recall-note">（回忆版注：原卷未注明积分区间及可积性条件，通常需假设在有限闭区间 <span class="tex-math">[a, b]</span> 上积分或 <span class="tex-math">g \in L^1(\mathbb{R})</span>）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong><span class="tex-math">\pi</span>-<span class="tex-math">\lambda</span> 定理的运用</strong></p>
<p><span class="tex-math">P</span> 为概率测度，<span class="tex-math">B</span> 为 Borel 集，对任意 <span class="tex-math">\epsilon &gt; 0</span>，证明存在开区间的并 <span class="tex-math">A</span> 使得 <span class="tex-math tex-display">P(A \Delta B) &lt; \epsilon</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>可测映射的性质</strong></p>
<p><span class="tex-math">X</span> 为 <span class="tex-math">\Omega</span> 到 <span class="tex-math">\Omega</span> 的可测映射，<span class="tex-math">\mathscr{A}</span> 为 <span class="tex-math">\Omega</span> 上的代数，证明 <span class="tex-math tex-display">X^{-1}(\sigma(\mathscr{A})) = \sigma(X^{-1}(\mathscr{A}))</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>分布函数</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">P</span> 为概率测度，<span class="tex-math">A</span> 为零测集，证明对任意的随机变量 <span class="tex-math">X</span> 有 <span class="tex-math tex-display">\mathbb{E}(X \mathbb{I}_A) = 0</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">X_1, \dots, X_n</span> 为独立同分布的随机变量，拥有相同且连续的分布 <span class="tex-math">F</span>，<span class="tex-math">\pi</span> 为 <span class="tex-math">1</span> 到 <span class="tex-math">n</span> 的一个置换，证明 <span class="tex-math tex-display">(X_1, \dots, X_n) \stackrel{d}{=} (X_{\pi(1)}, \dots, X_{\pi(n)})</span></p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>Fubini 定理的应用</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明<span class="exam-recall-note">（回忆版注：假设了独立性）</span> <span class="tex-math tex-display">\mathbb{E}\left(\prod_{i=1}^n X_i\right) = \prod_{i=1}^n \mathbb{E}(X_i)</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对分布函数 <span class="tex-math">F</span>，证明 <span class="tex-math tex-display">\int F(x + a) - F(x)\,\mathrm{d}x = a</span> <span class="exam-errata">（勘误：原文被积函数漏写括号，且未标明积分域，应为 <span class="tex-math">\int_{\mathbb{R}} (F(x + a) - F(x))\,\mathrm{d}x = a</span>）</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
