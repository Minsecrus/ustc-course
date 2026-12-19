---
title: "2021 年秋季学期线性代数 A2 期末试卷（A 卷）及参考解答"
---

# 2021 年秋季学期线性代数 A2 期末试卷（A 卷）及参考解答

<div class="exam-links">

[试题](/math/linear-algebra-a2/2021-fall-final-a) / [答案](/math/linear-algebra-a2/2021-fall-final-a-answers) / **试题+答案** · [下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-algebra-a2/pdf/2021-fall-final-a-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-algebra-a2/latex/2021-fall-final-a/2021-fall-final-a.tex)

</div>

## 一、（50 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">V = \mathbb{C}^{2 \times 2}</span> 是实数域 <span class="tex-math">\mathbb{R}</span> 上的线性空间，<span class="tex-math">\rho(X, Y) = \operatorname{tr}\bigl(\overline{X^T} Y + X \overline{Y^T}\bigr)</span>，<span class="tex-math">X, Y \in V</span>．</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>证明：<span class="tex-math">\rho</span> 是 <span class="tex-math">V</span> 上的内积．并求内积空间 <span class="tex-math">(V, \rho)</span> 的一组标准正交基．</p>
<p><strong>【解答】</strong> 验证 <span class="tex-math">\rho</span> 满足双线性、对称性、正定性，过程略．从而 <span class="tex-math">\rho</span> 是内积．（6 分）</p>
<p><span class="tex-math">V</span> 的一组标准正交基 <span class="tex-math">T = \left\{\frac{1}{\sqrt{2}} E_{11}, \frac{1}{\sqrt{2}} E_{12}, \frac{1}{\sqrt{2}} E_{21}, \frac{1}{\sqrt{2}} E_{22}, \frac{\mathrm{i}}{\sqrt{2}} E_{11}, \frac{\mathrm{i}}{\sqrt{2}} E_{12}, \frac{\mathrm{i}}{\sqrt{2}} E_{21}, \frac{\mathrm{i}}{\sqrt{2}} E_{22}\right\}</span>．（4 分）</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>证明：<span class="tex-math">\mathcal{A}(X) = 2\overline{X} + 3X^T</span> 是 <span class="tex-math">V</span> 上的可逆线性变换．并求 <span class="tex-math">\mathcal{A}^{-1}(X)</span> 的表达式．</p>
<p><strong>【解答】</strong> 验证 <span class="tex-math">\mathcal{A}</span> 保加法和数乘，过程略．从而 <span class="tex-math">\mathcal{A}</span> 是线性变换．（4 分）</p>
<p>设 <span class="tex-math">\mathcal{A}^{-1}(X) = a\overline{X} + bX^T</span>．由 <span class="tex-math">\begin{cases} 2a + 3b = 1 \\ 3a + 2b = 0 \end{cases}</span> 解得 <span class="tex-math">a = -\frac{2}{5}</span>，<span class="tex-math">b = \frac{3}{5}</span>．（6 分）</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>求 <span class="tex-math">\mathcal{A}</span> 在内积空间 <span class="tex-math">(V, \rho)</span> 上的伴随变换 <span class="tex-math">\mathcal{A}^*</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\mathcal{A}</span> 在 <span class="tex-math">T</span> 下的矩阵 <span class="tex-math">A = \operatorname{diag}\left(5, \begin{pmatrix} 2 &amp; 3 \\ 3 &amp; 2 \end{pmatrix}, 5, 1, \begin{pmatrix} -2 &amp; 3 \\ 3 &amp; -2 \end{pmatrix}, 1\right)</span>．（5 分）</p>
<p>由于 <span class="tex-math">A</span> 是对称方阵，故 <span class="tex-math">\mathcal{A}^* = \mathcal{A}</span>．（5 分）</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>求 <span class="tex-math">\mathcal{A}</span> 的所有特征值及其所有特征向量．并求 <span class="tex-math">\mathcal{A}</span> 的最小多项式．</p>
<p><strong>【解答】</strong> <span class="tex-math">A</span> 与 <span class="tex-math">\operatorname{diag}(5, 5, 5, 1, 1, 1, -1, -5)</span> 相似，故 <span class="tex-math">\mathcal{A}</span> 的特征值为 <span class="tex-math">5, 1, -1, -5</span>．（4 分）</p>
<p><span class="tex-math">5</span> 的特征向量 <span class="tex-math">\begin{pmatrix} a &amp; b \\ b &amp; c \end{pmatrix}</span>，<span class="tex-math">1</span> 的特征向量 <span class="tex-math">\begin{pmatrix} \mathrm{i}a &amp; \mathrm{i}b \\ -\mathrm{i}b &amp; \mathrm{i}c \end{pmatrix}</span><span class="exam-errata">（勘误：<span class="tex-math">(2,1)</span> 元应为 <span class="tex-math">\mathrm{i}b</span>）</span>，其中 <span class="tex-math">a, b, c \in \mathbb{R}</span> 不全为 <span class="tex-math">0</span>．</p>
<p><span class="tex-math">-1</span> 的特征向量 <span class="tex-math">\begin{pmatrix} 0 &amp; b \\ -b &amp; 0 \end{pmatrix}</span>，<span class="tex-math">-5</span> 的特征向量 <span class="tex-math">\begin{pmatrix} 0 &amp; \mathrm{i}b \\ -\mathrm{i}b &amp; 0 \end{pmatrix}</span>，其中 <span class="tex-math">b \in \mathbb{R}</span> 不为 <span class="tex-math">0</span>．（4 分）</p>
<p><span class="tex-math">d_{\mathcal{A}}(x) = (x - 5)(x - 1)(x + 1)(x + 5) = x^4 - 26x^2 + 25</span>．（2 分）</p>
</dd>
<dt><span>（5）</span></dt>
<dd>
<p>把 <span class="tex-math">V</span> 分解成一些 <span class="tex-math">\mathcal{A}</span>-循环子空间的直和 <span class="tex-math">V = V_1 \oplus \cdots \oplus V_k</span>，使得 <span class="tex-math">k</span> 最小．</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">V_i</span> 由 <span class="tex-math">X_i</span> 生成．<span class="tex-math">d_{\mathcal{A}}(x)</span> 无重根 <span class="tex-math">\Rightarrow d_{\mathcal{A}, X_i}(x)</span> 无重根 <span class="tex-math">\Rightarrow k \ge 3</span>．（5 分）</p>
<p><span class="tex-math">X_1 = \begin{pmatrix} 1 + \mathrm{i}&amp; 1 + \mathrm{i}\\ -1 - \mathrm{i}&amp; 0 \end{pmatrix}</span>，<span class="tex-math">X_2 = \begin{pmatrix} 0 &amp; 1 + \mathrm{i}\\ 1 - \mathrm{i}&amp; 0 \end{pmatrix}</span><span class="exam-errata">（勘误：<span class="tex-math">(2,1)</span> 元疑为 <span class="tex-math">1 + \mathrm{i}</span>）</span>，<span class="tex-math">X_3 = \begin{pmatrix} 0 &amp; 0 \\ 0 &amp; 1 + \mathrm{i}\end{pmatrix}</span> 满足要求．（5 分）</p>
</dd>
</dl>
</div>

