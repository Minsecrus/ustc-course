---
title: "2023 年秋季学期线性代数 A2 期中试卷（一）及参考解答"
---

# 2023 年秋季学期线性代数 A2 期中试卷（一）及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a2/2023-fall-midterm-1) / [答案](/math/linear-algebra-a2/2023-fall-midterm-1-answers) / **试题+答案** · [下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a2/pdf/2023-fall-midterm-1-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a2/latex/2023-fall-midterm-1/2023-fall-midterm-1.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>说明：</strong>需给出详细解答过程。结果需化简。禁止使用课本习题或其他参考书中的结论。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设实二次型 <span class="tex-math">Q(x) = \displaystyle\sum_{1 \leqslant i &lt; j \leqslant 4} (x_i + x_j)^2</span>，其中 <span class="tex-math">x = (x_1, x_2, x_3, x_4)^T</span>。（20分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求对称实方阵 <span class="tex-math">S</span> 使得 <span class="tex-math">Q(x) = x^T S x</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\dfrac{Q(x)}{x^T x}</span> 的取值范围。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求所有实数 <span class="tex-math">\lambda</span>，使得 <span class="tex-math">Q(x) \geqslant \lambda x_1^2</span>，<span class="tex-math">\forall x</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">S = \begin{pmatrix} 3 &amp; 1 &amp; 1 &amp; 1 \\ 1 &amp; 3 &amp; 1 &amp; 1 \\ 1 &amp; 1 &amp; 3 &amp; 1 \\ 1 &amp; 1 &amp; 1 &amp; 3 \end{pmatrix}</span>。（5分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">S</span> 的特征值 <span class="tex-math">2, 2, 2, 6</span>。<span class="tex-math">\dfrac{x^T S x}{x^T x}</span> 的取值范围 <span class="tex-math">[2, 6]</span>。（5分）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">Q(x) \geqslant \lambda x_1^2 \Leftrightarrow S - \lambda E_{11}</span> 半正定 <span class="tex-math">\Leftrightarrow \det(S - \lambda E_{11}) \geqslant 0 \Leftrightarrow \lambda \leqslant \dfrac{12}{5}</span>。（10分）</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">V = \{Q_A(x) = x^T A x \mid A \in \mathbb{R}^{2 \times 2}\}</span>，其中 <span class="tex-math">x = (x_1, x_2)^T</span>。（15分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证：<span class="tex-math">V</span> 在函数的加法、数乘运算下构成实线性空间。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\rho : \mathbb{R}^{2 \times 2} \to V</span>，<span class="tex-math">A \mapsto Q_A(x)</span>。证明或否定 <span class="tex-math">\rho</span> 是同构映射。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">V</span> 的一个基，并给出任意 <span class="tex-math">Q_A(x)</span> 在此基下的坐标。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>验证运算封闭 + 八条性质。（5分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\rho</span> 不是单射，故不是同构映射。（5分）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">Q_A</span> 在基 <span class="tex-math">Q_1 = x_1^2</span>，<span class="tex-math">Q_2 = x_1 x_2</span>，<span class="tex-math">Q_3 = x_2^2</span> 下坐标 <span class="tex-math">(a_{11}, a_{12} + a_{21}, a_{22})</span>。（5分）</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设实线性空间 <span class="tex-math">V = \{f \in \mathbb{R}[x] \mid \deg(f) \leqslant 2\}</span>，取定实数 <span class="tex-math">a_1 &lt; a_2 &lt; a_3</span>，记 <span class="tex-math">f_1 = (x - a_2)(x - a_3)</span>，<span class="tex-math">f_2 = (x - a_1)(x - a_3)</span>，<span class="tex-math">f_3 = (x - a_1)(x - a_2)</span>，<span class="tex-math">g_1 = 1</span>，<span class="tex-math">g_2 = x - a_1</span>，<span class="tex-math">g_3 = (x - a_1)(x - a_2)</span>。（20分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证：<span class="tex-math">\{f_1, f_2, f_3\}</span> 和 <span class="tex-math">\{g_1, g_2, g_3\}</span> 都是 <span class="tex-math">V</span> 的基。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求从 <span class="tex-math">\{f_1, f_2, f_3\}</span> 到 <span class="tex-math">\{g_1, g_2, g_3\}</span> 的过渡矩阵。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\dim V = 3</span>。设 <span class="tex-math">\lambda_1, \lambda_2, \lambda_3 \in \mathbb{R}</span> 使得 <span class="tex-math">\lambda_1 f_1(x) + \lambda_2 f_2(x) + \lambda_3 f_3(x) = 0</span>。取 <span class="tex-math">x = a_1, a_2, a_3</span>，解得 <span class="tex-math">\lambda_1 = \lambda_2 = \lambda_3 = 0</span>。故 <span class="tex-math">f_1, f_2, f_3</span> 线性无关。</p>
<p><span class="tex-math">(g_1\ g_2\ g_3) = (1\ x\ x^2)A</span>，<span class="tex-math">A</span> 是单位上三角方阵，得 <span class="tex-math">g_1, g_2, g_3</span> 线性无关。（10分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">(g_1(x)\ g_2(x)\ g_3(x)) = (f_1(x)\ f_2(x)\ f_3(x))P</span>。取 <span class="tex-math">x = a_1, a_2, a_3</span>，得 <span class="tex-math tex-display">\begin{pmatrix}
1 &amp; &amp; \\
1 &amp; a_2 - a_1 &amp; \\
1 &amp; a_3 - a_1 &amp; (a_3 - a_1)(a_3 - a_2)
\end{pmatrix}
=
\begin{pmatrix}
d_1 &amp; &amp; \\
&amp; d_2 &amp; \\
&amp; &amp; d_3
\end{pmatrix} P</span> 其中 <span class="tex-math">d_i = \prod_{j \neq i} (a_i - a_j)</span>。由此可得过渡矩阵 <span class="tex-math">P</span>。（10分）</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设实线性空间 <span class="tex-math">V</span> 由所有 <span class="tex-math">\mathbb{R}\to \mathbb{R}</span> 连续函数构成。<span class="tex-math">V</span> 的子空间 <span class="tex-math tex-display">V_1 = \left\{ \sum_{k=0}^{2} a_k \sin^k x \;\middle|\; a_0, a_1, a_2 \in \mathbb{R}\right\}, \quad
V_2 = \left\{ \sum_{k=0}^{2} a_k \cos^k x \;\middle|\; a_0, a_1, a_2 \in \mathbb{R}\right\}.</span> 分别求 <span class="tex-math">V_1 \cap V_2</span> 和 <span class="tex-math">V_1 + V_2</span> 的一个基。（15分）</p>
<p><strong>【解答】</strong> <span class="tex-math">V_1 = \operatorname{span}(1, \sin x, \cos 2x)</span>，<span class="tex-math">V_2 = \operatorname{span}(1, \cos x, \cos 2x)</span>。（5分）</p>
<p>设 <span class="tex-math">\lambda_1, \lambda_2, \lambda_3, \lambda_4 \in \mathbb{R}</span> 使得 <span class="tex-math">\lambda_1 + \lambda_2 \sin x + \lambda_3 \cos x + \lambda_4 \cos 2x = 0</span>。取 <span class="tex-math">x = 0, \pi, \pm\frac{\pi}{2}</span>，解得 <span class="tex-math">\lambda_1 = \lambda_2 = \lambda_3 = \lambda_4 = 0</span>。故 <span class="tex-math">1, \sin x, \cos x, \cos 2x</span> 线性无关。（5分）</p>
<p><span class="tex-math">V_1 \cap V_2</span> 有基 <span class="tex-math">\{1, \cos 2x\}</span>，<span class="tex-math">V_1 + V_2</span> 有基 <span class="tex-math">\{1, \sin x, \cos x, \cos 2x\}</span>。（5分）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设实线性空间 <span class="tex-math">V_0 = \{x \in \mathbb{R}^{n \times 1} \mid Ax = \mathbf{0}\}</span>，<span class="tex-math">V_1 = \{x \in \mathbb{R}^{n \times 1} \mid Ax = x\}</span>，其中 <span class="tex-math">A \in \mathbb{R}^{n \times n}</span> 满足 <span class="tex-math">A^2 = A</span>。求证：<span class="tex-math">\mathbb{R}^{n \times 1} = V_0 \oplus V_1</span>。（15分）</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\alpha \in V_0 \cap V_1</span>，则 <span class="tex-math">\alpha = A\alpha = \mathbf{0}</span>。（5分）</p>
<p>对于任意 <span class="tex-math">\alpha \in \mathbb{R}^{n \times 1}</span>，易验证 <span class="tex-math">\alpha - A\alpha \in V_0</span>，<span class="tex-math">A\alpha \in V_1</span>，故 <span class="tex-math">\alpha \in V_0 + V_1</span>。（5分）</p>
<p>综上，<span class="tex-math">\mathbb{R}^{n \times 1} = V_0 \oplus V_1</span>。（5分）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设实线性空间 <span class="tex-math">V = \{f \in \mathbb{R}[x] \mid f(1) = f(2) = 0\}</span>。分别求 <span class="tex-math">V</span> 和 <span class="tex-math">\mathbb{R}[x]/V</span> 的一个基。（15分）</p>
<p><strong>【解答】</strong> <span class="tex-math">V = \{(x - 1)(x - 2)q(x) \mid p \in \mathbb{R}[x]\}</span><span class="exam-errata">（勘误：条件中 <span class="tex-math">p</span> 应为 <span class="tex-math">q</span>）</span>。<span class="tex-math">V</span> 有基 <span class="tex-math">\{(x - 1)(x - 2)x^k \mid k \in \mathbb{N}\}</span>。（6分）</p>
<p>对于任意 <span class="tex-math">f \in \mathbb{R}[x]</span>，存在 <span class="tex-math">q, r \in \mathbb{R}[x]</span>，使得 <span class="tex-math">f(x) = (x - 1)(x - 2)q(x) + r(x)</span> 并且 <span class="tex-math">\deg r(x) \leqslant 1</span>。即 <span class="tex-math">[f] = [r] = r_0[1] + r_1[x]</span>。故 <span class="tex-math">\mathbb{R}[x]/V</span> 有基 <span class="tex-math">[1], [x]</span>。（9分）</p>
</dd>
</dl>
</div>
