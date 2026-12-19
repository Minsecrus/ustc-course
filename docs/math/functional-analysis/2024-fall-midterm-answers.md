---
title: "2024 年秋季学期泛函分析期中试卷参考解答"
---

# 2024 年秋季学期泛函分析期中试卷参考解答

<div class="exam-links">

[试题](/math/functional-analysis/2024-fall-midterm) / **答案** / [试题+答案](/math/functional-analysis/2024-fall-midterm-with-answers) · [下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/functional-analysis/pdf/2024-fall-midterm-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/functional-analysis/latex/2024-fall-midterm/2024-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>CADDCB</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>任给 <span class="tex-math">f, g \in L^2[0, 1]</span>，<span class="tex-math">(1 + x)f(x)g(x)</span> 显然是可测的。由 Cauchy-Schwarz 不等式知，<span class="tex-math">\int_0^1 (1 + x)f(x)g(x)\,\mathrm{d}x \le 2\int_0^1 |f(x)||g(x)|\,\mathrm{d}x \le 2\|f\|_{L^2}\|g\|_{L^2} &lt; \infty</span>，因此 <span class="tex-math">(f, g)_w</span> 是可定义的。（正确 4 分，若错误，酌情给 0–2 分）对于任意的 <span class="tex-math">\lambda_1, \lambda_2 \in \mathbb{R}</span>，<span class="tex-math">f_1, f_2, g \in L^2[0, 1]</span>，由积分的线性性质知 <span class="tex-math">(\lambda_1 f_1 + \lambda_2 f_2, g)_w = \lambda_1(f_1, g)_w + \lambda_2(f_2, g)_w</span>（1 分），由对称性，内积关于第二个分量也是线性的（1 分，也可以不使用对称性，直接用双线性条件拿到这里的 1 分和前面的 1 分）。由乘法可交换性知，<span class="tex-math">(f, g)_w = (g, f)_w</span>（1 分）。因为 <span class="tex-math">1 + x \ge 0</span>，我们知道对于任意的 <span class="tex-math">f \in L^2[0, 1]</span>，<span class="tex-math">(f, f)_w = \int_0^1 (1 + x)f(x)^2 \ge 0</span>（1 分）。显然 <span class="tex-math">f = 0</span> 时取到等号，反之，若 <span class="tex-math">(f, f)_w = 0</span>，那么 <span class="tex-math">(1 + x)f(x)^2 = 0,\ \text{a.e.}</span>，因此 <span class="tex-math">f = 0,\ \text{a.e.}</span>。由于 <span class="tex-math">L^2</span> 商掉了 <span class="tex-math">\text{a.e.}</span> 相等这个等价关系，可以看作 <span class="tex-math">f = 0 \in L^2[0, 1]</span>。（2 分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>首先证明这样的 <span class="tex-math">\lambda_1, \lambda_2</span> 存在。（方法一）由于 <span class="tex-math">\{1, x\}</span> 是有限维空间，最佳逼近存在。（2 分）（方法二）利用 <span class="tex-math">f \to \sqrt{1+x}\,f</span> 和 <span class="tex-math">L^2[0, 1]</span> 的完备性知，<span class="tex-math">(L^2[0, 1], \|\cdot\|_w)</span> 也是完备内积空间，即 Hilbert 空间，因此最佳逼近存在。（2 分）</p>
<p>接下来求 <span class="tex-math">\lambda_1, \lambda_2</span>。（方法一）由正交投影定理，只需证明 <span class="tex-math">(f - \lambda_1 - \lambda_2 x, 1)_w = (f - \lambda_1 - \lambda_2 x, x)_w = 0</span>.（4 分）这等价于线性方程组 <span class="tex-math">\lambda_1 \int_0^1 (1 + x)\,\mathrm{d}x + \lambda_2 \int_0^1 (1 + x)x\,\mathrm{d}x = \int_0^1 (1 + x)x^{2024}\,\mathrm{d}x</span> 且 <span class="tex-math">\lambda_1 \int_0^1 (1 + x)x\,\mathrm{d}x + \lambda_2 \int_0^1 (1 + x)x^2\,\mathrm{d}x = \int_0^1 (1 + x)x^{2025}\,\mathrm{d}x</span>（2 分）。由此，我们得到线性方程组 <span class="tex-math tex-display">\begin{pmatrix}
\frac{3}{2} &amp; \frac{5}{6} \\[4pt]
\frac{5}{6} &amp; \frac{7}{12}
\end{pmatrix}
\begin{pmatrix}
\lambda_1 \\[4pt]
\lambda_2
\end{pmatrix}
=
\begin{pmatrix}
\frac{1}{2015} + \frac{1}{2016} \\[4pt]
\frac{1}{2016} + \frac{1}{2017}
\end{pmatrix}</span> <span class="exam-errata">（勘误：右端原文作 <span class="tex-math">\frac{1}{2015}+\frac{1}{2016}</span> 与 <span class="tex-math">\frac{1}{2016}+\frac{1}{2017}</span>，应为 <span class="tex-math">\frac{1}{2025}+\frac{1}{2026}</span> 与 <span class="tex-math">\frac{1}{2026}+\frac{1}{2027}</span>）</span>（1 分），可以解出 <span class="tex-math tex-display">\begin{pmatrix}
\lambda_1 \\[4pt]
\lambda_2
\end{pmatrix}
= \frac{72}{13}
\begin{pmatrix}
\frac{7}{12} &amp; -\frac{5}{6} \\[4pt]
-\frac{5}{6} &amp; \frac{3}{2}
\end{pmatrix}
\begin{pmatrix}
\frac{1}{2015} + \frac{1}{2016} \\[4pt]
\frac{1}{2016} + \frac{1}{2017}
\end{pmatrix}
= \frac{72}{13}
\begin{pmatrix}
\frac{7}{12}\!\left(\frac{1}{2015} + \frac{1}{2016}\right) - \frac{5}{6}\!\left(\frac{1}{2016} + \frac{1}{2017}\right) \\[4pt]
-\frac{5}{6}\!\left(\frac{1}{2015} + \frac{1}{2016}\right) + \frac{3}{2}\!\left(\frac{1}{2016} + \frac{1}{2017}\right)
\end{pmatrix}.</span> （1 分）</p>
<p>（方法二）用 Gram-Schmidt 正交化得到 <span class="tex-math">\operatorname{span}\{1, x\}</span> 的标准正交基 <span class="tex-math">\sqrt{\frac{2}{3}}</span> 和 <span class="tex-math">\sqrt{\frac{4}{39}}(9x - 5)</span>（4 分），由书上定理得到最佳逼近 <span class="tex-math">x^{2024} - \sqrt{\frac{2}{3}}\int_0^1 \sqrt{\frac{2}{3}}(1 + x)x^{2024}\,\mathrm{d}x - \sqrt{\frac{4}{39}}(9x - 5)\int_0^1 \sqrt{\frac{4}{39}}(9x - 5)(1 + x)x^{2024}\,\mathrm{d}x</span><span class="exam-errata">（勘误：最佳逼近应为正交投影，不含前置的 <span class="tex-math">x^{2024}-</span> 且两项系数应取正号）</span>（2 分），经化简，可以解出和方法一相同的 <span class="tex-math">\lambda_1, \lambda_2</span>.（2 分）（方法三）用 Lagrange 乘数法，将问题转换成 Lagrange 乘数法问题 2 分，具体写出 <span class="tex-math">\lambda_1, \lambda_2</span> 满足的方程 4 分，微积分 1 分，线性代数 1 分。答案应和方法一相同。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>需要证明 <span class="tex-math">X</span> 是列紧的（2 分），这等价于它是完全有界的（1 分），换句话说，任给 <span class="tex-math">\epsilon &gt; 0</span>，存在有穷 <span class="tex-math">\epsilon</span> 网 <span class="tex-math">x_1, \ldots, x_N</span> 使得 <span class="tex-math">X = \bigcup_{i=1}^N B(x, \epsilon)</span><span class="exam-errata">（勘误：原文作 <span class="tex-math">B(x,\epsilon)</span>，应为 <span class="tex-math">B(x_i,\epsilon)</span>）</span>。（3 分）现在假设不完全有界，那么我们可以取 <span class="tex-math">\epsilon &gt; 0</span>，使得有穷 <span class="tex-math">\epsilon</span> 网不存在，因此任取 <span class="tex-math">x_1 \in X</span>，存在 <span class="tex-math">x_2 \in X \setminus B(x_1, \epsilon)</span>，<span class="tex-math">\ldots</span>，存在 <span class="tex-math">x_{n+1} \in X \setminus \bigcup_{i=1}^n B(x_i, \epsilon)</span>，<span class="tex-math">\ldots</span>。这个过程可以无限进行下去，但这些 <span class="tex-math">x_i</span> 相互之间的距离大于等于 <span class="tex-math">\epsilon</span>，和题干中条件矛盾。（4 分）（注：若未引用书上定理，但证明正确的，得 10 分，证明错误的，酌情给 0–2 分。）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>任给 <span class="tex-math">\epsilon &gt; 0</span>，取 <span class="tex-math">\delta = \epsilon/L</span>，那么当 <span class="tex-math">d(x, y) &lt; \delta</span> 时，<span class="tex-math">|f(x) - f(y)| &lt; \epsilon</span><span class="exam-errata">（勘误：原文作 <span class="tex-math">f</span>，应为 <span class="tex-math">f_i</span>）</span>。（2 分）因此，<span class="tex-math">f_i</span> 等度连续（3 分），又知它们一致有界（1 分）。由 Arzela-Ascoli 知，因为 <span class="tex-math">X</span> 列紧，<span class="tex-math">f_i</span> 在 <span class="tex-math">C(X)</span> 中列紧（3 分，若将 <span class="tex-math">X</span> 列紧写成完备，扣除这 3 分），因此它有收敛子列。而 <span class="tex-math">C(X)</span> 中收敛可以翻译成一致收敛。（1 分）</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">d(f, g) = e^{-v(f - g)} \ge 0</span>.（1 分）<span class="tex-math">d(f, g) = e^{-v(f - g)} = 0</span> 等价于 <span class="tex-math">v(f - g) = +\infty</span>，等价于 <span class="tex-math">f - g = 0</span>，等价于 <span class="tex-math">f = g</span>.（1 分，只写一边不得分）<span class="tex-math">d(f, g) = e^{-v(f - g)} = e^{-v(g - f)} = d(g, f)</span>.（1 分，只写 <span class="tex-math">d(f, g) = d(g, f)</span>，没写 <span class="tex-math">e^{-v(f - g)} = e^{-v(g - f)}</span> 不得分）<span class="tex-math">d(f, g) = e^{-v(f - g)} = e^{-v(f - h + h - g)}</span>。由题干中公式 <span class="tex-math">v(f - h + h - g) \ge \min\{v(f - h), v(h - g)\}</span>，知道 <span class="tex-math">e^{-v(f - h + h - g)} \le \max\{e^{-v(f - h)}, e^{-h - g}\} \le e^{-v(f - h)} + e^{(h - g)}</span><span class="exam-errata">（勘误：原文两处漏写 <span class="tex-math">-v</span>，应为 <span class="tex-math">e^{-v(h-g)}</span>）</span>，从而 <span class="tex-math">d(f, g) \le d(f, h) + d(h, g)</span>.（2 分，只写结论 <span class="tex-math">d(f, g) \le d(f, h) + d(h, g)</span> 不得分，过程不完整得 1 分，不使用题干中公式，但自行推导成功类似的公式不扣分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>取 <span class="tex-math">\{f_n\}</span> 为 <span class="tex-math">\mathbb{R}[[t]]</span> 中的 Cauchy 列。这意味着任给 <span class="tex-math">\epsilon &gt; 0</span>，存在 <span class="tex-math">N(\epsilon) \in \mathbb{N}</span>，使得任给 <span class="tex-math">n, m \ge N(\epsilon)</span>，我们有 <span class="tex-math">d(f_n, f_m) \le \epsilon</span>.（1 分）这意味着 <span class="tex-math">e^{-v(f_n - f_m)} \le \epsilon</span>，等价于 <span class="tex-math">v(f_n - f_m) \ge \lceil \ln(\frac{1}{\epsilon}) \rceil</span>，这意味着 <span class="tex-math">f_m</span> 和 <span class="tex-math">f_n</span> 的前 <span class="tex-math">\lceil \ln(\frac{1}{\epsilon}) \rceil - 1</span> 项相同（2 分）现在对于任意的 <span class="tex-math">k</span>，定义 <span class="tex-math">\epsilon = e^{-(k + 1)}</span>，那么任给 <span class="tex-math">n, m \ge N(e^{-(k + 1)})</span>，<span class="tex-math">f_m</span> 和 <span class="tex-math">f_n</span> 的前 <span class="tex-math">k</span> 项相同，把其中的第 <span class="tex-math">k</span> 项记作 <span class="tex-math">a_k</span>。由此可以定义 <span class="tex-math">f(t) = \sum_{i=0}^\infty a_i t^i</span>。（1 分）于是，当 <span class="tex-math">m \ge \max\{N(e^{-(k + 1)}), N(e^{-k}), \ldots\}</span> 时，<span class="tex-math">v(f, f_m) \ge k + 1</span><span class="exam-errata">（勘误：原文作 <span class="tex-math">v(f, f_m)</span>，应为 <span class="tex-math">v(f - f_m)</span>）</span>，由 <span class="tex-math">k</span> 的任意性知 <span class="tex-math">\lim_{n\to\infty} d(f, f_n) = 0</span>。（1 分）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>把 <span class="tex-math">\mathbb{R}[t]</span> 自然嵌入 <span class="tex-math">\mathbb{R}[[t]]</span>，显然它是等价嵌入<span class="exam-errata">（勘误：原文作“等价嵌入”，应为“等距嵌入”）</span>。由书上定理知，只需证明这个嵌入映射的像是稠密的。（2 分）任给 <span class="tex-math">f \in \mathbb{R}[[t]]</span>，假设 <span class="tex-math">f(t) = \sum_{i=0}^\infty a_i t^i</span>。任给 <span class="tex-math">n \in \mathbb{N}</span>，定义 <span class="tex-math">f_n = \sum_{i=0}^n a_i t^i</span>。（1 分）那么 <span class="tex-math">v(f_n - f) \ge n + 1</span>，从而 <span class="tex-math">d(f_n, f) \le e^{-(n + 1)}</span>，即 <span class="tex-math">\lim_{n\to\infty} d(f_n, f) = 0</span>。由定义知，这意味着嵌入映射的像是稠密的。（2 分）</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
F(t, x(t)) - F(t, y(t))
&amp;= \sum_{i=1}^m \sum_{j=1}^n a_{ij} t^i \bigl(x(t)^j - y(t)^j\bigr) \\
&amp;= \sum_{i=1}^m \sum_{j=1}^n a_{ij} t^i (x(t) - y(t))\!\left(\sum_{k=0}^{j-1} x(t)^k y(t)^{j-1-k}\right) \\
&amp;= (x(t) - y(t))\!\left(\sum_{i=1}^m \sum_{j=1}^n \sum_{k=0}^{j-1} a_{ij} t^i x(t)^k y(t)^{j-1-k}\right).
\end{align*}</span> （2 分）因此存在 <span class="tex-math">z(t) \in \mathbb{R}[[t]]</span> 使得 <span class="tex-math">F(t, x(t)) - F(t, y(t)) = (x(t) - y(t))z(t)</span>。这意味着 <span class="tex-math tex-display">\begin{align*}
d(F(t, x(t)), F(t, y(t)))
&amp;= e^{-v(F(t, x(t)) - F(t, y(t)))}
 = e^{-v((x(t) - y(t))z(t))} \\
&amp;= e^{-v(x(t) - y(t))} e^{-v(z(t))}
 = d(x(t), y(t)) e^{-v(z(t))},
\end{align*}</span> 由于 <span class="tex-math">e^{-v(z(t))} \le 1</span>，我们知道 <span class="tex-math">d(F(t, x(t)), F(t, y(t))) \le d(x(t), y(t))</span>.（3 分）</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>定义 <span class="tex-math">\lambda : \mathbb{R}[[t]] \to \mathbb{R}[[t]]</span> 为 <span class="tex-math">\lambda(x(t)) = \int_0^t F(s, x(s))\,\mathrm{d}s</span>，其中积分的定义为 <span class="tex-math">\int_0^t \left(\sum_{i=0}^\infty a_i s^i\right)\mathrm{d}s = \sum_{i=0}^\infty a_i \frac{t^{i+1}}{i+1}</span>.（3 分）那么我们有 <span class="tex-math">d(\lambda(x(t)), \lambda(y(t))) = e^{-1} d(F(t, x(t)), F(t, y(t))) \le e^{-1} d(x(t), y(t))</span>.（4 分）从而 <span class="tex-math">\lambda</span> 为压缩映射。由 <span class="tex-math">\mathbb{R}[[t]]</span> 的完备性和压缩映射定理，<span class="tex-math">\lambda</span> 有唯一的不动点，这意味着 <span class="tex-math">\frac{\mathrm{d}}{\mathrm{d}t}x(t) = F(t, x(t)),\ x(0) = 0</span> 存在唯一形式幂级数解。（3 分，未指出完备性扣 1 分）</p>
</dd>
</dl>
</dd>
</dl>
</div>
