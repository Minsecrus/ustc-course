---
title: "2017 年春季学期线性代数 B1 期中试卷"
---

# 2017 年春季学期线性代数 B1 期中试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-b1/2017-spring-midterm-answers) / [试题+答案](/math/linear-algebra-b1/2017-spring-midterm-with-answers) · [下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2017-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2017-spring-midterm/2017-spring-midterm.tex)

</div>

## 一、填空题（每小题 4 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha_1 = (1, 3, 2)^T,\, \alpha_2 = (4, 4, 0)^T,\, \alpha_3 = (2, 5, 3)^T,\, \alpha_4 = (-1, 2, 3)^T</span>，则 <span class="tex-math">\operatorname{rank}(\alpha_1, \alpha_2, \alpha_3, \alpha_4) = \underline{\hspace{2cm}}</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 2 &amp; 1 \\ -1 &amp; -2 &amp; -1 \\ 2 &amp; 4 &amp; 2 \end{pmatrix}</span>，则 <span class="tex-math">A^{10} = \underline{\hspace{2cm}}</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶方阵，<span class="tex-math">\det(A) = 5</span>，<span class="tex-math">A^*</span> 为 <span class="tex-math">A</span> 的伴随方阵，则 <span class="tex-math">\det(A^*) = \underline{\hspace{2cm}}</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 5 &amp; 2 &amp; -1 \\ 0 &amp; 3 &amp; 1 &amp; -4 \\ 0 &amp; 0 &amp; -1 &amp; 2 \\ 1 &amp; 5 &amp; 2 &amp; 3 \end{pmatrix}</span>，<span class="tex-math">A_{ij}</span> 为代数余子式，则 <span class="tex-math">A_{14} - 3A_{24} + 2A_{34} - A_{44} = \underline{\hspace{2cm}}</span>．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>若向量 <span class="tex-math">\beta = (3, 9, 6)^T</span> 不能由向量组 <span class="tex-math">\alpha_1 = (1, 1, 2)^T,\, \alpha_2 = (1, 2, -1)^T,\, \alpha_3 = (1, -\lambda, 3)^T</span> 线性表示，则 <span class="tex-math">\lambda = \underline{\hspace{2cm}}</span>．</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设分块矩阵 <span class="tex-math">A = \begin{pmatrix} O &amp; B \\ C &amp; O \end{pmatrix}</span>，其中 <span class="tex-math">B, C</span> 为 <span class="tex-math">n</span> 阶可逆方阵，<span class="tex-math">O</span> 为零矩阵，则 <span class="tex-math">(A^T)^{-1} = \underline{\hspace{3cm}}</span>．</p>
</dd>
</dl>
</div>

## 二、判断题（判断下列命题是否正确，并简要说明理由．每小题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 2 &amp; 3 &amp; -1 \\ 1 &amp; 5 &amp; -2 \\ 5 &amp; 11 &amp; -4 \end{pmatrix},\, B = \begin{pmatrix} 1 &amp; 0 &amp; -2 \\ 5 &amp; 0 &amp; 4 \\ 3 &amp; 0 &amp; 2 \end{pmatrix}</span>，则 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 不相抵．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设数组空间 <span class="tex-math">F^n</span> 中的向量组 <span class="tex-math">\alpha_1, \alpha_2, \cdots, \alpha_m</span> 线性相关，<span class="tex-math">A \in F^{m \times l}</span>，<span class="tex-math">(\beta_1, \beta_2, \cdots, \beta_l) = (\alpha_1, \alpha_2, \cdots, \alpha_m) A</span>，则向量组 <span class="tex-math">\beta_1, \beta_2, \cdots, \beta_l</span> 也线性相关．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">A, B</span> 为 <span class="tex-math">n</span> 阶实方阵，则 <span class="tex-math">\operatorname{rank}(AB) = \operatorname{rank}(BA)</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设向量组 <span class="tex-math">\alpha_1, \alpha_2, \cdots, \alpha_s</span> 的秩为 <span class="tex-math">r</span>，且任何向量 <span class="tex-math">\alpha_i\,(1 \le i \le s)</span> 均可以被 <span class="tex-math">\alpha_1, \alpha_2, \cdots, \alpha_r</span> 线性表示，则 <span class="tex-math">\alpha_1, \alpha_2, \cdots, \alpha_r</span> 是 <span class="tex-math">\alpha_1, \alpha_2, \cdots, \alpha_s</span> 的一个极大线性无关组．</p>
</dd>
</dl>
</div>

## 三、（本题 12 分）

<div class="exam-body" v-pre>
<p>当 <span class="tex-math">a</span> 取何值时，下列线性方程组 <span class="tex-math tex-display">\begin{cases}
x_1 + 2x_2 - 3x_3 + 4x_4 = 2, \\
3x_1 + 8x_2 - x_3 - 2x_4 = 0, \\
2x_1 + 5x_2 - 2x_3 + x_4 = a,
\end{cases}</span> 有解，并求出它的通解．</p>
</div>

## 四、（本题 16 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n</span> 阶方阵 <span class="tex-math tex-display">A = \begin{pmatrix}
1 &amp; 1 &amp; 1 &amp; \cdots &amp; 1 \\
-1 &amp; 1 &amp; 1 &amp; \cdots &amp; 1 \\
\vdots &amp; \vdots &amp; \ddots &amp; \vdots &amp; \vdots \\
-1 &amp; -1 &amp; \cdots &amp; 1 &amp; 1 \\
-1 &amp; -1 &amp; \cdots &amp; -1 &amp; 1
\end{pmatrix},</span> 求 <span class="tex-math">\det(A)</span> 及 <span class="tex-math">A^{-1}</span>．</p>
</div>

## 五、（本题 16 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\mathbb{P}_3[x]</span> 为实数域 <span class="tex-math">\mathbb{R}</span> 上次数不超过 <span class="tex-math">3</span> 的多项式全体，按多项式的加法和数乘运算构成线性空间．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">S = \{1,\, x + 1,\, (x + 1)^2,\, (x + 1)^3\}</span> 构成 <span class="tex-math">\mathbb{P}_3[x]</span> 的一组基．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求基 <span class="tex-math">S</span> 到自然基 <span class="tex-math">\{1,\, x,\, x^2,\, x^3\}</span> 的过渡矩阵．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求多项式 <span class="tex-math">5 + 7x - x^2 + 13x^3</span> 在基 <span class="tex-math">S</span> 下的坐标．</p>
</dd>
</dl>
</div>

## 六、（本题 12 分）

<div class="exam-body" v-pre>
<p>设方阵 <span class="tex-math">A = (a_{ij})_{n \times n},\, c = \operatorname{tr}(A) = \sum_{i=1}^n a_{ii}</span>，已知 <span class="tex-math">\operatorname{rank}(A) = 1</span>，</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">A^2 = cA</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算 <span class="tex-math">\det(I + A)</span>，其中 <span class="tex-math">I</span> 为 <span class="tex-math">n</span> 阶单位方阵．</p>
</dd>
</dl>
</div>
