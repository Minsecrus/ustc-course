---
title: "2016 年秋季学期线性代数 B1 期中试卷及参考解答"
---

# 2016 年秋季学期线性代数 B1 期中试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2016-fall-midterm) / [答案](/math/linear-algebra-b1/2016-fall-midterm-answers) / **试题+答案** · [下载 PDF（102 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2016-fall-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2016-fall-midterm/2016-fall-midterm.tex)

</div>

## 一、填空题（每题 4 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设矩阵 <span class="tex-math">A = \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \beta_1 \end{pmatrix}</span>，<span class="tex-math">B = \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \beta_2 \end{pmatrix}</span>，其中 <span class="tex-math">\alpha_1, \alpha_2, \beta_1, \beta_2</span> 均为 3 维列向量，并且 <span class="tex-math">|A| = 1</span>，<span class="tex-math">|A - 2B| = -2</span>，则 <span class="tex-math">|B| = \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\det(A - 2B)
&amp;= \det\begin{pmatrix} -\alpha_1 &amp; -\alpha_2 &amp; \beta_1 - 2\beta_2 \end{pmatrix} \\
&amp;= \det\begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \beta_1 - 2\beta_2 \end{pmatrix} \\
&amp;= \det\begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \beta_1 \end{pmatrix} - 2\begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \beta_2 \end{pmatrix} \\
&amp;= |A| - 2|B|.
\end{align*}</span> <span class="exam-errata">（勘误：第 3 行第二项漏写 <span class="tex-math">\det</span>）</span> 将 <span class="tex-math">|A - 2B| = -2</span> 与 <span class="tex-math">|A| = 1</span> 代入即得 <span class="tex-math">|B| = \frac{3}{2}</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设矩阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 &amp; 1 &amp; 1 \\ 1 &amp; 2 &amp; 3 &amp; 4 \end{pmatrix}</span>，<span class="tex-math">A^T</span> 是 <span class="tex-math">A</span> 的转置矩阵，则矩阵 <span class="tex-math">A^T A</span> 的秩等于 <span class="tex-math">\underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\operatorname{rank}(A^T A) = \operatorname{rank}(A) = 2</span>．证明可以参考 2019–2020 第一学期期中填空第一题．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>以 <span class="tex-math">\mathbb{R}^3</span> 中三个向量 <span class="tex-math">e_1 = (1, 1, 1)</span>，<span class="tex-math">e_2 = (2, 3, 1)</span>，<span class="tex-math">e_3 = (0, 0, 1)</span> 为基，向量 <span class="tex-math">(2, 5, 1)</span> 的坐标是 <span class="tex-math">\underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="exam-note">（注：原参考解答未收录此题解答）</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为四阶方阵，<span class="tex-math">A^*</span> 为 <span class="tex-math">A</span> 的伴随矩阵，如果 <span class="tex-math">A</span> 的秩为 2，则 <span class="tex-math">A^* X = 0</span> 的解空间的维数为 <span class="tex-math">\underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> 书上有这样一个结论（例题）： <span class="tex-math tex-display">\operatorname{rank}(A^*) = \begin{cases}
n, &amp; \operatorname{rank}(A) = n, \\
n - 1, &amp; \operatorname{rank}(A) = n - 1, \\
0, &amp; \operatorname{rank}(A) &lt; n - 1.
\end{cases}</span> <span class="exam-errata">（勘误：<span class="tex-math">\operatorname{rank}(A) = n - 1</span> 时 <span class="tex-math">\operatorname{rank}(A^*)</span> 应为 <span class="tex-math">1</span>）</span> 利用这个结论可以得到这里 <span class="tex-math">\operatorname{rank}(A^*) = 0</span>，所以方程组的解空间维数为 <span class="tex-math">4</span>．</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix}
2x &amp; x &amp; 1 &amp; 2 \\
1 &amp; x &amp; 3 &amp; -1 \\
1 &amp; 1 &amp; x &amp; 2 \\
x &amp; 1 &amp; 2 &amp; x
\end{pmatrix}</span>，<span class="tex-math">f(X) = \det A</span><span class="exam-errata">（勘误：应为 <span class="tex-math">f(x) = \det A</span>）</span>，则 <span class="tex-math">f(x)</span> 中 <span class="tex-math">x^3</span> 的系数为 <span class="tex-math">\underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> 有两种方法，可以考虑直接把行列式算出来，计算量不算太大，是可以接受的。另一种是用行列式的完全展开定义考察可能取出 <span class="tex-math">x^3</span> 的下标排列。以按行展开为例，合适的列指标排列只有 <span class="tex-math tex-display">\begin{pmatrix} 2 &amp; 1 &amp; 3 &amp; 4 \end{pmatrix},\qquad
\begin{pmatrix} 2 &amp; 4 &amp; 3 &amp; 1 \end{pmatrix},\qquad
\begin{pmatrix} 4 &amp; 2 &amp; 3 &amp; 1 \end{pmatrix}.</span> 它们的逆序数分别是 <span class="tex-math">1, 4, 5</span>． 所以 <span class="tex-math">x^3</span> 的系数是 <span class="tex-math tex-display">-1 + (-1) - 2 = -4.</span></p>
</dd>
</dl>
</div>

