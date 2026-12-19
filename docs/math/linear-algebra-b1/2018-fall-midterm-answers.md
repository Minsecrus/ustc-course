---
title: "2018 年秋季学期线性代数 B1 期中试卷参考解答"
---

# 2018 年秋季学期线性代数 B1 期中试卷参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2018-fall-midterm) / **答案** / [试题+答案](/math/linear-algebra-b1/2018-fall-midterm-with-answers) · [下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2018-fall-midterm-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2018-fall-midterm/2018-fall-midterm.tex)

</div>

## 一、填空题（每题 5 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>本题考察初等方阵，<span class="tex-math">C = P_1 A P_2</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>主要运用到行列式的多重线性性，与高斯消元类似. <span class="tex-math tex-display">\begin{align*}
\det(B) &amp;= \det\begin{pmatrix} \alpha_1 + \alpha_2 + \alpha_3 &amp; \alpha_1 + 2\alpha_2 + 4\alpha_3 &amp; \alpha_1 + 3\alpha_2 + 9\alpha_3 \end{pmatrix} \\
&amp;= \det\begin{pmatrix} \alpha_1 + \alpha_2 + \alpha_3 &amp; \alpha_2 + 3\alpha_3 &amp; 2\alpha_2 + 8\alpha_3 \end{pmatrix} \\
&amp;= \det\begin{pmatrix} \alpha_1 + \alpha_2 + \alpha_3 &amp; \alpha_2 + 3\alpha_3 &amp; 2\alpha_3 \end{pmatrix} \\
&amp;= \det\begin{pmatrix} \alpha_1 + \alpha_2 &amp; \alpha_2 &amp; 2\alpha_3 \end{pmatrix} \\
&amp;= \det\begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; 2\alpha_3 \end{pmatrix} \\
&amp;= 2\det(A) = 2.
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>注意到 <span class="tex-math">\begin{pmatrix} 0 &amp; B \\ C &amp; 0 \end{pmatrix}</span> 形式的分块矩阵的逆为 <span class="tex-math">\begin{pmatrix} 0 &amp; C^{-1} \\ B^{-1} &amp; 0 \end{pmatrix}</span>，所以这里的逆矩阵为 <span class="tex-math tex-display">\begin{pmatrix}
0 &amp; 0 &amp; \frac{1}{e} \\[4pt]
\frac{d}{ad-bc} &amp; -\frac{b}{ad-bc} &amp; 0 \\[4pt]
-\frac{c}{ad-bc} &amp; \frac{a}{ad-bc} &amp; 0
\end{pmatrix}.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>注意到这里 <span class="tex-math">A, B</span> 均为偶数阶方阵，所以分块矩阵的行列式就是 <span class="tex-math">\det\begin{pmatrix} A &amp; 0 \\ 0 &amp; B \end{pmatrix} = \det(A)\det(B) = 6</span>. 所以原分块矩阵的伴随矩阵就是 <span class="tex-math tex-display">\begin{pmatrix} 0 &amp; \det(A)B^* \\ \det(B)A^* &amp; 0 \end{pmatrix} = \begin{pmatrix} 0 &amp; 2B^* \\ 3A^* &amp; 0 \end{pmatrix}.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
\beta_1 &amp;= 2\alpha_1 - \alpha_2, \\
\beta_2 &amp;= 3\alpha_1 - 2\alpha_2.
\end{align*}</span> 所以过渡矩阵为 <span class="tex-math tex-display">\begin{pmatrix} 2 &amp; 3 \\ -1 &amp; -2 \end{pmatrix}.</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>向量组生成的子空间维数为 <span class="tex-math">2</span> 等价于以向量组为行向量组的矩阵的秩是 <span class="tex-math">2</span>，对这个矩阵做初等变换 <span class="tex-math tex-display">\begin{pmatrix} 1 &amp; 2 &amp; -1 &amp; 0 \\ 1 &amp; 1 &amp; 0 &amp; 2 \\ 2 &amp; 1 &amp; 1 &amp; a \end{pmatrix} \to \begin{pmatrix} 1 &amp; 2 &amp; -1 &amp; 0 \\ 0 &amp; -1 &amp; 1 &amp; 2 \\ 0 &amp; -3 &amp; 3 &amp; a \end{pmatrix}.</span> 因为原矩阵的秩是 <span class="tex-math">2</span>，所以经过一步初等变换后后两行构成的矩阵的秩是 <span class="tex-math">1</span>，所以后两行线性相关，因此 <span class="tex-math">a = 2 \times 3 = 6</span>.</p>
</dd>
</dl>
</div>

