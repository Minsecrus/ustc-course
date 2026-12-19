---
title: "2018 年秋季学期时间序列分析期末试卷"
---

# 2018 年秋季学期时间序列分析期末试卷

<div class="exam-links">

**试题** / [答案](/math/time-series-analysis/2018-fall-final-answers) / [试题+答案](/math/time-series-analysis/2018-fall-final-with-answers) · [下载 PDF（64 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/time-series-analysis/pdf/2018-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/time-series-analysis/latex/2018-fall-final/2018-fall-final.tex)

</div>

## 一、填空题（每题 2 分，共 26 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>称时间序列 <span class="tex-math">x_t</span> 是另一个时间序列 <span class="tex-math">y_t</span> 的 Granger 原因，指 <span class="blank"></span>，向量自回归模型 <span class="tex-math">\mathrm{VAR}(p)</span>，变量个数为 <span class="tex-math">N</span>，那么待估计的参数个数是 <span class="blank"></span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathrm{ARMA}(1,2)</span>：<span class="tex-math">X_t = 0.1 X_{t-1} + \epsilon_t - 0.5 \epsilon_{t-1} + a \epsilon_{t-2}</span>，当 <span class="tex-math">a</span> 满足 <span class="blank"></span> 条件时，模型是可逆的。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathrm{AR}(p)</span> 模型 <span class="tex-math tex-display">X_t = \phi_0 + \phi_1 X_{t-1} + \cdots + \phi_p X_{t-p} + \epsilon_t</span> 的传递形式为 <span class="tex-math">X_t = \mu + \sum_{k=0}^{\infty} \psi_k \epsilon_{t-k}</span>，则 <span class="tex-math">\sum_{k=0}^{\infty} \psi_k \left(\frac{1}{2}\right)^k = \underline{\hspace{2.5cm}}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">\{X_t, t = 0, \pm 1, \pm 2, \dots\}</span> 是满足 <span class="tex-math">\mathrm{MA}(q)</span> 模型 <span class="tex-math tex-display">X_t = \mu + \epsilon_t + \theta_1 \epsilon_{t-1} + \cdots + \theta_q \epsilon_{t-q}, \quad \epsilon_t \sim \mathrm{WN}(0, \sigma^2)</span> 的序列，则已知 <span class="tex-math">X_t, X_{t-1}, \dots</span> 时，<span class="tex-math">X_{t+l}</span> 的最佳线性预测 <span class="tex-math">\hat{X}(t+l)</span>（<span class="tex-math">l \ge 1</span>）的均方误差是 <span class="blank"></span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>若 <span class="tex-math">Y_t</span> 满足 <span class="tex-math">\nabla_{12} \nabla Y_t = \epsilon_t - \theta \epsilon_{t-1} - \Theta \epsilon_{t-12} + \theta \Theta \epsilon_{t-13}</span>，该模型为一个季节周期为 <span class="blank"></span> 的乘法季节模型，记为 <span class="blank"></span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>如果模型中存在信息影响不对称现象，即好消息和坏消息对波动有不同影响。这种情况一般采用 <span class="blank"></span> 模型和 <span class="blank"></span> 模型。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>时间序列 <span class="tex-math">\{X_t\}</span>，满足下列三个条件 <span class="blank"></span> 时，称其为平稳过程。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><span class="tex-math">Y_t = \phi_1 Y_{t-1} + \phi_2 Y_{t-2} + \epsilon_t</span>，已知 <span class="tex-math">\rho_1 = 0.4</span>，<span class="tex-math">\rho_2 = 0.2</span>，则 <span class="tex-math">\phi_1 = \underline{\hspace{2cm}}</span>，<span class="tex-math">\phi_2 = \underline{\hspace{2cm}}</span>。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">U</span> 与 <span class="tex-math">V</span> 不相关且方差相等为 <span class="tex-math">\sigma^2</span>，且二阶矩存在。令 <span class="tex-math">X_t = U \cos(\omega t) + V \sin(\omega t),\, t \in T</span>，则序列 <span class="tex-math">\{X_t, t \in T\}</span> 的自相关函数 <span class="tex-math">\rho(s,t) = \underline{\hspace{2.5cm}}</span>。</p>
</dd>
</dl>
</div>

## 二、简单计算题（每题 8 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对 <span class="tex-math">\mathrm{ARIMA}(p,d,q)</span> 模型，确定 <span class="tex-math">p,d,q</span>，并求出 <span class="tex-math">E\Delta Y_t</span> 和 <span class="tex-math">\mathrm{Var}(\Delta Y_t)</span>。 <span class="tex-math tex-display">Y_t = 10 + 1.5 Y_{t-1} - 0.5 Y_{t-2} + \epsilon_t - 0.5 \epsilon_{t-1}, \quad \epsilon_t \sim \mathrm{WN}(0,1).</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对 <span class="tex-math">\mathrm{ARMA}(1,1)</span> 序列 <span class="tex-math">X_t = 0.5 X_{t-1} + \epsilon_t - 0.25 \epsilon_{t-1},\, \epsilon_t \sim \mathrm{WN}(0, \sigma^2)</span>，求解它的自相关系数 <span class="tex-math">\rho_k,\, k \ge 2</span> 的递推式。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对任意一个 <span class="tex-math">\mathrm{MA}(1)</span> 序列， <span class="tex-math tex-display">X_t = \epsilon_t + \theta \epsilon_{t-1}, \quad \epsilon_t \sim \mathrm{WN}(0, \sigma^2),</span> 求证它的 <span class="tex-math">1</span> 阶自相关系数满足 <span class="tex-math">-1/2 \le \rho_1 \le 1/2</span>。</p>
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
</dd>
</dl>
</div>
