---
title: "2020 年秋季学期高等概率论期末试卷"
---

# 2020 年秋季学期高等概率论期末试卷

<div class="exam-links">

**试题** / [答案](/math/advanced-probability/2020-fall-final-answers) / [试题+答案](/math/advanced-probability/2020-fall-final-with-answers) · [下载 PDF（30 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/advanced-probability/pdf/2020-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/advanced-probability/latex/2020-fall-final/2020-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(10 points) Let <span class="tex-math">\mathcal{F}_1, \mathcal{F}_2, \ldots</span> be independent <span class="tex-math">\sigma</span>-fields and for any <span class="tex-math">n \ge 0</span> define <span class="tex-math">\mathcal{T}_n = \sigma\{\mathcal{F}_{n+1}, \mathcal{F}_{n+2}, \ldots\}</span>. Prove that the tail <span class="tex-math">\sigma</span>-field <span class="tex-math">\mathcal{T} = \bigcap_{n \ge 0} \mathcal{T}_n</span> is <span class="tex-math">P</span>-trivial, that is, for any set <span class="tex-math">A \in \mathcal{T}</span>, <span class="tex-math">P(A) = 0</span> or <span class="tex-math">1</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(10 points) Let <span class="tex-math">X_1, X_2, \ldots</span> be independent random variables with <span class="tex-math">P(X_n = 1) = p_n</span> and <span class="tex-math">P(X_n = 0) = 1 - p_n</span>. First show that <span class="tex-math">X_n \xrightarrow{P} 0</span> if and only if <span class="tex-math">p_n \to 0</span>, then show that <span class="tex-math">X_n \to 0</span> a.s. if and only if <span class="tex-math">\sum_{n \ge 1} p_n &lt; \infty</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(15 points) For the two-dimensional random vectors <span class="tex-math">(X, Y)</span> and <span class="tex-math">(X_n, Y_n)</span> for any <span class="tex-math">n \ge 1</span>, first show that <span class="tex-math">(X_n, Y_n) \xrightarrow{d} (X, Y)</span> implies that <span class="tex-math">X_n \xrightarrow{d} X</span> and <span class="tex-math">Y_n \xrightarrow{d} Y</span>. Next assume that <span class="tex-math">X</span> and <span class="tex-math">Y</span> are independent, and <span class="tex-math">X_n</span> and <span class="tex-math">Y_n</span> are independent for any <span class="tex-math">n \ge 1</span>. Then show that <span class="tex-math">X_n \xrightarrow{d} X</span> and <span class="tex-math">Y_n \xrightarrow{d} Y</span> imply that <span class="tex-math">(X_n, Y_n) \xrightarrow{d} (X, Y)</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(20 points) Suppose that <span class="tex-math">X_n</span> has a normal distribution with mean <span class="tex-math">m_n \in (-\infty, \infty)</span> and variance <span class="tex-math">\sigma_n^2 \in [0, \infty)</span> for each <span class="tex-math">n \ge 1</span>, and <span class="tex-math">X_n \xrightarrow{d} X</span> for some random variable <span class="tex-math">X</span>. Prove that the limit <span class="tex-math">X</span> also has a normal distribution, with mean <span class="tex-math">m</span> and variance <span class="tex-math">\sigma^2</span>, where <span class="tex-math">m = \lim_{n \to \infty} m_n \in (-\infty, \infty)</span> and <span class="tex-math">\sigma^2 = \lim_{n \to \infty} \sigma_n^2 \in [0, \infty)</span>. (Note that the convergences of <span class="tex-math">m_n</span> and <span class="tex-math">\sigma_n^2</span> are not assumed.)</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(25 points) Suppose that <span class="tex-math">Y_n \ge 0</span> for any <span class="tex-math">n \ge 1</span>, and, <span class="tex-math">EY_n^{\alpha} \to 1</span> and <span class="tex-math">EY_n^{\beta} \to 1</span> as <span class="tex-math">n \to \infty</span> for some <span class="tex-math">0 &lt; \alpha &lt; \beta</span>. Show that <span class="tex-math">Y_n \xrightarrow{P} 1</span>. (Recall that the condition <span class="tex-math">\sup_{n \ge 1} E|Y_n|^p &lt; \infty</span> for some <span class="tex-math">p &gt; 1</span> implies that the sequence <span class="tex-math">(Y_n)_{n \ge 1}</span> is uniformly integrable. Also recall that for the sequence of nonnegative random variables <span class="tex-math">(Y_n)_{n \ge 1}</span>, <span class="tex-math">Y_n \xrightarrow{d} Y</span> for some random variable <span class="tex-math">Y</span> and the uniform integrability of <span class="tex-math">(Y_n)_{n \ge 1}</span> imply that <span class="tex-math">EY_n \to EY</span>.)</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>(20 points) Let <span class="tex-math">N^1 = (N_t^1)_{t \ge 0}</span> and <span class="tex-math">N^2 = (N_t^2)_{t \ge 0}</span> be two independent Poisson processes. Recall that for any <span class="tex-math">t &gt; 0</span>, <span class="tex-math">\Delta N_t^1 = N_t^1 - N_{t-}^1</span> is the jump size of the Poisson process <span class="tex-math">N^1</span> at time <span class="tex-math">t</span>, and similarly <span class="tex-math">\Delta N_t^2 = N_t^2 - N_{t-}^2</span> is the jump size of the Poisson process <span class="tex-math">N^2</span> at time <span class="tex-math">t</span>. Prove that <span class="tex-math tex-display">\sum_{t &gt; 0} \Delta N_t^1 \Delta N_t^2 = 0 \quad \text{a.s.;}</span> in other words, the two processes almost surely do not jump simultaneously.</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>(10 points) Let <span class="tex-math">X</span> and <span class="tex-math">Y</span> be two i.i.d. random variables in <span class="tex-math">L^1</span>. Show that a.s. <span class="tex-math tex-display">E[X \mid X + Y] = E[Y \mid X + Y] = \frac{1}{2}(X + Y).</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>(10 points) Let the nonnegative random variables <span class="tex-math">X_1, X_2, \ldots</span> in <span class="tex-math">L^1</span> and <span class="tex-math">\sigma</span>-fields <span class="tex-math">\mathcal{F}_1, \mathcal{F}_2, \ldots</span> be such that <span class="tex-math">E[X_n \mid \mathcal{F}_n] \xrightarrow{P} 0</span>. Show that <span class="tex-math">X_n \xrightarrow{P} 0</span>.</p>
</dd>
</dl>
</div>
