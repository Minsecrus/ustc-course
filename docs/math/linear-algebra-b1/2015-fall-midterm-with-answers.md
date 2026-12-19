---
title: "2015 年秋季学期线性代数 B1 期中试卷及参考解答"
---

# 2015 年秋季学期线性代数 B1 期中试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2015-fall-midterm) / [答案](/math/linear-algebra-b1/2015-fall-midterm-answers) / **试题+答案** · [下载 PDF（78 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2015-fall-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2015-fall-midterm/2015-fall-midterm.tex)

</div>

## 一、填空题（每题 4 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>点 <span class="tex-math">(1, -2, 3)</span> 到平面 <span class="tex-math">2x - 2y + z - 6 = 0</span> 的距离为 <span class="blank"></span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">1</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>方程 <span class="tex-math">\dfrac{x^2}{4} - y^2 + \dfrac{z^2}{4} = -1</span> 所表示的曲面为 <span class="blank"></span>．</p>
<p><strong>【解答】</strong> 双叶双曲面．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>若 <span class="tex-math">n</span> 阶方阵 <span class="tex-math">A</span> 满足 <span class="tex-math">A^2 + 2A - I = 0</span>，则 <span class="tex-math">A^{-1} = \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">A + 2I</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>若 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 &amp; 2 \\ 0 &amp; 1 &amp; -1 \\ 0 &amp; 0 &amp; 1 \end{pmatrix}</span>，则 <span class="tex-math">A^{2015} = \underline{\hspace{3cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\begin{pmatrix} 1 &amp; 0 &amp; 4030 \\ 0 &amp; 1 &amp; -2015 \\ 0 &amp; 0 &amp; 1 \end{pmatrix}</span>．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>若 <span class="tex-math">A</span> 为 <span class="tex-math">3</span> 阶方阵，且 <span class="tex-math">|A| = 2</span>，则 <span class="tex-math">|8A^{-1} - 3A^*| = \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">4</span>．（由 <span class="tex-math">8A^{-1} - 3A^* = \left(\dfrac{8}{|A|} - 3\right) A^* = A^*</span>．）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">\begin{vmatrix} a_1 &amp; 0 &amp; 0 &amp; b_1 \\ 0 &amp; a_2 &amp; b_2 &amp; 0 \\ 0 &amp; b_3 &amp; a_3 &amp; 0 \\ b_4 &amp; 0 &amp; 0 &amp; a_4 \end{vmatrix} = \underline{\hspace{3.5cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">(a_1 a_4 - b_1 b_4)(a_2 a_3 - b_2 b_3)</span>．</p>
</dd>
</dl>
</div>

## 二、判断题（每题 5 分，共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">(\vec{a} + \vec{b}) \times (\vec{a} + \vec{b}) = \vec{a} \times \vec{a} + 2\vec{a} \times \vec{b} + \vec{b} \times \vec{b}</span>．</p>
<p><strong>【解答】</strong> 错（交叉项 <span class="tex-math">\vec{a} \times \vec{b} + \vec{b} \times \vec{a} = \vec{0}</span>，而非 <span class="tex-math">2\vec{a} \times \vec{b}</span>）．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若 <span class="tex-math">A, B</span> 均为 <span class="tex-math">n</span> 阶对称阵，则 <span class="tex-math">AB</span> 为对称阵的充要条件为 <span class="tex-math">AB = BA</span>．</p>
<p><strong>【解答】</strong> 对．因为 <span class="tex-math">(AB)^T = B^T A^T = BA</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>线性方程组 <span class="tex-math">Ax = b</span> 有唯一解的充要条件是 <span class="tex-math">Ax = 0</span> 只有零解．</p>
<p><strong>【解答】</strong> 对．<span class="exam-errata">（勘误：题干未明确 <span class="tex-math">A</span> 为方阵；若 <span class="tex-math">A</span> 非方阵，仅由 <span class="tex-math">Ax=0</span> 只有零解不能保证 <span class="tex-math">Ax=b</span> 有解）</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>若 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 分别为 <span class="tex-math">m \times n</span> 和 <span class="tex-math">n \times m</span> 矩阵，则有 <span class="tex-math">\operatorname{tr} AB = \operatorname{tr} BA</span>．</p>
<p><strong>【解答】</strong> 对．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>若 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 分别为 <span class="tex-math">m \times n</span> 和 <span class="tex-math">n \times m</span> 矩阵，则有 <span class="tex-math">\operatorname{rank}AB = \operatorname{rank}BA</span>．</p>
<p><strong>【解答】</strong> 错．</p>
</dd>
</dl>
</div>

