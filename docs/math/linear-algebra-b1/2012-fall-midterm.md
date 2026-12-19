---
title: "2012 年秋季学期线性代数 B1 期中试卷"
---

# 2012 年秋季学期线性代数 B1 期中试卷

<div class="exam-links">

[下载 PDF（57 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2012-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2012-fall-midterm/2012-fall-midterm.tex)

</div>

## 1. 填空题（30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>已知向量 <span class="tex-math">a = (1, -1, 1)</span>，<span class="tex-math">b = (0, 3, 6)</span>，则 <span class="tex-math">a \cdot b = \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">A(1, 2, 3)</span>，<span class="tex-math">B(2, 1, 4)</span>，<span class="tex-math">C(1, 5, 9)</span>，<span class="tex-math">D(2, 2, 2)</span>，则 <span class="tex-math">\triangle ACD</span> 的面积为 <span class="tex-math">\underline{\hspace{2cm}}</span>，四面体 <span class="tex-math">ABCD</span> 的体积为 <span class="tex-math">\underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>两平面 <span class="tex-math">3x - 4y + 12z + 25 = 0</span> 和 <span class="tex-math">15x - 20y + 60z - 5 = 0</span> 之间的距离为 <span class="tex-math">\underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>以 <span class="tex-math">\begin{cases} x = 5z \\ y = 0 \end{cases}</span> 为母线，以 <span class="tex-math">Oz</span> 轴为旋转轴的旋转面方程为 <span class="tex-math">\underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>经过点 <span class="tex-math">(1, 2, 3)</span> 且垂直于平面 <span class="tex-math">x + 2y + 3z + 5 = 0</span> 和 <span class="tex-math">2x + y + 2z + 6 = 0</span> 的平面方程为 <span class="tex-math">\underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{vmatrix}
1 &amp; 1 &amp; 1 &amp; 1 \\
1 &amp; 1 &amp; -1 &amp; -1 \\
1 &amp; -1 &amp; 1 &amp; -1 \\
1 &amp; -1 &amp; -1 &amp; 1
\end{vmatrix} = \underline{\hspace{2cm}}.</span></p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>已知 <span class="tex-math">3</span> 阶实方阵 <span class="tex-math">A</span> 的伴随矩阵 <span class="tex-math">A^* = \begin{pmatrix} 0 &amp; 1 &amp; 1 \\ 0 &amp; -1 &amp; 0 \\ 4 &amp; 0 &amp; 0 \end{pmatrix}</span>，则 <span class="tex-math">A = \underline{\hspace{2cm}}</span>.</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p><span class="tex-math">c = \underline{\hspace{2cm}}</span> 时，直线 <span class="tex-math">x - c = \dfrac{y - 3}{2} = z - 2</span> 和 <span class="tex-math">x = 2y = 2z</span> 相交.</p>
</dd>
<dt><span>(9)</span></dt>
<dd>
<p>设 <span class="tex-math">A = (a_{ij})_{4 \times 4}</span>，若 <span class="tex-math">a_{21} = a_{22} = a_{23} = a_{24} &gt; 0</span>，且 <span class="tex-math">A^* = A^T</span>，则 <span class="tex-math">a_{21} = \underline{\hspace{2cm}}</span>.</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>2.</span></dt>
<dd>
<p>（10 分）若对可逆矩阵 <span class="tex-math">A</span> 作下列初等变换后得到（可逆）矩阵 <span class="tex-math">B</span>，那么相应地，<span class="tex-math">B^{-1}</span> 是由 <span class="tex-math">A^{-1}</span> 经怎样的变换得到的？并说明理由.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>互换 <span class="tex-math">A</span> 的第 <span class="tex-math">i</span> 列与第 <span class="tex-math">j</span> 列.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>用非零数 <span class="tex-math">\lambda</span> 乘 <span class="tex-math">A</span> 的第 <span class="tex-math">i</span> 列.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>将 <span class="tex-math">A</span> 的第 <span class="tex-math">i</span> 列 <span class="tex-math">\mu</span> 倍加到第 <span class="tex-math">j</span> 列上.</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（12 分）已知三张平面 <span class="tex-math">\Pi_1 : \lambda x + y + z + 1 = 0</span>，<span class="tex-math">\Pi_2 : x + \lambda y + z + 2 = 0</span>，<span class="tex-math">\Pi_3 : x + y - 2z + 3 = 0</span>. 试就参数 <span class="tex-math">\lambda</span> 讨论它们的位置关系，并作示意图.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（12 分）求直线 <span class="tex-math">\begin{cases} 2x - y + z + 2 = 0 \\ x + 2y + 4z - 4 = 0 \end{cases}</span> 和 <span class="tex-math">\begin{cases} x + 2y - 1 = 0 \\ y - z + 2 = 0 \end{cases}</span> 之间的距离 <span class="tex-math">d</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（14 分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 是 <span class="tex-math">m \times n</span> 矩阵，<span class="tex-math">B</span> 是 <span class="tex-math">n \times m</span> 矩阵. <span class="tex-math">d_1 = \det(I_m - AB)</span>，<span class="tex-math">r_1 = \operatorname{rank}(I_m - AB)</span>，<span class="tex-math">d_2 = \det(I_n - BA)</span>，<span class="tex-math">r_2 = \operatorname{rank}(I_n - BA)</span>，<span class="tex-math">d = \begin{vmatrix} I_m &amp; A \\ B &amp; I_n \end{vmatrix}</span> 和 <span class="tex-math">r = \operatorname{rank}\begin{pmatrix} I_m &amp; A \\ B &amp; I_n \end{pmatrix}</span>. 求 <span class="tex-math">d</span> 与 <span class="tex-math">d_1</span> 和 <span class="tex-math">d_2</span>，以及 <span class="tex-math">r</span> 与 <span class="tex-math">r_1</span> 和 <span class="tex-math">r_2</span> 的关系.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">m + 1</span> 阶方阵 <span class="tex-math tex-display">\begin{pmatrix}
1 &amp; 0 &amp; \cdots &amp; 0 &amp; a_1 \\
0 &amp; 1 &amp; \cdots &amp; 0 &amp; a_2 \\
\vdots &amp; \vdots &amp; \ddots &amp; \vdots &amp; \vdots \\
0 &amp; 0 &amp; \cdots &amp; 1 &amp; a_m \\
b_1 &amp; b_2 &amp; \cdots &amp; b_m &amp; 1
\end{pmatrix}</span> 的行列式 <span class="tex-math">d_0</span> 和秩 <span class="tex-math">r_0</span>.</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（12 分）试证明：对于任意 <span class="tex-math">n</span> 阶方阵 <span class="tex-math">A</span> 均有 <span class="tex-math">\operatorname{rank}(I_n + A) + \operatorname{rank}(I_n - A) \geqslant n</span>，且等号成立当且仅当 <span class="tex-math">A^2 = I_n</span>.</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">A</span> 是行满秩的 <span class="tex-math">n \times (n + 1)</span> 矩阵，若齐次线性方程组 <span class="tex-math">Ax = 0</span> 的解为 <span class="tex-math">x = (x_1, \cdots, x_{n+1})^T</span>. 试证明：<span class="tex-math">x_i = (-1)^{n+i} c d_i</span>，其中 <span class="tex-math">c</span> 是任意常数，<span class="tex-math">d_i</span> 是矩阵 <span class="tex-math">A</span> 删去第 <span class="tex-math">i</span> 列后得到的 <span class="tex-math">n</span> 阶子矩阵的行列式，<span class="tex-math">i = 1, \cdots, n + 1</span>.</p>
</dd>
</dl>
</div>
