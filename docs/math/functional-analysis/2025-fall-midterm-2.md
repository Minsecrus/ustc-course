---
title: "2025 年秋季学期泛函分析期中试卷（第二套）"
---

# 2025 年秋季学期泛函分析期中试卷（第二套）

<div class="exam-links">

[下载 PDF（60 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/functional-analysis/pdf/2025-fall-midterm-2.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/functional-analysis/latex/2025-fall-midterm-2/2025-fall-midterm-2.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>题 1 (20 分).</strong> 判断下面的命题是否正确，不需要证明或给反例。</p>
<dl class="exam-list">
<dt><span><em>(a)</em></span></dt>
<dd>
<p>度量空间中的压缩映射必有不动点。</p>
</dd>
<dt><span><em>(b)</em></span></dt>
<dd>
<p>赋范线性空间的有限维线性子空间都是闭子空间。</p>
</dd>
<dt><span><em>(c)</em></span></dt>
<dd>
<p>Hilbert 空间中的有界闭集都是紧集。</p>
</dd>
<dt><span><em>(d)</em></span></dt>
<dd>
<p>可分的 Hilbert 空间必有可数 Hamel 基。</p>
</dd>
</dl>
<p><strong>题 2 (15 分).</strong></p>
<dl class="exam-list">
<dt><span><em>(a)</em></span></dt>
<dd>
<p>叙述一致有界原理（无需证明）。</p>
</dd>
<dt><span><em>(b)</em></span></dt>
<dd>
<p>举例说明一致有界原理中完备性的假设不可缺少。</p>
</dd>
</dl>
<p><strong>题 3 (15 分).</strong> 设 <span class="tex-math">E</span> 和 <span class="tex-math">F</span> 是 Banach 空间 <span class="tex-math">X</span> 的闭子空间且 <span class="tex-math">\dim(E) &lt; \infty</span>。证明 <span class="tex-math">E + F</span> 是 <span class="tex-math">X</span> 的闭子空间。</p>
<p><strong>题 4 (20 分).</strong> 给定 <span class="tex-math">0 &lt; \alpha \le 1</span>，定义 <span class="tex-math">[0, 1]</span> 上的 <span class="tex-math">\alpha</span>-阶 Hölder 空间为： <span class="tex-math tex-display">C^{0,\alpha}[0, 1] := \{f \in C[0, 1] : [f]_\alpha &lt; \infty\}.</span> 进一步，定义 <span class="tex-math">\|f\|_{C^{0,\alpha}} := \|f\|_{\sup} + [f]_\alpha</span>，其中 <span class="tex-math tex-display">[f]_\alpha := \sup_{\substack{x, y \in [0, 1] \\ x \ne y}} \frac{|f(x) - f(y)|}{|x - y|^\alpha}.</span></p>
<dl class="exam-list">
<dt><span><em>(a)</em></span></dt>
<dd>
<p>证明 <span class="tex-math">(C^{0,\alpha}[0, 1], \|\cdot\|_{C^{0,\alpha}})</span> 是 Banach 空间。</p>
</dd>
<dt><span><em>(b)</em></span></dt>
<dd>
<p>证明 <span class="tex-math">C^{0,\alpha}[0, 1]</span> 中任意（关于 <span class="tex-math">\|\cdot\|_{C^{0,\alpha}}</span>）有界序列有一致收敛（关于 <span class="tex-math">\|\cdot\|_{\sup}</span>）的子列。</p>
</dd>
</dl>
<p><strong>题 5 (20 分).</strong> 给定指标 <span class="tex-math">1 \le p &lt; r \le \infty</span>。</p>
<dl class="exam-list">
<dt><span><em>(a)</em></span></dt>
<dd>
<p>证明对任意 <span class="tex-math">f \in L^r[0, 1]</span>，有 <span class="tex-math">\|f\|_p \le \|f\|_r</span>，由此推出 <span class="tex-math">L^r[0, 1] \subset L^p[0, 1]</span>。</p>
</dd>
<dt><span><em>(b)</em></span></dt>
<dd>
<p>证明 <span class="tex-math">F_n := \{f \in L^r[0, 1] : \|f\|_r \le n\}</span> 为 <span class="tex-math">L^p[0, 1]</span> 中闭集。</p>
</dd>
<dt><span><em>(c)</em></span></dt>
<dd>
<p>证明 <span class="tex-math">F_n</span> 在 <span class="tex-math">L^p[0, 1]</span> 中无内点，由此推出 <span class="tex-math">L^r[0, 1]</span> 为 <span class="tex-math">L^p[0, 1]</span> 中第一纲集。</p>
</dd>
</dl>
<p><strong>题 6 (20 分).</strong> 考虑如下 Haar 函数族 <span class="tex-math">(H_n)_{n \in \mathbb{N}} \subset L^2[0, 1]</span>： <span class="tex-math tex-display">H_0(t) := 1, \quad
  H_{2^j + k}(t) :=
  \begin{cases}
    2^{j/2}, &amp; t \in \left[\frac{k}{2^j}, \frac{2k+1}{2^{j+1}}\right) \\[6pt]
    -2^{j/2}, &amp; t \in \left[\frac{2k+1}{2^{j+1}}, \frac{k+1}{2^j}\right) \\[6pt]
    0, &amp; t \notin \left[\frac{k}{2^j}, \frac{k+1}{2^j}\right),
  \end{cases}
  \quad \forall\, j \in \mathbb{N},\ \forall\, 0 \le k &lt; 2^j.</span></p>
<dl class="exam-list">
<dt><span><em>(a)</em></span></dt>
<dd>
<p>证明 <span class="tex-math">\{H_n\}_{n \in \mathbb{N}}</span> 构成 <span class="tex-math">L^2[0, 1]</span> 中的规范正交集。</p>
</dd>
<dt><span><em>(b)</em></span></dt>
<dd>
<p>证明对任意 <span class="tex-math">f \in C[0, 1]</span>，<span class="tex-math">f_N := \sum_{n=0}^{N} \langle f, H_n \rangle_{L^2[0, 1]} \cdot H_n</span> 一致收敛于 <span class="tex-math">f</span>，当 <span class="tex-math">N \to \infty</span>。</p>
</dd>
<dt><span><em>(c)</em></span></dt>
<dd>
<p>利用 <em>(a)</em> 和 <em>(b)</em> 证明 <span class="tex-math">\{H_n\}_{n \in \mathbb{N}}</span> 构成 <span class="tex-math">L^2[0, 1]</span> 的规范正交基。</p>
</dd>
</dl>
</div>
