---
title: "2024 年秋季学期数理统计期中试卷"
---

# 2024 年秋季学期数理统计期中试卷

<div class="exam-links">

[下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-statistics-sms/pdf/2024-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-statistics-sms/latex/2024-fall-midterm/2024-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<p>前四题 15 分，后两题 20 分。</p>
<dl class="exam-list">
<dt><span>问题 1.</span></dt>
<dd>
<p>假设从 <span class="tex-math">\mathcal{N}(0, 4)</span> 中抽取了 <span class="tex-math">9</span> 个简单样本，称为 <span class="tex-math">X</span>；又从 <span class="tex-math">\mathcal{N}(0, 5)</span> 中抽取了 <span class="tex-math">15</span> 个简单样本，称为 <span class="tex-math">Y</span>。设 <span class="tex-math">\overline{X}, \overline{Y}</span> 分别为 <span class="tex-math">X, Y</span> 的样本均值，<span class="tex-math">S_X^2, S_Y^2</span> 分别为 <span class="tex-math">X, Y</span> 的样本方差，求：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>使得 <span class="tex-math">\Pr\left(\dfrac{S_X^2}{S_Y^2} &gt; k\right) = 90\%</span> 的 <span class="tex-math">k</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\Pr\left(\left|\dfrac{\overline{X}}{S_X}\right| &gt; 0.466\right)</span>。</p>
</dd>
</dl>
</dd>
<dt><span>问题 2.</span></dt>
<dd>
<p>设有如下离散分布族的概率质量函数： <span class="tex-math tex-display">\Pr_\delta(X = k) = \frac{1}{\delta}, \quad k = 1, 2, \dots, \delta</span> 其中 <span class="tex-math">\delta \in \mathbb{N}^+</span> 是未知参数。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>该分布族是指数族吗？判断并说明理由。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\delta</span> 的一个充分统计量。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">\delta</span> 的一个无偏矩估计 <span class="tex-math">\hat{\delta}_{\mathit{MoM}}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>问题 3.</span></dt>
<dd>
<p>我们有如下分布族的概率密度函数： <span class="tex-math tex-display">f(x \mid \theta) = \begin{cases}
c(\theta) \exp\left(-\dfrac{x^2}{2}\right), &amp; |x| &lt; \theta, \\
0, &amp; \text{otherwise}.
\end{cases}</span> 写出 <span class="tex-math">c(\theta)</span> 的表达式，并且求 <span class="tex-math">\theta</span> 和 <span class="tex-math">\eta = c(\theta)</span> 的极大似然估计 <span class="tex-math">\hat{\theta}_{\mathit{MLE}}, \hat{\eta}_{\mathit{MLE}}</span>。</p>
</dd>
<dt><span>问题 4.</span></dt>
<dd>
<p>简单样本 <span class="tex-math">X_1, X_2, \dots, X_n</span> 抽取自如下离散分布族： <span class="tex-math tex-display">\Pr_\theta(X = k) = \theta(1 - \theta)^{k-1}, \quad k = 1, 2, \dots</span> 其中 <span class="tex-math">0 &lt; \theta &lt; 1</span> 是未知参数，其有先验分布 <span class="tex-math">U(0, 1)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求后验分布 <span class="tex-math">\pi(\theta \mid \bm{x})</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\theta</span> 和 <span class="tex-math">\eta = \theta^2</span> 的贝叶斯估计 <span class="tex-math">\hat{\theta}_B, \hat{\eta}_B</span>。</p>
</dd>
</dl>
</dd>
<dt><span>问题 5.</span></dt>
<dd>
<p>有如下指数分布族： <span class="tex-math tex-display">f(x \mid \lambda) = \lambda \mathrm{e}^{-\lambda x}, \quad x &gt; 0</span> 其中 <span class="tex-math">\lambda &gt; 0</span> 为未知参数。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>计算 Fisher 信息量 <span class="tex-math">I(\lambda)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">g(\lambda) = \lambda^{-1}</span> 无偏估计的方差下界存在吗？若存在说明理由并算出该下界，若不存在也请说明理由。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">g(\lambda)</span> 的 UMVUE 是否存在？若存在请求出其，并算出其效率。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">\varphi(X) = I(X_1 &gt; \tau)</span>，而 <span class="tex-math">h(\lambda) = \mathbb{E}_\lambda[\varphi(X)]</span>。求 <span class="tex-math">\varphi(X)</span> 的效率。</p>
</dd>
</dl>
</dd>
<dt><span>问题 6.</span></dt>
<dd>
<p>我们有如下双参数的均匀分布族 <span class="tex-math">\{U(\theta_1, \theta_2) \mid \theta_1 &lt; \theta_2\}</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求出 <span class="tex-math">\theta_1</span> 和 <span class="tex-math">\theta_2</span> 的一个充分完全统计量。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求出 <span class="tex-math">\theta_1</span> 和 <span class="tex-math">\theta_2</span> 各自的 UMVUE。</p>
</dd>
</dl>
</dd>
</dl>
</div>
