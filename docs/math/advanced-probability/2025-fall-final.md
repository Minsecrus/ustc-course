---
title: "2025 年秋季学期高等概率论期末试卷"
---

# 2025 年秋季学期高等概率论期末试卷

<div class="exam-links">

[下载 PDF（60 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/advanced-probability/pdf/2025-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/advanced-probability/latex/2025-fall-final/2025-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：满分 120 分：其中第 1、2、4、5 题 20 分，第 3 题 15 分，第 6 题 25 分。超出 100 分的成绩按 100 分计算。）</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">\{X_n\}</span> 是一个一致可积的随机变量序列。记 <span class="tex-math">S_n = \sum_{k=1}^n X_k</span>。证明：序列 <span class="tex-math">\left\{\frac{S_n}{n}\right\}</span> 一致可积。（20分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\{X_n\}</span> 和 <span class="tex-math">\{Y_n\}</span> 是两个随机变量序列。请证明：（20分）</p>
<dl class="exam-list">
<dt><span>i.</span></dt>
<dd>
<p>若 <span class="tex-math">\{X_n\}</span> 和 <span class="tex-math">\{Y_n\}</span> 都是胎紧的，则序列 <span class="tex-math">\{X_n + Y_n\}</span> 也是胎紧的；</p>
</dd>
<dt><span>ii.</span></dt>
<dd>
<p>若 <span class="tex-math">X_n \xrightarrow{w} X</span>，<span class="tex-math">Y_n \xrightarrow{w} Y</span>，且对于任意 <span class="tex-math">n</span>，<span class="tex-math">X_n</span> 与 <span class="tex-math">Y_n</span> 相互独立，<span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 相互独立，则 <span class="tex-math">X_n + Y_n \xrightarrow{w} X + Y</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">\mu</span> 是实数轴 <span class="tex-math">\mathbb{R}</span> 上的一个概率测度，且满足 <span class="tex-math">\mu([-1, 1]) &gt; 0</span>。定义测度序列 <span class="tex-math">\mu_n</span> 为：（15分） <span class="tex-math tex-display">\mu_n(A) = \frac{\mu(A \cap [-n, n])}{\mu([-n, n])}</span> 请证明：对于任意有界连续函数 <span class="tex-math">f \in C_b(\mathbb{R})</span>，都有： <span class="tex-math tex-display">\lim_{n \to \infty} \int_{\mathbb{R}} f \,\mathrm{d}\mu_n = \int_{\mathbb{R}} f \,\mathrm{d}\mu</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">\mu_n</span> 是 <span class="tex-math">\mathbb{R}</span> 上的概率测度序列，<span class="tex-math">\mu</span> 是 <span class="tex-math">\mathbb{R}</span> 上的有限测度。记 <span class="tex-math">F_n</span> 为 <span class="tex-math">\mu_n</span> 的分布函数，且 <span class="tex-math">F(x) = \mu((-\infty, x])</span>。假设对于 <span class="tex-math">F</span> 的任意连续点 <span class="tex-math">x</span>，都有 <span class="tex-math">\lim_{n \to \infty} F_n(x) = F(x)</span>。请证明：对于 <span class="tex-math">f \in C_0(\mathbb{R})</span>，都有：（20分） <span class="tex-math tex-display">\lim_{n \to \infty} \int_{\mathbb{R}} f \,\mathrm{d}\mu_n = \int_{\mathbb{R}} f \,\mathrm{d}\mu</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">\{\varphi_n(t)\}_{n \ge 1}</span> 是一列特征函数，<span class="tex-math">\{a_n\}_{n \ge 1}</span> 是一个非负数列，且满足 <span class="tex-math">\sum_{n=1}^{\infty} a_n = 1</span>。请证明：函数 <span class="tex-math">\varphi(t) = \sum_{n=1}^{\infty} a_n \varphi_n(t)</span> 也是一个特征函数。（20分）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">\{X_n\}</span> 是独立同分布（i.i.d.）的随机变量序列，<span class="tex-math">X_1</span> 可积且 <span class="tex-math">E[X_1] = 0</span>。假设对于任意 <span class="tex-math">a &gt; 0</span> 都有 <span class="tex-math">E[\mathrm{e}^{aX_1}] = \infty</span>。请证明：（25分）</p>
<dl class="exam-list">
<dt><span>i.</span></dt>
<dd>
<p>对于任意 <span class="tex-math">a &gt; 0</span>，有 <span class="tex-math tex-display">\lim_{n \to \infty} \frac{1}{n} \log P(X_1 \ge na) = 0</span> <span class="exam-errata">（勘误：一般情形下极限未必存在，正确结论应为 <span class="tex-math">\limsup_{n \to \infty} \frac{1}{n} \log P(X_1 \ge na) = 0</span>（对含足够大间隙的离散尾分布可存在 <span class="tex-math">\liminf &lt; 0</span>））</span></p>
</dd>
<dt><span>ii.</span></dt>
<dd>
<p>利用 i. 的结论或其它方法证明，对于任意 <span class="tex-math">a &gt; 0</span>，有 <span class="tex-math tex-display">\lim_{n \to \infty} \frac{1}{n} \log P\left(\frac{S_n}{n} \ge a\right) = 0</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
