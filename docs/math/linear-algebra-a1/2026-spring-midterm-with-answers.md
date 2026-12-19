---
title: "2026 年春季学期线性代数 A1 期中试卷及参考解答"
---

# 2026 年春季学期线性代数 A1 期中试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a1/2026-spring-midterm) / [答案](/math/linear-algebra-a1/2026-spring-midterm-answers) / **试题+答案** · [下载 PDF（57 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a1/pdf/2026-spring-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a1/latex/2026-spring-midterm/2026-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<p>说明：禁止直接使用课本习题或其他参考书中的结论．</p>
</div>

## 一、填空题（每空 5 分，共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>满足 <span class="tex-math">f(\pm 1) = 1</span>，<span class="tex-math">f(\pm 2) = 2</span> 的所有 <span class="tex-math">f \in \mathbb{R}[x]</span> 为 <span class="blank"></span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{1}{3}(x^2 + 2) + (x^2 - 1)(x^2 - 4)g(x)</span>，<span class="tex-math">\forall g \in \mathbb{R}[x]</span>． （每空 5 分，无小分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 1 &amp; 0 \\ 0 &amp; 0 &amp; 1 &amp; 1 \\ 1 &amp; 0 &amp; 0 &amp; 1 \end{pmatrix} \in \mathbb{R}^{4\times 4}</span>．<span class="tex-math">A^5 = \begin{pmatrix} \hspace{2cm} \\[3em] \end{pmatrix}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{pmatrix}
6 &amp; 6 &amp; 10 &amp; 10 \\
10 &amp; 6 &amp; 6 &amp; 10 \\
10 &amp; 10 &amp; 6 &amp; 6 \\
6 &amp; 10 &amp; 10 &amp; 6
\end{pmatrix}.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 &amp; 0 &amp; 2 \\ 2 &amp; 1 &amp; 0 &amp; 0 \\ 0 &amp; 2 &amp; 1 &amp; 0 \\ 0 &amp; 0 &amp; 2 &amp; 1 \end{pmatrix} \in \mathbb{R}^{4\times 4}</span>．<span class="tex-math">\det(A) = \underline{\hspace{1.8cm}}</span>，伴随方阵 <span class="tex-math">A^* = \begin{pmatrix} \hspace{2cm} \\[3em] \end{pmatrix}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\det(A) = -15, \qquad
A^* = \begin{pmatrix}
1 &amp; -8 &amp; 4 &amp; -2 \\
-2 &amp; 1 &amp; -8 &amp; 4 \\
4 &amp; -2 &amp; 1 &amp; -8 \\
-8 &amp; 4 &amp; -2 &amp; 1
\end{pmatrix}.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} x &amp; x^2 &amp; x^3 &amp; x^4 \\ x^4 &amp; x &amp; x^2 &amp; x^3 \\ x^3 &amp; x^4 &amp; x &amp; x^2 \\ x^2 &amp; x^3 &amp; x^4 &amp; x \end{pmatrix} \in \mathbb{R}[x]^{4\times 4}</span>．<span class="tex-math">A</span> 的 Smith 标准形为 <span class="tex-math">\begin{pmatrix} \hspace{2cm} \\[3em] \end{pmatrix}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\operatorname{diag}(x, x^5 - x, x^5 - x, x^5 - x)</span>．</p>
</dd>
</dl>
</div>

