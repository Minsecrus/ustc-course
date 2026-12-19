---
title: "2026 年秋季学期线性代数 B1 期中试卷及参考解答"
---

# 2026 年秋季学期线性代数 B1 期中试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2026-fall-midterm) / [答案](/math/linear-algebra-b1/2026-fall-midterm-answers) / **试题+答案** · [下载 PDF（90 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2026-fall-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2026-fall-midterm/2026-fall-midterm.tex)

</div>

## 一、（8 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\alpha, \beta, \gamma</span> 为 <span class="tex-math">3</span> 维列向量. 已知 <span class="tex-math">\det(\alpha, \beta, \gamma) = 5</span>, 计算 <span class="tex-math">\det(2\alpha - \beta, -\alpha + 2\beta - \gamma, \beta + 3\gamma)</span> 的值.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
  &amp;\det(2\alpha - \beta, -\alpha + 2\beta - \gamma, \beta + 3\gamma) \\
  ={}&amp;\det(2\alpha, 2\beta, 3\gamma) + \det(2\alpha, -\gamma, \beta) + \det(-\beta, -\alpha, 3\gamma) \\
  ={}&amp;12\det(\alpha, \beta, \gamma) - 2\det(\alpha, \gamma, \beta) + 3\det(\beta, \alpha, \gamma) \\
  ={}&amp;12\det(\alpha, \beta, \gamma) + 2\det(\alpha, \beta, \gamma) - 3\det(\alpha, \beta, \gamma) \\
  ={}&amp;11\det(\alpha, \beta, \gamma) \\
  ={}&amp;55.
\end{align*}</span></p>
</div>

## 二、（14 分）

<div class="exam-body" v-pre>
<p>已知线性方程组 <span class="tex-math tex-display">\left\{\begin{aligned}
  x_1 + 3x_2 - x_3 + x_4 &amp;= 1, \\
  x_1 + 7x_2 + 3x_3 + 9x_4 &amp;= a, \\
  x_1 + 4x_2 \phantom{{}+3x_3} + 3x_4 &amp;= 2, \\
  2x_1 + 7x_2 - x_3 + 4x_4 &amp;= 3
\end{aligned}\right.</span> 有解.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（7 分）求 <span class="tex-math">a</span> 满足的条件.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（7 分）求此方程组的全部解.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) <span class="tex-math tex-display">\begin{align*}
  \left(\begin{array}{cccc|c}
    1 &amp; 3 &amp; -1 &amp; 1 &amp; 1 \\
    1 &amp; 7 &amp; 3 &amp; 9 &amp; a \\
    1 &amp; 4 &amp; 0 &amp; 3 &amp; 2 \\
    2 &amp; 7 &amp; -1 &amp; 4 &amp; 3
  \end{array}\right)
  &amp;\xrightarrow[r_4 - 2r_1]{r_2 - r_1,\ r_3 - r_1}
  \left(\begin{array}{cccc|c}
    1 &amp; 3 &amp; -1 &amp; 1 &amp; 1 \\
    0 &amp; 4 &amp; 4 &amp; 8 &amp; a - 1 \\
    0 &amp; 1 &amp; 1 &amp; 2 &amp; 1 \\
    0 &amp; 1 &amp; 1 &amp; 2 &amp; 1
  \end{array}\right) \\
  &amp;\xrightarrow[r_4 - r_3]{r_2 - 4r_3}
  \left(\begin{array}{cccc|c}
    1 &amp; 3 &amp; -1 &amp; 1 &amp; 1 \\
    0 &amp; 0 &amp; 0 &amp; 0 &amp; a - 5 \\
    0 &amp; 1 &amp; 1 &amp; 2 &amp; 1 \\
    0 &amp; 0 &amp; 0 &amp; 0 &amp; 0
  \end{array}\right).
\end{align*}</span> 系数矩阵的秩为 <span class="tex-math">2</span>, 方程组有解当且仅当增广矩阵的秩也为 <span class="tex-math">2</span>, 即 <span class="tex-math">a - 5 = 0</span>. 所以 <span class="tex-math">a = 5</span> 时方程组有解.</p>
<p>(2) 当 <span class="tex-math">a = 5</span> 时, 方程组等价于 <span class="tex-math tex-display">\begin{cases}
    x_1 + 3x_2 = 1 + x_3 - x_4, \\
    x_2 = 1 - x_3 - 2x_4,
  \end{cases}
  \qquad\text{即}\qquad
  \begin{cases}
    x_1 = -2 + 4x_3 + 5x_4, \\
    x_2 = 1 - x_3 - 2x_4.
  \end{cases}</span> 取 <span class="tex-math">x_3 = x_4 = 0</span>, 得特解 <span class="tex-math">(-2, 1, 0, 0)^T</span>.</p>
<p>取 <span class="tex-math">(x_3, x_4) = (1, 0)</span> 与 <span class="tex-math">(0, 1)</span>, 得对应齐次线性方程组的基础解系 <span class="tex-math">\eta_1 = (4, -1, 1, 0)^T</span>, <span class="tex-math">\eta_2 = (5, -2, 0, 1)^T</span>. <span class="tex-math">\therefore</span> 全部解为 <span class="tex-math tex-display">\left\{
    \begin{pmatrix} -2 \\ 1 \\ 0 \\ 0 \end{pmatrix}
    + s\begin{pmatrix} 4 \\ -1 \\ 1 \\ 0 \end{pmatrix}
    + t\begin{pmatrix} 5 \\ -2 \\ 0 \\ 1 \end{pmatrix}
    \;\middle|\; s, t \in \mathbb{R}
  \right\}.</span></p>
