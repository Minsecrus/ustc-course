---
title: "2017 年春季学期线性代数 B1 期中试卷参考解答"
---

# 2017 年春季学期线性代数 B1 期中试卷参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2017-spring-midterm) / **答案** / [试题+答案](/math/linear-algebra-b1/2017-spring-midterm-with-answers) · [下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2017-spring-midterm-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2017-spring-midterm/2017-spring-midterm.tex)

</div>

## 一、填空题（每小题 4 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">2</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">A</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">5^{n-1}</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">6</span>．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">-\dfrac{2}{3}</span>．</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">\begin{pmatrix} O &amp; (B^T)^{-1} \\ (C^T)^{-1} &amp; O \end{pmatrix}</span>．</p>
</dd>
</dl>
</div>

## 二、判断题（判断下列命题是否正确，并简要说明理由．每小题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>错误．因为 <span class="tex-math">\operatorname{rank}(A) = \operatorname{rank}(B) = 2</span>，从而 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 相抵．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>错误．不妨 <span class="tex-math">\alpha_1 \neq 0</span>，取 <span class="tex-math">A = (1, 0, \dots, 0)^T</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>错误．取 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix},\, B = \begin{pmatrix} 0 &amp; 0 \\ 1 &amp; 0 \end{pmatrix}</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>正确．仅需说明 <span class="tex-math">\alpha_1, \alpha_2, \cdots, \alpha_r</span> 线性无关，可以反证得到．</p>
</dd>
</dl>
</div>

## 三、（本题 12 分）

<div class="exam-body" v-pre>
<p>解： <span class="tex-math tex-display">\begin{pmatrix}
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
<p>解：利用初等行变换求解得 <span class="tex-math">\det(A) = 2^{n-1}</span> 及 <span class="tex-math tex-display">A = \begin{pmatrix}
\frac{1}{2} &amp; -\frac{1}{2} &amp; 0 &amp; \cdots &amp; 0 \\
0 &amp; \frac{1}{2} &amp; -\frac{1}{2} &amp; \cdots &amp; 0 \\
\vdots &amp; \vdots &amp; \ddots &amp; \ddots &amp; \vdots \\
0 &amp; 0 &amp; \cdots &amp; \frac{1}{2} &amp; -\frac{1}{2} \\
\frac{1}{2} &amp; 0 &amp; \cdots &amp; 0 &amp; \frac{1}{2}
\end{pmatrix}.</span> <span class="exam-errata">（勘误：上式左端 <span class="tex-math">A</span> 应为 <span class="tex-math">A^{-1}</span>）</span></p>
</div>

## 五、（本题 16 分）

<div class="exam-body" v-pre>
<p>解：</p>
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
<p>解：由 <span class="tex-math">\operatorname{rank}(A) = 1</span> 可知存在行向量 <span class="tex-math">\alpha, \beta</span> 使得 <span class="tex-math">A = \alpha^T \beta</span>．易知，<span class="tex-math">\operatorname{tr}(A) = \alpha\beta^T = \beta\alpha^T</span>．</p>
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
