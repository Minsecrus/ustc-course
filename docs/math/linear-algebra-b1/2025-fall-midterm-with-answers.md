---
title: "2025 年秋季学期线性代数 B1 期中试卷及参考解答"
---

# 2025 年秋季学期线性代数 B1 期中试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2025-fall-midterm) / [答案](/math/linear-algebra-b1/2025-fall-midterm-answers) / **试题+答案** · [下载 PDF（85 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2025-fall-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2025-fall-midterm/2025-fall-midterm.tex)

</div>

## 一、填空题（每小题 5 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>令 <span class="tex-math">A = \begin{pmatrix} 3 &amp; 0 &amp; 2 \\ 0 &amp; 3 &amp; 0 \\ 0 &amp; 0 &amp; 3 \end{pmatrix}</span>. 则 <span class="tex-math">A^5 = \underline{\hspace{2.5cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\begin{pmatrix} 243 &amp; 0 &amp; 810 \\ 0 &amp; 243 &amp; 0 \\ 0 &amp; 0 &amp; 243 \end{pmatrix}</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 2 &amp; 1 &amp; 2 &amp; 0 \\ 6 &amp; 7 &amp; 5 &amp; 2 \\ 9 &amp; 7 &amp; 3 &amp; 5 \\ 3 &amp; 8 &amp; 4 &amp; 1 \end{pmatrix}</span>，<span class="tex-math">M_{ij}</span> 表示 <span class="tex-math">A</span> 的余子式. 则 <span class="tex-math">M_{31} + M_{32} + M_{33} = \underline{\hspace{2cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">-9</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知 <span class="tex-math">A, B</span> 是 <span class="tex-math">4</span> 阶方阵且 <span class="tex-math">\det(A) = -1</span>，<span class="tex-math">\det(B) = 0</span>. 设 <span class="tex-math">X = (A^*)^*</span>，即 <span class="tex-math">X</span> 是 <span class="tex-math">A</span> 的伴随矩阵的伴随矩阵. 设 <span class="tex-math">Y = (B^*)^*</span>. 则 <span class="tex-math">\det(X - Y) = \underline{\hspace{2cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">-1</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>已知向量组 <span class="tex-math">\alpha_1 = (1, 2, 3)</span>，<span class="tex-math">\alpha_2 = (2, 3, x)</span>，<span class="tex-math">\alpha_3 = (0, 1, -4)</span> 的秩为 <span class="tex-math">2</span>. 则 <span class="tex-math">x</span> 的值为 <span class="tex-math">\underline{\hspace{2cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">10</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>三维数组空间中 <span class="tex-math">\beta = (1, -2, 4)</span> 在基 <span class="tex-math">\alpha_1 = (1, 1, 1)</span>，<span class="tex-math">\alpha_2 = (1, 3, 9)</span>，<span class="tex-math">\alpha_3 = (1, -1, 1)</span> 下的坐标是 <span class="tex-math">\underline{\hspace{2.5cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\left(-\dfrac{5}{4},\, \dfrac{3}{8},\, \dfrac{15}{8}\right)</span>.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}_4[x]</span> 为 <span class="tex-math">\mathbb{R}</span> 上次数不超过 <span class="tex-math">4</span> 的多项式（含零多项式）全体，按照多项式的加法和数乘运算构成的线性空间. 写出子空间 <span class="tex-math">V = \{f(x) \in \mathbb{R}_4[x] \mid f(0) = 0 \text{ 且 } f''(2) = 0\}</span> 的一组基 <span class="tex-math">\underline{\hspace{4cm}}</span>. 这里 <span class="tex-math">f''(x)</span> 表示二次导函数.</p>
<p>注意：本题答案不唯一.</p>
<p><strong>【解答】</strong> <span class="tex-math">x,\; x^3 - 6x^2,\; x^4 - 24x^2</span>.</p>
</dd>
</dl>
</div>

## 二、判断题（每小题 5 分，判断正误 2 分，理由 3 分，共 20 分）