</div>

## 三、（10 分）

<div class="exam-body" v-pre>
<p>计算 <span class="tex-math">\begin{pmatrix} 2 &amp; 1 &amp; &amp; \\ &amp; 2 &amp; 1 &amp; \\ &amp; &amp; 2 &amp; 0 \\ &amp; &amp; &amp; 2 \end{pmatrix}^n</span>（<span class="tex-math">n \ge 3</span>）.（结果需化简）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">A = \begin{pmatrix} 2 &amp; 1 &amp; &amp; \\ &amp; 2 &amp; 1 &amp; \\ &amp; &amp; 2 &amp; 0 \\ &amp; &amp; &amp; 2 \end{pmatrix} = 2I_4 + N,
  \qquad\text{其中 }
  N = \begin{pmatrix} 0 &amp; 1 &amp; &amp; \\ &amp; 0 &amp; 1 &amp; \\ &amp; &amp; 0 &amp; 0 \\ &amp; &amp; &amp; 0 \end{pmatrix}.</span> 注意到 <span class="tex-math tex-display">N^2 = \begin{pmatrix} 0 &amp; 0 &amp; 1 &amp; 0 \\ &amp; 0 &amp; 0 &amp; 0 \\ &amp; &amp; 0 &amp; 0 \\ &amp; &amp; &amp; 0 \end{pmatrix},
  \qquad N^3 = O,</span> 且 <span class="tex-math">2I_4</span> 与 <span class="tex-math">N</span> 相乘可交换. <span class="tex-math tex-display">\begin{align*}
  A^n = (2I_4 + N)^n &amp;= (2I_4)^n + n(2I_4)^{n-1}N + \frac{n(n-1)}{2}(2I_4)^{n-2}N^2 \\
  &amp;= \begin{pmatrix} 2^n &amp; &amp; &amp; \\ &amp; 2^n &amp; &amp; \\ &amp; &amp; 2^n &amp; \\ &amp; &amp; &amp; 2^n \end{pmatrix}
   + \begin{pmatrix} 0 &amp; n2^{n-1} &amp; &amp; \\ &amp; 0 &amp; n2^{n-1} &amp; \\ &amp; &amp; 0 &amp; 0 \\ &amp; &amp; &amp; 0 \end{pmatrix}
   + \begin{pmatrix} 0 &amp; 0 &amp; \frac{n(n-1)}{2}2^{n-2} &amp; 0 \\ &amp; 0 &amp; 0 &amp; 0 \\ &amp; &amp; 0 &amp; 0 \\ &amp; &amp; &amp; 0 \end{pmatrix} \\
  &amp;= \begin{pmatrix} 2^n &amp; n2^{n-1} &amp; 2^{n-3}n(n-1) &amp; 0 \\ &amp; 2^n &amp; n2^{n-1} &amp; 0 \\ &amp; &amp; 2^n &amp; 0 \\ &amp; &amp; &amp; 2^n \end{pmatrix}.
\end{align*}</span></p>
</div>

## 四、（14 分）

