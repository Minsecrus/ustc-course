---
title: "2016 年秋季学期线性代数 B1 期中试卷"
---

# 2016 年秋季学期线性代数 B1 期中试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-b1/2016-fall-midterm-answers) / [试题+答案](/math/linear-algebra-b1/2016-fall-midterm-with-answers) · [下载 PDF（60 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2016-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2016-fall-midterm/2016-fall-midterm.tex)

</div>

## 一、填空题（每题 4 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设矩阵 <span class="tex-math">A = \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \beta_1 \end{pmatrix}</span>，<span class="tex-math">B = \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \beta_2 \end{pmatrix}</span>，其中 <span class="tex-math">\alpha_1, \alpha_2, \beta_1, \beta_2</span> 均为 3 维列向量，并且 <span class="tex-math">|A| = 1</span>，<span class="tex-math">|A - 2B| = -2</span>，则 <span class="tex-math">|B| = \underline{\hspace{2cm}}</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设矩阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 &amp; 1 &amp; 1 \\ 1 &amp; 2 &amp; 3 &amp; 4 \end{pmatrix}</span>，<span class="tex-math">A^T</span> 是 <span class="tex-math">A</span> 的转置矩阵，则矩阵 <span class="tex-math">A^T A</span> 的秩等于 <span class="tex-math">\underline{\hspace{2cm}}</span>．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>以 <span class="tex-math">\mathbb{R}^3</span> 中三个向量 <span class="tex-math">e_1 = (1, 1, 1)</span>，<span class="tex-math">e_2 = (2, 3, 1)</span>，<span class="tex-math">e_3 = (0, 0, 1)</span> 为基，向量 <span class="tex-math">(2, 5, 1)</span> 的坐标是 <span class="tex-math">\underline{\hspace{2cm}}</span>．</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为四阶方阵，<span class="tex-math">A^*</span> 为 <span class="tex-math">A</span> 的伴随矩阵，如果 <span class="tex-math">A</span> 的秩为 2，则 <span class="tex-math">A^* X = 0</span> 的解空间的维数为 <span class="tex-math">\underline{\hspace{2cm}}</span>．</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix}
2x &amp; x &amp; 1 &amp; 2 \\
1 &amp; x &amp; 3 &amp; -1 \\
1 &amp; 1 &amp; x &amp; 2 \\
x &amp; 1 &amp; 2 &amp; x
\end{pmatrix}</span>，<span class="tex-math">f(X) = \det A</span><span class="exam-errata">（勘误：应为 <span class="tex-math">f(x) = \det A</span>）</span>，则 <span class="tex-math">f(x)</span> 中 <span class="tex-math">x^3</span> 的系数为 <span class="tex-math">\underline{\hspace{2cm}}</span>．</p>
</dd>
</dl>
</div>

## 二、判断题（每题 5 分，共 20 分）

<div class="exam-body" v-pre>
<p>判断下列命题是否正确，并简要给出理由．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若非齐次线性方程组 <span class="tex-math">Ax = b</span> 对应的齐次线性方程组 <span class="tex-math">Ax = 0</span> 只有零解，则 <span class="tex-math">Ax = b</span> 有唯一解．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若矩阵 <span class="tex-math">A, B</span> 满足 <span class="tex-math">AB, BA</span> 都有定义，则 <span class="tex-math">\det(AB) = \det(BA)</span>．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若向量组 <span class="tex-math">\beta_1, \beta_2, \dots, \beta_m</span> 可以由向量组 <span class="tex-math">\alpha_1, \alpha_2, \dots, \alpha_s</span> 线性表示，则向量组 <span class="tex-math">\beta_1, \beta_2, \dots, \beta_m</span> 线性相关．</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^{n\times n}</span> 是所有 <span class="tex-math">n</span> 阶实方阵按照矩阵线性运算所构成的实数域上的线性空间，<span class="tex-math">W</span> 是所有迹等于零的 <span class="tex-math">n</span> 阶实方阵构成的集合，则 <span class="tex-math">W</span> 是 <span class="tex-math">\mathbb{R}^{n\times n}</span> 的子空间．</p>
</dd>
</dl>
</div>

