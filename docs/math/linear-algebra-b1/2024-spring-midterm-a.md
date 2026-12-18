---
title: "2024 年春季学期线性代数 B1 期中试卷（A 卷）"
---

# 2024 年春季学期线性代数 B1 期中试卷（A 卷）

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-b1/2024-spring-midterm-a-answers) / [试题+答案](/math/linear-algebra-b1/2024-spring-midterm-a-with-answers) · [下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2024-spring-midterm-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2024-spring-midterm-a/2024-spring-midterm-a.tex)

</div>

## 一、填空题（30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>在关于 <span class="tex-math">x</span> 的多项式 <span class="tex-math">f(x) = \begin{vmatrix}
    2 &amp; x &amp; -5 &amp; 3 \\
    1 &amp; 2 &amp; 3 &amp; 4 \\
    -1 &amp; 0 &amp; -2 &amp; -3 \\
    -1 &amp; 7 &amp; -2 &amp; -2
  \end{vmatrix}</span> 中，一次项的系数是 <span class="blank"></span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>方程 <span class="tex-math">\bm{X} \begin{pmatrix} 1 &amp; 0 \\ 1 &amp; 1 \end{pmatrix} = \begin{pmatrix} 2 &amp; 1 \\ 1 &amp; -1 \end{pmatrix}</span> 的解为 <span class="tex-math">\bm{X} = \underline{\hspace{3cm}}</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\begin{pmatrix}
    2 &amp; 1 &amp; 0 \\
    0 &amp; 2 &amp; 1 \\
    0 &amp; 0 &amp; 2
  \end{pmatrix}^n = \underline{\hspace{4.5cm}}</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>对于行列式 <span class="tex-math">|\bm{A}| = \begin{vmatrix}
    2 &amp; 2 &amp; 3 \\
    1 &amp; 1 &amp; 2 \\
    2 &amp; x &amp; y
  \end{vmatrix}</span>，若其代数余子式的和 <span class="tex-math">A_{11} + A_{12} + A_{13} = 1</span>，则 <span class="tex-math">|\bm{A}| = \underline{\hspace{2.2cm}}</span>.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>对于矩阵 <span class="tex-math">\bm{A} = \begin{pmatrix}
    1 &amp; -1 &amp; 2 &amp; -1 \\
    2 &amp; 3 &amp; 4 &amp; 1 \\
    1 &amp; -6 &amp; 2 &amp; a
  \end{pmatrix}</span>，若存在列向量 <span class="tex-math">\bm{b} \in \mathbb{R}^3</span> 使得线性方程组 <span class="tex-math">\bm{A}\bm{x} = \bm{b}</span> 无解，则 <span class="tex-math">a = \underline{\hspace{3cm}}</span>.</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>线性空间 <span class="tex-math">\mathbb{R}^{2\times 2}</span> 中向量组 <span class="tex-math">\begin{pmatrix} 1 &amp; 2 \\ 3 &amp; 1 \end{pmatrix},
  \begin{pmatrix} 1 &amp; 1 \\ 2 &amp; 0 \end{pmatrix},
  \begin{pmatrix} 1 &amp; 0 \\ 1 &amp; -1 \end{pmatrix},
  \begin{pmatrix} 1 &amp; 3 \\ 4 &amp; 2 \end{pmatrix}</span> 的秩是 <span class="blank"></span>.</p>
</dd>
</dl>
</div>

## 二、判断下面的说法是否正确，并简要说明理由或者举出反例（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\bm{A}</span> 为 <span class="tex-math">n \times n</span> 方阵，<span class="tex-math">\bm{b}</span> 为 <span class="tex-math">n</span> 维列向量. 若线性方程组 <span class="tex-math">\bm{A}\bm{x} = \bm{b}</span> 只有唯一解，则线性方程组 <span class="tex-math">\bm{A}^T \bm{x} = \bm{b}</span> 也只有唯一解.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对于任意 <span class="tex-math">m \times n</span> 矩阵 <span class="tex-math">\bm{A}</span> 与 <span class="tex-math">n \times m</span> 矩阵 <span class="tex-math">\bm{B}</span>，有 <span class="tex-math">\det(\bm{A}\bm{B}) = \det(\bm{B}\bm{A})</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">n \times n</span> 矩阵 <span class="tex-math">\bm{A}</span> 满足 <span class="tex-math">\bm{A}^2 = \bm{I}_n</span>，则 <span class="tex-math">\bm{A} = \bm{I}_n</span> 或 <span class="tex-math">\bm{A} = -\bm{I}_n</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">\bm{\alpha}_1, \bm{\alpha}_2, \bm{\alpha}_3</span> 是齐次线性方程组 <span class="tex-math">\bm{A}\bm{x} = \bm{0}</span> 的基础解系，则 <span class="tex-math tex-display">\bm{\alpha}_1 + 2\bm{\alpha}_2 + \bm{\alpha}_3,\;
    2\bm{\alpha}_1 + \bm{\alpha}_2 + 2\bm{\alpha}_3,\;
    \bm{\alpha}_1 + \bm{\alpha}_2 + \bm{\alpha}_3</span> 也是齐次线性方程组 <span class="tex-math">\bm{A}\bm{x} = \bm{0}</span> 的基础解系.</p>
