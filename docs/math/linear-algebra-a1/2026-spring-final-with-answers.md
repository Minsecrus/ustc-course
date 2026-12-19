---
title: "2026 年春季学期线性代数 A1 期末试卷及参考解答"
---

# 2026 年春季学期线性代数 A1 期末试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a1/2026-spring-final) / [答案](/math/linear-algebra-a1/2026-spring-final-answers) / **试题+答案** · [下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a1/pdf/2026-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a1/latex/2026-spring-final/2026-spring-final.tex)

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
<p><strong>【解答】</strong> （1）设 <span class="tex-math">A = (\alpha_1, \alpha_2, \alpha_3, \alpha_4)</span>，则 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 为所求，<span class="tex-math">(1, 0, 0, 3)^T</span> 的坐标 <span class="tex-math">(1, -1, -1)</span>．</p>
<p>（2）<span class="tex-math">\varphi_A(x) = x(x - 1)(x - 3)^2</span>，所有特征值 <span class="tex-math">0, 1, 3, 3</span>．</p>
<p>求解 <span class="tex-math">A\alpha = \mathbf{0}</span> 得特征向量 <span class="tex-math">\alpha = (0, t, t, t)^T</span>，其中 <span class="tex-math">t \neq 0</span>．</p>
<p>求解 <span class="tex-math">A\alpha = \alpha</span> 得特征向量 <span class="tex-math">\alpha = (t, t, t, t)^T</span>，其中 <span class="tex-math">t \neq 0</span>．</p>
<p>求解 <span class="tex-math">A\alpha = 3\alpha</span> 得特征向量 <span class="tex-math">\alpha = (0, s, t, -s - t)^T</span>，其中 <span class="tex-math">(s, t) \neq (0, 0)</span>．</p>
<p>（3）设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; \mathbf{0} \\ \beta &amp; B \end{pmatrix}</span>，由 <span class="tex-math">B^2 = 3B</span>，<span class="tex-math">B\beta = \mathbf{0}</span>，得 <span class="tex-math">A^n = \begin{pmatrix} 1 &amp; \mathbf{0} \\ \beta &amp; 3^{n-1} B \end{pmatrix}</span>，<span class="tex-math">\forall n \in \mathbb{N}^*</span>．</p>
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
<p><strong>【解答】</strong> 记 <span class="tex-math">C = \begin{pmatrix} A \\ B \end{pmatrix}</span>．</p>
<p>（1）<span class="tex-math">\Rightarrow</span>（2）：<span class="tex-math">A\mathbf{x} = \mathbf{0}</span>，<span class="tex-math">B\mathbf{x} = \mathbf{0}</span>，<span class="tex-math">C\mathbf{x} = \mathbf{0}</span> 同解．由解空间维数，得（2）．</p>
<p>（2）<span class="tex-math">\Rightarrow</span>（1）：<span class="tex-math">C\mathbf{x} = \mathbf{0}</span> 的解必是 <span class="tex-math">A\mathbf{x} = \mathbf{0}</span> 和 <span class="tex-math">B\mathbf{x} = \mathbf{0}</span> 的解．由解空间维数，得三个线性方程组同解．</p>
<p>（2）<span class="tex-math">\Rightarrow</span>（3）：由 <span class="tex-math">\operatorname{rank}(A) = \operatorname{rank}(C)</span> 和 <span class="tex-math">R(A) \subset R(C)</span>，得 <span class="tex-math">R(A) = R(C)</span>．同理，<span class="tex-math">R(B) = R(C)</span>．</p>
<p>（3）<span class="tex-math">\Rightarrow</span>（2）：由空间维数，得 <span class="tex-math">\operatorname{rank}(A) = \operatorname{rank}(B) = \operatorname{rank}(C)</span>．</p>
<p>（2）<span class="tex-math">\Rightarrow</span>（4）：设 <span class="tex-math">\begin{pmatrix} A \\ B \end{pmatrix} = P \begin{pmatrix} I_r &amp; O \\ O &amp; O \end{pmatrix} Q</span>，其中 <span class="tex-math">P = \begin{pmatrix} P_1 &amp; P_2 \\ P_3 &amp; P_4 \end{pmatrix}</span> 和 <span class="tex-math">Q</span> 都是可逆方阵，<span class="tex-math">P_1, P_3 \in \mathbb{R}^{m\times r}</span>．由 <span class="tex-math">\operatorname{rank}(A) = \operatorname{rank}(B) = r</span>，得 <span class="tex-math">\operatorname{rank}(P_1) = \operatorname{rank}(P_3) = r</span>．故 <span class="tex-math">P_1, P_3</span> 都是列满秩的，存在可逆阵 <span class="tex-math">P</span> 使得 <span class="tex-math">P_3 = PP_1</span>，从而 <span class="tex-math">B = PA</span>．</p>
<p>（4）<span class="tex-math">\Rightarrow</span>（1）：由 <span class="tex-math">B = PA</span>，<span class="tex-math">A = P^{-1} B</span>，得 <span class="tex-math">A\mathbf{x} = \mathbf{0} \Leftrightarrow B\mathbf{x} = \mathbf{0}</span>．</p>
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
<p><strong>【解答】</strong> （1）<span class="tex-math">A \neq O</span>，<span class="tex-math">A^2 = O \Rightarrow d_A = x^2</span>．</p>
<p>（2）<span class="tex-math">A</span> 相似于 <span class="tex-math">J_2(0) = \begin{pmatrix} 0 &amp; 1 \\ 0 &amp; 0 \end{pmatrix} \Rightarrow B</span> 相似于 <span class="tex-math tex-display">C = J_2(0) \otimes I_2 + I_2 \otimes J_2(0) =
\begin{pmatrix}
0 &amp; 1 &amp; 1 &amp; 0 \\
0 &amp; 0 &amp; 0 &amp; 1 \\
0 &amp; 0 &amp; 0 &amp; 1 \\
0 &amp; 0 &amp; 0 &amp; 0
\end{pmatrix}.</span> <span class="tex-math">C^2 \neq O</span>，<span class="tex-math">C^3 = O \Rightarrow d_B = d_C = x^3</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15 分）在直角坐标空间中，映射 <span class="tex-math">(x, y, z) \mapsto (x + y, y + z, z + x)</span> 把圆 <span class="tex-math">C : x^2 + y^2 = z = 1</span> 映成椭圆 <span class="tex-math">E</span>．求 <span class="tex-math">E</span> 所在平面的方程，并求 <span class="tex-math">E</span> 的半轴长、面积和对称轴方向．</p>
<p><strong>【解答】</strong> <span class="tex-math">C</span> 上动点 <span class="tex-math">(\cos\theta, \sin\theta, 1)</span> 映到 <span class="tex-math">P = (\cos\theta + \sin\theta, 1 + \sin\theta, 1 + \cos\theta)</span>．得 <span class="tex-math">E</span> 的中心 <span class="tex-math">O(0, 1, 1)</span>，<span class="tex-math">E</span> 所在平面方程 <span class="tex-math">x + 2 = y + z</span>．由 <span class="tex-math">\|OP\|^2 = 2 + \sin 2\theta</span>，得当 <span class="tex-math">\theta = \frac{\pi}{4}</span> 时，<span class="tex-math">\overrightarrow{OP}</span> 是半长轴；当 <span class="tex-math">\theta = -\frac{\pi}{4}</span> 时，<span class="tex-math">\overrightarrow{OP}</span> 是半短轴．因此，<span class="tex-math">E</span> 的半长轴长 <span class="tex-math">\sqrt{3}</span>，半短轴长 <span class="tex-math">1</span>，面积 <span class="tex-math">\sqrt{3}\pi</span>，长轴方向 <span class="tex-math">(2, 1, 1)</span>，短轴方向 <span class="tex-math">(0, -1, 1)</span>．</p>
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
<p><strong>【解答】</strong> （a）<span class="tex-math">Q = \sum_{k \equiv 1\text{或}2 \bmod 4} (x_k + x_{k+4}) x_{k+2} = \sum_{k \equiv 1\text{或}2 \bmod 4} y_k y_{k+2}</span>．当 <span class="tex-math">k \equiv 1</span> 或 <span class="tex-math">2 \bmod 4</span> 时，<span class="tex-math">y_k = x_k + x_{k+4}</span>，其他 <span class="tex-math">y_k = x_k</span>．得 <span class="tex-math">Q</span> 的正、负惯性指数都是 <span class="tex-math">1012</span>．</p>
<p>（b）若 <span class="tex-math">f_1, f_2</span> 都不是零函数，则存在 <span class="tex-math">\alpha, \beta \in V</span> 使得 <span class="tex-math">f_1(\alpha) \neq 0</span>，<span class="tex-math">f_2(\beta) \neq 0</span>．取 <span class="tex-math">x = \alpha + \beta</span>，得 <span class="tex-math">f_1(x) f_2(x) = f_1(\alpha) f_2(\beta) \neq 0</span>，矛盾．</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">A, B \in \mathbb{F}^{n\times n}</span>．证明：<span class="tex-math">\operatorname{rank}\begin{pmatrix} A &amp; B \end{pmatrix} = \operatorname{rank}(A) + \operatorname{rank}(B)</span> 当且仅当存在 <span class="tex-math">P \in \mathbb{F}^{n\times n}</span> 使得 <span class="tex-math">P^2 = P</span>，<span class="tex-math">PA = O</span> 且 <span class="tex-math">PB = B</span>．</p>
<p><strong>【解答】</strong> （<span class="tex-math">\Rightarrow</span>）设 <span class="tex-math">A = P_1 Q_1</span> 和 <span class="tex-math">B = P_2 Q_2</span> 都是满秩分解，则 <span class="tex-math">\begin{pmatrix} A &amp; B \end{pmatrix} = \begin{pmatrix} P_1 &amp; P_2 \end{pmatrix} \begin{pmatrix} Q_1 &amp; O \\ O &amp; Q_2 \end{pmatrix}</span> 也是满秩分解．设 <span class="tex-math">M = \begin{pmatrix} P_1 &amp; P_2 &amp; P_3 \end{pmatrix} \in \mathbb{F}^{n\times n}</span> 是可逆方阵，<span class="tex-math">M^{-1} = \begin{pmatrix} R_1 \\ R_2 \\ R_3 \end{pmatrix}</span>，其中 <span class="tex-math">R_1, R_2</span> 的行数分别是 <span class="tex-math">P_1, P_2</span> 的列数，则 <span class="tex-math">R_2 P_1 = O</span>，<span class="tex-math">R_2 P_2 = I</span>，<span class="tex-math">P = P_2 R_2</span> 满足要求．</p>
<p>（<span class="tex-math">\Leftarrow</span>）<span class="tex-math">\operatorname{rank}\begin{pmatrix} A &amp; B \end{pmatrix} = \operatorname{rank}\begin{pmatrix} A &amp; B \\ PA &amp; PB \end{pmatrix} = \operatorname{rank}\begin{pmatrix} A &amp; B \\ O &amp; B \end{pmatrix} = \operatorname{rank}\begin{pmatrix} A &amp; O \\ O &amp; B \end{pmatrix} = \operatorname{rank}(A) + \operatorname{rank}(B)</span>．</p>
</dd>
</dl>
</div>
