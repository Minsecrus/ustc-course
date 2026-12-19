---
title: "2018 年秋季学期数理统计期中试卷"
---

# 2018 年秋季学期数理统计期中试卷

<div class="exam-links">

[下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-statistics-sms/pdf/2018-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-statistics-sms/latex/2018-fall-midterm/2018-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p><span><strong>Mathematical Statistics 18mid</strong></span></p>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">X_1, \dots, X_n \text{ i.i.d.} \sim \mathrm{Exp}(\lambda)</span>，<span class="tex-math">\lambda &gt; 0</span>，总体密度函数如下 <span class="tex-math tex-display">f(x) = \lambda e^{-\lambda x}, \quad x &gt; 0.</span></p>
<dl class="exam-list">
<dt><span>a)</span></dt>
<dd>
<p>（10分）若已知 <span class="tex-math">\lambda = 1</span>，则样本容量 <span class="tex-math">n</span> 至少多大，才能使概率 <span class="tex-math">\mathbb{P}(X_{(1)} &lt; 0.1) \ge 0.95</span>？这里 <span class="tex-math">X_{(1)}</span> 是样本 <span class="tex-math">X_1, \dots, X_n</span> 极小值；</p>
</dd>
<dt><span>b)</span></dt>
<dd>
<p>（5分）证明：样本均值 <span class="tex-math">\bar{X} \sim \mathrm{Gamma}(n, n\lambda)</span>。注：<span class="tex-math">\mathrm{Gamma}(\alpha, \beta)</span> 的密度函数为 <span class="tex-math tex-display">f(x) = \frac{\beta^\alpha}{\Gamma(\alpha)} x^{\alpha - 1} e^{-\beta x}, \quad x &gt; 0.</span></p>
</dd>
<dt><span>c)</span></dt>
<dd>
<p>（10分）求 <span class="tex-math">\lambda</span> 的一个矩估计 <span class="tex-math">\hat{\lambda}_{\mathrm{MOM}}</span>，并依此给出当 <span class="tex-math">n = 10, \lambda = 0.05</span> 时概率 <span class="tex-math">\mathbb{P}(\hat{\lambda}_{\mathrm{MOM}} &gt; 0.065)</span> 的值（提示：<span class="tex-math">\mathrm{Gamma}\!\left(\dfrac{n}{2}, \dfrac{1}{2}\right) = \chi_n^2</span>）。</p>
</dd>
<dt><span>d)</span></dt>
<dd>
<p>（5分）请给出 <span class="tex-math">\lambda</span> 的一个充分完全统计量，说明理由；</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">X_1, \dots, X_n \text{ i.i.d.} \sim \mathcal{N}(\mu, \sigma^2)</span>，又有 <span class="tex-math">X_{n+1} \sim \mathcal{N}(\mu, \sigma^2)</span> 且与 <span class="tex-math">X_1, \dots, X_n</span> 独立。<span class="tex-math">\mu \in \mathbb{R}, \sigma^2 &gt; 0</span> 均未知，求统计量 <span class="tex-math">\dfrac{X_{n+1} - \bar{X}}{S}\sqrt{\dfrac{n}{n+1}}</span> 的分布？这里 <span class="tex-math">\bar{X}</span> 和 <span class="tex-math">S^2</span> 分别是 <span class="tex-math">X_1, \dots, X_n</span> 的样本均值和样本方差。进一步，若已知样本容量 <span class="tex-math">n = 8</span>，<span class="tex-math">\bar{X} = 1</span>，<span class="tex-math">S^2 = 16</span>，求新样本 <span class="tex-math">X_{n+1} &gt; 7</span> 的概率？</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">X_1, \dots, X_n \text{ i.i.d.} \sim \mathcal{N}(\theta, \theta^2)</span>，<span class="tex-math">\theta &gt; 0</span>，证明 <span class="tex-math">(\bar{X}, S^2)</span> 是 <span class="tex-math">\theta</span> 的充分统计量。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">X_1, \dots, X_n</span> 是从具有下列概率密度函数 <span class="tex-math">f(x)</span> 的总体中抽取的简单样本， <span class="tex-math tex-display">f(x) =
    \begin{cases}
      c(\theta)\exp\!\left\{-\dfrac{x^2}{2}\right\}, &amp; |x| &lt; \theta, \\[1ex]
      0, &amp; \text{其它},
    \end{cases}</span> 其中 <span class="tex-math">\theta &gt; 0</span>。</p>
<dl class="exam-list">
<dt><span>a)</span></dt>
<dd>
<p>（10分）请给出 <span class="tex-math">\theta</span> 的一个极小充分统计量，说明理由；</p>
</dd>
<dt><span>b)</span></dt>
<dd>
<p>（5分）请给出 <span class="tex-math">\theta</span> 的极大似然估计。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">X_1, \dots, X_n \text{ i.i.d.} \sim \mathrm{Bernoulli}(p)</span>，总体概率质量函数 <span class="tex-math">\mathbb{P}(X = 1) = p</span>，<span class="tex-math">\mathbb{P}(X = 0) = 1 - p</span>，求极差 <span class="tex-math">R_n = X_{(n)} - X_{(1)}</span> 的期望 <span class="tex-math">\mathbb{E}R_n</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">X_1, \dots, X_n</span> 是从具有负二项分布的总体中抽取的简单样本，具体概率质量函数如下， <span class="tex-math tex-display">\mathbb{P}_\theta(X = x) = (x - 1)\theta^{2}(1 - \theta)^{x - 2}, \quad x = 2, 3, \dots</span> <span class="exam-note">（注：原卷印刷此处 <span class="tex-math">\theta</span> 的指数被红笔划去并手写更正为 <span class="tex-math">2</span>。）</span>而成功概率 <span class="tex-math">\theta</span> 服从具有如下密度函数 <span class="tex-math">\pi(\theta)</span> 的先验分布 <span class="tex-math tex-display">\pi(\theta) = 6\theta(1 - \theta), \quad 0 &lt; \theta &lt; 1.</span> 求 <span class="tex-math">\theta</span> 的后验分布 <span class="tex-math">\pi(\theta \mid \vec{x})</span> 及其 Bayes 估计 <span class="tex-math">\hat{\theta}_B</span>；</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（15分）设 <span class="tex-math">X_1, \dots, X_n</span> 是从具有如下密度函数的总体中抽取的简单样本， <span class="tex-math tex-display">f(x) = \frac{2}{\delta^2} x, \quad 0 &lt; x &lt; \delta.</span> 证明：<span class="tex-math">\dfrac{X_{(1)}}{X_{(n)}}</span> 与 <span class="tex-math">X_{(n)}</span> 独立。</p>
</dd>
</dl>
</div>
