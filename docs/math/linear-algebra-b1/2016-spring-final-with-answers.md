---
title: "2016 年春季学期线性代数 B1 期末试卷及参考解答"
---

# 2016 年春季学期线性代数 B1 期末试卷及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-b1/2016-spring-final) / [答案](/math/linear-algebra-b1/2016-spring-final-answers) / **试题+答案** · [下载 PDF（75 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2016-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2016-spring-final/2016-spring-final.tex)

</div>

## 一、填空题（每题 5 分，共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb{R}^3</span> 上的线性变换 <span class="tex-math">\mathcal{A}</span> 把 <span class="tex-math">\alpha_1 = (1, 2, 3)^T,\, \alpha_2 = (0, 1, 1)^T,\, \alpha_3 = (0, 0, 1)^T</span> 分别变换为 <span class="tex-math">\beta_1 = (-1, 1, 6)^T,\, \beta_2 = (-1, 1, 2)^T,\, \beta_3 = (0, -1, 2)^T</span>，则 <span class="tex-math">\mathcal{A}</span> 在基 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 下的矩阵为 <span class="blank"></span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">(\alpha_1, \alpha_2, \alpha_3)^{-1}(\beta_1, \beta_2, \beta_3) = \begin{pmatrix} -1 &amp; -1 &amp; 0 \\ 3 &amp; 3 &amp; -1 \\ 6 &amp; 2 &amp; 3 \end{pmatrix}</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3, \alpha_4</span> 是四维欧氏空间 <span class="tex-math">V</span> 的一组标准正交基，则 <span class="tex-math">\alpha = \alpha_1 + \alpha_2 + \alpha_3 + \alpha_4</span> 与 <span class="tex-math">\beta = \alpha_1 + \alpha_2 + \alpha_3 - \alpha_4</span> 的夹角为 <span class="blank"></span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{\pi}{3}</span>．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设方阵 <span class="tex-math">A</span> 满足 <span class="tex-math">A^2 = 0</span>，<span class="tex-math">I</span> 为同阶单位阵，则 <span class="tex-math">\det(I + A) = \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">1</span>．（由 <span class="tex-math">Ax = \lambda x \implies 0 = A^2 x = \lambda Ax = \lambda^2 x \implies \lambda = 0</span>，<span class="tex-math">A</span> 相似于上三角阵 <span class="tex-math">D</span>（对角元为特征值 <span class="tex-math">0</span>），故 <span class="tex-math">|I + A| = |P^{-1}||I + D||P| = |I + D| = |I| = 1</span>．）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>方阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 1 &amp; 0 \\ 0 &amp; 2 &amp; 1 \\ 0 &amp; 0 &amp; 3 \end{pmatrix}</span> 的相似标准型为 <span class="blank"></span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\begin{pmatrix} 1 &amp; &amp; \\ &amp; 2 &amp; \\ &amp; &amp; 3 \end{pmatrix}</span>．</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>实二次型 <span class="tex-math">Q(x_1, x_2, x_3) = x_1^2 + ax_2^2 + 2x_3^2 - 2x_1 x_2 + 2x_1 x_3 + 2x_2 x_3</span> 正定的充要条件是实数 <span class="tex-math">a</span> 满足 <span class="blank"></span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">a &gt; 5</span>．（由矩阵 <span class="tex-math">\begin{pmatrix} 1 &amp; -1 &amp; 1 \\ -1 &amp; a &amp; 1 \\ 1 &amp; 1 &amp; 2 \end{pmatrix}</span> 正定得．）</p>
</dd>
</dl>
</div>

