---
title: "2026 年春季学期实分析期末试卷"
---

# 2026 年春季学期实分析期末试卷

<div class="exam-links">

**试题** / [答案](/math/real-analysis/2026-spring-final-answers) / [试题+答案](/math/real-analysis/2026-spring-final-with-answers) · [下载 PDF（53 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/real-analysis/pdf/2026-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/real-analysis/latex/2026-spring-final/2026-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>说明：</strong>1. 证明过程要求严密详细。除重要定理和性质外，不得直接使用例题或者作业题。2. 除非特别说明，可测均为欧式空间（原文如此）中的 Lebesgue 可测，可积均为 Lebesgue 可积。</p>
</div>

## 一、（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1).</span></dt>
<dd>
<p>给出 <span class="tex-math">G_\delta, F_\sigma</span> 集的定义；</p>
</dd>
<dt><span>(2).</span></dt>
<dd>
<p>利用上述定义证明欧式空间（原文如此）中的闭集是 <span class="tex-math">G_\delta</span> 集；</p>
</dd>
<dt><span>(3).</span></dt>
<dd>
<p>求证：<span class="tex-math">E</span> 可测当且仅当存在 <span class="tex-math">F_\sigma</span> 集 <span class="tex-math">F \subset E</span> 使得 <span class="tex-math">m_*(E \setminus F) = 0</span>。</p>
</dd>
</dl>
</div>

## 二、（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1).</span></dt>
<dd>
<p>给出可测集 <span class="tex-math">E</span> 上一列可测函数几乎处处收敛和依测度收敛的定义；</p>
</dd>
<dt><span>(2).</span></dt>
<dd>
<p>举例并说明理由：存在可测函数列几乎处处收敛但不依测度收敛；</p>
</dd>
<dt><span>(3).</span></dt>
<dd>
<p>求证：若 <span class="tex-math">\{f_n\}_{n=1}^\infty</span> 在 <span class="tex-math">\mathbb{R}</span> 上依测度收敛于 <span class="tex-math">f</span>，且 <span class="tex-math">f_n \ge 0,\, a.e.</span>，则 <span class="tex-math">f \ge 0,\, a.e.</span></p>
</dd>
</dl>
</div>

## 三、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">E \subset \mathbb{R}</span> 可测，且 <span class="tex-math">m(E) &gt; 0</span>。求证：存在 <span class="tex-math">x_0 \in E</span> 使得 <span class="tex-math tex-display">\lim_{r \to 0^+} \frac{m\bigl(E \cap (x_0 - r, x_0 + r)\bigr)}{2r} = 1.</span></p>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f</span> 是可测集 <span class="tex-math">E \subset \mathbb{R}^d</span> 上的可测函数，且 <span class="tex-math">f \ge 0</span> 且 <span class="tex-math">\int_E f\,\mathrm{d}x &lt; \infty</span>。求证：对任意 <span class="tex-math">\epsilon &gt; 0</span>，存在可测集 <span class="tex-math">A \subset E</span>，满足 <span class="tex-math">m(A) &lt; \infty</span> 且 <span class="tex-math tex-display">\int_A f \ge \int_E f - \epsilon.</span></p>
</div>

## 五、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f \in L^1(\mathbb{R})</span> 满足 <span class="tex-math tex-display">\limsup_{h \to 0} \int_{\mathbb{R}} \left|\frac{f(x+h) - f(x)}{h}\right|\,\mathrm{d}x = 0.</span> 求证：<span class="tex-math">f</span> 在 <span class="tex-math">\mathbb{R}</span> 上几乎处处为零。</p>
</div>

## 六、（15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1).</span></dt>
<dd>
<p>给出区间 <span class="tex-math">[a, b]</span> 上绝对连续函数的定义。</p>
</dd>
<dt><span>(2).</span></dt>
<dd>
<p>若 <span class="tex-math">f</span> 是 <span class="tex-math">[a, b]</span> 上的连续实值有界变差函数，且 <span class="tex-math tex-display">\int_a^b f'(x)\,\mathrm{d}x = f(b) - f(a).</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">f</span> 在 <span class="tex-math">[a, b]</span> 上是否绝对连续？请给出证明或举出反例并说明理由。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>若另外假设 <span class="tex-math">f</span> 在 <span class="tex-math">[a, b]</span> 上单调递增，求证 <span class="tex-math">f</span> 绝对连续。</p>
</dd>
</dl>
</dd>
</dl>
</div>

## 七、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{f_n\}_{n=1}^\infty,\, f</span> 为 <span class="tex-math">\mathbb{R}</span> 上可测函数，若 <span class="tex-math">f_n \to f,\, a.e.</span>，且 <span class="tex-math tex-display">\int_{\mathbb{R}} |x||f_n(x)|\,\mathrm{d}x \le 100, \qquad \int_{\mathbb{R}} |f_n(x)|^2\,\mathrm{d}x \le 100, \qquad \forall n \in \mathbb{N}.</span> 求证：</p>
<dl class="exam-list">
<dt><span>(1).</span></dt>
<dd>
<p>对任意 <span class="tex-math">n \in \mathbb{N}</span>，<span class="tex-math">f_n</span> 在 <span class="tex-math">\mathbb{R}</span> 上可积；</p>
</dd>
<dt><span>(2).</span></dt>
<dd>
<p><span class="tex-math">f</span> 在 <span class="tex-math">\mathbb{R}</span> 上可积；</p>
</dd>
<dt><span>(3).</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n \to +\infty} \int_{\mathbb{R}} |f_n - f|\,\mathrm{d}x = 0</span>。</p>
</dd>
</dl>
</div>
