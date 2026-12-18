---
title: "2024 年春季学期数理统计期中试卷"
---

# 2024 年春季学期数理统计期中试卷

<div class="exam-links">

**试题** / [答案](/math/mathematical-statistics-stat/2024-spring-midterm-answers) / [试题+答案](/math/mathematical-statistics-stat/2024-spring-midterm-with-answers) · [下载 PDF（58 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-statistics-stat/pdf/2024-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-statistics-stat/latex/2024-spring-midterm/2024-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span><strong>一、</strong></span></dt>
<dd>
<p><strong>（20分）</strong> 设从总体 <span class="tex-math tex-display">
  \begin{array}{c|ccc}
    \mathrm{X} &amp; 0 &amp; 1 &amp; 2 \\ \hline
    P &amp; (1 - \theta)/3 &amp; 1/3 &amp; (1 + \theta)/3
  \end{array}</span> （其中 <span class="tex-math">-1 &lt; \theta &lt; 1</span> 为未知参数）中抽取的一个简单样本 <span class="tex-math">X_1, \dots, X_n</span>，试</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\theta</span> 的充分统计量，其是否为完全统计量？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\theta</span> 的矩估计 <span class="tex-math">\tilde{\theta}</span> 和最大似然估计 <span class="tex-math">\hat{\theta}</span>，是否为无偏估计？</p>
</dd>
</dl>
</dd>
<dt><span><strong>二、</strong></span></dt>
<dd>
<p><strong>（20分）</strong> 一个移动通讯公司随机抽取了其 <span class="tex-math">900</span> 个包月客户，计算得知他们一个月平均使用时间是 <span class="tex-math">220</span> 分钟，样本标准差是 <span class="tex-math">90</span> 分钟。假设使用时间服从正态分布。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求包月客户平均使用时间和标准差的 <span class="tex-math">95\%</span> 置信区间，并解释所得区间的含义。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>如果要求客户平均使用时间的 <span class="tex-math">95\%</span> 置信区间的长度不超过 <span class="tex-math">5</span> 分钟，应至少抽取多少个客户？该公司的抽样规模是否满足要求？</p>
</dd>
</dl>
</dd>
<dt><span><strong>三、</strong></span></dt>
<dd>
<p><strong>（20分）</strong> 下表统计了某铁路局 <span class="tex-math">122</span> 个扳道员五年内由于操作失误引起的严重事故情况，其中 <span class="tex-math">r</span> 表示一扳道员某五年内引起严重事故的次数，<span class="tex-math">s</span> 表示扳道员人数。假设扳道员由于操作失误在五年内所引起的严重事故的次数服从 Poisson 分布。求</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">r</span></th>
<th style="text-align: center;"><span class="tex-math">0</span></th>
<th style="text-align: center;"><span class="tex-math">1</span></th>
<th style="text-align: center;"><span class="tex-math">2</span></th>
<th style="text-align: center;"><span class="tex-math">3</span></th>
<th style="text-align: center;"><span class="tex-math">4</span></th>
<th style="text-align: center;"><span class="tex-math">5</span></th>
<th style="text-align: center;"><span class="tex-math">\ge 6</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">s</span></td>
<td style="text-align: center;"><span class="tex-math">44</span></td>
<td style="text-align: center;"><span class="tex-math">42</span></td>
<td style="text-align: center;"><span class="tex-math">21</span></td>
<td style="text-align: center;"><span class="tex-math">9</span></td>
<td style="text-align: center;"><span class="tex-math">4</span></td>
<td style="text-align: center;"><span class="tex-math">2</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
</tr>
</tbody>
</table>
</div>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>一个扳道员在五年内未引起严重事故的概率 <span class="tex-math">p</span> 的最小方差无偏估计 <span class="tex-math">\hat{p}_1</span> 和最大似然估计 <span class="tex-math">\hat{p}_2</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">p</span> 的一个（渐近）<span class="tex-math">95\%</span> 水平的置信上界。</p>
</dd>
</dl>
</dd>
<dt><span><strong>四、</strong></span></dt>
<dd>
<p><strong>（15分）</strong> 设 <span class="tex-math">X_1, \dots, X_n</span> 为来自正态总体 <span class="tex-math">N(1, \sigma^2)</span> 一组简单样本，<span class="tex-math">\sigma^2 &gt; 0</span> 为参数。试</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\sigma^2</span> 的最小方差无偏估计 <span class="tex-math">\hat{\sigma}^2</span>，其是否达到 Cramer-Rao 下界？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给出一个比最小方差无偏估计 <span class="tex-math">\hat{\sigma}^2</span> 在均方误差准则下更优的估计。</p>
</dd>
</dl>
</dd>
<dt><span><strong>五、</strong></span></dt>
<dd>
<p><strong>（25分）</strong> 设 <span class="tex-math">X_1, \dots, X_n</span> 为来自如下指数总体的简单样本，总体密度函数为 <span class="tex-math tex-display">f(x \mid a) = e^{-(x - a)} I(x \ge a), \quad -\infty &lt; a &lt; 1</span> 其中 <span class="tex-math">a</span> 为未知参数。试</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">a</span> 的最大似然估计，并讨论其相合性和极限分布。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明 <span class="tex-math">T = X_{(1)}</span> 为 <span class="tex-math">a</span> 的充分统计量但不是完全统计量。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">a</span> 的最小方差无偏估计。</p>
</dd>
</dl>
</dd>
</dl>
<p><strong>附表：上分位数</strong> <span class="tex-math tex-display">u_{0.025} = 1.960, \quad u_{0.05} = 1.645, \quad \chi_{899}^2(0.025) = 984, \quad \chi_{899}^2(0.975) = 817.8.</span></p>
</div>
