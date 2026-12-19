---
title: "2026 年春季学期代数数论期末试卷"
---

# 2026 年春季学期代数数论期末试卷

<div class="exam-links">

[下载 PDF（61 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/algebraic-number-theory/pdf/2026-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/algebraic-number-theory/latex/2026-spring-final/2026-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>说明：</strong>满分 100 分，第一题 40 分，第二、三题各 30 分，第四至六题各 20 分。<span class="exam-errata">（勘误：原卷各题分值之和为 <span class="tex-math">40 + 30 \times 2 + 20 \times 3 = 160</span> 分，与“满分 100 分”不一致）</span></p>
<dl class="exam-list">
<dt><span>Problem 1.</span></dt>
<dd>
<p>Let <span class="tex-math">K = \mathbb{Q}(\sqrt{-15})</span> and <span class="tex-math">\omega := \frac{1+\sqrt{-15}}{2} \in \mathcal{O}_K</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Show that <span class="tex-math">\mathcal{O}_K = \mathbb{Z}[\omega]</span> and <span class="tex-math">\Delta_{K/\mathbb{Q}} = -15</span>. For a rational prime <span class="tex-math">p</span>, describe how <span class="tex-math">(p)</span> splits in <span class="tex-math">\mathcal{O}_K</span> in terms of the Legendre symbol <span class="tex-math">\left(\frac{-15}{p}\right)</span> (distinguish the cases <span class="tex-math">p = 2, 3, 5</span>).</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Let <span class="tex-math">H := \mathbb{Q}(\sqrt{-15}, \sqrt{-3})</span>.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Prove that <span class="tex-math">H/\mathbb{Q}</span> is abelian. Determine all subextensions of <span class="tex-math">H/\mathbb{Q}</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Determine all rational primes that ramify in <span class="tex-math">H/\mathbb{Q}</span>. And determine the decomposition field and the inertia field of a prime <span class="tex-math">\mathfrak{p} \subset \mathcal{O}_H</span> above those ramified primes.</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>Let <span class="tex-math">p</span> be a prime that is unramified in <span class="tex-math">H/\mathbb{Q}</span>. Determine the decomposition field.</p>
</dd>
</dl>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>Prove that every ideal class of <span class="tex-math">\mathcal{O}_K</span> contains an ideal of norm at most <span class="tex-math">2</span>. Show that the ideal <span class="tex-math">(2, \omega)</span> has norm <span class="tex-math">2</span> and is not principal. Conclude that the class number <span class="tex-math">h_K = 2</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>Deduce that <span class="tex-math">H</span> is the Hilbert class field of <span class="tex-math">K</span>. Show that for every ideal <span class="tex-math">I \subset \mathcal{O}_K</span>, the extended ideal <span class="tex-math">I\mathcal{O}_H</span> is principal in <span class="tex-math">\mathcal{O}_H</span>. Hint: show that <span class="tex-math">(2, \omega)\mathcal{O}_H = \beta\mathcal{O}_H</span> with <span class="tex-math">\beta = \frac{\sqrt{5}+\sqrt{-3}}{2} \in H</span>.</p>
</dd>
</dl>
</dd>
<dt><span>Problem 2.</span></dt>
<dd>
<p>Let <span class="tex-math">p</span> be a prime number.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Compute explicitly the following <span class="tex-math">p</span>-adic expansions:</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">\frac{1}{3} = \sum_{n=0}^{\infty} b_n 7^n \in \mathbb{Z}_7</span> with <span class="tex-math">b_n \in \{0, \dots, 6\}</span>, <span class="tex-math">n \le 6</span>;</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">\frac{5}{6} = \sum_{n=n_0}^{\infty} c_n 2^n \in \mathbb{Q}_2</span> with <span class="tex-math">c_n \in \{0, 1\}</span> and <span class="tex-math">c_{n_0} \neq 0</span>.</p>
</dd>
</dl>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Find the first three non-zero digits of</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>a root of <span class="tex-math">X^3 - 2X - 1</span> in <span class="tex-math">\mathbb{Z}_3</span> that is <span class="tex-math">\equiv 2 \pmod{3}</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>a root of <span class="tex-math">X^3 - 2</span> in <span class="tex-math">\mathbb{Z}_5</span> that is <span class="tex-math">\equiv 3 \pmod{5}</span>.</p>
</dd>
</dl>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>Let <span class="tex-math">p</span> be a prime. Prove that <span class="tex-math">x \in \mathbb{Z}_p^\times</span> is a square in <span class="tex-math">\mathbb{Z}_p</span> if and only if <span class="tex-math">x</span> is a quadratic residue modulo <span class="tex-math">p</span> when <span class="tex-math">p</span> is odd, and if and only if <span class="tex-math">x \equiv 1 \pmod{8}</span> when <span class="tex-math">p = 2</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>Prove that <span class="tex-math">\mathbb{Z}[[T]]/(T - p) \simeq \mathbb{Z}_p</span>.</p>
</dd>
</dl>
</dd>
<dt><span>Problem 3.</span></dt>
<dd>
<p>Let <span class="tex-math">K</span> be a number field and let <span class="tex-math">S</span> be a finite set of places of <span class="tex-math">K</span> containing all archimedean places. Set <span class="tex-math tex-display">\mathcal{O}_{K,S} := \{x \in K \mid x \in \mathcal{O}_{K_v}\,\forall\text{ finite } v \notin S\}, \qquad
U_S := \prod_{v \notin S} \mathcal{O}_{K_v}^\times \times \prod_{v \in S} K_v^\times.</span> Let <span class="tex-math">\mathcal{I}_S</span> be the group of fractional ideals of <span class="tex-math">\mathcal{O}_K</span> coprime to <span class="tex-math">S</span>, and let <span class="tex-math">\mathcal{P}_S(K) \subset \mathcal{I}_S(K)</span> be the subgroup of principal ideals. The <span class="tex-math">S</span>-class group is <span class="tex-math">\mathcal{C}l_S(K) := \mathcal{I}_S(K)/\mathcal{P}_S(K)</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Prove that <span class="tex-math">\mathcal{O}_{K,S}</span> is a Dedekind domain with <span class="tex-math">\operatorname{Cart}(\mathcal{O}_{K,S}) \simeq \mathcal{I}_S(K)</span>. Hint: show that <span class="tex-math">\mathcal{O}_{K,S}</span> is a localization of <span class="tex-math">\mathcal{O}_K</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Prove that <span class="tex-math">\mathbb{A}_K^\times / (K^\times U_S) \simeq \mathcal{C}l_S(K)</span>. Show that <span class="tex-math">\mathcal{C}l_S(K)</span> is a finite group.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>Prove that <span class="tex-math">\mathbb{A}_K^\times = K^\times U_S</span> for some finite set <span class="tex-math">S</span> of places of <span class="tex-math">K</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>Let <span class="tex-math">U_S^1 = U_S \cap \mathbb{A}_K^{\times,1}</span>. Show that <span class="tex-math">\mathcal{O}_{K,S}^\times := K^\times \cap U_S^1</span> is the group of units of <span class="tex-math">\mathcal{O}_{K,S}</span> and <span class="tex-math">U_S^1 / \mathcal{O}_{K,S}^\times</span> is compact.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>Define a map <span class="tex-math">\mathcal{L} : U_S \to \mathbb{R}^S</span> by <span class="tex-math">\mathcal{L}((x_v)_{v \in \Sigma_K}) = (\log |x_v|_v)_{v \in S}</span> where <span class="tex-math">|\cdot|_v</span> is the normalized absolute value. Prove that <span class="tex-math">\mathcal{L}(\mathcal{O}_{K,S}^\times)</span> is a lattice in a hyperplane of <span class="tex-math">\mathbb{R}^S</span>. Deduce that the group of units <span class="tex-math">\mathcal{O}_{K,S}^\times</span> is a finitely generated abelian group of free rank <span class="tex-math">|S| - 1</span>.</p>
</dd>
</dl>
</dd>
<dt><span>Problem 4.</span></dt>
<dd>
<p>Let <span class="tex-math">p &gt; 3</span> be a prime number.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>If <span class="tex-math">p \equiv 1 \pmod{3}</span>, show that there exists <span class="tex-math">u \in \mathbb{Z}_p^\times</span> such that <span class="tex-math">u</span> is a non-cube modulo <span class="tex-math">p</span>, and show that <span class="tex-math">\mathbb{Q}_p(\sqrt[3]{u})</span> is the unique unramified cubic extension of <span class="tex-math">\mathbb{Q}_p</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>If <span class="tex-math">p \equiv 1 \pmod{3}</span>, show that <span class="tex-math">\mathbb{Q}_p(\sqrt[3]{pu^j})</span> for <span class="tex-math">j = 0, 1, 2</span> are the three ramified cubic extensions of <span class="tex-math">\mathbb{Q}_p</span>; describe the Galois closure of any one of them.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>If <span class="tex-math">p \equiv 2 \pmod{3}</span>, show that <span class="tex-math">\mathbb{Q}_p(\zeta_{p^2+p+1})</span> is the unique unramified cubic extension of <span class="tex-math">\mathbb{Q}_p</span>, where <span class="tex-math">\zeta_{p^2+p+1}</span> is a primitive <span class="tex-math">(p^2 + p + 1)</span>-th root of unity.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>If <span class="tex-math">p \equiv 2 \pmod{3}</span>, show that <span class="tex-math">\mathbb{Q}_p(\sqrt[3]{p})</span> is the unique ramified cubic extension of <span class="tex-math">\mathbb{Q}_p</span>; describe the Galois closure of this extension.</p>
</dd>
</dl>
</dd>
<dt><span>Problem 5.</span></dt>
<dd>
<p>Let <span class="tex-math">K</span> be a global function field. Write <span class="tex-math">k</span> for the maximal finite subfield of <span class="tex-math">K</span> (so <span class="tex-math">|k| = q</span> for a prime power <span class="tex-math">q</span>).</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Show that <span class="tex-math">\mathbb{A}_K^\times / \mathbb{A}_K^{\times,1} \cong \mathbb{Z}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Define <span class="tex-math">\operatorname{Pic}^0(K) := \operatorname{Div}^0(K)/\operatorname{div}(K^\times)</span>, where <span class="tex-math">\operatorname{Div}^0(K) = \{\sum_{v \in \Sigma_K} n_v[v] : \sum_{v \in \Sigma_K} n_v \deg(v) = 0\} \subset \operatorname{Div}(K) = \bigoplus_{v \in \Sigma_K} \mathbb{Z}[v]</span>. We normalize the Haar measure such that <span class="tex-math">\operatorname{vol}(\mathcal{O}_{K_v}^\times) = 1</span> for each place <span class="tex-math">v</span>. Prove that <span class="tex-math tex-display">\operatorname{vol}\!\left(\mathbb{A}_K^{\times,1}/K^\times\right) = \frac{|\operatorname{Pic}^0(K)|}{q - 1}</span> where <span class="tex-math">K^\times</span> is equipped with the counting measure.</p>
</dd>
</dl>
</dd>
<dt><span>Problem 6.</span></dt>
<dd>
<p>Let <span class="tex-math">K</span> be a number field. Call <span class="tex-math">K</span> a CM field if <span class="tex-math">K</span> is totally imaginary and <span class="tex-math">[K : K^+] = 2</span>, where <span class="tex-math">K^+</span> is the maximal totally real subfield of <span class="tex-math">K</span> (equivalently, <span class="tex-math">K = K^+(\sqrt{d})</span> for some totally real <span class="tex-math">K^+</span> and some <span class="tex-math">d \in K^+</span> all of whose real conjugates are negative).</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Let <span class="tex-math">K</span> be a finite Galois extension of <span class="tex-math">\mathbb{Q}</span>. Show that <span class="tex-math">K</span> is either totally real or totally imaginary.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Let <span class="tex-math">K \subset \mathbb{C}</span> be finite Galois extension of <span class="tex-math">\mathbb{Q}</span>. Show that the complex conjugation <span class="tex-math">c</span> lies in the center of <span class="tex-math">\operatorname{Gal}(K/\mathbb{Q})</span> if and only if <span class="tex-math">K</span> is a CM field or <span class="tex-math">K</span> is totally real.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>Show that every subfield <span class="tex-math">F \subset K</span> where <span class="tex-math">K</span> is CM is either totally real or CM.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>Say a number field <span class="tex-math">K</span> has a unit defect if there exists a proper subfield <span class="tex-math">F \subsetneq K</span> such that <span class="tex-math">\mathcal{O}_K^\times / \mathcal{O}_F^\times</span> is finite. Prove that <span class="tex-math">K</span> has a unit defect if and only if <span class="tex-math">K</span> is a CM field.</p>
</dd>
</dl>
</dd>
</dl>
</div>
