---
title: "2021 年春季学期线性代数 B1 期中试卷及参考解答"
---

# 2021 年春季学期线性代数 B1 期中试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2021-spring-midterm) / [答案](/math/linear-algebra-b1/2021-spring-midterm-answers) / **试题+答案** · [下载 PDF（100 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2021-spring-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2021-spring-midterm/2021-spring-midterm.tex)

</div>

## 一、填空题（每题 5 分，共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设三维欧式空间中有向量 <span class="tex-math">a, b, c</span>，它们的模长相同且两两所成夹角相等．已知在空间直角坐标系下 <span class="tex-math">a = (1, 1, 0)</span>，<span class="tex-math">b = (0, 1, 1)</span>，<span class="tex-math">c = \underline{\hspace{3.2cm}}</span>．</p>
<p><strong>【解答】</strong> 计算可得 <span class="tex-math">c = (1, 0, 1)</span> 或 <span class="tex-math">\left(-\frac{1}{3}, \frac{4}{3}, -\frac{1}{3}\right)</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">A^{-1} = \begin{pmatrix} 1 &amp; 1 &amp; 1 \\ 1 &amp; 2 &amp; 1 \\ 1 &amp; 1 &amp; 3 \end{pmatrix}</span>，则 <span class="tex-math">A^* = \underline{\hspace{2.5cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">A^* = \det(A) A^{-1} = \frac{1}{\det(A^{-1})} A^{-1},</span> 而 <span class="tex-math">\det(A^{-1}) = 2</span>，所以 <span class="tex-math tex-display">A^* = \begin{pmatrix}
\frac{1}{2} &amp; \frac{1}{2} &amp; \frac{1}{2} \\
\frac{1}{2} &amp; 1 &amp; \frac{1}{2} \\
\frac{1}{2} &amp; \frac{1}{2} &amp; \frac{3}{2}
\end{pmatrix}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 &amp; 1 &amp; -4 \\ 1 &amp; 3 &amp; 4 &amp; 2 \\ 2 &amp; 1 &amp; 4 &amp; 4 \\ 2 &amp; 3 &amp; -3 &amp; 2 \end{pmatrix}</span>，<span class="tex-math">M_{ij}</span> 为余子式，则 <span class="tex-math">M_{31} - M_{32} + M_{33} = \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> 根据行列式的展开定义，等式左边等于下面的行列式： <span class="tex-math tex-display">\begin{vmatrix}
1 &amp; 0 &amp; 1 &amp; -4 \\
1 &amp; 3 &amp; 4 &amp; 2 \\
1 &amp; 1 &amp; 1 &amp; 0 \\
2 &amp; 3 &amp; -3 &amp; 2
\end{vmatrix},</span> 计算可得该行列式的值为 <span class="tex-math">36</span>．</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>已知向量组 <span class="tex-math">\alpha_1 = (1, 2, 3, 4)</span>，<span class="tex-math">\alpha_2 = (2, 3, 4, 5)</span>，<span class="tex-math">\alpha_3 = (3, 4, 5, 6)</span>，<span class="tex-math">\alpha_4 = (4, 5, 6, k)</span>，<br />
且 <span class="tex-math">\operatorname{rank}\{\alpha_1, \alpha_2, \alpha_3, \alpha_4\} = 2</span>，则 <span class="tex-math">k = \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> 记 <span class="tex-math tex-display">A = \begin{pmatrix} \alpha_1 \\ \alpha_2 \\ \alpha_3 \\ \alpha_4 \end{pmatrix}
= \begin{pmatrix}
1 &amp; 2 &amp; 3 &amp; 4 \\
2 &amp; 3 &amp; 4 &amp; 5 \\
3 &amp; 4 &amp; 5 &amp; 6 \\
4 &amp; 5 &amp; 6 &amp; k
\end{pmatrix}.</span> 对 <span class="tex-math">A</span> 做初等变换： <span class="tex-math tex-display">\begin{pmatrix}
1 &amp; 2 &amp; 3 &amp; 4 \\
2 &amp; 3 &amp; 4 &amp; 5 \\
3 &amp; 4 &amp; 5 &amp; 6 \\
4 &amp; 5 &amp; 6 &amp; k
\end{pmatrix}
\longrightarrow
\begin{pmatrix}
1 &amp; 2 &amp; 3 &amp; 4 \\
1 &amp; 1 &amp; 1 &amp; 1 \\
1 &amp; 1 &amp; 1 &amp; 1 \\
1 &amp; 1 &amp; 1 &amp; k - 6
\end{pmatrix}.</span> 由此可以发现，<span class="tex-math">\operatorname{rank}(A) = 2</span> 等价于 <span class="tex-math">k = 7</span>．</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{P}_3[x]</span> 为实数域 <span class="tex-math">\mathbb{R}</span> 上次数不超过 <span class="tex-math">3</span> 的多项式全体，则基 <span class="tex-math">\{1, x, x(x - 1), x(x - 1)(x - 2)\}</span> 到自然基 <span class="tex-math">\{1, x, x^2, x^3\}</span> 的过渡矩阵 <span class="tex-math">T = \underline{\hspace{3cm}}</span>．</p>
<p><strong>【解答】</strong> 先考虑自然基到 <span class="tex-math">\{1, x, x(x - 1), x(x - 1)(x - 2)\}</span> 的过渡矩阵．计算即得过渡矩阵为 <span class="tex-math tex-display">M = \begin{pmatrix}
1 &amp; 0 &amp; 0 &amp; 0 \\
0 &amp; 1 &amp; -1 &amp; 2 \\
0 &amp; 0 &amp; 1 &amp; -3 \\
0 &amp; 0 &amp; 0 &amp; 1
\end{pmatrix},</span> 则 <span class="tex-math tex-display">T = M^{-1} = \begin{pmatrix}
1 &amp; 0 &amp; 0 &amp; 0 \\
0 &amp; 1 &amp; 1 &amp; 1 \\
0 &amp; 0 &amp; 1 &amp; 3 \\
0 &amp; 0 &amp; 0 &amp; 1
\end{pmatrix}.</span></p>
</dd>
</dl>
</div>

