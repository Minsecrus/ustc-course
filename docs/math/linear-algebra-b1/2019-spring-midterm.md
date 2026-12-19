---
title: "2019 年春季学期线性代数 B1 期中试卷"
---

# 2019 年春季学期线性代数 B1 期中试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-b1/2019-spring-midterm-answers) / [试题+答案](/math/linear-algebra-b1/2019-spring-midterm-with-answers) · [下载 PDF（52 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2019-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2019-spring-midterm/2019-spring-midterm.tex)

</div>

## 一、填空题（每题 5 分，共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>方阵的方幂 <span class="tex-math">\begin{pmatrix} a_1b_1 &amp; a_1b_2 \\ a_2b_1 &amp; a_2b_2 \end{pmatrix}^{2019} = \underline{\hspace{2cm}}</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>已知矩阵 <span class="tex-math">A = \begin{pmatrix} 2 &amp; 0 &amp; 1 &amp; 9 \\ -2 &amp; 1 &amp; -1 &amp; 1 \\ 3 &amp; -2 &amp; 2 &amp; -1 \\ 0 &amp; 0 &amp; 3 &amp; 4 \end{pmatrix}</span>，<span class="tex-math">A_{ij}</span> 表示 <span class="tex-math">|A|</span> 中 <span class="tex-math">(i, j)</span> 元的代数余子式，则 <span class="tex-math">A_{11} - A_{12} = \underline{\hspace{2cm}}</span>．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若方阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; -2 &amp; 0 \\ 1 &amp; 1 &amp; -2 \\ 1 &amp; 0 &amp; 1 \end{pmatrix}</span>，则 <span class="tex-math">A^{-1} = \underline{\hspace{2cm}}</span>．</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">A \in \mathbb{C}^{4\times 4}</span>，<span class="tex-math">\operatorname{rank}A = 3</span>，则 <span class="tex-math">A^* x = 0</span> 的解空间维数是 <span class="tex-math">\underline{\hspace{2cm}}</span>．</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>若向量组的秩 <span class="tex-math">\operatorname{rank}(a_1, a_2, a_3, a_4) = 4</span>，则 <span class="tex-math">\operatorname{rank}(a_1 + a_2, a_2 + a_3, a_3 + a_4, a_4 + a_1) = \underline{\hspace{2cm}}</span>．</p>
</dd>
</dl>
</div>

## 二、判断题（每题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">A, B</span> 均为行满秩的 <span class="tex-math">m \times n</span> 的非零矩阵，<span class="tex-math">m &lt; n</span>，则 <span class="tex-math">\det(AB^T) \neq 0</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设非零矩阵 <span class="tex-math">A, B</span> 满足 <span class="tex-math">AB = 0</span>，则 <span class="tex-math">A</span> 的行向量线性相关．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">A \in \mathbb{R}^{5\times 3}</span>，若 <span class="tex-math">Ax = 0</span> 有非零解，则对任意非零的列向量 <span class="tex-math">b \in \mathbb{R}^5</span>，<span class="tex-math">Ax = b</span> 存在无穷多解．</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>对于任意 <span class="tex-math">n</span> 阶实方阵 <span class="tex-math">A, B</span>，不存在非零的实数 <span class="tex-math">\mu</span>，使得 <span class="tex-math">AB - BA = \mu I_n</span>．</p>
</dd>
</dl>
</div>

## 三、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>考虑 <span class="tex-math tex-display">\begin{cases}
\lambda x_1 + x_2 + x_3 = \lambda - 3, \\
x_1 + \lambda x_2 + x_3 = -2, \\
x_1 + x_2 + \lambda x_3 = -2,
\end{cases}</span> 问 <span class="tex-math">\lambda</span> 为何值时，该方程组有唯一解？无解？有无穷多解？在有解的情况下，给出通解．（15分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>计算行列式（15分） <span class="tex-math tex-display">\begin{vmatrix}
x_1 - 1 &amp; x_2 &amp; x_3 &amp; \cdots &amp; x_n \\
x_1 &amp; x_2 - 2 &amp; x_3 &amp; \cdots &amp; x_n \\
x_1 &amp; x_2 &amp; x_3 - 3 &amp; \cdots &amp; x_n \\
\vdots &amp; \vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
x_1 &amp; x_2 &amp; x_3 &amp; \cdots &amp; x_n - n
\end{vmatrix}.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">F_3[x]</span> 为数域 <span class="tex-math">F</span> 上次数不超过 <span class="tex-math">3</span> 的多项式的全体，在多项式加法与数乘下构成了线性空间．（15分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">S = \{1, 1 + x, (1 + x)^2, (1 + x)^3\}</span> 构成了该线性空间的一组基．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求基 <span class="tex-math">S</span> 到自然基 <span class="tex-math">\{1, x, x^2, x^3\}</span> 的过渡矩阵 <span class="tex-math">T</span>．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求多项式 <span class="tex-math">1 + x + x^2 + x^3</span> 在基 <span class="tex-math">S</span> 下的坐标．</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 是 <span class="tex-math">n</span> 阶方阵，<span class="tex-math">I_n</span> 为 <span class="tex-math">n</span> 阶单位矩阵．（10分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">A^2 = A</span>，证明：<span class="tex-math">\operatorname{rank}A + \operatorname{rank}(I_n - A) = n</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>反之，若 <span class="tex-math">\operatorname{rank}A + \operatorname{rank}(I_n - A) = n</span>，证明：<span class="tex-math">A^2 = A</span>．</p>
</dd>
</dl>
</dd>
</dl>
</div>
