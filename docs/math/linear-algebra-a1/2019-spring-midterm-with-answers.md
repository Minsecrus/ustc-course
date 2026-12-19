---
title: "2019 年春季学期线性代数 A1 期中试卷及参考解答"
---

# 2019 年春季学期线性代数 A1 期中试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a1/2019-spring-midterm) / [答案](/math/linear-algebra-a1/2019-spring-midterm-answers) / **试题+答案** · [下载 PDF（64 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a1/pdf/2019-spring-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a1/latex/2019-spring-midterm/2019-spring-midterm.tex)

</div>

## 一、填空题（每空 5 分，共 50 分）

<div class="exam-body" v-pre>
<p>答案需化简，填在试卷上．</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 &amp; 0 \\ 0 &amp; 1 &amp; -1 \\ 0 &amp; 0 &amp; 1 \end{pmatrix}</span>，则 <span class="tex-math">A^T A = \begin{pmatrix} \hspace{2.2cm} \\[1.2em] \\[1.2em] \end{pmatrix}</span>，<span class="tex-math">A^k = \begin{pmatrix} \hspace{2.2cm} \\[1.2em] \\[1.2em] \end{pmatrix}</span> <span class="tex-math">(k \in \mathbb{N})</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">A^T A = \begin{pmatrix} 1 &amp; 1 &amp; 0 \\ 1 &amp; 2 &amp; -1 \\ 0 &amp; -1 &amp; 2 \end{pmatrix}</span>，<span class="tex-math">A^k = \begin{pmatrix} 1 &amp; k &amp; -C_k^2 \\ 0 &amp; 1 &amp; -k \\ 0 &amp; 0 &amp; 1 \end{pmatrix}</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 0 &amp; 1 &amp; 2 \\ 1 &amp; 2 &amp; 1 \\ 2 &amp; 1 &amp; 0 \end{pmatrix}</span>，则 <span class="tex-math">\det(A) = \underline{\hspace{2cm}}</span>，<span class="tex-math">A^{-1} = \begin{pmatrix} \hspace{2.2cm} \\[1.2em] \\[1.2em] \end{pmatrix}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\det(A) = -4</span>，<span class="tex-math">A^{-1} = \dfrac{1}{4}\begin{pmatrix} 1 &amp; -2 &amp; 3 \\ -2 &amp; 4 &amp; -2 \\ 3 &amp; -2 &amp; 1 \end{pmatrix}</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} I_n &amp; I_n &amp; O \\ I_n &amp; O &amp; I_n \\ O &amp; I_n &amp; I_n \end{pmatrix}</span>，则 <span class="tex-math">\det(A) = \underline{\hspace{2cm}}</span>，<span class="tex-math">A^{-1} = \begin{pmatrix} \hspace{2.2cm} \\[1.2em] \\[1.2em] \end{pmatrix}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\det(A) = (-2)^n</span>，<span class="tex-math">A^{-1} = \dfrac{1}{2}\begin{pmatrix} I &amp; I &amp; -I \\ I &amp; -I &amp; I \\ -I &amp; I &amp; I \end{pmatrix}</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 2 &amp; 3 \\ 4 &amp; 5 &amp; 6 \\ 7 &amp; 8 &amp; 9 \end{pmatrix}</span>，则 <span class="tex-math">\operatorname{rank}(A) = \underline{\hspace{2cm}}</span>，<span class="tex-math">\operatorname{rank}(A^*) = \underline{\hspace{2cm}}</span>，<span class="tex-math">A</span> 在 <span class="tex-math">\mathbb{Z}^{3\times 3}</span> 中的 Smith 标准形为 <span class="blank"></span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\operatorname{rank}(A) = 2</span>，<span class="tex-math">\operatorname{rank}(A^*) = 1</span>，<span class="tex-math">A</span> 在 <span class="tex-math">\mathbb{Z}^{3\times 3}</span> 中的 Smith 标准形为 <span class="tex-math">\operatorname{diag}(1, 3, 0)</span>．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">A \in \mathbb{F}^{n\times p}</span>，<span class="tex-math">B \in \mathbb{F}^{m\times p}</span>．矩阵方程 <span class="tex-math">XA = B</span> 有唯一解 <span class="tex-math">X \in \mathbb{F}^{m\times n}</span> 的充分必要条件是 <span class="blank"></span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\operatorname{rank}\begin{pmatrix} A \\ B \end{pmatrix} = \operatorname{rank}(A) = n</span>．</p>
</dd>
</dl>
</div>

## 二、解答题（第 6–7 题各 12 分，第 8–9 题各 13 分，共 50 分）

