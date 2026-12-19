---
title: "2019 年春季学期复分析（H）期中试卷"
---

# 2019 年春季学期复分析（H）期中试卷

<div class="exam-links">

[下载 PDF（46 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/complex-analysis/pdf/2019-spring-midterm-h.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-analysis/latex/2019-spring-midterm-h/2019-spring-midterm-h.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(10 points) Recall by definition we have <span class="tex-math tex-display">\begin{align*}
\mathrm{d}z &amp;= \mathrm{d}x + \mathrm{i}\mathrm{d}y \\
\mathrm{d}\bar{z} &amp;= \mathrm{d}x - \mathrm{i}\mathrm{d}y
\end{align*}</span> Given a smooth function <span class="tex-math">f(x, y)</span> in two variables, we now define <span class="tex-math tex-display">\begin{align*}
\partial f &amp;= \frac{\mathrm{d}f}{\mathrm{d}z}\mathrm{d}z &amp;
\partial(f\mathrm{d}z + g\mathrm{d}\bar{z}) &amp;= \frac{\mathrm{d}g}{\mathrm{d}z}\mathrm{d}z \wedge \mathrm{d}\bar{z} \\
\bar{\partial} f &amp;= \frac{\mathrm{d}f}{\mathrm{d}\bar{z}}\mathrm{d}\bar{z} &amp;
\bar{\partial}(f\mathrm{d}z + g\mathrm{d}\bar{z}) &amp;= \frac{\mathrm{d}g}{\mathrm{d}\bar{z}}\mathrm{d}\bar{z} \wedge \mathrm{d}z
\end{align*}</span> <span class="exam-errata">（勘误：末式分子中的 <span class="tex-math">g</span> 应为 <span class="tex-math">f</span>（即 <span class="tex-math">\frac{\partial f}{\partial \bar{z}}\mathrm{d}\bar{z}\wedge\mathrm{d}z</span>））</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Prove: <span class="tex-math tex-display">\begin{align*}
\mathrm{d}f &amp;= \partial f + \bar{\partial} f \\
\Delta f\mathrm{d}z \wedge \mathrm{d}\bar{z} &amp;= 4\partial\bar{\partial} f = -4\bar{\partial}\partial f
\end{align*}</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Write <span class="tex-math">\dfrac{\partial}{\partial z}</span>, <span class="tex-math">\dfrac{\partial}{\partial\bar{z}}</span> and the Laplace operator <span class="tex-math">\Delta</span> in polar coordinates.</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(20 pionts) Compute the following integrals</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{|z|=1} \frac{\cos^3(z)}{z^3}\,\mathrm{d}z</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{0}^{\infty} \frac{x^{\frac{1}{3}}}{1+x^2}\,\mathrm{d}x</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(15 pionts) Count the number of zeros of the function <span class="tex-math">z^7 + z^5 + 9z^4 + 8z^3 + 7z + 8</span> in the right half plane.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(10 pionts) Prove the Liouville’s theorem for harmonic functions: If <span class="tex-math">u</span> is a bounded harmonic function on <span class="tex-math">\mathbb{C}</span>, then <span class="tex-math">u</span> is a constant.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(15 pionts) Prove the following statements:</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>If <span class="tex-math">u</span> is a harmonic function, <span class="tex-math">f</span> is a holomorphic, then <span class="tex-math">u \circ f</span> is still harmonic.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>If <span class="tex-math">u</span> is a positive harmonic function on <span class="tex-math">\mathbb{R}^2 - \{0\}</span>, then <span class="tex-math">u</span> is a constant.</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>(20 pionts) Let <span class="tex-math">f</span> be an entire function and let <span class="tex-math">a, b &gt; 0</span> be positive constants.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>If <span class="tex-math">|f(z)| \leq a\sqrt{|z|} + b</span> for all <span class="tex-math">z</span>, prove that <span class="tex-math">f</span> is a constant.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>What can we say about <span class="tex-math">f</span> if <span class="tex-math tex-display">|f(z)| \leq a|z|^{\frac{n}{2}} + b,\quad n \in \mathbb{N}</span> for all <span class="tex-math">z</span>?</p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>(10 pionts) Prove that, if a holomorphic function <span class="tex-math">f</span> over the unit disc <span class="tex-math">\mathbb{D}</span> can be continuously extended to an arc <span class="tex-math">\gamma \subset \{z \mid |z| = 1\}</span> of positive length and takes value <span class="tex-math">0</span> on this arc <span class="tex-math">\gamma</span>, then <span class="tex-math">f \equiv 0</span>.</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>(20 pionts) Let, for <span class="tex-math">R &gt; 1</span>, <span class="tex-math tex-display">A = \{z \in \mathbb{C}\mid 1 &lt; |z| &lt; R\}</span> Find the automorphism group <span class="tex-math">\operatorname{Aut}(A)</span> of <span class="tex-math">A</span> by the following steps:</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Assume <span class="tex-math">\phi \in \operatorname{Aut}(A)</span>. If a sequence <span class="tex-math">\{w_j\}</span> in <span class="tex-math">A</span> converges to the boundary, then so does the sequence <span class="tex-math">\{\phi(w_j)\}</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Moreover, if <span class="tex-math">|w_j| \to 1</span>, then either for all such sequences, <span class="tex-math">|\phi(w_j)| \to 1</span> or <span class="tex-math">|\phi(w_j)| \to R</span>. And in the second case, if <span class="tex-math">|w_j| \to R</span>, then <span class="tex-math">|\phi(w_j)| \to 1</span> (Similar for the first case).</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>Find out the automorphism group finally.</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>True or false: If we assume, <span class="tex-math tex-display">\begin{align*}
A_1 &amp;= \{z \in \mathbb{C}\mid R_1 &lt; |z| &lt; R_2\} \\
A_2 &amp;= \{z \in \mathbb{C}\mid S_1 &lt; |z| &lt; S_2\}
\end{align*}</span> then <span class="tex-math">A_1</span> is conformally equivalent to <span class="tex-math">A_2</span> iff <span class="tex-math">\dfrac{R_2}{R_1} = \dfrac{S_2}{S_1}</span>. Tell me your answer and explain why (do not require details).</p>
</dd>
</dl>
</dd>
</dl>
</div>
