---
title: "2022 年春季学期线性代数 B1 期中试卷"
---

# 2022 年春季学期线性代数 B1 期中试卷

<div class="exam-links">

[下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2022-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2022-spring-midterm/2022-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>注：</strong>题目中的 <span class="tex-math">\mathbb{F}</span> 表示任意数域，<span class="tex-math">\mathbb{R}</span> 表示实数域，<span class="tex-math">V</span> 表示 <span class="tex-math">\mathbb{F}</span> 上的有限维线性空间。</p>
</div>

## 一、【每小题5分，共30分】填空题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>若线性方程组 <span class="tex-math">\left\{\begin{aligned}
    2x_1 + 3x_2 - 5x_3 &amp;= 7 \\
    4x_1 + 2x_2 - 4x_3 &amp;= 8 \\
    2x_1 + 5x_2 - 8x_3 &amp;= a
  \end{aligned}\right.</span> 有解，则 <span class="tex-math">a = \underline{\hspace{2.5cm}}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若矩阵 <span class="tex-math">A, B</span> 皆为可逆矩阵，则 <span class="tex-math">D = \begin{pmatrix} O &amp; A \\ B &amp; C \end{pmatrix}</span> 也可逆，且 <span class="tex-math">D^{-1} = \underline{\hspace{3.5cm}}</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知 <span class="tex-math">V</span> 是 <span class="tex-math">\mathbb{F}</span> 上任一线性空间，<span class="tex-math">\lambda \in \mathbb{F}</span>。若向量组 <span class="tex-math">\{\alpha_1, \alpha_2, \alpha_3, \alpha_4\}</span> 与 <span class="tex-math">\{\alpha_1 + \alpha_2, \alpha_2 + \alpha_3, \alpha_3 + \alpha_4, \alpha_4 + \lambda\alpha_1\}</span> 都是 <span class="tex-math">V</span> 的基，则 <span class="tex-math">\lambda</span> 满足条件 <span class="tex-math">\underline{\hspace{3cm}}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>已知方阵 <span class="tex-math">A</span> 的逆矩阵 <span class="tex-math">A^{-1} = \begin{pmatrix} 2 &amp; 2 &amp; 1 \\ 1 &amp; 4 &amp; 3 \\ 1 &amp; 1 &amp; 1 \end{pmatrix}</span>，则伴随矩阵 <span class="tex-math">A^* = \underline{\hspace{3.5cm}}</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>矩阵 <span class="tex-math">\begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix}</span>，<span class="tex-math">\begin{pmatrix} 1 &amp; 2 \\ 0 &amp; 0 \end{pmatrix}</span>，<span class="tex-math">\begin{pmatrix} 1 &amp; 2 \\ 3 &amp; 0 \end{pmatrix}</span>，<span class="tex-math">\begin{pmatrix} 1 &amp; 2 \\ 3 &amp; 4 \end{pmatrix}</span> 构成线性空间 <span class="tex-math">\mathbb{F}^{2\times 2}</span> 的一组基。这组基到 <span class="tex-math">\mathbb{F}^{2\times 2}</span> 的自然基 <span class="tex-math">E_{11}, E_{12}, E_{21}, E_{22}</span> 的过渡矩阵为 <span class="tex-math">\underline{\hspace{3.5cm}}</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>记 <span class="tex-math">W = \{ f(x) \in \mathbb{F}[x] \mid \deg f(x) \leqslant n,\ f(2) = 0 \}</span>，是 <span class="tex-math">\mathbb{F}[x]</span> 的子空间。则 <span class="tex-math">W</span> 有一组基 <span class="tex-math">\underline{\hspace{3.5cm}}</span>。</p>
</dd>
</dl>
</div>

## 二、【每小题5分（判断正误2分，理由3分），共20分】判断题

