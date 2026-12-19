---
title: "2018 年秋季学期泛函分析（H）期末试卷"
---

# 2018 年秋季学期泛函分析（H）期末试卷

<div class="exam-links">

[下载 PDF（51 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/functional-analysis/pdf/2018-fall-final-h.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/functional-analysis/latex/2018-fall-final-h/2018-fall-final-h.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>设 <span class="tex-math">y(t) \in C[0, 1]</span> 是一个给定的函数，求证如下积分方程存在唯一解 <span class="tex-math">x(t) \in C[0, 1]</span>。（10分） <span class="tex-math tex-display">x(t) - \frac{\mathrm{e}^t}{3}\int_0^t x(s)\,\mathrm{d}s = y(t),\quad \forall t \in [0, 1].</span></p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>设 <span class="tex-math">\{e_n\}_1^\infty</span> 是 Hilbert 空间 <span class="tex-math">H</span> 中的正交规范集，<span class="tex-math">\{b_n\}_1^\infty</span> 是一列实数。证明：（20分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">b_n e_n \rightharpoonup 0</span> 当且仅当 <span class="tex-math">\sup_n |b_n| &lt; +\infty</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\{b_n e_n\}_1^\infty</span> 是 <span class="tex-math">H</span> 中的完全有界集，当且仅当 <span class="tex-math">\lim_{n\to\infty} b_n = 0</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>设 <span class="tex-math">X, Y</span> 是 Banach 空间，<span class="tex-math">T \in \mathcal{L}(X, Y)</span> 且是单射。证明：<span class="tex-math">T^{-1} : R(T) \to X</span> 是连续的，当且仅当 <span class="tex-math">T</span> 是闭值域算子。（10分）</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>求证：<span class="tex-math">L^4[0, 1]</span> 中的非空子集 <span class="tex-math">A</span> 有界，当且仅当：对 <span class="tex-math">A</span> 中的任何序列 <span class="tex-math">\{f_n\}</span>，必存在子列 <span class="tex-math">\{f_{n_k}\}</span> 和函数 <span class="tex-math">f \in L^4[0, 1]</span> 使得（15分） <span class="tex-math tex-display">\int_0^1 f_{n_k}(t) g(t) \to \int_0^1 f(t) g(t)\,\mathrm{d}t.\quad \forall g \in L^{4/3}[0, 1].</span> （注：左端积分原文漏写 <span class="tex-math">\mathrm{d}t</span>。）</p>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>在复 Hilbert 空间 <span class="tex-math">l^2</span> 上定义如下算子：（15分） <span class="tex-math tex-display">T : (x_1, \cdots, x_n, \cdots) \mapsto \left(\frac{3x_1 + x_2}{2}, \frac{4x_2 + x_3}{3}, \cdots, \frac{(n+2)x_n + x_{n+1}}{n+1}, \cdots\right).</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">T</span> 是有界线性算子；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">T</span> 的谱、谱半径。</p>
</dd>
</dl>
</dd>
<dt><span>6、</span></dt>
<dd>
<p>设 <span class="tex-math">X</span> 是实 Banach 空间，<span class="tex-math">M</span> 是 <span class="tex-math">X</span> 的有限维子空间。（20分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证：存在 <span class="tex-math">X</span> 的闭线性子空间 <span class="tex-math">N</span>，满足 <span class="tex-math">X = M \oplus N</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">A, B</span> 是 <span class="tex-math">X</span> 的两个互不相交的非空闭凸集，且 <span class="tex-math">B \subseteq M</span>，证明：存在非零连续线性泛函 <span class="tex-math">f \in X^*,\, s \in \mathbb{R}</span>，使得超平面 <span class="tex-math">H_f^s</span> 分离 <span class="tex-math">A, B</span>，即：<span class="tex-math">f(x) \le s\ (\forall x \in A),\, f(x) \ge s\ (\forall x \in B)</span>。</p>
</dd>
</dl>
</dd>
<dt><span>7、</span></dt>
<dd>
<p>设 <span class="tex-math">X</span> 是 Banach 空间，<span class="tex-math">T : X \to X^*</span> 是线性算子，<span class="tex-math">D(T) = X</span>。若 <span class="tex-math">\langle T(x), x \rangle := T(x)(x) \ge 0</span> 对任意 <span class="tex-math">x \in X</span> 都成立，证明 <span class="tex-math">T</span> 有界。（10分）</p>
</dd>
</dl>
</div>
