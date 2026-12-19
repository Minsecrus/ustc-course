---
title: "2013 年秋季学期线性代数 B1 期末试卷"
---

# 2013 年秋季学期线性代数 B1 期末试卷

<div class="exam-links">

[下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2013-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2013-fall-final/2013-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（4 分 <span class="tex-math">\times</span> 5 = 20 分）填空题。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设三维欧氏空间 <span class="tex-math">\mathbb{R}^3</span>（标准内积）中向量 <span class="tex-math">(1, \lambda, \mu)</span> 与向量 <span class="tex-math">(1, 2, 3)</span> 和 <span class="tex-math">(1, -2, 3)</span> 都正交，则 <span class="tex-math">\lambda =</span> <span class="blank"></span>，<span class="tex-math">\mu =</span> <span class="blank"></span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">V</span> 为 <span class="tex-math">2</span> 阶复方阵构成的复线性空间，<span class="tex-math">M = \begin{pmatrix} 1 &amp; 2 \\ 0 &amp; 1 \end{pmatrix}</span>，定义 <span class="tex-math">V</span> 上的线性变换 <span class="tex-math">\mathscr{A}</span> 为：<span class="tex-math">\mathscr{A}(X) = MX,\, \forall X \in V</span>，则 <span class="tex-math">\mathscr{A}</span> 的特征值及其重数为 <span class="blank"></span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>三维实线性空间 <span class="tex-math">\mathbb{R}^3</span> 中从基 <span class="tex-math">e_1 = (1, 0, 0),\, e_2 = (0, 1, 0),\, e_3 = (0, 1, 1)</span> 到基 <span class="tex-math">f_1 = (1, 1, 1),\, f_2 = (1, 1, 0),\, f_3 = (0, 1, 2)</span> 的过渡矩阵是 <span class="blank"></span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>若二次型 <span class="tex-math">x_1^2 - x_2^2 + 2ax_1 x_3 + 4x_2 x_3</span> 的正惯性指数是 <span class="tex-math">2</span>，则 <span class="tex-math">a</span> 的取值范围是 <span class="blank"></span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathscr{A}, \mathscr{B}</span> 均为 <span class="tex-math">n</span> 维欧氏空间 <span class="tex-math">V</span> 中的线性变换，且对 <span class="tex-math">V</span> 中任意两个向量 <span class="tex-math">\alpha, \beta</span>，都有 <span class="tex-math">(\mathscr{A}(\alpha), \beta) = (\alpha, \mathscr{B}\beta)</span>；如果 <span class="tex-math">\mathscr{A}</span> 在 <span class="tex-math">V</span> 的标准正交基 <span class="tex-math">e_1, e_2, \ldots, e_n</span> 下的矩阵为 <span class="tex-math">A</span>，则 <span class="tex-math">\mathscr{B}</span> 在此标准正交基 <span class="tex-math">e_1, e_2, \ldots, e_n</span> 下的矩阵为 <span class="blank"></span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（6 分 <span class="tex-math">\times</span> 4 = 24 分）判断题（判断下列命题是否正确，并简要给出理由）。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\{(x_1, x_2, x_3) \in F^3 \mid x_1 + x_2 + x_3 = 0,\, x_1 - x_2 + x_3 = 1\}</span> 为线性空间 <span class="tex-math">F^3</span> 的子空间。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">A = (a_{ij})</span> 为 <span class="tex-math">n</span> 阶正定的实对称矩阵，则 <span class="tex-math">a_{ii} &gt; 0</span>，<span class="tex-math">i = 1, 2, \ldots, n</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>对任意常数 <span class="tex-math">\lambda, \mu</span>，向量组 <span class="tex-math">\alpha_1 + \lambda\alpha_3,\, \alpha_2 + \mu\alpha_3</span> 都线性无关的充要条件是向量 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 线性无关。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>若 <span class="tex-math">\phi</span> 是从实线性空间 <span class="tex-math">V</span> 到 <span class="tex-math">\mathbb{R}^n</span> 的一对一的线性映射（即映射 <span class="tex-math">\phi : V \to \mathbb{R}^n</span> 满足：对 <span class="tex-math">\forall \alpha, \beta \in V,\, \lambda \in \mathbb{R}</span>，有 <span class="tex-math">\phi(\alpha + \beta) = \phi(\alpha) + \phi(\beta),\, \phi(\lambda\alpha) = \lambda\phi(\alpha)</span>；且当 <span class="tex-math">\alpha \neq \beta</span> 时，有 <span class="tex-math">\phi(\alpha) \neq \phi(\beta)</span>）；则 <span class="tex-math">(\alpha, \beta) = (\phi(\alpha))^T \cdot \phi(\beta)</span> 是 <span class="tex-math">V</span> 上的内积。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">V = \{(a_2 x^2 + a_1 x + a_0)\mathrm{e}^x \mid a_2, a_1, a_0 \in \mathbb{R}\}</span>，按函数通常的数乘与加法构成的实线性空间。定义 <span class="tex-math">V</span> 上的线性变换 <span class="tex-math">\mathscr{A}</span> 为：对任意 <span class="tex-math">p(x) \in V</span>，<span class="tex-math">\mathscr{A}(p(x)) = \frac{\mathrm{d}}{\mathrm{d}x} p(x)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">V</span> 的一组基使 <span class="tex-math">\mathscr{A}</span> 在此基下的矩阵为 <span class="tex-math tex-display">\begin{pmatrix}
      1 &amp; 1 &amp; 0 \\
      0 &amp; 1 &amp; 1 \\
      0 &amp; 0 &amp; 1
    \end{pmatrix};</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">(x^2 - 4x + 2)\mathrm{e}^x</span> 在此基下的坐标。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">e_1, e_2, e_3</span> 为 <span class="tex-math">\mathbb{R}^3</span> 的标准正交基，且 <span class="tex-math tex-display">\alpha_1 = \frac{1}{3}(2e_1 + 2e_2 - e_3), \quad
  \alpha_2 = \frac{1}{3}(2e_1 - e_2 + 2e_3), \quad
  \alpha_3 = \frac{1}{3}(e_1 - 2e_2 - 2e_3),</span> <span class="tex-math">\mathscr{A}</span> 为把 <span class="tex-math">e_1, e_2, e_3</span> 变到 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 的线性变换。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathscr{A}</span> 在基 <span class="tex-math">e_1, e_2, e_3</span> 下的矩阵 <span class="tex-math">A</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明 <span class="tex-math">\mathscr{A}</span> 是第一类正交变换。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15 分）用正交变换和平移将下面空间直角坐标系中的二次曲面方程化为标准形，并指出曲面类型： <span class="tex-math tex-display">x^2 + y^2 + z^2 + 4xy + 4xz + 4yz - 6x + 6y - 6z - 30 = 0.</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（11 分）已知 <span class="tex-math">A</span> 为元素全是 <span class="tex-math">1</span> 的 <span class="tex-math">n</span> 阶矩阵，<span class="tex-math">B</span> 为最后一行是 <span class="tex-math">1, 2, \ldots, n</span>，其余元素全是 <span class="tex-math">0</span> 的 <span class="tex-math">n</span> 阶矩阵。证明 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 相似，并求其相似标准形。</p>
</dd>
</dl>
</div>
