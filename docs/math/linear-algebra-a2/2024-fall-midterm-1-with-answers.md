---
title: "2024 年秋季学期线性代数 A2 期中试卷（一）及参考解答"
---

# 2024 年秋季学期线性代数 A2 期中试卷（一）及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a2/2024-fall-midterm-1) / [答案](/math/linear-algebra-a2/2024-fall-midterm-1-answers) / **试题+答案** · [下载 PDF（96 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a2/pdf/2024-fall-midterm-1-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a2/latex/2024-fall-midterm-1/2024-fall-midterm-1.tex)

</div>

<div class="exam-body" v-pre>
<p>以下六题任选五题，并在选择的题号上打勾。</p>
</div>

### 一、（本题 20 分）

<div class="exam-body" v-pre>
<p>给定 <span class="tex-math">n</span> 阶方阵 <span class="tex-math">A = (a_{ij})</span>，其中 <span class="tex-math tex-display">a_{ij} = \begin{cases}
    j - i, &amp; i &lt; j, \\
    0,     &amp; i \ge j.
  \end{cases}</span> 求 <span class="tex-math">A^3</span> 的 Jordan 标准形。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">A = E + 2E^2 + \cdots + (n-1)E^{n-1},
  \qquad
  A^3 = E^3 + a_4 E^4 + \cdots + a_{n-1} E^{n-1} \quad (a_i &gt; 0),</span> 则 <span class="tex-math">A^3</span> 特征值全为 <span class="tex-math">0</span>，且 <span class="tex-math">\operatorname{rank}A^3 = n - 3</span>。 <span class="tex-math tex-display">(A^3)^2 = E^6 + a'_7 E^7 + \cdots,
  \qquad
  \operatorname{rank}A^6 = n - 6, \quad \cdots</span> 故：</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p><span class="tex-math">n = 3k</span>： <span class="tex-math tex-display">A^3 \sim
    \begin{bmatrix}
      J_k(0) &amp; &amp; \\
      &amp; J_k(0) &amp; \\
      &amp; &amp; J_k(0)
    \end{bmatrix};</span></p>
</dd>
<dt><span>②</span></dt>
<dd>
<p><span class="tex-math">n = 3k + 1</span>： <span class="tex-math tex-display">A^3 \sim
    \begin{bmatrix}
      J_{k+1}(0) &amp; &amp; \\
      &amp; J_k(0) &amp; \\
      &amp; &amp; J_k(0)
    \end{bmatrix};</span></p>
</dd>
<dt><span>③</span></dt>
<dd>
<p><span class="tex-math">n = 3k + 2</span>： <span class="tex-math tex-display">A^3 \sim
    \begin{bmatrix}
      J_{k+1}(0) &amp; &amp; \\
      &amp; J_{k+1}(0) &amp; \\
      &amp; &amp; J_k(0)
    \end{bmatrix}.</span></p>
</dd>
</dl>
</div>

### 二、（本题 20 分）

<div class="exam-body" v-pre>
<p>设数列 <span class="tex-math">\{a_n\}</span> 满足递推关系式：<span class="tex-math">a_{n+3} = 3a_{n+1} + 2a_n</span>，<span class="tex-math">n \ge 1</span>。已知 <span class="tex-math">a_1 = 1,\; a_2 = 2,\; a_3 = 3</span>，利用矩阵的 Jordan 标准形求数列 <span class="tex-math">\{a_n\}</span> 的通项公式。</p>
<p><strong>【解答】</strong> （原件手写解答）<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a> <span class="tex-math tex-display">\begin{align*}
  \begin{bmatrix}
    a_{n+3} \\ a_{n+2} \\ a_{n+1}
  \end{bmatrix}
  &amp;= \begin{pmatrix}
    0 &amp; 3 &amp; 2 \\
    1 &amp; 0 &amp; 0 \\
    0 &amp; 1 &amp; 0
  \end{pmatrix}
  \begin{bmatrix}
    a_{n+2} \\ a_{n+1} \\ a_n
  \end{bmatrix}
  = \begin{bmatrix}
    0 &amp; 3 &amp; 2 \\
    1 &amp; 0 &amp; 0 \\
    0 &amp; 1 &amp; 0
  \end{bmatrix}^n
  \begin{bmatrix}
    a_3 \\ a_2 \\ a_1
  \end{bmatrix} \\
  &amp;= -\frac{1}{9}
  \begin{bmatrix}
    1  &amp; -2 &amp; 4 \\
    -1 &amp;  1 &amp; 2 \\
    1  &amp;  0 &amp; 1
  \end{bmatrix}
  \begin{bmatrix}
    (-1)^n &amp; n      &amp; 0   \\
    0      &amp; (-1)^n &amp; 0   \\
    0      &amp; 0      &amp; 2^n
  \end{bmatrix}
  \begin{bmatrix}
    1  &amp;  2 &amp; -8 \\
    3  &amp; -3 &amp; -6 \\
    -1 &amp; -2 &amp; -1
  \end{bmatrix}
  \begin{bmatrix}
    3 \\ 2 \\ 1
  \end{bmatrix} \\
  &amp;= -\frac{1}{9}
  \begin{bmatrix}
    (-1)^n &amp; n + 2 \times (-1)^{n+1} &amp; 4 \times 2^n \\
     &amp; \cdots\cdots &amp; 
  \end{bmatrix}
  \begin{pmatrix}
    -1 \\ -3 \\ -8
  \end{pmatrix},
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
  a_{n+3}
  &amp;= -\frac{1}{9}\bigl((-1)^{n+1} - 3n - 6 \times (-1)^{n+1} - 32 \times 2^n\bigr) \\
  &amp;= \frac{1}{9}\bigl(2^{n+5} + 3n - 5 \times (-1)^n\bigr) \qquad (n \ge 0).
