---
title: "2019 年春季学期线性代数 A1 期末试卷（A 卷）"
---

# 2019 年春季学期线性代数 A1 期末试卷（A 卷）

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-a1/2019-spring-final-a-answers) / [试题+答案](/math/linear-algebra-a1/2019-spring-final-a-with-answers) · [下载 PDF（47 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a1/pdf/2019-spring-final-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a1/latex/2019-spring-final-a/2019-spring-final-a.tex)

</div>

<div class="exam-body" v-pre>
<p>说明：从 5、6 两题中选做一题，从 7、8 两题中选做一题，多做不得分．</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求所有实方阵 <span class="tex-math">A</span> 使得 <span class="tex-math">A^{2019} = \begin{pmatrix} 0 &amp; 1 \\ -1 &amp; 0 \end{pmatrix}</span>．（10分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设实方阵 <span class="tex-math">A</span> 的特征多项式 <span class="tex-math">\varphi_A(x) = x^{2019} + x + 1</span>．求 <span class="tex-math">A^2</span> 的特征多项式．（10分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 阶实方阵 <span class="tex-math tex-display">A = \begin{pmatrix}
1 &amp; 2 &amp; 3 &amp; \cdots &amp; n \\
2 &amp; 2 &amp; 3 &amp; \cdots &amp; n \\
3 &amp; 3 &amp; 3 &amp; \cdots &amp; n \\
\vdots &amp; \vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
n &amp; n &amp; n &amp; \cdots &amp; n
\end{pmatrix}.</span> 求 <span class="tex-math">\det A</span> 和 <span class="tex-math">A^{-1}</span>．（15分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 阶实方阵 <span class="tex-math">A</span> 与 <span class="tex-math">A^{2019}</span> 相抵．证明：存在可逆实方阵 <span class="tex-math">P, Q</span> 使得 <span class="tex-math">A = P\begin{pmatrix} Q &amp; O \\ O &amp; O \end{pmatrix}P^{-1}</span>．（15分）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">n</span> 阶实方阵 <span class="tex-math">A</span> 的特征方阵 <span class="tex-math">xI - A</span> 与 <span class="tex-math">\operatorname{diag}\bigl((x^2+x)^3, (x^2-x)^4, I_{n-2}\bigr)</span> 模相抵．（20分）</p>
<p>（1）求 <span class="tex-math">A</span> 的 Jordan 标准形．（2）求 <span class="tex-math">\operatorname{rank}(I_n \otimes A - A \otimes I_n)</span>．</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbf{R}^{2\times 2}</span> 上的线性变换 <span class="tex-math">\mathscr{A}(X) = AX - XA</span>，其中 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 \\ 0 &amp; 1 \end{pmatrix}</span>．（20分）</p>
<p>（1）求 <span class="tex-math">\mathscr{A}</span> 的所有特征值及其特征向量．（2）求 <span class="tex-math">\mathscr{A}</span> 的最小多项式．</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设 <span class="tex-math">A, B</span> 都是 <span class="tex-math">n</span> 阶实方阵．（30分）</p>
<p>（1）证明：若 <span class="tex-math">A, B</span> 无公共特征值，则存在唯一的实方阵 <span class="tex-math">X</span> 使得 <span class="tex-math">AX - XB = I</span>．</p>
<p>（2）证明：<span class="tex-math">A</span> 与 <span class="tex-math">B</span> 正交相抵当且仅当 <span class="tex-math">A^T A</span> 与 <span class="tex-math">B^T B</span> 正交相抵．</p>
<p>（3）设 <span class="tex-math">P</span> 是正交方阵，求 <span class="tex-math">\|PA - B\|_F</span> 的最小值，其中 <span class="tex-math">\|X\|_F = \sqrt{\sum_{i,j} x_{ij}^2}</span>．</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha = 2^{\frac{1}{3}}</span>，<span class="tex-math">V = \{f(\alpha) \mid f \in \mathbf{Q}[x]\}</span>．（30分）</p>
<p>（1）证明：<span class="tex-math">V</span> 在实数运算下构成 <span class="tex-math">\mathbf{Q}</span> 上的线性空间，并且 <span class="tex-math">\{1, \alpha, \alpha^2\}</span> 是 <span class="tex-math">V</span> 的基．</p>
<p>（2）求 <span class="tex-math">\beta = 3\alpha^2 + 2\alpha + 1</span> 在 <span class="tex-math">V</span> 的基 <span class="tex-math">\{1, \alpha^2 + 1, \alpha^2 + 3\alpha + 3\}</span> 下的坐标．</p>
<p>（3）求 <span class="tex-math">V</span> 上线性变换 <span class="tex-math">\mathscr{A}(v) = (\alpha + 1)v</span> 的特征多项式．</p>
</dd>
</dl>
</div>
