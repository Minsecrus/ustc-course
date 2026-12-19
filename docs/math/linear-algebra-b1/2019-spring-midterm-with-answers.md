---
title: "2019 年春季学期线性代数 B1 期中试卷及参考解答"
---

# 2019 年春季学期线性代数 B1 期中试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2019-spring-midterm) / [答案](/math/linear-algebra-b1/2019-spring-midterm-answers) / **试题+答案** · [下载 PDF（99 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2019-spring-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2019-spring-midterm/2019-spring-midterm.tex)

</div>

## 一、填空题（每题 5 分，共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>方阵的方幂 <span class="tex-math">\begin{pmatrix} a_1b_1 &amp; a_1b_2 \\ a_2b_1 &amp; a_2b_2 \end{pmatrix}^{2019} = \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> 注意到 <span class="tex-math tex-display">\begin{pmatrix} a_1b_1 &amp; a_1b_2 \\ a_2b_1 &amp; a_2b_2 \end{pmatrix}
= \begin{pmatrix} a_1 \\ a_2 \end{pmatrix} \begin{pmatrix} b_1 &amp; b_2 \end{pmatrix}.</span> 所以 <span class="tex-math tex-display">\begin{align*}
\begin{pmatrix} a_1b_1 &amp; a_1b_2 \\ a_2b_1 &amp; a_2b_2 \end{pmatrix}^{2019}
&amp;= \left(\begin{pmatrix} a_1 \\ a_2 \end{pmatrix} \begin{pmatrix} b_1 &amp; b_2 \end{pmatrix}\right)^{2019} \\
&amp;= \begin{pmatrix} a_1 \\ a_2 \end{pmatrix} \left(\begin{pmatrix} b_1 &amp; b_2 \end{pmatrix} \begin{pmatrix} a_1 \\ a_2 \end{pmatrix}\right)^{2018} \begin{pmatrix} b_1 &amp; b_2 \end{pmatrix} \\
&amp;= \begin{pmatrix} a_1 \\ a_2 \end{pmatrix} (a_1b_1 + a_2b_2)^{2018} \begin{pmatrix} b_1 &amp; b_2 \end{pmatrix} \\
&amp;= (a_1b_1 + a_2b_2)^{2018} \begin{pmatrix} a_1b_1 &amp; a_1b_2 \\ a_2b_1 &amp; a_2b_2 \end{pmatrix}.
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>已知矩阵 <span class="tex-math">A = \begin{pmatrix} 2 &amp; 0 &amp; 1 &amp; 9 \\ -2 &amp; 1 &amp; -1 &amp; 1 \\ 3 &amp; -2 &amp; 2 &amp; -1 \\ 0 &amp; 0 &amp; 3 &amp; 4 \end{pmatrix}</span>，<span class="tex-math">A_{ij}</span> 表示 <span class="tex-math">|A|</span> 中 <span class="tex-math">(i, j)</span> 元的代数余子式，则 <span class="tex-math">A_{11} - A_{12} = \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> 由行列式的递推定义，上面的式子可以化成如下形式： <span class="tex-math tex-display">A_{11} - A_{12} =
\begin{vmatrix}
1 &amp; -1 &amp; 0 &amp; 0 \\
-2 &amp; 1 &amp; -1 &amp; 1 \\
3 &amp; -2 &amp; 2 &amp; -1 \\
0 &amp; 0 &amp; 3 &amp; 4
\end{vmatrix}.</span> 计算可得答案为 <span class="tex-math">-4</span>．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若方阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; -2 &amp; 0 \\ 1 &amp; 1 &amp; -2 \\ 1 &amp; 0 &amp; 1 \end{pmatrix}</span>，则 <span class="tex-math">A^{-1} = \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> 答案是 <span class="tex-math tex-display">\begin{pmatrix}
\frac{1}{7} &amp; \frac{2}{7} &amp; \frac{4}{7} \\[4pt]
-\frac{3}{7} &amp; \frac{1}{7} &amp; \frac{2}{7} \\[4pt]
-\frac{1}{7} &amp; -\frac{2}{7} &amp; \frac{3}{7}
\end{pmatrix}.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">A \in \mathbb{C}^{4\times 4}</span>，<span class="tex-math">\operatorname{rank}A = 3</span>，则 <span class="tex-math">A^* x = 0</span> 的解空间维数是 <span class="tex-math">\underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> 从考试的角度来说，这里可以直接令 <span class="tex-math tex-display">A = \begin{pmatrix} 1 &amp; 0 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 1 &amp; 0 \\ 0 &amp; 0 &amp; 0 &amp; 0 \end{pmatrix},</span> 那么 <span class="tex-math tex-display">A^* = \begin{pmatrix} 0 &amp; 0 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 0 &amp; 1 \end{pmatrix},</span> 从而 <span class="tex-math">A^* x = 0</span> 的解空间维数就是 <span class="tex-math">4 - \operatorname{rank}A^* = 3</span>．</p>
<p>从正经证明的角度，下面提供两种方法：</p>
<p><strong>法一：</strong>利用标准型将问题化归到上面的形式．</p>
<p>设 <span class="tex-math">A = P \begin{pmatrix} 1 &amp; 0 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 1 &amp; 0 \\ 0 &amp; 0 &amp; 0 &amp; 0 \end{pmatrix} Q</span>，其中 <span class="tex-math">P, Q</span> 可逆．利用 <span class="tex-math">(AB)^* = B^* A^*</span> 可得 <span class="tex-math tex-display">A^* = Q^* \begin{pmatrix} 1 &amp; 0 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 1 &amp; 0 \\ 0 &amp; 0 &amp; 0 &amp; 0 \end{pmatrix}^* P^*,</span> 所以 <span class="tex-math">A^* x = 0</span> 就等价于 <span class="tex-math">Q^* \begin{pmatrix} 1 &amp; 0 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 1 &amp; 0 \\ 0 &amp; 0 &amp; 0 &amp; 0 \end{pmatrix}^* P^* x = 0</span>．令 <span class="tex-math">y = P^* x</span>，由 <span class="tex-math">P, Q</span> 可逆知原方程等价于 <span class="tex-math tex-display">\begin{pmatrix} 0 &amp; 0 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 0 &amp; 1 \end{pmatrix} y = 0,</span> 从而解空间维数是 <span class="tex-math">3</span>．</p>
<p><strong>法二：</strong>利用秩不等式证明一个推论．</p>
<p><em>Claim</em>:</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\operatorname{rank}A = n</span> 时，<span class="tex-math">\operatorname{rank}A^* = n</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\operatorname{rank}A = n - 1</span> 时，<span class="tex-math">\operatorname{rank}A^* = 1</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\operatorname{rank}A &lt; n - 1</span> 时，<span class="tex-math">\operatorname{rank}A^* = 0</span>．</p>
</dd>
</dl>
<p>(1) 是显然的，可以利用等式 <span class="tex-math">AA^* = \det(A)I</span> 给出 <span class="tex-math">(A^*)^{-1}</span>．</p>
<p>(2) 首先证明 <span class="tex-math">\operatorname{rank}A^* \geqslant 1</span>：假设 <span class="tex-math">\operatorname{rank}A^* = 0</span>，那么 <span class="tex-math">A</span> 的所有 <span class="tex-math">n - 1</span> 阶子式都为 <span class="tex-math">0</span>，这与 <span class="tex-math">\operatorname{rank}A = n - 1</span> 矛盾，所以 <span class="tex-math">\operatorname{rank}A^* \geqslant 1</span>．再证明 <span class="tex-math">\operatorname{rank}A^* \leqslant 1</span>：由 Sylvester 秩不等式，<span class="tex-math">\operatorname{rank}(AB) + n \geqslant \operatorname{rank}(A) + \operatorname{rank}(B)</span>．因为 <span class="tex-math">\operatorname{rank}(A) &lt; n</span>，所以 <span class="tex-math">\det(A) = 0</span>，从而 <span class="tex-math">AA^* = 0</span>，所以 <span class="tex-math">n \geqslant \operatorname{rank}(A) + \operatorname{rank}(A^*)</span>，移项就得到了 <span class="tex-math">\operatorname{rank}A^* \leqslant 1</span>．综上，<span class="tex-math">\operatorname{rank}A^* = 1</span>．</p>
<p>(3) 也是显然的，由秩的子式定义就可以知道 <span class="tex-math">A</span> 的所有 <span class="tex-math">n - 1</span> 阶子式为 <span class="tex-math">0</span>，从而 <span class="tex-math">A^* = 0</span>．</p>
<p>利用上面的结论，在本题中，<span class="tex-math">\operatorname{rank}(A^*) = 1</span>，从而解空间维数是 <span class="tex-math">3</span>．</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>若向量组的秩 <span class="tex-math">\operatorname{rank}(a_1, a_2, a_3, a_4) = 4</span>，则 <span class="tex-math">\operatorname{rank}(a_1 + a_2, a_2 + a_3, a_3 + a_4, a_4 + a_1) = \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> 从考试的角度来说，可以分别令 <span class="tex-math">a_i = e_i</span> 是 <span class="tex-math">\mathbb{R}^4</span> 中的标准单位向量，然后进行考虑．下面给出严谨证明．</p>
<p>注意到 <span class="tex-math tex-display">(a_1 + a_2, a_2 + a_3, a_3 + a_4, a_4 + a_1) = (a_1, a_2, a_3, a_4)
\begin{pmatrix}
1 &amp; 0 &amp; 0 &amp; 1 \\
1 &amp; 1 &amp; 0 &amp; 0 \\
0 &amp; 1 &amp; 1 &amp; 0 \\
0 &amp; 0 &amp; 1 &amp; 1
\end{pmatrix}.</span> 因为 <span class="tex-math">(a_1, a_2, a_3, a_4)</span> 是它们生成的空间的基，且 <span class="tex-math">(a_1 + a_2, a_2 + a_3, a_3 + a_4, a_4 + a_1)</span> 就在这个空间中，所以 <span class="tex-math tex-display">\operatorname{rank}(a_1 + a_2, a_2 + a_3, a_3 + a_4, a_4 + a_1) = \operatorname{rank}
\begin{pmatrix}
1 &amp; 0 &amp; 0 &amp; 1 \\
1 &amp; 1 &amp; 0 &amp; 0 \\
0 &amp; 1 &amp; 1 &amp; 0 \\
0 &amp; 0 &amp; 1 &amp; 1
\end{pmatrix}.</span> 通过初等变换即可得到它们的秩是 <span class="tex-math">3</span>．</p>
</dd>
</dl>
</div>

