---
title: "2016 年秋季学期线性代数 B1 期末试卷参考解答"
---

# 2016 年秋季学期线性代数 B1 期末试卷参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2016-fall-final) / **答案** / [试题+答案](/math/linear-algebra-b1/2016-fall-final-with-answers) · [下载 PDF（61 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2016-fall-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2016-fall-final/2016-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<h2 class="unnumbered" id="一填空题5-分-times-5-20-分">一、填空题（5 分 <span class="tex-math">\times</span> 5 = 20 分）</h2>
<p><span class="exam-errata">（勘误：本大题共 5 小题，“5 分 <span class="tex-math">\times</span> 5 = 20 分”算术不一致）</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">5</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">4</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\begin{pmatrix} 1 &amp; &amp; \\ &amp; -1 &amp; \\ &amp; &amp; -1 \end{pmatrix}</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>双曲面型．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">t^2 &lt; 1</span>（<span class="tex-math">-1 &lt; t &lt; 1</span>）．（由矩阵 <span class="tex-math">\begin{pmatrix} 1 &amp; t &amp; t \\ t &amp; 1 &amp; 1 \\ t &amp; 1 &amp; 3 \end{pmatrix}</span> 正定得．）</p>
</dd>
</dl>
</div>

## 二、判断题（每题 5 分，共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对<span class="exam-errata">（勘误：该命题一般不成立，例如非零幂零矩阵；应为“错”）</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对．取 <span class="tex-math">x = (0, 0, \cdots, 1, 0, \cdots, 0)^T</span> 和 <span class="tex-math">(0, \cdots, 0, 1, 0, \cdots, 1, \cdots, 0)^T</span>；或：<span class="tex-math">x^T A^T x = (x^T Ax)^T = 0 \implies x^T (A + A^T) x = 0 \xRightarrow{A + A^T \text{ 对称}} A + A^T = 0</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>错．反例：<span class="tex-math">A = \begin{pmatrix} 2 &amp; 1 \\ 1 &amp; 1 \end{pmatrix},\, B = \begin{pmatrix} 3 &amp; 1 \\ 1 &amp; 1 \end{pmatrix}</span>，则 <span class="tex-math">AB = \begin{pmatrix} 7 &amp; 3 \\ 4 &amp; 2 \end{pmatrix}</span> 非对称．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>对．</p>
</dd>
</dl>
</div>

## 三、（14 分）

<div class="exam-body" v-pre>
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
<p><span class="tex-math">\det A \cdot \det B = \det(AB) \leqslant \left(\dfrac{1}{n}\operatorname{tr}(AB)\right)^n</span>（原解答引用课本习题，未展开证明）．</p>
</div>