## 三、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（6 分）设平面 <span class="tex-math">\pi</span> 过点 <span class="tex-math">(1, 2, 3)</span>，且在三个坐标轴上的截距相等，求平面 <span class="tex-math">\pi</span> 的方程．</p>
<p><strong>【解答】</strong> 设平面方程为 <span class="tex-math">ax + ay + az - b = 0</span>．代入 <span class="tex-math">(1, 2, 3)</span> 得 <span class="tex-math">6a = b</span>，故平面方程为 <span class="tex-math">x + y + z - 6 = 0</span>．<span class="exam-errata">（勘误：未讨论截距为 <span class="tex-math">0</span> 的情形）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（12 分）已知点 <span class="tex-math">O(0, 0, 0),\, A(1, -1, 2),\, B(3, 3, 1),\, C(3, 1, 3)</span>．求：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><span class="tex-math">\overrightarrow{AB}</span> 的方向余弦；</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p><span class="tex-math">\triangle ABC</span> 的面积；</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>四面体 <span class="tex-math">OABC</span> 的体积．</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><span class="tex-math">\overrightarrow{AB} = (2, 4, -1)</span>，故方向余弦为 <span class="tex-math">\left(\dfrac{2}{\sqrt{21}},\, \dfrac{4}{\sqrt{21}},\, -\dfrac{1}{\sqrt{21}}\right)</span>．</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p><span class="tex-math">\overrightarrow{AC} = (2, 2, 1)</span>，<span class="tex-math">\vec{S} = \dfrac{1}{2}\overrightarrow{AB} \times \overrightarrow{AC} = (3, -2, -2)</span>，故 <span class="tex-math">S = \sqrt{17}</span>．</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p><span class="tex-math">V = \dfrac{1}{3}\vec{S} \cdot \overrightarrow{AO} = 1</span>．<span class="exam-errata">（勘误：按向量点积算得 <span class="tex-math">\frac{1}{3}|\vec{S}\cdot\overrightarrow{AO}|=\frac{1}{3}</span>）</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（9 分）问 <span class="tex-math">a</span> 为何值时， <span class="tex-math tex-display">\begin{cases}
2x_1 - x_2 + x_3 + x_4 = 1, \\
x_1 + 2x_2 - x_3 + 4x_4 = 2, \\
2x_1 + 9x_2 - 5x_3 + 15x_4 = a
\end{cases}</span> 有解？并求其所有解．</p>
<p><strong>【解答】</strong> 对增广矩阵作初等行变换： <span class="tex-math tex-display">\begin{pmatrix}
2 &amp; -1 &amp; 1 &amp; 1 &amp; 1 \\
1 &amp; 2 &amp; -1 &amp; 4 &amp; 2 \\
2 &amp; 9 &amp; -5 &amp; 15 &amp; a
\end{pmatrix}
\sim
\begin{pmatrix}
1 &amp; 2 &amp; -1 &amp; 4 &amp; 2 \\
0 &amp; -5 &amp; 3 &amp; -7 &amp; -3 \\
0 &amp; 10 &amp; -6 &amp; 14 &amp; a - 1
\end{pmatrix}.</span> 有解当且仅当 <span class="tex-math">a - 1 = -2 \cdot (-3) = 6</span>，即 <span class="tex-math">a = 7</span>．此时 <span class="tex-math tex-display">x_2 = \frac{1}{5}(3x_3 - 7x_4 + 3),</span> <span class="tex-math tex-display">x_1 = -2x_2 + x_3 - 4x_4 + 2 = -\frac{1}{5}x_3 - \frac{7}{5}x_4 + \frac{4}{5}.</span> <span class="exam-errata">（勘误：<span class="tex-math">x_4</span> 系数应为 <span class="tex-math">-\frac{6}{5}</span>）</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（10 分）已知 <span class="tex-math">3</span> 阶矩阵 <span class="tex-math">A</span> 的伴随矩阵 <span class="tex-math">A^* = \begin{pmatrix} -5 &amp; 2 &amp; -1 \\ 10 &amp; -2 &amp; 2 \\ 7 &amp; -2 &amp; 1 \end{pmatrix}</span>，求 <span class="tex-math">A</span>．</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">|A^*| \to |A| \to A^{-1} \to A</span>．算得 <span class="tex-math">|A^*| = 4</span>，取 <span class="tex-math">|A| = 2</span><span class="exam-errata">（勘误：未讨论 <span class="tex-math">|A| = -2</span> 的情形）</span>，则 <span class="tex-math tex-display">A^{-1} = \begin{pmatrix}
-\frac{5}{2} &amp; 1 &amp; -\frac{1}{2} \\
5 &amp; -1 &amp; 1 \\
\frac{7}{2} &amp; -1 &amp; \frac{1}{2}
\end{pmatrix}.</span> 对 <span class="tex-math">(A^{-1} \mid I)</span> 作初等行变换： <span class="tex-math tex-display">\begin{align*}
\begin{pmatrix}
-\frac{5}{2} &amp; 1 &amp; -\frac{1}{2} &amp; 1 &amp; 0 &amp; 0 \\
5 &amp; -1 &amp; 1 &amp; 0 &amp; 1 &amp; 0 \\
\frac{7}{2} &amp; -1 &amp; \frac{1}{2} &amp; 0 &amp; 0 &amp; 1
\end{pmatrix}
&amp;\sim
\begin{pmatrix}
1 &amp; -\frac{2}{5} &amp; \frac{1}{5} &amp; -\frac{2}{5} &amp; 0 &amp; 0 \\
0 &amp; 1 &amp; 0 &amp; 2 &amp; 1 &amp; 0 \\
0 &amp; \frac{2}{5} &amp; -\frac{1}{5} &amp; \frac{7}{5} &amp; 0 &amp; 1
\end{pmatrix} \\
&amp;\sim
\begin{pmatrix}
1 &amp; 0 &amp; 0 &amp; 1 &amp; 0 &amp; 1 \\
0 &amp; 1 &amp; 0 &amp; 2 &amp; 1 &amp; 0 \\
0 &amp; 0 &amp; -\frac{1}{5} &amp; \frac{3}{5} &amp; -\frac{2}{5} &amp; 1
\end{pmatrix}
\sim
\begin{pmatrix}
1 &amp; 0 &amp; 0 &amp; 1 &amp; 0 &amp; 1 \\
0 &amp; 1 &amp; 0 &amp; 2 &amp; 1 &amp; 0 \\
0 &amp; 0 &amp; 1 &amp; -3 &amp; 2 &amp; -5
\end{pmatrix}.
\end{align*}</span> 故 <span class="tex-math tex-display">A = \begin{pmatrix} 1 &amp; 0 &amp; 1 \\ 2 &amp; 1 &amp; 0 \\ -3 &amp; 2 &amp; -5 \end{pmatrix}.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">n</span> 阶方阵 <span class="tex-math">A = \begin{pmatrix} a &amp; b &amp; \cdots &amp; b \\ b &amp; a &amp; \cdots &amp; b \\ \vdots &amp; \vdots &amp; \ddots &amp; \vdots \\ b &amp; b &amp; \cdots &amp; a \end{pmatrix}</span>，求：(i) <span class="tex-math">\det A</span>；(ii) <span class="tex-math">\operatorname{rank}A</span>．</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">A</span> 作初等变换： <span class="tex-math tex-display">\begin{align*}
\begin{pmatrix}
a &amp; b &amp; \cdots &amp; b \\
b &amp; a &amp; \cdots &amp; b \\
\vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
b &amp; b &amp; \cdots &amp; a
\end{pmatrix}
&amp;\sim
\begin{pmatrix}
a &amp; b &amp; \cdots &amp; b &amp; b \\
b - a &amp; a - b &amp; &amp; &amp; \\
 &amp; b - a &amp; a - b &amp; &amp; \\
 &amp; &amp; \ddots &amp; \ddots &amp; \\
 &amp; &amp; &amp; b - a &amp; a - b
