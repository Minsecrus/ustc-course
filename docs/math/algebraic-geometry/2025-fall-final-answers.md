---
title: "2025 年秋季学期代数几何期末试卷参考解答"
---

# 2025 年秋季学期代数几何期末试卷参考解答

<div class="exam-links">

[试题](/math/algebraic-geometry/2025-fall-final) / **答案** / [试题+答案](/math/algebraic-geometry/2025-fall-final-with-answers) · [下载 PDF（94 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/algebraic-geometry/pdf/2025-fall-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/algebraic-geometry/latex/2025-fall-final/2025-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>(a) T.(b) T.(c) T.(d) F，但有唯一的真闭子概型。（13分）</p>
<p>有同学注意到空概型，讨论也可以。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：设 <span class="tex-math">U</span> 为 <span class="tex-math">X = \operatorname{Spec} \mathbb{Z}</span> 的开集，则 <span class="tex-math">U</span> 的补形如 <span class="tex-math">V(I)</span>，其中 <span class="tex-math">I \subseteq \mathbb{Z}</span> 为理想，可设 <span class="tex-math">I = (d)</span>，<span class="tex-math">d \in \mathbb{Z}</span>（<span style="color: red!75!black"><span class="tex-math">\mathbb{Z}</span> 为 PID</span>），从而（5分） <span class="tex-math tex-display">U = D_X(d) \cong \operatorname{Spec} \mathbb{Z}_d.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\operatorname{Im}(j) = \{(p), (0)\}</span>。注意：<span class="tex-math">\mathcal{O}_{T, p\mathbb{Z}_{(p)}} = \mathbb{Z}_{(p)}</span>，<span class="tex-math">\mathcal{O}_{T, (0)} = \mathbb{Q}</span>。（7分）</p>
<p><span class="tex-math">(j_*\mathcal{O}_T)_{(p)} = \mathbb{Z}_{(p)}</span>，<span class="tex-math">(j_*\mathcal{O}_T)_{(0)} = \mathbb{Q}</span>（<span style="color: red!75!black">有理数域</span>）。</p>
<p>当 <span class="tex-math">Q \in \operatorname{Spec} \mathbb{Z}</span>，<span class="tex-math">Q \notin \{(p), (0)\}</span> 时，要计算 <span class="tex-math">(j_*\mathcal{O}_T)_Q</span>，取 <span class="tex-math">Q</span> 的邻域 <span class="tex-math">V</span>，不妨设 <span class="tex-math">(p) \notin V</span>，则 <span class="tex-math">j^{-1}V = \{(0)\}</span>，从而 <span class="tex-math tex-display">(j_*\mathcal{O}_T)(V) = \mathcal{O}_T(j^{-1}V) = \mathbb{Q}.</span></p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\operatorname{Hom}_X(\mathbb{Z}_X, \mathcal{F}) \rightleftarrows \mathcal{F}(X)</span>： <span class="tex-math tex-display">\begin{align*}
      \phi &amp;\longrightarrow \phi(1), \\
      \bigl(\phi_s : \mathbb{Z}_X \to \mathcal{F},\; n \mapsto n \cdot s\bigr) &amp;\longleftarrow s.
\end{align*}</span> 具体地：若 <span class="tex-math">U</span> 为 <span class="tex-math">X</span> 的开集，<span class="tex-math">\{U_i\}_{i \in I}</span> 为 <span class="tex-math">U</span> 的连通分支，则 <span class="tex-math tex-display">\phi_s : \mathbb{Z}_X(U) = \prod_{i \in I} \mathbb{Z}\longrightarrow \mathcal{F}(U) = \prod_{i \in I} \mathcal{F}(U_i), \qquad (n_i)_{i \in I} \longmapsto (n_i s)_{i \in I}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对 <span class="tex-math">\phi : \mathbb{Q}_X \to \mathbb{Z}_X</span>，取 <span class="tex-math">U</span> 为连通开集，则 <span class="tex-math">\phi|_U : \mathbb{Q}_X(U) = \mathbb{Q}\longrightarrow \mathbb{Z}_X(U) = \mathbb{Z}</span>，加法群同态为平凡同态，故 <span class="tex-math">\phi|_U = 0</span>。从而 <span class="tex-math">\operatorname{Hom}_X(\mathbb{Q}_X, \mathbb{Z}_X) = 0</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\mathcal{O}_{\mathbb{P}^1}(P + Q)|_U = \mathcal{O}_U \cdot \dfrac{1}{t(t+1)}</span><span class="exam-errata">（勘误：分母应为 <span class="tex-math">t(t-1)</span>）</span>，<span class="tex-math">\mathcal{O}_{\mathbb{P}^1}(P + Q)|_V = \mathcal{O}_V \cdot 1</span>。（7分）</p>
<p><span class="tex-math">\mathcal{O}_{\mathbb{P}^1}(P + Q)_{[1,0]} = k[t]_{(t)} \cdot \dfrac{1}{t}</span>，<span class="tex-math">\mathcal{O}_{\mathbb{P}^1}(P + Q)_{[0,1]} = k[s]_{(s)} = \mathcal{O}_{\mathbb{P}^1, [0,1]}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>一组基：<span class="tex-math">1</span>，<span class="tex-math">\dfrac{1}{t} = s</span>，<span class="tex-math">\dfrac{1}{t-1}</span>。（7分）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>令 <span class="tex-math">U = \{S \neq 0\}</span>，<span class="tex-math">V' = \mathbb{P}^1 \setminus \{P, Q\} = V \setminus \{S = T\}</span>，则（5分） <span class="tex-math tex-display">\begin{cases}
        \mathcal{O}_{\mathbb{P}^1}(P)|_U = \mathcal{O}_U \cdot \dfrac{1}{t}, \\[8pt]
        \mathcal{O}_{\mathbb{P}^1}(P)|_{V'} = \mathcal{O}_{V'} \cdot 1,
      \end{cases}
      \qquad
      \begin{cases}
        \mathcal{O}_{\mathbb{P}^1}(Q)|_U = \mathcal{O}_U \cdot \dfrac{1}{t-1}, \\[8pt]
        \mathcal{O}_{\mathbb{P}^1}(Q)|_{V'} = \mathcal{O}_{V'} \cdot 1
      \end{cases}</span> （均视为常值层 <span class="tex-math">k(t)</span> 的子层）。</p>
<p>事实上，<span class="tex-math">\phi : k(t) \to k(t)</span>，<span class="tex-math">f(t) \mapsto \dfrac{t}{t-1} f(t)</span> 诱导 <span class="tex-math">\mathcal{O}_{\mathbb{P}^1}(P) \cong \mathcal{O}_{\mathbb{P}^1}(Q)</span>。具体地： <span class="tex-math tex-display">\begin{align*}
      \phi : \mathcal{O}_U \cdot \frac{1}{t} &amp;\longrightarrow \mathcal{O}_U \cdot \frac{1}{t-1}, &amp; \frac{1}{t} &amp;\longmapsto \frac{1}{t-1}, \\
      \mathcal{O}_{V'} \cdot 1 &amp;\longrightarrow \mathcal{O}_{V'} \cdot 1, &amp; 1 &amp;\longmapsto \frac{t}{t-1}.
\end{align*}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\operatorname{div}(\mathrm{d}t) = -2[0, 1]</span>。可令 <span class="tex-math">\omega = \dfrac{1}{t(t-1)}\,\mathrm{d}t</span>（<span style="color: red!75!black">仅以 <span class="tex-math">P, Q</span> 为极点</span>）。（6分）</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：设 <span class="tex-math">\mathbb{P}^n_k \times \mathbb{P}^n_k</span> 齐次坐标为 <span class="tex-math">[X_0, \dots, X_n] \times [Y_0, \dots, Y_n]</span>，可以看出 <span class="tex-math">\Delta</span> 由双齐次多项式组 <span class="tex-math">\{X_i Y_j - X_j Y_i\}_{i, j \in \{0, \dots, n\}}</span> 定义，故 <span class="tex-math">\Delta</span> 为闭集。（5分）</p>
<p><span style="color: red!75!black">或 <span class="tex-math">\Delta</span> 为 <span class="tex-math">\mathbb{P}^n \xrightarrow{\mathrm{Id}} \mathbb{P}^n</span> 的像集（Graph），可由已知结论“射影态射的像为闭集”得 <span class="tex-math">\Delta</span> 为闭集。</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>注意到 <span class="tex-math">U \cap V \longrightarrow U \times V</span>，<span class="tex-math">x \longmapsto (x, x)</span> 诱导了 <span class="tex-math">U \cap V \cong \Delta \cap (U \times V)</span>。（5分）</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>证明：显然，<span class="tex-math">\operatorname{Im}(\gamma_1) \subseteq \ker(\gamma_2)</span>。（4分）</p>
<p>另一方面，设 <span class="tex-math">\left(\dfrac{m_1}{f_1^{k_1}}, \dots, \dfrac{m_n}{f_n^{k_n}}\right) \in \ker(\gamma_2)</span>，则 <span class="tex-math">\forall\, i, j</span>，<span class="tex-math">\dfrac{m_i}{f_i^{k_i}} - \dfrac{m_j}{f_j^{k_j}} = 0 \in M_{f_i f_j}</span>，即 <span class="tex-math">\exists\, t_{ij}</span>，使得 <span class="tex-math">(f_i f_j)^{t_{ij}}(f_j^{k_j} m_i - f_i^{k_i} m_j) = 0 \in M</span>。利用 <span class="tex-math">D(f_i) = D(f_i^e)</span>（<span class="tex-math">\forall\, e \in \mathbb{Z}_+</span>），可以把上式简化为 <span class="tex-math">\left(\dfrac{m_i}{f_i}\right) \in \ker(\gamma_2)</span>，且 <span class="tex-math">f_j m_i = f_i m_j</span>。（5分）</p>
<p>由于 <span class="tex-math">\bigcup D(f_i) = X</span>，则 <span class="tex-math">\exists\, h_i \in A</span>，使得 <span class="tex-math">1 = \sum_{i=1}^n h_i f_i</span>。（5分）</p>
<p>令 <span class="tex-math">m = \sum h_i m_i</span>，则 <span class="tex-math">f_j m = \sum f_j h_i m_i = \sum f_i h_i m_j = m_j</span>，即 <span class="tex-math">m = \dfrac{m_j}{f_j} \in M_{f_j}</span>。（1分）</p>
<p>（详细可见第九周作业答案与 Hartshorne 2.3 章节 Prop 2.2 的证明）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\mathbb{Z}[x]/(x, p) \cong \mathbb{Z}/(p)</span> 是一个域，于是 <span class="tex-math">Q</span> 为极大理想，对应着 <span class="tex-math">X</span> 上的一个闭点。（3分）</p>
<p><span class="tex-math">(0)</span> 非闭，<span class="tex-math">\overline{\{(0)\}} = X</span>；<span class="tex-math">(x)</span> 非闭，<span class="tex-math">\overline{\{(x)\}} \cong \operatorname{Spec} \mathbb{Z}[x]/(x) = \operatorname{Spec} \mathbb{Z}</span>（其他的也可以）。（3分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">D(x) \subseteq V</span>，<span class="tex-math">D(p) \subseteq V</span>，<span class="tex-math">V = D(x) \cup D(p)</span>。<span class="tex-math">\mathcal{O}_X(D(x)) = \mathbb{Z}[x]_x</span>，<span class="tex-math">\mathcal{O}_X(D(p)) = \mathbb{Z}[x]_p</span>，且 <span class="tex-math">\mathbb{Z}[x]_x \cap \mathbb{Z}[x]_p = \mathbb{Z}[x]</span>。根据层的粘合条件，<span class="tex-math">\mathcal{O}_X(V) = \mathbb{Z}[x]</span>。（3分）</p>
<p>若 <span class="tex-math">V</span> 是仿射代数簇，则由于 <span class="tex-math">i : V \to X</span> 诱导 <span class="tex-math">i^* : \mathcal{O}_X(X) \to \mathcal{O}_X(V)</span> 的同构，根据作业 4.1 得 <span class="tex-math">X \cong V</span>，这与 <span class="tex-math">i</span> 为开嵌入矛盾，于是 <span class="tex-math">V</span> 不是仿射代数簇。（1分）</p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">C = (C \cap U_0) \cup (C \cap U_1)</span>，<span class="tex-math">U_0 = \{X \neq 0\}</span>，<span class="tex-math">U_1 = \{Y \neq 0\}</span>。（7分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>记 <span class="tex-math">A = \dfrac{k[x, y]}{(f(x, y))}</span>，则 <span class="tex-math">\Omega_{C/k}|_U = \left(\dfrac{A\,\mathrm{d}x \oplus A\,\mathrm{d}y}{(f_x\,\mathrm{d}x + f_y\,\mathrm{d}y)}\right)^{\!\sim}</span>。需求 <span class="tex-math">\omega = g_1\,\mathrm{d}x + g_2\,\mathrm{d}y</span> 使（7分） <span class="tex-math tex-display">V\!\left(\begin{vmatrix} f_x &amp; f_y \\ g_1 &amp; g_2 \end{vmatrix},\, f\right) = \varnothing.</span> <span style="color: red!75!black">此时 <span class="tex-math">A\,\mathrm{d}x \oplus A\,\mathrm{d}y = A \cdot (f_x\,\mathrm{d}x + f_y\,\mathrm{d}y) \oplus A \cdot \omega</span>。</span></p>
<p>由 <span class="tex-math">f(x, y) = 0</span> 定义了光滑曲线，可得 <span class="tex-math">V(f_x, f_y, f) = \varnothing</span>。由 Hilbert 零点定理，可知 <span class="tex-math">\exists\, u, v \in k[x, y]</span> 使 <span class="tex-math">u f_x + v f_y \equiv 1 \pmod{(f)}</span>，可令 <span class="tex-math">\omega = -v\,\mathrm{d}x + u\,\mathrm{d}y</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">C</span> 的奇点为 <span class="tex-math">[0, 0, 1]</span>。此时 <span class="tex-math">f(x, y) = F(x, y, 1)</span> 不含非平凡线性部分，可设 <span class="tex-math">f(x, y) = g_2(x, y) + g_3(x, y)</span>，其中 <span class="tex-math">g_2, g_3 \in k[x, y]</span> 分别为齐次 <span class="tex-math">2</span> 次、<span class="tex-math">3</span> 次多项式。（6分）</p>
<div class="minipage">
<p>因为 <span class="tex-math">\mathbb{P}^1</span> 为光滑射影曲线，<span class="tex-math">C</span> 为射影曲线，要构造 <span class="tex-math">\mathbb{P}^1</span> 到 <span class="tex-math">C</span> 的双有理<u>态射</u>，只需构造双有理<u>映射</u> <span class="tex-math">\phi : \mathbb{A}^1 \dashrightarrow C</span>。</p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/algebraic-geometry/2025-fall-final-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>将 <span class="tex-math">x = \lambda y</span> 代入 <span class="tex-math">f(x, y) = 0</span>，得 <span class="tex-math">f(\lambda y, y) = a y^2 (y - h(\lambda))</span>，<span class="tex-math">h(\lambda) \in k[\lambda]</span><span class="exam-errata">（勘误：一般情形下 <span class="tex-math">a</span> 依赖于 <span class="tex-math">\lambda</span> 且 <span class="tex-math">h(\lambda)=-g_2(\lambda,1)/g_3(\lambda,1)\in k(\lambda)</span>，而非必属 <span class="tex-math">k[\lambda]</span>）</span>。</p>
<p>令 <span class="tex-math tex-display">\begin{align*}
      \phi &amp;: \mathbb{A}^1 \dashrightarrow C \cap \{Z \neq 0\}, &amp; \lambda &amp;\longmapsto \bigl(\lambda h(\lambda),\, h(\lambda)\bigr), \\
      \phi^{-1} &amp;: C \cap \{Z \neq 0\} \dashrightarrow \mathbb{A}^1, &amp; (x, y) &amp;\longmapsto x/y.
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>8.</span></dt>
<dd>
</dd>
</dl>
</div>
