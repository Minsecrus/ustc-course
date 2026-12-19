---
title: "2020 年秋季学期泛函分析（H）期末试卷"
---

# 2020 年秋季学期泛函分析（H）期末试卷

<div class="exam-links">

[下载 PDF（61 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/functional-analysis/pdf/2020-fall-final-h.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/functional-analysis/latex/2020-fall-final-h/2020-fall-final-h.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>设 <span class="tex-math">T : L^2[0, 1] \to L^2[0, 1]</span> 为 <span class="tex-math">Tf(x) := \int_0^1 x^2 y f(y)\,\mathrm{d}y</span>，求算子范数 <span class="tex-math">\|T\|</span>。</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>设函数列 <span class="tex-math">f_n(t) = \chi_{[2^n, 2^{n+1}]}(t)</span>。问：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>在 <span class="tex-math">L^p(\mathbb{R})</span> 中，是否有 <span class="tex-math">f_n \rightharpoonup 0</span>？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>在 <span class="tex-math">(L^1(\mathbb{R}))^*</span> 中，是否有 <span class="tex-math">f_n \rightharpoonup^* 0</span>？</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>设 <span class="tex-math">H</span> 是 Hilbert 空间，<span class="tex-math">T : H \to H</span> 满足 <span class="tex-math">\forall x, y \in H</span>，<span class="tex-math">\langle Tx, Ty \rangle = \langle x, y \rangle</span>。计算 <span class="tex-math">T</span> 的谱半径，并证明 <span class="tex-math">T</span> 的连续谱值的模长都为 <span class="tex-math">1</span>。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>设 <span class="tex-math">\{\sigma_n\}</span> 是 <span class="tex-math">l^2</span> 中的规范正交基，定义 <span class="tex-math tex-display">T(x_1, \cdots, x_n, \cdots) = \sum_{n=1}^\infty \mathrm{e}^{2\pi\mathrm{i}/n} x_n \sigma_n.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">T</span> 是 Fredholm 算子，且 <span class="tex-math">\operatorname{ind}(T) = 0</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">n</span> 充分大时有 <span class="tex-math">e_n = (0, \cdots, 0, \underbrace{1}_{\text{第 } n \text{ 位}}, 0, \cdots)</span><span class="exam-errata">（勘误：原文疑将 <span class="tex-math">\sigma_n = e_n</span> 误作 <span class="tex-math">e_n = \cdots</span>）</span>。证明：<span class="tex-math">\sigma(T)</span> 是以 <span class="tex-math">1</span> 为聚点的至多可数集。</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>设 <span class="tex-math">(X, d)</span> 是紧度量空间，<span class="tex-math">H(X) = \{A \mid A \text{ 为 } X \text{ 中的非空闭集}\}</span>，定义 <span class="tex-math tex-display">L(A, B) := \max\left\{\sup_{x \in A} d(x, B),\, \sup_{y \in B} d(y, A)\right\}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">(H(x), L)</span><span class="exam-errata">（勘误：原文作 <span class="tex-math">H(x)</span>，应为 <span class="tex-math">H(X)</span>）</span>是紧度量空间</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">S_1, S_2</span> 是 <span class="tex-math">(X, d)</span> 到自身的压缩映射。证明：存在唯一的 <span class="tex-math">K \in H(X)</span> 使得 <span class="tex-math">K = K(S_1) \cup K(S_2)</span><span class="exam-errata">（勘误：原文作 <span class="tex-math">K(S_1)\cup K(S_2)</span>，应为 <span class="tex-math">S_1(K)\cup S_2(K)</span>）</span>。</p>
</dd>
</dl>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>设 <span class="tex-math">X</span> 为 Banach 空间，<span class="tex-math">T : X \to X^{**}</span> 是线性算子，<span class="tex-math">D(T) = X</span>。若存在 <span class="tex-math">C &gt; 0</span>，使得 <span class="tex-math">\forall x \in X</span> 都有 <span class="tex-math tex-display">\langle T(X), x \rangle := T(x)(x) \ge -C\|x\| - C.</span> <span class="exam-errata">（勘误：上式左端原文作 <span class="tex-math">T(X)</span>，应为 <span class="tex-math">T(x)</span>）</span>证明：<span class="tex-math">T</span> 是有界线性算子。</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>设 <span class="tex-math">(\cdot, \cdot)</span> 为 <span class="tex-math">\mathbb{R}^d</span> 标准内积，<span class="tex-math">\|\cdot\|</span> 为 <span class="tex-math">\mathbb{R}^d</span> 的标准范数。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">K_1, \cdots, K_r</span> 为 <span class="tex-math">\mathbb{R}^d</span> 中的凸集，<span class="tex-math">x \in \mathbb{R}^d</span> 满足：<span class="tex-math">x</span> 不能被表示为 <span class="tex-math">\sum_{i=1}^r c_1 x_i</span><span class="exam-errata">（勘误：原文作 <span class="tex-math">c_1</span>，应为 <span class="tex-math">c_i</span>）</span>，<span class="tex-math">c_i \ge 0</span>，<span class="tex-math">\sum_{i=1}^r c_i = 1</span>，<span class="tex-math">x_i \in K_i</span>。证明：存在 <span class="tex-math">x \in \mathbb{R}^d</span><span class="exam-errata">（勘误：原文作 <span class="tex-math">x</span>，应为 <span class="tex-math">u</span>）</span>使得 <span class="tex-math">(u, x) = 1</span>，<span class="tex-math">(u, y) \le 1</span>，<span class="tex-math">\forall y \in K_i</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\|\cdot\|_1</span> 为 <span class="tex-math">\mathbb{R}^d</span> 上的一个范数，定义 <span class="tex-math">\|\cdot\|_1^*</span> 为 <span class="tex-math tex-display">\|u\|_1^* := \sup\{(u, v) \mid v \in \mathbb{R}^d,\, \|v\|_1 \le 1\}</span> 证明：对任意 <span class="tex-math">x \in \mathbb{R}^d</span>，存在 <span class="tex-math">y, z</span> 使得 <span class="tex-math">x = y + z</span>，且 <span class="tex-math">\|y\|_1 + \|z\|_1^* \le \|x\|</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
