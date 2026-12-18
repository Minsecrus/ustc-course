---
title: "2021 年春季学期数理统计期中试卷"
---

# 2021 年春季学期数理统计期中试卷

<div class="exam-links">

**试题** / [答案](/math/mathematical-statistics-stat/2021-spring-midterm-answers) / [试题+答案](/math/mathematical-statistics-stat/2021-spring-midterm-with-answers) · [下载 PDF（48 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-statistics-stat/pdf/2021-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-statistics-stat/latex/2021-spring-midterm/2021-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span><strong>一、</strong></span></dt>
<dd>
<p><strong>（20分）</strong> 假设 <span class="tex-math">X_1, X_2, \cdots, X_n</span> 为来自 <span class="tex-math">\mathrm{Poisson}</span> 总体 <span class="tex-math">P(\lambda)</span> 的一组简单样本，试</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>将抽样分布表示为指数族的自然形式，并给出自然参数空间；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明统计量 <span class="tex-math">T = \sum_{i=1}^{n} X_i</span> 为充分完备统计量.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明 <span class="tex-math">g(\lambda) = e^{-\lambda}</span> 不存在可以达到 <span class="tex-math">\mathrm{C\text{-}R}</span> 不等式下界的无偏估计.</p>
</dd>
</dl>
</dd>
<dt><span><strong>二、</strong></span></dt>
<dd>
<p><strong>（30分）</strong> 设 <span class="tex-math">X_1, \ldots, X_n</span> 为来自 <span class="tex-math">0\text{-}1</span> 分布 <span class="tex-math">B(1,p),\, 0 &lt; p &lt; 1</span> 的一组简单样本，试</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">g(p) = (1-p)^2</span> 的矩估计量和极大似然估计量，并说明是否为无偏估计.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">g(p)</span> 的 <span class="tex-math">\mathrm{UMVUE}</span>，其方差是否达到 <span class="tex-math">\mathrm{C\text{-}R}</span> 不等式的下界？</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明 <span class="tex-math">g(p)</span> 的极大似然估计量具有渐近正态性.</p>
</dd>
</dl>
</dd>
<dt><span><strong>三、</strong></span></dt>
<dd>
<p><strong>（15分）</strong> 设 <span class="tex-math">X_1, \ldots, X_n</span> 来自正态总体 <span class="tex-math">N(\mu, 1)</span> 的一组简单随机样本，试（<span class="tex-math">0 &lt; \alpha &lt; 1</span>）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明样本平均值 <span class="tex-math">\bar{X}</span> 与统计量 <span class="tex-math">X_1 - \bar{X}</span> 相互独立.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求概率 <span class="tex-math">P(X_1 \le 0)</span> 的 <span class="tex-math">\mathrm{UMVUE}</span> 以及其置信水平为 <span class="tex-math">1 - \alpha</span> 的置信区间.</p>
</dd>
</dl>
</dd>
<dt><span><strong>四、</strong></span></dt>
<dd>
<p><strong>（15分）</strong> 设 <span class="tex-math">X_1, X_2, \cdots, X_n</span> 为来自如下分布的一组简单样本</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">X</span></th>
<th style="text-align: center;"><span class="tex-math">0</span></th>
<th style="text-align: center;"><span class="tex-math">1</span></th>
<th style="text-align: center;"><span class="tex-math">2</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">P</span></td>
<td style="text-align: center;"><span class="blank"></span><span class="tex-math">\dfrac{1}{2}\bigl[(1-\theta)^2 + \theta^2\bigr]</span></td>
<td style="text-align: center;"><span class="tex-math">2\theta(1-\theta)</span></td>
<td style="text-align: center;"><span class="tex-math">\dfrac{1}{2}\bigl[(1-\theta)^2 + \theta^2\bigr]</span></td>
</tr>
</tbody>
</table>
</div>
<p>其中 <span class="tex-math">0 &lt; \theta &lt; 1/2</span> 为参数. 试利用重参数化方法和极大似然估计的不变性</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\theta</span> 的极大似然估计量，并求其渐近分布.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由此给出 <span class="tex-math">\theta</span> 的一个（渐近）置信水平为 <span class="tex-math">1 - \alpha</span> 的置信区间（<span class="tex-math">0 &lt; \alpha &lt; 1</span>）.</p>
</dd>
</dl>
</dd>
<dt><span><strong>五、</strong></span></dt>
<dd>
<p><strong>（20分）</strong> 设 <span class="tex-math">X_1, \ldots, X_n,\, \mathit{i.i.d.} \sim U(0, \theta)</span>，其中 <span class="tex-math">\theta &gt; 1</span> 为未知参数. 记 <span class="tex-math">X_{(n)} = \max_{1 \le i \le n} X_i</span>，试</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">X_{(n)}</span> 是充分但不完备的统计量.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\theta</span> 的 <span class="tex-math">\mathrm{UMVUE}</span>.</p>
</dd>
</dl>
</dd>
</dl>
</div>
