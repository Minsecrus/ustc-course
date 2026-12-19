---
title: "2025 年春季学期线性代数 A1 期末试卷（A 卷）参考解答"
---

# 2025 年春季学期线性代数 A1 期末试卷（A 卷）参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a1/2025-spring-final-a) / **答案** / [试题+答案](/math/linear-algebra-a1/2025-spring-final-a-with-answers) · [下载 PDF（67 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a1/pdf/2025-spring-final-a-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a1/latex/2025-spring-final-a/2025-spring-final-a.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1a.</span></dt>
<dd>
<p>说明 <span class="tex-math">V</span> 对加法和数乘封闭，从而是 <span class="tex-math">F^{n \times n}</span> 的子空间（5 分）；验证对于 <span class="tex-math">A, B \in V</span> 均有 <span class="tex-math">AB = BA</span>（5 分）；求出 <span class="tex-math">\dim_F V = m^2 + 1</span>（5 分）．均需要说明理由．</p>
</dd>
<dt><span>1b.</span></dt>
<dd>
<p>设 <span class="tex-math">B = A^{1000}</span>，则 <span class="tex-math">I, B, B^2, B^3, B^4</span> 的秩依次为 <span class="tex-math">2025, 1025, 25, 0, 0</span>．（5 分）</p>
<p>从而 <span class="tex-math">B</span> 的 Joran（原文如此）标准形由 <span class="tex-math">975</span> 个 <span class="tex-math">J_2(0)</span> 和 <span class="tex-math">25</span> 个 <span class="tex-math">J_3(0)</span> 构成．（10 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>这相当于求线性方程组 <span class="tex-math">\mathbf{a}_1 \mathbf{x} = 0,\ \mathbf{a}_2 \mathbf{x} = 0</span> 的基础解系．知道要求解这个线性方程组得 5 分，求解这个线性方程组，并将结果按题意回答得 10 分．</p>
</dd>
<dt><span>3a.</span></dt>
<dd>
<p>（1）和（2）各 10 分．</p>
</dd>
<dt><span>3b.</span></dt>
<dd>
<p><span class="tex-math">A = B + C</span>，其中 <span class="tex-math">C = \frac{1}{2}(A - A^T)</span> 是反对称的．由于 <span class="tex-math">B</span> 是正定的，存在复方阵 <span class="tex-math">P</span> 使得 <span class="tex-math">B = PP^H</span>，<span class="tex-math">C = P \operatorname{diag}(\lambda_1, \cdots, \lambda_n) P^H</span>．（10 分）</p>
<p>注意到 <span class="tex-math">C^H = -C</span>，得 <span class="tex-math">\lambda_1, \cdots, \lambda_n</span> 的实部都是 <span class="tex-math">0</span>．又由于 <span class="tex-math">\pm \lambda_i</span> 是成对出现的，故 <span class="tex-math tex-display">\det(A) = \det(B) \prod_{i=1}^{n} (1 + \lambda_i) \geq \det(B). \tag*{（5 分）}</span> 等号成立 <span class="tex-math">\Leftrightarrow \lambda_1 = \cdots = \lambda_n = 0</span>，即 <span class="tex-math">A = B</span>．（5 分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>由于 <span class="tex-math">(J - I)^2 = n(J - I)</span>，且 <span class="tex-math">J - I \neq 0,\ J - I - nI \neq 0</span>，得 <span class="tex-math">d_J(x) = x^2 - (n + 2)x + (n + 1) = (x - 1)(x - 1 - n)</span>．（5 分）</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>数学归纳法．（5 分）</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>可知 <span class="tex-math">(A_0, B_0) = (I, 0)</span>，<span class="tex-math">(A_1, B_1) = (J, I)</span>，<span class="tex-math">(A_2, B_2) = ((n + 2)J - 2I,\ 2J + (n - 2)I)</span>，<span class="tex-math">(A_3, B_3) = ((n^2 + 6n)J - 6nI,\ 6nJ + (n^2 - 6n)I)</span>．由此可得 <span class="tex-math">M_n^3 - 3n M_n^2 + 2n^2 M_n = 0</span>，再看 <span class="tex-math">x^3 - 3nx^2 + 2n^2 x</span> 的真因子都不是 <span class="tex-math">M_n</span> 的化零多项式，于是 <span class="tex-math">d_{M_n}(x) = x^3 - 3nx^2 + 2n^2 x = x(x - n)(x - 2n)</span>．（10 分）</p>
<p><strong>另解：</strong> <span class="tex-math">M_n = I_n \otimes J_n + (J_n - 2I_n) \otimes I_n</span> 可相似于对角阵 <span class="tex-math tex-display">I_n \otimes \operatorname{diag}(n + 1, 1, \cdots, 1) + \operatorname{diag}(n - 1, -1, \cdots, -1) \otimes I_n.</span> <span class="tex-math">M_n</span> 的所有不同特征值为 <span class="tex-math">2n, n, 0</span>．故最小多项式为 <span class="tex-math">(x - 2n)(x - n)x</span>．</p>
</dd>
</dl>
</dd>
<dt><span>5a.</span></dt>
<dd>
<p>由于 <span class="tex-math">\mathscr{A}(\alpha_j) = a_{1j} \alpha_1 + \cdots + a_{nj} \alpha_n</span>，故 <span class="tex-math tex-display">\mathscr{B}(\alpha_i^*)(\alpha_j) = \alpha_i^*(\mathscr{A}\alpha_j) = a_{ij}. \tag*{（3 分）}</span> 这说明 <span class="tex-math tex-display">\mathscr{B}(\alpha_i^*) = a_{i1} \alpha_1^* + a_{i2} \alpha_2^* + \cdots + a_{in} \alpha_n^*. \tag*{（3 分）}</span> 从而 <span class="tex-math tex-display">\mathscr{B}(\alpha_1^*, \cdots, \alpha_n^*) = (\alpha_1^*, \cdots, \alpha_n^*) A^T,</span> 即 <span class="tex-math">\mathscr{B}</span> 在对偶基 <span class="tex-math">\{\alpha_1^*, \cdots, \alpha_n^*\}</span> 下的矩阵是 <span class="tex-math">A^T</span>．（4 分）</p>
</dd>
<dt><span>5b.</span></dt>
<dd>
<p>椭圆方程 <span class="tex-math">\begin{pmatrix} x &amp; y \end{pmatrix} \begin{pmatrix} 5 &amp; 3 \\ 3 &amp; 2 \end{pmatrix} \begin{pmatrix} x \\ y \end{pmatrix} = 1</span>（3 分），矩阵特征值 <span class="tex-math">\lambda = \frac{7 \pm 3\sqrt{5}}{2}</span>（3 分），半轴长 <span class="tex-math">= \frac{1}{\sqrt{\lambda}} = \frac{3 \pm \sqrt{5}}{2}</span>（4 分）．</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>根据相抵标准形，存在 <span class="tex-math">F</span> 上的可逆方阵 <span class="tex-math">P, Q</span>，使得 <span class="tex-math tex-display">A = P \begin{pmatrix} I_r &amp; O \\ O &amp; O \end{pmatrix} Q = P \begin{pmatrix} B &amp; C \\ O &amp; O \end{pmatrix} P^{-1}. \tag*{（8 分）}</span></p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>记 <span class="tex-math">M = \begin{pmatrix} B &amp; C \\ O &amp; O \end{pmatrix}</span>，<span class="tex-math">d_B(x) = \sum_{i=0}^{k} b_i x^i</span>．一方面，由 <span class="tex-math">O = d_A(M) = \begin{pmatrix} d_A(B) &amp; * \\ O &amp; O \end{pmatrix}</span>，得 <span class="tex-math">d_A(x)</span> 是 <span class="tex-math">B</span> 的化零多项式．故 <span class="tex-math">d_B(x) \mid d_A(x)</span>．（3 分）</p>
<p>另一方面，由 <span class="tex-math">\sum_{i=0}^{k} b_i M^{i+1} = \sum_{i=0}^{k} b_i \begin{pmatrix} B^{i+1} &amp; B^i C \\ O &amp; O \end{pmatrix} = O</span>，得 <span class="tex-math">x d_B(x)</span> 是 <span class="tex-math">M</span> 的化零多项式．故 <span class="tex-math">d_A(x) \mid x d_B(x)</span>．（3 分）</p>
<p>当 <span class="tex-math">\det(B) \neq 0</span> 时，<span class="tex-math">x \nmid d_B(x)</span>．由 <span class="tex-math">r &lt; n</span>，得 <span class="tex-math">x \mid d_A(x)</span>．故 <span class="tex-math">d_A(x) = x d_B(x)</span>．（3 分）</p>
<p>当 <span class="tex-math">\det(B) = 0</span> 时，<span class="tex-math">b_0 = 0</span>，<span class="tex-math">d_B(M) = \sum_{i=1}^{k} b_i \begin{pmatrix} B^i &amp; B^{i-1} C \\ O &amp; O \end{pmatrix}</span>．注意到 <span class="tex-math">\begin{pmatrix} B &amp; C \end{pmatrix}</span> 是行满秩的．若 <span class="tex-math">d_B(M) = O</span>，则 <span class="tex-math">\sum_{i=1}^{k} b_i B^{i-1} = O</span>，与 <span class="tex-math">d_B(x) = \sum_{i=1}^{k} b_i x^i</span> 矛盾．故 <span class="tex-math">d_A(x) \neq d_B(x)</span>，只可能 <span class="tex-math">d_A(x) = x d_B(x)</span>．（3 分）</p>
</dd>
</dl>
</dd>
</dl>
</div>
