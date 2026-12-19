---
title: "2024 年春季学期线性代数 A1 期中试卷参考解答"
---

# 2024 年春季学期线性代数 A1 期中试卷参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a1/2024-spring-midterm) / **答案** / [试题+答案](/math/linear-algebra-a1/2024-spring-midterm-with-answers) · [下载 PDF（50 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a1/pdf/2024-spring-midterm-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a1/latex/2024-spring-midterm/2024-spring-midterm.tex)

</div>

## 一、填空题（每个空格 5 分，共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math tex-display">A^{-1} = \begin{pmatrix}
1 &amp; -2 &amp; -1 &amp; 4 \\
0 &amp; 1 &amp; 0 &amp; -1 \\
0 &amp; 0 &amp; 1 &amp; -2 \\
0 &amp; 0 &amp; 0 &amp; 1
\end{pmatrix}, \qquad
A^n = \begin{pmatrix}
1 &amp; 2n &amp; n &amp; 2n(n-1) \\
0 &amp; 1 &amp; 0 &amp; n \\
0 &amp; 0 &amp; 1 &amp; 2n \\
0 &amp; 0 &amp; 0 &amp; 1
\end{pmatrix}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">-3A</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">0</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math tex-display">\operatorname{rank}\begin{pmatrix}
a_1 &amp; b_1 &amp; c_1 &amp; d_1 \\
a_2 &amp; b_2 &amp; c_2 &amp; d_2 \\
a_3 &amp; b_3 &amp; c_3 &amp; d_3
\end{pmatrix}
=
\operatorname{rank}\begin{pmatrix}
a_1 &amp; b_1 &amp; c_1 \\
a_2 &amp; b_2 &amp; c_2 \\
a_3 &amp; b_3 &amp; c_3
\end{pmatrix}
= 2.</span></p>
</dd>
</dl>
</div>

## 二、判断题（判断下列命题是否正确，并简要说明理由。每小题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>正确．例如 <span class="tex-math">A = \begin{pmatrix} O &amp; I_k \\ -I_k &amp; O \end{pmatrix}</span>，<span class="tex-math">k = 1012</span>． （判断 1 分，理由 4 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>正确．当 <span class="tex-math">A</span> 列满秩时，<span class="tex-math">Ax = Ab</span> 有唯一解 <span class="tex-math">x = b</span>．否则，<span class="tex-math">Ax = \mathbf{0}</span> 有解 <span class="tex-math">x \neq \mathbf{0}</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>当 <span class="tex-math">m = n</span> 时，正确；当 <span class="tex-math">m \neq n</span> 时，错误．只需考虑 <span class="tex-math">A</span> 是相抵标准形．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>正确．由 Laplace 展开定理可知 <span class="tex-math">n</span> 阶可逆方阵必有 <span class="tex-math">n-1</span> 阶可逆子矩阵．</p>
</dd>
</dl>
</div>

## 三、（本题 10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A = \begin{pmatrix} a &amp; b \\ c &amp; d \end{pmatrix}</span>．<span class="tex-math">A^H A = A A^H \Leftrightarrow |b| = |c|</span>，<span class="tex-math">\bar{a}b + \bar{c}d = a\bar{c} + b\bar{d}</span> 即 <span class="tex-math">\overline{(a-d)}b = (a-d)\bar{c}</span>． （6 分）</p>
<p>因此，(1) <span class="tex-math">a = d</span> 且 <span class="tex-math">|b| = |c|</span>；(2) <span class="tex-math">b = \dfrac{e}{\bar{e}}\bar{c}</span>，其中 <span class="tex-math">e = a - d \neq 0</span>． （4 分）</p>
</div>

## 四、（本题 20 分）

<div class="exam-body" v-pre>
<p>对 <span class="tex-math">A</span> 的第 <span class="tex-math">n</span> 列作 Laplace 展开，得 <span class="tex-math">\det(A) = 1 + (-1) + \cdots + (-1)^{n-1} = \dfrac{1 - (-1)^n}{2}</span>． （10 分）</p>
<p><span class="tex-math">A - I = \begin{pmatrix} &amp; 1 \\ I_{n-1} &amp; \mathbf{v} \end{pmatrix} \Rightarrow (A - I)^{-1} = \begin{pmatrix} -\mathbf{v} &amp; I_{n-1} \\ 1 &amp; \end{pmatrix}</span>，其中 <span class="tex-math">\mathbf{v} = (1, \cdots, 1, 0)^T</span>． （10 分）</p>
</div>

## 五、（本题 15 分）

<div class="exam-body" v-pre>
<p>记 <span class="tex-math">X = A + I</span>，<span class="tex-math">Y = A^2 - A + I</span>．</p>
<p>一方面，<span class="tex-math">\operatorname{rank}(X) + \operatorname{rank}(Y) \geqslant \operatorname{rank}((A - 2I)X - Y) = n</span>． （6 分）</p>
<p>另一方面，根据 Sylvester 秩不等式，<span class="tex-math">\operatorname{rank}(X) + \operatorname{rank}(Y) \leqslant \operatorname{rank}(XY) + n</span>． （6 分）</p>
<p>因此，<span class="tex-math">A^3 + I = O \Leftrightarrow XY = O \Leftrightarrow \operatorname{rank}(X) + \operatorname{rank}(Y) = n</span>． （3 分）</p>
</div>

## 六、（本题 10 分）

<div class="exam-body" v-pre>
<p>对于任意实矩阵 <span class="tex-math">M</span>，有 <span class="tex-math">\operatorname{rank}(MM^T) = \operatorname{rank}(M)</span>． （6 分）</p>
<p>故 <span class="tex-math tex-display">\begin{align*}
\operatorname{rank}\begin{pmatrix} A \\ B \end{pmatrix}
&amp;= \operatorname{rank}\left(\begin{pmatrix} A \\ B \end{pmatrix}\begin{pmatrix} A^T &amp; B^T \end{pmatrix}\right)
 = \operatorname{rank}\begin{pmatrix} AA^T &amp; O \\ O &amp; BB^T \end{pmatrix} \\
&amp;= \operatorname{rank}(AA^T) + \operatorname{rank}(BB^T)
 = \operatorname{rank}(A) + \operatorname{rank}(B).
\tag*{\text{（4 分）}}
\end{align*}</span></p>
</div>