\end{pmatrix} \\
&amp;\sim
\begin{pmatrix}
a + (n - 1)b &amp; (n - 1)b &amp; \cdots &amp; 2b &amp; b \\
 &amp; a - b &amp; &amp; &amp; \\
 &amp; &amp; \ddots &amp; &amp; \\
 &amp; &amp; &amp; a - b &amp; \\
 &amp; &amp; &amp; &amp; a - b
\end{pmatrix}.
\end{align*}</span> 故：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><span class="tex-math">\det A = [a + (n - 1)b](a - b)^{n-1}</span>．</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p><span class="tex-math tex-display">\operatorname{rank}A = \begin{cases}
0, &amp; a = b = 0, \\
1, &amp; a = b \neq 0, \\
n - 1, &amp; a \neq b \text{ 且 } a = -(n - 1)b, \\
n, &amp; a \neq b \text{ 且 } a \neq -(n - 1)b.
\end{cases}</span></p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">A</span> 为 <span class="tex-math">n</span> 阶方阵，<span class="tex-math">I</span> 为 <span class="tex-math">n</span> 阶单位阵．</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>证明：<span class="tex-math">\operatorname{rank}A + \operatorname{rank}(A + I) \geqslant n</span>；</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>试给出等号成立的条件，并证明之．</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><span class="tex-math tex-display">\operatorname{rank}A + \operatorname{rank}(A + I) = \operatorname{rank}\begin{pmatrix} A &amp; \\ &amp; A + I \end{pmatrix}
= \operatorname{rank}\begin{pmatrix} A &amp; A \\ &amp; A + I \end{pmatrix}
= \operatorname{rank}\begin{pmatrix} A &amp; A \\ -A &amp; I \end{pmatrix}
\geqslant \operatorname{rank}I = n.</span></p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
\operatorname{rank}\begin{pmatrix} A &amp; A \\ -A &amp; I \end{pmatrix}
&amp;= \operatorname{rank}\begin{pmatrix} A^2 + A &amp; A \\ &amp; I \end{pmatrix} \\
&amp;= \operatorname{rank}\begin{pmatrix} A^2 + A &amp; \\ &amp; I \end{pmatrix}
\geqslant \operatorname{rank}I = n.
\end{align*}</span> <span class="exam-errata">（勘误：第二行矩阵右上角应为 <span class="tex-math">O</span>）</span> 取等号当且仅当 <span class="tex-math">A^2 + A = 0</span>，即等价于存在可逆矩阵 <span class="tex-math">P</span> 使得 <span class="tex-math">A = P^{-1}\begin{pmatrix} -I_r &amp; O \\ O &amp; O \end{pmatrix} P</span>．</p>
<p>（原注：当 <span class="tex-math">\operatorname{rank}A = r,\, \operatorname{rank}(A + I) = n - r</span> 时，<span class="tex-math">Ax = 0</span> 的解空间 <span class="tex-math">\dim V_1 = n - r \implies \lambda_1 = 0</span> 对应有 <span class="tex-math">n - r</span> 个线性无关特征向量；<span class="tex-math">(A + I)x = 0</span> 的解空间 <span class="tex-math">\dim V_2 = n - (n - r) = r \implies \lambda_2 = -1</span> 对应有 <span class="tex-math">r</span> 个特征向量 <span class="tex-math">\implies A</span> 可相似于上三角阵（对角元为 <span class="tex-math">-1</span> 或 <span class="tex-math">0</span>）．）<span class="exam-errata">（勘误：原注作“可相似于上三角阵”，实际 <span class="tex-math">A</span> 可相似对角化）</span></p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（10 分）计算 Vandermonde 行列式 <span class="tex-math">V_n(a_1, \cdots, a_n) = \begin{vmatrix} 1 &amp; a_1 &amp; \cdots &amp; a_1^{n-1} \\ 1 &amp; a_2 &amp; \cdots &amp; a_2^{n-1} \\ \vdots &amp; \vdots &amp; \ddots &amp; \vdots \\ 1 &amp; a_n &amp; \cdots &amp; a_n^{n-1} \end{vmatrix}</span>．</p>
<p><strong>【解答】</strong> 从右往左将每一列减去前一列的 <span class="tex-math">a_n</span> 倍，并按第 <span class="tex-math">n</span> 行展开： <span class="tex-math tex-display">\begin{align*}
V_n(a_1, \cdots, a_n)
&amp;= \begin{vmatrix}
1 &amp; a_1 - a_n &amp; \cdots &amp; a_1^{n-2}(a_1 - a_n) \\
1 &amp; a_2 - a_n &amp; \cdots &amp; a_2^{n-2}(a_2 - a_n) \\
\vdots &amp; \vdots &amp; &amp; \vdots \\
1 &amp; 0 &amp; \cdots &amp; 0
\end{vmatrix} \\
&amp;= (-1)^{1+n}(a_1 - a_n)(a_2 - a_n)\cdots(a_{n-1} - a_n)
\begin{vmatrix}
1 &amp; a_1 &amp; \cdots &amp; a_1^{n-2} \\
1 &amp; a_2 &amp; \cdots &amp; a_2^{n-2} \\
\vdots &amp; \vdots &amp; &amp; \vdots \\
1 &amp; a_{n-1} &amp; \cdots &amp; a_{n-1}^{n-2}
\end{vmatrix} \\
&amp;= \prod_{i=1}^{n-1}(a_n - a_i) V_{n-1}(a_1, \cdots, a_{n-1}) \\
&amp;= \prod_{1 \le i &lt; j \le n}(a_j - a_i).
\end{align*}</span></p>
</dd>
</dl>
</div>
