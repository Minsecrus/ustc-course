---
title: "2016 年秋季学期时间序列分析期中试卷（A 卷）"
---

# 2016 年秋季学期时间序列分析期中试卷（A 卷）

<div class="exam-links">

[下载 PDF（67 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/time-series-analysis/pdf/2016-fall-midterm-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/time-series-analysis/latex/2016-fall-midterm-a/2016-fall-midterm-a.tex)

</div>

## 一、填空题（每空 2 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>考虑 <span class="tex-math">\mathrm{AR}(1)</span> 模型 <span class="tex-math">X_t = \phi X_{t-1} + \epsilon_t</span>，令 <span class="tex-math">Y_k = X_{2k}</span>，<span class="tex-math">k = 1, 2, \dots</span>，序列 <span class="tex-math">Y_k</span> 是什么模型？<span class="blank"></span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>考虑季节模型 <span class="tex-math tex-display">X_t = (1 - \theta_1 B)(1 - \theta_{12} B^{12})\epsilon_t,</span> 则 <span class="tex-math">\rho_{11} = \underline{\hspace{2.5cm}}</span>，<span class="tex-math">\rho_{12} = \underline{\hspace{2.5cm}}</span>，<span class="tex-math">\rho_{13} = \underline{\hspace{2.5cm}}</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>关于随机游走序列 <span class="tex-math">X_t = X_{t-1} + \epsilon_t</span>，<span class="tex-math">\epsilon_t \sim \mathrm{WN}(0, \sigma^2)</span>。则 <span class="tex-math">\mu_t = E X_t = \underline{\hspace{2cm}}</span>，<span class="tex-math">\operatorname{Var}(Y_t) = \underline{\hspace{2cm}}</span><span class="exam-errata">（勘误：原文如此，疑为 <span class="tex-math">\operatorname{Var}(X_t)</span>。）</span>，<span class="tex-math">\gamma_{s,t} = E X_s X_t = \underline{\hspace{2cm}}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>在下列表填上相对应的指数平滑法</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">线性趋势</th>
<th style="text-align: center;">季节效应</th>
<th style="text-align: left;">选择指数平滑类型</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">无</td>
<td style="text-align: center;">无</td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: center;">有</td>
<td style="text-align: center;">无</td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: center;">有</td>
<td style="text-align: center;">有</td>
<td style="text-align: left;"></td>
</tr>
</tbody>
</table>
</div>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\mathrm{ARMA}(p, 2)</span> 模型 <span class="tex-math tex-display">X_t = \phi_0 + \phi_1 X_{t-1} + \cdots + \phi_p X_{t-p} + \epsilon_t + \theta_1 \epsilon_{t-1} + \theta_2 \epsilon_{t-2}</span> 可逆域为 <span class="blank"></span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>Dickey-Fuller 检验的零假设是说被检验的时间序列 <span class="blank"></span>。当随机误差项不存在自相关时，用 <span class="blank"></span> 进行单位根检验；当随机误差项存在自相关时，用 <span class="blank"></span> 进行单位根检验。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathrm{AR}(p)</span> 模型 <span class="tex-math tex-display">X_t = \phi_0 + \phi_1 X_{t-1} + \cdots + \phi_p X_{t-p} + \epsilon_t</span> 的传递形式为 <span class="tex-math">X_t = \mu + \sum_{k=0}^{\infty} \psi_k \epsilon_{t-k}</span>，则 <span class="tex-math">\sum_{k=0}^{\infty} \psi_k \left(\frac{1}{2}\right)^k = \underline{\hspace{3cm}}</span>。（假设 <span class="tex-math">\phi_0, \phi_1, \dots, \phi_p</span> 已知）</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>对于满足 <span class="tex-math">\mathrm{MA}(q)</span> 模型 <span class="tex-math tex-display">X_t = \mu + \epsilon_t - \theta_1 \epsilon_{t-1} - \cdots - \theta_q \epsilon_{t-q}</span> 的序列 <span class="tex-math">\{X_t, t = 0, \pm 1, \pm 2, \dots\}</span> 来说，已知 <span class="tex-math">X_t, X_{t-1}, \dots</span> 时，<span class="tex-math">X_{t+l}</span> 的最佳线性预测 <span class="tex-math">\hat{X}_t(l)</span>（<span class="tex-math">0 &lt; l \le q</span>）的均方误差为 <span class="blank"></span>。</p>
</dd>
</dl>
</div>