## 二、判断题（每题 5 分，共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 2 &amp; 4 &amp; -3 \\ -1 &amp; 3 &amp; 2 \\ 7 &amp; -1 &amp; -12 \end{pmatrix}</span>，<span class="tex-math">B = \begin{pmatrix} 1 &amp; 3 &amp; -1 \\ 0 &amp; 0 &amp; 0 \\ 2 &amp; -4 &amp; 3 \end{pmatrix}</span>，则 <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 不相抵．</p>
<p><strong>【解答】</strong> <strong>错误．</strong> <span class="tex-math">\operatorname{rank}(A) = \operatorname{rank}(B) = 2</span>，从而它们相抵．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">A, B</span> 为 <span class="tex-math">n</span> 阶方阵，则 <span class="tex-math">\begin{vmatrix} A &amp; B \\ B &amp; A \end{vmatrix} = |A + B||A - B|</span>．</p>
<p><strong>【解答】</strong> <strong>正确．</strong> 对原矩阵做初等变换： <span class="tex-math tex-display">\begin{pmatrix} A &amp; B \\ B &amp; A \end{pmatrix}
\begin{pmatrix} I &amp; 0 \\ I &amp; I \end{pmatrix}
= \begin{pmatrix} A + B &amp; B \\ A + B &amp; A \end{pmatrix},</span> <span class="tex-math tex-display">\begin{pmatrix} I &amp; 0 \\ -I &amp; I \end{pmatrix}
\begin{pmatrix} A &amp; B \\ B &amp; A \end{pmatrix}
\begin{pmatrix} I &amp; 0 \\ I &amp; I \end{pmatrix}
= \begin{pmatrix} A + B &amp; B \\ 0 &amp; A - B \end{pmatrix}.</span> 两边同时取行列式得到 <span class="tex-math tex-display">\begin{vmatrix} A &amp; B \\ B &amp; A \end{vmatrix} = |A + B||A - B|.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>向量组 <span class="tex-math">\alpha_1, \cdots, \alpha_n</span> 线性相关的充要条件是向量组中的任意一个向量 <span class="tex-math">\alpha_i</span> 都可以由剩余的 <span class="tex-math">n - 1</span> 个向量线性表示．</p>
<p><strong>【解答】</strong> <strong>错误．</strong> 考虑向量组 <span class="tex-math">\{0, 1\}</span>，它们线性相关，但是 <span class="tex-math">1</span> 无法被 <span class="tex-math">0</span> 线性表示．</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">A, B</span> 为满足 <span class="tex-math">AB = 0</span> 的任意两个非零矩阵，则必有 <span class="tex-math">A</span> 的列向量线性相关，<span class="tex-math">B</span> 的行向量线性相关．</p>
<p><strong>【解答】</strong> <strong>正确．</strong> 记 <span class="tex-math">A = \begin{pmatrix} \alpha_1 &amp; \cdots &amp; \alpha_n \end{pmatrix}</span>，<span class="tex-math">B = (b_{ij})_{n\times m}</span>．则由 <span class="tex-math">AB = 0</span> 可知 <span class="tex-math tex-display">\sum_{i=1}^n b_{ij}\alpha_i = 0, \qquad \forall j = 1, \cdots, m.</span> 因为 <span class="tex-math">B</span> 非零，所以存在 <span class="tex-math">j_0</span>，使得 <span class="tex-math">b_{ij_0}</span>（<span class="tex-math">i = 1, \cdots, n</span>）不全为零，所以得到 <span class="tex-math">A</span> 的列向量线性相关．类似可以得到 <span class="tex-math">B</span> 的行向量线性相关．</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶非零实方阵，若 <span class="tex-math">A^{\mathrm{T}} = A^*</span>，则 <span class="tex-math">A</span> 可逆．</p>
<p><strong>【解答】</strong> <strong>正确．</strong> 假设 <span class="tex-math">A</span> 不可逆，则 <span class="tex-math">\det(A) = 0</span>，从而由伴随矩阵的定义可以得到 <span class="tex-math">AA^* = 0</span>．又因为 <span class="tex-math">A^* = A^{\mathrm{T}}</span>，所以 <span class="tex-math">AA^{\mathrm{T}} = 0</span>，这可以推出 <span class="tex-math">A = 0</span>（考察对角线元素即可），矛盾．所以 <span class="tex-math">A</span> 可逆．</p>
</dd>
</dl>
</div>

