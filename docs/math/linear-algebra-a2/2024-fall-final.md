---
title: "2024 年秋季学期线性代数 A2 期末试卷"
---

# 2024 年秋季学期线性代数 A2 期末试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-a2/2024-fall-final-answers) / [试题+答案](/math/linear-algebra-a2/2024-fall-final-with-answers) · [下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a2/pdf/2024-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a2/latex/2024-fall-final/2024-fall-final.tex)

</div>

## 一、填空题（本题 20 分，以下试题任选 4 题，每题 5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>复方阵 <span class="tex-math">A = \begin{pmatrix} 2 &amp; 1 &amp; 0 \\ 1 &amp; 1 &amp; \mathrm{i}\\ 0 &amp; \mathrm{i}&amp; -2 \end{pmatrix}</span> 的相合规范型为 <span class="blank"></span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设实二次型 <span class="tex-math">Q(x, y, z) = x^2 + 2y^2 + 3z^2 + 2\lambda xy - 2yz</span> 正定，则 <span class="tex-math">\lambda</span> 的范围是 <span class="blank"></span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设实数 <span class="tex-math">x, y, z</span> 满足 <span class="tex-math">x^2 + (y + 2z)^2 + (z + x)^2 \leqslant 3</span>，则 <span class="tex-math">y</span> 的最大值是 <span class="blank"></span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>方阵 <span class="tex-math">A = \begin{pmatrix} 2 &amp; -1 &amp; 0 \\ 1 &amp; 0 &amp; 1 \\ 0 &amp; -1 &amp; -2 \end{pmatrix}</span> 的奇异值为 <span class="blank"></span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">V = F^3</span>，<span class="tex-math">f(\mathbf{x}, \mathbf{y}) = \mathbf{x}^T A \mathbf{y}</span>，<span class="tex-math">A = \begin{pmatrix} 1 &amp; 2 &amp; 1 \\ 2 &amp; 4 &amp; 0 \\ 0 &amp; 0 &amp; 2 \end{pmatrix}</span>。则 <span class="tex-math">V</span> 在 <span class="tex-math">f</span> 下的左根基的一组基为 <span class="blank"></span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">V</span> 是数域 <span class="tex-math">F</span> 上的线性空间，<span class="tex-math">V^*</span> 是其对偶空间。设 <span class="tex-math">\alpha, \beta \in V</span>，<span class="tex-math">f, g, h \in V^*</span>。令 <span class="tex-math">T = f \otimes g \otimes h \otimes \alpha \otimes \beta</span>，<span class="tex-math">Tr</span> 是收缩算子。则 <span class="tex-math">Tr_1^2(T) = \underline{\hspace{3cm}}</span>。</p>
</dd>
</dl>
<p>以下五题任选四题，多做不加分。其中第二题是 Math1005.01 课堂未参加期中考试的同学必选试题。</p>
</div>

## 二、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n</span> 维线性空间 <span class="tex-math">V</span> 上的线性变换 <span class="tex-math">\mathscr{A}</span> 满足 <span class="tex-math">\mathscr{A}^n = \mathscr{O}</span>。求证：<span class="tex-math">V</span> 可以分解为若干 <span class="tex-math">\mathscr{A}</span> 的循环子空间的直和。</p>
</div>

## 三、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\mathbb{R}_n[x]</span> 是次数不超过 <span class="tex-math">n</span> 的实系数多项式按内积 <span class="tex-math">(f, g) = \displaystyle\int_{-1}^{1} \frac{f(x)g(x)}{\sqrt{1 - x^2}}\,\mathrm{d}x</span> 构成的欧氏空间。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>从 <span class="tex-math">\{1, x, x^2, x^3\}</span> 构造 <span class="tex-math">\mathbb{R}_3[x]</span> 的一组标准正交基。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求 <span class="tex-math">f(x) = x^4</span> 到 <span class="tex-math">\mathbb{R}_3[x]</span> 的正交投影。</p>
</dd>
</dl>
</div>

## 四、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 Euclid 空间 <span class="tex-math">V = \mathbb{R}^{3 \times 3}</span> 的内积 <span class="tex-math">(X, Y) = Tr(X^T S Y)</span>，其中 <span class="tex-math">S = \begin{pmatrix} 2 &amp; 1 &amp; 1 \\ 1 &amp; 2 &amp; 1 \\ 1 &amp; 1 &amp; 2 \end{pmatrix}</span>。设 <span class="tex-math">V</span> 上的线性变换 <span class="tex-math">\mathscr{A}(X) = XA</span>，这里 <span class="tex-math">A \in \mathbb{R}^{3 \times 3}</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求所有 <span class="tex-math">A</span> 使得 <span class="tex-math">\mathscr{A}</span> 是正交变换；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 0 &amp; 1 &amp; 0 \\ 0 &amp; 0 &amp; 2 \\ 3 &amp; 0 &amp; 0 \end{pmatrix}</span>，求 <span class="tex-math">\mathscr{A}</span> 的伴随变换。</p>
</dd>
</dl>
</div>

## 五、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A, B \in \mathbb{R}^{n \times n}</span> 都是实对称半正定方阵。证明：<span class="tex-math">Tr((A + B)^3) \geqslant Tr(A^3) + Tr(B^3)</span>。</p>
</div>

## 六、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n</span> 维 Euclid 空间 <span class="tex-math">V</span> 上的线性变换 <span class="tex-math">\mathscr{A}</span> 满足：若 <span class="tex-math">(\alpha, \beta) = 0</span>，则 <span class="tex-math">(\mathscr{A}\alpha, \mathscr{A}\beta) = 0</span>。求证：存在 <span class="tex-math">V</span> 上的正交变换 <span class="tex-math">\mathscr{P}</span> 和实数 <span class="tex-math">\lambda</span> 使得 <span class="tex-math">\mathscr{A} = \lambda\mathscr{P}</span>。</p>
</div>
