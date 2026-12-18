---
title: "2019 年秋季学期同调代数期末试卷"
---

# 2019 年秋季学期同调代数期末试卷

<div class="exam-links">

[下载 PDF（39 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/homological-algebra/pdf/2019-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/homological-algebra/latex/2019-fall-final/2019-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>Let <span class="tex-math">\mathcal{C}, \mathcal{D}</span> be additive categories.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Let <span class="tex-math">X, Y \in \mathcal{C}</span>. Then the following are equivalent:</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><span class="tex-math">(X \oplus Y, \iota_1 \colon X \longrightarrow X \oplus Y, \iota_2 \colon Y \longrightarrow X \oplus Y)</span> is a coproduct.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>There exist morphisms <span class="tex-math">p_1 \colon X \oplus Y \longrightarrow X</span> and <span class="tex-math">p_2 \colon X \oplus Y \longrightarrow Y</span> such that <span class="tex-math tex-display">p_1 \iota_1 = 1_X, \quad p_2 \iota_2 = 1_Y, \quad \iota_1 p_1 + \iota_2 p_2 = 1_{X \oplus Y}.</span></p>
</dd>
</dl>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Let <span class="tex-math">F \colon \mathcal{C} \longrightarrow \mathcal{D}</span> be a (not necessarily additive) functor which admits a left (or right) adjoint. Then <span class="tex-math">F</span> is additive.</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>Let <span class="tex-math">\mathcal{C}</span> be a category with zero object. Prove that:</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Coequalizers and cokernels are direct limits.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Assume <span class="tex-math">\mathcal{C}</span> has finite coproduct, then <span class="tex-math">\mathcal{C}</span> admits coequalizers iff <span class="tex-math">\mathcal{C}</span> admits pushouts.</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>Denote the category of left <span class="tex-math">R</span>-modules by <span class="tex-math">{}_R\mathbf{Mod}</span>. Prove that:</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Let <span class="tex-math">0 \longrightarrow A_i \longrightarrow B_i \longrightarrow C_i \longrightarrow 0</span> be a family of short exact sequences in <span class="tex-math">{}_R\mathbf{Mod}</span>, then <span class="tex-math">0 \longrightarrow \prod_i A_i \longrightarrow \prod_i B_i \longrightarrow \prod_i C_i \longrightarrow 0</span> is exact.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Let <span class="tex-math">I</span> be a direct set, and <span class="tex-math">\{A_i, \alpha_j^i\}, \{B_i, \beta_j^i\}, \{C_i, \gamma_j^i\}</span> be direct systems in <span class="tex-math">{}_R\mathbf{Mod}</span> over <span class="tex-math">I</span>. Assume that <span class="tex-math">r \colon \{A_i, \alpha_j^i\} \longrightarrow \{B_i, \beta_j^i\}</span> and <span class="tex-math">s \colon \{B_i, \beta_j^i\} \longrightarrow \{C_i, \gamma_j^i\}</span> are morphism of direct systems and such that <span class="tex-math">0 \longrightarrow A_i \xrightarrow{r_i} B_i \xrightarrow{s_i} C_i \longrightarrow 0</span> is exact for each <span class="tex-math">i \in I</span>. Then there is an exact sequence <span class="tex-math tex-display">0 \longrightarrow \varinjlim A_i \longrightarrow \varinjlim B_i \longrightarrow \varinjlim C_i \longrightarrow 0.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>Keep assumptions as in (2). Prove or disprove the exactness of <span class="tex-math tex-display">0 \longrightarrow \varprojlim A_i \longrightarrow \varprojlim B_i \longrightarrow \varprojlim C_i.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>Give a counter-example to show that (2) is NOT true if <span class="tex-math">I</span> is NOT direct.</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>Compute <span class="tex-math">\mathrm{H}_i(\mathbf{Z}_m \times \mathbf{Z}_n, \mathbf{C}^\times)</span> and <span class="tex-math">\mathrm{H}^i(\mathbf{Z}_m \times \mathbf{Z}_n, \mathbf{C}^\times)</span> for <span class="tex-math">i = 0, 1, 2</span>, where <span class="tex-math">\mathbf{C}^\times</span> is the multiplicative group of the complex number field.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>Let <span class="tex-math">R</span> be a P.I.D., <span class="tex-math">B</span> a left <span class="tex-math">R</span>-module, and <span class="tex-math">(\mathbf{C}, d)</span> be a complex of free left <span class="tex-math">R</span>-module. Then there exist exact sequences <span class="tex-math tex-display">0 \longrightarrow \mathrm{Ext}_R^1(\mathrm{H}_{n-1}(\mathbf{C}), B) \xrightarrow{\lambda_n} \mathrm{H}^n(\mathrm{Hom}_R(\mathbf{C}, B)) \xrightarrow{\mu_n} \mathrm{Hom}_R(\mathrm{H}_n(\mathbf{C}), B) \longrightarrow 0,\; n \in \mathbf{Z}.</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>Let <span class="tex-math">f \colon R \longrightarrow R^*</span> be a ring homomorphism.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>The induced functor <span class="tex-math">f^* \colon {}_{R^*}\mathbf{Mod} \longrightarrow {}_R\mathbf{Mod}</span> is exact and admits left adjoint and right adjoint.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>If <span class="tex-math">R^*</span> is a projective <span class="tex-math">R</span>-module, then <span class="tex-math tex-display">\mathrm{Ext}_{R^*}^n(A^*, \mathrm{Hom}_R(R^*, B)) \xrightarrow{\ \cong\ } \mathrm{Ext}_R^n(f^* A^*, B).</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>If <span class="tex-math">R^*</span> is a flat <span class="tex-math">R</span>-module, then <span class="tex-math tex-display">\mathrm{Ext}_{R^*}^n(R^* \otimes_R A, B^*) \xrightarrow{\ \cong\ } \mathrm{Ext}_R^n(A, f^* B^*).</span></p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>Let <span class="tex-math">\mathbf{K}</span> be a field and <span class="tex-math">A</span> be a <span class="tex-math">\mathbf{K}</span>-algebra. The <span class="tex-math">n</span>-th Hochschild cohomology group of <span class="tex-math">A</span> with coefficient in <span class="tex-math">A</span> is defined as <span class="tex-math">\mathrm{HH}^n(A, A) := \mathrm{Ext}_{A^e}^n(A, A)</span>, where <span class="tex-math">A^e := A \otimes_{\mathbf{K}} A^{op}</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Give all indecomposable projective modules of <span class="tex-math">A^e</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Compute <span class="tex-math">\mathrm{HH}^0(A, A) = Z(A)</span> and <span class="tex-math">\mathrm{HH}^1(A, A)</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>Let <span class="tex-math">A</span> be a matrix subalgebra of <span class="tex-math">\mathrm{Mat}_3(\mathbb{K})</span> whose elements with the form <span class="tex-math">\begin{pmatrix} * &amp; * &amp; * \\ 0 &amp; * &amp; * \\ 0 &amp; 0 &amp; * \end{pmatrix}</span><br />
Compute <span class="tex-math">\mathrm{HH}^n(A, A)</span>, <span class="tex-math">n = 0, 1, 2, \cdots</span>.</p>
</dd>
</dl>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>If every finitely generated submodule of a left <span class="tex-math">R</span>-module <span class="tex-math">M</span> is flat. Show that <span class="tex-math">M</span> is flat.</p>
</dd>
</dl>
</div>
