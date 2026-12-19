---
title: "2018 年春季学期线性代数 B1 期末试卷参考解答"
---

# 2018 年春季学期线性代数 B1 期末试卷参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2018-spring-final) / **答案** / [试题+答案](/math/linear-algebra-b1/2018-spring-final-with-answers) · [下载 PDF（83 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2018-spring-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2018-spring-final/2018-spring-final.tex)

</div>

## 一、填空题（每题 4 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>记系数矩阵为 <span class="tex-math">A</span>，增广矩阵为 <span class="tex-math">C = \begin{pmatrix} A &amp; b \end{pmatrix}</span>，则原方程组有无穷多组解等价于 <span class="tex-math">\operatorname{rank}(A) = \operatorname{rank}(C) &lt; 3</span>. 对增广矩阵做初等变换可得 <span class="tex-math tex-display">\begin{align*}
\begin{pmatrix}
\lambda &amp; 1 &amp; 1 &amp; 1 \\
1 &amp; \lambda &amp; 1 &amp; \lambda \\
1 &amp; 1 &amp; \lambda &amp; \lambda^2
\end{pmatrix}
&amp;\to
\begin{pmatrix}
0 &amp; 1 - \lambda^2 &amp; 1 - \lambda &amp; 1 - \lambda^2 \\
1 &amp; \lambda &amp; 1 &amp; \lambda \\
0 &amp; 1 - \lambda &amp; \lambda - 1 &amp; \lambda^2 - \lambda
\end{pmatrix} \\
&amp;\to
\begin{pmatrix}
0 &amp; -\lambda^2 - \lambda + 2 &amp; 0 &amp; 1 - \lambda \\
1 &amp; \lambda &amp; 1 &amp; \lambda \\
0 &amp; 1 - \lambda &amp; \lambda - 1 &amp; \lambda^2 - \lambda
\end{pmatrix}.
\end{align*}</span> 所以原命题等价于 <span class="tex-math tex-display">-\lambda^2 - \lambda + 2 = 1 - \lambda = 0,</span> 等价于 <span class="tex-math">\lambda = 1</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>原命题等价于矩阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 &amp; 1 \\ 1 &amp; 2 &amp; 3 \\ 2 &amp; 3 &amp; t \end{pmatrix}</span> 的秩为 <span class="tex-math">2</span>. 做初等变换： <span class="tex-math tex-display">\begin{pmatrix} 1 &amp; 1 &amp; 1 \\ 1 &amp; 2 &amp; 3 \\ 2 &amp; 3 &amp; t \end{pmatrix}
\to
\begin{pmatrix} 1 &amp; 1 &amp; 1 \\ 0 &amp; 1 &amp; 2 \\ 0 &amp; 1 &amp; t - 2 \end{pmatrix}.</span> 所以要求 <span class="tex-math">t - 2 = 2</span>，则 <span class="tex-math">t = 4</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">I + A</span> 的特征值为 <span class="tex-math">A</span> 的特征值加一，即 <span class="tex-math">2, -2, -3</span>，所以 <span class="tex-math">\det(I + A) = \prod_{i=1}^{3} \lambda_i = 12</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math tex-display">\alpha = \alpha_1 + \alpha_3 = \frac{1}{2}\beta_3 + \frac{1}{2}\beta_1 - \beta_2,</span> 所以 <span class="tex-math">\alpha</span> 在基 (II) 下的坐标为 <span class="tex-math">\begin{pmatrix} \frac{1}{2} &amp; -1 &amp; \frac{1}{2} \end{pmatrix}</span>.</p>
<p><span class="exam-errata">（勘误：原参考解答复述题干时将 <span class="tex-math">\beta_3</span> 误写作 <span class="tex-math">\alpha_1 + \alpha_2 + 3\alpha_3</span>，其求解过程与本卷 <span class="tex-math">\beta_3 = \alpha_1 + \alpha_2 + 2\alpha_3</span> 一致）</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>实对称矩阵不同特征值对应的特征向量彼此正交，所以由三个向量两两做内积等于 <span class="tex-math">0</span> 可以列出三个方程： <span class="tex-math tex-display">\begin{cases}
a - 1 = 0, \\
ac - 2 = 0, \\
b + c + 2 = 0.
\end{cases}</span> 解方程得到 <span class="tex-math tex-display">\begin{cases}
a = 1, \\
b = -4, \\
c = 2.
\end{cases}</span> 代入到 <span class="tex-math">B</span> 计算就可以得到 <span class="tex-math">\det(B) = -18</span>.</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>二次型对应的矩阵为 <span class="tex-math tex-display">\begin{pmatrix}
t &amp; 1 &amp; 0 \\
1 &amp; t &amp; 0 \\
0 &amp; 0 &amp; t
\end{pmatrix}.</span> 二次型正定等价于矩阵正定，等价于顺序主子式全正，于是得到（第三个不等式可以被前两个替换，这里不列出了）： <span class="tex-math tex-display">t &gt; 0,\qquad t^2 - 1 &gt; 0.</span> 解不等式得到 <span class="tex-math">t &gt; 1</span>（即 <span class="tex-math">t \in (1, +\infty)</span>）.</p>
</dd>
</dl>
</div>

