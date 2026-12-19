---
title: "2024 年秋季学期线性代数 A2 期中试卷（二）参考解答"
---

# 2024 年秋季学期线性代数 A2 期中试卷（二）参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a2/2024-fall-midterm-2) / **答案** / [试题+答案](/math/linear-algebra-a2/2024-fall-midterm-2-with-answers) · [下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a2/pdf/2024-fall-midterm-2-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a2/latex/2024-fall-midterm-2/2024-fall-midterm-2.tex)

</div>

## 一、填空题（每空 5 分，共 25 分，结果需化简，写在空格处）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">(1, +\infty)</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1}{2}</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">(1012, 1012)</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">12</span>．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\begin{pmatrix} \frac{1}{2} &amp; \frac{1}{2} &amp; -\frac{1}{2} &amp; -\frac{1}{2} \\ \frac{1}{2} &amp; -\frac{1}{2} &amp; \frac{1}{2} &amp; -\frac{1}{2} \\ 0 &amp; 0 &amp; 0 &amp; 1 \\ -\frac{1}{2} &amp; \frac{1}{2} &amp; \frac{1}{2} &amp; \frac{1}{2} \end{pmatrix}</span>．</p>
</dd>
</dl>
</div>

## 二、简答题（每题 6 分，共 30 分）

<div class="exam-body" v-pre>
<p>判断下列叙述是否正确，并简要说明理由．</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（每小题判断 1 分，理由 5 分．）错误．例如，<span class="tex-math">A = \operatorname{diag}(1, -1, 0)</span>，<span class="tex-math">V = \operatorname{Span}\bigl((1, 1, 0)^T, (0, 0, 1)^T\bigr)</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>错误．例如，<span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 \\ 0 &amp; 0 \end{pmatrix}</span>，<span class="tex-math">V_1 \neq V_2</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>错误．例如，<span class="tex-math">V = \mathbb{F}[x]</span> 与 <span class="tex-math">U = \{xf(x) \mid f \in V\}</span> 同构．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>错误．例如，设 <span class="tex-math">e_1, e_2, e_3, e_4</span> 线性无关，<span class="tex-math">V_1 = \operatorname{Span}(e_1, e_2)</span>，<span class="tex-math">V_2 = \operatorname{Span}(e_3, e_4)</span>，<span class="tex-math">V_3 = \operatorname{Span}(e_1 + e_3, e_2 + e_4)</span>，则 <span class="tex-math">V_1 + V_3 = V_2 + V_3 = \operatorname{Span}(e_1, e_2, e_3, e_4)</span>，<span class="tex-math">V_1 \cap V_2 = O</span>．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>错误．例如，设 <span class="tex-math">e_1, e_2</span> 线性无关，<span class="tex-math">V_1 = \operatorname{Span}(e_1)</span>，<span class="tex-math">V_2 = \operatorname{Span}(e_2)</span>，<span class="tex-math">V_3 = \operatorname{Span}(e_1 + e_2)</span>．</p>
</dd>
</dl>
</div>

## 三、解答题（每题 15 分，共 45 分）

<div class="exam-body" v-pre>
<p>需给出详细解答和证明过程．</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} A_1 &amp; \alpha \\ \alpha^T &amp; a_{nn} \end{pmatrix}</span>．由 <span class="tex-math">A</span> 正定，可得 <span class="tex-math">\det(A) &gt; 0</span>，<span class="tex-math">A_1</span> 正定，<span class="tex-math">A_1^{-1}</span> 正定．（5 分）</p>
<p>故 <span class="tex-math">\det(A) = \det(A_1)(a_{nn} - \alpha^T A_1^{-1} \alpha) \leqslant \det(A_1) a_{nn}</span>，等号成立 <span class="tex-math">\Leftrightarrow \alpha = \mathbf{0}</span>．（5 分）</p>
<p>对 <span class="tex-math">n</span> 归纳，得 <span class="tex-math">\det(A) \leqslant a_{11} \cdots a_{nn}</span>，等号成立 <span class="tex-math">\Leftrightarrow A</span> 是对角阵．（5 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\sum_{k=1}^{5} a_k \sin(kx) = 0</span>．多次求导，得 <span class="tex-math">\sum_{k=1}^{5} k^t a_k \sin(kx) = 0</span>，<span class="tex-math">t = 0, 2, 4, 6, 8</span>．解得 <span class="tex-math">a_k = 0,\ \forall k</span>．故 <span class="tex-math">S_1</span> 线性无关，是 <span class="tex-math">V_1</span> 的基，<span class="tex-math">\dim V_1 = 5</span>．（3 分）</p>
<p>设 <span class="tex-math">\sum_{k=1}^{5} b_k \sin^k x = 0</span>．取 <span class="tex-math">x = x_1, \cdots, x_5</span> 使得 <span class="tex-math">\sin x_1, \cdots, \sin x_5</span> 两两不同．解得 <span class="tex-math">b_k = 0,\ \forall k</span>．故 <span class="tex-math">S_2</span> 线性无关，是 <span class="tex-math">V_2</span> 的基，<span class="tex-math">\dim V_2 = 5</span>．（3 分）</p>
<p>由 <span class="tex-math">\sin(3x) = 3\sin x - 4\sin^3 x</span>，<span class="tex-math">\sin(5x) = 5\sin x - 20\sin^3 x + 16\sin^5 x</span>，可得 <span class="tex-math">\operatorname{Span}(\sin x, \sin(3x), \sin(5x)) = \operatorname{Span}(\sin x, \sin^3 x, \sin^5 x) \subset V_1 \cap V_2</span>．（3 分）</p>
<p>由 <span class="tex-math">\sin x, \sin(2x), \cdots, \sin(5x)</span> 都是奇函数，<span class="tex-math">\sin^2 x, \sin^4 x</span> 都是偶函数，可得 <span class="tex-math">S_1 \cup \{\sin^2 x, \sin^4 x\}</span> 线性无关，是 <span class="tex-math">V_1 + V_2</span> 的基，<span class="tex-math">\dim(V_1 + V_2) = 7</span>．（3 分）</p>
<p>根据维数定理，<span class="tex-math">\dim(V_1 \cap V_2) = 3</span>．故 <span class="tex-math">\{\sin x, \sin(3x), \sin(5x)\}</span> 是 <span class="tex-math">V_1 \cap V_2</span> 的基．（3 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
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
