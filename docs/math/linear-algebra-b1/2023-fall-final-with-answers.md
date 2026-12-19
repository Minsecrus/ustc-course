---
title: "2023 年秋季学期线性代数 B1 期末试卷及参考解答"
---

# 2023 年秋季学期线性代数 B1 期末试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2023-fall-final) / [答案](/math/linear-algebra-b1/2023-fall-final-answers) / **试题+答案** · [下载 PDF（109 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2023-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2023-fall-final/2023-fall-final.tex)

</div>

## 一、填空题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">1 + x + x^2 + x^3</span> 在 <span class="tex-math">\{1, (x - 1), (x - 1)^2, (x - 1)^3\}</span> 下的坐标为：<span class="blank"></span></p>
<p><strong>【解答】</strong> 记 <span class="tex-math">t = x - 1</span>，则原多项式等于 <span class="tex-math tex-display">1 + t + 1 + (t + 1)^2 + (t + 1)^3 = t^3 + 4t^2 + 6t + 4,</span> 所以原多项式的坐标为 <span class="tex-math">\begin{pmatrix} 4 \\ 6 \\ 4 \\ 1 \end{pmatrix}</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">A</span> 的特征多项式 <span class="tex-math">(\lambda - 2)(\lambda^2 + 9)</span>，则 <span class="tex-math">\det(I - A)</span> 的值是 <span class="blank"></span></p>
<p><strong>【解答】</strong> 由题，<span class="tex-math">A</span> 的特征值为 <span class="tex-math">2, 3i, -3i</span>，则 <span class="tex-math">A - I</span> 的特征值为 <span class="tex-math">1, 3i - 1, -3i - 1</span>，所以可以得到 <span class="tex-math tex-display">\det(I - A) = (-1)^3 \det(A - I) = -(3i - 1)(-3i - 1) = -10.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\begin{pmatrix} -1 &amp; 1 \\ -4 &amp; 3 \end{pmatrix}^{2024} = \underline{\hspace{3cm}}</span></p>
<p><strong>【解答】</strong> 这题不能相似对角化，所以这里采用归纳法证明 <span class="tex-math tex-display">\begin{pmatrix} -1 &amp; 1 \\ -4 &amp; 3 \end{pmatrix}^n = \begin{pmatrix} -2n + 1 &amp; n \\ -4n &amp; 2n + 1 \end{pmatrix}</span> （原解答未代入 <span class="tex-math">n = 2024</span>）</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>二次型 <span class="tex-math">x_1^2 + 2x_2^2 + 2x_3^2 - t x_1 x_2 + 2x_1 x_3 + 2x_2 x_3</span> 正定，<span class="tex-math">t</span> 的取值范围为 <span class="blank"></span></p>
<p><strong>【解答】</strong> 二次型对应的矩阵为 <span class="tex-math">\begin{pmatrix} 1 &amp; -\frac{t}{2} &amp; 1 \\ -\frac{t}{2} &amp; 2 &amp; 1 \\ 1 &amp; 1 &amp; 3 \end{pmatrix}</span><span class="exam-errata">（勘误：<span class="tex-math">(3,3)</span> 元应为 <span class="tex-math">2</span>）</span>．原二次型正定等价于这个矩阵的顺序主子式大于 <span class="tex-math">0</span>，即 <span class="tex-math tex-display">\begin{align*}
2 - \frac{t^2}{4} &amp;&gt; 0, \\
1 - t - \frac{t^2}{2} &amp;&gt; 0.
\end{align*}</span> 于是可以得到 <span class="tex-math">t</span> 的取值范围为 <span class="tex-math">-\sqrt{3} - 1 &lt; t &lt; -1 + \sqrt{3}</span>．</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">V \to V</span> 的线性变换在一组基 <span class="tex-math">\{\alpha_1, \alpha_2, \alpha_3\}</span> 下矩阵为 <span class="tex-math">\begin{pmatrix} 1 &amp; -1 &amp; 2 \\ 3 &amp; 0 &amp; -2 \\ 1 &amp; 1 &amp; 4 \end{pmatrix}</span>，则在 <span class="tex-math">\{\alpha_2, \alpha_3, \alpha_1\}</span> 下矩阵为 <span class="blank"></span></p>
<p><strong>【解答】</strong> 只需要将原矩阵的 <span class="tex-math">1, 2</span> 行、<span class="tex-math">1, 2</span> 列互换，再把 <span class="tex-math">2, 3</span> 行、<span class="tex-math">2, 3</span> 列互换即可，得到 <span class="tex-math tex-display">\begin{pmatrix} 0 &amp; -2 &amp; 3 \\ 1 &amp; 4 &amp; 1 \\ -1 &amp; 2 &amp; 1 \end{pmatrix}.</span></p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math">(x, y) \to (x + y, y)</span> 把单位圆变成椭圆，椭圆的长半轴是 <span class="blank"></span></p>
<p><strong>【解答】</strong> 线性变换将圆上一点 <span class="tex-math">\begin{pmatrix} \cos\theta \\ \sin\theta \end{pmatrix}</span> 变成 <span class="tex-math">\begin{pmatrix} \cos\theta + \sin\theta \\ \sin\theta \end{pmatrix}</span>，长半轴的长度就是像点到原点的最远距离，所以考虑像点到原点的距离平方 <span class="tex-math tex-display">(\cos\theta + \sin\theta)^2 + \sin^2\theta = 1 + \sin^2\theta + 2\sin\theta\cos\theta = 1 + \sin 2\theta + \frac{1 - \cos 2\theta}{2}.</span> 注意到 <span class="tex-math">\sin 2\theta - \frac{1}{2}\cos 2\theta</span> 的最大值为 <span class="tex-math">\sqrt{1 + \left(\frac{1}{2}\right)^2} = \frac{\sqrt{5}}{2}</span>．所以像点到原点的距离最大值为 <span class="tex-math tex-display">\sqrt{\frac{3 + \sqrt{5}}{2}} = \frac{1 + \sqrt{5}}{2}.</span> 所以长半轴的长度为 <span class="tex-math">\frac{1 + \sqrt{5}}{2}</span>．</p>
<p><strong>Rmk.</strong> 本题一个常见的错误是求出线性变换对应的矩阵，然后求出矩阵的特征值，将绝对值最大的那个特征值作为长半轴的长度．这个方法错误的原因在于这里的线性变换是无法对角化的．</p>
</dd>
</dl>
</div>

