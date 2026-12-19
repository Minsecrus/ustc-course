---
title: "2020 年春季学期线性代数 B1 期末试卷参考解答"
---

# 2020 年春季学期线性代数 B1 期末试卷参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2020-spring-final) / **答案** / [试题+答案](/math/linear-algebra-b1/2020-spring-final-with-answers) · [下载 PDF（71 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2020-spring-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2020-spring-final/2020-spring-final.tex)

</div>

## 一、填空题（每题 4 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>这个方程组有唯一解的条件是系数矩阵的行列式不为 <span class="tex-math">0</span>，计算即得 <span class="tex-math tex-display">\begin{vmatrix}
    3 &amp; 2 &amp; -1 \\
    1 &amp; a &amp; 2 \\
    2 &amp; -1 &amp; 3
  \end{vmatrix}
  = \begin{vmatrix}
    0 &amp; 2 - 3a &amp; -7 \\
    1 &amp; a &amp; 2 \\
    0 &amp; -1 - 2a &amp; -1
  \end{vmatrix}
  = -1(3a - 2 - 7 - 14a).</span> 所以这个行列式不为 <span class="tex-math">0</span> 的条件是 <span class="tex-math tex-display">a \neq -\frac{9}{11}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>注意到 <span class="tex-math">A = \begin{pmatrix} 1 \\ 2 \\ 3 \end{pmatrix} \begin{pmatrix} 1 &amp; 2 &amp; 3 \end{pmatrix}</span>，所以 <span class="tex-math tex-display">A^3 = \begin{pmatrix} 1 \\ 2 \\ 3 \end{pmatrix}
  \left(\begin{pmatrix} 1 &amp; 2 &amp; 3 \end{pmatrix} \begin{pmatrix} 1 \\ 2 \\ 3 \end{pmatrix}\right)^2
  \begin{pmatrix} 1 &amp; 2 &amp; 3 \end{pmatrix}
  = 196A
  = \begin{pmatrix}
    196 &amp; 392 &amp; 588 \\
    392 &amp; 784 &amp; 1176 \\
    588 &amp; 1176 &amp; 1764
  \end{pmatrix}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>作为填空题，这里肯定取标准基试一下。</p>
<p>正经做法：考虑如下矩阵的秩即可： <span class="tex-math tex-display">\begin{pmatrix}
    1 &amp; 1 &amp; 2 \\
    1 &amp; 2 &amp; 3 \\
    1 &amp; 3 &amp; 4
  \end{pmatrix}.</span> 这个矩阵的秩是 <span class="tex-math">2</span>，所以子空间的维数是 <span class="tex-math">2</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>注意到这两个矩阵相似，所以两个矩阵的迹与行列式相等，所以有 <span class="tex-math tex-display">1 + x = y,</span> <span class="tex-math tex-display">-1 = -y.</span> 所以 <span class="tex-math">y = 1</span>，<span class="tex-math">x = 0</span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
  \beta_1 &amp;= \alpha_1, \\
  e_1 &amp;= \frac{\beta_1}{|\beta_1|} = \alpha_1, \\
  \beta_2 &amp;= \alpha_2 - \langle \alpha_2, e_1 \rangle e_1 = \alpha_2, \\
  e_2 &amp;= \frac{\beta_2}{|\beta_2|} = \frac{\sqrt{2}}{2}\alpha_2, \\
  \beta_3 &amp;= \alpha_3 - \langle \alpha_3, e_1 \rangle e_1 - \langle \alpha_3, e_2 \rangle e_2 = \alpha_3 - \alpha_1, \\
  e_3 &amp;= \frac{\beta_3}{|\beta_3|} = \alpha_1 + \alpha_3
\end{align*}</span> <span class="exam-errata">（勘误：由 <span class="tex-math">\beta_3 = \alpha_3 - \alpha_1</span> 且 <span class="tex-math">|\beta_3| = 1</span>，应为 <span class="tex-math">e_3 = \alpha_3 - \alpha_1</span>）</span></p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>二次型对应的矩阵是 <span class="tex-math tex-display">\begin{pmatrix}
    1 &amp; 1 &amp; 1 \\
    1 &amp; 2 &amp; t \\
    1 &amp; t &amp; 6
  \end{pmatrix}.</span> 这个矩阵正定的条件是各阶顺序主子式大于 <span class="tex-math">0</span>，也就是这个矩阵的行列式大于 <span class="tex-math">0</span>： <span class="tex-math tex-display">\begin{vmatrix}
    1 &amp; 1 &amp; 1 \\
    1 &amp; 2 &amp; t \\
    1 &amp; t &amp; 6
  \end{vmatrix}
  = \begin{vmatrix}
    1 &amp; 1 &amp; 1 \\
    0 &amp; 1 &amp; t - 1 \\
    0 &amp; t - 1 &amp; 5
  \end{vmatrix}
  = 5 - (t - 1)^2.</span> 所以原二次型正定的条件是 <span class="tex-math">5 - (t - 1)^2 &gt; 0</span>，也就是 <span class="tex-math">t \in (1 - \sqrt{5},\, 1 + \sqrt{5})</span>。</p>
</dd>
</dl>
</div>

## 二、判断题（每题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>正确的。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>错误的。</p>
<p>假设 <span class="tex-math">P \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 1 \end{pmatrix} P^{-1} = \begin{pmatrix} 1 &amp; a \\ 0 &amp; 1 \end{pmatrix}</span>，注意到左边是单位阵，右边不是单位阵。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>正确的。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>正确的。</p>
</dd>
</dl>
</div>