<div class="exam-body" v-pre>
<p>判断下列命题是否正确，并简要说明理由或举出反例.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">A \in \mathbb{R}^{3\times 2}</span>，<span class="tex-math">B \in \mathbb{R}^{2\times 3}</span> 且 <span class="tex-math">\operatorname{rank}(A) = \operatorname{rank}(B) = 2</span>. 则 <span class="tex-math">\operatorname{rank}(AB) = \operatorname{rank}(BA)</span>.</p>
<p><strong>【解答】</strong> 错误. 反例如下. <span class="tex-math tex-display">\begin{pmatrix} 0 &amp; 0 \\ 1 &amp; 0 \\ 0 &amp; 1 \end{pmatrix}
\begin{pmatrix} 1 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 0 \end{pmatrix}
= \begin{pmatrix} 0 &amp; 0 &amp; 0 \\ 1 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 0 \end{pmatrix},\text{ 秩为 } 2.\qquad
\begin{pmatrix} 1 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 0 \end{pmatrix}
\begin{pmatrix} 0 &amp; 0 \\ 1 &amp; 0 \\ 0 &amp; 1 \end{pmatrix}
= \begin{pmatrix} 0 &amp; 0 \\ 1 &amp; 0 \end{pmatrix},\text{ 秩为 } 1.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 是 <span class="tex-math">2025</span> 阶方阵. 则 <span class="tex-math">\operatorname{rank}(A^{2025}) = \operatorname{rank}(A^{2024})</span>.</p>
<p><strong>【解答】</strong> 错误. 反例. 设 <span class="tex-math">A = \sum_{j=1}^{2024} E_{j,j+1}</span>. 则 <span class="tex-math">A^{2024} = E_{1,2025}</span>，<span class="tex-math">A^{2025} = O</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知向量组 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3, \alpha_4, \alpha_5, \alpha_6 \in \mathbb{R}^6</span> 线性无关，则向量组 <span class="tex-math">\alpha_1 - \alpha_2,\; \alpha_2 - \alpha_3,\; \alpha_3 - \alpha_4,\; \alpha_4 - \alpha_5,\; \alpha_5 - \alpha_6,\; \alpha_6 + \alpha_1</span> 也一定线性无关.</p>
<p><strong>【解答】</strong> 正确. 理由这里给出关键点供参考. 例如， <span class="tex-math tex-display">\alpha_1 = \frac{1}{2}(\alpha_1 - \alpha_2) + \frac{1}{2}(\alpha_2 - \alpha_3) + \frac{1}{2}(\alpha_3 - \alpha_4) + \frac{1}{2}(\alpha_4 - \alpha_5) + \frac{1}{2}(\alpha_5 - \alpha_6) + \frac{1}{2}(\alpha_6 + \alpha_1).</span> 而 <span class="tex-math">\alpha_2 = \alpha_1 - (\alpha_1 - \alpha_2)</span>，再将上式带入（原文如此）替换第一个 <span class="tex-math">\alpha_1</span>. 其他都可依次类似得到.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>已知 <span class="tex-math">\alpha, \beta</span> 是四维数组空间 <span class="tex-math">\mathbb{R}^4</span> 中的两个不同的非零向量. 则 <span class="tex-math">\{\alpha, \alpha + \beta\}</span> 一定是向量组 <span class="tex-math">\{\alpha, \alpha + \beta, \alpha + 2\beta, \alpha + 3\beta\}</span> 的一个极大无关组.</p>
<p><strong>【解答】</strong> 错误. 反例 <span class="tex-math">\alpha = e_1</span>，<span class="tex-math">\beta = -e_1</span>.</p>
</dd>
</dl>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<p>考虑线性方程组 <span class="tex-math tex-display">\begin{cases}
x_1 + x_2 - 2x_3 + 3x_4 = 0 \\
2x_1 + x_2 - 6x_3 + 4x_4 = -1 \\
3x_1 + 2x_2 + cx_3 + 7x_4 = -1 \\
x_1 - x_2 - 6x_3 - x_4 = d
\end{cases}.</span> 问参数 <span class="tex-math">c, d</span> 为何值时，该关于变量 <span class="tex-math">x_1, x_2, x_3, x_4</span> 的方程组无解？有解？并在有解的情况下，分情况给出方程组的通解.</p>
<p><strong>【解答】</strong> 对增广矩阵进行初等行变换可得 <span class="tex-math tex-display">\begin{pmatrix}
1 &amp; 1 &amp; -2 &amp; 3 &amp; 0 \\
2 &amp; 1 &amp; -6 &amp; 4 &amp; -1 \\
3 &amp; 2 &amp; c &amp; 7 &amp; -1 \\
1 &amp; -1 &amp; -6 &amp; -1 &amp; d
\end{pmatrix}
\to
\begin{pmatrix}
1 &amp; 0 &amp; -4 &amp; 1 &amp; -1 \\
0 &amp; 1 &amp; 2 &amp; 2 &amp; 1 \\
0 &amp; 0 &amp; c+8 &amp; 0 &amp; 0 \\
0 &amp; 0 &amp; 0 &amp; 0 &amp; d+2
\end{pmatrix}.</span> 因此，当 <span class="tex-math">d \neq -2</span> 时无解，当 <span class="tex-math">d = -2</span> 时有解.</p>
<p>当 <span class="tex-math">d = -2</span> 且 <span class="tex-math">c = -8</span> 时，通解为 <span class="tex-math tex-display">\begin{pmatrix} -1 \\ 1 \\ 0 \\ 0 \end{pmatrix}
+ k_1 \begin{pmatrix} 4 \\ -2 \\ 1 \\ 0 \end{pmatrix}
+ k_2 \begin{pmatrix} -1 \\ -2 \\ 0 \\ 1 \end{pmatrix},\quad k_1, k_2 \text{ 为数域中任意数.}</span></p>
<p>当 <span class="tex-math">d = -2</span> 且 <span class="tex-math">c \neq -8</span> 时，通解为 <span class="tex-math tex-display">\begin{pmatrix} -1 \\ 1 \\ 0 \\ 0 \end{pmatrix}
+ k \begin{pmatrix} -1 \\ -2 \\ 0 \\ 1 \end{pmatrix},\quad k \text{ 为数域中任意数.}</span></p>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A = \begin{pmatrix} 2 &amp; 6 &amp; 3 &amp; 9 \\ 0 &amp; 2 &amp; 0 &amp; 3 \\ 3 &amp; 5 &amp; 4 &amp; 8 \\ 0 &amp; 5 &amp; 0 &amp; 7 \end{pmatrix}</span>. 求 <span class="tex-math">A</span> 的行列式 <span class="tex-math">\det(A)</span>，并求 <span class="tex-math">A</span> 的逆矩阵 <span class="tex-math">A^{-1}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">S_{23} A S_{23} = \begin{pmatrix} 2 &amp; 3 &amp; 6 &amp; 9 \\ 3 &amp; 4 &amp; 5 &amp; 8 \\ 0 &amp; 0 &amp; 2 &amp; 3 \\ 0 &amp; 0 &amp; 5 &amp; 7 \end{pmatrix}</span>，记为 <span class="tex-math">\begin{pmatrix} B &amp; X \\ O &amp; C \end{pmatrix}</span>，为分块上三角形.</p>
<p>由于 <span class="tex-math">|S_{23}| = -1</span>，则 <span class="tex-math">|A| = |S_{23} A S_{23}| = |B| \times |C| = (-1) \times (-1) = 1</span>.</p>
<p>由于 <span class="tex-math">S_{23}^{-1} = S_{23}</span>，于是， <span class="tex-math tex-display">A^{-1} = S_{23}(S_{23} A S_{23})^{-1} S_{23} = S_{23} \begin{pmatrix} B &amp; X \\ O &amp; C \end{pmatrix}^{-1} S_{23} = S_{23} \begin{pmatrix} B^{-1} &amp; -B^{-1} X C^{-1} \\ O &amp; C^{-1} \end{pmatrix} S_{23}.</span> 计算可得 <span class="tex-math">B^{-1} = \begin{pmatrix} -4 &amp; 3 \\ 3 &amp; -2 \end{pmatrix}</span>，<span class="tex-math">C^{-1} = \begin{pmatrix} -7 &amp; 3 \\ 5 &amp; -2 \end{pmatrix}</span>，<span class="tex-math">-B^{-1} X C^{-1} = \begin{pmatrix} -3 &amp; 3 \\ 1 &amp; -2 \end{pmatrix}</span>，</p>
<p>进而 <span class="tex-math">A^{-1} = \begin{pmatrix} -4 &amp; -3 &amp; 3 &amp; 3 \\ 0 &amp; -7 &amp; 0 &amp; 3 \\ 3 &amp; 1 &amp; -2 &amp; -2 \\ 0 &amp; 5 &amp; 0 &amp; -2 \end{pmatrix}</span>.</p>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">c, d \in \mathbb{R}</span> 为参数. 设 <span class="tex-math">J = \begin{pmatrix} c &amp; d \\ 0 &amp; c \end{pmatrix} \in \mathbb{R}^{2\times 2}</span>，<span class="tex-math">O</span> 为二阶零方阵，<span class="tex-math">I_2</span> 是二阶单位矩阵. 设 <span class="tex-math tex-display">A = \begin{pmatrix} J &amp; O \\ O &amp; I_2 \end{pmatrix}.</span> 设 <span class="tex-math">V = \{B \in \mathbb{R}^{4\times 4} \mid AB = BA\}</span>. 这里 <span class="tex-math">V</span> 与参数 <span class="tex-math">c, d</span> 有关.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证：关于矩阵的加法和数乘运算下，<span class="tex-math">V</span> 是 <span class="tex-math">\mathbb{R}</span> 上的线性空间.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对参数 <span class="tex-math">c, d</span> 分类讨论，分别回答对应情况下 <span class="tex-math">V</span> 的维数.</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">V</span> 作为 <span class="tex-math">\mathbb{R}^{4\times 4}</span> 的非空子集，易验证对任意 <span class="tex-math">B_1, B_2 \in V</span> 及 <span class="tex-math">k \in \mathbb{R}</span>，则有 <span class="tex-math">B_1 + kB_2 \in V</span>. 所以，<span class="tex-math">V</span> 是 <span class="tex-math">\mathbb{R}</span> 上的线性空间.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>解：设 <span class="tex-math">B = (b_{ij})_{1\leqslant i,j\leqslant 4}</span>. 则 <span class="tex-math">AB = BA</span> 当且仅当 <span class="tex-math tex-display">\begin{align*}
&amp;\begin{pmatrix}
cb_{11} + db_{21} &amp; cb_{12} + db_{22} &amp; cb_{13} + db_{23} &amp; cb_{14} + db_{24} \\
cb_{21} &amp; cb_{22} &amp; cb_{23} &amp; cb_{24} \\
b_{31} &amp; b_{32} &amp; b_{33} &amp; b_{34} \\
b_{41} &amp; b_{42} &amp; b_{43} &amp; b_{44}
\end{pmatrix} \\
=\; &amp;\begin{pmatrix}
cb_{11} &amp; cb_{12} + db_{11} &amp; b_{13} &amp; b_{14} \\
cb_{21} &amp; cb_{22} + db_{21} &amp; b_{23} &amp; b_{24} \\
cb_{31} &amp; cb_{32} + db_{31} &amp; b_{33} &amp; b_{34} \\
cb_{41} &amp; cb_{42} + db_{41} &amp; b_{43} &amp; b_{44}
\end{pmatrix}.
\end{align*}</span> (i) 当 <span class="tex-math">c = 1</span> 且 <span class="tex-math">d = 0</span> 时，有 <span class="tex-math">V = \mathbb{R}^{4\times 4}</span>（<span class="tex-math">b_{ij}</span> 不受约束），从而 <span class="tex-math">\dim V = 16</span>.</p>
<p>(ii) 当 <span class="tex-math">c = 1</span> 且 <span class="tex-math">d \neq 0</span> 时，有 <span class="tex-math">AB = BA \iff b_{21} = b_{23} = b_{24} = b_{31} = b_{41} = b_{11} - b_{22} = 0</span>. 从而 <span class="tex-math">\dim V = 10</span>.</p>
<p>(iii) 当 <span class="tex-math">c \neq 1</span> 且 <span class="tex-math">d = 0</span> 时，有 <span class="tex-math">AB = BA \iff b_{13} = b_{14} = b_{23} = b_{24} = b_{31} = b_{32} = b_{41} = b_{42} = 0</span>. 从而 <span class="tex-math">\dim V = 8</span>.</p>
<p>(iv) 当 <span class="tex-math">c \neq 1</span> 且 <span class="tex-math">d \neq 0</span> 时，有 <span class="tex-math">AB = BA \iff b_{21} = b_{13} = b_{14} = b_{23} = b_{24} = b_{31} = b_{32} = b_{41} = b_{42} = b_{11} - b_{22} = 0</span>. 从而 <span class="tex-math">\dim V = 6</span>.</p>
</dd>
</dl>
</div>