## 二、判断题（每题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">A, B</span> 均为行满秩的 <span class="tex-math">m \times n</span> 的非零矩阵，<span class="tex-math">m &lt; n</span>，则 <span class="tex-math">\det(AB^T) \neq 0</span>．</p>
<p><strong>【解答】</strong> 这个命题是错误的．考虑反例如下：<span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 \end{pmatrix}</span>，<span class="tex-math">B = \begin{pmatrix} 0 &amp; 1 \end{pmatrix}</span>，则 <span class="tex-math">AB^T = 0</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设非零矩阵 <span class="tex-math">A, B</span> 满足 <span class="tex-math">AB = 0</span>，则 <span class="tex-math">A</span> 的行向量线性相关．</p>
<p><strong>【解答】</strong> 这个结论也是错误的．考虑反例如下：<span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 \end{pmatrix}</span>，<span class="tex-math">B = \begin{pmatrix} 0 \\ 1 \end{pmatrix}</span>．则 <span class="tex-math">AB = 0</span>，但 <span class="tex-math">A</span> 的行向量只有一个，且非零，所以线性无关．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">A \in \mathbb{R}^{5\times 3}</span>，若 <span class="tex-math">Ax = 0</span> 有非零解，则对任意非零的列向量 <span class="tex-math">b \in \mathbb{R}^5</span>，<span class="tex-math">Ax = b</span> 存在无穷多解．</p>
<p><strong>【解答】</strong> 这个结论是错误的．考虑 <span class="tex-math">A = 0</span>，<span class="tex-math">b</span> 的每个元素都是 <span class="tex-math">1</span>．则 <span class="tex-math">Ax = b</span> 无解．</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>对于任意 <span class="tex-math">n</span> 阶实方阵 <span class="tex-math">A, B</span>，不存在非零的实数 <span class="tex-math">\mu</span>，使得 <span class="tex-math">AB - BA = \mu I_n</span>．</p>
<p><strong>【解答】</strong> 正确的． 假设存在这样的 <span class="tex-math">\mu</span>，对 <span class="tex-math">AB - BA = \mu I_n</span> 等式两边同时取迹，就可以得到 <span class="tex-math tex-display">\operatorname{tr}(AB - BA) = \operatorname{tr}(\mu I_n) = n\mu \neq 0.</span> 但是我们知道 <span class="tex-math tex-display">\operatorname{tr}(AB - BA) = \operatorname{tr}(AB) - \operatorname{tr}(BA) = \operatorname{tr}(AB) - \operatorname{tr}(AB) = 0,</span> 由此就导出了矛盾．</p>
</dd>
</dl>
</div>

