---
title: "2024 年秋季学期线性代数 A2 期中试卷（二）及参考解答"
---

# 2024 年秋季学期线性代数 A2 期中试卷（二）及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a2/2024-fall-midterm-2) / [答案](/math/linear-algebra-a2/2024-fall-midterm-2-answers) / **试题+答案** · [下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a2/pdf/2024-fall-midterm-2-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a2/latex/2024-fall-midterm-2/2024-fall-midterm-2.tex)

</div>

## 一、填空题（每空 5 分，共 25 分，结果需化简，写在空格处）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 2a &amp; 1 &amp; 1 \\ 1 &amp; a &amp; 1 \\ 1 &amp; 1 &amp; a \end{pmatrix} \in \mathbb{R}^{3 \times 3}</span> 是正定的，则 <span class="tex-math">a</span> 的取值范围是 <span class="blank"></span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">(1, +\infty)</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 &amp; 1 \\ 0 &amp; 1 &amp; 1 \\ 0 &amp; 0 &amp; 1 \end{pmatrix} \in \mathbb{R}^{3 \times 3}</span>，<span class="tex-math">x \in \mathbb{R}^{3 \times 1}</span>，<span class="tex-math">x^T x = 1</span>，则 <span class="tex-math">x^T A x</span> 的最小值是 <span class="blank"></span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{1}{2}</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>实二次型 <span class="tex-math">Q(x_1, \cdots, x_{2024}) = \sum_{i=1}^{2023} x_i x_{i+1}</span> 的正、负惯性指数分别是 <span class="blank"></span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">(1012, 1012)</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设实线性空间 <span class="tex-math">V</span> 中向量 <span class="tex-math">e_1, e_2, e_3, e_4</span> 线性无关，则向量组 <span class="tex-math">\{e_i + e_j \mid 1 \leqslant i &lt; j \leqslant 4\}</span> 共有 <span class="blank"></span> 个极大线性无关向量组．</p>
<p><strong>【解答】</strong> <span class="tex-math">12</span>．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>从 <span class="tex-math">\mathbb{R}^{2 \times 2}</span> 的基 <span class="tex-math">\begin{pmatrix} 1 &amp; 1 \\ 0 &amp; 0 \end{pmatrix}, \begin{pmatrix} 1 &amp; 0 \\ 1 &amp; 0 \end{pmatrix}, \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 1 \end{pmatrix}, \begin{pmatrix} 0 &amp; 1 \\ 1 &amp; 0 \end{pmatrix}</span> 到基 <span class="tex-math">\begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix}, \begin{pmatrix} 0 &amp; 1 \\ 0 &amp; 0 \end{pmatrix}, \begin{pmatrix} 0 &amp; 0 \\ 1 &amp; 0 \end{pmatrix}, \begin{pmatrix} 0 &amp; 0 \\ 0 &amp; 1 \end{pmatrix}</span> 的过渡矩阵为 <span class="blank"></span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\begin{pmatrix} \frac{1}{2} &amp; \frac{1}{2} &amp; -\frac{1}{2} &amp; -\frac{1}{2} \\ \frac{1}{2} &amp; -\frac{1}{2} &amp; \frac{1}{2} &amp; -\frac{1}{2} \\ 0 &amp; 0 &amp; 0 &amp; 1 \\ -\frac{1}{2} &amp; \frac{1}{2} &amp; \frac{1}{2} &amp; \frac{1}{2} \end{pmatrix}</span>．</p>
</dd>
</dl>
</div>

## 二、简答题（每题 6 分，共 30 分）

