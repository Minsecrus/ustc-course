---
title: "2021 年春季学期线性代数 A1 期中试卷"
---

# 2021 年春季学期线性代数 A1 期中试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-a1/2021-spring-midterm-answers) / [试题+答案](/math/linear-algebra-a1/2021-spring-midterm-with-answers) · [下载 PDF（51 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a1/pdf/2021-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a1/latex/2021-spring-midterm/2021-spring-midterm.tex)

</div>

## 一、填空题（每空 4 分，共 32 分）

<div class="exam-body" v-pre>
<p>结果须化简．</p>
<p>实方阵 <span class="tex-math">A = \begin{pmatrix} -1 &amp; 0 &amp; 1 \\ -1 &amp; -1 &amp; 2 \\ -1 &amp; -2 &amp; 3 \end{pmatrix}</span>，则 <span class="tex-math">\operatorname{tr}(A^T A) = \underline{\;\cnum{1}\;}</span>，伴随方阵 <span class="tex-math">A^* = \underline{\;\cnum{2}\;}</span>，<span class="tex-math">\operatorname{rank}(A) = \underline{\;\cnum{3}\;}</span>．</p>
<p>实方阵 <span class="tex-math">B = \begin{pmatrix} O &amp; -I_3 &amp; O \\ O &amp; O &amp; -I_3 \\ -I_3 &amp; O &amp; O \end{pmatrix}</span>，则 <span class="tex-math">\det(B) = \underline{\;\cnum{4}\;}</span>，<span class="tex-math">B^{-1} = \underline{\;\cnum{5}\;}</span>，<span class="tex-math">\displaystyle\sum_{k=0}^{2021} B^k = \underline{\;\cnum{6}\;}</span>．</p>
<p>多项式方阵 <span class="tex-math">\begin{pmatrix} 1 &amp; x &amp; x^2 \\ 1 &amp; x^2 &amp; x^4 \\ 1 &amp; x^3 &amp; x^6 \end{pmatrix}</span> 的 <span class="tex-math">2</span> 阶行列式因子 <span class="tex-math">D_2 = \underline{\;\cnum{7}\;}</span>，第 <span class="tex-math">3</span> 个不变因子 <span class="tex-math">d_3 = \underline{\;\cnum{8}\;}</span>．</p>
</div>

## 二、简答题（每小题 6 分，共 30 分）

<div class="exam-body" v-pre>
<p>判断叙述是否正确，并简要说明理由．</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>若 <span class="tex-math">3</span> 阶实方阵 <span class="tex-math">A</span> 满足 <span class="tex-math">A^2 = O</span>，则 <span class="tex-math">A = O</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>存在 <span class="tex-math">3</span> 阶实方阵 <span class="tex-math">A</span> 满足 <span class="tex-math">A^2 = \begin{pmatrix} 0 &amp; -1 &amp; 0 \\ 0 &amp; 0 &amp; -1 \\ 1 &amp; 0 &amp; 0 \end{pmatrix}</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对于任意 <span class="tex-math">3</span> 阶实方阵 <span class="tex-math">A, B</span>，<span class="tex-math">\det(A^2 - B^2) = \det(A + B)\det(A - B)</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>对于任意 <span class="tex-math">3</span> 阶实方阵 <span class="tex-math">A, B</span>，矩阵方程 <span class="tex-math">AX = B</span> 有解当且仅当 <span class="tex-math">XA = B</span> 有解．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>若 <span class="tex-math">A \in \mathbb{F}^{m\times n}</span> 和 <span class="tex-math">B \in \mathbb{F}^{n\times k}</span> 都是行满秩的，则 <span class="tex-math">AB</span> 一定是行满秩的．</p>
</dd>
</dl>
</div>

## 三、解答题（共 38 分）

<div class="exam-body" v-pre>
<p>需给出详细解答或证明过程．</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 阶实方阵 <span class="tex-math">A = (a_{ij})</span>，其中 <span class="tex-math">a_{ij} = \begin{cases} i, &amp; i = j; \\ 1, &amp; i \neq j. \end{cases}</span> 求 <span class="tex-math">\det(A)</span> 和 <span class="tex-math">A^{-1}</span>．（14分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 阶实方阵 <span class="tex-math">A</span> 满足 <span class="tex-math">A^2 = I</span>．证明：存在可逆实方阵 <span class="tex-math">P</span> 使得 <span class="tex-math tex-display">A = P\begin{pmatrix} I_r &amp; \\ &amp; -I_{n-r} \end{pmatrix}P^{-1},\qquad r = \operatorname{rank}(A + I).</span>（12分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">m \times n</span> 实矩阵 <span class="tex-math">A, B</span> 满足线性方程组 <span class="tex-math">A\mathbf{x} = \mathbf{0}</span> 与 <span class="tex-math">B\mathbf{x} = \mathbf{0}</span> 同解．证明：存在可逆实方阵 <span class="tex-math">P</span> 使得 <span class="tex-math">B = PA</span>．（12分）</p>
</dd>
</dl>
</div>
