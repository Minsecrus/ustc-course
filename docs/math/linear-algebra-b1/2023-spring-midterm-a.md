---
title: "2023 年春季学期线性代数 B1 期中试卷（A 卷）"
---

# 2023 年春季学期线性代数 B1 期中试卷（A 卷）

<div class="exam-links">

[下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2023-spring-midterm-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2023-spring-midterm-a/2023-spring-midterm-a.tex)

</div>

## 一、【30 分】填空题。

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>排列 <span class="tex-math">(3,6,5,4,1,2)</span> 的逆序数是 <span class="blank"></span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>齐次方程组 <span class="tex-math tex-display">\left\{
    \begin{alignedat}{5}
      x_1 &amp;{}+{}&amp;  x_2 &amp;{}+{}&amp;  x_3 &amp;{}+{}&amp;  x_4 &amp;{}+{}&amp;  x_5 &amp;= 0 \\
      x_1 &amp;{}+{}&amp; 2x_2 &amp;{}+{}&amp; 3x_3 &amp;{}-{}&amp; 2x_4 &amp;{}+{}&amp; 2x_5 &amp;= 0 \\
      x_1 &amp;     &amp;      &amp;{}-{}&amp;  x_3 &amp;{}+{}&amp; 4x_4 &amp;     &amp;      &amp;= 0
    \end{alignedat}
    \right.</span> 的解空间的维数是 <span class="blank"></span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>方程 <span class="tex-math">\begin{pmatrix} 3 &amp; 5 \\ 1 &amp; 2 \end{pmatrix} \bm{X} = \begin{pmatrix} 4 &amp; -1 &amp; 2 \\ 3 &amp; 0 &amp; -1 \end{pmatrix}</span> 的解 <span class="tex-math">\bm{X} =</span> <span class="blank"></span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">\bm{A} = \begin{pmatrix} 1 &amp; 2 &amp; 3 \\ 4 &amp; 5 &amp; 6 \\ 7 &amp; 8 &amp; 9 \end{pmatrix}</span>，而 <span class="tex-math">\bm{A}^*</span> 是它的伴随矩阵，那么 <span class="tex-math">\operatorname{rank}(\bm{A}) =</span> <span class="blank"></span>，<span class="tex-math">\operatorname{rank}(\bm{A}^*) =</span> <span class="blank"></span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>如果 <span class="tex-math">\bm{A} = \begin{pmatrix} \bm{A}_1 &amp; \bm{A}_2 \\ \bm{O} &amp; \bm{A}_3 \end{pmatrix}</span>，其中 <span class="tex-math">\bm{A}_1</span> 与 <span class="tex-math">\bm{A}_3</span> 都是可逆矩阵，那么 <span class="tex-math">\bm{A}^{-1} =</span> <span class="blank"></span>。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>矩阵 <span class="tex-math">\bm{A} = \begin{pmatrix} 1 &amp; -1 &amp; 3 &amp; 2 \\ -2 &amp; 3 &amp; -11 &amp; 5 \\ 4 &amp; -5 &amp; 17 &amp; 3 \end{pmatrix}</span> 的相抵标准形是 <span class="blank"></span>。</p>
</dd>
</dl>
</div>

## 二、【20 分】判断下面的说法是否正确，并简要说明理由或者举出反例。

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>在 <span class="tex-math">\mathbb{R}^3</span> 中，任何 <span class="tex-math">4</span> 个向量都线性相关。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>如果向量组 <span class="tex-math">\bm{\alpha}_1, \bm{\alpha}_2, \dots, \bm{\alpha}_s</span>（<span class="tex-math">s \ge 2</span>）线性相关，那么其中的每个向量都可以由其余的向量线性表示。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">\bm{A}</span> 是一个秩为 <span class="tex-math">4</span> 的矩阵，那么一定存在秩为 <span class="tex-math">2</span> 的矩阵 <span class="tex-math">\bm{B}</span> 和 <span class="tex-math">\bm{C}</span> 使得 <span class="tex-math">\bm{A} = \bm{B} + \bm{C}</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">\bm{A}, \bm{B}</span> 为二阶方阵，且 <span class="tex-math">\bm{AB} = \bm{B} - \bm{I}</span>，那么 <span class="tex-math">\bm{AB} = \bm{BA}</span>。</p>
</dd>
</dl>
</div>

## 三、【12 分】

<div class="exam-body" v-pre>
<p>当 <span class="tex-math">a</span> 为何值时，如下的线性方程组有解？当有解时，求出它的所有解。 <span class="tex-math tex-display">\left\{
  \begin{alignedat}{3}
     x_1 &amp;{}-{}&amp;  4x_2 &amp;{}+{}&amp; 2x_3 &amp;= -1 \\
    -x_1 &amp;{}+{}&amp; 11x_2 &amp;{}-{}&amp;  x_3 &amp;=  3 \\
    3x_1 &amp;{}-{}&amp;  5x_2 &amp;{}+{}&amp; 7x_3 &amp;=  a.
  \end{alignedat}
  \right.</span></p>
</div>

## 四、【8 分】

<div class="exam-body" v-pre>
<p>计算 <span class="tex-math">4</span> 阶行列式 <span class="tex-math tex-display">\begin{vmatrix}
    a_1 - b &amp; a_2 &amp; a_3 &amp; a_4 \\
    a_1 &amp; a_2 - b &amp; a_3 &amp; a_4 \\
    a_1 &amp; a_2 &amp; a_3 - b &amp; a_4 \\
    a_1 &amp; a_2 &amp; a_3 &amp; a_4 - b
  \end{vmatrix}.</span></p>
</div>

## 五、【10 分】

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\bm{A} = \begin{pmatrix} a &amp; a+1 &amp; a+2 \\ a+2 &amp; a &amp; a+1 \\ a+1 &amp; a+2 &amp; a \end{pmatrix}</span> 为 <span class="tex-math">3</span> 阶方阵，其中 <span class="tex-math">a \neq -1</span>。求 <span class="tex-math">\bm{A}^{-1}</span>。</p>
</div>

## 六、【12 分】

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n \ge 2</span> 为正整数，而 <span class="tex-math">a_1, \dots, a_n</span> 为复数域 <span class="tex-math">\mathbb{C}</span> 内的 <span class="tex-math">n</span> 个互异的数。用 <span class="tex-math">V</span> 表示次数小于 <span class="tex-math">n</span> 的全体复系数多项式构成的 <span class="tex-math">\mathbb{C}</span> 上的线性空间。对于 <span class="tex-math">j = 1, \dots, n</span>，令 <span class="tex-math tex-display">f_j(x) = (x - a_1) \cdots (x - a_{j-1})(x - a_{j+1}) \cdots (x - a_n).</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">f_1, \dots, f_n</span> 构成 <span class="tex-math">V</span> 的一组基。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对于 <span class="tex-math">j = 1, \dots, n</span>，设 <span class="tex-math">a_j = \mathrm{e}^{\mathrm{i}2\pi j/n} = \cos(2\pi j/n) + \mathrm{i}\sin(2\pi j/n)</span>，即 <span class="tex-math">a_1, \dots, a_n</span> 为全体 <span class="tex-math">n</span> 次单位根。求从基 <span class="tex-math">1, x, \dots, x^{n-1}</span> 到 <span class="tex-math">f_1, \dots, f_n</span> 的过渡矩阵。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>在 (2) 的条件下，求多项式 <span class="tex-math">1 + x + \cdots + x^{n-1}</span> 在 <span class="tex-math">f_1, \dots, f_n</span> 下的坐标。</p>
</dd>
</dl>
</div>

## 七、【8 分】

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">\bm{C} \in F^{m \times n}</span> 是一个行满秩的矩阵，证明一定存在矩阵 <span class="tex-math">\bm{D} \in F^{n \times m}</span> 使得 <span class="tex-math">\bm{C}\bm{D} = I_m</span> 为单位阵。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">\operatorname{rank}(\bm{A}\bm{B}) = \operatorname{rank}(\bm{A})</span>，证明存在 <span class="tex-math">\bm{X}</span> 使得 <span class="tex-math">\bm{A}\bm{B}\bm{X} = \bm{A}</span>。（提示：利用 <span class="tex-math">\bm{A}</span> 的相抵标准形）</p>
</dd>
</dl>
</div>
