---
title: "2022 年秋季学期时间序列分析期末试卷参考解答"
---

# 2022 年秋季学期时间序列分析期末试卷参考解答

<div class="exam-links">

[试题](/math/time-series-analysis/2022-fall-final) / **答案** / [试题+答案](/math/time-series-analysis/2022-fall-final-with-answers) · [下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/time-series-analysis/pdf/2022-fall-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/time-series-analysis/latex/2022-fall-final/2022-fall-final.tex)

</div>

## 一、填空选择题（32 分，每题只有 1 空的每空 3 分，有两空的每空 2 分，3 空每空 1 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\begin{cases}
1, &amp; t\text{ 为偶数且 } k = 1, \\
0, &amp; \text{else}
\end{cases}</span>；非平稳 <span class="exam-errata">（勘误：原解答漏写 <span class="tex-math">k = 0</span>（对所有 <span class="tex-math">t</span> 均有 <span class="tex-math">\gamma_0 = 1</span>）以及 <span class="tex-math">t</span> 为奇数且 <span class="tex-math">k = -1</span> 的情形（此时 <span class="tex-math">\gamma_{-1} = 1</span>）；完整结果应为：当 <span class="tex-math">k = 0</span>，或 <span class="tex-math">t</span> 为偶数且 <span class="tex-math">k = 1</span>，或 <span class="tex-math">t</span> 为奇数且 <span class="tex-math">k = -1</span> 时取 <span class="tex-math">1</span>，其余情形取 <span class="tex-math">0</span>。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\gamma_k(X_t, X_{t+k}) = \begin{cases}
6\sigma^2, &amp; k = 0, \\
2\sigma^2, &amp; |k| = 1, \\
0, &amp; |k| &gt; 1
\end{cases}</span>；<span class="tex-math">\operatorname{Corr}(X_t, Z_{t+k}) = 0</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">-1 &lt; a &lt; 0.5</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{\alpha_0}{1 - \alpha_1}</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">5.75</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><span class="tex-math">4\pi^2 f^3(\lambda)</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>白噪声；<span class="tex-math">\chi^2</span> 分布或者正态分布；<span class="tex-math">\{x_t\}</span> 是独立白噪声。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1}{1 - \frac{1}{2}\phi_1 - \cdots - \left(\frac{1}{2}\right)^p \phi_p}</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p><span class="tex-math">8/21</span>，<span class="tex-math">1/21</span> <span class="exam-errata">（勘误：此处疑误抄往年答案（对应 <span class="tex-math">\rho_1 = 0.4, \rho_2 = 0.2</span> 时的 <span class="tex-math">\varphi_1, \varphi_2</span>）；按本题 <span class="tex-math">\rho_1 = 0.6, \rho_2 = 0.5</span>，应有 <span class="tex-math">\phi_{22} = \dfrac{\rho_2 - \rho_1^2}{1 - \rho_1^2} = \dfrac{0.5 - 0.36}{1 - 0.36} = \dfrac{7}{32}</span>。）</span></p>
</dd>
</dl>
</div>

## 二、（15 分）

<div class="exam-body" v-pre>
<p><span class="exam-errata">（勘误：原参考解答与本题题干不符（实为关于谱密度 <span class="tex-math">f(\lambda) = \frac{\sigma^2(\pi - |\lambda|)}{\pi^2}</span> 与 Levinson 递推求 <span class="tex-math">\theta_{2,1}, \theta_{2,2}</span> 的另一题解答）；且其中第 (1) 问第二式左侧误写为 <span class="tex-math">\gamma(0)</span>（应为 <span class="tex-math">\gamma(k)</span>），中式 <span class="tex-math">\cos k\lambda</span> 应为 <span class="tex-math">\cos k\pi</span>。以下按原解答忠实转录。）</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>当 <span class="tex-math">k = 0</span>， <span class="tex-math tex-display">\gamma(0) = \int_{-\pi}^{\pi} \frac{\sigma^2(\pi - |\lambda|)}{\pi^2} \,\mathrm{d}\lambda = 2\sigma^2 - \sigma^2 = \sigma^2.</span> 当 <span class="tex-math">k \neq 0</span>， <span class="tex-math tex-display">\gamma(0) = \int_{-\pi}^{\pi} \cos k\lambda f(\lambda) \,\mathrm{d}\lambda = \frac{2\sigma^2}{k^2 \pi^2}[1 - \cos k\lambda] = \frac{2\sigma^2}{k^2 \pi^2}[1 - (-1)^k].</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由 Levinson 递推公式，我们有</p>
<p><span class="tex-math">\nu_0 = \gamma(0)</span>，<span class="tex-math">\theta_{1,1} = \gamma(1)/\gamma(0)</span>，<span class="tex-math">\nu_1 = \gamma(0) - \gamma^2(1)/\gamma(0)</span> and <span class="tex-math">\theta_{2,1} = (\gamma(1) - \theta_{1,1}\theta_{2,2}\nu_0)/\nu_1</span>，<span class="tex-math">\theta_{2,2} = \gamma(2)/\nu_0</span>。</p>
<p>最后，我们可以得到 <span class="tex-math">\theta_{2,1} = 4\pi^2/(\pi^4 - 16)</span>，<span class="tex-math">\theta_{2,2} = 0</span>。</p>
</dd>
</dl>
</div>

