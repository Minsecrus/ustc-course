---
title: "2026 年春季学期线性代数 A1 期中试卷"
---

# 2026 年春季学期线性代数 A1 期中试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-a1/2026-spring-midterm-answers) / [试题+答案](/math/linear-algebra-a1/2026-spring-midterm-with-answers) · [下载 PDF（45 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a1/pdf/2026-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a1/latex/2026-spring-midterm/2026-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<p>说明：禁止直接使用课本习题或其他参考书中的结论．</p>
</div>

## 一、填空题（每空 5 分，共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>满足 <span class="tex-math">f(\pm 1) = 1</span>，<span class="tex-math">f(\pm 2) = 2</span> 的所有 <span class="tex-math">f \in \mathbb{R}[x]</span> 为 <span class="blank"></span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 1 &amp; 0 \\ 0 &amp; 0 &amp; 1 &amp; 1 \\ 1 &amp; 0 &amp; 0 &amp; 1 \end{pmatrix} \in \mathbb{R}^{4\times 4}</span>．<span class="tex-math">A^5 = \begin{pmatrix} \hspace{2cm} \\[3em] \end{pmatrix}</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 &amp; 0 &amp; 2 \\ 2 &amp; 1 &amp; 0 &amp; 0 \\ 0 &amp; 2 &amp; 1 &amp; 0 \\ 0 &amp; 0 &amp; 2 &amp; 1 \end{pmatrix} \in \mathbb{R}^{4\times 4}</span>．<span class="tex-math">\det(A) = \underline{\hspace{1.8cm}}</span>，伴随方阵 <span class="tex-math">A^* = \begin{pmatrix} \hspace{2cm} \\[3em] \end{pmatrix}</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} x &amp; x^2 &amp; x^3 &amp; x^4 \\ x^4 &amp; x &amp; x^2 &amp; x^3 \\ x^3 &amp; x^4 &amp; x &amp; x^2 \\ x^2 &amp; x^3 &amp; x^4 &amp; x \end{pmatrix} \in \mathbb{R}[x]^{4\times 4}</span>．<span class="tex-math">A</span> 的 Smith 标准形为 <span class="tex-math">\begin{pmatrix} \hspace{2cm} \\[3em] \end{pmatrix}</span>．</p>
</dd>
</dl>
</div>

## 二、简答题（每题 6 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对于任意 <span class="tex-math">A \in \mathbb{R}^{4\times 4}</span>，齐次线性方程组 <span class="tex-math">AA^T x = \mathbf{0}</span> 与 <span class="tex-math">A^T A x = \mathbf{0}</span> 同解．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对于任意 <span class="tex-math">A \in \mathbb{R}^{4\times 4}</span>，存在 <span class="tex-math">B \in \mathbb{R}^{4\times 4}</span>，使得 <span class="tex-math">B^3 = A</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>若 <span class="tex-math">A, B \in \mathbb{R}^{4\times 4}</span> 的伴随方阵 <span class="tex-math">A^* = B^*</span>，则 <span class="tex-math">A = B</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>对于任意 <span class="tex-math">A, B \in \mathbb{R}^{4\times 4}</span>，矩阵方程 <span class="tex-math">AX = B</span> 有解当且仅当 <span class="tex-math">XA = B</span> 有解．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>对于任意 <span class="tex-math">A, B \in \mathbb{R}^{4\times 4}</span>，<span class="tex-math">\operatorname{rank}(A - B + AB) = \operatorname{rank}(A - B + BA)</span>．</p>
</dd>
</dl>
</div>

## 三、解答题（每题 15 分，共 45 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对参数 <span class="tex-math">a</span> 讨论求解 <span class="tex-math">\mathbb{R}</span> 上线性方程组 <span class="tex-math tex-display">\begin{pmatrix}
1 &amp; 1 &amp; 1 \\
1 &amp; a &amp; a^2 \\
1 &amp; a^2 &amp; a^3
\end{pmatrix}
\begin{pmatrix} x_1 \\ x_2 \\ x_3 \end{pmatrix}
=
\begin{pmatrix} 2 \\ 1 \\ 1 \end{pmatrix}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">A, B \in \mathbb{R}^{n\times n}</span> 满足 <span class="tex-math">AB = BA = O</span>．求证：存在可逆方阵 <span class="tex-math">P, Q \in \mathbb{R}^{n\times n}</span> 使得 <span class="tex-math tex-display">A = P \begin{pmatrix} I_r &amp; O \\ O &amp; O \end{pmatrix} Q, \qquad
B = Q^{-1} \begin{pmatrix} O &amp; O \\ O &amp; I_s \end{pmatrix} P^{-1}.</span> 其中 <span class="tex-math">r = \operatorname{rank}(A)</span>，<span class="tex-math">s = \operatorname{rank}(B)</span>，<span class="tex-math">r + s \leqslant n</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">A \in \mathbb{R}^{n\times n}</span> 满足 <span class="tex-math">A^3 = A^2</span>．求证：<span class="tex-math">\operatorname{rank}(A^2) + \operatorname{rank}(I - A) = n</span>．</p>
</dd>
</dl>
</div>
