---
title: "2023 年秋季学期贝叶斯分析期末试卷"
---

# 2023 年秋季学期贝叶斯分析期末试卷

<div class="exam-links">

[下载 PDF（78 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/bayesian-statistics/pdf/2023-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/bayesian-statistics/latex/2023-fall-final/2023-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（10 分）简答以下问题：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>已知正态总体 <span class="tex-math">N(\theta, 1)</span> 下一组容量为 <span class="tex-math">16</span> 的样本均值为 <span class="tex-math">0.1</span>，<span class="tex-math">\theta</span> 的先验分布取为无信息先验，则 <span class="tex-math">\theta</span> 的 <span class="tex-math">95\%</span> 置信区间与 <span class="tex-math">95\%</span> 可信区间分别是多少？如何解释这两者的意义。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>解释显著性检验方法和贝叶斯假设检验的差异。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>解释贝叶斯变分法算法特点。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>解释贝叶斯因子的优缺点。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>解释先验敏感性分析的目的。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">X = (X_1, \dots, X_n)</span> 为来自正态分布 <span class="tex-math">N(\theta, \sigma^2)</span> 的简单样本，试在下述两种先验下求 <span class="tex-math">\theta</span> 的后验密度：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">(\theta, \sigma^2)</span> 的先验分布为 Jeffreys 先验；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">(\theta, \sigma^2)</span> 的先验分布为正态-逆伽马先验，即 <span class="tex-math">\theta \mid \sigma^2 \sim N(\theta_0, k\sigma^2)</span>，<span class="tex-math">\sigma^2 \sim IG(a, b)</span>，其中 <span class="tex-math">\theta_0, k, a, b</span> 为已知参数，<span class="tex-math">IG(a, b)</span> 表示逆伽马分布，密度为 <span class="tex-math">\frac{b^a}{\Gamma(a)} x^{-a-1} \exp\!\left(-\frac{b}{x}\right)</span>。</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（30 分）设二项总体 <span class="tex-math">B(1, \theta)</span> 的一组容量为 <span class="tex-math">n</span> 的简单样本之和为 <span class="tex-math">T</span>，先验分布 <span class="tex-math">\pi</span> 为 <span class="tex-math">\operatorname{Beta}(0.5, 0.5)</span>，其中 <span class="tex-math">\operatorname{Beta}(a, b)</span> 的密度为 <span class="tex-math">f(x) = \frac{1}{B(a, b)} x^{a-1}(1 - x)^{b-1}</span>。试</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求后验最大众数（MAP）估计 <span class="tex-math">\hat{\theta}</span>，并证明其具有后验相合性。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\theta</span> 的 <span class="tex-math">1 - \alpha</span> 可信区间，并解释其与置信区间的区别。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>在加权平方损失 <span class="tex-math">L(\theta, a) = (\theta - a)^2 / [\theta(1 - \theta)]</span> 下求 <span class="tex-math">\theta</span> 的贝叶斯估计。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>对假设检验问题 <span class="tex-math">H_0 : \theta \le 0.4 \leftrightarrow H_1 : \theta &gt; 0.4</span>，如果 <span class="tex-math">n = 150</span>，<span class="tex-math">T = 65</span>，写出通过 MCMC 计算检验问题的贝叶斯因子的算法。</p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（20 分）设观测 <span class="tex-math">Y</span> 服从指数分布 <span class="tex-math">\operatorname{Exp}(1/\beta)</span>（即均值为 <span class="tex-math">\beta</span> 的指数分布），且一次观测值为 <span class="tex-math">5.2</span>。若我们有先验知识 <span class="tex-math">\beta &gt; 1</span>。考虑 <span class="tex-math">\theta = 1/\beta</span>，试</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>给出 <span class="tex-math">\theta</span> 的一个合理先验。如果我们相信 <span class="tex-math">\beta</span> 的先验均值在 <span class="tex-math">10</span> 附近（非常有可能在 <span class="tex-math">5</span>–<span class="tex-math">15</span> 之间），给出 <span class="tex-math">\theta</span> 先验分布中超参数的合理值。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>使用 Beta 分布 <span class="tex-math">q(\theta_{\mathrm{propose}} \mid \theta_{\mathrm{curr}}) = \operatorname{Beta}(a_{\mathrm{curr}}, b_{\mathrm{curr}})</span> 作为提议分布，其中 <span class="tex-math tex-display">\begin{align*}
a_{\mathrm{curr}} &amp;= \left(\frac{1 - \theta_{\mathrm{curr}}}{V} - \frac{1}{\theta_{\mathrm{curr}}}\right)(\theta_{\mathrm{curr}})^2, \\
b_{\mathrm{curr}} &amp;= \left(\frac{1 - \theta_{\mathrm{curr}}}{V} - \frac{1}{\theta_{\mathrm{curr}}}\right)\theta_{\mathrm{curr}}(1 - \theta_{\mathrm{curr}}),
\end{align*}</span> <span class="tex-math">\theta_{\mathrm{curr}}</span> 为链的当前值，<span class="tex-math">V = k\theta_{\mathrm{curr}}(1 - \theta_{\mathrm{curr}})</span>（<span class="tex-math">0 &lt; k &lt; 1</span> 为选定的常数）。写出从 <span class="tex-math">\theta</span> 后验分布进行 MCMC 抽样的 Metropolis–Hastings 算法。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若 (2) 中的接受概率过高或过低，如何调整算法。</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（20 分）肺纤维化是一种由肺部瘢痕形成而引起的病因不明，治愈方法不明的疾病。肺活量（FVC）计量值被用来评估患者的肺功能。在一项研究中，176 名患者在 1–2 年内进行了多次随访，随访时记录了患者 ID，随访周数和 FVC 测量值。每位患者在第 <span class="tex-math">-12</span> 周至 <span class="tex-math">133</span> 周内的特定周进行了 <span class="tex-math">9</span> 次随访，FVC 呈现明显的随随访时间线性下降趋势。感兴趣的问题是预测患者在 <span class="tex-math">[-12, 133]</span> 内任意周的 FVC 值及 <span class="tex-math">95\%</span> 预测区间。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>假设每位患者的 FVC 值服从正态分布，试写出此问题的贝叶斯层次模型，解释所提模型的动机与合理性。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出所提模型下求 FVC 预测值及 <span class="tex-math">95\%</span> 预测区间的 MCMC 计算算法。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>给出所提 MCMC 算法的收敛性诊断方法。</p>
</dd>
</dl>
</dd>
</dl>
</div>

## 附录

<div class="exam-body" v-pre>
<p>上分位数：<span class="tex-math">u_{0.025} = 1.96</span>，<span class="tex-math">u_{0.05} = 1.64</span>。</p>
</div>
