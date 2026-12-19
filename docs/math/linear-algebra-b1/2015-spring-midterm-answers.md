---
title: "2015 年春季学期线性代数 B1 期中试卷参考解答"
---

# 2015 年春季学期线性代数 B1 期中试卷参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2015-spring-midterm) / **答案** / [试题+答案](/math/linear-algebra-b1/2015-spring-midterm-with-answers) · [下载 PDF（72 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2015-spring-midterm-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2015-spring-midterm/2015-spring-midterm.tex)

</div>

## 一、填空题（共 20 分，每空 4 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{3}{2}</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">2y + z + 1 = 0</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">T_{ij}(-\lambda) D_i\!\left(\frac{1}{\lambda}\right) S_{ij}</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">-8\lambda^2\mu</span>．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{\lambda}{\mu}</span>．</p>
</dd>
</dl>
</div>

## 二、判断题（共 20 分，每题 5 分）：对的请简单说明理由，错的请举出反例．

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>错误，例如取某坐标系后三个向量的坐标分别为 <span class="tex-math">a = (0, 0, 0),\, b = (1, 0, 0),\, c = (0, 1, 0)</span>，则 <span class="tex-math">a, b, c</span> 共面，但 <span class="tex-math">a</span> 不能写成 <span class="tex-math">b, c</span> 的线性组合．<span class="exam-errata">（勘误：此反例有误，<span class="tex-math">a = 0\cdot b + 0\cdot c</span> 可由 <span class="tex-math">b,c</span> 线性表出）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>错误，举一矛盾方程组为例即可．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>正确．设 <span class="tex-math">A = (a_{ij}),\, B = (b_{ij})</span> 为 <span class="tex-math">n</span> 阶上三角阵，则当 <span class="tex-math">i &gt; j</span> 时，<span class="tex-math">a_{ij} = 0</span> 和 <span class="tex-math">b_{ij} = 0</span> 成立．令 <span class="tex-math">C = A \cdot B = (c_{ij})</span>，则 <span class="tex-math">c_{ij} = \sum_{1 \le k \le n} a_{ik} b_{kj}</span>．注意到，当 <span class="tex-math">i &gt; j</span> 时，和式中的每一项 <span class="tex-math">a_{ik} b_{kj}</span> 均为 <span class="tex-math">0</span>，故 <span class="tex-math">c_{ij} = 0\,(\forall i &gt; j)</span>．故 <span class="tex-math">C</span> 为上三角阵．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>正确．<span class="tex-math">A</span> 经初等变换后的矩阵与 <span class="tex-math">A</span> 相抵，相抵的矩阵有相同的秩．</p>
</dd>
</dl>
</div>

## 三、（8 分）

<div class="exam-body" v-pre>
<p>解：直线落在平面内 <span class="tex-math">\Longleftrightarrow</span> 直线与平面有交，且其方向与平面法向垂直 <span class="tex-math">\Longleftrightarrow</span> 方程组 <span class="tex-math tex-display">\begin{cases}
A_1 x + C_1 z + D_1 = 0 \\
A_2 x + C_2 z + D_2 = 0
\end{cases}</span> 有解，且 <span class="tex-math">(A_1, B_1, C_1) \times (A_2, B_2, C_2) \cdot (0, 1, 0) = 0</span> <span class="tex-math tex-display">\Longleftrightarrow \frac{A_1}{A_2} = \frac{C_1}{C_2} = \frac{D_1}{D_2}\left(\neq \frac{B_1}{B_2}\right).</span></p>
</div>

## 四、（8 分）

<div class="exam-body" v-pre>
<p>解：由已知有 <span class="tex-math">B = S_{kl} A</span>．<span class="tex-math">B^* = A^* S_{kl}^*</span>．又 <span class="tex-math">S_{kl} S_{kl}^* = -I \implies S_{kl}^* = -S_{kl}</span>．所以 <span class="tex-math">B^* = -A^* S_{kl}</span>．故 <span class="tex-math">B^*</span> 可由 <span class="tex-math">A^*</span> 先交换第 <span class="tex-math">k, l</span> 列，然后再把所得矩阵的每个列（行）乘以 <span class="tex-math">-1</span> 得到．</p>
</div>

## 五、（12 分）

<div class="exam-body" v-pre>
<p>解： <span class="tex-math tex-display">M = \begin{pmatrix}
\lambda &amp; 1 &amp; 1 &amp; 1 \\
1 &amp; \lambda &amp; 1 &amp; \lambda \\
1 &amp; 1 &amp; \lambda &amp; \lambda^2
\end{pmatrix}
\to
\begin{pmatrix}
1 &amp; 1 &amp; \lambda &amp; \lambda^2 \\
0 &amp; \lambda - 1 &amp; 1 - \lambda &amp; \lambda - \lambda^2 \\
0 &amp; 1 - \lambda &amp; 1 - \lambda^2 &amp; 1 - \lambda^3
\end{pmatrix}.</span> 当 <span class="tex-math">\lambda = 1</span> 时，<span class="tex-math">\to \begin{pmatrix} 1 &amp; 1 &amp; 1 &amp; 1 \\ 0 &amp; 0 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 0 &amp; 0 \end{pmatrix}</span>．此时方程组有无穷多解，通解为： <span class="tex-math tex-display">\{(1, 0, 0) + t_1(-1, 1, 0) + t_2(-1, 0, 1) \mid t_1, t_2 \in F\}.</span> 当 <span class="tex-math">\lambda \neq 1</span> 时，可继续行变换消元得 <span class="tex-math tex-display">\to
\begin{pmatrix}
1 &amp; 1 &amp; \lambda &amp; \lambda^2 \\
0 &amp; 1 &amp; -1 &amp; -\lambda \\
0 &amp; 0 &amp; \lambda + 2 &amp; \lambda^2 + 2\lambda + 1
\end{pmatrix}.</span> 故 <span class="tex-math">\lambda = -2</span> 时，无解；<span class="tex-math">\lambda \neq -2</span> 时，有唯一解．</p>
<p>综上，<span class="tex-math">\lambda = -2</span> 时，无解；<span class="tex-math">\lambda \neq -2, 1</span> 时，有唯一解 <span class="tex-math">\left(-\frac{\lambda + 1}{\lambda + 2},\, \frac{1}{\lambda + 2},\, \frac{(\lambda + 1)^2}{\lambda + 2}\right)</span>；<span class="tex-math">\lambda = 1</span> 时有无穷多解，通解为：<span class="tex-math">\{(1, 0, 0) + t_1(-1, 1, 0) + t_2(-1, 0, 1) \mid t_1, t_2 \in F\}</span>．</p>
</div>

