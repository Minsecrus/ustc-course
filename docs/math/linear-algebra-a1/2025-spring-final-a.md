---
title: "2025 年春季学期线性代数 A1 期末试卷（A 卷）"
---

# 2025 年春季学期线性代数 A1 期末试卷（A 卷）

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-a1/2025-spring-final-a-answers) / [试题+答案](/math/linear-algebra-a1/2025-spring-final-a-with-answers) · [下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a1/pdf/2025-spring-final-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a1/latex/2025-spring-final-a/2025-spring-final-a.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1a.</span></dt>
<dd>
<p>（15 分）设正整数 <span class="tex-math">n = 2m</span>．设 <span class="tex-math">F</span> 是域．令 <span class="tex-math tex-display">V = \left\{ \begin{pmatrix} \lambda I_m &amp; N \\ \mathbf{0} &amp; \lambda I_m \end{pmatrix} : \lambda \in F,\ N \in F^{m \times m} \right\}.</span> 证明 <span class="tex-math">V</span> 是 <span class="tex-math">F^{n \times n}</span> 的子空间，且对于 <span class="tex-math">A, B \in V</span> 均有 <span class="tex-math">AB = BA</span>，并求 <span class="tex-math">\dim_F V</span>．</p>
</dd>
<dt><span>1b.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">A = J_{2025}(0)</span> 是 Jordan 块．求 <span class="tex-math">A^{1000}</span> 的 Jordan 标准形．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15 分）已知 <span class="tex-math">\mathbb{R}^5</span> 中向量 <span class="tex-math">\mathbf{a}_1 = (1, 1, 1, 1, 1)^T</span> 及 <span class="tex-math">\mathbf{a}_2 = (1, 2, 3, 4, 5)^T</span>．试给出一个齐次线性方程组，使得 <span class="tex-math">\mathbf{a}_1</span> 与 <span class="tex-math">\mathbf{a}_2</span> 为该方程组的基础解系．</p>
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
</dd>
<dt><span>3b.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">A \in \mathbb{R}^{n \times n}</span>．求证：若 <span class="tex-math">B = \frac{1}{2}(A + A^T)</span> 是正定的，则 <span class="tex-math">\det(A) \geqslant \det(B)</span>，等号成立当且仅当 <span class="tex-math">A = B</span>．</p>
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
</dd>
<dt><span>5a.</span></dt>
<dd>
<p>（10 分）设线性变换 <span class="tex-math">\mathscr{A} : V \to V</span> 在 <span class="tex-math">V</span> 的一组基 <span class="tex-math">\{\alpha_1, \cdots, \alpha_n\}</span> 下的矩阵是 <span class="tex-math">A</span>．设 <span class="tex-math">\mathscr{B}</span> 是对偶空间 <span class="tex-math">V^*</span> 上的线性变换 <span class="tex-math">f \mapsto f \circ \mathscr{A}</span>．求 <span class="tex-math">\mathscr{B}</span> 在对偶基 <span class="tex-math">\{\alpha_1^*, \cdots, \alpha_n^*\}</span> 下的矩阵．</p>
</dd>
<dt><span>5b.</span></dt>
<dd>
<p>（10 分）求平面直角坐标系中的椭圆 <span class="tex-math">(x + y)^2 + (2x + y)^2 = 1</span> 的半长轴和半短轴长．</p>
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
</dd>
</dl>
</div>