<div class="exam-body" v-pre>
<p>判断下列叙述是否正确，并简要说明理由．</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 是 <span class="tex-math">n</span> 阶对称实方阵，<span class="tex-math">\mathbb{R}^{n \times 1}</span> 的子空间 <span class="tex-math">V \subset \{x \in \mathbb{R}^{n \times 1} \mid x^T A x = 0\}</span>，则 <span class="tex-math">\dim V \leqslant n - \operatorname{rank}(A)</span>．</p>
<p><strong>【解答】</strong> （每小题判断 1 分，理由 5 分．）错误．例如，<span class="tex-math">A = \operatorname{diag}(1, -1, 0)</span>，<span class="tex-math">V = \operatorname{Span}\bigl((1, 1, 0)^T, (0, 0, 1)^T\bigr)</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">A \in \mathbb{R}^{n \times n}</span>，<span class="tex-math">V_1</span> 是 <span class="tex-math">A</span> 的行向量组生成的 <span class="tex-math">\mathbb{R}^n</span> 的子空间，<span class="tex-math">V_2</span> 是 <span class="tex-math">A</span> 的列向量组生成的 <span class="tex-math">\mathbb{R}^n</span> 的子空间，则 <span class="tex-math">V_1 = V_2</span>．</p>
<p><strong>【解答】</strong> 错误．例如，<span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 \\ 0 &amp; 0 \end{pmatrix}</span>，<span class="tex-math">V_1 \neq V_2</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">U</span> 是线性空间 <span class="tex-math">V</span> 的子空间，并且 <span class="tex-math">U \neq V</span>，则 <span class="tex-math">U</span> 与 <span class="tex-math">V</span> 不同构．</p>
<p><strong>【解答】</strong> 错误．例如，<span class="tex-math">V = \mathbb{F}[x]</span> 与 <span class="tex-math">U = \{xf(x) \mid f \in V\}</span> 同构．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">V_1, V_2, V_3</span> 是线性空间 <span class="tex-math">V</span> 的子空间，则 <span class="tex-math">(V_1 + V_3) \cap (V_2 + V_3) = (V_1 \cap V_2) + V_3</span>．</p>
<p><strong>【解答】</strong> 错误．例如，设 <span class="tex-math">e_1, e_2, e_3, e_4</span> 线性无关，<span class="tex-math">V_1 = \operatorname{Span}(e_1, e_2)</span>，<span class="tex-math">V_2 = \operatorname{Span}(e_3, e_4)</span>，<span class="tex-math">V_3 = \operatorname{Span}(e_1 + e_3, e_2 + e_4)</span>，则 <span class="tex-math">V_1 + V_3 = V_2 + V_3 = \operatorname{Span}(e_1, e_2, e_3, e_4)</span>，<span class="tex-math">V_1 \cap V_2 = O</span>．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">V_1, V_2, V_3</span> 是线性空间 <span class="tex-math">V</span> 的子空间，并且 <span class="tex-math">V_1 + V_2, V_1 + V_3, V_2 + V_3</span> 都是直和，则 <span class="tex-math">V_1 + V_2 + V_3</span> 是直和．</p>
<p><strong>【解答】</strong> 错误．例如，设 <span class="tex-math">e_1, e_2</span> 线性无关，<span class="tex-math">V_1 = \operatorname{Span}(e_1)</span>，<span class="tex-math">V_2 = \operatorname{Span}(e_2)</span>，<span class="tex-math">V_3 = \operatorname{Span}(e_1 + e_2)</span>．</p>
</dd>
</dl>
</div>

## 三、解答题（每题 15 分，共 45 分）