## 二、判断题（每题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>错误的. 考虑 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 0 \end{pmatrix}, B = \begin{pmatrix} 0 &amp; 1 &amp; 0 \\ 1 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 1 \end{pmatrix}</span>，则 <span class="tex-math">C = AB = \begin{pmatrix} 0 &amp; 1 &amp; 0 \\ 0 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 0 \end{pmatrix}</span>. 易见，<span class="tex-math">A</span> 的行向量组与 <span class="tex-math">C</span> 的行向量组不可互相线性表示，所以不等价.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>错误的. Cramer 法则只适用于系数矩阵是方阵的情况. 考虑系数矩阵为 <span class="tex-math">\begin{pmatrix} 1 &amp; 0 \end{pmatrix}</span><span class="exam-errata">（勘误：系数矩阵为 <span class="tex-math">(1\ 0)</span> 的方程组不可能有唯一解；反例应取列满秩的非方阵）</span>即可.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>错误的. 考虑 <span class="tex-math">\alpha_1 = \alpha_2 = 0, \beta_1 = 1</span>. <span class="tex-math">\alpha_1, \alpha_2</span> 生成的是 <span class="tex-math">0</span> 维子空间，而 <span class="tex-math">\beta_1</span> 生成的是 <span class="tex-math">1</span> 维子空间.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>错误的. 考虑 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix}, B = \begin{pmatrix} 0 &amp; 0 \\ 0 &amp; 1 \end{pmatrix}</span>，则 <span class="tex-math">A + B = \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 1 \end{pmatrix}</span> 非奇异.</p>
</dd>
</dl>
</div>

