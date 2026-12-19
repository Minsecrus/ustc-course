---
title: "2022 年秋季学期线性代数 B1 期中试卷"
---

# 2022 年秋季学期线性代数 B1 期中试卷

<div class="exam-links">

[下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2022-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2022-fall-midterm/2022-fall-midterm.tex)

</div>

## 一、填空题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出向量组 <span class="tex-math">\alpha_1 = \begin{pmatrix} 2 \\ 8 \\ 4 \end{pmatrix}</span>，<span class="tex-math">\alpha_2 = \begin{pmatrix} -1 \\ -9 \\ 3 \end{pmatrix}</span>，<span class="tex-math">\alpha_3 = \begin{pmatrix} 1 \\ 8 \\ -2 \end{pmatrix}</span>，<span class="tex-math">\alpha_4 = \begin{pmatrix} 1 \\ 3 \\ 3 \end{pmatrix}</span>，<span class="tex-math">\alpha_5 = \begin{pmatrix} -2 \\ 1 \\ -4 \end{pmatrix}</span> 的一个极大线性无关组：<span class="blank"></span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>行列式 <span class="tex-math tex-display">\begin{vmatrix}
-3 &amp; x &amp; 7 &amp; x \\
1 &amp; x &amp; 5 &amp; -1 \\
4 &amp; 3 &amp; -x &amp; 1 \\
2x &amp; -1 &amp; 1 &amp; x
\end{vmatrix}</span> 的完全展开式中，<span class="tex-math">x^4</span> 项的系数为：<span class="blank"></span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>已知 <span class="tex-math">A^* = \begin{pmatrix} 1 &amp; -2 &amp; 1 \\ 0 &amp; 2 &amp; -2 \\ -1 &amp; 2 &amp; 1 \end{pmatrix}</span>，则 <span class="tex-math">A = \underline{\hspace{3cm}}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">B, C, D</span> 均为 <span class="tex-math">n</span> 阶方阵，且 <span class="tex-math">B, C</span> 可逆，则 <span class="tex-math">M = \begin{pmatrix} O &amp; B \\ C &amp; D \end{pmatrix}</span> 也可逆，且 <span class="tex-math">M^{-1} = \underline{\hspace{3cm}}</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 &amp; 2 &amp; 2 \\ 0 &amp; 2 &amp; 1 &amp; 5 \\ 2 &amp; 0 &amp; 3 &amp; -1 \end{pmatrix}</span>，则集合 <span class="tex-math">V = \{B \in \mathbb{R}^{4\times 4} \mid AB = O\}</span> 是 <span class="tex-math">\mathbb{R}^{4\times 4}</span> 的子空间，子空间的维数 <span class="tex-math">\dim V = \underline{\hspace{2.5cm}}</span></p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>将 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 2 &amp; 3 &amp; 4 \\ 1 &amp; 0 &amp; 1 &amp; 2 \\ 3 &amp; -2 &amp; 4 &amp; 8 \\ 1 &amp; 2 &amp; 0 &amp; -5 \end{pmatrix}</span> 分解成矩阵乘积 <span class="tex-math">A = LU</span>，其中 <span class="tex-math">L</span> 为下三角方阵，<span class="tex-math">U</span> 为上三角方阵，且主对角线上的元素为 <span class="tex-math">1</span> 或 <span class="tex-math">0</span>，则 <span class="tex-math">L = \underline{\hspace{2.5cm}}</span>，<span class="tex-math">U = \underline{\hspace{2.5cm}}</span></p>
</dd>
</dl>
</div>

## 二、判断题（正确的简单说明理由，错误的举出反例）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 是 <span class="tex-math">Ax = 0</span> 的一个基础解系，则 <span class="tex-math">\alpha_1 + \alpha_2 - \alpha_3,\ \alpha_1 + \alpha_2 + 5\alpha_3,\ 4\alpha_1 + \alpha_2 - 2\alpha_3</span> 也是该方程组的基础解系．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">A, B</span> 都是 <span class="tex-math">n</span> 阶方阵，则 <span class="tex-math">\begin{vmatrix} A &amp; B \\ B &amp; A \end{vmatrix} = |A + B|\,|A - B|</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">A, B \in \mathbb{R}^{n\times n}</span>，若线性方程组 <span class="tex-math">Ax = 0</span> 与 <span class="tex-math">Bx = 0</span> 同解，则 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 的列向量组等价．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">A \in \mathbb{R}^{n\times n}</span>，满足 <span class="tex-math">AA^T = A^2</span>，则 <span class="tex-math">A</span> 为对称矩阵．</p>
</dd>
</dl>
</div>