## 三、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>考虑 <span class="tex-math tex-display">\begin{cases}
\lambda x_1 + x_2 + x_3 = \lambda - 3, \\
x_1 + \lambda x_2 + x_3 = -2, \\
x_1 + x_2 + \lambda x_3 = -2,
\end{cases}</span> 问 <span class="tex-math">\lambda</span> 为何值时，该方程组有唯一解？无解？有无穷多解？在有解的情况下，给出通解．（15分）</p>
<p><strong>【解答】</strong> 直接对原方程的增广矩阵进行初等变换． <span class="tex-math tex-display">\begin{pmatrix}
\lambda &amp; 1 &amp; 1 &amp; \lambda - 3 \\
1 &amp; \lambda &amp; a &amp; -2 \\
1 &amp; 1 &amp; \lambda &amp; -2
\end{pmatrix}
\to \begin{pmatrix}
0 &amp; 1 - \lambda &amp; 1 - \lambda^2 &amp; 3\lambda - 3 \\
0 &amp; \lambda - 1 &amp; 1 - \lambda &amp; 0 \\
1 &amp; 1 &amp; \lambda &amp; -2
\end{pmatrix}.</span> <span class="exam-errata">（勘误：上式第一个矩阵的 <span class="tex-math">(2,3)</span> 元 <span class="tex-math">a</span> 应为 <span class="tex-math">1</span>）</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>若 <span class="tex-math">\lambda = 1</span>，则通过上述初等变换得到的矩阵为 <span class="tex-math tex-display">\begin{pmatrix}
0 &amp; 0 &amp; 0 &amp; 0 \\
0 &amp; 0 &amp; 0 &amp; 0 \\
1 &amp; 1 &amp; 1 &amp; -1
\end{pmatrix},</span> <span class="exam-errata">（勘误：上式矩阵的 <span class="tex-math">(3,4)</span> 元 <span class="tex-math">-1</span> 应为 <span class="tex-math">-2</span>）</span> 所以原方程组有无穷多组解（原参考解答未给出 <span class="tex-math">\lambda = 1</span> 时的通解）．</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>若 <span class="tex-math">\lambda \neq 1</span>，继续对矩阵进行初等变换： <span class="tex-math tex-display">\begin{pmatrix}
0 &amp; 1 &amp; 1 + \lambda &amp; -3 \\
0 &amp; -1 &amp; 1 &amp; 0 \\
1 &amp; 1 &amp; \lambda &amp; -2
\end{pmatrix}
\to \begin{pmatrix}
0 &amp; 0 &amp; 2 + \lambda &amp; -3 \\
0 &amp; -1 &amp; 1 &amp; 0 \\
1 &amp; 1 &amp; \lambda &amp; -2
\end{pmatrix}.</span> 不难发现，<span class="tex-math">\lambda = -2</span> 时，方程的第一行就是 <span class="tex-math">0 = -3</span>，矛盾，此时方程组无解．当 <span class="tex-math">\lambda \neq -2</span> 时，直接解方程组得到 <span class="tex-math">x_1 = \frac{-3}{2 + \lambda}</span>，<span class="tex-math">x_2 = \frac{-3}{2 + \lambda}</span>，<span class="tex-math">x_3 = \frac{\lambda - 1}{\lambda + 2}</span><span class="exam-errata">（勘误：应为 <span class="tex-math">x_1 = \frac{\lambda - 1}{\lambda + 2}</span>，<span class="tex-math">x_2 = x_3 = \frac{-3}{\lambda + 2}</span>）</span>，此时方程组有唯一解．</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>计算行列式（15分） <span class="tex-math tex-display">\begin{vmatrix}
x_1 - 1 &amp; x_2 &amp; x_3 &amp; \cdots &amp; x_n \\
x_1 &amp; x_2 - 2 &amp; x_3 &amp; \cdots &amp; x_n \\
x_1 &amp; x_2 &amp; x_3 - 3 &amp; \cdots &amp; x_n \\
\vdots &amp; \vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
x_1 &amp; x_2 &amp; x_3 &amp; \cdots &amp; x_n - n
\end{vmatrix}.</span></p>
<p><strong>【解答】</strong> 记该行列式为 <span class="tex-math">\Delta</span>，对行列式进行加边得到 <span class="tex-math tex-display">\begin{align*}
\Delta &amp;=
\begin{vmatrix}
1 &amp; x_1 &amp; x_2 &amp; x_3 &amp; \cdots &amp; x_n \\
0 &amp; x_1 - 1 &amp; x_2 &amp; x_3 &amp; \cdots &amp; x_n \\
0 &amp; x_1 &amp; x_2 - 2 &amp; x_3 &amp; \cdots &amp; x_n \\
0 &amp; x_1 &amp; x_2 &amp; x_3 - 3 &amp; \cdots &amp; x_n \\
\vdots &amp; \vdots &amp; \vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
0 &amp; x_1 &amp; x_2 &amp; x_3 &amp; \cdots &amp; x_n - n
\end{vmatrix}
=
\begin{vmatrix}
1 &amp; x_1 &amp; x_2 &amp; x_3 &amp; \cdots &amp; x_n \\
-1 &amp; -1 &amp; 0 &amp; 0 &amp; \cdots &amp; 0 \\
-1 &amp; 0 &amp; -2 &amp; 0 &amp; \cdots &amp; 0 \\
-1 &amp; 0 &amp; 0 &amp; -3 &amp; \cdots &amp; 0 \\
\vdots &amp; \vdots &amp; \vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
-1 &amp; 0 &amp; 0 &amp; 0 &amp; \cdots &amp; -n
\end{vmatrix} \\
&amp;=
\begin{vmatrix}
1 - \sum_{k=1}^n \frac{x_k}{k} &amp; 0 &amp; 0 &amp; 0 &amp; \cdots &amp; 0 \\
-1 &amp; -1 &amp; 0 &amp; 0 &amp; \cdots &amp; 0 \\
-1 &amp; 0 &amp; -2 &amp; 0 &amp; \cdots &amp; 0 \\
-1 &amp; 0 &amp; 0 &amp; -3 &amp; \cdots &amp; 0 \\
\vdots &amp; \vdots &amp; \vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
-1 &amp; 0 &amp; 0 &amp; 0 &amp; \cdots &amp; -n
\end{vmatrix}
= (-1)^n \cdot n! \cdot \left(1 - \sum_{k=1}^n \frac{x_k}{k}\right).
\end{align*}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">F_3[x]</span> 为数域 <span class="tex-math">F</span> 上次数不超过 <span class="tex-math">3</span> 的多项式的全体，在多项式加法与数乘下构成了线性空间．（15分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">S = \{1, 1 + x, (1 + x)^2, (1 + x)^3\}</span> 构成了该线性空间的一组基．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求基 <span class="tex-math">S</span> 到自然基 <span class="tex-math">\{1, x, x^2, x^3\}</span> 的过渡矩阵 <span class="tex-math">T</span>．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求多项式 <span class="tex-math">1 + x + x^2 + x^3</span> 在基 <span class="tex-math">S</span> 下的坐标．</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>注意到 <span class="tex-math">\dim(F_3[x]) = 4</span>，<span class="tex-math">\{1, x, x^2, x^3\}</span> 是一组基．因此这里只需要证明 <span class="tex-math">\operatorname{rank}\{1, 1 + x, (1 + x)^2, (1 + x)^3\} = 4</span> 即可得到 <span class="tex-math">S</span> 是 <span class="tex-math">F_3[x]</span> 的一组基．</p>
<p>假设存在 <span class="tex-math">\lambda_1, \lambda_2, \lambda_3, \lambda_4</span>，使得 <span class="tex-math">1 \cdot \lambda_1 + \lambda_2(1 + x) + \lambda_3(1 + x)^2 + \lambda_4(1 + x)^3 = 0</span>，化简得到 <span class="tex-math">(\lambda_1 + \lambda_2 + \lambda_3 + \lambda_4) + (\lambda_2 + 2\lambda_3 + 3\lambda_4)x + (\lambda_3 + 3\lambda_4)x^2 + \lambda_4 x^3 = 0</span>．由 <span class="tex-math">\{1, x, x^2, x^3\}</span> 是一组基，得到如下方程组： <span class="tex-math tex-display">\begin{cases}
\lambda_1 + \lambda_2 + \lambda_3 + \lambda_4 = 0, \\
\lambda_2 + 2\lambda_3 + 3\lambda_4 = 0, \\
\lambda_3 + 3\lambda_4 = 0, \\
\lambda_4 = 0.
\end{cases}</span> 容易解得该方程组的解为 <span class="tex-math">\lambda_1 = \lambda_2 = \lambda_3 = \lambda_4 = 0</span>．所以 <span class="tex-math">\operatorname{rank}\{1, 1 + x, (1 + x)^2, (1 + x)^3\} = 4</span>．则 <span class="tex-math">S</span> 是该线性空间的一组基．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>注意到以下等式成立： <span class="tex-math tex-display">\begin{align*}
1 &amp;= 1, \\
x &amp;= (1 + x) - 1, \\
x^2 &amp;= ((1 + x) - 1)^2 = (1 + x)^2 - 2(1 + x) + 1, \\
x^3 &amp;= ((1 + x) - 1)^3 = (1 + x)^3 - 3(1 + x)^2 + 3(1 + x) - 1.
\end{align*}</span> 所以有 <span class="tex-math tex-display">\begin{pmatrix} 1 &amp; x &amp; x^2 &amp; x^3 \end{pmatrix}
= \begin{pmatrix} 1 &amp; 1 + x &amp; (1 + x)^2 &amp; (1 + x)^3 \end{pmatrix}
\begin{pmatrix}
1 &amp; -1 &amp; 1 &amp; -1 \\
0 &amp; 1 &amp; -2 &amp; 3 \\
0 &amp; 0 &amp; 1 &amp; -3 \\
0 &amp; 0 &amp; 0 &amp; 1
\end{pmatrix}.</span> 得到过渡矩阵为 <span class="tex-math tex-display">\begin{pmatrix}
1 &amp; -1 &amp; 1 &amp; -1 \\
0 &amp; 1 &amp; -2 &amp; 3 \\
0 &amp; 0 &amp; 1 &amp; -3 \\
0 &amp; 0 &amp; 0 &amp; 1
\end{pmatrix}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>结合 (2) 得到 <span class="tex-math tex-display">\begin{align*}
1 + x + x^2 + x^3
&amp;= 1 + (1 + x) - 1 + (1 + x)^2 - 2(1 + x) + 1 + (1 + x)^3 - 3(1 + x)^2 + 3(1 + x) - 1 \\
&amp;= 0 + 2(1 + x) - 2(1 + x)^2 + (1 + x)^3.
\end{align*}</span> 则它的坐标是 <span class="tex-math">\begin{pmatrix} 0 &amp; 2 &amp; -2 &amp; 1 \end{pmatrix}^T</span>．</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 是 <span class="tex-math">n</span> 阶方阵，<span class="tex-math">I_n</span> 为 <span class="tex-math">n</span> 阶单位矩阵．（10分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">A^2 = A</span>，证明：<span class="tex-math">\operatorname{rank}A + \operatorname{rank}(I_n - A) = n</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>反之，若 <span class="tex-math">\operatorname{rank}A + \operatorname{rank}(I_n - A) = n</span>，证明：<span class="tex-math">A^2 = A</span>．</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>注意到 <span class="tex-math">\operatorname{rank}(A) + \operatorname{rank}(I_n - A) = \operatorname{rank}\begin{pmatrix} A &amp; 0 \\ 0 &amp; I_n - A \end{pmatrix}</span>．下面对右侧的分块矩阵进行初等变换，我们希望得到一个 <span class="tex-math">n</span> 阶的单位阵． <span class="tex-math tex-display">\begin{align*}
\begin{pmatrix} A &amp; 0 \\ 0 &amp; I_n - A \end{pmatrix}
&amp;\to \begin{pmatrix} A &amp; I_n - A \\ 0 &amp; I_n - A \end{pmatrix} \\
&amp;\to \begin{pmatrix} I_n &amp; I_n - A \\ I_n - A &amp; I_n - A \end{pmatrix} \\
&amp;\to \begin{pmatrix} I_n &amp; I_n - A \\ 0 &amp; (I_n - A) - (I_n - A)^2 \end{pmatrix} \\
&amp;\to \begin{pmatrix} I_n &amp; 0 \\ 0 &amp; (I_n - A) - (I_n - A)^2 \end{pmatrix}.
\end{align*}</span> 而由条件，<span class="tex-math">(I_n - A) - (I_n - A)^2 = 0</span>．所以得到 <span class="tex-math">\operatorname{rank}(A) + \operatorname{rank}(I_n - A) = n</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>同 (1) 中初等变换，再次将分块矩阵变换为 <span class="tex-math">\begin{pmatrix} I_n &amp; 0 \\ 0 &amp; (I_n - A) - (I_n - A)^2 \end{pmatrix}</span>．这个初等变换过程中并没有任何条件限制．由此我们可以得到 <span class="tex-math">\operatorname{rank}(A) + \operatorname{rank}(I_n - A) \geqslant n</span>．等号成立当且仅当 <span class="tex-math">(I_n - A) - (I_n - A)^2 = 0</span>，即 <span class="tex-math">A = A^2</span>．</p>
</dd>
</dl>
</dd>
</dl>
</div>