<div class="exam-body" v-pre>
<p>已知 <span class="tex-math">A = \begin{pmatrix} 0 &amp; 1 &amp; 1 &amp; 1 \\ 1 &amp; 0 &amp; 1 &amp; 1 \\ 1 &amp; 1 &amp; 0 &amp; 1 \\ 1 &amp; 1 &amp; 1 &amp; 0 \end{pmatrix}</span>. 求伴随矩阵 <span class="tex-math">A^*</span>（7 分）和逆矩阵 <span class="tex-math">A^{-1}</span>（7 分）.</p>
<p><strong>【解答】</strong> (1) 求 <span class="tex-math">A^{-1}</span>. 对 <span class="tex-math">(A \mid I_4)</span> 作初等行变换: <span class="tex-math tex-display">\begin{align*}
  (A \mid I_4)
  &amp;= \left(\begin{array}{cccc|cccc}
    0 &amp; 1 &amp; 1 &amp; 1 &amp; 1 &amp; 0 &amp; 0 &amp; 0 \\
    1 &amp; 0 &amp; 1 &amp; 1 &amp; 0 &amp; 1 &amp; 0 &amp; 0 \\
    1 &amp; 1 &amp; 0 &amp; 1 &amp; 0 &amp; 0 &amp; 1 &amp; 0 \\
    1 &amp; 1 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; 1
  \end{array}\right) \\
  &amp;\xrightarrow{r_1 + r_2 + r_3 + r_4}
  \left(\begin{array}{cccc|cccc}
    3 &amp; 3 &amp; 3 &amp; 3 &amp; 1 &amp; 1 &amp; 1 &amp; 1 \\
    1 &amp; 0 &amp; 1 &amp; 1 &amp; 0 &amp; 1 &amp; 0 &amp; 0 \\
    1 &amp; 1 &amp; 0 &amp; 1 &amp; 0 &amp; 0 &amp; 1 &amp; 0 \\
    1 &amp; 1 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; 1
  \end{array}\right) \\
  &amp;\xrightarrow{\frac{1}{3}r_1}
  {\left(\begin{array}{cccc|cccc}
    1 &amp; 1 &amp; 1 &amp; 1 &amp; \frac{1}{3} &amp; \frac{1}{3} &amp; \frac{1}{3} &amp; \frac{1}{3} \\
    1 &amp; 0 &amp; 1 &amp; 1 &amp; 0 &amp; 1 &amp; 0 &amp; 0 \\
    1 &amp; 1 &amp; 0 &amp; 1 &amp; 0 &amp; 0 &amp; 1 &amp; 0 \\
    1 &amp; 1 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; 1
  \end{array}\right)} \\
  &amp;\xrightarrow{r_i - r_1\ (i=2,3,4)}
  {\left(\begin{array}{cccc|cccc}
    1 &amp; 1 &amp; 1 &amp; 1 &amp; \frac{1}{3} &amp; \frac{1}{3} &amp; \frac{1}{3} &amp; \frac{1}{3} \\
    0 &amp; -1 &amp; 0 &amp; 0 &amp; -\frac{1}{3} &amp; \frac{2}{3} &amp; -\frac{1}{3} &amp; -\frac{1}{3} \\
    0 &amp; 0 &amp; -1 &amp; 0 &amp; -\frac{1}{3} &amp; -\frac{1}{3} &amp; \frac{2}{3} &amp; -\frac{1}{3} \\
    0 &amp; 0 &amp; 0 &amp; -1 &amp; -\frac{1}{3} &amp; -\frac{1}{3} &amp; -\frac{1}{3} &amp; \frac{2}{3}
  \end{array}\right)} \\
  &amp;\xrightarrow{r_1 + r_2 + r_3 + r_4}
  {\left(\begin{array}{cccc|cccc}
    1 &amp; 0 &amp; 0 &amp; 0 &amp; -\frac{2}{3} &amp; \frac{1}{3} &amp; \frac{1}{3} &amp; \frac{1}{3} \\
    0 &amp; -1 &amp; 0 &amp; 0 &amp; -\frac{1}{3} &amp; \frac{2}{3} &amp; -\frac{1}{3} &amp; -\frac{1}{3} \\
    0 &amp; 0 &amp; -1 &amp; 0 &amp; -\frac{1}{3} &amp; -\frac{1}{3} &amp; \frac{2}{3} &amp; -\frac{1}{3} \\
    0 &amp; 0 &amp; 0 &amp; -1 &amp; -\frac{1}{3} &amp; -\frac{1}{3} &amp; -\frac{1}{3} &amp; \frac{2}{3}
  \end{array}\right)} \\
  &amp;\xrightarrow{-r_i\ (i=2,3,4)}
  {\left(\begin{array}{cccc|cccc}
    1 &amp; 0 &amp; 0 &amp; 0 &amp; -\frac{2}{3} &amp; \frac{1}{3} &amp; \frac{1}{3} &amp; \frac{1}{3} \\
    0 &amp; 1 &amp; 0 &amp; 0 &amp; \frac{1}{3} &amp; -\frac{2}{3} &amp; \frac{1}{3} &amp; \frac{1}{3} \\
    0 &amp; 0 &amp; 1 &amp; 0 &amp; \frac{1}{3} &amp; \frac{1}{3} &amp; -\frac{2}{3} &amp; \frac{1}{3} \\
    0 &amp; 0 &amp; 0 &amp; 1 &amp; \frac{1}{3} &amp; \frac{1}{3} &amp; \frac{1}{3} &amp; -\frac{2}{3}
  \end{array}\right)}.
\end{align*}</span> 所以 <span class="tex-math tex-display">A^{-1} = {\begin{pmatrix}
    -\frac{2}{3} &amp; \frac{1}{3} &amp; \frac{1}{3} &amp; \frac{1}{3} \\
    \frac{1}{3} &amp; -\frac{2}{3} &amp; \frac{1}{3} &amp; \frac{1}{3} \\
    \frac{1}{3} &amp; \frac{1}{3} &amp; -\frac{2}{3} &amp; \frac{1}{3} \\
    \frac{1}{3} &amp; \frac{1}{3} &amp; \frac{1}{3} &amp; -\frac{2}{3}
  \end{pmatrix}}.</span></p>
<p>(2) 求 <span class="tex-math">A^*</span>. 先计算行列式: <span class="tex-math tex-display">\begin{align*}
  |A| &amp;= \begin{vmatrix} 0 &amp; 1 &amp; 1 &amp; 1 \\ 1 &amp; 0 &amp; 1 &amp; 1 \\ 1 &amp; 1 &amp; 0 &amp; 1 \\ 1 &amp; 1 &amp; 1 &amp; 0 \end{vmatrix}
  \xlongequal{r_i - r_1\ (i=2,3,4)}
  \begin{vmatrix} 0 &amp; 1 &amp; 1 &amp; 1 \\ 1 &amp; -1 &amp; 0 &amp; 0 \\ 1 &amp; 0 &amp; -1 &amp; 0 \\ 1 &amp; 0 &amp; 0 &amp; -1 \end{vmatrix} \\
  &amp;\xlongequal{r_1 + r_2 + r_3 + r_4}
  \begin{vmatrix} 3 &amp; 0 &amp; 0 &amp; 0 \\ 1 &amp; -1 &amp; 0 &amp; 0 \\ 1 &amp; 0 &amp; -1 &amp; 0 \\ 1 &amp; 0 &amp; 0 &amp; -1 \end{vmatrix}
  = 3 \cdot (-1)^3 = -3.