## 三、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>考虑线性方程组 <span class="tex-math tex-display">\begin{cases}
x_1 + 2x_2 - x_3 + 4x_4 = 2, \\
2x_1 + 3x_2 - x_3 + 2x_4 = 1, \\
x_1 + 4x_2 - 3x_3 + 16x_4 = a.
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>根据 <span class="tex-math">a</span> 的取值，讨论方程组解的情况．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>有解时，求出方程组的通解．</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>计算 <span class="tex-math">n</span> 阶行列式 <span class="tex-math tex-display">\begin{vmatrix}
x_1 - a_1 &amp; x_2 &amp; x_3 &amp; \cdots &amp; x_n \\
x_1 &amp; x_2 - a_2 &amp; x_3 &amp; \cdots &amp; x_n \\
\vdots &amp; \vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
x_1 &amp; x_2 &amp; x_3 &amp; \cdots &amp; x_n - a_n
\end{vmatrix},</span> 其中 <span class="tex-math">a_1 a_2 \cdots a_n \neq 0</span>．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>考虑 <span class="tex-math">\mathbb{R}^{2\times 2}</span> 中的两组基 <span class="tex-math tex-display">\begin{align*}
\Gamma_1 &amp;: A_1 = \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix},\quad A_2 = \begin{pmatrix} 1 &amp; 2 \\ 0 &amp; 0 \end{pmatrix},\quad A_3 = \begin{pmatrix} 1 &amp; 2 \\ 3 &amp; 0 \end{pmatrix},\quad A_1 = \begin{pmatrix} 1 &amp; 2 \\ 3 &amp; 4 \end{pmatrix} \\
\Gamma_2 &amp;: B_1 = \begin{pmatrix} 0 &amp; 1 \\ 1 &amp; 1 \end{pmatrix},\quad B_2 = \begin{pmatrix} 1 &amp; 0 \\ 1 &amp; 1 \end{pmatrix},\quad B_3 = \begin{pmatrix} 1 &amp; 1 \\ 0 &amp; 1 \end{pmatrix},\quad B_4 = \begin{pmatrix} 1 &amp; 1 \\ 1 &amp; 0 \end{pmatrix}.
\end{align*}</span> <span class="exam-errata">（勘误：<span class="tex-math">\Gamma_1</span> 中第四个矩阵标作 <span class="tex-math">A_1</span>，应为 <span class="tex-math">A_4</span>）</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\Gamma_1</span> 到 <span class="tex-math">\Gamma_2</span> 的过渡矩阵．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>已知 <span class="tex-math">C \in \mathbb{R}^{2\times 2}</span> 在 <span class="tex-math">\Gamma_2</span> 下的坐标是 <span class="tex-math">(1, 1, 1, 1)^T</span>，求 <span class="tex-math">C</span> 在 <span class="tex-math">\Gamma_1</span> 下的坐标．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求所有的 <span class="tex-math">D \in \mathbb{R}^{2\times 2}</span>，使得 <span class="tex-math">D</span> 在 <span class="tex-math">\Gamma_1</span> 和 <span class="tex-math">\Gamma_2</span> 下的坐标相同．</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>已知 <span class="tex-math">A \in \mathbb{R}^{m\times n}</span>，<span class="tex-math">m \leqslant n</span>，<span class="tex-math">\operatorname{rank}(A) = r</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：存在 <span class="tex-math">B \in \mathbb{R}^{m\times n}</span><span class="exam-errata">（勘误：应为 <span class="tex-math">B \in \mathbb{R}^{n\times m}</span>）</span>，满足 <span class="tex-math">AB = O</span>，<span class="tex-math">BA = O</span>，<span class="tex-math">\operatorname{rank}(B) = m - r</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 &amp; 2 &amp; 2 \\ 0 &amp; 2 &amp; 1 &amp; 5 \\ 2 &amp; 0 &amp; 3 &amp; -1 \end{pmatrix}</span>．求一个满足 (1) 中条件的 <span class="tex-math">B</span>．</p>
</dd>
</dl>
</dd>
</dl>
</div>
