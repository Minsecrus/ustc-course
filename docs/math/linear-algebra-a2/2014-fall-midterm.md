---
title: "2014 年秋季学期线性代数 A2 期中试卷"
---

# 2014 年秋季学期线性代数 A2 期中试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-a2/2014-fall-midterm-answers) / [试题+答案](/math/linear-algebra-a2/2014-fall-midterm-with-answers) · [下载 PDF（61 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a2/pdf/2014-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a2/latex/2014-fall-midterm/2014-fall-midterm.tex)

</div>

## 一、填空题（30分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">n</span> 阶复方阵可对角化的充要条件有：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="blank"></span>；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="blank"></span>；</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p><span class="blank"></span></p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\begin{pmatrix}
    1 &amp; 0 &amp; 1 &amp; 0 &amp; 1 \\
      &amp; 1 &amp; 0 &amp; 1 &amp; 0 \\
      &amp;   &amp; 1 &amp; 0 &amp; 1 \\
      &amp;   &amp;   &amp; 1 &amp; 0 \\
      &amp;   &amp;   &amp;   &amp; 1
  \end{pmatrix}</span> 的 Jordan 标准型是：<span class="blank"></span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知 <span class="tex-math">\lambda,\; \lambda^2,\; \lambda^2,\; \lambda - 1,\; (\lambda - 1)^2,\; (\lambda + 1)^2</span> 是四阶方阵<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a> <span class="tex-math">A</span> 的初等因子：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>则 ：不变因子组：<span class="blank"></span>；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>：行列式因子组：<span class="blank"></span>；</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>：Smith 标准型：<span class="blank"></span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>方阵 <span class="tex-math">\begin{pmatrix}
    1 &amp;   &amp;    \\
      &amp; 2 &amp;    \\
      &amp;   &amp; -2
  \end{pmatrix}</span> 与 <span class="tex-math">\begin{pmatrix}
      &amp;   &amp; a \\
      &amp; 0 &amp;   \\
    0 &amp;   &amp;
  \end{pmatrix}</span> 相似，则 <span class="tex-math">a =</span> <span class="blank"></span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>默写实方阵的实相似标准型：（书上 Thm 7.8.4）.</p>
</dd>
</dl>
</div>

## 二、解答题（70分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>（12分）</strong> 若 <span class="tex-math">\lambda_1, \dots, \lambda_n</span> 是 <span class="tex-math">A \in F^{n \times n}</span> 的互不相同全体特征值，证明：<span class="tex-math">\forall f \in F[\lambda]</span>，使 <span class="tex-math">f(\lambda_i)</span> 是 <span class="tex-math">f(A)</span> 全体特征值。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>（12分）</strong> 求可逆复方阵 <span class="tex-math">P</span>，使 <span class="tex-math">P^{-1} A P</span> 是 Jordan 型，其中 <span class="tex-math tex-display">A =
    \begin{pmatrix}
      1 &amp; 2 &amp; 3 &amp; 4 \\
        &amp; 1 &amp; 2 &amp; 3 \\
        &amp;   &amp; 1 &amp; 2 \\
        &amp;   &amp;   &amp; 1
    \end{pmatrix}.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>（14分）</strong> 证明：<span class="tex-math">n</span> 阶复方阵 <span class="tex-math">A</span> 的特征值 <span class="tex-math">\lambda</span> 的几何重数是所有属于 <span class="tex-math">\lambda_0</span> 的 Jordan 块个数。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>（15分）</strong> 线性变换 <span class="tex-math">\mathscr{A} : V \to V_F^n</span> 在 <span class="tex-math">V</span> 的基 <span class="tex-math">\{\alpha_i\}_{i=1}^{n}</span> 下的矩阵为 <span class="tex-math">A</span>，<span class="tex-math">\lambda I - A</span> 的 Smith 标准型是 <span class="tex-math tex-display">S(\lambda) = \operatorname{diag}\bigl(1, \dots, 1,\, d_s(\lambda), \dots, d_n(\lambda)\bigr),</span> <span class="tex-math">d_i</span> 是首项系数为 <span class="tex-math">1</span> 的多项式，次数 <span class="tex-math">\deg(d_i) \ge 1</span>。</p>
<p>证明：<span class="tex-math">V</span> 可分解作 <span class="tex-math">n - s</span> 个循环空间直和，即 <span class="tex-math">V = \bigoplus_{i=s+1}^{n} F[\mathscr{A}]\beta_i</span>，其中 <span class="tex-math">\beta_i</span> 的最小多项式为 <span class="tex-math">d_i(\lambda)</span>，<span class="tex-math">\dim F[\mathscr{A}]\beta_i = \deg(d_i)</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>（15分）</strong> 设 <span class="tex-math">\mathscr{A} : V \to V_F^n</span>，最小多项式 <span class="tex-math">d_{\mathscr{A}}(\lambda) = p_1^{m_1} \cdots p_t^{m_t}</span>，<span class="tex-math">p_i</span> 是互不相同的 <span class="tex-math">F</span> 上不可约的多项式。证明：<span class="tex-math">V = \bigoplus_{i=1}^{t} \operatorname{Ker}\bigl(p_i^{m_i}(\mathscr{A})\bigr)</span>。</p>
</dd>
</dl>
</div>

## 三、附加题（30分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>（15分）</strong> <span class="tex-math">\mathscr{A} : V \to V</span> 极小多项式 <span class="tex-math">d(\lambda)</span>，证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\exists\, \alpha \in V</span> s.t. <span class="tex-math">d_\alpha(\lambda) = d(\lambda)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\exists</span> 不变子空间 <span class="tex-math">U</span>，有 <span class="tex-math">V = C(\alpha) \oplus U</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">A =
    \begin{pmatrix}
      0 &amp;        &amp;        &amp;   &amp; -a_0 \\
      1 &amp; \ddots &amp;        &amp;   &amp; -a_1 \\
        &amp; \ddots &amp; \ddots &amp;   &amp; \vdots \\
        &amp;        &amp; 1      &amp; 0 &amp; -a_{n-2} \\
        &amp;        &amp;        &amp; 1 &amp; -a_{n-1}
    \end{pmatrix},
    \qquad
    B = (b_{ij})_{n \times n}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">AB = BA</span>，则 <span class="tex-math">B = ?</span>（表成 <span class="tex-math">A</span> 的多项式）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\dim \{X : AX = XA\}</span></p>
</dd>
</dl>
</dd>
</dl>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原手写稿此处作“四阶方阵”（所列初等因子次数之和为 <span class="tex-math">10</span>）。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
