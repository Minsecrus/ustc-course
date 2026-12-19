---
title: "2019 年秋季学期线性代数 B1 期中试卷及参考解答"
---

# 2019 年秋季学期线性代数 B1 期中试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2019-fall-midterm) / [答案](/math/linear-algebra-b1/2019-fall-midterm-answers) / **试题+答案** · [下载 PDF（98 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2019-fall-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2019-fall-midterm/2019-fall-midterm.tex)

</div>

## 一、填空题（每题 5 分，共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 &amp; 1 &amp; 2 \\ 2 &amp; 3 &amp; 4 &amp; 5 \end{pmatrix}</span>，则 <span class="tex-math">\operatorname{rank}A^T A = \underline{\hspace{2cm}}</span>.</p>
<p><strong>【解答】</strong> 法一：直接爆算，我觉得很烦，好处是不用动脑子.</p>
<p>法二：Claim: <span class="tex-math">\operatorname{rank}(A^T A) = \operatorname{rank}(A)</span>.</p>
<p>下面来证明这个结论. 由解空间维数与相应矩阵秩的关系，我们只需要证明 <span class="tex-math">A^T Ax = 0</span> 与 <span class="tex-math">Ax = 0</span> 同解.</p>
<p>设 <span class="tex-math">A^T Ax = 0</span> 的解空间为 <span class="tex-math">V_1</span>，<span class="tex-math">Ax = 0</span> 的解空间为 <span class="tex-math">V_2</span>. 首先，对 <span class="tex-math">\forall x_0,\ \text{s.t.}\ Ax_0 = 0</span>，一定有 <span class="tex-math">A^T Ax_0 = A^T 0 = 0</span>. 所以 <span class="tex-math">V_2 \subseteq V_1</span>.</p>
<p>其次，对 <span class="tex-math">\forall x_0,\ \text{s.t.}\ A^T Ax_0 = 0</span>，左乘 <span class="tex-math">x_0^T</span> 得到 <span class="tex-math tex-display">x_0^T A^T A x_0 = 0</span> 注意到，这是向量 <span class="tex-math">Ax_0</span> 与自身的点乘，它一定是大于等于 <span class="tex-math">0</span> 的，并且 <span class="tex-math">x_0^T A^T Ax_0 = 0</span> 当且仅当 <span class="tex-math">Ax_0 = 0</span>. 所以 <span class="tex-math">V_1 \subseteq V_2</span>.</p>
<p>结合上述，得到了 <span class="tex-math">V_1 = V_2</span>. 所以 <span class="tex-math tex-display">\operatorname{rank}(A^T A) = n - \dim(V_1) = n - \dim(V_2) = \operatorname{rank}(A)</span> 对本题来说，<span class="tex-math">\operatorname{rank}(A) = 2</span>，所以 <span class="tex-math">\operatorname{rank}(A^T A) = 2</span>.</p>
<p><strong>Rmk.</strong> 可能看到这题的解答的时候会觉得非常的不自然，这是正常的，因为这里的想法来源于后面的内容，矩阵的相合与二次型. 但是我个人认为这是一个值得记住的结论.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">5 \times 8</span> 矩阵，<span class="tex-math">\operatorname{rank}A = 3</span>，则齐次线性方程组 <span class="tex-math">Ax = 0</span> 的解空间的维数 <span class="tex-math">= \underline{\hspace{2cm}}</span>.</p>
<p><strong>【解答】</strong> 没啥好说的，利用解空间维数与矩阵秩之间的关系即得 <span class="tex-math">\dim(V) = n - \operatorname{rank}(A) = 8 - 3 = 5</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">a \neq 0</span>，<span class="tex-math">\begin{pmatrix} 0 &amp; a &amp; 0 &amp; 0 \\ -a &amp; 0 &amp; a &amp; 0 \\ 0 &amp; -a &amp; 0 &amp; a \\ 0 &amp; 0 &amp; -a &amp; 0 \end{pmatrix}^{-1} = \underline{\hspace{2cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
&amp;\begin{pmatrix}
0 &amp; a &amp; 0 &amp; 0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 \\
-a &amp; 0 &amp; a &amp; 0 &amp; 0 &amp; 1 &amp; 0 &amp; 0 \\
0 &amp; -a &amp; 0 &amp; a &amp; 0 &amp; 0 &amp; 1 &amp; 0 \\
0 &amp; 0 &amp; -a &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; 1
\end{pmatrix} \\
\to &amp;\begin{pmatrix}
-a &amp; 0 &amp; a &amp; 0 &amp; 0 &amp; 1 &amp; 0 &amp; 0 \\
0 &amp; a &amp; 0 &amp; 0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 \\
0 &amp; 0 &amp; -a &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; 1 \\
0 &amp; -a &amp; 0 &amp; a &amp; 0 &amp; 0 &amp; 1 &amp; 0
\end{pmatrix} \\
\to &amp;\begin{pmatrix}
-a &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; 1 &amp; 0 &amp; 1 \\
0 &amp; a &amp; 0 &amp; 0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 \\
0 &amp; 0 &amp; -a &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; 1 \\
0 &amp; 0 &amp; 0 &amp; a &amp; 1 &amp; 0 &amp; 1 &amp; 0
\end{pmatrix} \\
\to &amp;\begin{pmatrix}
1 &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; -\frac{1}{a} &amp; 0 &amp; -\frac{1}{a} \\[3pt]
0 &amp; 1 &amp; 0 &amp; 0 &amp; \frac{1}{a} &amp; 0 &amp; 0 &amp; 0 \\[3pt]
0 &amp; 0 &amp; 1 &amp; 0 &amp; 0 &amp; 0 &amp; 0 &amp; -\frac{1}{a} \\[3pt]
0 &amp; 0 &amp; 0 &amp; 1 &amp; \frac{1}{a} &amp; 0 &amp; \frac{1}{a} &amp; 0
\end{pmatrix}
\end{align*}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">3</span> 阶方阵 <span class="tex-math">A = (a, b, c), B = (2b, c, 2a)</span>，其中 <span class="tex-math">a, b, c</span> 为三维列向量，若 <span class="tex-math">\det A = 1</span>，则 <span class="tex-math">\det B = \underline{\hspace{2cm}}</span>.</p>
<p><strong>【解答】</strong> 应试角度，可以令 <span class="tex-math">A = I</span> 进行计算. 下面给出正经做法. <span class="tex-math tex-display">\det(B) = -\det(2a, c, 2b) = \det(2a, 2b, c) = 4\det(a, b, c) = 4.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">A, B</span> 为三阶可逆方阵，<span class="tex-math">\det A = \lambda, \det B = \mu, M = \begin{pmatrix} 0 &amp; 2A^* \\ B &amp; 0 \end{pmatrix}</span>，则 <span class="tex-math">\det M = \underline{\hspace{2cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\det(M) &amp;= (-1)^3 \det\begin{pmatrix} 2A^* &amp; 0 \\ 0 &amp; B \end{pmatrix} \\
&amp;= -\det(2A^*)\det(B) \\
&amp;= -8\det(A^*)\det(B) \\
&amp;= -8(\det(A))^2 \det(B) \\
&amp;= -8\lambda^2\mu.
\end{align*}</span> <strong>Rmk.</strong> 我个人认为这里的第一步非常容易错. 可以思考一下我的第一步为什么会出现 <span class="tex-math">(-1)^3</span>？我做了什么操作？要是我来出题，我一定会把这里 <span class="tex-math">A, B</span> 的阶数改成四阶，估计能骗到不少人.</p>
</dd>
</dl>
</div>

