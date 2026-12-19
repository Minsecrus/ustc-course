---
title: "2020 年春季学期时间序列分析期末试卷及参考解答"
---

# 2020 年春季学期时间序列分析期末试卷及参考解答

<div class="exam-links">

[试题](/math/time-series-analysis/2020-spring-final) / [答案](/math/time-series-analysis/2020-spring-final-answers) / **试题+答案** · [下载 PDF（101 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/time-series-analysis/pdf/2020-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/time-series-analysis/latex/2020-spring-final/2020-spring-final.tex)

</div>

## 一、填空题（34 分，每题只有 1 空的每空 3 分，有两空的每空 2 分）

<div class="exam-body" v-pre>
<p><span class="exam-errata">（勘误：本大题共 7 道 1 空题与 3 道 2 空题，按上述规则合计 33 分，原卷标为 34 分。）</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>下面的过程，若 <span class="tex-math">\alpha &lt; 1</span>， <span class="tex-math tex-display">X_t = \mu + \alpha \sum_{j&lt;t} \varepsilon_j + \varepsilon_t, \quad \epsilon \sim \mathrm{WN}(0, \sigma^2)</span> 是<span class="blank"></span>过程（hint：填写 <span class="tex-math">\mathrm{ARIMA}(p,d,q)</span>，确定 <span class="tex-math">p,d,q</span>）。</p>
<p><strong>【解答】</strong> <span class="tex-math">\mathrm{ARIMA}(0,1,1)</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>如下模型 <span class="tex-math tex-display">(1 - B)(1 - B^4)(1 - 0.43 B^4) Y_t = (1 + 0.22 B)(1 + 0.88 B^4) e_t</span> 是一个周期为<span class="blank"></span>的季节模型，记为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">4</span>，<span class="tex-math">\mathrm{ARIMA}(0,1,1) \times (1,1,1)_4</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">Y_t</span> 是个白噪声序列，模拟一条 <span class="tex-math">n = 400</span> 的 <span class="tex-math">Y_t</span> 序列。若我们进行研究其一阶协方差 <span class="tex-math">\gamma_1</span> 的估计 <span class="tex-math">\hat{\gamma}_1</span>，则 <span class="tex-math">\hat{\gamma}_1</span> 的 <span class="tex-math">95\%</span> 的置信区间<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">[\hat{\gamma}_1 - 0.098\hat{\gamma}_0,\, \hat{\gamma}_1 + 0.098\hat{\gamma}_0]</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>考虑如下的平稳过程，<span class="tex-math">EA = EB = EAB = 0</span>，<span class="tex-math">EA^2 = EB^2 = \sigma^2</span>， <span class="tex-math tex-display">X_t = A \cos(\omega t) + B \sin(\omega t), \quad \omega \in [0, \pi]</span> 证明基于 <span class="tex-math">X_1, X_2, X_3</span> 作最佳线性预测 <span class="tex-math">E[X_4 \mid X_3, X_2, X_1] = \underline{\hspace{3cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">2\cos\omega\, X_3 - X_2</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>某一观测值序列最后 4 期的观测值为 <span class="tex-math">x_{t-3} = 5</span>，<span class="tex-math">x_{t-2} = 5.4</span>，<span class="tex-math">x_{t-1} = 5.8</span>，<span class="tex-math">x_t = 6.2</span>，使用 4 期移动平均法预测 <span class="tex-math">\hat{x}_{t+2}</span> <span class="blank"></span></p>
<p><strong>【解答】</strong> <span class="tex-math">5.75</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>考虑 <span class="tex-math">\mathrm{ARCH}(1)</span> 模型 <span class="tex-math">\epsilon_t = v_t \sqrt{\alpha_0 + \alpha_1 \epsilon_{t-1}^2}</span>，其中 <span class="tex-math">v_t</span> 为高斯白噪声序列 <span class="tex-math">\mathrm{WN}(0, 1)</span>。则 <span class="tex-math">\epsilon_t</span> 的条件方差为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\alpha_0 + \alpha_1 \epsilon_{t-1}^2</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><span class="tex-math">Y_t = \varphi_1 Y_{t-1} + \varphi_2 Y_{t-2} + \varepsilon_t</span>，已知 <span class="tex-math">\rho_1 = 0.4</span>，<span class="tex-math">\rho_2 = 0.2</span>，则 <span class="tex-math">\varphi_1 = \underline{\hspace{2cm}}</span>，<span class="tex-math">\varphi_2 = \underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{8}{21}</span>，<span class="tex-math">\dfrac{1}{21}</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>零均值平稳列 <span class="tex-math">X_t</span> 满足<span class="blank"></span>称为非决定性序列，非决定性序列平稳列满足<span class="blank"></span>称为纯非决定的。</p>
<p><strong>【解答】</strong> 用 <span class="tex-math">\{X_t, t \le n\}</span> 对 <span class="tex-math">X_{n+1}</span> 做线性预测的误差非 <span class="tex-math">0</span>，<span class="tex-math">\lim_{k \to \infty} \sigma_k = \gamma_0</span> <span class="exam-errata">（勘误：若 <span class="tex-math">\sigma_k</span> 表示预测误差标准差，则应为 <span class="tex-math">\lim_{k \to \infty} \sigma_k^2 = \gamma_0</span>（即 <span class="tex-math">\lim_{k \to \infty} \sigma_k = \sqrt{\gamma_0}</span>）；若 <span class="tex-math">\sigma_k</span> 表示预测均方误差则原式成立。）</span></p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>对于满足 <span class="tex-math">\mathrm{MA}(q)</span> 模型 <span class="tex-math tex-display">X_t = \mu + \epsilon_t - \theta_1 \epsilon_{t-1} - \cdots - \theta_q \epsilon_{t-q}</span> 的序列 <span class="tex-math">\{X_t, t = 0, \pm 1, \pm 2, \dots\}</span> 来说，已知 <span class="tex-math">X_t, X_{t-1}, \dots</span> 时，<span class="tex-math">X_{t+l}</span> 的最佳线性预测 <span class="tex-math">\hat{X}_t(l)</span>（<span class="tex-math">0 &lt; l \le q</span>）的均方误差为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">(1 + \theta_1^2 + \cdots + \theta_{l-1}^2)\sigma^2</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>若 <span class="tex-math">\{X_t, t \in T\}</span> 为白噪声序列，则协方差函数 <span class="tex-math">\gamma(s, t) = \underline{\hspace{2cm}}</span>，<span class="tex-math">t, s \in T</span>，<span class="tex-math">t \neq s</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">0</span></p>
</dd>
</dl>
</div>

