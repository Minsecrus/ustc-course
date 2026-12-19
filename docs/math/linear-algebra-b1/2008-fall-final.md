---
title: "2008 年秋季学期线性代数 B1 期末试卷"
---

# 2008 年秋季学期线性代数 B1 期末试卷

<div class="exam-links">

[下载 PDF（65 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2008-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2008-fall-final/2008-fall-final.tex)

</div>

## 1. 填空题（35 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">A, B</span> 均为 <span class="tex-math">n</span> 阶方阵，<span class="tex-math">|A| = -3</span>，<span class="tex-math">|B| = -2</span>，则 <span class="tex-math">A^* = \underline{\hspace{2cm}}</span><span class="exam-errata">（勘误：疑为 <span class="tex-math">|A^*|</span>）</span>，<span class="tex-math">|B^{-1}| = \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\alpha = (1, 2, 3)^T</span>，<span class="tex-math">\beta = (1, -1, 1)</span>，<span class="tex-math">\alpha\beta = \underline{\hspace{2cm}}</span>，<span class="tex-math">(\alpha\beta)^2 = \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">A = \operatorname{diag}\left(\dfrac{1}{3}, \dfrac{1}{4}, \dfrac{1}{7}\right)</span>，<span class="tex-math">A^{-1}BA = BA + 6AA</span>，<span class="tex-math">|B^*| = \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha_1 = (1, 0, 0)^T</span>，<span class="tex-math">\alpha_2 = (a, 1, 0)^T</span>，<span class="tex-math">\alpha_3 = (c, b, 1)^T</span>，则三阶方阵 <span class="tex-math">(\alpha_1, \alpha_2, \alpha_3)</span> 的逆矩阵为 <span class="tex-math">\underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">n \geqslant 2</span>，<span class="tex-math">\beta_1 = (1, 2, \cdots, n)^T</span>，<span class="tex-math">\beta_2 = (2, 3, \cdots, n + 1)^T</span>，<span class="tex-math">\beta_n = (n, n + 1, \cdots, 2n - 1)^T</span>，则 <span class="tex-math">n</span> 阶方阵 <span class="tex-math">\operatorname{rank}(\beta_1, \cdots, \beta_n) = \underline{\hspace{2cm}}</span><span class="exam-errata">（勘误：措辞有误，意为 <span class="tex-math">n</span> 阶方阵 <span class="tex-math">(\beta_1,\cdots,\beta_n)</span> 的秩；且 <span class="tex-math">\beta_2</span> 与 <span class="tex-math">\beta_n</span> 间略去“<span class="tex-math">\cdots</span>”）</span>.</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>设 <span class="tex-math tex-display">A = \begin{pmatrix} a_{11} &amp; a_{12} &amp; a_{13} \\ a_{21} &amp; a_{22} &amp; a_{23} \\ a_{31} &amp; a_{32} &amp; a_{33} \end{pmatrix}, \quad
P_1 = \begin{pmatrix} 1 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 0 \\ 2 &amp; 0 &amp; 1 \end{pmatrix}, \quad
P_2 = \begin{pmatrix} 0 &amp; 0 &amp; 1 \\ 0 &amp; 1 &amp; 0 \\ 1 &amp; 0 &amp; 0 \end{pmatrix},</span> 则 <span class="tex-math">P_1^{99} A P_2^{99} = \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为三阶矩阵，特征值分别为 <span class="tex-math">3, 2, 1</span>，其对应特征向量分别为 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span>，记 <span class="tex-math">P = (\alpha_3, \alpha_1, \alpha_2)</span>，则 <span class="tex-math">P^{-1}AP = \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p><span class="tex-math">n</span> 维实向量 <span class="tex-math">X, Y</span>，满足 <span class="tex-math">|X + Y|^2 = |X|^2 + |Y|^2</span>，则 <span class="tex-math">X</span> 与 <span class="tex-math">Y = \underline{\hspace{2cm}}</span><span class="exam-errata">（勘误：原文多出“<span class="tex-math">=</span>”，或漏写“的内积”）</span>.</p>
</dd>
<dt><span>(9)</span></dt>
<dd>
<p>若上三角阵 <span class="tex-math">A</span> 是正交矩阵，则 <span class="tex-math">A</span> 主对角线上的元素 <span class="tex-math">a_{ii} = \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(10)</span></dt>
<dd>
<p>设三阶矩阵 <span class="tex-math">A</span> 的特征值为 <span class="tex-math">2, 4, 5</span>，<span class="tex-math">B = A^{-1} - 2I</span>，则 <span class="tex-math">B</span> 的特征值为 <span class="tex-math">\underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(11)</span></dt>
<dd>
<p><span class="tex-math">\lambda = \underline{\hspace{2cm}}</span> 时，方程 <span class="tex-math">x^2 + (\lambda + 1)y^2 + \lambda^2 z^2 + 2x + 2z = 1</span> 表示椭球面.</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>2.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">V = M_2(\mathbb{R}) = \left\{\alpha = \begin{pmatrix} a &amp; b \\ c &amp; d \end{pmatrix} : a, b, c, d \in \mathbb{R}\right\}</span>. <span class="tex-math">\forall \alpha = \begin{pmatrix} a &amp; b \\ c &amp; d \end{pmatrix} \in V</span>，线性变换 <span class="tex-math">\mathscr{A}\alpha = \begin{pmatrix} d &amp; c \\ b &amp; a \end{pmatrix}</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>验证 (E)：<span class="tex-math">E_1 = \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 1 \end{pmatrix}</span>，<span class="tex-math">E_2 = \begin{pmatrix} 0 &amp; 1 \\ 1 &amp; 0 \end{pmatrix}</span>，<span class="tex-math">E_3 = \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; -1 \end{pmatrix}</span>，<span class="tex-math">E_4 = \begin{pmatrix} 0 &amp; -1 \\ 1 &amp; 0 \end{pmatrix}</span> 是 <span class="tex-math">V</span> 的一组基.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\alpha = \begin{pmatrix} 1 &amp; 2 \\ 4 &amp; 3 \end{pmatrix}</span> 在 (E) 下的坐标 <span class="tex-math">X</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求线性变换 <span class="tex-math">\mathscr{A}</span> 在 (E) 下的表示矩阵.</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">\alpha_1, \cdots, \alpha_{n-1}</span> 是 <span class="tex-math">\mathbb{R}^n</span> 中的线性无关组，<span class="tex-math">\beta_1, \beta_2</span> 都与 <span class="tex-math">\alpha_1, \cdots, \alpha_{n-1}</span> 正交. 证明：<span class="tex-math">\beta_1</span> 和 <span class="tex-math">\beta_2</span> 线性相关.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（18 分）已知 <span class="tex-math">f(x, y, z) = 4x^2 - 6y^2 - 6z^2 - 4yz</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出 <span class="tex-math">f(x, y, z)</span> 的二次型矩阵.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>用正交变换化二次型 <span class="tex-math">f(x, y, z)</span> 为标准型.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>判断曲面 <span class="tex-math">f(x, y, z) = 1</span> 的类型.</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（16 分）已知非齐次方程组 <span class="tex-math tex-display">\begin{cases}
x_1 + x_2 + x_3 + x_4 = -1 \\
4x_1 + 3x_2 + 5x_3 - x_4 = -1 \\
ax_1 + x_2 + 3x_3 + bx_4 = 1
\end{cases}</span> 有 <span class="tex-math">3</span> 个线性无关的解.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：方程组系数矩阵 <span class="tex-math">A</span> 的秩为 <span class="tex-math">2</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">a, b</span> 的值及方程组的通解.</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶实矩阵，<span class="tex-math">A^2 = kA</span><span class="exam-errata">（勘误：漏写条件 <span class="tex-math">k \neq 0</span>）</span>. 证明：<span class="tex-math">A</span> 可相似对角化.</p>
</dd>
</dl>
</div>
