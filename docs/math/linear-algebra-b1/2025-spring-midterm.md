---
title: "2025 年春季学期线性代数 B1 期中试卷"
---

# 2025 年春季学期线性代数 B1 期中试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-b1/2025-spring-midterm-answers) / [试题+答案](/math/linear-algebra-b1/2025-spring-midterm-with-answers) · [下载 PDF（60 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2025-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2025-spring-midterm/2025-spring-midterm.tex)

</div>

## 一、【每小题 5 分，共 30 分】填空题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\begin{pmatrix} 2 &amp; 1 &amp; -1 \\ -4 &amp; -2 &amp; 2 \\ 2 &amp; 1 &amp; -1 \end{pmatrix}^{100} = \underline{\hspace{3.2cm}}</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha, \beta, \gamma</span> 为 <span class="tex-math">3</span> 维列向量．记矩阵 <span class="tex-math">A = \begin{pmatrix} \alpha &amp; \beta &amp; \gamma \end{pmatrix}</span>，<span class="tex-math">B = \begin{pmatrix} 3\alpha - \beta &amp; -\alpha + 2\beta - \gamma &amp; \beta + 2\gamma \end{pmatrix}</span>．若 <span class="tex-math">|A| = 3</span>，则 <span class="tex-math">|B| = \underline{\hspace{2.5cm}}</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知 <span class="tex-math">B, C</span> 是 <span class="tex-math">n</span> 阶可逆方阵，则 <span class="tex-math">\begin{pmatrix} A &amp; B \\ C &amp; O \end{pmatrix}^{-1} = \underline{\hspace{3.5cm}}</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">V</span> 是任一线性空间．向量 <span class="tex-math">\xi</span> 在 <span class="tex-math">V</span> 的一组基 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 下的坐标为 <span class="tex-math">\begin{pmatrix} 2 &amp; -1 &amp; 3 \end{pmatrix}^{\mathrm{T}}</span>，则 <span class="tex-math">\xi</span> 在 <span class="tex-math">V</span> 的另一组基 <span class="tex-math">\alpha_1 + \alpha_2, \alpha_2 + \alpha_3, 2\alpha_1</span> 下的坐标为 <span class="tex-math">\underline{\hspace{3cm}}</span>．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>将向量 <span class="tex-math">\beta = \begin{pmatrix} 8 \\ 1 \\ 23 \end{pmatrix}</span> 表示成 <span class="tex-math">\alpha_1 = \begin{pmatrix} 1 \\ -2 \\ 4 \end{pmatrix}</span>，<span class="tex-math">\alpha_2 = \begin{pmatrix} -1 \\ 3 \\ -5 \end{pmatrix}</span>，<span class="tex-math">\alpha_3 = \begin{pmatrix} 2 \\ 5 \\ 3 \end{pmatrix}</span> 的线性组合：<br />
<span class="tex-math">\underline{\hspace{5.5cm}}</span>．</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}_4[x]</span> 为实数域上次数不超过 <span class="tex-math">4</span> 的多项式全体，按照多项式的加法和数乘运算构成的线性空间．则集合 <span class="tex-math">V = \{f(x) \in \mathbb{R}_4[x] \mid f(i) = 0,\; (i = 1, 2, 3)\}</span> 构成 <span class="tex-math">\mathbb{R}_4[x]</span> 的子空间．写出 <span class="tex-math">V</span> 的一组基 <span class="tex-math">\underline{\hspace{5.5cm}}</span>．</p>
</dd>
</dl>
</div>

## 二、【每小题 5 分（判断正误 2 分，理由 3 分），共 20 分】判断题

