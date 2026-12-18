---
title: "2026 年春季学期线性代数 B1 期中试卷及参考解答"
---

# 2026 年春季学期线性代数 B1 期中试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2026-spring-midterm) / [答案](/math/linear-algebra-b1/2026-spring-midterm-answers) / **试题+答案** · [下载 PDF（108 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2026-spring-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2026-spring-midterm/2026-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<h2 class="unnumbered" id="一填空题6-times-6">一、填空题（<span class="tex-math">6' \times 6</span>）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>计算实系数行列式 <span class="tex-math">\det\begin{bmatrix} 1 &amp; 2 &amp; 3 &amp; 4 \\ 2 &amp; 3 &amp; 4 &amp; 1 \\ 3 &amp; 4 &amp; 1 &amp; 2 \\ 4 &amp; 1 &amp; 2 &amp; 3 \end{bmatrix} = \underline{\hspace{1.8cm}}</span> 和 <span class="tex-math">\det\begin{bmatrix} 1 &amp; 2 &amp; 3 &amp; 4 \\ 2 &amp; 3 &amp; 4 &amp; 1 \\ 3 &amp; 4 &amp; 1 &amp; 2 \\ 10 &amp; 1 &amp; 2 &amp; 3 \end{bmatrix} = \underline{\hspace{1.8cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">160</span> 和 <span class="tex-math">424</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>考虑实系数线性方程组 <span class="tex-math">\begin{cases} x_1 + 2x_2 - 3x_3 - 4x_4 = -5 \\ 3x_1 - x_2 + 5x_3 + 6x_4 = -1 \\ -5x_1 - 3x_2 + x_3 + 2x_4 = 11 \end{cases}</span>，<br />
写出该方程的通解 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">x = \begin{bmatrix} -1 \\ -2 \\ 0 \\ 0 \end{bmatrix} + s\begin{bmatrix} -1 \\ 2 \\ 1 \\ 0 \end{bmatrix} + t\begin{bmatrix} -8 \\ 18 \\ 0 \\ 7 \end{bmatrix}\ (s, t \in \mathbb{R})\text{。}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设实矩阵 <span class="tex-math">A = \begin{bmatrix} 1 &amp; 1 &amp; 2 \\ 0 &amp; 1 &amp; 1 \\ 1 &amp; 2 &amp; 2 \end{bmatrix}</span>，则 <span class="tex-math">A</span> 的伴随矩阵 <span class="tex-math">A^* = \underline{\hspace{2.8cm}}</span>， <span class="tex-math">A^{-1} = \underline{\hspace{2.8cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">A^* = \begin{bmatrix} 0 &amp; 2 &amp; -1 \\ 1 &amp; 0 &amp; -1 \\ -1 &amp; -1 &amp; 1 \end{bmatrix}</span>， <span class="tex-math">A^{-1} = \begin{bmatrix} 0 &amp; -2 &amp; 1 \\ -1 &amp; 0 &amp; 1 \\ 1 &amp; 1 &amp; -1 \end{bmatrix}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设实矩阵 <span class="tex-math">A = \begin{bmatrix} 1 &amp; 1 &amp; 2 \\ 0 &amp; 1 &amp; 1 \\ 1 &amp; 2 &amp; 2 \end{bmatrix}</span>，<span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 是 <span class="tex-math">A</span> 的列向量，<span class="tex-math">\beta_1, \beta_2, \beta_3</span> 是 <span class="tex-math">A^\top</span> 的列向量，已知它们构成 <span class="tex-math">\mathbb{R}^3</span> 的两组基，设列向量 <span class="tex-math">\alpha \in \mathbb{R}^3</span> 在基 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 下的坐标为 <span class="tex-math">(1, 1, 0)</span>，则 <span class="tex-math">\alpha</span> 在基 <span class="tex-math">\beta_1, \beta_2, \beta_3</span> 下的坐标为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">(2, -1, 0)</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设实系数矩阵 <span class="tex-math">A = \begin{bmatrix} 0 &amp; 1 &amp; 2 &amp; 3 &amp; 4 \\ 1 &amp; 1 &amp; 0 &amp; 0 &amp; 0 \\ 1 &amp; 0 &amp; 2 &amp; 0 &amp; 0 \\ 1 &amp; 0 &amp; 0 &amp; 3 &amp; 0 \\ 1 &amp; 0 &amp; 0 &amp; 0 &amp; 4 \end{bmatrix}</span>，则 <span class="tex-math">A^{-1} = \underline{\hspace{3.5cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">A^{-1} = {\begin{bmatrix}
-\frac{1}{4} &amp; \frac{1}{4} &amp; \frac{1}{4} &amp; \frac{1}{4} &amp; \frac{1}{4} \\
\frac{1}{4} &amp; \frac{3}{4} &amp; -\frac{1}{4} &amp; -\frac{1}{4} &amp; -\frac{1}{4} \\
\frac{1}{8} &amp; -\frac{1}{8} &amp; \frac{3}{8} &amp; -\frac{1}{8} &amp; -\frac{1}{8} \\
\frac{1}{12} &amp; -\frac{1}{12} &amp; -\frac{1}{12} &amp; \frac{1}{4} &amp; -\frac{1}{12} \\
\frac{1}{16} &amp; -\frac{1}{16} &amp; -\frac{1}{16} &amp; -\frac{1}{16} &amp; \frac{3}{16}
\end{bmatrix}}\text{。}</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">4</span> 阶方阵 <span class="tex-math">A</span> 满足 <span class="tex-math">(I - A)^3 = 0</span>，则 <span class="tex-math">\operatorname{rank}(I - A)</span> 的最大值是 <span class="blank"></span>，使用 <span class="tex-math">A</span> 的多项式表示 <span class="tex-math">(2I - A)^{-1} = \underline{\hspace{2.8cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\operatorname{rank}(I - A)</span> 的最大值是 <span class="tex-math">2</span>，<span class="tex-math">(2I - A)^{-1} = I - A + A^2</span>。</p>
</dd>
</dl>
<h2 class="unnumbered" id="二8-times-2">二、（<span class="tex-math">8' \times 2</span>）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设实系数矩阵 <span class="tex-math tex-display">A = \begin{bmatrix}
1 &amp; 2 &amp; -3 &amp; -4 &amp; -5 \\
3 &amp; -1 &amp; 5 &amp; 6 &amp; -1 \\
-5 &amp; -3 &amp; 1 &amp; 2 &amp; 11 \\
-9 &amp; -4 &amp; -1 &amp; 1 &amp; 1
\end{bmatrix}\text{。}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>记 <span class="tex-math">\alpha_j, j = 1, 2, 3, 4, 5</span> 是 <span class="tex-math">A</span> 的列向量，写出该向量组的一个极大线性无关组。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>记 <span class="tex-math">\beta_i, i = 1, 2, 3, 4</span> 是 <span class="tex-math">A</span> 的行向量，写出该向量组的一个极大线性无关组，并说明判断理由。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>解：</strong>对矩阵 <span class="tex-math">A</span> 作初等行变换 <span class="tex-math">r_2 \leftarrow r_2 - 3r_1</span>，<span class="tex-math">r_3 \leftarrow r_3 + 5r_1</span>，<span class="tex-math">r_4 \leftarrow r_4 + 9r_1</span>，再作 <span class="tex-math">r_3 \leftarrow r_3 + r_2</span>，<span class="tex-math">r_4 \leftarrow r_4 + 2r_2</span>，得阶梯形矩阵 <span class="tex-math tex-display">\begin{bmatrix}
1 &amp; 2 &amp; -3 &amp; -4 &amp; -5 \\
0 &amp; -7 &amp; 14 &amp; 18 &amp; 14 \\
0 &amp; 0 &amp; 0 &amp; 1 &amp; -16 \\
0 &amp; 0 &amp; 0 &amp; 0 &amp; 0
\end{bmatrix}\text{。}</span> 因此 <span class="tex-math">\operatorname{rank}(A) = 3</span>，主元列为第 <span class="tex-math">1, 2, 4</span> 列。</p>
<p><strong>(1)</strong> 由主元列对应原矩阵的第 <span class="tex-math">1, 2, 4</span> 列，可取列向量组的一个极大线性无关组为 <span class="tex-math">\{\alpha_1, \alpha_2, \alpha_4\}</span>。</p>
<p><strong>(2)</strong> 由消元可知行向量组的秩也为 <span class="tex-math">3</span>。又由原矩阵直接可见 <span class="tex-math">\beta_3 = -2\beta_1 - \beta_2</span>，故 <span class="tex-math">\beta_3</span> 可由前两行线性表示；而阶梯形矩阵有三个非零行，说明原行向量组中可以取出三个线性无关的行向量，因此可取一个极大线性无关组为 <span class="tex-math">\{\beta_1, \beta_2, \beta_4\}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求行列式并完全分解因式 <span class="tex-math">\det\begin{bmatrix} 1 &amp; a^2 &amp; a^3 &amp; a^4 \\ 1 &amp; b^2 &amp; b^3 &amp; b^4 \\ 1 &amp; c^2 &amp; c^3 &amp; c^4 \\ 1 &amp; d^2 &amp; d^3 &amp; d^4 \end{bmatrix}</span>。</p>
<p><strong>【解答】</strong> <strong>解：</strong>记原行列式为 <span class="tex-math">D</span>。添加一行一列，构造 <span class="tex-math tex-display">F(x) = \det\begin{bmatrix}
1 &amp; x &amp; x^2 &amp; x^3 &amp; x^4 \\
1 &amp; a &amp; a^2 &amp; a^3 &amp; a^4 \\
1 &amp; b &amp; b^2 &amp; b^3 &amp; b^4 \\
1 &amp; c &amp; c^2 &amp; c^3 &amp; c^4 \\
1 &amp; d &amp; d^2 &amp; d^3 &amp; d^4
\end{bmatrix}\text{。}</span> 按第一行展开，有 <span class="tex-math">F(x) = M_1 - xD + x^2 M_3 - x^3 M_4 + x^4 M_5</span>，所以 <span class="tex-math">-D</span> 正是多项式 <span class="tex-math">F(x)</span> 的一次项系数。</p>
<p>另一方面，<span class="tex-math">F(x)</span> 是 Vandermonde 行列式，因此 <span class="tex-math tex-display">F(x) = (a - x)(b - x)(c - x)(d - x)(b - a)(c - a)(d - a)(c - b)(d - b)(d - c)\text{。}</span> 由 Vieta 定理， <span class="tex-math tex-display">\begin{align*}
(a - x)(b - x)(c - x)(d - x)
&amp;= x^4 - (a + b + c + d)x^3 + (ab + ac + ad + bc + bd + cd)x^2 \\
&amp;\quad - (abc + abd + acd + bcd)x + abcd\text{。}
\end{align*}</span> 比较 <span class="tex-math">x</span> 的一次项系数，得 <span class="tex-math tex-display">-D = -(abc + abd + acd + bcd)(b - a)(c - a)(d - a)(c - b)(d - b)(d - c),</span> 从而 <span class="tex-math tex-display">D = (abc + abd + acd + bcd)(a - b)(a - c)(a - d)(b - c)(b - d)(c - d)\text{。}</span></p>
</dd>
</dl>
<h2 class="unnumbered" id="三4-9">三、（<span class="tex-math">4' + 9'</span>）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">A, B, C</span> 是同阶方阵，判断 <span class="tex-math">\begin{bmatrix} A &amp; O \\ O &amp; B \end{bmatrix}</span> 与 <span class="tex-math">\begin{bmatrix} O &amp; O \\ C &amp; O \end{bmatrix}</span> 是否乘法可交换，若是，证明之；若否，给出反例。</p>
<p><strong>【解答】</strong> <strong>解：</strong>设 <span class="tex-math">M = \begin{bmatrix} A &amp; O \\ O &amp; B \end{bmatrix}</span>，<span class="tex-math">N = \begin{bmatrix} O &amp; O \\ C &amp; O \end{bmatrix}</span>，则 <span class="tex-math">MN = \begin{bmatrix} O &amp; O \\ BC &amp; O \end{bmatrix}</span>，<span class="tex-math">NM = \begin{bmatrix} O &amp; O \\ CA &amp; O \end{bmatrix}</span>。</p>
<p>因此 <span class="tex-math">M, N</span> 乘法可交换当且仅当 <span class="tex-math">BC = CA</span>。</p>
<p>所以它们一般不乘法可交换。取反例 <span class="tex-math">A = [1]</span>，<span class="tex-math">B = [0]</span>，<span class="tex-math">C = [1]</span>，则 <span class="tex-math">MN = \begin{bmatrix} 0 &amp; 0 \\ 0 &amp; 0 \end{bmatrix}</span>，而 <span class="tex-math">NM = \begin{bmatrix} 0 &amp; 0 \\ 1 &amp; 0 \end{bmatrix}</span>，二者不相等，故原命题不成立。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设实系数矩阵 <span class="tex-math">A = \begin{bmatrix} 1 &amp; 1 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 0 &amp; 0 \\ 2 &amp; 0 &amp; 1 &amp; 2 \\ 0 &amp; 1 &amp; 0 &amp; 1 \end{bmatrix}</span>，求 <span class="tex-math">A^n</span> 与 <span class="tex-math">A^{-1}</span>。</p>
<p><strong>【解答】</strong> <strong>解：</strong>记 <span class="tex-math">N = A - I = \begin{bmatrix} 0 &amp; 1 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 0 &amp; 0 \\ 2 &amp; 0 &amp; 0 &amp; 2 \\ 0 &amp; 1 &amp; 0 &amp; 0 \end{bmatrix}</span>，则直接计算得 <span class="tex-math">N^2 = \begin{bmatrix} 0 &amp; 0 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 0 &amp; 0 \\ 0 &amp; 4 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 0 &amp; 0 \end{bmatrix}</span>，<span class="tex-math">N^3 = O</span>。因此 <span class="tex-math">A = I + N</span>，且 <span class="tex-math tex-display">A^n = (I + N)^n = I + nN + \binom{n}{2} N^2 = \begin{bmatrix}
1 &amp; n &amp; 0 &amp; 0 \\
0 &amp; 1 &amp; 0 &amp; 0 \\
2n &amp; 2n(n - 1) &amp; 1 &amp; 2n \\
0 &amp; n &amp; 0 &amp; 1
\end{bmatrix}\text{。}</span> 又因为 <span class="tex-math">N^3 = O</span>，故 <span class="tex-math">(I + N)^{-1} = I - N + N^2</span>，从而 <span class="tex-math tex-display">A^{-1} = \begin{bmatrix}
1 &amp; -1 &amp; 0 &amp; 0 \\
0 &amp; 1 &amp; 0 &amp; 0 \\
-2 &amp; 4 &amp; 1 &amp; -2 \\
0 &amp; -1 &amp; 0 &amp; 1
\end{bmatrix}\text{。}</span></p>
</dd>
</dl>
<h2 class="unnumbered" id="四3-8-4">四、（<span class="tex-math">3' + 8' + 4'</span>）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">A \in \mathbb{F}^{m \times n}</span>，证明：<span class="tex-math">V = \{X \in \mathbb{F}^{n \times p} \mid AX = O\}</span> 是 <span class="tex-math">\mathbb{F}^{n \times p}</span> 的一个线性子空间。</p>
<p><strong>【解答】</strong> <strong>证明：</strong>零矩阵 <span class="tex-math">O \in \mathbb{F}^{n \times p}</span> 满足 <span class="tex-math">AO = O</span>，所以 <span class="tex-math">O \in V</span>。任取 <span class="tex-math">X_1, X_2 \in V</span>，<span class="tex-math">k_1, k_2 \in \mathbb{F}</span>，则 <span class="tex-math">AX_1 = O</span>，<span class="tex-math">AX_2 = O</span>，从而 <span class="tex-math">A(k_1 X_1 + k_2 X_2) = k_1 AX_1 + k_2 AX_2 = O</span>，故 <span class="tex-math">k_1 X_1 + k_2 X_2 \in V</span>。因此 <span class="tex-math">V</span> 含零元，且对加法与数乘封闭，所以 <span class="tex-math">V</span> 是 <span class="tex-math">\mathbb{F}^{n \times p}</span> 的一个线性子空间。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设实系数矩阵 <span class="tex-math">A = \begin{bmatrix} 1 &amp; 2 &amp; 1 &amp; 2 \\ 0 &amp; 1 &amp; 1 &amp; 0 \\ 1 &amp; 3 &amp; 2 &amp; 2 \end{bmatrix}</span>，<span class="tex-math">B = \begin{bmatrix} 1 &amp; 1 \\ 1 &amp; 2 \\ 2 &amp; 3 \end{bmatrix}</span>，设 <span class="tex-math">V = \{X \in \mathbb{R}^{4 \times 2} \mid AX = O\}</span>，求 <span class="tex-math">V</span> 的一组基，并给出矩阵方程 <span class="tex-math">AX = B</span> 的所有解。</p>
<p><strong>【解答】</strong> <strong>解：</strong>先求 <span class="tex-math">Ax = 0</span> 的通解。由方程组 <span class="tex-math tex-display">\begin{cases}
x_1 + 2x_2 + x_3 + 2x_4 = 0, \\
x_2 + x_3 = 0, \\
x_1 + 3x_2 + 2x_3 + 2x_4 = 0,
\end{cases}</span> 由第二式得 <span class="tex-math">x_2 = -x_3</span>，代入第一式得 <span class="tex-math">x_1 = x_3 - 2x_4</span>。令 <span class="tex-math">x_3 = s, x_4 = t</span>，则 <span class="tex-math tex-display">x = s\begin{bmatrix} 1 \\ -1 \\ 1 \\ 0 \end{bmatrix} + t\begin{bmatrix} -2 \\ 0 \\ 0 \\ 1 \end{bmatrix}\text{。}</span> 记 <span class="tex-math">u_1 = \begin{bmatrix} 1 \\ -1 \\ 1 \\ 0 \end{bmatrix}</span>，<span class="tex-math">u_2 = \begin{bmatrix} -2 \\ 0 \\ 0 \\ 1 \end{bmatrix}</span>。若 <span class="tex-math">X = [x^{(1)}, x^{(2)}] \in V</span>，则 <span class="tex-math">AX = O</span> 等价于 <span class="tex-math">Ax^{(1)} = 0, Ax^{(2)} = 0</span>，故 <span class="tex-math">x^{(1)}, x^{(2)} \in \operatorname{span}\{u_1, u_2\}</span>。于是 <span class="tex-math">V</span> 的一组基可取为 <span class="tex-math tex-display">E_1 = \begin{bmatrix} 1 &amp; 0 \\ -1 &amp; 0 \\ 1 &amp; 0 \\ 0 &amp; 0 \end{bmatrix},\quad
E_2 = \begin{bmatrix} -2 &amp; 0 \\ 0 &amp; 0 \\ 0 &amp; 0 \\ 1 &amp; 0 \end{bmatrix},\quad
E_3 = \begin{bmatrix} 0 &amp; 1 \\ 0 &amp; -1 \\ 0 &amp; 1 \\ 0 &amp; 0 \end{bmatrix},\quad
E_4 = \begin{bmatrix} 0 &amp; -2 \\ 0 &amp; 0 \\ 0 &amp; 0 \\ 0 &amp; 1 \end{bmatrix}\text{。}</span></p>
<p>再求 <span class="tex-math">AX = B</span> 的所有解。把 <span class="tex-math">B</span> 的两列分别记为 <span class="tex-math">b_1 = \begin{bmatrix} 1 \\ 1 \\ 2 \end{bmatrix}</span>，<span class="tex-math">b_2 = \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}</span>，分别求解 <span class="tex-math">Ax = b_1, Ax = b_2</span>。</p>
<p>对 <span class="tex-math">Ax = b_1</span>，由方程组 <span class="tex-math tex-display">\begin{cases}
x_1 + 2x_2 + x_3 + 2x_4 = 1, \\
x_2 + x_3 = 1, \\
x_1 + 3x_2 + 2x_3 + 2x_4 = 2,
\end{cases}</span> 令 <span class="tex-math">x_3 = s, x_4 = t</span>，则 <span class="tex-math">x_2 = 1 - s</span>，<span class="tex-math">x_1 = -1 + s - 2t</span>，所以 <span class="tex-math tex-display">x^{(1)} = \begin{bmatrix} -1 \\ 1 \\ 0 \\ 0 \end{bmatrix} + s\begin{bmatrix} 1 \\ -1 \\ 1 \\ 0 \end{bmatrix} + t\begin{bmatrix} -2 \\ 0 \\ 0 \\ 1 \end{bmatrix}\text{。}</span></p>
<p>对 <span class="tex-math">Ax = b_2</span>，由方程组 <span class="tex-math tex-display">\begin{cases}
x_1 + 2x_2 + x_3 + 2x_4 = 1, \\
x_2 + x_3 = 2, \\
x_1 + 3x_2 + 2x_3 + 2x_4 = 3,
\end{cases}</span> 令 <span class="tex-math">x_3 = p, x_4 = q</span>，则 <span class="tex-math">x_2 = 2 - p</span>，<span class="tex-math">x_1 = -3 + p - 2q</span>，所以 <span class="tex-math tex-display">x^{(2)} = \begin{bmatrix} -3 \\ 2 \\ 0 \\ 0 \end{bmatrix} + p\begin{bmatrix} 1 \\ -1 \\ 1 \\ 0 \end{bmatrix} + q\begin{bmatrix} -2 \\ 0 \\ 0 \\ 1 \end{bmatrix}\text{。}</span></p>
<p>因而矩阵方程 <span class="tex-math">AX = B</span> 的所有解为 <span class="tex-math tex-display">X = [x^{(1)}, x^{(2)}] = \begin{bmatrix} -1 &amp; -3 \\ 1 &amp; 2 \\ 0 &amp; 0 \\ 0 &amp; 0 \end{bmatrix} + sE_1 + tE_2 + pE_3 + qE_4 \qquad (s, t, p, q \in \mathbb{R}),</span> 即 <span class="tex-math tex-display">X = \begin{bmatrix}
-1 + s - 2t &amp; -3 + p - 2q \\
1 - s &amp; 2 - p \\
s &amp; p \\
t &amp; q
\end{bmatrix} \qquad (s, t, p, q \in \mathbb{R})\text{。}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 是一个 <span class="tex-math">n</span> 阶矩阵，证明存在非零多项式 <span class="tex-math">f(x) \in \mathbb{F}[x]</span> 使得 <span class="tex-math">f(A) = O</span>。</p>
<p><strong>【解答】</strong> <strong>证明：</strong>全体 <span class="tex-math">n</span> 阶矩阵组成线性空间 <span class="tex-math">\mathbb{F}^{n \times n}</span>，其维数为 <span class="tex-math">n^2</span>。考虑其中的 <span class="tex-math">n^2 + 1</span> 个矩阵 <span class="tex-math">I, A, A^2, \dots, A^{n^2}</span>。由于矩阵个数多于空间维数，这 <span class="tex-math">n^2 + 1</span> 个矩阵必线性相关，因此存在不全为零的 <span class="tex-math">c_0, c_1, \dots, c_{n^2} \in \mathbb{F}</span>，使得 <span class="tex-math">c_0 I + c_1 A + c_2 A^2 + \cdots + c_{n^2} A^{n^2} = O</span>。</p>
<p>令 <span class="tex-math">f(x) = c_0 + c_1 x + c_2 x^2 + \cdots + c_{n^2} x^{n^2}</span>，则 <span class="tex-math">f(x)</span> 是非零多项式，且 <span class="tex-math">f(A) = O</span>。证毕。</p>
</dd>
</dl>
<h2 class="unnumbered" id="五12">五、（<span class="tex-math">12'</span>）</h2>
<p>证明：分块矩阵 <span class="tex-math">\operatorname{rank}\begin{bmatrix} A &amp; O \\ C &amp; B \end{bmatrix} \ge \operatorname{rank}(A) + \operatorname{rank}(B)</span>，等号成立当且仅当存在矩阵 <span class="tex-math">D, E</span> 使得 <span class="tex-math">C = DA + BE</span>。</p>
<p><strong>【解答】</strong> <strong>解：</strong>设 <span class="tex-math">\operatorname{rank}(A) = r</span>，<span class="tex-math">\operatorname{rank}(B) = s</span>。取可逆矩阵 <span class="tex-math">P_A, Q_A, P_B, Q_B</span>，使得 <span class="tex-math tex-display">P_A A Q_A = \begin{bmatrix} I_r &amp; O \\ O &amp; O \end{bmatrix},\qquad P_B B Q_B = \begin{bmatrix} I_s &amp; O \\ O &amp; O \end{bmatrix}\text{。}</span> 记 <span class="tex-math tex-display">A' = P_A A Q_A = \begin{bmatrix} I_r &amp; O \\ O &amp; O \end{bmatrix},\quad
B' = P_B B Q_B = \begin{bmatrix} I_s &amp; O \\ O &amp; O \end{bmatrix},\quad
C' = P_B C Q_A = \begin{bmatrix} C_{11} &amp; C_{12} \\ C_{21} &amp; C_{22} \end{bmatrix}\text{。}</span> 则 <span class="tex-math tex-display">\operatorname{rank}\begin{bmatrix} A &amp; O \\ C &amp; B \end{bmatrix} = \operatorname{rank}\!\left(\begin{bmatrix} P_A &amp; O \\ O &amp; P_B \end{bmatrix}\begin{bmatrix} A &amp; O \\ C &amp; B \end{bmatrix}\begin{bmatrix} Q_A &amp; O \\ O &amp; Q_B \end{bmatrix}\right) = \operatorname{rank}\begin{bmatrix} A' &amp; O \\ C' &amp; B' \end{bmatrix}\text{。}</span> 把右端矩阵按分块写开，即 <span class="tex-math tex-display">\begin{bmatrix} A' &amp; O \\ C' &amp; B' \end{bmatrix} = \begin{bmatrix}
I_r &amp; O &amp; O &amp; O \\
O &amp; O &amp; O &amp; O \\
C_{11} &amp; C_{12} &amp; I_s &amp; O \\
C_{21} &amp; C_{22} &amp; O &amp; O
\end{bmatrix}\text{。}</span> 对它作初等变换：先用第一块行消去 <span class="tex-math">C_{11}, C_{21}</span>，再交换第 <span class="tex-math">2, 3</span> 块列，交换第 <span class="tex-math">2, 3</span> 块行，最后用第二块列消去 <span class="tex-math">C_{12}</span>，可化为 <span class="tex-math tex-display">\begin{bmatrix}
I_r &amp; O &amp; O &amp; O \\
O &amp; I_s &amp; O &amp; O \\
O &amp; O &amp; O &amp; O \\
O &amp; O &amp; C_{22} &amp; O
\end{bmatrix}\text{。}</span> 因此 <span class="tex-math">\operatorname{rank}\begin{bmatrix} A &amp; O \\ C &amp; B \end{bmatrix} = r + s + \operatorname{rank}(C_{22}) \ge r + s = \operatorname{rank}(A) + \operatorname{rank}(B)</span>。</p>
<p>于是等号成立当且仅当 <span class="tex-math">C_{22} = O</span>。</p>
<p><strong>先证充分性。</strong>若存在矩阵 <span class="tex-math">D, E</span> 使 <span class="tex-math">C = DA + BE</span>，则 <span class="tex-math tex-display">\begin{bmatrix} I &amp; O \\ -D &amp; I \end{bmatrix}\begin{bmatrix} A &amp; O \\ C &amp; B \end{bmatrix}\begin{bmatrix} I &amp; O \\ -E &amp; I \end{bmatrix} = \begin{bmatrix} A &amp; O \\ O &amp; B \end{bmatrix},</span> 故 <span class="tex-math tex-display">\operatorname{rank}\begin{bmatrix} A &amp; O \\ C &amp; B \end{bmatrix} = \operatorname{rank}(A) + \operatorname{rank}(B)\text{。}</span></p>
<p><strong>再证必要性。</strong>若等号成立，则 <span class="tex-math">C_{22} = O</span>。此时取 <span class="tex-math tex-display">D' = \begin{bmatrix} C_{11} &amp; O \\ C_{21} &amp; O \end{bmatrix},\qquad E' = \begin{bmatrix} O &amp; C_{12} \\ O &amp; O \end{bmatrix},</span> 便有 <span class="tex-math">C' = D' A' + B' E'</span>。代回原矩阵，得 <span class="tex-math tex-display">P_B C Q_A = D' P_A A Q_A + P_B B Q_B E'\text{。}</span> 左右分别乘 <span class="tex-math">P_B^{-1}</span> 与 <span class="tex-math">Q_A^{-1}</span>，即得 <span class="tex-math tex-display">C = (P_B^{-1} D' P_A) A + B (Q_B E' Q_A^{-1})\text{。}</span> 记 <span class="tex-math">D = P_B^{-1} D' P_A</span>，<span class="tex-math">E = Q_B E' Q_A^{-1}</span>，则 <span class="tex-math">C = DA + BE</span>。必要性得证。</p>
<p><strong>综上，</strong><span class="tex-math">\operatorname{rank}\begin{bmatrix} A &amp; O \\ C &amp; B \end{bmatrix} \ge \operatorname{rank}(A) + \operatorname{rank}(B)</span>，且等号成立当且仅当存在矩阵 <span class="tex-math">D, E</span> 使得 <span class="tex-math">C = DA + BE</span>。证毕。</p>
<h2 class="unnumbered" id="六4-4-0">六、（<span class="tex-math">4' + 4' + 0'</span>）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明：如果 <span class="tex-math">A</span> 是对称矩阵，则对 <span class="tex-math">\forall x \in \mathbb{R}^n</span>，<span class="tex-math">Ax = 0</span> 当且仅当 <span class="tex-math">A^2 x = 0</span>。</p>
<p><strong>【解答】</strong> <strong>证明：</strong><span class="tex-math">Ax = 0 \Rightarrow A^2 x = 0</span> 显然成立。反过来，若 <span class="tex-math">A^2 x = 0</span>，则由于 <span class="tex-math">A</span> 是对称矩阵，有 <span class="tex-math">0 = x^\top A^2 x = x^\top A^\top A x = (Ax)^\top (Ax)</span>，而 <span class="tex-math">(Ax)^\top (Ax)</span> 是各分量平方和，只能在 <span class="tex-math">Ax = 0</span> 时等于 <span class="tex-math">0</span>。故 <span class="tex-math">A^2 x = 0 \Rightarrow Ax = 0</span>，从而 <span class="tex-math">Ax = 0</span> 当且仅当 <span class="tex-math">A^2 x = 0</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>证明：如果 <span class="tex-math">A</span> 是对称矩阵，则对 <span class="tex-math">\forall n \in \mathbb{N}</span>，<span class="tex-math">\operatorname{rank}(A^n) = \operatorname{rank}(A)</span>。</p>
<p><strong>【解答】</strong> <strong>证明：</strong>设 <span class="tex-math">A</span> 是 <span class="tex-math">m</span> 阶对称矩阵。先证对任意 <span class="tex-math">k \in \mathbb{N}</span>，都有 <span class="tex-math">\ker(A^k) = \ker(A)</span>。显然 <span class="tex-math">\ker(A) \subseteq \ker(A^k)</span>。下面证明反包含。</p>
<p>对 <span class="tex-math">k</span> 作归纳。<span class="tex-math">k = 1</span> 时显然成立。设 <span class="tex-math">\ker(A^k) = \ker(A)</span> 已成立。若 <span class="tex-math">A^{k+1} x = 0</span>，令 <span class="tex-math">y = Ax</span>，则 <span class="tex-math">A^k y = 0</span>，由归纳假设得 <span class="tex-math">y \in \ker(A)</span>，即 <span class="tex-math">A^2 x = 0</span>。再由第 <span class="tex-math">1</span> 题可知 <span class="tex-math">Ax = 0</span>，故 <span class="tex-math">x \in \ker(A)</span>。所以 <span class="tex-math">\ker(A^{k+1}) \subseteq \ker(A)</span>，从而 <span class="tex-math">\ker(A^{k+1}) = \ker(A)</span>。</p>
<p>因此对任意 <span class="tex-math">k \in \mathbb{N}</span>，都有 <span class="tex-math">\ker(A^k) = \ker(A)</span>。由秩-零度定理，<span class="tex-math">\operatorname{rank}(A^k) = m - \dim\ker(A^k) = m - \dim\ker(A) = \operatorname{rank}(A)</span>。</p>
<p><strong>补充思路 1：</strong>由第 <span class="tex-math">1</span> 题知齐次方程组 <span class="tex-math">Ax = 0</span> 与 <span class="tex-math">A^2 x = 0</span> 同解，因此这两个方程组的基础解系所含向量个数相同。由秩-零度定理可得 <span class="tex-math">\operatorname{rank}(A) = \operatorname{rank}(A^2)</span>。又因为 <span class="tex-math">A</span> 对称，所以 <span class="tex-math">A^2, A^4, \dots</span> 也都对称，对第 <span class="tex-math">1</span> 题反复应用于 <span class="tex-math">A, A^2, A^4, \dots</span>，可得 <span class="tex-math tex-display">\operatorname{rank}(A) = \operatorname{rank}(A^2) = \operatorname{rank}(A^4) = \cdots = \operatorname{rank}(A^{2^s}) \qquad (s \ge 0)\text{。}</span> 另一方面，对任意正整数 <span class="tex-math">p &lt; q</span>，有 <span class="tex-math">A^q = A^p A^{q-p}</span>，故 <span class="tex-math">\operatorname{rank}(A^q) \le \operatorname{rank}(A^p)</span>，所以数列 <span class="tex-math">\operatorname{rank}(A), \operatorname{rank}(A^2), \operatorname{rank}(A^3), \dots</span> 单调不增。对任意 <span class="tex-math">n \in \mathbb{N}</span>，取 <span class="tex-math">s</span> 使 <span class="tex-math">2^s \ge n</span>，则 <span class="tex-math tex-display">\operatorname{rank}(A) \ge \operatorname{rank}(A^n) \ge \operatorname{rank}(A^{2^s}) = \operatorname{rank}(A),</span> 从而 <span class="tex-math">\operatorname{rank}(A^n) = \operatorname{rank}(A)</span>。</p>
<p><strong>补充思路 2：</strong>先由第 <span class="tex-math">1</span> 题知齐次方程组 <span class="tex-math">Ax = 0</span> 与 <span class="tex-math">A^2 x = 0</span> 同解，于是由秩-零度定理得 <span class="tex-math">\operatorname{rank}(A) = \operatorname{rank}(A^2)</span>。再证一般结论：若 <span class="tex-math">\operatorname{rank}(A^n) = \operatorname{rank}(A^{n+1})</span>，则对一切 <span class="tex-math">m &gt; n</span>，都有 <span class="tex-math">\operatorname{rank}(A^m) = \operatorname{rank}(A^n)</span>。</p>
<p>事实上，由 Frobenius 秩不等式 <span class="tex-math tex-display">\operatorname{rank}(XY) + \operatorname{rank}(YZ) \le \operatorname{rank}(Y) + \operatorname{rank}(XYZ),</span> 取 <span class="tex-math">X = A</span>，<span class="tex-math">Y = A^n</span>，<span class="tex-math">Z = A</span>，得 <span class="tex-math tex-display">2\operatorname{rank}(A^{n+1}) \le \operatorname{rank}(A^n) + \operatorname{rank}(A^{n+2})\text{。}</span> 若 <span class="tex-math">\operatorname{rank}(A^n) = \operatorname{rank}(A^{n+1})</span>，则上式化为 <span class="tex-math tex-display">\operatorname{rank}(A^{n+1}) \le \operatorname{rank}(A^{n+2})\text{。}</span> 而幂次增加时秩不增，即 <span class="tex-math">\operatorname{rank}(A^{n+2}) \le \operatorname{rank}(A^{n+1})</span>，所以 <span class="tex-math tex-display">\operatorname{rank}(A^{n+2}) = \operatorname{rank}(A^{n+1})\text{。}</span> 再把同样论证依次用于 <span class="tex-math">A^{n+1}, A^{n+2}</span>，便可归纳得到对任意 <span class="tex-math">m &gt; n</span>，都有 <span class="tex-math">\operatorname{rank}(A^m) = \operatorname{rank}(A^n)</span>。现在取 <span class="tex-math">n = 1</span>，便知对任意 <span class="tex-math">m \ge 1</span>，都有 <span class="tex-math">\operatorname{rank}(A^m) = \operatorname{rank}(A)</span>。</p>
<p><strong>补充思路 3（正交对角化）：</strong>由于 <span class="tex-math">A</span> 是实对称矩阵，所以存在正交矩阵 <span class="tex-math">Q</span>，使得 <span class="tex-math tex-display">A = Q\operatorname{diag}(\lambda_1, \lambda_2, \dots, \lambda_m)Q^\top\text{。}</span> 从而 <span class="tex-math tex-display">A^n = Q\operatorname{diag}(\lambda_1^n, \lambda_2^n, \dots, \lambda_m^n)Q^\top\text{。}</span> 又因为正交相似变换不改变矩阵的秩，所以 <span class="tex-math tex-display">\operatorname{rank}(A) = \operatorname{rank}\operatorname{diag}(\lambda_1, \lambda_2, \dots, \lambda_m),\qquad \operatorname{rank}(A^n) = \operatorname{rank}\operatorname{diag}(\lambda_1^n, \lambda_2^n, \dots, \lambda_m^n)\text{。}</span> 而对任意 <span class="tex-math">i</span>，都有 <span class="tex-math">\lambda_i^n = 0 \Longleftrightarrow \lambda_i = 0</span>。因此对角矩阵 <span class="tex-math">\operatorname{diag}(\lambda_1, \dots, \lambda_m)</span> 与 <span class="tex-math">\operatorname{diag}(\lambda_1^n, \dots, \lambda_m^n)</span> 的非零对角元个数相同，于是它们的秩相同。故 <span class="tex-math">\operatorname{rank}(A^n) = \operatorname{rank}(A)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>证明：如果 <span class="tex-math">A</span> 是反对称矩阵，则 <span class="tex-math">\operatorname{rank}(A)</span> 是偶数。</p>
<p><strong>【解答】</strong> <strong>证明：</strong>对反对称矩阵 <span class="tex-math">A</span> 的阶数 <span class="tex-math">n</span> 作归纳。</p>
<p>当 <span class="tex-math">n = 1</span> 时，反对称矩阵只能是零矩阵，故其秩为 <span class="tex-math">0</span>，是偶数，命题成立。当 <span class="tex-math">n = 2</span> 时，任意 <span class="tex-math">2</span> 阶反对称矩阵都可以写成 <span class="tex-math">\begin{bmatrix} 0 &amp; a \\ -a &amp; 0 \end{bmatrix}</span> 的形式，其中 <span class="tex-math">a \in \mathbb{F}</span>。当 <span class="tex-math">a = 0</span> 时，秩为 <span class="tex-math">0</span>；当 <span class="tex-math">a \ne 0</span> 时，秩为 <span class="tex-math">2</span>。因此 <span class="tex-math">2</span> 阶反对称矩阵的秩也是偶数，命题成立。</p>
<p>设对所有 <span class="tex-math">n - 2</span> 阶反对称矩阵命题成立，下面证明 <span class="tex-math">n</span> 阶情形。</p>
<p>若 <span class="tex-math">A = O</span>，则 <span class="tex-math">\operatorname{rank}(A) = 0</span>，结论成立。若 <span class="tex-math">A \ne O</span>，则 <span class="tex-math">A</span> 中存在非零元素。又因为 <span class="tex-math">A</span> 是反对称矩阵，所以对角元满足 <span class="tex-math">a_{ii} = -a_{ii}</span>，从而 <span class="tex-math">a_{ii} = 0</span>。因此这个非零元素必在非对角线上。设 <span class="tex-math">a_{ij} \ne 0</span>，其中 <span class="tex-math">i \ne j</span>。</p>
<p>同时交换第 <span class="tex-math">1</span> 行与第 <span class="tex-math">i</span> 行、第 <span class="tex-math">2</span> 行与第 <span class="tex-math">j</span> 行，并同时作对应的列交换。这样的变换可写成 <span class="tex-math">PAP^\top</span> 的形式，其中 <span class="tex-math">P</span> 是置换矩阵，因此既保持反对称性，又不改变矩阵的秩。不妨仍记变换后的矩阵为 <span class="tex-math">A</span>。此时矩阵左上角形成一个 <span class="tex-math">2 \times 2</span> 的反对称分块 <span class="tex-math">A_1 = \begin{bmatrix} 0 &amp; a \\ -a &amp; 0 \end{bmatrix}</span>，其中 <span class="tex-math">a \ne 0</span>。由于 <span class="tex-math">\det(A_1) = a^2 \ne 0</span>，所以 <span class="tex-math">A_1</span> 可逆。</p>
<p>把 <span class="tex-math">A</span> 分块写成 <span class="tex-math">A = \begin{bmatrix} A_1 &amp; B \\ -B^\top &amp; C \end{bmatrix}</span>。取分块可逆矩阵 <span class="tex-math tex-display">L = \begin{bmatrix} I_2 &amp; O \\ B^\top A_1^{-1} &amp; I_{n-2} \end{bmatrix},\qquad R = \begin{bmatrix} I_2 &amp; -A_1^{-1} B \\ O &amp; I_{n-2} \end{bmatrix},</span> 则直接计算得 <span class="tex-math tex-display">LAR = \begin{bmatrix} A_1 &amp; O \\ O &amp; C' \end{bmatrix},\quad \text{其中}\, C' = C + B^\top A_1^{-1} B\text{。}</span> 因为 <span class="tex-math">L, R</span> 都可逆，所以秩不变，从而 <span class="tex-math">\operatorname{rank}(A) = \operatorname{rank}(A_1) + \operatorname{rank}(C') = 2 + \operatorname{rank}(C')</span>。又因为 <span class="tex-math">A_1^\top = -A_1</span>，故 <span class="tex-math">(A_1^{-1})^\top = -A_1^{-1}</span>，于是 <span class="tex-math tex-display">(C')^\top = C^\top + (B^\top A_1^{-1} B)^\top = -C - B^\top A_1^{-1} B = -C',</span> 所以 <span class="tex-math">C'</span> 仍是反对称矩阵。由归纳假设，<span class="tex-math">\operatorname{rank}(C')</span> 是偶数，因此 <span class="tex-math">\operatorname{rank}(A) = 2 + \operatorname{rank}(C')</span> 也是偶数。</p>
<p>综上，任意反对称矩阵的秩都是偶数。证毕。</p>
</dd>
</dl>
</div>
