---
title: "2017 年秋季学期时间序列分析期末补考试卷"
---

# 2017 年秋季学期时间序列分析期末补考试卷

<div class="exam-links">

[下载 PDF（75 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/time-series-analysis/pdf/2017-fall-makeup.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/time-series-analysis/latex/2017-fall-makeup/2017-fall-makeup.tex)

</div>

## 一、填空题（每题 2 分，共 25 分）

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：原卷大题标题标注为“共 25 分，每题 2 分”，实际共 9 小题 17 空。）</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>某一观察值序列 <span class="tex-math">t</span> 期的附近观察值为 <span class="tex-math">x_{t-1} = 5</span>，<span class="tex-math">x_{t-1} = 5.4</span>，<span class="tex-math">x_t = 5.8</span>，<span class="tex-math">x_{t+1} = 6.2</span>，<span class="tex-math">x_{t+2} = 6.3</span>，使用 <span class="tex-math">4</span> 期中心移动平均法估计 <span class="tex-math">\hat{x}_t = \underline{\hspace{2cm}}</span>。<span class="exam-errata">（勘误：第一个 <span class="tex-math">x_{t-1} = 5</span> 疑为 <span class="tex-math">x_{t-2} = 5</span>）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathrm{ARMA}(2,1)</span>：<span class="tex-math">X_t = 0.5 X_{t-1} + a X_{t-2} + \epsilon_t - 0.1 \epsilon_{t-1}</span>，当 <span class="tex-math">a</span> 满足 <span class="blank"></span> 时，模型平稳。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">U</span> 与 <span class="tex-math">V</span> 独立同分布，且二阶矩存在。令 <span class="tex-math">X_t = U + Vt,\, t \in T</span>，则序列 <span class="tex-math">\{X_t, t \in T\}</span> 的自相关函数 <span class="tex-math">\rho(s,t) = \underline{\hspace{2.5cm}}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathrm{AR}(p)</span> 模型 <span class="tex-math tex-display">X_t = \phi_0 + \phi_1 X_{t-1} + \cdots + \phi_p X_{t-p} + \epsilon_t</span> 的传递形式为 <span class="tex-math">X_t = \mu + \sum_{k=0}^{\infty} \psi_k \epsilon_{t-k}</span>，则 <span class="tex-math">\sum_{k=0}^{\infty} \psi_k \left(\frac{1}{2}\right)^k = \underline{\hspace{2.5cm}}</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>写出季节模型 <span class="tex-math">\mathrm{ARIMA}(0,0,1) \times (0,0,1)_{12}</span> 的表达式 <span class="blank"></span>，并计算 <span class="tex-math">\rho_1 = \underline{\hspace{1.8cm}}</span>，<span class="tex-math">\rho_{12} = \underline{\hspace{1.8cm}}</span>，<span class="tex-math">\rho_{13} = \underline{\hspace{1.8cm}}</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>某一观察值序列最后 <span class="tex-math">4</span> 期的观察值为 <span class="tex-math">x_{t-3} = 5</span>，<span class="tex-math">x_{t-2} = 5.4</span>，<span class="tex-math">x_{t-1} = 5.8</span>，<span class="tex-math">x_t = 6.2</span>，使用 <span class="tex-math">4</span> 期移动平均法预测 <span class="tex-math">\hat{x}_t = \underline{\hspace{2cm}}</span>。<span class="exam-errata">（勘误：疑为 <span class="tex-math">\hat{x}_{t+1}</span>）</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><span class="tex-math">X_t \sim \mathrm{ARIMA}(0,1,0)</span>，把 <span class="tex-math">X_t</span> 称为 <span class="blank"></span>，其序列 <span class="tex-math">X_t</span> 的自相关 <span class="tex-math">\rho(s,t)</span> 为 <span class="blank"></span>。为了检验序列是否是此 <span class="tex-math">\mathrm{ARIMA}(0,1,0)</span> 序列，我们会对序列进行 <span class="blank"></span> 检验。该检验的备择假设为 <span class="blank"></span>。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>已知 <span class="tex-math">\mathrm{AR}(1)</span> 模型：<span class="tex-math">X_t = 0.5 + 0.8 X_{t-1} + \epsilon_t,\, \epsilon_t \sim \mathrm{WN}(0, \sigma^2)</span>。<span class="tex-math">EX_t = \underline{\hspace{2cm}}</span>，自相关系数 <span class="tex-math">\rho_1 = \underline{\hspace{2cm}}</span>，偏相关系数 <span class="tex-math">\phi_{11} = \underline{\hspace{2cm}}</span>。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>对于满足 <span class="tex-math">\mathrm{AR}(p)</span> 模型 <span class="tex-math tex-display">X_t = \phi_0 + \phi_1 X_t + \cdots + \phi_p X_{t-p} + \epsilon_t</span> 的序列 <span class="tex-math">\{X_t, t = 0, \pm 1, \pm 2, \dots\}</span> 来说，已知 <span class="tex-math">X_t, X_{t-1}, \dots</span> 时，<span class="tex-math">\hat{X}_t</span> 的预测误差 <span class="tex-math">e_t(l)</span> 的均方误差 <span class="tex-math">Ee_t(l)^2</span> 趋于 <span class="blank"></span>，<span class="tex-math">l \to \infty</span>。（用 <span class="tex-math">X_t</span> 的协方差函数表示）<span class="exam-errata">（勘误：式右第二项原文为 <span class="tex-math">\phi_1 X_t</span>，应为 <span class="tex-math">\phi_1 X_{t-1}</span>；<span class="tex-math">\hat{X}_t</span> 疑为 <span class="tex-math">\hat{X}_{t+l}</span>（或 <span class="tex-math">\hat{X}_t(l)</span>））</span></p>
</dd>
</dl>
</div>

