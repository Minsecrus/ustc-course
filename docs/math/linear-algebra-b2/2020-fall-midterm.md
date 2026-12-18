---
title: "2020 年秋季学期线性代数 B2 期中试卷"
---

# 2020 年秋季学期线性代数 B2 期中试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-b2/2020-fall-midterm-answers) / [试题+答案](/math/linear-algebra-b2/2020-fall-midterm-with-answers) · [下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b2/pdf/2020-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b2/latex/2020-fall-midterm/2020-fall-midterm.tex)

</div>

## 一、填空（每空 4 分，共 40 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\begin{pmatrix} 1 &amp; \sqrt{3} \\ -\sqrt{3} &amp; 1 \end{pmatrix}^{2020} = \underline{\hspace{6em}}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">n</span> 阶行列式 <span class="tex-math">\det\begin{pmatrix}
3 &amp; 2 &amp; 0 &amp; 0 &amp; \cdots &amp; 0 \\
1 &amp; 3 &amp; 2 &amp; 0 &amp; \cdots &amp; 0 \\
0 &amp; 1 &amp; 3 &amp; 2 &amp; \cdots &amp; 0 \\
\vdots &amp; \vdots &amp; \ddots &amp; \ddots &amp; \ddots &amp; \vdots \\
0 &amp; 0 &amp; \cdots &amp; 1 &amp; 3 &amp; 2 \\
0 &amp; 0 &amp; \cdots &amp; 0 &amp; 1 &amp; 3
\end{pmatrix} = \underline{\hspace{6em}}</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>方阵 <span class="tex-math">\begin{pmatrix}
1 &amp; 0 &amp; 0 &amp; 0 &amp; 0 \\
2 &amp; 1 &amp; 0 &amp; 0 &amp; 0 \\
7 &amp; 9 &amp; 1 &amp; 0 &amp; 0 \\
10 &amp; 0 &amp; 0 &amp; 1 &amp; 3 \\
9 &amp; 3 &amp; 0 &amp; 0 &amp; 1
\end{pmatrix}</span> 的逆方阵为 <span class="tex-math">\underline{\hspace{8em}}</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设方阵 <span class="tex-math">A = \begin{pmatrix} 2 &amp; 2 &amp; 1 \\ 1 &amp; 1 &amp; 2 \\ 2 &amp; a &amp; b \end{pmatrix}</span> 的代数余子式满足 <span class="tex-math">A_{11} + A_{12} + A_{13} = 1</span>。则 <span class="tex-math">\det(A) = \underline{\hspace{6em}}</span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>假设 <span class="tex-math">A</span> 的伴随矩阵为 <span class="tex-math">A^* = \begin{pmatrix} 1 &amp; 1 &amp; 1 \\ 1 &amp; 0 &amp; 3 \\ 1 &amp; 2 &amp; 0 \end{pmatrix}</span>。则 <span class="tex-math">A = \underline{\hspace{8em}}</span>。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>设 <span class="tex-math">P\begin{pmatrix} 1 &amp; 2 &amp; 1 \\ 3 &amp; -1 &amp; 2 \end{pmatrix} = \begin{pmatrix} 7 &amp; 0 &amp; 5 \\ -2 &amp; 3 &amp; -1 \\ 4 &amp; 1 &amp; 3 \end{pmatrix}</span>。则 <span class="tex-math">P = \underline{\hspace{8em}}</span>。</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>设 <span class="tex-math">n \ge 2</span>，<span class="tex-math">M_n(\mathbb{C})</span> 为全体 <span class="tex-math">n</span> 阶复方阵组成的复线性空间。考虑线性变换 <span class="tex-math tex-display">\mathcal{A}\colon M_n(\mathbb{C}) \longrightarrow M_n(\mathbb{C})</span> 满足 <span class="tex-math">\mathcal{A}(X) = X^t + X</span>，其中 <span class="tex-math">X</span> 为任意方阵，<span class="tex-math">X^t</span> 为其转置。考虑复合线性变换 <span class="tex-math">\mathcal{A}^2 = \mathcal{A} \circ \mathcal{A}</span>。则 <span class="tex-math">\mathcal{A}</span> 的特征多项式为 <span class="tex-math">\underline{\hspace{6em}}</span>，变换 <span class="tex-math">\mathcal{A}^2</span> 的最小多项式为 <span class="tex-math">\underline{\hspace{6em}}</span>。</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{C}_3[x]</span> 为全体次数不超过 <span class="tex-math">3</span>（包括 <span class="tex-math">3</span>）复系数多项式组成的复线性空间。考虑线性变换 <span class="tex-math tex-display">\mathcal{B} = (x-1)\frac{d}{dx}\colon \mathbb{C}_3[x] \longrightarrow \mathbb{C}_3[x].</span> 则 <span class="tex-math">\mathcal{B}</span> 的所有特征值为 <span class="tex-math">\underline{\hspace{6em}}</span>，相应的（在 <span class="tex-math">\mathbb{C}_3[x]</span> 中的）特征向量为 <span class="tex-math">\underline{\hspace{6em}}</span>。</p>
</dd>
</dl>
</div>

