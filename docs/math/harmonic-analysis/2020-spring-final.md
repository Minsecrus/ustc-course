---
title: "2020 年春季学期调和分析期末试卷"
---

# 2020 年春季学期调和分析期末试卷

<div class="exam-links">

[下载 PDF（54 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/harmonic-analysis/pdf/2020-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/harmonic-analysis/latex/2020-spring-final/2020-spring-final.tex)

</div>

## I: Riemann-Lebesgue Lemma

<div class="exam-body" v-pre>
<p>Let <span class="tex-math">f</span> be a function on the circle <span class="tex-math">\mathbb{T} = \mathbb{R}/\mathbb{Z}</span>. For <span class="tex-math">f \in L^1(\mathbb{T})</span>, and an integer <span class="tex-math">k</span>, define its <span class="tex-math">k</span>-th Fourier coefficient by <span class="tex-math tex-display">c_k(f) = \int_{\mathbb{T}} f(x) \mathrm{e}^{-2\pi \mathrm{i}k x} \,\mathrm{d}x.</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>Show that if <span class="tex-math">g \in L^1(\mathbb{T})</span>, then <span class="tex-math tex-display">c_k(g) \to 0</span> as <span class="tex-math">|k| \to \infty</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>If in addition <span class="tex-math">g \in C^N(\mathbb{T})</span> for some positive integer <span class="tex-math">N</span>, then <span class="tex-math tex-display">c_k(g) = \mathbf{o}\!\left(\frac{1}{|k|^N}\right).</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>Identify <span class="tex-math">\mathbb{T}</span> with the interval <span class="tex-math">(0,1]</span>, and let <span class="tex-math">g(x) = |x| - \frac{1}{2}</span> for <span class="tex-math">x \in (0,1]</span>. Give the exact decay of <span class="tex-math">c_k(g)</span> as <span class="tex-math">|k| \to \infty</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>Show that the restriction of the meromorphic function <span class="tex-math">\frac{1}{1-z/2} + \frac{1}{1-1/(2z)}</span> onto the circle has its Fourier coefficients decay exponentially.</p>
</dd>
</dl>
</div>

## II: Approximation of the identity

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>Give the definition of an approximation of the identity.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>Write out the expression of the Dirichlet kernel on the real line <span class="tex-math">\mathbb{R}</span>. Show that we can not form an approximation of the identity from the Dirichlet kernel.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>Express the Fejer kernel <span class="tex-math">F</span> in terms of the Dirichlet kernel. Demonstrate that we can form an approximation of the identity from the Fejer kernel, denoted by <span class="tex-math">\{F_R(x)\}_{R&gt;0}</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>Show that for <span class="tex-math">f \in L^p(\mathbb{R})</span> for some <span class="tex-math">p \in [1, \infty)</span>, we have <span class="tex-math tex-display">\lim_{R \to \infty} \|F_R * f - f\|_{L^p(\mathbb{R})} = 0.</span></p>
</dd>
</dl>
</div>

## III: Calderon-Zygmund theorem

