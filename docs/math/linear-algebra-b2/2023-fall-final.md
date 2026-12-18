---
title: "2023 年秋季学期线性代数 B2 期末试卷"
---

# 2023 年秋季学期线性代数 B2 期末试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-b2/2023-fall-final-answers) / [试题+答案](/math/linear-algebra-b2/2023-fall-final-with-answers) · [下载 PDF（51 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b2/pdf/2023-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b2/latex/2023-fall-final/2023-fall-final.tex)

</div>

## 一、填空题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设线性变换 <span class="tex-math">\mathscr{A}</span> 在某组基下的矩阵为 <span class="tex-math">\begin{pmatrix}
    1 &amp; b &amp; 1 \\
    b &amp; a &amp; c \\
    1 &amp; c &amp; 1
  \end{pmatrix}</span>， 在另一组基下的矩阵为 <span class="tex-math">\begin{pmatrix}
    2 &amp; 0 &amp; 0 \\
    0 &amp; 1 &amp; 0 \\
    0 &amp; 0 &amp; 0
  \end{pmatrix}</span>， 则 <span class="tex-math">(a, b, c) = \underline{\hspace{2.5cm}}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>实矩阵 <span class="tex-math">A = \begin{pmatrix}
    2  &amp; 1 &amp; 0 \\
    -2 &amp; 0 &amp; 1 \\
    2  &amp; 2 &amp; 1
  \end{pmatrix}</span> 的正交相抵标准形为 <span class="blank"></span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>实方阵 <span class="tex-math">A = \begin{pmatrix}
    2  &amp; 2 &amp; -1 \\
    -1 &amp; 2 &amp; 2  \\
    -2 &amp; 1 &amp; -2
  \end{pmatrix}</span> 的正交相似标准形为 <span class="blank"></span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">V</span> 是区间 <span class="tex-math">[0, 1]</span> 上连续函数全体按内积 <span class="tex-math">(f, g) = \int_0^1 f(x)g(x)\,\mathrm{d}x</span> 构成的欧氏空间，<span class="tex-math">W = (1, x, x^2)</span> 是 <span class="tex-math">V</span> 的子空间，则函数 <span class="tex-math">f(x) = x^3</span> 在 <span class="tex-math">W</span> 上的正交投影是 <span class="blank"></span>.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">V</span> 是由 <span class="tex-math">\cos(x), \cos(2x), \dots, \cos(nx)</span> 生成的线性空间，则 <span class="tex-math">V</span> 的一组基 <span class="tex-math">\alpha_1 = \cos(x),\; \alpha_2 = \cos(2x),\; \dots,\; \alpha_n = \cos(nx)</span> 的对偶基为 <span class="blank"></span>.</p>
</dd>
</dl>
</div>

## 二、（15 分）

<div class="exam-body" v-pre>
<p>给定矩阵 <span class="tex-math">A = \begin{pmatrix} 3 &amp; -2 &amp; 1 \\ 2 &amp; -2 &amp; 2 \\ 3 &amp; -6 &amp; 5 \end{pmatrix}</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求多项式矩阵 <span class="tex-math">\lambda I - A</span> 的行列式因子、不变因子、初等因子组及 Smith 标准形。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">A</span> 的 Jordan 标准形。</p>
</dd>
</dl>
</div>

## 三、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\mathscr{A}</span> 是有限维线性空间 <span class="tex-math">V</span> 上的线性变换，且 <span class="tex-math">\operatorname{rank}(\mathscr{A}) = \operatorname{rank}(\mathscr{A}^2)</span>。</p>
<p>证明：<span class="tex-math">V = \operatorname{Im}(\mathscr{A}) \oplus \operatorname{Ker}(\mathscr{A})</span>。</p>
</div>

## 四、（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">M := \{\alpha_1, \alpha_2, \alpha_3, \alpha_4\}</span> 为线性空间 <span class="tex-math">V</span> 的一组基，<span class="tex-math">\mathscr{A}</span> 是 <span class="tex-math">V</span> 上的线性变换，<span class="tex-math">\mathscr{A}</span> 在 <span class="tex-math">M</span> 下的矩阵为 <span class="tex-math tex-display">A = \begin{pmatrix}
    1 &amp; 0 &amp; 0 &amp; 0 \\
    0 &amp; 2 &amp; 1 &amp; 0 \\
    0 &amp; 0 &amp; 2 &amp; 0 \\
    1 &amp; 0 &amp; 0 &amp; 1
  \end{pmatrix}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求线性变换 <span class="tex-math">\mathscr{A}</span> 的特征多项式、最小多项式及 Jordan 标准形；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathscr{A}</span> 的特征子空间；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明：如果 <span class="tex-math">W</span> 是 <span class="tex-math">\mathscr{A}</span> 的 <span class="tex-math">3</span> 维不变子空间，则 <span class="tex-math">W</span> 包含 <span class="tex-math">\mathscr{A}</span> 的所有特征子空间。</p>
</dd>
</dl>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>证明：实方阵 <span class="tex-math">A</span> 为规范方阵的充要条件是，存在实系数多项式 <span class="tex-math">f(x)</span> 使得 <span class="tex-math">A^T = f(A)</span>。</p>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶可逆实对称阵。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">S</span> 为 <span class="tex-math">n</span> 阶实正定对称方阵，证明 <span class="tex-math">AS</span> 的所有特征值都是实数；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha</span> 为 <span class="tex-math">n</span> 维实单位列向量，令 <span class="tex-math">B = A + \alpha \alpha^T A^{-1}</span>，证明 <span class="tex-math">B</span> 的所有特征值都是实数。</p>
</dd>
</dl>
</div>
