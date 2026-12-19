---
title: "2017 年春季学期线性代数 B1 期中试卷及参考解答"
---

# 2017 年春季学期线性代数 B1 期中试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2017-spring-midterm) / [答案](/math/linear-algebra-b1/2017-spring-midterm-answers) / **试题+答案** · [下载 PDF（72 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2017-spring-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2017-spring-midterm/2017-spring-midterm.tex)

</div>

## 一、填空题（每小题 4 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha_1 = (1, 3, 2)^T,\, \alpha_2 = (4, 4, 0)^T,\, \alpha_3 = (2, 5, 3)^T,\, \alpha_4 = (-1, 2, 3)^T</span>，则 <span class="tex-math">\operatorname{rank}(\alpha_1, \alpha_2, \alpha_3, \alpha_4) = \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">2</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 2 &amp; 1 \\ -1 &amp; -2 &amp; -1 \\ 2 &amp; 4 &amp; 2 \end{pmatrix}</span>，则 <span class="tex-math">A^{10} = \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">A</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶方阵，<span class="tex-math">\det(A) = 5</span>，<span class="tex-math">A^*</span> 为 <span class="tex-math">A</span> 的伴随方阵，则 <span class="tex-math">\det(A^*) = \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">5^{n-1}</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 5 &amp; 2 &amp; -1 \\ 0 &amp; 3 &amp; 1 &amp; -4 \\ 0 &amp; 0 &amp; -1 &amp; 2 \\ 1 &amp; 5 &amp; 2 &amp; 3 \end{pmatrix}</span>，<span class="tex-math">A_{ij}</span> 为代数余子式，则 <span class="tex-math">A_{14} - 3A_{24} + 2A_{34} - A_{44} = \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">6</span>．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>若向量 <span class="tex-math">\beta = (3, 9, 6)^T</span> 不能由向量组 <span class="tex-math">\alpha_1 = (1, 1, 2)^T,\, \alpha_2 = (1, 2, -1)^T,\, \alpha_3 = (1, -\lambda, 3)^T</span> 线性表示，则 <span class="tex-math">\lambda = \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">-\dfrac{2}{3}</span>．</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设分块矩阵 <span class="tex-math">A = \begin{pmatrix} O &amp; B \\ C &amp; O \end{pmatrix}</span>，其中 <span class="tex-math">B, C</span> 为 <span class="tex-math">n</span> 阶可逆方阵，<span class="tex-math">O</span> 为零矩阵，则 <span class="tex-math">(A^T)^{-1} = \underline{\hspace{3cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\begin{pmatrix} O &amp; (B^T)^{-1} \\ (C^T)^{-1} &amp; O \end{pmatrix}</span>．</p>
</dd>
</dl>
</div>

## 二、判断题（判断下列命题是否正确，并简要说明理由．每小题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 2 &amp; 3 &amp; -1 \\ 1 &amp; 5 &amp; -2 \\ 5 &amp; 11 &amp; -4 \end{pmatrix},\, B = \begin{pmatrix} 1 &amp; 0 &amp; -2 \\ 5 &amp; 0 &amp; 4 \\ 3 &amp; 0 &amp; 2 \end{pmatrix}</span>，则 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 不相抵．</p>
<p><strong>【解答】</strong> 错误．因为 <span class="tex-math">\operatorname{rank}(A) = \operatorname{rank}(B) = 2</span>，从而 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 相抵．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设数组空间 <span class="tex-math">F^n</span> 中的向量组 <span class="tex-math">\alpha_1, \alpha_2, \cdots, \alpha_m</span> 线性相关，<span class="tex-math">A \in F^{m \times l}</span>，<span class="tex-math">(\beta_1, \beta_2, \cdots, \beta_l) = (\alpha_1, \alpha_2, \cdots, \alpha_m) A</span>，则向量组 <span class="tex-math">\beta_1, \beta_2, \cdots, \beta_l</span> 也线性相关．</p>
<p><strong>【解答】</strong> 错误．不妨 <span class="tex-math">\alpha_1 \neq 0</span>，取 <span class="tex-math">A = (1, 0, \dots, 0)^T</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">A, B</span> 为 <span class="tex-math">n</span> 阶实方阵，则 <span class="tex-math">\operatorname{rank}(AB) = \operatorname{rank}(BA)</span>．</p>
<p><strong>【解答】</strong> 错误．取 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix},\, B = \begin{pmatrix} 0 &amp; 0 \\ 1 &amp; 0 \end{pmatrix}</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设向量组 <span class="tex-math">\alpha_1, \alpha_2, \cdots, \alpha_s</span> 的秩为 <span class="tex-math">r</span>，且任何向量 <span class="tex-math">\alpha_i\,(1 \le i \le s)</span> 均可以被 <span class="tex-math">\alpha_1, \alpha_2, \cdots, \alpha_r</span> 线性表示，则 <span class="tex-math">\alpha_1, \alpha_2, \cdots, \alpha_r</span> 是 <span class="tex-math">\alpha_1, \alpha_2, \cdots, \alpha_s</span> 的一个极大线性无关组．</p>
<p><strong>【解答】</strong> 正确．仅需说明 <span class="tex-math">\alpha_1, \alpha_2, \cdots, \alpha_r</span> 线性无关，可以反证得到．</p>
</dd>
</dl>
</div>