## 二、判断题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">A</span> 是 <span class="tex-math">n</span> 阶上三角正交方阵，则 <span class="tex-math">A</span> 是对角阵．</p>
<p><strong>【解答】</strong> 正确．</p>
<p>因为 <span class="tex-math">A</span> 是上三角实方阵，所以 <span class="tex-math">A</span> 的对角元就是它的特征值，从而 <span class="tex-math">A</span> 的特征值全为实数，又因为 <span class="tex-math">A</span> 是正交阵，所以 <span class="tex-math">A</span> 的特征值的模长是 <span class="tex-math">\pm 1</span><span class="exam-errata">（勘误：模长应为 <span class="tex-math">1</span>，而非 <span class="tex-math">\pm 1</span>）</span>，所以 <span class="tex-math">A</span> 的对角元为 <span class="tex-math">\pm 1</span>．考察 <span class="tex-math">AA^T = I_n</span> 的对角元得到 <span class="tex-math">A</span> 的非对角元全为 <span class="tex-math">0</span>．所以 <span class="tex-math">A</span> 为对角阵．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">A</span> 是满足 <span class="tex-math">AA^T = 0</span> 的复矩阵，则 <span class="tex-math">A = 0</span>．</p>
<p><strong>【解答】</strong> 错误．</p>
<p>考察矩阵 <span class="tex-math">\begin{pmatrix} 1 &amp; i \\ i &amp; -1 \end{pmatrix}</span> 即可．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">A</span> 正定，<span class="tex-math">B</span> 对称，则存在正实数 <span class="tex-math">c</span> 使得 <span class="tex-math">cA + B</span> 正定．</p>
<p><strong>【解答】</strong> 正确．</p>
<p><span class="tex-math">A</span> 是正定阵，所以可以将 <span class="tex-math">A</span> 相合到单位阵，即存在 <span class="tex-math">P</span> 可逆，使得 <span class="tex-math">PAP^T = I_n</span>，那么考虑 <span class="tex-math">P(cA + B)P^T = cI_n + PBP^T</span>，它的正定性与 <span class="tex-math">cA + B</span> 的正定性相同．注意到这是个实对称方阵，所以 <span class="tex-math">cI_n + PBP^T</span> 正定等价于它的特征值全部大于 <span class="tex-math">0</span>．记 <span class="tex-math">\lambda_0</span> 是 <span class="tex-math">PBP^T</span> 的绝对值最大的特征值，取 <span class="tex-math">c = |\lambda_0| + 1</span> 即可得到 <span class="tex-math">cI_n + PBP^T</span> 的特征值全部大于 <span class="tex-math">0</span>．从而 <span class="tex-math">cA + B</span> 正定．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>线性空间的子空间 <span class="tex-math">X, Y</span> 满足 <span class="tex-math">X \cup Y</span> 是子空间，则 <span class="tex-math">X \subset Y</span> 或 <span class="tex-math">Y \subset X</span>．</p>
<p><strong>【解答】</strong> 正确．</p>
<p>不妨设 <span class="tex-math">\exists\, x \in X,\ x \notin Y</span>，<span class="tex-math">y \in Y,\ y \notin X</span>，则考虑 <span class="tex-math">x + y</span>．</p>
<p>若 <span class="tex-math">x + y \in X \cup Y</span>，则 <span class="tex-math">x + y \in X</span> 或 <span class="tex-math">x + y \in Y</span>．不妨设 <span class="tex-math">x + y \in X</span>，则一定有 <span class="tex-math">(x + y) - x \in X</span>，即 <span class="tex-math">y \in X</span>，矛盾．</p>
</dd>
</dl>
</div>