## 六、（5 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 是 <span class="tex-math">n</span> 阶方阵. 记号 <span class="tex-math">\mathbb{R}^n</span> 表示 <span class="tex-math">n</span> 维列向量数组空间. 设 <span class="tex-math">\beta \in \mathbb{R}^n</span> 满足 <span class="tex-math">A^6 \beta = \mathbf{0}</span> 但 <span class="tex-math">A^5 \beta \neq \mathbf{0}</span>，这里 <span class="tex-math">\mathbf{0}</span> 表示 <span class="tex-math">\mathbb{R}^n</span> 中的零向量. 求向量组 <span class="tex-math">S = \{\beta, A\beta, A^2\beta, A^3\beta, A^4\beta, A^5\beta\}</span> 的秩.</p>
<p><strong>【解答】</strong> 下证：向量组 <span class="tex-math">\beta, A\beta, A^2\beta, A^3\beta, A^4\beta, A^5\beta</span> 线性无关.</p>
<p>假设 <span class="tex-math">k_0 \beta + k_1 A\beta + k_2 A^2\beta + k_3 A^3\beta + k_4 A^4\beta + k_5 A^5\beta = \mathbf{0}</span> (1).</p>
<p>注意到当 <span class="tex-math">m \geqslant 6</span> 时总有 <span class="tex-math">A^m \beta = \mathbf{0}</span>. 上面 (1) 式两边左边乘以矩阵 <span class="tex-math">A^5</span>，得 <span class="tex-math">k_0 A^5 \beta = \mathbf{0}</span>. 而 <span class="tex-math">A^5 \beta \neq \mathbf{0}</span>，从而 <span class="tex-math">k_0 = 0</span>.</p>
<p>带入（原文如此）<span class="tex-math">k_0 = 0</span>，于是 (1) 式变成 <span class="tex-math">k_1 A\beta + k_2 A^2\beta + k_3 A^3\beta + k_4 A^4\beta + k_5 A^5\beta = \mathbf{0}</span> (2).</p>
<p>上面 (2) 式两边左边乘以矩阵 <span class="tex-math">A^4</span>，同理可得 <span class="tex-math">k_1 = 0</span>. 依次同理类似操作可得 <span class="tex-math">k_2 = k_3 = k_4 = k_5 = 0</span>.</p>
<p>因此，向量组 <span class="tex-math">\beta, A\beta, A^2\beta, A^3\beta, A^4\beta, A^5\beta</span> 线性无关. 从而 <span class="tex-math">\operatorname{rank}(S) = 6</span>.</p>
</div>

