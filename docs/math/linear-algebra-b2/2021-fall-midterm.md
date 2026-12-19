---
title: "2021 年秋季学期线性代数 B2 期中试卷"
---

# 2021 年秋季学期线性代数 B2 期中试卷

<div class="exam-links">

[下载 PDF（47 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b2/pdf/2021-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b2/latex/2021-fall-midterm/2021-fall-midterm.tex)

</div>

## 一、（10 分）

<div class="exam-body" v-pre>
<p>求三次有理系数多项式 <span class="tex-math">f(x)</span> 使得 <span class="tex-math">f(x) + 1</span> 被 <span class="tex-math">(x - 1)^2</span> 整除，且 <span class="tex-math">f(x) - 1</span> 被 <span class="tex-math">(x + 1)^2</span> 整除。</p>
</div>

## 二、（10 分）

<div class="exam-body" v-pre>
<p>设复系数多项式 <span class="tex-math">f(x) = x^2 + ax + 1,\ g(x) = x^3 + x^2 + b</span>，其中 <span class="tex-math">a, b</span> 是常数。给出 <span class="tex-math">f(x)</span> 与 <span class="tex-math">g(x)</span> 有公因子（不互素）的充要条件（用 <span class="tex-math">a, b</span> 表示）。</p>
</div>

## 三、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶方阵，且 <span class="tex-math">\operatorname{rank}(A) = n - 1</span>. 证明：<span class="tex-math">\operatorname{rank}(A^k) \ge n - k</span>（<span class="tex-math">k</span> 为正整数）。</p>
</div>

## 四、（20 分）

<div class="exam-body" v-pre>
<p>给定矩阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 2 &amp; 1 \\ 0 &amp; 0 &amp; 0 &amp; 2 \end{pmatrix}</span>.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求出所有满足条件 <span class="tex-math">AB = BA</span> 的实矩阵 <span class="tex-math">B</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>用 <span class="tex-math">W</span> 记由 1 求得的所有矩阵全体。证明：<span class="tex-math">W</span> 是 <span class="tex-math">\mathbb{R}^{4\times 4}</span> 的子空间，并求其维数与一组基。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求 <span class="tex-math">\mathbb{R}^{4\times 4}</span> 的子空间 <span class="tex-math">W'</span> 使得 <span class="tex-math">\mathbb{R}^{4\times 4} = W \oplus W'</span>。</p>
</dd>
</dl>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>设矩阵 <span class="tex-math">A = (a_{ij})_{n\times n}</span>，其中 <span class="tex-math">a_{ij} = \delta_{ij} + i + j</span>，<span class="tex-math">\delta_{ij}</span> 为 Kronecker 记号。求矩阵 <span class="tex-math">A</span> 的行列式。</p>
</div>

## 六、（15 分）

<div class="exam-body" v-pre>
<p>试求多项式矩阵 <span class="tex-math">A</span> 的 Smith 标准型、不变因子和初等因子组，这里 <span class="tex-math tex-display">A = \begin{bmatrix}
    x &amp; 1 &amp; \cdots &amp; 1 &amp; 1 \\
    0 &amp; x &amp; \cdots &amp; 1 &amp; 1 \\
    \vdots &amp; \vdots &amp; \vdots &amp; \vdots &amp; \vdots \\
    0 &amp; 0 &amp; \cdots &amp; x &amp; 1 \\
    0 &amp; 0 &amp; \cdots &amp; 0 &amp; x
  \end{bmatrix}.</span></p>
</div>

## 七、（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A \in \mathbb{F}^{m\times n}</span>，称矩阵 <span class="tex-math">X \in \mathbb{F}^{n\times m}</span> 为矩阵 <span class="tex-math">A</span> 的广义逆，如果 <span class="tex-math">AXA = A,\ XAX = X</span>.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>若 <span class="tex-math">A = P\begin{pmatrix} I_r &amp; O \\ O &amp; O \end{pmatrix}Q</span>，其中 <span class="tex-math">P, Q</span> 分别为 <span class="tex-math">m, n</span> 阶可逆方阵，试求 <span class="tex-math">A</span> 的广义逆。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>证明：对矩阵 <span class="tex-math">A \in \mathbb{F}^{m\times n}</span>，其每一个广义逆都可以表示为 <span class="tex-math">X = \tilde{Q}^{-1}\begin{pmatrix} I_r &amp; O \\ O &amp; O \end{pmatrix}\tilde{P}^{-1}</span>，这里 <span class="tex-math">\tilde{P}, \tilde{Q}</span> 是满足 <span class="tex-math">A = \tilde{P}\begin{pmatrix} I_r &amp; O \\ O &amp; O \end{pmatrix}\tilde{Q}</span> 的可逆方阵。</p>
</dd>
</dl>
</div>