## 二、（12 分）

<div class="exam-body" v-pre>
<p>考虑以下 <span class="tex-math">\mathrm{ARMA}(1,1)</span> 模型 <span class="tex-math tex-display">(1 - 0.4 B) X_t = (1 + 0.8 B) \varepsilon_t, \quad \varepsilon_t \sim \mathrm{WN}(0, \sigma^2),</span> 计算 <span class="tex-math">X_{t+k}</span> 与 <span class="tex-math">\varepsilon_t</span> 的互相关系数函数 <span class="tex-math">\rho_{X,\varepsilon}(k)</span>。<span class="tex-math">\left(\rho_{X,\varepsilon}(k) = \dfrac{\operatorname{Cov}(X_{t+k}, \varepsilon_t)}{\sqrt{\operatorname{Var}(X_{t+k})\operatorname{Var}(\varepsilon_t)}}\right)</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
X_t &amp;= \frac{1 + 0.8\mathscr{B}}{1 - 0.4\mathscr{B}} \epsilon_t \\
    &amp;= (1 + 0.8\mathscr{B}) \sum_{i=0}^{\infty} 0.4^i \mathscr{B}^i \epsilon_t \\
    &amp;= \epsilon_t + 3 \sum_{i=1}^{\infty} 0.4^i \epsilon_{t-i}
\end{align*}</span> 故 <span class="tex-math">\operatorname{Var}(X_t) = \left[1 + 9 \sum_{i=1}^{\infty} 0.4^{2i}\right]\sigma^2 = \dfrac{19}{7}\sigma^2</span>， <span class="tex-math tex-display">\operatorname{Cov}(X_{t+k}, \epsilon_t) = \begin{cases}
\sigma^2, &amp; k = 0, \\
3 \times 0.4^k \sigma^2, &amp; k &gt; 0, \\
0, &amp; k &lt; 0.
\end{cases}</span> <span class="tex-math">\operatorname{Var}(\epsilon_t) = \sigma^2</span>，故 <span class="tex-math tex-display">\rho_{X,\epsilon}(k) = \begin{cases}
0, &amp; k &lt; 0, \\
\sqrt{\dfrac{7}{19}}, &amp; k = 0, \\
\sqrt{\dfrac{7}{19}} \times 3 \times 0.4^k, &amp; k &gt; 0.
\end{cases}</span> <span class="exam-note">（注：原参考解答批注：“有些同学把根号化成了小数，也被认为是正确的。”）</span></p>
</div>

