---
title: "2017 年秋季学期时间序列分析期末试卷（A 卷）及参考解答"
---

# 2017 年秋季学期时间序列分析期末试卷（A 卷）及参考解答

<div class="exam-links">

[试题](/math/time-series-analysis/2017-fall-final-a) / [答案](/math/time-series-analysis/2017-fall-final-a-answers) / **试题+答案** · [下载 PDF（106 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/time-series-analysis/pdf/2017-fall-final-a-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/time-series-analysis/latex/2017-fall-final-a/2017-fall-final-a.tex)

</div>

## 一、填空题（每空 2 分，答题请写在试卷上）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知 <span class="tex-math">\mathrm{AR}(1)</span> 模型：<span class="tex-math">X_t = 0.5 + 0.8 X_{t-1} + \epsilon_t</span>，<span class="tex-math">\epsilon_t \sim \mathrm{WN}(0, \sigma^2)</span>. <span class="tex-math">EX_t = \underline{\hspace{2.8cm}}</span>，自相关系数 <span class="tex-math">\rho_1 = \underline{\hspace{2.8cm}}</span>，偏相关系数 <span class="tex-math">\phi_{11} = \underline{\hspace{2.8cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">2.5</span>；<span class="tex-math">0.8</span>；<span class="tex-math">0.8</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>写出季节模型 <span class="tex-math">\mathrm{ARIMA}(0,0,1)\times(0,0,1)_{12}</span> 的表达式 <span class="blank"></span>，并计算 <span class="tex-math">\rho_1 = \underline{\hspace{2.8cm}}</span>，<span class="tex-math">\rho_{12} = \underline{\hspace{2.8cm}}</span>，<span class="tex-math">\rho_{13} = \underline{\hspace{2.8cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">X_t = (1-\theta_1 B)(1-\theta_{12} B)\varepsilon_t</span><span class="exam-errata">（勘误：第二个 <span class="tex-math">B</span> 应为 <span class="tex-math">B^{12}</span>）</span>，<span class="tex-math">\varepsilon_t \sim \mathrm{WN}(0,\sigma^2)</span>； <span class="tex-math tex-display">\rho_1=\frac{-\theta_1}{1+\theta_1^2},\qquad
\rho_{12}=\frac{-\theta_{12}}{1+\theta_{12}^2},\qquad
\rho_{13}=\frac{\theta_1\theta_{12}}{(1+\theta_{12}^2)(1+\theta_1^2)}.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">U</span> 与 <span class="tex-math">V</span> 独立同分布，且二阶矩存在. 令 <span class="tex-math">X_t = U + Vt,\ t \in T</span>，则序列 <span class="tex-math">\{X_t, t \in T\}</span> 的自相关函数 <span class="tex-math">\rho(s, t) = \underline{\hspace{3.8cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{1+ts}{\sqrt{(1+t^2)(1+s^2)}}</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>某一观测值序列 <span class="tex-math">t</span> 期的附近观测值为 <span class="tex-math">x_{t-2} = 5</span>，<span class="tex-math">x_{t-1} = 5.4</span>，<span class="tex-math">x_t = 5.8</span>，<span class="tex-math">x_{t+1} = 6.2</span>，<span class="tex-math">x_{t+2} = 6.3</span>，使用 <span class="tex-math">4</span> 期中心移动平均法估计 <span class="tex-math">\hat{x}_t = \underline{\hspace{4.2cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">5.7625</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>平稳 <span class="tex-math">\mathrm{ARMA}(2, q)</span> 模型 <span class="tex-math tex-display">X_t = \phi_0 + \phi_1 X_{t-1} + \phi_2 X_{t-2} + \epsilon_t + \theta_1 \epsilon_{t-1} + \cdots \theta_q \epsilon_{t-q}</span> 平稳域为 <span class="blank"></span>，均值为 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\{(\phi_1,\phi_2): |\phi_2| \le 1,\ \phi_2 \pm \phi_1 \le 1\}</span>；<span class="tex-math">\dfrac{\phi_0}{1-\phi_1-\phi_2}</span>.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">X_t \sim \mathrm{ARIMA}(0, 1, 0)</span>，把 <span class="tex-math">X_t</span> 称为 <span class="blank"></span>，其序列 <span class="tex-math">X_t</span> 的自相关函数 <span class="tex-math">\rho(s, t)</span> 为 <span class="blank"></span>. 为了检验序列是否是此 ARIMA <span class="tex-math">(0,1,0)</span> 序列，我们会对序列进行 <span class="blank"></span> 检验，该检验的备择假设为 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> 随机游动；<span class="tex-math">\sqrt{\dfrac{\min\{t,s\}}{\max\{t,s\}}}</span>；单位根；是个平稳过程.</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设平稳 <span class="tex-math">\mathrm{AR}(p)</span> 模型 <span class="tex-math tex-display">X_t = \phi_0 + \phi_1 X_{t-1} + \cdots + \phi_p X_{t-p} + \epsilon_t</span> 的传递形式为 <span class="tex-math">X_t = \mu + \sum_{k=0}^{\infty} \psi_k \epsilon_{t-k}</span>，则 <span class="tex-math">\sum_{k=0}^{\infty} \psi_k = \underline{\hspace{4.2cm}}</span>.（假设 <span class="tex-math">\phi_0, \phi_1, \dots, \phi_p</span> 已知）</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{1}{1-\phi_1-\cdots-\phi_p}</span>.</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>对于满足平稳 <span class="tex-math">\mathrm{AR}(p)</span> 模型 <span class="tex-math tex-display">X_t = \phi_0 + \phi_1 X_{t-1} + \cdots + \phi_p X_{t-p}</span> <span class="exam-errata">（勘误：上式漏写白噪声项 <span class="tex-math">\varepsilon_t</span>）</span>的序列 <span class="tex-math">\{X_t, t = 0, \pm 1, \pm 2, \dots\}</span> 来说，已知 <span class="tex-math">X_t, X_{t-1}, \dots</span> 时，<span class="tex-math">X_{t+l}</span> 的最佳线性预测 <span class="tex-math">\hat{X}_t(l)</span> 的预测误差 <span class="tex-math">e_t(l)</span> 的均方误差 <span class="tex-math">E e_t(l)^2</span> 趋于 <span class="blank"></span>，<span class="tex-math">l \to \infty</span>.（用 <span class="tex-math">X_t</span> 的协方差函数表示）</p>
<p><strong>【解答】</strong> <span class="tex-math">\gamma_X(0)</span>.</p>
</dd>
</dl>
</div>