\end{align*}</span> 则 <span class="tex-math">A^* = |A|A^{-1} = -3A^{-1} = \begin{pmatrix} 2 &amp; -1 &amp; -1 &amp; -1 \\ -1 &amp; 2 &amp; -1 &amp; -1 \\ -1 &amp; -1 &amp; 2 &amp; -1 \\ -1 &amp; -1 &amp; -1 &amp; 2 \end{pmatrix}</span>.</p>
</div>

## 五、（14 分）

<div class="exam-body" v-pre>
<p>考虑 <span class="tex-math">\mathbb{R}^3</span> 中的两组基 <span class="tex-math">\Gamma_1</span>: <span class="tex-math">\alpha_1 = (1, 0, -1)^T</span>, <span class="tex-math">\alpha_2 = (2, 1, 1)^T</span>, <span class="tex-math">\alpha_3 = (1, 1, 0)^T</span> 和 <span class="tex-math">\Gamma_2</span>: <span class="tex-math">\beta_1 = (0, 1, 1)^T</span>, <span class="tex-math">\beta_2 = (1, -1, 0)^T</span>, <span class="tex-math">\beta_3 = (1, 2, 1)^T</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（7 分）已知向量 <span class="tex-math">\eta</span> 在 <span class="tex-math">\Gamma_1</span> 下的坐标为 <span class="tex-math">(2, 5, 3)^T</span>, 求 <span class="tex-math">\eta</span> 在 <span class="tex-math">\Gamma_2</span> 下的坐标.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（7 分）已知向量 <span class="tex-math">\xi</span> 在 <span class="tex-math">\Gamma_1</span> 和 <span class="tex-math">\Gamma_2</span> 下的坐标相同, 求所有满足条件的 <span class="tex-math">\xi</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 记 <span class="tex-math">\alpha_i, \beta_i</span> 为列的矩阵 <span class="tex-math tex-display">A = (\alpha_1, \alpha_2, \alpha_3) = \begin{pmatrix} 1 &amp; 2 &amp; 1 \\ 0 &amp; 1 &amp; 1 \\ -1 &amp; 1 &amp; 0 \end{pmatrix},
  \qquad
  B = (\beta_1, \beta_2, \beta_3) = \begin{pmatrix} 0 &amp; 1 &amp; 1 \\ 1 &amp; -1 &amp; 2 \\ 1 &amp; 0 &amp; 1 \end{pmatrix}.</span></p>
<p>(1) 设 <span class="tex-math">\eta</span> 在 <span class="tex-math">\Gamma_2</span> 下的坐标为 <span class="tex-math">(y_1, y_2, y_3)^T</span>, 则 <span class="tex-math">\eta = 2\alpha_1 + 5\alpha_2 + 3\alpha_3 = y_1\beta_1 + y_2\beta_2 + y_3\beta_3</span>. 两边转置得<span class="exam-errata">（勘误：此处并非转置，实为写成矩阵形式）</span> <span class="tex-math tex-display">\eta = A\begin{pmatrix} 2 \\ 5 \\ 3 \end{pmatrix} = B\begin{pmatrix} y_1 \\ y_2 \\ y_3 \end{pmatrix}
  \implies
  \begin{pmatrix} y_1 \\ y_2 \\ y_3 \end{pmatrix} = B^{-1}A\begin{pmatrix} 2 \\ 5 \\ 3 \end{pmatrix}.</span> 其中 <span class="tex-math">|B| = 2</span>, <span class="tex-math">B^{-1} = \dfrac{1}{2}\begin{pmatrix} -1 &amp; -1 &amp; 3 \\ 1 &amp; -1 &amp; 1 \\ 1 &amp; 1 &amp; -1 \end{pmatrix}</span>, <span class="tex-math">A\begin{pmatrix} 2 \\ 5 \\ 3 \end{pmatrix} = \begin{pmatrix} 15 \\ 8 \\ 3 \end{pmatrix}</span>, 所以 <span class="tex-math tex-display">\begin{pmatrix} y_1 \\ y_2 \\ y_3 \end{pmatrix}
  = B^{-1}A\begin{pmatrix} 2 \\ 5 \\ 3 \end{pmatrix}
  = \frac{1}{2}\begin{pmatrix} -1 &amp; -1 &amp; 3 \\ 1 &amp; -1 &amp; 1 \\ 1 &amp; 1 &amp; -1 \end{pmatrix}\begin{pmatrix} 15 \\ 8 \\ 3 \end{pmatrix}
  = \begin{pmatrix} -7 \\ 5 \\ 10 \end{pmatrix}.</span> 即 <span class="tex-math">\eta</span> 在 <span class="tex-math">\Gamma_2</span> 下的坐标为 <span class="tex-math">(-7, 5, 10)^T</span>.</p>