</dd>
</dl>
</div>

## 三、（12 分）

<div class="exam-body" v-pre>
<p>当 <span class="tex-math">a</span> 为何值时，如下的线性方程组有解？当有解时，求出它的所有解. <span class="tex-math tex-display">\begin{cases}
    a x_1 + x_2 + x_3 + x_4 = 1, \\
    x_1 + a x_2 + x_3 + x_4 = a, \\
    x_1 + x_2 + a x_3 + x_4 = a^2, \\
    x_1 + x_2 + x_3 + a x_4 = a^3.
  \end{cases}</span></p>
</div>

## 四、（8 分）

<div class="exam-body" v-pre>
<p>计算 <span class="tex-math">4</span> 阶行列式 <span class="tex-math tex-display">\begin{vmatrix}
    1 &amp; -1 &amp; 1 &amp; x - 1 \\
    1 &amp; -1 &amp; x + 1 &amp; -1 \\
    1 &amp; x - 1 &amp; 1 &amp; -1 \\
    x + 1 &amp; -1 &amp; 1 &amp; -1
  \end{vmatrix}.</span></p>
</div>

## 五、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\bm{A} = \begin{pmatrix}
  2 &amp; 2 &amp; 2 &amp; 2 \\
  0 &amp; 1 &amp; 1 &amp; 1 \\
  0 &amp; 0 &amp; 1 &amp; 1 \\
  0 &amp; 0 &amp; 0 &amp; 1
\end{pmatrix}</span>，求它的伴随矩阵 <span class="tex-math">\bm{A}^*</span>.</p>
</div>

## 六、（12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n \ge 2</span> 为正整数，<span class="tex-math">\mathbb{R}_{n-1}[x]</span> 表示次数小于 <span class="tex-math">n</span> 的所有实系数多项式构成的线性空间. 对于正整数 <span class="tex-math">k</span>，用 <span class="tex-math">V_k</span> 表示 <span class="tex-math">\mathbb{R}_{n-1}[x]</span> 中满足 <span class="tex-math">\int_0^k f(x)\,\mathrm{d}x = 0</span> 的多项式的集合.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">V_k</span> 是 <span class="tex-math">\mathbb{R}_{n-1}[x]</span> 的线性子空间.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对于 <span class="tex-math">j = 1, \dots, n - 1</span>，设 <span class="tex-math">f_j(x) = 1 - \dfrac{j+1}{k^j} x^j</span>. 证明：<span class="tex-math">f_1, \dots, f_{n-1}</span> 是 <span class="tex-math">V_k</span> 的一组基.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设多项式 <span class="tex-math">f(x)</span> 满足 <span class="tex-math">f(x) \in \bigcap_{k=1}^n V_k</span>. 证明：<span class="tex-math">f(x) = 0</span>.</p>
</dd>
</dl>
</div>

## 七、（8 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设矩阵 <span class="tex-math">\bm{A}, \bm{B}, \bm{C}</span> 依次为 <span class="tex-math">m \times n, n \times s, s \times t</span> 矩阵. 证明下列关于矩阵的秩的不等式： <span class="tex-math tex-display">r(\bm{A}\bm{B}\bm{C}) \ge r(\bm{A}\bm{B}) + r(\bm{B}\bm{C}) - r(\bm{B}).</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\bm{A}</span> 是 <span class="tex-math">n</span> 阶方阵. 证明： <span class="tex-math tex-display">r(\bm{A}^n) = r(\bm{A}^{n+1}) = r(\bm{A}^{n+2}) = \cdots.</span></p>
</dd>
</dl>
</div>
