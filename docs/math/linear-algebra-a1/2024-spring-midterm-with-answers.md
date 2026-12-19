---
title: "2024 年春季学期线性代数 A1 期中试卷及参考解答"
---

# 2024 年春季学期线性代数 A1 期中试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a1/2024-spring-midterm) / [答案](/math/linear-algebra-a1/2024-spring-midterm-answers) / **试题+答案** · [下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a1/pdf/2024-spring-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a1/latex/2024-spring-midterm/2024-spring-midterm.tex)

</div>

## 一、填空题（每个空格 5 分，共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设矩阵 <span class="tex-math tex-display">A = \begin{pmatrix}
1 &amp; 2 &amp; 1 &amp; 0 \\
0 &amp; 1 &amp; 0 &amp; 1 \\
0 &amp; 0 &amp; 1 &amp; 2 \\
0 &amp; 0 &amp; 0 &amp; 1
\end{pmatrix}.</span> 结果需化简，则 <span class="tex-math">A^{-1} = \underline{\hspace{2.5cm}}</span>，<span class="tex-math">A^n = \underline{\hspace{2.5cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">A^{-1} = \begin{pmatrix}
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
<p>矩阵 <span class="tex-math tex-display">A = \begin{pmatrix}
0 &amp; 1 &amp; 1 &amp; 1 \\
-1 &amp; 0 &amp; -1 &amp; 1 \\
-1 &amp; 1 &amp; 0 &amp; -1 \\
-1 &amp; -1 &amp; 1 &amp; 0
\end{pmatrix}</span> 的伴随矩阵 <span class="tex-math">A^* = \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">-3A</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 2 &amp; 3 &amp; 4 \\ 4 &amp; 3 &amp; 2 &amp; 1 \end{pmatrix}</span>．则 <span class="tex-math">\det(A^T A) = \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">0</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>三维空间中三个不同平面 <span class="tex-math">\pi_i : a_i x + b_i y + c_i z = d_i</span>，<span class="tex-math">i = 1, 2, 3</span> 相交于一条直线的充要条件是 <span class="blank"></span>．</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\operatorname{rank}\begin{pmatrix}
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
<p>存在 <span class="tex-math">n = 2024</span> 阶实方阵 <span class="tex-math">A</span>，使得 <span class="tex-math">A^2 = -I_n</span>．</p>
<p><strong>【解答】</strong> 正确．例如 <span class="tex-math">A = \begin{pmatrix} O &amp; I_k \\ -I_k &amp; O \end{pmatrix}</span>，<span class="tex-math">k = 1012</span>． （判断 1 分，理由 4 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">A, B, C</span> 为矩阵．则由 <span class="tex-math">AB = AC</span> 可以推出 <span class="tex-math">B = C</span> 当且仅当 <span class="tex-math">A</span> 为列满秩．</p>
<p><strong>【解答】</strong> 正确．当 <span class="tex-math">A</span> 列满秩时，<span class="tex-math">Ax = Ab</span> 有唯一解 <span class="tex-math">x = b</span>．否则，<span class="tex-math">Ax = \mathbf{0}</span> 有解 <span class="tex-math">x \neq \mathbf{0}</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">A</span> 为 <span class="tex-math">m \times n</span> 阶矩阵．则线性方程组 <span class="tex-math">A\mathbf{x} = \mathbf{0}</span> 有非零解当且仅当线性方程组 <span class="tex-math">A^T\mathbf{y} = \mathbf{0}</span> 有非零解．</p>
<p><strong>【解答】</strong> 当 <span class="tex-math">m = n</span> 时，正确；当 <span class="tex-math">m \neq n</span> 时，错误．只需考虑 <span class="tex-math">A</span> 是相抵标准形．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>对于任意矩阵 <span class="tex-math">A</span> 和正整数 <span class="tex-math">k \leqslant \operatorname{rank}(A)</span>，<span class="tex-math">A</span> 都存在 <span class="tex-math">k</span> 阶可逆子矩阵．</p>
<p><strong>【解答】</strong> 正确．由 Laplace 展开定理可知 <span class="tex-math">n</span> 阶可逆方阵必有 <span class="tex-math">n-1</span> 阶可逆子矩阵．</p>
</dd>
</dl>
</div>

## 三、（本题 10 分）

<div class="exam-body" v-pre>
<p>求所有 <span class="tex-math">2</span> 阶复方阵 <span class="tex-math">A</span>，满足 <span class="tex-math">\overline{A}^T A = A \overline{A}^T</span>．</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">A = \begin{pmatrix} a &amp; b \\ c &amp; d \end{pmatrix}</span>．<span class="tex-math">A^H A = A A^H \Leftrightarrow |b| = |c|</span>，<span class="tex-math">\bar{a}b + \bar{c}d = a\bar{c} + b\bar{d}</span> 即 <span class="tex-math">\overline{(a-d)}b = (a-d)\bar{c}</span>． （6 分）</p>
<p>因此，(1) <span class="tex-math">a = d</span> 且 <span class="tex-math">|b| = |c|</span>；(2) <span class="tex-math">b = \dfrac{e}{\bar{e}}\bar{c}</span>，其中 <span class="tex-math">e = a - d \neq 0</span>． （4 分）</p>
</div>

## 四、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n</span>（<span class="tex-math">n \geqslant 4</span>）阶方阵 <span class="tex-math tex-display">A = \begin{pmatrix}
1 &amp; &amp; &amp; 1 \\
1 &amp; \ddots &amp; &amp; \vdots \\
 &amp; \ddots &amp; 1 &amp; 1 \\
 &amp; &amp; 1 &amp; 1
\end{pmatrix}.</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求 <span class="tex-math">A</span> 的行列式；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求 <span class="tex-math">A - I</span> 的逆矩阵．</p>
</dd>
</dl>
<p><strong>【解答】</strong> 对 <span class="tex-math">A</span> 的第 <span class="tex-math">n</span> 列作 Laplace 展开，得 <span class="tex-math">\det(A) = 1 + (-1) + \cdots + (-1)^{n-1} = \dfrac{1 - (-1)^n}{2}</span>． （10 分）</p>
<p><span class="tex-math">A - I = \begin{pmatrix} &amp; 1 \\ I_{n-1} &amp; \mathbf{v} \end{pmatrix} \Rightarrow (A - I)^{-1} = \begin{pmatrix} -\mathbf{v} &amp; I_{n-1} \\ 1 &amp; \end{pmatrix}</span>，其中 <span class="tex-math">\mathbf{v} = (1, \cdots, 1, 0)^T</span>． （10 分）</p>
</div>

## 五、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶复方阵．证明：<span class="tex-math">A^3 + I = 0</span> 当且仅当 <span class="tex-math">\operatorname{rank}(A + I) + \operatorname{rank}(A^2 - A + I) = n</span>．</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">X = A + I</span>，<span class="tex-math">Y = A^2 - A + I</span>．</p>
<p>一方面，<span class="tex-math">\operatorname{rank}(X) + \operatorname{rank}(Y) \geqslant \operatorname{rank}((A - 2I)X - Y) = n</span>． （6 分）</p>
<p>另一方面，根据 Sylvester 秩不等式，<span class="tex-math">\operatorname{rank}(X) + \operatorname{rank}(Y) \leqslant \operatorname{rank}(XY) + n</span>． （6 分）</p>
<p>因此，<span class="tex-math">A^3 + I = O \Leftrightarrow XY = O \Leftrightarrow \operatorname{rank}(X) + \operatorname{rank}(Y) = n</span>． （3 分）</p>
</div>

## 六、（本题 10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A, B \in \mathbb{R}^{n \times n}</span> 满足 <span class="tex-math">AB^T = O</span>．求证：<span class="tex-math">\operatorname{rank}\begin{pmatrix} A \\ B \end{pmatrix} = \operatorname{rank}(A) + \operatorname{rank}(B)</span>．</p>
<p><strong>【解答】</strong> 对于任意实矩阵 <span class="tex-math">M</span>，有 <span class="tex-math">\operatorname{rank}(MM^T) = \operatorname{rank}(M)</span>． （6 分）</p>
<p>故 <span class="tex-math tex-display">\begin{align*}
\operatorname{rank}\begin{pmatrix} A \\ B \end{pmatrix}
&amp;= \operatorname{rank}\left(\begin{pmatrix} A \\ B \end{pmatrix}\begin{pmatrix} A^T &amp; B^T \end{pmatrix}\right)
 = \operatorname{rank}\begin{pmatrix} AA^T &amp; O \\ O &amp; BB^T \end{pmatrix} \\
&amp;= \operatorname{rank}(AA^T) + \operatorname{rank}(BB^T)
 = \operatorname{rank}(A) + \operatorname{rank}(B).
\tag*{\text{（4 分）}}
\end{align*}</span></p>
</div>