## 三、（20 分）

<div class="exam-body" v-pre>
<p>考虑如下的时间序列模型 <span class="tex-math">\mathrm{ARMA}(1, 2)</span> <span class="tex-math tex-display">X_t = 0.8 X_{t-1} + \epsilon_t + 0.7 \epsilon_{t-1} + 0.6 \epsilon_{t-2}, \quad \epsilon_t \sim \mathrm{WN}(0, \sigma^2),</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math tex-display">X_t = \sum_{j=0}^{\infty} \psi_j \varepsilon_{t-j}, \quad E X_t \varepsilon_{t-k} = \begin{cases}
\sigma^2 \psi_k, &amp; k \ge 0, \\
0, &amp; k &lt; 0,
\end{cases}</span> <span class="tex-math tex-display">\psi_j = a_1 \psi_{j-1} + b_j \Rightarrow \psi_0 = 1,\ \psi_1 = 1.5,\ \psi_j = \frac{9}{5}\left(\frac{4}{5}\right)^{j-2},\ j \ge 2,</span> <span class="tex-math tex-display">\gamma_0 = \sigma^2 \sum_{j=0}^{\infty} \psi_j^2 = 12.25 \sigma^2,</span> <span class="tex-math tex-display">X_t = 0.8 X_{t-1} + \varepsilon_t + 0.7 \varepsilon_{t-1} + 0.6 \varepsilon_{t-2}.</span> 两边同乘 <span class="tex-math">X_{t-1}</span>，取期望： <span class="tex-math tex-display">\gamma_1 = 0.8 \gamma_0 + (0.7 \psi_0 + 0.6 \psi_1)\sigma^2 \Rightarrow \rho_1 = 0.8 + (0.7 \psi_0 + 0.6 \psi_1)/12.25.</span> 两边同乘 <span class="tex-math">X_{t-2}</span>，取期望：<span class="tex-math">\gamma_2 = 0.8 \gamma_1 + 0.6 \psi_1 \sigma^2 \Rightarrow \rho_2 = 0.8 \rho_1 + 0.6 \psi_1 / 12.25</span>。<span class="exam-errata">（勘误：此处 <span class="tex-math">E(X_{t-2}\varepsilon_{t-2}) = \sigma^2 \psi_0</span>，原解答误写为 <span class="tex-math">\psi_1</span>，应为 <span class="tex-math">\gamma_2 = 0.8\gamma_1 + 0.6\psi_0\sigma^2 \Rightarrow \rho_2 = 0.8\rho_1 + 0.6\psi_0 / 12.25</span>（且 <span class="tex-math">\rho_0 = 1</span>）。）</span></p>
<p>两边同乘 <span class="tex-math">X_{t-k}</span>，<span class="tex-math">k \ge 3</span>，取期望：<span class="tex-math">\gamma_k = 0.8 \gamma_{k-1} \Rightarrow \rho_k = 0.8 \rho_{k-1}</span>，<span class="tex-math">k \ge 3</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math tex-display">A(z) = 1 - 0.8z, \quad B(z) = 1 + 0.7z + 0.6z^2,</span> <span class="tex-math tex-display">A(z) = 0 \Rightarrow z = 1.25, \quad B(z) = 0 \Rightarrow |z_1| = |z_2| = \sqrt{\frac{5}{3}}.</span> 序列是因果可逆的。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math tex-display">\varepsilon_t = \frac{A(L)}{B(L)} X_t</span> 设 <span class="tex-math">\dfrac{A(z)}{B(z)} = \sum_{j=0}^{\infty} \xi_j z^j</span>， <span class="tex-math tex-display">\begin{align*}
(1 + b_1 z + b_2 z^2) \sum_{j=0}^{\infty} \xi_j z^j &amp;= 1 - a_1 z \\
\Rightarrow \xi_0 + (\xi_1 + b_1 \xi_0) z + \sum_{j=2}^{\infty} (\xi_j + b_1 \xi_{j-1} + b_2 \xi_{j-2}) z^j &amp;= 1 - a_1 z \\
\Rightarrow \xi_0 = 1,\ \xi_1 = -a_1 - b_1 \xi_0 = -1.5,\ \xi_2 = 0.45,\ \xi_j &amp;= -b_1 \xi_{j-1} - b_2 \xi_{j-2},\ j \ge 2.
\end{align*}</span> 记 <span class="tex-math">\alpha, \beta</span> 为 <span class="tex-math">B\!\left(\dfrac{1}{z}\right) = 0</span> 的两个根，令 <span class="tex-math">c_1 = \dfrac{\beta\xi_1 - \xi_2}{\beta - \alpha} = \dfrac{0.45 + 1.5\beta}{\alpha - \beta}</span>，<span class="tex-math">c_2 = \dfrac{\xi_2 - \alpha\xi_1}{\beta - \alpha} = \dfrac{0.45 + 1.5\alpha}{\beta - \alpha}</span>，则 <span class="tex-math tex-display">\xi_j = c_1 \alpha^{j-1} + c_2 \beta^{j-1}, \quad j \ge 3,</span> <span class="tex-math tex-display">\varepsilon_t = \sum_{j=0}^{\infty} \xi_j X_{t-j} = X_t - 1.5 X_{t-1} + 0.45 X_{t-2} + \sum_{j=3}^{\infty} (c_1 \alpha^{j-1} + c_2 \beta^{j-1}) X_{t-j}.</span></p>
</dd>
</dl>
</div>

