---
title: "2023 年秋季学期时间序列分析期末试卷及参考解答"
---

# 2023 年秋季学期时间序列分析期末试卷及参考解答

<div class="exam-links">

[试题](/math/time-series-analysis/2023-fall-final) / [答案](/math/time-series-analysis/2023-fall-final-answers) / **试题+答案** · [下载 PDF（123 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/time-series-analysis/pdf/2023-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/time-series-analysis/latex/2023-fall-final/2023-fall-final.tex)

</div>

## 一、填空选择题（32 分，每题只有 1 空的每空 3 分，有 2 空的每空 2 分，3 空每空 1 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\{X_t\}</span> 为 <span class="tex-math">\mathrm{ARMA}(1,1)</span> 模型 <span class="tex-math">X_t = \phi X_{t-1} + \epsilon + \theta \epsilon_{t-1}</span>（<span class="tex-math">|\phi| &lt; 1</span> 且 <span class="tex-math">\epsilon \sim \mathrm{WN}(0, \sigma^2)</span>）<span class="exam-errata">（勘误：原题中 <span class="tex-math">\epsilon</span> 漏写下标 <span class="tex-math">t</span>，应为 <span class="tex-math">\epsilon_t</span>）</span>，记 <span class="tex-math">\gamma_k</span> 为过程 <span class="tex-math">\{X_t\}</span> 的自协方差函数，则 <span class="tex-math">\gamma_0 = \underline{\hspace{2.5cm}}</span>，<span class="tex-math">\gamma_h = \underline{\hspace{2.5cm}}</span>（<span class="tex-math">h \ge 1</span>）。</p>
<p><strong>【解答】</strong> <span class="tex-math">\sigma^2 \dfrac{1 + 2\phi_1\theta_1 + \theta_1^2}{1 - \phi_1^2}</span>，<span class="tex-math">\sigma^2 (\theta_1 + \phi_1)\phi_1^{h-1} \dfrac{1 + \phi_1\theta_1}{1 - \phi_1^2}</span>。<span class="exam-note">（注：原解答将 <span class="tex-math">\phi,\theta</span> 记作 <span class="tex-math">\phi_1,\theta_1</span>。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>考虑季节模型 <span class="tex-math">\mathrm{ARIMA}(0,0,1) \times (0,0,1)_{12}</span> <span class="tex-math tex-display">X_t = (1 + \theta_1)(1 + \theta_{12})\varepsilon_t, \qquad \varepsilon_t \sim \mathrm{WN}(0, \sigma^2)</span> <span class="exam-errata">（勘误：原式漏写滞后算子 <span class="tex-math">B</span> 与 <span class="tex-math">B^{12}</span>，应为 <span class="tex-math">X_t = (1 + \theta_1 B)(1 + \theta_{12} B^{12})\varepsilon_t</span>。）</span></p>
<p>计算其自相关系数 <span class="tex-math">\rho_1 = \underline{\hspace{2.5cm}}</span>，<span class="tex-math">\rho_{11} = \underline{\hspace{2.5cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{\theta_1}{1 + \theta_1^2}</span>，<span class="tex-math">\dfrac{\theta_1\theta_{12}}{(1 + \theta_1^2)(1 + \theta_{12}^2)}</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>增广的 Dickey—Fuller 检验是用来检验（）。</p>
<p>A. 正态性. 平稳性. 可逆性. 独立性</p>
<p><strong>【解答】</strong> B。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathrm{ARMA}(1,2)</span>：<span class="tex-math">X_t = 0.5 X_{t-1} + \epsilon_t - 0.1 \epsilon_{t-1} + a \epsilon_{t-2}</span>，当 <span class="tex-math">a</span> 满足 <span class="tex-math">\underline{\hspace{2.5cm}}</span> 时，模型可逆的。</p>
<p><strong>【解答】</strong> <span class="tex-math">-0.9 &lt; a &lt; 1</span> 且 <span class="tex-math">a \neq -0.2</span>。<span class="exam-note">（注：<span class="tex-math">a \neq -0.2</span> 用于避免与自回归多项式 <span class="tex-math">1 - 0.5z</span> 出现公根 <span class="tex-math">z = 2</span> 而约化为 <span class="tex-math">\mathrm{MA}(1)</span>；仅就 MA 多项式的可逆条件而言需 <span class="tex-math">-0.9 &lt; a &lt; 1</span>。）</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>令 <span class="tex-math">Z_1, Z_2</span> 为独立的正态分布随机变量，均值为 <span class="tex-math">0</span>，方差为 <span class="tex-math">\sigma^2</span>，<span class="tex-math">\lambda</span> 为实数。定义过程 <span class="tex-math">X(t) = Z_1 \cos \lambda t + Z_2 \sin \lambda t</span>。<span class="tex-math">X(t)</span> 的均值函数 <span class="tex-math">\underline{\hspace{2cm}}</span> 和协方差函数 <span class="tex-math">\underline{\hspace{2cm}}</span>，是 <span class="tex-math">\underline{\hspace{2cm}}</span> 过程（严、宽）。</p>
<p><strong>【解答】</strong> <span class="tex-math">0</span>，<span class="tex-math">\sigma^2 \cos(\lambda_0 k)</span>，是， <span class="tex-math tex-display">\begin{cases}
\dfrac{\sigma^2}{2}\bigl[I_{[-\lambda_0,\pi]}(\lambda) + I_{[\lambda_0,\pi]}(\lambda)\bigr], &amp; \text{if } \lambda_0 \neq \pi, \\[8pt]
\sigma^2 I_{\{\pi\}}(\lambda), &amp; \text{if } \lambda_0 = \pi.
\end{cases}</span> <span class="exam-note">（注：原解答将 <span class="tex-math">\lambda</span> 记作 <span class="tex-math">\lambda_0</span>（滞后记作 <span class="tex-math">k</span>），并附注了 <span class="tex-math">\lambda_0 \in [0,\pi]</span> 时的谱分布函数；因 <span class="tex-math">(Z_1, Z_2)</span> 联合正态，该平稳高斯过程既是宽平稳也是严平稳，原解答第三空仅简写为“是”。）</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>考虑一简单随机游走序列 <span class="tex-math">X_t = X_{t-1} + \epsilon_t</span>，<span class="tex-math">\epsilon_t \sim \mathrm{WN}(0, \sigma^2)</span>，则其自相关系数 <span class="tex-math">\rho_t(k) = \operatorname{Corr}(X_t, X_{t-k})</span> 为 <span class="tex-math">\underline{\hspace{2.5cm}}</span>，<span class="tex-math">\rho_1(1) \underline{\hspace{1.2cm}} \rho_{99}(1)</span>（<span class="tex-math">&gt;</span>, <span class="tex-math">&lt;</span>）。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{t}{\sqrt{t(t+k)}}</span>，<span class="tex-math">&lt;</span>。<span class="exam-errata">（勘误：原解答按 <span class="tex-math">\operatorname{Corr}(X_t, X_{t+k})</span> 计算得 <span class="tex-math">\dfrac{t}{\sqrt{t(t+k)}}</span>；若按题面 <span class="tex-math">\operatorname{Corr}(X_t, X_{t-k})</span>（设 <span class="tex-math">X_0 = 0</span>，<span class="tex-math">t &gt; k \ge 0</span>），则应为 <span class="tex-math">\dfrac{t-k}{\sqrt{t(t-k)}} = \sqrt{\dfrac{t-k}{t}}</span>（此时 <span class="tex-math">\rho_1(1)</span> 因 <span class="tex-math">\operatorname{Var}(X_0)=0</span> 无定义；按 <span class="tex-math">\operatorname{Corr}(X_t, X_{t+k})</span> 计算则 <span class="tex-math">\rho_1(1) = 1/\sqrt{2} &lt; \rho_{99}(1) = \sqrt{99/100}</span>）。）</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>零均值平稳列 <span class="tex-math">X_t</span> 满足 <span class="tex-math">\underline{\hspace{2cm}}</span> 称为非决定性序列，非决定性序列平稳列满足 <span class="tex-math">\underline{\hspace{2cm}}</span> 称为纯非决定的。</p>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span> <span class="exam-note">（注：原参考解答缺失本题答案：其第 7 题实为本卷第 8 题答案 <span class="tex-math">(1 + \theta_1^2 + \cdots + \theta_{l-1}^2)\sigma^2</span>，其第 8 题另有 <span class="tex-math">(1-p)^2\gamma_k</span>，与本卷第 7、8 题均不对应。）</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设 <span class="tex-math">\{X_t, t = 0, \pm 1, \pm 2, \cdots\}</span> 是满足 <span class="tex-math">\mathrm{MA}(q)</span> 模型 <span class="tex-math tex-display">X_t = \mu + \varepsilon_t + \theta_1\varepsilon_{t-1} + \cdots + \theta_q\varepsilon_{t-q}</span> 的 <span class="tex-math">\mathrm{MA}(q)</span> 序列，则已知 <span class="tex-math">X_t, X_{t-1}, X_{t-2}, \cdots</span> 时，<span class="tex-math">X_{t+l}</span> 的最佳线性预测 <span class="tex-math">\hat{X}_t(l)</span> 的均方误差为 <span class="tex-math">\underline{\hspace{3cm}}</span>（<span class="tex-math">l \le q</span>）。</p>
<p><strong>【解答】</strong> <span class="tex-math">(1 + \theta_1^2 + \cdots + \theta_{l-1}^2)\sigma^2</span>。<span class="exam-note">（注：原参考解答将此式误标为第 7 题答案。）</span></p>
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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>由谱密度公式 <span class="tex-math">f_X(\lambda) = \dfrac{\sigma^2}{2\pi}\dfrac{1}{|A(\mathrm{e}^{\mathrm{i}\lambda})|^2}</span>，<span class="tex-math">A(z) = 1 - 0.6 z^3</span>，得到 <span class="tex-math tex-display">f_X(\lambda) = \frac{1}{2\pi}\frac{1}{|1 - 0.6\mathrm{e}^{3\mathrm{i}\lambda}|^2} = \frac{1}{2\pi}\frac{1}{1.36 - 1.2\cos(3\lambda)}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由线性滤波结论：<span class="tex-math">Y_t = \sum_{j=-\infty}^{\infty} h_j X_{t-j}</span>，<span class="tex-math">H(z) = \sum_{j=-\infty}^{\infty} h_j z^j</span>，<span class="tex-math">f_Y(\lambda) = |H(\mathrm{e}^{-\mathrm{i}\lambda})|^2 f_X(\lambda)</span>。代入本题有 <span class="tex-math">H(\mathrm{e}^{-\mathrm{i}\lambda}) = \sum_{j=-\infty}^{\infty} \gamma_j \mathrm{e}^{-\mathrm{i}j\lambda} = 2\pi f_X(\lambda)</span>，从而 <span class="tex-math tex-display">f_Y(\lambda) = 4\pi^2 f_X^3(\lambda) = \frac{1}{2\pi}\frac{1}{(1.36 - 1.2\cos(3\lambda))^3}.</span></p>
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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>由题意，<span class="tex-math">\eta_t = \varepsilon_t^2 - \sigma_t^2</span>，代入 <span class="tex-math">\sigma_t^2 = \omega + \alpha\varepsilon_{t-1}^2 + \beta\sigma_{t-1}^2</span> 有 <span class="tex-math tex-display">\varepsilon_t^2 = \omega + \alpha\varepsilon_{t-1}^2 + \beta(\varepsilon_{t-1}^2 - \eta_{t-1}) + \eta_t = \omega + (\alpha + \beta)\varepsilon_{t-1}^2 + \eta_t - \beta\eta_{t-1}.</span> 而中心化后根据题目条件有 <span class="tex-math">A(z) = 1 - (\alpha + \beta)z</span> 根在单位圆外，<span class="tex-math">B(z) = 1 - \beta z</span> 根不在单位圆内，从而 <span class="tex-math">\{\varepsilon_t^2\}</span> 满足非中心的 <span class="tex-math">\mathrm{ARMA}(1,1)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\sigma_\eta^2 = E[\eta_t^2] = E\bigl\{E[(\epsilon_t^2 - \sigma_t^2)^2 \mid F_{t-1}]\bigr\} = E\bigl\{E[\epsilon_t^4 + \sigma_t^4 - 2\sigma_t^2\epsilon_t^2 \mid F_{t-1}]\bigr\}</span>，<span class="tex-math">F_{t-1}</span> 表示截止到 <span class="tex-math">t - 1</span> 时刻 <span class="tex-math">\epsilon_{t-j}</span> 和 <span class="tex-math">\sigma_{t-j}</span> 包含的信息。</p>
<p>其中 <span class="tex-math tex-display">\begin{align*}
E\bigl\{E[\sigma_t^4 \mid F_{t-1}]\bigr\} &amp;= E[\sigma_t^4] = \frac{1}{3} E\bigl[\sigma_t^4 E(\nu_t^4)\bigr] \quad (X \sim N(0,1),\ EX^4 = 3) \\
&amp;= \frac{1}{3} E\bigl\{E[\sigma_t^4 \nu_t^4 \mid F_{t-1}]\bigr\} = \frac{1}{3} E\bigl\{E[\epsilon_t^4 \mid F_{t-1}]\bigr\} = \frac{1}{3} E[\epsilon_t^4], \\
E\bigl\{E[\sigma_t^2 \epsilon_t^2 \mid F_{t-1}]\bigr\} &amp;= E\bigl[\sigma_t^4 E(\nu_t^2)\bigr] = E[\sigma_t^4] = \frac{1}{3} E\bigl\{E[\epsilon_t^4 \mid F_{t-1}]\bigr\} = \frac{1}{3} E[\epsilon_t^4],
\end{align*}</span> 则有 <span class="tex-math">\sigma_\eta^2 = \frac{2}{3} E[\epsilon_t^4]</span>，下求 <span class="tex-math">E[\epsilon_t^4]</span>。</p>
<p>代入模型有 <span class="tex-math tex-display">\begin{align*}
E[\epsilon_t^4] &amp;= 3 E\bigl[(\omega + \alpha\epsilon_{t-1}^2 + \beta\sigma_{t-1}^2)^2\bigr] \\
&amp;= 3\bigl(\omega^2 + \alpha^2 E[\epsilon_{t-1}^4] + \beta^2 E[\sigma_{t-1}^4] + 2\alpha\omega E[\epsilon_{t-1}^2] + 2\omega\beta E[\sigma_{t-1}^2] + 2\alpha\beta E[\epsilon_{t-1}^2 \sigma_{t-1}^2]\bigr) \\
&amp;= 3\left(\omega^2 + \alpha^2 E[\epsilon_{t-1}^4] + \frac{1}{3}\beta^2 E\bigl\{E[\epsilon_{t-1}^4 \mid F_{t-2}]\bigr\} + 2\omega(\alpha + \beta) E[\epsilon_{t-1}^2] + \frac{2}{3}\alpha\beta E\bigl\{E[\epsilon_{t-1}^4 \mid F_{t-2}]\bigr\}\right).
\end{align*}</span> 利用 <span class="tex-math">\epsilon_t</span> 序列存在严平稳解，令 <span class="tex-math">E[\epsilon_t^4] = E[\epsilon_{t-1}^4]</span>，整理后得到 <span class="tex-math tex-display">\begin{align*}
\bigl[1 - (3\alpha^2 + \beta^2 + 2\alpha\beta)\bigr] E[\epsilon_t^4] &amp;= 3\frac{\omega^2(1 + \alpha + \beta)}{1 - \alpha - \beta}, \\
\sigma_\eta^2 = \frac{2\phi_0}{1 - \phi_1}, \qquad \phi_0 &amp;= \frac{\omega^2(1 + \alpha + \beta)}{1 - \alpha - \beta}, \qquad \phi_1 = 3\alpha^2 + \beta^2 + 2\alpha\beta.
\end{align*}</span> <span class="exam-note">（注：保证 <span class="tex-math">\sigma_\eta^2 &lt; \infty</span> 尚需四阶矩存在条件 <span class="tex-math">\phi_1 = 3\alpha^2 + 2\alpha\beta + \beta^2 &lt; 1</span>。）</span></p>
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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>由题意、YW 方程和书 P149 性质 6，有 <span class="tex-math tex-display">\begin{align*}
\widehat{X}_{n+2} &amp;= L(X_{n+2} \mid X_{n+1}, \ldots, X_1) \\
&amp;= L(X_{n+2} \mid X_{n+1}, \ldots, X_2, X_1 - \widetilde{X}_1) = L(X_{n+2} \mid X_{n+1}, \ldots, X_2) + L(X_{n+2} \mid X_1 - \widetilde{X}_1) \\
&amp;= a_{n1} X_{n+1} + \cdots + a_{nn} X_2 + \lambda(X_1 - \widetilde{X}_1).
\end{align*}</span> 下面确定 <span class="tex-math">\lambda</span>。由 <span class="tex-math">X_{n+2} = X_{n+2} - \widehat{X}_{n+2} + \widehat{X}_{n+2}</span>，<span class="tex-math">X_{n+2} - \widehat{X}_{n+2} \perp \widehat{X}_{n+2}</span>，两边乘 <span class="tex-math">X_1</span> 取期望得到 <span class="tex-math tex-display">\gamma_{n+1} = a_{n1}\gamma_n + \cdots + a_{nn}\gamma_1 + \lambda E\bigl[(X_1 - \widetilde{X}_1)^2\bigr].</span> 下面则求 <span class="tex-math">E[(X_1 - \widetilde{X}_1)^2]</span>。</p>
<p>思路一：根据 YW 方程预测有 <span class="tex-math">L(X_1 \mid X_{n+1}, \ldots, X_2) = a_{n1} X_2 + \cdots + a_{nn} X_{n+1}</span>（<span class="tex-math">a_{n1}</span> 对应的是最邻近的观测值），则根据 YW 方程计算预测误差可以得到 <span class="tex-math tex-display">\begin{align*}
E\bigl[(X_1 - \widetilde{X}_1)^2\bigr] &amp;= \gamma_0 - \bm{a}^T \widetilde{\bm{\gamma}}_n, \qquad \widetilde{\bm{\gamma}}_n = (\gamma_1, \ldots, \gamma_n)' \\
&amp;= \gamma_0 - a_{n1}\gamma_1 - \cdots - a_{nn}\gamma_n.
\end{align*}</span></p>
<p>思路二：设 <span class="tex-math">\widetilde{X}_1 = \widetilde{\bm{a}}^T \widetilde{\bm{X}}</span>，<span class="tex-math">\widetilde{\bm{a}} = (\widetilde{a}_1, \ldots, \widetilde{a}_n)'</span>，<span class="tex-math">\widetilde{\bm{X}} = (X_{n+1}, \ldots, X_2)'</span>。由预测方程有 <span class="tex-math">\widetilde{\bm{\Gamma}}\widetilde{\bm{a}} = E[\widetilde{\bm{X}} X_1]</span>，<span class="tex-math">\widetilde{\bm{\Gamma}} = E[\widetilde{\bm{X}}\widetilde{\bm{X}}^T]</span>。即有 <span class="tex-math tex-display">\begin{pmatrix}
\gamma_0 &amp; \gamma_1 &amp; \cdots &amp; \gamma_{n-1} \\
\gamma_1 &amp; \gamma_0 &amp; \cdots &amp; \gamma_{n-2} \\
\vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
\gamma_{n-1} &amp; \gamma_{n-2} &amp; \cdots &amp; \gamma_0
\end{pmatrix}
\begin{pmatrix}
\widetilde{a}_1 \\ \vdots \\ \vdots \\ \widetilde{a}_n
\end{pmatrix}
=
\begin{pmatrix}
\gamma_n \\ \vdots \\ \vdots \\ \gamma_1
\end{pmatrix}</span> 而 YW 方程得到 <span class="tex-math tex-display">\begin{pmatrix}
\gamma_0 &amp; \gamma_1 &amp; \cdots &amp; \gamma_{n-1} \\
\gamma_1 &amp; \gamma_0 &amp; \cdots &amp; \gamma_{n-2} \\
\vdots &amp; \vdots &amp; \ddots &amp; \vdots \\
\gamma_{n-1} &amp; \gamma_{n-2} &amp; \cdots &amp; \gamma_0
\end{pmatrix}
\begin{pmatrix}
a_{n1} \\ a_{n2} \\ \vdots \\ a_{nn}
\end{pmatrix}
=
\begin{pmatrix}
\gamma_1 \\ \gamma_2 \\ \vdots \\ \gamma_n
\end{pmatrix}</span> 对应系数得到 <span class="tex-math">\widetilde{a}_j = a_{n,n+1-j}</span>，从而有 <span class="tex-math">\widetilde{X}_1 = a_{nn} X_{n+1} + \cdots + a_{n1} X_2</span>。同样是 YW 方法计算预测误差，结果同思路一。</p>
<p>最后综合得到 <span class="tex-math tex-display">\lambda = \frac{\gamma_{n+1} - a_{n,1}\gamma_n - a_{n,2}\gamma_{n-1} - \cdots - a_{n,n}\gamma_1}{\gamma_0 - a_{n,1}\gamma_1 - a_{n,2}\gamma_2 - \cdots - a_{n,n}\gamma_n}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>代入 (1) 所得结果： <span class="tex-math tex-display">\begin{align*}
\widehat{X}_{n+2} &amp;= a_{n1} X_{n+1} + \cdots + a_{nn} X_2 + \lambda(X_1 - a_{nn} X_{n+1} - \cdots - a_{n1} X_2) \\
&amp;= (a_{n1} - \lambda a_{nn}) X_{n+1} + \cdots + (a_{nn} - \lambda a_{n1}) X_2 + \lambda X_1 \\
&amp;= a_{n+1,n+1} X_{n+1} + \cdots + a_{n+1,n} X_2 + a_{n+1,n+1} X_1
\end{align*}</span> <span class="exam-errata">（勘误：原文第三行首项下标误印为 <span class="tex-math">a_{n+1,n+1}</span>，应为 <span class="tex-math">a_{n+1,1}</span>。）</span> 对应系数后得到 <span class="tex-math">a_{n+1,n+1} = \lambda</span>，<span class="tex-math">a_{n+1,j} = a_{n,j} - \lambda a_{n,n+1-j}</span>， <span class="tex-math tex-display">\begin{align*}
\sigma_{n+1}^2 &amp;= \gamma_0 - a_{n+1,1}\gamma_1 - \cdots - a_{n+1,n}\gamma_n - a_{n+1,n+1}\gamma_{n+1} \\
&amp;= \sigma_n^2 + \lambda(a_{n,n}\gamma_1 + \cdots + a_{n,1}\gamma_n - \gamma_{n+1}) \\
&amp;= \sigma_n^2 (1 - \lambda^2).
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
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>由 <span class="tex-math">(1 - \frac{1}{25}B^2)X_t = \epsilon_t</span> 和 <span class="tex-math">1/(1 - x) = \sum_{k=0}^{\infty} x^k</span> 得到 <span class="tex-math tex-display">X_t = \sum_{k=0}^{\infty} \left(\frac{1}{25}B^2\right)^k \epsilon_t = \sum_{k=0}^{\infty} \left(\frac{1}{25}\right)^k \epsilon_{t-2k}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>最佳线性预测 <span class="tex-math">\hat{X}_t(l)</span>，<span class="tex-math">l = 1, 2, \cdots</span> 由下式确定： <span class="tex-math tex-display">\begin{cases}
\hat{X}_t(l) = \dfrac{1}{25}\hat{X}_t(l-2), &amp; l = 1, 2, \cdots, \\[6pt]
\hat{X}_t(-1) = X_{t-1},\ \hat{X}_t(0) = X_t.
\end{cases}</span> 由于特征方程 <span class="tex-math tex-display">\lambda^2 - \frac{1}{25} = 0</span> 有相异实根 <span class="tex-math tex-display">\lambda_1 = \frac{1}{5}, \qquad \lambda_2 = -\frac{1}{5},</span> 因此 <span class="tex-math tex-display">\hat{X}_t(l) = \frac{c_1}{5^l} + \frac{c_2}{(-5)^l}, \qquad l = -1, 0, 1, \cdots,</span> 其中 <span class="tex-math">c_1, c_2</span> 由下式确定： <span class="tex-math tex-display">X_t = c_1 + c_2, \qquad X_{t-1} = 5(c_1 - c_2),</span> 即 <span class="tex-math tex-display">c_1 = \frac{X_t}{2} + \frac{X_{t-1}}{10}, \qquad c_2 = \frac{X_t}{2} - \frac{X_{t-1}}{10}.</span> 因而 <span class="tex-math tex-display">\begin{align*}
\hat{X}_t(l) &amp;= \frac{1}{5^l}\left(\frac{X_t}{2} + \frac{X_{t-1}}{10}\right) + \frac{1}{(-5)^l}\left(\frac{X_t}{2} - \frac{X_{t-1}}{10}\right) \\
&amp;= \frac{1}{2}\left(\frac{1}{5^l} + \frac{1}{(-5)^l}\right) X_t + \frac{1}{10}\left(\frac{1}{5^l} - \frac{1}{(-5)^l}\right) X_{t-1}, \qquad l = -1, 0, 1, \cdots
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
e_t(l) &amp;= X_{t+l} - \hat{X}_t(l) \\
&amp;= X_{t+l} - \frac{1}{2}\left(\frac{1}{5^l} + \frac{1}{(-5)^l}\right) X_t - \frac{1}{10}\left(\frac{1}{5^l} - \frac{1}{(-5)^l}\right) X_{t-1}, \qquad l = -1, 0, 1, \cdots
\end{align*}</span> 因而 <span class="tex-math tex-display">\begin{align*}
E\bigl[e_t(l)^2\bigr] &amp;= E\left\{\left[X_{t+l} - \frac{1}{2}\left(\frac{1}{5^l} + \frac{1}{(-5)^l}\right) X_t - \frac{1}{10}\left(\frac{1}{5^l} - \frac{1}{(-5)^l}\right) X_{t-1}\right]^2\right\} \\
&amp;= E(X_{t+l}^2) + \left[\frac{1}{2}\left(\frac{1}{5^l} + \frac{1}{(-5)^l}\right)\right]^2 E(X_t^2) + \left[\frac{1}{10}\left(\frac{1}{5^l} - \frac{1}{(-5)^l}\right)\right]^2 E(X_{t-1}^2) \\
&amp;\quad - \left(\frac{1}{5^l} + \frac{1}{(-5)^l}\right) E(X_{t+l} X_t) - \left(\frac{1}{5^{l+1}} + \frac{1}{(-5)^{l+1}}\right) E(X_{t+l} X_{t-1}) \\
&amp;= \left\{1 + \left[\frac{1}{2}\left(\frac{1}{5^l} + \frac{1}{(-5)^l}\right)\right]^2 + \left[\frac{1}{10}\left(\frac{1}{5^l} - \frac{1}{(-5)^l}\right)\right]^2\right\}\gamma(0) \\
&amp;\quad - \left(\frac{1}{5^l} + \frac{1}{(-5)^l}\right)\gamma(l) - \left(\frac{1}{5^{l+1}} + \frac{1}{(-5)^{l+1}}\right)\gamma(l+1), \qquad l = 1, 2, \cdots
\end{align*}</span> 其中自协方差函数如下给出： <span class="tex-math tex-display">\begin{cases}
\gamma_j = 0, &amp; \text{if } j = 2k + 1,\ k \ge 0, \\[4pt]
\gamma_j = \dfrac{(1/25)^k}{1 - (1/25)^2}, &amp; \text{if } j = 2k,\ k \ge 0.
\end{cases}</span> <span class="exam-note">（注：此处默认白噪声方差 <span class="tex-math">\sigma^2 = \operatorname{Var}(\varepsilon_t) = 1</span>；一般情形下 <span class="tex-math">\gamma_{2k} = \dfrac{(1/25)^k \sigma^2}{1 - (1/25)^2}</span>。）</span></p>
</dd>
</dl>
</div>
