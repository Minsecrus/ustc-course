---
title: "2014 年秋季学期线性代数 A2 期中试卷及参考解答"
---

# 2014 年秋季学期线性代数 A2 期中试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a2/2014-fall-midterm) / [答案](/math/linear-algebra-a2/2014-fall-midterm-answers) / **试题+答案** · [下载 PDF（82 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a2/pdf/2014-fall-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a2/latex/2014-fall-midterm/2014-fall-midterm.tex)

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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>最小多项式无重根.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">m_i = n_i</span>.</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>存在 <span class="tex-math">\mathscr{A}</span> 的特征向量 <span class="tex-math">\alpha_1, \dots, \alpha_n</span> 构成 <span class="tex-math">V</span> 的一组基.</p>
</dd>
</dl>
<p>原件右侧旁注：其它答案也可：例如 <span class="tex-math">V = \bigoplus_{i=1}^{t} V_{\lambda_i}</span>，<span class="tex-math">\lambda_1, \dots, \lambda_t</span> 是 <span class="tex-math">A</span> 方阵全体特征值。</p>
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
<p><strong>【解答】</strong> （原件未附解答）</p>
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
<p><strong>【解答】</strong> （原件未附解答）</p>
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
<p><strong>【解答】</strong> （原件未附解答）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>默写实方阵的实相似标准型：（书上 Thm 7.8.4）.</p>
<p><strong>【解答】</strong> <span class="tex-math">\operatorname{diag}\bigl(J_{n_1}(\lambda_1), \dots, J_{n_t}(\lambda_t),\, K_{m_1}(a_1 \pm b_1 i), \dots, K_{m_p}(a_p \pm b_p i)\bigr).</span></p>
<p>其中， <span class="tex-math tex-display">K_{m_j}(a_j \pm b_j i) =
  \begin{pmatrix}
    \begin{pmatrix} a_j &amp; b_j \\ -b_j &amp; a_j \end{pmatrix} &amp; I_2 &amp; &amp; &amp; \\
    &amp; \begin{pmatrix} a_j &amp; b_j \\ -b_j &amp; a_j \end{pmatrix} &amp; I_2 &amp; &amp; \\
    &amp; &amp; \ddots &amp; \ddots &amp; \\
    &amp; &amp; &amp; \ddots &amp; I_2 \\
    &amp; &amp; &amp; &amp; \begin{pmatrix} a_j &amp; b_j \\ -b_j &amp; a_j \end{pmatrix}
  \end{pmatrix}</span> 是初等因子为 <span class="tex-math">(\lambda - a_j \pm b_j i)^{m_j}</span> 的 <span class="tex-math">2m_j</span> 阶方阵。</p>
<p>其中 <span class="tex-math">(\lambda - \lambda_j)^{n_j}</span>（<span class="tex-math">1 \le j \le t</span>），<span class="tex-math">(\lambda - a_j \pm b_j i)^{m_j}</span>（<span class="tex-math">1 \le j \le p</span>）是 <span class="tex-math">A</span> 的全体初等因子。</p>
<p><span class="tex-math">\lambda_1, \dots, \lambda_t</span> 是 <span class="tex-math">A</span> 全体特征值（可相同）；<span class="tex-math">a_j \pm b_j i</span> 是 <span class="tex-math">A</span> 全体虚特征值（可相同）。</p>
</dd>
</dl>
</div>