<p>(2) 设 <span class="tex-math">\xi</span> 在两组基下的坐标均为 <span class="tex-math">X = (x_1, x_2, x_3)^T</span>. 则 <span class="tex-math">\xi = x_1\alpha_1 + x_2\alpha_2 + x_3\alpha_3 = x_1\beta_1 + x_2\beta_2 + x_3\beta_3</span>, 两边转置得<span class="exam-errata">（勘误：同上，此处实为写成矩阵形式）</span> <span class="tex-math tex-display">\xi = AX = BX \implies (A - B)X = 0.</span> <span class="tex-math tex-display">A - B = \begin{pmatrix} 1 &amp; 1 &amp; 0 \\ -1 &amp; 2 &amp; -1 \\ -2 &amp; 1 &amp; -1 \end{pmatrix}
  \xrightarrow[r_3 + 2r_1]{r_2 + r_1}
  \begin{pmatrix} 1 &amp; 1 &amp; 0 \\ 0 &amp; 3 &amp; -1 \\ 0 &amp; 3 &amp; -1 \end{pmatrix}
  \xrightarrow{r_3 - r_2}
  \begin{pmatrix} 1 &amp; 1 &amp; 0 \\ 0 &amp; 3 &amp; -1 \\ 0 &amp; 0 &amp; 0 \end{pmatrix},</span> 得基础解系 <span class="tex-math">(-1, 1, 3)^T</span>, 故 <span class="tex-math">X = t(-1, 1, 3)^T</span>, 即 <span class="tex-math">\xi</span> 的坐标为 <span class="tex-math">t(-1, 1, 3)^T</span>, <span class="tex-math">t \in \mathbb{R}</span>. 于是向量 <span class="tex-math tex-display">\xi = t(-\alpha_1 + \alpha_2 + 3\alpha_3) = t(4, 4, 2)^T, \qquad t \in \mathbb{R}.</span></p>
</div>

## 六、（16 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\Gamma_1</span>: <span class="tex-math">\alpha_1 = (1, 1, 2, 0, 3)^T</span>, <span class="tex-math">\alpha_2 = (1, 2, 1, 3, 2)^T</span>, <span class="tex-math">\alpha_3 = (1, 1, 0, 2, -1)^T</span> 和 <span class="tex-math">\Gamma_2</span>: <span class="tex-math">\beta_1 = (1, 2, -1, c, -2)^T</span>, <span class="tex-math">\beta_2 = (2, 1, 1, 1, -1)^T</span>, <span class="tex-math">\beta_3 = (-1, -3, 0, d, -1)^T</span> 是齐次线性方程组 <span class="tex-math">AX = 0</span> 的两组基础解系.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（8 分）求 <span class="tex-math">c, d</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（8 分）求一个满足以上条件的矩阵 <span class="tex-math">A</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) <span class="tex-math">\Gamma_1</span> 与 <span class="tex-math">\Gamma_2</span> 都是 <span class="tex-math">AX = 0</span> 的基础解系 <span class="tex-math">\implies \Gamma_1</span> 与 <span class="tex-math">\Gamma_2</span> 等价 <span class="tex-math">\implies \operatorname{rank}(\alpha_1, \alpha_2, \alpha_3, \beta_1, \beta_2, \beta_3) = \operatorname{rank}(\alpha_1, \alpha_2, \alpha_3) = 3</span>.</p>
<p>考虑矩阵 <span class="tex-math">(\alpha_1, \alpha_2, \alpha_3 \mid \beta_1, \beta_2, \beta_3)</span>, 作初等行变换: <span class="tex-math tex-display">\begin{align*}
  &amp;\left(\begin{array}{ccc|ccc}
    1 &amp; 1 &amp; 1 &amp; 1 &amp; 2 &amp; -1 \\
    1 &amp; 2 &amp; 1 &amp; 2 &amp; 1 &amp; -3 \\
    2 &amp; 1 &amp; 0 &amp; -1 &amp; 1 &amp; 0 \\
    0 &amp; 3 &amp; 2 &amp; c &amp; 1 &amp; d \\
    3 &amp; 2 &amp; -1 &amp; -2 &amp; -1 &amp; -1
  \end{array}\right)
  \xrightarrow[r_5 - 3r_1]{r_2 - r_1,\ r_3 - 2r_1}
  \left(\begin{array}{ccc|ccc}
    1 &amp; 1 &amp; 1 &amp; 1 &amp; 2 &amp; -1 \\
    0 &amp; 1 &amp; 0 &amp; 1 &amp; -1 &amp; -2 \\
    0 &amp; -1 &amp; -2 &amp; -3 &amp; -3 &amp; 2 \\
    0 &amp; 3 &amp; 2 &amp; c &amp; 1 &amp; d \\
    0 &amp; -1 &amp; -4 &amp; -5 &amp; -7 &amp; 2
  \end{array}\right) \\
  &amp;\xrightarrow[r_5 + r_2]{r_3 + r_2,\ r_4 - 3r_2}
  \left(\begin{array}{ccc|ccc}
    1 &amp; 1 &amp; 1 &amp; 1 &amp; 2 &amp; -1 \\
    0 &amp; 1 &amp; 0 &amp; 1 &amp; -1 &amp; -2 \\
    0 &amp; 0 &amp; -2 &amp; -2 &amp; -4 &amp; 0 \\
    0 &amp; 0 &amp; 2 &amp; c - 3 &amp; 4 &amp; d + 6 \\
    0 &amp; 0 &amp; -4 &amp; -4 &amp; -8 &amp; 0
  \end{array}\right)
  \xrightarrow[r_5 - 2r_3]{r_4 + r_3}
  \left(\begin{array}{ccc|ccc}
    1 &amp; 1 &amp; 1 &amp; 1 &amp; 2 &amp; -1 \\
    0 &amp; 1 &amp; 0 &amp; 1 &amp; -1 &amp; -2 \\
    0 &amp; 0 &amp; -2 &amp; -2 &amp; -4 &amp; 0 \\
    0 &amp; 0 &amp; 0 &amp; c - 5 &amp; 0 &amp; d + 6 \\
    0 &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; 0
  \end{array}\right).