## 三、解答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>三、</span></dt>
<dd>
<p>二次型 <span class="tex-math">Q(x_1, x_2, x_3) = x_1^2 - 2x_2^2 - 2x_3^2 - 4x_1 x_2 + 4x_1 x_3 + a x_2 x_3</span> 经过变换 <span class="tex-math">X = PY</span> 可以变为 <span class="tex-math">b y_1^2 + 2y_2^2 - 7y_3^2</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">a</span> 和 <span class="tex-math">b</span> 分别是多少</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求出正交矩阵 <span class="tex-math">P</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">Q = 1</span> 是什么类型的曲面？</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 二次型对应的矩阵为 <span class="tex-math tex-display">A = \begin{pmatrix}
1 &amp; -2 &amp; 2 \\
-2 &amp; -2 &amp; \frac{a}{2} \\
2 &amp; \frac{a}{2} &amp; -2
\end{pmatrix}.</span> 经过正交变换后对应的矩阵为 <span class="tex-math tex-display">B = \begin{pmatrix}
b &amp; 0 &amp; 0 \\
0 &amp; 2 &amp; 0 \\
0 &amp; 0 &amp; -7
\end{pmatrix}.</span> 则两个矩阵相似，考察两个矩阵的迹得到 <span class="tex-math tex-display">b - 5 = -3,</span> 从而 <span class="tex-math">b = 2</span>．于是得到 <span class="tex-math">A</span> 的特征值分别为 <span class="tex-math">2, 2, -7</span>．又由 <span class="tex-math">A</span> 可相似对角化，得到特征值 <span class="tex-math">2</span> 的几何重数是 <span class="tex-math">2</span>．则矩阵 <span class="tex-math">A - 2I</span> 的秩为 <span class="tex-math">1</span>．结合 <span class="tex-math tex-display">A - 2I = \begin{pmatrix}
-1 &amp; -2 &amp; 2 \\
-2 &amp; -4 &amp; \frac{a}{2} \\
2 &amp; \frac{a}{2} &amp; -4
\end{pmatrix},</span> 由 <span class="tex-math">2, 3</span> 行线性相关得到 <span class="tex-math">\frac{a}{2} = -(-4)</span>，即 <span class="tex-math">a = 8</span>．</p>
<p>(2) 由 (1)，<span class="tex-math">A = \begin{pmatrix} 1 &amp; -2 &amp; 2 \\ -2 &amp; -2 &amp; 4 \\ 2 &amp; 4 &amp; -2 \end{pmatrix}</span>，<span class="tex-math">A</span> 的特征值分别是 <span class="tex-math">2, 2, -7</span>．考察方程 <span class="tex-math tex-display">(A - 2I)x = 0, \qquad (A + 7I)x = 0,</span> 可以得到 <span class="tex-math">A</span> 的三个特征向量分别是 <span class="tex-math tex-display">x_1 = \begin{pmatrix} 2 \\ 0 \\ 1 \end{pmatrix},\quad
x_2 = \begin{pmatrix} -2 \\ 1 \\ 0 \end{pmatrix},\quad
x_3 = \begin{pmatrix} -1 \\ -2 \\ 2 \end{pmatrix}.</span> 经过正交化之后得到 <span class="tex-math tex-display">x_1 = \begin{pmatrix} \frac{2\sqrt{5}}{5} \\ 0 \\ \frac{\sqrt{5}}{5} \end{pmatrix},\quad
x_2 = \begin{pmatrix} -\frac{2\sqrt{5}}{15} \\ \frac{\sqrt{5}}{3} \\ \frac{4\sqrt{5}}{15} \end{pmatrix},\quad
x_3 = \begin{pmatrix} -\frac{1}{3} \\ -\frac{2}{3} \\ \frac{2}{3} \end{pmatrix}.</span> 将三个正交向量排列成矩阵 <span class="tex-math">P</span> 即可． <span class="tex-math tex-display">P = \begin{pmatrix}
\frac{2\sqrt{5}}{5} &amp; -\frac{2\sqrt{5}}{15} &amp; -\frac{1}{3} \\
0 &amp; \frac{\sqrt{5}}{3} &amp; -\frac{2}{3} \\
\frac{\sqrt{5}}{5} &amp; \frac{4\sqrt{5}}{15} &amp; \frac{2}{3}
\end{pmatrix}.</span> <strong>Rmk.</strong> 本题答案不唯一．</p>
<p>(3) 题干中已经给出了标准形式，所以是单叶双曲面．</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>对多项式 <span class="tex-math">f, g</span> 定义 <span class="tex-math">(f, g) = \frac{1}{2}\int_{-1}^{1} f(x)g(x)\,\mathrm{d}x</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明这是一个内积．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>把一组基 <span class="tex-math">\{1, x, x^2, x^3\}</span> 正交化为标准正交基．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">h(x) = 1 + x^3</span>，<span class="tex-math">W</span> 为 <span class="tex-math">\{x, x^2\}</span> 张成的子空间，求一个 <span class="tex-math">k \in W</span> 使得 <span class="tex-math">|h - k|</span> 最小．</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 分别验证线性性，对称性，正定性即可．</p>
<p>(2) <span class="tex-math tex-display">\begin{align*}
e_1 &amp;= \frac{1}{|1|} = 1, \\
\beta_2 &amp;= \alpha_2 - \langle \alpha_2, e_1 \rangle e_1 = x, \\
e_2 &amp;= \frac{x}{|x|} = \sqrt{3}\,x, \\
\beta_3 &amp;= \alpha_3 - \langle \alpha_3, e_1 \rangle e_1 - \langle \alpha_3, e_2 \rangle e_2 = x^2 - \frac{1}{3}, \\
e_3 &amp;= \frac{\beta_3}{|\beta_3|} = \frac{3\sqrt{5}}{2}\left(x^2 - \frac{1}{3}\right), \\
\beta_4 &amp;= \alpha_4 - \langle \alpha_4, e_1 \rangle e_1 - \langle \alpha_4, e_2 \rangle e_2 - \langle \alpha_4, e_3 \rangle e_3 = x^3 - \frac{3}{5}x, \\
e_4 &amp;= \frac{\beta_4}{|\beta_4|} = \frac{5\sqrt{7}}{2}\left(x^3 - \frac{3}{5}x\right).
\end{align*}</span></p>
<p>(3) 从几何上来看，要 <span class="tex-math">h(x) - k(x)</span> 长度最小，就是要 <span class="tex-math">h(x) - k(x)</span> 与 <span class="tex-math">W</span> 垂直，即与 <span class="tex-math">W</span> 中所有向量垂直，即与 <span class="tex-math">x, x^2</span> 垂直．结合上一问求得的标准正交基，与 <span class="tex-math">x</span> 垂直意味着 <span class="tex-math tex-display">h(x) - k(x) = a\frac{5\sqrt{7}}{2}\left(x^3 - \frac{3}{5}x\right) + b\frac{3\sqrt{5}}{2}\left(x^2 - \frac{1}{3}\right) + c.</span> 再结合 <span class="tex-math tex-display">x^2 = \frac{2}{3\sqrt{5}}\frac{3\sqrt{5}}{2}\left(x^2 - \frac{1}{3}\right) + \frac{1}{3}</span> 与 <span class="tex-math">h(x) - k(x)</span> 做内积可得 <span class="tex-math tex-display">\frac{2}{3\sqrt{5}}b + \frac{1}{3}c = 0,</span> 从而 <span class="tex-math">c = -\frac{2\sqrt{5}}{5}b</span>．即 <span class="tex-math">h(x) - k(x)</span> 具有如下形式 <span class="tex-math tex-display">h(x) - k(x) = a\frac{5\sqrt{7}}{2}\left(x^3 - \frac{3}{5}x\right) + b\frac{3\sqrt{5}}{2}\left(x^2 - \frac{1}{3}\right) - \frac{2\sqrt{5}}{5}b.</span> 因为 <span class="tex-math">k(x) \in W</span>，所以 <span class="tex-math">k(x)</span> 本身是 <span class="tex-math">x, x^2</span> 的线性组合，因而 <span class="tex-math">h(x) - k(x)</span> 的 <span class="tex-math">x^3</span> 项系数与 <span class="tex-math">h(x)</span> 相同，则 <span class="tex-math tex-display">a\frac{5\sqrt{7}}{2} = 1 \implies a = \frac{2}{5\sqrt{7}}.</span> 所以就可以将 <span class="tex-math">h(x) - k(x)</span> 进一步化简为 <span class="tex-math tex-display">x^3 + b\frac{3\sqrt{5}}{2}x^2 - \frac{3}{5}x - \frac{9\sqrt{5}}{10}b.</span> 因为 <span class="tex-math">h(x) - k(x)</span> 的常数项一定是 <span class="tex-math">1</span>，所以可以解得 <span class="tex-math">b = \frac{10}{9\sqrt{5}}</span><span class="exam-errata">（勘误：应为 <span class="tex-math">b=-\frac{10}{9\sqrt{5}}</span>）</span>，所以这里的 <span class="tex-math">k(x) = \frac{5}{3}x^2 + \frac{3}{5}x</span>．</p>
<p><strong>Rmk.</strong> 这里的 <span class="tex-math">k(x)</span> 其实就是 <span class="tex-math">h(x)</span> 在 <span class="tex-math">W</span> 下的正交投影，如果知道下面结论的话会好做很多．</p>
<p><strong>Prop.</strong> 对于线性空间 <span class="tex-math">V</span>，<span class="tex-math">W</span> 是它的一个子空间，<span class="tex-math">e_1, \cdots, e_l</span> 是 <span class="tex-math">W</span> 的一组标准正交基，则对于任意 <span class="tex-math">\alpha \in V</span>，存在唯一的 <span class="tex-math">\beta \in W</span>，使得 <span class="tex-math">\alpha - \beta \perp W</span>，即 <span class="tex-math">\alpha - \beta</span> 与 <span class="tex-math">W</span> 中任意一个向量垂直，其中 <span class="tex-math tex-display">\beta = \sum_{i=1}^{l} \langle \alpha, e_i \rangle e_i.</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>记 <span class="tex-math">M = \begin{pmatrix} 7 &amp; 1 \\ 2 &amp; 7 \end{pmatrix}</span>，二阶方阵的线性变换 <span class="tex-math">\mathfrak{U}(X) = MX - XM</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathfrak{U}</span> 在基 <span class="tex-math">\{E_{11}, E_{12}, E_{21}, E_{22}\}</span> 下的矩阵，其中 <span class="tex-math">E_{ij}</span> 是 <span class="tex-math">i</span> 行 <span class="tex-math">j</span> 列为 <span class="tex-math">1</span> 其他为 <span class="tex-math">0</span> 的矩阵．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathfrak{U}</span> 的特征值和对应的特征向量．</p>
</dd>
</dl>
<p><strong>【解答】</strong> （原解答将 <span class="tex-math">\mathfrak{U}</span> 记作 <span class="tex-math">\mathscr{A}</span>）</p>
<p>(1) <span class="tex-math tex-display">\begin{align*}
\mathscr{A}(E_{11}) &amp;= \begin{pmatrix} 7 &amp; 1 \\ 2 &amp; 7 \end{pmatrix}\begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix} - \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 0 \end{pmatrix}\begin{pmatrix} 7 &amp; 1 \\ 2 &amp; 7 \end{pmatrix} = \begin{pmatrix} 0 &amp; -1 \\ 2 &amp; 0 \end{pmatrix} = -E_{12} + 2E_{21}, \\
\mathscr{A}(E_{12}) &amp;= \begin{pmatrix} 7 &amp; 1 \\ 2 &amp; 7 \end{pmatrix}\begin{pmatrix} 0 &amp; 1 \\ 0 &amp; 0 \end{pmatrix} - \begin{pmatrix} 0 &amp; 1 \\ 0 &amp; 0 \end{pmatrix}\begin{pmatrix} 7 &amp; 1 \\ 2 &amp; 7 \end{pmatrix} = \begin{pmatrix} -2 &amp; 0 \\ 0 &amp; 2 \end{pmatrix} = -2E_{11} + 2E_{22}, \\
\mathscr{A}(E_{21}) &amp;= \begin{pmatrix} 7 &amp; 1 \\ 2 &amp; 7 \end{pmatrix}\begin{pmatrix} 0 &amp; 0 \\ 1 &amp; 0 \end{pmatrix} - \begin{pmatrix} 0 &amp; 0 \\ 1 &amp; 0 \end{pmatrix}\begin{pmatrix} 7 &amp; 1 \\ 2 &amp; 7 \end{pmatrix} = \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; -1 \end{pmatrix} = E_{11} - E_{22}, \\
\mathscr{A}(E_{22}) &amp;= \begin{pmatrix} 7 &amp; 1 \\ 2 &amp; 7 \end{pmatrix}\begin{pmatrix} 0 &amp; 0 \\ 0 &amp; 1 \end{pmatrix} - \begin{pmatrix} 0 &amp; 0 \\ 0 &amp; 1 \end{pmatrix}\begin{pmatrix} 7 &amp; 1 \\ 2 &amp; 7 \end{pmatrix} = \begin{pmatrix} 0 &amp; 1 \\ -2 &amp; 0 \end{pmatrix} = E_{12} - 2E_{21}.
\end{align*}</span> 综上得到 <span class="tex-math tex-display">\mathscr{A}\begin{pmatrix} E_{11} &amp; E_{12} &amp; E_{21} &amp; E_{22} \end{pmatrix} = \begin{pmatrix} E_{11} &amp; E_{12} &amp; E_{21} &amp; E_{22} \end{pmatrix}
\begin{pmatrix}
0 &amp; -2 &amp; 1 &amp; 0 \\
-1 &amp; 0 &amp; 0 &amp; 1 \\
2 &amp; 0 &amp; 0 &amp; -2 \\
0 &amp; 2 &amp; -1 &amp; 0
\end{pmatrix}.</span> 即线性变换在标准基下的矩阵为 <span class="tex-math tex-display">A = \begin{pmatrix}
0 &amp; -2 &amp; 1 &amp; 0 \\
-1 &amp; 0 &amp; 0 &amp; 1 \\
2 &amp; 0 &amp; 0 &amp; -2 \\
0 &amp; 2 &amp; -1 &amp; 0
\end{pmatrix}.</span></p>
<p>(2) 直接计算 <span class="tex-math">A</span> 的特征值为 <span class="tex-math tex-display">\lambda_1 = \lambda_2 = 0,\quad \lambda_3 = 2\sqrt{2},\quad \lambda_4 = -2\sqrt{2},</span> 对应的特征向量为 <span class="tex-math tex-display">x_1 = \begin{pmatrix} 1 \\ 0 \\ 0 \\ 1 \end{pmatrix},\quad
x_2 = \begin{pmatrix} 0 \\ 1 \\ 2 \\ 0 \end{pmatrix},\quad
x_3 = \begin{pmatrix} \sqrt{2} \\ 1 \\ -2 \\ -\sqrt{2} \end{pmatrix},\quad
x_4 = \begin{pmatrix} \sqrt{2} \\ -1 \\ 2 \\ -\sqrt{2} \end{pmatrix},</span> 所以对应到 <span class="tex-math">\mathbb{R}^{2\times 2}</span> 中 <span class="tex-math">\mathscr{A}</span> 的特征向量为 <span class="tex-math tex-display">X_1 = \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 1 \end{pmatrix},\quad
X_2 = \begin{pmatrix} 0 &amp; 1 \\ 2 &amp; 0 \end{pmatrix},\quad
X_3 = \begin{pmatrix} \sqrt{2} &amp; 1 \\ -2 &amp; -\sqrt{2} \end{pmatrix},\quad
X_4 = \begin{pmatrix} \sqrt{2} &amp; -1 \\ 2 &amp; -\sqrt{2} \end{pmatrix}</span> <span class="exam-errata">（勘误：<span class="tex-math">x_3, X_3</span> 与 <span class="tex-math">x_4, X_4</span> 对应的特征值写反：<span class="tex-math">X_3</span> 对应 <span class="tex-math">\lambda_4=-2\sqrt{2}</span>，<span class="tex-math">X_4</span> 对应 <span class="tex-math">\lambda_3=2\sqrt{2}</span>）</span>．</p>
<p><strong>Rmk.</strong> 最后一步极其容易被遗忘．</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>实对称方阵 <span class="tex-math">A, B</span>，满足 <span class="tex-math">AB = BA</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">A, B</span> 存在公共特征向量 <span class="tex-math">v</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明存在正交方阵 <span class="tex-math">P</span> 使得 <span class="tex-math">P^T AP,\ P^T BP</span> 都是对角阵．</p>
</dd>
</dl>
<p><strong>【解答】</strong> 注意到 (1) 是 (2) 的一个简单推论．在取出 (2) 中的 <span class="tex-math">P</span> 后任取 <span class="tex-math">v</span> 是 <span class="tex-math">P</span> 的一个列向量即可．下面证明 (2)．</p>
<p>因为 <span class="tex-math">A</span> 是实对称方阵，所以存在正交矩阵 <span class="tex-math">P_1</span>，使得 <span class="tex-math">P_1^{-1} A P_1 = \Lambda</span> 是对角阵．记 <span class="tex-math">\tilde{B} = P_1^{-1} B P</span><span class="exam-errata">（勘误：末项 <span class="tex-math">P</span> 应为 <span class="tex-math">P_1</span>）</span>，则根据 <span class="tex-math">AB = BA</span> 可以得到 <span class="tex-math tex-display">P_1^{-1} A P_1 P_1^{-1} B P_1 = P_1^{-1} A B P_1 = P_1^{-1} B A P_1 = P_1^{-1} B P_1 P_1^{-1} A P_1,</span> 即 <span class="tex-math">\tilde{B}</span> 与 <span class="tex-math">\Lambda</span> 可交换．将 <span class="tex-math">\Lambda</span> 与 <span class="tex-math">\tilde{B}</span> 记为分块形式 <span class="tex-math tex-display">\Lambda = \begin{pmatrix} \lambda_1 I_{r_1} &amp; \cdots &amp; 0 \\ \vdots &amp; &amp; \vdots \\ 0 &amp; \cdots &amp; \lambda_s I_{r_s} \end{pmatrix},\qquad
\tilde{B} = \begin{pmatrix} B_{11} &amp; \cdots &amp; B_{ss} \\ \vdots &amp; &amp; \vdots \\ B_{s1} &amp; \cdots &amp; B_{ss} \end{pmatrix}</span> <span class="exam-errata">（勘误：<span class="tex-math">\tilde{B}</span> 右上角分块 <span class="tex-math">B_{ss}</span> 应为 <span class="tex-math">B_{1s}</span>）</span>．其中 <span class="tex-math">\lambda_i</span> 是 <span class="tex-math">A</span> 的互不相同的特征值．考察 <span class="tex-math">\Lambda\tilde{B}</span> 与 <span class="tex-math">\tilde{B}\Lambda</span> 的第 <span class="tex-math">(i, j)</span> 个分量得到 <span class="tex-math tex-display">\lambda_i B_{ij} = \lambda_j B_{ij}.</span> 由于 <span class="tex-math">\lambda_i \neq \lambda_j,\ i \neq j</span>，所以 <span class="tex-math">B_{ij} = 0,\ i \neq j</span>．所以 <span class="tex-math">\tilde{B}</span> 是准对角阵．注意到 <span class="tex-math">\tilde{B}</span> 是实对称阵，所以 <span class="tex-math">B_{ii}</span> 是实对称阵，从而对每一个 <span class="tex-math">B_{ii}</span>，均存在一个 <span class="tex-math">Q_i</span>，使得 <span class="tex-math">Q_i^{-1} B_{ii} Q_i</span> 为对角阵．记 <span class="tex-math tex-display">Q = \begin{pmatrix} Q_1 &amp; \cdots &amp; 0 \\ \vdots &amp; &amp; \vdots \\ 0 &amp; \cdots &amp; Q_s \end{pmatrix}.</span> 取 <span class="tex-math">P = P_1 Q</span>，则 <span class="tex-math">P</span> 满足题意．</p>
</dd>
</dl>
</div>