\end{align*}</span></p>
</div>

### 三、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">2n</span> 阶实方阵 <span class="tex-math">A</span> 满足 <span class="tex-math">A^2 + A + I_{2n} = O</span>。求 <span class="tex-math">A</span> 的实相似标准形。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\lambda</span> 为 <span class="tex-math">A</span> 的特征值，则<a href="#fn2" class="footnote-ref" id="fnref2" role="doc-noteref"><sup>2</sup></a> <span class="tex-math tex-display">\lambda^2 + \lambda + 1 = 0 \implies
  \lambda_1 = \frac{-1 + \sqrt{3}}{2},\quad
  \lambda_2 = \frac{-1 - \sqrt{3}}{2},</span> 即 <span class="tex-math tex-display">\left(A - \frac{\sqrt{5}-1}{2}I\right)\left(A + \frac{1+\sqrt{5}}{2}I\right) = O.</span></p>
<p>① 由于 <span class="tex-math">A</span> 是实阵，故 <span class="tex-math">d_A(\lambda) = \lambda^2 + \lambda + 1</span>。</p>
<p>故 <span class="tex-math">A</span> 的 Smith 标准形为<a href="#fn3" class="footnote-ref" id="fnref3" role="doc-noteref"><sup>3</sup></a> <span class="tex-math tex-display">\begin{bmatrix}
    \lambda^2 + \lambda + 1 &amp; &amp; &amp; \\
    &amp; \ddots &amp; &amp; \\
    &amp; &amp; \lambda^2 + \lambda + 1 &amp; \\
    &amp; &amp; &amp; \lambda^2 + \lambda + 1
  \end{bmatrix}.</span></p>
<p>故 <span class="tex-math tex-display">A \sim
  \begin{bmatrix}
    a  &amp; b &amp;    &amp;   &amp;        &amp;    &amp;   \\
    -b &amp; a &amp;    &amp;   &amp;        &amp;    &amp;   \\
       &amp;   &amp; a  &amp; b &amp;        &amp;    &amp;   \\
       &amp;   &amp; -b &amp; a &amp;        &amp;    &amp;   \\
       &amp;   &amp;    &amp;   &amp; \ddots &amp;    &amp;   \\
       &amp;   &amp;    &amp;   &amp;        &amp; a  &amp; b \\
       &amp;   &amp;    &amp;   &amp;        &amp; -b &amp; a
  \end{bmatrix},
  \qquad a = -\frac{1}{2},\quad b = \frac{\sqrt{3}}{2}.</span></p>
</div>

