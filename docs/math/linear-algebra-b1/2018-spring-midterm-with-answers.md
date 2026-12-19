---
title: "2018 年春季学期线性代数 B1 期中试卷及参考解答"
---

# 2018 年春季学期线性代数 B1 期中试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2018-spring-midterm) / [答案](/math/linear-algebra-b1/2018-spring-midterm-answers) / **试题+答案** · [下载 PDF（83 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2018-spring-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2018-spring-midterm/2018-spring-midterm.tex)

</div>

## 一、填空题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\alpha_1 = (2, 1, 3, -1)^T</span>，<span class="tex-math">\alpha_2 = (3, -1, 2, 0)^T</span>，<span class="tex-math">\alpha_3 = (4, 2, 6, -2)^T</span>，<span class="tex-math">\alpha_4 = (4, -3, 1, 1)^T</span>，<br />
则 <span class="tex-math">\operatorname{rank}(\alpha_1, \alpha_2, \alpha_3, \alpha_4) =</span> <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 做初等变换即可。答案是 <span class="tex-math">2</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">A = \begin{pmatrix} 3 &amp; 1 \\ -1 &amp; 2 \\ 2 &amp; 1 \end{pmatrix}</span>，<span class="tex-math">B = \begin{pmatrix} 1 &amp; 4 &amp; -2 \\ 3 &amp; 0 &amp; 1 \end{pmatrix}</span>，则 <span class="tex-math">\det(AB) =</span> <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">\operatorname{rank}(A) \le 2</span>，<span class="tex-math">\operatorname{rank}(B) \le 2</span>，所以 <span class="tex-math tex-display">\operatorname{rank}(AB) \le \min\{\operatorname{rank}(A), \operatorname{rank}(B)\} \le 2,</span> 所以 <span class="tex-math">\det(AB) = 0</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">A = \begin{pmatrix} 3 &amp; 0 &amp; 4 &amp; 0 \\ 2 &amp; 2 &amp; 2 &amp; 2 \\ 0 &amp; -7 &amp; 0 &amp; 0 \\ 5 &amp; 3 &amp; -2 &amp; 2 \end{pmatrix}</span>，第四行各元素代数余子式之和为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 由行列式的展开定义，答案等于 <span class="tex-math tex-display">\begin{vmatrix}
    3 &amp; 0 &amp; 4 &amp; 0 \\
    2 &amp; 2 &amp; 2 &amp; 2 \\
    0 &amp; -7 &amp; 0 &amp; 0 \\
    1 &amp; 1 &amp; 1 &amp; 1
  \end{vmatrix}.</span> 计算即得答案是 <span class="tex-math">336</span><span class="exam-errata">（勘误：第 2 行为第 4 行的 <span class="tex-math">2</span> 倍，故该行列式实际值为 <span class="tex-math">0</span>）</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>若 <span class="tex-math">A^*</span> 为 <span class="tex-math">A</span> 的伴随方阵，且 <span class="tex-math tex-display">A^* = \begin{pmatrix}
    0 &amp; 0 &amp; 0 &amp; 1 \\
    0 &amp; 0 &amp; 2 &amp; 0 \\
    0 &amp; -1 &amp; 0 &amp; 0 \\
    4 &amp; 0 &amp; 0 &amp; 0
  \end{pmatrix},</span> 则 <span class="tex-math">A =</span> <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">A = \det(A)(A^*)^{-1}</span>，所以只要分别计算 <span class="tex-math">\det(A)</span> 与 <span class="tex-math">(A^*)^{-1}</span> 即可。 <span class="tex-math tex-display">\det(A) = (\det(A^*))^{\frac{1}{3}} = -2,</span> <span class="tex-math tex-display">(A^*)^{-1} = \begin{pmatrix}
    0 &amp; 0 &amp; 0 &amp; \frac{1}{4} \\
    0 &amp; 0 &amp; -1 &amp; 0 \\
    0 &amp; \frac{1}{2} &amp; 0 &amp; 0 \\
    1 &amp; 0 &amp; 0 &amp; 0
  \end{pmatrix},</span> 所以 <span class="tex-math tex-display">A = \begin{pmatrix}
    0 &amp; 0 &amp; 0 &amp; -\frac{1}{2} \\
    0 &amp; 0 &amp; 2 &amp; 0 \\
    0 &amp; -1 &amp; 0 &amp; 0 \\
    -2 &amp; 0 &amp; 0 &amp; 0
  \end{pmatrix}.</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">\alpha_1 = (a, 0, c)</span>，<span class="tex-math">\alpha_2 = (b, c, 0)</span>，<span class="tex-math">\alpha_3 = (0, a, b)</span> 线性无关，则 <span class="tex-math">a, b, c</span> 满足 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 三个向量线性无关等价于它们排列而成的方阵可逆，等价于它们排列而成的方阵的行列式为 <span class="tex-math">0</span><span class="exam-errata">（勘误：应为不为 <span class="tex-math">0</span>）</span>。 <span class="tex-math tex-display">\begin{vmatrix}
    a &amp; 0 &amp; c \\
    b &amp; c &amp; 0 \\
    0 &amp; a &amp; b
  \end{vmatrix} = 2abc.</span> 所以只需要 <span class="tex-math">a, b, c</span> 全不为 <span class="tex-math">0</span> 即可。</p>
