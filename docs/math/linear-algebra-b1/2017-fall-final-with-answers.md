---
title: "2017 年秋季学期线性代数 B1 期末试卷及参考解答"
---

# 2017 年秋季学期线性代数 B1 期末试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2017-fall-final) / [答案](/math/linear-algebra-b1/2017-fall-final-answers) / **试题+答案** · [下载 PDF（92 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2017-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2017-fall-final/2017-fall-final.tex)

</div>

## 一、填空题（每题 5 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>矩阵 <span class="tex-math">\begin{pmatrix} 1 &amp; a \\ 0 &amp; 1 \end{pmatrix}^{2018} = \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> 归纳即得答案为 <span class="tex-math">\begin{pmatrix} 1 &amp; 2018a \\ 0 &amp; 1 \end{pmatrix}</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若方阵 <span class="tex-math">A = (a_{ij})_{3\times 3}</span> 的特征值为 <span class="tex-math">1, 2, 3</span>．设 <span class="tex-math">A_{ii}</span> 为 <span class="tex-math">a_{ii}</span> 的代数余子式，<span class="tex-math">i = 1, 2, 3</span>，则 <span class="tex-math">A_{11} + A_{22} + A_{33} = \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> 注意到这三个代数余子式的和恰好是 <span class="tex-math">\operatorname{tr}(A^*)</span>，因此只需要考虑 <span class="tex-math">A^*</span> 的特征值即可．由伴随矩阵的定义得到 <span class="tex-math tex-display">A^* = \det(A) A^{-1}.</span> 所以 <span class="tex-math">A^*</span> 的特征值就是 <span class="tex-math">A^{-1}</span> 特征值的 <span class="tex-math">\det(A)</span> 倍．首先，<span class="tex-math">A^{-1}</span> 的特征值是 <span class="tex-math">A</span> 特征值的倒数，即 <span class="tex-math">1, \frac{1}{2}, \frac{1}{3}</span>．其次，<span class="tex-math">\det(A) = \prod_{i=1}^3 \lambda_i = 6</span>，所以就可以得到 <span class="tex-math">A^*</span> 的三个特征值分别是 <span class="tex-math">6, 3, 2</span>，则有 <span class="tex-math tex-display">A_{11} + A_{22} + A_{33} = \operatorname{tr}(A^*) = \sum_{i=1}^3 \lambda_i^* = 11.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 (I) <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span>；(II) <span class="tex-math">\beta_1, \beta_2, \beta_3</span> 是线性空间 <span class="tex-math">V</span> 的两组基，且 <span class="tex-math">\beta_1 = \alpha_1</span>，<span class="tex-math">\beta_2 = \alpha_1 + \alpha_2</span>，<span class="tex-math">\beta_3 = \alpha_1 + 2\alpha_2 + \alpha_3</span>．如果向量 <span class="tex-math">\alpha</span> 在基 (I) 下的坐标为 <span class="tex-math">(1, -1, 1)</span>，则在基 (II) 下的坐标为 <span class="tex-math">\underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\alpha = \alpha_1 - \alpha_2 + \alpha_3 = \beta_3 - 3\beta_2 + 3\beta_1.</span> 所以坐标为 <span class="tex-math">\begin{pmatrix} 3 &amp; -3 &amp; 1 \end{pmatrix}</span>．</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设矩阵 <span class="tex-math">\begin{pmatrix} -2 &amp; 0 &amp; 0 \\ 2 &amp; a &amp; 2 \\ 3 &amp; 1 &amp; 1 \end{pmatrix}</span> 相似于矩阵 <span class="tex-math">\operatorname{diag}(-1, 2, b)</span>，则 <span class="tex-math">b = \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> 记题中两矩阵分别为 <span class="tex-math">A, B</span>．注意到 <span class="tex-math">-2</span> 一定是 <span class="tex-math">A</span> 的一个特征值，从而由 <span class="tex-math">A, B</span> 相似可知 <span class="tex-math">-2</span> 是 <span class="tex-math">B</span> 的一个特征值，则 <span class="tex-math">b = -2</span>．结合相似矩阵的迹相同，就可以得到 <span class="tex-math">a - 1 = b + 1</span>，从而 <span class="tex-math">a = 0</span>．</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>方程 <span class="tex-math">x_1^2 + x_2^2 - 2x_3^2 - 2x_1 x_2 + 4x_1 x_3 + 4x_2 x_3 = 1</span> 所表示的二次曲面类型为 <span class="tex-math">\underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> 只需要考察二次型的标准型即可．二次型对应的矩阵为 <span class="tex-math tex-display">A = \begin{pmatrix}
1 &amp; -1 &amp; 2 \\
-1 &amp; 1 &amp; 2 \\
2 &amp; 2 &amp; -2
\end{pmatrix}.</span> 计算可得 <span class="tex-math">A</span> 的特征值为 <span class="tex-math">-4, 2, 2</span>．所以标准型对应的方程为 <span class="tex-math tex-display">2\tilde{x}^2 + 2\tilde{y}^2 - 4\tilde{z}^2 = 1.</span> 所以该二次型对应的曲面为单叶双曲面．</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 &amp; 1 \\ 0 &amp; 2 &amp; 0 \\ 1 &amp; 0 &amp; 1 \end{pmatrix}</span>，<span class="tex-math">B = (tI_3 + A)^2</span>，<span class="tex-math">t \in \mathbb{R}</span>，则 <span class="tex-math">B</span> 正定当且仅当 <span class="tex-math">t</span> 满足 <span class="tex-math">\underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> 首先，<span class="tex-math">B</span> 是实对称矩阵，所以 <span class="tex-math">B</span> 正定当且仅当 <span class="tex-math">B</span> 的特征值全正．设 <span class="tex-math">\lambda</span> 是 <span class="tex-math">A</span> 的特征值，则 <span class="tex-math">(t + \lambda)^2</span> 是 <span class="tex-math">B</span> 的特征值（并且是一一对应的关系）．所以 <span class="tex-math">B</span> 正定当且仅当对 <span class="tex-math">A</span> 的任意一个特征值 <span class="tex-math">\lambda</span>，有 <span class="tex-math">t + \lambda \neq 0</span>．而计算可得 <span class="tex-math">A</span> 的特征值为 <span class="tex-math">2, 2, 0</span>，所以 <span class="tex-math">B</span> 正定的条件为 <span class="tex-math">t \neq 0</span> 且 <span class="tex-math">t \neq -2</span>．</p>
</dd>
</dl>
</div>

