---
title: "2014 年春季学期线性代数 A1 期中试卷"
---

# 2014 年春季学期线性代数 A1 期中试卷

<div class="exam-links">

[下载 PDF（51 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a1/pdf/2014-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a1/latex/2014-spring-midterm/2014-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>一、填空（35分）</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \operatorname{rank}
  {\begin{pmatrix}
    1 &amp; 0 &amp; 2 &amp; 0 &amp; 1 \\
    2 &amp; 1 &amp; 0 &amp; 0 &amp; 0 \\
    3 &amp; 2 &amp; 1 &amp; 0 &amp; 2 \\
    0 &amp; 3 &amp; 2 &amp; 1 &amp; 1
  \end{pmatrix}} = \underline{\hspace{2.4cm}}</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>由向量组 <span class="tex-math">S</span> 生成的子空间 <span class="tex-math">V(S)</span> 维数是 <span class="tex-math">\underline{\hspace{2.4cm}}</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\mathbb{R}^3</span> 中，<span class="tex-math">\alpha_1 = (1, 1, 1)^T</span>，<span class="tex-math">\alpha_2 = (1, 1, 0)^T</span>，<span class="tex-math">\alpha_3 = (1, 0, -1)^T</span>，<span class="tex-math">\beta = (-4, 3, 4)^T</span>，求 <span class="tex-math">\beta</span> 在基 <span class="tex-math">\{\alpha_1, \alpha_2, \alpha_3\}</span> 下的坐标．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 为线性空间 <span class="tex-math">V</span> 中 <span class="tex-math">3</span> 个线性无关的向量，求 <span class="tex-math">\operatorname{rank}\{\alpha_1 + \alpha_2,\, \alpha_2 + \alpha_3,\, \alpha_3 + \alpha_1\} = \underline{\hspace{1.3cm}}</span>．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">n &gt; 1</span>，求 <span class="tex-math">\displaystyle \det
    {\begin{pmatrix}
      x &amp; &amp; &amp; &amp; a_0 \\
      -1 &amp; x &amp; &amp; &amp; a_1 \\
      &amp; \ddots &amp; \ddots &amp; &amp; \vdots \\
      &amp; &amp; \ddots &amp; x &amp; a_{n-2} \\
      &amp; &amp; &amp; -1 &amp; x + a_{n-1}
    \end{pmatrix}}
    = \underline{\hspace{3.2cm}}</span>．</p>
</dd>
</dl>
<p><strong>二、必做大题（65分）</strong></p>
<dl class="exam-list">
<dt><span>6.</span></dt>
<dd>
<p>（20分）<span class="tex-math">\displaystyle A =
  {\begin{pmatrix}
    1 &amp; 1 &amp; -1 &amp; 3 &amp; 1 \\
    2 &amp; 3 &amp; 0 &amp; 7 &amp; 6 \\
    1 &amp; 2 &amp; 1 &amp; 6 &amp; 6 \\
    3 &amp; 5 &amp; 1 &amp; 13 &amp; 12
  \end{pmatrix}} = (\alpha_1, \alpha_2, \alpha_3, \alpha_4, \alpha_5)</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">A</span> 的行向量的一个极大线性无关组并扩充为 <span class="tex-math">F^5</span> 的一组基．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设实向量空间 <span class="tex-math">\mathbb{R}^4</span> 的子空间 <span class="tex-math">U_1</span> 由 <span class="tex-math">A</span> 的列向量 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 生成，<span class="tex-math">U_2</span> 由 <span class="tex-math">A</span> 的列向量 <span class="tex-math">\alpha_4, \alpha_5</span> 生成，求 <span class="tex-math">U_1 \cap U_2</span> 的一组基，和它的一个补空间 <span class="tex-math">U_3</span>．</p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（15分）设 <span class="tex-math">W_1, W_2</span> 是域 <span class="tex-math">F</span> 上的线性空间 <span class="tex-math">V</span> 的子空间，求证： <span class="tex-math tex-display">\dim(W_1 + W_2) = \dim W_1 + \dim W_2 - \dim(W_1 \cap W_2).</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（20分）设 <span class="tex-math">W_1, \dots, W_t</span> 是域 <span class="tex-math">F</span> 的有限维线性空间 <span class="tex-math">V</span> 的子空间，求证以下命题等价：<br />
(1) <span class="tex-math">W_1 + \dots + W_t</span> 是直和； (2) <span class="tex-math">(W_1 + \dots + W_{i-1}) \cap W_i = \{0\}</span>，<span class="tex-math">2 \le i \le t</span>；<br />
(3) <span class="tex-math">\dim(W_1 + \dots + W_t) = \sum_{i=1}^{t} \dim W_i</span>； (4) 若 <span class="tex-math">M_i</span> 为 <span class="tex-math">W_i</span> 的基，则 <span class="tex-math">\bigcup_{i=1}^{t} M_i</span> 为 <span class="tex-math">W_1 + \dots + W_t</span> 的基．</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">A</span> 为域 <span class="tex-math">F</span> 上 <span class="tex-math">\operatorname{rank} = r</span> 的 <span class="tex-math">m \times n</span> 矩阵，若非齐次方程组 <span class="tex-math">Ax = b</span> 有解，求解集的秩．</p>
</dd>
</dl>
<p><strong>三、附加（40分）</strong></p>
<dl class="exam-list">
<dt><span>10.</span></dt>
<dd>
<p>设 <span class="tex-math">W_1, \dots, W_t</span> 为域 <span class="tex-math">F</span> 上线性空间 <span class="tex-math">V</span> 的子空间，<span class="tex-math">t \ge 2</span>，<span class="tex-math">W = W_1 \cup \dots \cup W_t</span>．证明：<span class="tex-math">W</span> 是 <span class="tex-math">V</span> 的子空间 <span class="tex-math">\iff \exists\, l \in \{1, 2, \dots, t\}</span>，s.t. <span class="tex-math">W \subseteq W_l</span>．</p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>设 <span class="tex-math">F</span> 是数域，若集合 <span class="tex-math">V</span> 上有加法与一个 <span class="tex-math">F</span> 上的数乘，且满足“<span class="tex-math">F</span> 上的线性空间” <span class="tex-math">8</span> 条定义中除去“加法交换律”都成立，求证加法交换律也对．</p>
</dd>
</dl>
</div>
