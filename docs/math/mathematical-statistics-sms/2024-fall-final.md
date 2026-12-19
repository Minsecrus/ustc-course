---
title: "2024 年秋季学期数理统计期末试卷"
---

# 2024 年秋季学期数理统计期末试卷

<div class="exam-links">

[下载 PDF（64 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-statistics-sms/pdf/2024-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-statistics-sms/latex/2024-fall-final/2024-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<p>前两题 20 分，后四题 15 分。</p>
<dl class="exam-list">
<dt><span>问题 1.</span></dt>
<dd>
<p>我们有如下分布族的概率密度函数： <span class="tex-math tex-display">f(x \mid \theta) = \theta^{-1} \mathrm{e}^{-\frac{x-\theta}{\theta}}, \quad x \ge \theta</span> 其中 <span class="tex-math">\theta &gt; 0</span> 为未知参数。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>该分布族是指数族吗？说明理由。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>求出该分布族的一个充分统计量（<span class="tex-math">(X_1, X_2, \dots, X_n)</span> 除外）。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>给出参数 <span class="tex-math">\theta</span> 的矩估计 <span class="tex-math">\hat{\theta}_M</span> 和极大似然估计 <span class="tex-math">\hat{\theta}_L</span>。</p>
</dd>
</dl>
</dd>
<dt><span>问题 2.</span></dt>
<dd>
<p>一家工厂有一个机床，厂家声称该机床一小时至少能生产 <span class="tex-math">20</span> 件产品。为检验其声明是否合理，统计局随机抽样 <span class="tex-math">25</span> 个机床一小时生产的产品数量，得到件数的均值为 <span class="tex-math">17</span>，方差为 <span class="tex-math">S_X^2 = 36</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>设计一假设检验问题，来判断该厂家的声明是否合理。置信水平 <span class="tex-math">0.90</span><span class="exam-note">（注：此处“置信水平 <span class="tex-math">0.90</span>”通常指检验显著性水平 <span class="tex-math">\alpha = 0.10</span>）</span>，需要代入具体数值。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>根据 (a) 中得到的假设检验，求一个 <span class="tex-math">\mu</span> 置信系数为 <span class="tex-math">0.90</span> 的置信上限，同样需要代入具体值。</p>
</dd>
</dl>
</dd>
<dt><span>问题 3.</span></dt>
<dd>
<p>我们有如下分布族的概率密度函数： <span class="tex-math tex-display">f(x \mid \theta) = 2\theta^2 x^{-3}, \quad x &gt; \theta</span> 其中 <span class="tex-math">\theta &gt; 0</span> 为未知参数。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>该分布族是否有充分完全统计量？说明理由。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">X_{(1)}</span> 与 <span class="tex-math">\dfrac{X_{(n)}}{X_{(1)}}</span> 独立吗？请说明理由。</p>
</dd>
</dl>
</dd>
<dt><span>问题 4.</span></dt>
<dd>
<p>我们有如下分布族的概率密度函数： <span class="tex-math tex-display">f(x \mid \theta) = \frac{1}{2\theta} \mathrm{e}^{-\frac{|x|}{\theta}}, \quad -\infty &lt; x &lt; +\infty</span> 其中 <span class="tex-math">\theta &gt; 0</span> 为未知参数。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>求出 <span class="tex-math">\theta</span> 的一个充分完全统计量。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">\eta = \theta + \theta^2</span> 有 UMVUE 吗？说明理由。（提示：Gamma 分布的密度函数）</p>
</dd>
</dl>
</dd>
<dt><span>问题 5.</span></dt>
<dd>
<p>我们有如下分布族的概率密度函数： <span class="tex-math tex-display">f(x \mid \lambda) = 2\sqrt{\frac{\theta}{\pi}}\mathrm{e}^{-\theta x^2}, \quad x &gt; 0</span> <span class="exam-errata">（勘误：原文左侧写作 <span class="tex-math">f(x \mid \lambda)</span>，疑为 <span class="tex-math">f(x \mid \theta)</span>）</span></p>
<p>其中 <span class="tex-math">\theta &gt; 0</span> 为未知参数。求假设检验： <span class="tex-math tex-display">H_0 : \theta \ge 1 \quad \leftrightarrow \quad H_1 : \theta &lt; 1</span> 水平为 <span class="tex-math">\alpha</span> 的似然比检验，并求出对应的功效函数。</p>
</dd>
<dt><span>问题 6.</span></dt>
<dd>
<p>我们有如下分布族的概率密度函数： <span class="tex-math tex-display">f(x \mid \lambda) = \theta x^{\theta - 1}, \quad x &gt; 0</span> <span class="exam-errata">（勘误：原文左侧写作 <span class="tex-math">f(x \mid \lambda)</span>，疑为 <span class="tex-math">f(x \mid \theta)</span>；且定义域写作 <span class="tex-math">x &gt; 0</span>，疑为 <span class="tex-math">0 &lt; x &lt; 1</span>）</span></p>
<p>其中 <span class="tex-math">\theta &gt; 0</span> 为未知参数。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明 <span class="tex-math">-\ln X \sim \mathrm{Exp}(\theta)</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>求假设检验问题： <span class="tex-math tex-display">H_0 : \theta = \frac{1}{2} \quad \leftrightarrow \quad H_1 : \theta &lt; \frac{1}{2}</span> 水平为 <span class="tex-math">\alpha</span> 的 UMPT。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>反转 (b) 中得到的假设检验，给出 <span class="tex-math">\theta</span> 一个置信系数为 <span class="tex-math">1 - \alpha</span> 的置信区间。</p>
</dd>
</dl>
</dd>
</dl>
</div>
