---
title: "2019 年秋季学期线性代数 B1 期末试卷"
---

# 2019 年秋季学期线性代数 B1 期末试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-b1/2019-fall-final-answers) / [试题+答案](/math/linear-algebra-b1/2019-fall-final-with-answers) · [下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2019-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2019-fall-final/2019-fall-final.tex)

</div>

## 一、填空题（每题 4 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设三维向量 <span class="tex-math">\alpha, \beta</span> 满足 <span class="tex-math">\alpha^T \beta = 2</span>，则 <span class="tex-math">\beta \alpha^T</span> 的特征值为 <span class="blank"></span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">4</span> 阶矩阵 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 相似，<span class="tex-math">I</span> 为单位矩阵。若矩阵 <span class="tex-math">A</span> 的特征值为 <span class="tex-math">1, 2, 3, 4</span>，则行列式 <span class="tex-math">|B^{-1} - I| =</span> <span class="blank"></span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知矩阵 <span class="tex-math tex-display">\begin{pmatrix}
    -2 &amp; 0 &amp; 0 \\
    2 &amp; a &amp; 2 \\
    3 &amp; 1 &amp; 1
  \end{pmatrix}, \quad
  \begin{pmatrix}
    -1 &amp; 0 &amp; 0 \\
    0 &amp; 2 &amp; 0 \\
    0 &amp; 0 &amp; b
  \end{pmatrix}</span> 相似，则 <span class="tex-math">a + b =</span> <span class="blank"></span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设矩阵 <span class="tex-math tex-display">A = \begin{pmatrix}
    1 &amp; 0 &amp; 2 \\
    0 &amp; 1 &amp; 0 \\
    0 &amp; 0 &amp; 1
  \end{pmatrix},</span> 则 <span class="tex-math">A^{-1} =</span> <span class="blank"></span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math tex-display">A = \begin{pmatrix}
    2 &amp; -3 &amp; 1 \\
    1 &amp; a &amp; 1 \\
    5 &amp; 0 &amp; 3
  \end{pmatrix},</span> 且 <span class="tex-math">A</span> 的秩为 <span class="tex-math">2</span>，则 <span class="tex-math">a =</span> <span class="blank"></span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设三阶矩阵 <span class="tex-math">A = (a_{ij})</span> 满足 <span class="tex-math">A^* = A^T</span>，且 <span class="tex-math">a_{11} = a_{12} = a_{13}</span>，则 <span class="tex-math">a_{11} =</span> <span class="blank"></span>。</p>
</dd>
</dl>
</div>

## 二、判断题（每题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>下列两矩阵是否相似？是否相合？说明理由。 <span class="tex-math tex-display">A = \begin{pmatrix}
    2 &amp; -1 &amp; -1 \\
    -1 &amp; 2 &amp; -1 \\
    -1 &amp; -1 &amp; 2
  \end{pmatrix}, \quad
  B = \begin{pmatrix}
    1 &amp; 0 &amp; 0 \\
    0 &amp; 1 &amp; 0 \\
    0 &amp; 0 &amp; 0
  \end{pmatrix}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">m \times n</span> 矩阵，<span class="tex-math">B</span> 为 <span class="tex-math">n \times m</span> 的矩阵，<span class="tex-math">AB = I</span>，其中 <span class="tex-math">I</span> 为 <span class="tex-math">m</span> 阶单位矩阵。则秩<span class="tex-math">(A)</span>是否一定等于秩<span class="tex-math">(B)</span>？说明理由。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">a_{ij} = \dfrac{i}{j}</span>，<span class="tex-math">i, j = 1, \dots, n</span>。二次型 <span class="tex-math">f(x_1, \dots, x_n) = \sum_{i=1}^{n} (a_{i1} x_1 + \dots + a_{in} x_n)^2</span> 的符号差是否为 <span class="tex-math">n</span>？说明理由。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设方阵 <span class="tex-math">A</span> 的每行元素之和都为 <span class="tex-math">1</span>。那么 <span class="tex-math">A^5</span> 的每行元素之和是否为 <span class="tex-math">1</span>？说明理由。</p>
</dd>
</dl>
</div>

## 三、计算及证明题（共 56 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">3</span> 阶实对称正交矩阵 <span class="tex-math">A</span> 非负定<span class="exam-errata">（勘误：“非负定”与特征值 <span class="tex-math">-1</span> 及 <span class="tex-math">|A| = -1</span> 矛盾）</span>，<span class="tex-math">|A| = -1</span>，且 <span class="tex-math">(1, 1, 1)^T</span> 为对应于特征值 <span class="tex-math">-1</span> 的特征向量，求 <span class="tex-math">A</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（8 分）令 <span class="tex-math tex-display">A = \begin{pmatrix}
    1 &amp; \frac{1}{2} &amp; 0 \\[4pt]
    \frac{1}{2} &amp; 1 &amp; -\frac{1}{2} \\[4pt]
    \frac{1}{2} &amp; \frac{1}{2} &amp; \frac{1}{2}
  \end{pmatrix},</span> <span class="tex-math">\alpha = (3, -1, 2)^T</span>。求 <span class="tex-math">\lim_{n \to +\infty} |A^n \alpha|</span>。这里 <span class="tex-math">|\cdot|</span> 表示向量的长度。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">T</span> 是 <span class="tex-math">n</span> 维线性空间 <span class="tex-math">V</span> 的线性变换，<span class="tex-math">n &gt; 1</span>，<span class="tex-math">\alpha \in V</span>。设 <span class="tex-math">T^n \alpha = 0</span>，但是 <span class="tex-math">T^{n-1} \alpha \neq 0</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证：向量组 <span class="tex-math">\alpha, T\alpha, \dots, T^{n-1}\alpha</span> 线性无关。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求证：<span class="tex-math">T</span> 不能对角化。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（6 分）设 <span class="tex-math">K</span> 为集合 <span class="tex-math">\{c_1 + c_2 x + c_3 \cos x : c_1, c_2, c_3 \in \mathbb{R}\}</span> 在通常的函数加法和数乘下构成的线性空间。定义内积 <span class="tex-math">\langle f, g \rangle = \int_{-\pi}^{\pi} f(x) g(x) \,\mathrm{d}x</span>。从 <span class="tex-math">1, x, \cos x</span> 出发，构造 <span class="tex-math">K</span> 的一个标准正交基。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math tex-display">A = \begin{pmatrix}
    10 &amp; 1 &amp; 2 &amp; 3 &amp; 3 \\
    1 &amp; 10 &amp; 2 &amp; 1 &amp; 0 \\
    2 &amp; 2 &amp; 10 &amp; 3 &amp; x \\
    3 &amp; 1 &amp; 3 &amp; 10 &amp; x \\
    3 &amp; 0 &amp; x &amp; x &amp; 10
  \end{pmatrix}.</span> 证明：当 <span class="tex-math">|x| &lt; 3</span> 时，<span class="tex-math">|A| &lt; 10^5</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">t</span> 为参数，讨论以下二次曲面的类型： <span class="tex-math tex-display">x_1^2 + x_2^2 + t x_3^2 + 4 x_1 x_2 + 2 x_1 x_3 + x_3 - 10 = 0.</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">K</span> 是次数小于 <span class="tex-math">3</span> 的实系数多项式在通常的数乘及加法运算下构成的线性空间。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">1, x + 2, x^2 + x + 3</span> 是 <span class="tex-math">K</span> 的一个基；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求线性变换 <span class="tex-math tex-display">T f := f'' - f</span> 在这个基底下的矩阵；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">T</span> 的特征向量。</p>
</dd>
</dl>
</dd>
</dl>
</div>
