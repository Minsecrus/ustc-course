---
title: "2024 年春季学期线性代数 B1 期末试卷"
---

# 2024 年春季学期线性代数 B1 期末试卷

<div class="exam-links">

**试题** / [答案](/math/linear-algebra-b1/2024-spring-final-answers) / [试题+答案](/math/linear-algebra-b1/2024-spring-final-with-answers) · [下载 PDF（65 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-b1/pdf/2024-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-b1/latex/2024-spring-final/2024-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<p>注：若无特别说明，所有问题均在复数域 <span class="tex-math">\mathbb{C}</span> 中考虑。</p>
</div>

## 一、填空题【每小题 5 分，共 30 分】

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>考虑 <span class="tex-math">\mathbb{R}^3</span> 中的线性变换 <span class="tex-math">\mathcal{A}(x, y, z)^{\mathrm{T}} = (-x + y + 2z,\, 2x + 2y - 2z,\, x + 5y + z)^{\mathrm{T}}</span>。则 <span class="tex-math">\mathcal{A}</span> 将 <span class="tex-math">\mathbb{R}^3</span> 映射后的像的集合是 <span class="tex-math">\mathbb{R}^3</span> 的子空间，称为 <span class="tex-math">\mathcal{A}</span> 的像空间，记为 <span class="tex-math">\operatorname{Im}(\mathcal{A})</span>。给出 <span class="tex-math">\operatorname{Im}(\mathcal{A})</span> 的任意一组基 <span class="blank"></span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知 <span class="tex-math">P^{-1}AP = \operatorname{diag}(1, 2, 3)</span>，其中 <span class="tex-math">P = \begin{pmatrix} \alpha &amp; \beta &amp; \gamma \end{pmatrix}</span>。取 <span class="tex-math">Q = \begin{pmatrix} \alpha - \beta &amp; \beta &amp; \beta + \gamma \end{pmatrix}</span>，则 <span class="tex-math">Q^{-1}AQ =</span> <span class="blank"></span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知矩阵 <span class="tex-math">A = \begin{pmatrix} 1 &amp; -1 &amp; 1 \\ 2 &amp; x &amp; -2 \\ -2 &amp; -2 &amp; y \end{pmatrix}</span> 与 <span class="tex-math">B = \begin{pmatrix} 2 &amp; &amp; \\ &amp; z &amp; \\ &amp; &amp; 2 \end{pmatrix}</span> 相似，则 <span class="tex-math">z =</span> <span class="blank"></span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">3</span> 阶方阵，满足 <span class="tex-math">\det(A + cI_3) = 0,\ (c = 1, 2, 3)</span>。则对任意的 <span class="tex-math">k</span>，<span class="tex-math">\det(A + kI_3) =</span> <span class="blank"></span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设欧氏空间 <span class="tex-math">V</span> 在基 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 下的度量矩阵为 <span class="tex-math">\begin{pmatrix} 1 &amp; -1 &amp; 0 \\ -1 &amp; 2 &amp; 1 \\ 0 &amp; 1 &amp; 4 \end{pmatrix}</span>。考虑 <span class="tex-math">V</span> 中向量 <span class="tex-math">\beta = \alpha_1 + 2\alpha_2 - \alpha_3</span>。则 <span class="tex-math">\beta</span> 的长度为 <span class="blank"></span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>已知实二次型 <span class="tex-math">x_1^2 + 2x_2^2 + 2x_3^2 + tx_1x_2 - x_1x_3 + x_2x_3</span> 正定。则参数 <span class="tex-math">t</span> 的取值范围是 <span class="blank"></span>。</p>
</dd>
</dl>
</div>

## 二、判断题【每小题 5 分（判断正误 2 分，理由 3 分），共 20 分】

<div class="exam-body" v-pre>
<p>判断下列命题是否正确，并简要说明理由或举出反例。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 是 <span class="tex-math">n</span> 阶实对称矩阵，则 <span class="tex-math">A</span> 与它的伴随矩阵 <span class="tex-math">A^*</span> 必相合。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">V</span> 是 <span class="tex-math">n</span> 维线性空间，<span class="tex-math">\mathcal{A}</span> 是 <span class="tex-math">V</span> 上的线性变换。若 <span class="tex-math">\mathcal{A}</span> 在 <span class="tex-math">V</span> 的任意基下的矩阵都相等，则 <span class="tex-math">\mathcal{A}</span> 是 <span class="tex-math">V</span> 上的数乘变换。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">A, B</span> 为 <span class="tex-math">n</span> 阶正交矩阵，满足 <span class="tex-math">|A| + |B| = 0</span>。则 <span class="tex-math">|A + B| = 0</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">M = \begin{pmatrix} A &amp; B \\ B^{\mathrm{T}} &amp; D \end{pmatrix}</span> 为实对称正定矩阵，其中 <span class="tex-math">A, D</span> 皆为 <span class="tex-math">n</span> 阶方阵。则有 <span class="tex-math">|M| \le |A||D|</span>，且等号成立当且仅当 <span class="tex-math">B = O</span>。</p>
</dd>
</dl>
</div>

## 三、【5+10=15 分】

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\mathbb{R}^3</span> 中的线性变换 <span class="tex-math">\mathcal{A}</span> 将 <span class="tex-math tex-display">\alpha_1 = (0, 0, 1)^{\mathrm{T}}, \quad \alpha_2 = (0, 1, 1)^{\mathrm{T}}, \quad \alpha_3 = (1, 1, 1)^{\mathrm{T}}</span> 变换到 <span class="tex-math tex-display">\beta_1 = (-3, 1, 0)^{\mathrm{T}}, \quad \beta_2 = (-3, -1, 0)^{\mathrm{T}}, \quad \beta_3 = (5, 1, 4)^{\mathrm{T}}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathcal{A}</span> 在基 <span class="tex-math">\alpha_1, \alpha_2, \alpha_3</span> 下的矩阵 <span class="tex-math">A</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathbb{R}^3</span> 中的另一组基 <span class="tex-math">\xi_1, \xi_2, \xi_3</span>，使得 <span class="tex-math">\mathcal{A}</span> 在 <span class="tex-math">\xi_1, \xi_2, \xi_3</span> 下的矩阵为对角阵 <span class="tex-math">C</span>，并写出 <span class="tex-math">C</span>。</p>
</dd>
</dl>
</div>

## 四、【2+8=10 分】

<div class="exam-body" v-pre>
<p>记 <span class="tex-math">V</span> 为所有的 <span class="tex-math">2</span> 阶实对称方阵构成的实线性空间。对于 <span class="tex-math">V</span> 中任意两个矩阵，定义 <span class="tex-math tex-display">(A, B) = \operatorname{tr}(AB)</span> 易知 <span class="tex-math">(V, (\cdot, \cdot))</span> 构成一个欧氏空间。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>考虑 <span class="tex-math">V</span> 中向量 <span class="tex-math">A_1 = \begin{pmatrix} 1 &amp; 1 \\ 1 &amp; 0 \end{pmatrix}</span>，<span class="tex-math">A_2 = \begin{pmatrix} 0 &amp; 1 \\ 1 &amp; 1 \end{pmatrix}</span>。将 <span class="tex-math">A_1, A_2</span> 扩充成 <span class="tex-math">V</span> 的一组基 <span class="tex-math">\Gamma_1</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用 Schmidt 正交化，从 <span class="tex-math">\Gamma_1</span> 构造 <span class="tex-math">V</span> 的一组标准正交基 <span class="tex-math">\Gamma_2</span>。</p>
</dd>
</dl>
</div>

## 五、【12+5=17 分】

<div class="exam-body" v-pre>
<p>考虑二次曲面 <span class="tex-math tex-display">\begin{equation*}
x^2 - y^2 - 4xz - 4yz + 2y + z = 0 \tag{$\star$}
\end{equation*}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>通过旋转和平移变换将 <span class="tex-math">(\star)</span> 化为标准形式，写清楚变换过程和最后的标准方程，并指出该曲面的类型。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 (1) 中所用旋转变换的旋转轴的方向及旋转角度。</p>
</dd>
</dl>
</div>

## 六、【8 分】

<div class="exam-body" v-pre>
<p>考虑实对角阵 <span class="tex-math">A = \begin{pmatrix} a_1 &amp; &amp; &amp; \\ &amp; a_2 &amp; &amp; \\ &amp; &amp; \ddots &amp; \\ &amp; &amp; &amp; a_n \end{pmatrix}</span>，其中 <span class="tex-math">a_1 &gt; a_2 &gt; \cdots &gt; a_n &gt; 0</span>。设 <span class="tex-math">P, Q</span> 为 <span class="tex-math">n</span> 阶正交矩阵，且 <span class="tex-math">PA = AQ</span>。证明：<span class="tex-math">P = Q</span>。</p>
</div>
