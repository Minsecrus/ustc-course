---
title: "2023 年春季学期线性代数 B1 期末试卷（A 卷）"
---

# 2023 年春季学期线性代数 B1 期末试卷（A 卷）

<div class="exam-links">

[下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2023-spring-final-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2023-spring-final-a/2023-spring-final-a.tex)

</div>

## 一、填空题：本题共 6 小题，每题 5 分，共 30 分。

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求 <span class="tex-math">\begin{pmatrix} 30 &amp; 20 \\ 11 &amp; 4 \end{pmatrix} \in \mathbb{R}^{2 \times 2}</span> 在基 <span class="tex-math">\begin{pmatrix} 4 &amp; 3 \\ 2 &amp; 1 \end{pmatrix}</span>, <span class="tex-math">\begin{pmatrix} 3 &amp; 2 \\ 1 &amp; 0 \end{pmatrix}</span>, <span class="tex-math">\begin{pmatrix} 2 &amp; 1 \\ 0 &amp; 0 \end{pmatrix}</span>, <span class="tex-math">\begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix}</span> 下的坐标 <span class="blank"></span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若方阵 <span class="tex-math">A</span> 的特征多项式为 <span class="tex-math">(\lambda - 1)(\lambda + 2)^2</span>，则 <span class="tex-math">A^2 + A + I</span> 的行列式为 <span class="blank"></span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\begin{pmatrix} 0 &amp; -2 \\ 1 &amp; 3 \end{pmatrix}^{2023} =</span> <span class="blank"></span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>二次型 <span class="tex-math">Q(x_1, x_2, x_3) = x_1^2 + 2x_2^2 + 3x_3^2 - 4x_1 x_2 - 4x_2 x_3</span> 的规范形为 <span class="blank"></span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>平面 <span class="tex-math">\mathbb{R}^2</span> 上的线性变换 <span class="tex-math">\mathcal{A} \colon \begin{pmatrix} x \\ y \end{pmatrix} \mapsto \begin{pmatrix} 3 &amp; \sqrt{2} \\ \sqrt{2} &amp; 2 \end{pmatrix} \begin{pmatrix} x \\ y \end{pmatrix}</span> 将单位圆 <span class="tex-math">C</span> 变成椭圆 <span class="tex-math">E</span>，则椭圆的面积为 <span class="blank"></span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>若线性变换在某组基下的矩阵为 <span class="tex-math">\begin{pmatrix} -1 &amp; -1 &amp; x \\ 0 &amp; 1 &amp; 0 \\ 2 &amp; 1 &amp; 4 \end{pmatrix}</span>，在另一组基下矩阵为 <span class="tex-math">\begin{pmatrix} 1 &amp; &amp; \\ &amp; 2 &amp; \\ &amp; &amp; y \end{pmatrix}</span>，则 <span class="tex-math">x</span> 与 <span class="tex-math">y</span> 分别为 <span class="blank"></span>。</p>
</dd>
</dl>
</div>

## 二、判断题：本题共 4 小题，每题 5 分，共 20 分。

<div class="exam-body" v-pre>
<p>判断下面的说法是否正确，并简要说明理由或者举出反例。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>欧氏空间上的正交变换在任一组基下的矩阵为正交矩阵。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>实数域上的 <span class="tex-math">n</span> 阶对称矩阵一定有 <span class="tex-math">n</span> 个线性无关的特征向量。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathcal{A}</span> 为 <span class="tex-math">\mathbb{R}^2</span> 上正交变换。若 <span class="tex-math">\mathcal{A}</span> 为第二类正交变换则它的迹为零。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>若 <span class="tex-math">A, B</span> 是 <span class="tex-math">n</span> 阶实对称正定矩阵，则 <span class="tex-math">A + B</span> 也是正定矩阵。</p>
</dd>
</dl>
</div>

## 三、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 为线性无关的 3 维列向量，<span class="tex-math">\mathcal{A}</span> 为 <span class="tex-math">\mathbb{R}^3</span> 上线性变换，满足 <span class="tex-math tex-display">\begin{align*}
  \mathcal{A}(\alpha_1) &amp;= 5\alpha_1 - 2\alpha_2 + 2\alpha_3, \\
  \mathcal{A}(\alpha_2) &amp;= \alpha_1 + 2\alpha_2 + \alpha_3, \\
  \mathcal{A}(\alpha_3) &amp;= -2\alpha_1 + 2\alpha_2 + \alpha_3.
\end{align*}</span> 求 <span class="tex-math">\mathcal{A}</span> 的特征值和特征向量。</p>
</div>

## 四、（16 分）

<div class="exam-body" v-pre>
<p>设二次型 <span class="tex-math tex-display">Q(x_1, x_2, x_3) = 2x_1^2 + 3x_2^2 + 3x_3^2 + 2x_1 x_2 + t x_2 x_3 + t x_1 x_3.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求参数 <span class="tex-math">t</span> 满足什么条件时，该二次型正定？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>当 <span class="tex-math">t = 2</span> 时，请用正交变换将二次曲面 <span class="tex-math">Q(x_1, x_2, x_3) = 1</span> 化为标准方程，并判断二次曲面类型。</p>
</dd>
</dl>
</div>

## 五、（14 分）

<div class="exam-body" v-pre>
<p>考虑实线性空间 <span class="tex-math">V = \mathbb{R}^3</span>，对于任意的 <span class="tex-math">x, y \in V</span>，定义 <span class="tex-math tex-display">(x, y) = x^T \begin{pmatrix} 3 &amp; 1 &amp; 1 \\ 1 &amp; 3 &amp; 1 \\ 1 &amp; 1 &amp; 3 \end{pmatrix} y</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明上述定义给出了 <span class="tex-math">V</span> 上的一个内积。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用 Schmidt 正交化从基向量组 <span class="tex-math">(1, 0, 0)^T, (1, 0, 1)^T, (0, 1, 1)^T</span> 构造一组标准正交基。</p>
</dd>
</dl>
</div>

## 六、(10 分)

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">L = nI_n - J_n</span>，这里 <span class="tex-math">I_n</span> 表示 <span class="tex-math">n</span> 阶单位阵，<span class="tex-math">J_n</span> 表示所有元素全为 <span class="tex-math">1</span> 的 <span class="tex-math">n</span> 阶方阵.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">0</span> 是 <span class="tex-math">L</span> 的一个特征值，并求其对应的特征向量.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：<span class="tex-math">L</span> 是半正定矩阵.</p>
</dd>
</dl>
</div>
