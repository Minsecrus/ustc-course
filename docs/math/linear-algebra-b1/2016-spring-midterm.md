---
title: "2016 年春季学期线性代数 B1 期中试卷"
---

# 2016 年春季学期线性代数 B1 期中试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-b1/2016-spring-midterm-answers) / [试题+答案](/math/linear-algebra-b1/2016-spring-midterm-with-answers) · [下载 PDF（50 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2016-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2016-spring-midterm/2016-spring-midterm.tex)

</div>

## 一、填空题（每题 4 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设矩阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 2 &amp; 3 &amp; 4 \\ 2 &amp; 3 &amp; 4 &amp; 5 \end{pmatrix}</span>，则 <span class="tex-math">\operatorname{rank}A^T A = \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>以 <span class="tex-math">\mathbb{R}^3</span> 中三个向量 <span class="tex-math">e_1 = (2, 1, 0)</span>，<span class="tex-math">e_2 = (6, 3, 2)</span>，<span class="tex-math">e_3 = (1, 0, 5)</span> 为基，向量 <span class="tex-math">(2, -1, 2)</span> 的坐标是 <span class="tex-math">\underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>矩阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 &amp; 1 \\ 1 &amp; 2 &amp; 1 \\ 1 &amp; 1 &amp; 3 \end{pmatrix}</span> 的逆矩阵 <span class="tex-math">A^{-1}</span> 的伴随矩阵是 <span class="tex-math">\underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^4</span> 中向量组 <span class="tex-math">\alpha_1 = (1, 2, -1, 1)</span>，<span class="tex-math">\alpha_2 = (2, 0, t, 0)</span>，<span class="tex-math">\alpha_3 = (0, -4, 5, -2)</span> 线性相关，则 <span class="tex-math">t = \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设矩阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 &amp; 0 \\ 0 &amp; 1 &amp; -1 \\ 0 &amp; 0 &amp; 1 \end{pmatrix}</span>，<span class="tex-math">n \in \mathbb{N}^*</span>，则 <span class="tex-math">A^n = \underline{\hspace{2cm}}</span>.</p>
</dd>
</dl>
</div>

## 二、判断题（每题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若非齐次线性方程组 <span class="tex-math">Ax = b</span> 解唯一，则对应的齐次线性方程组 <span class="tex-math">Ax = 0</span> 只有零解.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若矩阵 <span class="tex-math">A, B</span> 满足 <span class="tex-math">AB, BA</span> 都有定义，则 <span class="tex-math">\det AB = \det BA</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若向量 <span class="tex-math">\beta</span> 不能由向量组 <span class="tex-math">\alpha_1, \cdots, \alpha_s</span> 线性表示，则向量组 <span class="tex-math">\beta, \alpha_1, \cdots, \alpha_s</span> 线性无关.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">W</span> 是 <span class="tex-math">\mathbb{R}^{n \times n}</span> 上所有行列式为 <span class="tex-math">0</span> 的矩阵全体，则 <span class="tex-math">W</span> 是 <span class="tex-math">\mathbb{R}^{n \times n}</span> 的子空间.</p>
</dd>
</dl>
</div>

## 三、解答题（共 60 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>（14分）已知线性方程组 <span class="tex-math tex-display">\begin{cases}
\lambda x_1 + x_2 + x_3 = \lambda - 3, \\
x_1 + \lambda x_2 + x_3 = -2, \\
x_1 + x_2 + \lambda x_3 = -2.
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>讨论 <span class="tex-math">\lambda</span> 取何值时，方程组无解、有唯一解和有无穷多组解.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>当方程组有无穷多组解时，求出通解.</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（20分）设矩阵 <span class="tex-math tex-display">A = \begin{pmatrix}
2 &amp; 1 &amp; 1 &amp; \cdots &amp; 1 \\
1 &amp; 3 &amp; 1 &amp; \cdots &amp; 1 \\
1 &amp; 1 &amp; 4 &amp; \cdots &amp; 1 \\
\vdots &amp; \vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
1 &amp; 1 &amp; 1 &amp; \cdots &amp; n + 1
\end{pmatrix}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>计算矩阵 <span class="tex-math">A</span> 的行列式；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算矩阵 <span class="tex-math">A</span> 的逆矩阵.</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（14分）给定 (I)： <span class="tex-math tex-display">A_1 = \begin{pmatrix} 1 &amp; 0 \\ 1 &amp; 2 \end{pmatrix},\quad
A_2 = \begin{pmatrix} 0 &amp; 1 \\ 2 &amp; 3 \end{pmatrix},\quad
A_3 = \begin{pmatrix} -6 &amp; 4 \\ 1 &amp; 0 \end{pmatrix},\quad
A_4 = \begin{pmatrix} 4 &amp; -2 \\ 0 &amp; 1 \end{pmatrix}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明向量组 (I) 是线性空间 <span class="tex-math">\mathbb{R}^{2 \times 2}</span> 的一组基.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给定 (II)： <span class="tex-math tex-display">A_1 = \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix},\quad
A_2 = \begin{pmatrix} 0 &amp; 1 \\ 0 &amp; 0 \end{pmatrix},\quad
A_3 = \begin{pmatrix} 0 &amp; 0 \\ 1 &amp; 0 \end{pmatrix},\quad
A_4 = \begin{pmatrix} 0 &amp; 0 \\ 0 &amp; 1 \end{pmatrix},</span> 求 (I) 到 (II) 的过渡矩阵.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">\begin{pmatrix} 1 &amp; 2 \\ 3 &amp; 4 \end{pmatrix}</span> 在基 (I) 下的坐标.</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（12分）设 <span class="tex-math">F</span> 为数域，<span class="tex-math">A \in F^{n \times n}</span>，<span class="tex-math">A^2 = I</span>，<span class="tex-math">I</span> 是 <span class="tex-math">n</span> 阶单位阵.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\operatorname{rank}(A + I) + \operatorname{rank}(A - I) = n</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">W_1 = \{x \in F^n \mid Ax = x\}</span>，<span class="tex-math">W_2 = \{x \in F^n \mid Ax = -x\}</span>. 证明：<span class="tex-math">W_1</span> 及 <span class="tex-math">W_2</span> 为 <span class="tex-math">F^n</span> 的子空间，并且 <span class="tex-math">W_1</span> 的一组基与 <span class="tex-math">W_2</span> 的一组基合并起来构成 <span class="tex-math">F^n</span> 的一组基.</p>
</dd>
</dl>
</dd>
</dl>
</div>
