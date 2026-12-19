---
title: "2025 年春季学期线性代数 A1 期中试卷及参考解答"
---

# 2025 年春季学期线性代数 A1 期中试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a1/2025-spring-midterm) / [答案](/math/linear-algebra-a1/2025-spring-midterm-answers) / **试题+答案** · [下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a1/pdf/2025-spring-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a1/latex/2025-spring-midterm/2025-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<p>说明：禁止使用课本习题或其他参考书中的结论．</p>
</div>

## 一、填空题（每空 5 分，共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>在空间直角坐标系中，过 <span class="tex-math">A(1, 2, 3)</span>，<span class="tex-math">B(2, 3, 1)</span>，<span class="tex-math">C(3, 1, 2)</span>，<span class="tex-math">D(1, 1, 1)</span> 的球面方程为 <span class="blank"></span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">x^2 + y^2 + z^2 - \dfrac{11}{3}(x + y + z) + 8 = 0</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} \mathrm{i}&amp; 0 &amp; 1 \\ \mathrm{i}&amp; 0 &amp; \mathrm{i}\\ 1 &amp; 0 &amp; \mathrm{i}\end{pmatrix} \in \mathbb{C}^{3\times 3}</span>，<span class="tex-math">\mathrm{i}</span> 是虚数单位，则 <span class="tex-math">A^{2025} = \underline{\hspace{2.5cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">2^{1012} A</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; -1 &amp; 0 &amp; 0 \\ -1 &amp; 1 &amp; -1 &amp; 0 \\ 0 &amp; -1 &amp; 1 &amp; -1 \\ 0 &amp; 0 &amp; -1 &amp; 1 \end{pmatrix} \in \mathbb{R}^{4\times 4}</span>，则 <span class="tex-math">A^{-1} = \underline{\hspace{2.5cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{pmatrix}
1 &amp; 0 &amp; -1 &amp; -1 \\
0 &amp; 0 &amp; -1 &amp; -1 \\
-1 &amp; -1 &amp; 0 &amp; 0 \\
-1 &amp; -1 &amp; 0 &amp; 1
\end{pmatrix}.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 5 &amp; -1 &amp; 2 &amp; 1 \\ 0 &amp; 2 &amp; 1 &amp; 3 \\ 1 &amp; -1 &amp; 0 &amp; -1 \\ 1 &amp; 1 &amp; 1 &amp; 2 \end{pmatrix} \in \mathbb{R}^{4\times 4}</span>，则 <span class="tex-math">\operatorname{rank}(A) = \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">2</span>．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\begin{pmatrix} x &amp; x^2 &amp; x^3 &amp; x^4 \\ x^2 &amp; x^4 &amp; x^6 &amp; x^8 \\ x^3 &amp; x^6 &amp; x^9 &amp; x^{12} \end{pmatrix} \in \mathbb{R}[x]^{3\times 4}</span> 的 Smith 标准形为 <span class="blank"></span>．</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{pmatrix}
x &amp; 0 &amp; 0 &amp; 0 \\
0 &amp; x^3(x-1) &amp; 0 &amp; 0 \\
0 &amp; 0 &amp; x^6(x-1)(x^2-1) &amp; 0
\end{pmatrix}.</span></p>
</dd>
</dl>
</div>

## 二、简答题（每题 6 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">A \in \mathbb{C}^{m\times n}</span> 有唯一的左逆当且仅当 <span class="tex-math">A</span> 有唯一的右逆．</p>
<p><strong>【解答】</strong> 正确．<span class="tex-math">A</span> 有唯一左逆 <span class="tex-math">\Leftrightarrow XA = I_n</span> 有唯一解 <span class="tex-math">\Leftrightarrow \operatorname{rank}\begin{pmatrix} A^T &amp; I_n \end{pmatrix} = \operatorname{rank}(A^T) = m \Leftrightarrow A</span> 是可逆方阵．同理，<span class="tex-math">A</span> 有唯一右逆 <span class="tex-math">\Leftrightarrow AX = I_m</span> 有唯一解 <span class="tex-math">\Leftrightarrow A</span> 是可逆方阵． （每小题判断正误 1 分、理由 5 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对于任意 <span class="tex-math">A \in \mathbb{C}^{n\times n}</span>，存在 <span class="tex-math">B \in \mathbb{C}^{n\times n}</span>，使得 <span class="tex-math">B^2 + B = A</span>．</p>
<p><strong>【解答】</strong> 错误．例如，若 <span class="tex-math">B^2 + B = \begin{pmatrix} -\frac{1}{4} &amp; 1 \\ 0 &amp; -\frac{1}{4} \end{pmatrix}</span>，则 <span class="tex-math">C = B + \frac{1}{2} I</span> 满足 <span class="tex-math">C^2 = E_{12}</span>．得 <span class="tex-math">\operatorname{rank}(C) = \operatorname{rank}(C^2) = 1</span>．根据 Frobenius 秩不等式，<span class="tex-math">\operatorname{rank}(C^k) = 1</span>，<span class="tex-math">\forall k \in \mathbb{N}^*</span>．与 <span class="tex-math">C^4 = O</span> 矛盾．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对于任意 <span class="tex-math">A, B \in \mathbb{C}^{n\times n}</span>，<span class="tex-math">\det(A + B + AB) = \det(A + B + BA)</span>．</p>
<p><strong>【解答】</strong> 正确．<span class="tex-math">\det(I - (I + A)(I + B)) = \det(I - (I + B)(I + A))</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>对于任意 <span class="tex-math">A \in \mathbb{C}^{n\times n}</span> 和 <span class="tex-math">b \in \mathbb{C}^{n\times 1}</span>，线性方程组 <span class="tex-math">A^H A x = A^H b</span> 有解．</p>
<p><strong>【解答】</strong> 正确．由 <span class="tex-math">\operatorname{rank}(A) = \operatorname{rank}(A^H A) \leqslant \operatorname{rank}\begin{pmatrix} A^H A &amp; A^H b \end{pmatrix} \leqslant \operatorname{rank}(A^H) = \operatorname{rank}(A)</span>，得等号成立．故 <span class="tex-math">A^H A x = A^H b</span> 有解．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>对于任意 <span class="tex-math">A, B, C \in \mathbb{C}^{n\times n}</span>，<span class="tex-math">|\operatorname{rank}(AB) - \operatorname{rank}(AC)| \leqslant \operatorname{rank}(B - C)</span>．</p>
<p><strong>【解答】</strong> 正确．<span class="tex-math">|\operatorname{rank}(AB) - \operatorname{rank}(AC)| \leqslant \operatorname{rank}(AB - AC) = \operatorname{rank}(A(B - C)) \leqslant \operatorname{rank}(B - C)</span>．</p>
</dd>
</dl>
</div>

