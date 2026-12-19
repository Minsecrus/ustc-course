---
title: "2018 年秋季学期线性代数 B1 期末试卷参考解答"
---

# 2018 年秋季学期线性代数 B1 期末试卷参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2018-fall-final) / **答案** / [试题+答案](/math/linear-algebra-b1/2018-fall-final-with-answers) · [下载 PDF（85 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2018-fall-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2018-fall-final/2018-fall-final.tex)

</div>

## 一、填空题（每题 4 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>令 <span class="tex-math">B = \begin{pmatrix} 0 &amp; 0 &amp; 1 \\ 0 &amp; 1 &amp; 0 \\ 1 &amp; 0 &amp; 0 \end{pmatrix}</span>，则原矩阵 <span class="tex-math">A = I + B</span>，且 <span class="tex-math">B^2 = I</span>．则 <span class="tex-math tex-display">A^4 = I + 4B + 6B^2 + 4B^3 + B^4 = 8I + 8B = \begin{pmatrix} 8 &amp; 0 &amp; 8 \\ 0 &amp; 16 &amp; 0 \\ 8 &amp; 0 &amp; 8 \end{pmatrix}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>只需要考察对应的矩阵的秩即可． <span class="tex-math tex-display">\begin{align*}
\begin{pmatrix}
1 &amp; 1 &amp; 1 &amp; 1 \\
1 &amp; 2 &amp; 3 &amp; 4 \\
2 &amp; 3 &amp; 4 &amp; 5 \\
1 &amp; -2 &amp; 2 &amp; -1
\end{pmatrix}
&amp;\to \begin{pmatrix}
1 &amp; 1 &amp; 1 &amp; 1 \\
0 &amp; 1 &amp; 2 &amp; 3 \\
0 &amp; 1 &amp; 2 &amp; 3 \\
0 &amp; -3 &amp; 1 &amp; -2
\end{pmatrix}
\to \begin{pmatrix}
1 &amp; 1 &amp; 1 &amp; 1 \\
0 &amp; 1 &amp; 2 &amp; 3 \\
0 &amp; 0 &amp; 0 &amp; 0 \\
0 &amp; 0 &amp; 7 &amp; 7
\end{pmatrix}.
\end{align*}</span> 则原向量组的秩为 <span class="tex-math">3</span>．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>记系数矩阵为 <span class="tex-math">A</span>，增广矩阵为 <span class="tex-math">C = \begin{pmatrix} A &amp; b \end{pmatrix}</span>，则原方程组有无穷多组解等价于 <span class="tex-math">\operatorname{rank}(A) = \operatorname{rank}(C) &lt; 3</span>．对增广矩阵做初等变换可得 <span class="tex-math tex-display">\begin{align*}
\begin{pmatrix}
\lambda &amp; 1 &amp; 1 &amp; 1 \\
1 &amp; \lambda &amp; 1 &amp; \lambda \\
1 &amp; 1 &amp; \lambda &amp; \lambda^2
\end{pmatrix}
&amp;\to \begin{pmatrix}
0 &amp; 1 - \lambda^2 &amp; 1 - \lambda &amp; 1 - \lambda^2 \\
1 &amp; \lambda &amp; 1 &amp; \lambda \\
0 &amp; 1 - \lambda &amp; \lambda - 1 &amp; \lambda^2 - \lambda
\end{pmatrix} \\
&amp;\to \begin{pmatrix}
0 &amp; -\lambda^2 - \lambda + 2 &amp; 0 &amp; 1 - \lambda \\
1 &amp; \lambda &amp; 1 &amp; \lambda \\
0 &amp; 1 - \lambda &amp; \lambda - 1 &amp; \lambda^2 - \lambda
\end{pmatrix}.
\end{align*}</span> 所以原命题等价于 <span class="tex-math tex-display">-\lambda^2 - \lambda + 2 = 1 - \lambda = 0,</span> 等价于 <span class="tex-math">\lambda = 1</span>．</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>特征值的和就是 <span class="tex-math">B</span> 的迹，所以只需要计算 <span class="tex-math">\operatorname{tr}(B)</span> 即可． <span class="tex-math tex-display">\operatorname{tr}(B) = \operatorname{tr}(P^{-1}AP - PAP^{-1} + I) = \operatorname{tr}(P^{-1}AP) - \operatorname{tr}(PAP^{-1}) + \operatorname{tr}(I).</span> 注意到 <span class="tex-math">P^{-1}AP</span> 与 <span class="tex-math">PAP^{-1}</span> 相似，所以它们的迹相同．因此 <span class="tex-math tex-display">\operatorname{tr}(B) = \operatorname{tr}(I) = n.</span> 则本题答案为 <span class="tex-math">n</span>．</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>二次型对应的矩阵为 <span class="tex-math">\begin{pmatrix} 1 &amp; 2 &amp; 2 \\ 2 &amp; 1 &amp; 2 \\ 2 &amp; 2 &amp; 1 \end{pmatrix}</span>，它的特征值是 <span class="tex-math">5, -1, -1</span>（如果对全 <span class="tex-math">1</span> 矩阵的特征值熟悉的话应该可以直接写出来），所以二次型的正惯性指数为 <span class="tex-math">1</span>．</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>二次型对应的矩阵为 <span class="tex-math">A = \begin{pmatrix} 1 &amp; -t &amp; -1 \\ -t &amp; 4 &amp; 0 \\ -1 &amp; 0 &amp; 2 \end{pmatrix}</span>，二次型正定等价于 <span class="tex-math">A</span> 正定，等价于 <span class="tex-math">A</span> 的顺序主子式全正，即 <span class="tex-math tex-display">\begin{align*}
1 &amp;&gt; 0, \\
4 - t^2 &amp;&gt; 0, \\
4 - 2t^2 &amp;&gt; 0.
\end{align*}</span> 解得答案为 <span class="tex-math">-\sqrt{2} &lt; t &lt; \sqrt{2}</span>．</p>
</dd>
</dl>
</div>

