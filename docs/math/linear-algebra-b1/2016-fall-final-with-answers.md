---
title: "2016 年秋季学期线性代数 B1 期末试卷及参考解答"
---

# 2016 年秋季学期线性代数 B1 期末试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2016-fall-final) / [答案](/math/linear-algebra-b1/2016-fall-final-answers) / **试题+答案** · [下载 PDF（77 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2016-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2016-fall-final/2016-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<h2 class="unnumbered" id="一填空题5-分-times-5-20-分">一、填空题（5 分 <span class="tex-math">\times</span> 5 = 20 分）</h2>
<p><span class="exam-errata">（勘误：本大题共 5 小题，“5 分 <span class="tex-math">\times</span> 5 = 20 分”算术不一致）</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>若 <span class="tex-math tex-display">\begin{cases}
x_1 - 2x_2 + x_3 - x_4 = 1, \\
x_1 - x_2 + x_3 + x_4 = 2, \\
3x_1 - 4x_2 + 3x_3 + x_4 = t
\end{cases}</span> 有解，则参数 <span class="tex-math">t = \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">5</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若向量 <span class="tex-math">\alpha_1 = (1, 1, 1),\, \alpha_2 = (1, 2, 3),\, \alpha_3 = (2, 3, t)</span> 生成的 <span class="tex-math">\mathbb{R}^3</span> 中的 <span class="tex-math">2</span> 维子空间，则参数 <span class="tex-math">t = \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">4</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 2 &amp; 2 \\ 2 &amp; 1 &amp; 2 \\ 2 &amp; 2 &amp; 1 \end{pmatrix}</span>，则 <span class="tex-math">A</span> 的相合规范型为 <span class="blank"></span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\begin{pmatrix} 1 &amp; &amp; \\ &amp; -1 &amp; \\ &amp; &amp; -1 \end{pmatrix}</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>二次曲面方程 <span class="tex-math">2x^2 - 3y^2 - 3z^2 - 2yz - 5 = 0</span> 表示的曲面类型是 <span class="blank"></span>．</p>
<p><strong>【解答】</strong> 双曲面型．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>实二次型 <span class="tex-math">Q(x, y, z) = x^2 + y^2 + 3z^2 + 2txy + 2txz + 2yz</span> 为正定当且仅当参数 <span class="tex-math">t</span> 满足 <span class="blank"></span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">t^2 &lt; 1</span>（<span class="tex-math">-1 &lt; t &lt; 1</span>）．（由矩阵 <span class="tex-math">\begin{pmatrix} 1 &amp; t &amp; t \\ t &amp; 1 &amp; 1 \\ t &amp; 1 &amp; 3 \end{pmatrix}</span> 正定得．）</p>
</dd>
</dl>
</div>

## 二、判断题（每题 5 分，共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 是 <span class="tex-math">n</span> 阶方阵，则 <span class="tex-math">\operatorname{rank}A = \operatorname{rank}A^2</span>．</p>
<p><strong>【解答】</strong> 对<span class="exam-errata">（勘误：该命题一般不成立，例如非零幂零矩阵；应为“错”）</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若 <span class="tex-math">0</span> 是矩阵 <span class="tex-math">A</span> 的特征值，则 <span class="tex-math">A</span> 一定是奇异矩阵．</p>
<p><strong>【解答】</strong> 对．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 是 <span class="tex-math">n</span> 阶方阵，若对任意 <span class="tex-math">n</span> 维列向量 <span class="tex-math">x</span> 都有 <span class="tex-math">x^T Ax = 0</span>，则 <span class="tex-math">A</span> 为反对称方阵．</p>
<p><strong>【解答】</strong> 对．取 <span class="tex-math">x = (0, 0, \cdots, 1, 0, \cdots, 0)^T</span> 和 <span class="tex-math">(0, \cdots, 0, 1, 0, \cdots, 1, \cdots, 0)^T</span>；或：<span class="tex-math">x^T A^T x = (x^T Ax)^T = 0 \implies x^T (A + A^T) x = 0 \xRightarrow{A + A^T \text{ 对称}} A + A^T = 0</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>若 <span class="tex-math">A, B</span> 是 <span class="tex-math">n</span> 阶正定矩阵，则 <span class="tex-math">AB</span> 也是 <span class="tex-math">n</span> 阶正定矩阵．</p>
<p><strong>【解答】</strong> 错．反例：<span class="tex-math">A = \begin{pmatrix} 2 &amp; 1 \\ 1 &amp; 1 \end{pmatrix},\, B = \begin{pmatrix} 3 &amp; 1 \\ 1 &amp; 1 \end{pmatrix}</span>，则 <span class="tex-math">AB = \begin{pmatrix} 7 &amp; 3 \\ 4 &amp; 2 \end{pmatrix}</span> 非对称．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 是 <span class="tex-math">n</span> 阶方阵，则 <span class="tex-math">A</span> 是正交矩阵当且仅当 <span class="tex-math">A</span> 的 <span class="tex-math">n</span> 个行向量组成的 <span class="tex-math">n</span> 维实数组空间的标准正交基<span class="exam-errata">（勘误：“组成的”疑为笔误，应为“组成”）</span>．</p>
<p><strong>【解答】</strong> 对．</p>
</dd>
</dl>
</div>