## 三、（本题 12 分）

<div class="exam-body" v-pre>
<p>当 <span class="tex-math">a</span> 取何值时，下列线性方程组 <span class="tex-math tex-display">\begin{cases}
x_1 + 2x_2 - 3x_3 + 4x_4 = 2, \\
3x_1 + 8x_2 - x_3 - 2x_4 = 0, \\
2x_1 + 5x_2 - 2x_3 + x_4 = a,
\end{cases}</span> 有解，并求出它的通解．</p>
<p><strong>【解答】</strong> 解： <span class="tex-math tex-display">\begin{pmatrix}
1 &amp; 2 &amp; -3 &amp; 4 &amp; 2 \\
3 &amp; 8 &amp; -1 &amp; -2 &amp; 0 \\
2 &amp; 5 &amp; -2 &amp; 1 &amp; a
\end{pmatrix}
\to
\begin{pmatrix}
1 &amp; 2 &amp; -3 &amp; 4 &amp; 2 \\
0 &amp; 2 &amp; 8 &amp; -14 &amp; -6 \\
0 &amp; 1 &amp; 4 &amp; -7 &amp; a - 4
\end{pmatrix}
\to
\begin{pmatrix}
1 &amp; 2 &amp; -3 &amp; 4 &amp; 2 \\
0 &amp; 2 &amp; 8 &amp; -14 &amp; -6 \\
0 &amp; 0 &amp; 0 &amp; 0 &amp; a - 1
\end{pmatrix}.</span> 因此，当 <span class="tex-math">a = 1</span> 时有解，其通解为 <span class="tex-math tex-display">x = t_1 \begin{pmatrix} 11 \\ -4 \\ 1 \\ 0 \end{pmatrix}
  + t_2 \begin{pmatrix} -18 \\ 7 \\ 0 \\ 1 \end{pmatrix}
  + \begin{pmatrix} 8 \\ -3 \\ 0 \\ 0 \end{pmatrix}.</span></p>
</div>

## 四、（本题 16 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n</span> 阶方阵 <span class="tex-math tex-display">A = \begin{pmatrix}
1 &amp; 1 &amp; 1 &amp; \cdots &amp; 1 \\
-1 &amp; 1 &amp; 1 &amp; \cdots &amp; 1 \\
\vdots &amp; \vdots &amp; \ddots &amp; \vdots &amp; \vdots \\
-1 &amp; -1 &amp; \cdots &amp; 1 &amp; 1 \\
-1 &amp; -1 &amp; \cdots &amp; -1 &amp; 1
\end{pmatrix},</span> 求 <span class="tex-math">\det(A)</span> 及 <span class="tex-math">A^{-1}</span>．</p>
<p><strong>【解答】</strong> 解：利用初等行变换求解得 <span class="tex-math">\det(A) = 2^{n-1}</span> 及 <span class="tex-math tex-display">A = \begin{pmatrix}
\frac{1}{2} &amp; -\frac{1}{2} &amp; 0 &amp; \cdots &amp; 0 \\
0 &amp; \frac{1}{2} &amp; -\frac{1}{2} &amp; \cdots &amp; 0 \\
\vdots &amp; \vdots &amp; \ddots &amp; \ddots &amp; \vdots \\
0 &amp; 0 &amp; \cdots &amp; \frac{1}{2} &amp; -\frac{1}{2} \\
\frac{1}{2} &amp; 0 &amp; \cdots &amp; 0 &amp; \frac{1}{2}
\end{pmatrix}.</span> <span class="exam-errata">（勘误：上式左端 <span class="tex-math">A</span> 应为 <span class="tex-math">A^{-1}</span>）</span></p>
</div>