## 二、判断题（每题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>正确的． 注意到 <span class="tex-math">A</span> 的行列式为特征值的乘积，所以 <span class="tex-math">A</span> 的行列式为 <span class="tex-math">0</span>，所以 <span class="tex-math">A</span> 可逆<span class="exam-errata">（勘误：应为“不可逆”）</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>错误的． 原命题等价于存在可逆矩阵 <span class="tex-math">P</span> 将 <span class="tex-math">A = \begin{pmatrix} 2 &amp; 1 \\ 0 &amp; 2 \end{pmatrix}</span> 相似到对角阵．而 <span class="tex-math">A</span> 的特征值为 <span class="tex-math">2, 2</span>，所以只能相似到 <span class="tex-math">2I</span>．但是与 <span class="tex-math">2I</span> 相似的只能是它本身，所以导出了矛盾．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>错误的． 考虑 <span class="tex-math">f(x) = x</span>，则 <span class="tex-math">\langle f(x), f(x) \rangle = 0</span>，则 <span class="tex-math">\langle\ ,\ \rangle</span> 不满足正定性．</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>正确的． 首先，因为 <span class="tex-math">A</span> 正定，所以顺序主子式全正，所以 <span class="tex-math">A_1</span> 正定．因为 <span class="tex-math">A</span> 是实对称阵，所以 <span class="tex-math">C = B^T</span>．对 <span class="tex-math">A</span> 做合同变换可得 <span class="tex-math tex-display">\begin{pmatrix} I &amp; 0 \\ -B^T &amp; I \end{pmatrix}
\begin{pmatrix} A_1 &amp; B \\ B^T &amp; A_2 \end{pmatrix}
\begin{pmatrix} I &amp; -B \\ 0 &amp; I \end{pmatrix}
= \begin{pmatrix} A_1 &amp; 0 \\ 0 &amp; A_2 - B^T B \end{pmatrix}.</span> <span class="exam-errata">（勘误：上式漏写 <span class="tex-math">A_1^{-1}</span>（右乘矩阵中 <span class="tex-math">-B</span> 应为 <span class="tex-math">-A_1^{-1}B</span>，右下块应为 <span class="tex-math">A_2-B^T A_1^{-1}B</span>，且需同时左乘其转置））</span> 合同变换保持正定性不变，再次考察顺序主子式可得 <span class="tex-math">A_2 - B^T B</span><span class="exam-errata">（勘误：应为 <span class="tex-math">A_2 - B^T A_1^{-1} B</span>）</span>正定．注意到正定矩阵加上半正定矩阵仍然是正定矩阵，所以 <span class="tex-math tex-display">A_2 = (A_2 - B^T B) + B^T B</span> <span class="exam-errata">（勘误：上式两处 <span class="tex-math">B^T B</span> 均应为 <span class="tex-math">B^T A_1^{-1} B</span>）</span> 仍为正定矩阵．从而 <span class="tex-math">A_1 + A_2</span> 正定．</p>
</dd>
</dl>
</div>

