---
title: "2017 年秋季学期微分方程 I 期中试卷"
---

# 2017 年秋季学期微分方程 I 期中试卷

<div class="exam-links">

[下载 PDF（47 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/ode-and-pde/pdf/2017-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/ode-and-pde/latex/2017-fall-midterm/2017-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<p>本试卷共四个大题，满分 120 分.</p>
</div>

## 一、求解下列方程通解（每题 12 分，共 72 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">(ye^x + 2e^x + y^2)\,\mathrm{d}x + (e^x + 2xy)\,\mathrm{d}y = 0.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{\mathrm{d}y}{\mathrm{d}x} + y\tan x = \sin(2x).</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">y' = \cos(x - y).</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\left(3x + \dfrac{6}{y}\right)\mathrm{d}x + \left(\dfrac{x^2}{y} + \dfrac{3y}{x}\right)\mathrm{d}y = 0.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{\mathrm{d}\bm{x}}{\mathrm{d}t} = A\bm{x}</span>，其中 <span class="tex-math">A = \begin{pmatrix} -1 &amp; 1 &amp; 0 \\ 0 &amp; -1 &amp; 0 \\ 1 &amp; 0 &amp; -4 \end{pmatrix}.</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">y'' + y' - 2y = 2x.</span></p>
</dd>
</dl>
</div>

## 二、（15 分）

<div class="exam-body" v-pre>
<p>考虑方程 <span class="tex-math">\frac{\mathrm{d}y}{\mathrm{d}x} = f(y)</span>，其中 <span class="tex-math">f</span> 为 <span class="tex-math">\mathbb{R}</span> 上连续可微函数. 试证明：如果 <span class="tex-math">y = \phi(x)</span> 为此方程的一个解且存在 <span class="tex-math">T \in \mathbb{R}</span> 使得 <span class="tex-math">\phi(T) = \phi(0)</span>，则 <span class="tex-math">\phi(t) \equiv \phi(0)</span>，<span class="tex-math">\forall t \in \mathbb{R}</span>.</p>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<p>判定方程 <span class="tex-math tex-display">\begin{cases}
    \dfrac{\mathrm{d}x}{\mathrm{d}t} = y, \\[10pt]
    \dfrac{\mathrm{d}y}{\mathrm{d}t} = -y^2 - \sin x,
  \end{cases}</span> 的平衡点 <span class="tex-math">(0,0)</span> 和 <span class="tex-math">(\pi,0)</span> 的正向稳定性并说明理由.</p>
</div>

## 四、（18 分）

<div class="exam-body" v-pre>
<p>考察 <span class="tex-math">n</span> 阶非常系数线性齐次方程组的初值问题 <span class="tex-math tex-display">\begin{cases}
    \dfrac{\mathrm{d}\bm{x}}{\mathrm{d}t} = A(t)\bm{x}, \\[10pt]
    \bm{x}(0) = \bm{x}^0.
  \end{cases}</span> 这里 <span class="tex-math">A(t) = (a_{ij}(t))_{n\times n}</span> 且 <span class="tex-math">a_{ij}:\mathbb{R}\to\mathbb{R}</span> 连续有界. 试证明：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>如果 <span class="tex-math">a_{ij}(t) \ge 0</span>，<span class="tex-math">\forall i,j = 1,2,\cdots,n</span>，并且 <span class="tex-math">\bm{x}^0 = (x_1^0, x_2^0, \cdots, x_n^0) \in \mathbb{R}_+^n</span> 即 <span class="tex-math">x_i^0 \ge 0</span>，<span class="tex-math">\forall i = 1,2,\cdots,n</span>，则 <span class="tex-math">\bm{x}(t) \in \mathbb{R}_+^n</span>，<span class="tex-math">\forall t \ge 0</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>如果对任意的 <span class="tex-math">i,j = 1,2,\cdots,n</span> 且 <span class="tex-math">i \ne j</span> 有 <span class="tex-math">a_{ij}(t) \ge 0</span>，并且 <span class="tex-math">\bm{x}^0 = (x_1^0, x_2^0, \cdots, x_n^0) \in \mathbb{R}_+^n</span>，则 <span class="tex-math">\bm{x}(t) \in \mathbb{R}_+^n</span>，<span class="tex-math">\forall t \ge 0</span>.</p>
</dd>
</dl>
</div>