## 三、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>假设这个线性方程组是齐次的，则由 <span class="tex-math">\operatorname{rank}A = 3</span> 知方程组解空间的维数是 <span class="tex-math">1</span>，从而齐次方程组的解为 <span class="tex-math">x = t\alpha_0</span>，所以 <span class="tex-math">\alpha_1</span> 是解空间的一组基，所以 <span class="tex-math">5\alpha_2 - 2\alpha_3</span> 与 <span class="tex-math">\alpha_1</span> 线性相关，矛盾。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>在 (1) 中已经证明了方程组是非齐次的，所以通解可以表示为 <span class="tex-math">x = \alpha_0 + tx_0</span>。设 <span class="tex-math tex-display">\begin{align*}
    \alpha_1 &amp;= \alpha_0 + t_1 x_0, \\
    \alpha_2 &amp;= \alpha_0 + t_2 x_0, \\
    \alpha_3 &amp;= \alpha_0 + t_3 x_0.
\end{align*}</span> 由此可以得到 <span class="tex-math tex-display">3\alpha_1 - 5\alpha_2 + 2\alpha_3 = (3t_1 - 5t_2 + 2t_3)x_0 = \begin{pmatrix} 1 &amp; -6 &amp; -11 &amp; 12 \end{pmatrix}^T.</span> 所以可以令 <span class="tex-math tex-display">x_0 = \begin{pmatrix} 1 &amp; -6 &amp; -11 &amp; 12 \end{pmatrix}^T.</span> 所以通解可以表示为 <span class="tex-math tex-display">\alpha_1 + tx_0 = \begin{pmatrix} 1 &amp; -2 &amp; -3 &amp; 4 \end{pmatrix}^T + t \begin{pmatrix} 1 &amp; -6 &amp; -11 &amp; 12 \end{pmatrix}^T.</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>将第一行分别加到下面所有行，就将这个矩阵变成了上三角阵。所以矩阵的行列式就是对角元的乘积，即 <span class="tex-math">n!</span>。<span class="exam-note">（注：原参考解答未给出 <span class="tex-math">A^{-1}</span> 的求解过程）</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>记 <span class="tex-math">M = \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 \end{pmatrix}</span>，<span class="tex-math">N = \begin{pmatrix} \beta_1 &amp; \beta_2 &amp; \beta_3 \end{pmatrix}</span>，则 <span class="tex-math tex-display">\mathscr{A}(\alpha_1, \alpha_2, \alpha_3) = (\beta_1, \beta_2, \beta_3) = (\alpha_1, \alpha_2, \alpha_3)M^{-1}N.</span> 所以 <span class="tex-math">\mathscr{A}</span> 在基 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 下的矩阵 <span class="tex-math tex-display">A = M^{-1}N = \begin{pmatrix}
      4 &amp; 9 &amp; -5 \\
      -10 &amp; -23 &amp; 15 \\
      -7 &amp; -16 &amp; 13
    \end{pmatrix}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math tex-display">\mathscr{A}(e_1, e_2, e_3) = \mathscr{A}(\alpha_1, \alpha_2, \alpha_3)M^{-1} = (\alpha_1, \alpha_2, \alpha_3)M^{-1}NM^{-1} = (e_1, e_2, e_3)NM^{-1}.</span> 所以在自然基下的矩阵为 <span class="tex-math tex-display">B = NM^{-1} = \begin{pmatrix}
      3 &amp; -20 &amp; 11 \\
      0 &amp; -16 &amp; 10 \\
      5 &amp; -15 &amp; 7
    \end{pmatrix}.</span></p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>该二次型对应的矩阵是 <span class="tex-math tex-display">A = \begin{pmatrix}
      1 &amp; -2 &amp; -4 \\
      -2 &amp; 4 &amp; -2 \\
      -4 &amp; -2 &amp; 1
    \end{pmatrix}.</span> 计算该矩阵的特征值，是 <span class="tex-math">5, 5, -4</span>，对应的正交特征向量为 <span class="tex-math tex-display">x_1 = \begin{pmatrix} -\frac{\sqrt{2}}{2} \\ 0 \\ \frac{\sqrt{2}}{2} \end{pmatrix}, \quad
    x_2 = \begin{pmatrix} -\frac{\sqrt{5}}{5} \\ \frac{2\sqrt{5}}{5} \\ 0 \end{pmatrix}, \quad
    x_3 = \begin{pmatrix} \frac{2}{3} \\ \frac{1}{3} \\ \frac{2}{3} \end{pmatrix}</span> <span class="exam-errata">（勘误：<span class="tex-math">x_1, x_2</span> 并不正交，需在 <span class="tex-math">\lambda = 5</span> 的特征子空间内再作 Schmidt 正交化后才能构成正交矩阵 <span class="tex-math">P</span>）</span>令 <span class="tex-math">P = (x_1, x_2, x_3)</span>，则 <span class="tex-math tex-display">AP = P \begin{pmatrix}
      5 &amp; 0 &amp; 0 \\
      0 &amp; 5 &amp; 0 \\
      0 &amp; 0 &amp; -4
    \end{pmatrix},</span> 即 <span class="tex-math tex-display">A = P \begin{pmatrix}
      5 &amp; 0 &amp; 0 \\
      0 &amp; 5 &amp; 0 \\
      0 &amp; 0 &amp; -4
    \end{pmatrix} P^T.</span> 所以经过正交变换 <span class="tex-math">\tilde{x} = P^T x</span> 后，二次型就变成了标准型 <span class="tex-math">g(y_1, y_2, y_3) = 5y_1^2 + 5y_2^2 - 4y_3^2</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">Q(x_1, x_2, x_3) = 1</span> 在三维直角坐标系里表示的曲面是单叶双曲面。</p>
</dd>
</dl>
</dd>
</dl>
</div>