## 三、（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{X_t, t = \pm 1, \pm 2, \dots\}</span> 是满足 <span class="tex-math">\mathrm{AR}(2)</span> 模型 <span class="tex-math tex-display">X_t = \frac{1}{9} X_{t-2} + \epsilon_t, \quad \epsilon_t \sim \mathrm{WN}(0, \sigma^2)</span> 的 <span class="tex-math">\mathrm{AR}(2)</span> 序列。求</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>已知 <span class="tex-math">X_t, X_{t-1}, \dots</span> 时，<span class="tex-math">X_{t+l}</span> 的最佳线性预测 <span class="tex-math">\hat{X}_t(l)</span>。</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>试求 1) 中 <span class="tex-math">\hat{X}_t(l)</span> 的均方误差 <span class="tex-math">E[e_t(l)^2]</span>，<span class="tex-math">l = 1, 2, \dots</span>（用 <span class="tex-math">\{X_t, t = \pm 1, \pm 2, \dots\}</span> 的自协方差函数表示。）</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>试求极限 <span class="tex-math">\lim_{l \to \infty} E[e_t(l)^2]</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 讨论：<span class="tex-math">l = 2k</span> 时，<span class="tex-math">\hat{X}_t(l) = \dfrac{1}{9^k} X_t</span>；<span class="tex-math">l = 2k - 1</span> 时，<span class="tex-math">\hat{X}_t(l) = \dfrac{1}{9^k} X_{t-1}</span>。</p>
<p>对应的预测方差为 <span class="tex-math">\operatorname{Var}(\hat{X}_t(l) - X_{t+l}) = \left(1 + \dfrac{1}{9^{2k}}\right)\gamma_0 - \dfrac{2}{9^k}\gamma_{2k}</span>。</p>
<p>由此易知预测方差趋于 <span class="tex-math">\gamma_0</span>。</p>
</div>

## 四、（18 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">Y_t</span> 为 <span class="tex-math">t</span> 时段股票的收益，<span class="tex-math">X_t</span> 为这个时段的通货膨胀率，假定 <span class="tex-math">\mathrm{GARCH\text{-}M}</span> 模型为 <span class="tex-math">Y_t = 0.05 + 0.3 X_t + 0.2 h_t + \epsilon_t</span>，其中 <span class="tex-math">\epsilon_t = v_t \sqrt{1 + 0.05 \epsilon_{t-1}^2}</span>，<span class="tex-math">h_t = \operatorname{Var}(\epsilon_t \mid \epsilon_{t-1}, \dots)</span> 和 <span class="tex-math">v_t</span> 为相互独立的 <span class="tex-math">N(0, 1)</span> 随机变量<span class="exam-errata">（勘误：原文语序有误，应为“<span class="tex-math">h_t = \operatorname{Var}(\epsilon_t \mid \epsilon_{t-1}, \dots)</span>，且 <span class="tex-math">v_t</span> 为相互独立的 <span class="tex-math">N(0,1)</span> 随机变量”。）</span>。求</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">E(Y_t \mid X_t = 0.1,\, \epsilon_{t-1} = 0.6)</span> 为多少？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\operatorname{Var}(Y_t \mid X_t = 0.1,\, \epsilon_{t-1} = 0.6)</span> 为多少？</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">Y_t</span> 在给定 <span class="tex-math">X_t</span> 及 <span class="tex-math">\epsilon_{t-1}</span> 下的分布是否为正态？为什么？</p>
</dd>
</dl>
<p><strong>【解答】</strong> 参见 1、2 习题课讲义。</p>
<p>参见 2019 年期末试卷，答案为 <span class="tex-math">0.2836</span>，<span class="tex-math">1.018</span>，是正态分布。<span class="exam-note">（注：原解答未给出第 (3) 问的理由。）</span></p>
</div>

## 五、（16 分）

<div class="exam-body" v-pre>
<p>对于 <span class="tex-math">\mathrm{ARMA}(1,1)</span> 模型 <span class="tex-math tex-display">X_t = \phi_0 + \phi_1 X_{t-1} + \varepsilon_t - \theta_1 \varepsilon_{t-1}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>试求模型的传递形式。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
(1 - \phi_1 \mathscr{B}) X_t &amp;= \phi_0 + (1 - \theta_1 \mathscr{B}) \epsilon_t \\
X_t &amp;= \frac{\phi_0}{1 - \phi_1 \mathscr{B}} + \frac{1 - \theta_1 \mathscr{B}}{1 - \phi_1 \mathscr{B}} \epsilon_t \\
    &amp;= \frac{\phi_0}{1 - \phi_1} + (1 - \theta_1 \mathscr{B}) \sum_{i=0}^{\infty} \phi_1^i \mathscr{B}^i \epsilon_t \\
    &amp;= \frac{\phi_0}{1 - \phi_1} + (1 - \theta_1 \mathscr{B}) \sum_{i=0}^{\infty} \phi_1^i \epsilon_{t-i} \\
    &amp;= \frac{\phi_0}{1 - \phi_1} + \sum_{i=1}^{\infty} \phi_1^i \epsilon_{t-i} - \theta_1 \sum_{i=1}^{\infty} \phi_1^i \epsilon_{t-i-1} \\
    &amp;= \frac{\phi_0}{1 - \phi_1} + \epsilon_t + \left(1 - \frac{\theta_1}{\phi_1}\right) \sum_{i=1}^{\infty} \phi_1^i \epsilon_{t-i}