## 二、判断题（每题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathcal{A}</span> 是线性空间 <span class="tex-math">V</span> 上的线性变换，<span class="tex-math">\lambda</span> 是 <span class="tex-math">\mathcal{A}</span> 的特征值，则对应 <span class="tex-math">\lambda</span> 的特征向量全体（加上零向量）是 <span class="tex-math">V</span> 的子空间．</p>
<p><strong>【解答】</strong> 对．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\alpha_1, \cdots, \alpha_m</span> 是欧氏空间 <span class="tex-math">V</span> 的一组非零正交向量组，则 <span class="tex-math">\alpha_1, \cdots, \alpha_m</span> 线性无关．</p>
<p><strong>【解答】</strong> 对．</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 是实对称方阵，<span class="tex-math">I</span> 是同阶单位阵，则当 <span class="tex-math">t &gt; 0</span> 时，<span class="tex-math">A + tI</span> 正定．</p>
<p><strong>【解答】</strong> 错．反例：<span class="tex-math">A = \begin{pmatrix} -1 &amp; \\ &amp; -1 \end{pmatrix},\, t = 1</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">A \in \mathbb{R}^{m \times n}</span>，则齐次线性方程组 <span class="tex-math">Ax = 0</span> 与 <span class="tex-math">A^T Ax = 0</span> 同解．</p>
<p><strong>【解答】</strong> 对．</p>
</dd>
</dl>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A = \begin{pmatrix} 1 &amp; 2 &amp; 0 \\ 1 &amp; -2 &amp; 1 \\ 0 &amp; 2 &amp; 1 \end{pmatrix}</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求可逆矩阵 <span class="tex-math">T</span>，使得 <span class="tex-math">T^{-1} AT</span> 为对角阵；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">A^n,\, n \in \mathbb{N}^*</span>．</p>
</dd>
</dl>
<p><strong>【解答】</strong> 特征多项式： <span class="tex-math tex-display">\begin{vmatrix} 1 - \lambda &amp; 2 &amp; 0 \\ 1 &amp; -2 - \lambda &amp; 1 \\ 0 &amp; 2 &amp; 1 - \lambda \end{vmatrix}
= -\lambda^3 + 7\lambda - 6
= -(\lambda + 3)(\lambda - 2)(\lambda - 1).</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>取 <span class="tex-math tex-display">T = \begin{pmatrix} 1 &amp; 2 &amp; 1 \\ 0 &amp; 1 &amp; -2 \\ -1 &amp; 2 &amp; 1 \end{pmatrix},</span> 则 <span class="tex-math">T^{-1} AT = \begin{pmatrix} 1 &amp; &amp; \\ &amp; 2 &amp; \\ &amp; &amp; -3 \end{pmatrix}</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">A^n = \bigl(T \operatorname{diag}(1, 2, -3) T^{-1}\bigr)^n = T \operatorname{diag}\bigl(1, 2^n, (-3)^n\bigr) T^{-1}</span>．</p>
</dd>
</dl>
</div>

## 四、（17 分）