</dd>
</dl>
</div>

## 二、判断题（判断下列命题是否正确，并简要给出理由）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">A \in \mathbb{R}^{3\times 5}</span>，<span class="tex-math">\operatorname{rank}(A) = 3</span>，则 <span class="tex-math">\exists b \in \mathbb{R}^3</span>，使得 <span class="tex-math">Ax = b</span> 只有唯一解。</p>
<p><strong>【解答】</strong> 错误的。</p>
<p>考虑 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 &amp; 0 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 1 &amp; 0 &amp; 0 \end{pmatrix}</span>，<span class="tex-math">b = \begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix}</span> 即可。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>如果 <span class="tex-math">A, B \in \mathbb{R}^{m\times n}</span>，<span class="tex-math">\operatorname{tr}((A - B)(A^T - B^T)) = 0</span>，则 <span class="tex-math">A = B</span>。</p>
<p><strong>【解答】</strong> 正确的。</p>
<p>注意到 <span class="tex-math">\operatorname{tr}((A - B)(A^T - B^T))</span> 是 <span class="tex-math">A - B</span> 所有元素的平方的和，所以 <span class="tex-math">\operatorname{tr}((A - B)(A^T - B^T)) = 0</span> 等价于 <span class="tex-math">A - B = 0</span>，等于<span class="exam-errata">（勘误：应为“等价于”）</span><span class="tex-math">A = B</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设向量组 <span class="tex-math">\alpha_1, \ldots, \alpha_r</span> 线性无关，<span class="tex-math">\beta = \lambda_1\alpha_1 + \cdots + \lambda_r\alpha_r</span> 且 <span class="tex-math">\lambda_i \neq 0</span>，<span class="tex-math">i = 1, \ldots, r</span>，则 <span class="tex-math">\alpha_1, \ldots, \alpha_{i-1}, \beta,  \alpha_{i+1}, \ldots, \alpha_r</span> 线性无关。</p>
<p><strong>【解答】</strong> 正确的。</p>
<p>注意到基 <span class="tex-math">\alpha_1, \ldots, \alpha_r</span> 到向量组 <span class="tex-math">\alpha_1, \ldots, \alpha_{i-1}, \beta, \alpha_{i+1}, \ldots, \alpha_r</span> 的过渡矩阵为 <span class="tex-math tex-display">\begin{pmatrix}
    1 &amp; \cdots &amp; 0 &amp; \lambda_1 &amp; 0 &amp; \cdots &amp; 0 \\
    \vdots &amp; &amp; \vdots &amp; \vdots &amp; \vdots &amp; &amp; \vdots \\
    0 &amp; \cdots &amp; 0 &amp; \lambda_i &amp; 0 &amp; \cdots &amp; 0 \\
    \vdots &amp; &amp; \vdots &amp; \vdots &amp; \vdots &amp; &amp; \vdots \\
    0 &amp; \cdots &amp; 0 &amp; \lambda_r &amp; 0 &amp; \cdots &amp; 1
  \end{pmatrix}</span> <span class="exam-errata">（勘误：上式主对角线上除第 <span class="tex-math">i</span> 项为 <span class="tex-math">\lambda_i</span> 外其余均为 <span class="tex-math">1</span>）</span>是一个可逆矩阵，所以两个向量组的秩相同，从而两个向量组都线性无关。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">A \in \mathbb{R}^{m\times n}</span>，<span class="tex-math">B \in \mathbb{R}^{n\times m}</span>，<span class="tex-math">\det(AB) = \det(BA)</span>。</p>
<p><strong>【解答】</strong> 错误的。反例为本卷填空第二题。</p>
</dd>
</dl>
</div>

## 三、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>已知 <span class="tex-math tex-display">\begin{cases}
    x_1 + x_2 - 2x_4 = -6, \\
    4x_1 - x_2 - x_3 - x_4 = 1, \\
    3x_1 - x_2 - x_3 = 3
  \end{cases}
  \quad\text{与}\quad
  \begin{cases}
    x_1 + ax_2 - x_3 - x_4 = -5, \\
    bx_1 - x_3 - 2x_4 = -3, \\
    x_3 - 2x_4 = 1 - c
  \end{cases}</span> 同解，求 <span class="tex-math">a, b, c</span> 的值。</p>
