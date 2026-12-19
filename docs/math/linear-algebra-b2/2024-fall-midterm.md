---
title: "2024 年秋季学期线性代数 B2 期中试卷"
---

# 2024 年秋季学期线性代数 B2 期中试卷

<div class="exam-links">

[下载 PDF（53 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b2/pdf/2024-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b2/latex/2024-fall-midterm/2024-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>Problem 1</span></dt>
<dd>
<p>（10 分）设多项式 <span class="tex-math">3x^3 + 2x^2 - 1 = 0</span> 的三个复根分别为 <span class="tex-math">r_1, r_2, r_3</span>，求复系数多项式 <span class="tex-math">f(x)</span>，使得它的根为 <span class="tex-math">r_1^3, r_2^3, r_3^3</span>。</p>
</dd>
<dt><span>Problem 2</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math tex-display">A = \begin{pmatrix} 4 &amp; 3 &amp; -4 \\ -1 &amp; 0 &amp; 2 \\ 1 &amp; 1 &amp; 0 \end{pmatrix},</span> 求矩阵 <span class="tex-math">xI - A</span> 的 Smith 标准型。</p>
</dd>
<dt><span>Problem 3</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">\mathcal{F}</span> 是域，矩阵 <span class="tex-math">A, B \in \mathcal{F}^{m\times n}</span>，证明 <span class="tex-math tex-display">\operatorname{rank}\begin{pmatrix} A &amp; B \\ B &amp; A \end{pmatrix} = \operatorname{rank}(A + B) + \operatorname{rank}(A - B).</span></p>
</dd>
<dt><span>Problem 4</span></dt>
<dd>
<p>（25 分）设 <span class="tex-math">V = \mathbb{R}^{2\times 2}</span> 是实线性空间，<span class="tex-math">A = \begin{pmatrix} 0 &amp; 1 \\ 1 &amp; 0 \end{pmatrix}</span>。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>试求 <span class="tex-math">V</span> 的一组基，使得线性变换 <span class="tex-math">\mathscr{A} : V \longrightarrow V,\ \mathscr{A}(X) = AX - XA</span> 在此基下的矩阵是形如 <span class="tex-math tex-display">\begin{pmatrix} \bm{O} &amp; \star \\ \bm{O} &amp; B \end{pmatrix}</span> 的矩阵，其中 <span class="tex-math">B</span> 可逆，<span class="tex-math">\bm{O}</span> 是零矩阵。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>试将线性变换 <span class="tex-math">f(X) = \operatorname{Tr}(AXA)</span> 表示为 <span class="tex-math">V</span> 的基 <span class="tex-math tex-display">\left\{
e_1 = \begin{pmatrix} 1 &amp; -1 \\ 0 &amp; 0 \end{pmatrix},\quad
e_2 = \begin{pmatrix} 0 &amp; 1 \\ -1 &amp; 0 \end{pmatrix},\quad
e_3 = \begin{pmatrix} 0 &amp; 0 \\ 1 &amp; -1 \end{pmatrix},\quad
e_4 = \begin{pmatrix} 0 &amp; 0 \\ 0 &amp; 1 \end{pmatrix}
\right\}</span> 的对偶基 <span class="tex-math">\{e_1^\star, e_2^\star, e_3^\star, e_4^\star\}</span> 的线性组合。</p>
</dd>
</dl>
</dd>
<dt><span>Problem 5</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">V</span> 是线性空间，<span class="tex-math">V_i\ (i \in I)</span> 是它的子空间，这里 <span class="tex-math">V</span> 的维数和指标集 <span class="tex-math">I</span> 的阶数均可能无限。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>令 <span class="tex-math">\sum_{i\in I} V_i</span> 表示形如 <span class="tex-math">\sum_{i\in I} \alpha_i</span>（其中 <span class="tex-math">\alpha_i \in V_i</span> 且只有有限多个 <span class="tex-math">\alpha_i \ne 0</span>）的向量组成的集合，证明：<span class="tex-math">\sum_{i\in I} V_i</span> 是 <span class="tex-math">V</span> 的子空间。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>若对于任意 <span class="tex-math">\alpha \in \sum_{i\in I} V_i</span>，均存在唯一的分解 <span class="tex-math">\alpha = \sum_{i\in I} \alpha_i\ (\alpha_i \in V_i)</span>，则称 <span class="tex-math">\sum_{i\in I} V_i</span> 为直和，证明：<span class="tex-math">\sum_{i\in I} V_i</span> 为直和当且仅当对 <span class="tex-math">I</span> 的任意有限子集合 <span class="tex-math">J</span>，<span class="tex-math">\sum_{i\in J} V_i</span> 均为直和。</p>
</dd>
</dl>
</dd>
<dt><span>Problem 6</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">\mathcal{F}</span> 是域，<span class="tex-math">A = (a_{ij}) \in \mathcal{F}^{n\times n}</span>，证明：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>若 <span class="tex-math">A</span> 可逆，矩阵 <span class="tex-math">B \in \mathcal{F}^{n\times m}</span> 和 <span class="tex-math">C \in \mathcal{F}^{m\times n}</span>，则 <span class="tex-math">\det(A + BC) = \det(A)\det(I_m + CA^{-1}B)</span>。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>以 <span class="tex-math">A_{ij}</span> 表示 <span class="tex-math">a_{ij}</span> 的代数余子式，则 <span class="tex-math tex-display">\begin{vmatrix}
a_{11} + x_1 y_1 &amp; a_{12} + x_1 y_2 &amp; \cdots &amp; a_{1n} + x_1 y_n \\
a_{21} + x_2 y_1 &amp; a_{22} + x_2 y_2 &amp; \cdots &amp; a_{2n} + x_2 y_n \\
\vdots           &amp; \vdots           &amp;        &amp; \vdots           \\
a_{n1} + x_n y_1 &amp; a_{n2} + x_n y_2 &amp; \cdots &amp; a_{nn} + x_n y_n
\end{vmatrix}
= \det(A) + \sum_{i,j=1}^{n} A_{ij} x_i y_j.</span></p>
</dd>
</dl>
</dd>
<dt><span>Problem 7</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">S = \begin{pmatrix} 0 &amp; 1 \\ -1 &amp; 0 \end{pmatrix},\ T = \begin{pmatrix} 1 &amp; 1 \\ 0 &amp; 1 \end{pmatrix}</span>，证明：行列式等于 <span class="tex-math">1</span> 的二阶整数方阵 <span class="tex-math">A</span> 均可以表示为有限个 <span class="tex-math">S, T</span> 以及 <span class="tex-math">T^{-1}</span> 的乘积。</p>
</dd>
</dl>
</div>
