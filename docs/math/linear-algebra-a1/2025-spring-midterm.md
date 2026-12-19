---
title: "2025 年春季学期线性代数 A1 期中试卷"
---

# 2025 年春季学期线性代数 A1 期中试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-a1/2025-spring-midterm-answers) / [试题+答案](/math/linear-algebra-a1/2025-spring-midterm-with-answers) · [下载 PDF（45 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a1/pdf/2025-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a1/latex/2025-spring-midterm/2025-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<p>说明：禁止使用课本习题或其他参考书中的结论．</p>
</div>

## 一、填空题（每空 5 分，共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>在空间直角坐标系中，过 <span class="tex-math">A(1, 2, 3)</span>，<span class="tex-math">B(2, 3, 1)</span>，<span class="tex-math">C(3, 1, 2)</span>，<span class="tex-math">D(1, 1, 1)</span> 的球面方程为 <span class="blank"></span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} \mathrm{i}&amp; 0 &amp; 1 \\ \mathrm{i}&amp; 0 &amp; \mathrm{i}\\ 1 &amp; 0 &amp; \mathrm{i}\end{pmatrix} \in \mathbb{C}^{3\times 3}</span>，<span class="tex-math">\mathrm{i}</span> 是虚数单位，则 <span class="tex-math">A^{2025} = \underline{\hspace{2.5cm}}</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; -1 &amp; 0 &amp; 0 \\ -1 &amp; 1 &amp; -1 &amp; 0 \\ 0 &amp; -1 &amp; 1 &amp; -1 \\ 0 &amp; 0 &amp; -1 &amp; 1 \end{pmatrix} \in \mathbb{R}^{4\times 4}</span>，则 <span class="tex-math">A^{-1} = \underline{\hspace{2.5cm}}</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 5 &amp; -1 &amp; 2 &amp; 1 \\ 0 &amp; 2 &amp; 1 &amp; 3 \\ 1 &amp; -1 &amp; 0 &amp; -1 \\ 1 &amp; 1 &amp; 1 &amp; 2 \end{pmatrix} \in \mathbb{R}^{4\times 4}</span>，则 <span class="tex-math">\operatorname{rank}(A) = \underline{\hspace{2cm}}</span>．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\begin{pmatrix} x &amp; x^2 &amp; x^3 &amp; x^4 \\ x^2 &amp; x^4 &amp; x^6 &amp; x^8 \\ x^3 &amp; x^6 &amp; x^9 &amp; x^{12} \end{pmatrix} \in \mathbb{R}[x]^{3\times 4}</span> 的 Smith 标准形为 <span class="blank"></span>．</p>
</dd>
</dl>
</div>

## 二、简答题（每题 6 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">A \in \mathbb{C}^{m\times n}</span> 有唯一的左逆当且仅当 <span class="tex-math">A</span> 有唯一的右逆．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对于任意 <span class="tex-math">A \in \mathbb{C}^{n\times n}</span>，存在 <span class="tex-math">B \in \mathbb{C}^{n\times n}</span>，使得 <span class="tex-math">B^2 + B = A</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对于任意 <span class="tex-math">A, B \in \mathbb{C}^{n\times n}</span>，<span class="tex-math">\det(A + B + AB) = \det(A + B + BA)</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>对于任意 <span class="tex-math">A \in \mathbb{C}^{n\times n}</span> 和 <span class="tex-math">b \in \mathbb{C}^{n\times 1}</span>，线性方程组 <span class="tex-math">A^H A x = A^H b</span> 有解．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>对于任意 <span class="tex-math">A, B, C \in \mathbb{C}^{n\times n}</span>，<span class="tex-math">|\operatorname{rank}(AB) - \operatorname{rank}(AC)| \leqslant \operatorname{rank}(B - C)</span>．</p>
</dd>
</dl>
</div>

## 三、解答题（每题 15 分，共 45 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求解 <span class="tex-math">\mathbb{R}</span> 上线性方程组 <span class="tex-math tex-display">\begin{cases}
a x_1 - a x_2 + (a - 1) x_3 = 1, \\
a x_1 - a x_2 + (1 - a) x_3 = -1, \\
a x_1 + (a - 1) x_2 - a x_3 = 1.
\end{cases}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">n = 2025</span>．求所有 <span class="tex-math">A \in \mathbb{R}^{n\times n}</span>，使得其伴随方阵 <span class="tex-math">A^* = A</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">A \in \mathbb{R}^{n\times n}</span>．求证：<span class="tex-math">\operatorname{rank}(I - A) + \operatorname{rank}(A^2) = n</span> 当且仅当 <span class="tex-math">A^2 = A^3</span>．</p>
</dd>
</dl>
</div>
