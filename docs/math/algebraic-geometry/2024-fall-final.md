---
title: "2024 年秋季学期代数几何期末试卷"
---

# 2024 年秋季学期代数几何期末试卷

<div class="exam-links">

[下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/algebraic-geometry/pdf/2024-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/algebraic-geometry/latex/2024-fall-final/2024-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<p>以下涉及的代数簇均假设定义在代数闭域 <span class="tex-math">k</span> 上。</p>
<p><strong>1 (15分).</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>简述仿射代数簇的定义。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">X</span> 是一个仿射代数簇，<span class="tex-math">f \in \Gamma(X)</span> 是一个正则函数。给出主开集 <span class="tex-math">D(f)</span> 和仿射代数簇的同构。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">U</span> 是仿射代数簇 <span class="tex-math">X</span> 的一个开集，给出一个方案把 <span class="tex-math">U</span> 分解为有限个仿射开集的并。</p>
</dd>
</dl>
<p><strong>2 (15分).</strong> 设 <span class="tex-math">\mathbb{Z}</span> 是整数环，<span class="tex-math">X = \operatorname{Spec}\mathbb{Z}</span> 是仿射概型。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">p</span> 是一个素数，令 <span class="tex-math">\eta = (0)</span>，<span class="tex-math">P = (p) \in X</span>，写出 <span class="tex-math">\mathcal{O}_{X,\eta}</span>，<span class="tex-math">\mathcal{O}_{X,P}</span> 并说明 <span class="tex-math">\mathcal{O}_{X,P}</span> 是一个离散赋值环；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出 <span class="tex-math">X</span> 的两个闭子概型，其中一个是不可约的 (irreducible) 且非既约的 (non-reduced)，一个是既约的 (reduced) 且可约的 (reducible)，不需要说明理由。</p>
</dd>
</dl>
<p><strong>3 (10).</strong> 设 <span class="tex-math">X = \operatorname{Spec} A</span> 是一个仿射概型，<span class="tex-math">M</span> 是 <span class="tex-math">A</span>-模。定义一个层 <span class="tex-math">\widetilde{M}</span>：对 <span class="tex-math">X</span> 的开集 <span class="tex-math">U</span>， <span class="tex-math tex-display">\widetilde{M}(U) := \left\{ \gamma : U \to \coprod_{P \in U} M_P \;\middle|\;
  \begin{aligned}
    &amp;\forall P \in U,\ \exists f \in A \setminus P \text{ and } x \in M, \\
    &amp;\text{s.t.}\ \gamma|_{\operatorname{Spec} A_f} = x/f
  \end{aligned}
  \right\}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>我们有一个自然的映射 <span class="tex-math">M \to \widetilde{M}(X)</span>，<span class="tex-math">x \mapsto \gamma_x(P) = x \in M_P</span>。这个映射是否是单射？陈述作为判断依据的交换代数结论。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对 <span class="tex-math">P \in X</span>，描述茎 <span class="tex-math">\widetilde{M}_P</span>（不需要陈述理由）。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">\gamma \in \widetilde{M}(X)</span>。我们知道存在主开集覆盖 <span class="tex-math">X = \bigcup_{i=1}^n D(f_i)</span>，其中 <span class="tex-math">f_1, \cdots, f_n \in A</span>，满足：在 <span class="tex-math">D(f_i)</span> 上存在 <span class="tex-math">x_i \in M</span>，使得 <span class="tex-math">\gamma|_{D(f_i)} = x_i/f_i</span>。问：由粘合条件 <span class="tex-math tex-display">\forall P \in D(f_i) \cap D(f_j),\quad x_i/f_i = x_j/f_j \in M_P</span> 我们能否得出 <span class="tex-math">x_i/f_i = x_j/f_j \in M_{f_i f_j}</span>，能否进一步得出 <span class="tex-math">f_i x_j = f_j x_i</span>？如果不能举一个反例。</p>
</dd>
</dl>
<p><strong>4 (15分).</strong> 设 <span class="tex-math">F \in k[X_0, X_1, \cdots, X_n]</span> 是 <span class="tex-math">d</span>-次齐次多项式，其定义了 <span class="tex-math">\mathbb{P}^n</span> 上的一个除子 <span class="tex-math">D_F</span>。记 <span class="tex-math">U_i = \{X_i \ne 0\} \cong \mathbb{A}^n</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>在 <span class="tex-math">U_i</span> 上找到一个函数 <span class="tex-math">f_i</span> 使得 <span class="tex-math">D_F|_{U_i} = \operatorname{div}(f_i)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写一个具体的可逆层之间的同构 <span class="tex-math">\mathcal{O}_{\mathbb{P}^n}(d) \cong \mathcal{O}_{\mathbb{P}^n}(D_F)</span>（不需要解释）。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>在 <span class="tex-math">U_0</span> 上表示出 <span class="tex-math">\Gamma(\mathbb{P}^n, \mathcal{O}_{\mathbb{P}^n}(D_F))</span> 的一组基。</p>
</dd>
</dl>
<p><strong>5 (10分).</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">n \ge 2</span>，<span class="tex-math">f, g \in k[x_1, \cdots, x_n]</span> 是互素的非常值多项式，证明存在无穷多个点 <span class="tex-math">P \in \mathbb{A}^n</span> 使得 <span class="tex-math">g(P) = 0</span>，<span class="tex-math">f(P) \ne 0</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>把 <span class="tex-math">X = \mathbb{A}^n \setminus \{(0, 0, \cdots, 0)\}</span> 视为 <span class="tex-math">\mathbb{A}^n</span> 的开集。计算正则函数环 <span class="tex-math">\Gamma(X)</span>，并证明 <span class="tex-math">X = \mathbb{A}^n \setminus \{(0, 0, \cdots, 0)\}</span> 不是仿射代数簇。</p>
</dd>
</dl>
<p><strong>6 (25分).</strong> 设 <span class="tex-math">\operatorname{char} k = 0</span>，<span class="tex-math">F(X, Y, Z)</span> 是 <span class="tex-math">d</span>-次不可约齐次多项式，<span class="tex-math">\mathbb{P}^2</span> 上的齐次坐标为 <span class="tex-math">X, Y, Z</span>。令 <span class="tex-math">C = V_p(F) \subset \mathbb{P}^2</span>，记 <span class="tex-math">f(x, y) = F/Z^d</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出偏导数 <span class="tex-math">f_x</span> 和 <span class="tex-math">F_X</span> 之间的关系，从而证明 <span class="tex-math">C</span> 是光滑的当且仅当 <span class="tex-math">V_P(F_X, F_Y, F_Z) = \emptyset</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">C</span> 是光滑曲线，将 <span class="tex-math">C</span> 看做 <span class="tex-math">\mathbb{P}^2</span> 上的有效除子，回顾：<span class="tex-math">\mathcal{O}_{\mathbb{P}^2}(-C)</span> 是 <span class="tex-math">\mathcal{O}_{\mathbb{P}^2}</span> 的理想层，恰好定义了闭子概型 <span class="tex-math">C</span>，则 <span class="tex-math">i_* \mathcal{O}_C = \dfrac{\mathcal{O}_{\mathbb{P}^2}}{\mathcal{O}_{\mathbb{P}^2}(-C)}</span>。记 <span class="tex-math">\mathcal{O}_C(n) := i_* \mathcal{O}_C \otimes \mathcal{O}_{\mathbb{P}^2}(n)</span>，可以视为 <span class="tex-math">C</span> 上的可逆层。已知有以下短正合列 <span class="tex-math tex-display">0 \to \mathcal{O}_{\mathbb{P}^2}(-C) \otimes \mathcal{O}_{\mathbb{P}^2}(n) \to \mathcal{O}_{\mathbb{P}^2}(n) \to \mathcal{O}_C(n) \to 0</span></p>
<dl class="exam-list">
<dt><span>(2.1)</span></dt>
<dd>
<p>证明：对 <span class="tex-math">n \ge 0</span>，<span class="tex-math">\Gamma(\mathcal{O}_{\mathbb{P}^2}(n)) \to \Gamma(\mathcal{O}_C(n))</span> 是满射。</p>
</dd>
<dt><span>(2.2)</span></dt>
<dd>
<p>计算 <span class="tex-math">\dim_k \Gamma(\mathcal{O}_C(n))</span>。</p>
</dd>
</dl>
<p>提示：可以利用 Max Noether 定理的推论：设 <span class="tex-math">F(X, Y, Z), G(X, Y, Z), H(X, Y, Z) \in k[X, Y, Z]</span>。假设 <span class="tex-math">F</span> 定义的曲线是光滑曲线，如果对每个点 <span class="tex-math">P</span>，有 <span class="tex-math">I_P(H, F) \ge I_P(G, F)</span>，则 <span class="tex-math">H \in I</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">F = X^4 + Y^4 - Z^4</span>。计算有理微分 <span class="tex-math">dx</span> 对应的除子，并写出 <span class="tex-math">\Gamma(C, \Omega_{C/k})</span> 的一组基。</p>
</dd>
</dl>
<p><strong>7 (10分).</strong> Max Noether 定理：设 <span class="tex-math">F(X, Y, Z), G(X, Y, Z), H(X, Y, Z) \in k[X, Y, Z]</span>，令 <span class="tex-math">I = (F, G)</span>。假设 <span class="tex-math">F, G</span> 没有公因子，故 <span class="tex-math">V_p(F, G)</span> 是一个零维概型。设 <span class="tex-math">P \in \mathbb{P}^2</span>，则 <span class="tex-math">P</span> 对应齐次理想 <span class="tex-math">\mathcal{P}</span>，记 <span class="tex-math">I_P</span> 是 <span class="tex-math">I</span> 关于 <span class="tex-math">\mathcal{P}</span> 的齐次局部化。</p>
<p>如果对任意闭点 <span class="tex-math">P \in \mathbb{P}^2</span>，<span class="tex-math">H \in I_P</span>（在点 <span class="tex-math">P</span> 满足 Noether 条件），那么 <span class="tex-math">H \in I</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>类比上述定理，写一个 <span class="tex-math">n</span>-个变量版本的定理。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>判断所写定理是否正确，如果正确请写一个证明，否则举一个反例。（提示用归纳法。）</p>
</dd>
</dl>
</div>
