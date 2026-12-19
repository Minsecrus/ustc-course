---
title: "2019 年春季学期时间序列分析期末试卷"
---

# 2019 年春季学期时间序列分析期末试卷

<div class="exam-links">

**试题** / [答案](/math/time-series-analysis/2019-spring-final-answers) / [试题+答案](/math/time-series-analysis/2019-spring-final-with-answers) · [下载 PDF（77 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/time-series-analysis/pdf/2019-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/time-series-analysis/latex/2019-spring-final/2019-spring-final.tex)

</div>

## 一、填空题（每题 2 分，共 32 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">U</span> 与 <span class="tex-math">V</span> 不相关而方差相同均为 <span class="tex-math">\sigma^2</span>，令 <span class="tex-math tex-display">X_t = U \cos(\omega t) + V \sin(\omega t), \quad t \in T</span> 其中 <span class="tex-math">\omega (\ne 0)</span> 为常数，则序列 <span class="tex-math">\{X_t, t \in T\}</span> 的自相关函数 <span class="tex-math">\rho(t,s) = \underline{\hspace{2.5cm}}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathrm{ARMA}(2,1)</span>：<span class="tex-math">X_t - 0.1 X_{t-1} + a X_{t-2} = \epsilon_t - 0.5 \epsilon_{t-1}</span>，当 <span class="tex-math">a</span> 满足 <span class="blank"></span> 条件时，模型是平稳的。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathrm{MA}(q)</span> 模型 <span class="tex-math tex-display">X_t = \epsilon_t + \theta_1 \epsilon_{t-1} + \cdots + \theta_q \epsilon_{t-q}</span> 的逆转形式为 <span class="tex-math">\epsilon_t = \sum_{k=0}^{\infty} \phi_k X_{t-k}</span>，则 <span class="tex-math">\sum_{k=0}^{\infty} \phi_k = \underline{\hspace{2.5cm}}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">\{X_t, t = 0, \pm 1, \pm 2, \dots\}</span> 是满足平稳可逆的 <span class="tex-math">\mathrm{ARMA}(p,q)</span> 模型 <span class="tex-math tex-display">X_t = \phi_1 X_{t-1} + \cdots + \phi_p X_{t-p} + \mu + \epsilon_t + \theta_1 \epsilon_{t-1} + \cdots + \theta_q \epsilon_{t-q}, \quad \epsilon_t \sim \mathrm{WN}(0, \sigma^2)</span> 的序列，则 <span class="tex-math">X_t</span> 的谱密度为 <span class="blank"></span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>若 <span class="tex-math">Y_t</span> 满足 <span class="tex-math">Y_t = \Phi Y_{t-12} + \epsilon + \theta \epsilon_{t-1}</span>，<span class="tex-math">|\Phi| &lt; 1,\, |\theta| &lt; 1</span>，该模型为一个季节周期为 <span class="blank"></span> 的季节模型，记为 <span class="blank"></span>，<span class="tex-math">Y_t</span> 的方差为 <span class="blank"></span>。<span class="exam-errata">（勘误：此处 <span class="tex-math">\epsilon</span> 漏写下标，应为 <span class="tex-math">\epsilon_t</span>）</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>为了判断一个平稳序列中是否含有信息，是否可以继续分析，需要对该序列进行 <span class="blank"></span> 检验，该检验用到的统计量是 <span class="blank"></span> 分布。原假设为 <span class="blank"></span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>对于时间序列 <span class="tex-math">\{X_t\}</span>，如果满足 <span class="blank"></span>，称 <span class="tex-math">\{X_t\} \sim I(d)</span>。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>零均值平稳列 <span class="tex-math">X_t</span> 满足 <span class="blank"></span> 称为非决定性序列，非决定性平稳列满足 <span class="blank"></span> 称为纯非决定的。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>对平稳的 <span class="tex-math">\mathrm{AR}(2)</span> 模型 <span class="tex-math">X_t = a_1 X_{t-1} + a_2 X_{t-2} + \epsilon_t</span>，则偏相关系数 <span class="tex-math">\phi_{11} = \underline{\hspace{2cm}}</span>，<span class="tex-math">\phi_{22} = \underline{\hspace{2cm}}</span>，<span class="tex-math">\phi_{33} = \underline{\hspace{2cm}}</span>。</p>
</dd>
</dl>
</div>