<div class="exam-body" v-pre>
<p>判断下列命题是否正确，并简要说明理由或举出反例。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>域 <span class="tex-math">\mathbb{F}</span> 上所有行列式为 <span class="tex-math">0</span> 的 <span class="tex-math">n</span> 阶方阵构成 <span class="tex-math">\mathbb{F}^{n\times n}</span> 的子空间。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>向量组 <span class="tex-math">\alpha_1, \alpha_2, \cdots, \alpha_s</span> 与 <span class="tex-math">\beta_1, \beta_2, \cdots, \beta_t</span> 等价，则 <span class="tex-math">s = t</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶方阵，且 <span class="tex-math">A</span> 与任意 <span class="tex-math">n</span> 阶可逆矩阵相乘可交换。则 <span class="tex-math">A</span> 必为数量矩阵。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">A, B, C</span> 为 <span class="tex-math">n</span> 阶实方阵。若 <span class="tex-math">A^{\mathrm{T}} A B = A^{\mathrm{T}} A C</span>，则 <span class="tex-math">AB = AC</span>。</p>
</dd>
</dl>
<h2 class="unnumbered" id="三bm46616分">三、【<span class="tex-math">\bm{4+6+6=16}</span>分】</h2>
<p>已知方阵 <span class="tex-math">A = \begin{pmatrix} 2 &amp; 5 &amp; 1 &amp; 3 \\ 4 &amp; 6 &amp; 3 &amp; 5 \\ 4 &amp; 14 &amp; 1 &amp; 7 \\ 2 &amp; -3 &amp; 3 &amp; a \end{pmatrix}</span>，方程组 <span class="tex-math">A\mathbf{x} = 0</span> 的解空间 <span class="tex-math">V_A</span> 是 <span class="tex-math">2</span> 维的。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">a</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">A\mathbf{x} = 0</span> 的一个基础解系。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">A\mathbf{x} = \beta</span> 的通解，其中 <span class="tex-math">\beta = (0, 3, -3, 6)^{\mathrm{T}}</span>。</p>
</dd>
</dl>
<h2 class="unnumbered" id="四bm8816分">四、【<span class="tex-math">\bm{8+8=16}</span>分】</h2>
<p>已知两个 <span class="tex-math">n</span> 阶方阵 <span class="tex-math tex-display">A = \begin{pmatrix}
    1 &amp; 1 &amp; \cdots &amp; 1 &amp; 1 \\
    0 &amp; 1 &amp; \cdots &amp; 1 &amp; 1 \\
    \vdots &amp; \vdots &amp; \ddots &amp; \vdots &amp; \vdots \\
    0 &amp; 0 &amp; \cdots &amp; 1 &amp; 1 \\
    0 &amp; 0 &amp; \cdots &amp; 0 &amp; 1
  \end{pmatrix},
  \qquad
  B = \begin{pmatrix}
    5 &amp; 3 &amp;        &amp;        &amp;   \\
    2 &amp; 5 &amp; \ddots &amp;        &amp;   \\
      &amp; \ddots &amp; \ddots &amp; \ddots &amp; \\
      &amp;        &amp; \ddots &amp; 5 &amp; 3 \\
      &amp;        &amp;        &amp; 2 &amp; 5
  \end{pmatrix}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>计算矩阵 <span class="tex-math">A^{-1} B</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算行列式 <span class="tex-math">\det(B)</span>。</p>
</dd>
</dl>
<h2 class="unnumbered" id="五bm6410分">五、【<span class="tex-math">\bm{6+4=10}</span>分】</h2>
<p>求向量组 <span class="tex-math">\alpha_1 = (1, -1, 2, 4)</span>，<span class="tex-math">\alpha_2 = (0, 3, 1, 2)</span>，<span class="tex-math">\alpha_3 = (2, -11, 1, 2)</span>，<span class="tex-math">\alpha_4 = (2, 1, 5, 10)</span> 的一个极大线性无关组，并将它扩充为 <span class="tex-math">\mathbb{R}^4</span> 的一组基。</p>
<h2 class="unnumbered" id="六bm448分">六、【<span class="tex-math">\bm{4+4=8}</span>分】</h2>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">\mathbb{F}</span> 上的秩为 <span class="tex-math">n - 1</span> 的 <span class="tex-math">n</span> 阶方阵。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">A</span> 的伴随矩阵 <span class="tex-math">A^*</span> 的秩为 <span class="tex-math">1</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明存在 <span class="tex-math">k \in \mathbb{F}</span>，使得 <span class="tex-math">(A^*)^2 = k A^*</span>。</p>
</dd>
</dl>
</div>