## 二、（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\mathcal{A}</span> 是 <span class="tex-math">n</span> 维实内积空间 <span class="tex-math">V</span> 上的任意线性变换．证明：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p><span class="tex-math">\mathcal{A}</span> 可以表示成 <span class="tex-math">V</span> 上两个规范变换的乘积．</p>
<p><strong>【解答】</strong> 任取 <span class="tex-math">V</span> 的一组标准正交基 <span class="tex-math">T = \{e_1, \cdots, e_n\}</span>，设 <span class="tex-math">\mathcal{A}</span> 在 <span class="tex-math">T</span> 下的矩阵是 <span class="tex-math">A</span>．</p>
<p>根据奇异值分解定理，存在正交方阵 <span class="tex-math">U, V</span> 和对角阵 <span class="tex-math">\Sigma</span>，使得 <span class="tex-math">A = U \Sigma V</span>．（5 分）</p>
<p>设线性变换 <span class="tex-math">\mathcal{B}, \mathcal{C}</span> 在 <span class="tex-math">T</span> 下的矩阵分别是 <span class="tex-math">B = U \Sigma U^{-1}</span> 和 <span class="tex-math">C = U V</span>．由 <span class="tex-math">A = BC</span>，<span class="tex-math">B</span> 是对称方阵，<span class="tex-math">C</span> 是正交方阵，得 <span class="tex-math">\mathcal{A} = \mathcal{B}\mathcal{C}</span>，<span class="tex-math">\mathcal{B}</span> 是自伴变换，<span class="tex-math">\mathcal{C}</span> 是正交变换，<span class="tex-math">\mathcal{B}, \mathcal{C}</span> 都是规范变换．（5 分）</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p><span class="tex-math">\mathcal{A}</span> 可以表示成 <span class="tex-math">V</span> 上三个自伴变换的乘积．</p>
<p><strong>【解答】</strong> 根据正交相似标准形定理，存在正交方阵 <span class="tex-math">P</span>，使得 <span class="tex-math tex-display">P^{-1} C P = \operatorname{diag}\left(\begin{pmatrix} \cos\theta_1 &amp; -\sin\theta_1 \\ \sin\theta_1 &amp; \cos\theta_1 \end{pmatrix}, \cdots, \begin{pmatrix} \cos\theta_s &amp; -\sin\theta_s \\ \sin\theta_s &amp; \cos\theta_s \end{pmatrix}, I, -I\right) \tag*{（5 分）}</span> <span class="tex-math">= S_1 S_2</span>，其中 <span class="tex-math tex-display">S_1 = \operatorname{diag}\left(\begin{pmatrix} -\sin\theta_1 &amp; \cos\theta_1 \\ \cos\theta_1 &amp; \sin\theta_1 \end{pmatrix}, \cdots, \begin{pmatrix} -\sin\theta_s &amp; \cos\theta_s \\ \cos\theta_s &amp; \sin\theta_s \end{pmatrix}, I, -I\right)</span> 和 <span class="tex-math tex-display">S_2 = \operatorname{diag}\left(\begin{pmatrix} 0 &amp; 1 \\ 1 &amp; 0 \end{pmatrix}, \cdots, \begin{pmatrix} 0 &amp; 1 \\ 1 &amp; 0 \end{pmatrix}, I\right)</span> 都是对称方阵．设线性变换 <span class="tex-math">\mathcal{C}_1, \mathcal{C}_2</span> 在 <span class="tex-math">T</span> 下的矩阵分别是 <span class="tex-math">C_1 = P S_1 P^{-1}</span>，<span class="tex-math">C_2 = P S_2 P^{-1}</span>．由 <span class="tex-math">C = C_1 C_2</span>，<span class="tex-math">C_1, C_2</span> 都是对称方阵，得 <span class="tex-math">\mathcal{C} = \mathcal{C}_1 \mathcal{C}_2</span>，<span class="tex-math">\mathcal{C}_1, \mathcal{C}_2</span> 都是自伴变换．故 <span class="tex-math">\mathcal{A} = \mathcal{B}\mathcal{C}_1\mathcal{C}_2</span>．（5 分）</p>
</dd>
</dl>
</div>

