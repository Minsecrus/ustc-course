---
title: "2026 年春季学期时间序列分析（A）期末试卷（回忆版）"
---

# 2026 年春季学期时间序列分析（A）期末试卷（回忆版）

<div class="exam-links">

[下载 PDF（69 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/time-series-analysis/pdf/2026-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/time-series-analysis/latex/2026-spring-final/2026-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（1）在 <span class="tex-math">\mathrm{GARCH}(p,q)</span> 模型 <span class="tex-math">\epsilon_t = \left(\alpha_0 + \sum_{i=1}^{p} \alpha_i \epsilon_{t-i}^2 + \sum_{j=1}^{q} \beta \sigma_{t-j}^2\right)^{\frac{1}{2}} v_t</span> 中<span class="exam-errata">（勘误：原文求和项 <span class="tex-math">\beta\sigma_{t-j}^2</span> 疑漏下标 <span class="tex-math">j</span>，应为 <span class="tex-math">\beta_j\sigma_{t-j}^2</span>）</span>，写出 <span class="tex-math">\sigma_t^2</span> 的定义，并说明 <span class="tex-math">v_t, \alpha_i, \beta_i</span> 应满足的条件。</p>
<p>（2）设 <span class="tex-math">\{\varepsilon_t\}</span> 为 <span class="tex-math">\mathrm{GARCH}(p,q)</span> 过程，且 <span class="tex-math">\mathbb{E}v_t^4 &lt; \infty</span>，<span class="tex-math">\mathbb{E}\varepsilon_t^4 &lt; \infty</span>，证明 <span class="tex-math">\{\varepsilon_t^2\}</span> 为 <span class="tex-math">\mathrm{ARMA}(p,q)</span> 过程。<span class="exam-errata">（勘误：未显式约定 <span class="tex-math">p \ge q</span> 时，一般应为 <span class="tex-math">\mathrm{ARMA}(\max(p,q), q)</span> 过程）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\mathrm{ARIMA}(p,1,q)</span> 过程是否平稳？说明理由。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math tex-display">X_t = 0.4 X_{t-1} + \varepsilon_t + 0.2 \varepsilon_{t-1}.</span> 写出其 Wold 表示，求 Wold 系数和新息序列，并证明该过程为纯非决定性过程。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>已知 <span class="tex-math">\mathrm{AR}(2)</span> 过程满足 <span class="tex-math">\rho_1 = 0.7</span>，<span class="tex-math">\rho_2 = 0.5</span>，求 <span class="tex-math">\mathrm{AR}(2)</span> 过程的具体形式。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>对于 <span class="tex-math">\mathrm{AR}(p)</span> 模型 <span class="tex-math tex-display">X_t = \sum_{i=1}^{p} a_i X_{t-i} + \epsilon_t</span> 利用 <span class="tex-math">(X_1, \dots, X_n)</span> 对 <span class="tex-math">X_{n+k}</span>（<span class="tex-math">n &gt; p,\, k \ge 1</span>）作最佳线性预测，写出其表达式和推导过程。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">\{\omega_t\}_{t \ge 1}</span> 为 <span class="tex-math">\mathrm{WN}(0, \sigma_\omega^2)</span>，<span class="tex-math">\phi \in (-1, 1)</span>。过程 <span class="tex-math">\{X_t\}_{t \ge 0}</span> 满足 <span class="tex-math tex-display">X_t = \phi X_{t-1} + \omega_t, \qquad t = 1, 2, \dots,</span> 且 (1)–(4) 问中 <span class="tex-math">X_0 = \omega_0</span>。<span class="exam-recall-note">（回忆版注：原文未明确说明 <span class="tex-math">\omega_0</span> 的分布及与 <span class="tex-math">\{\omega_t\}_{t \ge 1}</span> 的关系，疑隐含 <span class="tex-math">\{\omega_t\}_{t \ge 0}</span> 为 <span class="tex-math">\mathrm{WN}(0, \sigma_\omega^2)</span>）</span> 求：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>证明 <span class="tex-math">X_t = \sum_{j=0}^{t} \phi^j \omega_{t-j}</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>求 <span class="tex-math">\mathbb{E}(X_t)</span>；</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>求 <span class="tex-math">\operatorname{Var}(X_t)</span>；</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>证明 <span class="tex-math">\operatorname{Cov}(X_{t+h}, X_t) = \phi^h \operatorname{Var}(X_t)</span>；</p>
</dd>
<dt><span>（5）</span></dt>
<dd>
<p><span class="tex-math">X_0</span> 取何值时，<span class="tex-math">\{X_t\}</span> 为平稳过程？说明理由。</p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>若 <span class="tex-math">\{X_t\}</span> 为可逆 <span class="tex-math">\mathrm{ARMA}</span> 过程，设 <span class="tex-math tex-display">Y_t = \sum_{j=-\infty}^{\infty} \gamma_j X_{t-j}.</span> 求 <span class="tex-math">\{Y_t\}</span> 的谱密度并证明其为 <span class="tex-math">\mathrm{ARMA}</span> 过程。<span class="exam-recall-note">（回忆版注：原文未说明系数 <span class="tex-math">\gamma_j</span> 的定义，疑指 <span class="tex-math">\{X_t\}</span> 的自协方差函数 <span class="tex-math">\gamma_X(j)</span>）</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设 <span class="tex-math tex-display">X_t = \sum_{j=1}^{p} a_j X_{t-j} + \epsilon_t</span> 为 <span class="tex-math">\mathrm{AR}(p)</span> 过程，其中 <span class="tex-math">\{\varepsilon_t\} \sim \mathrm{WN}(0, \sigma^2)</span>，记 <span class="tex-math">a_0 = -1</span>。证明其逆自协方差函数满足 <span class="tex-math tex-display">\gamma_k = \begin{cases}
\displaystyle \sigma^2 \sum_{j=0}^{p-k} a_j a_{j+k}, &amp; 0 \le k \le p, \\[10pt]
0, &amp; k &gt; p.
\end{cases}</span></p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>若 <span class="tex-math">\{X_t\}</span> 为 <span class="tex-math">\mathrm{ARMA}</span> 过程，<span class="tex-math">\{Y_t\}</span> 为与 <span class="tex-math">\{X_t\}</span> 独立的白噪声，证明 <span class="tex-math">\{X_t + Y_t\}</span> 仍为 <span class="tex-math">\mathrm{ARMA}</span> 过程。</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathrm{ARMA}(1,1)</span> 过程满足 <span class="tex-math tex-display">X_t = a X_{t-1} + \varepsilon_t + b \varepsilon_{t-1}, \qquad \{\varepsilon_t\} \sim \mathrm{WN}(0, \sigma^2).</span> 求其自协方差函数 <span class="tex-math">\gamma_k</span>。</p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>设 <span class="tex-math">\{X_t\}</span> 为零均值平稳过程，其谱密度函数为 <span class="tex-math tex-display">f_X(\lambda) = \frac{1}{2\pi}\left(\frac{2}{3} + \frac{5}{18\cos\lambda - 30}\right), \qquad \lambda \in [-\pi, \pi).</span> 求 <span class="tex-math">\{X_t\}</span> 的自协方差函数 <span class="tex-math">\gamma_X(k)</span>。</p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>设 <span class="tex-math">\{X_t\}</span> 为零均值平稳过程，且 <span class="tex-math">\rho_1 = 0.6</span>，<span class="tex-math">\rho_2 = 0.4</span>，<span class="tex-math">\rho_3 = 0.3</span>。求其三阶偏自相关系数。</p>
</dd>
</dl>
</div>