## 二、判断题（每题 5 分，共 20 分）

<div class="exam-body" v-pre>
<p>判断下列命题是否正确，并简要给出理由．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若非齐次线性方程组 <span class="tex-math">Ax = b</span> 对应的齐次线性方程组 <span class="tex-math">Ax = 0</span> 只有零解，则 <span class="tex-math">Ax = b</span> 有唯一解．</p>
<p><strong>【解答】</strong> 错误的． 考虑 <span class="tex-math">A = \begin{pmatrix} 1 \\ 1 \end{pmatrix}</span>，<span class="tex-math">b = \begin{pmatrix} 1 \\ 2 \end{pmatrix}</span>，则 <span class="tex-math">Ax = 0</span> 有唯一解 <span class="tex-math">x = 0</span>，但是 <span class="tex-math">Ax = b</span> 无解．</p>
<p><strong>Rmk.</strong> <span class="tex-math">Ax = 0</span> 只有零解等价于 <span class="tex-math">A</span> 列满秩．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若矩阵 <span class="tex-math">A, B</span> 满足 <span class="tex-math">AB, BA</span> 都有定义，则 <span class="tex-math">\det(AB) = \det(BA)</span>．</p>
<p><strong>【解答】</strong> 错误的． 考虑 <span class="tex-math">A = \begin{pmatrix} 0 &amp; 1 \end{pmatrix}</span>，<span class="tex-math">B = \begin{pmatrix} 0 \\ 1 \end{pmatrix}</span>，则 <span class="tex-math">AB = 1</span>，<span class="tex-math">BA = \begin{pmatrix} 0 &amp; 0 \\ 0 &amp; 1 \end{pmatrix}</span>．则 <span class="tex-math">\det(AB) = 1</span>，<span class="tex-math">\det(BA) = 0</span>．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若向量组 <span class="tex-math">\beta_1, \beta_2, \dots, \beta_m</span> 可以由向量组 <span class="tex-math">\alpha_1, \alpha_2, \dots, \alpha_s</span> 线性表示，则向量组 <span class="tex-math">\beta_1, \beta_2, \dots, \beta_m</span> 线性相关．</p>
<p><strong>【解答】</strong> 错误的． 考虑 <span class="tex-math">m = s = 1</span>，<span class="tex-math">\alpha_1 = \beta_1 = 1</span>．则 <span class="tex-math">\beta_1</span> 可以由 <span class="tex-math">\alpha_1</span> 线性表示，但是 <span class="tex-math">\beta_1</span> 线性无关．</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^{n\times n}</span> 是所有 <span class="tex-math">n</span> 阶实方阵按照矩阵线性运算所构成的实数域上的线性空间，<span class="tex-math">W</span> 是所有迹等于零的 <span class="tex-math">n</span> 阶实方阵构成的集合，则 <span class="tex-math">W</span> 是 <span class="tex-math">\mathbb{R}^{n\times n}</span> 的子空间．</p>
<p><strong>【解答】</strong> 正确的． 验证子空间只需要验证对加法数乘封闭． 对任意的 <span class="tex-math">A, B \in W</span>，有 <span class="tex-math tex-display">\operatorname{tr}(A + B) = \operatorname{tr}(A) + \operatorname{tr}(B) = 0 + 0 = 0,</span> 则 <span class="tex-math">W</span> 关于加法封闭．对于任意的 <span class="tex-math">A \in W, \lambda \in \mathbb{R}</span>，有 <span class="tex-math tex-display">\operatorname{tr}(\lambda A) = \lambda \operatorname{tr}(A) = \lambda \cdot 0 = 0,</span> 即 <span class="tex-math">W</span> 关于数乘封闭．则 <span class="tex-math">W</span> 是 <span class="tex-math">\mathbb{R}^{n\times n}</span> 的子空间．</p>
</dd>
</dl>
</div>