## 三、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>将原矩阵与单位阵一起做初等行变换 <span class="tex-math tex-display">\begin{align*}
&amp;\begin{pmatrix}
1 &amp; 0 &amp; 1 &amp; 2 &amp; 1 &amp; 0 &amp; 0 &amp; 0 \\
0 &amp; 1 &amp; 2 &amp; 3 &amp; 0 &amp; 1 &amp; 0 &amp; 0 \\
1 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; 1 &amp; 0 \\
0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; 1
\end{pmatrix} \\
\to &amp;\begin{pmatrix}
1 &amp; 0 &amp; 1 &amp; 2 &amp; 1 &amp; 0 &amp; 0 &amp; 0 \\
0 &amp; 1 &amp; 2 &amp; 3 &amp; 0 &amp; 1 &amp; 0 &amp; 0 \\
0 &amp; 1 &amp; -1 &amp; -2 &amp; -1 &amp; 0 &amp; 1 &amp; 0 \\
0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; 1
\end{pmatrix} \\
\to &amp;\begin{pmatrix}
1 &amp; 0 &amp; 1 &amp; 2 &amp; 1 &amp; 0 &amp; 0 &amp; 0 \\
0 &amp; 1 &amp; 2 &amp; 3 &amp; 0 &amp; 1 &amp; 0 &amp; 0 \\
0 &amp; 0 &amp; -3 &amp; -5 &amp; -1 &amp; -1 &amp; 1 &amp; 0 \\
0 &amp; 0 &amp; -2 &amp; -3 &amp; 0 &amp; -1 &amp; 0 &amp; 1
\end{pmatrix} \\
\to &amp;\begin{pmatrix}
1 &amp; 0 &amp; 1 &amp; 2 &amp; 1 &amp; 0 &amp; 0 &amp; 0 \\
0 &amp; 1 &amp; 2 &amp; 3 &amp; 0 &amp; 1 &amp; 0 &amp; 0 \\
0 &amp; 0 &amp; -3 &amp; -5 &amp; -1 &amp; -1 &amp; 1 &amp; 0 \\
0 &amp; 0 &amp; 0 &amp; \frac{1}{3} &amp; \frac{2}{3} &amp; -\frac{1}{3} &amp; -\frac{2}{3} &amp; 1
\end{pmatrix}
\end{align*}</span> 由于上面对 <span class="tex-math">A</span> 只是将 <span class="tex-math">A</span> 的某些行加到另一行，所以 <span class="tex-math">A</span> 的行列式不变，所以 <span class="tex-math">A</span> 的行列式是 <span class="tex-math">-1</span>. 继续做初等行变换得到 <span class="tex-math tex-display">\begin{align*}
\to &amp;\begin{pmatrix}
1 &amp; 0 &amp; 1 &amp; 2 &amp; 1 &amp; 0 &amp; 0 &amp; 0 \\
0 &amp; 1 &amp; 2 &amp; 3 &amp; 0 &amp; 1 &amp; 0 &amp; 0 \\
0 &amp; 0 &amp; -3 &amp; -5 &amp; -1 &amp; -1 &amp; 1 &amp; 0 \\
0 &amp; 0 &amp; 0 &amp; 1 &amp; 2 &amp; -1 &amp; -2 &amp; 3
\end{pmatrix} \\
\to &amp;\begin{pmatrix}
1 &amp; 0 &amp; 1 &amp; 0 &amp; -3 &amp; 2 &amp; 4 &amp; -6 \\
0 &amp; 1 &amp; 2 &amp; 0 &amp; -6 &amp; 4 &amp; 6 &amp; -9 \\
0 &amp; 0 &amp; -3 &amp; 0 &amp; 9 &amp; -6 &amp; -9 &amp; 15 \\
0 &amp; 0 &amp; 0 &amp; 1 &amp; 2 &amp; -1 &amp; -2 &amp; 3
\end{pmatrix} \\
\to &amp;\begin{pmatrix}
1 &amp; 0 &amp; 1 &amp; 0 &amp; -3 &amp; 2 &amp; 4 &amp; -6 \\
0 &amp; 1 &amp; 2 &amp; 0 &amp; -6 &amp; 4 &amp; 6 &amp; -9 \\
0 &amp; 0 &amp; 1 &amp; 0 &amp; -3 &amp; 2 &amp; 3 &amp; -5 \\
0 &amp; 0 &amp; 0 &amp; 1 &amp; 2 &amp; -1 &amp; -2 &amp; 3
\end{pmatrix} \\
\to &amp;\begin{pmatrix}
1 &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; 1 &amp; -1 \\
0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; 1 \\
0 &amp; 0 &amp; 1 &amp; 0 &amp; -3 &amp; 2 &amp; 3 &amp; -5 \\
0 &amp; 0 &amp; 0 &amp; 1 &amp; 2 &amp; -1 &amp; -2 &amp; 3
\end{pmatrix}
\end{align*}</span> 所以 <span class="tex-math tex-display">A^{-1} = \begin{pmatrix}
0 &amp; 0 &amp; 1 &amp; -1 \\
0 &amp; 0 &amp; 0 &amp; 1 \\
-3 &amp; 2 &amp; 3 &amp; -5 \\
2 &amp; -1 &amp; -2 &amp; 3
\end{pmatrix}.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(1) <span class="tex-math">A^2 = \begin{pmatrix} 2 &amp; 2 &amp; 0 \\ -2 &amp; -2 &amp; 0 \\ 4 &amp; 4 &amp; 0 \end{pmatrix}</span>. 解对应的线性方程组就可以得到 <span class="tex-math tex-display">\xi_2 = t_1 \begin{pmatrix} 1 \\ -1 \\ 3 \end{pmatrix},\quad \xi_3 = t_2 \begin{pmatrix} 1 \\ -2 \\ 0 \end{pmatrix} + t_3 \begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix}.</span> <span class="exam-errata">（勘误：非齐次特解不应乘任意常数 <span class="tex-math">t_i</span>，且原解答将 <span class="tex-math">\xi_1</span> 误写为 <span class="tex-math">(-1, 1, 2)^T</span>）</span></p>
<p>(2) 假设存在常数使得 <span class="tex-math tex-display">\lambda_1 \xi_1 + \lambda_2 \xi_2 + \lambda_3 \xi_3 = 0 \quad (*)</span> 同时左乘 <span class="tex-math">A^2</span>，结合 <span class="tex-math">\xi_2, \xi_3</span> 的定义得到 <span class="tex-math tex-display">\lambda_1 A^2\xi_1 + bA\xi_1 + c\xi_1 = 0</span> <span class="exam-errata">（勘误：系数符号混用，应为 <span class="tex-math">\lambda_1 A^2\xi_1 + \lambda_2 A\xi_1 + \lambda_3 \xi_1 = 0</span>）</span> 而 <span class="tex-math">A\xi_1 = A^2\xi_1 = 0</span>，所以就得到了 <span class="tex-math">c = 0</span>，再对 <span class="tex-math">*</span> 同时左乘 <span class="tex-math">A</span> 得到 <span class="tex-math">b = 0</span>，最后通过 <span class="tex-math">*</span> 得到 <span class="tex-math">a = 0</span><span class="exam-errata">（勘误：此处 <span class="tex-math">a,b,c</span> 应与 <span class="tex-math">(*)</span> 式一致，写作 <span class="tex-math">\lambda_1,\lambda_2,\lambda_3</span>）</span>. 从而 <span class="tex-math">\xi_1, \xi_2, \xi_3</span> 线性无关.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>先考察一下 <span class="tex-math">\operatorname{rank}(A)</span>，设方程 <span class="tex-math">Ax = 0</span> 的解空间为 <span class="tex-math">V</span>，<span class="tex-math">\dim(V) = 3 - \operatorname{rank}(A)</span>. 则由 <span class="tex-math">Ax = \beta</span> 是非齐次方程可以知道它至多有 <span class="tex-math">\dim(V) + 1 = 4 - \operatorname{rank}(A)</span> 个线性无关的解. 从而 <span class="tex-math">\operatorname{rank}(A) \leqslant 1</span>. 而若 <span class="tex-math">\operatorname{rank}(A) = 0</span>，则 <span class="tex-math">Ax = \beta</span> 一定是齐次方程，否则无解. 所以 <span class="tex-math">\operatorname{rank}(A) = 1</span>. 从而 <span class="tex-math">\dim(V) = 2</span>. 又注意到 <span class="tex-math">\eta_2 - \eta_1, \eta_3 - \eta_1</span> 是方程 <span class="tex-math">Ax = 0</span> 的两个线性无关的解，所以 <span class="tex-math">V = \operatorname{span}\{\eta_2 - \eta_1, \eta_3 - \eta_1\}</span>. 则方程 <span class="tex-math">Ax = \beta</span> 的通解可以表示为 <span class="tex-math tex-display">x = \eta_1 + t_1(\eta_2 - \eta_1) + t_2(\eta_3 - \eta_1).</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>(1) 由于 <span class="tex-math">V</span> 是 <span class="tex-math">\mathbb{R}^{n\times n}</span> 的一个子集，所以只要验证 <span class="tex-math">V</span> 是 <span class="tex-math">\mathbb{R}^{n\times n}</span> 即可<span class="exam-errata">（勘误：疑漏“的子空间”）</span>，即验证 <span class="tex-math">V</span> 关于加法封闭，关于数乘封闭.</p>
<p>对任意的 <span class="tex-math">B_1, B_2 \in V</span>，有 <span class="tex-math tex-display">A(B_1 + B_2) = AB_1 + AB_2 = B_1A + B_2A = (B_1 + B_2)A</span> 即 <span class="tex-math">B_1 + B_2 \in V</span>.</p>
<p>对任意的 <span class="tex-math">B \in V, \lambda \in \mathbb{R}</span>，有 <span class="tex-math tex-display">A(\lambda B) = \lambda AB = \lambda BA = (\lambda B)A</span> 即 <span class="tex-math">V</span> 关于 <span class="tex-math">\mathbb{R}</span> 中数乘封闭. 从而 <span class="tex-math">V</span> 是 <span class="tex-math">\mathbb{R}^{n\times n}</span> 的一个线性子空间，从而是线性空间.</p>
<p>(2) 记 <span class="tex-math">\tilde{B} = PBP^{-1}</span>，则由 <span class="tex-math">AB = BA</span> 可知 <span class="tex-math tex-display">P^{-1}\operatorname{diag}(\lambda_1, \cdots, \lambda_n)PP^{-1}\tilde{B}P = P^{-1}\tilde{B}PP^{-1}\operatorname{diag}(\lambda_1, \cdots, \lambda_n)P</span> 即 <span class="tex-math tex-display">\tilde{B}\operatorname{diag}(\lambda_1, \cdots, \lambda_n) = \operatorname{diag}(\lambda_1, \cdots, \lambda_n)\tilde{B}</span> 分别考察两边的第 <span class="tex-math">(i, j)</span> 个元素得到 <span class="tex-math tex-display">\lambda_j \tilde{b}_{ij} = \lambda_i \tilde{b}_{ji}</span> <span class="exam-errata">（勘误：下标有误，应为 <span class="tex-math">\lambda_j \tilde{b}_{ij} = \lambda_i \tilde{b}_{ij}</span>）</span> 由于 <span class="tex-math">\lambda_i \neq \lambda_j, i \neq j</span>，所以 <span class="tex-math">\lambda_i</span> 中至多有一个为 <span class="tex-math">0</span>. 所以 <span class="tex-math">b_{ij}</span> 一定可以表示为 <span class="tex-math">b_{ji}</span> 的常数倍. 于是 <span class="tex-math">\tilde{B}</span> 的全体构成了一个 <span class="tex-math">\frac{n(n-1)}{2}</span> 维的线性空间（如果 <span class="tex-math">\lambda_i</span> 全不为 <span class="tex-math">0</span> 的话则 <span class="tex-math">\tilde{B}</span> 完全由对角元及上半部分确定，存在 <span class="tex-math">\lambda_i = 0</span> 的话只需要对应的换到下半部分就可以了）. 则 <span class="tex-math">B = P^{-1}\tilde{B}P</span> 的全体构成了 <span class="tex-math">\frac{n(n-1)}{2}</span> 维的线性空间. 如果 <span class="tex-math">\lambda_i</span> 全不为 <span class="tex-math">0</span>，则可取出一组基为 <span class="tex-math">P^{-1}E_{ij}P, i \leqslant j</span>. 如果 <span class="tex-math">\lambda_t = 0</span>，则可取出一组基为 <span class="tex-math">P^{-1}E_{ij}P, i \leqslant j, i \neq t</span> 与 <span class="tex-math">P^{-1}E_{it}P, i \geqslant t</span><span class="exam-errata">（勘误：因上式下标错误，后续维数与基均不正确；实际 <span class="tex-math">\tilde{B}</span> 为对角阵，<span class="tex-math">\dim V = n</span>，一组基为 <span class="tex-math">\{P^{-1}E_{ii}P\}_{i=1}^n</span>）</span>.</p>
</dd>
</dl>
</div>