### 四、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A, B</span> 均为 <span class="tex-math">3</span> 阶复方阵，并且它们有相同的特征多项式与最小多项式，即 <span class="tex-math">\varphi_A(\lambda) = \varphi_B(\lambda)</span>，<span class="tex-math">d_A(\lambda) = d_B(\lambda)</span>。证明：<span class="tex-math">A</span> 与 <span class="tex-math">B</span> 相似。并举例说明，结论对 <span class="tex-math">4</span> 阶方阵不成立。</p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p>有 <span class="tex-math">3</span> 个一重特征值 <span class="tex-math">\implies A</span> 与 <span class="tex-math">B</span> 可对角化，<span class="tex-math">A \sim B</span>。</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p>有一个 <span class="tex-math">2</span> 重、一个一重特征值 <span class="tex-math">\implies \varphi_A(\lambda) = (\lambda - \lambda_1)^2(\lambda - \lambda_2)</span>， <span class="tex-math tex-display">d_A(\lambda) = \begin{cases}
      (\lambda - \lambda_1)(\lambda - \lambda_2), \\
      (\lambda - \lambda_1)^2(\lambda - \lambda_2),
    \end{cases}</span> <span class="tex-math tex-display">\Downarrow</span> <span class="tex-math tex-display">A \sim B \sim \begin{cases}
      \begin{bmatrix}
        \lambda_1 &amp; &amp; \\
        &amp; \lambda_1 &amp; \\
        &amp; &amp; \lambda_2
      \end{bmatrix}, \\[30pt]
      \begin{bmatrix}
        \lambda_1 &amp; 1 &amp; \\
        &amp; \lambda_1 &amp; \\
        &amp; &amp; \lambda_2
      \end{bmatrix}.
    \end{cases}</span></p>
</dd>
<dt><span>③</span></dt>
<dd>
<p>一个 <span class="tex-math">3</span> 重特征值，则 <span class="tex-math">\varphi_A(\lambda) = (\lambda - \lambda_1)^3</span>， <span class="tex-math tex-display">d_A(\lambda) = \begin{cases}
      (\lambda - \lambda_1)
        \longrightarrow \begin{bmatrix} \lambda_1 &amp; &amp; \\ &amp; \lambda_1 &amp; \\ &amp; &amp; \lambda_1 \end{bmatrix}, \\[28pt]
      (\lambda - \lambda_1)^2
        \longrightarrow \begin{bmatrix} \lambda_1 &amp; 1 &amp; 0 \\ 0 &amp; \lambda_1 &amp; 0 \\ &amp; &amp; \lambda_1 \end{bmatrix}, \\[28pt]
      (\lambda - \lambda_1)^3
        \longrightarrow \begin{bmatrix} \lambda_1 &amp; 1 &amp; 0 \\ &amp; \lambda_1 &amp; 1 \\ &amp; &amp; \lambda_1 \end{bmatrix},
    \end{cases}
    \qquad \text{故 } A \sim B.</span></p>
</dd>
</dl>
<p>反例： <span class="tex-math tex-display">\begin{bmatrix}
    1 &amp; 1 &amp; &amp; \\
      &amp; 1 &amp; &amp; \\
      &amp;   &amp; 1 &amp; 1 \\
      &amp;   &amp;   &amp; 1
  \end{bmatrix}
  \quad \text{与} \quad
  \begin{bmatrix}
    1 &amp; &amp; &amp; \\
      &amp; 1 &amp; &amp; \\
      &amp; &amp; 1 &amp; 1 \\
      &amp; &amp; &amp; 1
  \end{bmatrix}.</span></p>
</div>