## 三、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 阶方阵 <span class="tex-math tex-display">A = \begin{pmatrix}
1 &amp; \frac{1}{2} &amp; 0 &amp; \cdots &amp; 0 \\
0 &amp; 1 &amp; \frac{1}{2} &amp; \cdots &amp; 0 \\
\vdots &amp; \vdots &amp; \vdots &amp; \vdots &amp; \vdots \\
0 &amp; 0 &amp; \cdots &amp; 1 &amp; \frac{1}{2} \\
0 &amp; 0 &amp; 0 &amp; \cdots &amp; 1
\end{pmatrix},</span> 求 <span class="tex-math">A</span> 的逆矩阵．（12分）</p>
<p><strong>【解答】</strong> 一种方法是将 <span class="tex-math">A</span> 与单位矩阵同时进行初等行变换进行操作．下面用一道书上的例题类似的方法来做．参考书上第四章习题第 13 题：</p>
<p>设方阵 <span class="tex-math">A</span> 满足 <span class="tex-math">A^k = 0</span>，<span class="tex-math">k</span> 为正整数．证明：<span class="tex-math">I + A</span> 可逆，并求 <span class="tex-math">(I + A)^{-1}</span>．</p>
<p>可以看到，令 <span class="tex-math tex-display">J = \begin{pmatrix}
0 &amp; \frac{1}{2} &amp; 0 &amp; \cdots &amp; 0 &amp; 0 \\
0 &amp; 0 &amp; \frac{1}{2} &amp; \cdots &amp; 0 &amp; 0 \\
\vdots &amp; \vdots &amp; \vdots &amp; &amp; \vdots &amp; \vdots \\
0 &amp; 0 &amp; 0 &amp; \cdots &amp; 0 &amp; \frac{1}{2} \\
0 &amp; 0 &amp; 0 &amp; \cdots &amp; 0 &amp; 0
\end{pmatrix},</span> 则 <span class="tex-math">J</span> 与上面这题的 <span class="tex-math">A</span> 就有一样的条件，即 <span class="tex-math">J^n = 0</span>．则原题等价于求 <span class="tex-math">(I + J)^{-1}</span>．注意到 <span class="tex-math">I</span> 与 <span class="tex-math">J</span> 可交换，则有等式成立： <span class="tex-math tex-display">(I + J)(I - J + J^2 - \cdots + (-1)^{n-1} J^{n-1}) = I - J^n = I.</span> <span class="exam-errata">（勘误：严格应为 <span class="tex-math">I - (-J)^n = I</span>）</span> 于是 <span class="tex-math tex-display">(I + J)^{-1} = I - J + J^2 - \cdots + (-1)^{n-1} J^{n-1}.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math tex-display">\alpha_1 = \begin{pmatrix} a \\ 2 \\ 0 \end{pmatrix},\quad
\alpha_2 = \begin{pmatrix} -2 \\ 1 \\ 5 \end{pmatrix},\quad
\alpha_3 = \begin{pmatrix} -1 \\ 1 \\ 4 \end{pmatrix},\quad
\beta = \begin{pmatrix} 1 \\ 0 \\ b \end{pmatrix}.</span> 试问 <span class="tex-math">a, b</span> 满足什么条件时，（20分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\beta</span> 可以由 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 线性表示，且表示方法唯一；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\beta</span> 不能由 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 线性表示；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\beta</span> 可以由 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 线性表示，但是表示方法不唯一，并且求出所有的表示方法．</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>原命题等价于向量组 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 线性无关，即它们排列成的矩阵秩为 3．对矩阵做线性变换： <span class="tex-math tex-display">\begin{align*}
\begin{pmatrix} a &amp; -2 &amp; -1 \\ 2 &amp; 1 &amp; 1 \\ 0 &amp; 5 &amp; 4 \end{pmatrix}
&amp;\to \begin{pmatrix} a + 2 &amp; -1 &amp; 0 \\ 2 &amp; 1 &amp; 1 \\ -8 &amp; 1 &amp; 0 \end{pmatrix} \\
&amp;\to \begin{pmatrix} a - 6 &amp; 0 &amp; 0 \\ 10 &amp; 0 &amp; 1 \\ -8 &amp; 1 &amp; 0 \end{pmatrix}.
\end{align*}</span> 则原矩阵秩为 3 等价于 <span class="tex-math">a - 6 \neq 0</span>，即 <span class="tex-math">a \neq 6</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>记 <span class="tex-math">A = \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 \end{pmatrix}</span>，则原命题等价于 <span class="tex-math">\operatorname{rank}(A) \neq \operatorname{rank}\begin{pmatrix} A &amp; b \end{pmatrix}</span><span class="exam-errata">（勘误：末列应为 <span class="tex-math">\beta</span>）</span>．对 <span class="tex-math">\begin{pmatrix} A &amp; b \end{pmatrix}</span><span class="exam-errata">（勘误：末列应为 <span class="tex-math">\beta</span>）</span> 做初等变换： <span class="tex-math tex-display">\begin{align*}
\begin{pmatrix} a &amp; -2 &amp; -1 &amp; 1 \\ 2 &amp; 1 &amp; 1 &amp; 0 \\ 0 &amp; 5 &amp; 4 &amp; b \end{pmatrix}
&amp;\to \begin{pmatrix} a + 2 &amp; -1 &amp; 0 &amp; 1 \\ 2 &amp; 1 &amp; 1 &amp; 0 \\ -8 &amp; 1 &amp; 0 &amp; b \end{pmatrix} \\
&amp;\to \begin{pmatrix} a - 6 &amp; 0 &amp; 0 &amp; 1 + b \\ 10 &amp; 0 &amp; 1 &amp; -b \\ -8 &amp; 1 &amp; 0 &amp; b \end{pmatrix}.
\end{align*}</span> 则原命题等价于 <span class="tex-math">a = 6,\, b \neq -1</span>．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>初等变换同 (2)．原命题等价于 <span class="tex-math">\operatorname{rank}(A) = \operatorname{rank}\begin{pmatrix} A &amp; b \end{pmatrix} &lt; 3</span><span class="exam-errata">（勘误：末列应为 <span class="tex-math">\beta</span>）</span>，即 <span class="tex-math">a = 6,\, b \neq -1</span><span class="exam-errata">（勘误：应为 <span class="tex-math">b = -1</span>；原解答未求出所有表示方法）</span>．</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^{2\times 2}</span> 是所有 2 阶实方阵对于矩阵的线性运算构成的线性空间，给定一组向量（14分） <span class="tex-math tex-display">I : A_1 = \begin{pmatrix} 5 &amp; 0 \\ 0 &amp; 0 \end{pmatrix},\quad
A_2 = \begin{pmatrix} 2 &amp; 1 \\ 0 &amp; 0 \end{pmatrix},\quad
A_3 = \begin{pmatrix} 0 &amp; 0 \\ 8 &amp; 5 \end{pmatrix},\quad
A_4 = \begin{pmatrix} 0 &amp; 0 \\ 3 &amp; 2 \end{pmatrix}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明向量组 <span class="tex-math">(I)</span> 是线性空间 <span class="tex-math">\mathbb{R}^{2\times 2}</span> 的一组基；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给定线性空间 <span class="tex-math">\mathbb{R}^{2\times 2}</span> 的另一组基 <span class="tex-math tex-display">II : B_1 = \begin{pmatrix} 9 &amp; 0 \\ 0 &amp; 0 \end{pmatrix},\quad
B_2 = \begin{pmatrix} 0 &amp; 2 \\ 0 &amp; 0 \end{pmatrix},\quad
B_3 = \begin{pmatrix} 0 &amp; 1 \\ 2 &amp; 0 \end{pmatrix},\quad
B_4 = \begin{pmatrix} 1 &amp; 0 \\ 1 &amp; 1 \end{pmatrix}.</span> 求基 <span class="tex-math">I</span> 到基 <span class="tex-math">II</span> 的过渡矩阵．</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>考察自然基到 <span class="tex-math">I</span> 的过渡矩阵为 <span class="tex-math tex-display">M = \begin{pmatrix}
5 &amp; 2 &amp; 0 &amp; 0 \\
0 &amp; 1 &amp; 0 &amp; 0 \\
0 &amp; 0 &amp; 8 &amp; 3 \\
0 &amp; 0 &amp; 5 &amp; 2
\end{pmatrix},</span> 进行分块分为四个 2 阶方阵，则 <span class="tex-math">M</span> 是一个准对角矩阵，且对角线上的块矩阵都可逆，所以 <span class="tex-math">M</span> 可逆．所以 <span class="tex-math">I</span> 是 <span class="tex-math">\mathbb{R}^{2\times 2}</span> 中的一组基．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>自然基到 <span class="tex-math">II</span> 的过渡矩阵为 <span class="tex-math tex-display">N = \begin{pmatrix}
9 &amp; 0 &amp; 0 &amp; 1 \\
0 &amp; 2 &amp; 1 &amp; 0 \\
0 &amp; 0 &amp; 2 &amp; 1 \\
0 &amp; 0 &amp; 0 &amp; 1
\end{pmatrix},</span> 则 <span class="tex-math">I</span> 到 <span class="tex-math">II</span> 的过渡矩阵为 <span class="tex-math tex-display">M^{-1}N = \begin{pmatrix}
\frac{9}{5} &amp; -\frac{4}{5} &amp; -\frac{2}{5} &amp; \frac{1}{5} \\
0 &amp; 2 &amp; 1 &amp; 0 \\
0 &amp; 0 &amp; 4 &amp; -1 \\
0 &amp; 0 &amp; -10 &amp; 3
\end{pmatrix}.</span></p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">F</span> 为数域，<span class="tex-math">A \in F^{n\times n}</span>，且满足 <span class="tex-math">A^2 = I</span>，这里 <span class="tex-math">I</span> 是 <span class="tex-math">n</span> 阶单位阵．（14分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\operatorname{rank}(A + I) + \operatorname{rank}(A - I) = n</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">W_1 = \{x \in F^n \mid Ax = x\}</span>，<span class="tex-math">W_2 = \{x \in F^n \mid Ax = -x\}</span>．证明：<span class="tex-math">W_1</span> 及 <span class="tex-math">W_2</span> 为 <span class="tex-math">F^n</span> 的子空间，并且 <span class="tex-math">W_1</span> 的一组基和 <span class="tex-math">W_2</span> 的一组基合并起来构成 <span class="tex-math">F^n</span> 的一组基．</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>Rmk.</strong> 从后半学期的角度来看，这里实际上就是要证明 <span class="tex-math">A</span> 可以相似对角化到矩阵 <span class="tex-math">\begin{pmatrix} I_r &amp; 0 \\ 0 &amp; 0 \end{pmatrix}</span><span class="exam-errata">（勘误：应为 <span class="tex-math">\begin{pmatrix} I_r &amp; 0 \\ 0 &amp; -I_{n-r} \end{pmatrix}</span>）</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>利用 sylvester 不等式可以得到 <span class="tex-math tex-display">\operatorname{rank}(A + I) + \operatorname{rank}(A - I) \leqslant n + \operatorname{rank}((A + I)(A - I)) = n.</span> 另一方面，有 <span class="tex-math tex-display">\operatorname{rank}(A + I) + \operatorname{rank}(A - I) \geqslant \operatorname{rank}((A + I) - (A - I)) = n.</span> 结合上述两个不等式就可以得到 <span class="tex-math tex-display">\operatorname{rank}(A + I) + \operatorname{rank}(A - I) = n.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>首先证明 <span class="tex-math">W_1</span> 是 <span class="tex-math">F^n</span> 的子空间．只需要验证对于加法与数乘封闭．首先，对于任意的 <span class="tex-math">x_1, x_2 \in W_1</span>，有 <span class="tex-math tex-display">A(x_1 + x_2) = Ax_1 + Ax_2 = x_1 + x_2,</span> 所以 <span class="tex-math">W_1</span> 关于加法封闭．对任意的 <span class="tex-math">x \in W_1, \alpha \in F</span>，有 <span class="tex-math tex-display">A(\alpha x) = \alpha A(x) = \alpha x,</span> 所以 <span class="tex-math">W_1</span> 关于数乘封闭．综上 <span class="tex-math">W_1</span> 是 <span class="tex-math">F^n</span> 的子空间，类似可得 <span class="tex-math">W_2</span> 是 <span class="tex-math">F^n</span> 的子空间．下面来证明后半部分．</p>
<p>首先 <span class="tex-math">\dim(W_1) = n - \operatorname{rank}(A - I)</span>，<span class="tex-math">\dim(W_2) = n - \operatorname{rank}(A + I)</span>，结合 (1) 可以知道 <span class="tex-math tex-display">\dim(W_1) + \dim(W_2) = n.</span> 于是，如果取出 <span class="tex-math">W_1</span> 的一组基 <span class="tex-math">\{\alpha_i\},\, i = 1, \cdots, r</span>，则可以取出 <span class="tex-math">W_2</span> 的一组基 <span class="tex-math">\{\beta_j\},\, j = i, \cdots, n - r</span><span class="exam-errata">（勘误：应为 <span class="tex-math">j = 1, \cdots, n - r</span>）</span>．下面只需要证明 <span class="tex-math">\{\alpha_1, \cdots, \alpha_r, \beta_1, \cdots, \beta_{n-r}\}</span> 线性无关．假设它们线性相关，则存在一系列系数 <span class="tex-math">\lambda_i, \mu_j</span><span class="exam-errata">（勘误：未注明不全为零）</span>，使得 <span class="tex-math tex-display">\lambda_1 \alpha_1 + \cdots + \lambda_r \alpha_r + \mu_1 \beta_1 + \cdots + \mu_{n-r} \beta_{n-r} = 0.</span> 等式两边同时作用 <span class="tex-math">A</span> 得到 <span class="tex-math tex-display">\begin{align*}
A(\lambda_1 \alpha_1 + \cdots + \lambda_r \alpha_r + \mu_1 \beta_1 + \cdots + \mu_{n-r} \beta_{n-r})
&amp;= \lambda_1 \alpha_1 + \cdots + \lambda_r \alpha_r - \mu_1 \beta_1 + \cdots - \mu_{n-r} \beta_{n-r} \\
&amp;= 0.
\end{align*}</span> 记 <span class="tex-math">\alpha = \lambda_1 \alpha_1 + \cdots + \lambda_r \alpha_r</span>，<span class="tex-math">\beta = \mu_1 \beta_1 + \cdots + \mu_{n-r} \beta_{n-r}</span>，则上述两个方程就变成了 <span class="tex-math tex-display">\alpha + \beta = 0,</span> <span class="tex-math tex-display">\alpha - \beta = 0.</span> 于是得到 <span class="tex-math">\alpha = \beta = 0</span>，再结合 <span class="tex-math">\alpha, \beta</span> 的定义，<span class="tex-math">\{\alpha_i\}, \{\beta_j\}</span> 分别是一组基可以得到 <span class="tex-math">\lambda_i = \mu_j = 0,\, i = 1, \cdots, r,\, j = 1, \cdots, n - r</span>．所以 <span class="tex-math">\{\alpha_1, \cdots, \alpha_r, \beta_1, \cdots, \beta_{n-r}\}</span> 线性无关，从而它们是 <span class="tex-math">F^n</span> 中的一组基．</p>
</dd>
</dl>
</dd>
</dl>
</div>