## 三、（30 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">G = \bigl\{A \in \mathbb{R}^{3 \times 3} \mid \det(Au, v, w) = \det(u, Av, w),\ \forall u, v, w \in \mathbb{R}^3\bigr\}</span>．</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>证明：若 <span class="tex-math">A \in G</span>，则 <span class="tex-math">\det(Au, v, w) = \det(u, v, Aw)</span>，<span class="tex-math">\forall u, v, w \in \mathbb{R}^3</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\det(Au, v, w) = -\det(Au, w, v) = -\det(u, Aw, v) = \det(u, v, Aw)</span>．（5 分）</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>证明：若 <span class="tex-math">A, B \in G</span>，则 <span class="tex-math">BA = AB \in G</span>．</p>
<p><strong>【解答】</strong> 根据（1），<span class="tex-math">\det(ABu, v, w) = \det(Bu, v, Aw) = \det(u, Bv, Aw) = -\det(Bv, u, Aw) = -\det(ABv, u, w) = \det(u, ABv, w)</span>．故 <span class="tex-math">AB \in G</span>．（5 分）</p>
<p><span class="tex-math">\det(BAu, v, w) = \det(Au, Bv, w) = \det(u, ABv, w) = \det(ABu, v, w) \Rightarrow BA = AB</span>．（5 分）</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>求所有 <span class="tex-math">A \in G</span>．</p>
<p><strong>【解答】</strong> 注意到 <span class="tex-math tex-display">\det(u, v, w) = w_1 u^T \begin{pmatrix} 0 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 1 \\ 0 &amp; -1 &amp; 0 \end{pmatrix} v + w_2 u^T \begin{pmatrix} 0 &amp; 0 &amp; -1 \\ 0 &amp; 0 &amp; 0 \\ 1 &amp; 0 &amp; 0 \end{pmatrix} v + w_3 u^T \begin{pmatrix} 0 &amp; 1 &amp; 0 \\ -1 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 0 \end{pmatrix} v. \tag*{（5 分）}</span> 由 <span class="tex-math">\det(Au, v, w) = \det(u, Av, w)</span>，可得 <span class="tex-math">A^T P_i = P_i A</span>，<span class="tex-math">\forall i = 1, 2, 3</span>．（5 分）</p>
<p>其中 <span class="tex-math">P_1 = E_{23} - E_{32}</span>，<span class="tex-math">P_2 = E_{31} - E_{13}</span>，<span class="tex-math">P_3 = E_{12} - E_{21}</span>．解得 <span class="tex-math">A = a I_3</span>，<span class="tex-math">a \in \mathbb{R}</span>．（5 分）</p>
</dd>
</dl>
</div>
