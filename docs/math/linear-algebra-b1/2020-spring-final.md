---
title: "2020 年春季学期线性代数 B1 期末试卷"
---

# 2020 年春季学期线性代数 B1 期末试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-b1/2020-spring-final-answers) / [试题+答案](/math/linear-algebra-b1/2020-spring-final-with-answers) · [下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2020-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2020-spring-final/2020-spring-final.tex)

</div>

## 一、填空题（每题 4 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>已知实系数线性方程组 <span class="tex-math tex-display">\begin{cases}
    3x_1 + 2x_2 - x_3 = 6, \\
    x_1 + ax_2 + 2x_3 = 9, \\
    2x_1 - x_2 + 3x_3 = 3
  \end{cases}</span> 有唯一解，则 <span class="tex-math">a</span> 满足的条件是 <span class="blank"></span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>已知 <span class="tex-math">3</span> 阶方阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 2 &amp; 3 \\ 2 &amp; 4 &amp; 6 \\ 3 &amp; 6 &amp; 9 \end{pmatrix}</span>，那么 <span class="tex-math">A^3 =</span> <span class="blank"></span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设向量组 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3 \in \mathbb{R}^4</span> 线性无关，则线性子空间 <span class="tex-math">V = \operatorname{span}\{\alpha_1 + \alpha_2 + \alpha_3,\ \alpha_1 + 2\alpha_2 + 3\alpha_3,\ 2\alpha_1 + 3\alpha_2 + 4\alpha_3\}</span> 的维数是 <span class="blank"></span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>已知线性变换 <span class="tex-math">\mathscr{A}</span> 在某组基下的矩阵为 <span class="tex-math">\begin{pmatrix} 1 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 1 \\ 0 &amp; 1 &amp; x \end{pmatrix}</span>，在另一组基下的矩阵为 <span class="tex-math">\begin{pmatrix} y &amp; 0 &amp; 0 \\ 0 &amp; -1 &amp; 0 \\ 0 &amp; 0 &amp; 1 \end{pmatrix}</span>，则 <span class="tex-math">x =</span> <span class="blank"></span>，<span class="tex-math">y =</span> <span class="blank"></span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>在 <span class="tex-math">\mathbb{R}^3</span> 中，基 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 的度量矩阵为 <span class="tex-math">\begin{pmatrix} 1 &amp; 0 &amp; 1 \\ 0 &amp; 2 &amp; 0 \\ 1 &amp; 0 &amp; 2 \end{pmatrix}</span>，由 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 按原顺序 Schmidt 正交化得到的标准正交基为 <span class="blank"></span>。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>若实二次型 <span class="tex-math">Q(x_1, x_2, x_3) = x_1^2 + 2x_2^2 + 6x_3^2 + 2x_1x_2 + 2x_1x_3 + 2tx_2x_3</span> 正定，则参数 <span class="tex-math">t</span> 满足 <span class="blank"></span>。</p>
</dd>
</dl>
</div>

## 二、判断题（每题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>已知向量组 <span class="tex-math">\alpha_1, \ldots, \alpha_r</span> 线性无关且可以由向量组 <span class="tex-math">\beta_1, \ldots, \beta_r</span> 线性表示，则 <span class="tex-math">\beta_1, \ldots, \beta_r</span> 线性无关。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\forall \alpha \in \mathbb{R}</span><span class="exam-errata">（勘误：此处 <span class="tex-math">\alpha</span> 应为 <span class="tex-math">a</span>）</span>，方阵 <span class="tex-math">\begin{pmatrix} 1 &amp; a \\ 0 &amp; 1 \end{pmatrix}</span> 与 <span class="tex-math">\begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 1 \end{pmatrix}</span> 相似。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>数域 <span class="tex-math">\mathbb{R}</span> 上 <span class="tex-math">n</span> 阶正交阵的行向量组或列向量组都构成 <span class="tex-math">\mathbb{R}^n</span> 的一组标准正交基。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>记 <span class="tex-math">V</span> 是所有 <span class="tex-math">3</span> 阶实方阵全体构成的集合，它在记作<span class="exam-errata">（勘误：疑为“矩阵”或“普通”）</span>加法和数乘下构成一个 <span class="tex-math">9</span> 维实线性空间，那么 <span class="tex-math">V</span> 中对称方阵全体构成它的一个 <span class="tex-math">6</span> 维子空间。</p>
</dd>
</dl>
</div>

## 三、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>设某个 <span class="tex-math">4</span> 元线性方程组的系数矩阵为 <span class="tex-math">A</span>，满足 <span class="tex-math">\operatorname{rank}A = 3</span>。已知 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 是它的 <span class="tex-math">3</span> 个解，其中 <span class="tex-math">\alpha_1 = (1, -2, -3, 4)^T</span>，<span class="tex-math">5\alpha_2 - 2\alpha_3 = (2, 0, 2, 0)^T</span>。（12分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：这个线性方程组是非齐次的。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求出这个线性方程组的通解。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>用初等变换法求矩阵 <span class="tex-math">A</span> 的逆与行列式，其中 <span class="tex-math tex-display">A = \begin{pmatrix}
    1 &amp; 2 &amp; 3 &amp; \cdots &amp; n - 1 &amp; n \\
    -1 &amp; 0 &amp; 3 &amp; \cdots &amp; n - 1 &amp; n \\
    -1 &amp; -2 &amp; 0 &amp; \cdots &amp; n - 1 &amp; n \\
    \vdots &amp; \vdots &amp; \vdots &amp; \ddots &amp; \vdots &amp; \vdots \\
    -1 &amp; -2 &amp; -3 &amp; \cdots &amp; 0 &amp; n \\
    -1 &amp; -2 &amp; -3 &amp; \cdots &amp; -(n - 1) &amp; 0
  \end{pmatrix}.</span>（14分）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\mathbb{R}^3</span> 上线性变换 <span class="tex-math">\mathscr{A}</span> 把 <span class="tex-math">\alpha_1 = (2, 3, 5)^T</span>，<span class="tex-math">\alpha_2 = (0, 1, 2)^T</span>，<span class="tex-math">\alpha_3 = (1, 0, 0)^T</span> 分别映为 <span class="tex-math">\beta_1 = (1, 2, 0)^T</span>，<span class="tex-math">\beta_2 = (2, 4, -1)^T</span>，<span class="tex-math">\beta_3 = (3, 0, 5)^T</span>。求：（14分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\mathscr{A}</span> 在基 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 下的矩阵 <span class="tex-math">A</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\mathscr{A}</span> 在自然基下的矩阵 <span class="tex-math">B</span>。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设实二次型 <span class="tex-math">Q(x_1, x_2, x_3) = x_1^2 + 4x_2^2 + x_3^2 - 4x_1x_2 - 8x_1x_3 - 4x_2x_3</span>。（16分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>利用正交变换将该二次型化为标准型，并写出相应的正交变换矩阵。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>判断 <span class="tex-math">Q(x_1, x_2, x_3) = 1</span> 在三维直角坐标系里所表示的曲面的类型。</p>
</dd>
</dl>
</dd>
</dl>
</div>