## 二、简答题（每题 6 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对于任意 <span class="tex-math">A \in \mathbb{R}^{4\times 4}</span>，齐次线性方程组 <span class="tex-math">AA^T x = \mathbf{0}</span> 与 <span class="tex-math">A^T A x = \mathbf{0}</span> 同解．</p>
<p><strong>【解答】</strong> <span>（每小题判断正误 1 分、理由 5 分．）</span></p>
<p>错误．例如，<span class="tex-math">A = E_{12}</span>，<span class="tex-math">AA^T = E_{11}</span>，<span class="tex-math">A^T A = E_{22}</span>，两个线性方程组的解集不同．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对于任意 <span class="tex-math">A \in \mathbb{R}^{4\times 4}</span>，存在 <span class="tex-math">B \in \mathbb{R}^{4\times 4}</span>，使得 <span class="tex-math">B^3 = A</span>．</p>
<p><strong>【解答】</strong> 错误．例如，<span class="tex-math">A = E_{12} + E_{23} + E_{34}</span>，<span class="tex-math">\operatorname{rank}(A) = 3</span>．若 <span class="tex-math">B^3 = A</span>，则 <span class="tex-math">\operatorname{rank}(B) = \operatorname{rank}(B^2) = 3</span>，得 <span class="tex-math">\operatorname{rank}(B^k) = 3</span>，<span class="tex-math">\forall k \geqslant 3</span>，与 <span class="tex-math">B^{12} = O</span> 矛盾．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>若 <span class="tex-math">A, B \in \mathbb{R}^{4\times 4}</span> 的伴随方阵 <span class="tex-math">A^* = B^*</span>，则 <span class="tex-math">A = B</span>．</p>
<p><strong>【解答】</strong> 错误．例如，<span class="tex-math">A = \operatorname{diag}(-1, 1, 1, 0)</span>，<span class="tex-math">B = \operatorname{diag}(1, -1, 1, 0)</span>，则 <span class="tex-math">A^* = B^* = \operatorname{diag}(0, 0, 0, -1)</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>对于任意 <span class="tex-math">A, B \in \mathbb{R}^{4\times 4}</span>，矩阵方程 <span class="tex-math">AX = B</span> 有解当且仅当 <span class="tex-math">XA = B</span> 有解．</p>
<p><strong>【解答】</strong> 错误．例如，<span class="tex-math">A = E_{12}</span>，<span class="tex-math">B = E_{11}</span>，则 <span class="tex-math">AX = B</span> 有解，<span class="tex-math">XA = B</span> 无解．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>对于任意 <span class="tex-math">A, B \in \mathbb{R}^{4\times 4}</span>，<span class="tex-math">\operatorname{rank}(A - B + AB) = \operatorname{rank}(A - B + BA)</span>．</p>
<p><strong>【解答】</strong> 正确．设 <span class="tex-math">X = A - I</span>，<span class="tex-math">Y = B + I</span>，则 <span class="tex-math">A - B + AB = I + XY</span>，<span class="tex-math">A - B + BA = I + YX</span>．由 <span class="tex-math">\operatorname{rank}(I + XY) = \operatorname{rank}(I + YX)</span>，得结论成立．</p>
</dd>
</dl>
</div>

