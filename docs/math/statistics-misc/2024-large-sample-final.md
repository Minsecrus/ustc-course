---
title: "2024 年大样本理论期末试卷（回忆版）"
---

# 2024 年大样本理论期末试卷（回忆版）

<div class="exam-links">

[下载 PDF（57 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/statistics-misc/pdf/2024-large-sample-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/statistics-misc/latex/2024-large-sample-final/2024-large-sample-final.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>一、</strong>（<span class="tex-math">25'</span>）设 <span class="tex-math">Y</span> 服从非中心卡方分布 <span class="tex-math">\chi_r^2(\lambda)</span>。（出处：Chap 10 Ex 2）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">EY</span> 和 <span class="tex-math">\operatorname{Var}Y</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\dfrac{Y - EY}{\sqrt{\operatorname{Var}Y}}</span> 的渐近分布。</p>
</dd>
</dl>
<p><strong>二、</strong>（<span class="tex-math">15'</span>）设 <span class="tex-math">X</span> 是 <span class="tex-math">[a, b]</span> 上的有界变量，<span class="tex-math">EX = \mu</span>。令 <span class="tex-math">\phi(\lambda) = \log(E e^{\lambda X})</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证：<span class="tex-math">\phi(0) = 0</span>，<span class="tex-math">\phi'(0) = \mu</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求证 <span class="tex-math">\phi''(\lambda) = E_\lambda[X^2] - (E_\lambda[X])^2</span>，其中 <span class="tex-math">E_\lambda[X] = \dfrac{E[X e^{\lambda X}]}{E[e^{\lambda X}]}</span>。<br />
<span>（回忆者注：原试卷定义似乎是 <span class="tex-math">E_\lambda[f(X)]</span>，总之不影响理解。）</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求证 <span class="tex-math">E[\exp(\lambda(X - \mu))] \le \exp\!\left\{-\dfrac{1}{2}\mu^2\sigma^2\right\}</span>，其中 <span class="tex-math">\sigma = \dfrac{b - a}{2}</span>。<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a></p>
</dd>
</dl>
<p><strong>三、</strong>（<span class="tex-math">25'</span>）令 <span class="tex-math">X_1, X_2, \cdots</span> <span class="tex-math">\mathrm{i.i.d.}</span>，均值为 <span class="tex-math">\mu</span>，方差为 <span class="tex-math">\sigma^2</span>。（出处：Chap 11 Ex 4）</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>求 <span class="tex-math">\bar{X}_n = \dfrac{1}{n}\displaystyle\sum_{i=1}^{n} X_i</span> 和 <span class="tex-math">\bar{Z}_n = \dfrac{1}{n}\displaystyle\sum_{i=1}^{n} X_i X_{i+1}</span> 的联合分布。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>求 <span class="tex-math">\bar{Z}_n - \bar{X}_n^2</span> 的联合分布<a href="#fn2" class="footnote-ref" id="fnref2" role="doc-noteref"><sup>2</sup></a>。</p>
</dd>
</dl>
<p><strong>四、</strong>（<span class="tex-math">20'</span>）Cauchy 分布 <span class="tex-math">\mathcal{C}(\mu, \sigma)</span>：<span class="tex-math">f(x) = \dfrac{1}{\pi\sigma} \cdot \dfrac{1}{1 + \left(\dfrac{x - \mu}{\sigma}\right)^2}</span>。<span class="tex-math">X_1, \cdots, X_n</span> <span class="tex-math">\mathrm{i.i.d.} \sim f(x)</span>。<br />
（出处：Chap 13 Eg. 2）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求样本中位数 <span class="tex-math">m_n</span> 的渐近分布。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\dfrac{X_{(\frac{3}{4}n)} - X_{(\frac{n}{4})}}{2} - \sigma</span> 的渐近分布。</p>
</dd>
</dl>
<p><strong>五、</strong>（<span class="tex-math">15'</span>）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">X_{(1)} &lt; X_{(2)} &lt; \cdots &lt; X_{(n)}</span>，<span class="tex-math">Y_{(1)} &lt; Y_{(2)} &lt; \cdots &lt; Y_{(n)}</span>。求证： <span class="tex-math tex-display">|X_{(k)} - Y_{(k)}| \le \|X - Y\|_2, \qquad k = 1, \cdots, n.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">X \sim N(0,1)</span>，求证： <span class="tex-math tex-display">P\bigl[\,|X_{(k)} - E(X_{(k)})| \ge \delta\,\bigr] \le 2\exp\!\left\{-\frac{\delta^2}{2}\right\}.</span></p>
</dd>
</dl>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>第 (3) 问不等式右端原件手写为 <span class="tex-math">\exp\{-\frac{1}{2}\mu^2\sigma^2\}</span>；按 Hoeffding 引理，右端应为 <span class="tex-math">\exp\{\frac{1}{2}\lambda^2\sigma^2\}</span>。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn2"><p>原件手写如此；对照教材 Chap 11 Ex 4，(a)、(b) 两问分别求联合渐近分布与渐近分布。<a href="#fnref2" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