## 二、（20 分）

<div class="exam-body" v-pre>
<p>考虑如下的时间序列模型 <span class="tex-math">\mathrm{ARMA}(1, 2)</span> <span class="tex-math tex-display">X_t = 0.8 X_{t-1} + \epsilon_t + 0.7 \epsilon_{t-1} + 0.6 \epsilon_{t-2}, \qquad \epsilon_t \sim \mathrm{WN}(0, \sigma^2),</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求出 <span class="tex-math">k</span> 阶自相关系数 <span class="tex-math">\rho_k,\ k \ge 0</span> 满足的递推式.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">Y_t = 0.8Y_{t-1} + \varepsilon_t + 0.7\varepsilon_{t-1} + 0.6\varepsilon_{t-2},</span> 两边都乘以 <span class="tex-math">Y_{t-k}</span>，再取期望 <span class="tex-math tex-display">\begin{align*}
\gamma_k &amp;= 0.8\gamma_{k-1}, \quad k \ge 3,\\
\gamma_2 &amp;= 0.8\gamma_1 + 0.6\sigma^2, \quad k = 2,\\
\gamma_1 &amp;= 0.8\gamma_0 + 0.7\sigma^2 + 0.6EY_{t-1}\varepsilon_{t-2}, \quad k = 1.
\end{align*}</span> 计算 <span class="tex-math">EY_{t-1}\varepsilon_{t-2} = 1.5\sigma^2</span>，代入上式有 <span class="tex-math tex-display">\gamma_1 = 0.8\gamma_0 + 2.2\sigma^2</span> 于是得到 <span class="tex-math">\rho_k</span> 的递推式 <span class="tex-math tex-display">\begin{align*}
\rho_k &amp;= 0.8\rho_{k-1}, \quad k \ge 3,\\
\rho_2 &amp;= 0.8\rho_1 + 0.6\sigma^2/\gamma_0,\\
\rho_1 &amp;= 0.8 + 2.2\sigma^2/\gamma_0
\end{align*}</span> 注：<span class="tex-math">\rho_1 = 0.8 + 1.6\sigma^2/\gamma_0</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出该模型的简便形式，并说明该序列的平稳性和可逆性.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">(1-0.8B)X_t = (1+0.7B+0.6B^2)\varepsilon_t</span> 因为 <span class="tex-math">0.8&lt;1</span>，所以是平稳的，又因为 <span class="tex-math">0.6&lt;1,\ -0.6\pm(-0.7)&lt;1</span>，所以是可逆的.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>如果是平稳的，写出该模型的传递形式.</p>
<p><strong>【解答】</strong> 传递形式为 <span class="tex-math tex-display">(1-0.8B)X_t = (1+0.7B+0.6B^2)\varepsilon_t</span> 于是 <span class="tex-math tex-display">\begin{align*}
X_t &amp;= \frac{1+0.7B+0.6B^2}{1-0.8B}\varepsilon_t
 = \sum_{j=0}^{\infty} 0.8^j B^j (1+0.7B+0.6B^2)\varepsilon_t\\
