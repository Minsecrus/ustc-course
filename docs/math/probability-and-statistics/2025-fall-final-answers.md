---
title: "2025 年秋季学期概率论与数理统计期末试卷参考解答"
---

# 2025 年秋季学期概率论与数理统计期末试卷参考解答

<div class="exam-links">

[试题](/math/probability-and-statistics/2025-fall-final) / **答案** / [试题+答案](/math/probability-and-statistics/2025-fall-final-with-answers) · [下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2025-fall-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2025-fall-final/2025-fall-final.tex)

</div>

## 一、（30 分，每小题 3 分）填空题或单选题，答案可以直接写在试卷上。

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1}{3}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>A。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>C。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">5</span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">2\ln 2</span>。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math">0.683</span>。</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p><span class="tex-math">1</span>。</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p>C。</p>
</dd>
<dt><span>(9)</span></dt>
<dd>
<p>B。</p>
</dd>
<dt><span>(10)</span></dt>
<dd>
<p>A。</p>
</dd>
</dl>
</div>

## 二、（18 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="exam-note">（注：本大题每小题 6 分。密度函数的取值范围遗漏或者不正确，每处扣 1 分，共 4 处。）</span></p>
<p>随机变量 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 的边缘密度函数分别为 <span class="tex-math tex-display">\begin{align*}
f_X(x) &amp;= \int_{x}^{\infty} \mathrm{e}^{-y} \,\mathrm{d}y = \mathrm{e}^{-x}, \quad x &gt; 0; \\
f_Y(y) &amp;= \int_{0}^{y} \mathrm{e}^{-y} \,\mathrm{d}x = y\mathrm{e}^{-y}, \quad y &gt; 0.
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由题目条件及（1），所求条件密度函数分别为 <span class="tex-math tex-display">\begin{align*}
f_{X|Y}(x|y) &amp;= \frac{\mathrm{e}^{-y}}{y\mathrm{e}^{-y}} = \frac{1}{y}, \quad 0 &lt; x &lt; y; \\
f_{Y|X}(y|x) &amp;= \frac{\mathrm{e}^{-y}}{\mathrm{e}^{-x}} = \mathrm{e}^{x-y}, \quad y &gt; x.
\end{align*}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>根据相关概率密度函数可分别算得 <span class="tex-math tex-display">\mathrm{E}X = 1, \quad \mathrm{E}Y = 2, \quad \operatorname{Var}(X) = 1, \quad \operatorname{Var}(Y) = 2, \quad \mathrm{E}[XY] = 3.</span> 故可得 <span class="tex-math">\operatorname{Cov}(X, Y) = 1</span> 及 <span class="tex-math">\rho_{X,Y} = \sqrt{2}/2</span>。</p>
</dd>
</dl>
</div>

## 三、（16 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="exam-note">（注：第（1）小题 10 分，第（2）小题 6 分。注意（1）中的变量取值范围，若遗漏或者不正确，扣 2 分。）</span></p>
<p>设变换 <span class="tex-math">u = x</span>，<span class="tex-math">v = xy</span>，<span class="tex-math">w = xyz</span>，则 <span class="tex-math">0 &lt; w &lt; v &lt; u &lt; 1</span> 且反解可得 <span class="tex-math tex-display">x = u, \quad y = \frac{v}{u}, \quad z = \frac{w}{v}.</span> 那么，对应的 Jacobi 行列式为 <span class="tex-math tex-display">J = \begin{vmatrix}
1 &amp; 0 &amp; 0 \\[4pt]
-\dfrac{v}{u^2} &amp; \dfrac{1}{u} &amp; 0 \\[8pt]
0 &amp; -\dfrac{w}{v^2} &amp; \dfrac{1}{v}
\end{vmatrix} = \frac{1}{uv}.</span> 从而，由密度变换公式可得 <span class="tex-math tex-display">g(u, v, w) = 8w \cdot \frac{1}{uv} = \frac{8w}{uv}, \quad 0 &lt; w &lt; v &lt; u &lt; 1.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>不独立。无需计算各自边缘密度函数，由上述联合密度函数 <span class="tex-math">g(u, v, w)</span> 不可分离变量即知该结论（主要受变量的取值范围影响）。</p>
</dd>
</dl>
</div>