\end{align*}</span> 秩为 <span class="tex-math">3</span> 当且仅当 <span class="tex-math">c - 5 = 0</span>, <span class="tex-math">d + 6 = 0</span>. 所以 <span class="tex-math">c = 5</span>, <span class="tex-math">d = -6</span>.</p>
<p>(2) 记 <span class="tex-math">N(A)</span> 为 <span class="tex-math">AX = 0</span> 的解空间, 则 <span class="tex-math">\dim N(A) = 3</span>, 可知 <span class="tex-math">\operatorname{rank}(A) = 5 - \dim N(A) = 5 - 3 = 2</span>.</p>
<p>则可取 <span class="tex-math">A</span> 为 <span class="tex-math">2 \times 5</span> 矩阵. 设 <span class="tex-math">A = \begin{pmatrix} u_1 \\ u_2 \end{pmatrix}</span>, 并记 <span class="tex-math tex-display">M = \begin{pmatrix} \alpha_1^T \\ \alpha_2^T \\ \alpha_3^T \end{pmatrix}.</span> 则 <span class="tex-math">A\alpha_i = 0</span>（<span class="tex-math">i = 1, 2, 3</span>）等价于 <span class="tex-math">u_1^T, u_2^T</span> 是 <span class="tex-math">My = 0</span> 的解<span class="exam-errata">（勘误：尚需 <span class="tex-math">u_1^T, u_2^T</span> 线性无关以保证 <span class="tex-math">\operatorname{rank}(A)=2</span>，即下句取基础解系）</span>. 取 <span class="tex-math">u_1^T, u_2^T</span> 为 <span class="tex-math">My = 0</span> 的基础解系即可. <span class="tex-math tex-display">\begin{align*}
  M &amp;= \begin{pmatrix}
    1 &amp; 1 &amp; 2 &amp; 0 &amp; 3 \\
    1 &amp; 2 &amp; 1 &amp; 3 &amp; 2 \\
    1 &amp; 1 &amp; 0 &amp; 2 &amp; -1
  \end{pmatrix}
  \xrightarrow{r_2 - r_1,\ r_3 - r_1}
  \begin{pmatrix}
    1 &amp; 1 &amp; 2 &amp; 0 &amp; 3 \\
    0 &amp; 1 &amp; -1 &amp; 3 &amp; -1 \\
    0 &amp; 0 &amp; -2 &amp; 2 &amp; -4
  \end{pmatrix} \\
  &amp;\xrightarrow{-\frac{1}{2}r_3}
  \begin{pmatrix}
    1 &amp; 1 &amp; 2 &amp; 0 &amp; 3 \\
    0 &amp; 1 &amp; -1 &amp; 3 &amp; -1 \\
    0 &amp; 0 &amp; 1 &amp; -1 &amp; 2
  \end{pmatrix}
  \xrightarrow[r_1 - r_2 - 2r_3]{r_2 + r_3}
  \begin{pmatrix}
    1 &amp; 0 &amp; 0 &amp; 0 &amp; -2 \\
    0 &amp; 1 &amp; 0 &amp; 2 &amp; 1 \\
    0 &amp; 0 &amp; 1 &amp; -1 &amp; 2
  \end{pmatrix}.
\end{align*}</span> 即 <span class="tex-math">y_1 = 2y_5</span>, <span class="tex-math">y_2 = -2y_4 - y_5</span>, <span class="tex-math">y_3 = y_4 - 2y_5</span>, 有基础解系 <span class="tex-math tex-display">\begin{pmatrix} 0 \\ -2 \\ 1 \\ 1 \\ 0 \end{pmatrix}, \qquad
  \begin{pmatrix} 2 \\ -1 \\ -2 \\ 0 \\ 1 \end{pmatrix}.</span> 则可取 <span class="tex-math">A = \begin{pmatrix} 0 &amp; -2 &amp; 1 &amp; 1 &amp; 0 \\ 2 &amp; -1 &amp; -2 &amp; 0 &amp; 1 \end{pmatrix}</span>.</p>
</div>

## 七、（14 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">V</span> 是任一线性空间, <span class="tex-math">\alpha_1, \alpha_2, \alpha_3, \alpha_4</span> 是 <span class="tex-math">V</span> 中线性无关的向量. 考虑向量 <span class="tex-math tex-display">\begin{align*}
  \beta_1 &amp;= 2\alpha_1 + \alpha_2 + 3\alpha_3 + \alpha_4, &amp; \beta_2 &amp;= -\alpha_1 + \alpha_2 - 3\alpha_3, \\
  \beta_3 &amp;= \alpha_1 + 5\alpha_2 - 3\alpha_3 + 2\alpha_4, &amp; \beta_4 &amp;= \alpha_1 + 2\alpha_2 + \alpha_4, \\
  \beta_5 &amp;= \alpha_1 + \alpha_2 + \alpha_3 + \alpha_4.