&amp;= \sum_{j=0}^{\infty} 0.8^j \varepsilon_{t-j} + 0.7\sum_{j=0}^{\infty} 0.8^j \varepsilon_{t-j-1} + 0.6\sum_{j=0}^{\infty} 0.8^j \varepsilon_{t-j-2}.
\end{align*}</span></p>
</dd>
</dl>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<p>考虑 <span class="tex-math">\mathrm{ARMA}(1, 1)</span> 序列 <span class="tex-math tex-display">X_t = \theta_0 + \theta_1 X_{t-1} + \epsilon_t + \theta_2 \epsilon_{t-1},\quad \epsilon_t \sim \mathrm{WN}(0, 1),</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>参数 <span class="tex-math">\theta_0, \theta_1, \theta_2</span> 满足什么条件序列是平稳可逆的序列？</p>
<p><strong>【解答】</strong> <span class="tex-math">|\theta_1|&lt;1,\ |\theta_2|&lt;1</span> 时，序列是平稳可逆的.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\theta_0, \theta_1, \theta_2</span> 的矩估计，给出推导过程.</p>
<p><strong>【解答】</strong> 利用 Yule–Walker 方程 <span class="tex-math tex-display">\begin{align*}
&amp;E(X_t) = \theta_0 + \theta_1 E(X_{t-1}) + 0\\
\Rightarrow\ &amp; E(X_t) = \frac{\theta_0}{1-\theta_1}
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
\mathit{Var}(X_t) &amp;= \mathit{Var}(\theta_0 + \theta_1 X_{t-1} + Z_t + \theta_2 Z_{t-1})\\
&amp;= \theta_1^2\mathit{Var}(X_{t-1}) + \mathit{Var}(Z_t) + \theta_2^2\mathit{Var}(Z_{t-1}) + 2\theta_1\theta_2\mathit{Cov}(X_{t-1}, Z_{t-1})\\
&amp;= \theta_1^2\mathit{Var}(X_t) + 1 + \theta_2^2 + 2\theta_1\theta_2\\
\Rightarrow\ \mathit{Var}(X_t) &amp;= \frac{1+\theta_2^2+2\theta_1\theta_2}{1-\theta_1^2}
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
\gamma(1) &amp;= \mathit{Cov}(X_t, X_{t-1})\\
&amp;= \mathit{Cov}(\theta_0 + \theta_1 X_{t-1} + Z_T + \theta_2 Z_{T-1}, X_{t-1})\\
&amp;= \theta_1\mathit{Var}(X_t) + \theta_2\mathit{Cov}(Z_{t-1}, X_{t-1})\\
&amp;= \theta_1\gamma(0) + \theta_2 * 1
\end{align*}</span> <span class="exam-errata">（勘误：第二行下标原文作 <span class="tex-math">Z_T, Z_{T-1}</span>，应为 <span class="tex-math">Z_t, Z_{t-1}</span>）</span> So we get: <span class="tex-math tex-display">\rho(1) = \frac{\gamma(1)}{\gamma(0)} = \theta_1 + \theta_2 * \frac{1-\theta_1^2}{1+\theta_2^2+2\theta_1\theta_2}</span> <span class="tex-math tex-display">\begin{cases}
E(X_t) = \dfrac{\theta_0}{1-\theta_1} = \bar{X}\\[2ex]
\mathit{Var}(X_t) = \dfrac{1+\theta_2^2+2\theta_1\theta_2}{1-\theta_1^2} = S^2 = \dfrac{\sum_{i=1}^{n}(x_i-\bar{x})^2}{n}\\[2ex]
\rho(1) = \theta_1 + \theta_2 * \dfrac{1-\theta_1^2}{1+\theta_2^2+2\theta_1\theta_2} = \hat{\rho}(1) = \dfrac{\sum_{i=1}^{n-1}(x_i-\bar{x})(x_{i+1}-\bar{x})}{\sum_{i=1}^{n}(x_i-\bar{x})^2}
\end{cases}</span> 解这个方程，我们就得到 <span class="tex-math">\theta_0, \theta_1, \theta_2</span> 的矩估计.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>给定时间序列 <span class="tex-math">\{X_t, t \le T\}</span>，给出均方误差（MSE）最小准则的 <span class="tex-math">k</span> 步线性预测 <span class="tex-math">\hat{X}_{T+k}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
X_{T+1} &amp;= \theta_0 + \theta_1 X_T + Z_{T+1} + \theta_2 Z_T = \theta_0 + \theta_1 X_T + \theta_2 Z_T + Z_{T+1}\\
X_{T+2} &amp;= \theta_0 + \theta_1 X_{T+1} + Z_{T+2} + \theta_2 Z_{T+1}\\
&amp;= \theta_0 + \theta_1(\theta_0 + \theta_1 X_T + Z_{T+1} + \theta_2 Z_T) + Z_{T+1} + \theta_2 Z_T\\
&amp;= \theta_0(1+\theta_1) + \theta_1(\theta_1 X_T + \theta_2 Z_T) + (\theta_1+\theta_2)Z_{T+1} + Z_{T+2}\\
X_{T+3} &amp;= \theta_0 + \theta_1 X_{T+2} + Z_{T+3} + \theta_2 Z_{T+2}\\
&amp;= \theta_0(1+\theta_1+\theta_1^2) + \theta_1^3 X_T + \theta_1^2\theta_2 Z_T + \theta_1(\theta_1+\theta_2)Z_{T+1} + (\theta_1+\theta_2)Z_{T+2} + Z_{T+3}\\
&amp;= \theta_0(1+\theta_1+\theta_1^2) + \theta_1^2(\theta_1 X_T + \theta_2 Z_T) + (\theta_1+\theta_2)(\theta_1 Z_{T+1} + Z_{T+2}) + Z_{T+3}
\end{align*}</span> <span class="exam-errata">（勘误：<span class="tex-math">X_{T+2}</span> 展开第二行末尾原文作 <span class="tex-math">Z_{T+1} + \theta_2 Z_T</span>，应为 <span class="tex-math">Z_{T+2} + \theta_2 Z_{T+1}</span>）</span> 类推可得 <span class="tex-math tex-display">\begin{align*}
X_{T+k} = {}&amp;\theta_0\bigl(1+\theta_1+\theta_1^2+\cdots+\theta_1^{k-1}\bigr) + \theta_1^{k-1}(\theta_1 X_T + \theta_2 Z_T) + Z_{T+k}\\
&amp;+ (\theta_1+\theta_2)\bigl(\theta_1^{k-2}Z_{T+1} + \theta_1^{k-3}Z_{T+2} + \cdots + Z_{T+k-1}\bigr)
\end{align*}</span> 于是 <span class="tex-math tex-display">X_{T+1,T} = E(X_{T+1}\,|\,I_T) = E(\theta_0 + \theta_1 X_T + \theta_2 Z_T + Z_{T+1}\,|\,I_T) = \theta_0 + \theta_1 X_T + \theta_2 Z_T</span> <span class="tex-math tex-display">\begin{align*}
X_{T+k,T} &amp;= E(X_{T+k}\,|\,I_T)\\
&amp;= E\Bigl(\theta_0\bigl(1+\theta_1+\theta_1^2+\cdots+\theta_1^{k-1}\bigr) + \theta_1^{k-1}(\theta_1 X_T + \theta_2 Z_T) + Z_{T+k}\\
&amp;\qquad + (\theta_1+\theta_2)\bigl(\theta_1^{k-2}Z_{T+1} + \theta_1^{k-3}Z_{T+2} + \cdots + Z_{T+k-1}\bigr)\,\big|\,I_T\Bigr)\ \text{\textcolor{#c00}{[据上下文补]}}\\
&amp;= \theta_0\bigl(1+\theta_1+\theta_1^2+\cdots+\theta_1^{k-1}\bigr) + \theta_1^{k-1}(\theta_1 X_T + \theta_2 Z_T)\\
&amp;= \frac{\theta_0\bigl(1-\theta_1^k\bigr)}{1-\theta_1} + \theta_1^{k-1}(\theta_1 X_T + \theta_2 Z_T)
\end{align*}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>计算 (3) 式的预测的误差 <span class="tex-math">e_{T+k} = X_{T+k} - \hat{X}_{T+k}</span> 的均值和方差.</p>
<p><strong>【解答】</strong> Based on the direct deviation in part (c), we can also easily derive the forecast error as: <span class="tex-math tex-display">e_{T+1,T} = X_{T+1} - X_{T+1,T} = Z_{T+1}</span> In general, for <span class="tex-math">k \ge 2</span>, we have: <span class="tex-math tex-display">\begin{align*}
e_{T+K,T} &amp;= X_{T+k} - X_{T+k,T}\\
&amp;= Z_{T+k} + (\theta_1+\theta_2)\bigl(\theta_1^{k-2}Z_{T+1} + \theta_1^{k-3}Z_{T+2} + \cdots + Z_{T+k-1}\bigr)\\
&amp;= Z_{T+k} + (\theta_1+\theta_2)\sum_{i=0}^{k-2}\theta_1^i Z_{T+k-i-1}
\end{align*}</span> <span class="exam-errata">（勘误：左端下标原文作 <span class="tex-math">e_{T+K,T}</span>，应为 <span class="tex-math">e_{T+k,T}</span>）</span> Therefore, the mean of <span class="tex-math">e_{T+k,T}</span> is <span class="tex-math tex-display">E\bigl[e_{T+k,T}\bigr] = E[Z_{T+1}] = 0</span> <span class="exam-errata">（勘误：此处左端原文作 <span class="tex-math">e_{T+k,T}</span>，应为 <span class="tex-math">k=1</span> 的情形 <span class="tex-math">e_{T+1,T}</span>）</span> For <span class="tex-math">k \ge 2</span>, we have: <span class="tex-math tex-display">E\bigl[e_{T+k,T}\bigr] = E\Biggl[Z_{T+k} + (\theta_1+\theta_2)\sum_{i=0}^{k-2}\theta_1^i Z_{T+k-i-1}\Biggr] = 0</span> The variance of <span class="tex-math">e_{T+k,T}</span> is <span class="tex-math tex-display">\begin{align*}
\mathit{Var}\bigl[e_{T+k,T}\bigr] &amp;= \mathit{Var}\Biggl[Z_{T+k} + (\theta_1+\theta_2)\sum_{i=0}^{k-2}\theta_1^i Z_{T+k-i-1}\Biggr]\\
&amp;= \mathit{Var}[Z_{T+k}] + (\theta_1+\theta_2)^2\sum_{i=0}^{k-2}\theta_1^{2i}\mathit{Var}[Z_{T+k-i-1}]\\
&amp;= 1 + (\theta_1+\theta_2)^2\,\frac{1-\theta_1^{2(k-1)}}{1-\theta_1^2}
\end{align*}</span></p>
</dd>
</dl>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<p>下列样本的自相关系数和偏相关系数是基于零均值的平稳序列（样本量为 <span class="tex-math">500</span>）计算得到的，样本方差为 <span class="tex-math">2.997</span>，</p>
<p>ACF: <span class="tex-math">0.340</span>; <span class="tex-math">0.321</span>; <span class="tex-math">0.370</span>; <span class="tex-math">0.106</span>; <span class="tex-math">0.139</span>; <span class="tex-math">0.171</span>; <span class="tex-math">0.081</span>; <span class="tex-math">0.049</span>; <span class="tex-math">0.124</span>; <span class="tex-math">0.088</span>; <span class="tex-math">0.009</span>;</p>
<p>PACF: <span class="tex-math">0.340</span>; <span class="tex-math">0.494</span>; <span class="tex-math">0.058</span>; <span class="tex-math">0.086</span>; <span class="tex-math">0.040</span>; <span class="tex-math">0.008</span>; <span class="tex-math">0.063</span>; <span class="tex-math">0.025</span>; <span class="tex-math">0.030</span>; <span class="tex-math">0.032</span>; <span class="tex-math">0.038</span></p>
<p>根据所给的信息，给出模型的初步确定，并且根据自己得到的模型给出相应的参数估计，要求写出计算过程.</p>
<p><strong>【解答】</strong> 观察数据认为 PACF 二阶截尾，ACF 拖尾，故考虑 ARMA<span class="tex-math">(2,0)</span> 模型拟合.</p>
<p>均值为零，模型即为 <span class="tex-math">X_T - \beta_1 X_{T-1} - \beta_2 X_{T-2} = \varepsilon_T</span>，<span class="tex-math">\varepsilon_T \sim \mathrm{WN}(0, \sigma^2)</span>.</p>
<p>由数据 <span class="tex-math">\hat{\rho}_1 = 0.340</span>，<span class="tex-math">\hat{\rho}_2 = 0.321</span>，故由 Y-W 方程有 <span class="tex-math tex-display">\hat{\beta}_1 = \frac{1-\hat{\rho}_2}{1-\hat{\rho}_1^{\,2}}\,\hat{\rho}_1 = 0.261;\qquad
\hat{\beta}_2 = \frac{\hat{\rho}_2-\hat{\rho}_1^{\,2}}{1-\hat{\rho}_1^{\,2}} = 0.232</span> <span class="tex-math tex-display">\hat{\sigma}^2 = \hat{\gamma}_0\bigl(1-\hat{\beta}_1\hat{\rho}_1-\hat{\beta}_2\hat{\rho}_2\bigr) = 2.508</span></p>
</div>

## 五、（20 分）

<div class="exam-body" v-pre>
<p>考虑如下平稳时间序列模型 <span class="tex-math tex-display">X_t = \epsilon_t - 0.4 \epsilon_{t-1} + 0.6 \epsilon_{t-2},\quad \epsilon_t \sim \mathrm{WN}(0, 3)</span> 令 <span class="tex-math">U_t = X_t + X_{t+1}</span>，</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>仅依赖于 <span class="tex-math">X_{t-1}</span> 和 <span class="tex-math">X_t</span> 对 <span class="tex-math">U_{t+1}</span> 做最佳线性预测，给出表达式，并计算均方误差；</p>
<p><strong>【解答】</strong> Now <span class="tex-math tex-display">\Gamma = \begin{pmatrix} \mathrm{Cov}(X_t,X_t) &amp; \mathrm{Cov}(X_t,X_{t-1})\\ \mathrm{Cov}(X_{t-1},X_t) &amp; \mathrm{Cov}(X_{t-1},X_{t-1}) \end{pmatrix}
= \begin{pmatrix} \gamma(0) &amp; \gamma(1)\\ \gamma(1) &amp; \gamma(0) \end{pmatrix}
= \begin{pmatrix} 1.52 &amp; -0.64\\ -0.64 &amp; 1.52 \end{pmatrix}\sigma^2,</span> and <span class="tex-math tex-display">\begin{align*}
\bm{\beta} &amp;= \begin{pmatrix} \mathrm{Cov}(X_t,U)\\ \mathrm{Cov}(X_{t-1},U) \end{pmatrix}
= \begin{pmatrix} \mathrm{Cov}(X_t,X_{t+1}+X_{t+2})\\ \mathrm{Cov}(X_{t-1},X_{t+1}+X_{t+2}) \end{pmatrix}\\
&amp;= \begin{pmatrix} \gamma(1)+\gamma(2)\\ \gamma(2)+\gamma(3) \end{pmatrix}
= \begin{pmatrix} -0.04\\ 0.6 \end{pmatrix}\sigma^2.
\end{align*}</span> <span class="tex-math tex-display">\bm{a} = \Gamma^{-1}\bm{\beta} = \frac{1}{1.52^2-0.64^2}\begin{pmatrix} 1.52 &amp; 0.64\\ 0.64 &amp; 1.52 \end{pmatrix}\begin{pmatrix} -0.04\\ 0.6 \end{pmatrix} = \begin{pmatrix} 0.1700\\ 0.4663 \end{pmatrix}</span> 于是此时的最佳预测为 <span class="tex-math tex-display">0.1700X_t + 0.4663X_{t-1}</span> 误差为 <span class="tex-math tex-display">\begin{align*}
\mathrm{Var}(U) - \bm{\beta}^T\Gamma^{-1}\bm{\beta}
&amp;= \mathrm{Var}(X_{t+1}+X_{t+2}) - (-0.04\ \ 0.6)\begin{pmatrix} 0.1700\\ 0.4663 \end{pmatrix}\sigma^2\\
&amp;= \mathrm{Var}(X_{t+1}) + \mathrm{Var}(X_{t+2}) + 2\,\mathrm{Cov}(X_{t+1},X_{t+2}) - 0.2730\sigma^2\\
&amp;= 2\gamma(0) + 2\gamma(1) - 0.2730\sigma^2 = 1.76\sigma^2 - 0.2730\sigma^2 = 1.4870\sigma^2 = 4.461.
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">X_t</span> 是可逆的 MA 序列吗？写出逆转形式.</p>
<p><strong>【解答】</strong> <span class="tex-math">-0.6+0.4&lt;1</span>，<span class="tex-math">-0.6-0.4&lt;1</span>，所以可逆.</p>
<p>逆转形式把两个虚根解出来，<span class="tex-math">\lambda_1, \lambda_1 = \dfrac{0.4\pm\sqrt{-0.08}}{2}</span><span class="exam-errata">（勘误：原文重复写为 <span class="tex-math">\lambda_1, \lambda_1</span>，应为 <span class="tex-math">\lambda_1, \lambda_2</span>）</span> <span class="tex-math tex-display">\begin{align*}
X_t &amp;= (1-\lambda_1 B)(1-\lambda_2 B)\varepsilon_t\\
\varepsilon_t &amp;= \frac{1}{(1-\lambda_1 B)(1-\lambda_2 B)}X_t\\
&amp;= \Bigl(\frac{\lambda_2/(\lambda_2-\lambda_1)}{1-\lambda_1 B} - \frac{\lambda_1/(\lambda_2-\lambda_1)}{1-\lambda_2 B}\Bigr)X_t\\
&amp;= \frac{\lambda_2}{\lambda_2-\lambda_1}\sum_{k=0}^{\infty}\lambda_1^k X_{t-j} - \frac{\lambda_1}{\lambda_2-\lambda_1}\sum_{k=0}^{\infty}\lambda_2^k X_{t-j}
\end{align*}</span> <span class="exam-errata">（勘误：末行求和项中的 <span class="tex-math">X_{t-j}</span> 应为 <span class="tex-math">X_{t-k}</span>）</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>基于 <span class="tex-math">t</span> 之前历史信息 <span class="tex-math">\{X_s, s \le t\}</span> 预测 <span class="tex-math">U_{t+1}</span>，则最佳的线性预测是多少（求出表达式）？均方误差是多少？与 (1) 相比谁更优？</p>
<p><strong>【解答】</strong> 基于所有历史信息 <span class="tex-math tex-display">\begin{align*}
X_{t+2} + X_{t+1} &amp;= Z_{t+2} - 0.4Z_{t+1} + 0.6Z_t + Z_{t+1} - 0.4Z_t + 0.6Z_{t-1}\\
&amp;= (Z_{t+2} + 0.6Z_{t+1}) + 0.2Z_t + 0.6Z_{t-1}.
\end{align*}</span> 于是 <span class="tex-math tex-display">\mathcal{P}_t(X_{t+2} + X_{t+1}) = 0.2Z_t + 0.6Z_{t-1},</span> 预测方差为 <span class="tex-math tex-display">\sigma^2 + 0.6^2\sigma^2 = 1.36\sigma^2 = 4.08</span></p>
</dd>
</dl>
</div>