## 三、解答题（每题 15 分，共 45 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求解 <span class="tex-math">\mathbb{R}</span> 上线性方程组 <span class="tex-math tex-display">\begin{cases}
a x_1 - a x_2 + (a - 1) x_3 = 1, \\
a x_1 - a x_2 + (1 - a) x_3 = -1, \\
a x_1 + (a - 1) x_2 - a x_3 = 1.
\end{cases}</span></p>
<p><strong>【解答】</strong> 线性方程组的系数矩阵 <span class="tex-math">A</span> 满足 <span class="tex-math">\det(A) = 2a(a-1)(2a-1)</span>． （5 分）</p>
<p>当 <span class="tex-math">a \notin \{0, \frac{1}{2}, 1\}</span> 时，方程组有唯一解 <span class="tex-math">(x_1, x_2, x_3) = \dfrac{1}{a-1}(1, 1, 1)</span>． （4 分）</p>
<p>当 <span class="tex-math">a = 0</span> 时，<span class="tex-math">x_1 \in \mathbb{R}</span>，<span class="tex-math">x_2 = x_3 = -1</span>． （2 分）</p>
<p>当 <span class="tex-math">a = \frac{1}{2}</span> 时，<span class="tex-math">x_1 = x_2 \in \mathbb{R}</span>，<span class="tex-math">x_3 = -2</span>． （2 分）</p>
<p>当 <span class="tex-math">a = 1</span> 时，无解． （2 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">n = 2025</span>．求所有 <span class="tex-math">A \in \mathbb{R}^{n\times n}</span>，使得其伴随方阵 <span class="tex-math">A^* = A</span>．</p>
<p><strong>【解答】</strong> （1）<span class="tex-math">A = O</span>，满足题设． （2 分）</p>
<p>（2）<span class="tex-math">1 \leqslant \operatorname{rank}(A) \leqslant n - 2</span>，则 <span class="tex-math">A^* = O</span>，矛盾． （2 分）</p>
<p>（3）<span class="tex-math">\operatorname{rank}(A) = n - 1</span>，则 <span class="tex-math">\operatorname{rank}(A^*) = 1</span>，矛盾． （2 分）</p>
<p>（4）<span class="tex-math">\operatorname{rank}(A) = n</span>．由 <span class="tex-math">\det(A^*) = (\det(A))^{n-1}</span>，得 <span class="tex-math">\det(A) = 1</span>，<span class="tex-math">A^* = A^{-1}</span>，<span class="tex-math">A^2 = I</span>． （4 分）</p>
<p>因此，<span class="tex-math">A = P \begin{pmatrix} I_{n-2k} &amp; O \\ O &amp; -I_{2k} \end{pmatrix} P^{-1}</span>，其中 <span class="tex-math">P</span> 是可逆实方阵，<span class="tex-math">k \in \mathbb{N}</span>，<span class="tex-math">k \leqslant 1012</span>． （5 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">A \in \mathbb{R}^{n\times n}</span>．求证：<span class="tex-math">\operatorname{rank}(I - A) + \operatorname{rank}(A^2) = n</span> 当且仅当 <span class="tex-math">A^2 = A^3</span>．</p>
<p><strong>【解答】</strong> 由 <span class="tex-math tex-display">\begin{bmatrix} I &amp; A^2 - I \\ O &amp; I \end{bmatrix}
\begin{bmatrix} I &amp; O \\ I &amp; I \end{bmatrix}
\begin{bmatrix} I - A &amp; O \\ O &amp; A^2 \end{bmatrix}
\begin{bmatrix} I &amp; I + A \\ O &amp; I \end{bmatrix}
\begin{bmatrix} I &amp; O \\ A - I &amp; I \end{bmatrix}
=
\begin{bmatrix} A^2 - A^3 &amp; O \\ O &amp; I \end{bmatrix},
\tag*{\text{（12 分）}}</span> 得 <span class="tex-math">\operatorname{rank}(I - A) + \operatorname{rank}(A^2) = \operatorname{rank}(A^2 - A^3) + n</span>． （3 分）</p>
</dd>
</dl>
</div>
