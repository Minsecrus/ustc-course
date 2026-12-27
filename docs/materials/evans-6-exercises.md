---
pageClass: material-page
title: "Evans 第 6 章习题解答　二阶线性椭圆方程"
---

# Evans 第 6 章习题解答　二阶线性椭圆方程

<div class="exam-links">

[全部资料](/materials/) · [微分方程 2（现代偏微分方程）](/math/modern-pde/) · [配套课程笔记](/materials/evans-6) · [下载 PDF（157 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/notes/pdf/evans-6-exercises.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/notes/evans-6-exercises.tex)

</div>

> **习题解答**　习题 6.1–6.15，涉及弱解、椭圆正则性和最大值原理。 据 zhangjy9610.me 收录的 USTC 学习资料排印。

## 习题与解答

<div class="exam-body" v-pre>
<p>本节假设 <span class="tex-math">L</span> 一致椭圆，<span class="tex-math">U \subset \mathbb{R}^n</span> 为有界开集，<span class="tex-math">\partial U \in C^\infty</span>。</p>
</div>

### 习题 6.1

<div class="exam-body" v-pre>
<p>考虑带位势 <span class="tex-math">c</span> 的 Laplace 方程 <span class="tex-math tex-display">\begin{equation}
  -\Delta u + c u = 0 \tag{$*$}
\end{equation}</span> 和散度形式的方程 <span class="tex-math tex-display">\begin{equation}
  -\operatorname{div}(a Dv) = 0, \qquad a \geqslant 0. \tag{$**$}
\end{equation}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：若 <span class="tex-math">u</span> 为 <span class="tex-math">(*)</span> 的解，<span class="tex-math">w &gt; 0</span> 也是 <span class="tex-math">(*)</span> 的解，则 <span class="tex-math">v = \dfrac{u}{w}</span> 是 <span class="tex-math">(**)</span> 的解（<span class="tex-math">a = w^2</span>）。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>反之，若 <span class="tex-math">v</span> 是 <span class="tex-math">(**)</span> 的解，则 <span class="tex-math">u = v a^{\frac{1}{2}}</span> 是 <span class="tex-math">(*)</span> 的解（对某个位势 <span class="tex-math">c</span>）。</p>
</dd>
</dl>
<p><strong>证明：</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>由已知，<span class="tex-math">-\Delta u + c u = 0</span>，<span class="tex-math">-\Delta w + c w = 0</span>。令 <span class="tex-math">v = \dfrac{u}{w}</span>，则 <span class="tex-math tex-display">\partial_i v = \frac{\partial_i u \cdot w - u \cdot \partial_i w}{w^2}.</span> 取 <span class="tex-math">a = w^2</span>，则 <span class="tex-math">a \partial_i v = \partial_i u \cdot w - \partial_i w \cdot u</span>。于是 <span class="tex-math tex-display">\begin{align*}
      \operatorname{div}(a Dv)
      &amp;= \sum_{i=1}^n \partial_i (\partial_i u \cdot w - \partial_i w \cdot u) \\
      &amp;= \sum_{i=1}^n (\partial_i \partial_i u \cdot w + \partial_i u \, \partial_i w - \partial_i w \, \partial_i u - \partial_i \partial_i w \cdot u) \\
      &amp;= \Delta u \cdot w - \Delta w \cdot u \\
      &amp;= c u w - c u w = 0.
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">-\operatorname{div}(a Dv) = 0</span>，则 <span class="tex-math tex-display">\sum_{i=1}^n \partial_i (a \partial_i v) = 0 \implies \sum_{i=1}^n \partial_i a \cdot \partial_i v + a \sum_{i=1}^n \partial_i \partial_i v = 0.</span> 由此计算得 <span class="tex-math tex-display">\begin{align*}
      -\Delta u + c u
      &amp;\underset{u = a^{\frac{1}{2}} v}{=} -\sum_{i=1}^n \partial_i \bigl(\partial_i (v a^{\frac{1}{2}})\bigr) + c v a^{\frac{1}{2}} \\
      &amp;= c v a^{\frac{1}{2}} - \sum_{i=1}^n \partial_i \Bigl(\partial_i v \cdot a^{\frac{1}{2}} + \frac{1}{2} a^{-\frac{1}{2}} \partial_i a \cdot v\Bigr) \\
      &amp;= c v a^{\frac{1}{2}} - \sum_{i=1}^n \Bigl(\partial_i \partial_i v \cdot a^{\frac{1}{2}} + \partial_i v \cdot \frac{1}{2} a^{-\frac{1}{2}} \partial_i a + \frac{1}{2} a^{-\frac{1}{2}} \partial_i a \, \partial_i v \\
      &amp;\qquad\qquad\qquad\quad + \bigl(\partial_i \partial_i (a^{\frac{1}{2}})\bigr) v\Bigr) \\
      &amp;= c v a^{\frac{1}{2}} - a^{-\frac{1}{2}} \cdot \underbrace{\sum_{i=1}^n (\partial_i a \, \partial_i v + a \, \partial_i \partial_i v)}_{=\,0} - \sum_{i=1}^n \bigl(\partial_i \partial_i a^{\frac{1}{2}}\bigr) v \\
      &amp;= v \bigl(c a^{\frac{1}{2}} - \Delta \sqrt{a}\bigr).
\end{align*}</span> 取 <span class="tex-math">c = \dfrac{\Delta \sqrt{a}}{\sqrt{a}}</span> 即可。</p>
</dd>
</dl>
</div>