## 三、（14 分）

<div class="exam-body" v-pre>
<p>在 <span class="tex-math">\mathbb{R}^3</span> 中定义线性变换 <span class="tex-math">\mathcal{A}(x, y, z) = (x + 2y,\, x - 3z,\, 2y - z)</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathcal{A}</span> 在基 <span class="tex-math">\alpha_1 = (1, 0, 0),\, \alpha_2 = (1, 1, 0),\, \alpha_3 = (1, 1, 1)</span> 下的表示矩阵．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>是否存在基 <span class="tex-math">\beta_1, \beta_2, \beta_3</span>，使得 <span class="tex-math">\mathcal{A}</span> 在该基下的表示矩阵为 <span class="tex-math">\begin{pmatrix} 1 &amp; 1 &amp; 0 \\ 1 &amp; 1 &amp; 3 \\ -1 &amp; 0 &amp; 1 \end{pmatrix}</span>．</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>在标准基下，<span class="tex-math">A = \begin{pmatrix} 1 &amp; 2 &amp; 0 \\ 1 &amp; 0 &amp; -3 \\ 0 &amp; 2 &amp; -1 \end{pmatrix}</span>．过渡矩阵 <span class="tex-math">T = \begin{pmatrix} 1 &amp; 1 &amp; 1 \\ 0 &amp; 1 &amp; 1 \\ 0 &amp; 0 &amp; 1 \end{pmatrix}</span>，故表示矩阵为 <span class="tex-math tex-display">B = T^{-1} AT = \begin{pmatrix} 0 &amp; 2 &amp; 5 \\ 1 &amp; -1 &amp; -3 \\ 0 &amp; 2 &amp; 1 \end{pmatrix}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>记 <span class="tex-math">C = \begin{pmatrix} 1 &amp; 1 &amp; 0 \\ 1 &amp; 1 &amp; 3 \\ -1 &amp; 0 &amp; 1 \end{pmatrix}</span>，<span class="tex-math">T = (\beta_1^T, \beta_2^T, \beta_3^T)</span>．计算特征多项式得 <span class="tex-math tex-display">|\lambda I - A| = \lambda^3 + 3\lambda - 8, \qquad
|\lambda I - C| = \lambda^3 - 3\lambda^2 + 2\lambda + 3.</span> 因特征多项式不同，故不存在这样的基．</p>
</dd>
</dl>
</div>

