---
title: "2021 年春季学期时间序列分析期末试卷（A 卷）"
---

# 2021 年春季学期时间序列分析期末试卷（A 卷）

<div class="exam-links">

**试题** / [答案](/math/time-series-analysis/2021-spring-final-a-answers) / [试题+答案](/math/time-series-analysis/2021-spring-final-a-with-answers) · [下载 PDF（64 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/time-series-analysis/pdf/2021-spring-final-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/time-series-analysis/latex/2021-spring-final-a/2021-spring-final-a.tex)

</div>

## 一、填空选择题（共 32 分；每题只有 1 空的每空 3 分，有两空的每空 2 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>不考虑截距项和误差项方差的估计，下面模型需要估计的参数最多的是 <span class="blank"></span>。<br />
</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">\mathrm{ARIMA}(1, 1, 1) \times (2, 0, 1)_{12}</span></td>
<td style="text-align: left;">(B) <span class="tex-math">\mathrm{ARMA}(3, 3)</span></td>
</tr>
<tr>
<td style="text-align: left;">(C) <span class="tex-math">\mathrm{ARMA}(1, 1) \times (1, 2)_4</span></td>
<td style="text-align: left;">(D) <span class="tex-math">\mathrm{ARIMA}(2, 2, 3)</span></td>
</tr>
</tbody>
</table>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>考虑 <span class="tex-math">\mathrm{AR}(2)</span> 模型 <span class="tex-math">X_t = X_{t-1} - 0.25X_{t-2} + \varepsilon_t</span>，<span class="tex-math">\varepsilon_t \sim WN(0, \sigma^2)</span>，则 <span class="tex-math">X_t</span> 的自相关函数 <span class="tex-math">\rho_1 = \underline{\hspace{2.8cm}}</span>，<span class="tex-math">\rho_k = \underline{\hspace{3.2cm}}</span>（<span class="tex-math">k = 1, 2, \dots</span>）。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>随机序列 <span class="tex-math">X_t</span> 满足 <span class="tex-math">X_t = 1 + 1.5\sum_{j=-\infty}^{t-1} \varepsilon_j + \varepsilon_t</span>，<span class="tex-math">\varepsilon_t \sim WN(0, \sigma^2)</span>，则 <span class="tex-math">X_t</span> 服从 <span class="blank"></span> 过程（提示：用 <span class="tex-math">\mathrm{ARIMA}(p, d, q)</span> 表示）。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>下列过程不是平稳的是 <span class="blank"></span>。<br />
</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">(1 + 1.1L - 1.8L^2)Y_t = \varepsilon_t</span></td>
<td style="text-align: left;">(B) <span class="tex-math">(1 + 1.1L + 0.18L^2)Y_t = \varepsilon_t</span></td>
</tr>
<tr>
<td style="text-align: left;">(C) <span class="tex-math">Y_t = 0.8 - 0.99Y_{t-1} + \varepsilon_t</span></td>
<td style="text-align: left;">(D) <span class="tex-math">Y_t = 0.2Y_{t-1} + \varepsilon_t - 0.4\varepsilon_{t-1}</span></td>
</tr>
</tbody>
</table>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\mathrm{AR}(p)</span> 模型 <span class="tex-math tex-display">X_t = a_0 + a_1 X_{t-1} + \cdots + a_p X_{t-p} + \varepsilon_t, \quad \varepsilon_t \sim WN(0, \sigma^2), \quad a_j = (1/3)^j,\; j = 1, \dots, p</span> 的传递形式为 <span class="tex-math">X_t = \mu + \sum_{k=0}^{\infty} \psi_k \varepsilon_{t-k}</span>，则 <span class="tex-math">\sum_{k=0}^{\infty} \psi_k = \underline{\hspace{3.0cm}}</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">X_t</span> 是随机游走序列，即 <span class="tex-math">X_t = X_{t-1} + \varepsilon_t</span>，<span class="tex-math">\varepsilon_t \sim WN(0, \sigma^2)</span>，则该序列的自相关系数 <span class="tex-math">\rho(t, s) = \mathrm{Corr}(X_t, X_s) = \underline{\hspace{3.0cm}}</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>对于可逆的 <span class="tex-math">\mathrm{MA}(q)</span> 模型，它的传递形式可写为 <span class="tex-math tex-display">X_t = \sum_{k=0}^{q} b_k \epsilon_{t-k}, \quad \text{其中 } b_0 = 1,\; \epsilon_t \sim N(0, \sigma^2).</span> 则基于 <span class="tex-math">t</span> 及之前对 <span class="tex-math">X_{t+l}</span> 预测均方误差为 <span class="blank"></span>。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><span class="tex-math">\mathrm{AR}(2)</span> 模型的自相关系数 <span class="tex-math">\rho_1 = 0.6</span>，<span class="tex-math">\rho_2 = 0.5</span>，则二阶偏自相关系数 <span class="tex-math">a_{22} = \underline{\hspace{2.4cm}}</span>。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>对 <span class="tex-math">T</span> 个数据建立 <span class="tex-math">\mathrm{AR}(2)</span> 模型如下：<span class="tex-math">Y_t = 140 + 0.5Y_{t-1} + 0.2Y_{t-2} + \varepsilon_t</span>。已知 <span class="tex-math">Y_T = 139</span>，<span class="tex-math">Y_{T-1} = 134</span>，一步预测值 <span class="tex-math">Y_T(1) = \underline{\hspace{2.4cm}}</span>，二步预测值 <span class="tex-math">Y_T(2) = \underline{\hspace{2.4cm}}</span>。</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>当且仅当 <span class="tex-math">\theta_2</span> 满足 <span class="blank"></span> 时，<span class="tex-math">\mathrm{MA}(2)</span> 模型 <span class="tex-math tex-display">X_t = \mu + \epsilon_t - \epsilon_{t-1} - \theta_2 \epsilon_{t-2}</span> 可逆。</p>
</dd>
</dl>
</div>

