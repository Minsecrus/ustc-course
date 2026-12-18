---
title: "2025 年贝叶斯分析期末试卷"
---

# 2025 年贝叶斯分析期末试卷

<div class="exam-links">

[下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/bayesian-statistics/pdf/2025-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/bayesian-statistics/latex/2025-final/2025-final.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>一、简答（15 分）</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>参数的无信息先验分布指什么？有哪些常用的无信息先验确定方法？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>贝叶斯决策中后验风险与贝叶斯风险分别指什么？有何关系？</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>MCMC 方法中，判断一个链是否收敛有哪些方法？</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>模型选择准则中 DIC，AIC，BIC 各有什么特点与区别？</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>在非参数贝叶斯方法中，狄利克雷过程（DP）的作用是什么？其等价过程有哪些？</p>
</dd>
</dl>
<p><strong>二、（20 分）</strong></p>
<p>设 <span class="tex-math">X = (X_1, \dots, X_n)</span> 为来自 <span class="tex-math">N(\theta, 1)</span> 的简单样本，先验分布为 <span class="tex-math">\theta \sim N(\theta_0, \tau^2)</span>，其中 <span class="tex-math">\theta_0, \tau</span> 已知。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\theta</span> 的 <span class="tex-math">95\%</span> 可信区间，其是否为 HPD 可信区间？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>采用 <span class="tex-math">0\text{-}1</span> 损失函数，求多重检验问题 <span class="tex-math">H_0 : \theta \le 0</span>，<span class="tex-math">H_1 : 0 &lt; \theta \le 5</span>，<span class="tex-math">H_2 : \theta &gt; 5</span> 的贝叶斯检验。</p>
</dd>
</dl>
<p><strong>三、（30 分）</strong></p>
<p>设 <span class="tex-math">X \sim B(n, \theta)</span>，先验分布为 <span class="tex-math">\theta \sim \mathrm{Beta}(a, b)</span>，密度为 <span class="tex-math">\pi(\theta) = \dfrac{\Gamma(a + b)}{\Gamma(a)\Gamma(b)}\theta^{a - 1}(1 - \theta)^{b - 1}</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>如果我们相信 <span class="tex-math">\theta</span> 的先验均值在 <span class="tex-math">0.2</span> 附近，方差在 <span class="tex-math">0.02</span> 附近，给出 <span class="tex-math">\theta</span> 先验分布中超参数 <span class="tex-math">a, b</span> 的合理值。如果我们对 <span class="tex-math">\theta</span> 没有先验偏好，此时 <span class="tex-math">a, b</span> 取何值？<span class="tex-math">\theta</span> 的 MAP 估计 <span class="tex-math">\hat{\theta}</span> 如何受先验影响？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求假设检验问题 <span class="tex-math">H_0 : \theta \le 0.2 \longleftrightarrow H_1 : \theta &gt; 0.2</span> 的贝叶斯因子（涉及具体积分值表示即可）。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>如果样本量 <span class="tex-math">n \to \infty</span>，证明 <span class="tex-math">\theta</span> 具有后验相合性。</p>
</dd>
</dl>
<p><strong>四、（20 分）</strong></p>
<p>假设简单样本 <span class="tex-math">X_1, \dots, X_n \sim N(\theta, 1)</span>。取 <span class="tex-math">\theta</span> 的先验为柯西分布 <span class="tex-math">C(0, 5)</span>，其密度 <span class="tex-math">\pi(\theta) = \dfrac{1}{5\pi\bigl(1 + (\theta / 5)^2\bigr)}</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>如果取损失函数为平方损失，求 <span class="tex-math">\theta</span> 的贝叶斯估计表达式。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设提议分布为正态分布 <span class="tex-math">N(\theta_t, \eta^2)</span>，写出计算后验均值的 Metropolis-Hastings 算法。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若 (2) 中的接受概率过高或过低，如何调整算法？合适的接受率应该在什么范围。</p>
</dd>
</dl>
<p><strong>五、（15 分）</strong></p>
<p>考虑回归模型 <span class="tex-math">y_i = \beta_1 x_{i1} + \beta_2 x_{i2} + \beta_3 x_{i3} + e_i</span>，<span class="tex-math">i = 1, \dots, n</span>，其中 <span class="tex-math">\displaystyle\sum_{i=1}^{n} y_i = 0</span>，<span class="tex-math">\displaystyle\sum_{i=1}^{n} x_{ij} = 0</span>，<span class="tex-math">j = 1, 2, 3</span>，<span class="tex-math">e_1, \dots, e_n</span> 为独立同分布 <span class="tex-math">N(0, \sigma^2)</span> 误差。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若取 <span class="tex-math">\beta_1, \beta_2, \beta_3</span> 的先验独立同分布于 <span class="tex-math">N(0, \tau^2)</span>，<span class="tex-math">\tau^2</span> 为已知数，<span class="tex-math">\sigma^2</span> 的先验为无信息先验，写出所有参数后验采样的 Gibbs 算法。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>使用 horseshoe 先验，写出贝叶斯层级模型。</p>
</dd>
</dl>
</div>
