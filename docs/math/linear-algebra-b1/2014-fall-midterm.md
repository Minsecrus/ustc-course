---
title: "2014 年秋季学期线性代数 B1 期中试卷"
---

# 2014 年秋季学期线性代数 B1 期中试卷

<div class="exam-links">

[下载 PDF（52 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2014-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2014-fall-midterm/2014-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（4 分 <span class="tex-math">\times</span> 6 = 24 分）填空题。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>三阶行列式的几何意义是 <span class="blank"></span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对正整数 <span class="tex-math">n</span>，方程 <span class="tex-math">z^n = 1</span> 的根为 <span class="blank"></span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>点 <span class="tex-math">(1, 1, 1)</span> 到直线 <span class="tex-math">\dfrac{x + 1}{4} = \dfrac{y + 2}{5} = \dfrac{z + 3}{6}</span> 的距离为 <span class="blank"></span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>将 <span class="tex-math">Oyz</span> 面上的曲线 <span class="tex-math">f(y, z) = 0</span> 绕 <span class="tex-math">Oz</span> 轴旋转一周所得旋转曲面的方程为 <span class="blank"></span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>常见的二次曲面有椭球面、二次锥面、二次柱面和 <span class="blank"></span> 等。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶方阵，若 <span class="tex-math">\operatorname{rank}A = r</span>，则 <span class="tex-math">\operatorname{rank}A^* =</span> <span class="blank"></span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（5 分 <span class="tex-math">\times</span> 5 = 25 分）判断题（判断下列命题是否正确，并简要给出理由）。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对空间任意三个向量 <span class="tex-math">\vec{a}, \vec{b}, \vec{c}</span>，必有 <span class="tex-math">(\vec{a} \cdot \vec{b}) \cdot \vec{c} = \vec{a} \cdot (\vec{b} \cdot \vec{c})</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对空间任意三个向量 <span class="tex-math">\vec{a}, \vec{b}, \vec{c}</span>，必有 <span class="tex-math">(\vec{a} \times \vec{b}) \times \vec{c} = \vec{a} \times (\vec{c} \times \vec{b}) - \vec{b} \times (\vec{c} \times \vec{a})</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若 <span class="tex-math">A, B</span> 分别为 <span class="tex-math">m \times n</span> 和 <span class="tex-math">n \times m</span> 矩阵，则 <span class="tex-math">\det(AB) = \det(BA)</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>若 <span class="tex-math">A, B</span> 分别为 <span class="tex-math">m \times n</span> 和 <span class="tex-math">n \times m</span> 矩阵，则 <span class="tex-math">(AB)^T = A^T B^T</span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">A^*</span> 为 <span class="tex-math">n</span> 阶矩阵 <span class="tex-math">A</span> 的伴随，则 <span class="tex-math">\det A^* = (\det A)^{n-1}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math tex-display">A = \begin{pmatrix}
    1 &amp; 2 &amp; 3 \\
    2 &amp; 2 &amp; 1 \\
    3 &amp; 4 &amp; 3
  \end{pmatrix}, \quad
  B = \begin{pmatrix}
    2 &amp; 1 \\
    5 &amp; 3
  \end{pmatrix}, \quad
  C = \begin{pmatrix}
    1 &amp; 3 \\
    2 &amp; 0 \\
    3 &amp; 1
  \end{pmatrix},</span> 解方程 <span class="tex-math">AXB = C</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（8 分）解线性方程组 <span class="tex-math tex-display">\begin{cases}
    ax + y + z + 1 = 0, \\
    x + ay + z + 2 = 0, \\
    x + y - 2z + 3 = 0,
  \end{cases}</span> 指出其几何意义并作示意图。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（8 分）计算 <span class="tex-math">n</span> 阶方阵 <span class="tex-math tex-display">A = \begin{pmatrix}
    a &amp; 1 &amp; \cdots &amp; 1 &amp; 1 \\
    1 &amp; a &amp; \cdots &amp; 1 &amp; 1 \\
    \vdots &amp; \vdots &amp; \vdots &amp; \vdots &amp; \vdots \\
    1 &amp; 1 &amp; \cdots &amp; a &amp; 1 \\
    1 &amp; 1 &amp; \cdots &amp; 1 &amp; a
  \end{pmatrix}</span> 的行列式和秩。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（9 分）设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶方阵，证明 <span class="tex-math">\operatorname{rank}A + \operatorname{rank}(I - A) \geq n</span>，且等号成立的充分必要条件是 <span class="tex-math">A^2 = A</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（9 分）设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶非零方阵，<span class="tex-math">n \geq 3</span>，且 <span class="tex-math">A_{ij} = a_{ij},\, i, j = 1, 2, \ldots, n</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">a_{ij} \in \mathbb{R},\, i, j = 1, 2, \ldots, n</span>，证明 <span class="tex-math">A</span> 可逆并求 <span class="tex-math">\det(A)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">a_{ij} \in \mathbb{C},\, i, j = 1, 2, \ldots, n</span>，则结果又如何？</p>
</dd>
</dl>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（9 分）设 <span class="tex-math">A, B</span> 分别为 <span class="tex-math">l \times m</span> 和 <span class="tex-math">m \times n</span> 矩阵，试证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">ABX = 0</span> 与 <span class="tex-math">BX = 0</span> 同解 <span class="tex-math">\Leftrightarrow \operatorname{rank}(AB) = \operatorname{rank}B</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">A</span> 为实矩阵，则 <span class="tex-math">\operatorname{rank}(A^T A) = \operatorname{rank}A</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
