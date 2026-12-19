---
title: "2020 年秋季学期线性代数 B1 期末试卷"
---

# 2020 年秋季学期线性代数 B1 期末试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-b1/2020-fall-final-answers) / [试题+答案](/math/linear-algebra-b1/2020-fall-final-with-answers) · [下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2020-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2020-fall-final/2020-fall-final.tex)

</div>

## 一、填空题（共 25 分，每空 5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>方阵 <span class="tex-math">\begin{pmatrix} 0 &amp; 0 &amp; 1 \\ 0 &amp; 2 &amp; 0 \\ 3 &amp; 0 &amp; 0 \end{pmatrix}</span> 的特征值是 <span class="blank"></span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">3</span> 阶实对称矩阵组成的集合恰有 <span class="blank"></span> 个相合等价类。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>实二次型 <span class="tex-math">Q(x_1, x_2, x_3, x_4) = \displaystyle\sum_{1\le i&lt;j\le 4} (x_i - x_j)^2</span> 的正惯性指数等于 <span class="blank"></span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^3</span> 中的线性变换 <span class="tex-math">\mathscr{A}</span> 满足 <span class="tex-math">\mathscr{A}\!\begin{pmatrix} x_1 \\ x_2 \\ x_3 \end{pmatrix} = \begin{pmatrix} x_1 \\ 0 \\ x_3 \end{pmatrix}</span>，其中 <span class="tex-math">\begin{pmatrix} x_1 \\ x_2 \\ x_3 \end{pmatrix}</span> 是 <span class="tex-math">\mathbb{R}^3</span> 中任意的向量，则 <span class="tex-math">\mathscr{A}</span> 在自然基下的矩阵是 <span class="blank"></span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathscr{A}</span> 是 <span class="tex-math">n</span> 维欧氏空间 <span class="tex-math">V</span> 上的线性变换：<span class="tex-math">\mathscr{A}(\alpha) = \alpha - 2(\alpha, \gamma)\gamma</span>，其中 <span class="tex-math">\gamma</span> 是 <span class="tex-math">V</span> 中给定的单位向量，则 <span class="tex-math">\mathscr{A}</span> 的 <span class="tex-math">n</span> 个特征值为 <span class="blank"></span>。</p>
</dd>
</dl>
</div>

## 二、判断题（共 25 分，每题 5 分。判断结论正确与否，并简要说明理由）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">n</span> 维线性空间 <span class="tex-math">V</span> 中同一个线性变换在两组不同的基下的矩阵彼此相合。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>任何一个 <span class="tex-math">n</span> 阶实方阵都实相似于上三角矩阵。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>每一个正交矩阵都正交相似于对角矩阵。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">A, B</span> 都是 <span class="tex-math">n</span> 阶实方阵。若 <span class="tex-math">A</span> 可逆，则 <span class="tex-math">AB</span> 与 <span class="tex-math">BA</span> 相似。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 是 <span class="tex-math">n</span> 阶实对称方阵，若 <span class="tex-math">A</span> 的每一个顺序主子式都是非负的，则 <span class="tex-math">A</span> 半正定。</p>
</dd>
</dl>
</div>

## 三、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^3</span> 的线性变换 <span class="tex-math">\mathscr{A}</span> 将 <span class="tex-math">\alpha_1 = (2, 3, 5)^T</span>，<span class="tex-math">\alpha_2 = (0, 1, 2)^T</span>，<span class="tex-math">\alpha_3 = (1, 0, 0)^T</span> 变换为 <span class="tex-math">\beta_1 = (1, 2, 0)^T</span>，<span class="tex-math">\beta_2 = (2, 4, -1)^T</span>，<span class="tex-math">\beta_3 = (3, 0, 5)^T</span>。（12分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathscr{A}</span> 在基 <span class="tex-math">\beta_1, \beta_2, \beta_3</span> 下的矩阵；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathscr{A}</span> 在自然基下的矩阵。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">V</span> 是 <span class="tex-math">3</span> 维欧几里得空间，由基 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 给出的度量矩阵 <span class="tex-math">G</span> 为 <span class="tex-math tex-display">G = \begin{pmatrix}
    1 &amp; 0 &amp; 1 \\
    0 &amp; 10 &amp; -2 \\
    1 &amp; -2 &amp; 2
  \end{pmatrix}.</span> 请由 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 按现在的顺序进行 Schmidt 正交化给出一组标准正交基。（16分）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>给定二次曲面在直角坐标系下的方程是 <span class="tex-math tex-display">2x^2 + 6y^2 + 2z^2 + 8xz = 1.</span> 将它通过正交变换化为标准方程，并指出这曲面的类型。（12分）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">A, B</span> 是两个 <span class="tex-math">n</span> 阶实对称矩阵，满足条件 <span class="tex-math">AB = BA</span>。求证：存在 <span class="tex-math">n</span> 阶正交方阵 <span class="tex-math">P</span>，使得 <span class="tex-math">P^T AP</span> 与 <span class="tex-math">P^T BP</span> 都是对角矩阵。（10分）</p>
</dd>
</dl>
</div>