## 三、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 阶方阵 <span class="tex-math tex-display">A = \begin{pmatrix}
1 &amp; \frac{1}{2} &amp; 0 &amp; \cdots &amp; 0 \\
0 &amp; 1 &amp; \frac{1}{2} &amp; \cdots &amp; 0 \\
\vdots &amp; \vdots &amp; \vdots &amp; \vdots &amp; \vdots \\
0 &amp; 0 &amp; \cdots &amp; 1 &amp; \frac{1}{2} \\
0 &amp; 0 &amp; 0 &amp; \cdots &amp; 1
\end{pmatrix},</span> 求 <span class="tex-math">A</span> 的逆矩阵．（12分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math tex-display">\alpha_1 = \begin{pmatrix} a \\ 2 \\ 0 \end{pmatrix},\quad
\alpha_2 = \begin{pmatrix} -2 \\ 1 \\ 5 \end{pmatrix},\quad
\alpha_3 = \begin{pmatrix} -1 \\ 1 \\ 4 \end{pmatrix},\quad
\beta = \begin{pmatrix} 1 \\ 0 \\ b \end{pmatrix}.</span> 试问 <span class="tex-math">a, b</span> 满足什么条件时，（20分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\beta</span> 可以由 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 线性表示，且表示方法唯一；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\beta</span> 不能由 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 线性表示；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\beta</span> 可以由 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 线性表示，但是表示方法不唯一，并且求出所有的表示方法．</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^{2\times 2}</span> 是所有 2 阶实方阵对于矩阵的线性运算构成的线性空间，给定一组向量（14分） <span class="tex-math tex-display">I : A_1 = \begin{pmatrix} 5 &amp; 0 \\ 0 &amp; 0 \end{pmatrix},\quad
A_2 = \begin{pmatrix} 2 &amp; 1 \\ 0 &amp; 0 \end{pmatrix},\quad
A_3 = \begin{pmatrix} 0 &amp; 0 \\ 8 &amp; 5 \end{pmatrix},\quad
A_4 = \begin{pmatrix} 0 &amp; 0 \\ 3 &amp; 2 \end{pmatrix}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明向量组 <span class="tex-math">(I)</span> 是线性空间 <span class="tex-math">\mathbb{R}^{2\times 2}</span> 的一组基；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给定线性空间 <span class="tex-math">\mathbb{R}^{2\times 2}</span> 的另一组基 <span class="tex-math tex-display">II : B_1 = \begin{pmatrix} 9 &amp; 0 \\ 0 &amp; 0 \end{pmatrix},\quad
B_2 = \begin{pmatrix} 0 &amp; 2 \\ 0 &amp; 0 \end{pmatrix},\quad
B_3 = \begin{pmatrix} 0 &amp; 1 \\ 2 &amp; 0 \end{pmatrix},\quad
B_4 = \begin{pmatrix} 1 &amp; 0 \\ 1 &amp; 1 \end{pmatrix}.</span> 求基 <span class="tex-math">I</span> 到基 <span class="tex-math">II</span> 的过渡矩阵．</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">F</span> 为数域，<span class="tex-math">A \in F^{n\times n}</span>，且满足 <span class="tex-math">A^2 = I</span>，这里 <span class="tex-math">I</span> 是 <span class="tex-math">n</span> 阶单位阵．（14分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\operatorname{rank}(A + I) + \operatorname{rank}(A - I) = n</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">W_1 = \{x \in F^n \mid Ax = x\}</span>，<span class="tex-math">W_2 = \{x \in F^n \mid Ax = -x\}</span>．证明：<span class="tex-math">W_1</span> 及 <span class="tex-math">W_2</span> 为 <span class="tex-math">F^n</span> 的子空间，并且 <span class="tex-math">W_1</span> 的一组基和 <span class="tex-math">W_2</span> 的一组基合并起来构成 <span class="tex-math">F^n</span> 的一组基．</p>
</dd>
</dl>
</dd>
</dl>
</div>