## 二、简单计算题（每题 8 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>从 <span class="tex-math">\mathrm{AR}(2)</span> 模型 <span class="tex-math">X_t = 1.5 X_{t-1} - 0.75 X_{t-2} + \epsilon_t,\, \epsilon_t \sim N(0,1)</span> 模拟产生了 <span class="tex-math">n = 144</span> 个数据，从这组数据计算的 <span class="tex-math">\hat{\gamma}(0) = 8.434</span>，<span class="tex-math">\hat{\rho}(1) = 0.834</span>，<span class="tex-math">\hat{\rho}(2) = 0.476</span>，求 <span class="tex-math">a_1, a_2</span> 及 <span class="tex-math">\sigma^2</span> 的估计以及 <span class="tex-math">\mathbf{a} = (a_1, a_2)^T</span> 估计的协方差阵的渐近估计。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>考虑一随机游走序列 <span class="tex-math">X_t = c + X_{t-1} + \epsilon_t + \nabla \eta_t,\, t \ge 1</span>，其中 <span class="tex-math">\epsilon_t \sim \mathrm{WN}(0, \sigma_\epsilon^2)</span>，<span class="tex-math">\eta_t \sim \mathrm{WN}(0, \sigma_\eta^2)</span>，<span class="tex-math">\mathbb{E}\epsilon_t \eta_s = 0</span> 对任意的 <span class="tex-math">t,s</span>。<span class="tex-math">y_0, \eta_0</span> 为初值。<span class="exam-errata">（勘误：原文初值写作 <span class="tex-math">y_0</span>，结合上下文应为 <span class="tex-math">X_0</span>）</span>求 <span class="tex-math">X_t</span> 的均值和协方差。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对任意一个简单季节模型序列， <span class="tex-math tex-display">X_t = \epsilon_t + \theta \epsilon_{t-12}, \quad \epsilon_t \sim \mathrm{WN}(0, \sigma^2),</span> 求它的自相关系数。</p>
</dd>
</dl>
</div>

## 三、计算题（共 44 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>考虑如下的时间序列模型 <span class="tex-math">\mathrm{MA}(2)</span> <span class="tex-math tex-display">Y_t = 40 + \epsilon_t - 0.6 \epsilon_{t-1} + 0.8 \epsilon_{t-2}, \quad \epsilon_t \sim N(0, 20),</span> <span class="tex-math">\epsilon_t = 2,\, \epsilon_{t-1} = -4,\, \epsilon_{t-2} = -6</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>预测未来 <span class="tex-math">2</span> 期的值。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求出未来两期预测值的 <span class="tex-math">95\%</span> 的置信区间。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求出 <span class="tex-math">y_t</span> 的谱密度函数。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">Y_t</span> 为 <span class="tex-math">t</span> 时段股票的收益，<span class="tex-math">X_t</span> 为这个时段的通货膨胀率，假定 <span class="tex-math">\mathrm{GARCH\text{-}M}</span> 模型为 <span class="tex-math">Y_t = 0.05 + 0.3 X_t + 0.2 h_t + \epsilon_t</span>，其中 <span class="tex-math">\epsilon_t = v_t \sqrt{1 + 0.05 \epsilon_{t-1}^2}</span>，<span class="tex-math">h_t = \mathrm{Var}(\epsilon_t \mid \epsilon_{t-1}, \dots)</span> 和 <span class="tex-math">v_t</span> 为相互独立的 <span class="tex-math">N(0,1)</span> 随机变量。求</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">E(Y_t \mid X_t = 0.1, \epsilon_{t-1} = 0.6)</span> 为多少？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\mathrm{Var}(Y_t \mid X_t = 0.1, \epsilon_{t-1} = 0.6)</span> 为多少？</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">Y_t</span> 在给定 <span class="tex-math">X_t</span> 及 <span class="tex-math">\epsilon_{t-1}</span> 下的分布是否为正态？为什么？</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对 <span class="tex-math">\mathrm{ARMA}(p,q)</span> 序列 <span class="tex-math tex-display">X_t = a_1 X_{t-1} + \dots + a_p X_{t-p} + \epsilon_t + b_1 \epsilon_{t-1} + \dots + b_q \epsilon_{t-q}, \quad \epsilon_t \sim \mathrm{WN}(0, \sigma^2),</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>令 <span class="tex-math">m = \max\{p, q\}</span>， <span class="tex-math tex-display">Y_t =
\begin{cases}
X_t / \sigma, &amp; t = 1, \dots, m, \\
(X_t - a X_{t-1} - \dots - a_p X_{t-p}) / \sigma, &amp; t = m+1, \dots,
\end{cases}</span> <span class="exam-errata">（勘误：原文 <span class="tex-math">a X_{t-1}</span> 漏写下标，应为 <span class="tex-math">a_1 X_{t-1}</span>）</span>求解 <span class="tex-math">\mathbb{E} Y_t Y_s</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>令 <span class="tex-math">\{\eta_t\}</span> 是和 <span class="tex-math">\{\epsilon_t\}</span> 独立的白噪声 <span class="tex-math">\mathrm{WN}(0, \nu^2)</span>，试问 <span class="tex-math tex-display">Z_t = X_t + \eta_t</span> 还是 <span class="tex-math">\mathrm{ARMA}</span> 序列吗？如果是，阶数是多少？</p>
</dd>
</dl>
</dd>
</dl>
</div>