## 四、（14 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">V = \{f(x) = a_0 + a_1 x + a_2 x^2\}</span> 为次数不超过 <span class="tex-math">2</span> 的实系数多项式构成的线性空间．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">(f(x), g(x)) = f(0)g(0) + f(1)g(1) + f(2)g(2)</span> 定义了 <span class="tex-math">V</span> 上的一个内积．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>应用 Schmidt 正交化方法将向量组 <span class="tex-math">\{1, x\}</span> 改造成相对 (1) 中所定义内积的标准正交向量组．</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>验证对称性、线性性、正定性（原解答未展开过程）．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\left\{1,\, \dfrac{x - 3}{\sqrt{14}},\, \dfrac{7x^2 + 3x - 44}{\sqrt{44^2 + 34^2 + 10^2}}\right\}</span><span class="exam-errata">（勘误：题干仅要求对 <span class="tex-math">\{1,x\}</span> 正交化，且所给向量未正确归一化（应为 <span class="tex-math">\{1/\sqrt{3},\,(x-1)/\sqrt{2}\}</span>））</span>．</p>
</dd>
</dl>
</div>

## 五、（14 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">M</span> 是 <span class="tex-math">2n</span> 阶方阵 <span class="tex-math">\begin{pmatrix} I &amp; A \\ A &amp; I \end{pmatrix}</span>，其中 <span class="tex-math">A</span> 是满足 <span class="tex-math">A^2 = I</span> 的 <span class="tex-math">n</span> 阶对称实方阵．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求矩阵 <span class="tex-math">M</span> 的所有特征值；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>可逆矩阵 <span class="tex-math">P</span><span class="exam-errata">（勘误：句首疑漏“求”）</span>，使得 <span class="tex-math">P^{-1} MP</span> 为对角矩阵．</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">M^2 = \begin{pmatrix} 2I &amp; 2A \\ 2A &amp; 2I \end{pmatrix} = 2M</span>，故 <span class="tex-math">M(M - 2I) = 0</span>．设 <span class="tex-math">\operatorname{rank}M = r</span>，则 <span class="tex-math">\operatorname{rank}(M - 2I) \geqslant n - r</span><span class="exam-errata">（勘误：因 <span class="tex-math">M</span> 为 <span class="tex-math">2n</span> 阶矩阵，应为 <span class="tex-math">\operatorname{rank}(M - 2I) \geqslant 2n - r</span>）</span>，<span class="tex-math">\dim V_0 = 2n - r,\, \dim V_2 = r</span>．又 <span class="tex-math">\det M = 0</span> 且 <span class="tex-math">M \neq 0</span>，故 <span class="tex-math">0 &lt; r &lt; 2n</span>，从而 <span class="tex-math">\lambda = 0, 2</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>因 <span class="tex-math">\operatorname{rank}M \geqslant n</span>，且 <span class="tex-math">\operatorname{rank}(M - 2I) = \operatorname{rank}\begin{pmatrix} -I &amp; A \\ A &amp; -I \end{pmatrix} \geqslant n</span>，故 <span class="tex-math">\operatorname{rank}M = \operatorname{rank}(M - 2I) = n</span>．因此 <span class="tex-math">M = P\begin{pmatrix} 2I &amp; O \\ O &amp; O \end{pmatrix} P^{-1}</span>，即 <span class="tex-math">MP = P\begin{pmatrix} 2I &amp; O \\ O &amp; O \end{pmatrix}</span>．由 <span class="tex-math tex-display">\lambda = 0:\ \begin{pmatrix} I &amp; A \\ A &amp; I \end{pmatrix}\begin{pmatrix} A \\ -I \end{pmatrix} = 0, \qquad
\lambda = 2:\ \begin{pmatrix} -I &amp; A \\ A &amp; -I \end{pmatrix}\begin{pmatrix} I \\ A \end{pmatrix} = 0,</span> 得 <span class="tex-math">P = \begin{pmatrix} I &amp; A \\ A &amp; -I \end{pmatrix}</span>．</p>
</dd>
</dl>
</div>

## 六、（8 分）

<div class="exam-body" v-pre>
<p>假设 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 都是 <span class="tex-math">n</span> 阶正定矩阵．证明：<span class="tex-math">\det A \cdot \det B \leqslant \left(\dfrac{1}{n}\operatorname{tr} AB\right)^n</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\det A \cdot \det B = \det(AB) \leqslant \left(\dfrac{1}{n}\operatorname{tr}(AB)\right)^n</span>（原解答引用课本习题，未展开证明）．</p>
</div>