<div class="exam-body" v-pre>
<p>Let <span class="tex-math">K</span> be a tempered distribution in <span class="tex-math">\mathbb{R}^n</span> which coincides with a locally integrable function on <span class="tex-math">\mathbb{R}^n</span> away from the origin, and is such that <span class="tex-math tex-display">|\hat{K}(\xi)| \le A, \tag{1}</span> <span class="tex-math tex-display">\int_{|x| &gt; 2|y|} |K(x-y) - K(x)| \,\mathrm{d}x \le B, \quad y \in \mathbb{R}^n. \tag{2}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>Show that <span class="tex-math tex-display">\|K * f\|_{L^p(\mathbb{R}^n)} \le C_p \|f\|_{L^p(\mathbb{R}^n)}, \quad 1 &lt; p &lt; \infty, \tag{3}</span> and <span class="tex-math tex-display">|\{x \in \mathbb{R}^n : |K * f|(x) &gt; \lambda\}| \le \frac{c}{\lambda} \|f\|_{L^1(\mathbb{R}^n)} \tag{4}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>Recall that for <span class="tex-math">j \in \{1, 2, \dots, n\}</span>, the Riesz transform is defined by <span class="tex-math tex-display">R_j f(x) = c_n \,\mathrm{p.v.} \int_{\mathbb{R}^n} \frac{y_j}{|y|^{n+1}} f(x-y) \,\mathrm{d}y \tag{5}</span> for some positive constant <span class="tex-math">c_n &gt; 0</span>. Using Caderon-Zygmund theorem（原文如此）, indicate (do not need to prove) that <span class="tex-math">R_j</span> is a bounded operator acting on <span class="tex-math">L^p(\mathbb{R}^n), 1 &lt; p &lt; \infty</span>.</p>
</dd>
</dl>
</div>

## IV: Hormander Multiplier theorem

<div class="exam-body" v-pre>
<p>Let’s work on the space <span class="tex-math">\mathbb{R}^n</span> for some integer <span class="tex-math">n \ge 2</span>.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>Give the definition of a multiplier on <span class="tex-math">L^p(\mathbb{R}^n)</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>Give the definition of <span class="tex-math">L^2(\mathbb{R}^n)</span>-based inhomogeneous Sobolev space <span class="tex-math">H^s(\mathbb{R}^n)</span> of regularity <span class="tex-math">s</span>. And show that if <span class="tex-math">m \in H^s(\mathbb{R}^n)</span> for some <span class="tex-math">s &gt; \frac{n}{2}</span>, then <span class="tex-math">m</span> is a multiplier on <span class="tex-math">L^p(\mathbb{R}^n)</span>, <span class="tex-math">1 \le p \le \infty</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>State Hormander multiplier theorem (NO need to prove it).</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>Using Hormander multiplier theorem, show that both of the functions</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">m(\xi) = |\xi|^{\mathrm{i}t}, \xi \in \mathbb{R}^n, t \in \mathbb{R}\setminus \{0\}</span>;</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">m</span>: a function that is homogeneous of degree <span class="tex-math">0</span> and is of class <span class="tex-math">C^k(\mathbb{S}^{n-1})</span> for some integer <span class="tex-math">k &gt; \frac{n}{2}</span>;</p>
</dd>
</dl>
<p>define multipliers on <span class="tex-math">L^p(\mathbb{R}^n)</span>, <span class="tex-math">1 &lt; p &lt; \infty</span>.</p>
</dd>
</dl>
<h2 class="unnumbered" id="v-principle-of-stationary-phase-when-n1">V: Principle of Stationary phase when <span class="tex-math">n=1</span></h2>
<p>Consider <span class="tex-math tex-display">I(\lambda) = \int_{-\infty}^{\infty} \mathrm{e}^{\mathrm{i}\lambda\phi(x)} \psi(x) \,\mathrm{d}x \tag{6}</span> where <span class="tex-math">\psi</span> is a smooth function of compact support and <span class="tex-math">x = 0</span> is the only critical point of <span class="tex-math">\phi</span> in the support of <span class="tex-math">\psi</span>, with <span class="tex-math">\phi''(0) \neq 0</span>. Show that for every integer <span class="tex-math">N &gt; 0</span>, <span class="tex-math tex-display">I(\lambda) = \frac{\mathrm{e}^{\mathrm{i}\lambda\phi(0)}}{\lambda^{1/2}} \left(a_0 + a_1 \lambda^{-1} + \cdots + a_N \lambda^{-N}\right) + \mathbf{O}(\lambda^{-N-1}) \tag{7}</span> as <span class="tex-math">\lambda \to \infty</span>, where <span class="tex-math">a_k</span> are constants determined by values of <span class="tex-math">\phi</span> and its derivatives at <span class="tex-math">0</span>.</p>
</div>