## 四、（24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="exam-note">（注：本大题每小题 6 分。）</span></p>
<p>以 <span class="tex-math">X_1, X_2, \ldots, X_n</span> 表示这 <span class="tex-math">n</span> 个元件的工作寿命，则它们为来自总体 <span class="tex-math">\mathrm{Exp}(1/\theta)</span> 的一组简单随机样本，且当 <span class="tex-math">k = 1</span> 时，<span class="tex-math">T = \min\{X_1, X_2, \ldots, X_n\}</span>。从而由指数分布的性质，可知统计量 <span class="tex-math">T \sim \mathrm{Exp}(n/\theta)</span>，故 <span class="tex-math">\mathrm{E}T = \theta/n</span>。由此即知 <span class="tex-math">a = n</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由似然函数 <span class="tex-math">L(\theta)</span> 可得对数似然函数为 <span class="tex-math tex-display">l(\theta) = -k\ln\theta - \frac{1}{\theta} \left[ \sum_{i=1}^{k} t_i + (n - k)t_k \right].</span> 令 <span class="tex-math tex-display">\frac{\mathrm{d}}{\mathrm{d}\theta} l(\theta) = -\frac{k}{\theta} + \frac{1}{\theta^2} \left[ \sum_{i=1}^{k} t_i + (n - k)t_k \right] = 0,</span> 即可解得 <span class="tex-math">\theta</span> 的最大似然估计量为 <span class="tex-math">\hat{\theta}_L = \frac{1}{k}\bigl[\sum_{i=1}^{k} t_i + (n - k)t_k\bigr]</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>由指数分布的无记忆性及（1）中结论可知，对任意 <span class="tex-math">1 \le i \le n</span>，随机变量 <span class="tex-math">t_i</span> 可以表示成 <span class="tex-math">i</span> 个独立指数变量的和，且各自期望分别为 <span class="tex-math">\frac{\theta}{n}, \frac{\theta}{n-1}, \cdots, \frac{\theta}{n-i+1}</span>，即 <span class="tex-math">t_i</span> 的期望为 <span class="tex-math">\mathrm{E}[t_i] = \sum_{j=1}^{i} \frac{\theta}{n - j + 1}</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>由（2）和（3）的结果可知， <span class="tex-math tex-display">\mathrm{E}[\hat{\theta}_L] = \frac{1}{k} \left[ \sum_{i=1}^{k} \sum_{j=1}^{i} \frac{\theta}{n - j + 1} + (n - k) \sum_{j=1}^{k} \frac{\theta}{n - j + 1} \right] = \theta,</span> 即 <span class="tex-math">\hat{\theta}_L</span> 为 <span class="tex-math">\theta</span> 的一个无偏估计量。</p>
</dd>
</dl>
</div>

## 五、（12 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="exam-note">（注：本大题每小题 6 分。已知 <span class="tex-math">n_A = 16</span>，<span class="tex-math">\bar{x}_A = 92.5</span>，<span class="tex-math">s_A^2 = 4.0</span>；<span class="tex-math">n_B = 20</span>，<span class="tex-math">\bar{x}_B = 93.2</span>，<span class="tex-math">s_B^2 = 2.5</span>。）</span></p>
<p>考虑假设检验问题：<span class="tex-math">H_{01} : \sigma_A^2 = \sigma_B^2 \longleftrightarrow H_{11} : \sigma_A^2 \neq \sigma_B^2</span>。由于检验统计量满足 <span class="tex-math tex-display">\frac{1}{2.773} = \frac{1}{F_{19,15}(0.025)} = F_{15,19}(0.975) &lt; \frac{s_A^2}{s_B^2} = \frac{4.0}{2.5} = 1.6 &lt; F_{15,19}(0.025) = 2.617,</span> 故我们接受 <span class="tex-math">H_{01}</span>，即可以认为两种催化剂生产的化合物纯度方差相等。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>考虑假设检验问题：<span class="tex-math">H_{02} : \mu_A = \mu_B \longleftrightarrow H_{12} : \mu_A \neq \mu_B</span>。计算混合方差可得 <span class="tex-math tex-display">s_T^2 = \frac{(n_A - 1)s_A^2 + (n_B - 1)s_B^2}{n_A + n_B - 2} = \frac{107.5}{34} \approx 3.1618.</span> 由于 <span class="tex-math">t</span> 统计量满足 <span class="tex-math tex-display">|t| = \frac{|\bar{x}_A - \bar{x}_B|}{s_T \sqrt{\dfrac{1}{n_A} + \dfrac{1}{n_B}}} = \frac{|92.5 - 93.2|}{\sqrt{3.1618} \cdot \sqrt{\dfrac{1}{16} + \dfrac{1}{20}}} = 1.174 &lt; t_{34}(0.025) = 2.032,</span> 故我们也不能拒绝 <span class="tex-math">H_{02}</span>，可认为两种催化剂生产的化合物平均纯度无显著差异。</p>
</dd>
</dl>
<p><strong>附录</strong>标准正态分布函数：<span class="tex-math">\Phi(1) = 0.8413</span></p>
<p>上分位数：<span class="tex-math">t_{34}(0.05) = 1.697</span><span class="exam-errata">（勘误：实为 <span class="tex-math">1.691</span>，<span class="tex-math">1.697</span> 系 <span class="tex-math">t_{30}(0.05)</span> 的数值；本题双侧检验不使用该分位数）</span>，<span class="tex-math">t_{34}(0.025) = 2.032</span>，<span class="tex-math">F_{15,19}(0.025) = 2.617</span>，<span class="tex-math">F_{15,19}(0.05) = 2.234</span>，<span class="tex-math">F_{19,15}(0.05) = 2.340</span>，<span class="tex-math">F_{19,15}(0.025) = 2.773</span></p>
</div>
