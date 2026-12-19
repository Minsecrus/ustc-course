---
title: "2011 年秋季学期线性代数 B1 期中试卷"
---

# 2011 年秋季学期线性代数 B1 期中试卷

<div class="exam-links">

[下载 PDF（44 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2011-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2011-fall-midterm/2011-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（30 分）已知点 <span class="tex-math">A(1, 2, 3),\, B(2, 1, 4),\, C(1, 3, 5),\, D(3, 2, 1)</span>。求</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">B, C</span> 所在直线 <span class="tex-math">L</span> 的方程和 <span class="tex-math">A, B, C</span> 所在平面 <span class="tex-math">\Pi</span> 的方程；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\triangle ABC</span> 的面积 <span class="tex-math">S</span>、<span class="tex-math">\angle ABC</span> 和四面体 <span class="tex-math">ABCD</span> 的体积 <span class="tex-math">V</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">A</span> 到 <span class="tex-math">L</span> 的距离、<span class="tex-math">D</span> 到 <span class="tex-math">\Pi</span> 的距离和直线 <span class="tex-math">AB</span> 与 <span class="tex-math">CD</span> 之间的距离；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>过 <span class="tex-math">A, B, C, D</span> 的球面的方程和过 <span class="tex-math">A, B, C</span> 的圆的方程；</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>直线 <span class="tex-math">AB</span> 绕 <span class="tex-math">CD</span> 旋转一周所得曲面的方程，并指出曲面的类型。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（20 分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>当 <span class="tex-math">a, b</span> 分别取何值时，线性方程组 <span class="tex-math tex-display">\begin{cases}
      ax_1 + bx_2 + 2x_3 = 1, \\
      (b - 1)x_2 + x_3 = 0, \\
      ax_1 + bx_2 + (1 - b)x_3 = 3 - 2b
    \end{cases}</span> 有解，并求出其所有解；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math tex-display">A = \begin{pmatrix}
      1 &amp; -1 &amp; 0 &amp; 0 \\
      0 &amp; 1 &amp; -1 &amp; 0 \\
      0 &amp; 0 &amp; 1 &amp; -1 \\
      0 &amp; 0 &amp; 0 &amp; 1
    \end{pmatrix}, \quad
    B = \begin{pmatrix}
      2 &amp; 1 &amp; 3 &amp; 4 \\
      0 &amp; 2 &amp; 1 &amp; 3 \\
      0 &amp; 0 &amp; 2 &amp; 1 \\
      0 &amp; 0 &amp; 0 &amp; 2
    \end{pmatrix},</span> 解矩阵方程 <span class="tex-math">X(I - B^{-1}A)^T B^T = I</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（30 分）设 <span class="tex-math">A = (a_{ij})_{m \times n},\, B = (b_{ij})_{n \times m}</span>。若 <span class="tex-math">D_1 = \det(I_m - AB),\, D_2 = \det(I_n - BA),\, r_1 = r(I_m - AB),\, r_2 = r(I_n - BA)</span> 已知。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">D_1</span> 与 <span class="tex-math">D_2</span> 及 <span class="tex-math">\det\begin{pmatrix} I_m &amp; A \\ B &amp; I_n \end{pmatrix}</span> 之关系和 <span class="tex-math">r_1</span> 与 <span class="tex-math">r_2</span> 及 <span class="tex-math">r\begin{pmatrix} I_m &amp; A \\ B &amp; I_n \end{pmatrix}</span> 之关系；并求 <span class="tex-math tex-display">\begin{pmatrix}
      1 &amp; 0 &amp; \cdots &amp; 0 &amp; a_1 \\
      0 &amp; 1 &amp; \cdots &amp; 0 &amp; a_2 \\
      \vdots &amp; \vdots &amp; \vdots &amp; \vdots &amp; \vdots \\
      0 &amp; 0 &amp; \cdots &amp; 1 &amp; a_m \\
      b_1 &amp; b_2 &amp; \cdots &amp; b_m &amp; 1
    \end{pmatrix}
    \quad \text{和} \quad
    \begin{pmatrix}
      1 - a_1 b_1 &amp; -a_1 b_2 &amp; \cdots &amp; -a_1 b_m \\
      -a_2 b_1 &amp; 1 - a_2 b_2 &amp; \cdots &amp; -a_2 b_m \\
      \vdots &amp; \vdots &amp; \vdots &amp; \vdots \\
      -a_m b_1 &amp; -a_m b_2 &amp; \cdots &amp; 1 - a_m b_m
    \end{pmatrix}</span> 的秩和行列式；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：当 <span class="tex-math">m = n</span> 时，<span class="tex-math">\det(AB) = \det A \det(B)</span>；并求 <span class="tex-math tex-display">\det \begin{pmatrix}
      a &amp; b &amp; c &amp; d \\
      -b &amp; a &amp; d &amp; -c \\
      -c &amp; -d &amp; a &amp; b \\
      -d &amp; c &amp; -b &amp; a
    \end{pmatrix};</span> 当 <span class="tex-math">m \neq n</span> 时，给出关于 <span class="tex-math">\det(AB)</span> 的结论并证明之。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（30 分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>计算 <span class="tex-math">n</span> 阶 Vandermonde 行列式 <span class="tex-math">V_n(a_1, a_2, \ldots, a_n)</span>，并求 <span class="tex-math tex-display">D = \det \begin{pmatrix}
      1 &amp; a &amp; a^2 &amp; a^4 \\
      1 &amp; b &amp; b^2 &amp; b^4 \\
      1 &amp; c &amp; c^2 &amp; c^4 \\
      1 &amp; d &amp; d^2 &amp; d^4
    \end{pmatrix};</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math tex-display">A_n = \begin{pmatrix}
      a &amp; b &amp; 0 &amp; \cdots &amp; 0 &amp; 0 &amp; 0 \\
      c &amp; a &amp; b &amp; \cdots &amp; 0 &amp; 0 &amp; 0 \\
      0 &amp; c &amp; a &amp; \cdots &amp; 0 &amp; 0 &amp; 0 \\
      \vdots &amp; \vdots &amp; \vdots &amp; &amp; \vdots &amp; \vdots &amp; \vdots \\
      0 &amp; 0 &amp; 0 &amp; \cdots &amp; a &amp; b &amp; 0 \\
      0 &amp; 0 &amp; 0 &amp; \cdots &amp; c &amp; a &amp; b \\
      0 &amp; 0 &amp; 0 &amp; \cdots &amp; 0 &amp; c &amp; a
    \end{pmatrix},</span> 求 <span class="tex-math">\det(A_n)</span>；当 <span class="tex-math">a = 2,\, b = c = 1</span> 时，求 <span class="tex-math">A_n^{-1}</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
