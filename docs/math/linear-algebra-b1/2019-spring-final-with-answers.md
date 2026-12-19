---
title: "2019 年春季学期线性代数 B1 期末试卷及参考解答"
---

# 2019 年春季学期线性代数 B1 期末试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2019-spring-final) / [答案](/math/linear-algebra-b1/2019-spring-final-answers) / **试题+答案** · [下载 PDF（90 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2019-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2019-spring-final/2019-spring-final.tex)

</div>

## 一、填空题（每题 5 分，共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 是 <span class="tex-math">\mathbb{R}^3</span> 的一组基，则由基 <span class="tex-math">\alpha_1, \frac{1}{2}\alpha_2, \frac{1}{3}a_3</span><span class="exam-errata">（勘误：原文作 <span class="tex-math">a_3</span>，应为 <span class="tex-math">\alpha_3</span>）</span>到 <span class="tex-math">\alpha_1 + \alpha_2, \alpha_2 + \alpha_3, \alpha_3 + \alpha_1</span> 的过渡矩阵为 <span class="tex-math">\underline{\hspace{2.5cm}}</span>．</p>
<p><strong>【解答】</strong> （题干中 <span class="tex-math">a_3</span> 应为 <span class="tex-math">\alpha_3</span>．）直接计算可得本题答案为 <span class="tex-math tex-display">\begin{pmatrix}
1 &amp; 0 &amp; 1 \\
2 &amp; 2 &amp; 0 \\
0 &amp; 3 &amp; 3
\end{pmatrix}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^3</span> 上的线性变换 <span class="tex-math">\mathscr{A}</span> 在基 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 下的矩阵为 <span class="tex-math">\operatorname{diag}(1, 2, 3)</span>，则 <span class="tex-math">\mathscr{A}</span> 在基 <span class="tex-math">\alpha_1, \alpha_2 - \alpha_3, \alpha_3</span> 下的矩阵为 <span class="tex-math">\underline{\hspace{2.5cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\mathscr{A}\alpha_1 &amp;= \alpha_1, \\
\mathscr{A}(\alpha_2 - \alpha_3) &amp;= 2\alpha_2 - 3\alpha_3 = 2(\alpha_2 - \alpha_3) - \alpha_3, \\
\mathscr{A}\alpha_3 &amp;= 3\alpha_3,
\end{align*}</span> 则 <span class="tex-math tex-display">\mathscr{A}\begin{pmatrix} \alpha_1 &amp; \alpha_2 - \alpha_3 &amp; \alpha_3 \end{pmatrix}
= \begin{pmatrix} \alpha_1 &amp; \alpha_2 - \alpha_3 &amp; \alpha_3 \end{pmatrix}
\begin{pmatrix}
1 &amp; 0 &amp; 0 \\
0 &amp; 2 &amp; 0 \\
0 &amp; -1 &amp; 3
\end{pmatrix}.</span> 所以答案是 <span class="tex-math tex-display">\begin{pmatrix}
1 &amp; 0 &amp; 0 \\
0 &amp; 2 &amp; 0 \\
0 &amp; -1 &amp; 3
\end{pmatrix}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若矩阵 <span class="tex-math tex-display">\begin{pmatrix}
3 &amp; 0 &amp; 0 \\
0 &amp; 0 &amp; 1 \\
0 &amp; 1 &amp; x
\end{pmatrix}
\quad\text{与}\quad
\begin{pmatrix}
-1 &amp; 0 &amp; 0 \\
0 &amp; y &amp; 0 \\
0 &amp; 0 &amp; 1
\end{pmatrix}</span> 相似，则 <span class="tex-math">x = \underline{\hspace{1.5cm}}</span>，<span class="tex-math">y = \underline{\hspace{1.5cm}}</span>．</p>
<p><strong>【解答】</strong> 记两个矩阵分别为 <span class="tex-math">A, B</span>．<span class="tex-math">A, B</span> 相似，所以特征值相同．因为 <span class="tex-math">B</span> 是对角阵，所以 <span class="tex-math">B</span> 的特征值就是 <span class="tex-math">-1, y, 1</span>，又注意到 <span class="tex-math">3</span> 是 <span class="tex-math">A</span> 的一个特征值，所以 <span class="tex-math">y = 3</span>；再考察两个矩阵的迹就可以得到 <span class="tex-math">x = 0</span>．</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>若实的正交矩阵 <span class="tex-math">A</span> 的每个元素都是 <span class="tex-math">\pm \frac{1}{2n}</span>，其中 <span class="tex-math">n \in \mathbb{N}^*</span>，则 <span class="tex-math">A</span> 的阶数为 <span class="tex-math">\underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">A</span> 的阶数为 <span class="tex-math">m</span>．因为 <span class="tex-math">A</span> 是正交阵，所以 <span class="tex-math">A</span> 的行向量组是一组标准正交基，所以模长为 <span class="tex-math">1</span>，即 <span class="tex-math tex-display">\frac{m}{4n^2} = 1,</span> 所以 <span class="tex-math">m = 4n^2</span>．</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>若实二次型 <span class="tex-math">Q(x_1, x_2, x_3) = tx_1^2 + 2x_2^2 + 2x_3^2 + 2\sqrt{2}x_1x_2 + 2(t - 1)x_1x_3</span> 正定，则参数 <span class="tex-math">t</span> 满足 <span class="tex-math">\underline{\hspace{2.5cm}}</span>．</p>
<p><strong>【解答】</strong> 二次型 <span class="tex-math">Q</span> 对应的矩阵为 <span class="tex-math tex-display">A = \begin{pmatrix}
t &amp; \sqrt{2} &amp; t - 1 \\
\sqrt{2} &amp; 2 &amp; 0 \\
t - 1 &amp; 0 &amp; 2
\end{pmatrix}.</span> <span class="tex-math">Q</span> 正定等价于 <span class="tex-math">A</span> 正定，等价于 <span class="tex-math">A</span> 的顺序主子式全正，即 <span class="tex-math tex-display">\begin{align*}
t &amp;&gt; 0, \\
2t - 2 &amp;&gt; 0, \\
-2t^2 + 8t - 6 &amp;&gt; 0.
\end{align*}</span> 最终解得 <span class="tex-math">1 &lt; t &lt; 3</span>．</p>
</dd>
</dl>
</div>

## 二、判断题（每题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">n</span> 阶方阵 <span class="tex-math">A_1, A_2, B_1, B_2</span> 满足相似等价关系 <span class="tex-math">A_1 \sim B_1, A_2 \sim B_2</span>，则 <span class="tex-math">A_1 + A_2 \sim B_1 + B_2</span>．</p>
<p><strong>【解答】</strong> <strong>错误．</strong> 考虑 <span class="tex-math tex-display">A_1 = A_2 = B_1 = \begin{pmatrix} 2 &amp; 0 \\ 0 &amp; 0 \end{pmatrix}, \qquad
B_2 = \begin{pmatrix} 0 &amp; 0 \\ 0 &amp; 2 \end{pmatrix}</span> 即可，<span class="tex-math">A_1 + A_2</span> 与 <span class="tex-math">B_1 + B_2</span> 的特征值不相同，从而不相似．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若两个同阶实对称矩阵具有相同的特征多项式，则这两个方阵相似．</p>
<p><strong>【解答】</strong> <strong>正确．</strong> 因为两个矩阵有相同的特征多项式，所以它们的特征值相同，且重数对应相同．又因为它们是实对称阵，从而一定可以正交相似对角化，所以它们相似到相同的对角阵，从而两个矩阵相似．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>在实 <span class="tex-math">\mathbb{R}^{m\times n}</span> 上定义 <span class="tex-math">(A, B) = \mathrm{tr}(A^{\mathrm{T}} B)</span>，则 <span class="tex-math">(\,,\,)</span> 是 <span class="tex-math">\mathbb{R}^{m\times n}</span> 上的一个内积．</p>
<p><strong>【解答】</strong> <strong>正确．</strong></p>
<p>线性性由 <span class="tex-math">\mathrm{tr}</span> 的线性性以及矩阵运算的线性性给出．</p>
<p>对称性： <span class="tex-math tex-display">(A, B) = \mathrm{tr}(A^{\mathrm{T}} B) = \mathrm{tr}((A^{\mathrm{T}} B)^{\mathrm{T}}) = \mathrm{tr}(B^{\mathrm{T}} A) = (B, A).</span></p>
<p>正定性：<span class="tex-math">(A, A) = \mathrm{tr}(A^{\mathrm{T}} A)</span> 是 <span class="tex-math">A</span> 中所有元素的平方和，所以有正定性．</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>矩阵 <span class="tex-math tex-display">\begin{pmatrix}
0 &amp; 0 &amp; 0 &amp; 1 \\
0 &amp; 0 &amp; 1 &amp; 0 \\
0 &amp; 1 &amp; 0 &amp; 0 \\
1 &amp; 0 &amp; 0 &amp; 0
\end{pmatrix}</span> 与 <span class="tex-math">4</span> 阶单位阵相合．</p>
<p><strong>【解答】</strong> <strong>错误．</strong> <span class="tex-math">4</span> 阶单位阵正定，但是给定矩阵的 <span class="tex-math">1</span> 阶顺序主子式为 <span class="tex-math">0</span>，从而非正定，因此与单位矩阵不相合．</p>
</dd>
</dl>
</div>

## 三、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>给定 <span class="tex-math">4</span> 阶方阵 <span class="tex-math">A = (\alpha_1, \alpha_2, \alpha_3, \alpha_4)</span>，其中 <span class="tex-math">\alpha_i</span> 为 <span class="tex-math">4</span> 维列向量，<span class="tex-math">i = 1, 2, 3, 4</span>，且 <span class="tex-math">\alpha_1, \alpha_2</span> 线性无关．若 <span class="tex-math">\alpha_1 = \alpha_2 + \alpha_3 = 3\alpha_3 + \alpha_4</span>，且 <span class="tex-math">\beta = \alpha_1 + \alpha_2 + \alpha_3 + \alpha_4</span>，求非齐次线性方程组 <span class="tex-math">Ax = \beta</span> 的通解．（14分）</p>
<p><strong>【解答】</strong> 由给定等式 <span class="tex-math tex-display">\alpha_1 = \alpha_2 + \alpha_3 = 3\alpha_3 + \alpha_4</span> 可得 <span class="tex-math tex-display">\begin{align*}
\alpha_3 &amp;= \alpha_1 - \alpha_2, \\
\alpha_4 &amp;= \alpha_1 - 3\alpha_3 = -2\alpha_1 + 3\alpha_2.
\end{align*}</span> 则方程 <span class="tex-math">Ax = \beta</span> 等价于方程 <span class="tex-math tex-display">x_1\alpha_1 + x_2\alpha_2 + x_3\alpha_3 + x_4\alpha_4 = \alpha_1 + \alpha_2 + \alpha_3 + \alpha_4,</span> 等价于方程 <span class="tex-math tex-display">(x_1 + x_3 - 2x_4)\alpha_1 + (x_2 - x_3 + 3x_4 - 3)\alpha_2 = 0.</span> 由 <span class="tex-math">\alpha_1, \alpha_2</span> 线性无关，上述方程等价于 <span class="tex-math tex-display">\begin{cases}
x_1 + x_3 - 2x_4 = 0, \\
x_2 - x_3 + 3x_4 = 3.
\end{cases}</span> 所以原方程组的通解为 <span class="tex-math tex-display">x = \begin{pmatrix} 0 \\ 3 \\ 0 \\ 0 \end{pmatrix}
+ t_1 \begin{pmatrix} -1 \\ 1 \\ 1 \\ 0 \end{pmatrix}
+ t_2 \begin{pmatrix} 2 \\ -3 \\ 0 \\ 1 \end{pmatrix}
\qquad (t_1, t_2 \in \mathbb{R}).</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设实二次型 <span class="tex-math">Q(x, y, z) = -2x^2 + y^2 + z^2 + 4xy + 4xz + 8xz</span><span class="exam-errata">（勘误：由解答知末项应为 <span class="tex-math">8yz</span>）</span>．（18分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>利用正交变换将该二次型化为标准型，并写出相应的正交变换矩阵．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>判断 <span class="tex-math">Q(x, y, z) = -1</span> 在三维直角坐标系里所表示的曲面的类型．</p>
</dd>
</dl>
<p><strong>【解答】</strong> （按 <span class="tex-math">Q(x, y, z) = -2x^2 + y^2 + z^2 + 4xy + 4xz + 8yz</span> 解答．）</p>
<p>(1) 二次型对应的矩阵为 <span class="tex-math tex-display">A = \begin{pmatrix}
-2 &amp; 2 &amp; 2 \\
2 &amp; 1 &amp; 4 \\
2 &amp; 4 &amp; 1
\end{pmatrix},</span> 求出它的特征值为 <span class="tex-math tex-display">\lambda_1 = 6, \quad \lambda_2 = -3, \quad \lambda_3 = -3,</span> 对应的特征向量为 <span class="tex-math tex-display">x_1 = \begin{pmatrix} 1 \\ 2 \\ 2 \end{pmatrix}, \quad
x_2 = \begin{pmatrix} -2 \\ 0 \\ 1 \end{pmatrix}, \quad
x_3 = \begin{pmatrix} -2 \\ 1 \\ 0 \end{pmatrix}.</span> 经过正交化之后得到一组标准正交基 <span class="tex-math tex-display">e_1 = \begin{pmatrix} \frac{1}{3} \\ \frac{2}{3} \\ \frac{2}{3} \end{pmatrix}, \quad
e_2 = \begin{pmatrix} -\frac{2\sqrt{5}}{5} \\ 0 \\ \frac{\sqrt{5}}{5} \end{pmatrix}, \quad
e_3 = \begin{pmatrix} -\frac{2\sqrt{5}}{15} \\ \frac{\sqrt{5}}{3} \\ \frac{4\sqrt{5}}{15} \end{pmatrix}.</span> <span class="exam-errata">（勘误：向量 <span class="tex-math">e_3</span> 第三分量应为 <span class="tex-math">-\frac{4\sqrt{5}}{15}</span>）</span> 令 <span class="tex-math">P = \begin{pmatrix} e_1 &amp; e_2 &amp; e_3 \end{pmatrix}</span>，则 <span class="tex-math tex-display">AP = P \begin{pmatrix} 6 &amp; 0 &amp; 0 \\ 0 &amp; -3 &amp; 0 \\ 0 &amp; 0 &amp; -3 \end{pmatrix},</span> 即 <span class="tex-math tex-display">P^{\mathrm{T}} A P = \begin{pmatrix} 6 &amp; 0 &amp; 0 \\ 0 &amp; -3 &amp; 0 \\ 0 &amp; 0 &amp; -3 \end{pmatrix}.</span></p>
<p>(2) 结合 (1)，方程的标准型为 <span class="tex-math tex-display">6\tilde{x}^2 - 3\tilde{y}^2 - 3\tilde{z}^2 = -1,</span> 所以是单叶双曲面．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>证明：<span class="tex-math">n</span> 阶全 <span class="tex-math">1</span> 方阵 <span class="tex-math tex-display">\begin{pmatrix}
1 &amp; 1 &amp; \cdots &amp; 1 \\
1 &amp; 1 &amp; \cdots &amp; 1 \\
\vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
1 &amp; 1 &amp; \cdots &amp; 1 \\
1 &amp; 1 &amp; \cdots &amp; 1
\end{pmatrix}</span> 与同阶方阵 <span class="tex-math tex-display">\begin{pmatrix}
n &amp; 0 &amp; \cdots &amp; 0 \\
n - 1 &amp; 0 &amp; \cdots &amp; 0 \\
\vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
2 &amp; 0 &amp; \cdots &amp; 0 \\
1 &amp; 0 &amp; \cdots &amp; 0
\end{pmatrix}</span> 相似．（13分）</p>
<p><strong>【解答】</strong> 记 <span class="tex-math tex-display">A = \begin{pmatrix}
1 &amp; 1 &amp; \cdots &amp; 1 \\
1 &amp; 1 &amp; \cdots &amp; 1 \\
\vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
1 &amp; 1 &amp; \cdots &amp; 1
\end{pmatrix}, \qquad
B = \begin{pmatrix}
n &amp; 0 &amp; \cdots &amp; 0 \\
n - 1 &amp; 0 &amp; \cdots &amp; 0 \\
\vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
1 &amp; 0 &amp; \cdots &amp; 0
\end{pmatrix},</span> 下面来证明 <span class="tex-math">A, B</span> 都可以相似到对角阵 <span class="tex-math tex-display">\Lambda = \begin{pmatrix}
n &amp; 0 &amp; \cdots &amp; 0 \\
0 &amp; 0 &amp; \cdots &amp; 0 \\
\vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
0 &amp; 0 &amp; \cdots &amp; 0
\end{pmatrix}.</span> 首先考察 <span class="tex-math">B</span>．首先，可以观察到 <span class="tex-math">n, 0</span> 都是 <span class="tex-math">B</span> 的特征值（这里并没有观察到 <span class="tex-math">B</span> 只有这两个特征值）．考察这两个特征值的几何重数．方程 <span class="tex-math tex-display">Bx = 0</span> 的解空间的一组基为 <span class="tex-math tex-display">x_1 = \begin{pmatrix} 0 \\ 1 \\ 0 \\ \vdots \\ 0 \end{pmatrix}, \quad
x_2 = \begin{pmatrix} 0 \\ 0 \\ 1 \\ \vdots \\ 0 \end{pmatrix}, \quad \cdots, \quad
x_{n-1} = \begin{pmatrix} 0 \\ 0 \\ 0 \\ \vdots \\ 1 \end{pmatrix},</span> 所以特征值 <span class="tex-math">0</span> 的几何重数为 <span class="tex-math">n - 1</span>．方程 <span class="tex-math tex-display">(B - nI)x = 0</span> 的解空间的一组基为 <span class="tex-math tex-display">x_n = \begin{pmatrix} 1 \\ \frac{n-1}{n} \\ \frac{n-2}{n} \\ \vdots \\ \frac{1}{n} \end{pmatrix},</span> 所以特征值 <span class="tex-math">n</span> 的几何重数为 <span class="tex-math">1</span>．结合特征值几何重数之和不超过 <span class="tex-math">n</span> 可以知道 <span class="tex-math">B</span> 没有其它特征值，且因为 <span class="tex-math">B</span> 有 <span class="tex-math">n</span> 个线性无关的特征向量，所以 <span class="tex-math">B</span> 可相似对角化，结合重数可以得到 <span class="tex-math">B</span> 相似于 <span class="tex-math">\Lambda</span>．</p>
<p>再来考察 <span class="tex-math">A</span>．类似于上面分析特征值与特征向量就可以．首先通过上面的分析，可以猜测 <span class="tex-math">0, n</span> 是 <span class="tex-math">A</span> 的特征值，下面来考察对应的方程组．<span class="tex-math">Ax = 0</span> 的解空间的一组基为 <span class="tex-math tex-display">x_1 = \begin{pmatrix} 1 \\ -1 \\ 0 \\ \vdots \\ 0 \end{pmatrix}, \quad
x_2 = \begin{pmatrix} 1 \\ 0 \\ -1 \\ \vdots \\ 0 \end{pmatrix}, \quad \cdots, \quad
x_{n-1} = \begin{pmatrix} 1 \\ 0 \\ 0 \\ \vdots \\ -1 \end{pmatrix},</span> 所以 <span class="tex-math">0</span> 是 <span class="tex-math">A</span> 的特征值，且几何重数为 <span class="tex-math">n - 1</span>．方程 <span class="tex-math">(A - nI)x = 0</span> 的解空间的一组基为 <span class="tex-math tex-display">x_n = \begin{pmatrix} 1 \\ 1 \\ 1 \\ \vdots \\ 1 \end{pmatrix},</span> 所以 <span class="tex-math">n</span> 是 <span class="tex-math">A</span> 的特征值，且几何重数为 <span class="tex-math">1</span>．因为几何重数之和不能超过 <span class="tex-math">n</span>，所以 <span class="tex-math">A</span> 只有这两个特征值，且考察重数可以得到 <span class="tex-math">A</span> 可以相似对角化到 <span class="tex-math">\Lambda</span>．</p>
<p>综上，<span class="tex-math">A, B</span> 都相似于 <span class="tex-math">\Lambda</span>，从而 <span class="tex-math">A, B</span> 相似．</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">V</span> 为 <span class="tex-math">n</span> 维欧式空间，<span class="tex-math">\alpha_1, \cdots, \alpha_s \in V</span>，对于 <span class="tex-math">s</span> 阶矩阵 <span class="tex-math">A = (a_{ij})_{s\times s}</span>，其中 <span class="tex-math">a_{ij} = (\alpha_i, \alpha_j)</span>，证明：矩阵 <span class="tex-math">A</span> 的秩等于向量组 <span class="tex-math">\alpha_1, \cdots, \alpha_s</span> 的秩．（10分）</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\alpha_1, \cdots, \alpha_s</span> 的秩是 <span class="tex-math">r</span>，不妨设 <span class="tex-math">\alpha_1, \cdots, \alpha_r</span> 线性无关．</p>
<p>先来证明 <span class="tex-math">\operatorname{rank}(A) \geqslant r</span>．将 <span class="tex-math">A</span> 分块为 <span class="tex-math tex-display">\begin{pmatrix} A_{11} &amp; A_{12} \\ A_{21} &amp; A_{22} \end{pmatrix},</span> 其中 <span class="tex-math">A_{11}</span> 是 <span class="tex-math">r</span> 阶方阵．则对任意的 <span class="tex-math">x \in \mathbb{R}^r</span>， <span class="tex-math tex-display">x^{\mathrm{T}} A_{11} x = (x_1\alpha_1 + \cdots + x_r\alpha_r,\, x_1\alpha_1 + \cdots + x_r\alpha_r) \geqslant 0.</span> 由 <span class="tex-math">\alpha_1, \cdots, \alpha_r</span> 线性无关知等号成立当且仅当 <span class="tex-math">x = 0</span>．所以 <span class="tex-math">A_{11}</span> 正定，从而 <span class="tex-math">\operatorname{rank}(A_{11}) = r</span>，所以 <span class="tex-math">\operatorname{rank}(A) \geqslant \operatorname{rank}(A_{11}) = r</span>．</p>
<p>下面再来证明 <span class="tex-math">\operatorname{rank}(A) \leqslant r</span>．因为 <span class="tex-math">\alpha_1, \cdots, \alpha_r</span> 是向量组 <span class="tex-math">\alpha_1, \cdots, \alpha_s</span> 的一个极大无关组，所以 <span class="tex-math">\forall t = r + 1, \cdots, s</span>，<span class="tex-math">\alpha_t</span> 可以被 <span class="tex-math">\alpha_1, \cdots, \alpha_r</span> 线性表示．设 <span class="tex-math tex-display">\alpha_t = \lambda_{t1}\alpha_1 + \cdots + \lambda_{tr}\alpha_r, \qquad t = r + 1, \cdots, s,</span> 则 <span class="tex-math tex-display">(\alpha_t, \alpha_i) = \lambda_{t1}(\alpha_i, \alpha_1) + \cdots + \lambda_{tr}(\alpha_i, \alpha_r), \qquad t = r + 1, \cdots, s,\; i = 1, \cdots, s,</span> 即 <span class="tex-math">A</span> 的后 <span class="tex-math">s - r</span> 行可以被前 <span class="tex-math">r</span> 行线性表示．所以 <span class="tex-math">\operatorname{rank}(A) \leqslant r</span>．</p>
<p>综上，<span class="tex-math">\operatorname{rank}(A) = r</span>．</p>
</dd>
</dl>
</div>
