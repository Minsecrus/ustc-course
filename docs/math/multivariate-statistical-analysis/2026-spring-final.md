---
title: "2026 年春季学期多元统计分析（A）期末试卷（回忆版）"
---

# 2026 年春季学期多元统计分析（A）期末试卷（回忆版）

<div class="exam-links">

[下载 PDF（72 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/multivariate-statistical-analysis/pdf/2026-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/multivariate-statistical-analysis/latex/2026-spring-final/2026-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>对于五个变量的相关系数矩阵 <span class="tex-math">R</span>，做单因子模型因子分析得到 <span class="tex-math">L \in \mathbb{R}^{5 \times 1}</span>，即 <span class="tex-math tex-display">X = Lg + \varepsilon, \quad \operatorname{Var}(g) = 1, \quad \operatorname{Cov}(g, \varepsilon) = 0, \quad \operatorname{Var}(\varepsilon) = \Psi \text{ 为对角阵.}</span> 且 <span class="tex-math">R</span>、<span class="tex-math">L</span> 给出了具体数值。<span class="exam-recall-note">（回忆版注：原回忆版未给出 <span class="tex-math">R</span>、<span class="tex-math">L</span> 的具体数值以及第 (3) 小问中 <span class="tex-math">i, j, k</span> 的具体下标。）</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对于得到的单因子 <span class="tex-math">g</span>，解释其意义；因子 <span class="tex-math">g</span> 与哪个变量的相关系数最大？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求特殊方差。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求变量 <span class="tex-math">i</span> 分别与变量 <span class="tex-math">j</span> 和 <span class="tex-math">k</span> 的相关系数的拟合值，并比较哪个误差更小。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>给出距离矩阵 <span class="tex-math">D</span>。<span class="exam-recall-note">（回忆版注：原回忆版未给出距离矩阵 <span class="tex-math">D</span> 的具体数值。）</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">D</span> 是欧氏距离矩阵吗？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>用完全连接法进行层次聚类，画出树状图。</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>设 <span class="tex-math">X = (X_1, \dots, X_3)^\top</span>，且 <span class="tex-math">\Sigma = \operatorname{Var}(X)</span> 为 <span class="tex-math tex-display">\Sigma = \begin{pmatrix}
1 + \sigma^2 &amp; 1 &amp; 1 \\
1 &amp; 1 + \sigma^2 &amp; 1 \\
1 &amp; 1 &amp; 1 + \sigma^2
\end{pmatrix}, \quad \sigma^2 &gt; 0.</span> 求第一主成分及其解释的方差比例。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 有 SVD 为 <span class="tex-math">A = U\Sigma V^\top</span>，其中 <span class="tex-math">u_1</span> 为 <span class="tex-math">U</span> 的第一列，<span class="tex-math">v_1</span> 为 <span class="tex-math">V</span> 的第一列，<span class="tex-math">\sigma_1</span> 为 <span class="tex-math">A</span> 的最大奇异值。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math tex-display">\max_{\|u\| = \|v\| = 1} u^\top A v = \sigma_1,</span> 且当 <span class="tex-math">u = u_1</span>、<span class="tex-math">v = v_1</span> 时取到最大值。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">A = (a_{ij})_{n \times n}</span>，<span class="tex-math">a_{ij} &gt; 0</span>，求证：<span class="tex-math">a_{ij} \le \sigma_1</span>，且 <span class="tex-math">u_1</span> 与 <span class="tex-math">v_1</span> 的非零分量同号。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求证 <span class="tex-math tex-display">\left| \sum_{i,j} a_{ij}(u_i - v_j)^2 \right| \le 2\sigma_1, \quad \text{其中 } \|u\| = \|v\| = 1.</span> <span class="exam-recall-note">（回忆版注：原回忆版此处写为 <span class="tex-math">a_{ij}(u_i - v_j)^2</span> 及 <span class="tex-math">\le 2\sigma_1</span>，一般情形下疑有回忆笔误或漏条件（例如取全 <span class="tex-math">1</span> 矩阵 <span class="tex-math">A</span> 与 <span class="tex-math">u = -v = \frac{1}{\sqrt{n}}\mathbf{1}</span> 时左端为 <span class="tex-math">4n = 4\sigma_1</span>）。）</span></p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对 <span class="tex-math">W \sim W_p(m, I_p)</span>，求证 <span class="tex-math tex-display">\frac{\sum_{i=1}^p \sum_{j=1}^p W_{ij}}{p} \sim \chi_m^2.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">z \sim N_p(0, I_p)</span>，<span class="tex-math">W \sim W_p(m, I_p)</span>，且 <span class="tex-math">W \mathrel{\perp\!\!\!\perp} z</span>，求证 <span class="tex-math tex-display">z^\top z + \frac{z^\top W z}{z^\top z} \sim \chi_{m+p}^2.</span></p>
</dd>
</dl>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>已知：若 <span class="tex-math">X \sim \chi_\alpha^2</span>，<span class="tex-math">Y \sim \chi_\beta^2</span>，且 <span class="tex-math">X \mathrel{\perp\!\!\!\perp} Y</span>，则 <span class="tex-math tex-display">\frac{X}{X + Y} \sim \operatorname{Beta}\!\left(\frac{\alpha}{2}, \frac{\beta}{2}\right).</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">X = (X_1, \dots, X_n)^\top</span> 服从球对称分布。求证 <span class="tex-math tex-display">Y_k = \frac{X_1^2 + \dots + X_k^2}{X_1^2 + \dots + X_n^2} \sim \operatorname{Beta}\!\left(\frac{k}{2}, \frac{n - k}{2}\right),</span> 且 <span class="tex-math">Y_k \mathrel{\perp\!\!\!\perp} X_1^2 + \dots + X_n^2</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为对称幂等矩阵，<span class="tex-math">r(A) = n - 1</span>。<span class="tex-math">Z_1, \dots, Z_n \stackrel{\mathrm{i.i.d.}}{\sim} N_p(0, I_p)</span>，并令 <span class="tex-math tex-display">Z = (Z_1, \dots, Z_n)^\top.</span> 求证 <span class="tex-math tex-display">\frac{\det(Z^\top A Z)}{\det(Z^\top Z)} \sim \operatorname{Beta}\!\left(\frac{n - p}{2}, \frac{p}{2}\right).</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