## 二、判断题（每题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>矩阵 <span class="tex-math">\begin{pmatrix} 1 &amp; 2 &amp; 3 \\ 0 &amp; 4 &amp; 5 \\ 0 &amp; 0 &amp; 6 \end{pmatrix}</span> 不相似于矩阵 <span class="tex-math">\begin{pmatrix} 6 &amp; 7 &amp; 8 \\ 0 &amp; 1 &amp; 9 \\ 0 &amp; 0 &amp; 4 \end{pmatrix}</span>．</p>
<p><strong>【解答】</strong> 错误的．记题中两矩阵分别为 <span class="tex-math">A, B</span>．由于 <span class="tex-math">A</span> 有三个互异的特征值，所以 <span class="tex-math">A</span> 可对角化，同理，<span class="tex-math">B</span> 可对角化．又因为 <span class="tex-math">A, B</span> 的特征值相同，所以他们相似．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">0</span> 是矩阵 <span class="tex-math">A</span> 的特征值，则 <span class="tex-math">A</span> 一定不可逆．</p>
<p><strong>【解答】</strong> 正确的．因为 <span class="tex-math">\det(A) = \prod_{i=1}^n \lambda_i = 0</span>，所以 <span class="tex-math">A</span> 不可逆．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^n</span> 中，<span class="tex-math">\alpha_1, \dots, \alpha_{n-1}</span> 为正交向量组．如果 <span class="tex-math">\beta, \alpha_1, \dots, \alpha_{n-1}</span> 线性无关，且 <span class="tex-math">\gamma, \alpha_1, \dots, \alpha_{n-1}</span> 也线性无关，则有 <span class="tex-math">\beta, \gamma</span> 线性相关．</p>
<p><strong>【解答】</strong> 错误的．考虑 <span class="tex-math">n = 2</span>，<span class="tex-math">\alpha_1 = \begin{pmatrix} 1 &amp; 0 \end{pmatrix}</span>，<span class="tex-math">\beta = \begin{pmatrix} 1 &amp; 1 \end{pmatrix}</span>，<span class="tex-math">\gamma = \begin{pmatrix} -1 &amp; 1 \end{pmatrix}</span> 即可．</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>若 <span class="tex-math">A</span> 正定，则 <span class="tex-math">A</span> 的主对角线上的元素均为正实数．</p>
<p><strong>【解答】</strong> 正确的．假设 <span class="tex-math">A(i, i) \leqslant 0</span>，考虑 <span class="tex-math">x</span> 是第 <span class="tex-math">i</span> 个元素为 1，其他元素为 0 的 <span class="tex-math">n</span> 维向量．则 <span class="tex-math tex-display">x^T A x = A(i, i) \leqslant 0,</span> 这与 <span class="tex-math">A</span> 正定矛盾．</p>
</dd>
</dl>
</div>