<div class="exam-body" v-pre>
<p>需给出详细解答过程．</p>
<dl class="exam-list">
<dt><span>6.</span></dt>
<dd>
<p>求解 <span class="tex-math">\mathbb{C}</span> 上的线性方程组 <span class="tex-math tex-display">\begin{cases}
x_1 + x_2 + x_3 = a^2 \\
x_1 + ax_2 + x_3 = a \\
x_1 + x_2 + a^2 x_3 = 1
\end{cases}</span> 其中 <span class="tex-math">a \in \mathbb{C}</span>．</p>
<p><strong>【解答】</strong> 方程组系数矩阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 &amp; 1 \\ 1 &amp; a &amp; 1 \\ 1 &amp; 1 &amp; a^2 \end{pmatrix}</span>，<span class="tex-math">\det(A) = (a-1)^2(a+1)</span>． （3 分）</p>
<p>当 <span class="tex-math">a \neq \pm 1</span> 时，<span class="tex-math">A</span> 可逆，方程组有唯一解 <span class="tex-math">x = (1 + a + a^2, -a, -1)</span>． （3 分）</p>
<p>当 <span class="tex-math">a = 1</span> 时，方程组化为 <span class="tex-math">x_1 + x_2 + x_3 = 1</span>，解得 <span class="tex-math">x = (1 - s - t, s, t)</span>． （3 分）</p>
<p>当 <span class="tex-math">a = -1</span> 时，方程组化为 <span class="tex-math">\begin{cases} x_1 + x_2 + x_3 = 1 \\ x_1 - x_2 + x_3 = -1 \end{cases}</span>，解得 <span class="tex-math">x = (-t, 1, t)</span>． （3 分）</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 阶整数方阵 <span class="tex-math tex-display">A = \begin{pmatrix}
0 &amp; 1 &amp; &amp; \\
-1 &amp; 0 &amp; \ddots &amp; \\
&amp; \ddots &amp; \ddots &amp; 1 \\
&amp; &amp; -1 &amp; 0
\end{pmatrix},</span> 其中空白处元素都是 <span class="tex-math">0</span>．证明：<span class="tex-math">A</span> 是可逆方阵当且仅当 <span class="tex-math">n</span> 是偶数，并求 <span class="tex-math">A^{-1}</span>．</p>
<p><strong>【解答】</strong> 根据 Laplace 展开定理， <span class="tex-math tex-display">\det(A) = \Delta_n = \Delta_{n-2} = \cdots = \begin{cases} 1, &amp; 2 \mid n; \\ 0, &amp; 2 \nmid n. \end{cases}</span> （4 分）</p>
<p><span class="tex-math">A^{-1} = (A_{ji}) = \bigl((-1)^{i+j} M_{ji}\bigr)</span>，其中 <span class="tex-math tex-display">M_{ji} = \begin{cases}
\Delta_{i-1}\Delta_{n-j}, &amp; i \leqslant j; \\
(-1)^{i-j}\Delta_{j-1}\Delta_{n-i}, &amp; i \geqslant j.
\end{cases}</span> （4 分）</p>
<p>从而 <span class="tex-math tex-display">A_{ji} = \begin{cases}
-1, &amp; i \text{ 是奇数，} j \text{ 是偶数，} i &lt; j; \\
1, &amp; i \text{ 是偶数，} j \text{ 是奇数，} i &gt; j; \\
0, &amp; \text{其它.}
\end{cases}</span> （4 分）</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>证明：对任意方阵 <span class="tex-math">A</span>，存在单位下三角方阵 <span class="tex-math">L</span> 和置换方阵 <span class="tex-math">P</span>，使得 <span class="tex-math">LPA</span> 是上三角．</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">A</span> 的阶数 <span class="tex-math">n</span> 归纳．当 <span class="tex-math">n = 1</span> 时，结论显然成立．当 <span class="tex-math">n \geqslant 2</span> 时，存在单位下三角方阵 <span class="tex-math">L_1 = \begin{pmatrix} 1 &amp; \mathbf{0} \\ \ast &amp; I_{n-1} \end{pmatrix}</span> 和置换方阵 <span class="tex-math">P_1</span>，使得 <span class="tex-math">L_1 P_1 A = \begin{pmatrix} \ast &amp; \ast \\ \mathbf{0} &amp; B \end{pmatrix}</span>． （5 分）</p>
<p>根据归纳假设，存在单位下三角方阵 <span class="tex-math">L_2</span> 和置换方阵 <span class="tex-math">P_2</span> 使得 <span class="tex-math">L_2 P_2 B</span> 是上三角．记 <span class="tex-math">\widetilde{L}_2 = \operatorname{diag}(1, L_2)</span>，<span class="tex-math">\widetilde{P}_2 = \operatorname{diag}(1, P_2)</span>，<span class="tex-math">U = \widetilde{L}_2 \widetilde{P}_2 L_1 P_1 A</span> 是上三角． （3 分）</p>
<p>注意到 <span class="tex-math">\widetilde{L}_1 = \widetilde{P}_2 L_1 \widetilde{P}_2^{-1}</span> 也是单位下三角．因此，<span class="tex-math">U = LPA</span>，其中 <span class="tex-math">L = \widetilde{L}_2 \widetilde{L}_1</span> 是单位下三角方阵，<span class="tex-math">P = \widetilde{P}_2 P_1</span> 是置换方阵． （5 分）</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>证明：任意对称实数方阵 <span class="tex-math">A</span> 有 <span class="tex-math">r = \operatorname{rank}(A)</span> 阶可逆主子矩阵．</p>
<p><strong>【解答】</strong> <span class="tex-math">A = P\begin{pmatrix} I_r &amp; O \\ O &amp; O \end{pmatrix}Q = P\begin{pmatrix} B &amp; C \\ O &amp; O \end{pmatrix}P^T</span>，其中 <span class="tex-math">P, Q</span> 是可逆方阵． （4 分）</p>
<p><span class="tex-math">A^T = A \Rightarrow C = O \Rightarrow \det(B) \neq 0</span>． （3 分）</p>
<p>设 <span class="tex-math">P_1 = P\begin{pmatrix} I_r \\ O \end{pmatrix}</span>，则 <span class="tex-math">\operatorname{rank}(P_1) = r</span>，存在子矩阵 <span class="tex-math">P_2 = P_1\bigl[\begin{smallmatrix} i_1 &amp; \cdots &amp; i_r \\ 1 &amp; \cdots &amp; r \end{smallmatrix}\bigr]</span> 可逆． （3 分）</p>
<p>故 <span class="tex-math">A = P_1 B P_1^T</span>，主子矩阵 <span class="tex-math">A\bigl[\begin{smallmatrix} i_1 &amp; \cdots &amp; i_r \\ i_1 &amp; \cdots &amp; i_r \end{smallmatrix}\bigr] = P_2 B P_2^T</span> 可逆． （3 分）</p>
</dd>
</dl>
</div>
