---
title: "2025 年秋季学期线性代数 B1 期中试卷"
---

# 2025 年秋季学期线性代数 B1 期中试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-b1/2025-fall-midterm-answers) / [试题+答案](/math/linear-algebra-b1/2025-fall-midterm-with-answers) · [下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2025-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2025-fall-midterm/2025-fall-midterm.tex)

</div>

## 一、填空题（每小题 5 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>令 <span class="tex-math">A = \begin{pmatrix} 3 &amp; 0 &amp; 2 \\ 0 &amp; 3 &amp; 0 \\ 0 &amp; 0 &amp; 3 \end{pmatrix}</span>. 则 <span class="tex-math">A^5 = \underline{\hspace{2.5cm}}</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 2 &amp; 1 &amp; 2 &amp; 0 \\ 6 &amp; 7 &amp; 5 &amp; 2 \\ 9 &amp; 7 &amp; 3 &amp; 5 \\ 3 &amp; 8 &amp; 4 &amp; 1 \end{pmatrix}</span>，<span class="tex-math">M_{ij}</span> 表示 <span class="tex-math">A</span> 的余子式. 则 <span class="tex-math">M_{31} + M_{32} + M_{33} = \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知 <span class="tex-math">A, B</span> 是 <span class="tex-math">4</span> 阶方阵且 <span class="tex-math">\det(A) = -1</span>，<span class="tex-math">\det(B) = 0</span>. 设 <span class="tex-math">X = (A^*)^*</span>，即 <span class="tex-math">X</span> 是 <span class="tex-math">A</span> 的伴随矩阵的伴随矩阵. 设 <span class="tex-math">Y = (B^*)^*</span>. 则 <span class="tex-math">\det(X - Y) = \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>已知向量组 <span class="tex-math">\alpha_1 = (1, 2, 3)</span>，<span class="tex-math">\alpha_2 = (2, 3, x)</span>，<span class="tex-math">\alpha_3 = (0, 1, -4)</span> 的秩为 <span class="tex-math">2</span>. 则 <span class="tex-math">x</span> 的值为 <span class="tex-math">\underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>三维数组空间中 <span class="tex-math">\beta = (1, -2, 4)</span> 在基 <span class="tex-math">\alpha_1 = (1, 1, 1)</span>，<span class="tex-math">\alpha_2 = (1, 3, 9)</span>，<span class="tex-math">\alpha_3 = (1, -1, 1)</span> 下的坐标是 <span class="tex-math">\underline{\hspace{2.5cm}}</span>.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}_4[x]</span> 为 <span class="tex-math">\mathbb{R}</span> 上次数不超过 <span class="tex-math">4</span> 的多项式（含零多项式）全体，按照多项式的加法和数乘运算构成的线性空间. 写出子空间 <span class="tex-math">V = \{f(x) \in \mathbb{R}_4[x] \mid f(0) = 0 \text{ 且 } f''(2) = 0\}</span> 的一组基 <span class="tex-math">\underline{\hspace{4cm}}</span>. 这里 <span class="tex-math">f''(x)</span> 表示二次导函数.</p>
<p>注意：本题答案不唯一.</p>
</dd>
</dl>
</div>

## 二、判断题（每小题 5 分，判断正误 2 分，理由 3 分，共 20 分）

