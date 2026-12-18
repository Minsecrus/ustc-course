---
title: "2018 年秋季学期泛函分析期中试卷及参考解答"
---

# 2018 年秋季学期泛函分析期中试卷及参考解答

<div class="exam-links">

[试题](/math/functional-analysis/2018-fall-midterm) / [答案](/math/functional-analysis/2018-fall-midterm-answers) / **试题+答案** · [下载 PDF（51 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/functional-analysis/pdf/2018-fall-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/functional-analysis/latex/2018-fall-midterm/2018-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（50分）下面的说法是否正确？如果错误，请说明理由或举出相应的反例；如果正确，请给出证明.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">C[0,1]</span> 在 <span class="tex-math">L^{\infty}[0,1]</span> 中稠密.</p>
<p><strong>【解答】</strong> <span class="tex-math">\times</span>（原卷手写批注）</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">\left\{(x_1, x_2, \dots) \in \ell^2 : \displaystyle\sum_{n=1}^{\infty} \frac{x_n}{n} = 0\right\}</span> 是 <span class="tex-math">\ell^2</span> 的闭子空间.</p>
<p><strong>【解答】</strong> <span class="tex-math">\checkmark</span>（原卷手写批注）</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>若一个 Hilbert 空间中任何有界序列均有收敛子列，则这个 Hilbert 空间一定是有限维的.</p>
<p><strong>【解答】</strong> <span class="tex-math">\checkmark</span>（原卷手写批注）</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>一个 Hilbert 空间可分当且仅当它有可数的正交规范基.</p>
<p><strong>【解答】</strong> <span class="tex-math">\checkmark</span>（原卷手写批注）</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15分）设 <span class="tex-math">(X, \rho)</span> 是一个度量空间，<span class="tex-math">\alpha &gt; 0</span>. 假设 <span class="tex-math">A \subset X</span> 满足对任意 <span class="tex-math">x, y \in A</span> 且 <span class="tex-math">x \ne y</span>，必有 <span class="tex-math">\rho(x, y) \ge \alpha</span>. 证明：<span class="tex-math">A</span> 是完备的.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15分）设 <span class="tex-math">T : \ell^2 \to \ell^2</span> 定义为 <span class="tex-math tex-display">T(x_1, x_2, \cdots) := (x_3, x_4, \cdots).</span> <span class="tex-math">T_n := T^n</span>. 设 <span class="tex-math">x \in \ell^2</span> 固定. 计算：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">\{\|T_n x\|\}_{n=1}^{\infty}</span> 的上界.</p>
<p><strong>【解答】</strong> <span class="tex-math">\|x\|</span>，<span class="tex-math">\sum x_j^2</span>（原卷手写批注）</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">\limsup\limits_{n\to\infty} \|T_n x\|</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">0</span>（原卷手写批注）</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p><span class="tex-math">\limsup\limits_{n\to\infty} \|T_n\|</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">1</span>（原卷手写批注）</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（10分）我们知道 <span class="tex-math">C[0,1]</span> 上的标准范数是上确界范数 <span class="tex-math">\|x\|_{\infty} := \max\limits_{t \in [0,1]} |x(t)|</span>. 设 <span class="tex-math">\|\cdot\|</span> 是 <span class="tex-math">C[0,1]</span> 上另一个范数，使得 <span class="tex-math">C[0,1]</span> 完备并且满足 <span class="tex-math tex-display">\|x_n - x\| \to 0 \implies x_n(t) \to x(t), \quad \forall t \in [0,1].</span> 证明：<span class="tex-math">\|\cdot\|</span> 等价于上确界范数.</p>
<p><strong>【解答】</strong> <span class="tex-math">\mathrm{id}</span>: continuous（原卷手写批注）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">X</span> 是一个 Banach 空间，<span class="tex-math">\mathcal{L}(X)</span> 是 <span class="tex-math">X</span> 上的有界线性算子的空间. <span class="tex-math tex-display">\mathcal{I}(X) := \{T \in \mathcal{L}(X) : T \text{ 可逆且逆算子有界}\}.</span> 证明：<span class="tex-math">\mathcal{I}(X)</span> 是 <span class="tex-math">\mathcal{L}(X)</span> 中开集.</p>
<p><strong>【解答】</strong> <span class="tex-math">B(\mathrm{Id}, 1)</span> is invertible（原卷手写批注）</p>
</dd>
</dl>
</div>