<div class="exam-body" v-pre>
<p>判断下列命题是否正确，并简要说明理由或举出反例．</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对任意 <span class="tex-math">m \times n</span> 矩阵 <span class="tex-math">A</span>，总存在 <span class="tex-math">n \times m</span> 矩阵 <span class="tex-math">B</span>，满足 <span class="tex-math">ABA = A</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>考虑两个 <span class="tex-math">m \times n</span> 矩阵 <span class="tex-math">A</span> 和 <span class="tex-math">B</span>．若 <span class="tex-math">A</span> 的列向量组 <span class="tex-math">\alpha_1, \alpha_2, \cdots, \alpha_n</span> 与 <span class="tex-math">B</span> 的列向量组 <span class="tex-math">\beta_1, \beta_2, \cdots, \beta_n</span> 等价，则 <span class="tex-math">\operatorname{rank}(A) = \operatorname{rank}\begin{pmatrix} A \\ B \end{pmatrix} = \operatorname{rank}(B)</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知向量组 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 线性无关，则向量组 <span class="tex-math">2\alpha_1 - \alpha_2 + 8\alpha_3</span>，<span class="tex-math">-\alpha_1 + 5\alpha_2 + 5\alpha_3</span>，<span class="tex-math">3\alpha_1 - 4\alpha_2 + 7\alpha_3</span> 也线性无关．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>已知 <span class="tex-math">A</span> 为 <span class="tex-math">4</span> 阶非零实矩阵，满足 <span class="tex-math">A^* = A^{\mathrm{T}}</span>，则 <span class="tex-math">|A| = 1</span>．</p>
</dd>
</dl>
</div>

## 三、【7+6=13 分】

<div class="exam-body" v-pre>
<p>考虑线性方程组 <span class="tex-math tex-display">\left\{
\begin{alignedat}{4}
x_1  &amp;+{}&amp; 2x_2 &amp;+{}&amp; 5x_3 &amp;= 3 \\
x_1  &amp;+{}&amp; ax_2 &amp;-{}&amp; 2x_3 &amp;= 2 \\
2x_1 &amp;+{}&amp; 5x_2 &amp;+{}&amp; ax_3 &amp;= 5
\end{alignedat}
\right..</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>问 <span class="tex-math">a</span> 为何值时，该方程组无解？有唯一解？有无穷多解？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>在有解的情况下，给出方程组的通解．</p>
</dd>
</dl>
</div>

## 四、【12 分】

<div class="exam-body" v-pre>
<p>计算行列式 <span class="tex-math tex-display">\begin{vmatrix}
1 + x_1 &amp; 1 + x_1^2 &amp; 1 + x_1^3 &amp; 1 + x_1^4 \\
1 + x_2 &amp; 1 + x_2^2 &amp; 1 + x_2^3 &amp; 1 + x_2^4 \\
1 + x_3 &amp; 1 + x_3^2 &amp; 1 + x_3^3 &amp; 1 + x_3^4 \\
1 + x_4 &amp; 1 + x_4^2 &amp; 1 + x_4^3 &amp; 1 + x_4^4
\end{vmatrix}.</span></p>
</div>

## 五、【6+3+8=17 分】

<div class="exam-body" v-pre>
<p>考虑矩阵 <span class="tex-math tex-display">A = \begin{pmatrix}
1 &amp; 2 &amp; 3 &amp; 5 \\
2 &amp; 1 &amp; 0 &amp; 7 \\
-1 &amp; 0 &amp; 1 &amp; -3 \\
3 &amp; 2 &amp; 1 &amp; 11
\end{pmatrix}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\operatorname{rank}(A)</span>．写出 <span class="tex-math">A</span> 的列向量组的一个极大线性无关组．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>记 <span class="tex-math">V = \{X \in \mathbb{R}^{4 \times 4} \mid AX = O\}</span>．证明 <span class="tex-math">V</span> 是 <span class="tex-math">\mathbb{R}^{4 \times 4}</span> 的一个子空间．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">\dim V</span>．写出 <span class="tex-math">V</span> 的一组基．</p>
</dd>
</dl>
</div>

## 六、【4+4=8 分】

<div class="exam-body" v-pre>
<p>考虑 <span class="tex-math">n</span> 阶实方阵 <span class="tex-math">A = (a_{ij})_{n \times n}</span>，其中 <span class="tex-math">n \geqslant 2</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：若对每个 <span class="tex-math">1 \leqslant i \leqslant n</span> 都有 <span class="tex-math tex-display">2|a_{ii}| &gt; \sum_{j=1}^{n} |a_{ij}|,</span> 则 <span class="tex-math">\det(A) \neq 0</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：若对每个 <span class="tex-math">1 \leqslant i \leqslant n</span> 都有 <span class="tex-math tex-display">2a_{ii} &gt; \sum_{j=1}^{n} |a_{ij}|,</span> 则 <span class="tex-math">\det(A) &gt; 0</span>．</p>
</dd>
</dl>
</div>