\end{align*}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（7 分）判断向量组 <span class="tex-math">\beta_1, \beta_2, \beta_3, \beta_4</span> 的线性相关性, 并说明理由.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（7 分）记 <span class="tex-math">W</span> 为 <span class="tex-math">\beta_1, \beta_2, \beta_3, \beta_4, \beta_5</span> 在 <span class="tex-math">V</span> 中生成的子空间. 求 <span class="tex-math">W</span> 的维数, 给出 <span class="tex-math">W</span> 的一组基.</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="tex-math tex-display">(\beta_1, \beta_2, \beta_3, \beta_4, \beta_5) = (\alpha_1, \alpha_2, \alpha_3, \alpha_4)T,
  \qquad
  T = \begin{pmatrix}
    2 &amp; -1 &amp; 1 &amp; 1 &amp; 1 \\
    1 &amp; 1 &amp; 5 &amp; 2 &amp; 1 \\
    3 &amp; -3 &amp; -3 &amp; 0 &amp; 1 \\
    1 &amp; 0 &amp; 2 &amp; 1 &amp; 1
  \end{pmatrix},</span> 对 <span class="tex-math">T</span> 作初等行变换: <span class="tex-math tex-display">\begin{align*}
  T &amp;\xrightarrow[r_3 - 3r_4]{r_1 - 2r_4,\ r_2 - r_4}
  \begin{pmatrix}
    0 &amp; -1 &amp; -3 &amp; -1 &amp; -1 \\
    0 &amp; 1 &amp; 3 &amp; 1 &amp; 0 \\
    0 &amp; -3 &amp; -9 &amp; -3 &amp; -2 \\
    1 &amp; 0 &amp; 2 &amp; 1 &amp; 1
  \end{pmatrix}
  \xrightarrow{r_1 + r_2,\ r_3 + 3r_2}
  \begin{pmatrix}
    0 &amp; 0 &amp; 0 &amp; 0 &amp; -1 \\
    0 &amp; 1 &amp; 3 &amp; 1 &amp; 0 \\
    0 &amp; 0 &amp; 0 &amp; 0 &amp; -2 \\
    1 &amp; 0 &amp; 2 &amp; 1 &amp; 1
  \end{pmatrix} \\
  &amp;\xrightarrow{r_3 - 2r_1}
  \begin{pmatrix}
    0 &amp; 0 &amp; 0 &amp; 0 &amp; -1 \\
    0 &amp; 1 &amp; 3 &amp; 1 &amp; 0 \\
    0 &amp; 0 &amp; 0 &amp; 0 &amp; 0 \\
    1 &amp; 0 &amp; 2 &amp; 1 &amp; 1
  \end{pmatrix}
  \xrightarrow{r_2 \leftrightarrow r_4}
  \begin{pmatrix}
    0 &amp; 0 &amp; 0 &amp; 0 &amp; -1 \\
    1 &amp; 0 &amp; 2 &amp; 1 &amp; 1 \\
    0 &amp; 0 &amp; 0 &amp; 0 &amp; 0 \\
    0 &amp; 1 &amp; 3 &amp; 1 &amp; 0
  \end{pmatrix},
\end{align*}</span> 记最后矩阵的列向量为 <span class="tex-math">\zeta_1, \dots, \zeta_5</span>. 易见 <span class="tex-math">\zeta_3 = 2\zeta_1 + 3\zeta_2</span>, <span class="tex-math">\zeta_4 = \zeta_1 + \zeta_2</span>, 且 <span class="tex-math">\zeta_1, \zeta_2, \zeta_5</span> 线性无关.</p>
<p>(1) <span class="tex-math">\zeta_4 = \zeta_1 + \zeta_2 \implies \zeta_1, \zeta_2, \zeta_3, \zeta_4</span> 线性相关 <span class="tex-math">\implies \beta_1, \beta_2, \beta_3, \beta_4</span> 线性相关（或具体地, <span class="tex-math">\beta_4 = \beta_1 + \beta_2</span>）.</p>
<p>(2) <span class="tex-math">W = \langle \beta_1, \beta_2, \beta_3, \beta_4, \beta_5 \rangle</span>.</p>
<p><span class="tex-math">\zeta_1, \zeta_2, \zeta_5</span> 是 <span class="tex-math">\zeta_1, \zeta_2, \zeta_3, \zeta_4, \zeta_5</span> 的极大线性无关组</p>
<p><span class="tex-math">\implies \beta_1, \beta_2, \beta_5</span> 是 <span class="tex-math">\beta_1, \beta_2, \beta_3, \beta_4, \beta_5</span> 的极大线性无关组</p>
<p><span class="tex-math">\implies \dim W = 3</span>, <span class="tex-math">\beta_1, \beta_2, \beta_5</span> 是 <span class="tex-math">W</span> 的一组基.</p>
</div>

## 八、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A = (a_{ij})_{n\times n}</span> 为 <span class="tex-math">n</span> 阶非零复方阵, <span class="tex-math">\operatorname{rank}(A) = r</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（4 分）证明: 存在 <span class="tex-math">n</span> 阶复方阵 <span class="tex-math">B</span>, 满足 <span class="tex-math">\operatorname{rank}(B) = n - r</span>, 且 <span class="tex-math">AB = O</span>, <span class="tex-math">BA = O</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（6 分）证明: 若 <span class="tex-math">A</span> 为对称阵, 则 <span class="tex-math">A</span> 有 <span class="tex-math">r</span> 阶非零主子式.（即存在 <span class="tex-math">1 \le i_1 &lt; i_2 &lt; \cdots &lt; i_r \le n</span>, 使得 <span class="tex-math tex-display">\begin{vmatrix}
    a_{i_1 i_1} &amp; a_{i_1 i_2} &amp; \cdots &amp; a_{i_1 i_r} \\
    \vdots &amp; \vdots &amp; &amp; \vdots \\
    a_{i_r i_1} &amp; a_{i_r i_2} &amp; \cdots &amp; a_{i_r i_r}
  \end{vmatrix} \neq 0.\text{）}</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>证明：</strong>(1) <span class="tex-math">\operatorname{rank}(A) = r \implies</span> 存在 <span class="tex-math">n</span> 阶可逆阵 <span class="tex-math">P, Q</span>, 使得 <span class="tex-math">A = P\begin{pmatrix} I_r &amp; O \\ O &amp; O \end{pmatrix}Q</span>.</p>
