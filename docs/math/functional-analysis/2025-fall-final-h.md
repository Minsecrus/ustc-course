---
title: "2025 年秋季学期泛函分析（H）期末试卷"
---

# 2025 年秋季学期泛函分析（H）期末试卷

<div class="exam-links">

[下载 PDF（49 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/functional-analysis/pdf/2025-fall-final-h.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/functional-analysis/latex/2025-fall-final-h/2025-fall-final-h.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">K</span> 是 <span class="tex-math">[0,1] \times [0,1]</span> 上的连续实值函数，且（15分） <span class="tex-math tex-display">|K(x,y)| &lt; 1, \quad \forall\, 0 \le x, y \le 1.</span> 证明：在 <span class="tex-math">[0,1]</span> 上存在唯一的连续实值函数 <span class="tex-math">f</span> 使得 <span class="tex-math tex-display">f(x) + \int_0^1 K(x,y) f(y)\,\mathrm{d}y = \mathrm{e}^{x^2}, \quad \forall\, x \in [0,1].</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\{e_n\}_{n=1}^{\infty}</span> 是可分 Hilbert 空间 <span class="tex-math">H</span> 中的一组正交规范基。证明：在 <span class="tex-math">H</span> 中 <span class="tex-math">x_n \to x\;(n \to \infty)</span> 当且仅当（18分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\lim_{n\to\infty} \|x_n\| = \|x\|</span>;</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对每个 <span class="tex-math">m \in \mathbb{N}</span>，均有 <span class="tex-math tex-display">\lim_{n\to\infty} (x_n, e_m) = (x, e_m).</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设（17分） <span class="tex-math tex-display">K(x,y) = \sum_{n\in\mathbb{Z}} a_n \mathrm{e}^{2\pi\mathrm{i}n(x+y)}, \quad 0 \le x, y \le 1,</span> 其中 <span class="tex-math">\{a_n\}_{n\in\mathbb{Z}} \subset \mathbb{C}</span> 满足 <span class="tex-math tex-display">\sum_{n\in\mathbb{Z}} |a_n| &lt; +\infty.</span> 定义 <span class="tex-math">L^2[0,1]</span> 上的线性算子 <span class="tex-math tex-display">T : u(x) \mapsto u(x) + \int_0^1 K(x,y) u(y)\,\mathrm{d}y, \quad \forall\, u \in L^2[0,1].</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">T</span> 是 <span class="tex-math">L^2[0,1]</span> 上的 Fredholm 算子且 <span class="tex-math">\operatorname{ind}(T) = 0</span>;</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">T</span> 的谱 <span class="tex-math">\sigma(T)</span> 和谱半径 <span class="tex-math">r_\sigma(T)</span>.</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">X</span> 为 Banach 空间，且 <span class="tex-math">P \in \mathcal{L}(X)</span> 满足 <span class="tex-math">P^2 = P</span>。证明：（17分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">P</span> 是闭值域算子（即 <span class="tex-math">R(P)</span> 是闭子空间）；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">X</span> 的子空间 <span class="tex-math">M</span> 满足存在 <span class="tex-math">X</span> 的有限维闭子空间 <span class="tex-math">N</span> 使得 <span class="tex-math tex-display">X = M \oplus N,</span> 则 <span class="tex-math">M</span> 必为闭子空间。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">X, Y</span> 是两个 Banach 空间。如果映射 <span class="tex-math">A : X \times Y \to \mathbb{R}</span> 按每个分量都是线性连续的，证明：<span class="tex-math">A</span> 是连续的。（15分）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">X</span> 是一个实 Banach 空间，<span class="tex-math">f : X \to \mathbb{R}</span> 是一个线性泛函，且 <span class="tex-math">D(f) = X</span>。如果记（18分） <span class="tex-math tex-display">N(f) = \{x \in X : f(x) = 0\}.</span> 证明：或者 <span class="tex-math">N(f)</span> 是 <span class="tex-math">X</span> 的闭子集，或者 <span class="tex-math">N(f)</span> 是 <span class="tex-math">X</span> 的一个稠密的真子空间。</p>
</dd>
</dl>
</div>