<p><strong>【解答】</strong> 解第一个方程组得到方程组的解为 <span class="tex-math tex-display">x = \begin{pmatrix} -2 \\ -4 \\ -5 \\ 0 \end{pmatrix} + t \begin{pmatrix} 1 \\ 1 \\ 2 \\ 1 \end{pmatrix}.</span> 直接代入到第二个方程组整理得到 <span class="tex-math tex-display">\begin{cases}
    (a - 2)t = 4a - 8, \\
    (b - 4)t = 2b - 8, \\
    0 = 6 - c.
  \end{cases}</span> 于是得到 <span class="tex-math">a = 2</span>，<span class="tex-math">b = 4</span>，<span class="tex-math">c = 6</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">n\;(&gt;1)</span> 阶方阵 <span class="tex-math tex-display">A = \begin{pmatrix}
    0 &amp; 1 &amp; \cdots &amp; 1 \\
    1 &amp; 2 &amp; \cdots &amp; 0 \\
    \vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
    1 &amp; 0 &amp; \cdots &amp; 2
  \end{pmatrix},</span> 求 <span class="tex-math">\det A</span> 及 <span class="tex-math">A^{-1}</span>。</p>
<p><strong>【解答】</strong> 本题采用归纳法，即 <span class="tex-math">n</span> 阶方阵 <span class="tex-math">A</span> 的 <span style="color: red">[原参考解答此处中断，未给出后续过程]</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\mathbb{R}^{2\times 2}</span> 为实数域上所有 <span class="tex-math">2 \times 2</span> 阶矩阵组成的集合，按矩阵的加法数乘构成线性空间。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">S = \left\{ \begin{pmatrix} 1 &amp; 1 \\ 1 &amp; 1 \end{pmatrix}, \begin{pmatrix} -1 &amp; 1 \\ -1 &amp; 1 \end{pmatrix}, \begin{pmatrix} -1 &amp; 1 \\ 1 &amp; -1 \end{pmatrix}, \begin{pmatrix} -1 &amp; -1 \\ 1 &amp; 1 \end{pmatrix} \right\}</span> 构成 <span class="tex-math">\mathbb{R}^{2\times 2}</span> 上的一组基；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求基 <span class="tex-math">S</span> 到自然基 <span class="tex-math">(E_{ij})_{1\le i,j\le 2}</span> 的过渡矩阵 <span class="tex-math">T</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">\begin{pmatrix} 1 &amp; 2 \\ 3 &amp; 4 \end{pmatrix}</span> 在基 <span class="tex-math">S</span> 下的坐标。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>考察自然基 <span class="tex-math">E_{ij}</span> 到 <span class="tex-math">S</span> 的过渡矩阵为 <span class="tex-math tex-display">M = \begin{pmatrix}
      1 &amp; -1 &amp; -1 &amp; -1 \\
      1 &amp; 1 &amp; 1 &amp; -1 \\
      1 &amp; -1 &amp; 1 &amp; 1 \\
      1 &amp; 1 &amp; -1 &amp; 1
    \end{pmatrix}.</span> 对该矩阵做初等变换得到 <span class="tex-math tex-display">\begin{align*}
    \begin{pmatrix}
      1 &amp; -1 &amp; -1 &amp; -1 \\
      1 &amp; 1 &amp; 1 &amp; -1 \\
      1 &amp; -1 &amp; 1 &amp; 1 \\
      1 &amp; 1 &amp; -1 &amp; 1
    \end{pmatrix}
    &amp;\longrightarrow
    \begin{pmatrix}
      1 &amp; -1 &amp; -1 &amp; -1 \\
      0 &amp; 2 &amp; 2 &amp; 0 \\
      0 &amp; 0 &amp; 2 &amp; 2 \\
      0 &amp; 2 &amp; 0 &amp; 2
    \end{pmatrix} \\
    &amp;\longrightarrow
    \begin{pmatrix}
      1 &amp; -1 &amp; -1 &amp; -1 \\
      0 &amp; 2 &amp; 2 &amp; 0 \\
      0 &amp; 0 &amp; 2 &amp; 2 \\
      0 &amp; 0 &amp; -2 &amp; 2
    \end{pmatrix} \\
    &amp;\longrightarrow
    \begin{pmatrix}
      1 &amp; -1 &amp; -1 &amp; -1 \\
      0 &amp; 2 &amp; 2 &amp; 0 \\
      0 &amp; 0 &amp; 2 &amp; 2 \\
      0 &amp; 0 &amp; 0 &amp; 4
    \end{pmatrix}.
