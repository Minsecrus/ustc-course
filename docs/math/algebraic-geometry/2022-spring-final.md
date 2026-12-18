---
title: "2022 年春季学期代数几何进阶期末试卷"
---

# 2022 年春季学期代数几何进阶期末试卷

<div class="exam-links">

[下载 PDF（70 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/algebraic-geometry/pdf/2022-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/algebraic-geometry/latex/2022-spring-final/2022-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<div class="exercise">
<p><strong>习题 1</strong>. </p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><em>设 <span class="tex-math">X</span> 为零维 Noether 概形，证明：<span class="tex-math">X = \{x_1, \cdots, x_n\}</span> 为有限集合，且其上的拓扑为离散拓扑。</em></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><em><span class="tex-math">X</span> 同上，证明：<span class="tex-math">\mathcal{O}_X(X) \simeq \bigoplus_{i=1}^n \mathcal{O}_{X, x_i}</span>。</em></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><em>设 <span class="tex-math">A</span> 为零维 Noether 环，其素理想为 <span class="tex-math">P_1, \cdots, P_n</span>。证明：<span class="tex-math">A \simeq \bigoplus_{i=1}^n A_{P_i}</span>。</em></p>
</dd>
</dl>
</div>
<div class="exercise">
<p><strong>习题 2</strong>.  <em>设 <span class="tex-math">C \simeq V_+(x^2 + y^2 + z^2)</span> 为 <span class="tex-math">\mathbb{P}_{\mathbb{Z}}^2</span> 的闭子概形。试写出 <span class="tex-math">C</span> 上的两个闭点 <span class="tex-math">x_1, x_2</span>，使得态射 <span class="tex-math">C \to \operatorname{Spec}\mathbb{Z}</span> 在 <span class="tex-math">x_1</span> 处光滑，在 <span class="tex-math">x_2</span> 处不光滑。简要说明你的理由。</em></p>
</div>
<div class="exercise">
<p><strong>习题 3</strong>.  <em>设 <span class="tex-math">A</span> 为整环，<span class="tex-math">K</span> 为其分式域，设 <span class="tex-math">x_0 \in X := \operatorname{Spec}A</span>。令 <span class="tex-math">\mathcal{F}</span> 为 <span class="tex-math">X</span> 上如下定义的层： <span class="tex-math tex-display">\mathcal{F}(U) = \begin{cases}
        K, &amp; \text{若}\, x_0 \in U; \\
        0, &amp; \text{若}\, x_0 \notin U.
    \end{cases}</span> <span class="tex-math">\mathcal{F}</span> 以自然的方式看作 <span class="tex-math">\mathcal{O}_X</span>-模层。当 <span class="tex-math">x_0</span> 满足什么条件时 <span class="tex-math">\mathcal{F}</span> 为拟凝聚的 (quasi-coherent)？</em></p>
</div>
<div class="exercise">
<p><strong>习题 4</strong>.  <em>设 <span class="tex-math">k</span> 为域。本题的目标是确定 <span class="tex-math">\mathbb{A}_k^n</span> 和 <span class="tex-math">\mathbb{P}_k^n</span> 的仿射开子集。</em></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><em>证明 <span class="tex-math">\mathbb{A}_k^n</span> 和 <span class="tex-math">\mathbb{P}_k^n</span> 的主开集（不等于 <span class="tex-math">\mathbb{P}_k^n</span>）均为仿射的。</em></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><em>设 <span class="tex-math">X = \bigcup_i^m D(f_i)</span> 为 <span class="tex-math">\mathbb{A}_k^n</span> 的有限个主开集之并。证明 <span class="tex-math">\mathcal{O}_{\mathbb{A}_k^n}(X) = k[T_1, \ldots, T_n]_f</span>，其中 <span class="tex-math">f = \gcd\{f_i\}_i</span>。进而证明 <span class="tex-math">\mathbb{A}_k^n</span> 的仿射开子集均为主开集。</em></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><em>证明 <span class="tex-math">\mathbb{P}_k^n</span> 的维数为 <span class="tex-math">n - 1</span> 的不可约闭子集均为超曲面，即形如 <span class="tex-math">V_+(F)</span>，<span class="tex-math">F</span> 为齐次多项式。</em></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><em>设 <span class="tex-math">X</span> 为 <span class="tex-math">\mathbb{P}_k^n</span> 的仿射开子集。证明 <span class="tex-math">\mathbb{P}_k^n \setminus X</span> 的每个不可约分支均为 <span class="tex-math">n - 1</span> 维的，进而证明 <span class="tex-math">X</span> 为 <span class="tex-math">\mathbb{P}_k^n</span> 的主开集。</em></p>
</dd>
</dl>
</div>
<div class="exercise">
<p><strong>习题 5</strong>.  <em>设 <span class="tex-math">n \ge 2</span> 为正整数，<span class="tex-math">N := n^2 - 1</span>。令 <span class="tex-math">\mathbb{A}^N := \operatorname{Spec}\mathbb{Z}[x_1, \cdots, x_N]</span> 为 <span class="tex-math">N</span> 维仿射空间，<span class="tex-math">\operatorname{SL}_n := \operatorname{Spec}\mathbb{Z}[\{x_{i,j}\}_{1 \le i,j \le n}]/(\det(x_{i,j}) - 1)</span> 为 <span class="tex-math">n</span> 阶特殊线性群概形。</em></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><em>证明存在 <span class="tex-math">\operatorname{SL}_n(\mathbb{F}_p) := \operatorname{Mor}(\operatorname{Spec}\mathbb{F}_p, \operatorname{SL}_n)</span> 与 <span class="tex-math">\mathbb{F}_p</span> 上 <span class="tex-math">n</span> 阶特殊线性群（即 <span class="tex-math">\mathbb{F}_p</span> 上行列式为 <span class="tex-math">1</span> 的 <span class="tex-math">n \times n</span> 方阵形成的群）之间的双射。</em></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><em>证明对几乎所有的素数 <span class="tex-math">p</span>，<span class="tex-math">\# \operatorname{SL}_n(\mathbb{F}_p) \neq \# \mathbb{A}^N(\mathbb{F}_p)</span>，其中 <span class="tex-math">\# S</span> 代表集合 <span class="tex-math">S</span> 中的元素个数。</em></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><em>证明：如果存在概形同构 <span class="tex-math">\operatorname{SL}_n \times_{\mathbb{Z}} \mathbb{Q} \cong \mathbb{A}^N \times_{\mathbb{Z}} \mathbb{Q}</span>，那么存在正整数 <span class="tex-math">M \neq 1</span> 使得 <span class="tex-math">\operatorname{SL}_n \times_{\mathbb{Z}} \mathbb{Z}[1/M] \cong \mathbb{A}^N \times_{\mathbb{Z}} \mathbb{Z}[1/M]</span>。</em></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><em>证明 <span class="tex-math">\operatorname{SL}_n \times_{\mathbb{Z}} \mathbb{Q}</span> 与 <span class="tex-math">\mathbb{A}^N \times_{\mathbb{Z}} \mathbb{Q}</span> 作为概形不同构。</em></p>
</dd>
</dl>
</div>
<div class="exercise">
<p><strong>习题 6</strong>.  <em>设 <span class="tex-math">k</span> 为代数封闭域，<span class="tex-math">C</span> 为 <span class="tex-math">k</span> 上的不可约射影曲线（即 <span class="tex-math">C \to \operatorname{Spec}k</span> 为射影 (projective) 态射，且 <span class="tex-math">C</span> 为不可约的一维概形），<span class="tex-math">X</span> 为分离的 (seperated) <span class="tex-math">k</span>-概形。设 <span class="tex-math">f : C \to X</span> 为 <span class="tex-math">k</span>-概形态射，并且 <span class="tex-math">f</span> 不是常值态射（即 <span class="tex-math">f</span> 的像不是一个点）。我们的目标是证明 <span class="tex-math">f</span> 为仿射态射 (affine morphism)。</em></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><em>证明 <span class="tex-math">f</span> 为闭映射。</em></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><em>证明 <span class="tex-math">f</span> 的每个纤维均为有限集。</em></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><em>设 <span class="tex-math">Z</span> 为 <span class="tex-math">C</span> 的有限子集，证明：存在 <span class="tex-math">Z</span> 在 <span class="tex-math">C</span> 中的开领域 <span class="tex-math">W</span>，存在 <span class="tex-math">z_1, z_2 \in Z</span>，以及 <span class="tex-math">g \in \mathcal{O}_C(W)</span>，使得 <span class="tex-math">g(z_1) = 0,\ g(z_2) \neq 0</span>。</em></p>
<p><em><strong>提示：</strong>利用 <span class="tex-math">C \subset \mathbb{P}_k^n</span>。</em></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><em>设 <span class="tex-math">U</span> 为 <span class="tex-math">X</span> 的仿射开子集，令 <span class="tex-math">V := \operatorname{Spec}f_* \mathcal{O}_C(U)</span>。证明：<span class="tex-math">f|_{f^{-1}(U)} : f^{-1}(U) \to U</span> 等于以下复合态射： <span class="tex-math tex-display">f^{-1}(U) \to V \to U.</span> 将态射 <span class="tex-math">f^{-1}(U) \to V</span> 记为 <span class="tex-math">g</span>。证明 <span class="tex-math">g</span> 诱导层的同构：<span class="tex-math">\mathcal{O}_V \xrightarrow{\;\sim\;} g_* \mathcal{O}_{f^{-1}(U)}</span>。</em></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><em>证明 <span class="tex-math">f^{-1}(U) \to V</span> 为同构，进而证明 <span class="tex-math">f</span> 为仿射态射。</em></p>
</dd>
</dl>
</div>
</div>
