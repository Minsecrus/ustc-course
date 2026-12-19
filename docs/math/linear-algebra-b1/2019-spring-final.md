---
title: "2019 年春季学期线性代数 B1 期末试卷"
---

# 2019 年春季学期线性代数 B1 期末试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-b1/2019-spring-final-answers) / [试题+答案](/math/linear-algebra-b1/2019-spring-final-with-answers) · [下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2019-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2019-spring-final/2019-spring-final.tex)

</div>

## 一、填空题（每题 5 分，共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 是 <span class="tex-math">\mathbb{R}^3</span> 的一组基，则由基 <span class="tex-math">\alpha_1, \frac{1}{2}\alpha_2, \frac{1}{3}a_3</span><span class="exam-errata">（勘误：原文作 <span class="tex-math">a_3</span>，应为 <span class="tex-math">\alpha_3</span>）</span>到 <span class="tex-math">\alpha_1 + \alpha_2, \alpha_2 + \alpha_3, \alpha_3 + \alpha_1</span> 的过渡矩阵为 <span class="tex-math">\underline{\hspace{2.5cm}}</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^3</span> 上的线性变换 <span class="tex-math">\mathscr{A}</span> 在基 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 下的矩阵为 <span class="tex-math">\operatorname{diag}(1, 2, 3)</span>，则 <span class="tex-math">\mathscr{A}</span> 在基 <span class="tex-math">\alpha_1, \alpha_2 - \alpha_3, \alpha_3</span> 下的矩阵为 <span class="tex-math">\underline{\hspace{2.5cm}}</span>．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若矩阵 <span class="tex-math tex-display">\begin{pmatrix}
3 &amp; 0 &amp; 0 \\
0 &amp; 0 &amp; 1 \\
0 &amp; 1 &amp; x
\end{pmatrix}
\quad\text{与}\quad
\begin{pmatrix}
-1 &amp; 0 &amp; 0 \\
0 &amp; y &amp; 0 \\
0 &amp; 0 &amp; 1
\end{pmatrix}</span> 相似，则 <span class="tex-math">x = \underline{\hspace{1.5cm}}</span>，<span class="tex-math">y = \underline{\hspace{1.5cm}}</span>．</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>若实的正交矩阵 <span class="tex-math">A</span> 的每个元素都是 <span class="tex-math">\pm \frac{1}{2n}</span>，其中 <span class="tex-math">n \in \mathbb{N}^*</span>，则 <span class="tex-math">A</span> 的阶数为 <span class="tex-math">\underline{\hspace{2cm}}</span>．</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>若实二次型 <span class="tex-math">Q(x_1, x_2, x_3) = tx_1^2 + 2x_2^2 + 2x_3^2 + 2\sqrt{2}x_1x_2 + 2(t - 1)x_1x_3</span> 正定，则参数 <span class="tex-math">t</span> 满足 <span class="tex-math">\underline{\hspace{2.5cm}}</span>．</p>
</dd>
</dl>
</div>

## 二、判断题（每题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">n</span> 阶方阵 <span class="tex-math">A_1, A_2, B_1, B_2</span> 满足相似等价关系 <span class="tex-math">A_1 \sim B_1, A_2 \sim B_2</span>，则 <span class="tex-math">A_1 + A_2 \sim B_1 + B_2</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若两个同阶实对称矩阵具有相同的特征多项式，则这两个方阵相似．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>在实 <span class="tex-math">\mathbb{R}^{m\times n}</span> 上定义 <span class="tex-math">(A, B) = \mathrm{tr}(A^{\mathrm{T}} B)</span>，则 <span class="tex-math">(\,,\,)</span> 是 <span class="tex-math">\mathbb{R}^{m\times n}</span> 上的一个内积．</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>矩阵 <span class="tex-math tex-display">\begin{pmatrix}
0 &amp; 0 &amp; 0 &amp; 1 \\
0 &amp; 0 &amp; 1 &amp; 0 \\
0 &amp; 1 &amp; 0 &amp; 0 \\
1 &amp; 0 &amp; 0 &amp; 0
\end{pmatrix}</span> 与 <span class="tex-math">4</span> 阶单位阵相合．</p>
</dd>
</dl>
</div>

## 三、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>给定 <span class="tex-math">4</span> 阶方阵 <span class="tex-math">A = (\alpha_1, \alpha_2, \alpha_3, \alpha_4)</span>，其中 <span class="tex-math">\alpha_i</span> 为 <span class="tex-math">4</span> 维列向量，<span class="tex-math">i = 1, 2, 3, 4</span>，且 <span class="tex-math">\alpha_1, \alpha_2</span> 线性无关．若 <span class="tex-math">\alpha_1 = \alpha_2 + \alpha_3 = 3\alpha_3 + \alpha_4</span>，且 <span class="tex-math">\beta = \alpha_1 + \alpha_2 + \alpha_3 + \alpha_4</span>，求非齐次线性方程组 <span class="tex-math">Ax = \beta</span> 的通解．（14分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设实二次型 <span class="tex-math">Q(x, y, z) = -2x^2 + y^2 + z^2 + 4xy + 4xz + 8xz</span><span class="exam-errata">（勘误：由解答知末项应为 <span class="tex-math">8yz</span>）</span>．（18分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>利用正交变换将该二次型化为标准型，并写出相应的正交变换矩阵．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>判断 <span class="tex-math">Q(x, y, z) = -1</span> 在三维直角坐标系里所表示的曲面的类型．</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>证明：<span class="tex-math">n</span> 阶全 <span class="tex-math">1</span> 方阵 <span class="tex-math tex-display">\begin{pmatrix}
1 &amp; 1 &amp; \cdots &amp; 1 \\
1 &amp; 1 &amp; \cdots &amp; 1 \\
\vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
1 &amp; 1 &amp; \cdots &amp; 1 \\
1 &amp; 1 &amp; \cdots &amp; 1
\end{pmatrix}</span> 与同阶方阵 <span class="tex-math tex-display">\begin{pmatrix}
n &amp; 0 &amp; \cdots &amp; 0 \\
n - 1 &amp; 0 &amp; \cdots &amp; 0 \\
\vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
2 &amp; 0 &amp; \cdots &amp; 0 \\
1 &amp; 0 &amp; \cdots &amp; 0
\end{pmatrix}</span> 相似．（13分）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">V</span> 为 <span class="tex-math">n</span> 维欧式空间，<span class="tex-math">\alpha_1, \cdots, \alpha_s \in V</span>，对于 <span class="tex-math">s</span> 阶矩阵 <span class="tex-math">A = (a_{ij})_{s\times s}</span>，其中 <span class="tex-math">a_{ij} = (\alpha_i, \alpha_j)</span>，证明：矩阵 <span class="tex-math">A</span> 的秩等于向量组 <span class="tex-math">\alpha_1, \cdots, \alpha_s</span> 的秩．（10分）</p>
</dd>
</dl>
</div>
