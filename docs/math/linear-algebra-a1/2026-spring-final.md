---
title: "2026 年春季学期线性代数 A1 期末试卷"
---

# 2026 年春季学期线性代数 A1 期末试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-a1/2026-spring-final-answers) / [试题+答案](/math/linear-algebra-a1/2026-spring-final-with-answers) · [下载 PDF（51 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a1/pdf/2026-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a1/latex/2026-spring-final/2026-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math tex-display">A = \begin{pmatrix}
1 &amp; 0 &amp; 0 &amp; 0 \\
1 &amp; 2 &amp; -1 &amp; -1 \\
1 &amp; -1 &amp; 2 &amp; -1 \\
1 &amp; -1 &amp; -1 &amp; 2
\end{pmatrix}.</span> 试求（三小题选做两小题即可）：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">A</span> 的列向量空间的一组基，以及向量 <span class="tex-math">(1, 0, 0, 3)^T</span> 在此基下的坐标；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">A</span> 的所有特征值和对应的特征向量；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">A^{2026}</span>．</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">A, B \in \mathbb{R}^{m\times n}</span>．证明下列四条件等价（证明任意三条件等价即得满分）：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>线性方程组 <span class="tex-math">A\mathbf{x} = \mathbf{0}</span> 与 <span class="tex-math">B\mathbf{x} = \mathbf{0}</span> 同解．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\operatorname{rank}(A) = \operatorname{rank}(B) = \operatorname{rank}\begin{pmatrix} A \\ B \end{pmatrix}</span>．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>行向量空间 <span class="tex-math">R(A) = R(B) = R\begin{pmatrix} A \\ B \end{pmatrix}</span>．</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>存在可逆阵 <span class="tex-math">P</span> 使得 <span class="tex-math">B = PA</span>．</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">V = \mathbb{R}^{2\times 2}</span>，矩阵 <span class="tex-math">A</span> 是 <span class="tex-math">V</span> 中的幂零阵，且 <span class="tex-math">A</span> 非零．设 <span class="tex-math">\mathscr{B}</span> 是 <span class="tex-math">V</span> 上的线性变换 <span class="tex-math">X \mapsto AX + XA</span>，设矩阵 <span class="tex-math">B = A \otimes I_2 + I_2 \otimes A</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">A</span> 的最小多项式．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathscr{B}</span> 或者 <span class="tex-math">B</span> 的最小多项式（二者求一个即可）．</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15 分）在直角坐标空间中，映射 <span class="tex-math">(x, y, z) \mapsto (x + y, y + z, z + x)</span> 把圆 <span class="tex-math">C : x^2 + y^2 = z = 1</span> 映成椭圆 <span class="tex-math">E</span>．求 <span class="tex-math">E</span> 所在平面的方程，并求 <span class="tex-math">E</span> 的半轴长、面积和对称轴方向．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15 分）下面两题选做一题，多做不另外给分：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>设实二次型 <span class="tex-math">Q(x_1, \cdots, x_{2026}) = \sum_{k=1}^{2024} x_k x_{k+2}</span>．求 <span class="tex-math">Q</span> 的正、负惯性指数．</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>设 <span class="tex-math">f_1</span> 和 <span class="tex-math">f_2</span> 是线性空间 <span class="tex-math">V</span> 上的线性函数．证明：若 <span class="tex-math">f_1(x) f_2(x) = 0</span> 对所有 <span class="tex-math">x \in V</span> 成立，则 <span class="tex-math">f_1</span> 和 <span class="tex-math">f_2</span> 二者必有一个是零函数．</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">A, B \in \mathbb{F}^{n\times n}</span>．证明：<span class="tex-math">\operatorname{rank}\begin{pmatrix} A &amp; B \end{pmatrix} = \operatorname{rank}(A) + \operatorname{rank}(B)</span> 当且仅当存在 <span class="tex-math">P \in \mathbb{F}^{n\times n}</span> 使得 <span class="tex-math">P^2 = P</span>，<span class="tex-math">PA = O</span> 且 <span class="tex-math">PB = B</span>．</p>
</dd>
</dl>
</div>