### 五、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶复方阵。证明：“对任意正整数 <span class="tex-math">k \ge 2</span>，<span class="tex-math">A</span> 与 <span class="tex-math">A^k</span> 相似”的充要条件是，<span class="tex-math">A</span> 的非零特征值均为 <span class="tex-math">1</span> 且 <span class="tex-math">r(A) = r(A^2)</span>。</p>
<p><strong>【解答】</strong> “<span class="tex-math">\implies</span>” <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 相似，则 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 有相同特征值。</p>
<p>设 <span class="tex-math">A</span> 特征值 <span class="tex-math">\{\lambda_1, \dots, \lambda_n\}</span>，则 <span class="tex-math">A^k</span> 特征值 <span class="tex-math">\{\lambda_1^k, \dots, \lambda_n^k\}</span>（由于 <span class="tex-math">Ax = \lambda_1 x \implies A^k x = \lambda_1^k x</span>）。</p>
<p>故 <span class="tex-math">\lambda_i^k</span> 是 <span class="tex-math">A</span> 特征值对 <span class="tex-math">\forall k</span> 成立 <span class="tex-math">\implies \lambda_i = 0, \pm 1</span>。<a href="#fn4" class="footnote-ref" id="fnref4" role="doc-noteref"><sup>4</sup></a></p>
<p>若 <span class="tex-math">\exists\, \lambda_i = -1</span>，则 <span class="tex-math">-1</span> 是 <span class="tex-math">A^2</span> 特征值，但 <span class="tex-math">|A^2 + I| = |(A + \mathrm{i}I)(A - \mathrm{i}I)| \ne 0</span>，矛盾！</p>
<p><span class="tex-math">r(A) = r(A^2)</span> 显然。</p>
<p>“<span class="tex-math">\Longleftarrow</span>” 设 <span class="tex-math">A</span> 有 <span class="tex-math">t</span> 个 <span class="tex-math">0</span> 特征值，<span class="tex-math">n - t</span> 个 <span class="tex-math">1</span> 特征值。</p>
<p>由于 <span class="tex-math">r(A) = r(A^2)</span>，所以 <span class="tex-math">A</span> 的所有 <span class="tex-math">0</span> Jordan 块均为 <span class="tex-math">1</span> 阶。</p>
<p>故不妨设 <span class="tex-math">|A| \ne 0</span>，即 <span class="tex-math">A</span> 的特征值全为 <span class="tex-math">1</span>，<span class="tex-math">A = \operatorname{diag}\bigl(J_{k_1}(1), \dots, J_{k_i}(1)\bigr)</span>。</p>
<p>只需证对 <span class="tex-math">\forall n \ge 1,\; k \ge 2</span>，<span class="tex-math">J_n(1) \sim J_n(1)^k</span>。而<a href="#fn5" class="footnote-ref" id="fnref5" role="doc-noteref"><sup>5</sup></a> <span class="tex-math tex-display">J_n(1)^k =
  \begin{bmatrix}
    1 &amp; C_k^1 &amp; \cdots &amp; C_k^k &amp; &amp; \\
      &amp; 1 &amp; \ddots &amp; \ddots &amp; \ddots &amp; \\
      &amp;   &amp; \ddots &amp; \ddots &amp; &amp; C_k^k \\
      &amp;   &amp;        &amp; \ddots &amp; \ddots &amp; \vdots \\
      &amp;   &amp;        &amp;        &amp; 1 &amp; C_k^1 \\
      &amp;   &amp;        &amp;        &amp;   &amp; 1
  \end{bmatrix}
  \quad (k &lt; n),
  \qquad
  J_n(1)^k =
  \begin{bmatrix}
    1 &amp; C_k^1 &amp; \cdots &amp; C_k^n \\
      &amp; 1 &amp; \ddots &amp; \vdots \\
      &amp;   &amp; \ddots &amp; C_k^1 \\
      &amp;   &amp;        &amp; 1
  \end{bmatrix}
  \quad (k &gt; n).</span> 有 <span class="tex-math tex-display">\begin{align*}
  \operatorname{rank}J_n(1)^k &amp;= n, \\
  \operatorname{rank}\bigl(J_n(1)^k - I\bigr) &amp;= n - 1, \\
  &amp;\vdotswithin{=} \\
  \operatorname{rank}\bigl(J_n(1)^k - I\bigr)^l &amp;= n - l
\end{align*}</span> <span class="tex-math">\implies J_n(1)^k \sim J_n(1)</span>。</p>
</div>

### 六、（本题 20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">V</span> 是数域 <span class="tex-math">F</span> 上的线性空间，<span class="tex-math">\mathcal{A}</span> 是 <span class="tex-math">V</span> 上的线性变换，<span class="tex-math">\alpha</span> 是 <span class="tex-math">V</span> 中的非零向量，且 <span class="tex-math">\alpha</span> 的最小多项式 <span class="tex-math">d_{\mathcal{A},\alpha}(x) = f_1(x)f_2(x)</span>，其中 <span class="tex-math">f_1, f_2 \in F[x]</span> 为互素的首一多项式。证明：存在 <span class="tex-math">V</span> 中的非零向量 <span class="tex-math">\alpha_1, \alpha_2</span> 满足</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\alpha = \alpha_1 + \alpha_2</span>；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">d_{\mathcal{A},\alpha_i}(x) = f_i(x)</span>，<span class="tex-math">i = 1, 2</span>；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">F[\mathcal{A}]\alpha = F[\mathcal{A}]\alpha_1 \oplus F[\mathcal{A}]\alpha_2</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="tex-math">\exists\, \mu, v \in F[x]</span>，使得 <span class="tex-math tex-display">f_1(x)\mu(x) + f_2(x)v(x) = 1
  \implies
  f_1(\mathcal{A})\mu(\mathcal{A}) + f_2(\mathcal{A})v(\mathcal{A}) = \mathrm{Id}.</span></p>
