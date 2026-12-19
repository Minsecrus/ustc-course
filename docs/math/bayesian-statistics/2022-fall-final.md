---
title: "2022 年秋季学期贝叶斯分析期末试卷"
---

# 2022 年秋季学期贝叶斯分析期末试卷

<div class="exam-links">

[下载 PDF（69 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/bayesian-statistics/pdf/2022-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/bayesian-statistics/latex/2022-fall-final/2022-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">X = (X_1, \dots, X_n)</span> 为来自正态分布 <span class="tex-math">N(\theta, \sigma^2)</span> 的简单样本，试求：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">(\theta, \sigma)</span> 相互独立时的无信息先验；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">(\theta, \sigma)</span> 不相互独立时的无信息先验；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">(\theta, \sigma)</span> 的共轭先验。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">X_1, \dots, X_n</span> 为来自二项总体 <span class="tex-math">B(1, \theta)</span> 的简单样本，先验分布 <span class="tex-math">\pi</span> 为 <span class="tex-math">\operatorname{Beta}(a, b)</span>，即 <span class="tex-math">\pi(\theta) = \frac{1}{B(a, b)}\theta^{a-1}(1 - \theta)^{b-1}</span>。试</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求后验均值估计 <span class="tex-math">\hat{\theta}</span>，说明此估计相比于最大似然估计的合理性。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\theta</span> 的 <span class="tex-math">1 - \alpha</span> 最大后验密度（HPD）可信区间。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明 <span class="tex-math">\hat{\theta}</span> 具有后验渐近正态性。<span class="exam-errata">（勘误：此处“后验渐近正态性”通常指 <span class="tex-math">\theta</span> 的后验分布具有渐近正态性，或指 <span class="tex-math">\hat{\theta}</span> 的渐近正态性）</span></p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">X_1, \dots, X_n</span> 为来自 <span class="tex-math">N(\theta, 1)</span> 的简单样本，考虑假设检验问题 <span class="tex-math">H_0 : \theta = 0 \leftrightarrow H_1 : \theta \neq 0</span>。假定 <span class="tex-math">\theta</span> 的先验密度为 <span class="tex-math tex-display">\pi(\theta) = \begin{cases}
\dfrac{1}{2}, &amp; \theta = 0 \\[6pt]
\dfrac{1}{4}\mathrm{e}^{-|\theta|}, &amp; \theta \neq 0
\end{cases}</span> 试</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求假设 <span class="tex-math">H_0</span> 成立的后验概率，以及检验问题的贝叶斯因子。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>记决策 <span class="tex-math">a_0</span> 表示接受 <span class="tex-math">H_0</span>，<span class="tex-math">a_1</span> 表示接受 <span class="tex-math">H_1</span>，两个决策的损失函数为 <span class="tex-math tex-display">L(\theta, a_0) = \begin{cases}
0, &amp; \theta = 0, \\
1, &amp; \theta \neq 0.
\end{cases}
\qquad
L(\theta, a_1) = \begin{cases}
2, &amp; \theta = 0, \\
0, &amp; \theta \neq 0.
\end{cases}</span> 求此时检验问题的贝叶斯解。</p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">X_1, \dots, X_n</span> 为来自 <span class="tex-math">N(\theta, 1)</span> 的简单样本，<span class="tex-math">\theta</span> 的先验分布为 <span class="tex-math">N(0, \tau^2)</span>。考虑假设检验问题 <span class="tex-math">H_0 : \theta \le 0 \leftrightarrow H_1 : \theta &gt; 0</span>。损失函数取为 0–1 损失。则</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求贝叶斯决策 <span class="tex-math">\delta</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明贝叶斯风险 <span class="tex-math">R_\pi(\delta)</span> 为 <span class="tex-math tex-display">R_\pi(\delta) = 2 \int_{\theta &gt; 0} \Phi(-\sqrt{n}\theta)\pi(\theta)\,\mathrm{d}\theta</span> 其中 <span class="tex-math">\pi(\cdot)</span> 表示 <span class="tex-math">\theta</span> 的先验分布 <span class="tex-math">N(0, \tau^2)</span> 的密度。</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（25 分）考虑回归模型 <span class="tex-math tex-display">y_i = \beta_1 x_{i1} + \cdots + \beta_p x_{ip} + e_i = x_i' \beta + e_i, \quad i = 1, \dots, n</span> 其中 <span class="tex-math">\sum_{i=1}^n y_i = 0</span>，<span class="tex-math">\sum_{i=1}^n x_{ij} = 0</span>，<span class="tex-math">\sum_{i=1}^n x_{ij}^2 = n</span>，<span class="tex-math">j = 1, \dots, p</span>。<span class="tex-math">e_1, \dots, e_n</span> 为独立同分布的 <span class="tex-math">N(0, \sigma^2)</span> 误差。假设 <span class="tex-math">\beta = (\beta_1, \dots, \beta_p)</span> 是可交换的参数，有如下 Spike-and-slab 分层先验： <span class="tex-math tex-display">\begin{align*}
\beta_j \mid \gamma, \tau^2 &amp;\sim \gamma N(0, \tau^2 \sigma^2) + (1 - \gamma) N(0, 0.0001) \\
\tau^2 &amp;\sim IG(0.5, 0.5), \quad \text{for } j = 1, \dots, p \\
\sigma^2 &amp;\sim IG(0.5, 0.5) \\
\gamma &amp;\sim B(1, \pi_0)
\end{align*}</span> <span class="exam-errata">（勘误：原文写为 <span class="tex-math">\beta_j \mid \gamma, \tau^2</span> 且 <span class="tex-math">\tau^2 \sim IG(0.5, 0.5),\ \text{for } j = 1, \dots, p</span>，右端含 <span class="tex-math">\sigma^2</span> 且 <span class="tex-math">\tau^2</span>、<span class="tex-math">\gamma</span> 未标下标 <span class="tex-math">j</span>（疑指 <span class="tex-math">\beta_j \mid \gamma, \tau^2, \sigma^2</span>，且 <span class="tex-math">\tau^2</span> 或应为 <span class="tex-math">\tau_j^2</span>，或为公共超参数时无需 <span class="tex-math">\text{for } j = 1, \dots, p</span>））</span>其中 <span class="tex-math">IG(a, b)</span> 表示逆伽马分布，密度为 <span class="tex-math">\frac{b^a}{\Gamma(a)} x^{-a-1} \exp\!\left(-\frac{b}{x}\right)</span>。试</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出参数 <span class="tex-math">\beta, \sigma^2, \gamma, \tau^2</span> 的全条件分布。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出 WinBUGS 程序代码。</p>
</dd>
</dl>
</dd>
</dl>
</div>