<div class="exam-body" v-pre>
<p>判断下列命题是否正确，并简要说明理由或举出反例.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">A \in \mathbb{R}^{3\times 2}</span>，<span class="tex-math">B \in \mathbb{R}^{2\times 3}</span> 且 <span class="tex-math">\operatorname{rank}(A) = \operatorname{rank}(B) = 2</span>. 则 <span class="tex-math">\operatorname{rank}(AB) = \operatorname{rank}(BA)</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 是 <span class="tex-math">2025</span> 阶方阵. 则 <span class="tex-math">\operatorname{rank}(A^{2025}) = \operatorname{rank}(A^{2024})</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知向量组 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3, \alpha_4, \alpha_5, \alpha_6 \in \mathbb{R}^6</span> 线性无关，则向量组 <span class="tex-math">\alpha_1 - \alpha_2,\; \alpha_2 - \alpha_3,\; \alpha_3 - \alpha_4,\; \alpha_4 - \alpha_5,\; \alpha_5 - \alpha_6,\; \alpha_6 + \alpha_1</span> 也一定线性无关.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>已知 <span class="tex-math">\alpha, \beta</span> 是四维数组空间 <span class="tex-math">\mathbb{R}^4</span> 中的两个不同的非零向量. 则 <span class="tex-math">\{\alpha, \alpha + \beta\}</span> 一定是向量组 <span class="tex-math">\{\alpha, \alpha + \beta, \alpha + 2\beta, \alpha + 3\beta\}</span> 的一个极大无关组.</p>
</dd>
</dl>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<p>考虑线性方程组 <span class="tex-math tex-display">\begin{cases}
x_1 + x_2 - 2x_3 + 3x_4 = 0 \\
2x_1 + x_2 - 6x_3 + 4x_4 = -1 \\
3x_1 + 2x_2 + cx_3 + 7x_4 = -1 \\
x_1 - x_2 - 6x_3 - x_4 = d
\end{cases}.</span> 问参数 <span class="tex-math">c, d</span> 为何值时，该关于变量 <span class="tex-math">x_1, x_2, x_3, x_4</span> 的方程组无解？有解？并在有解的情况下，分情况给出方程组的通解.</p>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A = \begin{pmatrix} 2 &amp; 6 &amp; 3 &amp; 9 \\ 0 &amp; 2 &amp; 0 &amp; 3 \\ 3 &amp; 5 &amp; 4 &amp; 8 \\ 0 &amp; 5 &amp; 0 &amp; 7 \end{pmatrix}</span>. 求 <span class="tex-math">A</span> 的行列式 <span class="tex-math">\det(A)</span>，并求 <span class="tex-math">A</span> 的逆矩阵 <span class="tex-math">A^{-1}</span>.</p>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">c, d \in \mathbb{R}</span> 为参数. 设 <span class="tex-math">J = \begin{pmatrix} c &amp; d \\ 0 &amp; c \end{pmatrix} \in \mathbb{R}^{2\times 2}</span>，<span class="tex-math">O</span> 为二阶零方阵，<span class="tex-math">I_2</span> 是二阶单位矩阵. 设 <span class="tex-math tex-display">A = \begin{pmatrix} J &amp; O \\ O &amp; I_2 \end{pmatrix}.</span> 设 <span class="tex-math">V = \{B \in \mathbb{R}^{4\times 4} \mid AB = BA\}</span>. 这里 <span class="tex-math">V</span> 与参数 <span class="tex-math">c, d</span> 有关.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证：关于矩阵的加法和数乘运算下，<span class="tex-math">V</span> 是 <span class="tex-math">\mathbb{R}</span> 上的线性空间.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对参数 <span class="tex-math">c, d</span> 分类讨论，分别回答对应情况下 <span class="tex-math">V</span> 的维数.</p>
</dd>
</dl>
</div>

## 六、（5 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 是 <span class="tex-math">n</span> 阶方阵. 记号 <span class="tex-math">\mathbb{R}^n</span> 表示 <span class="tex-math">n</span> 维列向量数组空间. 设 <span class="tex-math">\beta \in \mathbb{R}^n</span> 满足 <span class="tex-math">A^6 \beta = \mathbf{0}</span> 但 <span class="tex-math">A^5 \beta \neq \mathbf{0}</span>，这里 <span class="tex-math">\mathbf{0}</span> 表示 <span class="tex-math">\mathbb{R}^n</span> 中的零向量. 求向量组 <span class="tex-math">S = \{\beta, A\beta, A^2\beta, A^3\beta, A^4\beta, A^5\beta\}</span> 的秩.</p>
</div>

## 七、（5 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">c_1, c_2, c_3, c_4, c_5, c_6, c_7, d_1, d_2, d_3, d_4 \in \mathbb{R}</span> 是参数.</p>
<p>考虑关于变量 <span class="tex-math">(x_1, x_2, x_3, x_4, x_5)^T</span> 的线性方程组： <span class="tex-math tex-display">\begin{cases}
c_1 x_1 + 2c_2 x_2 + 3x_3 + 2(c_3 + c_4)x_4 + 23x_5 = d_1 + d_2 - 1 \\
(c_1 - 5)x_1 + (c_5 + 3)x_2 + x_3 + c_3 x_4 + (c_6 + 4)x_5 = d_1 - d_2 + 4 \\
c_7 x_1 + 3x_2 + c_4 x_4 + 6x_5 = d_3 - 3d_4 \\
(3c_7 - 2)x_1 + (c_2 + 3)x_2 + 2x_3 + d_1 x_4 + d_2 x_5 = d_3 \\
c_5 x_2 + x_3 + (c_1 - c_2)x_4 + c_6 x_5 = d_4
\end{cases}.</span> 已知 <span class="tex-math">\xi_1 = (-10, -7, -2, 4, 4)^T</span>，<span class="tex-math">\xi_2 = (7, -2, 5, 3, -3)^T</span>，<span class="tex-math">\xi_3 = (21, 0, 6, -1, -4)^T</span> 都是上述线性方程组的解. 求上述线性方程组的通解.</p>
</div>