## 六、（12 分）

<div class="exam-body" v-pre>
<p>解： <span class="tex-math tex-display">(A + B)^{-1} = -\frac{1}{s}
\begin{pmatrix}
\dfrac{1 - a_1 s}{a_1^2} &amp; \dfrac{1}{a_1 a_2} &amp; \cdots &amp; \dfrac{1}{a_1 a_n} \\[8pt]
\dfrac{1}{a_2 a_1} &amp; \dfrac{1 - a_2 s}{a_2^2} &amp; \cdots &amp; \dfrac{1}{a_2 a_n} \\[6pt]
\vdots &amp; \vdots &amp; \ddots &amp; \vdots \\[6pt]
\dfrac{1}{a_n a_1} &amp; \dfrac{1}{a_n a_2} &amp; \cdots &amp; \dfrac{1 - a_n s}{a_n^2}
\end{pmatrix},
\quad \text{其中 } s = 1 + \frac{1}{a_1} + \frac{1}{a_2} + \cdots + \frac{1}{a_n}.</span> <span class="tex-math tex-display">\det(A + B) = (-1)^{n-1} a_1 a_2 \cdots a_n \left(1 + \frac{1}{a_1} + \frac{1}{a_2} + \cdots + \frac{1}{a_n}\right).</span> <span class="exam-errata">（勘误：应无因子 <span class="tex-math">(-1)^{n-1}</span>）</span></p>
</div>

## 七、（10 分）

<div class="exam-body" v-pre>
<p>证：因为 <span class="tex-math tex-display">\begin{pmatrix} I &amp; A \\ O &amp; I \end{pmatrix}
\begin{pmatrix} AB &amp; O \\ O &amp; I \end{pmatrix}
\begin{pmatrix} I &amp; O \\ -C &amp; I \end{pmatrix}
\begin{pmatrix} O &amp; -I \\ I &amp; O \end{pmatrix}
=
\begin{pmatrix} A &amp; O \\ I &amp; B \end{pmatrix},</span> <span class="exam-errata">（勘误：第三矩阵应为 <span class="tex-math">\begin{pmatrix} I &amp; O \\ -B &amp; I \end{pmatrix}</span>）</span> 所以 <span class="tex-math tex-display">\operatorname{rank}(AB) + n = \operatorname{rank}\begin{pmatrix} AB &amp; O \\ O &amp; I \end{pmatrix}
= \operatorname{rank}\begin{pmatrix} A &amp; O \\ I &amp; B \end{pmatrix}
\ge \operatorname{rank}\begin{pmatrix} A &amp; O \\ O &amp; B \end{pmatrix}
= \operatorname{rank}(A) + \operatorname{rank}(B).</span> 因为 <span class="tex-math">AB = O</span>，所以 <span class="tex-math">\operatorname{rank}(A) + \operatorname{rank}(B) \le n</span>．</p>
</div>

## 八、（10 分）

<div class="exam-body" v-pre>
<p>证：必要性：设 <span class="tex-math">\operatorname{rank}(A) = r</span>．则存在 <span class="tex-math">m</span> 阶与 <span class="tex-math">n</span> 阶可逆方阵 <span class="tex-math">P</span> 和 <span class="tex-math">Q</span>，使得 <span class="tex-math tex-display">A = P \begin{pmatrix} I_r &amp; O \\ O &amp; O \end{pmatrix} Q.</span> 记 <span class="tex-math tex-display">B = P \begin{pmatrix} I_r \\ O \end{pmatrix}_{m \times r}, \qquad C = (I_r, O)_{r \times n} Q.</span> 则 <span class="tex-math">\operatorname{rank}(B) = \operatorname{rank}(C) = r</span>，即 <span class="tex-math">B</span> 与 <span class="tex-math">C</span> 分别是列满秩与行满秩的，并且 <span class="tex-math">A = BC</span>．</p>
<p>充分性：设 <span class="tex-math">A = BC</span>，其中 <span class="tex-math">B</span> 与 <span class="tex-math">C</span> 分别是列满秩与行满秩的．由书上例题知 <span class="tex-math tex-display">B = P \begin{pmatrix} I_r \\ O \end{pmatrix}_{m \times r}, \qquad C^T = Q^T \begin{pmatrix} I_r \\ O \end{pmatrix}_{n \times r},</span> 其中 <span class="tex-math">P</span> 与 <span class="tex-math">Q^T</span> 分别是 <span class="tex-math">m</span> 阶与 <span class="tex-math">n</span> 阶可逆方阵．于是 <span class="tex-math tex-display">A = P \begin{pmatrix} I_r \\ O \end{pmatrix}_{m \times r} (I_r, O)_{r \times n} Q = P \begin{pmatrix} I_r &amp; O \\ O &amp; O \end{pmatrix} Q.</span></p>
</div>
