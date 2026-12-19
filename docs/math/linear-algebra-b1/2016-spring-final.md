---
title: "2016 年春季学期线性代数 B1 期末试卷"
---

# 2016 年春季学期线性代数 B1 期末试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-b1/2016-spring-final-answers) / [试题+答案](/math/linear-algebra-b1/2016-spring-final-with-answers) · [下载 PDF（54 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2016-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2016-spring-final/2016-spring-final.tex)

</div>

## 一、填空题（每题 5 分，共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^3</span> 上的线性变换 <span class="tex-math">\mathcal{A}</span> 把 <span class="tex-math">\alpha_1 = (1, 2, 3)^T,\, \alpha_2 = (0, 1, 1)^T,\, \alpha_3 = (0, 0, 1)^T</span> 分别变换为 <span class="tex-math">\beta_1 = (-1, 1, 6)^T,\, \beta_2 = (-1, 1, 2)^T,\, \beta_3 = (0, -1, 2)^T</span>，则 <span class="tex-math">\mathcal{A}</span> 在基 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 下的矩阵为 <span class="blank"></span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3, \alpha_4</span> 是四维欧氏空间 <span class="tex-math">V</span> 的一组标准正交基，则 <span class="tex-math">\alpha = \alpha_1 + \alpha_2 + \alpha_3 + \alpha_4</span> 与 <span class="tex-math">\beta = \alpha_1 + \alpha_2 + \alpha_3 - \alpha_4</span> 的夹角为 <span class="blank"></span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设方阵 <span class="tex-math">A</span> 满足 <span class="tex-math">A^2 = 0</span>，<span class="tex-math">I</span> 为同阶单位阵，则 <span class="tex-math">\det(I + A) = \underline{\hspace{2cm}}</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>方阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 &amp; 0 \\ 0 &amp; 2 &amp; 1 \\ 0 &amp; 0 &amp; 3 \end{pmatrix}</span> 的相似标准型为 <span class="blank"></span>．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>实二次型 <span class="tex-math">Q(x_1, x_2, x_3) = x_1^2 + ax_2^2 + 2x_3^2 - 2x_1 x_2 + 2x_1 x_3 + 2x_2 x_3</span> 正定的充要条件是实数 <span class="tex-math">a</span> 满足 <span class="blank"></span>．</p>
</dd>
</dl>
</div>

## 二、判断题（每题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathcal{A}</span> 是线性空间 <span class="tex-math">V</span> 上的线性变换，<span class="tex-math">\lambda</span> 是 <span class="tex-math">\mathcal{A}</span> 的特征值，则对应 <span class="tex-math">\lambda</span> 的特征向量全体（加上零向量）是 <span class="tex-math">V</span> 的子空间．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha_1, \cdots, \alpha_m</span> 是欧氏空间 <span class="tex-math">V</span> 的一组非零正交向量组，则 <span class="tex-math">\alpha_1, \cdots, \alpha_m</span> 线性无关．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 是实对称方阵，<span class="tex-math">I</span> 是同阶单位阵，则当 <span class="tex-math">t &gt; 0</span> 时，<span class="tex-math">A + tI</span> 正定．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">A \in \mathbb{R}^{m \times n}</span>，则齐次线性方程组 <span class="tex-math">Ax = 0</span> 与 <span class="tex-math">A^T Ax = 0</span> 同解．</p>
</dd>
</dl>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 2 &amp; 0 \\ 1 &amp; -2 &amp; 1 \\ 0 &amp; 2 &amp; 1 \end{pmatrix}</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求可逆矩阵 <span class="tex-math">T</span>，使得 <span class="tex-math">T^{-1} AT</span> 为对角阵；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">A^n,\, n \in \mathbb{N}^*</span>．</p>
</dd>
</dl>
</div>

## 四、（17 分）

<div class="exam-body" v-pre>
<p>在 <span class="tex-math">\mathbb{R}^3</span> 中，给定向量组 <span class="tex-math">\alpha_1 = (1, 1, 1),\, \alpha_2 = (0, 1, 1),\, \alpha_3 = (0, 0, 1)</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>将向量组 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 经过 Schmidt 正交化为一组标准正交基 <span class="tex-math">e_1, e_2, e_3</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>令 <span class="tex-math">A</span> 是以 <span class="tex-math">e_1, e_2, e_3</span> 为行构成的三阶方阵，定义 <span class="tex-math">\mathbb{R}^3</span> 上的线性变换 <span class="tex-math">\mathcal{A}x := Ax,\, x \in \mathbb{R}^3</span>．证明：<span class="tex-math">\mathcal{A}</span> 是绕某一轴线的旋转变换，并求该旋转轴．</p>
</dd>
</dl>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>给定直角坐标系中二次曲面的方程 <span class="tex-math">xy + 2xz + 2y + 2z - 1 = 0</span>．通过变量的线性变换及坐标系的平移将其化为标准型，并确定该二次曲面的类型．</p>
</div>

## 六、（8 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n</span> 阶实对称方阵 <span class="tex-math">A</span> 满足 <span class="tex-math">A^2 = I</span>，证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>存在正交方阵 <span class="tex-math">P</span>，使得 <span class="tex-math">A = P\operatorname{diag}(I_r, -I_{n-r})P^{-1}</span>，这里 <span class="tex-math">0 \leqslant r \leqslant n</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>存在实对称方阵 <span class="tex-math">B</span>，使得 <span class="tex-math">I + A = B^2</span>．</p>
</dd>
</dl>
</div>
