---
title: "2023 年秋季学期时间序列分析期末试卷"
---

# 2023 年秋季学期时间序列分析期末试卷

<div class="exam-links">

**试题** / [答案](/math/time-series-analysis/2023-fall-final-answers) / [试题+答案](/math/time-series-analysis/2023-fall-final-with-answers) · [下载 PDF（69 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/time-series-analysis/pdf/2023-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/time-series-analysis/latex/2023-fall-final/2023-fall-final.tex)

</div>

## 一、填空选择题（32 分，每题只有 1 空的每空 3 分，有 2 空的每空 2 分，3 空每空 1 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\{X_t\}</span> 为 <span class="tex-math">\mathrm{ARMA}(1,1)</span> 模型 <span class="tex-math">X_t = \phi X_{t-1} + \epsilon + \theta \epsilon_{t-1}</span>（<span class="tex-math">|\phi| &lt; 1</span> 且 <span class="tex-math">\epsilon \sim \mathrm{WN}(0, \sigma^2)</span>）<span class="exam-errata">（勘误：原题中 <span class="tex-math">\epsilon</span> 漏写下标 <span class="tex-math">t</span>，应为 <span class="tex-math">\epsilon_t</span>）</span>，记 <span class="tex-math">\gamma_k</span> 为过程 <span class="tex-math">\{X_t\}</span> 的自协方差函数，则 <span class="tex-math">\gamma_0 = \underline{\hspace{2.5cm}}</span>，<span class="tex-math">\gamma_h = \underline{\hspace{2.5cm}}</span>（<span class="tex-math">h \ge 1</span>）。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>考虑季节模型 <span class="tex-math">\mathrm{ARIMA}(0,0,1) \times (0,0,1)_{12}</span> <span class="tex-math tex-display">X_t = (1 + \theta_1)(1 + \theta_{12})\varepsilon_t, \qquad \varepsilon_t \sim \mathrm{WN}(0, \sigma^2)</span> <span class="exam-errata">（勘误：原式漏写滞后算子 <span class="tex-math">B</span> 与 <span class="tex-math">B^{12}</span>，应为 <span class="tex-math">X_t = (1 + \theta_1 B)(1 + \theta_{12} B^{12})\varepsilon_t</span>。）</span></p>
<p>计算其自相关系数 <span class="tex-math">\rho_1 = \underline{\hspace{2.5cm}}</span>，<span class="tex-math">\rho_{11} = \underline{\hspace{2.5cm}}</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>增广的 Dickey—Fuller 检验是用来检验（）。</p>
<p>A. 正态性. 平稳性. 可逆性. 独立性</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathrm{ARMA}(1,2)</span>：<span class="tex-math">X_t = 0.5 X_{t-1} + \epsilon_t - 0.1 \epsilon_{t-1} + a \epsilon_{t-2}</span>，当 <span class="tex-math">a</span> 满足 <span class="tex-math">\underline{\hspace{2.5cm}}</span> 时，模型可逆的。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>令 <span class="tex-math">Z_1, Z_2</span> 为独立的正态分布随机变量，均值为 <span class="tex-math">0</span>，方差为 <span class="tex-math">\sigma^2</span>，<span class="tex-math">\lambda</span> 为实数。定义过程 <span class="tex-math">X(t) = Z_1 \cos \lambda t + Z_2 \sin \lambda t</span>。<span class="tex-math">X(t)</span> 的均值函数 <span class="tex-math">\underline{\hspace{2cm}}</span> 和协方差函数 <span class="tex-math">\underline{\hspace{2cm}}</span>，是 <span class="tex-math">\underline{\hspace{2cm}}</span> 过程（严、宽）。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>考虑一简单随机游走序列 <span class="tex-math">X_t = X_{t-1} + \epsilon_t</span>，<span class="tex-math">\epsilon_t \sim \mathrm{WN}(0, \sigma^2)</span>，则其自相关系数 <span class="tex-math">\rho_t(k) = \operatorname{Corr}(X_t, X_{t-k})</span> 为 <span class="tex-math">\underline{\hspace{2.5cm}}</span>，<span class="tex-math">\rho_1(1) \underline{\hspace{1.2cm}} \rho_{99}(1)</span>（<span class="tex-math">&gt;</span>, <span class="tex-math">&lt;</span>）。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>零均值平稳列 <span class="tex-math">X_t</span> 满足 <span class="tex-math">\underline{\hspace{2cm}}</span> 称为非决定性序列，非决定性序列平稳列满足 <span class="tex-math">\underline{\hspace{2cm}}</span> 称为纯非决定的。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设 <span class="tex-math">\{X_t, t = 0, \pm 1, \pm 2, \cdots\}</span> 是满足 <span class="tex-math">\mathrm{MA}(q)</span> 模型 <span class="tex-math tex-display">X_t = \mu + \varepsilon_t + \theta_1\varepsilon_{t-1} + \cdots + \theta_q\varepsilon_{t-q}</span> 的 <span class="tex-math">\mathrm{MA}(q)</span> 序列，则已知 <span class="tex-math">X_t, X_{t-1}, X_{t-2}, \cdots</span> 时，<span class="tex-math">X_{t+l}</span> 的最佳线性预测 <span class="tex-math">\hat{X}_t(l)</span> 的均方误差为 <span class="tex-math">\underline{\hspace{3cm}}</span>（<span class="tex-math">l \le q</span>）。</p>
</dd>
</dl>
</div>