<p>设 <span class="tex-math">\alpha_1 = f_2(\mathcal{A})\mu(\mathcal{A})\alpha</span>，<span class="tex-math">\alpha_2 = f_1(\mathcal{A})\mu(\mathcal{A})\alpha_2</span>，则 <span class="tex-math">\alpha = \alpha_1 + \alpha_2</span>。<a href="#fn6" class="footnote-ref" id="fnref6" role="doc-noteref"><sup>6</sup></a></p>
<p>且 <span class="tex-math">f_i(\mathcal{A})\alpha_i = 0 \implies d_{\mathcal{A},\alpha_i}(x) \mid f_i(x)</span>。</p>
<p>但设 <span class="tex-math">d_{\mathcal{A},\alpha_i}(x) = g_i(x)</span>，则 <span class="tex-math">g_1(\mathcal{A})g_2(\mathcal{A})(\alpha) = 0 \implies f_1(x)f_2(x) \mid g_1(x)g_2(x)</span>。</p>
<p>又 <span class="tex-math">g_i(x) \mid f_i(x)</span>，故 <span class="tex-math tex-display">g_1(x) = f_1(x), \qquad g_2(x) = f_2(x).</span></p>
<p>3.先证右边是直和：<span class="tex-math">\exists\, h_1(x), h_2(x) \in F[x]</span>， <span class="tex-math tex-display">\begin{align*}
  h_1(\mathcal{A})\alpha_1 = h_2(\mathcal{A})\alpha_2
  &amp;\implies f_1(\mathcal{A})h_2(\mathcal{A})\alpha_2 = 0 \\
  &amp;\implies f_2(x) \mid f_1(x)h_2(x) \\
  &amp;\implies f_2(x) \mid h_2(x) \\
  &amp;\implies h_2(\mathcal{A})\alpha_2 = 0.
\end{align*}</span> 故由于 <span class="tex-math">\alpha = \alpha_1 + \alpha_2</span>，以及 <span class="tex-math">F[\mathcal{A}]\alpha = F[\mathcal{A}]\alpha_1 + F[\mathcal{A}]\alpha_2 = F[\mathcal{A}]\alpha_1 \oplus F[\mathcal{A}]\alpha_2</span>。</p>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原件此处将 Jordan 块幂次 <span class="tex-math">\bigl(\begin{smallmatrix}-1 &amp; 1 \\ 0 &amp; -1\end{smallmatrix}\bigr)^n</span> 的 <span class="tex-math">(1,2)</span> 元误作 <span class="tex-math">n</span>（应为 <span class="tex-math">n(-1)^{n-1}</span>），致使最终结果中 <span class="tex-math">+3n</span> 项漏乘 <span class="tex-math">(-1)^{n-1}</span>。按正确幂次计算可得 <span class="tex-math">a_{n+3} = \frac{1}{9}\bigl(2^{n+5} - (3n+5)(-1)^n\bigr)</span>（<span class="tex-math">n \ge 0</span>），即 <span class="tex-math">a_n = \frac{1}{9}\bigl(2^{n+2} + (3n-4)(-1)^n\bigr)</span>（<span class="tex-math">n \ge 1</span>）。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn2"><p>原件此处求根公式漏写虚数单位 <span class="tex-math">\mathrm{i}</span>，且下一行因式分解沿用了初写时的 <span class="tex-math">\sqrt{5}</span>；正确特征值为 <span class="tex-math">\lambda_{1,2} = \frac{-1 \pm \sqrt{3}\,\mathrm{i}}{2}</span>。<a href="#fnref2" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn3"><p>严格来说，<span class="tex-math">\lambda I - A</span> 的 Smith 标准形为 <span class="tex-math">\operatorname{diag}(\underbrace{1,\dots,1}_{n},\,\underbrace{\lambda^2+\lambda+1,\dots,\lambda^2+\lambda+1}_{n})</span>。<a href="#fnref3" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn4"><p>严格来说，在复数域 <span class="tex-math">\mathbb{C}</span> 上此处还需排除非 <span class="tex-math">1</span> 的单位根 <span class="tex-math">\lambda_i</span>（若 <span class="tex-math">\lambda_i</span> 为 <span class="tex-math">m \ge 2</span> 次本原单位根，则取 <span class="tex-math">k = m</span> 时 <span class="tex-math">A^m</span> 的特征值 <span class="tex-math">1</span> 的代数重数严格大于 <span class="tex-math">A</span>，矛盾）。<a href="#fnref4" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn5"><p>原件右式右上角笔误作 <span class="tex-math">C_k^n</span>（且旁注 <span class="tex-math">k &gt; n</span>），对 <span class="tex-math">n</span> 阶矩阵应为 <span class="tex-math">C_k^{n-1}</span>（对应 <span class="tex-math">k \ge n</span>）。<a href="#fnref5" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn6"><p>原件此处笔误，按上式应取 <span class="tex-math">\alpha_1 = f_2(\mathcal{A})v(\mathcal{A})\alpha</span>，<span class="tex-math">\alpha_2 = f_1(\mathcal{A})\mu(\mathcal{A})\alpha</span>。<a href="#fnref6" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