## 三、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>当 <span class="tex-math">\lambda</span> 取何值时，线性方程组 <span class="tex-math tex-display">\begin{cases}
2x_1 - x_2 + x_3 + x_4 = 1, \\
x_1 + 2x_2 - x_3 + 4x_4 = 2, \\
x_1 + 7x_2 - 4x_3 + 11x_4 = \lambda
\end{cases}</span> 有解，并求出它的通解．（12分）</p>
<p><strong>【解答】</strong> 对增广系数矩阵做初等变换： <span class="tex-math tex-display">\begin{pmatrix}
2 &amp; -1 &amp; 1 &amp; 1 &amp; 1 \\
1 &amp; 2 &amp; -1 &amp; 4 &amp; 2 \\
1 &amp; 7 &amp; -4 &amp; 11 &amp; \lambda
\end{pmatrix}
\longrightarrow
\begin{pmatrix}
0 &amp; -5 &amp; 3 &amp; -7 &amp; -3 \\
1 &amp; 2 &amp; -1 &amp; 4 &amp; 2 \\
0 &amp; 5 &amp; -3 &amp; 7 &amp; \lambda - 2
\end{pmatrix}
\longrightarrow
\begin{pmatrix}
0 &amp; -5 &amp; 3 &amp; -7 &amp; -3 \\
1 &amp; 2 &amp; -1 &amp; 4 &amp; 2 \\
0 &amp; 0 &amp; 0 &amp; 0 &amp; \lambda - 5
\end{pmatrix}.</span> 所以原方程有解等价于 <span class="tex-math">\lambda = 5</span>，此时方程等价于 <span class="tex-math tex-display">\begin{cases}
-5x_2 + 3x_3 - 7x_4 = -3, \\
x_1 + 2x_2 - x_3 + 4x_4 = 2.
\end{cases}</span> 解得其通解为 <span class="tex-math tex-display">x = \begin{pmatrix} \frac{4}{5} \\ \frac{3}{5} \\ 0 \\ 0 \end{pmatrix}
+ t_1 \begin{pmatrix} \frac{3}{5} \\ -\frac{1}{5} \\ 1 \\ 0 \end{pmatrix}
+ t_2 \begin{pmatrix} -\frac{7}{5} \\ -\frac{6}{5} \\ 0 \\ 1 \end{pmatrix}</span> <span class="exam-errata">（勘误：由方程组解得两个齐次解向量前两分量次序有误，应为 <span class="tex-math">x = \begin{pmatrix} \frac{4}{5} \\ \frac{3}{5} \\ 0 \\ 0 \end{pmatrix} + t_1 \begin{pmatrix} -\frac{1}{5} \\ \frac{3}{5} \\ 1 \\ 0 \end{pmatrix} + t_2 \begin{pmatrix} -\frac{6}{5} \\ -\frac{7}{5} \\ 0 \\ 1 \end{pmatrix}</span>，<span class="tex-math">t_1, t_2 \in \mathbb{R}</span>）</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 阶方阵 <span class="tex-math tex-display">A = \begin{pmatrix}
1 + a &amp; 1 &amp; \cdots &amp; 1 \\
1 &amp; 1 + a &amp; \cdots &amp; 1 \\
\vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
1 &amp; 1 &amp; \cdots &amp; 1 + a
\end{pmatrix},</span> 其中 <span class="tex-math">a &gt; 0</span>，求 <span class="tex-math">\det A</span> 及 <span class="tex-math">A^{-1}</span>．（14分）</p>
<p><strong>【解答】</strong> 记 <span class="tex-math tex-display">\alpha = \begin{pmatrix} 1 \\ 1 \\ 1 \\ \vdots \\ 1 \end{pmatrix}, \qquad
\beta = \begin{pmatrix} 1 &amp; 1 &amp; 1 &amp; \cdots &amp; 1 \end{pmatrix},</span> 则 <span class="tex-math">J</span> 可逆<span class="exam-errata">（勘误：此处 <span class="tex-math">J</span> 未定义，应指 <span class="tex-math">A</span> 可逆）</span>且 <span class="tex-math">A = aI + \alpha\beta</span>．下面证明两个引理．</p>
<p><strong>引理 1．</strong> 设 <span class="tex-math">A \in F^{m\times n}, B \in F^{n\times m}</span>，则 <span class="tex-math tex-display">\det(I_m - AB) = \det(I_n - BA).</span></p>
<p><strong>引理 2．</strong> 设 <span class="tex-math">A \in F^{m\times n}, B \in F^{n\times m}</span>，则 <span class="tex-math">I_n - AB</span> 可逆当且仅当 <span class="tex-math">I_m - BA</span> 可逆<span class="exam-errata">（勘误：下标应为 <span class="tex-math">I_m - AB</span> 与 <span class="tex-math">I_n - BA</span>）</span>，且 <span class="tex-math tex-display">(I_m - AB)^{-1} = I_m + A(I_n - BA)^{-1}B.</span></p>
<p><em>引理 1 的证明：</em> 对分块矩阵 <span class="tex-math">\begin{pmatrix} I_n &amp; 0 \\ 0 &amp; I_m - AB \end{pmatrix}</span> 做初等变换得到 <span class="tex-math tex-display">\begin{pmatrix} I_n &amp; -B \\ 0 &amp; I_m \end{pmatrix}
\begin{pmatrix} I_n &amp; 0 \\ A &amp; I_m \end{pmatrix}
\begin{pmatrix} I_n &amp; 0 \\ 0 &amp; I_m - AB \end{pmatrix}
\begin{pmatrix} I_n &amp; B \\ 0 &amp; I_m \end{pmatrix}
\begin{pmatrix} I_n &amp; 0 \\ -A &amp; I_m \end{pmatrix}
= \begin{pmatrix} I_n - BA &amp; 0 \\ 0 &amp; I_m \end{pmatrix}.</span> 两边同时取行列式即得引理 1．</p>
<p><em>引理 2 的证明：</em> 初等变换同上，最后等式两边同时取逆即可得到引理 2．</p>
<p>利用以上两个引理来对本题进行处理．首先考虑行列式： <span class="tex-math tex-display">\det(A) = \det(aI + \alpha\beta) = a^n \det\!\left(I + \frac{1}{a}\alpha\beta\right).</span> 利用引理 1 可得 <span class="tex-math tex-display">\det(A) = a^n\!\left(1 + \frac{n}{a}\right).</span> 再来考虑逆： <span class="tex-math tex-display">A^{-1} = \frac{1}{a}\!\left(I + \frac{1}{a}\alpha\beta\right)^{-1}.</span> 利用引理 2 就可以得到 <span class="tex-math tex-display">A^{-1} = \frac{1}{a}\!\left(I - \frac{1}{a}\alpha \frac{1}{1 + \frac{n}{a}}\beta\right)
= \frac{1}{a}\!\left(I - \frac{1}{a + n}\alpha\beta\right).</span> 最终 <span class="tex-math">A^{-1} = (b_{ij})</span>，其中 <span class="tex-math tex-display">b_{ij} = \begin{cases}
\dfrac{a + n - 1}{a(a + n)}, &amp; i = j, \\[8pt]
-\dfrac{1}{a(a + n)}, &amp; i \neq j.
\end{cases}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设矩阵 <span class="tex-math tex-display">A = \begin{pmatrix}
0 &amp; 1 &amp; 0 \\
1 &amp; 0 &amp; -1 \\
0 &amp; -1 &amp; 0
\end{pmatrix},</span> 令 <span class="tex-math">V</span> 是所有与 <span class="tex-math">A</span> 可交换的三阶实对称方阵全体．（14分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">V</span> 按矩阵的加法与数乘运算构成的实数域 <span class="tex-math">\mathbb{R}</span> 上的线性空间．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">V</span> 的维数与一组基．</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 只需验证 <span class="tex-math">V</span> 关于加法与数乘封闭．首先可以注意到实对称矩阵之间的加法与数乘不改变实对称性质，因此只需要验证与 <span class="tex-math">A</span> 可交换的性质．对于任意的 <span class="tex-math">B, C \in V</span>，有 <span class="tex-math tex-display">(B + C)A = BA + CA = AB + AC = A(B + C),</span> 所以 <span class="tex-math">V</span> 关于加法封闭．对任意的 <span class="tex-math">B \in V, \lambda \in \mathbb{R}</span>，有 <span class="tex-math tex-display">(\lambda B)A = \lambda BA = \lambda AB = A(\lambda B),</span> 所以 <span class="tex-math">V</span> 关于数乘封闭．则 <span class="tex-math">V</span> 是 <span class="tex-math">\mathbb{R}^{3\times 3}</span> 的子空间，从而是 <span class="tex-math">\mathbb{R}</span> 上的线性空间．</p>
<p>(2) 设 <span class="tex-math">B = \begin{pmatrix} a &amp; b &amp; c \\ b &amp; d &amp; e \\ c &amp; e &amp; f \end{pmatrix} \in V</span>，则由 <span class="tex-math">AB = BA</span> 可得到线性方程组 <span class="tex-math tex-display">\begin{cases}
b + e = 0, \\
a - c - d = 0, \\
c + d - f = 0.
\end{cases}</span> 由这个方程组的一组基础解系可以得到 <span class="tex-math">B</span> 的表达式如下： <span class="tex-math tex-display">B = t_1 \begin{pmatrix} 1 &amp; 0 &amp; 1 \\ 0 &amp; 0 &amp; 0 \\ 1 &amp; 0 &amp; 1 \end{pmatrix}
+ t_2 \begin{pmatrix} 1 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 0 \\ 0 &amp; 0 &amp; 1 \end{pmatrix}
+ t_3 \begin{pmatrix} 0 &amp; -1 &amp; 0 \\ -1 &amp; 0 &amp; 1 \\ 0 &amp; 1 &amp; 0 \end{pmatrix}.</span> 所以 <span class="tex-math">V</span> 是 <span class="tex-math">3</span> 维空间，一组基是 <span class="tex-math tex-display">M_1 = \begin{pmatrix} 1 &amp; 0 &amp; 1 \\ 0 &amp; 0 &amp; 0 \\ 1 &amp; 0 &amp; 1 \end{pmatrix}, \qquad
M_2 = \begin{pmatrix} 1 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 0 \\ 0 &amp; 0 &amp; 1 \end{pmatrix}, \qquad
M_3 = \begin{pmatrix} 0 &amp; -1 &amp; 0 \\ -1 &amp; 0 &amp; 1 \\ 0 &amp; 1 &amp; 0 \end{pmatrix}.</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">A \in F^{m\times n}, B \in F^{n\times p}</span>．证明：<span class="tex-math">\operatorname{rank}(AB) = \operatorname{rank}B</span> 成立的充要条件是方程组 <span class="tex-math">ABx = 0</span> 的解均为方程组 <span class="tex-math">Bx = 0</span> 的解．（10分）</p>
<p><strong>【解答】</strong> <span class="tex-math">(\Rightarrow)</span> 设 <span class="tex-math">V_1</span> 是方程组 <span class="tex-math">ABx = 0</span> 的解空间，<span class="tex-math">V_2</span> 是方程组 <span class="tex-math">Bx = 0</span> 的解空间，则有 <span class="tex-math">V_2 \subseteq V_1</span>，则 <span class="tex-math tex-display">\dim(V_2) \leqslant \dim(V_1),</span> 等号成立当且仅当 <span class="tex-math">V_1 = V_2</span>，即方程组 <span class="tex-math">ABx = 0</span> 与方程组 <span class="tex-math">Bx = 0</span> 同解．而注意到 <span class="tex-math tex-display">\dim(V_2) = p - \operatorname{rank}(B), \qquad \dim(V_1) = p - \operatorname{rank}(AB),</span> 所以 <span class="tex-math">\dim(V_1) = \dim(V_2)</span> 等号成立，因此就有 <span class="tex-math">ABx = 0</span> 与 <span class="tex-math">Bx = 0</span> 同解．</p>
<p><span class="tex-math">(\Leftarrow)</span> 记号同上．这里 <span class="tex-math">V_1 \subseteq V_2</span>，所以 <span class="tex-math">V_1 = V_2</span>，从而 <span class="tex-math">\dim(V_1) = \dim(V_2)</span>，则由 <span class="tex-math tex-display">\dim(V_2) = p - \operatorname{rank}(B), \qquad \dim(V_1) = p - \operatorname{rank}(AB)</span> 可以得到 <span class="tex-math">\operatorname{rank}(B) = \operatorname{rank}(AB)</span>．</p>
</dd>
</dl>
</div>
