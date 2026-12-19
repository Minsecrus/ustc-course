---
title: "2023 年春季学期数理统计期中试卷（残卷）及参考解答"
---

# 2023 年春季学期数理统计期中试卷（残卷）及参考解答

<div class="exam-links">

[试题](/math/mathematical-statistics-stat/2023-spring-midterm) / [答案](/math/mathematical-statistics-stat/2023-spring-midterm-answers) / **试题+答案** · [下载 PDF（75 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-statistics-stat/pdf/2023-spring-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-statistics-stat/latex/2023-spring-midterm/2023-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设从总体 <span class="tex-math tex-display">\begin{array}{c|cccc}
    X &amp; 0 &amp; 1 &amp; 2 &amp; 3 \\
    \hline
    \mathbb{P} &amp; 3\theta/4 &amp; \theta/4 &amp; 2\theta &amp; 1 - 3\theta
  \end{array}</span> （其中 <span class="tex-math">0 &lt; \theta &lt; 1/3</span>）中抽取的一个简单样本 <span class="tex-math">X_1, \dots, X_n</span>，试</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>将样本分布表示为指数族自然形式，指出自然参数及自然参数空间。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>求 <span class="tex-math">\theta</span> 的最大似然估计量 <span class="tex-math">\hat{\theta}</span>，其是否为一致最小方差无偏估计？</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>证明 <span class="tex-math">\hat{\theta}</span> 具有相合性和渐近正态性。</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）样本联合密度为 <span class="tex-math tex-display">f(x_1, \cdots, x_n; \theta) = \left(\frac{3\theta}{4}\right)^{n_0} \left(\frac{\theta}{4}\right)^{n_1} \cdot (2\theta)^{n_2} \cdot (1 - 3\theta)^{n_3}</span> 这里 <span class="tex-math">n_i</span> 为 <span class="tex-math">n</span> 个样本中取值为 <span class="tex-math">i</span> 的个数，把样本联合密度写成指数族的形式为 <span class="tex-math tex-display">f(x_1, \cdots, x_n; \theta) = \left(\frac{3}{4}\right)^{n_0} \left(\frac{1}{4}\right)^{n_1} \cdot 2^{n_2} \cdot e^{(n - n_3)\ln\theta + n_3\ln(1 - 3\theta)}</span> 其中 <span class="tex-math tex-display">\begin{align*}
  h(\bm{X}) &amp;= \left(\frac{3}{4}\right)^{n_0} \left(\frac{1}{4}\right)^{n_1} 2^{n_2} \\
  C(\theta) &amp;= e^{n\ln\theta}
\end{align*}</span> 自然参数为 <span class="tex-math">\varphi = \ln\dfrac{1 - 3\theta}{\theta}</span></p>
<p>又 <span class="tex-math">0 &lt; \theta &lt; \frac{1}{3}</span>，则自然参数空间为 <span class="tex-math">\mathbb{R}</span></p>
<p>由因子分解定理和自然参数空间有内点，充分完全统计量为 <span class="tex-math">T(\bm{X}) = n_3</span></p>
<p>（2） <span class="tex-math tex-display">\ln f(x_1, \cdots, x_n; \theta) \propto (n - n_3)\ln\theta + n_3\ln(1 - 3\theta)</span> <span class="exam-errata">（勘误：此处 <span class="tex-math">\propto</span> 实指相差一个与 <span class="tex-math">\theta</span> 无关的加性常数）</span></p>
<p>令 <span class="tex-math tex-display">\frac{\partial \ln f}{\partial \theta} = \frac{n - n_3}{\theta} - \frac{3n_3}{1 - 3\theta} = 0</span> 解得 <span class="tex-math tex-display">\hat{\theta}_{\mathrm{MLE}} = \frac{n - n_3}{3n}</span> 又 <span class="tex-math">n_3 \sim \mathrm{B}(n, 1 - 3\theta)</span> <span class="tex-math tex-display">\mathbb{E}[n_3] = n(1 - 3\theta) \qquad \mathbb{E}\!\left[\hat{\theta}_{\mathrm{MLE}}\right] = \theta</span> 也就是 MLE 为无偏估计量，且它是充分完全统计量的函数，则其为 UMVUE</p>
<p>（3）相合性：</p>
<p>强相合：注意 <span class="tex-math tex-display">n_3 \sim \mathrm{B}(n, 1 - 3\theta)</span> 为 <span class="tex-math">n</span> 个 <span class="tex-math">\mathrm{B}(1, 1 - 3\theta)</span> 的独立和</p>
<p>由 SLLN <span class="tex-math tex-display">\frac{n_3}{n} \xrightarrow{\mathrm{a.s.}} 1 - 3\theta</span> 则 <span class="tex-math tex-display">\frac{n - n_3}{3n} \xrightarrow{\mathrm{a.s.}} \theta</span> 即强相合</p>
<p>弱相合：</p>
<dl class="exam-list">
<dt><span>i.</span></dt>
<dd>
<p>直接由强相合得到</p>
</dd>
<dt><span>ii.</span></dt>
<dd>
<p>由 Chebyshev 不等式 <span class="tex-math tex-display">P\!\left(|\hat{\theta}_{\mathrm{MLE}} - \theta| \ge \epsilon\right) \le \frac{\operatorname{Var}\!\left(\hat{\theta}_{\mathrm{MLE}}\right)}{\epsilon^2}</span> 另一方面 <span class="tex-math tex-display">\begin{align*}
    \operatorname{Var}(\hat{\theta}_{\mathrm{MLE}}) &amp;= \operatorname{Var}\!\left(\frac{n - n_3}{3n}\right) = \operatorname{Var}\!\left(\frac{n_3}{3n}\right) \\
    &amp;= \frac{1}{9n^2}\operatorname{Var}(n_3) = \frac{\theta(1 - 3\theta)}{3n}
\end{align*}</span> 则 <span class="tex-math tex-display">\lim_{n \to \infty} P(|\hat{\theta}_{\mathrm{MLE}} - \theta| \ge \varepsilon) \leqslant \frac{\theta(1 - 3\theta)}{3n\varepsilon^2} \to 0</span> <span class="exam-errata">（勘误：右端仍含 <span class="tex-math">n</span>，应先不取极限再令 <span class="tex-math">n \to \infty</span>，或对右端亦取极限）</span></p>
<p>就说明了弱收敛<span class="exam-errata">（勘误：此处应为“弱相合”）</span></p>
</dd>
</dl>
<p>渐近正态性：</p>
<dl class="exam-list">
<dt><span>i.</span></dt>
<dd>
<p>MLE 的渐近正态性 <span class="tex-math tex-display">\sqrt{n}\!\left(\hat{\theta}_{\mathrm{MLE}} - \theta\right) \xrightarrow{D} N\!\left(0, \frac{1}{I(\theta)}\right)</span> 这里总体（单个样本）的 Fisher 信息量为 <span class="tex-math tex-display">I(\theta) = -\mathbb{E}\!\left[\frac{\partial^2 \ln f(x, \theta)}{\partial \theta^2}\right]</span> 其中 <span class="tex-math">f(x, \theta)</span> 为总体的密度 <span class="tex-math tex-display">\mathbb{E}\!\left[\frac{\partial^2 \ln f(x, \theta)}{\partial \theta^2}\right] = \ln'' f(x = 0, \theta) P(X = 0) + \cdots + \ln'' f(x = 3, \theta) P(X = 3)</span> <span class="exam-errata">（勘误：<span class="tex-math">\ln'' f(x = i, \theta)</span> 指 <span class="tex-math">\left.\frac{\partial^2}{\partial\theta^2}\ln f(x, \theta)\right|_{x=i}</span>）</span></p>
<p>得到 <span class="tex-math tex-display">I(\theta) = \frac{3}{\theta} + \frac{9}{1 - 3\theta}</span> 则 <span class="tex-math tex-display">\sqrt{n}\!\left(\hat{\theta}_{\mathrm{MLE}} - \theta\right) \xrightarrow{D} N\!\left(0, \frac{\theta(1 - 3\theta)}{3}\right)</span></p>
</dd>
<dt><span>ii.</span></dt>
<dd>
<p>CLT <span class="tex-math tex-display">\sqrt{n}\!\left(\frac{n_3}{n} - (1 - 3\theta)\right) \xrightarrow{D} N(0, (1 - 3\theta)3\theta)</span> 则 <span class="tex-math tex-display">\sqrt{n}\!\left(\hat{\theta}_{\mathrm{MLE}} - \theta\right) \xrightarrow{D} N\!\left(0, \frac{\theta(1 - 3\theta)}{3}\right)</span></p>
</dd>
</dl>
</dd>
</dl>
<p>附表：<span class="tex-math">u_{0.025} = 1.960,\ u_{0.05} = 1.645,\ \Phi(1.36) = 0.9131,\ \Phi(1.4) = 0.9192</span>.</p>
</div>