<div class="exam-body" v-pre>
<p>在 <span class="tex-math">\mathbb{R}^3</span> 中，给定向量组 <span class="tex-math">\alpha_1 = (1, 1, 1),\, \alpha_2 = (0, 1, 1),\, \alpha_3 = (0, 0, 1)</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>将向量组 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 经过 Schmidt 正交化为一组标准正交基 <span class="tex-math">e_1, e_2, e_3</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>令 <span class="tex-math">A</span> 是以 <span class="tex-math">e_1, e_2, e_3</span> 为行构成的三阶方阵，定义 <span class="tex-math">\mathbb{R}^3</span> 上的线性变换 <span class="tex-math">\mathcal{A}x := Ax,\, x \in \mathbb{R}^3</span>．证明：<span class="tex-math">\mathcal{A}</span> 是绕某一轴线的旋转变换，并求该旋转轴．</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math tex-display">e_1 = \left(\frac{1}{\sqrt{3}},\, \frac{1}{\sqrt{3}},\, \frac{1}{\sqrt{3}}\right),\quad
e_2 = \left(-\frac{2}{\sqrt{6}},\, \frac{1}{\sqrt{6}},\, \frac{1}{\sqrt{6}}\right),\quad
e_3 = \left(0,\, -\frac{1}{\sqrt{2}},\, \frac{1}{\sqrt{2}}\right).</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>解 <span class="tex-math">Ax = x</span>： <span class="tex-math tex-display">A - I = \begin{pmatrix}
\frac{1}{\sqrt{3}} - 1 &amp; \frac{1}{\sqrt{3}} &amp; \frac{1}{\sqrt{3}} \\
-\frac{2}{\sqrt{6}} &amp; \frac{1}{\sqrt{6}} - 1 &amp; \frac{1}{\sqrt{6}} \\
0 &amp; -\frac{1}{\sqrt{2}} &amp; \frac{1}{\sqrt{2}} - 1
\end{pmatrix}
\sim
\begin{pmatrix}
0 &amp; 1 + \sqrt{2} &amp; 1 \\
0 &amp; -1 &amp; 1 - \sqrt{2} \\
\sqrt{3} - 1 &amp; \sqrt{2} &amp; 0
\end{pmatrix}
\sim
\begin{pmatrix}
0 &amp; 0 &amp; 0 \\
0 &amp; -1 &amp; 1 - \sqrt{2} \\
\sqrt{3} - 1 &amp; \sqrt{2} &amp; 0
\end{pmatrix}.</span> 得旋转轴方向向量 <span class="tex-math tex-display">x = \begin{pmatrix} -\dfrac{\sqrt{2} + \sqrt{6}}{2} \\ 1 \\ -1 - \sqrt{2} \end{pmatrix}.</span> （原解答未写出验证 <span class="tex-math">A</span> 为正交阵及 <span class="tex-math">\det A = 1</span> 的步骤．）</p>
</dd>
</dl>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>给定直角坐标系中二次曲面的方程 <span class="tex-math">xy + 2xz + 2y + 2z - 1 = 0</span>．通过变量的线性变换及坐标系的平移将其化为标准型，并确定该二次曲面的类型．</p>
<p><strong>【解答】</strong> 二次型矩阵与合同变换： <span class="tex-math tex-display">\begin{pmatrix}
0 &amp; \frac{1}{2} &amp; 1 \\
\frac{1}{2} &amp; 0 &amp; 0 \\
1 &amp; 0 &amp; 0
\end{pmatrix}
\to
\left(\begin{array}{ccc|ccc}
1 &amp; 0 &amp; 0 &amp; 1 &amp; 1 &amp; 0 \\
0 &amp; -\frac{1}{4} &amp; 0 &amp; -\frac{1}{2} &amp; \frac{1}{2} &amp; 0 \\
0 &amp; 0 &amp; 0 &amp; -2 &amp; 0 &amp; 1
\end{array}\right),
\qquad
P = \begin{pmatrix}
1 &amp; -\frac{1}{2} &amp; -2 \\
1 &amp; \frac{1}{2} &amp; 0 \\
0 &amp; 0 &amp; 1
\end{pmatrix}.</span> <span class="exam-errata">（勘误：增广矩阵右块第 3 行及 <span class="tex-math">P</span> 的第 3 列应为 <span class="tex-math">(0,-2,1)^{\mathsf{T}}</span>（原文使 <span class="tex-math">P^{\mathsf{T}}AP</span> 不为对角阵））</span> 代入得 <span class="tex-math tex-display">x'^2 - \frac{1}{4}y'^2 + 2\!\left(x' + \frac{1}{2}y'\right) + 2z' - 1 = 0,</span> 配方得 <span class="tex-math tex-display">(x' + 1)^2 - \frac{1}{4}(y' - 2)^2 + 2\!\left(z' - \frac{1}{2}\right) = 0,</span> 故曲面为抛物型．</p>
</div>

## 六、（8 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n</span> 阶实对称方阵 <span class="tex-math">A</span> 满足 <span class="tex-math">A^2 = I</span>，证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>存在正交方阵 <span class="tex-math">P</span>，使得 <span class="tex-math">A = P\operatorname{diag}(I_r, -I_{n-r})P^{-1}</span>，这里 <span class="tex-math">0 \leqslant r \leqslant n</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>存在实对称方阵 <span class="tex-math">B</span>，使得 <span class="tex-math">I + A = B^2</span>．</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\operatorname{rank}(A - I) + \operatorname{rank}(A + I) = n</span>（常规技巧：<span class="tex-math">\geqslant n</span> 且 <span class="tex-math">\leqslant n \implies = n</span>），特征值为 <span class="tex-math">\lambda = 1</span>（<span class="tex-math">r</span> 重），<span class="tex-math">\lambda = -1</span>（<span class="tex-math">n - r</span> 重）．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">I + A = P\operatorname{diag}(2I_r, O)P^{-1} = \bigl(P\operatorname{diag}(\sqrt{2}I_r, O)P^{-1}\bigr)^2</span>．</p>
</dd>
</dl>
</div>