## 二、简答题（每题 5 分，共 15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写出 <span class="tex-math">\mathrm{GARCH}(p,q)</span> 模型。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>写出 <span class="tex-math">\mathrm{ARIMA}(1,1,1)</span> 模型。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>写出平稳过程的定义。</p>
</dd>
</dl>
</div>

## 三、计算题（每题 15 分，共 60 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>考虑如下的时间序列模型 <span class="tex-math">\mathrm{ARMA}(1,2)</span> <span class="tex-math tex-display">X_t = 0.8 X_{t-1} + \epsilon_t + 0.7 \epsilon_{t-1} + 0.6 \epsilon_{t-2}, \quad \epsilon_t \sim \mathrm{WN}(0, \sigma^2),</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出 <span class="tex-math">k</span> 阶自相关系数 <span class="tex-math">\rho_k,\, k \ge 0</span> 满足的递推式。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出该模型的简便形式，并说明该序列的平稳性和可逆性。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>如果是平稳的，写出该模型的传递形式。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设时间序列 <span class="tex-math">\{X_t\}</span> 来自 <span class="tex-math">\mathrm{ARMA}(2,1)</span> 过程，满足 <span class="tex-math tex-display">(1 - L + 0.5 L^2) X_t = (1 + 0.4 L) \epsilon_t.</span> 其中 <span class="tex-math">\{\epsilon_t\}</span> 是白噪声序列，并且 <span class="tex-math">E\epsilon_t = 0,\, \mathrm{Var}(\epsilon_t) = \sigma^2</span>。判断该过程的平稳可逆性。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>下列样本的自相关系数和偏相关系数是基于零均值的平稳序列（样本量为 <span class="tex-math">500</span>）计算得到的，样本方差为 <span class="tex-math">2.997</span>。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">ACF:</td>
<td style="text-align: right;">0.340;</td>
<td style="text-align: right;">0.321;</td>
<td style="text-align: right;">0.370;</td>
<td style="text-align: right;">0.106;</td>
<td style="text-align: right;">0.139;</td>
<td style="text-align: right;">0.171;</td>
<td style="text-align: right;">0.081;</td>
<td style="text-align: right;">0.049;</td>
<td style="text-align: right;">0.124;</td>
<td style="text-align: right;">0.088;</td>
<td style="text-align: right;">0.009</td>
</tr>
<tr>
<td style="text-align: left;">PACF:</td>
<td style="text-align: right;">0.340;</td>
<td style="text-align: right;">0.494;</td>
<td style="text-align: right;">0.058;</td>
<td style="text-align: right;">0.086;</td>
<td style="text-align: right;">0.040;</td>
<td style="text-align: right;">0.008;</td>
<td style="text-align: right;">0.063;</td>
<td style="text-align: right;">0.025;</td>
<td style="text-align: right;">0.030;</td>
<td style="text-align: right;">0.032;</td>
<td style="text-align: right;">0.038</td>
</tr>
</tbody>
</table>
<p>根据所给的信息，给出模型的初步确定，并且根据自己得到的模型给出相应的参数估计，要求写出计算过程。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>考虑 <span class="tex-math">\mathrm{ARMA}(1,1)</span> 序列 <span class="tex-math tex-display">X_t = \theta_0 + \theta_1 X_{t-1} + \epsilon_t + \theta_2 \epsilon_{t-1}, \quad \epsilon_t \sim \mathrm{WN}(0,1),</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>参数 <span class="tex-math">\theta_0, \theta_1, \theta_2</span> 满足什么条件序列是平稳可逆的序列？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\theta_0, \theta_1, \theta_2</span> 的矩估计，给出推导过程。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>给定时间序列 <span class="tex-math">\{X_t, t \le T\}</span>，给出均方误差最小准则的 <span class="tex-math">k</span> 步线性预测 <span class="tex-math">\hat{X}_{T+k}</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