## 五、（本题 16 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\mathbb{P}_3[x]</span> 为实数域 <span class="tex-math">\mathbb{R}</span> 上次数不超过 <span class="tex-math">3</span> 的多项式全体，按多项式的加法和数乘运算构成线性空间．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">S = \{1,\, x + 1,\, (x + 1)^2,\, (x + 1)^3\}</span> 构成 <span class="tex-math">\mathbb{P}_3[x]</span> 的一组基．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求基 <span class="tex-math">S</span> 到自然基 <span class="tex-math">\{1,\, x,\, x^2,\, x^3\}</span> 的过渡矩阵．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求多项式 <span class="tex-math">5 + 7x - x^2 + 13x^3</span> 在基 <span class="tex-math">S</span> 下的坐标．</p>
</dd>
</dl>
<p><strong>【解答】</strong> 解：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>由 <span class="tex-math">x^k = [(x + 1) - 1]^k</span> 及二项式展开可知 <span class="tex-math">\mathbb{P}_3[x]</span> 任一元素可由 <span class="tex-math">S</span> 线性表示．下证 <span class="tex-math">S</span> 是线性无关的．设 <span class="tex-math">\lambda_0 + \lambda_1(x + 1) + \lambda_2(x + 2)^2 + \lambda_3(x + 1)^3 = 0</span><span class="exam-errata">（勘误：第三项 <span class="tex-math">(x+2)^2</span> 应为 <span class="tex-math">(x+1)^2</span>）</span>，<span class="tex-math">x</span> 分别取四个不同的实数，再由 Vandermonde 行列式的性质知 <span class="tex-math">\lambda_0 = \cdots = \lambda_3 = 0</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math tex-display">(1, x, x^2, x^3) = \bigl(1, x + 1, (x + 1)^2, (x + 1)^3\bigr)
\begin{pmatrix}
1 &amp; -1 &amp; 1 &amp; -1 \\
0 &amp; 1 &amp; -2 &amp; 3 \\
0 &amp; 0 &amp; 1 &amp; -3 \\
0 &amp; 0 &amp; 0 &amp; 1
\end{pmatrix}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>多项式 <span class="tex-math">5 + 7x - x^2 + 13x^3</span> 在基 <span class="tex-math">S</span> 下的坐标为 <span class="tex-math tex-display">\begin{pmatrix}
1 &amp; -1 &amp; 1 &amp; -1 \\
0 &amp; 1 &amp; -2 &amp; 3 \\
0 &amp; 0 &amp; 1 &amp; -3 \\
0 &amp; 0 &amp; 0 &amp; 1
\end{pmatrix}
\begin{pmatrix} 5 \\ 7 \\ -1 \\ 13 \end{pmatrix}
=
\begin{pmatrix} -16 \\ 48 \\ -40 \\ 13 \end{pmatrix}.</span></p>
</dd>
</dl>
</div>

## 六、（本题 12 分）

<div class="exam-body" v-pre>
<p>设方阵 <span class="tex-math">A = (a_{ij})_{n \times n},\, c = \operatorname{tr}(A) = \sum_{i=1}^n a_{ii}</span>，已知 <span class="tex-math">\operatorname{rank}(A) = 1</span>，</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">A^2 = cA</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算 <span class="tex-math">\det(I + A)</span>，其中 <span class="tex-math">I</span> 为 <span class="tex-math">n</span> 阶单位方阵．</p>
</dd>
</dl>
<p><strong>【解答】</strong> 解：由 <span class="tex-math">\operatorname{rank}(A) = 1</span> 可知存在行向量 <span class="tex-math">\alpha, \beta</span> 使得 <span class="tex-math">A = \alpha^T \beta</span>．易知，<span class="tex-math">\operatorname{tr}(A) = \alpha\beta^T = \beta\alpha^T</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">A^2 = (\alpha^T \beta)(\alpha^T \beta) = \alpha^T(\beta\alpha^T)\beta = cA</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math tex-display">\det\begin{pmatrix} I_n &amp; -\alpha^T \\ \beta &amp; 1 \end{pmatrix}
= \det\!\left(
\begin{pmatrix} I_n &amp; -\alpha^T \\ \beta &amp; 1 \end{pmatrix}
\begin{pmatrix} I_n &amp; 0 \\ -\beta &amp; 1 \end{pmatrix}
\right)
= \det(I_n + \alpha^T \beta) = \det(I_n + A).</span> 又， <span class="tex-math tex-display">\det\begin{pmatrix} I_n &amp; -\alpha^T \\ \beta &amp; 1 \end{pmatrix}
= \det\!\left(
\begin{pmatrix} I_n &amp; 0 \\ -\beta &amp; 1 \end{pmatrix}
\begin{pmatrix} I_n &amp; -\alpha^T \\ \beta &amp; 1 \end{pmatrix}
\right)
= 1 + c.</span> 所以，<span class="tex-math">\det(I + A) = 1 + c</span>．</p>
</dd>
</dl>
</div>
