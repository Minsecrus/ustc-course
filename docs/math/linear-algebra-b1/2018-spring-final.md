---
title: "2018 年春季学期线性代数 B1 期末试卷"
---

# 2018 年春季学期线性代数 B1 期末试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-b1/2018-spring-final-answers) / [试题+答案](/math/linear-algebra-b1/2018-spring-final-with-answers) · [下载 PDF（58 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2018-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2018-spring-final/2018-spring-final.tex)

</div>

## 一、填空题（每题 4 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>已知非齐次线性方程组 <span class="tex-math tex-display">\begin{cases}
\lambda x_1 + x_2 + x_3 = 1, \\
x_1 + \lambda x_2 + x_3 = \lambda, \\
x_1 + x_2 + \lambda x_3 = \lambda^2,
\end{cases}</span> 有无穷多解，则 <span class="tex-math">\lambda = \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">\alpha_1 = (1, 1, 1)</span>，<span class="tex-math">\alpha_2 = (1, 2, 3)</span>，<span class="tex-math">\alpha_3 = (2, 3, t)</span> 生成 <span class="tex-math">\mathbb{R}^3</span> 的二维子空间，则 <span class="tex-math">t = \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若方阵 <span class="tex-math">A = (a_{ij})_{3 \times 3}</span> 的特征值为 <span class="tex-math">1, -3, -4</span>，则 <span class="tex-math">\det(I + A) = \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 (I) <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span>；(II) <span class="tex-math">\beta_1, \beta_2, \beta_3</span> 是线性空间 <span class="tex-math">V</span> 的两组基，且 <span class="tex-math">\beta_1 = \alpha_1 + \alpha_2</span>，<span class="tex-math">\beta_2 = \alpha_2</span>，<span class="tex-math">\beta_3 = \alpha_1 + \alpha_2 + 2\alpha_3</span>. 如果向量 <span class="tex-math">\alpha</span> 在基 (I) 下的坐标为 <span class="tex-math">(1, 0, 1)</span>，则在基 (II) 下的坐标为 <span class="tex-math">\underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha_1 = (a, 0, -1)^T</span>，<span class="tex-math">\alpha_2 = (1, b, 1)^T</span>，<span class="tex-math">\alpha_3 = (c, 1, 2)^T</span> 分别是三阶实对称矩阵 <span class="tex-math">A</span> 的三个不同特征值所对应的特征向量，如果矩阵 <span class="tex-math">B = \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 \end{pmatrix}</span>，则 <span class="tex-math">\det B = \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>设实二次型 <span class="tex-math">Q(x_1, x_2, x_3) = t(x_1^2 + x_2^2 + x_3^2) + 2x_1 x_2</span>，则当 <span class="tex-math">t \in \underline{\hspace{2cm}}</span> 时，该二次型正定.</p>
</dd>
</dl>
</div>

## 二、判断题（每题 6 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>矩阵 <span class="tex-math">\begin{pmatrix} 1 &amp; 1 &amp; 1 \\ 0 &amp; 2 &amp; 0 \\ 0 &amp; 0 &amp; 1 \end{pmatrix}</span> 相似于矩阵 <span class="tex-math">\begin{pmatrix} 1 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 0 \\ 0 &amp; 0 &amp; 2 \end{pmatrix}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">V = \{a_0 + a_1 x + a_2 x^2 \mid a_i \in \mathbb{R},\ i = 0, 1, 2\}</span>，即次数不超过 <span class="tex-math">2</span> 的实系数多项式构成的 <span class="tex-math">\mathbb{R}</span> 上的线性空间，若定义 <span class="tex-math">(f(x), g(x)) = f(0)g(0) + f(1)g(1) + f(2)g(2)</span>，<span class="tex-math">\forall f(x), g(x) \in V</span>，则 <span class="tex-math">(f(x), g(x))</span> 是 <span class="tex-math">V</span> 上的一个内积.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设向量 <span class="tex-math">\alpha_1, \alpha_2, \cdots, \alpha_n</span> 为欧氏空间 <span class="tex-math">\mathbb{R}^n</span> 的一个基. 如果非零向量 <span class="tex-math">\beta</span> 与 <span class="tex-math">\alpha_1, \alpha_2, \cdots, \alpha_{n-1}</span> 这 <span class="tex-math">n - 1</span> 个向量都正交，则有 <span class="tex-math">\beta, \alpha_n</span> 线性相关.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设实对称矩阵 <span class="tex-math">A = \begin{pmatrix} A_1 &amp; B \\ C &amp; A_2 \end{pmatrix}</span>，且 <span class="tex-math">A_1, A_2</span> 均为方阵. 如果 <span class="tex-math">A</span> 正定，则 <span class="tex-math">A_1, A_2</span> 均正定.</p>
</dd>
</dl>
</div>

## 三、解答题（共 52 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>（10分）设实矩阵 <span class="tex-math">A = \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 &amp; \alpha_4 \end{pmatrix}</span>，非齐次线性方程组 <span class="tex-math">AX = b</span> 的通解为 <span class="tex-math">(1, 1, 1, 1)^T + k(1, -1, 0, 2)^T</span>，其中 <span class="tex-math">k</span> 为任意实数.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\alpha_1</span> 能否由 <span class="tex-math">\alpha_2, \alpha_3, \alpha_4</span> 线性表示？（5 分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\alpha_3</span> 能否由 <span class="tex-math">\alpha_1, \alpha_2, \alpha_4</span> 线性表示？请分别说明理由.（5 分）</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（16分）设 <span class="tex-math">\sigma</span> 是 <span class="tex-math">\mathbb{R}^3</span> 的线性变换，在基 (I)：<span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 下的矩阵为 <span class="tex-math tex-display">A = \begin{pmatrix}
15 &amp; -11 &amp; 5 \\
20 &amp; -15 &amp; 8 \\
-8 &amp; -7 &amp; 6
\end{pmatrix}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\sigma</span> 在基 (II)：<span class="tex-math">\beta_1 = 2\alpha_1 + 3\alpha_2 + 3\alpha_3</span>，<span class="tex-math">\beta_2 = 3\alpha_1 + 4\alpha_2 + \alpha_3</span>，<span class="tex-math">\beta_3 = \alpha_1 + 2\alpha_2 + 2\alpha_3</span> 下的矩阵；（8 分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设向量 <span class="tex-math">\xi = \alpha_1 + 6\alpha_2 - \alpha_3</span>，<span class="tex-math">\eta = \beta_1 - \beta_2 + \beta_3</span>，求 <span class="tex-math">\sigma(\xi), \sigma(\eta)</span> 分别在基 (I) 下的坐标.（8 分）</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（16分）设实二次型 <span class="tex-math">Q(x, y, z) = x^2 + y^2 + z^2 + 4xy + 4xz + 4yz</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>利用正交变换化该二次型为标准型，并且给出具体的正交变换；（8 分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>判断 <span class="tex-math">Q(x, y, z) = 1</span> 所表示的二次曲面类型.（8 分）</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶实对称阵，且 <span class="tex-math">A^2 + 3A + 2I = 0</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>请给出 <span class="tex-math">A</span> 的可能的全部互异特征值.（5 分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>试证明：当 <span class="tex-math">n</span> 为奇数时，<span class="tex-math">A</span> 的伴随矩阵 <span class="tex-math">A^*</span> 正定.（5 分）</p>
</dd>
</dl>
</dd>
</dl>
</div>