## 二、解答题（70分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>（12分）</strong> 若 <span class="tex-math">\lambda_1, \dots, \lambda_n</span> 是 <span class="tex-math">A \in F^{n \times n}</span> 的互不相同全体特征值，证明：<span class="tex-math">\forall f \in F[\lambda]</span>，使 <span class="tex-math">f(\lambda_i)</span> 是 <span class="tex-math">f(A)</span> 全体特征值。</p>
<p><strong>【解答】</strong> 原件手写提示：先证明书上定理 6.7.3；同时 <span class="tex-math tex-display">f(A) \sim
  \begin{pmatrix}
    f(\lambda_1) &amp; * &amp; \cdots &amp; * \\
    &amp; \ddots &amp; &amp; \vdots \\
    &amp; &amp; &amp; f(\lambda_n)
  \end{pmatrix},</span> 对角元即为全体特征值。</p>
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
<p><strong>【解答】</strong> （原件未附解答；原件旁注：书上有吧）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>（14分）</strong> 证明：<span class="tex-math">n</span> 阶复方阵 <span class="tex-math">A</span> 的特征值 <span class="tex-math">\lambda</span> 的几何重数是所有属于 <span class="tex-math">\lambda_0</span> 的 Jordan 块个数。</p>
<p><strong>【解答】</strong> （原件未附解答）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>（15分）</strong> 线性变换 <span class="tex-math">\mathscr{A} : V \to V_F^n</span> 在 <span class="tex-math">V</span> 的基 <span class="tex-math">\{\alpha_i\}_{i=1}^{n}</span> 下的矩阵为 <span class="tex-math">A</span>，<span class="tex-math">\lambda I - A</span> 的 Smith 标准型是 <span class="tex-math tex-display">S(\lambda) = \operatorname{diag}\bigl(1, \dots, 1,\, d_s(\lambda), \dots, d_n(\lambda)\bigr),</span> <span class="tex-math">d_i</span> 是首项系数为 <span class="tex-math">1</span> 的多项式，次数 <span class="tex-math">\deg(d_i) \ge 1</span>。</p>
<p>证明：<span class="tex-math">V</span> 可分解作 <span class="tex-math">n - s</span> 个循环空间直和，即 <span class="tex-math">V = \bigoplus_{i=s+1}^{n} F[\mathscr{A}]\beta_i</span>，其中 <span class="tex-math">\beta_i</span> 的最小多项式为 <span class="tex-math">d_i(\lambda)</span>，<span class="tex-math">\dim F[\mathscr{A}]\beta_i = \deg(d_i)</span>。</p>
<p><strong>【解答】</strong> （原件未附解答；原件旁注：引理 7.7.1）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>（15分）</strong> 设 <span class="tex-math">\mathscr{A} : V \to V_F^n</span>，最小多项式 <span class="tex-math">d_{\mathscr{A}}(\lambda) = p_1^{m_1} \cdots p_t^{m_t}</span>，<span class="tex-math">p_i</span> 是互不相同的 <span class="tex-math">F</span> 上不可约的多项式。证明：<span class="tex-math">V = \bigoplus_{i=1}^{t} \operatorname{Ker}\bigl(p_i^{m_i}(\mathscr{A})\bigr)</span>。</p>
<p><strong>【解答】</strong> 要证： <span class="tex-math">\sum_{i=1}^{t} \operatorname{Ker}\bigl(p_i^{m_i}(\mathscr{A})\bigr)</span> 是直和（易证 <span class="tex-math">\vec{0}</span> 的表示法唯一）。</p>
<p>令 <span class="tex-math">f_i(\lambda) = \dfrac{d_{\mathscr{A}}(\lambda)}{p_i^{m_i}(\lambda)}</span>。对 <span class="tex-math">\alpha_1 + \cdots + \alpha_t = 0</span>（<span class="tex-math">\alpha_i \in \operatorname{Ker} p_i^{m_i}(\mathscr{A})</span>），用 <span class="tex-math">f_i</span> 作用，有 <span class="tex-math">f_i(\mathscr{A})\alpha_i = 0</span>。又因 <span class="tex-math">f_i</span> 与 <span class="tex-math">p_i^{m_i}</span> 互素，由 Bézout 定理，<span class="tex-math">\exists\, u_i, v_i</span> 使 <span class="tex-math">u_i f_i + v_i p_i^{m_i} = 1</span>。作用于 <span class="tex-math">\alpha_i</span> 得 <span class="tex-math tex-display">\underbrace{d_A(\mathscr{A})(\alpha_i)}_{=\,0} + \underbrace{v_i(\mathscr{A})\, p_i^{m_i}(\mathscr{A})\alpha_i}_{=\,0} = \alpha_i,</span> <span class="tex-math">\therefore \alpha_i = 0 \implies</span> 是直和。</p>
<p>再证该直和为 <span class="tex-math">V</span>，即证 <span class="tex-math">\forall \alpha \in V</span>，<span class="tex-math">\alpha</span> 可由直和线性表示。<span class="tex-math">f_1, \dots, f_t</span> 如上，则存在 <span class="tex-math">u_1, \dots, u_t</span> s.t. <span class="tex-math">u_1 f_1 + \cdots + u_t f_t = 1</span>。作用于 <span class="tex-math">\alpha</span> 上， <span class="tex-math tex-display">\alpha = \sum_{i=1}^{t} u_i f_i(\mathscr{A})\alpha.</span> 令 <span class="tex-math">\alpha_i = u_i f_i(\mathscr{A})\alpha</span>，有 <span class="tex-math">p_i^{m_i}(\mathscr{A})\alpha_i = 0 \implies \text{Q.E.D.}</span> <span class="tex-math">\#</span></p>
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
<p><strong>【解答】</strong> Assume <span class="tex-math">\lambda I - A \simeq S(\lambda) = \operatorname{diag}\bigl(1, 1, \dots, 1,\, d_s(\lambda), \dots, d_n(\lambda)\bigr)</span>，其中 <span class="tex-math">d_s \mid d_{s+1} \mid \cdots \mid d_n(\lambda)</span>（首一）。</p>
<p>由二的 4 题有：</p>
<p><span class="tex-math">V = \bigoplus_{i=s}^{n} C(\beta_i)</span>，<span class="tex-math">\alpha = \beta_n</span>，得证。</p>
<p>令 <span class="tex-math">U = C(\beta_s) \oplus \cdots \oplus C(\beta_{n-1})</span>，<span class="tex-math">U</span> 为不变子空间，<span class="tex-math">C(\alpha) = C(\beta_n) \implies V = C(\alpha) \oplus U</span>。</p>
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
<p><strong>【解答】</strong> (1) <span class="tex-math">b_{n1} A^{n-1} + \cdots + b_{21} A^1 + b_{11} I</span>；(2) <span class="tex-math">n</span>。</p>
<p><strong>证明：</strong></p>
<p>(2) 只证 <span class="tex-math">I, A, \dots, A^{n-1}</span> 线性无关，这易证。</p>
<p>(1) 设 <span class="tex-math">\mathscr{A}(\alpha_1) = \alpha_2,\; \mathscr{A}(\alpha_2) = \alpha_3,\; \dots,\; \mathscr{A}(\alpha_{n-1}) = \alpha_n</span>， <span class="tex-math tex-display">\implies \mathscr{A}(\alpha_n) = -(a_0 + a_1 \mathscr{A} + \cdots + a_{n-1} \mathscr{A}^{n-1})(\alpha_1). \qquad \therefore V = F[\mathscr{A}]\alpha_1.</span> 从而 <span class="tex-math">\mathscr{B} : F[\mathscr{A}]\alpha_1 \to F[\mathscr{A}]\alpha_1</span>。</p>
<p><span class="tex-math">\mathscr{B} \in F[\mathscr{A}]</span> <span class="tex-math">\therefore \exists\, g(\lambda) \in F[\lambda]</span> s.t. <span class="tex-math">\mathscr{B}(\alpha_1) = g(\mathscr{A})\alpha_1</span>。</p>
<p>不妨 <span class="tex-math">\deg g \le n - 1</span>（高于 <span class="tex-math">n</span> 次项，用 <span class="tex-math">0 \sim n - 1</span> 次线性表示）。</p>
<p><span class="tex-math">B = c_{n-1} A^{n-1} + \cdots + c_1 A + c_0 I</span>。 <span class="tex-math tex-display">B \text{ 的首列 } \begin{pmatrix} b_{11} \\ \vdots \\ b_{n1} \end{pmatrix},\quad
  I \text{ 的首列 } \begin{pmatrix} 1 \\ 0 \\ \vdots \\ 0 \end{pmatrix},\quad
  A : \begin{pmatrix} 0 \\ 1 \\ 0 \\ \vdots \\ 0 \end{pmatrix},\quad
  A^2 : \begin{pmatrix} 0 \\ 0 \\ 1 \\ 0 \\ \vdots \\ 0 \end{pmatrix},\quad
  \cdots,\quad
  A^{n-1} : \begin{pmatrix} 0 \\ \vdots \\ 0 \\ 1 \end{pmatrix}.</span> <span class="tex-math">b_{11} = c_0,\; b_{12} = c_1,\; \dots,\; b_{n1} = c_{n-1}</span>（原稿笔误作 <span class="tex-math">b_{12}</span>，实为 <span class="tex-math">b_{21}</span>）， <span class="tex-math tex-display">B = g(A) = b_{n1} A^{n-1} + \cdots + b_{21} A + b_{11} I. \tag*{$\#$}</span></p>
</dd>
</dl>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原手写稿此处作“四阶方阵”（所列初等因子次数之和为 <span class="tex-math">10</span>）。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
