---
title: "2019 年秋季学期高等实分析期中试卷"
---

# 2019 年秋季学期高等实分析期中试卷

<div class="exam-links">

[下载 PDF（45 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/advanced-real-analysis/pdf/2019-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/advanced-real-analysis/latex/2019-fall-midterm/2019-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<p>本学期的教材是：Gerald B. Folland: Real Analysis.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\nu</span> 是一个符号测度，证明：集合 <span class="tex-math">E</span> 是 <span class="tex-math">\nu</span>-null 的，当且仅当 <span class="tex-math">|\nu|(E) = 0</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">(X, \mathcal{M}), (Y, \mathcal{N})</span> 是两个可测空间，<span class="tex-math">\mu</span> 是 <span class="tex-math">(X, \mathcal{M})</span> 上的有限符号测度，<span class="tex-math">F : (X, \mathcal{M}) \to (Y, \mathcal{N})</span> 是可测映射。定义 <span class="tex-math tex-display">(F_*\mu)(B) = \mu(F^{-1}(B)), \quad \forall B \in \mathcal{N}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">F_*\mu</span> 是 <span class="tex-math">(Y, \mathcal{N})</span> 上的有限符号测度；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">f : Y \to \mathbb{R}</span> 上可测函数，且有 <span class="tex-math">f \circ F</span> 可积。证明： <span class="tex-math tex-display">\int f \,\mathrm{d}F_*\mu = \int f \circ F \,\mathrm{d}\mu.</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">1 \le p \le r \le \infty</span>，证明：<span class="tex-math">L^p + L^r</span> 在赋予如下范数时是 Banach 空间。 <span class="tex-math tex-display">\|f\| := \inf\{\|g\|_{L^p} + \|h\|_{L^r} \mid f = g + h,\; g \in L^p,\; h \in L^r\}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">p &lt; q &lt; r</span>，证明：嵌入映射 <span class="tex-math">L^q \hookrightarrow L^p + L^r</span> 是连续的。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">\mu, \nu</span> 是可测空间 <span class="tex-math">(X, \mathcal{M})</span> 上的有限正测度，<span class="tex-math">\lambda = \mu + \nu</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：存在 <span class="tex-math">g \in L^2(\lambda)</span>，使得对任意 <span class="tex-math">f \in L^2(\lambda)</span> 都有下式成立： <span class="tex-math tex-display">\int f \,\mathrm{d}\nu = \int fg \,\mathrm{d}\lambda.</span> 由此可得对任意 <span class="tex-math">f \in L^2(\lambda)</span> 成立下式： <span class="tex-math tex-display">\int f(1-g) \,\mathrm{d}\nu = \int fg \,\mathrm{d}\mu;</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：<span class="tex-math">0 \le g \le 1</span>，a.e.；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>令 <span class="tex-math">A = \{x \mid g(x) &lt; 1\}</span>，<span class="tex-math">B = \{x \mid g(x) = 1\}</span>。设 <span class="tex-math">\nu_a(E) := \nu(A \cap E)</span>，<span class="tex-math">\nu_s(E) := \nu(B \cap E)</span>。证明：<span class="tex-math">\nu_a \ll \mu</span>，<span class="tex-math">\nu_s \perp \mu</span>。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">1 &lt; p, q, r &lt; \infty</span> 满足 <span class="tex-math">1/p + 1/q = (1/r) + 1</span>，求证： <span class="tex-math tex-display">\|f * g\|_{L^r} \lesssim_{p,q} \|f\|_{L^p} \|g\|_{L^{q,\infty}}.</span></p>
</dd>
</dl>
</div>
