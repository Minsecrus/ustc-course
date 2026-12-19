---
title: "2026 年春季学期同调代数期末试卷"
---

# 2026 年春季学期同调代数期末试卷

<div class="exam-links">

[下载 PDF（71 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/homological-algebra/pdf/2026-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/homological-algebra/latex/2026-spring-final/2026-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>（12 题选 10 题）</p>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>计算 <span class="tex-math">\operatorname{Tor}_n^{\mathbb{Z}_6}(\mathbb{Z}_2, \mathbb{Z}_2)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>令 <span class="tex-math">R = \mathbb{C}[x]/(x^2)</span>。证明 <span class="tex-math">R_R</span> 是内射模。（提示：使用 <em>Baer</em> 判别法）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>考虑左 <span class="tex-math">R</span>-模的正合列 <span class="tex-math tex-display">0 \to M' \to M \to M'' \to 0.</span> 证明如果 <span class="tex-math">\operatorname{pd}_R(M') &lt; \operatorname{pd}_R(M)</span>，则 <span class="tex-math">\operatorname{pd}_R(M'') = \operatorname{pd}_R(M)</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">R</span> 是一个环，<span class="tex-math">\{0 \to A_i \to B_i \to C_i \to 0\}_{i \in I}</span> 为一族 <span class="tex-math">R</span>-模短正合列。证明它们的直和、直积也是正合列： <span class="tex-math tex-display">0 \to \bigoplus_{i \in I} A_i \to \bigoplus_{i \in I} B_i \to \bigoplus_{i \in I} C_i \to 0</span> <span class="tex-math tex-display">0 \to \prod_{i \in I} A_i \to \prod_{i \in I} B_i \to \prod_{i \in I} C_i \to 0</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>令 <span class="tex-math">R = \mathbb{C}\langle x, y, z \rangle/(xy + yx + z^2, yz + zy, xz + zx)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>计算 <span class="tex-math">\mathbb{C}_R</span> 的投射分解；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算 <span class="tex-math">\operatorname{Ext}_R^n(\mathbb{C}_R, R)</span>。</p>
</dd>
</dl>
<p>（提示：<span class="tex-math">\mathbb{C}_R</span> 的极小投射分解为：<span class="tex-math">0 \to R \to R^{\oplus 3} \to R^{\oplus 3} \to R \to \mathbb{C}_R \to 0</span>）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>陈述并证明蛇引理。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>判断以下范畴是否是加法范畴以及是否是 Abel 范畴，并说明理由：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>所有交换群构成的范畴 <span class="tex-math">\mathbf{Ab}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>所有自由交换群构成的 <span class="tex-math">\mathbf{Ab}</span> 的满子范畴 <span class="tex-math">\mathbf{FreeAb}</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>给定环 <span class="tex-math">R</span>，所有有限生成 <span class="tex-math">R</span>-模构成的范畴 <span class="tex-math">R\text{-}\mathbf{mod}</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>给定环 <span class="tex-math">R</span>，所有有限生成投射 <span class="tex-math">R</span>-模构成的范畴 <span class="tex-math">R\text{-}\mathbf{proj}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>记有限生成交换群范畴为 <span class="tex-math">\mathbf{FgAb}</span>。定义函子 <span class="tex-math">F : \mathbf{FgAb} \to \mathbf{FgAb}</span> 如下：对任意的 <span class="tex-math">\mathbf{FgAb}</span> 中的对象 <span class="tex-math">G</span>，<span class="tex-math">F(G) = G_{\mathrm{tor}}</span>，即 <span class="tex-math">G</span> 的扭子群；对任意的态射 <span class="tex-math">f : G \to G'</span>，<span class="tex-math">F(f)</span> 为 <span class="tex-math">f</span> 在 <span class="tex-math">G_{\mathrm{tor}}</span> 上的限制。证明 <span class="tex-math">F</span> 是一个函子，且 <span class="tex-math">F</span> 不同构于恒等函子 <span class="tex-math">\mathrm{Id} : \mathbf{FgAb} \to \mathbf{FgAb}</span>。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathcal{C}, \mathcal{D}</span> 是 Abel 范畴。设 <span class="tex-math">F : \mathcal{C} \xrightarrow{\cong} \mathcal{D} : G</span><span class="exam-errata">（勘误：原文箭头标为 <span class="tex-math">\xrightarrow{\cong}</span>，疑为伴随对记号 <span class="tex-math">\rightleftarrows</span>（并非范畴等价））</span> 为一个加法函子伴随对，即有自然同构 <span class="tex-math tex-display">\operatorname{Hom}_{\mathcal{D}}(F(X), Y) \cong \operatorname{Hom}_{\mathcal{C}}(X, G(Y)), \qquad \forall X \in \operatorname{Ob}(\mathcal{C}),\, Y \in \operatorname{Ob}(\mathcal{D}).</span> 证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">G</span> 保持满态射，则 <span class="tex-math">F</span> 保持投射对象。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">F</span> 保持单态射，则 <span class="tex-math">G</span> 保持内射对象。</p>
</dd>
</dl>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>设 <span class="tex-math">k</span> 是一个域，<span class="tex-math">A</span> 为一个有限维 <span class="tex-math">k</span>-代数。证明 <span class="tex-math">A^{\vee} := \operatorname{Hom}_k(A, k)</span> 作为右 <span class="tex-math">A</span>-模是内射的。（提示：<span class="tex-math">-\otimes_A A</span> 与 <span class="tex-math">\operatorname{Hom}_k(A, -)</span> 为伴随函子）</p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>给定范畴 <span class="tex-math">\mathcal{C}</span>。考虑 <span class="tex-math">\mathcal{C}</span> 中的以下交换图 <span class="tex-math tex-display"><span class="tikz-fig"><img src="/assets/math/homological-algebra/2026-spring-final-fig-01.svg" alt="图 1" loading="lazy" /></span></span> 证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若左右两个方形交换图都是拉回，则外部矩形交换图也是拉回。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若外部矩形交换图和右边的方形交换图都是拉回，则左边的方形交换图也是拉回。</p>
</dd>
</dl>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathcal{A}</span> 是 Abel 范畴。给定如下 <span class="tex-math">\mathcal{A}</span> 中的拉回交换图 <span class="tex-math tex-display"><span class="tikz-fig"><img src="/assets/math/homological-algebra/2026-spring-final-fig-02.svg" alt="图 2" loading="lazy" /></span></span> 设 <span class="tex-math">K \xrightarrow{i} P</span> 为态射 <span class="tex-math">p_1</span> 的核。证明 <span class="tex-math">K \xrightarrow{p_2 \circ i} Y</span> 为态射 <span class="tex-math">t</span> 的核，即有如下行正合的交换图： <span class="tex-math tex-display"><span class="tikz-fig"><img src="/assets/math/homological-algebra/2026-spring-final-fig-03.svg" alt="图 3" loading="lazy" /></span></span></p>
</dd>
</dl>
</div>
