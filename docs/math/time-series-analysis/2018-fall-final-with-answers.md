---
title: "2018 年秋季学期时间序列分析期末试卷及参考解答"
---

# 2018 年秋季学期时间序列分析期末试卷及参考解答

<div class="exam-links">

[试题](/math/time-series-analysis/2018-fall-final) / [答案](/math/time-series-analysis/2018-fall-final-answers) / **试题+答案** · [下载 PDF（109 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/time-series-analysis/pdf/2018-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/time-series-analysis/latex/2018-fall-final/2018-fall-final.tex)

</div>

## 一、填空题（每题 2 分，共 26 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>称时间序列 <span class="tex-math">x_t</span> 是另一个时间序列 <span class="tex-math">y_t</span> 的 Granger 原因，指 <span class="blank"></span>，向量自回归模型 <span class="tex-math">\mathrm{VAR}(p)</span>，变量个数为 <span class="tex-math">N</span>，那么待估计的参数个数是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 基于 <span class="tex-math">x_s, s &lt; t</span> 和 <span class="tex-math">y_s, s &lt; t</span> 对 <span class="tex-math">y_t</span> 的预测误差比基于 <span class="tex-math">y_s, s &lt; t</span> 对 <span class="tex-math">y_t</span> 的预测误差小，即 <span class="tex-math tex-display">\mathrm{Var}(y_t - E[y_t \mid y_{t-1}, \dots]) \ge \mathrm{Var}(y_t - E[y_t \mid y_{t-1}, \dots, x_{t-1}, \dots])</span> <span class="exam-errata">（勘误：此处不等号疑应为 <span class="tex-math">&gt;</span>，与前文“预测误差小”一致）</span>；<span class="tex-math">N^2 p + \dfrac{1}{2} N(N+1)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathrm{ARMA}(1,2)</span>：<span class="tex-math">X_t = 0.1 X_{t-1} + \epsilon_t - 0.5 \epsilon_{t-1} + a \epsilon_{t-2}</span>，当 <span class="tex-math">a</span> 满足 <span class="blank"></span> 条件时，模型是可逆的。</p>
<p><strong>【解答】</strong> <span class="tex-math">-0.5 &lt; a &lt; 1</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathrm{AR}(p)</span> 模型 <span class="tex-math tex-display">X_t = \phi_0 + \phi_1 X_{t-1} + \cdots + \phi_p X_{t-p} + \epsilon_t</span> 的传递形式为 <span class="tex-math">X_t = \mu + \sum_{k=0}^{\infty} \psi_k \epsilon_{t-k}</span>，则 <span class="tex-math">\sum_{k=0}^{\infty} \psi_k \left(\frac{1}{2}\right)^k = \underline{\hspace{2.5cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{1}{1 - \phi_1/2 - \cdots - \phi_p/2^p}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">\{X_t, t = 0, \pm 1, \pm 2, \dots\}</span> 是满足 <span class="tex-math">\mathrm{MA}(q)</span> 模型 <span class="tex-math tex-display">X_t = \mu + \epsilon_t + \theta_1 \epsilon_{t-1} + \cdots + \theta_q \epsilon_{t-q}, \quad \epsilon_t \sim \mathrm{WN}(0, \sigma^2)</span> 的序列，则已知 <span class="tex-math">X_t, X_{t-1}, \dots</span> 时，<span class="tex-math">X_{t+l}</span> 的最佳线性预测 <span class="tex-math">\hat{X}(t+l)</span>（<span class="tex-math">l \ge 1</span>）的均方误差是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{cases}
1 + \phi_1^2 + \cdots + \phi_{l-1}^2, &amp; l \le q, \\
1 + \phi_1^2 + \cdots + \phi_q^2, &amp; l &gt; q.
\end{cases}</span> <span class="exam-errata">（勘误：原文漏写系数 <span class="tex-math">\sigma^2</span>，且将题干中的 <span class="tex-math">\theta_i</span> 误写为 <span class="tex-math">\phi_i</span>（<span class="tex-math">l=1</span> 时应为 <span class="tex-math">\sigma^2</span>））</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>若 <span class="tex-math">Y_t</span> 满足 <span class="tex-math">\nabla_{12} \nabla Y_t = \epsilon_t - \theta \epsilon_{t-1} - \Theta \epsilon_{t-12} + \theta \Theta \epsilon_{t-13}</span>，该模型为一个季节周期为 <span class="blank"></span> 的乘法季节模型，记为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">12</span>；<span class="tex-math">\mathrm{ARIMA}(0,1,1) \times (0,1,1)_{12}</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>如果模型中存在信息影响不对称现象，即好消息和坏消息对波动有不同影响。这种情况一般采用 <span class="blank"></span> 模型和 <span class="blank"></span> 模型。</p>
<p><strong>【解答】</strong> <span class="tex-math">\mathrm{GJR\text{-}GARCH}</span>（<span class="tex-math">\mathrm{TGARCH}</span>）；<span class="tex-math">\mathrm{EGARCH}</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>时间序列 <span class="tex-math">\{X_t\}</span>，满足下列三个条件 <span class="blank"></span> 时，称其为平稳过程。</p>
<p><strong>【解答】</strong> <span class="tex-math">EX_t = \mu</span>，<span class="tex-math">EX_t^2 &lt; +\infty</span>，<span class="tex-math">EX_t X_s</span> 只与 <span class="tex-math">(t-s)</span> 有关。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><span class="tex-math">Y_t = \phi_1 Y_{t-1} + \phi_2 Y_{t-2} + \epsilon_t</span>，已知 <span class="tex-math">\rho_1 = 0.4</span>，<span class="tex-math">\rho_2 = 0.2</span>，则 <span class="tex-math">\phi_1 = \underline{\hspace{2cm}}</span>，<span class="tex-math">\phi_2 = \underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{\rho_1(1-\rho_2)}{1-\rho_1^2} = \dfrac{8}{21}</span>，<span class="tex-math">\dfrac{\rho_2 - \rho_1^2}{1-\rho_1^2} = \dfrac{1}{21}</span>。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">U</span> 与 <span class="tex-math">V</span> 不相关且方差相等为 <span class="tex-math">\sigma^2</span>，且二阶矩存在。令 <span class="tex-math">X_t = U \cos(\omega t) + V \sin(\omega t),\, t \in T</span>，则序列 <span class="tex-math">\{X_t, t \in T\}</span> 的自相关函数 <span class="tex-math">\rho(s,t) = \underline{\hspace{2.5cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\cos\omega(t-s)</span>。</p>
</dd>
</dl>
</div>

## 二、简单计算题（每题 8 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对 <span class="tex-math">\mathrm{ARIMA}(p,d,q)</span> 模型，确定 <span class="tex-math">p,d,q</span>，并求出 <span class="tex-math">E\Delta Y_t</span> 和 <span class="tex-math">\mathrm{Var}(\Delta Y_t)</span>。 <span class="tex-math tex-display">Y_t = 10 + 1.5 Y_{t-1} - 0.5 Y_{t-2} + \epsilon_t - 0.5 \epsilon_{t-1}, \quad \epsilon_t \sim \mathrm{WN}(0,1).</span></p>
<p><strong>【解答】</strong> <span class="tex-math">p = 1</span>，<span class="tex-math">d = 1</span>，<span class="tex-math">q = 1</span>。</p>
<p><span class="tex-math">Y_t \sim \mathrm{ARIMA}(1,1,1)</span>，<span class="tex-math">\nabla Y_t \sim \mathrm{ARMA}(1,1)</span>。</p>
<p><span class="tex-math">\because \nabla Y_t = 10 + 0.5 \nabla Y_{t-1} + \varepsilon_t - 0.5 \varepsilon_{t-1}</span>，</p>
<p><span class="tex-math">\therefore E\nabla Y_t = \dfrac{10}{1 - 0.5} = 20</span>。</p>
<p>令 <span class="tex-math">\mathrm{Var}(\nabla Y_t) = \gamma_0</span>，两边同乘 <span class="tex-math">\varepsilon_t</span>，得 <span class="tex-math">E\nabla Y_t \varepsilon_t = E\varepsilon_t^2 = 1</span>。</p>
<p><span class="tex-math">\because \mathrm{Var}(\nabla Y_t) = \mathrm{Var}(10 + 0.5 \nabla Y_{t-1} + \varepsilon_t - 0.5 \varepsilon_{t-1})</span>，</p>
<p><span class="tex-math">\therefore \gamma_0 = 0.25 \gamma_0 + 1 + 0.25 - 2 \times 0.25 E\nabla Y_{t-1}\varepsilon_{t-1} = 0.25 \gamma_0 + 0.75</span>，</p>
<p><span class="tex-math">\therefore \gamma_0 = 1</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对 <span class="tex-math">\mathrm{ARMA}(1,1)</span> 序列 <span class="tex-math">X_t = 0.5 X_{t-1} + \epsilon_t - 0.25 \epsilon_{t-1},\, \epsilon_t \sim \mathrm{WN}(0, \sigma^2)</span>，求解它的自相关系数 <span class="tex-math">\rho_k,\, k \ge 2</span> 的递推式。</p>
<p><strong>【解答】</strong> <span class="tex-math">EX_t \varepsilon_t = E\varepsilon_t^2 = \sigma^2</span>， <span class="tex-math tex-display">\begin{cases}
\gamma_1 = EX_t X_{t-1} = 0.5 \gamma_0 - 0.25 \sigma^2, \\
\gamma_0 + 0.25 \gamma_0 - \gamma_1 = (1 + 0.25^2)\sigma^2.
\end{cases}</span> 解得 <span class="tex-math">\gamma_0 = \dfrac{13}{12}\sigma^2</span>，<span class="tex-math">\gamma_1 = \dfrac{7}{24}\sigma^2</span>，<span class="tex-math">\therefore \rho_1 = \dfrac{\gamma_1}{\gamma_1} = \dfrac{7}{26}</span>。<span class="exam-errata">（勘误：原文分母误写为 <span class="tex-math">\gamma_1</span>，应为 <span class="tex-math">\gamma_0</span>）</span></p>
<p>又 <span class="tex-math">\because \gamma_k = 0.5 \gamma_{k-1},\, k \ge 2</span>，<span class="tex-math">\therefore \rho_k = 0.5 \rho_{k-1},\, k \ge 2</span>。</p>
<p><span class="tex-math">\therefore \rho_k = \dfrac{7}{26} \times \left(\dfrac{1}{2}\right)^{k-1},\, k \ge 2</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对任意一个 <span class="tex-math">\mathrm{MA}(1)</span> 序列， <span class="tex-math tex-display">X_t = \epsilon_t + \theta \epsilon_{t-1}, \quad \epsilon_t \sim \mathrm{WN}(0, \sigma^2),</span> 求证它的 <span class="tex-math">1</span> 阶自相关系数满足 <span class="tex-math">-1/2 \le \rho_1 \le 1/2</span>。</p>
<p><strong>【解答】</strong> 易知 <span class="tex-math">\rho_1 = \dfrac{\theta}{1+\theta^2}</span>。</p>
<p><span class="tex-math">\because (1+\theta)^2 = 1 + \theta^2 + 2\theta \ge 0</span>，<span class="tex-math">(1-\theta)^2 = 1 + \theta^2 - 2\theta \ge 0</span>，</p>
<p><span class="tex-math">\therefore 1 + \theta^2 \ge -2\theta</span>，<span class="tex-math">1 + \theta^2 \ge 2\theta</span>，</p>
<p><span class="tex-math">\therefore |\rho_1| \le \dfrac{1}{2}</span>。</p>
</dd>
</dl>
</div>

## 三、计算题（共 50 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>考虑如下的时间序列模型 <span class="tex-math">\mathrm{ARMA}(2,1)</span> <span class="tex-math tex-display">(1 - B + 0.5 B^2) X_t = (1 + 0.4 B) \epsilon_t, \quad \epsilon_t \sim \mathrm{WN}(0, \sigma^2),</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>判断 <span class="tex-math">\mathrm{ARMA}(2,1)</span> 模型的平稳性和可逆性。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>如果是平稳的，计算线性过程 <span class="tex-math">X_t = \sum_{j=0}^{\infty} \psi_j \epsilon_{t-j}</span> 的系数 <span class="tex-math">\psi_1, \psi_2, \psi_3</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>如果是可逆的，请写出该过程的逆转形式。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">|-0.5| &lt; 1</span>，<span class="tex-math">-0.5 \pm (-1) &lt; 1</span>，平稳；<span class="tex-math">0.4 &lt; 1</span>，可逆。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由 <span class="tex-math">\psi_0 = 0</span><span class="exam-errata">（勘误：原文此处误写为 <span class="tex-math">\psi_0 = 0</span>，应为 <span class="tex-math">\psi_0 = 1</span>；后续数值计算实际使用了 <span class="tex-math">\psi_0 = 1</span>）</span> 递推式 <span class="tex-math">\psi_j = b_j + \sum_{k=1}^{p} a_k \psi_{j-k},\, j = 1, 2, \dots</span>（其中 <span class="tex-math">b_j = 0,\, j &gt; q</span>，<span class="tex-math">\psi_j = 0,\, j &lt; 0</span>）知 <span class="tex-math tex-display">\begin{align*}
\psi_1 &amp;= b_1 + \psi_0 = 1.4, \\
\psi_2 &amp;= \psi_1 - 0.5 \psi_0 = 0.9, \\
\psi_3 &amp;= \psi_2 - 0.5 \psi_1 = 0.2.
\end{align*}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
\epsilon_t &amp;= \frac{1 - B + 0.5 B^2}{1 + 0.4 B} X_t \\
&amp;= (1 - B + 0.5 B^2) \sum_{j=0}^{\infty} (-0.4 B^j) X_t \\
&amp;= \left(\sum_{j=0}^{\infty} (-0.4)^j B^j - \sum_{j=0}^{\infty} (-0.4)^j B^{j+1} + \sum_{j=0}^{\infty} 0.5(-0.4)^j B^{j+2}\right) X_t \\
&amp;=
\end{align*}</span> <span class="exam-errata">（勘误：第二行 <span class="tex-math">(-0.4 B^j)</span> 漏写幂次，应为 <span class="tex-math">(-0.4)^j B^j</span>；且原参考解答末行止于“<span class="tex-math">=</span>”，未给出合并后的最终表达式）</span></p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>考虑一 <span class="tex-math">\mathrm{GARCH}(1,1)</span> 模型， <span class="tex-math tex-display">\begin{align*}
y_t &amp;= \sqrt{h_t}\epsilon_t, \quad \epsilon_t \sim \mathrm{IID}\, N(0,1), \\
h_t &amp;= \alpha_0 + \alpha_1 y_{t-1}^2 + \beta_1 h_{t-1}, \quad \alpha_0, \alpha_1, \beta_1 \ge 0,\, \alpha_1 + \beta_1 &lt; 1.
\end{align*}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>验证 <span class="tex-math">y_t^2</span> 为 <span class="tex-math">\mathrm{ARMA}(1,1)</span> 模型， <span class="tex-math tex-display">y_t^2 = \alpha_0 + (\alpha_1 + \beta_1) y_{t-1}^2 + u_t - \beta_1 u_{t-1}, \quad u_t = y_t^2 - h_t.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算 <span class="tex-math">y_t^2</span> 的均值和自协方差函数 <span class="tex-math">\gamma_k</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>记 <span class="tex-math">u_t = y_t^2 - h_t</span>， <span class="tex-math tex-display">\begin{align*}
h_t + y_t^2 &amp;= \alpha_0 + \alpha_1 y_{t-1}^2 + \beta_1 h_{t-1} + y_t^2 \\
&amp;= \alpha_0 + \alpha_1 (y_{t-1}^2 - h_{t-1}) + (\alpha_1 + \beta_1) h_{t-1} + y_t^2 \\
\Longrightarrow y_t^2 &amp;= \alpha_0 + (\alpha_1 + \beta_1)(h_{t-1} + u_{t-1}) + \alpha_1(y_{t-1}^2 - h_{t-1}) - (\alpha_1 + \beta_1)u_{t-1} + y_t^2 \\
&amp;= \alpha_0 + (\alpha_1 + \beta_1) y_{t-1}^2 + u_t - \beta_1 u_{t-1}.
\end{align*}</span> <span class="exam-errata">（勘误：第三行右端末尾 <span class="tex-math">+y_t^2</span> 漏减 <span class="tex-math">h_t</span>，应为 <span class="tex-math">+y_t^2 - h_t = +u_t</span>）</span></p>
<p>下证 <span class="tex-math">u_t \sim \mathrm{WN}(0, \sigma^2)</span>：</p>
<p><span class="tex-math">Eu_t = Ey_t^2 - Eh_t = E(h_t \epsilon_t^2) - Eh_t = Eh_t E\epsilon_t^2 - Eh_t = 0</span>。 <span class="tex-math tex-display">\begin{align*}
\because \mathrm{Cov}(u_t, u_s) &amp;= E(u_t u_s) - Eu_t Eu_s \\
&amp;= E(u_t u_s) \\
&amp;= E[(y_t^2 - h_t)(y_s^2 - h_s)] \\
&amp;= E[h_t h_s (\epsilon_t^2 - 1)(\epsilon_s^2 - 1)]
\end{align*}</span> 若 <span class="tex-math">s &lt; t</span>，<span class="tex-math">\mathrm{Cov}(u_t, u_s) = E[h_t h_s (\epsilon_t^2 - 1)(\epsilon_s^2 - 1)] = 0</span>；</p>
<p>若 <span class="tex-math">s = t</span>，<span class="tex-math">\mathrm{Cov}(u_t, u_s) = E(h_t^2) E[(\epsilon_t^2 - 1)^2] = 2 E(h_t^2) = \text{常数}</span>，</p>
<p>故 <span class="tex-math">u_t</span> 为一白噪声。</p>
<p><span class="tex-math">\because E(y_t^4) = 3 E h_t^2</span>， <span class="tex-math tex-display">\begin{align*}
E(y_t^4) &amp;= \left[3 + \frac{6\alpha_1^2}{1 - 2\alpha_1^2 - (\alpha_1 + \beta_1)^2}\right] E(y_t^2)^2 \\
&amp;= \left[3 + \frac{6\alpha_1^2}{1 - 2\alpha_1^2 - (\alpha_1 + \beta_1)^2}\right] \left(\frac{\alpha_0}{1 - \alpha_1 - \beta_1}\right)^2 \\
&amp;\triangleq M
\end{align*}</span> <span class="tex-math">\Rightarrow E h_t^2 = \dfrac{M}{3}</span>。<span class="exam-note">（注：此处隐含四阶矩存在条件 <span class="tex-math">2\alpha_1^2 + (\alpha_1 + \beta_1)^2 &lt; 1</span>，并提前使用了 (2) 中推导的 <span class="tex-math">E(y_t^2) = \frac{\alpha_0}{1 - \alpha_1 - \beta_1}</span>。）</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由于 <span class="tex-math">Eh_t = \alpha_0 + \alpha_1 Ey_{t-1}^2 + \beta_1 Eh_{t-1}</span>，且 <span class="tex-math">Ey_{t-1}^2 = Eh_{t-1}</span>， <span class="tex-math tex-display">\Rightarrow Ey_{t-1}^2 = \frac{\alpha_0}{1 - \alpha_1 - \beta_1}.</span> <span class="tex-math">\gamma_k = \mathrm{Cov}(y_t^2, y_{t+k}^2) = \mathrm{Cov}(h_t \epsilon_t^2, h_{t+k} \epsilon_{t+k}^2)</span>。</p>
<p>若 <span class="tex-math">k = 0</span>，<span class="tex-math">\mathrm{Var}(y_t^2) = M - \left(\dfrac{\alpha_0}{1 - \alpha_1 - \beta_1}\right)^2 = \left[2 + \dfrac{6\alpha_1^2}{1 - 2\alpha_1^2 - (\alpha_1 + \beta_1)^2}\right]\left(\dfrac{\alpha_0}{1 - \alpha_1 - \beta_1}\right)^2</span>。</p>
<p>若 <span class="tex-math">k \ge 1</span>， <span class="tex-math tex-display">\begin{align*}
\gamma_k &amp;= \mathrm{Cov}(y_t^2, y_{t+k}^2) \\
&amp;= \mathrm{Cov}(u_t, u_{t+k}) + \mathrm{Cov}(h_t, y_{t+k}^2) + \mathrm{Cov}(y_t^2, h_{t+k}) - \mathrm{Cov}(h_t, h_{t+k}) \\
&amp;= \mathrm{Cov}(h_t, h_{t+k}\epsilon_{t+k}^2) + \mathrm{Cov}(h_t\epsilon_t^2, h_{t+k}) - \mathrm{Cov}(h_t, h_{t+k}) \\
&amp;= \mathrm{Cov}(h_t\epsilon_t^2, h_{t+k})
\end{align*}</span> 而由于 <span class="tex-math">y_t^2</span> 为 <span class="tex-math">\mathrm{ARMA}(1,1)</span>， <span class="tex-math tex-display">\therefore \gamma_k - (\alpha_1 + \beta_1)\gamma_{k-1} =
\begin{cases}
\dfrac{2M}{3}(-\beta_1), &amp; k = 1, \\
0, &amp; k &gt; 1.
\end{cases}</span> 故由此可递推得 <span class="tex-math">\{\gamma_k\}_{k=0}^{\infty}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">X_t</span> 为一 <span class="tex-math">\mathrm{ARMA}(1,1)</span> 序列 <span class="tex-math tex-display">X_t = \phi_1 X_{t-1} + \epsilon_t + \theta_1 \epsilon_{t-1}, \quad \epsilon_t \sim \mathrm{WN}(0, \sigma^2).</span> 令 <span class="tex-math">Y_t = \frac{1}{2}(X_t + X_{t-1})</span>，</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>基于 <span class="tex-math">X_{t-1}, X_t</span> 对 <span class="tex-math">Y_{t+1}</span> 做最佳线性预测，给出表达式，并计算均方误差。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">Y_t</span> 的谱密度。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>由 <span class="tex-math">\mathrm{ARMA}</span> 定义知 <span class="tex-math">E(X_s, \epsilon_t) = 0,\, \forall s &lt; t</span><span class="exam-errata">（勘误：原文写作 <span class="tex-math">E(X_s, \epsilon_t) = 0</span>，应为 <span class="tex-math">E(X_s \epsilon_t) = 0</span>（或 <span class="tex-math">\mathrm{Cov}(X_s, \epsilon_t) = 0</span>））</span>，且 <span class="tex-math">\epsilon_t \sim \mathrm{WN}(0, \sigma^2)</span>。</p>
<p>故 <span class="tex-math">\mathrm{Cov}(X_t, \epsilon_t) = \mathrm{Cov}(\phi_1 X_{t-1} + \epsilon_t + \theta_1 \epsilon_{t-1}, \epsilon_t) = \sigma^2</span>。 <span class="tex-math tex-display">\begin{align*}
\gamma_0 &amp;= \mathrm{Cov}(X_t, X_t) \\
&amp;= \mathrm{Cov}(\phi_1 X_{t-1} + \epsilon_t + \theta_1 \epsilon_{t-1},\, \phi_1 X_{t-1} + \epsilon_t + \theta_1 \epsilon_{t-1}) \\
&amp;= \phi_1^2 \gamma_0 + (2\phi_1\theta_1 + \theta_1^2 + 1)\sigma^2
\end{align*}</span> <span class="tex-math">\Rightarrow \gamma_0 = \dfrac{2\phi_1\theta_1 + \theta_1^2 + 1}{1 - \phi_1^2}\sigma^2</span>，</p>
<p><span class="tex-math">\gamma_1 = \mathrm{Cov}(X_t, X_{t-1}) = \gamma_0 + \theta_1 \sigma^2</span><span class="exam-errata">（勘误：原文漏写系数 <span class="tex-math">\phi_1</span>，应为 <span class="tex-math">\gamma_1 = \phi_1 \gamma_0 + \theta_1 \sigma^2</span>）</span>，</p>
<p><span class="tex-math">\gamma_2 = \mathrm{Cov}(X_t, X_{t-2}) = \phi_1 \gamma_1</span>，</p>
<p>且 <span class="tex-math">\gamma_n = \mathrm{Cov}(X_t, X_{t-n}) = \phi_1 \gamma_{n-1} = \phi_1^{n-1} \gamma_1 \quad (\forall n \ge 2)</span>。</p>
<p>故 <span class="tex-math tex-display">\Gamma = \begin{pmatrix} \mathrm{Cov}(X_t, X_t) &amp; \mathrm{Cov}(X_t, X_{t-1}) \\ \mathrm{Cov}(X_t, X_{t-1}) &amp; \mathrm{Cov}(X_{t-1}, X_{t-1}) \end{pmatrix} = \begin{pmatrix} \gamma_0 &amp; \gamma_1 \\ \gamma_1 &amp; \gamma_0 \end{pmatrix},</span> <span class="tex-math tex-display">\beta = \begin{pmatrix} \mathrm{Cov}(X_t, Y_{t+1}) \\ \mathrm{Cov}(X_{t-1}, Y_{t+1}) \end{pmatrix} = \begin{pmatrix} \frac{1}{2}(\gamma_0 + \gamma_1) \\ \frac{1}{2}(\gamma_1 + \gamma_2) \end{pmatrix}.</span> <span class="tex-math">\Rightarrow a = \Gamma^{-1}\beta</span>。</p>
<p>故最佳线性预测为 <span class="tex-math">a(X_t, X_{t-1})^T</span>。<span class="exam-errata">（勘误：<span class="tex-math">a</span> 为列向量，此处应写为 <span class="tex-math">a^T(X_t, X_{t-1})^T</span>）</span></p>
<p>均方误差为： <span class="tex-math tex-display">\begin{align*}
\mathrm{Var}(Y_{t+1}) - \beta^T \Gamma^{-1} \beta &amp;= \mathrm{Var}\!\left(\frac{1}{2}(X_{t+1} + X_t)\right) - \beta^T \Gamma^{-1} \beta \\
&amp;= \frac{1}{4}\mathrm{Var}(X_{t+1}) + \frac{1}{2}\mathrm{Cov}(X_{t+1}, X_t) - \beta^T \Gamma^{-1} \beta \tag{1} \\
&amp;= \frac{1}{4}\gamma_0 + \frac{1}{2}\gamma_1 - \beta^T \Gamma^{-1} \beta
\end{align*}</span> <span class="exam-errata">（勘误：展开 <span class="tex-math">\mathrm{Var}\bigl(\frac{1}{2}(X_{t+1} + X_t)\bigr)</span> 时漏写 <span class="tex-math">\frac{1}{4}\mathrm{Var}(X_t)</span> 项，应为 <span class="tex-math">\frac{1}{2}\gamma_0 + \frac{1}{2}\gamma_1 - \beta^T \Gamma^{-1} \beta</span>）</span></p>
<p>其中 <span class="tex-math">\beta^T \Gamma^{-1} \beta</span> 可由之前结果计算得。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>记 <span class="tex-math">\{Y_t\}</span> 的协方差函数为 <span class="tex-math">\{\hat{\gamma}_k\}</span>。</p>
<p>则 <span class="tex-math">\{\hat{\gamma}_k\} = \mathrm{Cov}(Y_t, Y_{t+k}) = \dfrac{1}{4}(2\gamma_k + \gamma_{k+1} + \gamma_{k-1})</span>。</p>
<p>易知，<span class="tex-math">\gamma_k</span> 为绝对可和的。而 <span class="tex-math tex-display">\begin{align*}
\sum_{k=-\infty}^{\infty} |\hat{\gamma}_k| &amp;\le \frac{1}{4} \sum_{k=-\infty}^{\infty} (2|\gamma_k| + |\gamma_{k+1}| + |\gamma_{k-1}|) \\
&amp;= \sum_{k=-\infty}^{\infty} |\gamma_k| \\
&amp;&lt; \infty.
\end{align*}</span> 故 <span class="tex-math">\{Y_t\}</span> 有谱密度： <span class="tex-math tex-display">f(\lambda) = \frac{1}{2\pi} \sum_{k=-\infty}^{\infty} \hat{\gamma}_k e^{-ik\lambda},</span> <span class="tex-math">\{\hat{\gamma}_k\}</span> 可由 (1) 中 <span class="tex-math">\gamma_k</span> 算得。</p>
</dd>
</dl>
</dd>
</dl>
</div>