## 二、（20 分）

<div class="exam-body" v-pre>
<p>考虑以<span class="exam-errata">（勘误：疑为“以下”）</span><span class="tex-math">\mathrm{ARMA}(2, 1)</span> 模型 <span class="tex-math tex-display">(1 - 0.8L + 0.64L^2)X_t = (1 - 0.4L)\varepsilon_t, \quad \varepsilon_t \sim N(0, \sigma^2),</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>请问该模型是否是平稳过程？若是，请写出该模型的传递形式。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>已知 <span class="tex-math">X_t, X_{t-1}, \dots</span>，求出 <span class="tex-math">X_{t+l}</span> 的最佳线性预测，并求出最佳预测的 <span class="tex-math">95\%</span> 的置信区间。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>写出该模型的谱密度函数。</p>
</dd>
</dl>
</div>

## 三、（18 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{X_t, t = \pm 1, \pm 2, \dots\}</span> 是满足 <span class="tex-math">\mathrm{AR}(2)</span> 模型 <span class="tex-math tex-display">X_t = aX_{t-1} - \frac{a^2}{4}X_{t-2} + \epsilon_t, \quad |a| &lt; 2, \quad \epsilon_t \sim WN(0, \sigma^2)</span> 的序列。求：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>已知 <span class="tex-math">X_t, X_{t-1}, \dots</span> 时，<span class="tex-math">X_{t+l}</span> 的最佳线性预测 <span class="tex-math">\hat{X}_t(l)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>试求 (1) 中 <span class="tex-math">\hat{X}_t(l)</span> 的均方误差 <span class="tex-math">E[e_t(l)^2]</span>，<span class="tex-math">l = 1, 2, \dots</span>（用 <span class="tex-math">\{X_t, t = \pm 1, \pm 2, \dots\}</span> 的自协方差函数表示）。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>试求极限 <span class="tex-math">\lim\limits_{l \to \infty} E[e_t(l)^2]</span>。</p>
</dd>
</dl>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<p>对于 <span class="tex-math">\mathrm{AR}(1)</span> 模型 <span class="tex-math">X_t</span>： <span class="tex-math tex-display">X_t = \phi_1 X_{t-1} + \varepsilon_t, \quad |\phi_1| &lt; 1,</span> <span class="tex-math">Y_t</span> 是平稳过程 <span class="tex-math">X_t</span> 经过一保时线性滤波器 <span class="tex-math">H</span> 得到的输出，即 <span class="tex-math tex-display">Y_t = \sum_{j=0}^{+\infty} h_j X_{t-j}, \qquad \sum_{j=0}^{\infty} |h_j| &lt; \infty.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>验证 <span class="tex-math">Y_t</span> 是一个平稳序列（<span class="tex-math">L^2</span> 意义下存在性和平稳性）。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">Y_t</span> 的谱密度。</p>
</dd>
</dl>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>考虑平稳（因果）<span class="tex-math">\mathrm{AR}(p)</span> 模型 <span class="tex-math tex-display">X_t = a_1 X_{t-1} + \cdots + a_p X_{t-p} + \varepsilon_t, \quad \varepsilon_t \sim WN(0, \sigma^2),</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出 <span class="tex-math">X_t</span> 的谱密度 <span class="tex-math">f_X(\omega)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">Y_t</span> 为 <span class="tex-math">X_t</span> 的逆谱密度 <span class="tex-math">f_Y(\omega) = \dfrac{1}{4\pi^2 f_X(\omega)}</span> 所对应的随机序列，验证 <span class="tex-math">Y_t</span> 是 <span class="tex-math">\mathrm{MA}(p)</span> 序列。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求出 <span class="tex-math">X_t</span> 的逆相关函数（即 <span class="tex-math">Y_t</span> 的相关函数）。</p>
</dd>
</dl>
</div>
