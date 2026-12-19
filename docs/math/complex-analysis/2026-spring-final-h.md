---
title: "2026 年春季学期复分析（H）期末试卷（英文班）"
---

# 2026 年春季学期复分析（H）期末试卷（英文班）

<div class="exam-links">

[下载 PDF（49 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/complex-analysis/pdf/2026-spring-final-h.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-analysis/latex/2026-spring-final-h/2026-spring-final-h.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>Recall the Fourier transform: <span class="tex-math tex-display">\hat{f}(\xi) = \int_{\mathbb{R}} f(x) e^{-2\pi i \xi x} \,\mathrm{d}x</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Calculate <span class="tex-math">\hat{f}_a(\xi)</span>, where <span class="tex-math">f_a(x) = \dfrac{1}{\cosh(\pi a x)}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Prove that: <span class="tex-math tex-display">\sum_{n=-\infty}^{\infty} \frac{1}{\cosh\!\left(\pi a \left(n + \frac{1}{2}\right)\right)} = \frac{1}{a} \sum_{n=-\infty}^{\infty} \frac{(-1)^n}{\cosh\!\left(\frac{\pi n}{a}\right)}</span></p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>Let <span class="tex-math">f</span> be an entire function satisfying <span class="tex-math">f(\Omega) \cap \Omega = \varnothing</span> for any open set <span class="tex-math">\Omega</span> with diameter <span class="tex-math">&lt; 1</span>. Prove that <span class="tex-math">f(z) = z + c</span>, where <span class="tex-math">c \in \mathbb{C}</span>, <span class="tex-math">|c| \ge 1</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Prove that whenever <span class="tex-math">\Re(s) &gt; 1</span> <span class="tex-math tex-display">M(s) := \zeta(s)\Gamma(s) = \int_0^\infty \frac{x^{s-1}}{e^x - 1} \,\mathrm{d}x</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>You are given that <span class="tex-math tex-display">\frac{1}{e^x - 1} = \frac{1}{x} - \frac{1}{2} + \frac{1}{12}x + h(x), \quad h(x) = \mathcal{O}(x^3) \text{ as } x \to 0.</span> Prove that <span class="tex-math">M(s)</span> can be analytically continued to <span class="tex-math">\Re(s) &gt; -3</span> via the following formula: <span class="tex-math tex-display">M(s) = \int_1^\infty \frac{x^{s-1}}{e^x - 1} \,\mathrm{d}x + \frac{1}{s - 1} - \frac{1}{2s} + \frac{1}{12(s + 1)} + \int_0^1 x^{s-1} h(x) \,\mathrm{d}x</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>Prove that: <span class="tex-math">\zeta(0) = -\dfrac{1}{2}</span>, <span class="tex-math">\zeta(-1) = -\dfrac{1}{12}</span>, <span class="tex-math">\zeta(-2) = 0</span>, and <span class="tex-math">\operatorname{Res}_{s=1} \zeta(s) = 1</span>.</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>Let <span class="tex-math">f</span> be an entire function satisfying:</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\exists C &gt; 0,\ 0 &lt; B &lt; \pi</span> such that <span class="tex-math">|f(x + iy)| \le C e^{B|y|}</span>,</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">f(n) = 0,\ \forall n \in \mathbb{Z}</span>,</p>
</dd>
</dl>
<p>Prove that <span class="tex-math">f \equiv 0</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Consider <span class="tex-math">q(z) = z + i\sqrt{z^2 - 1}</span><span class="exam-errata">（勘误：疑为 <span class="tex-math">z + i\sqrt{1 - z^2}</span>（以主支计））</span> defined on <span class="tex-math">\Omega = \mathbb{C} \setminus ((-\infty, -1) \cup (1, \infty))</span>. Prove that <span class="tex-math">q</span> conformally maps <span class="tex-math">\Omega</span> onto the upper half-plane <span class="tex-math">\mathbb{H}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Find a conformal mapping <span class="tex-math">\varphi : \Omega \to \mathbb{D}</span> such that <span class="tex-math">\varphi(0) = 0</span> and <span class="tex-math">\varphi'(0) &gt; 0</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>Let <span class="tex-math">\Omega \subset \mathbb{C}</span> be a domain. If a function <span class="tex-math">g(z, z_0)</span> is harmonic in <span class="tex-math">\Omega \setminus \{z_0\}</span>, vanishes identically on the boundary <span class="tex-math">\partial\Omega</span>, and satisfies that <span class="tex-math">g(z, z_0) + \ln|z - z_0|</span> can be harmonically extended near the pole <span class="tex-math">z_0</span>, then it is called the Green’s function on <span class="tex-math">\Omega</span> with pole at <span class="tex-math">z_0</span>. In particular, when <span class="tex-math">z_0 = 0</span>, if <span class="tex-math">\varphi : \Omega \to \mathbb{D}</span> is a conformal mapping satisfying <span class="tex-math">\varphi(0) = 0</span>, the Green’s function can be directly written as <span class="tex-math">g(z, 0) = -\ln|\varphi(z)|</span>. Find the Green’s function <span class="tex-math">g(z, 0)</span> at <span class="tex-math">z = 0</span> for the domain <span class="tex-math">\Omega</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>Investigating the boundary behavior, onto which arcs of <span class="tex-math">\partial\mathbb{D}</span> does <span class="tex-math">\varphi</span> map <span class="tex-math">(1, \infty)</span> and <span class="tex-math">(-\infty, -1)</span> respectively?</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>Let <span class="tex-math">\Lambda = \mathbb{Z} + \tau\mathbb{Z}</span>, where <span class="tex-math">\tau \in \mathbb{C}</span>, <span class="tex-math">\Im(\tau) &gt; 0</span>, and <span class="tex-math">P</span> be a fundamental parallelogram. Suppose <span class="tex-math">f</span> is an elliptic function with no zeros or poles on <span class="tex-math">\partial P</span>. Let <span class="tex-math">Q</span> be the set of zeros and poles of <span class="tex-math">f</span> inside <span class="tex-math">P</span>. For <span class="tex-math">q \in Q</span>, denote <span class="tex-math">\operatorname{ord}_f(q)</span> as the multiplicity of the zero or pole, which is positive for zeros and negative for poles.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Recalling that you can use the residue theorem on <span class="tex-math">\int_{\partial P}</span>, prove that: <span class="tex-math tex-display">\sum_{q \in Q} \operatorname{ord}_f(q) = 0, \qquad \sum_{q \in Q} q \operatorname{ord}_f(q) \in \Lambda</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Let <span class="tex-math">a, b, c, d</span> be four distinct points inside <span class="tex-math">P</span>. Suppose <span class="tex-math">f</span> has simple zeros at <span class="tex-math">a, b</span> and simple poles at <span class="tex-math">c, d</span>. Prove that <span class="tex-math">a + b - c - d \in \Lambda</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>Conversely, given <span class="tex-math">a + b - c - d \in \Lambda</span>, construct an elliptic function <span class="tex-math">f</span> that has simple zeros at <span class="tex-math">a, b</span> and simple poles at <span class="tex-math">c, d</span>.</p>
</dd>
</dl>
</dd>
</dl>
</div>