## 二

<div class="exam-body" v-pre>
<p>平稳过程 <span class="tex-math">\mathrm{AR}(3)</span>：<span class="tex-math">X_t = 0.6 X_{t-3} + \epsilon_t</span>，<span class="tex-math">\epsilon_t \sim \mathrm{WN}(0,1)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求过程 <span class="tex-math">X_t</span> 的谱密度 <span class="tex-math">f_X(\lambda)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\gamma_k</span> 为上述过程 <span class="tex-math">X_t</span> 的协方差函数，求 <span class="tex-math tex-display">Y_t = \sum_{j=-\infty}^{\infty} \gamma_j X_{t-j}</span> 的谱密度。</p>
</dd>
</dl>
</div>

## 三（20 分）

<div class="exam-body" v-pre>
<p>考虑如下 <span class="tex-math">\mathrm{GARCH}(1,1)</span> <span class="tex-math tex-display">\begin{align*}
\epsilon_t &amp;= \sigma_t \nu_t, \qquad \nu_t \overset{\text{i.i.d.}}{\sim} N(0,1), \\
\sigma_t^2 &amp;= \omega + \alpha \epsilon_{t-1}^2 + \beta \sigma_{t-1}^2, \qquad \omega &gt; 0,\ \alpha \ge 0,\ \beta \ge 0,\ \alpha + \beta &lt; 1.
\end{align*}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>验证 <span class="tex-math">\{\epsilon_t^2\}</span> 满足非中心的 <span class="tex-math">\mathrm{ARMA}(1,1)</span> <span class="tex-math tex-display">\epsilon_t^2 = \omega + (\alpha + \beta)\epsilon_{t-1}^2 + \eta_t - \beta \eta_{t-1}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算 <span class="tex-math tex-display">\sigma_\eta^2 \equiv E\bigl[\eta_t^2\bigr] = \frac{2\phi_0}{1 - \phi_1} &lt; \infty</span> with <span class="tex-math tex-display">\phi_0 = \frac{\omega^2(1 + \alpha + \beta)}{1 - \alpha - \beta} \qquad \text{and} \qquad \phi_1 = 3\alpha^2 + 2\alpha\beta + \beta^2.</span></p>
</dd>
</dl>
</div>

## 四（18 分）

<div class="exam-body" v-pre>
<p>考虑零均值的平稳序列 <span class="tex-math">\{X_t, t = 0, 1, \ldots\}</span>，其协方差函数记为 <span class="tex-math">\gamma_n</span> 满足 <span class="tex-math">\gamma_0 &gt; 0</span>，当 <span class="tex-math">n \to \infty</span> 时 <span class="tex-math">\gamma_n \to 0</span>，为计算偏相关系数 <span class="tex-math">a_{nn}</span>， <span class="tex-math tex-display">X_{n+1} = a_{n1} X_n + \cdots + a_{nn} X_1 + \epsilon_{n+1}, \qquad \hat{X}_{n+1} = L(X_{n+1} \mid X_n, \ldots, X_1),</span> 预报误差为 <span class="tex-math">\sigma_n^2 = E(X_{n+1} - \hat{X}_{n+1})^2</span>，请利用递推的方式来推导 Levinson 算法：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>利用第 <span class="tex-math">n</span> 步的预测情况，推导第 <span class="tex-math">n+1</span> 步，记 <span class="tex-math">\widetilde{X}_1 = L(X_1 \mid X_{n+1}, \ldots, X_2)</span>，验证 <span class="tex-math tex-display">\hat{X}_{n+2} = a_{n1} X_{n+1} + \cdots + a_{nn} X_2 + \lambda (X_1 - \widetilde{X}_1),</span> 并求出 <span class="tex-math">\lambda</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用 (1) 得出 Levinson 递推公式 <span class="tex-math tex-display">\begin{align*}
a_{n+1,n+1} &amp;= \lambda, \\
a_{n+1,j} &amp;= a_{nj} - \lambda a_{n,n+1-j}, \\
\sigma_{n+1}^2 &amp;= \sigma_n^2 (1 - \lambda^2).
\end{align*}</span></p>
</dd>
</dl>
</div>

## 五（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{X_t, t = 0, \pm 1, \pm 2, \cdots\}</span> 是满足 <span class="tex-math">\mathrm{AR}(2)</span> 模型 <span class="tex-math tex-display">X_t = \frac{1}{25} X_{t-2} + \varepsilon_t</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求出 <span class="tex-math">X_t</span> 的因果形式（用 <span class="tex-math">\varepsilon_t</span> 表示 <span class="tex-math">X_t</span>）。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>试求已知 <span class="tex-math">X_t, X_{t-1}, X_{t-2}, \cdots</span> 时，<span class="tex-math">X_{t+l}</span> 的最佳线性预测 <span class="tex-math">\hat{X}_t(l)</span>，<span class="tex-math">l = 1, 2, \cdots</span>。并求出 <span class="tex-math">\hat{X}_t(l)</span> 的均方误差 <span class="tex-math">E[e_t(l)^2]</span>，<span class="tex-math">l = 1, 2, \cdots</span>。</p>
</dd>
</dl>
</div>