### 习题 6.2

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">Lu = -\displaystyle\sum_{i,j=1}^n \partial_j (a^{ij} \partial_i u) + c u</span>。证明：存在常数 <span class="tex-math">\mu &gt; 0</span>，s.t. 在 <span class="tex-math">c(x) \geqslant -\mu</span>（<span class="tex-math">x \in U</span>）的条件下，<span class="tex-math">B[\cdot, \cdot]</span> 满足 Lax–Milgram 定理条件。</p>
<p><strong>证明：</strong> 对任意 <span class="tex-math">u, v \in H_0^1(U)</span>，双线性型为 <span class="tex-math tex-display">B[u, v] = \int_U \biggl(\sum_{i,j=1}^n a^{ij} \partial_i u \, \partial_j v + c u v\biggr) \,\mathrm{d}x.</span></p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p>有界性： <span class="tex-math tex-display">\begin{align*}
      |B[u, v]|
      &amp;\leqslant \sum_{i,j=1}^n \|a^{ij}\|_{L^\infty} \int_U |\partial_i u| \, |\partial_j v| \,\mathrm{d}x + \|c\|_{L^\infty} \int_U |u| \cdot |v| \,\mathrm{d}x \\
      &amp;\overset{\text{H\"older}}{\leqslant} C \bigl(\|Du\|_{L^2} \|Dv\|_{L^2} + \|u\|_{L^2} \|v\|_{L^2}\bigr) \\
      &amp;\leqslant C \|u\|_{H_0^1} \|v\|_{H_0^1}.
\end{align*}</span></p>
</dd>
<dt><span>②</span></dt>
<dd>
<p>强制性： <span class="tex-math tex-display">\begin{align*}
      B[u, u]
      &amp;= \int_U \biggl(\sum_{i,j=1}^n a^{ij} \partial_i u \, \partial_j u + c u^2\biggr) \,\mathrm{d}x \\
      &amp;\overset{L\text{ 一致椭圆}}{\geqslant} \theta \|Du\|_{L^2}^2 + \int_U c u^2 \,\mathrm{d}x \\
      &amp;= \theta \|Du\|_{L^2}^2 + \int_U (c + \mu + \varepsilon) u^2 \,\mathrm{d}x - (\mu + \varepsilon) \int_U u^2 \,\mathrm{d}x.
\end{align*}</span> 由 Poincaré 不等式：<span class="tex-math">\forall u \in H_0^1(U)</span>，<span class="tex-math">\exists C' &gt; 0</span>，使得 <span class="tex-math">\|u\|_{L^2} \leqslant C' \|Du\|_{L^2}</span>，故 <span class="tex-math tex-display">B[u, u] \geqslant \theta \|Du\|_{L^2}^2 + \int_U (c + \mu + \varepsilon) u^2 \,\mathrm{d}x - (\mu + \varepsilon)(C')^2 \|Du\|_{L^2}^2.</span> 取 <span class="tex-math">(\mu + \varepsilon)(C')^2 = \dfrac{\theta}{2}</span>（<span class="tex-math">\varepsilon</span> 充分小），于是 <span class="tex-math tex-display">\begin{align*}
      \text{上式}
      &amp;\geqslant \frac{\theta}{2} \|Du\|_{L^2}^2 = \frac{\theta}{4} \|Du\|_{L^2}^2 + \frac{\theta}{4} \|Du\|_{L^2}^2 \\
      &amp;\overset{\text{Poincar\'e}}{\geqslant} \frac{\theta}{4} \|Du\|_{L^2}^2 + \frac{\theta}{4} \frac{1}{(C')^2} \|u\|_{L^2}^2 \\
      &amp;\geqslant \min\left\{\frac{\theta}{4},\, \frac{\theta}{4(C')^2}\right\} \|u\|_{H_0^1}^2.
\end{align*}</span></p>
</dd>
</dl>
</div>

### 习题 6.3

<div class="exam-body" v-pre>
<p><span class="tex-math">u \in H_0^2(U)</span> 是如下边值问题 <span class="tex-math tex-display">\begin{cases}
    \Delta^2 u = f &amp; \text{in } U, \\[4pt]
    u = \dfrac{\partial u}{\partial \nu} = 0 &amp; \text{on } \partial U
  \end{cases}</span> 的弱解，若 <span class="tex-math tex-display">\int_U \Delta u \, \Delta v \,\mathrm{d}x = \int_U f v \,\mathrm{d}x, \qquad \forall v \in H_0^2(U).</span> 今给定 <span class="tex-math">f \in L^2(U)</span>，证明该方程存在唯一弱解。</p>
<p><strong>证明：</strong> 令 <span class="tex-math">B[u, v] = \displaystyle\int_U \Delta u \, \Delta v \,\mathrm{d}x</span>。</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p>有界性： <span class="tex-math tex-display">\begin{align*}
      |B[u, v]|
      &amp;\leqslant \int_U |\Delta u| \cdot |\Delta v| \,\mathrm{d}x \\
      &amp;\overset{\text{H\"older}}{\leqslant} C \|D^2 u\|_{L^2} \|D^2 v\|_{L^2} \\
      &amp;\leqslant C' \|u\|_{H_0^2} \|v\|_{H_0^2}.
\end{align*}</span> （对 <span class="tex-math">u, v \in H_0^2(U)</span>，由 Poincaré 不等式知，<span class="tex-math">\|u\|_{L^2}, \|Du\|_{L^2}</span> 由 <span class="tex-math">\|D^2 u\|_{L^2}</span> 控制。）</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p>强制性：先设 <span class="tex-math">u \in C_c^\infty(U)</span>，则 <span class="tex-math tex-display">\begin{align*}
      B[u, u]
      &amp;= \int_U \Delta u \, \Delta u \,\mathrm{d}x \\
      &amp;= \sum_{j,k=1}^n \int_U \partial_j^2 u \, \partial_k^2 u \,\mathrm{d}x \\
      &amp;\overset{\text{分部积分}}{=} -\sum_{j,k=1}^n \int_U \partial_j u \cdot \partial_j \partial_k^2 u \,\mathrm{d}x \\
      &amp;\underset{\partial_j \partial_k^2 = \partial_k(\partial_j \partial_k)}{\overset{\text{再分部积分}}{=}} \sum_{j,k=1}^n \int_U (\partial_j \partial_k u)^2 \,\mathrm{d}x = \|D^2 u\|_{L^2}^2 \\
      &amp;\underset{\text{Poincar\'e}}{\geqslant} C \bigl(\|D^2 u\|_{L^2}^2 + \|u\|_{L^2}^2 + \|Du\|_{L^2}^2\bigr) \\
      &amp;= C \|u\|_{H_0^2(U)}^2.
\end{align*}</span> 对一般的 <span class="tex-math">u \in H_0^2(U)</span>，<span class="tex-math">\exists \{u_n\} \subset C_c^\infty(U)</span> s.t. <span class="tex-math">\|u_n - u\|_{H_0^2(U)} \to 0</span>，故 <span class="tex-math">\|u_n\|_{H_0^2} \to \|u\|_{H_0^2}</span>。又 <span class="tex-math tex-display">\bigl|\|\Delta u_n\|_{L^2} - \|\Delta u\|_{L^2}\bigr| \leqslant \|\Delta(u_n - u)\|_{L^2} \leqslant C \|D^2(u_n - u)\|_{L^2} \to 0,</span> 故 <span class="tex-math">\|\Delta u_n\|_{L^2}^2 \to \|\Delta u\|_{L^2}^2</span>。因此 <span class="tex-math tex-display">B[u, u] \geqslant C \|u\|_{H_0^2(U)}^2 \qquad \text{对 } u \in H_0^2(U) \text{ 成立。}</span></p>
</dd>
</dl>
<p>那么由 ①②，据 Lax–Milgram 定理知，给定 <span class="tex-math">f \in L^2(U)</span>，<span class="tex-math">\exists!\, u \in H_0^2(U)</span>，s.t. <span class="tex-math">\forall v \in H_0^2(U)</span>，<span class="tex-math">B[u, v] = (f, v)_{L^2}</span>。</p>
</div>

### 习题 6.4

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">U</span> 连通，称 <span class="tex-math">u \in H^1(U)</span> 是 Neumann 边值问题 <span class="tex-math tex-display">\begin{cases}
    -\Delta u = f &amp; \text{in } U, \\[4pt]
    \dfrac{\partial u}{\partial \nu} = 0 &amp; \text{on } \partial U
  \end{cases}</span> 的弱解，是指：<span class="tex-math">\forall v \in H^1(U)</span>，成立 <span class="tex-math tex-display">\int_U \nabla u \cdot \nabla v \,\mathrm{d}x = \int_U f v \,\mathrm{d}x.</span> 现设 <span class="tex-math">f \in L^2(U)</span>，证明：上述方程弱解存在 <span class="tex-math">\iff \displaystyle\int_U f \,\mathrm{d}x = 0</span>。</p>
<p><strong>证明：</strong> (<span class="tex-math">\implies</span>) 令 <span class="tex-math">v = 1</span> 即可得 <span class="tex-math">\displaystyle\int_U f \,\mathrm{d}x = 0</span>。</p>
<p>(<span class="tex-math">\Longleftarrow</span>) 令 <span class="tex-math">B[u, v] = \displaystyle\int_U \nabla u \cdot \nabla v \,\mathrm{d}x</span>，定义 <span class="tex-math tex-display">H_\sigma^1(U) = \left\{ u \in H^1(U) \;\middle|\; \int_U u \,\mathrm{d}x = 0 \right\}.</span></p>
<p><strong>Step 1</strong>：<span class="tex-math">H_\sigma^1(U)</span> 为 Hilbert 空间，内积为 <span class="tex-math">B[\cdot, \cdot]</span>。</p>
<p>实际上，<span class="tex-math">\ell : H^1(U) \to \mathbb{R}</span>，<span class="tex-math">u \mapsto \displaystyle\int_U u \,\mathrm{d}x</span> 作为 <span class="tex-math">H^1(U)</span> 上的连续线性泛函，满足 <span class="tex-math">H_\sigma^1(U) = \ell^{-1}(0)</span>。而 <span class="tex-math">\{0\} \subseteq \mathbb{R}</span> 闭，<span class="tex-math">\therefore \ell^{-1}(\{0\})</span> 闭 <span class="tex-math">\implies H_\sigma^1(U)</span> 为 <span class="tex-math">H^1(U)</span> 的闭子空间，从而是 Hilbert 空间。</p>
<p>检验 <span class="tex-math">B[\cdot, \cdot]</span> 为内积：双线性易见。只需证 <span class="tex-math">B[u, u] = 0 \iff u = 0</span> in <span class="tex-math">H_\sigma^1</span>。实际上，由 <span class="tex-math">U</span> 连通，据 Poincaré 不等式： <span class="tex-math tex-display">\|u - \langle u \rangle_U\|_{L^2} \leqslant C \|\nabla u\|_{L^2} = C \sqrt{B[u, u]} = 0 \overset{\langle u \rangle_U = 0}{\Longrightarrow} u = 0 \quad \text{a.e.} \qquad \checkmark</span></p>
<p><strong>Step 2</strong>：由 Riesz 表示定理，<span class="tex-math">\forall f \in L^2(U)</span> 且 <span class="tex-math">\displaystyle\int_U f \,\mathrm{d}x = 0</span>，<span class="tex-math">\exists!\, u_f \in H_\sigma^1(U)</span>，s.t. <span class="tex-math">\forall v \in H_\sigma^1(U)</span>， <span class="tex-math tex-display">\int_U \nabla u_f \cdot \nabla v \,\mathrm{d}x = B[u_f, v] = (f, v).</span></p>
<p><strong>Step 3</strong>：<span class="tex-math">\forall v \in H^1(U)</span>，<span class="tex-math">v - \langle v \rangle_U \in H_\sigma^1(U)</span>。故由 Step 2 知，给定 <span class="tex-math">f \in L^2</span>，<span class="tex-math">\exists!\, u_f \in H_\sigma^1 \subset H^1</span>，s.t. <span class="tex-math tex-display">(f, v - \langle v \rangle_U) = \int_U \nabla u_f \cdot \nabla(v - \langle v \rangle_U) \,\mathrm{d}x = \int_U \nabla u_f \cdot \nabla v \,\mathrm{d}x.</span> 而 <span class="tex-math">\displaystyle\int_U f \,\mathrm{d}x = 0</span>，<span class="tex-math">\therefore \displaystyle\int_U f v \,\mathrm{d}x = \int_U \nabla u_f \cdot \nabla v \,\mathrm{d}x</span>。证毕！</p>
</div>

### 习题 6.5

<div class="exam-body" v-pre>
<p>设 <span class="tex-math tex-display">\begin{cases}
    -\Delta u = f &amp; \text{in } U, \\[4pt]
    u + \dfrac{\partial u}{\partial \nu} = 0 &amp; \text{on } \partial U,
  \end{cases}</span> 如何定义该方程的 <span class="tex-math">H^1(U)</span> 弱解？若给定 <span class="tex-math">f \in L^2(U)</span>，如何证明解的存在唯一性？</p>
<p><strong>证明：</strong> 令 <span class="tex-math tex-display">B[u, v] = \int_U \nabla u \cdot \nabla v \,\mathrm{d}x + \int_{\partial U} \operatorname{Tr}u \cdot \operatorname{Tr}v \,\mathrm{d}\mathcal{H}^{n-1}, \qquad \forall u, v \in H^1(U).</span> （称 <span class="tex-math">u \in H^1(U)</span> 为该方程的弱解，是指对所有 <span class="tex-math">v \in H^1(U)</span>，有 <span class="tex-math">B[u, v] = \displaystyle\int_U f v \,\mathrm{d}x</span>。）</p>
<p><span class="tex-math">*</span> 为何如此定义？若 <span class="tex-math">u, v \in C^\infty(U)</span>，则 <span class="tex-math tex-display">\begin{align*}
    \int_U (-\Delta u) \cdot v \,\mathrm{d}x
    &amp;\overset{\text{分部积分}}{=} \int_U \nabla u \cdot \nabla v \,\mathrm{d}x - \int_{\partial U} v \cdot \nabla u \cdot \vec{\nu} \,\mathrm{d}\mathcal{H}^{n-1} \\
    &amp;= \int_U \nabla u \cdot \nabla v \,\mathrm{d}x - \int_{\partial U} v \cdot \frac{\partial u}{\partial \nu} \,\mathrm{d}\mathcal{H}^{n-1} \\
    &amp;\overset{-\frac{\partial u}{\partial \nu} = u \text{ on } \partial U}{=} \int_U \nabla u \cdot \nabla v \,\mathrm{d}x + \int_{\partial U} u \cdot v \,\mathrm{d}\mathcal{H}^{n-1},
\end{align*}</span> 符合我们的定义。</p>
<p>下面检验 Lax–Milgram 定理的条件即可。</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p><span class="tex-math">|B[u, v]| \leqslant C \|u\|_{H^1} \|v\|_{H^1}</span> 显见（<span class="tex-math">\int_{\partial U}</span> 项用迹定理即可）。</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p>下证：<span class="tex-math">\exists \beta &gt; 0</span>，使得 <span class="tex-math tex-display">B[u, u] = \int_U \nabla u \cdot \nabla u \,\mathrm{d}x + \int_{\partial U} (\operatorname{Tr}u)^2 \,\mathrm{d}\mathcal{H}^{n-1} \geqslant \beta \|u\|_{H^1(U)}^2.</span> 若不然，则 <span class="tex-math">\forall n \in \mathbb{Z}_+</span>，<span class="tex-math">\exists u_n \in H^1(U)</span> with <span class="tex-math">\|u_n\|_{H^1(U)} = 1</span>，s.t. <span class="tex-math tex-display">n \cdot B[u_n, u_n] &lt; \|u_n\|_{H^1(U)}^2 = 1 \implies B[u_n, u_n] &lt; \frac{1}{n}.</span> 由于 <span class="tex-math">\{u_n\} \subset H^1(U)</span> 一致有界，由 Banach–Alaoglu 定理，<span class="tex-math">\exists</span> 子列 <span class="tex-math">u_{n_k} \rightharpoonup u \in H^1(U)</span> in <span class="tex-math">H^1(U)</span>（注：<span class="tex-math">u \in H^1(U)</span> 由 <span class="tex-math">H^1(U)</span> 自反保证；此处弱收敛是指 <span class="tex-math">u_{n_k} \rightharpoonup u</span> in <span class="tex-math">L^2</span>，<span class="tex-math">\nabla u_{n_k} \rightharpoonup \nabla u</span> in <span class="tex-math">L^2</span>）。</p>
<p>而 <span class="tex-math">H^1(U) \hookrightarrow\hookrightarrow L^2(U)</span>，故 <span class="tex-math">u_{n_k} \to u</span> in <span class="tex-math">L^2(U)</span>。但 <span class="tex-math tex-display">\|\nabla u_{n_k}\|_{L^2}^2 \leqslant B[u_{n_k}, u_{n_k}] \leqslant \frac{1}{n_k} \to 0 \qquad \text{as } k \to \infty,</span> <span class="tex-math tex-display">\|\nabla u\|_{L^2}^2 \leqslant \liminf_{k \to \infty} \|\nabla u_{n_k}\|_{L^2}^2 = 0 \implies \nabla u = 0 \quad \text{a.e.}</span> 故现在有 <span class="tex-math">u_{n_k} \to u</span> in <span class="tex-math">H^1</span> <span class="tex-math">\implies \|u\|_{H^1} = 1</span>。而 <span class="tex-math">\nabla u = 0</span> 表明 <span class="tex-math">u</span> 在 <span class="tex-math">U</span> 的每个连通分支中为常数。但由迹定理， <span class="tex-math tex-display">\begin{align*}
      \|\operatorname{Tr}u\|_{L^2(\partial U)}
      &amp;\leqslant \|\operatorname{Tr}(u - u_{n_k})\|_{L^2(\partial U)} + \|\operatorname{Tr}u_{n_k}\|_{L^2(\partial U)} \\
      &amp;\leqslant \|\operatorname{Tr}\| \cdot \|u - u_{n_k}\|_{H^1} + \sqrt{\frac{1}{n_k}} \to 0 \qquad \text{as } k \to \infty,
\end{align*}</span> <span class="tex-math">\implies u = 0</span> on <span class="tex-math">\partial U</span> <span class="tex-math">\implies u = 0</span> in <span class="tex-math">U</span>（这是因为 <span class="tex-math">\operatorname{Tr}u = 0</span> on <span class="tex-math">\partial U</span>，用零迹定理知 <span class="tex-math">u \in H_0^1(U)</span>，再用 Poincaré 不等式 <span class="tex-math">\|u\|_{L^2} \leqslant C \|Du\|_{L^2} = 0</span>），与 <span class="tex-math">\|u\|_{H^1} = 1</span> 矛盾！</p>
</dd>
</dl>
<p>①② 证完后，由 Lax–Milgram 定理即可得结论。</p>
</div>

### 习题 6.6

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">U</span> 连通，<span class="tex-math">\partial U = \Gamma_1 \sqcup \Gamma_2</span>，<span class="tex-math">\Gamma_i</span> 为不交闭集。请定义如下问题 <span class="tex-math tex-display">\begin{cases}
    -\Delta u = f &amp; \text{in } U, \\[2pt]
    u = 0 &amp; \text{on } \Gamma_1, \\[2pt]
    \dfrac{\partial u}{\partial \nu} = 0 &amp; \text{on } \Gamma_2
  \end{cases}</span> 的弱解，并讨论 <span class="tex-math">\exists!</span> 性。</p>
<p><strong>证明：</strong> 猜其形式：先设 <span class="tex-math">u, v \in C^\infty(U)</span>， <span class="tex-math tex-display">-\Delta u = f \implies \int_U (-\Delta u) \cdot v \,\mathrm{d}x = \int_U f v \,\mathrm{d}x.</span> 左边分部积分可得： <span class="tex-math tex-display">\begin{align*}
    \int_U f v \,\mathrm{d}x
    &amp;= -\int_{\partial U} \nabla u \cdot \vec{\nu} \, v \,\mathrm{d}x + \int_U \nabla u \cdot \nabla v \,\mathrm{d}x \\
    &amp;= \int_U \nabla u \cdot \nabla v \,\mathrm{d}x - \int_{\partial U} \frac{\partial u}{\partial \nu} v \,\mathrm{d}x.
\end{align*}</span> <span class="tex-math">\partial U = \Gamma_1 \cup \Gamma_2</span>：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\Gamma_1</span> 上：<span class="tex-math">u = 0</span>，故分部积分时边界项消失；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\Gamma_2</span> 上：<span class="tex-math">\dfrac{\partial u}{\partial \nu} = 0</span>。</p>
</dd>
</dl>
<p><span class="tex-math">\therefore</span> 应定义为 <span class="tex-math">\displaystyle\int_U \nabla u \cdot \nabla v \,\mathrm{d}x = \int_U f v \,\mathrm{d}x</span>，<span class="tex-math">\forall u, v \in H^1(U)</span>。<span class="tex-math">\exists!</span> 性与 <span class="tex-math">[6.5]</span> 类似，略。</p>
<p><strong>注（原件批注）：</strong>此题解法有小问题，应将函数限制为 <span class="tex-math">H^1(U)</span> 中全体在 <span class="tex-math">\Gamma_1</span> 上的迹为 <span class="tex-math">0</span> 的函数，即 <span class="tex-math">H := \{u \in H^1(U) : \operatorname{Tr}u|_{\Gamma_1} = 0\}</span>。可以证明 <span class="tex-math">H</span> 空间上的 Poincaré 不等式，即对任意 <span class="tex-math">u \in H</span>，有 <span class="tex-math">\|u\|_{L^2} \leqslant C \|Du\|_{L^2}</span>。</p>
</div>

### 习题 6.7

<div class="exam-body" v-pre>
<p><span class="tex-math">u \in H^1(\mathbb{R}^n)</span> 紧支，且是 <span class="tex-math">-\Delta u + c(u) = f</span> in <span class="tex-math">\mathbb{R}^n</span> 的弱解，<span class="tex-math">f \in L^2(\mathbb{R}^n)</span>，<span class="tex-math">c(u) \in L^2(\mathbb{R}^n)</span>，<span class="tex-math">c : \mathbb{R}\to \mathbb{R}</span> 光滑，<span class="tex-math">c(0) = 0</span>，<span class="tex-math">c'(x) \geqslant 0</span>。证明：<span class="tex-math">\|D^2 u\|_{L^2} \leqslant C \|f\|_{L^2}</span>。</p>
<p><strong>证明：</strong> <span class="tex-math">u</span> 为 <span class="tex-math">-\Delta u + c(u) = f</span> 的弱解 <span class="tex-math">\implies \forall v \in H^1(\mathbb{R}^n)</span>， <span class="tex-math tex-display">\int_U \bigl(\nabla u \cdot \nabla v + c(u) \cdot v\bigr) \,\mathrm{d}x = \int_U f v \,\mathrm{d}x.</span> 令 <span class="tex-math">v = -D_k^{-h} D_k^h u</span>，<span class="tex-math">0 &lt; |h| \ll 1</span>，则 <span class="tex-math">v \in H^1(\mathbb{R}^n)</span> 且紧支。代入有： <span class="tex-math tex-display">\int_U Du \cdot (-D D_k^{-h} D_k^h u) \,\mathrm{d}x - \int_U c(u) D_k^{-h} D_k^h u \,\mathrm{d}x = -\int f D_k^{-h} D_k^h u \,\mathrm{d}x.</span> 由“<span class="tex-math">D</span> 与 <span class="tex-math">D_k^h</span> 可交换”与“差商形式分部积分”得 <span class="tex-math tex-display">\int_U \Bigl(\underbrace{|D D_k^h u|^2}_{\text{\textcircled{\tiny 1}}} + \underbrace{D_k^h c(u) \cdot D_k^h u}_{\text{\textcircled{\tiny 2}}}\Bigr) \,\mathrm{d}x = -\int f D_k^{-h} D_k^h u \,\mathrm{d}x.</span> 对于 ②： <span class="tex-math tex-display">\begin{align*}
    \text{\textcircled{2}}
    &amp;= \frac{c(u(x + h e_k)) - c(u(x))}{h} D_k^h (u(x)) \\
    &amp;\underset{\exists \xi \in \mathbb{R}}{\overset{\text{中值}}{=}} c'(\xi) \left(\frac{u(x + h e_k) - u(x)}{h}\right)^2 = c'(\xi) |D_k^h u|^2 \geqslant 0.
\end{align*}</span> 因此 <span class="tex-math tex-display">\begin{align*}
    \int_U |D_k^h Du|^2 \,\mathrm{d}x
    &amp;\leqslant -\int f D_k^{-h} D_k^h u \,\mathrm{d}x \\
    &amp;\leqslant \left|\int f D_k^{-h} D_k^h u \,\mathrm{d}x\right| \\
    &amp;\leqslant C \|f\|_{L^2}^2 + \varepsilon\|D_k^{-h} D_k^h u\|_{L^2}^2 \\
    &amp;\leqslant C \|f\|_{L^2}^2 + \varepsilon C \|D_k^h Du\|_{L^2}^2.
\end{align*}</span> 取 <span class="tex-math">\varepsilon&lt; \dfrac{1}{2}</span> 即有 <span class="tex-math tex-display">\int_U |D_k^h Du|^2 \,\mathrm{d}x \lesssim \|f\|_{L^2}^2 \implies D^2 u \in L^2, \qquad \|D^2 u\|_{L^2} \lesssim \|f\|_{L^2}. </span></p>
</div>

### 习题 6.8

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u \in C^\infty(U)</span> 为 <span class="tex-math">Lu = -\displaystyle\sum_{i,j} a^{ij}(x) u_{x_i x_j} = 0</span> 的解，<span class="tex-math">a^{ij}</span> 导数均有界。求证： <span class="tex-math tex-display">\|\nabla u\|_{L^\infty(U)} \leqslant C \bigl(\|\nabla u\|_{L^\infty(\partial U)} + \|u\|_{L^\infty(\partial U)}\bigr).</span></p>
<p><strong>证明：</strong> 令 <span class="tex-math">v = |\nabla u|^2 + \lambda u^2</span>。若能将 <span class="tex-math">\lambda &gt; 0</span> 选取合适，使 <span class="tex-math">Lv \leqslant 0</span>，那么对 <span class="tex-math">v</span> 用弱极大值原理即得。</p>
<p>直接计算：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\partial_{x_i x_j}(u^2) = \partial_{x_i}(2 u u_{x_j}) = 2 u_{x_i} u_{x_j} + 2 u u_{x_i x_j}</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">|\nabla u|^2 = \displaystyle\sum_k (u_{x_k})^2</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\partial_{x_j} |\nabla u|^2 = \displaystyle\sum_k 2 u_{x_k} u_{x_k x_j}</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\partial_{x_i} \partial_{x_j} |\nabla u|^2 = 2 \displaystyle\sum_k (u_{x_k x_i} u_{x_k x_j} + u_{x_k} u_{x_k x_j x_i})</span>。</p>
</dd>
</dl>
<p>下面上下指标表示 Einstein 求和，则 <span class="tex-math tex-display">\begin{align*}
    Lv
    &amp;= -a^{ij} (|\nabla u|^2)_{x_i x_j} - \lambda a^{ij} (u^2)_{x_i x_j} \\
    &amp;= \sum_k \bigl(-2 u_{x_k} a^{ij} (u_{x_k})_{x_i x_j} - 2 a^{ij} u_{x_k x_i} u_{x_k x_j}\bigr) \\
    &amp;\quad - 2\lambda a^{ij} u_{x_i} u_{x_j} - 2\lambda u \cdot \underbrace{a^{ij} u_{x_i x_j}}_{=\,0} \\
    &amp;= -2 \sum_{i,j} a^{ij} \biggl(\sum_k u_{x_k x_i} u_{x_k x_j} + \lambda u_{x_i} u_{x_j}\biggr) - 2 \sum_{k=1}^n u_{x_k} \sum_{i,j=1}^n a^{ij} u_{x_k x_i x_j} \\
    &amp;= -2 \sum_{i,j} a^{ij} (\nabla u)_{x_i} \cdot (\nabla u)_{x_j} - 2\lambda \sum_{i,j} a^{ij} u_{x_i} u_{x_j} \\
    &amp;\quad - 2 \sum_{k=1}^n u_{x_k} \cdot \left(\biggl(\underbrace{\sum_{i,j=1}^n a^{ij} u_{x_i x_j}}_{=\,0}\biggr)_{x_k} - \sum_{i,j=1}^n a^{ij}_{x_k} u_{x_i x_j}\right) \\
    &amp;\overset{L\text{ 一致椭圆}}{\leqslant} -2\theta \sum_{k=1}^n |\nabla u_{x_k}|^2 - 2\lambda\theta |\nabla u|^2 + 2 \sum_k \sum_{i,j} u_{x_k} a^{ij}_{x_k} u_{x_i x_j} \\
    &amp;\leqslant -2\theta \sum_k |\nabla u_{x_k}|^2 - 2\lambda\theta |\nabla u|^2 + C \sum_{i,j,k} |u_{x_i x_j} u_{x_k}| \\
    &amp;\leqslant -2\theta \sum_k |\nabla u_{x_k}|^2 - 2\lambda\theta |\nabla u|^2 + \frac{C}{2\varepsilon} |\nabla^2 u|^2 + \frac{C\varepsilon}{2} |\nabla u|^2.
\end{align*}</span> 取 <span class="tex-math">\varepsilon= \dfrac{C}{4\theta}</span>，上式即得 <span class="tex-math tex-display">Lv \leqslant \left(-2\lambda\theta + \frac{C^2}{8\theta}\right) |\nabla u|^2 \leqslant 0 \qquad (\lambda \text{ 充分大即可}). </span></p>
</div>

### 习题 6.9

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u</span> 是 <span class="tex-math tex-display">\begin{cases}
Lu = -\displaystyle\sum_{i,j=1}^n a^{ij} \partial_{ij} u = f &amp; \text{in } U, \\
u = 0 &amp; \text{on } \partial U
\end{cases}</span> 的光滑解，<span class="tex-math">f</span> 有界。</p>
<p>固定 <span class="tex-math">x^0 \in \partial U</span>，定义 <span class="tex-math">w \in C^2</span> 为 <span class="tex-math">x^0</span> 处的闸函数（barrier），是指 <span class="tex-math tex-display">\begin{cases}
Lw \ge 1 &amp; \text{in } U, \\
w(x^0) = 0, \\
w \ge 0 &amp; \text{on } \partial U.
\end{cases}</span> 证明：<span class="tex-math">|\nabla u(x^0)| \le C \left|\dfrac{\partial w}{\partial n}(x^0)\right|</span>。</p>
<p><strong>证明：</strong> 先对 <span class="tex-math">w</span> 用弱极大值原理，得 <span class="tex-math">\min_{\overline{U}} w = \min_{\partial U} w = w(x^0)</span>。</p>
<p>令 <span class="tex-math tex-display">\begin{aligned}
v_1 &amp;= u + w \|f\|_{L^\infty}, \qquad L v_1 \ge 0, \\
v_2 &amp;= u - w \|f\|_{L^\infty}, \qquad L v_2 \le 0.
\end{aligned}</span> 再用弱极大值原理知 <span class="tex-math tex-display">\min_{\overline{U}} v_1 = \min_{\partial U} v_1 = \|f\|_{L^\infty} w(x^0) = v_1(x^0), \qquad
\max_{\overline{U}} v_2 = v_2(x^0).</span> 据 Hopf 引理： <span class="tex-math tex-display">\begin{aligned}
0 &amp;\ge \frac{\partial v_1}{\partial \nu}(x^0) = \frac{\partial u}{\partial \nu}(x^0) + \|f\|_{L^\infty} \frac{\partial w}{\partial \nu}(x^0), \\
0 &amp;\le \frac{\partial v_2}{\partial \nu}(x^0) = \frac{\partial u}{\partial \nu}(x^0) - \|f\|_{L^\infty} \frac{\partial w}{\partial \nu}(x^0).
\end{aligned}</span> 而 <span class="tex-math">u = 0 \text{ on } \partial U</span>，所以 <span class="tex-math">\nabla u \parallel \vec{\nu}</span>，从而 <span class="tex-math tex-display">|\nabla u(x^0)| = \left|\frac{\partial u}{\partial \nu}(x^0)\right| \le \|f\|_{L^\infty} \left|\frac{\partial w}{\partial \nu}(x^0)\right|. </span></p>
</div>

### 习题 6.10

<div class="exam-body" v-pre>
<p><span class="tex-math">U</span> 连通，分别用能量法、极大值原理证明： <span class="tex-math tex-display">\begin{cases}
-\Delta u = 0 &amp; \text{in } U, \\
\dfrac{\partial u}{\partial \nu} = 0 &amp; \text{on } \partial U
\end{cases}</span> 的唯一光滑解为 <span class="tex-math">u = \text{const}</span>。</p>
<p><strong>证明：</strong> (1) 能量法：找能量泛函 <span class="tex-math">I[w] = \dfrac{1}{2}\displaystyle\int_U |\nabla w|^2 \,\mathrm{d}x</span> 的极小化子。而 <span class="tex-math">u = \text{const}</span> 恰好使 <span class="tex-math">I</span> 极小（<span class="tex-math">I = 0</span> 了都）， <span class="tex-math tex-display">I = 0 \implies \nabla w = 0 \xRightarrow{U\text{ 连通}} w = \text{const},</span> 故只有常值解。</p>
<p>(2) 极大值原理法：若 <span class="tex-math">u</span> 在 <span class="tex-math">U</span> 内部达极大值，由 <span class="tex-math">U</span> 连通，据强极大值原理即可。</p>
<p>若 <span class="tex-math">x^0 \in \partial U</span> 使得 <span class="tex-math">u(x^0) = \sup_{\overline{U}} u(x)</span>，且 <span class="tex-math">\forall x \in U</span>，<span class="tex-math">u(x^0) &gt; u(x)</span>，则由 Hopf 引理 <span class="tex-math">\implies \dfrac{\partial u}{\partial \nu}(x^0) &gt; 0</span>，矛盾！</p>
</div>

### 习题 6.11

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u \in H^1(U)</span> 为 <span class="tex-math">-\displaystyle\sum_{i,j=1}^n \partial_j(a^{ij}\partial_i u) = 0 \text{ in } U</span> 的有界弱解，<span class="tex-math">\phi : \mathbb{R}\to \mathbb{R}</span> 凸，<span class="tex-math">C^\infty</span>，<span class="tex-math">w = \phi(u)</span>。</p>
<p>求证：<span class="tex-math">\forall v \in H_0^1(U)</span> 且 <span class="tex-math">v \ge 0</span>，都有 <span class="tex-math">B[w, v] \le 0</span>。</p>
<p><strong>证明：</strong> <span class="tex-math tex-display">B[u, v] = \int_U \sum_{i,j} a^{ij} \partial_i u \partial_j v \,\mathrm{d}x, \qquad u \in H^1(U),\; v \in H_0^1(U).</span> 由习题 5.17 知 <span class="tex-math">\phi(u) \in H^1(U)</span>。为了避免 Sobolev 函数不能分部积分的尴尬，我们先设 <span class="tex-math">v \ge 0</span>，<span class="tex-math">v \in C_c^\infty(U)</span>。 <span class="tex-math tex-display">\begin{aligned}
B[\phi(u), v]
&amp;= \int_U \sum_{i,j} a^{ij} \partial_i(\phi(u)) \partial_j v \,\mathrm{d}x \\
&amp;= \int_U \sum_{i,j} a^{ij} \phi'(u) \cdot \partial_i u \partial_j v \,\mathrm{d}x.
\end{aligned}</span> 注意到： <span class="tex-math tex-display">\phi'(u)\partial_j v = \partial_j(\phi'(u) v) - \phi''(u)\partial_j u \cdot v</span> （当一个函数为 Sobolev 函数，另一个为 <span class="tex-math">C_c^\infty</span> 时，Leibniz Rule 成立）。于是 <span class="tex-math tex-display">\begin{align*}
B[\phi(u), v]
&amp;= \underbrace{\int_U \sum_{i,j} a^{ij} \partial_i u \, \partial_j \bigl(\underbrace{\phi'(u) v}_{\in H_0^1(U)}\bigr) \,\mathrm{d}x}_{=\,0\text{（注意原方程弱解定义）}}
   - \int_U \sum_{i,j} a^{ij} \phi''(u) \partial_i u \partial_j u \cdot v \,\mathrm{d}x \\[6pt]
&amp;\stackrel{\mathclap{L\text{ 一致椭圆}}}{\le}\quad -\underbrace{\theta}_{\ge 0} \int_U \underbrace{\phi''(u)}_{\ge 0\text{（因 }\phi\text{ 凸）}} |\nabla u|^2 \cdot \underbrace{v}_{\ge 0} \,\mathrm{d}x \\
&amp;\le 0.
\end{align*}</span></p>
</div>

### 习题 6.12

<div class="exam-body" v-pre>
<p><span class="tex-math">Lu = -\displaystyle\sum_{i,j=1}^n a^{ij}\partial_{ij} u + \sum_{i=1}^n b^i \partial_i u + cu</span>。</p>
<p>设 <span class="tex-math">\exists v \in C^2(U) \cap C(\overline{U})</span> 使 <span class="tex-math tex-display">\begin{cases}
Lv \ge 0 &amp; \text{in } U, \\
v &gt; 0 &amp; \text{on } \partial U
\end{cases}</span> （校注：原题条件应为 <span class="tex-math">v &gt; 0 \text{ on } \overline{U}</span>）。</p>
<p>求证：<span class="tex-math">\forall u \in C^2(U) \cap C(\overline{U})</span>，只要 <span class="tex-math tex-display">\begin{cases}
Lu \le 0 &amp; \text{in } U, \\
u \le 0 &amp; \text{on } \partial U,
\end{cases}</span> 就有 <span class="tex-math">u \le 0 \text{ in } U</span>。</p>
<p><strong>证明：</strong> 设 <span class="tex-math">u \in C^2(U) \cap C(\overline{U})</span>，<span class="tex-math">Lu \le 0 \text{ in } U</span>，<span class="tex-math">u \le 0 \text{ on } \partial U</span>。令 <span class="tex-math">w = \dfrac{u}{v} \in C^2(U) \cap C(\overline{U})</span>。</p>
<p>如今，我们希望构造一个椭圆算子 <span class="tex-math">M</span>，s.t. <span class="tex-math">Mw \le 0 \text{ on } \{x \in \overline{U} \mid u &gt; 0\} \subseteq U</span>。若能证此，则进一步假设 <span class="tex-math">A = \{x \in \overline{U} \mid u &gt; 0\} \neq \emptyset</span>。由弱极大值原理， <span class="tex-math tex-display">0 &lt; \sup_{\overline{A}} w = \sup_{\partial A} w = \frac{0}{v} = 0.</span> 这不可能，所以 <span class="tex-math">A = \emptyset \implies u \le 0 \text{ in } U</span>。</p>
<p>先求 <span class="tex-math">-a^{ij}\partial_{ij} w</span>，以方便确定 <span class="tex-math">M</span>： <span class="tex-math tex-display">\begin{aligned}
-a^{ij}\partial_{ij}\left(\frac{u}{v}\right)
&amp;= -a^{ij}\partial_i\left(\frac{\partial_j u \cdot v - \partial_j v \cdot u}{v^2}\right)
 = -a^{ij}\left(\partial_i\left(\frac{\partial_j u}{v}\right) - \partial_i\left(\frac{\partial_j v \cdot u}{v^2}\right)\right) \\
&amp;= -a^{ij}\left(\frac{\partial_i\partial_j u \cdot v - \partial_j u \partial_i v}{v^2}
   - \frac{-2uv\partial_i v \partial_j v + v^2 \partial_i\partial_j v \cdot u + v^2 \partial_j v \cdot \partial_i u}{v^4}\right) \\
&amp;= \frac{-a^{ij}\partial_{ij} u \cdot v + a^{ij}\partial_{ij} v \cdot u}{v^2}
   + \frac{a^{ij}\partial_i v \cdot \partial_j u - a^{ij}\partial_i u \cdot \partial_j v}{v^2} \\
&amp;\quad + a^{ij}\cdot\frac{2}{v}\cdot \underbrace{\left(\frac{v\partial_i u - u\partial_i v}{v^2}\right)}_{=\,\partial_i w} \cdot \partial_j v.
\end{aligned}</span> 对 <span class="tex-math">i,j</span> 求和，上式第 2 项消失（以下约定上、下指标代表求和）： <span class="tex-math tex-display">\begin{aligned}
-\sum_{i,j} a^{ij}\partial_{ij}\left(\frac{u}{v}\right)
&amp;\xlongequal{a^{ij}=a^{ji}} \frac{(Lu - b^i\partial_i u - cu)v + (-Lv + b^i\partial_i v + cv)u}{v^2} + a^{ij}\cdot\frac{2}{v}\partial_j v \partial_i w \\
&amp;= \frac{Lu}{v} - \frac{uLv}{v^2} - b^i\partial_i w + \frac{2}{v}a^{ij}\partial_j v \partial_i w.
\end{aligned}</span> 因此令 <span class="tex-math tex-display">\begin{aligned}
Mw &amp;= -\sum_{i,j} a^{ij}\partial_{ij} w + \partial_i w\left(b^i - a^{ij}\cdot\partial_j v \cdot \frac{2}{v}\right) \\
&amp;= \frac{Lu}{v} - \frac{uLv}{v^2} \le 0 \qquad \text{on } \{x \in \overline{U} \mid u &gt; 0\} \subset U
\end{aligned}</span> （此时 <span class="tex-math">Lu \le 0</span>，<span class="tex-math">v &gt; 0</span>，<span class="tex-math">u &gt; 0</span>，<span class="tex-math">Lv \ge 0</span>）。而 <span class="tex-math">M</span> 显然是一致椭圆的。</p>
</div>

### 习题 6.13（柯朗极大极小原理）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">Lu = -\displaystyle\sum_{i,j=1}^n \partial_j(a^{ij}\partial_i u)</span>，<span class="tex-math">a^{ij} = a^{ji}</span>。对零边值问题，设 <span class="tex-math">L</span> 有特征值 <span class="tex-math">0 &lt; \lambda_1 &lt; \lambda_2 \le \cdots</span>。</p>
<p>求证： <span class="tex-math tex-display">\lambda_k = \sup_{S \in \Sigma_{k-1}} \inf_{\substack{u \in S^\perp \\ \|u\|_{L^2}=1}} B[u, u], \qquad k \in \mathbb{Z}_+,</span> 其中，<span class="tex-math">\Sigma_{k-1}</span> 是 <span class="tex-math">H_0^1(U)</span> 全体 <span class="tex-math">(k-1)</span> 维子空间。</p>
<p><strong>证明：</strong> 先证 <span class="tex-math tex-display">\lambda_k = \sup_{S \in \underbrace{E_{k-1}}_{\substack{L^2(U)\text{ 全体}\\(k-1)\text{ 维子空间}}}} \inf_{\substack{u \in S^\perp \\ \|u\|_{L^2}=1}} B[u, u].</span> 作 <span class="tex-math">A = \underbrace{L^{-1}}_{\text{形式上如此}} : L^2(U) \to H_0^1(U) \hookrightarrow L^2(U)</span>（<span class="tex-math">f \longmapsto u \longmapsto u</span>），则 <span class="tex-math">A</span> 为 <span class="tex-math">L^2(U) \to L^2(U)</span> 紧算子。</p>
<p>设 <span class="tex-math">\lambda_k</span> 对应特征函数为 <span class="tex-math">w_k</span>，<span class="tex-math">\|w_k\|_{L^2} = 1</span>，<span class="tex-math">\langle w_i, w_j \rangle_{L^2} = \delta_{ij}</span>。则 <span class="tex-math">Lw_k = \lambda_k w_k \implies Aw_k = \dfrac{1}{\lambda_k} w_k</span>，故 <span class="tex-math">A</span> 的特征值为 <span class="tex-math">\lambda_1^{-1} &gt; \lambda_2^{-1} \ge \cdots &gt; 0</span>。</p>
<p>由 Hilbert–Schmidt 定理，<span class="tex-math">A</span> 关于 <span class="tex-math">\lambda_k^{-1}</span> 有特征向量 <span class="tex-math">e_k</span>，<span class="tex-math">\|e_k\|_{L^2(U)} = 1</span>，<span class="tex-math">\{e_k\}_{k \in \mathbb{Z}_+}</span> 为 <span class="tex-math">L^2(U)</span> 的标准正交基。则 <span class="tex-math">\forall f \in L^2(U)</span>，<span class="tex-math">f = \displaystyle\sum_i (f, e_i) e_i</span>，从而对 <span class="tex-math">\forall u \in L^2</span>，<span class="tex-math">\|u\|_{L^2} = 1</span>，有 <span class="tex-math tex-display">B[u, u] = \langle Lu, u \rangle = \sum_{i=1}^\infty \lambda_i (u, e_i)^2.</span></p>
<p>① <span class="tex-math">\forall S \in E_{k-1}</span>，<span class="tex-math">\exists u_k \in \operatorname{Span}\{e_1, \dots, e_k\}</span> s.t. <span class="tex-math">u_k \perp S</span>（by Hilbert–Schmidt thm），且取 <span class="tex-math">\|u_k\|_{L^2} = 1</span>， <span class="tex-math tex-display">\implies \inf_{\substack{\|u\|_{L^2}=1 \\ u \in S^\perp}} B[u, u] \le B[u_k, u_k] = \sum_{i=1}^k \lambda_i (u_k, e_i)^2 \le \lambda_k.</span></p>
<p>② 取 <span class="tex-math">S = \operatorname{Span}\{e_1, \dots, e_{k-1}\}</span>，则 <span class="tex-math">\forall u \in S^\perp</span>， <span class="tex-math tex-display">\lambda_k = B[e_k, e_k] \le \sum_{j \ge k} \lambda_j (u, e_j)^2 = B[u, u].</span></p>
<p>由 ①② 推知 <span class="tex-math tex-display">\lambda_k = \sup_{S \in E_{k-1}} \inf_{\substack{\|u\|_{L^2}=1 \\ u \in S^\perp}} B[u, u].</span> 由 <span class="tex-math">H_0^1(U) \subseteq L^2(U)</span> 知， <span class="tex-math tex-display">\lambda_k \ge \sup_{S \in \Sigma_{k-1}} \inf_{\substack{\|u\|_{L^2}=1 \\ u \in S^\perp}} B[u, u].</span> 为证 <span class="tex-math">\le</span>，取 <span class="tex-math">S = \operatorname{Span}\left\{\dfrac{e_1}{\sqrt{\lambda_1}}, \dots, \dfrac{e_{k-1}}{\sqrt{\lambda_{k-1}}}\right\}</span>（原稿此处误写作 <span class="tex-math">\dfrac{e_k}{\sqrt{\lambda_k}}</span>；由课本 6.5 节知，<span class="tex-math">\left\{\dfrac{e_j}{\sqrt{\lambda_j}}\right\}_{j \in \mathbb{Z}_+}</span> 为 <span class="tex-math">H_0^1(U)</span> 标正基，内积为 <span class="tex-math">B[\cdot, \cdot]</span>）。从而 <span class="tex-math">\forall u \in S^\perp</span> 且 <span class="tex-math">\|u\|_{L^2} = 1</span>，设 <span class="tex-math">u = \displaystyle\sum_{j \ge k} (a_j \sqrt{\lambda_j}) \frac{e_j}{\sqrt{\lambda_j}}</span>， <span class="tex-math tex-display">\implies B[u, u] = \sum_{j \ge k} a_j^2 \lambda_j \ge \lambda_k.</span> 证毕！</p>
</div>

### 习题 6.14

<div class="exam-body" v-pre>
<p><span class="tex-math">\lambda_1</span> 是如下椭圆算子主特征值： <span class="tex-math tex-display">Lu = -\sum_{i,j} a^{ij}\partial_{ij} u + \sum_i b^i \partial_i u + cu.</span> 则 <span class="tex-math tex-display">\lambda_1 = \sup_{\substack{u \in C^\infty(\overline{U}), \\ u &gt; 0 \text{ in } U, \\ u = 0 \text{ on } \partial U}} \inf_{x \in U} \frac{Lu(x)}{u(x)}.</span></p>
<p><strong>证明：</strong> ①（14 题前半部分修正）：令 <span class="tex-math">X = \{u \in C^\infty(\overline{U}) : u &gt; 0 \text{ in } U,\; u|_{\partial U} = 0\}</span>。则由 6.5 节定理 3，存在 <span class="tex-math">w_1 \in X</span> 作为 <span class="tex-math">L</span> 关于 <span class="tex-math">\lambda_1</span> 的特征向量。注意，这个特征函数不仅仅是 <span class="tex-math">H_0^1(U)</span> 函数。事实上，由于 Evans 第六章习题假设了椭圆算子 <span class="tex-math">L</span> 的系数均为光滑函数，且区域 <span class="tex-math">U</span> 有界且具有光滑边界，所以可以不断使用椭圆正则性定理，直接证得 <span class="tex-math">w_1 \in C^\infty(\overline{U})</span>。从而 <span class="tex-math">Lw_1 = \lambda_1 w_1</span> 在 <span class="tex-math">U</span> 中逐点成立。这样，就得到想要的不等式： <span class="tex-math tex-display">\inf_{x \in U} \frac{Lw_1}{w_1} = \lambda_1 \le \sup_{u \in X} \inf_{x \in U} \frac{Lu}{u}.</span> <span class="tex-math">\lambda_1 \ge \displaystyle\sup_{u \in X} \inf_{x \in U} \frac{Lu}{u}</span> 的证明仍然同之前的答案。</p>
<p>② <span class="tex-math">\forall u \in X</span>， <span class="tex-math tex-display">\inf_{x \in U} \frac{Lu}{u} \le \lambda_1 \iff \inf_{x \in U} (Lu - \lambda_1 u) \le 0.</span> Consider <span class="tex-math">L^* w_1^* = \lambda_1 w_1^*</span>（<span class="tex-math">w_1^* &gt; 0</span> 为 <span class="tex-math">L^*</span> 关于 <span class="tex-math">\lambda_1</span> 的特征向量）： <span class="tex-math tex-display">\begin{aligned}
&amp;\iff (L^* w_1^*, u) = (\lambda_1 w_1^*, u) \\
&amp;\iff \langle Lu, w_1^* \rangle = \langle \lambda_1 u, w_1^* \rangle \\
&amp;\iff \langle Lu - \lambda_1 u, w_1^* \rangle = 0 \\
&amp;\implies \inf_{x} (Lu - \lambda_1 u) \le 0.
\end{aligned}</span></p>
<p>Check：<span class="tex-math">\lambda_1</span> 为 <span class="tex-math">L^*</span> 主特征值（设为 <span class="tex-math">\lambda_1^*</span>）。由 <span class="tex-math tex-display">\begin{aligned}
\lambda_1^* (w_1^*, w_1)_{L^2}
&amp;= \langle L^* w_1^*, w_1 \rangle_{L^2} \\
&amp;= \langle w_1^*, Lw_1 \rangle_{L^2} \\
&amp;= \lambda_1 \langle w_1^*, w_1 \rangle_{L^2}
\end{aligned}</span> <span class="tex-math">\implies \lambda_1^* = \lambda_1</span>。</p>
</div>

### 习题 6.15

<div class="exam-body" v-pre>
<p><span class="tex-math">U(\tau) \subseteq \mathbb{R}^n</span>（关于 <span class="tex-math">\tau</span> 为 <span class="tex-math">C^\infty</span>），<span class="tex-math">\partial U(\tau)</span> 速度为 <span class="tex-math">\vec{v}</span>。<span class="tex-math">\forall \tau</span>，考虑特征值问题 <span class="tex-math tex-display">\begin{cases}
-\Delta w = \lambda w &amp; \text{in } U(\tau), \\
w = 0 &amp; \text{on } \partial U(\tau),
\end{cases}</span> 其中 <span class="tex-math">\|w\|_{L^2(U(\tau))} = 1</span>，<span class="tex-math">\lambda = \lambda(\tau) \in C^\infty</span>，<span class="tex-math">w = w(x, \tau) \in C^\infty_{\tau, x}</span>。</p>
<p>利用 <span class="tex-math tex-display">\frac{\mathrm{d}}{\mathrm{d}\tau} \int_{U(\tau)} f \,\mathrm{d}x = \int_{\partial U(\tau)} f \cdot (\vec{v} \cdot \nu) \,\mathrm{d}S + \int_{U(\tau)} \partial_\tau f \,\mathrm{d}x</span> 去证明 Hadamard 变分公式 <span class="tex-math tex-display">\dot{\lambda} = -\int_{\partial U(\tau)} \left|\frac{\partial w}{\partial \nu}\right|^2 (\vec{v} \cdot \nu) \,\mathrm{d}S.</span></p>
<p><strong>证明：</strong> 由 <span class="tex-math">-\Delta w = \lambda w</span> 得 <span class="tex-math tex-display">-\int_{U(\tau)} w \cdot \Delta w \,\mathrm{d}x = \lambda \int_{U(\tau)} w^2 \,\mathrm{d}x = \lambda.</span> 对左端分部积分： <span class="tex-math tex-display">-\int_{U(\tau)} w \cdot \Delta w \,\mathrm{d}x = \int_{U(\tau)} |\nabla w|^2 \,\mathrm{d}x - \int_{\partial U(\tau)} \underbrace{w}_{=\,0} \cdot \frac{\partial w}{\partial \nu} \,\mathrm{d}S = \int_{U(\tau)} |\nabla w|^2 \,\mathrm{d}x,</span> 故 <span class="tex-math">\lambda = \displaystyle\int_{U(\tau)} |\nabla w|^2 \,\mathrm{d}x</span>。对 <span class="tex-math">\tau</span> 求导，有 <span class="tex-math tex-display">\dot{\lambda} = \int_{\partial U(\tau)} |\nabla w|^2 (\vec{v} \cdot \nu) \,\mathrm{d}S + \int_{U(\tau)} \partial_\tau |\nabla w|^2 \,\mathrm{d}x.</span> 由 <span class="tex-math">w = 0 \text{ on } \partial U(\tau)</span> 知 <span class="tex-math">|\nabla w| = \left|\dfrac{\partial w}{\partial \nu}\right|</span>，故 <span class="tex-math tex-display">\begin{equation*}
\dot{\lambda} = \int_{\partial U(\tau)} \left|\frac{\partial w}{\partial \nu}\right|^2 (\vec{v} \cdot \nu) \,\mathrm{d}S + \int_{U(\tau)} \partial_\tau |\nabla w|^2 \,\mathrm{d}x. \tag*{\textcircled{1}}
\end{equation*}</span></p>
<p>对于 ① 第 2 项： <span class="tex-math tex-display">\begin{aligned}
\int_{U(\tau)} \partial_\tau |\nabla w|^2 \,\mathrm{d}x
&amp;= \int_{U(\tau)} 2\nabla w \cdot \nabla(\partial_\tau w) \,\mathrm{d}x \\
&amp;\xlongequal[\,w|_{\partial U(\tau)}=0\,]{\text{分部积分}} \int_{U(\tau)} 2w (-\Delta \partial_\tau w) \,\mathrm{d}x \\
&amp;\xlongequal{-\Delta w = \lambda w} \int_{U(\tau)} 2w \cdot \partial_\tau(\lambda w) \,\mathrm{d}x \\
&amp;= \int_{U(\tau)} 2\lambda w \cdot \partial_\tau w \,\mathrm{d}x + \underbrace{2\dot{\lambda} \int_{U(\tau)} w^2 \,\mathrm{d}x}_{=\,2\dot{\lambda}} \\
&amp;= 2\dot{\lambda} + \lambda \int_{U(\tau)} \partial_\tau(w^2) \,\mathrm{d}x \\
&amp;= 2\dot{\lambda} + \lambda\left(\frac{\mathrm{d}}{\mathrm{d}\tau} \underbrace{\int_{U(\tau)} w^2 \,\mathrm{d}x}_{=\,1\text{，求导 }=0} - \int_{\partial U(\tau)} \underbrace{w^2}_{=\,0} (\vec{v} \cdot \nu) \,\mathrm{d}S\right) \\
&amp;= 2\dot{\lambda}
\end{aligned}</span> （注：原稿倒数第二、三行将 <span class="tex-math">2\lambda w\cdot\partial_\tau w</span> 误写作 <span class="tex-math">2\lambda\partial_\tau w^2</span>，因该积分恒为 <span class="tex-math">0</span> 故不影响结果）。</p>
<p>于是 ① <span class="tex-math">\implies</span> <span class="tex-math tex-display">\dot{\lambda} = -\int_{\partial U(\tau)} \left|\frac{\partial w}{\partial \nu}\right|^2 (\vec{v} \cdot \nu) \,\mathrm{d}S. </span></p>
</div>
