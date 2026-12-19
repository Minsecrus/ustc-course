---
title: "2019 年春季学期时间序列分析期末试卷参考解答"
---

# 2019 年春季学期时间序列分析期末试卷参考解答

<div class="exam-links">

[试题](/math/time-series-analysis/2019-spring-final) / **答案** / [试题+答案](/math/time-series-analysis/2019-spring-final-with-answers) · [下载 PDF（92 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/time-series-analysis/pdf/2019-spring-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/time-series-analysis/latex/2019-spring-final/2019-spring-final.tex)

</div>

## 一、填空题（每题 2 分，共 32 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\cos(\omega(s-t))</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">-1 &lt; a &lt; 0.9</span>。<span class="exam-errata">（勘误：由平稳性条件 <span class="tex-math">1 - 0.1z + az^2 \ne 0</span>（<span class="tex-math">|z| \le 1</span>）得 <span class="tex-math">a &gt; -0.9</span> 且 <span class="tex-math">|a| &lt; 1</span>，应为 <span class="tex-math">-0.9 &lt; a &lt; 1</span>）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1}{1 + \theta_1 + \cdots + \theta_q}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{\sigma^2}{2\pi}\left|\dfrac{B(e^{i\lambda})}{A(e^{i\lambda})}\right|^2</span>，其中 <span class="tex-math">A(z) = 1 - \phi_1 z - \cdots - \phi_p z^p</span>，<span class="tex-math">B(z) = 1 + \theta_1 z + \cdots + \theta_q z^q</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">12</span>；<span class="tex-math">\mathrm{SARIMA}(0,0,1) \times (0,1,0)_{12}</span><span class="exam-errata">（勘误：因 <span class="tex-math">|\Phi| &lt; 1</span> 无季节差分而含 <span class="tex-math">1</span> 阶季节自回归项，应记为 <span class="tex-math">\mathrm{SARIMA}(0,0,1) \times (1,0,0)_{12}</span>（即 <span class="tex-math">\mathrm{ARMA}(0,1) \times (1,0)_{12}</span>））</span>；<span class="tex-math">\dfrac{1+\theta^2}{1-\Phi^2}\sigma^2</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>白噪声；<span class="tex-math">\chi^2</span>；该序列为 i.i.d. 的白噪声。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>差分 <span class="tex-math">d</span> 次平稳。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>用 <span class="tex-math">\{X_t, t \le n\}</span> 对 <span class="tex-math">X_{n+1}</span> 做线性预测的误差非零；<span class="tex-math">\lim_{k\to\infty} \sigma_k^2 = \gamma_0</span>。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{a_1}{1 - a_2}</span>；<span class="tex-math">a_2</span>；<span class="tex-math">0</span>。</p>
</dd>
</dl>
</div>