<p>取 <span class="tex-math">B = Q^{-1}\begin{pmatrix} O &amp; O \\ O &amp; I_{n-r} \end{pmatrix}P^{-1}</span>, 则 <span class="tex-math">\operatorname{rank}(B) = n - r</span>, 且 <span class="tex-math tex-display">\begin{align*}
  AB &amp;= P\begin{pmatrix} I_r &amp; O \\ O &amp; O \end{pmatrix}QQ^{-1}\begin{pmatrix} O &amp; O \\ O &amp; I_{n-r} \end{pmatrix}P^{-1}
      = P\begin{pmatrix} I_r &amp; O \\ O &amp; O \end{pmatrix}\begin{pmatrix} O &amp; O \\ O &amp; I_{n-r} \end{pmatrix}P^{-1} = O, \\
  BA &amp;= Q^{-1}\begin{pmatrix} O &amp; O \\ O &amp; I_{n-r} \end{pmatrix}P^{-1}P\begin{pmatrix} I_r &amp; O \\ O &amp; O \end{pmatrix}Q
      = Q^{-1}\begin{pmatrix} O &amp; O \\ O &amp; I_{n-r} \end{pmatrix}\begin{pmatrix} I_r &amp; O \\ O &amp; O \end{pmatrix}Q = O.
\end{align*}</span></p>
<p>(2) 设 <span class="tex-math">A = (\alpha_1, \alpha_2, \dots, \alpha_n)</span>. 由 <span class="tex-math">A^T = A</span> 得 <span class="tex-math tex-display">A = \begin{pmatrix} \alpha_1^T \\ \alpha_2^T \\ \vdots \\ \alpha_n^T \end{pmatrix}.</span> 设 <span class="tex-math">\alpha_{i_1}, \alpha_{i_2}, \dots, \alpha_{i_r}</span> 是 <span class="tex-math">A</span> 的列向量组的极大线性无关组, 则 <span class="tex-math">\alpha_{i_1}^T, \alpha_{i_2}^T, \dots, \alpha_{i_r}^T</span> 是 <span class="tex-math">A</span> 的行向量组的极大线性无关组.</p>
<p>取 <span class="tex-math">A_1 = (\alpha_{i_1}, \alpha_{i_2}, \dots, \alpha_{i_r})</span>, 则 <span class="tex-math">A_1 \in \mathbb{C}^{n\times r}</span>, 列满秩, <span class="tex-math">\operatorname{rank}(A_1) = r</span>. 记 <span class="tex-math tex-display">A_1 = \begin{pmatrix} u_1 \\ u_2 \\ \vdots \\ u_n \end{pmatrix},</span> 其中 <span class="tex-math">u_l = (a_{li_1}, a_{li_2}, \dots, a_{li_r})</span>, 则 <span class="tex-math">\alpha_l^T</span> 是 <span class="tex-math">u_l</span> 的加长向量.</p>
<p><span class="tex-math">\alpha_{i_1}^T, \dots, \alpha_{i_r}^T</span> 是 <span class="tex-math">A</span> 的行向量组的极大线性无关组 <span class="tex-math">\implies \forall \alpha_l^T</span> 可由 <span class="tex-math">\alpha_{i_1}^T, \dots, \alpha_{i_r}^T</span> 线性表示（<span class="tex-math">1 \le l \le n</span>）</p>
<p><span class="tex-math">\implies</span>（只取第 <span class="tex-math">i_1, \dots, i_r</span> 个分量）<span class="tex-math">\forall u_l</span> 可由 <span class="tex-math">u_{i_1}, \dots, u_{i_r}</span> 线性表示</p>
<p><span class="tex-math">\implies \operatorname{rank}(u_1, \dots, u_n) = \operatorname{rank}(u_{i_1}, \dots, u_{i_r})</span>.</p>
<p>又 <span class="tex-math">\operatorname{rank}(u_1, \dots, u_n) = \operatorname{rank}(A_1) = r</span>, 故 <span class="tex-math">u_{i_1}, \dots, u_{i_r}</span> 线性无关, 从而 <span class="tex-math tex-display">\begin{vmatrix} u_{i_1} \\ u_{i_2} \\ \vdots \\ u_{i_r} \end{vmatrix}
  = \begin{vmatrix}
    a_{i_1 i_1} &amp; \cdots &amp; a_{i_1 i_r} \\
    \vdots &amp; &amp; \vdots \\
    a_{i_r i_1} &amp; \cdots &amp; a_{i_r i_r}
  \end{vmatrix} \neq 0.</span> 即 <span class="tex-math">A</span> 有 <span class="tex-math">r</span> 阶非零主子式. <span class="tex-math">\square</span></p>
</div>