## 二、判断题（每题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>二阶方阵与其伴随方阵的行列式相同.</p>
<p><strong>【解答】</strong> 正确的. <span class="tex-math">\det(A^*) = (\det(A))^{n-1} = \det(A)</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 是 <span class="tex-math">m \times n</span> 矩阵，<span class="tex-math">B</span> 是 <span class="tex-math">n \times m</span> 矩阵，则 <span class="tex-math">\operatorname{rank}(AB) = \operatorname{rank}(A^T B^T)</span>.</p>
<p><strong>【解答】</strong> 错误的. 考虑 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 \end{pmatrix}, B = \begin{pmatrix} 0 \\ 1 \end{pmatrix}</span>. 则 <span class="tex-math">AB = 0, A^T B^T = \begin{pmatrix} 0 &amp; 0 \\ 0 &amp; 1 \end{pmatrix}</span><span class="exam-errata">（勘误：<span class="tex-math">A^T B^T</span> 应为 <span class="tex-math">\begin{pmatrix} 0 &amp; 1 \\ 0 &amp; 0 \end{pmatrix}</span>）</span>. 他们的秩显然不同.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知 <span class="tex-math">\alpha_1, \cdots, \alpha_s</span> 是 <span class="tex-math">Ax = 0</span> 的一个基础解系，而 <span class="tex-math">\beta</span> 不是 <span class="tex-math">Ax = 0</span> 的解，则 <span class="tex-math">\beta, \alpha_1, \cdots, \alpha_s</span> 线性无关.</p>
<p><strong>【解答】</strong> 正确的. 假设 <span class="tex-math">\beta, \alpha_1, \cdots, \alpha_s</span> 线性相关，则存在 <span class="tex-math">\lambda_0, \lambda_1, \cdots, \lambda_s</span>，使得 <span class="tex-math">\sum_{i=1}^s \lambda_i \alpha_i + \lambda_0 \beta = 0</span>. 若 <span class="tex-math">\lambda_0 = 0</span>，则 <span class="tex-math">\alpha_i</span> 线性相关，矛盾. 否则 <span class="tex-math">\beta</span> 可被 <span class="tex-math">\alpha_i</span> 线性表出，则 <span class="tex-math">\beta</span> 是 <span class="tex-math">Ax = 0</span> 的一个解，矛盾.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>所有行列式为零的 <span class="tex-math">n</span> 阶方阵全体 <span class="tex-math">W</span> 是 <span class="tex-math">F^{n\times n}</span> 的线性子空间.</p>
<p><strong>【解答】</strong> 错误的. 考虑 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix}, B = \begin{pmatrix} 0 &amp; 0 \\ 0 &amp; 1 \end{pmatrix}</span>，则 <span class="tex-math">A, B \in W</span>，但是 <span class="tex-math">\det(A+B) = 1, A+B \notin W</span>. 从而 <span class="tex-math">W</span> 不是线性空间.</p>
</dd>
</dl>
</div>

