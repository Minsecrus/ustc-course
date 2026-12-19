---
title: "2026 年秋季学期泛函分析期中试卷"
---

# 2026 年秋季学期泛函分析期中试卷

<div class="exam-links">

[下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/functional-analysis/pdf/2026-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/functional-analysis/latex/2026-fall-midterm/2026-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>判断下面的命题是否正确，不需要证明或给反例。（20分）</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">L^2[0,1]</span> 是 <span class="tex-math">L^1[0,1]</span> 的闭子空间。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>从有限维赋范空间 <span class="tex-math">X</span> 到任意赋范空间 <span class="tex-math">Y</span> 的线性算子都有界。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>完备度量空间中可数个稠密子集的交仍是稠密的。</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>若 Hilbert 空间 <span class="tex-math">H</span> 上线性算子 <span class="tex-math">T : H \to H</span> 满足 <span class="tex-math">\langle Tx, x \rangle \ge 0,\; \forall\, x \in H</span>，则 <span class="tex-math">T</span> 有界。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">H</span> 是内积空间，<span class="tex-math">x, x_n \in H,\; \forall\, n \ge 1</span>。证明 <span class="tex-math">\lim_{n\to\infty} x_n = x</span> 当且仅当（15分） <span class="tex-math tex-display">\lim_{n\to\infty} \|x_n\| = \|x\|, \quad \lim_{n\to\infty} \langle y, x_n \rangle = \langle y, x \rangle, \quad \forall\, y \in H.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">X</span> 是 Banach 空间，<span class="tex-math">Y</span> 是赋范空间，<span class="tex-math">T_n, T \in \mathcal{L}(X, Y)</span>，且对每个 <span class="tex-math">x \in X</span>，都有（15分） <span class="tex-math tex-display">\lim_{n\to\infty} \|T_n x - Tx\|_Y = 0.</span> 证明对任意在范数拓扑下紧的非空集合 <span class="tex-math">K \subset X</span>，都有 <span class="tex-math tex-display">\lim_{n\to\infty} \sup_{x \in K} \|T_n x - Tx\|_Y = 0.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>令 <span class="tex-math">X := \{f \in C[0,1] : f(0) = 0,\; f(1) = 1\}</span>，赋予 <span class="tex-math">\sup</span> 度量。（20分）</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明 <span class="tex-math">X</span> 为一个完备度量空间。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>定义 <span class="tex-math">T : X \to X</span>， <span class="tex-math tex-display">(Tf)(x) := \begin{cases}
\frac{1}{2} f(3x), &amp; x \in [0, 1/3], \\[2pt]
\frac{1}{2}, &amp; x \in [1/3, 2/3], \\[2pt]
\frac{1}{2} + \frac{1}{2} f(3x - 2), &amp; x \in [2/3, 1].
\end{cases}</span> 证明存在唯一的 <span class="tex-math">f_* \in X</span> 使得 <span class="tex-math">Tf_* = f_*</span>。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>对每个 <span class="tex-math">n \in \mathbb{N}</span>，计算 <span class="tex-math">f_*(3^{-n})</span>。由此证明 <span class="tex-math">f_*</span> 不是 Lipschitz 连续的。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>给定 <span class="tex-math">K \in C([0,1] \times [0,1])</span>。在 Banach 空间 <span class="tex-math">X = (C[0,1], \|\cdot\|_{\sup})</span> 上定义（20分） <span class="tex-math tex-display">T : X \to X, \quad (Tf)(t) := \int_0^1 K(t,s) f(s)\,\mathrm{d}s, \quad \forall\, f \in C[0,1].</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明 <span class="tex-math">T</span> 是有界线性算子，且若序列 <span class="tex-math">\{f_n\}_{n\ge 1} \subset X</span> 满足 <span class="tex-math">\sup_{n\ge 1} \|f_n\|_{\sup} \le 1</span>，则 <span class="tex-math">\{Tf_n\}_{n\ge 1}</span> 有收敛子列。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>证明存在 <span class="tex-math">g \in X</span> 使得积分方程 <span class="tex-math">Tf = g</span> 在 <span class="tex-math">X</span> 中无解。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>考虑 Hilbert 空间 <span class="tex-math">H = \ell^2(\mathbb{N}) = \{(x_n)_{n\ge 1} : x_n \in \mathbb{C},\; \sum_{n\ge 1} |x_n|^2 &lt; \infty\}</span>。定义（20分） <span class="tex-math tex-display">M := \{x = (x_n)_{n\ge 1} \in H : x_{2n-1} = x_{2n},\; \forall\, n \ge 1\}.</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明 <span class="tex-math">M</span> 是 <span class="tex-math">H</span> 的闭子空间，求 <span class="tex-math">M^{\perp}</span> 并分别给出 <span class="tex-math">M</span> 和 <span class="tex-math">M^{\perp}</span> 的一组规范正交基。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>在 <span class="tex-math">M</span> 上定义线性泛函 <span class="tex-math">\phi : M \to \mathbb{C},\; \phi(x) := \sum_{n=1}^{\infty} 2^{-n} x_{2n-1}</span>。证明 <span class="tex-math">\phi \in M^*</span> 并求 <span class="tex-math">y \in M</span> 使得 <span class="tex-math">\langle x, y \rangle = \phi(x)</span> 对任意 <span class="tex-math">x \in M</span> 成立。由此计算 <span class="tex-math">\phi</span> 的算子范数。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>求 <span class="tex-math">x \in H</span> 在 <span class="tex-math">M</span> 中的最佳逼近元并计算 <span class="tex-math">d(x, M)</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