<div class="exam-body" v-pre>
<p>需给出详细解答和证明过程．</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 阶对称实方阵 <span class="tex-math">A = (a_{ij})</span> 是正定的．证明：<span class="tex-math">\det(A) \leqslant \prod_{1 \leqslant k \leqslant n} a_{kk}</span>．并给出等号成立的充分必要条件．</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">A = \begin{pmatrix} A_1 &amp; \alpha \\ \alpha^T &amp; a_{nn} \end{pmatrix}</span>．由 <span class="tex-math">A</span> 正定，可得 <span class="tex-math">\det(A) &gt; 0</span>，<span class="tex-math">A_1</span> 正定，<span class="tex-math">A_1^{-1}</span> 正定．（5 分）</p>
<p>故 <span class="tex-math">\det(A) = \det(A_1)(a_{nn} - \alpha^T A_1^{-1} \alpha) \leqslant \det(A_1) a_{nn}</span>，等号成立 <span class="tex-math">\Leftrightarrow \alpha = \mathbf{0}</span>．（5 分）</p>
<p>对 <span class="tex-math">n</span> 归纳，得 <span class="tex-math">\det(A) \leqslant a_{11} \cdots a_{nn}</span>，等号成立 <span class="tex-math">\Leftrightarrow A</span> 是对角阵．（5 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">S_1 = \{\sin x, \sin(2x), \cdots, \sin(5x)\}</span>，<span class="tex-math">S_2 = \{\sin x, \sin^2 x, \cdots, \sin^5 x\}</span> 是实线性空间 <span class="tex-math">\mathscr{C}[0, 2\pi]</span> 中向量组，<span class="tex-math">V_1 = \operatorname{Span}(S_1)</span>，<span class="tex-math">V_2 = \operatorname{Span}(S_2)</span>．分别求 <span class="tex-math">V_1</span>、<span class="tex-math">V_2</span>、<span class="tex-math">V_1 + V_2</span>、<span class="tex-math">V_1 \cap V_2</span> 的基和维数．</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\sum_{k=1}^{5} a_k \sin(kx) = 0</span>．多次求导，得 <span class="tex-math">\sum_{k=1}^{5} k^t a_k \sin(kx) = 0</span>，<span class="tex-math">t = 0, 2, 4, 6, 8</span>．解得 <span class="tex-math">a_k = 0,\ \forall k</span>．故 <span class="tex-math">S_1</span> 线性无关，是 <span class="tex-math">V_1</span> 的基，<span class="tex-math">\dim V_1 = 5</span>．（3 分）</p>
<p>设 <span class="tex-math">\sum_{k=1}^{5} b_k \sin^k x = 0</span>．取 <span class="tex-math">x = x_1, \cdots, x_5</span> 使得 <span class="tex-math">\sin x_1, \cdots, \sin x_5</span> 两两不同．解得 <span class="tex-math">b_k = 0,\ \forall k</span>．故 <span class="tex-math">S_2</span> 线性无关，是 <span class="tex-math">V_2</span> 的基，<span class="tex-math">\dim V_2 = 5</span>．（3 分）</p>
<p>由 <span class="tex-math">\sin(3x) = 3\sin x - 4\sin^3 x</span>，<span class="tex-math">\sin(5x) = 5\sin x - 20\sin^3 x + 16\sin^5 x</span>，可得 <span class="tex-math">\operatorname{Span}(\sin x, \sin(3x), \sin(5x)) = \operatorname{Span}(\sin x, \sin^3 x, \sin^5 x) \subset V_1 \cap V_2</span>．（3 分）</p>
<p>由 <span class="tex-math">\sin x, \sin(2x), \cdots, \sin(5x)</span> 都是奇函数，<span class="tex-math">\sin^2 x, \sin^4 x</span> 都是偶函数，可得 <span class="tex-math">S_1 \cup \{\sin^2 x, \sin^4 x\}</span> 线性无关，是 <span class="tex-math">V_1 + V_2</span> 的基，<span class="tex-math">\dim(V_1 + V_2) = 7</span>．（3 分）</p>
<p>根据维数定理，<span class="tex-math">\dim(V_1 \cap V_2) = 3</span>．故 <span class="tex-math">\{\sin x, \sin(3x), \sin(5x)\}</span> 是 <span class="tex-math">V_1 \cap V_2</span> 的基．（3 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">V_1, V_2</span> 是线性空间 <span class="tex-math">V</span> 的子空间，<span class="tex-math">U</span> 是 <span class="tex-math">V_1 \cap V_2</span> 的子空间．证明：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p><span class="tex-math">(V_1 + V_2)/U = (V_1/U) + (V_2/U)</span>．</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p><span class="tex-math">(V_1 + V_2)/U = (V_1/U) \oplus (V_2/U)</span> 当且仅当 <span class="tex-math">V_1 \cap V_2 = U</span>．</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>由 <span class="tex-math">V_i/U \subset (V_1 + V_2)/U</span>，得 <span class="tex-math">(V_1/U) + (V_2/U) \subset (V_1 + V_2)/U</span>．对于任意 <span class="tex-math">[\alpha] \in (V_1 + V_2)/U</span>，由 <span class="tex-math">\alpha = v_1 + v_2</span>，其中 <span class="tex-math">v_i \in V_i</span>，得 <span class="tex-math">[\alpha] = [v_1] + [v_2] \in (V_1/U) + (V_2/U)</span>．综上，<span class="tex-math">(V_1/U) + (V_2/U) = (V_1 + V_2)/U</span>．（6 分）</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>对于任意 <span class="tex-math">[\alpha] \in (V_1/U) \cap (V_2/U)</span>，由 <span class="tex-math">[\alpha] \in V_i/U</span>，得 <span class="tex-math">\alpha \in V_i</span>，从而 <span class="tex-math">\alpha \in V_1 \cap V_2</span>．反之，若 <span class="tex-math">\alpha \in V_1 \cap V_2</span>，则 <span class="tex-math">[\alpha] \in (V_1/U) \cap (V_2/U)</span>．（6 分）</p>
<p>故 <span class="tex-math">(V_1/U) + (V_2/U)</span> 是直和 <span class="tex-math">\Leftrightarrow (V_1/U) \cap (V_2/U) = (V_1 \cap V_2)/U = O \Leftrightarrow V_1 \cap V_2 = U</span>．（3 分）</p>
</dd>
</dl>
</dd>
</dl>
</div>
