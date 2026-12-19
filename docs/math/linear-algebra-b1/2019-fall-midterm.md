---
title: "2019 年秋季学期线性代数 B1 期中试卷"
---

# 2019 年秋季学期线性代数 B1 期中试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-b1/2019-fall-midterm-answers) / [试题+答案](/math/linear-algebra-b1/2019-fall-midterm-with-answers) · [下载 PDF（49 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2019-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2019-fall-midterm/2019-fall-midterm.tex)

</div>

## 一、填空题（每题 5 分，共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 &amp; 1 &amp; 2 \\ 2 &amp; 3 &amp; 4 &amp; 5 \end{pmatrix}</span>，则 <span class="tex-math">\operatorname{rank}A^T A = \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">5 \times 8</span> 矩阵，<span class="tex-math">\operatorname{rank}A = 3</span>，则齐次线性方程组 <span class="tex-math">Ax = 0</span> 的解空间的维数 <span class="tex-math">= \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">a \neq 0</span>，<span class="tex-math">\begin{pmatrix} 0 &amp; a &amp; 0 &amp; 0 \\ -a &amp; 0 &amp; a &amp; 0 \\ 0 &amp; -a &amp; 0 &amp; a \\ 0 &amp; 0 &amp; -a &amp; 0 \end{pmatrix}^{-1} = \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">3</span> 阶方阵 <span class="tex-math">A = (a, b, c), B = (2b, c, 2a)</span>，其中 <span class="tex-math">a, b, c</span> 为三维列向量，若 <span class="tex-math">\det A = 1</span>，则 <span class="tex-math">\det B = \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">A, B</span> 为三阶可逆方阵，<span class="tex-math">\det A = \lambda, \det B = \mu, M = \begin{pmatrix} 0 &amp; 2A^* \\ B &amp; 0 \end{pmatrix}</span>，则 <span class="tex-math">\det M = \underline{\hspace{2cm}}</span>.</p>
</dd>
</dl>
</div>

## 二、判断题（每题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>二阶方阵与其伴随方阵的行列式相同.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 是 <span class="tex-math">m \times n</span> 矩阵，<span class="tex-math">B</span> 是 <span class="tex-math">n \times m</span> 矩阵，则 <span class="tex-math">\operatorname{rank}(AB) = \operatorname{rank}(A^T B^T)</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知 <span class="tex-math">\alpha_1, \cdots, \alpha_s</span> 是 <span class="tex-math">Ax = 0</span> 的一个基础解系，而 <span class="tex-math">\beta</span> 不是 <span class="tex-math">Ax = 0</span> 的解，则 <span class="tex-math">\beta, \alpha_1, \cdots, \alpha_s</span> 线性无关.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>所有行列式为零的 <span class="tex-math">n</span> 阶方阵全体 <span class="tex-math">W</span> 是 <span class="tex-math">F^{n\times n}</span> 的线性子空间.</p>
</dd>
</dl>
</div>

## 三、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>解线性方程组 <span class="tex-math tex-display">\begin{cases}
x_1 - x_2 = 1,\quad x_2 - x_3 = 3, \\
x_3 - x_4 = -2,\quad x_1 - x_4 = 2.
\end{cases}</span>（10分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>计算 <span class="tex-math">n</span> 阶行列式 <span class="tex-math tex-display">\Delta_n = \begin{vmatrix}
1-a &amp; -1 &amp; &amp; &amp; \\
a &amp; 1-a &amp; -1 &amp; &amp; \\
&amp; a &amp; \ddots &amp; \ddots &amp; \\
&amp; &amp; \ddots &amp; 1-a &amp; -1 \\
&amp; &amp; &amp; a &amp; 1-a
\end{vmatrix}.</span>（15分）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">V</span> 为实数域上所有 <span class="tex-math">2</span> 阶对称方阵组成的集合：<span class="tex-math">\left\{\begin{pmatrix} a &amp; b \\ b &amp; c \end{pmatrix} \in \mathbb{R}^{2\times 2} \;\middle|\; a, b, c \in \mathbb{R}\right\}</span>.（20分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">V</span> 为 <span class="tex-math">\mathbb{R}^{2\times 2}</span> 的线性子空间.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：<span class="tex-math">S = \left\{\begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 1 \end{pmatrix}, \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; -1 \end{pmatrix}, \begin{pmatrix} 3 &amp; 1 \\ 1 &amp; 0 \end{pmatrix}\right\}</span> 构成 <span class="tex-math">V</span> 的一组基.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求基 <span class="tex-math">S</span> 到基 <span class="tex-math">\left\{\begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix}, \begin{pmatrix} 0 &amp; 0 \\ 0 &amp; 1 \end{pmatrix}, \begin{pmatrix} 0 &amp; 1 \\ 1 &amp; 0 \end{pmatrix}\right\}</span> 的过渡矩阵.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求 <span class="tex-math">\begin{pmatrix} 3 &amp; 3 \\ 3 &amp; 4 \end{pmatrix}</span> 在基 <span class="tex-math">S</span> 下的坐标.</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 阶方阵 <span class="tex-math">A</span> 满足 <span class="tex-math">A^2 = 0</span>.（10分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\operatorname{rank}A \leqslant \frac{n}{2}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对每一个 <span class="tex-math">n</span>，找一个 <span class="tex-math">n</span> 阶方阵 <span class="tex-math">A</span>，使得 <span class="tex-math">A^2 = 0</span> 且 <span class="tex-math">\operatorname{rank}A = \lfloor \frac{n}{2} \rfloor</span>.</p>
</dd>
</dl>
</dd>
</dl>
</div>
