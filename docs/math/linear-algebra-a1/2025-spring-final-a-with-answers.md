---
title: "2025 年春季学期线性代数 A1 期末试卷（A 卷）及参考解答"
---

# 2025 年春季学期线性代数 A1 期末试卷（A 卷）及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a1/2025-spring-final-a) / [答案](/math/linear-algebra-a1/2025-spring-final-a-answers) / **试题+答案** · [下载 PDF（78 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a1/pdf/2025-spring-final-a-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a1/latex/2025-spring-final-a/2025-spring-final-a.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1a.</span></dt>
<dd>
<p>（15 分）设正整数 <span class="tex-math">n = 2m</span>．设 <span class="tex-math">F</span> 是域．令 <span class="tex-math tex-display">V = \left\{ \begin{pmatrix} \lambda I_m &amp; N \\ \mathbf{0} &amp; \lambda I_m \end{pmatrix} : \lambda \in F,\ N \in F^{m \times m} \right\}.</span> 证明 <span class="tex-math">V</span> 是 <span class="tex-math">F^{n \times n}</span> 的子空间，且对于 <span class="tex-math">A, B \in V</span> 均有 <span class="tex-math">AB = BA</span>，并求 <span class="tex-math">\dim_F V</span>．</p>
<p><strong>【解答】</strong> 说明 <span class="tex-math">V</span> 对加法和数乘封闭，从而是 <span class="tex-math">F^{n \times n}</span> 的子空间（5 分）；验证对于 <span class="tex-math">A, B \in V</span> 均有 <span class="tex-math">AB = BA</span>（5 分）；求出 <span class="tex-math">\dim_F V = m^2 + 1</span>（5 分）．均需要说明理由．</p>
</dd>
<dt><span>1b.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">A = J_{2025}(0)</span> 是 Jordan 块．求 <span class="tex-math">A^{1000}</span> 的 Jordan 标准形．</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">B = A^{1000}</span>，则 <span class="tex-math">I, B, B^2, B^3, B^4</span> 的秩依次为 <span class="tex-math">2025, 1025, 25, 0, 0</span>．（5 分）</p>
<p>从而 <span class="tex-math">B</span> 的 Joran（原文如此）标准形由 <span class="tex-math">975</span> 个 <span class="tex-math">J_2(0)</span> 和 <span class="tex-math">25</span> 个 <span class="tex-math">J_3(0)</span> 构成．（10 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15 分）已知 <span class="tex-math">\mathbb{R}^5</span> 中向量 <span class="tex-math">\mathbf{a}_1 = (1, 1, 1, 1, 1)^T</span> 及 <span class="tex-math">\mathbf{a}_2 = (1, 2, 3, 4, 5)^T</span>．试给出一个齐次线性方程组，使得 <span class="tex-math">\mathbf{a}_1</span> 与 <span class="tex-math">\mathbf{a}_2</span> 为该方程组的基础解系．</p>
<p><strong>【解答】</strong> 这相当于求线性方程组 <span class="tex-math">\mathbf{a}_1 \mathbf{x} = 0,\ \mathbf{a}_2 \mathbf{x} = 0</span> 的基础解系．知道要求解这个线性方程组得 5 分，求解这个线性方程组，并将结果按题意回答得 10 分．</p>
</dd>
<dt><span>3a.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">V = \mathbb{R}^{2 \times 2}</span>，定义线性变换 <span class="tex-math">\mathscr{A} : V \to V,\ A \mapsto A - A^T</span>．</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求像空间 <span class="tex-math">\operatorname{Im} \mathscr{A}</span> 和核空间 <span class="tex-math">\ker \mathscr{A}</span> 的基．</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>求 <span class="tex-math">\mathscr{A}</span> 的特征值与特征向量．</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）和（2）各 10 分．</p>
</dd>
<dt><span>3b.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">A \in \mathbb{R}^{n \times n}</span>．求证：若 <span class="tex-math">B = \frac{1}{2}(A + A^T)</span> 是正定的，则 <span class="tex-math">\det(A) \geqslant \det(B)</span>，等号成立当且仅当 <span class="tex-math">A = B</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">A = B + C</span>，其中 <span class="tex-math">C = \frac{1}{2}(A - A^T)</span> 是反对称的．由于 <span class="tex-math">B</span> 是正定的，存在复方阵 <span class="tex-math">P</span> 使得 <span class="tex-math">B = PP^H</span>，<span class="tex-math">C = P \operatorname{diag}(\lambda_1, \cdots, \lambda_n) P^H</span>．（10 分）</p>
<p>注意到 <span class="tex-math">C^H = -C</span>，得 <span class="tex-math">\lambda_1, \cdots, \lambda_n</span> 的实部都是 <span class="tex-math">0</span>．又由于 <span class="tex-math">\pm \lambda_i</span> 是成对出现的，故 <span class="tex-math tex-display">\det(A) = \det(B) \prod_{i=1}^{n} (1 + \lambda_i) \geq \det(B). \tag*{（5 分）}</span> 等号成立 <span class="tex-math">\Leftrightarrow \lambda_1 = \cdots = \lambda_n = 0</span>，即 <span class="tex-math">A = B</span>．（5 分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（20 分）对于正整数 <span class="tex-math">n \geq 2</span>，考虑 <span class="tex-math">n</span> 阶实方阵 <span class="tex-math">J_n</span> 和 <span class="tex-math">n \times n</span> 块方阵 <span class="tex-math">M_n</span>： <span class="tex-math tex-display">J_n = \begin{pmatrix}
2 &amp; 1 &amp; \cdots &amp; 1 \\
1 &amp; 2 &amp; \ddots &amp; 1 \\
\vdots &amp; \ddots &amp; \ddots &amp; \vdots \\
1 &amp; 1 &amp; \cdots &amp; 2
\end{pmatrix},
\qquad
M_n = \begin{pmatrix}
J_n &amp; I_n &amp; \cdots &amp; I_n \\
I_n &amp; J_n &amp; \ddots &amp; I_n \\
\vdots &amp; \ddots &amp; \ddots &amp; \ddots \\
I_n &amp; I_n &amp; \cdots &amp; J_n
\end{pmatrix}.</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求 <span class="tex-math">J_n</span> 的最小多项式．</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>证明：对于整数 <span class="tex-math">k \geqslant 0</span>，<span class="tex-math">M_n^k</span> 形如 <span class="tex-math tex-display">\begin{pmatrix}
A_k &amp; B_k &amp; \cdots &amp; B_k \\
B_k &amp; A_k &amp; \ddots &amp; B_k \\
\vdots &amp; \ddots &amp; \ddots &amp; \ddots \\
B_k &amp; B_k &amp; \cdots &amp; A_k
\end{pmatrix},</span> 其中 <span class="tex-math">A_k</span> 和 <span class="tex-math">B_k</span> 均形如 <span class="tex-math">\lambda J_n + \mu I_n</span>，<span class="tex-math">\lambda, \mu</span> 是整数．</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>求 <span class="tex-math">M_n</span> 的最小多项式．</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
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
<p>（10 分）设线性变换 <span class="tex-math">\mathscr{A} : V \to V</span> 在 <span class="tex-math">V</span> 的一组基 <span class="tex-math">\{\alpha_1, \cdots, \alpha_n\}</span> 下的矩阵是 <span class="tex-math">A</span>．设 <span class="tex-math">\mathscr{B}</span> 是对偶空间 <span class="tex-math">V^*</span> 上的线性变换 <span class="tex-math">f \mapsto f \circ \mathscr{A}</span>．求 <span class="tex-math">\mathscr{B}</span> 在对偶基 <span class="tex-math">\{\alpha_1^*, \cdots, \alpha_n^*\}</span> 下的矩阵．</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">\mathscr{A}(\alpha_j) = a_{1j} \alpha_1 + \cdots + a_{nj} \alpha_n</span>，故 <span class="tex-math tex-display">\mathscr{B}(\alpha_i^*)(\alpha_j) = \alpha_i^*(\mathscr{A}\alpha_j) = a_{ij}. \tag*{（3 分）}</span> 这说明 <span class="tex-math tex-display">\mathscr{B}(\alpha_i^*) = a_{i1} \alpha_1^* + a_{i2} \alpha_2^* + \cdots + a_{in} \alpha_n^*. \tag*{（3 分）}</span> 从而 <span class="tex-math tex-display">\mathscr{B}(\alpha_1^*, \cdots, \alpha_n^*) = (\alpha_1^*, \cdots, \alpha_n^*) A^T,</span> 即 <span class="tex-math">\mathscr{B}</span> 在对偶基 <span class="tex-math">\{\alpha_1^*, \cdots, \alpha_n^*\}</span> 下的矩阵是 <span class="tex-math">A^T</span>．（4 分）</p>
</dd>
<dt><span>5b.</span></dt>
<dd>
<p>（10 分）求平面直角坐标系中的椭圆 <span class="tex-math">(x + y)^2 + (2x + y)^2 = 1</span> 的半长轴和半短轴长．</p>
<p><strong>【解答】</strong> 椭圆方程 <span class="tex-math">\begin{pmatrix} x &amp; y \end{pmatrix} \begin{pmatrix} 5 &amp; 3 \\ 3 &amp; 2 \end{pmatrix} \begin{pmatrix} x \\ y \end{pmatrix} = 1</span>（3 分），矩阵特征值 <span class="tex-math">\lambda = \frac{7 \pm 3\sqrt{5}}{2}</span>（3 分），半轴长 <span class="tex-math">= \frac{1}{\sqrt{\lambda}} = \frac{3 \pm \sqrt{5}}{2}</span>（4 分）．</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">A \in F^{n \times n}</span>，<span class="tex-math">1 \leqslant \operatorname{rank}(A) = r &lt; n</span>．证明：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p><span class="tex-math">A</span> 可在 <span class="tex-math">F</span> 上相似成 <span class="tex-math">\begin{pmatrix} B &amp; C \\ \mathbf{0} &amp; \mathbf{0} \end{pmatrix}</span> 形式，其中 <span class="tex-math">B \in F^{r \times r}</span>．</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>对于 <span class="tex-math">A</span> 与（1）给出的 <span class="tex-math">B</span>，它们的最小多项式满足关系式 <span class="tex-math">d_A(x) = x d_B(x)</span>．</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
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