## 二、判断题（每题 6 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>错误的。</p>
<p>记题中两矩阵分别为 <span class="tex-math">A, B</span>. 下面证明 <span class="tex-math">A</span> 不可对角化. 考虑 <span class="tex-math">1</span> 对应的特征子空间，即方程 <span class="tex-math">(A - I)x = 0</span> 的解. 容易知道解空间的一组基为 <span class="tex-math tex-display">x = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}.</span> 但是 <span class="tex-math">1</span> 的代数重数是 <span class="tex-math">2</span>，所以特征值 <span class="tex-math">1</span> 的几何重数小于代数重数，则 <span class="tex-math">A</span> 不可对角化，从而无法相似于 <span class="tex-math">B</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>正确的。</p>
<p>依次验证正定性、对称性、线性性即可.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>错误的。</p>
<p>考虑 <span class="tex-math">\alpha_1 = \begin{pmatrix} 1 &amp; 0 \end{pmatrix}</span>，<span class="tex-math">\alpha_2 = \begin{pmatrix} 1 &amp; 1 \end{pmatrix}</span>，<span class="tex-math">\beta = \begin{pmatrix} 0 &amp; 1 \end{pmatrix}</span> 即可.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>正确的。</p>
<p>首先，因为 <span class="tex-math">A</span> 正定，所以顺序主子式全正，所以 <span class="tex-math">A_1</span> 正定. 因为 <span class="tex-math">A</span> 是实对称阵，所以 <span class="tex-math">C = B^T</span>. 对 <span class="tex-math">A</span> 做合同变换可得 <span class="tex-math tex-display">\begin{pmatrix} I &amp; 0 \\ -B^T &amp; I \end{pmatrix}
\begin{pmatrix} A_1 &amp; B \\ B^T &amp; A_2 \end{pmatrix}
\begin{pmatrix} I &amp; -B \\ 0 &amp; I \end{pmatrix}
=
\begin{pmatrix} A_1 &amp; 0 \\ 0 &amp; A_2 - B^T B \end{pmatrix}.</span> 合同变换保持正定性不变，再次考察顺序主子式可得 <span class="tex-math">A_2 - B^T B</span> 正定. 注意到正定矩阵加上半正定矩阵仍然是正定矩阵，所以 <span class="tex-math tex-display">A_2 = (A_2 - B^T B) + B^T B</span> 仍为正定矩阵.</p>
<p><span class="exam-errata">（勘误：原式合同变换遗漏 <span class="tex-math">A_1^{-1}</span>，应为 <span class="tex-math">\begin{pmatrix} I &amp; 0 \\ -B^T A_1^{-1} &amp; I \end{pmatrix}</span> <span class="tex-math">\begin{pmatrix} A_1 &amp; B \\ B^T &amp; A_2 \end{pmatrix}</span> <span class="tex-math">\begin{pmatrix} I &amp; -A_1^{-1} B \\ 0 &amp; I \end{pmatrix}</span> <span class="tex-math">= \begin{pmatrix} A_1 &amp; 0 \\ 0 &amp; A_2 - B^T A_1^{-1} B \end{pmatrix}</span>，且因 <span class="tex-math">A_1</span> 正定故 <span class="tex-math">B^T A_1^{-1} B</span> 半正定）</span></p>
</dd>
</dl>
</div>