## 二、（20分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{X_t, t = \pm 1, \pm 2, \dots\}</span> 是满足 <span class="tex-math">\mathrm{AR}(2)</span> 模型 <span class="tex-math tex-display">X_t = \phi_1 X_{t-1} - \frac{\phi_1^2}{4} X_{t-2} + \epsilon_t, \quad \epsilon_t \sim \mathrm{WN}(0, \sigma^2), \quad |\phi_1| &lt; 2</span> 的 <span class="tex-math">\mathrm{AR}(2)</span> 序列。求</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>已知 <span class="tex-math">X_t, X_{t-1}, \dots</span> 时，<span class="tex-math">X_{t+l}</span> 的最佳线性预测 <span class="tex-math">\hat{X}_t(l)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>试求 (1) 中 <span class="tex-math">\hat{X}_t(l)</span> 的均方误差 <span class="tex-math">E[e_t(l)^2]</span>，<span class="tex-math">l = 1, 2, \dots</span>。（用 <span class="tex-math">\{X_t, t = \pm 1, \pm 2, \dots\}</span> 的自协方差函数表示。）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>试求极限 <span class="tex-math">\lim_{t \to \infty} E[e_t(l)^2]</span>。<span class="exam-errata">（勘误：原文如此，疑为 <span class="tex-math">\lim_{l \to \infty} E[e_t(l)^2]</span>。）</span></p>
</dd>
</dl>
</div>

## 三、（15分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{X_t\}</span> 和 <span class="tex-math">\{Y_t\}</span> 为两个互不相关的时间序列，令 <span class="tex-math">Z(t) = X(t) + Y(t)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">X_t</span> 为可逆的 <span class="tex-math">\mathrm{ARIMA}(0,0,1)</span> 序列，<span class="tex-math">Y_t</span> 为 <span class="tex-math">\mathrm{ARIMA}(0,1,0)</span> 序列，请问 <span class="tex-math">Z_t</span> 为哪种序列？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">X_t</span> 为 <span class="tex-math">\mathrm{ARIMA}(1,1,0)</span> 序列，<span class="tex-math">Y_t</span> 为 <span class="tex-math">\mathrm{ARIMA}(0,1,1)</span> 序列，请问 <span class="tex-math">Z_t</span> 为哪种序列？</p>
</dd>
</dl>
</div>

## 四、（15分）

<div class="exam-body" v-pre>
<p>考虑下面的时间序列 <span class="tex-math tex-display">Y_t = 0.4 Y_{t-1} + 0.45 Y_{t-2} + \epsilon_t + \epsilon_{t-1} + 0.25 \epsilon_{t-2}, \quad \epsilon_t \sim \mathrm{WN}(0, \sigma^2).</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出该模型的简化形式；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>检验该模型是否满足平稳和可逆条件；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>如果是平稳的写出传递形式。</p>
</dd>
</dl>
</div>

## 五、（20分）

<div class="exam-body" v-pre>
<p>考虑如下平稳时间序列模型 <span class="tex-math tex-display">X_t = \epsilon_t - 0.4 \epsilon_{t-1} + 0.6 \epsilon_{t-2}, \quad \epsilon_t \sim \mathrm{WN}(0, 3)</span> 我们关注的是 <span class="tex-math">U_t = X_t + X_{t+1}</span>，基于 <span class="tex-math">t</span> 之前历史信息 <span class="tex-math">\{X_s, s \le t\}</span> 预测 <span class="tex-math">U_{t+1}</span>，则最佳的线性预测是多少？（求出表达式）预测的误差多少？</p>
</div>