## 三、解答题（每题 15 分，共 45 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对参数 <span class="tex-math">a</span> 讨论求解 <span class="tex-math">\mathbb{R}</span> 上线性方程组 <span class="tex-math tex-display">\begin{pmatrix}
1 &amp; 1 &amp; 1 \\
1 &amp; a &amp; a^2 \\
1 &amp; a^2 &amp; a^3
\end{pmatrix}
\begin{pmatrix} x_1 \\ x_2 \\ x_3 \end{pmatrix}
=
\begin{pmatrix} 2 \\ 1 \\ 1 \end{pmatrix}.</span></p>
<p><strong>【解答】</strong> 线性方程组的系数矩阵 <span class="tex-math">A</span> 满足 <span class="tex-math">\det(A) = -a(a-1)^2</span>． （5 分）</p>
<p>当 <span class="tex-math">a = 0</span> 时，解得 <span class="tex-math">x_1 = 1</span>，<span class="tex-math">x_2 = 1 - x_3</span>，<span class="tex-math">\forall x_3 \in \mathbb{R}</span>． （3 分）</p>
<p>当 <span class="tex-math">a = 1</span> 时，<span class="tex-math">Ax = b</span> 无解． （2 分）</p>
<p>当 <span class="tex-math">a \notin \{0, 1\}</span> 时，<span class="tex-math">Ax = b</span> 有唯一解 <span class="tex-math">A^{-1} b = \left(1, \dfrac{a}{a-1}, \dfrac{1}{1-a}\right)^T</span>． （5 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">A, B \in \mathbb{R}^{n\times n}</span> 满足 <span class="tex-math">AB = BA = O</span>．求证：存在可逆方阵 <span class="tex-math">P, Q \in \mathbb{R}^{n\times n}</span> 使得 <span class="tex-math tex-display">A = P \begin{pmatrix} I_r &amp; O \\ O &amp; O \end{pmatrix} Q, \qquad
B = Q^{-1} \begin{pmatrix} O &amp; O \\ O &amp; I_s \end{pmatrix} P^{-1}.</span> 其中 <span class="tex-math">r = \operatorname{rank}(A)</span>，<span class="tex-math">s = \operatorname{rank}(B)</span>，<span class="tex-math">r + s \leqslant n</span>．</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">A = P_1 \begin{pmatrix} I_r &amp; O \\ O &amp; O \end{pmatrix} Q_1</span>，<span class="tex-math">B = Q_1^{-1} \begin{pmatrix} B_1 &amp; B_2 \\ B_3 &amp; B_4 \end{pmatrix} P_1^{-1}</span>，其中 <span class="tex-math">B_1 \in \mathbb{R}^{r\times r}</span>． （5 分）</p>
<p>由 <span class="tex-math">AB = BA = O</span>，得 <span class="tex-math">B_1 = O</span>，<span class="tex-math">B_2 = O</span>，<span class="tex-math">B_3 = O</span>，<span class="tex-math">\operatorname{rank}(B) = \operatorname{rank}(B_4) \leqslant n - r</span>． （5 分）</p>
<p>设 <span class="tex-math">B_4 = Q_2^{-1} \begin{pmatrix} O &amp; O \\ O &amp; I_s \end{pmatrix} P_2^{-1}</span>，<span class="tex-math">P = P_1 \begin{pmatrix} I_r &amp; \\ &amp; P_2 \end{pmatrix}</span>，<span class="tex-math">Q = \begin{pmatrix} I_r &amp; \\ &amp; Q_2 \end{pmatrix} Q_1</span>，得 <span class="tex-math tex-display">A = P \begin{pmatrix} I_r &amp; O \\ O &amp; O \end{pmatrix} Q, \qquad
B = Q^{-1} \begin{pmatrix} O &amp; O \\ O &amp; I_s \end{pmatrix} P^{-1}.
\tag*{\text{（5 分）}}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">A \in \mathbb{R}^{n\times n}</span> 满足 <span class="tex-math">A^3 = A^2</span>．求证：<span class="tex-math">\operatorname{rank}(A^2) + \operatorname{rank}(I - A) = n</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\begin{pmatrix} I &amp; I + A \\ O &amp; I \end{pmatrix}
\begin{pmatrix} A^2 &amp; O \\ O &amp; I - A \end{pmatrix}
\begin{pmatrix} I &amp; I \\ O &amp; I \end{pmatrix}
&amp;= \begin{pmatrix} A^2 &amp; I \\ O &amp; I - A \end{pmatrix}
 = \begin{pmatrix} A^2 &amp; I \\ A^2 - A^3 &amp; I - A \end{pmatrix}.
\qquad\text{\text{（5 分）}} \\
\begin{pmatrix} I &amp; O \\ A - I &amp; I \end{pmatrix}
\begin{pmatrix} A^2 &amp; I \\ A^2 - A^3 &amp; I - A \end{pmatrix}
\begin{pmatrix} I &amp; -A^2 \\ O &amp; I \end{pmatrix}
&amp;= \begin{pmatrix} O &amp; I \\ O &amp; O \end{pmatrix}.
\qquad\text{\text{（5 分）}}
\end{align*}</span> 故 <span class="tex-math">\operatorname{rank}(A^2) + \operatorname{rank}(I - A) = \operatorname{rank}\begin{pmatrix} A^2 &amp; O \\ O &amp; I - A \end{pmatrix} = \operatorname{rank}\begin{pmatrix} O &amp; I \\ O &amp; O \end{pmatrix} = n</span>． （5 分）</p>
</dd>
</dl>
</div>
