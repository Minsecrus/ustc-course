---
title: "2016 年春季学期线性代数 B1 期中试卷及参考解答"
---

# 2016 年春季学期线性代数 B1 期中试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2016-spring-midterm) / [答案](/math/linear-algebra-b1/2016-spring-midterm-answers) / **试题+答案** · [下载 PDF（100 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2016-spring-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2016-spring-midterm/2016-spring-midterm.tex)

</div>

## 一、填空题（每题 4 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设矩阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 2 &amp; 3 &amp; 4 \\ 2 &amp; 3 &amp; 4 &amp; 5 \end{pmatrix}</span>，则 <span class="tex-math">\operatorname{rank}A^T A = \underline{\hspace{2cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\operatorname{rank}(A^T A) = \operatorname{rank}(A) = 2</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>以 <span class="tex-math">\mathbb{R}^3</span> 中三个向量 <span class="tex-math">e_1 = (2, 1, 0)</span>，<span class="tex-math">e_2 = (6, 3, 2)</span>，<span class="tex-math">e_3 = (1, 0, 5)</span> 为基，向量 <span class="tex-math">(2, -1, 2)</span> 的坐标是 <span class="tex-math">\underline{\hspace{2cm}}</span>.</p>
<p><strong>【解答】</strong> 解线性方程组 <span class="tex-math tex-display">\lambda_1 e_1 + \lambda_2 e_2 + \lambda_3 e_3 = \begin{pmatrix} 2 &amp; -1 &amp; 2 \end{pmatrix}</span> 就可以得到答案为 <span class="tex-math">\begin{pmatrix} 26 \\ -9 \\ 4 \end{pmatrix}</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>矩阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 &amp; 1 \\ 1 &amp; 2 &amp; 1 \\ 1 &amp; 1 &amp; 3 \end{pmatrix}</span> 的逆矩阵 <span class="tex-math">A^{-1}</span> 的伴随矩阵是 <span class="tex-math">\underline{\hspace{2cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">(A^{-1})^* = \det(A^{-1})(A^{-1})^{-1} = \frac{1}{\det(A)}A</span> 结合 <span class="tex-math">\det(A) = 2</span> 得 <span class="tex-math tex-display">(A^{-1})^* = \begin{pmatrix}
\frac{1}{2} &amp; \frac{1}{2} &amp; \frac{1}{2} \\[4pt]
\frac{1}{2} &amp; 1 &amp; \frac{1}{2} \\[4pt]
\frac{1}{2} &amp; \frac{1}{2} &amp; \frac{3}{2}
\end{pmatrix}.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^4</span> 中向量组 <span class="tex-math">\alpha_1 = (1, 2, -1, 1)</span>，<span class="tex-math">\alpha_2 = (2, 0, t, 0)</span>，<span class="tex-math">\alpha_3 = (0, -4, 5, -2)</span> 线性相关，则 <span class="tex-math">t = \underline{\hspace{2cm}}</span>.</p>
<p><strong>【解答】</strong> 对矩阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 2 &amp; -1 &amp; 1 \\ 0 &amp; -4 &amp; 5 &amp; -2 \\ 2 &amp; 0 &amp; t &amp; 0 \end{pmatrix}</span> 做初等变换： <span class="tex-math tex-display">\begin{pmatrix} 1 &amp; 2 &amp; -1 &amp; 1 \\ 0 &amp; -4 &amp; 5 &amp; -2 \\ 2 &amp; 0 &amp; t &amp; 0 \end{pmatrix}
\to
\begin{pmatrix} 1 &amp; 2 &amp; -1 &amp; 1 \\ 0 &amp; -4 &amp; 5 &amp; -2 \\ 0 &amp; -4 &amp; t + 2 &amp; -2 \end{pmatrix}
\to
\begin{pmatrix} 1 &amp; 2 &amp; -1 &amp; 1 \\ 0 &amp; -4 &amp; 5 &amp; -2 \\ 0 &amp; 0 &amp; t - 3 &amp; 0 \end{pmatrix}</span> 则 <span class="tex-math">t = 3</span>.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设矩阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 &amp; 0 \\ 0 &amp; 1 &amp; -1 \\ 0 &amp; 0 &amp; 1 \end{pmatrix}</span>，<span class="tex-math">n \in \mathbb{N}^*</span>，则 <span class="tex-math">A^n = \underline{\hspace{2cm}}</span>.</p>
<p><strong>【解答】</strong> 归纳即得答案为 <span class="tex-math tex-display">\begin{pmatrix}
1 &amp; n &amp; -\frac{n(n - 1)}{2} \\[4pt]
0 &amp; 1 &amp; -n \\
0 &amp; 0 &amp; 1
\end{pmatrix}.</span></p>
</dd>
</dl>
</div>

## 二、判断题（每题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若非齐次线性方程组 <span class="tex-math">Ax = b</span> 解唯一，则对应的齐次线性方程组 <span class="tex-math">Ax = 0</span> 只有零解.</p>
<p><strong>【解答】</strong> 正确的。</p>
<p>假设 <span class="tex-math">Ax = 0</span> 有非零解 <span class="tex-math">x_0</span>，<span class="tex-math">Ax = b</span> 有解 <span class="tex-math">x_1</span>，则 <span class="tex-math">x_1 + t x_0</span> 是 <span class="tex-math">Ax = b</span> 的解.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若矩阵 <span class="tex-math">A, B</span> 满足 <span class="tex-math">AB, BA</span> 都有定义，则 <span class="tex-math">\det AB = \det BA</span>.</p>
<p><strong>【解答】</strong> 错误的。</p>
<p>令 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 \end{pmatrix}</span>，<span class="tex-math">B = \begin{pmatrix} 1 \\ 0 \end{pmatrix}</span> 即可.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若向量 <span class="tex-math">\beta</span> 不能由向量组 <span class="tex-math">\alpha_1, \cdots, \alpha_s</span> 线性表示，则向量组 <span class="tex-math">\beta, \alpha_1, \cdots, \alpha_s</span> 线性无关.</p>
<p><strong>【解答】</strong> 错误的。</p>
<p>考虑 <span class="tex-math">\beta = 1, \alpha = 0</span> 即可.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">W</span> 是 <span class="tex-math">\mathbb{R}^{n \times n}</span> 上所有行列式为 <span class="tex-math">0</span> 的矩阵全体，则 <span class="tex-math">W</span> 是 <span class="tex-math">\mathbb{R}^{n \times n}</span> 的子空间.</p>
<p><strong>【解答】</strong> 错误的。</p>
<p>记 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix}</span>，<span class="tex-math">B = \begin{pmatrix} 0 &amp; 0 \\ 0 &amp; 1 \end{pmatrix}</span>，则 <span class="tex-math">\det(A + B) = 1</span>，则 <span class="tex-math">W</span> 关于加法不封闭，从而不是子空间.</p>
</dd>
</dl>
</div>

## 三、解答题（共 60 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>（14分）已知线性方程组 <span class="tex-math tex-display">\begin{cases}
\lambda x_1 + x_2 + x_3 = \lambda - 3, \\
x_1 + \lambda x_2 + x_3 = -2, \\
x_1 + x_2 + \lambda x_3 = -2.
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>讨论 <span class="tex-math">\lambda</span> 取何值时，方程组无解、有唯一解和有无穷多组解.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>当方程组有无穷多组解时，求出通解.</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对增广系数矩阵做初等变换： <span class="tex-math tex-display">\begin{align*}
\begin{pmatrix}
\lambda &amp; 1 &amp; 1 &amp; \lambda - 3 \\
1 &amp; \lambda &amp; 1 &amp; -2 \\
1 &amp; 1 &amp; \lambda &amp; -2
\end{pmatrix}
&amp;\to
\begin{pmatrix}
0 &amp; 1 - \lambda &amp; 1 - \lambda^2 &amp; 3\lambda - 3 \\
0 &amp; \lambda - 1 &amp; 1 - \lambda &amp; 0 \\
1 &amp; 1 &amp; \lambda &amp; -2
\end{pmatrix} \\
&amp;\to
\begin{pmatrix}
0 &amp; 0 &amp; -\lambda^2 - \lambda + 2 &amp; 3\lambda - 3 \\
0 &amp; \lambda - 1 &amp; 1 - \lambda &amp; 0 \\
1 &amp; 1 &amp; \lambda &amp; -2
\end{pmatrix}.
\end{align*}</span> 情况 1：<span class="tex-math">-\lambda^2 - \lambda + 2 = 0</span>，<span class="tex-math">3\lambda - 3 \neq 0</span>，即 <span class="tex-math">\lambda = -2</span> 时，此时原方程组无解.</p>
<p>情况 2：<span class="tex-math">-\lambda^2 - \lambda + 2 = 3\lambda - 3 = 0</span>，即 <span class="tex-math">\lambda = 1</span> 时，此时原方程组有无穷多组解.</p>
<p>情况 3：其他情形，此时原方程组有唯一解.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由 (1) 可知，方程组有无穷多组解等价于 <span class="tex-math">\lambda = 1</span>，同 (1) 中的初等变换可得原方程组等价于 <span class="tex-math tex-display">x_1 + x_2 + x_3 = -2.</span> 此时解为 <span class="tex-math tex-display">x = \begin{pmatrix} -2 \\ 0 \\ 0 \end{pmatrix}
+ t_1 \begin{pmatrix} 1 \\ -1 \\ 0 \end{pmatrix}
+ t_2 \begin{pmatrix} 1 \\ 0 \\ -1 \end{pmatrix}.</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（20分）设矩阵 <span class="tex-math tex-display">A = \begin{pmatrix}
2 &amp; 1 &amp; 1 &amp; \cdots &amp; 1 \\
1 &amp; 3 &amp; 1 &amp; \cdots &amp; 1 \\
1 &amp; 1 &amp; 4 &amp; \cdots &amp; 1 \\
\vdots &amp; \vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
1 &amp; 1 &amp; 1 &amp; \cdots &amp; n + 1
\end{pmatrix}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>计算矩阵 <span class="tex-math">A</span> 的行列式；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算矩阵 <span class="tex-math">A</span> 的逆矩阵.</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>记 <span class="tex-math tex-display">J = \begin{pmatrix}
1 &amp; 0 &amp; 0 &amp; \cdots &amp; 0 \\
0 &amp; 2 &amp; 0 &amp; \cdots &amp; 0 \\
0 &amp; 0 &amp; 3 &amp; \cdots &amp; 0 \\
\vdots &amp; \vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
0 &amp; 0 &amp; 0 &amp; \cdots &amp; n
\end{pmatrix},\quad
\alpha = \begin{pmatrix} 1 \\ 1 \\ 1 \\ \vdots \\ 1 \end{pmatrix},\quad
\beta = \begin{pmatrix} 1 &amp; 1 &amp; 1 &amp; \cdots &amp; 1 \end{pmatrix},</span> 则 <span class="tex-math">J</span> 可逆且 <span class="tex-math">A = J + \alpha\beta</span>. 下面证明两个引理：</p>
<p><strong>引理 1.</strong>设 <span class="tex-math">A \in F^{m \times n}</span>，<span class="tex-math">B \in F^{n \times m}</span>，则 <span class="tex-math tex-display">\det(I_m - AB) = \det(I_n - BA).</span></p>
<p><strong>引理 2.</strong>设 <span class="tex-math">A \in F^{m \times n}</span>，<span class="tex-math">B \in F^{n \times m}</span>，则 <span class="tex-math">I_n - AB</span> 可逆当且仅当 <span class="tex-math">I_m - BA</span> 可逆，且 <span class="tex-math">(I_m - AB)^{-1} = I_m + A(I_n - BA)^{-1}B</span>.<span class="exam-errata">（勘误：下标对调：应为 <span class="tex-math">I_m - AB</span> 与 <span class="tex-math">I_n - BA</span>）</span></p>
<p><em>引理 1 的证明：</em>对分块矩阵 <span class="tex-math">\begin{pmatrix} I_n &amp; 0 \\ 0 &amp; I_m - AB \end{pmatrix}</span> 做初等变换得到 <span class="tex-math tex-display">\begin{align*}
&amp;\begin{pmatrix} I_n &amp; -B \\ 0 &amp; I_m \end{pmatrix}
\begin{pmatrix} I_n &amp; 0 \\ A &amp; I_m \end{pmatrix}
\begin{pmatrix} I_n &amp; 0 \\ 0 &amp; I_m - AB \end{pmatrix}
\begin{pmatrix} I_n &amp; B \\ 0 &amp; I_m \end{pmatrix}
\begin{pmatrix} I_n &amp; 0 \\ -A &amp; I_m \end{pmatrix} \\
&amp;\qquad = \begin{pmatrix} I_n - BA &amp; 0 \\ 0 &amp; I_m \end{pmatrix}.
\end{align*}</span> 两边同时取行列式即得引理 1.</p>
<p><em>引理 2 的证明：</em>初等变换同上，最后等式两边同时取逆即可得到引理 2.</p>
<p>利用以上两个引理来对本题进行处理： <span class="tex-math tex-display">\det(A) = \det(J + \alpha\beta) = \det(J)\det(I_n + J^{-1}\alpha\beta).</span> 注意到 <span class="tex-math tex-display">J^{-1}\alpha = \begin{pmatrix} 1 \\[2pt] \frac{1}{2} \\[2pt] \frac{1}{3} \\ \vdots \\[2pt] \frac{1}{n} \end{pmatrix},</span> 再利用引理 1 就得到 <span class="tex-math tex-display">\det(A) = \det(J)(1 + \beta J^{-1}\alpha) = n!\left(1 + \sum_{i=1}^{n}\frac{1}{i}\right).</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">A^{-1} = (J + \alpha\beta)^{-1} = (I_n + J^{-1}\alpha\beta)^{-1} J^{-1}</span>.</p>
<p>利用引理 2 得到 <span class="tex-math tex-display">A^{-1} = \left(I_n - J^{-1}\alpha \frac{1}{1 + \sum_{i=1}^{n}\frac{1}{i}} \beta\right) J^{-1}.</span> 最终 <span class="tex-math">A^{-1} = (b_{ij})_{n \times n}</span>，其中 <span class="tex-math tex-display">b_{ij} = \begin{cases}
-\dfrac{1}{1 + \sum_{s=1}^{n}\frac{1}{s}} \dfrac{1}{ij}, &amp; i \neq j, \\[10pt]
\dfrac{1}{i} - \dfrac{1}{1 + \sum_{s=1}^{n}\frac{1}{s}} \dfrac{1}{i^2}, &amp; i = j.
\end{cases}</span></p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（14分）给定 (I)： <span class="tex-math tex-display">A_1 = \begin{pmatrix} 1 &amp; 0 \\ 1 &amp; 2 \end{pmatrix},\quad
A_2 = \begin{pmatrix} 0 &amp; 1 \\ 2 &amp; 3 \end{pmatrix},\quad
A_3 = \begin{pmatrix} -6 &amp; 4 \\ 1 &amp; 0 \end{pmatrix},\quad
A_4 = \begin{pmatrix} 4 &amp; -2 \\ 0 &amp; 1 \end{pmatrix}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明向量组 (I) 是线性空间 <span class="tex-math">\mathbb{R}^{2 \times 2}</span> 的一组基.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给定 (II)： <span class="tex-math tex-display">A_1 = \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix},\quad
A_2 = \begin{pmatrix} 0 &amp; 1 \\ 0 &amp; 0 \end{pmatrix},\quad
A_3 = \begin{pmatrix} 0 &amp; 0 \\ 1 &amp; 0 \end{pmatrix},\quad
A_4 = \begin{pmatrix} 0 &amp; 0 \\ 0 &amp; 1 \end{pmatrix},</span> 求 (I) 到 (II) 的过渡矩阵.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">\begin{pmatrix} 1 &amp; 2 \\ 3 &amp; 4 \end{pmatrix}</span> 在基 (I) 下的坐标.</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-note">（注：配套参考解答中第 5 题的矩阵数据与本卷不一致，且缺少第 (3) 小问，故此处暂缺与本卷匹配的解答）</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（12分）设 <span class="tex-math">F</span> 为数域，<span class="tex-math">A \in F^{n \times n}</span>，<span class="tex-math">A^2 = I</span>，<span class="tex-math">I</span> 是 <span class="tex-math">n</span> 阶单位阵.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\operatorname{rank}(A + I) + \operatorname{rank}(A - I) = n</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">W_1 = \{x \in F^n \mid Ax = x\}</span>，<span class="tex-math">W_2 = \{x \in F^n \mid Ax = -x\}</span>. 证明：<span class="tex-math">W_1</span> 及 <span class="tex-math">W_2</span> 为 <span class="tex-math">F^n</span> 的子空间，并且 <span class="tex-math">W_1</span> 的一组基与 <span class="tex-math">W_2</span> 的一组基合并起来构成 <span class="tex-math">F^n</span> 的一组基.</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>注.</strong>从后半学期的角度来看，这里实际上就是要证明 <span class="tex-math">A</span> 可以相似对角化到矩阵 <span class="tex-math">\begin{pmatrix} I_r &amp; 0 \\ 0 &amp; 0 \end{pmatrix}</span>.<span class="exam-errata">（勘误：由 <span class="tex-math">A^2=I</span>，应为 <span class="tex-math">\begin{pmatrix} I_r &amp; 0 \\ 0 &amp; -I_{n-r} \end{pmatrix}</span>）</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>利用 Sylvester 不等式可以得到 <span class="tex-math tex-display">\operatorname{rank}(A + I) + \operatorname{rank}(A - I) \leqslant n + \operatorname{rank}((A + I)(A - I)) = n.</span> 另一方面，有 <span class="tex-math tex-display">\operatorname{rank}(A + I) + \operatorname{rank}(A - I) \geqslant \operatorname{rank}((A + I) - (A - I)) = n.</span> 结合上述两个不等式就可以得到 <span class="tex-math tex-display">\operatorname{rank}(A + I) + \operatorname{rank}(A - I) = n.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>首先证明 <span class="tex-math">W_1</span> 是 <span class="tex-math">F^n</span> 的子空间，只需要验证对于加法与数乘封闭. 首先，对于任意的 <span class="tex-math">x_1, x_2 \in W_1</span>，有 <span class="tex-math tex-display">A(x_1 + x_2) = Ax_1 + Ax_2 = x_1 + x_2,</span> 所以 <span class="tex-math">W_1</span> 关于加法封闭. 对任意的 <span class="tex-math">x \in W_1</span>，<span class="tex-math">\alpha \in F</span>，有 <span class="tex-math tex-display">A(\alpha x) = \alpha A(x) = \alpha x,</span> 所以 <span class="tex-math">W_1</span> 关于数乘封闭. 综上 <span class="tex-math">W_1</span> 是 <span class="tex-math">F^n</span> 的子空间，类似可得 <span class="tex-math">W_2</span> 是 <span class="tex-math">F^n</span> 的子空间. 下面来证明后半部分.</p>
<p>首先 <span class="tex-math">\dim(W_1) = n - \operatorname{rank}(A - I)</span>，<span class="tex-math">\dim(W_2) = n - \operatorname{rank}(A + I)</span>，结合 (1) 可以知道 <span class="tex-math tex-display">\dim(W_1) + \dim(W_2) = n.</span> 于是，如果取出 <span class="tex-math">W_1</span> 的一组基 <span class="tex-math">\{\alpha_i\}</span>，<span class="tex-math">i = 1, \cdots, r</span>，则可以取出 <span class="tex-math">W_2</span> 的一组基 <span class="tex-math">\{\beta_j\}</span>，<span class="tex-math">j = i, \cdots, n - r</span><span class="exam-errata">（勘误：下标原文作 <span class="tex-math">j=i</span>，应为 <span class="tex-math">j=1</span>）</span>. 下面只需要证明 <span class="tex-math">\{\alpha_1, \cdots, \alpha_r, \beta_1, \cdots, \beta_{n-r}\}</span> 线性无关.</p>
<p>假设它们线性相关，则存在一系列系数 <span class="tex-math">\lambda_i, \mu_j</span>，使得 <span class="tex-math tex-display">\lambda_1 \alpha_1 + \cdots + \lambda_r \alpha_r + \mu_1 \beta_1 + \cdots + \mu_{n-r} \beta_{n-r} = 0.</span> 等式两边同时作用 <span class="tex-math">A</span> 得到 <span class="tex-math tex-display">A(\lambda_1 \alpha_1 + \cdots + \lambda_r \alpha_r + \mu_1 \beta_1 + \cdots + \mu_{n-r} \beta_{n-r})
= \lambda_1 \alpha_1 + \cdots + \lambda_r \alpha_r - \mu_1 \beta_1 - \cdots - \mu_{n-r} \beta_{n-r} = 0.</span> 记 <span class="tex-math">\alpha = \lambda_1 \alpha_1 + \cdots + \lambda_r \alpha_r</span>，<span class="tex-math">\beta = \mu_1 \beta_1 + \cdots + \mu_{n-r} \beta_{n-r}</span>，则上述两个方程就变成了 <span class="tex-math tex-display">\alpha + \beta = 0,\qquad \alpha - \beta = 0.</span> 于是得到 <span class="tex-math">\alpha = \beta = 0</span>，再结合 <span class="tex-math">\alpha, \beta</span> 的定义及 <span class="tex-math">\{\alpha_i\}, \{\beta_j\}</span> 分别是一组基，可以得到 <span class="tex-math">\lambda_i = \mu_j = 0</span>（<span class="tex-math">i = 1, \cdots, r</span>，<span class="tex-math">j = 1, \cdots, n - r</span>）. 所以 <span class="tex-math">\{\alpha_1, \cdots, \alpha_r, \beta_1, \cdots, \beta_{n-r}\}</span> 线性无关，从而它们是 <span class="tex-math">F^n</span> 中的一组基.</p>
</dd>
</dl>
</dd>
</dl>
</div>
