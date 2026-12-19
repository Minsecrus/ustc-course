---
title: "2009 年秋季学期线性代数 B1 期末试卷"
---

# 2009 年秋季学期线性代数 B1 期末试卷

<div class="exam-links">

[下载 PDF（58 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2009-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2009-fall-final/2009-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<h2 class="unnumbered" id="填空题5-分-times-8-40-分">1. 填空题（5 分 <span class="tex-math">\times</span> 8 = 40 分）</h2>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\begin{pmatrix} 1 &amp; 2 &amp; 2 \\ 0 &amp; 1 &amp; 2 \\ 0 &amp; 0 &amp; 1 \end{pmatrix}^{-1} = \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">a_1 = (1, 2, -1, 4)</span>，<span class="tex-math">a_2 = (9, 100, 10, 4)</span>，<span class="tex-math">a_3 = (-2, -4, 2, -8)</span> 生成的 <span class="tex-math">\mathbb{R}^4</span> 的子空间的维数等于 <span class="tex-math">\underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 阶方阵 <span class="tex-math">A</span> 满足 <span class="tex-math">A^2 - A - 2I = 0</span>，其中 <span class="tex-math">I</span> 是单位阵，则 <span class="tex-math">A^{-1} = \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 2 &amp; 2 \\ 2 &amp; 1 &amp; 2 \\ 2 &amp; 2 &amp; 1 \end{pmatrix}</span>，则 <span class="tex-math">A^{2010}</span> 的全体特征值为 <span class="tex-math">\underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; a &amp; a \\ a &amp; 1 &amp; a \\ a &amp; a &amp; 1 \end{pmatrix}</span> 是正定矩阵，则 <span class="tex-math">a</span> 的取值范围是 <span class="tex-math">\underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>每个元素的绝对值都相等的实二阶正交阵一共有 <span class="tex-math">\underline{\hspace{2cm}}</span> 个.</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>设矩阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; a &amp; 1 \\ a &amp; 1 &amp; b \\ 1 &amp; b &amp; 1 \end{pmatrix}</span> 与 <span class="tex-math">B = \begin{pmatrix} 0 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 0 \\ 0 &amp; 0 &amp; 2 \end{pmatrix}</span> 相似，则 <span class="tex-math">a = \underline{\hspace{2cm}}</span>，<span class="tex-math">b = \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^3</span> 是赋予通常内积的三维欧氏空间，<span class="tex-math">(a, b, c)</span> 是长度为 <span class="tex-math">1</span> 的向量，<span class="tex-math">W</span> 是由方程 <span class="tex-math">ax + by + cz = 0</span> 给定的平面. 设线性变换 <span class="tex-math">\mathscr{A}</span> 把 <span class="tex-math">\mathbb{R}^3</span> 中的向量映为它在平面 <span class="tex-math">W</span> 上的投影向量，那么 <span class="tex-math">\mathscr{A}</span> 在标准正交基 <span class="tex-math">e_1 = (1, 0, 0), e_2 = (0, 1, 0), e_3 = (0, 0, 1)</span> 之下的矩阵是 <span class="tex-math">\underline{\hspace{2cm}}</span>.</p>
</dd>
</dl>
</div>

## 2. 解答题（60 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（10 分）问 <span class="tex-math">\lambda</span> 为何值时，线性方程组 <span class="tex-math tex-display">\begin{cases}
(2 - \lambda)x_1 + 2x_2 - 2x_3 = 1 \\
2x_1 + (5 - \lambda)x_2 - 4x_3 = 2 \\
-2x_1 - 4x_2 + (5 - \lambda)x_3 = -\lambda - 1
\end{cases}</span> 有唯一解、无解或有无穷多解？并在有无穷多解时求其通解.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">\lambda_1, \lambda_2, \dots, \lambda_s</span> 是数域 <span class="tex-math">F</span> 上的 <span class="tex-math">n</span> 阶方阵 <span class="tex-math">A</span> 的不同特征值，<span class="tex-math">X_1^{(i)}, \dots, X_{m_i}^{(i)}</span> 是 <span class="tex-math">A</span> 的属于 <span class="tex-math">\lambda_i</span> 的线性无关的特征向量（<span class="tex-math">i = 1, \dots, s</span>）. 证明：向量组 <span class="tex-math">X_1^{(1)}, \dots, X_{m_1}^{(1)}, X_1^{(2)}, \dots, X_{m_2}^{(2)}, \dots, X_1^{(s)}, \dots, X_{m_s}^{(s)}</span> 线性无关.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">\alpha_1, \dots, \alpha_m</span> 为欧氏空间 <span class="tex-math">V</span> 中的向量. 证明：<span class="tex-math">\alpha_1, \dots, \alpha_m</span> 线性无关的充分必要条件是矩阵 <span class="tex-math tex-display">\begin{pmatrix}
(\alpha_1, \alpha_1) &amp; (\alpha_1, \alpha_2) &amp; \cdots &amp; (\alpha_1, \alpha_m) \\
(\alpha_2, \alpha_1) &amp; (\alpha_2, \alpha_2) &amp; \cdots &amp; (\alpha_2, \alpha_m) \\
\vdots &amp; \vdots &amp; \vdots &amp; \vdots \\
(\alpha_m, \alpha_1) &amp; (\alpha_m, \alpha_2) &amp; \cdots &amp; (\alpha_m, \alpha_m)
\end{pmatrix}</span> 为正定阵，其中 <span class="tex-math">(\cdot, \cdot)</span> 是 <span class="tex-math">V</span> 的内积.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>（15 分）用正交变换化二次型 <span class="tex-math">Q(x_1, x_2, x_3) = x_1^2 + x_2^2 + x_3^2 + 4x_1 x_2 + 4x_1 x_3 + 4x_2 x_3</span> 为标准形并指出曲面 <span class="tex-math">Q(x_1, x_2, x_3) = 1</span> 的类型.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">V = \{X \in \mathbb{R}^{2 \times 2} \mid \operatorname{tr} X = 0\}</span>.</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>证明 <span class="tex-math">V</span> 是实数域上的线性空间，并求 <span class="tex-math">V</span> 的维数.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>设线性变换 <span class="tex-math">\mathscr{A} : V \to V</span>，<span class="tex-math">\mathscr{A}(X) = 2X + X^T</span>. 求 <span class="tex-math">V</span> 的一组基使 <span class="tex-math">\mathscr{A}</span> 在这组基下的矩阵为对角阵.</p>
</dd>
</dl>
</dd>
</dl>
</div>