\end{align*}</span> 所以过渡矩阵 <span class="tex-math">M</span> 可逆，从而 <span class="tex-math">S</span> 是一组基。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>继续按照上面的步骤将 <span class="tex-math">M</span> 与单位矩阵同时进行初等变换可以得到 <span class="tex-math tex-display">T = M^{-1} = \begin{pmatrix}
      \frac{1}{4} &amp; \frac{1}{4} &amp; \frac{1}{4} &amp; \frac{1}{4} \\
      -\frac{1}{4} &amp; \frac{1}{4} &amp; -\frac{1}{4} &amp; \frac{1}{4} \\
      -\frac{1}{4} &amp; \frac{1}{4} &amp; \frac{1}{4} &amp; -\frac{1}{4} \\
      -\frac{1}{4} &amp; -\frac{1}{4} &amp; \frac{1}{4} &amp; \frac{1}{4}
    \end{pmatrix}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{pmatrix} 1 &amp; 2 \\ 3 &amp; 4 \end{pmatrix}
    = \begin{pmatrix} E_{11} &amp; E_{12} &amp; E_{21} &amp; E_{22} \end{pmatrix} \begin{pmatrix} 1 \\ 2 \\ 3 \\ 4 \end{pmatrix}
    = \begin{pmatrix} S_1 &amp; S_2 &amp; S_3 &amp; S_4 \end{pmatrix} T \begin{pmatrix} 1 \\ 2 \\ 3 \\ 4 \end{pmatrix}.</span> 所以原矩阵在 <span class="tex-math">S</span> 下的坐标就是 <span class="tex-math tex-display">T \begin{pmatrix} 1 \\ 2 \\ 3 \\ 4 \end{pmatrix}
    = \begin{pmatrix} \frac{5}{2} \\ \frac{1}{2} \\ 0 \\ 1 \end{pmatrix}.</span></p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">A \in F^{m\times n}</span>，<span class="tex-math">B \in F^{n\times m}</span>，证明：<span class="tex-math">n + \operatorname{rank}(I_m - AB) = m + \operatorname{rank}(I_n - BA)</span>。</p>
<p><strong>【解答】</strong> 注意到等式左右分别是下列两个矩阵的秩 <span class="tex-math tex-display">\begin{pmatrix} I_n &amp; 0 \\ 0 &amp; I_m - AB \end{pmatrix}, \quad
  \begin{pmatrix} I_n - BA &amp; 0 \\ 0 &amp; I_m \end{pmatrix},</span> 只需要说明两个矩阵相抵即可。 <span class="tex-math tex-display">\begin{pmatrix} I_n &amp; 0 \\ 0 &amp; I_m - AB \end{pmatrix}
  \begin{pmatrix} I_n &amp; B \\ 0 &amp; I_m \end{pmatrix}
  = \begin{pmatrix} I_n &amp; B \\ 0 &amp; I_m - AB \end{pmatrix},</span> <span class="tex-math tex-display">\begin{pmatrix} I_n &amp; 0 \\ A &amp; I_m \end{pmatrix}
  \begin{pmatrix} I_n &amp; 0 \\ 0 &amp; I_m - AB \end{pmatrix}
  \begin{pmatrix} I_n &amp; B \\ 0 &amp; I_m \end{pmatrix}
  = \begin{pmatrix} I_n &amp; B \\ A &amp; I_m \end{pmatrix}.</span> 下面再对右侧矩阵做初等变换，将其变换到 <span class="tex-math">\begin{pmatrix} I_n &amp; B \\ A &amp; I_m \end{pmatrix}</span>： <span class="tex-math tex-display">\begin{pmatrix} I_n - BA &amp; 0 \\ 0 &amp; I_m \end{pmatrix}
  \begin{pmatrix} I_n &amp; 0 \\ A &amp; I_m \end{pmatrix}
  = \begin{pmatrix} I_n - BA &amp; 0 \\ A &amp; I_m \end{pmatrix},</span> <span class="tex-math tex-display">\begin{pmatrix} I_n &amp; B \\ 0 &amp; I_m \end{pmatrix}
  \begin{pmatrix} I_n - BA &amp; 0 \\ 0 &amp; I_m \end{pmatrix}
  \begin{pmatrix} I_n &amp; 0 \\ A &amp; I_m \end{pmatrix}
  = \begin{pmatrix} I_n - BA &amp; B \\ A &amp; I_m \end{pmatrix}</span> <span class="exam-errata">（勘误：上式右端左上块应为 <span class="tex-math">I_n</span>）</span>。</p>
<p>综上，左右两个矩阵相抵，从而秩相同，从而原等式成立。</p>
</dd>
</dl>
</div>