## 四、（18 分）

<div class="exam-body" v-pre>
<p>考虑如下的时间序列模型 <span class="tex-math">\mathrm{AR}(2)</span> <span class="tex-math tex-display">X_t = \frac{1}{16} X_{t-2} + \varepsilon_t, \quad \epsilon \sim \mathrm{WN}(0, \sigma^2)</span></p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>最佳线性预测 <span class="tex-math">\hat{X}_t(l)</span>，<span class="tex-math">l = 1, 2, \cdots</span> 由下式确定： <span class="tex-math tex-display">\begin{cases}
\hat{X}_t(l) = \dfrac{1}{16} \hat{X}_t(l - 2), &amp; l = 1, 2, \cdots, \\
\hat{X}_t(-1) = X_{t-1},\ \hat{X}_t(0) = X_t.
\end{cases}</span> 由于特征方程 <span class="tex-math tex-display">\lambda^2 - \frac{1}{16} = 0</span> 有相异实根 <span class="tex-math tex-display">\lambda_1 = \frac{1}{4}, \quad \lambda_2 = -\frac{1}{4},</span> 因此 <span class="tex-math tex-display">\hat{X}_t(l) = \frac{c_1}{4^l} + \frac{c_2}{(-4)^l}, \quad l = -1, 0, 1, \cdots,</span> 其中 <span class="tex-math">c_1, c_2</span> 由下式确定： <span class="tex-math tex-display">X_t = c_1 + c_2, \quad X_{t-1} = 4(c_1 - c_2),</span> 即 <span class="tex-math tex-display">c_1 = \frac{X_t}{2} + \frac{X_{t-1}}{8}, \quad c_2 = \frac{X_t}{2} - \frac{X_{t-1}}{8}.</span> 因而 <span class="tex-math tex-display">\begin{align*}
\hat{X}_t(l) &amp;= \frac{1}{4^l}\left(\frac{X_t}{2} + \frac{X_{t-1}}{8}\right) + \frac{1}{(-4)^l}\left(\frac{X_t}{2} - \frac{X_{t-1}}{8}\right) \\
             &amp;= \frac{1 + (-1)^l}{2^{2l+1}} X_t + \frac{1 - (-1)^l}{2^{2l+3}} X_{t-1}, \quad l = -1, 0, 1, \cdots
\end{align*}</span></p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>由 (1) 可得 <span class="tex-math tex-display">\begin{align*}
e_t(l) &amp;= X_{t+l} - \hat{X}_t(l) \\
       &amp;= X_{t+l} - \frac{1 + (-1)^l}{2^{2l+1}} X_t - \frac{1 - (-1)^l}{2^{2l+3}} X_{t-1}, \quad l = -1, 0, 1, \cdots
