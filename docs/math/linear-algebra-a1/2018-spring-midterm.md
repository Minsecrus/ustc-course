---
title: "2018 年春季学期线性代数 A1 期中试卷"
---

# 2018 年春季学期线性代数 A1 期中试卷

<div class="exam-links">

[下载 PDF（49 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a1/pdf/2018-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a1/latex/2018-spring-midterm/2018-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<h2 class="unnumbered" id="填空题5-分-times-6-空-30-分">1. 填空题（5 分 <span class="tex-math">\times</span> 6 空 = 30 分）</h2>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 2 \\ 0 &amp; 3 \end{pmatrix}</span>，则 <span class="tex-math">\operatorname{tr}(A^T A) = \underline{\hspace{2cm}}</span>，<span class="tex-math">A^{2018} = \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 0 &amp; 0 &amp; 1 \\ 0 &amp; 1 &amp; 2 \\ 1 &amp; 2 &amp; 3 \end{pmatrix}</span>，则 <span class="tex-math">\det A = \underline{\hspace{2cm}}</span>，<span class="tex-math">A^{-1} = \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 &amp; 1 \\ 1 &amp; 2 &amp; 3 \\ 2 &amp; 3 &amp; 4 \end{pmatrix}</span>，则 <span class="tex-math">\operatorname{rank}A = \underline{\hspace{2cm}}</span>，<span class="tex-math">A^* = \underline{\hspace{2cm}}</span>.</p>
</dd>
</dl>
<h2 class="unnumbered" id="简答题6-分-times-5-30-分回答问题并简要说明理由">2. 简答题（6 分 <span class="tex-math">\times</span> 5 = 30 分），回答问题并简要说明理由</h2>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">A, B \in \mathbb{C}^{m \times n}</span><span class="exam-errata">（勘误：使 <span class="tex-math">AB, BA</span> 均有意义应为 <span class="tex-math">B \in \mathbb{C}^{n \times m}</span> 或 <span class="tex-math">m = n</span>）</span>，若 <span class="tex-math">AB = 0</span>，则 <span class="tex-math">BA = 0</span>？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对于任意 <span class="tex-math">A \in \mathbb{C}^{m \times n}</span>，<span class="tex-math">\det(AA^T) = \det(A^T A)</span>？</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>对于任意 <span class="tex-math">A \in \mathbb{C}^{n \times n}</span>，<span class="tex-math">\operatorname{rank}(AA^T) = \operatorname{rank}(A^T A)</span>？</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">A \in \mathbb{C}^{n \times n}</span>，若 <span class="tex-math">A^*</span> 是对称方阵且 <span class="tex-math">A^* \neq 0</span>，则 <span class="tex-math">A</span> 是对称方阵？</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">A \in \mathbb{C}^{m \times n}, \bm{b} \in \mathbb{C}^{n \times 1}</span><span class="exam-errata">（勘误：<span class="tex-math">\bm{b}</span> 应属于 <span class="tex-math">\mathbb{C}^{m \times 1}</span>）</span>，若线性方程组 <span class="tex-math">A\bm{x} = \bm{b}</span> 有唯一解，则 <span class="tex-math">A</span> 可逆？</p>
</dd>
</dl>
</div>

## 3. 解答题，需给出详细解答过程

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（15 分）对参数 <span class="tex-math">a</span> 讨论求解实数域上的线性方程组 <span class="tex-math tex-display">\begin{cases}
ax_1 + x_2 + x_3 = 1 \\
x_1 + ax_2 + x_3 = 1 \\
x_1 + x_2 + ax_3 = 1
\end{cases}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（15 分）<span class="tex-math">n</span> 阶实数方阵 <span class="tex-math tex-display">A = \begin{pmatrix}
1 &amp; 1 &amp; &amp; \\
&amp; 1 &amp; \ddots &amp; \\
&amp; &amp; \ddots &amp; 1 \\
a &amp; &amp; &amp; 1
\end{pmatrix}</span> （空白处元素都是 <span class="tex-math">0</span>）何时可逆？并求 <span class="tex-math">A^{-1}</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">A, B</span> 都是实数方阵. 证明： <span class="tex-math tex-display">\operatorname{rank}\begin{pmatrix} A &amp; B \\ B &amp; A \end{pmatrix} = \operatorname{rank}(A + B) + \operatorname{rank}(A - B).</span></p>
</dd>
</dl>
</div>
