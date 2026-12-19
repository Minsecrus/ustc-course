---
title: "2023 年秋季学期线性代数 A2 期中试卷（一）"
---

# 2023 年秋季学期线性代数 A2 期中试卷（一）

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-a2/2023-fall-midterm-1-answers) / [试题+答案](/math/linear-algebra-a2/2023-fall-midterm-1-with-answers) · [下载 PDF（49 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a2/pdf/2023-fall-midterm-1.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a2/latex/2023-fall-midterm-1/2023-fall-midterm-1.tex)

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
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设实线性空间 <span class="tex-math">V</span> 由所有 <span class="tex-math">\mathbb{R}\to \mathbb{R}</span> 连续函数构成。<span class="tex-math">V</span> 的子空间 <span class="tex-math tex-display">V_1 = \left\{ \sum_{k=0}^{2} a_k \sin^k x \;\middle|\; a_0, a_1, a_2 \in \mathbb{R}\right\}, \quad
V_2 = \left\{ \sum_{k=0}^{2} a_k \cos^k x \;\middle|\; a_0, a_1, a_2 \in \mathbb{R}\right\}.</span> 分别求 <span class="tex-math">V_1 \cap V_2</span> 和 <span class="tex-math">V_1 + V_2</span> 的一个基。（15分）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设实线性空间 <span class="tex-math">V_0 = \{x \in \mathbb{R}^{n \times 1} \mid Ax = \mathbf{0}\}</span>，<span class="tex-math">V_1 = \{x \in \mathbb{R}^{n \times 1} \mid Ax = x\}</span>，其中 <span class="tex-math">A \in \mathbb{R}^{n \times n}</span> 满足 <span class="tex-math">A^2 = A</span>。求证：<span class="tex-math">\mathbb{R}^{n \times 1} = V_0 \oplus V_1</span>。（15分）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设实线性空间 <span class="tex-math">V = \{f \in \mathbb{R}[x] \mid f(1) = f(2) = 0\}</span>。分别求 <span class="tex-math">V</span> 和 <span class="tex-math">\mathbb{R}[x]/V</span> 的一个基。（15分）</p>
</dd>
</dl>
</div>