## 二、简单计算题（每题 8 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math tex-display">\hat{a}_1 = \frac{1 - \hat{\rho}_2}{1 - \hat{\rho}_1^2}\hat{\rho}_1 \approx 1.435, \qquad \hat{a}_2 = \frac{\hat{\rho}_2 - \hat{\rho}_1^2}{1 - \hat{\rho}_1^2}\hat{\rho}_1 \approx -0.721.</span> <span class="exam-errata">（勘误：<span class="tex-math">\hat{a}_2</span> 公式多乘了 <span class="tex-math">\hat{\rho}_1</span>，应为 <span class="tex-math">\hat{a}_2 = \frac{\hat{\rho}_2 - \hat{\rho}_1^2}{1 - \hat{\rho}_1^2}</span>；数值结果 <span class="tex-math">-0.721</span> 是按正确公式算出的）</span></p>
<p><span class="tex-math tex-display">\hat{\sigma}^2 = \hat{\gamma}_0(1 - \hat{a}_1\hat{\rho}_1 - \hat{a}_2\hat{\rho}_2) \approx 1.219.</span> <span class="exam-errata">（勘误：按题给数据与未舍入的 <span class="tex-math">\hat{a}_1, \hat{a}_2</span> 计算得 <span class="tex-math">\hat{\sigma}^2 \approx 1.232</span>（用舍入值 <span class="tex-math">1.435, -0.721</span> 得约 <span class="tex-math">1.235</span>））</span></p>
<p><span class="tex-math">\because \sqrt{n}(\hat{a}_1 - a_1, \hat{a}_2 - a_2) \to n(0, \sigma^2 \Gamma_2^{-1})</span>， <span class="tex-math tex-display">\therefore \mathrm{Cov}(\vec{a}) = \frac{1}{n}\hat{\sigma}^2 \hat{\Gamma}_2^{-1} = \frac{1}{144} \times 1.219 \times \begin{pmatrix} \hat{\gamma}_0 &amp; \hat{\gamma}_1 \\ \hat{\gamma}_1 &amp; \hat{\gamma}_0 \end{pmatrix}^{-1} \approx \begin{pmatrix} 0.003 &amp; -0.002 \\ -0.002 &amp; 0.003 \end{pmatrix}.</span> <span class="exam-errata">（勘误：非对角元按 <span class="tex-math">\hat{\sigma}^2 = 1.219</span>（或 <span class="tex-math">1.232</span>）计算均约为 <span class="tex-math">-0.00275</span>（或 <span class="tex-math">-0.00278</span>），保留三位小数应为 <span class="tex-math">-0.003</span>；另此处 <span class="tex-math">\mathrm{Cov}(\vec{a})</span> 实指 <span class="tex-math">\mathrm{Cov}(\hat{\mathbf{a}})</span>）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>直接累加得 <span class="tex-math">X_t = tc + \epsilon_1 + \cdots + \epsilon_t + \eta_t - \eta_0 + X_0</span>， <span class="tex-math tex-display">\therefore \mathrm{Cov}(X_t, X_s) =
\begin{cases}
t\sigma_\epsilon^2, &amp; t &lt; s, \\
t\sigma_\epsilon^2 + \sigma_\eta^2, &amp; t = s,
\end{cases}
\qquad E(X_t) = tc + X_0 - \eta_0.</span> <span class="exam-note">（注：此处将初值 <span class="tex-math">X_0, \eta_0</span> 视为已知常数；且协方差式只列出了 <span class="tex-math">t \le s</span> 的情形，由对称性 <span class="tex-math">t &gt; s</span> 时为 <span class="tex-math">s\sigma_\epsilon^2</span>。）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math tex-display">\therefore \mathrm{Cov}(X_t, X_{t+k}) = \mathrm{Cov}(\epsilon_t + \theta \epsilon_{t-12},\, \epsilon_{t+k} + \theta \epsilon_{t+k-12}) =
\begin{cases}
(1+\theta^2)\sigma^2, &amp; k = 0, \\
\theta\sigma^2, &amp; k = 12, \\
0, &amp; k \ne 0, 12.
\end{cases}</span> <span class="tex-math tex-display">\therefore \rho_k =
\begin{cases}
1, &amp; k = 0, \\
\dfrac{\theta}{1+\theta^2}, &amp; k = 12, \\
0, &amp; k \ne 0, 12.
\end{cases}</span> <span class="exam-note">（注：原文仅写出 <span class="tex-math">k \ge 0</span> 的情形；由对称性，当 <span class="tex-math">k = -12</span> 时同样有 <span class="tex-math">\mathrm{Cov}(X_t, X_{t-12}) = \theta\sigma^2</span>、<span class="tex-math">\rho_{-12} = \frac{\theta}{1+\theta^2}</span>。）</span></p>
</dd>
</dl>
</div>