## 三、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>解线性方程组 <span class="tex-math tex-display">\begin{cases}
x_1 - x_2 = 1,\quad x_2 - x_3 = 3, \\
x_3 - x_4 = -2,\quad x_1 - x_4 = 2.
\end{cases}</span>（10分）</p>
<p><strong>【解答】</strong> 没啥好说的，直接解就行. <span class="tex-math">x_1 = 2 + x_4, x_2 = 1 + x_4, x_3 = -2 + x_4, x_4 = x_4</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>计算 <span class="tex-math">n</span> 阶行列式 <span class="tex-math tex-display">\Delta_n = \begin{vmatrix}
1-a &amp; -1 &amp; &amp; &amp; \\
a &amp; 1-a &amp; -1 &amp; &amp; \\
&amp; a &amp; \ddots &amp; \ddots &amp; \\
&amp; &amp; \ddots &amp; 1-a &amp; -1 \\
&amp; &amp; &amp; a &amp; 1-a
\end{vmatrix}.</span>（15分）</p>
<p><strong>【解答】</strong> 按第一列展开（也可以按第一行展开）得到 <span class="tex-math tex-display">\Delta_n = (1-a)\Delta_{n-1} - a \begin{vmatrix}
-1 &amp; &amp; &amp; \\
a &amp; \ddots &amp; \ddots &amp; \\
&amp; \ddots &amp; 1-a &amp; -1 \\
&amp; &amp; a &amp; 1-a
\end{vmatrix}</span> 再按照第一行展开得到 <span class="tex-math tex-display">\Delta_n = (1-a)\Delta_{n-1} + a\Delta_{n-2}</span> 计算一下低阶的情况，准备归纳. <span class="tex-math tex-display">\begin{align*}
\Delta_2 &amp;= \begin{vmatrix} 1-a &amp; -1 \\ a &amp; 1-a \end{vmatrix} = 1 - a + a^2, \\
\Delta_3 &amp;= \begin{vmatrix} 1-a &amp; -1 &amp; 0 \\ a &amp; 1-a &amp; -1 \\ 0 &amp; a &amp; 1-a \end{vmatrix} = 1 - a + a^2 - a^3.
\end{align*}</span> 下面归纳证明 <span class="tex-math">\Delta_n = \sum_{i=0}^{n} (-1)^i a^i</span>.</p>
<p>低阶情况前面已经验证，假设 <span class="tex-math">k \leqslant n-1</span> 的情况成立，下面验证 <span class="tex-math">k = n</span> 时结论成立.</p>
<p>由递推式得 <span class="tex-math tex-display">\begin{align*}
\Delta_n &amp;= (1-a)\Delta_{n-1} + a\Delta_{n-2} \\
&amp;= (1-a)\sum_{i=0}^{n-1}(-1)^i a^i + a\sum_{i=0}^{n-2}(-1)^i a^i \\
&amp;= \sum_{i=0}^{n-1}(-1)^i a^i + \sum_{i=0}^{n-1}(-1)^{i+1} a^{i+1} - \sum_{i=0}^{n-2}(-1)^{i+1} a^{i+1} \\
&amp;= \sum_{i=0}^{n-1}(-1)^i a^i + (-1)^n a^n \\
&amp;= \sum_{i=0}^{n}(-1)^i a^i.
\end{align*}</span> 综上，结论成立，<span class="tex-math">\Delta_n = \sum_{i=0}^{n}(-1)^i a^i</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">V</span> 为实数域上所有 <span class="tex-math">2</span> 阶对称方阵组成的集合：<span class="tex-math">\left\{\begin{pmatrix} a &amp; b \\ b &amp; c \end{pmatrix} \in \mathbb{R}^{2\times 2} \;\middle|\; a, b, c \in \mathbb{R}\right\}</span>.（20分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">V</span> 为 <span class="tex-math">\mathbb{R}^{2\times 2}</span> 的线性子空间.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：<span class="tex-math">S = \left\{\begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 1 \end{pmatrix}, \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; -1 \end{pmatrix}, \begin{pmatrix} 3 &amp; 1 \\ 1 &amp; 0 \end{pmatrix}\right\}</span> 构成 <span class="tex-math">V</span> 的一组基.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求基 <span class="tex-math">S</span> 到基 <span class="tex-math">\left\{\begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix}, \begin{pmatrix} 0 &amp; 0 \\ 0 &amp; 1 \end{pmatrix}, \begin{pmatrix} 0 &amp; 1 \\ 1 &amp; 0 \end{pmatrix}\right\}</span> 的过渡矩阵.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求 <span class="tex-math">\begin{pmatrix} 3 &amp; 3 \\ 3 &amp; 4 \end{pmatrix}</span> 在基 <span class="tex-math">S</span> 下的坐标.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 只需证明 <span class="tex-math">V</span> 关于加法、数乘封闭.</p>
<p>对 <span class="tex-math">\forall A, B \in V</span>，设 <span class="tex-math">A = \begin{pmatrix} a &amp; b \\ b &amp; c \end{pmatrix}, B = \begin{pmatrix} x &amp; y \\ y &amp; z \end{pmatrix}</span>，则 <span class="tex-math">A + B = \begin{pmatrix} a+x &amp; b+y \\ b+y &amp; c+z \end{pmatrix} \in V</span>，即 <span class="tex-math">V</span> 关于加法封闭.</p>
<p>对 <span class="tex-math">\forall A \in V, \forall \lambda \in \mathbb{R}</span>，设 <span class="tex-math">A = \begin{pmatrix} a &amp; b \\ b &amp; c \end{pmatrix}</span>，则 <span class="tex-math">\lambda A = \begin{pmatrix} \lambda a &amp; \lambda b \\ \lambda b &amp; \lambda c \end{pmatrix} \in V</span>，即 <span class="tex-math">V</span> 关于数乘封闭.</p>
<p>综上 <span class="tex-math">V</span> 是 <span class="tex-math">\mathbb{R}^{2\times 2}</span> 的一个线性子空间.</p>
<p>(2) 不难发现 <span class="tex-math">\dim(V) = 3</span>. 所以只需要验证 <span class="tex-math">\operatorname{rank}(S) = 3</span> 即可. 假设存在 <span class="tex-math">\lambda_1, \lambda_2, \lambda_3</span>，使得 <span class="tex-math tex-display">\lambda_1\begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 1 \end{pmatrix} + \lambda_2\begin{pmatrix} 1 &amp; 0 \\ 0 &amp; -1 \end{pmatrix} + \lambda_3\begin{pmatrix} 3 &amp; 1 \\ 1 &amp; 0 \end{pmatrix} = 0</span> 则有 <span class="tex-math tex-display">\begin{pmatrix} \lambda_1 + \lambda_2 + 3\lambda_3 &amp; \lambda_3 \\ \lambda_3 &amp; \lambda_1 - \lambda_2 \end{pmatrix}</span> 解得 <span class="tex-math">\lambda_1 = \lambda_2 = \lambda_3 = 0</span>. 所以 <span class="tex-math">\operatorname{rank}(S) = 3</span>. 从而 <span class="tex-math">S</span> 是 <span class="tex-math">V</span> 的一组基.</p>
<p>(3) 注意到如下等式成立 <span class="tex-math tex-display">\begin{align*}
\begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix} &amp;= \frac{1}{2}\begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 1 \end{pmatrix} + \frac{1}{2}\begin{pmatrix} 1 &amp; 0 \\ 0 &amp; -1 \end{pmatrix} \\
\begin{pmatrix} 0 &amp; 0 \\ 0 &amp; 1 \end{pmatrix} &amp;= \frac{1}{2}\begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 1 \end{pmatrix} - \frac{1}{2}\begin{pmatrix} 1 &amp; 0 \\ 0 &amp; -1 \end{pmatrix} \\
\begin{pmatrix} 0 &amp; 1 \\ 1 &amp; 0 \end{pmatrix} &amp;= \begin{pmatrix} 3 &amp; 1 \\ 1 &amp; 0 \end{pmatrix} - \frac{3}{2}\begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 1 \end{pmatrix} - \frac{3}{2}\begin{pmatrix} 1 &amp; 0 \\ 0 &amp; -1 \end{pmatrix}
\end{align*}</span> 所以 <span class="tex-math">S</span> 到 <span class="tex-math">\left\{\begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix}, \begin{pmatrix} 0 &amp; 0 \\ 0 &amp; 1 \end{pmatrix}, \begin{pmatrix} 0 &amp; 1 \\ 1 &amp; 0 \end{pmatrix}\right\}</span> 的过渡矩阵为 <span class="tex-math tex-display">\begin{pmatrix}
\frac{1}{2} &amp; \frac{1}{2} &amp; -\frac{3}{2} \\[3pt]
\frac{1}{2} &amp; -\frac{1}{2} &amp; -\frac{3}{2} \\[3pt]
0 &amp; 0 &amp; 1
\end{pmatrix}.</span></p>
<p>(4) <span class="tex-math tex-display">\begin{pmatrix} 3 &amp; 3 \\ 3 &amp; 4 \end{pmatrix} = 3\begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix} + 4\begin{pmatrix} 0 &amp; 0 \\ 0 &amp; 1 \end{pmatrix} + 3\begin{pmatrix} 0 &amp; 1 \\ 1 &amp; 0 \end{pmatrix}</span> 结合 (3) 即可得到 <span class="tex-math tex-display">\begin{pmatrix} 3 &amp; 3 \\ 3 &amp; 4 \end{pmatrix} = -\begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 1 \end{pmatrix} - 5\begin{pmatrix} 1 &amp; 0 \\ 0 &amp; -1 \end{pmatrix} + 3\begin{pmatrix} 3 &amp; 1 \\ 1 &amp; 0 \end{pmatrix}</span> 所以 <span class="tex-math">\begin{pmatrix} 3 &amp; 3 \\ 3 &amp; 4 \end{pmatrix}</span> 在基 <span class="tex-math">S</span> 下的坐标为 <span class="tex-math">\begin{pmatrix} -1 &amp; -5 &amp; 3 \end{pmatrix}^T</span>.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 阶方阵 <span class="tex-math">A</span> 满足 <span class="tex-math">A^2 = 0</span>.（10分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\operatorname{rank}A \leqslant \frac{n}{2}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对每一个 <span class="tex-math">n</span>，找一个 <span class="tex-math">n</span> 阶方阵 <span class="tex-math">A</span>，使得 <span class="tex-math">A^2 = 0</span> 且 <span class="tex-math">\operatorname{rank}A = \lfloor \frac{n}{2} \rfloor</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 法一：利用 Sylvester 秩不等式（建议证明后再使用）.</p>
<p>法二：考察如下分块矩阵： <span class="tex-math tex-display">B = \begin{pmatrix} A &amp; I_n \\ 0 &amp; A \end{pmatrix}</span> 对它做初等变换 <span class="tex-math tex-display">\to \begin{pmatrix} 0 &amp; I_n \\ -A^2 &amp; A \end{pmatrix} \to \begin{pmatrix} 0 &amp; I_n \\ -A^2 &amp; 0 \end{pmatrix}</span> 由条件 <span class="tex-math">A^2 = 0</span> 知，我们通过初等变换将 <span class="tex-math">B</span> 化成了 <span class="tex-math">\begin{pmatrix} 0 &amp; I_n \\ 0 &amp; 0 \end{pmatrix}</span>，所以 <span class="tex-math">\operatorname{rank}(B) = \operatorname{rank}(I_n) = n</span>.</p>
<p>另一方面，我们设 <span class="tex-math">PAQ = \begin{pmatrix} I_r &amp; 0 \\ 0 &amp; 0 \end{pmatrix}</span>，其中 <span class="tex-math">r = \operatorname{rank}(A)</span>. 那么又可以对 <span class="tex-math">B</span> 做初等变换如下： <span class="tex-math tex-display">\begin{pmatrix} P &amp; 0 \\ 0 &amp; P \end{pmatrix}\begin{pmatrix} A &amp; I_n \\ 0 &amp; A \end{pmatrix}\begin{pmatrix} Q &amp; 0 \\ 0 &amp; Q \end{pmatrix} = \begin{pmatrix} I_r &amp; 0 &amp; S_1 &amp; S_2 \\ 0 &amp; 0 &amp; S_3 &amp; S_4 \\ 0 &amp; 0 &amp; I_r &amp; 0 \\ 0 &amp; 0 &amp; 0 &amp; 0 \end{pmatrix}</span> 其中 <span class="tex-math">\begin{pmatrix} S_1 &amp; S_2 \\ S_3 &amp; S_4 \end{pmatrix} = PQ</span>. 继续做初等变换得到 <span class="tex-math tex-display">\begin{pmatrix} I_r &amp; 0 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 0 &amp; S_4 \\ 0 &amp; 0 &amp; I_r &amp; 0 \\ 0 &amp; 0 &amp; 0 &amp; 0 \end{pmatrix}</span> 所以 <span class="tex-math">\operatorname{rank}(B) \geqslant 2\operatorname{rank}(A)</span>. 综上，<span class="tex-math">\operatorname{rank}(A) \leqslant \frac{n}{2}</span>.</p>
<p>(2) 分类讨论 <span class="tex-math">n</span> 的奇偶性.</p>
<p>(a) <span class="tex-math">n = 2k</span>. 令 <span class="tex-math">J = \begin{pmatrix} 0 &amp; 1 \\ 0 &amp; 0 \end{pmatrix}</span>. 则 <span class="tex-math">\operatorname{rank}(J) = 1</span>，且 <span class="tex-math">J^2 = 0</span>. 取 <span class="tex-math">A_n = \operatorname{diag}(J, J, \cdots, J)</span> 即可，其中共有 <span class="tex-math">k</span> 个 <span class="tex-math">J</span>.</p>
<p>(b) <span class="tex-math">n = 2k + 1</span>. 取 <span class="tex-math">A_n = \operatorname{diag}(A_{n-1}, 0)</span> 即可.</p>
</dd>
</dl>
</div>
