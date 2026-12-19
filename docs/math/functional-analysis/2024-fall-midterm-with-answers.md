---
title: "2024 年秋季学期泛函分析期中试卷及参考解答"
---

# 2024 年秋季学期泛函分析期中试卷及参考解答

<div class="exam-links">

[试题](/math/functional-analysis/2024-fall-midterm) / [答案](/math/functional-analysis/2024-fall-midterm-answers) / **试题+答案** · [下载 PDF（138 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/functional-analysis/pdf/2024-fall-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/functional-analysis/latex/2024-fall-midterm/2024-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（每题 5 分）请从 4 个选项中选出唯一正确的选项。如果正确选项个数不是 1，请填写 <span class="tex-math">E</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">X, Y</span> 为度量空间，<span class="tex-math">f : X \to Y</span> 为连续映射。那么下列命题一定成立的是</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p>任给 <span class="tex-math">\epsilon &gt; 0</span>，存在 <span class="tex-math">\delta &gt; 0</span>，使得对于任意的 <span class="tex-math">x_0</span>，只要 <span class="tex-math">d(x, x_0) &lt; \delta</span>，就有 <span class="tex-math">d(f(x), f(x_0)) &lt; \epsilon</span>；</p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p>任给 <span class="tex-math">\epsilon &gt; 0</span>，存在 <span class="tex-math">\delta &gt; 0</span>，使得对于任意的 <span class="tex-math">x_0</span>，只要 <span class="tex-math">d(f(x), f(x_0)) &lt; \delta</span>，就有 <span class="tex-math">d(x, x_0) &lt; \epsilon</span>；</p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p>任给 <span class="tex-math">\epsilon &gt; 0</span>，对于任意的 <span class="tex-math">x_0</span>，存在 <span class="tex-math">\delta &gt; 0</span>，使得只要 <span class="tex-math">d(x, x_0) &lt; \delta</span>，就有 <span class="tex-math">d(f(x), f(x_0)) &lt; \epsilon</span>；</p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p>任给 <span class="tex-math">\epsilon &gt; 0</span>，对于任意的 <span class="tex-math">x_0</span>，存在 <span class="tex-math">\delta &gt; 0</span>，使得只要 <span class="tex-math">d(f(x), f(x_0)) &lt; \delta</span>，就有 <span class="tex-math">d(x, x_0) &lt; \epsilon</span>.</p>
</dd>
</dl>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>以下正确的是</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p>Banach 空间上的自列紧集都是有界闭集；</p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p>Banach 空间上的列紧集都是有界闭集；</p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p>Banach 空间上的有界闭集都是列紧集；</p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p>Banach 空间上的有界闭集都是自列紧集；</p>
</dd>
</dl>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>下列 <span class="tex-math">\mathbb{R}^n</span> 中的范数，哪个最强</p>
<p>(A) <span class="tex-math">\|x\|_{l^1} = \sum_{i=1}^n |x_i|</span>；(B) <span class="tex-math">\|x\|_{l^2} = \left(\sum_{i=1}^n |x_i|^2\right)^{1/2}</span>；(C) <span class="tex-math">\|x\|_{l^\infty} = \max_{i=1}^n |x_i|</span>；(D) 它们一样强。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>假设 <span class="tex-math">C</span> 是 Banach 空间 <span class="tex-math">X</span> 中包含 <span class="tex-math">0</span> 的闭凸集，<span class="tex-math">P : X \to [0, \infty]</span> 为相应的 Minkowski 泛函。以下错误的是</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p><span class="tex-math">P</span> 总是下半连续的；</p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p><span class="tex-math">C = \{x \in X \mid P(x) \le 1\}</span>；</p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p>如果 <span class="tex-math">C</span> 是有界的，那么 <span class="tex-math">P(x) = 0</span> 当且仅当 <span class="tex-math">x = 0</span>；</p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p>如果 <span class="tex-math">C</span> 是吸收的，那么 <span class="tex-math">P(x)</span> 是一致连续的。</p>
</dd>
</dl>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>以下说法错误的是</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p>设 <span class="tex-math">C</span> 是 Banach 空间 <span class="tex-math">X</span> 中的自列紧凸子集，<span class="tex-math">T : C \to C</span> 连续，那么 <span class="tex-math">T</span> 在 <span class="tex-math">C</span> 上必有不动点。</p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p>设 <span class="tex-math">C</span> 是 Banach 空间 <span class="tex-math">X</span> 中的有界闭凸子集，<span class="tex-math">T : C \to C</span> 连续且 <span class="tex-math">T(C)</span> 被一个有限维子空间包含，那么 <span class="tex-math">T</span> 在 <span class="tex-math">C</span> 上必有不动点。</p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p>设 <span class="tex-math">C</span> 是 Banach 空间 <span class="tex-math">X</span> 中的闭凸子集，<span class="tex-math">T : C \to C</span> 连续且 <span class="tex-math">T(C)</span> 列紧，那么 <span class="tex-math">T</span> 在 <span class="tex-math">C</span> 上必有唯一的不动点。</p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p>设 <span class="tex-math">C</span> 是 Banach 空间 <span class="tex-math">X</span> 中的闭子集，<span class="tex-math">T : C \to C</span> 为压缩映射，那么 <span class="tex-math">T</span> 在 <span class="tex-math">C</span> 上必有唯一的不动点。</p>
</dd>
</dl>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>以下哪个空间是内积空间</p>
<p>(A) <span class="tex-math">L^1[0, 1]</span>；(B) <span class="tex-math">L^2[0, 1]</span>；(C) <span class="tex-math">L^\infty[0, 1]</span>；(D) 它们都是。</p>
</dd>
</dl>
<p><strong>【解答】</strong> CADDCB</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>拿破轮曾经说过：“不想拿诺贝尔物理学奖的学生不是机器学习方向的好学生”（不信的话，请去西虹市汽车修理厂寻找一位拿着破车轮的师傅求证）。机器学习需要使用权重函数来训练机器，调节参数以适应用户需求。现在我们假设在实值 <span class="tex-math">L^2[0, 1]</span> 上，使用权重函数 <span class="tex-math">w(x) = 1 + x</span> 来定义内积： <span class="tex-math tex-display">(f, g)_w = \int_0^1 (1 + x) f(x) g(x)\,\mathrm{d}x.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（10 分）证明它在 <span class="tex-math">L^2[0, 1]</span> 上可以定义，并且是内积。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（10 分）假设我们使用 <span class="tex-math">1</span> 和 <span class="tex-math">x</span> 作为我们的数据模型，现在用户输入了函数 <span class="tex-math">f(x) = x^{2024}</span>，请问如何找到实值参数 <span class="tex-math">\lambda_1, \lambda_2</span> 使得 <span class="tex-math tex-display">\|f(x) - \lambda_1 \cdot 1 - \lambda_2 \cdot x\|_w</span> 达到最小值？</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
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
<p>（温馨提示：出题老师很坏，他故意使用了大量本课程外的内容来干扰大家的注意力，请大家心中默念“猿神启动”的口号，用孙悟空的火眼金睛识别出其中和本课程相关的少数内容来答题）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（10 分）假设 <span class="tex-math">(M_i, g_i)</span> 是一簇相同维数的 Ricci 曲率有下界 <span class="tex-math">-A</span>，直径有上界的流形。它们 Gromov-Hausdorff 收敛到完备度量空间 <span class="tex-math">X</span>，这个度量空间 <span class="tex-math">X</span> 的直径 <span class="tex-math">D = \operatorname{diam}(X) = \sup_{x, y \in X} d(x, y)</span> 也是有限的。假设 <span class="tex-math">g_i</span> 是非塌缩的，它们对应的体积收敛到 <span class="tex-math">X</span> 上的测度 <span class="tex-math">\mu</span>。由 Bishop-Gromov 体积比较定理知，对于任意的点列 <span class="tex-math">x_i \in X,\ i = 1, 2, 3, \ldots, n</span>，对于任意的 <span class="tex-math">r &gt; 0</span>，只要 <span class="tex-math">x_i</span> 相互之间的距离大于等于 <span class="tex-math">r</span>，那么 <span class="tex-math tex-display">\sum_i \frac{\mathit{Vol}_{-A}(B(0, r/2))}{\mathit{Vol}_{-A}(B(0, D))}\mu(X) \le \sum_i \mu(B(x_i, r/2)) \le \mu(X),</span> 从而 <span class="tex-math">n</span> 有不依赖于 <span class="tex-math">x_i</span> 选取的上界 <span class="tex-math">\frac{\mathit{Vol}_{-A}(B(0, D))}{\mathit{Vol}_{-A}(B(0, r/2))}</span>。请利用这些信息证明任意 <span class="tex-math">X</span> 中的点列有收敛子列。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（10 分）进一步假设我们有一簇 <span class="tex-math">(M_i, g_i)</span> 上的一致有界调和函数。由 Cheng-Yau 的梯度估计知道，它们一致 Lipschitz。从而我们得到 <span class="tex-math">X</span> 上的一簇实值函数 <span class="tex-math">f_i,\ i = 1, 2, \ldots</span>，它们一致有界，且一致 Lipschitz，换句话说，存在 <span class="tex-math">L</span> 使得对于任意的 <span class="tex-math">i</span>，任意的 <span class="tex-math">x, y \in X</span>，我们有 <span class="tex-math">|f_i(x) - f_i(y)| \le L d(x, y)</span>。请利用这些信息证明 <span class="tex-math">f_i</span> 有一致收敛的子列。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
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
<p>定义 <span class="tex-math">\mathbb{R}[[t]] = \left\{\sum_{i=0}^\infty a_i t^i,\ a_i \in \mathbb{R}\right\}</span> 为形式幂级数环。它的加法和数乘为 <span class="tex-math tex-display">c\sum_{i=0}^\infty a_i t^i + d\sum_{i=0}^\infty b_i t^i = \sum_{i=0}^\infty (ca_i + db_i)t^i,</span> 乘法为 <span class="tex-math tex-display">\left(\sum_{i=0}^\infty a_i t^i\right)\left(\sum_{i=0}^\infty b_i t^i\right) = \sum_{i=0}^\infty \left(\sum_{j=0}^i a_j b_{i-j}\right)t^i.</span> 容易验证（可以不加证明直接用），<span class="tex-math">fg = gf</span>，<span class="tex-math">(fg)h = f(gh)</span>，<span class="tex-math">f(g + h) = fg + fh</span> 等常见的性质都成立。现在我们定义 <span class="tex-math">\mathbb{R}[[t]]</span> 上的函数 <span class="tex-math">v(0) = +\infty</span>，<span class="tex-math">v\!\left(\sum_{i=0}^\infty a_i t^i\right) = \min\{i : a_i \ne 0\}</span>。容易验证（可以不加证明直接用），对于任何 <span class="tex-math">f, g \in \mathbb{R}[[t]]</span>，<span class="tex-math">v(f + g) \ge \min\{v(f), v(g)\}</span>，<span class="tex-math">v(fg) = v(f) + v(g)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（5 分）在 <span class="tex-math">\mathbb{R}[[t]]</span> 上，定义度量为 <span class="tex-math">d(f, g) = e^{-v(f - g)}</span>，证明它是度量。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（5 分）证明 <span class="tex-math">\mathbb{R}[[t]]</span> 在该度量下完备。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（5 分）定义多项式环 <span class="tex-math">\mathbb{R}[t] = \left\{\sum_{i=0}^n a_i t^i,\ a_i \in \mathbb{R}\right\}</span>。证明形式幂级数环 <span class="tex-math">(\mathbb{R}[[t]], d)</span> 是多项式环 <span class="tex-math">(\mathbb{R}[t], d|_{\mathbb{R}[t]})</span> 作为度量空间的完备化，其中我们使用了 <span class="tex-math">d</span> 的限制。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>（5 分）给定 <span class="tex-math">a_{ij} \in \mathbb{R},\ i = 1, 2, \ldots, m,\ j = 1, 2, \ldots, n</span>，定义 <span class="tex-math">F(t, x(t)) = \sum_{i,j} a_{ij} t^i x(t)^j</span>，其中 <span class="tex-math">x(t)</span> 为形式幂级数。利用 <span class="tex-math">a^n - b^n = (a - b)(a^{n-1} + \cdots + b^{n-1})</span> 来证明 <span class="tex-math tex-display">d(F(t, x(t)), F(t, y(t))) \le d(x(t), y(t)).</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>（10 分）定义形式幂级数的导数 <span class="tex-math tex-display">\frac{\mathrm{d}}{\mathrm{d}t}\sum_{i=0}^\infty a_i t^i = \sum_{i=1}^\infty i a_i t^{i-1},</span> 仿照书上相关章节，利用压缩映射定理证明常微分方程 <span class="tex-math tex-display">\frac{\mathrm{d}}{\mathrm{d}t}x(t) = F(t, x(t)),\ x(0) = 0</span> 存在唯一形式幂级数解，其中若 <span class="tex-math">x(t) = \sum_{i=0}^\infty a_i t^i</span>，那么我们定义 <span class="tex-math">x(0) = a_0</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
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