## 三、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">f</span> 是 <span class="tex-math">\mathbb{R}^{2\times 2}</span> 上的变换：<span class="tex-math">f(X) = AX - XA</span>，<span class="tex-math">\forall X \in \mathbb{R}^{2\times 2}</span>，<span class="tex-math">A = \begin{pmatrix} 1 &amp; 2 \\ 3 &amp; 4 \end{pmatrix}</span>．（16分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证：<span class="tex-math">f</span> 是 <span class="tex-math">\mathbb{R}^{2\times 2}</span> 上的线性变换．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求出 <span class="tex-math">f</span> 在基 <span class="tex-math">E_{11}, E_{12}, E_{21}, E_{22}</span> 下的矩阵．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">W = \{X \in \mathbb{R}^{2\times 2} \mid f(X) = 0\}</span>．</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>只需要验证线性性即可．对任意的 <span class="tex-math">X, Y \in \mathbb{R}^{2\times 2}</span>，有 <span class="tex-math tex-display">f(X + Y) = A(X + Y) - (X + Y)A = AX - XA + AY - YA = f(X) + f(Y).</span> 对任意的 <span class="tex-math">X \in \mathbb{R}^{2\times 2},\, \lambda \in \mathbb{R}</span>，有 <span class="tex-math tex-display">f(\lambda X) = A(\lambda X) - (\lambda X)A = \lambda AX - \lambda XA = \lambda(AX - XA) = \lambda f(X).</span> 线性性成立，所以 <span class="tex-math">f</span> 是线性变换．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
f(E_{11}) &amp;= AE_{11} - E_{11}A = \begin{pmatrix} 0 &amp; -2 \\ 3 &amp; 0 \end{pmatrix} = -2E_{12} + 3E_{21}, \\
f(E_{12}) &amp;= AE_{12} - E_{12}A = \begin{pmatrix} -3 &amp; -3 \\ 0 &amp; 3 \end{pmatrix} = -3E_{11} - 3E_{12} + 3E_{22}, \\
f(E_{21}) &amp;= AE_{21} - E_{21}A = \begin{pmatrix} 2 &amp; 0 \\ 3 &amp; -2 \end{pmatrix} = 2E_{11} + 3E_{21} - 2E_{22}, \\
f(E_{22}) &amp;= AE_{22} - E_{22}A = \begin{pmatrix} 0 &amp; 2 \\ -3 &amp; 0 \end{pmatrix} = 2E_{12} - 3E_{21}.
\end{align*}</span> （原解答未汇总写出 4 阶表示矩阵．）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">X = \begin{pmatrix} a &amp; b \\ c &amp; d \end{pmatrix} \in W</span>，则按照四个分量等于零可以得到方程组 <span class="tex-math tex-display">\begin{cases}
a + 2c = a + 3b, \\
b + 2d = 2a + 4b, \\
3a + 4c = c + 3d, \\
3b + 4d = 2c + 4d.
\end{cases}</span> 解这个方程组就可以得到一组基础解系为 <span class="tex-math tex-display">X_1 = \begin{pmatrix} -1 &amp; \frac{2}{3} \\ 1 &amp; 0 \end{pmatrix},\qquad
X_2 = \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 1 \end{pmatrix}.</span> 则 <span class="tex-math">W = \{t_1 X_1 + t_2 X_2 \mid t_1, t_2 \in \mathbb{R}\}</span>．</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^4</span> 的内积为 <span class="tex-math">(X, Y) = \sum_{i=1}^4 x_i y_i</span>，<span class="tex-math">\forall X = (x_1, x_2, x_3, x_4),\, Y = (y_1, y_2, y_3, y_4) \in \mathbb{R}^4</span>．请将下列向量化为 <span class="tex-math">\mathbb{R}^4</span> 在该内积下的一组标准正交基：<span class="tex-math">\alpha_1 = (1, 1, 0, 0)</span>，<span class="tex-math">\alpha_2 = (1, 0, 1, 0)</span>，<span class="tex-math">\alpha_3 = (-1, 0, 0, 1)</span>，<span class="tex-math">\alpha_4 = (1, -1, -1, 1)</span>．（10分）</p>
<p><strong>【解答】</strong> 用 Schmidt 正交化将上述向量（记为列向量）化为 <span class="tex-math">\mathbb{R}^4</span> 在该内积（记作 <span class="tex-math">\langle X, Y \rangle = \sum_{i=1}^4 x_i y_i</span>）下的一组标准正交基： <span class="tex-math tex-display">\begin{gather*}
e_1 = \frac{\beta_1}{|\beta_1|} = \begin{pmatrix} \frac{\sqrt{2}}{2} \\ \frac{\sqrt{2}}{2} \\ 0 \\ 0 \end{pmatrix}, \\
\beta_2 = \alpha_2 - \langle \alpha_2, e_1 \rangle e_1 = \begin{pmatrix} \frac{1}{2} \\ -\frac{1}{2} \\ 1 \\ 0 \end{pmatrix},\qquad
e_2 = \frac{\beta_2}{|\beta_2|} = \begin{pmatrix} \frac{\sqrt{6}}{6} \\ -\frac{\sqrt{6}}{6} \\ \frac{\sqrt{6}}{3} \\ 0 \end{pmatrix}, \\
\beta_3 = \alpha_3 - \langle \alpha_3, e_1 \rangle e_1 - \langle \alpha_3, e_2 \rangle e_2 = \begin{pmatrix} -\frac{1}{3} \\ \frac{1}{3} \\ \frac{1}{3} \\ 1 \end{pmatrix},\qquad
e_3 = \frac{\beta_3}{|\beta_3|} = \begin{pmatrix} -\frac{\sqrt{3}}{6} \\ \frac{\sqrt{3}}{6} \\ \frac{\sqrt{3}}{6} \\ \frac{\sqrt{3}}{2} \end{pmatrix}, \\
\beta_4 = \alpha_4 - \langle \alpha_4, e_1 \rangle e_1 - \langle \alpha_4, e_2 \rangle e_2 - \langle \alpha_4, e_3 \rangle e_3 = \begin{pmatrix} 1 \\ -1 \\ -1 \\ 1 \end{pmatrix},\qquad
e_4 = \frac{\beta_4}{|\beta_4|} = \begin{pmatrix} \frac{1}{2} \\ -\frac{1}{2} \\ -\frac{1}{2} \\ \frac{1}{2} \end{pmatrix}.
\end{gather*}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>已知三阶实对称矩阵 <span class="tex-math">A</span> 的特征值为 <span class="tex-math">1, 2, 3</span>，并且有 <span class="tex-math">\alpha_1 = (-1, -1, 1)^T</span>，<span class="tex-math">\alpha_2 = (1, -2, -1)^T</span> 分别为属于特征值 <span class="tex-math">1</span> 和 <span class="tex-math">2</span> 的特征向量．（16分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">A</span> 的属于特征值 <span class="tex-math">3</span> 的特征向量的全体．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求矩阵 <span class="tex-math">A</span>．</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-errata">（勘误：原参考解答将题中 <span class="tex-math">\alpha_2 = (1, -2, -1)^T</span> 误抄为 <span class="tex-math">\alpha_2 = (1, -2, -2)^T</span>，以下为原解答基于误抄向量给出的计算过程，与题干不符）</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>我们知道，实对称矩阵属于不同特征值的特征向量是互相垂直的，所以特征值 <span class="tex-math">3</span> 的特征向量一定与 <span class="tex-math">\alpha_1, \alpha_2</span> 垂直．设 <span class="tex-math">\alpha_3 = \begin{pmatrix} x_1 &amp; x_2 &amp; x_3 \end{pmatrix}^T</span> 是属于特征值 <span class="tex-math">3</span> 的特征向量，则通过与 <span class="tex-math">\alpha_1, \alpha_2</span> 内积等于 <span class="tex-math">0</span> 可以得到如下方程组： <span class="tex-math tex-display">\begin{cases}
-x_1 - x_2 + x_3 = 0, \\
x_1 - 2x_2 - 2x_3 = 0.
\end{cases}</span> 解方程得到 <span class="tex-math tex-display">\alpha_3 = t\begin{pmatrix} -4 &amp; 1 &amp; -3 \end{pmatrix}^T.</span> <span class="exam-errata">（勘误：未注明 <span class="tex-math">t \neq 0</span>）</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>根据 (1) 中求出的特征向量，我们就能将 <span class="tex-math">A</span> 相似到一个对角阵，过程如下： <span class="tex-math tex-display">A\begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 \end{pmatrix}
= \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 \end{pmatrix}
\begin{pmatrix} 1 &amp; 0 &amp; 0 \\ 0 &amp; 2 &amp; 0 \\ 0 &amp; 0 &amp; 3 \end{pmatrix}</span> <span class="tex-math tex-display">\Rightarrow A
= \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 \end{pmatrix}
\begin{pmatrix} 1 &amp; 0 &amp; 0 \\ 0 &amp; 2 &amp; 0 \\ 0 &amp; 0 &amp; 3 \end{pmatrix}
\begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 \end{pmatrix}^{-1}
= \begin{pmatrix}
\frac{30}{13} &amp; -\frac{15}{26} &amp; \frac{19}{26} \\
-\frac{6}{13} &amp; \frac{21}{13} &amp; \frac{2}{13} \\
\frac{10}{13} &amp; \frac{4}{13} &amp; \frac{27}{13}
\end{pmatrix}.</span></p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">A = (a_{ij})</span> 为正定矩阵，<span class="tex-math">d_{n-1}</span> 是 <span class="tex-math">A</span> 的 <span class="tex-math">n - 1</span> 阶顺序主子式．证明：<span class="tex-math">\det A \leqslant a_{nn} d_{n-1}</span>．（8分）</p>
<p><strong>【解答】</strong> 本题考虑使用数学归纳法．首先，对 <span class="tex-math">n = 2</span>， <span class="tex-math tex-display">\det(A) \leqslant a_{11} a_{22} - a_{12}^2 \leqslant a_{11} a_{22}</span> <span class="exam-errata">（勘误：第一个 <span class="tex-math">\leqslant</span> 应为 <span class="tex-math">=</span>）</span> 结论成立．假设 <span class="tex-math">n - 1</span> 时情况成立，下面考虑 <span class="tex-math">n</span> 的情况．</p>
<p>对矩阵 <span class="tex-math">A</span> 进行如下分块： <span class="tex-math tex-display">A = \begin{pmatrix} A_{n-1} &amp; \alpha \\ \alpha^T &amp; a_{nn} \end{pmatrix},</span> 其中 <span class="tex-math">A_{n-1}</span> 是 <span class="tex-math">n - 1</span> 阶方阵．由于 <span class="tex-math">A</span> 正定，所以 <span class="tex-math">A</span> 的各阶顺序主子式大于 <span class="tex-math">0</span>，所以 <span class="tex-math">A_{n-1}</span> 的各阶顺序主子式大于 <span class="tex-math">0</span>，所以 <span class="tex-math">A_{n-1}</span> 正定，所以 <span class="tex-math">A_{n-1}</span> 可逆．对 <span class="tex-math">A</span> 做合同变换如下： <span class="tex-math tex-display">\begin{align*}
&amp;\begin{pmatrix} I_{n-1} &amp; 0 \\ -\alpha^T A_{n-1}^{-1} &amp; 1 \end{pmatrix}
\begin{pmatrix} A_{n-1} &amp; \alpha \\ \alpha^T &amp; a_{nn} \end{pmatrix}
\begin{pmatrix} I_{n-1} &amp; -A_{n-1}^{-1} \alpha \\ 0 &amp; 1 \end{pmatrix} \\
&amp;\qquad = \begin{pmatrix} A_{n-1} &amp; 0 \\ 0 &amp; a_{nn} - \alpha^T A_{n-1} \alpha \end{pmatrix}.
\end{align*}</span> <span class="exam-errata">（勘误：右下角中 <span class="tex-math">A_{n-1}</span> 应为 <span class="tex-math">A_{n-1}^{-1}</span>）</span> 注意到上述合同变换所用到的初等矩阵的行列式都为 <span class="tex-math">1</span>，因此 <span class="tex-math">A</span> 的行列式就是上述准对角阵的行列式，即 <span class="tex-math tex-display">\det(A) = \det(A_{n-1})(a_{nn} - \alpha^T A_{n-1} \alpha).</span> <span class="exam-errata">（勘误：二次型中 <span class="tex-math">A_{n-1}</span> 应为 <span class="tex-math">A_{n-1}^{-1}</span>）</span> 因为 <span class="tex-math">A_{n-1}</span> 正定，所以 <span class="tex-math tex-display">\alpha^T A_{n-1} \alpha \geqslant 0.</span> <span class="exam-errata">（勘误：<span class="tex-math">A_{n-1}</span> 应为 <span class="tex-math">A_{n-1}^{-1}</span>）</span> 所以就可以得到 <span class="tex-math tex-display">\det(A) \leqslant \det(A_{n-1}) a_{nn} = a_{nn} d_{n-1}.</span></p>
</dd>
</dl>
</div>