## 三、计算题（共 44 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
\hat{Y}_{t+1} &amp;= 40 + E(\epsilon_{t+1}) - 0.6 \epsilon_t + 0.8 \epsilon_{t-1} = 35.6, \\
\hat{Y}_{t+2} &amp;= 40 + E(\epsilon_{t+2}) - 0.6 E(\epsilon_{t+1} + 0.8 \epsilon_t) = 41.6.
\end{align*}</span> <span class="exam-errata">（勘误：第二式应为 <span class="tex-math">40 + E(\epsilon_{t+2}) - 0.6 E(\epsilon_{t+1}) + 0.8 \epsilon_t = 41.6</span>，原文误将 <span class="tex-math">+0.8\epsilon_t</span> 括入 <span class="tex-math">-0.6E(\cdot)</span> 中）</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\because \hat{Y}_{t+1} \stackrel{d}{=} 35.6 + \epsilon_{t+1}</span>，<span class="tex-math">\hat{Y}_{t+2} \stackrel{d}{=} 41.6 + \epsilon_{t+2} - 0.6 \epsilon_{t+1}</span><span class="exam-errata">（勘误：左端应为真实值 <span class="tex-math">Y_{t+1}, Y_{t+2}</span>，而非预测值 <span class="tex-math">\hat{Y}_{t+1}, \hat{Y}_{t+2}</span>）</span>，</p>
<p><span class="tex-math">\epsilon_{t+1}, \epsilon_{t+2} \sim N(0, 20)</span>，</p>
<p><span class="tex-math">\therefore \hat{Y}_{t+1}</span> 的 <span class="tex-math">95\%</span> CI 为 <span class="tex-math">(35.6 - 1.96\sqrt{20},\, 35.6 + 1.96\sqrt{20}) \approx (26.835,\, 44.365)</span>，</p>
<p><span class="tex-math">\therefore \hat{Y}_{t+2}</span> 的 <span class="tex-math">95\%</span> CI 为 <span class="tex-math">(41.6 - 1.96 \times (1+0.6^2)\sqrt{20},\, 41.6 + 1.96 \times (1+0.6^2)\sqrt{20}) \approx (31.378,\, 51.822)</span>。<span class="exam-errata">（勘误：原文 <span class="tex-math">(1+0.6^2)</span> 漏写根号，应为 <span class="tex-math">\sqrt{1+0.6^2}\sqrt{20}</span>；末尾数值 <span class="tex-math">(31.378, 51.822)</span> 是按带根号式算出的）</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\because \gamma_0 = 40</span>，<span class="tex-math">\gamma_1 = \mathrm{Cov}(Y_t, Y_{t-1}) = -21.6</span>，<span class="tex-math">\gamma_2 = \mathrm{Cov}(Y_t, Y_{t-2}) = 16</span>，<span class="tex-math">\gamma_k = 0\ (k &gt; 2)</span>，</p>
<p><span class="tex-math">\therefore f(\lambda) = \dfrac{1}{2\pi}\sum_{k=-2}^{k=2} \gamma_k e^{-ik\lambda} = \dfrac{1}{2\pi}(40 - 43.2\cos(\lambda) + 32\cos(2\lambda))</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\because v_t \sim N(0,1)</span>，<span class="tex-math">\epsilon_t = v_t\sqrt{1 + 0.05\epsilon_{t-1}^2}</span>，</p>
<p><span class="tex-math">\therefore \epsilon_t\big|_{\epsilon_{t-1}=\epsilon} \sim N\bigl(0, \sqrt{1 + 0.05\epsilon^2}\bigr)</span><span class="exam-errata">（勘误：此处第二参数应为方差 <span class="tex-math">1 + 0.05\epsilon^2</span>，原文多加了根号）</span>，</p>
<p><span class="tex-math">\therefore h_t = \mathrm{Var}(\epsilon_t\big|_{\epsilon_{t-1}=\epsilon}) = 1 + 0.05\epsilon^2</span> 是一个常数。</p>
<p><span class="tex-math">\therefore E(Y_t \mid X_t = 0.1, \epsilon_{t-1} = 0.6) = 0.05 + 0.3 \times 0.1 + 0.2 \times (1 + 0.05 \times 0.6^2) = 0.2836</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>易知 <span class="tex-math">\mathrm{Var}(Y_t \mid X_t = 0.1, \epsilon_{t-1} = 0.6) = \mathrm{Var}(\epsilon_t\big|_{\epsilon_{t-1}=0.6}) = 1 + 0.05 \times 0.6^2 = 1.018</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>由上面推导得 <span class="tex-math">Y_t \mid X_t = x, \epsilon_{t-1} = \epsilon \sim N(0.25 + 0.3x + 0.01\epsilon^2,\, 1 + 0.05\epsilon^2)</span> 服从正态分布。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>不妨令 <span class="tex-math">s &lt; t</span>。</p>
<p>case1<span class="tex-math">1 \le t &lt; s \le m</span><span class="exam-errata">（勘误：与前文“不妨令 <span class="tex-math">s &lt; t</span>”矛盾，应为 <span class="tex-math">1 \le s &lt; t \le m</span>；且全文未单独列出 <span class="tex-math">s = t</span> 的情形）</span></p>
<p><span class="tex-math">E(Y_t Y_s) = \dfrac{1}{\sigma^2} E(X_t X_s) = \dfrac{1}{\sigma^2} \gamma_{t-s}</span>。</p>
<p>记 <span class="tex-math">\{\gamma_k\}</span> 为 <span class="tex-math">\{X_t\}</span> 的自协方差函数，则：</p>
<p>当 <span class="tex-math">k &lt; q</span>，<span class="tex-math">\gamma_k = \sum_{j=1}^{p} a_j \gamma_{k-j} + \sum_{j=0}^{q} b_j \psi_{j-k} \sigma^2</span>，其中 <span class="tex-math tex-display">\psi_j =
\begin{cases}
1, &amp; j = 0, \\
b_j + \sum_{k=1}^{p} a_k \psi_{j-k}, &amp; j = 1, \dots, q, \\
0, &amp; \text{else.}
\end{cases}</span> 当 <span class="tex-math">k = q</span>，<span class="tex-math">\gamma_k = \sum_{j=1}^{p} a_j \gamma_{k-j} + \sigma^2 b_q</span>。</p>
<p>当 <span class="tex-math">k &gt; q</span>，<span class="tex-math">\gamma_k = \sum_{j=1}^{p} a_j \gamma_{k-j}</span>。</p>
<p>case2<span class="tex-math">1 \le s \le m &lt; t</span> <span class="tex-math tex-display">E(Y_t Y_s) = \frac{1}{\sigma^2} E\!\left(X_s\left(X_t - \sum_{j=1}^{p} a_j X_{t-j}\right)\right) =
\begin{cases}
\dfrac{1}{\sigma^2}\left(\gamma_{t-s} - \sum_{j=1}^{p} a_j \gamma_{t-s-j}\right), &amp; t - s &lt; q, \\
0, &amp; t - s \ge q.
\end{cases}</span> <span class="exam-errata">（勘误：当 <span class="tex-math">t - s = q</span> 时，<span class="tex-math">E(Y_t Y_s) = b_q \ne 0</span>，故分段条件应为 <span class="tex-math">t - s \le q</span> 与 <span class="tex-math">t - s &gt; q</span>）</span></p>
<p>case3<span class="tex-math">m &lt; s &lt; t</span> <span class="tex-math tex-display">E(Y_t Y_s) = \frac{1}{\sigma^2} E\!\left[\left(\sum_{j=0}^{q} b_j \epsilon_{t-j}\right)\left(\sum_{j=0}^{q} b_j \epsilon_{s-j}\right)\right] =
\begin{cases}
\sum_{j=0}^{q} b_j b_{j+t-s}, &amp; t - s \le q, \\
0, &amp; t - s &gt; q.
\end{cases}</span> 其中 <span class="tex-math">b_0 = 1</span>。<span class="exam-note">（注：此处默认当 <span class="tex-math">r &gt; q</span> 时 <span class="tex-math">b_r = 0</span>，否则求和上限应为 <span class="tex-math">q - (t - s)</span>。）</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>令 <span class="tex-math">A(L) X_t = B(L) \epsilon_t</span>，其中 <span class="tex-math">A(L) = 1 - \sum_{j=1}^{p} a_j L^j</span>，<span class="tex-math">B(L) = 1 + \sum_{j=1}^{q} b_j L^j</span>，</p>
<p>则 <span class="tex-math">A(L) z_t = B(L) \epsilon_t + A(L) \eta_t</span>。</p>
<p><span class="tex-math">\because \{\epsilon_t\}</span> 和 <span class="tex-math">\{\eta_t\}</span> 独立，</p>
<p><span class="tex-math">\therefore B(L)\epsilon_t + A(L)\eta_t</span> 可以看成 <span class="tex-math">\mathrm{MA}(m)</span> 序列，其中 <span class="tex-math">m = \max(p, q)</span>。</p>
<p>所以 <span class="tex-math">\{z_t\} \sim \mathrm{ARMA}(p, m)</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