\end{align*}</span> 因而 <span class="tex-math tex-display">\begin{align*}
E\bigl[e_t(l)^2\bigr] &amp;= E\left\{\left[X_{t+1} - \frac{1 + (-1)^l}{2^{2l+1}} X_t - \frac{1 - (-1)^l}{2^{2l+3}} X_{t-1}\right]^2\right\} \\
&amp;= E(X_{t+l}^2) + \left[\frac{1 + (-1)^l}{2^{2l+1}}\right]^2 E(X_t^2) + \left[\frac{1 - (-1)^l}{2^{2l+3}}\right]^2 E(X_{t-1}^2)^2 \\
&amp;\quad - \frac{1 + (-1)^l}{2^{2l}} E(X_{t+l} X_t) - \frac{1 - (-1)^l}{2^{2(l+1)}} E(X_{t+l} X_{t-1}) \\
&amp;= \left\{1 + \frac{1 + (-1)^l}{2}\frac{1}{2^{4l}} + \frac{1 - (-1)^l}{2}\frac{1}{2^{4(l+1)}}\right\}\gamma(0) \\
&amp;\quad - \frac{1 + (-1)^l}{2^{2l}}\gamma(l) - \frac{1 - (-1)^l}{2^{2(l+1)}}\gamma(l + 1), \quad l = 1, 2, \cdots
\end{align*}</span> <span class="exam-errata">（勘误：第一行方括号内的 <span class="tex-math">X_{t+1}</span> 应为 <span class="tex-math">X_{t+l}</span>；第二行末项 <span class="tex-math">E(X_{t-1}^2)^2</span> 应为 <span class="tex-math">E(X_{t-1}^2)</span>（无外层平方）；末行结果正确。）</span></p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>因为 <span class="tex-math">|\gamma(k)| \le \gamma(0)</span>，由 (2) 可得 <span class="tex-math tex-display">E\bigl[e_t(l)^2\bigr] \to \gamma(0), \quad l \to +\infty.</span></p>
</dd>
</dl>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>考虑平稳（因果）<span class="tex-math">\mathrm{AR}(3)</span> 模型 <span class="tex-math tex-display">X_t = 0.9 X_{t-3} + \varepsilon_t, \quad \varepsilon_t \sim \mathrm{WN}(0, \sigma^2),</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\mathrm{AR}(p)</span> 模型的谱密度函数为： <span class="tex-math tex-display">f_X(\omega) = \frac{1}{2\pi} \sum_{k=-\infty}^{\infty} \gamma_k e^{-ik\omega}.</span> 按照上面思路求出来自相关函数就可以。</p>
<p>此外，书本上 p67 有推论 3.2，<span class="tex-math">\mathrm{AR}(p)</span> 有谱密度： <span class="tex-math tex-display">f_X(\omega) = \frac{1}{2\pi} \sum_{k=-\infty}^{\infty} \gamma_k e^{-ik\omega} = \frac{\sigma^2}{2\pi |A(e^{i\omega})|^2}.</span> 在这道题目中，<span class="tex-math">A(z) = 1 - 0.9 z^3</span>。</p>
<p>结果为 <span class="tex-math tex-display">f_X(\omega) = \frac{\sigma^2}{2\pi (1 - 0.9 e^{3i\omega})^2}.</span> <span class="exam-errata">（勘误：分母漏写模符号，应为 <span class="tex-math">|1 - 0.9 e^{3i\omega}|^2 = 1.81 - 1.8\cos(3\omega)</span>，即 <span class="tex-math">f_X(\omega) = \dfrac{\sigma^2}{2\pi |1 - 0.9 e^{3i\omega}|^2} = \dfrac{\sigma^2}{2\pi(1.81 - 1.8\cos 3\omega)}</span>。）</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对一个绝对可和的线性滤波器而言，其谱密度为 <span class="tex-math tex-display">f_Y(\lambda) = |H(e^{-i\lambda})|^2 f_X(\lambda),</span> 其中 <span class="tex-math">H(z) = (z^{-1} + 1 + z)/3</span>。将上面的结果代入就可以了。</p>
<p>结果为 <span class="tex-math tex-display">f_Y(\omega) = \frac{(e^{i\omega} + 1 + e^{-i\omega})^2}{9} f_X(\omega) = \frac{\sigma^2 (e^{i\omega} + 1 + e^{-i\omega})^2}{18\pi (1 - 0.9 e^{3i\omega})^2}.</span> 再利用公式 <span class="tex-math">e^{i\omega} = \cos\omega + i\sin\omega</span>，求得 <span class="tex-math">e^{3i\omega}\big|_{\omega=2\pi/3} = 1</span> 和 <span class="tex-math">(e^{i\omega} + 1 + e^{-i\omega})\big|_{\omega=2\pi/3} = 0</span>。<span class="exam-errata">（勘误：分母同样漏写模符号，应为 <span class="tex-math">18\pi|1 - 0.9 e^{3i\omega}|^2</span>；且原解答未明确写出最终数值比较：<span class="tex-math">f_X(2\pi/3) = \dfrac{50\sigma^2}{\pi} &gt; f_Y(2\pi/3) = 0</span>。）</span></p>
</dd>
</dl>
</div>