## 三、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>因为 <span class="tex-math">Ax = b</span> 是有解的非齐次线性方程组，所以 <span class="tex-math">A \neq 0</span>．又因为题中给出了 <span class="tex-math">Ax = b</span> 的三个线性无关解，所以 <span class="tex-math">Ax = 0</span> 的解空间至少是 <span class="tex-math">2</span> 维的．所以 <span class="tex-math">\operatorname{rank}(A) \leqslant 1</span>，则 <span class="tex-math">\operatorname{rank}(A) = 1</span>．设 <span class="tex-math">Ax = 0</span> 有两个线性无关的解为 <span class="tex-math">x_1, x_2</span>，则 <span class="tex-math">Ax = b</span> 的通解可以表示为 <span class="tex-math tex-display">x = \alpha_1 + t_1 x_1 + t_2 x_2.</span> 而 <span class="tex-math">\alpha_2 - \alpha_1 = \begin{pmatrix} 0 &amp; -1 &amp; 1 \end{pmatrix}</span> 与 <span class="tex-math">\alpha_3 - \alpha_1 = \begin{pmatrix} -1 &amp; 0 &amp; 1 \end{pmatrix}</span><span class="exam-errata">（勘误：两向量均漏写转置 <span class="tex-math">T</span>）</span> 线性无关，所以可以令 <span class="tex-math tex-display">\begin{align*}
x_1 &amp;= \alpha_2 - \alpha_1 = \begin{pmatrix} 0 &amp; -1 &amp; 1 \end{pmatrix}, \\
x_2 &amp;= \alpha_3 - \alpha_1 = \begin{pmatrix} -1 &amp; 0 &amp; 1 \end{pmatrix}.
\end{align*}</span> 则 <span class="tex-math">Ax = 0</span> 的通解为 <span class="tex-math tex-display">x = t_1 x_1 + t_2 x_2.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>同 (1)，通解为 <span class="tex-math tex-display">x = \alpha_1 + t_1 x_1 + t_2 x_2.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math tex-display">x_1 + x_2 + x_3 = 2.</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>先看 (II)，重新改写一下条件． <span class="tex-math tex-display">\begin{align*}
\sigma(\beta_1) &amp;= -5\beta_1 - 2\beta_2 - 2\beta_3, \\
\sigma(\beta_2) &amp;= -\beta_2, \\
\sigma(\beta_3) &amp;= -3\beta_1 - 5\beta_2 - 4\beta_3.
\end{align*}</span> 所以 <span class="tex-math">\sigma</span> 在 (II) 下的矩阵为 <span class="tex-math tex-display">T_2 = \begin{pmatrix}
-5 &amp; 0 &amp; -3 \\
-2 &amp; -1 &amp; -5 \\
-2 &amp; 0 &amp; -4
\end{pmatrix}.</span> 记 <span class="tex-math">B = \begin{pmatrix} \beta_1 &amp; \beta_2 &amp; \beta_3 \end{pmatrix}</span>，则 <span class="tex-math tex-display">\sigma\begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 \end{pmatrix}
= \sigma\begin{pmatrix} \beta_1 &amp; \beta_2 &amp; \beta_3 \end{pmatrix} B^{-1}
= \begin{pmatrix} \alpha_1 &amp; \alpha_2 &amp; \alpha_3 \end{pmatrix} B T_2 B^{-1}.</span> 所以 <span class="tex-math">\sigma</span> 在 (I) 下的矩阵为 <span class="tex-math tex-display">T_1 = \begin{pmatrix}
-4 &amp; 3 &amp; -3 \\
-2 &amp; 1 &amp; -2 \\
-4 &amp; 6 &amp; -7
\end{pmatrix}.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>由题目条件可知 <span class="tex-math">A = \begin{pmatrix} 1 &amp; a &amp; 1 \\ a &amp; 1 &amp; b \\ 1 &amp; b &amp; 1 \end{pmatrix}</span> 与 <span class="tex-math">B = \begin{pmatrix} 0 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 0 \\ 0 &amp; 0 &amp; 2 \end{pmatrix}</span> 相似．则 <span class="tex-math">0, 1, 2</span> 是 <span class="tex-math">A</span> 的特征值，依次计算 <span class="tex-math">\det(A),\ \det(A - I),\ \det(A - 2I)</span> 可以得到如下三个方程： <span class="tex-math tex-display">\begin{align*}
-(a - b)^2 &amp;= 0, \\
2ab &amp;= 0, \\
(a + b)^2 &amp;= 0.
\end{align*}</span> 对应可解得 <span class="tex-math">a = b = 0</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由 (1)，<span class="tex-math">A = \begin{pmatrix} 1 &amp; 0 &amp; 1 \\ 0 &amp; 1 &amp; 0 \\ 1 &amp; 0 &amp; 1 \end{pmatrix}</span>，特征值为 <span class="tex-math tex-display">\lambda_1 = 0,\quad \lambda_2 = 1,\quad \lambda_3 = 2.</span> 对应的特征向量为 <span class="tex-math tex-display">x_1 = \begin{pmatrix} -1 \\ 0 \\ 1 \end{pmatrix},\quad
x_2 = \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix},\quad
x_3 = \begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix}.</span> 标准正交化后得到 <span class="tex-math tex-display">e_1 = \begin{pmatrix} -\frac{\sqrt{2}}{2} \\ 0 \\ \frac{\sqrt{2}}{2} \end{pmatrix},\quad
e_2 = \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix},\quad
e_3 = \begin{pmatrix} \frac{\sqrt{2}}{2} \\ 0 \\ \frac{\sqrt{2}}{2} \end{pmatrix}.</span> 所以可以取 <span class="tex-math">P = \begin{pmatrix} e_1 &amp; e_2 &amp; e_2 \end{pmatrix}^T</span><span class="exam-errata">（勘误：应为 <span class="tex-math">P = \begin{pmatrix} e_1 &amp; e_2 &amp; e_3 \end{pmatrix}</span>，且原解答未写出正交变换 <span class="tex-math">x = Py</span>）</span>．</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">\lambda</span> 是 <span class="tex-math">A</span> 的特征值，<span class="tex-math">x</span> 是对应的特征向量，则有 <span class="tex-math tex-display">\begin{align*}
A^2 x &amp;= \lambda A x = \lambda^2 x, \\
A^2 x &amp;= 2A x = 2\lambda x.
\end{align*}</span> 结合上面两个等式就可以得到 <span class="tex-math">\lambda = 0</span> 或 <span class="tex-math">\lambda = 2</span>．再考察对应的线性方程组 <span class="tex-math tex-display">\begin{align*}
Ax &amp;= 0, \\
(A - 2I)x &amp;= 0.
\end{align*}</span> 记它们的解空间为 <span class="tex-math">V_1, V_2</span>，那么只需要证明 <span class="tex-math">\dim(V_1) + \dim(V_2) = n</span> 即可证明 <span class="tex-math">A</span> 可对角化．由齐次线性方程组解的结构可以知道 <span class="tex-math tex-display">\begin{align*}
\dim(V_1) &amp;= n - \operatorname{rank}(A), \\
\dim(V_2) &amp;= n - \operatorname{rank}(A - 2I).
\end{align*}</span> 所以只需要证明 <span class="tex-math">\operatorname{rank}(A) + \operatorname{rank}(A - 2I) = n</span>．一方面，由 Sylvester 秩不等式可以得到 <span class="tex-math tex-display">\operatorname{rank}(A) + \operatorname{rank}(A - 2I) \leqslant n - \operatorname{rank}\bigl(A(A - 2I)\bigr) = n.</span> <span class="exam-errata">（勘误：上式 <span class="tex-math">n</span> 后减号应为 <span class="tex-math">+</span>）</span> 另一方面， <span class="tex-math tex-display">\operatorname{rank}(A) + \operatorname{rank}(A - 2I) \geqslant \operatorname{rank}\bigl(A - (A - 2I)\bigr) = n.</span> 结合上面两个不等式就可以得到 <span class="tex-math">\operatorname{rank}(A) + \operatorname{rank}(A - 2I) = n</span>，命题得证．</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>假设向量组线性相关，则存在非零的实数<span class="exam-errata">（勘误：应为“不全为零的实数”）</span> <span class="tex-math">\lambda_1, \cdots, \lambda_s</span>，使得 <span class="tex-math tex-display">\lambda_1 \alpha_1 + \cdots + \lambda_s \alpha_s = 0.</span> 则有 <span class="tex-math tex-display">(\lambda_1 \alpha_1 + \cdots + \lambda_s \alpha_s)^T A (\lambda_1 \alpha_1 + \cdots + \lambda_s \alpha_s) = 0.</span> 但是把上面的等式左侧展开，利用 <span class="tex-math">\alpha_i^T A \alpha_j = 0,\ 1 \leqslant i &lt; j \leqslant s</span> 就可以得到 <span class="tex-math tex-display">\lambda_1^2 \alpha_1^T A \alpha_1 + \cdots + \lambda_s^2 \alpha_s^T A \alpha_s = 0.</span> 由于 <span class="tex-math">A &gt; 0</span>，所以 <span class="tex-math">\alpha_i^T A \alpha_i &gt; 0</span>．所以上面的等式左侧是一系列大于零的数的和<span class="exam-errata">（勘误：应为“非负且至少有一项大于零的数的和”）</span>，不可能等于 <span class="tex-math">0</span>，矛盾．则原向量组线性无关．</p>
</dd>
</dl>
</div>
