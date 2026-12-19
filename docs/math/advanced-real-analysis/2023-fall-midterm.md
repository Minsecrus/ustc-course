---
title: "2023 年秋季学期高等实分析期中试卷（回忆版）"
---

# 2023 年秋季学期高等实分析期中试卷（回忆版）

<div class="exam-links">

[下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/advanced-real-analysis/pdf/2023-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/advanced-real-analysis/latex/2023-fall-midterm/2023-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<p>注：本份试卷是根据考后回忆整理而成，可能有部分叙述有出入。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>叙述 <span class="tex-math">\mathbb{R}^n</span> 上 <span class="tex-math">d</span> 维 Hausdorff 测度的构造过程，并求出 <span class="tex-math">[0,1]</span> 区间上 Cantor 三分集的 Hausdorff 维数及对应的 Hausdorff 测度.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">(X, \mathcal{M}, \mu)</span> 为有限测度空间，<span class="tex-math">(X, \overline{\mathcal{M}}, \bar{\mu})</span> 为其完备化，<span class="tex-math">f : X \to \mathbb{R}</span> 为有界函数. 证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">f</span> 是 <span class="tex-math">\overline{\mathcal{M}}</span>-可测函数.<span class="exam-errata">（勘误：仅设 <span class="tex-math">f</span> 有界不足以推出其 <span class="tex-math">\overline{\mathcal{M}}</span>-可测，原文疑漏条件）</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">f \in L^1(\bar{\mu})</span> 当且仅当存在 <span class="tex-math">\mathcal{M}</span>-可测的简单函数列 <span class="tex-math">\{\phi_n\}</span> 和 <span class="tex-math">\{\psi_n\}</span>，使得 <span class="tex-math">\phi_n \leqslant f \leqslant \psi_n</span> 且 <span class="tex-math">\int (\psi_n - \phi_n) \,\mathrm{d}\mu &lt; n^{-1}</span>.</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">(X, \mathcal{M})</span>，<span class="tex-math">(Y, \mathcal{N})</span> 是两个可测空间，<span class="tex-math">\mu</span> 是 <span class="tex-math">(X, \mathcal{M})</span> 上的有限符号测度，<span class="tex-math">F : (X, \mathcal{M}) \to (Y, \mathcal{N})</span> 是可测映射，定义： <span class="tex-math tex-display">(F_* \mu)(B) := \mu(F^{-1}(B)), \quad \forall B \in \mathcal{N}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">F_* \mu</span> 是 <span class="tex-math">(Y, \mathcal{N})</span> 上的有限符号测度.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">f : Y \to \mathbb{R}</span> 为可测函数，且 <span class="tex-math">f \circ F</span> 可积. 证明： <span class="tex-math tex-display">\int f \,\mathrm{d}F_* \mu = \int f \circ F \,\mathrm{d}\mu.</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">(X, \mathcal{M}, \mu)</span> 和 <span class="tex-math">(Y, \mathcal{N}, \nu)</span> 为任意两个测度空间（不一定 <span class="tex-math">\sigma</span> 有限）. 证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>如果 <span class="tex-math">f : X \to \mathbb{C}</span> 是 <span class="tex-math">\mathcal{M}</span>-可测的，<span class="tex-math">g : Y \to \mathbb{C}</span> 是 <span class="tex-math">\mathcal{N}</span>-可测的，那么 <span class="tex-math">h(x,y) = f(x)g(y)</span> 是 <span class="tex-math">\mathcal{M} \otimes \mathcal{N}</span>-可测的.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>如果 <span class="tex-math">f \in L^1(\mu)</span> 且 <span class="tex-math">g \in L^1(\nu)</span>，那么 (1) 中的 <span class="tex-math">h</span> 满足 <span class="tex-math">h \in L^1(\mu \times \nu)</span> 且 <span class="tex-math">\int h \,\mathrm{d}(\mu \times \nu) = \int f \,\mathrm{d}\mu \int g \,\mathrm{d}\nu</span>.</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">\mu_j, \nu_j (j = 1, 2)</span> 为 <span class="tex-math">(X_j, \mathcal{M}_j)</span> 上的 <span class="tex-math">\sigma</span> 有限测度，满足 <span class="tex-math">\nu_j \ll \mu_j</span>. 证明：<span class="tex-math">\nu_1 \times \nu_2 \ll \mu_1 \times \mu_2</span> 且 <span class="tex-math tex-display">\frac{\mathrm{d}(\nu_1 \times \nu_2)}{\mathrm{d}(\mu_1 \times \mu_2)}(x_1, x_2) = \frac{\mathrm{d}\nu_1}{\mathrm{d}\mu_1}(x_1) \frac{\mathrm{d}\nu_2}{\mathrm{d}\mu_2}(x_2).</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">B_1(0) \subset \mathbb{R}^n</span> 为单位开球，考虑边值问题 <span class="tex-math tex-display">\begin{cases}
\Delta u = 0, &amp; x \in B_1(0), \\
u = f, &amp; x \in \partial B_1(0).
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：存在 <span class="tex-math">\partial B_1(0)</span> 上的正测度 <span class="tex-math">\nu^*</span>，使得 <span class="tex-math tex-display">u(x) = \int_{\partial B_1(0)} f(y) \,\mathrm{d}\nu^*(y).</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathcal{H}^{n-1}</span> 为 <span class="tex-math">n - 1</span> 维 Hausdorff 测度，讨论在 <span class="tex-math">\partial B_1(0)</span> 上是否成立 <span class="tex-math">\nu^* \ll \mathcal{H}^{n-1}</span>.</p>
</dd>
</dl>
</dd>
</dl>
</div>