\end{align*}</span> <span class="exam-errata">（勘误：倒数第二行两处求和下限原解答均误写为 <span class="tex-math">i = 1</span>，应为 <span class="tex-math">i = 0</span>（漏写 <span class="tex-math">\epsilon_t</span> 与 <span class="tex-math">-\theta_1 \epsilon_{t-1}</span>）；末行结果正确（需假设 <span class="tex-math">|\phi_1| &lt; 1</span> 且 <span class="tex-math">\phi_1 \neq 0</span>；若写作 <span class="tex-math">(\phi_1 - \theta_1)\sum_{i=1}^{\infty} \phi_1^{i-1} \epsilon_{t-i}</span> 则同时涵盖 <span class="tex-math">\phi_1 = 0</span>）。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>试求模型的逆转形式。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\epsilon_t &amp;= \frac{1 - \phi_1 \mathscr{B}}{1 - \theta_1 \mathscr{B}} X_t - \frac{\phi_0}{1 - \theta_1 \mathscr{B}} \\
           &amp;= -\frac{\phi_0}{1 - \theta_1} + X_t + \left(1 - \frac{\phi_1}{\theta_1}\right) \sum_{i=1}^{\infty} \theta_1^i X_{t-i}
\end{align*}</span> <span class="exam-note">（注：此处需假设 <span class="tex-math">|\theta_1| &lt; 1</span> 且 <span class="tex-math">\theta_1 \neq 0</span>；若 <span class="tex-math">\theta_1 = 0</span>，则 <span class="tex-math">\epsilon_t = -\phi_0 + X_t - \phi_1 X_{t-1}</span>。）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>试求满足模型的 <span class="tex-math">\mathrm{ARMA}(1,1)</span> 序列 <span class="tex-math">\{X_t, t = 0, \pm 1, \pm 2, \cdots\}</span> 的均值和自协方差函数。</p>
<p><strong>【解答】</strong> 对 1. 中结果求期望，得 <span class="tex-math">E(X_t) = \dfrac{\phi_0}{1 - \phi_1}</span>。</p>
<p><span class="tex-math">k = 0</span> 时： <span class="tex-math tex-display">\begin{align*}
\operatorname{Cov}(X_t, X_t) &amp;= \left[1 + \left(1 - \frac{\theta_1}{\phi_1}\right)^2 \frac{\phi_1^2}{1 - \phi_1^2}\right]\sigma^2 \\
                             &amp;= \left[1 + \frac{(\phi_1 - \theta_1)^2}{1 - \phi_1^2}\right]\sigma^2
\end{align*}</span></p>
<p><span class="tex-math">k &gt; 0</span> 时： <span class="tex-math tex-display">\begin{align*}
\operatorname{Cov}(X_t, X_{t+k}) &amp;= \left[\left(1 - \frac{\theta_1}{\phi_1}\right)\phi_1^k + \left(1 - \frac{\theta_1}{\phi_1}\right)^2 \frac{\theta_1^{k+2}}{1 - \phi_1^2}\right]\sigma^2 \\
                                 &amp;= \left[\left(1 - \frac{\theta_1}{\phi_1}\right) + \frac{(\theta_1 - \phi_1)^2}{1 - \phi_1^2}\right]\phi_1^k \sigma^2
\end{align*}</span> <span class="exam-errata">（勘误：<span class="tex-math">k &gt; 0</span> 时第一行分式分子原解答误写为 <span class="tex-math">\theta_1^{k+2}</span>，应为 <span class="tex-math">\phi_1^{k+2}</span>；第二行结果正确（对 <span class="tex-math">k &lt; 0</span>，由对称性有 <span class="tex-math">\operatorname{Cov}(X_t, X_{t+k}) = \operatorname{Cov}(X_t, X_{t-k})</span>）。）</span></p>
</dd>
</dl>
</div>