## 三、解答题（共 52 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>可以.</p>
<p>由线性方程组解的结构可知，<span class="tex-math">\begin{pmatrix} 1 \\ -1 \\ 0 \\ 2 \end{pmatrix}</span> 是方程组 <span class="tex-math">Ax = 0</span> 的解，则 <span class="tex-math tex-display">\alpha_1 - \alpha_2 + 2\alpha_4 = 0,</span> 从而 <span class="tex-math tex-display">\alpha_1 = \alpha_2 - 2\alpha_4.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>不可以.</p>
<p>假设可以，设 <span class="tex-math tex-display">\alpha_3 = \lambda_1 \alpha_1 + \lambda_2 \alpha_2 + \lambda_4 \alpha_4,</span> 则 <span class="tex-math">\begin{pmatrix} \lambda_1 \\ \lambda_2 \\ -1 \\ \lambda_4 \end{pmatrix}</span> 是方程组 <span class="tex-math">Ax = 0</span> 的解，所以 <span class="tex-math">Ax = 0</span> 的解空间至少是二维的，与 <span class="tex-math">Ax = b</span> 的通解形式矛盾.</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\begin{pmatrix} \beta_1 &amp; \beta_2 &amp; \beta_3 \end{pmatrix} = \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 \end{pmatrix} T</span>，则 <span class="tex-math tex-display">T = \begin{pmatrix}
2 &amp; 3 &amp; 1 \\
3 &amp; 4 &amp; 2 \\
3 &amp; 1 &amp; 2
\end{pmatrix}.</span> 于是就可以得到 <span class="tex-math tex-display">\sigma \begin{pmatrix} \beta_1 &amp; \beta_2 &amp; \beta_3 \end{pmatrix}
= \sigma \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 \end{pmatrix} T.</span> 结合题目条件得到 <span class="tex-math tex-display">\sigma \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 \end{pmatrix}
= \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 \end{pmatrix} A,</span> 所以就可以得到 <span class="tex-math tex-display">\sigma \begin{pmatrix} \beta_1 &amp; \beta_2 &amp; \beta_3 \end{pmatrix}
= \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 \end{pmatrix} AT
= \begin{pmatrix} \beta_1 &amp; \beta_2 &amp; \beta_3 \end{pmatrix} T^{-1} A T.</span> 于是 <span class="tex-math">\sigma</span> 在基 (II) 下的矩阵为 <span class="tex-math tex-display">T^{-1} A T = \begin{pmatrix}
-\frac{61}{3} &amp; -32 &amp; -\frac{32}{3} \\[4pt]
\frac{38}{3} &amp; 18 &amp; \frac{16}{3} \\[4pt]
\frac{44}{3} &amp; 16 &amp; \frac{25}{3}
\end{pmatrix}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math tex-display">\sigma(\xi) = \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 \end{pmatrix} A \begin{pmatrix} 1 \\ 6 \\ -1 \end{pmatrix}
= \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 \end{pmatrix} \begin{pmatrix} -56 \\ -78 \\ -56 \end{pmatrix},</span> 即 <span class="tex-math">\sigma(\xi)</span> 在基 (I) 下的坐标为 <span class="tex-math">\begin{pmatrix} -56 \\ -78 \\ -56 \end{pmatrix}</span>.</p>
<p>又 <span class="tex-math tex-display">\eta = 2\alpha_1 + 3\alpha_2 + 3\alpha_3 - 3\alpha_1 - 4\alpha_2 - \alpha_3 + \alpha_1 + 2\alpha_2 + 2\alpha_3 = \alpha_2 + 4\alpha_3,</span> 类似上面的做法可以得到 <span class="tex-math tex-display">\sigma(\eta) = \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 \end{pmatrix} A \begin{pmatrix} 0 \\ 1 \\ 4 \end{pmatrix}
= \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 \end{pmatrix} \begin{pmatrix} 9 \\ 17 \\ 17 \end{pmatrix},</span> 即 <span class="tex-math">\sigma(\eta)</span> 在基 (I) 下的坐标为 <span class="tex-math">\begin{pmatrix} 9 \\ 17 \\ 17 \end{pmatrix}</span>.</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>二次型对应的矩阵为 <span class="tex-math tex-display">A = \begin{pmatrix}
1 &amp; 2 &amp; 2 \\
2 &amp; 1 &amp; 2 \\
2 &amp; 2 &amp; 1
\end{pmatrix}.</span> 计算得到特征值为 <span class="tex-math tex-display">\lambda_1 = 5,\qquad \lambda_2 = \lambda_3 = -1.</span> 对应的特征向量为 <span class="tex-math tex-display">x_1 = \begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix},\quad
x_2 = \begin{pmatrix} -1 \\ 0 \\ 1 \end{pmatrix},\quad
x_3 = \begin{pmatrix} -1 \\ 1 \\ 0 \end{pmatrix}.</span> 经过标准正交化之后得到的标准正交基为 <span class="tex-math tex-display">e_1 = \begin{pmatrix} \frac{\sqrt{3}}{3} \\[3pt] \frac{\sqrt{3}}{3} \\[3pt] \frac{\sqrt{3}}{3} \end{pmatrix},\quad
e_2 = \begin{pmatrix} -\frac{\sqrt{2}}{2} \\[3pt] 0 \\[3pt] \frac{\sqrt{2}}{2} \end{pmatrix},\quad
e_3 = \begin{pmatrix} -\frac{\sqrt{6}}{6} \\[3pt] \frac{\sqrt{6}}{3} \\[3pt] -\frac{\sqrt{6}}{6} \end{pmatrix}.</span> 则令 <span class="tex-math">P = \begin{pmatrix} e_1 &amp; e_2 &amp; e_3 \end{pmatrix}</span>，有 <span class="tex-math">A = P \begin{pmatrix} 5 &amp; &amp; \\ &amp; -1 &amp; \\ &amp; &amp; -1 \end{pmatrix} P^{-1}</span>，则经过线性变换 <span class="tex-math">y = P^{-1} x</span> 后二次型变成了标准型 <span class="tex-math">5y_1^2 - y_2^2 - y_3^2</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>根据上一问，标准型对应的方程为 <span class="tex-math tex-display">5\tilde{x}^2 - \tilde{y}^2 - \tilde{z}^2 = 1,</span> 因此是双叶双曲面.</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>假设 <span class="tex-math">\lambda</span> 是 <span class="tex-math">A</span> 的特征值，<span class="tex-math">x</span> 是对应的特征向量，则 <span class="tex-math tex-display">(A^2 + 3A + 2I)x = (\lambda^2 + 3\lambda + 2)x.</span> 另一方面，由题目条件可知 <span class="tex-math tex-display">(A^2 + 3A + 2I)x = 0,</span> 于是得到方程 <span class="tex-math tex-display">\lambda^2 + 3\lambda + 2 = 0,</span> 解得 <span class="tex-math">\lambda = -1</span> 或 <span class="tex-math">\lambda = -2</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由伴随矩阵的定义得到 <span class="tex-math tex-display">A^* = \det(A) A^{-1}.</span> 首先，因为 <span class="tex-math">A</span> 实对称，所以 <span class="tex-math">A^{-1}</span> 实对称，则 <span class="tex-math">A^*</span> 实对称. 另外还可以得到 <span class="tex-math">A^*</span> 的特征值是 <span class="tex-math">A^{-1}</span> 的 <span class="tex-math">\det(A)</span> 倍. 下面分别考虑 <span class="tex-math">\det(A)</span> 与 <span class="tex-math">A^{-1}</span> 的特征值：</p>
<p><span class="tex-math">\det(A) = \prod_{i=1}^{n} \lambda_i</span>. 在 (1) 中已经证明了 <span class="tex-math">A</span> 的特征值全是负的，在 (2) 中又有条件 <span class="tex-math">n</span> 为奇数，所以 <span class="tex-math">\det(A) &lt; 0</span>.</p>
<p><span class="tex-math">A^{-1}</span> 的特征值为 <span class="tex-math">A</span> 的倒数，即 <span class="tex-math">-1</span> 或 <span class="tex-math">-\frac{1}{2}</span>.</p>
<p>结合上述，可以得到 <span class="tex-math">A^*</span> 的特征值全正，从而正定.</p>
</dd>
</dl>
</dd>
</dl>
</div>
