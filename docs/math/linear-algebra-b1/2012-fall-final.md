---
title: "2012 年秋季学期线性代数 B1 期末试卷"
---

# 2012 年秋季学期线性代数 B1 期末试卷

<div class="exam-links">

[下载 PDF（61 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2012-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2012-fall-final/2012-fall-final.tex)

</div>

## 1. 填空题（30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 2 &amp; 2 \\ 2 &amp; a \end{pmatrix}</span>，<span class="tex-math">B = \begin{pmatrix} 4 &amp; b \\ 3 &amp; 1 \end{pmatrix}</span>. <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 相抵的充要条件是 <span class="tex-math">\underline{\hspace{2cm}}</span>；<span class="tex-math">A</span> 与 <span class="tex-math">B</span> 相似的充要条件是 <span class="tex-math">\underline{\hspace{2cm}}</span>；<span class="tex-math">A</span> 与 <span class="tex-math">B</span> 相合的充要条件是 <span class="tex-math">\underline{\hspace{2cm}}</span>；矩阵方程 <span class="tex-math">AX = B</span> 有解但矩阵方程 <span class="tex-math">BY = A</span> 无解的充要条件是 <span class="tex-math">\underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">3</span> 阶非零方阵. 若 <span class="tex-math">a_{ij} + A_{ij} = 0</span>（<span class="tex-math">\forall i, j</span>），则 <span class="tex-math">\det A = \underline{\hspace{2cm}}</span>，<span class="tex-math">A^{-1} = \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^3</span> 的线性变换 <span class="tex-math">\mathscr{A}</span> 将 <span class="tex-math">\alpha_1 = \begin{pmatrix} 2 \\ 3 \\ 5 \end{pmatrix}, \alpha_2 = \begin{pmatrix} 0 \\ 1 \\ 2 \end{pmatrix}, \alpha_3 = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}</span> 分别变为 <span class="tex-math">\begin{pmatrix} 1 \\ 2 \\ 0 \end{pmatrix}, \begin{pmatrix} 2 \\ 4 \\ -1 \end{pmatrix}, \begin{pmatrix} 3 \\ 0 \\ 5 \end{pmatrix}</span>；则 <span class="tex-math">\mathscr{A}</span> 在基 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 下的矩阵为 <span class="tex-math">\underline{\hspace{2cm}}</span>，<span class="tex-math">\mathscr{A}</span> 在自然基下的矩阵为 <span class="tex-math">\underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>如果正交矩阵 <span class="tex-math">A</span> 的每个元素都是 <span class="tex-math">\dfrac{1}{2n}</span> 或 <span class="tex-math">-\dfrac{1}{2n}</span>，则 <span class="tex-math">A</span> 的阶为 <span class="tex-math">\underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 是 <span class="tex-math">n</span> 阶实对称矩阵，且 <span class="tex-math">A^2 = -A</span>，则 <span class="tex-math">A</span> 的规范型为 <span class="tex-math">\underline{\hspace{2cm}}</span>.</p>
</dd>
</dl>
</div>

## 2. 判断题（20 分）（判断下列命题是否正确，并简要给出理由）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha_1, \dots, \alpha_m \in F^n</span> 为一组向量，<span class="tex-math">n \times m</span> 矩阵 <span class="tex-math">A = (\alpha_1, \dots, \alpha_m)</span> 经有限次初等行变换成为 <span class="tex-math">B = (\beta_1, \dots, \beta_m)</span>，则向量组 <span class="tex-math">\alpha_1, \dots, \alpha_m</span> 与向量组 <span class="tex-math">\beta_1, \dots, \beta_m</span> 等价.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">3</span> 阶实方阵；若 <span class="tex-math">A</span> 不实相似于上三角阵，则 <span class="tex-math">A</span> 不复相似于对角阵.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>秩为 <span class="tex-math">r</span> 的实对称矩阵可分解成 <span class="tex-math">r</span> 个秩为 <span class="tex-math">1</span> 的实对称矩阵之和.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>若 <span class="tex-math">A, B</span> 为同阶正定实对称方阵，则 <span class="tex-math">AB</span> 也正定.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>在 <span class="tex-math">\mathbb{R}^n</span> 中，若 <span class="tex-math">\beta_i</span> 与线性无关的向量组 <span class="tex-math">\alpha_1, \alpha_2, \dots, \alpha_{n-1}</span> 中的每个向量都正交（<span class="tex-math">i = 1, 2</span>），则 <span class="tex-math">\beta_1, \beta_2</span> 线性相关.</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; a \\ 1 &amp; 0 \end{pmatrix}</span>，<span class="tex-math">B = \begin{pmatrix} 0 &amp; 1 \\ 1 &amp; b \end{pmatrix}</span>. 当 <span class="tex-math">a, b</span> 分别取何值时，存在 <span class="tex-math">C</span> 使得 <span class="tex-math">AC - CA = B</span>，并求所有的 <span class="tex-math">C</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（12 分）已知二次型 <span class="tex-math">Q(X) = 4x_1^2 + 4x_2^2 + 4x_3^2 + 2x_1 x_2 + 2x_1 x_3 + 2x_2 x_3</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>给出二次型 <span class="tex-math">Q(X)</span> 的矩阵 <span class="tex-math">A</span> 和矩阵表示；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>使用正交变换 <span class="tex-math">X = PY</span> 将 <span class="tex-math">Q(X)</span> 化为标准形；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>给出 <span class="tex-math">Q(X) = 6</span> 的几何意义，并作示意图.</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">V = M_2(\mathbb{R})</span>，<span class="tex-math">C = \begin{pmatrix} 1 &amp; 1 \\ 0 &amp; 0 \end{pmatrix}</span>，<span class="tex-math">\mathscr{A}(\alpha) = C\alpha + \alpha C</span>，<span class="tex-math">\forall \alpha \in V</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>给出 <span class="tex-math">V</span> 的一组基 <span class="tex-math">(B)</span> 及 <span class="tex-math">\dim V</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathscr{A}</span> 在基 <span class="tex-math">(B)</span> 下的矩阵 <span class="tex-math">A</span>，并求 <span class="tex-math">A</span> 和 <span class="tex-math">\mathscr{A}</span> 的全部特征值与特征向量；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">A</span> 可否相似对角化？若能，试求 <span class="tex-math">P</span> 使 <span class="tex-math">P^{-1}AP</span> 为对角阵 <span class="tex-math">\Lambda</span>，并求 <span class="tex-math">V</span> 的一组基 <span class="tex-math">(E)</span> 使 <span class="tex-math">\mathscr{A}</span> 在基 <span class="tex-math">(E)</span> 下的矩阵为对角阵 <span class="tex-math">\Lambda</span>；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>给出从基 <span class="tex-math">(B)</span> 到基 <span class="tex-math">(E)</span> 的过渡矩阵和 <span class="tex-math">D = \begin{pmatrix} 2 &amp; 3 \\ -1 &amp; -2 \end{pmatrix}</span> 在基 <span class="tex-math">(E)</span> 下的坐标.</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10 分）已知三阶矩阵 <span class="tex-math">A</span> 和三维列向量 <span class="tex-math">X</span>，求<span class="exam-errata">（勘误：疑为“若”或“设”）</span>向量组 <span class="tex-math">X, AX, A^2X</span> 线性无关，且满足 <span class="tex-math">A^3X = 3AX - 2A^2X</span>，记 <span class="tex-math">P = (X\ AX\ A^2X)</span>. 求：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">B = P^{-1}AP</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\det(A - I)</span>.</p>
</dd>
</dl>
</dd>
</dl>
</div>