## 七、（5 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">c_1, c_2, c_3, c_4, c_5, c_6, c_7, d_1, d_2, d_3, d_4 \in \mathbb{R}</span> 是参数.</p>
<p>考虑关于变量 <span class="tex-math">(x_1, x_2, x_3, x_4, x_5)^T</span> 的线性方程组： <span class="tex-math tex-display">\begin{cases}
c_1 x_1 + 2c_2 x_2 + 3x_3 + 2(c_3 + c_4)x_4 + 23x_5 = d_1 + d_2 - 1 \\
(c_1 - 5)x_1 + (c_5 + 3)x_2 + x_3 + c_3 x_4 + (c_6 + 4)x_5 = d_1 - d_2 + 4 \\
c_7 x_1 + 3x_2 + c_4 x_4 + 6x_5 = d_3 - 3d_4 \\
(3c_7 - 2)x_1 + (c_2 + 3)x_2 + 2x_3 + d_1 x_4 + d_2 x_5 = d_3 \\
c_5 x_2 + x_3 + (c_1 - c_2)x_4 + c_6 x_5 = d_4
\end{cases}.</span> 已知 <span class="tex-math">\xi_1 = (-10, -7, -2, 4, 4)^T</span>，<span class="tex-math">\xi_2 = (7, -2, 5, 3, -3)^T</span>，<span class="tex-math">\xi_3 = (21, 0, 6, -1, -4)^T</span> 都是上述线性方程组的解. 求上述线性方程组的通解.</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">\eta_1 = \xi_1 - \xi_3 = (-31, -7, -8, 5, 8)^T</span>，<span class="tex-math">\eta_2 = \xi_2 - \xi_3 = (-14, -2, -1, 4, 1)^T</span>.</p>
<p>令 <span class="tex-math">V</span> 表示对应齐次线性方程组的解空间.</p>
<p>则 <span class="tex-math">\eta_1, \eta_2 \in V</span>，且注意到 <span class="tex-math">\eta_1, \eta_2</span> 线性无关，因此，<span class="tex-math">\dim V \geqslant 2</span>.</p>
<p>观察系数矩阵 <span class="tex-math">A</span> 的第 <span class="tex-math">2, 3, 5</span> 行，第 <span class="tex-math">2, 3, 5</span> 列的三阶子式为 <span class="tex-math tex-display">\begin{vmatrix}
c_5 + 3 &amp; 1 &amp; c_6 + 4 \\
3 &amp; 0 &amp; 6 \\
c_5 &amp; 1 &amp; c_6
\end{vmatrix}
=
\begin{vmatrix}
3 &amp; 0 &amp; 4 \\
3 &amp; 0 &amp; 6 \\
c_5 &amp; 1 &amp; c_6
\end{vmatrix}
= -6 \neq 0.</span> 所以，系数矩阵 <span class="tex-math">A</span> 的秩满足 <span class="tex-math">\operatorname{rank}(A) \geqslant 3</span>，从而 <span class="tex-math">\dim V = 5 - \operatorname{rank}(A) \leqslant 2</span>.</p>
<p>综上，可得 <span class="tex-math">\dim V = 2</span>. 于是，题中线性方程组的通解为 <span class="tex-math">\xi_3 + k_1 \eta_1 + k_2 \eta_2</span>，<span class="tex-math">k_1, k_2</span> 为数域中任意数.</p>
</div>
