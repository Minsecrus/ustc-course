---
title: "2017 年秋季学期线性代数 B1 期末试卷"
---

# 2017 年秋季学期线性代数 B1 期末试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-b1/2017-fall-final-answers) / [试题+答案](/math/linear-algebra-b1/2017-fall-final-with-answers) · [下载 PDF（52 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2017-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2017-fall-final/2017-fall-final.tex)

</div>

## 一、填空题（每题 5 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>矩阵 <span class="tex-math">\begin{pmatrix} 1 &amp; a \\ 0 &amp; 1 \end{pmatrix}^{2018} = \underline{\hspace{2cm}}</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若方阵 <span class="tex-math">A = (a_{ij})_{3\times 3}</span> 的特征值为 <span class="tex-math">1, 2, 3</span>．设 <span class="tex-math">A_{ii}</span> 为 <span class="tex-math">a_{ii}</span> 的代数余子式，<span class="tex-math">i = 1, 2, 3</span>，则 <span class="tex-math">A_{11} + A_{22} + A_{33} = \underline{\hspace{2cm}}</span>．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 (I) <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span>；(II) <span class="tex-math">\beta_1, \beta_2, \beta_3</span> 是线性空间 <span class="tex-math">V</span> 的两组基，且 <span class="tex-math">\beta_1 = \alpha_1</span>，<span class="tex-math">\beta_2 = \alpha_1 + \alpha_2</span>，<span class="tex-math">\beta_3 = \alpha_1 + 2\alpha_2 + \alpha_3</span>．如果向量 <span class="tex-math">\alpha</span> 在基 (I) 下的坐标为 <span class="tex-math">(1, -1, 1)</span>，则在基 (II) 下的坐标为 <span class="tex-math">\underline{\hspace{2cm}}</span>．</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设矩阵 <span class="tex-math">\begin{pmatrix} -2 &amp; 0 &amp; 0 \\ 2 &amp; a &amp; 2 \\ 3 &amp; 1 &amp; 1 \end{pmatrix}</span> 相似于矩阵 <span class="tex-math">\operatorname{diag}(-1, 2, b)</span>，则 <span class="tex-math">b = \underline{\hspace{2cm}}</span>．</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>方程 <span class="tex-math">x_1^2 + x_2^2 - 2x_3^2 - 2x_1 x_2 + 4x_1 x_3 + 4x_2 x_3 = 1</span> 所表示的二次曲面类型为 <span class="tex-math">\underline{\hspace{2cm}}</span>．</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 &amp; 1 \\ 0 &amp; 2 &amp; 0 \\ 1 &amp; 0 &amp; 1 \end{pmatrix}</span>，<span class="tex-math">B = (tI_3 + A)^2</span>，<span class="tex-math">t \in \mathbb{R}</span>，则 <span class="tex-math">B</span> 正定当且仅当 <span class="tex-math">t</span> 满足 <span class="tex-math">\underline{\hspace{2cm}}</span>．</p>
</dd>
</dl>
</div>

## 二、判断题（每题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>矩阵 <span class="tex-math">\begin{pmatrix} 1 &amp; 2 &amp; 3 \\ 0 &amp; 4 &amp; 5 \\ 0 &amp; 0 &amp; 6 \end{pmatrix}</span> 不相似于矩阵 <span class="tex-math">\begin{pmatrix} 6 &amp; 7 &amp; 8 \\ 0 &amp; 1 &amp; 9 \\ 0 &amp; 0 &amp; 4 \end{pmatrix}</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">0</span> 是矩阵 <span class="tex-math">A</span> 的特征值，则 <span class="tex-math">A</span> 一定不可逆．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^n</span> 中，<span class="tex-math">\alpha_1, \dots, \alpha_{n-1}</span> 为正交向量组．如果 <span class="tex-math">\beta, \alpha_1, \dots, \alpha_{n-1}</span> 线性无关，且 <span class="tex-math">\gamma, \alpha_1, \dots, \alpha_{n-1}</span> 也线性无关，则有 <span class="tex-math">\beta, \gamma</span> 线性相关．</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>若 <span class="tex-math">A</span> 正定，则 <span class="tex-math">A</span> 的主对角线上的元素均为正实数．</p>
</dd>
</dl>
</div>

## 三、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">f</span> 是 <span class="tex-math">\mathbb{R}^{2\times 2}</span> 上的变换：<span class="tex-math">f(X) = AX - XA</span>，<span class="tex-math">\forall X \in \mathbb{R}^{2\times 2}</span>，<span class="tex-math">A = \begin{pmatrix} 1 &amp; 2 \\ 3 &amp; 4 \end{pmatrix}</span>．（16分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证：<span class="tex-math">f</span> 是 <span class="tex-math">\mathbb{R}^{2\times 2}</span> 上的线性变换．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求出 <span class="tex-math">f</span> 在基 <span class="tex-math">E_{11}, E_{12}, E_{21}, E_{22}</span> 下的矩阵．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">W = \{X \in \mathbb{R}^{2\times 2} \mid f(X) = 0\}</span>．</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^4</span> 的内积为 <span class="tex-math">(X, Y) = \sum_{i=1}^4 x_i y_i</span>，<span class="tex-math">\forall X = (x_1, x_2, x_3, x_4),\, Y = (y_1, y_2, y_3, y_4) \in \mathbb{R}^4</span>．请将下列向量化为 <span class="tex-math">\mathbb{R}^4</span> 在该内积下的一组标准正交基：<span class="tex-math">\alpha_1 = (1, 1, 0, 0)</span>，<span class="tex-math">\alpha_2 = (1, 0, 1, 0)</span>，<span class="tex-math">\alpha_3 = (-1, 0, 0, 1)</span>，<span class="tex-math">\alpha_4 = (1, -1, -1, 1)</span>．（10分）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>已知三阶实对称矩阵 <span class="tex-math">A</span> 的特征值为 <span class="tex-math">1, 2, 3</span>，并且有 <span class="tex-math">\alpha_1 = (-1, -1, 1)^T</span>，<span class="tex-math">\alpha_2 = (1, -2, -1)^T</span> 分别为属于特征值 <span class="tex-math">1</span> 和 <span class="tex-math">2</span> 的特征向量．（16分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">A</span> 的属于特征值 <span class="tex-math">3</span> 的特征向量的全体．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求矩阵 <span class="tex-math">A</span>．</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">A = (a_{ij})</span> 为正定矩阵，<span class="tex-math">d_{n-1}</span> 是 <span class="tex-math">A</span> 的 <span class="tex-math">n - 1</span> 阶顺序主子式．证明：<span class="tex-math">\det A \leqslant a_{nn} d_{n-1}</span>．（8分）</p>
</dd>
</dl>
</div>
