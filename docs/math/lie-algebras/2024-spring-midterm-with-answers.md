---
title: "2024 年春季学期李代数期中试卷及参考解答"
---

# 2024 年春季学期李代数期中试卷及参考解答

<div class="exam-links">

[试题](/math/lie-algebras/2024-spring-midterm) / [答案](/math/lie-algebras/2024-spring-midterm-answers) / **试题+答案** · [下载 PDF（34 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/lie-algebras/pdf/2024-spring-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/lie-algebras/latex/2024-spring-midterm/2024-spring-midterm.tex)

</div>

## 1. (20 points)

<div class="exam-body" v-pre>
<p>Consider the following 3-dimensional Lie algebra <span class="tex-math">L = \mathbb{R}x \oplus \mathbb{R}y \oplus \mathbb{R}z</span> defined by: <span class="tex-math tex-display">[x, y] = 2x + 2y, \quad [y, z] = 2y + 2z, \quad [z, x] = 2z + 2x.</span></p>
<dl class="exam-list">
<dt><span>(1.1)</span></dt>
<dd>
<p>(10 points) Verify <span class="tex-math">L</span> is a Lie algebra.</p>
</dd>
<dt><span>(1.2)</span></dt>
<dd>
<p>(10 points) Is <span class="tex-math">L</span> isomorphic to <span class="tex-math">\mathfrak{sl}_2(\mathbb{R})</span> as Lie algebras?</p>
<p><strong>【解答】</strong> Equitable basis of <span class="tex-math">\mathfrak{sl}_2(\mathbb{F})</span>, <a href="https://arxiv.org/pdf/0810.2066" class="uri">https://arxiv.org/pdf/0810.2066</a>.</p>
</dd>
</dl>
</div>

## 2. (15 points)

<div class="exam-body" v-pre>
<p>Determine all <span class="tex-math">\operatorname{ad}</span>-nilpotent elements in <span class="tex-math">\mathfrak{sl}_2(\mathbb{C})</span>.</p>
</div>

## 3. (25 points)

<div class="exam-body" v-pre>
<p>Let <span class="tex-math">V</span> be an <span class="tex-math">L</span>-module. Let <span class="tex-math">\omega : V \times V \to \mathbb{C}</span> be a non-degenerate bilinear form. Define a vector space homomorphism as follows. <span class="tex-math tex-display">T_\omega : V \to V^* : v \mapsto \omega(v, \cdot)</span></p>
<dl class="exam-list">
<dt><span>(3.1)</span></dt>
<dd>
<p>Prove: <span class="tex-math">T_\omega</span> is isomorphic.</p>
</dd>
<dt><span>(3.2)</span></dt>
<dd>
<p>Prove: <span class="tex-math">V</span> is an irreducible <span class="tex-math">L</span>-module implies <span class="tex-math">V^*</span> is an irreducible <span class="tex-math">L</span>-module.</p>
</dd>
<dt><span>(3.3)</span></dt>
<dd>
<p>Suppose <span class="tex-math">\omega(l.x, y) + \omega(x, l.y) = 0</span> for any <span class="tex-math">l \in L</span> and <span class="tex-math">x, y \in V</span>. Prove that <span class="tex-math">T_\omega</span> is an <span class="tex-math">L</span>-module isomorphism.</p>
</dd>
</dl>
</div>

## 4. (40 points)

<div class="exam-body" v-pre>
<p>Suppose <span class="tex-math">\mathfrak{g}</span> is a finite dimensional Lie algebra over <span class="tex-math">\mathbb{C}</span>. View <span class="tex-math">\mathfrak{g}</span> as a <span class="tex-math">\mathbb{C}</span>-vector space and equip <span class="tex-math">\mathbb{C}</span>-vector space <span class="tex-math">\mathfrak{g} \otimes_\mathbb{C}\mathbb{C}[x]</span> with a bracket operation: <span class="tex-math tex-display">[g_1 \otimes_\mathbb{C}f_1(x),\, g_2 \otimes_\mathbb{C}f_2(x)] = [g_1, g_2] \otimes_\mathbb{C}f_1(x) f_2(x).</span></p>
<dl class="exam-list">
<dt><span>(4.1)</span></dt>
<dd>
<p>(10 points) Verify <span class="tex-math">L(\mathfrak{g}) = (\mathfrak{g} \otimes_\mathbb{C}\mathbb{C}[x], [\cdot, \cdot])</span> is a Lie algebra.</p>
</dd>
<dt><span>(4.2)</span></dt>
<dd>
<p>(10 points) Prove: <span class="tex-math">\phi_a : L(\mathfrak{g}) \to \mathfrak{g} : g \otimes_\mathbb{C}f(x) \mapsto f(a)g</span> is a Lie algebra homomorphism.</p>
</dd>
<dt><span>(4.3)</span></dt>
<dd>
<p>(10 points) Give a concrete automorphism of <span class="tex-math">L(\mathfrak{sl}_2(\mathbb{C}))</span> that isn’t an inner automorphism.</p>
</dd>
<dt><span>(4.4)</span></dt>
<dd>
<p>(10 points) Determine all Lie algebra homomorphisms <span class="tex-math">L(\mathfrak{sl}_2(\mathbb{C})) \to \mathfrak{sl}_2(\mathbb{C})</span>.</p>
</dd>
<dt><span>(4.5)</span></dt>
<dd>
<p>Determine all irreducible <span class="tex-math">L(\mathfrak{sl}_2(\mathbb{C}))</span>-modules.</p>
<p><strong>【解答】</strong> For a simple finite dimensional Lie algebra over <span class="tex-math">\mathbb{C}</span> denoted as <span class="tex-math">\mathfrak{g}</span>, we have the following bijection: <span class="tex-math tex-display">\begin{aligned}
\{\text{simple } L(\mathfrak{g})\text{-module } V\}
&amp;\longleftrightarrow \{\text{a simple } \mathfrak{g}\text{-module } V \text{ and a scalar} \\
&amp;\qquad\quad \text{endomorphism } \lambda_a : V \to V : v \mapsto av\}
\end{aligned}</span> <a href="https://math.stackexchange.com/questions/4808441/simple-modules-of-mathcalg-otimes-mathbbcx-for-a-lie-algebra-mathcal" class="uri">https://math.stackexchange.com/questions/4808441/simple-modules-of-mathcalg-otimes-mathbbcx-for-a-lie-algebra-mathcal</a></p>
</dd>
</dl>
</div>
