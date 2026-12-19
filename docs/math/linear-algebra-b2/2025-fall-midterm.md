---
title: "2025 年秋季学期线性代数 B2 期中试卷（回忆版）"
---

# 2025 年秋季学期线性代数 B2 期中试卷（回忆版）

<div class="exam-links">

[下载 PDF（53 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b2/pdf/2025-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b2/latex/2025-fall-midterm/2025-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span><strong>、</strong></span></dt>
<dd>
<p>（12 分）暂无</p>
</dd>
<dt><span><strong>、</strong></span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">A = (a_{ij}) \in F^{n\times n}</span>，它的 <span class="tex-math">(i, j)</span>-元的代数余子式为 <span class="tex-math">A_{ij}</span>。取定 <span class="tex-math">c \in F</span>，证明： <span class="tex-math tex-display">\begin{vmatrix}
c + a_{11} &amp; c + a_{12} &amp; \cdots &amp; c + a_{1n} \\
c + a_{21} &amp; c + a_{22} &amp; \cdots &amp; c + a_{2n} \\
\vdots     &amp; \vdots     &amp;        &amp; \vdots     \\
c + a_{n1} &amp; c + a_{n2} &amp; \cdots &amp; c + a_{nn}
\end{vmatrix}
= |A| + c \sum_{i=1}^{d}\sum_{j=1}^{d} A_{ij}.</span> <span class="exam-errata">（勘误：求和上限 <span class="tex-math">d</span> 应为 <span class="tex-math">n</span>）</span></p>
</dd>
<dt><span><strong>、</strong></span></dt>
<dd>
<p>（23 分）考虑矩阵 <span class="tex-math tex-display">A = \begin{bmatrix} 1 &amp; 0 &amp; 2 &amp; 1 \\ 1 &amp; 2 &amp; 0 &amp; 1 \\ 2 &amp; 1 &amp; 3 &amp; 0 \\ 2 &amp; 5 &amp; -1 &amp; 4 \end{bmatrix}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>计算 <span class="tex-math">A</span> 的所有特征值和特征向量。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">A</span> 的一个满秩分解，即把 <span class="tex-math">A</span> 分解为满秩矩阵的乘积。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">B \in F^{4\times 3},\ C \in F^{3\times 4}</span> 满足 <span class="tex-math">BC = A</span>，求所有可能的 <span class="tex-math">CB</span>。</p>
</dd>
</dl>
</dd>
<dt><span><strong>、</strong></span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">A</span> 是 <span class="tex-math">n</span> 阶复方阵，满足 <span class="tex-math">|A| = 18,\ 3A + A^* = 15I_n</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求出 <span class="tex-math">A</span> 的一个零化多项式 <span class="tex-math">f(\lambda)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求出 <span class="tex-math">A</span> 的最小多项式 <span class="tex-math">d_A(\lambda)</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">A</span> 是否可对角化？说明理由。</p>
</dd>
</dl>
</dd>
<dt><span><strong>、</strong></span></dt>
<dd>
<p>（20 分）<span class="tex-math">V</span> 是 <span class="tex-math">F</span> 上的 <span class="tex-math">n</span> 维线性空间，<span class="tex-math">V</span> 上的线性变换 <span class="tex-math">\mathcal{A}</span> 满足 <span class="tex-math">\dim \operatorname{Im}\mathcal{A} = \dim \operatorname{Im}\mathcal{A}^2</span>。证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">V = \operatorname{Ker}\mathcal{A} \oplus \operatorname{Im}\mathcal{A}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">\operatorname{Im}\mathcal{A}</span> 是 <span class="tex-math">V</span> 的非零真子空间，则存在 <span class="tex-math">\alpha \in V</span> 使得子空间 <span class="tex-math">W = (\operatorname{Im}\mathcal{A} + F\alpha) \cap (\operatorname{Ker}\mathcal{A} + F\alpha)</span> 的维数大于 <span class="tex-math">1</span>。试着给出 <span class="tex-math">W</span> 的一组基。</p>
</dd>
</dl>
</dd>
<dt><span><strong>、</strong></span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">\mathcal{A}</span> 是 <span class="tex-math">n</span> 维复线性空间 <span class="tex-math">V</span> 上的线性变换。证明：<span class="tex-math">\mathcal{A}</span> 的任意两个不变子空间都有包含关系，当且仅当 <span class="tex-math">\mathcal{A} = \mathcal{N} + \lambda_0\mathcal{E}</span>，其中 <span class="tex-math">\mathcal{N}</span> 为 <span class="tex-math">n</span> 次幂零变换，<span class="tex-math">\lambda_0 \in \mathbb{C}</span>，<span class="tex-math">\mathcal{E}</span> 为恒等变换。</p>
</dd>
<dt><span><strong>、</strong></span></dt>
<dd>
<p>（13 分，含 5 分附加）考虑 <span class="tex-math">n</span> 阶可逆实方阵 <span class="tex-math">A = (a_{ij}),\ n \ge 2,\ a_{ij} &gt; 0</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">A^{-1}</span> 的零元素个数不超过 <span class="tex-math">n^2 - 2n</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求出全体满足 <span class="tex-math">A^{-1}</span> 的零元素个数恰好为 <span class="tex-math">n^2 - 2n</span> 的方阵 <span class="tex-math">A^{-1}</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
