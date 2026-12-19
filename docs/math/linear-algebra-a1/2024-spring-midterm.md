---
title: "2024 年春季学期线性代数 A1 期中试卷"
---

# 2024 年春季学期线性代数 A1 期中试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-a1/2024-spring-midterm-answers) / [试题+答案](/math/linear-algebra-a1/2024-spring-midterm-with-answers) · [下载 PDF（50 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a1/pdf/2024-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a1/latex/2024-spring-midterm/2024-spring-midterm.tex)

</div>

## 一、填空题（每个空格 5 分，共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设矩阵 <span class="tex-math tex-display">A = \begin{pmatrix}
1 &amp; 2 &amp; 1 &amp; 0 \\
0 &amp; 1 &amp; 0 &amp; 1 \\
0 &amp; 0 &amp; 1 &amp; 2 \\
0 &amp; 0 &amp; 0 &amp; 1
\end{pmatrix}.</span> 结果需化简，则 <span class="tex-math">A^{-1} = \underline{\hspace{2.5cm}}</span>，<span class="tex-math">A^n = \underline{\hspace{2.5cm}}</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>矩阵 <span class="tex-math tex-display">A = \begin{pmatrix}
0 &amp; 1 &amp; 1 &amp; 1 \\
-1 &amp; 0 &amp; -1 &amp; 1 \\
-1 &amp; 1 &amp; 0 &amp; -1 \\
-1 &amp; -1 &amp; 1 &amp; 0
\end{pmatrix}</span> 的伴随矩阵 <span class="tex-math">A^* = \underline{\hspace{2cm}}</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 2 &amp; 3 &amp; 4 \\ 4 &amp; 3 &amp; 2 &amp; 1 \end{pmatrix}</span>．则 <span class="tex-math">\det(A^T A) = \underline{\hspace{2cm}}</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>三维空间中三个不同平面 <span class="tex-math">\pi_i : a_i x + b_i y + c_i z = d_i</span>，<span class="tex-math">i = 1, 2, 3</span> 相交于一条直线的充要条件是 <span class="blank"></span>．</p>
</dd>
</dl>
</div>

## 二、判断题（判断下列命题是否正确，并简要说明理由。每小题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>存在 <span class="tex-math">n = 2024</span> 阶实方阵 <span class="tex-math">A</span>，使得 <span class="tex-math">A^2 = -I_n</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">A, B, C</span> 为矩阵．则由 <span class="tex-math">AB = AC</span> 可以推出 <span class="tex-math">B = C</span> 当且仅当 <span class="tex-math">A</span> 为列满秩．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">A</span> 为 <span class="tex-math">m \times n</span> 阶矩阵．则线性方程组 <span class="tex-math">A\mathbf{x} = \mathbf{0}</span> 有非零解当且仅当线性方程组 <span class="tex-math">A^T\mathbf{y} = \mathbf{0}</span> 有非零解．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>对于任意矩阵 <span class="tex-math">A</span> 和正整数 <span class="tex-math">k \leqslant \operatorname{rank}(A)</span>，<span class="tex-math">A</span> 都存在 <span class="tex-math">k</span> 阶可逆子矩阵．</p>
</dd>
</dl>
</div>

## 三、（本题 10 分）

<div class="exam-body" v-pre>
<p>求所有 <span class="tex-math">2</span> 阶复方阵 <span class="tex-math">A</span>，满足 <span class="tex-math">\overline{A}^T A = A \overline{A}^T</span>．</p>
</div>

## 四、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n</span>（<span class="tex-math">n \geqslant 4</span>）阶方阵 <span class="tex-math tex-display">A = \begin{pmatrix}
1 &amp; &amp; &amp; 1 \\
1 &amp; \ddots &amp; &amp; \vdots \\
 &amp; \ddots &amp; 1 &amp; 1 \\
 &amp; &amp; 1 &amp; 1
\end{pmatrix}.</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求 <span class="tex-math">A</span> 的行列式；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求 <span class="tex-math">A - I</span> 的逆矩阵．</p>
</dd>
</dl>
</div>

## 五、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶复方阵．证明：<span class="tex-math">A^3 + I = 0</span> 当且仅当 <span class="tex-math">\operatorname{rank}(A + I) + \operatorname{rank}(A^2 - A + I) = n</span>．</p>
</div>

## 六、（本题 10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A, B \in \mathbb{R}^{n \times n}</span> 满足 <span class="tex-math">AB^T = O</span>．求证：<span class="tex-math">\operatorname{rank}\begin{pmatrix} A \\ B \end{pmatrix} = \operatorname{rank}(A) + \operatorname{rank}(B)</span>．</p>
</div>
