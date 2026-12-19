---
title: "2021 年春季学期线性代数 B1 期中试卷"
---

# 2021 年春季学期线性代数 B1 期中试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-b1/2021-spring-midterm-answers) / [试题+答案](/math/linear-algebra-b1/2021-spring-midterm-with-answers) · [下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2021-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2021-spring-midterm/2021-spring-midterm.tex)

</div>

## 一、填空题（每题 5 分，共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设三维欧式空间中有向量 <span class="tex-math">a, b, c</span>，它们的模长相同且两两所成夹角相等．已知在空间直角坐标系下 <span class="tex-math">a = (1, 1, 0)</span>，<span class="tex-math">b = (0, 1, 1)</span>，<span class="tex-math">c = \underline{\hspace{3.2cm}}</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">A^{-1} = \begin{pmatrix} 1 &amp; 1 &amp; 1 \\ 1 &amp; 2 &amp; 1 \\ 1 &amp; 1 &amp; 3 \end{pmatrix}</span>，则 <span class="tex-math">A^* = \underline{\hspace{2.5cm}}</span>．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 &amp; 1 &amp; -4 \\ 1 &amp; 3 &amp; 4 &amp; 2 \\ 2 &amp; 1 &amp; 4 &amp; 4 \\ 2 &amp; 3 &amp; -3 &amp; 2 \end{pmatrix}</span>，<span class="tex-math">M_{ij}</span> 为余子式，则 <span class="tex-math">M_{31} - M_{32} + M_{33} = \underline{\hspace{2cm}}</span>．</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>已知向量组 <span class="tex-math">\alpha_1 = (1, 2, 3, 4)</span>，<span class="tex-math">\alpha_2 = (2, 3, 4, 5)</span>，<span class="tex-math">\alpha_3 = (3, 4, 5, 6)</span>，<span class="tex-math">\alpha_4 = (4, 5, 6, k)</span>，<br />
且 <span class="tex-math">\operatorname{rank}\{\alpha_1, \alpha_2, \alpha_3, \alpha_4\} = 2</span>，则 <span class="tex-math">k = \underline{\hspace{2cm}}</span>．</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{P}_3[x]</span> 为实数域 <span class="tex-math">\mathbb{R}</span> 上次数不超过 <span class="tex-math">3</span> 的多项式全体，则基 <span class="tex-math">\{1, x, x(x - 1), x(x - 1)(x - 2)\}</span> 到自然基 <span class="tex-math">\{1, x, x^2, x^3\}</span> 的过渡矩阵 <span class="tex-math">T = \underline{\hspace{3cm}}</span>．</p>
</dd>
</dl>
</div>

## 二、判断题（每题 5 分，共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 2 &amp; 4 &amp; -3 \\ -1 &amp; 3 &amp; 2 \\ 7 &amp; -1 &amp; -12 \end{pmatrix}</span>，<span class="tex-math">B = \begin{pmatrix} 1 &amp; 3 &amp; -1 \\ 0 &amp; 0 &amp; 0 \\ 2 &amp; -4 &amp; 3 \end{pmatrix}</span>，则 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 不相抵．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">A, B</span> 为 <span class="tex-math">n</span> 阶方阵，则 <span class="tex-math">\begin{vmatrix} A &amp; B \\ B &amp; A \end{vmatrix} = |A + B||A - B|</span>．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>向量组 <span class="tex-math">\alpha_1, \cdots, \alpha_n</span> 线性相关的充要条件是向量组中的任意一个向量 <span class="tex-math">\alpha_i</span> 都可以由剩余的 <span class="tex-math">n - 1</span> 个向量线性表示．</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">A, B</span> 为满足 <span class="tex-math">AB = 0</span> 的任意两个非零矩阵，则必有 <span class="tex-math">A</span> 的列向量线性相关，<span class="tex-math">B</span> 的行向量线性相关．</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶非零实方阵，若 <span class="tex-math">A^{\mathrm{T}} = A^*</span>，则 <span class="tex-math">A</span> 可逆．</p>
</dd>
</dl>
</div>

## 三、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>当 <span class="tex-math">\lambda</span> 取何值时，线性方程组 <span class="tex-math tex-display">\begin{cases}
2x_1 - x_2 + x_3 + x_4 = 1, \\
x_1 + 2x_2 - x_3 + 4x_4 = 2, \\
x_1 + 7x_2 - 4x_3 + 11x_4 = \lambda
\end{cases}</span> 有解，并求处（原文如此）它的通解．（12分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 阶方阵 <span class="tex-math tex-display">A = \begin{pmatrix}
1 + a &amp; 1 &amp; \cdots &amp; 1 \\
1 &amp; 1 + a &amp; \cdots &amp; 1 \\
\vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
1 &amp; 1 &amp; \cdots &amp; 1 + a
\end{pmatrix},</span> 其中 <span class="tex-math">a &gt; 0</span>，求 <span class="tex-math">\det A</span> 及 <span class="tex-math">A^{-1}</span>．（14分）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设矩阵 <span class="tex-math tex-display">A = \begin{pmatrix}
0 &amp; 1 &amp; 0 \\
1 &amp; 0 &amp; -1 \\
0 &amp; -1 &amp; 0
\end{pmatrix},</span> 令 <span class="tex-math">V</span> 是所有与 <span class="tex-math">A</span> 可交换的三阶实对称方阵全体．（14分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">V</span> 按矩阵的加法与数乘运算构成的实数域 <span class="tex-math">\mathbb{R}</span> 上的线性空间．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">V</span> 的维数与一组基．</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">A \in F^{m\times n}, B \in F^{n\times p}</span>．证明：<span class="tex-math">\operatorname{rank}(AB) = \operatorname{rank}B</span> 成立的充要条件是方程组 <span class="tex-math">ABx = 0</span> 的解均为方程组 <span class="tex-math">Bx = 0</span> 的解．（10分）</p>
</dd>
</dl>
</div>
