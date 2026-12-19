---
title: "2020 年春季学期群与代数表示论期末试卷"
---

# 2020 年春季学期群与代数表示论期末试卷

<div class="exam-links">

[下载 PDF（73 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/representation-theory/pdf/2020-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/representation-theory/latex/2020-spring-final/2020-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<p>（本卷中，<span class="tex-math">F</span> 为域，群均为有限群，表示（模）均为有限维表示（模）。从 7 道大题中选取 5 道做，满分 100 分，多做的题不计入总分。需要有详细解题过程。）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">(V, \rho)</span> 为群 <span class="tex-math">G</span> 的 <span class="tex-math">F</span>-表示。令 <span class="tex-math">V^* := \operatorname{Hom}_F(V, F)</span> 为 <span class="tex-math">V</span> 的对偶空间。考虑映射 <span class="tex-math">\rho^* : G \to \operatorname{GL}(V^*)</span>，其中 <span class="tex-math">\rho^*(g)(f)(v) := f(g^{-1}v),\ \forall g \in G, f \in V^*, v \in V</span>。证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">(V^*, \rho^*)</span> 为 <span class="tex-math">G</span> 的 <span class="tex-math">F</span>-表示，称为 <span class="tex-math">(V, \rho)</span> 的对偶表示；（4分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">(V, \rho)</span> 不可约当且仅当 <span class="tex-math">(V^*, \rho^*)</span> 不可约；（4分）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\chi_{\rho^*}(g) = \chi_\rho(g^{-1}),\ \forall g \in G</span>，其中 <span class="tex-math">\chi_{\rho^*}, \chi_\rho</span> 分别为 <span class="tex-math">\rho^*, \rho</span> 的 <span class="tex-math">F</span>-特征标；（4分）</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>若 <span class="tex-math">(V_1, \rho_1), (V_2, \rho_2)</span> 均为 <span class="tex-math">G</span> 的不可约 <span class="tex-math">F</span>-表示，则单位表示 <span class="tex-math">(F, 1)</span> 为 <span class="tex-math">V_1</span> 与 <span class="tex-math">V_2</span> 的张量积 <span class="tex-math">(V_1 \otimes V_2, \rho_1 \otimes \rho_2)</span> 的 <span class="tex-math">F</span>-子表示当且仅当有表示同构 <span class="tex-math">(V_2, \rho_2) \cong (V_1^*, \rho_1^*)</span>。（8分）</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">n</span> 次对称群 <span class="tex-math">S_n</span> 在集合 <span class="tex-math">X = \{x_1, \cdots, x_n\}</span> 上有一自然作用，由此诱导出 <span class="tex-math">S_n</span> 的置换表示 <span class="tex-math">(FX, \rho)</span>。令 <span class="tex-math">V = \left\{\sum_{i=1}^n a_i x_i \mid a_i \in F,\ \sum_{i=1}^n a_i = 0\right\}</span>。证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">(V, \rho|_V)</span> 为 <span class="tex-math">(FX, \rho)</span> 的 <span class="tex-math">n - 1</span> 维 <span class="tex-math">F</span>-子表示；（2分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">\operatorname{Char} F \ne 2</span>，则 <span class="tex-math">\operatorname{Hom}_G(V, V) = F</span>；<span class="exam-errata">（勘误：原文写作 <span class="tex-math">G</span>，应为 <span class="tex-math">S_n</span>）</span>（4分）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若 <span class="tex-math">\operatorname{Char} F</span> 不整除 <span class="tex-math">n</span>，则 <span class="tex-math">V</span> 是 <span class="tex-math">S_n</span> 的不可约 <span class="tex-math">F</span>-表示；（4分）</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求所有 <span class="tex-math">6</span> 阶群的所有不可约实表示（同构意义下）。（10分）</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">G = S_4,\ H = S_3</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">H</span> 的复特征标表；（3分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\forall g \in G,\ h \in C_g</span>，证明：<span class="tex-math">|\{x \in G \mid x^{-1}gx = h\}| = |C_G(g)|</span>，其中 <span class="tex-math">C_g</span> 为 <span class="tex-math">g</span> 在 <span class="tex-math">G</span> 中的共轭类，<span class="tex-math">C_G(g)</span> 为 <span class="tex-math">g</span> 在 <span class="tex-math">G</span> 中的中心化子；（3分）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">H</span> 的每个不可约复特征标 <span class="tex-math">\chi</span> 的诱导复特征标 <span class="tex-math">\chi^G</span>；（7分）</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>在 (2) 的基础上利用行列正交关系求 <span class="tex-math">G</span> 的复特征标表。（7分）</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 是有限维 <span class="tex-math">F</span>-代数。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明下述命题等价：（14分）</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">A</span> 是半单代数（即左正则 <span class="tex-math">A</span>-模 <span class="tex-math">{}_A A</span> 是半单模）；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>任一左 <span class="tex-math">A</span>-模是半单模；</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>任一左 <span class="tex-math">A</span>-模是投射模；</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>任一左 <span class="tex-math">A</span>-模是内射模；</p>
</dd>
</dl>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">0 \ne a \in A</span>，考虑左乘映射 <span class="tex-math">l_a : A \to A</span> 及右乘映射 <span class="tex-math">r_a : A \to A</span>，其中 <span class="tex-math">l_a(x) = ax,\ r_a(x) = xa,\ \forall x \in A</span>。证明：（6分）</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">l_a</span> 是右 <span class="tex-math">A</span>-模同态；<span class="tex-math">r_a</span> 是左 <span class="tex-math">A</span>-模同态；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>若 <span class="tex-math">F</span> 是代数闭域且 <span class="tex-math">A</span> 是交换代数，则 <span class="tex-math">A</span> 上的单模必是 <span class="tex-math">1</span> 维的。</p>
</dd>
</dl>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 是有限维 <span class="tex-math">F</span>-代数。考虑函子 <span class="tex-math">(-)^* := \operatorname{Hom}_F(-, F) : A\text{-}\mathrm{mod} \to \mathrm{mod}\text{-}A</span>。证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\forall M \in A\text{-}\mathrm{mod}</span>，有左 <span class="tex-math">A</span>-模同构：<span class="tex-math">M \cong M^{**}</span>；（4分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">(-)^*</span> 是 fully faithful 函子，即有 <span class="tex-math">F</span>-同构：（4分） <span class="tex-math tex-display">\operatorname{Hom}_A(M, N) \xrightarrow{\sim} \operatorname{Hom}_A(M^*, N^*); \quad f \mapsto f^*;</span> <span class="exam-errata">（勘误：<span class="tex-math">(-)^*</span> 为反变函子，右侧应为 <span class="tex-math">\operatorname{Hom}_A(N^*, M^*)</span>）</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">(-)^*</span> 将投射模变成内射模；将内射模变成投射模；（4分）</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">S</span> 是单模当且仅当 <span class="tex-math">S^*</span> 是单模；（4分）</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">e \in A</span> 为幂等元，<span class="tex-math">M \in A\text{-}\mathrm{mod}</span>。则有左 <span class="tex-math">eAe</span>-模同构：<span class="tex-math">\operatorname{Hom}_A(Ae, M) \cong eM</span>。（4分）</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>证明：有限维半单代数是对称代数。（20分）</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设 <span class="tex-math">H</span> 是 Frobenius 群 <span class="tex-math">G</span> 的 Frobenius 补。证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\forall g \in G,\ {}^g H</span> 也是 <span class="tex-math">G</span> 的 Frobenius 补；且 <span class="tex-math">G</span> 的任一 Frobenius 补为某个 <span class="tex-math">{}^g H</span>；（6分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">\theta \in \operatorname{cf}_\mathbb{C}(H)</span> 且 <span class="tex-math">\theta(1) = 0</span>，则 <span class="tex-math">(\theta^G)_H = \theta</span>；（4分）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若 <span class="tex-math">\theta = \varphi - \varphi(1)\mathbf{1}_H</span>，其中 <span class="tex-math">\varphi \in \operatorname{Irr}_\mathbb{C}(H)</span>，<span class="tex-math">\mathbf{1}_H</span> 为 <span class="tex-math">H</span> 的单位复特征标，则 <span class="tex-math">\theta^G + \varphi(1)\mathbf{1}_G \in \operatorname{Irr}_\mathbb{C}(G)</span>；（5分）</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>若 <span class="tex-math">N</span> 是相应的 Frobenius 核，<span class="tex-math">(V, \rho) \in \overline{\operatorname{Irr}_F(G)}</span> 且 <span class="tex-math">U</span> 是 <span class="tex-math">(V, \rho_N)</span>（即 <span class="tex-math">(V, \rho)</span> 在 <span class="tex-math">N</span> 上的限制表示）的不可约 <span class="tex-math">F</span>-子表示，则 <span class="tex-math">gU \in \overline{\operatorname{Irr}_F(N)},\ \forall g \in G</span>。（5分）</p>
</dd>
</dl>
</dd>
</dl>
</div>
