---
title: "2025 年春季学期线性代数 B1 期中试卷及参考解答"
---

# 2025 年春季学期线性代数 B1 期中试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2025-spring-midterm) / [答案](/math/linear-algebra-b1/2025-spring-midterm-answers) / **试题+答案** · [下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2025-spring-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2025-spring-midterm/2025-spring-midterm.tex)

</div>

## 一、【每小题 5 分，共 30 分】填空题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\begin{pmatrix} 2 &amp; 1 &amp; -1 \\ -4 &amp; -2 &amp; 2 \\ 2 &amp; 1 &amp; -1 \end{pmatrix}^{100} = \underline{\hspace{3.2cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\begin{pmatrix} -2 &amp; -1 &amp; 1 \\ 4 &amp; 2 &amp; -2 \\ -2 &amp; -1 &amp; 1 \end{pmatrix}</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha, \beta, \gamma</span> 为 <span class="tex-math">3</span> 维列向量．记矩阵 <span class="tex-math">A = \begin{pmatrix} \alpha &amp; \beta &amp; \gamma \end{pmatrix}</span>，<span class="tex-math">B = \begin{pmatrix} 3\alpha - \beta &amp; -\alpha + 2\beta - \gamma &amp; \beta + 2\gamma \end{pmatrix}</span>．若 <span class="tex-math">|A| = 3</span>，则 <span class="tex-math">|B| = \underline{\hspace{2.5cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">39</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知 <span class="tex-math">B, C</span> 是 <span class="tex-math">n</span> 阶可逆方阵，则 <span class="tex-math">\begin{pmatrix} A &amp; B \\ C &amp; O \end{pmatrix}^{-1} = \underline{\hspace{3.5cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\begin{pmatrix} O &amp; C^{-1} \\ B^{-1} &amp; -B^{-1}AC^{-1} \end{pmatrix}</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">V</span> 是任一线性空间．向量 <span class="tex-math">\xi</span> 在 <span class="tex-math">V</span> 的一组基 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 下的坐标为 <span class="tex-math">\begin{pmatrix} 2 &amp; -1 &amp; 3 \end{pmatrix}^{\mathrm{T}}</span>，则 <span class="tex-math">\xi</span> 在 <span class="tex-math">V</span> 的另一组基 <span class="tex-math">\alpha_1 + \alpha_2, \alpha_2 + \alpha_3, 2\alpha_1</span> 下的坐标为 <span class="tex-math">\underline{\hspace{3cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\begin{pmatrix} -4 &amp; 3 &amp; 3 \end{pmatrix}^{\mathrm{T}}</span>．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>将向量 <span class="tex-math">\beta = \begin{pmatrix} 8 \\ 1 \\ 23 \end{pmatrix}</span> 表示成 <span class="tex-math">\alpha_1 = \begin{pmatrix} 1 \\ -2 \\ 4 \end{pmatrix}</span>，<span class="tex-math">\alpha_2 = \begin{pmatrix} -1 \\ 3 \\ -5 \end{pmatrix}</span>，<span class="tex-math">\alpha_3 = \begin{pmatrix} 2 \\ 5 \\ 3 \end{pmatrix}</span> 的线性组合：<br />
<span class="tex-math">\underline{\hspace{5.5cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\beta = 3\alpha_1 - \alpha_2 + 2\alpha_3</span>．</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}_4[x]</span> 为实数域上次数不超过 <span class="tex-math">4</span> 的多项式全体，按照多项式的加法和数乘运算构成的线性空间．则集合 <span class="tex-math">V = \{f(x) \in \mathbb{R}_4[x] \mid f(i) = 0,\; (i = 1, 2, 3)\}</span> 构成 <span class="tex-math">\mathbb{R}_4[x]</span> 的子空间．写出 <span class="tex-math">V</span> 的一组基 <span class="tex-math">\underline{\hspace{5.5cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">(x - 1)(x - 2)(x - 3),\; x(x - 1)(x - 2)(x - 3)</span>．（此题答案不唯一）</p>
</dd>
</dl>
</div>

## 二、【每小题 5 分（判断正误 2 分，理由 3 分），共 20 分】判断题

<div class="exam-body" v-pre>
<p>判断下列命题是否正确，并简要说明理由或举出反例．</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对任意 <span class="tex-math">m \times n</span> 矩阵 <span class="tex-math">A</span>，总存在 <span class="tex-math">n \times m</span> 矩阵 <span class="tex-math">B</span>，满足 <span class="tex-math">ABA = A</span>．</p>
<p><strong>【解答】</strong> <strong>对．</strong> 设 <span class="tex-math">\operatorname{rank}(A) = r</span>，则存在可逆矩阵 <span class="tex-math">P, Q</span>，使得 <span class="tex-math tex-display">A = P \begin{pmatrix} I_r &amp; O \\ O &amp; O \end{pmatrix} Q.</span> 取 <span class="tex-math tex-display">B = Q^{-1} \begin{pmatrix} I_r &amp; O \\ O &amp; O \end{pmatrix} P^{-1}</span> 即可．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>考虑两个 <span class="tex-math">m \times n</span> 矩阵 <span class="tex-math">A</span> 和 <span class="tex-math">B</span>．若 <span class="tex-math">A</span> 的列向量组 <span class="tex-math">\alpha_1, \alpha_2, \cdots, \alpha_n</span> 与 <span class="tex-math">B</span> 的列向量组 <span class="tex-math">\beta_1, \beta_2, \cdots, \beta_n</span> 等价，则 <span class="tex-math">\operatorname{rank}(A) = \operatorname{rank}\begin{pmatrix} A \\ B \end{pmatrix} = \operatorname{rank}(B)</span>．</p>
<p><strong>【解答】</strong> <strong>错．</strong> 反例：考虑 <span class="tex-math tex-display">A = \begin{pmatrix} 1 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 1 \end{pmatrix},\qquad
B = \begin{pmatrix} 1 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 0 \end{pmatrix}.</span> 此时 <span class="tex-math tex-display">\begin{pmatrix} A \\ B \end{pmatrix} = \begin{pmatrix}
1 &amp; 0 &amp; 0 \\
0 &amp; 0 &amp; 1 \\
1 &amp; 0 &amp; 0 \\
0 &amp; 1 &amp; 0
\end{pmatrix}.</span> 显然 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 与 <span class="tex-math">\beta_1, \beta_2, \beta_3</span> 等价，而 <span class="tex-math">\operatorname{rank}(A) = \operatorname{rank}(B) = 2</span>，<span class="tex-math">\operatorname{rank}\begin{pmatrix} A \\ B \end{pmatrix} = 3</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知向量组 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 线性无关，则向量组 <span class="tex-math">2\alpha_1 - \alpha_2 + 8\alpha_3</span>，<span class="tex-math">-\alpha_1 + 5\alpha_2 + 5\alpha_3</span>，<span class="tex-math">3\alpha_1 - 4\alpha_2 + 7\alpha_3</span> 也线性无关．</p>
<p><strong>【解答】</strong> <strong>错．</strong> 记 <span class="tex-math">\beta_1 = 2\alpha_1 - \alpha_2 + 8\alpha_3</span>，<span class="tex-math">\beta_2 = -\alpha_1 + 5\alpha_2 + 5\alpha_3</span>，<span class="tex-math">\beta_3 = 3\alpha_1 - 4\alpha_2 + 7\alpha_3</span>．则 <span class="tex-math tex-display">\begin{pmatrix} \beta_1 &amp; \beta_2 &amp; \beta_3 \end{pmatrix}
= \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 \end{pmatrix}
\begin{pmatrix}
2 &amp; -1 &amp; 3 \\
-1 &amp; 5 &amp; -4 \\
8 &amp; 5 &amp; 7
\end{pmatrix}
= \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 \end{pmatrix} T.</span> 由 <span class="tex-math">|T| = 0</span>，可知 <span class="tex-math">\operatorname{rank}(\beta_1, \beta_2, \beta_3) = \operatorname{rank}(T) &lt; 3</span>，<span class="tex-math">\therefore \beta_1, \beta_2, \beta_3</span> 线性相关．<br />
<span class="exam-note">（注：原卷第 2 页另附手写线性相关关系式：<span class="tex-math">-11(2\alpha_1 - \alpha_2 + 8\alpha_3) + 5(-\alpha_1 + 5\alpha_2 + 5\alpha_3) + 9(3\alpha_1 - 4\alpha_2 + 7\alpha_3) = 0</span>）</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>已知 <span class="tex-math">A</span> 为 <span class="tex-math">4</span> 阶非零实矩阵，满足 <span class="tex-math">A^* = A^{\mathrm{T}}</span>，则 <span class="tex-math">|A| = 1</span>．</p>
<p><strong>【解答】</strong> <strong>对．</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>由 <span class="tex-math">A^* = A^{\mathrm{T}}</span> 得 <span class="tex-math">A^{\mathrm{T}} A = A^* A = |A| I_4</span>．等式两边同时求行列式，得 <span class="tex-math">|A| = 0</span> 或 <span class="tex-math">\pm 1</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>观察矩阵 <span class="tex-math">A^{\mathrm{T}} A</span> 和 <span class="tex-math">A^* A</span> 的主对角线上的元素，可知 <span class="tex-math">|A| \geqslant 0</span>．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若 <span class="tex-math">|A| = 0</span>，则 <span class="tex-math">\operatorname{rank}(A) \leqslant 3</span>． 当 <span class="tex-math">\operatorname{rank}(A) &lt; 3</span> 时，<span class="tex-math">A^* = O</span>，<span class="tex-math">\therefore A^{\mathrm{T}} = A^* = O</span>，这与已知条件 <span class="tex-math">A \neq O</span> 矛盾； 当 <span class="tex-math">\operatorname{rank}(A) = 3</span> 时，<span class="tex-math">\operatorname{rank}(A^*) = 1</span>，而 <span class="tex-math">\operatorname{rank}(A^{\mathrm{T}}) = 3</span>，与已知条件 <span class="tex-math">A^* = A^{\mathrm{T}}</span> 矛盾．<span class="tex-math">\therefore |A| \neq 0</span>．</p>
</dd>
</dl>
<p>由 (1)(2)(3) 得 <span class="tex-math">|A| = 1</span>．</p>
</dd>
</dl>
</div>

## 三、【7+6=13 分】

<div class="exam-body" v-pre>
<p>考虑线性方程组 <span class="tex-math tex-display">\left\{
\begin{alignedat}{4}
x_1  &amp;+{}&amp; 2x_2 &amp;+{}&amp; 5x_3 &amp;= 3 \\
x_1  &amp;+{}&amp; ax_2 &amp;-{}&amp; 2x_3 &amp;= 2 \\
2x_1 &amp;+{}&amp; 5x_2 &amp;+{}&amp; ax_3 &amp;= 5
\end{alignedat}
\right..</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>问 <span class="tex-math">a</span> 为何值时，该方程组无解？有唯一解？有无穷多解？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>在有解的情况下，给出方程组的通解．</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>解：</strong> 记 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 2 &amp; 5 \\ 1 &amp; a &amp; -2 \\ 2 &amp; 5 &amp; a \end{pmatrix}</span>．计算得 <span class="tex-math">|A| = (a - 3)(a - 9)</span><span class="exam-errata">（勘误：原参考答案此处误印为 <span class="tex-math">(a - 3)(3 - 9)</span>）</span>．</p>
<p><strong>情形 1：</strong> 当 <span class="tex-math">a \neq 3</span> 且 <span class="tex-math">a \neq 9</span> 时，方程组有唯一解．利用 Cramer 法则，可求得唯一解 <span class="tex-math tex-display">\left( \frac{3a - 20}{a - 9},\; \frac{1}{9 - a},\; \frac{1}{9 - a} \right)^{\mathrm{T}}.</span></p>
<p><strong>情形 2：</strong> 当 <span class="tex-math">a = 3</span> 时， <span class="tex-math tex-display">\begin{pmatrix}
1 &amp; 2 &amp; 5 &amp; 3 \\
1 &amp; 3 &amp; -2 &amp; 2 \\
2 &amp; 5 &amp; 3 &amp; 5
\end{pmatrix}
\xrightarrow{\text{初等行变换}}
\begin{pmatrix}
1 &amp; 2 &amp; 5 &amp; 3 \\
0 &amp; 1 &amp; -7 &amp; -1 \\
0 &amp; 0 &amp; 0 &amp; 0
\end{pmatrix},</span> <span class="tex-math">\therefore</span> 方程组有无穷多解．通解为 <span class="tex-math tex-display">\begin{pmatrix}
5 - 19t \\
-1 + 7t \\
t
\end{pmatrix},\qquad (t \in \mathbb{F}).</span></p>
<p><strong>情形 3：</strong> 当 <span class="tex-math">a = 9</span> 时， <span class="tex-math tex-display">\begin{pmatrix}
1 &amp; 2 &amp; 5 &amp; 3 \\
1 &amp; 9 &amp; -2 &amp; 2 \\
2 &amp; 5 &amp; 9 &amp; 5
\end{pmatrix}
\xrightarrow{\text{初等行变换}}
\begin{pmatrix}
1 &amp; 2 &amp; 5 &amp; 3 \\
0 &amp; 0 &amp; 0 &amp; 6 \\
0 &amp; 1 &amp; -1 &amp; -1
\end{pmatrix},</span> <span class="tex-math">\therefore</span> 方程组无解．</p>
</div>

## 四、【12 分】

<div class="exam-body" v-pre>
<p>计算行列式 <span class="tex-math tex-display">\begin{vmatrix}
1 + x_1 &amp; 1 + x_1^2 &amp; 1 + x_1^3 &amp; 1 + x_1^4 \\
1 + x_2 &amp; 1 + x_2^2 &amp; 1 + x_2^3 &amp; 1 + x_2^4 \\
1 + x_3 &amp; 1 + x_3^2 &amp; 1 + x_3^3 &amp; 1 + x_3^4 \\
1 + x_4 &amp; 1 + x_4^2 &amp; 1 + x_4^3 &amp; 1 + x_4^4
\end{vmatrix}.</span></p>
<p><strong>【解答】</strong> <strong>解：</strong> <span class="tex-math tex-display">\begin{align*}
D &amp;=
\begin{vmatrix}
1 &amp; 1 &amp; 1 &amp; 1 &amp; 1 \\
0 &amp; 1 + x_1 &amp; 1 + x_1^2 &amp; 1 + x_1^3 &amp; 1 + x_1^4 \\
0 &amp; 1 + x_2 &amp; 1 + x_2^2 &amp; 1 + x_2^3 &amp; 1 + x_2^4 \\
0 &amp; 1 + x_3 &amp; 1 + x_3^2 &amp; 1 + x_3^3 &amp; 1 + x_3^4 \\
0 &amp; 1 + x_4 &amp; 1 + x_4^2 &amp; 1 + x_4^3 &amp; 1 + x_4^4
\end{vmatrix}
=
\begin{vmatrix}
1 &amp; 1 &amp; 1 &amp; 1 &amp; 1 \\
-1 &amp; x_1 &amp; x_1^2 &amp; x_1^3 &amp; x_1^4 \\
-1 &amp; x_2 &amp; x_2^2 &amp; x_2^3 &amp; x_2^4 \\
-1 &amp; x_3 &amp; x_3^2 &amp; x_3^3 &amp; x_3^4 \\
-1 &amp; x_4 &amp; x_4^2 &amp; x_4^3 &amp; x_4^4
\end{vmatrix}
\\[6pt]
&amp;=
\begin{vmatrix}
2 &amp; 1 &amp; 1 &amp; 1 &amp; 1 \\
0 &amp; x_1 &amp; x_1^2 &amp; x_1^3 &amp; x_1^4 \\
0 &amp; x_2 &amp; x_2^2 &amp; x_2^3 &amp; x_2^4 \\
0 &amp; x_3 &amp; x_3^2 &amp; x_3^3 &amp; x_3^4 \\
0 &amp; x_4 &amp; x_4^2 &amp; x_4^3 &amp; x_4^4
\end{vmatrix}
-
\begin{vmatrix}
1 &amp; 1 &amp; 1 &amp; 1 &amp; 1 \\
1 &amp; x_1 &amp; x_1^2 &amp; x_1^3 &amp; x_1^4 \\
1 &amp; x_2 &amp; x_2^2 &amp; x_2^3 &amp; x_2^4 \\
1 &amp; x_3 &amp; x_3^2 &amp; x_3^3 &amp; x_3^4 \\
1 &amp; x_4 &amp; x_4^2 &amp; x_4^3 &amp; x_4^4
\end{vmatrix}
= D_1 - D_2.
\end{align*}</span> 对 <span class="tex-math">D_1</span> 和 <span class="tex-math">D_2</span> 分别使用 Vandermonde 行列式的结论，可得 <span class="tex-math tex-display">\begin{gather*}
D_1 = 2x_1 x_2 x_3 x_4 \prod_{1 \leqslant i &lt; j \leqslant 4} (x_j - x_i), \\
D_2 = (x_1 - 1)(x_2 - 1)(x_3 - 1)(x_4 - 1) \prod_{1 \leqslant i &lt; j \leqslant 4} (x_j - x_i), \\
\therefore\; D = \bigl[ 2x_1 x_2 x_3 x_4 - (x_1 - 1)(x_2 - 1)(x_3 - 1)(x_4 - 1) \bigr] \prod_{1 \leqslant i &lt; j \leqslant 4} (x_j - x_i).
\end{gather*}</span></p>
</div>

## 五、【6+3+8=17 分】

<div class="exam-body" v-pre>
<p>考虑矩阵 <span class="tex-math tex-display">A = \begin{pmatrix}
1 &amp; 2 &amp; 3 &amp; 5 \\
2 &amp; 1 &amp; 0 &amp; 7 \\
-1 &amp; 0 &amp; 1 &amp; -3 \\
3 &amp; 2 &amp; 1 &amp; 11
\end{pmatrix}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\operatorname{rank}(A)</span>．写出 <span class="tex-math">A</span> 的列向量组的一个极大线性无关组．</p>
<p><strong>【解答】</strong> <strong>解：</strong> 计算可知 <span class="tex-math">\operatorname{rank}(A) = 2</span>．所以任取 <span class="tex-math">A</span> 的两列都是它的列向量组的一个极大线性无关组．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>记 <span class="tex-math">V = \{X \in \mathbb{R}^{4 \times 4} \mid AX = O\}</span>．证明 <span class="tex-math">V</span> 是 <span class="tex-math">\mathbb{R}^{4 \times 4}</span> 的一个子空间．</p>
<p><strong>【解答】</strong> <strong>证明要点：</strong> 证明需要说明三点：<span class="tex-math">V</span> 非空；<span class="tex-math">V</span> 对加法运算封闭；<span class="tex-math">V</span> 对数乘运算封闭．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">\dim V</span>．写出 <span class="tex-math">V</span> 的一组基．</p>
<p><strong>【解答】</strong> <strong>解：</strong> 注意到以 <span class="tex-math">A</span> 为系数矩阵的齐次线性方程组的解空间 <span class="tex-math">V_A</span> 有一组基 <span class="tex-math tex-display">\xi_1 = \begin{pmatrix} 1 \\ -2 \\ 1 \\ 0 \end{pmatrix},\qquad
\xi_2 = \begin{pmatrix} -3 \\ -1 \\ 0 \\ 1 \end{pmatrix}.</span> 记 <span class="tex-math">X = \begin{pmatrix} \gamma_1 &amp; \gamma_2 &amp; \gamma_3 &amp; \gamma_4 \end{pmatrix}</span>，则 <span class="tex-math tex-display">X \in V \iff \gamma_i \in V_A \iff \gamma_i = t_{i1}\xi_1 + t_{i2}\xi_2.</span> 因此， <span class="tex-math tex-display">\begin{gather*}
\begin{pmatrix} \xi_1 &amp; 0 &amp; 0 &amp; 0 \end{pmatrix},\quad
\begin{pmatrix} \xi_2 &amp; 0 &amp; 0 &amp; 0 \end{pmatrix},\quad
\begin{pmatrix} 0 &amp; \xi_1 &amp; 0 &amp; 0 \end{pmatrix},\quad
\begin{pmatrix} 0 &amp; \xi_2 &amp; 0 &amp; 0 \end{pmatrix}, \\
\begin{pmatrix} 0 &amp; 0 &amp; \xi_1 &amp; 0 \end{pmatrix},\quad
\begin{pmatrix} 0 &amp; 0 &amp; \xi_2 &amp; 0 \end{pmatrix},\quad
\begin{pmatrix} 0 &amp; 0 &amp; 0 &amp; \xi_1 \end{pmatrix},\quad
\begin{pmatrix} 0 &amp; 0 &amp; 0 &amp; \xi_2 \end{pmatrix}
\end{gather*}</span> 是 <span class="tex-math">V</span> 的一组基，<span class="tex-math">\dim V = 8</span>．</p>
</dd>
</dl>
</div>

## 六、【4+4=8 分】

<div class="exam-body" v-pre>
<p>考虑 <span class="tex-math">n</span> 阶实方阵 <span class="tex-math">A = (a_{ij})_{n \times n}</span>，其中 <span class="tex-math">n \geqslant 2</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：若对每个 <span class="tex-math">1 \leqslant i \leqslant n</span> 都有 <span class="tex-math tex-display">2|a_{ii}| &gt; \sum_{j=1}^{n} |a_{ij}|,</span> 则 <span class="tex-math">\det(A) \neq 0</span>．</p>
<p><strong>【解答】</strong> <strong>证明：</strong>（反证法）假设 <span class="tex-math">\det(A) = 0</span>．考虑 <span class="tex-math">A</span> 的列向量分块 <span class="tex-math">A = (\beta_1, \dots, \beta_n)</span>．则 <span class="tex-math">\beta_1, \dots, \beta_n</span> 线性相关，从而存在不全为零的 <span class="tex-math">k_1, \dots, k_n</span>，使得 <span class="tex-math">k_1\beta_1 + \cdots + k_n\beta_n = 0</span>．</p>
<p>不妨设 <span class="tex-math">|k_1|, \dots, |k_n|</span> 中最大者为 <span class="tex-math">|k_t|</span>，其中 <span class="tex-math">1 \leqslant t \leqslant n</span>．由不全为零，有 <span class="tex-math">|k_t| \neq 0</span>．考虑向量等式 <span class="tex-math">k_1\beta_1 + \cdots + k_n\beta_n = 0</span> 中的第 <span class="tex-math">t</span> 个分量，得到 <span class="tex-math">\sum_{j=1}^{n} k_j a_{tj} = 0</span>，从而 <span class="tex-math">a_{tt} = -\sum_{j \neq t} \frac{k_j}{k_t} a_{tj}</span>．于是， <span class="tex-math tex-display">|a_{tt}| = \left| \sum_{j \neq t} \frac{k_j}{k_t} a_{tj} \right|
\leqslant \sum_{j \neq t} \left| \frac{k_j}{k_t} a_{tj} \right|
\leqslant \sum_{j \neq t} |a_{tj}|.</span> 进而，<span class="tex-math">2|a_{tt}| \leqslant \sum_{j=1}^{n} |a_{tj}|</span>，与条件矛盾．因此，<span class="tex-math">\det(A) \neq 0</span> 得证．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：若对每个 <span class="tex-math">1 \leqslant i \leqslant n</span> 都有 <span class="tex-math tex-display">2a_{ii} &gt; \sum_{j=1}^{n} |a_{ij}|,</span> 则 <span class="tex-math">\det(A) &gt; 0</span>．</p>
<p><strong>【解答】</strong> <strong>证明：</strong> 注意满足第 (2) 问条件，则自然满足第 (1) 问条件．由第 (1) 问结论已有 <span class="tex-math">\det(A) \neq 0</span>．</p>
<p>（反证法）假设 <span class="tex-math">\det(A) &lt; 0</span>．考虑方阵 <span class="tex-math">A(x)</span> 如下定义得到：将 <span class="tex-math">A</span> 中非对角线元素都乘以 <span class="tex-math">x</span>，对角线元素不变．令 <span class="tex-math">f(x) = \det(A(x))</span>，这是关于 <span class="tex-math">x</span> 的多项式．则 <span class="tex-math">f(0) = a_{11} \cdots a_{nn} &gt; 0</span>．而由反证法假设 <span class="tex-math">f(1) = \det(A) &lt; 0</span>，从而存在 <span class="tex-math">0 &lt; x_0 &lt; 1</span> 使得 <span class="tex-math">f(x_0) = \det(A(x_0)) = 0</span>．而新的方阵 <span class="tex-math">A(x_0)</span> 也具备题中的条件，由第 (1) 问结论应该有对应行列式非零，矛盾．因此，<span class="tex-math">\det(A) &gt; 0</span> 得证．</p>
</dd>
</dl>
</div>