## 二、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">m \times n</span> 实矩阵，<span class="tex-math">A^t</span> 为其转置。考虑子空间 <span class="tex-math">V(A) = \{x \in \mathbb{R}_{\mathrm{col}}^n \mid Ax = 0\}</span> 以及 <span class="tex-math">R(A) = \{A^t y \mid y \in \mathbb{R}_{\mathrm{col}}^m\}</span>。试证明：<span class="tex-math">\mathbb{R}_{\mathrm{col}}^n = V(A) \oplus R(A)</span>。</p>
</div>

## 三、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">B</span> 为 <span class="tex-math">n</span> 阶可逆实方阵。试讨论：是否总存在实方阵 <span class="tex-math">A</span> 使得 <span class="tex-math">B = A^*</span>。</p>
</div>

## 四、（20 分）

<div class="exam-body" v-pre>
<p>对于任意 <span class="tex-math">A, B \in M_2(\mathbb{C})</span>，我们定义复线性映射 <span class="tex-math tex-display">\Psi_{A,B}\colon M_2(\mathbb{C}) \longrightarrow M_2(\mathbb{C}), \quad X \mapsto AXB.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>试证明：线性变换 <span class="tex-math">\Psi_{A,B}</span> 是幂零的（即，对于某个 <span class="tex-math">n</span> 满足 <span class="tex-math">\Psi_{A,B}^n = 0</span>），当且仅当方阵 <span class="tex-math">A</span> 或 <span class="tex-math">B</span> 是幂零的。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>取定 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 \\ 0 &amp; -1 \end{pmatrix}</span> 以及 <span class="tex-math">B = \begin{pmatrix} 2 &amp; 4 \\ 1 &amp; 2 \end{pmatrix}</span>。记 <span class="tex-math">\Psi_{A,B} = \mathcal{A}</span>。试证明：复线性变换 <span class="tex-math">\mathcal{A}\colon M_2(\mathbb{C}) \to M_2(\mathbb{C})</span> 相似可对角化。</p>
</dd>
</dl>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">V</span> 为有限维复线性空间。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">W_1</span> 以及 <span class="tex-math">W_2</span> 为 <span class="tex-math">V</span> 的线性子空间，其并 <span class="tex-math">W_1 \cup W_2</span> 也是线性子空间。证明：<span class="tex-math">W_1 \subseteq W_2</span> 或 <span class="tex-math">W_2 \subseteq W_1</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\phi_1</span> 和 <span class="tex-math">\phi_2</span> 为 <span class="tex-math">V</span> 上的非零复线性函数。证明：存在 <span class="tex-math">\lambda \in \mathbb{C}</span> 使得 <span class="tex-math">\phi_1 = \lambda \phi_2</span>，当且仅当 <span class="tex-math">\operatorname{Ker}(\phi_1) = \operatorname{Ker}(\phi_2)</span>。</p>
</dd>
</dl>
</div>

## 六、（5 分）

<div class="exam-body" v-pre>
<p>论证：是否存在实矩阵 <span class="tex-math">A</span> 和 <span class="tex-math">B</span>，使得 <span class="tex-math">AB = \begin{pmatrix} 7 &amp; -1 \\ 9 &amp; 3 \end{pmatrix}</span> 与 <span class="tex-math">BA = \begin{pmatrix} 7 &amp; -3 &amp; 3 \\ 3 &amp; 1 &amp; 1 \\ 3 &amp; -7 &amp; 2 \end{pmatrix}</span> 同时成立。</p>
</div>
