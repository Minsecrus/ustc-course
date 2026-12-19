---
title: "2020 年春季学期代数几何期末试卷"
---

# 2020 年春季学期代数几何期末试卷

<div class="exam-links">

[下载 PDF（42 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/algebraic-geometry/pdf/2020-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/algebraic-geometry/latex/2020-spring-final/2020-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<p>In this exam, <span class="tex-math">K</span> denotes for a field with a nontrivial non-Archimedean absolute value <span class="tex-math">|\cdot| : K \to \mathbb{R}</span>. We always assume that <span class="tex-math">K</span> is complete with respect to the valuation. Let <span class="tex-math">\bar{K}</span> be an algebraic closure of <span class="tex-math">K</span> and <span class="tex-math">\hat{\bar{K}}</span> be its completion. Denote again by <span class="tex-math">|\cdot|</span> the unique extensions of the norm on <span class="tex-math">K</span> to <span class="tex-math">\bar{K}</span> and <span class="tex-math">\hat{\bar{K}}</span>. In this exam, we assume <span class="tex-math">\operatorname{Char}(K) = 0</span>. Try to answer the questions as many as you can.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>For an <span class="tex-math">f \in K[\zeta]</span>, denote <span class="tex-math">|f|</span> for its Gauss norm.</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>Let <span class="tex-math">f = \zeta^n + c_1 \zeta^{n-1} + \cdots + c_n</span> be a monic polynomial, and <span class="tex-math">\alpha \in \bar{K}</span> a root of <span class="tex-math">f</span>. Prove that <span class="tex-math tex-display">|\alpha| \le \sigma(f),</span> where <span class="tex-math">\sigma(f)</span> is the spectral value of <span class="tex-math">f</span>.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>Let <span class="tex-math">f, g \in K[\zeta]</span> be monic polynomials of the same degree <span class="tex-math">n \ge 1</span>. Let <span class="tex-math">\alpha</span> be a root of <span class="tex-math">f</span>. Prove the following inequality: <span class="tex-math tex-display">|g(\alpha)| \le |f - g| \cdot |f|^{n-1}.</span></p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>Let <span class="tex-math">f, g \in K[\zeta]</span> be monic polynomials of the same degree <span class="tex-math">n \ge 1</span>. Then for each root <span class="tex-math">\alpha</span> of <span class="tex-math">f</span>, there exists a root <span class="tex-math">\beta</span> of <span class="tex-math">g</span> such that <span class="tex-math tex-display">|\alpha - \beta| \le \sqrt[n]{|f - g|} \cdot |f|.</span></p>
</dd>
<dt><span>(iv)</span></dt>
<dd>
<p>For an <span class="tex-math">\alpha \in \bar{K}</span> whose minimal polynomial <span class="tex-math">f</span> is of degree <span class="tex-math">\ge 2</span>, we define <span class="tex-math">r(\alpha) = \min_\gamma |\alpha - \gamma|</span>, where <span class="tex-math">\gamma</span> runs over all roots <span class="tex-math">\ne \alpha</span> of <span class="tex-math">f</span>. Prove that for any <span class="tex-math">\beta \in \bar{K}</span> satisfying <span class="tex-math">|\beta - \alpha| &lt; r(\alpha)</span>, it holds that <span class="tex-math tex-display">\alpha \in K(\beta).</span></p>
</dd>
<dt><span>(v)</span></dt>
<dd>
<p>Consider an <span class="tex-math">\alpha \in \bar{K}</span> whose minimal polynomial <span class="tex-math">f</span> is of degree <span class="tex-math">n \ge 2</span>. Prove that for any monic <span class="tex-math">g \in K[\zeta]</span> of degree <span class="tex-math">n</span> satisfying <span class="tex-math">|f - g| &lt; (|f|^{-1} r(\alpha))^n</span>, there exists a root <span class="tex-math">\beta</span> of <span class="tex-math">g</span> such that <span class="tex-math tex-display">K(\beta) = K(\alpha).</span></p>
</dd>
<dt><span>(vi)</span></dt>
<dd>
<p>Let <span class="tex-math">f \in K[\zeta]</span> be an irreducible monic polynomial of degree <span class="tex-math">n \ge 2</span>. Prove that any monic polynomial <span class="tex-math">g \in K[\zeta]</span> of degree <span class="tex-math">n</span> which is sufficiently close to <span class="tex-math">f</span> is also irreducible.</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>Consider the Tate algebra of <span class="tex-math">n</span>-variables <span class="tex-math">T_n = K\langle \zeta_1, \cdots, \zeta_n \rangle</span>.</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>Let <span class="tex-math">g \in T_n</span>. Prove that <span class="tex-math">g</span> is a unit if and only if it is <span class="tex-math">\zeta_n</span>-distinguished of order zero.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>Let <span class="tex-math">g \in T_{n-1}[\zeta_n] \subset T_n</span>. Prove that <span class="tex-math">g</span> is prime in <span class="tex-math">T_{n-1}[\zeta_n]</span> if and only if it is prime in <span class="tex-math">T_n</span>.</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>Let <span class="tex-math">A, B</span> be two affinoid <span class="tex-math">K</span>-algebras.</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>Prove that if <span class="tex-math">f \in A</span> is non-nilpotent, then <span class="tex-math">|f|_{\mathrm{sup}}</span>, the sup-norm of <span class="tex-math">f</span>, is nonzero.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>Let <span class="tex-math">\phi : A \to B</span> be a morphism of affinoid <span class="tex-math">K</span>-algebras. Prove that <span class="tex-math">\phi</span> maps power-bounded (resp. topologically nilpotent) elements of <span class="tex-math">A</span> to power-bounded (resp. topologically nilpotent) elements of <span class="tex-math">B</span>.</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>Prove that there exist residue norms <span class="tex-math">|\cdot|_\alpha</span> on <span class="tex-math">A</span> and <span class="tex-math">|\cdot|_\beta</span> on <span class="tex-math">B</span> such that <span class="tex-math">\phi</span> is contractive, that is, <span class="tex-math tex-display">|\phi(x)|_\beta \le |x|_\alpha, \quad \forall x \in A.</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>Let <span class="tex-math">X = \operatorname{Sp}\hat{\bar{\mathbb{Q}}}_p\langle \zeta \rangle</span> be the associated affinoid <span class="tex-math">K</span>-space to the Tate algebra of one-variable. Answer the following questions and justify your answers.</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>Is any Zariski open subset of <span class="tex-math">X</span> canonical open?</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>Is any Zariski open subset of <span class="tex-math">X</span> an affinoid subdomain?</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>Is the intersection of finitely many affinoid subdomains an affinoid subdomain?</p>
</dd>
<dt><span>(iv)*</span></dt>
<dd>
<p>Is the union of finitely many affinoid subdomains an affinoid subdomain?</p>
</dd>
<dt><span>(v)</span></dt>
<dd>
<p>Is any Zariski open subset of <span class="tex-math">X</span> admissible open?</p>
</dd>
<dt><span>(vi)</span></dt>
<dd>
<p>Is any canonical open subset of <span class="tex-math">X</span> admissible open?</p>
</dd>
<dt><span>(vii)</span></dt>
<dd>
<p>Is any finite union of affinoid subdomains of <span class="tex-math">X</span> admissible open?</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>Let <span class="tex-math">X = \operatorname{Sp}A</span> be an affinoid <span class="tex-math">K</span>-space. Let <span class="tex-math">X(\frac{f}{g}) \subset X</span> be a rational domain, where <span class="tex-math">\frac{f}{g} = (\frac{f_1}{g}, \cdots, \frac{f_n}{g})</span>. Then there exists a Laurent domain <span class="tex-math">X' \subset X</span> such that <span class="tex-math">X(\frac{f}{g}) \subset X' \subset X</span> and <span class="tex-math">X(\frac{f}{g}) \subset X'</span> is a Weierstrass domain.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>Let <span class="tex-math">X</span> be a rigid <span class="tex-math">K</span>-space. We call <span class="tex-math">X</span> <em>connected</em> if there do not exist non-empty admissible open subsets <span class="tex-math">X_1, X_2 \subset X</span> such that <span class="tex-math">X_1 \cap X_2 = \emptyset</span> and <span class="tex-math">(X_1, X_2)</span> is an admissible covering of <span class="tex-math">X</span>.</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>Prove that an affinoid <span class="tex-math">K</span>-space <span class="tex-math">X</span> is connected if and only if <span class="tex-math">A</span> cannot be written as a non-trivial cartesian product of two <span class="tex-math">K</span>-algebras, that is, <span class="tex-math">A \not\cong A_1 \times A_2</span> where <span class="tex-math">A_i, i = 1, 2</span> are two <span class="tex-math">K</span>-algebras.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>Prove that <span class="tex-math">\operatorname{Sp}\hat{\bar{\mathbb{Q}}}_p\langle \zeta \rangle</span> is totally disconnected in canonical topology while connected as rigid <span class="tex-math">K</span>-space.</p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>Let <span class="tex-math">X = \mathbb{P}_K^{1,\mathrm{rig}}</span> be the rigid projective line over <span class="tex-math">K</span>.</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>Prove that <span class="tex-math">\mathcal{O}_X(X) = K</span> and hence <span class="tex-math">X</span> is connected as rigid <span class="tex-math">K</span>-space.</p>
</dd>
<dt><span>(ii)*</span></dt>
<dd>
<p>Prove that the automorphism group of <span class="tex-math">X</span> (as rigid <span class="tex-math">K</span>-space) is isomorphic to <span class="tex-math">\operatorname{PGL}_2(K)</span>, the projective linear group of <span class="tex-math">K^2</span>.</p>
</dd>
</dl>
</dd>
</dl>
</div>
