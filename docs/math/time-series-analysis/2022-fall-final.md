---
title: "2022 年秋季学期时间序列分析期末试卷"
---

# 2022 年秋季学期时间序列分析期末试卷

<div class="exam-links">

**试题** / [答案](/math/time-series-analysis/2022-fall-final-answers) / [试题+答案](/math/time-series-analysis/2022-fall-final-with-answers) · [下载 PDF（78 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/time-series-analysis/pdf/2022-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/time-series-analysis/latex/2022-fall-final/2022-fall-final.tex)

</div>

## 一、填空选择题（32 分，每题只有 1 空的每空 3 分，有两空的每空 2 分，3 空每空 1 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\{X_t\}</span> 为零均值方差为 <span class="tex-math">1</span> 的独立同分布的随机序列，随机序列 <span class="tex-math tex-display">Z_t = \begin{cases}
X_t, &amp; t\text{ 为偶数}, \\
Z_{t-1}, &amp; t\text{ 为奇数},
\end{cases}</span> 则自协方差函数 <span class="tex-math">\gamma_k(Z_t, Z_{t+k}) = \underline{\hspace{3cm}}</span>，则 <span class="tex-math">\{Z_t\}</span> 是个<span class="blank"></span>序列。（平稳、非平稳）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">X_t = 2 Z_{t-1} + Z_{t-1} + \varepsilon_t</span><span class="exam-errata">（勘误：结合参考解答，原题疑为 <span class="tex-math">X_t = 2 Z_t + Z_{t-1} + \varepsilon_t</span>；若按原题 <span class="tex-math">X_t = 3 Z_{t-1} + \varepsilon_t</span>，则 <span class="tex-math">\gamma_0 = 10\sigma^2</span>，<span class="tex-math">|k| \ge 1</span> 时 <span class="tex-math">\gamma_k = 0</span>。）</span>，其中 <span class="tex-math">\{Z_t\}</span> 与 <span class="tex-math">\{\varepsilon_t\}</span> 为两两不相关的白噪声序列，均值为 <span class="tex-math">0</span>，方差为 <span class="tex-math">\sigma^2</span>，则 <span class="tex-math">\{X_t\}</span> 的自协方差为 <span class="tex-math">\gamma_k(X_t, X_{t+k}) = \underline{\hspace{2.5cm}}</span>，而序列 <span class="tex-math">\{X_t\}</span> 与 <span class="tex-math">\{Z_t\}</span> 的 <span class="tex-math">k</span> 阶相关系数 <span class="tex-math">\rho_{XZ}(k) = \operatorname{Corr}(X_t, Z_{t+k}) = \underline{\hspace{2.5cm}}</span>（<span class="tex-math">k = 1, 2, \dots</span>）。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>随机序列 <span class="tex-math">\{Y_t\}</span> 满足下列等式，则属于 <span class="tex-math">\{Y_t\}</span> <span class="blank"></span>模型 <span class="tex-math tex-display">(1 - L)(1 - L^4)(1 - 0.4 L^4) Y_t = (1 + 0.2 L)(1 + 0.8 L^4) \varepsilon_t, \quad \varepsilon_t \sim \mathrm{WN}(0, \sigma^2)</span></p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">\mathrm{ARIMA}(1, 1, 1) \times (1, 0, 1)_4</span></td>
<td style="text-align: left;">(B) <span class="tex-math">\mathrm{ARIMA}(0, 1, 1) \times (1, 1, 1)_4</span></td>
</tr>
<tr>
<td style="text-align: left;">(C) <span class="tex-math">\mathrm{ARIMA}(1, 0, 1) \times (1, 0, 1)_4</span></td>
<td style="text-align: left;">(D) <span class="tex-math">\mathrm{ARIMA}(1, 1, 0) \times (1, 1, 1)_4</span></td>
</tr>
</tbody>
</table>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathrm{ARMA}(2, 1)</span>：<span class="tex-math">X_t = 0.5 X_{t-1} + a X_{t-2} + \epsilon_t - 0.1 \epsilon_{t-1}</span>，当 <span class="tex-math">a</span> 满足<span class="blank"></span>时，模型平稳。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>考虑 <span class="tex-math">\mathrm{ARCH}(1)</span> 模型 <span class="tex-math">\epsilon_t = v_t \sqrt{\alpha_0 + \alpha_1 \epsilon_{t-1}^2}</span>，其中 <span class="tex-math">v_t</span> 为高斯白噪声序列 <span class="tex-math">\mathrm{WN}(0, 1)</span>。则 <span class="tex-math">\epsilon_t</span> 的方差为<span class="blank"></span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>某一观测值序列最后 4 期的观测值为 <span class="tex-math">x_{t-3} = 5</span>，<span class="tex-math">x_{t-2} = 5.4</span>，<span class="tex-math">x_{t-1} = 5.8</span>，<span class="tex-math">x_t = 6.2</span>，使用 4 期移动平均法预测 <span class="tex-math">\hat{x}_{t+2}</span> <span class="blank"></span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><span class="tex-math">\gamma_k</span> 是因果 <span class="tex-math">\mathrm{AR}(p)</span> 序列 <span class="tex-math">X_t</span> 的协方差函数，<span class="tex-math">f(\lambda)</span> 是 <span class="tex-math">X_t</span> 的谱密度，则 <span class="tex-math tex-display">Y_t = \sum_{j=-\infty}^{\infty} \gamma_j X_{t-j}</span> 的谱密度为<span class="blank"></span>。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>为了判断一个平稳序列中是否含有信息，是否可以继续分析，需要对该序列进行<span class="blank"></span>检验，该检验用到的统计量是<span class="blank"></span>分布。原假设为<span class="blank"></span>。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathrm{AR}(p)</span> 模型 <span class="tex-math tex-display">X_t = \phi_0 + \phi_1 X_{t-1} + \cdots + \phi_p X_{t-p} + \epsilon_t</span> 的传递形式为 <span class="tex-math">X_t = \mu + \sum_{k=0}^{\infty} \psi_k \epsilon_{t-k}</span>，则 <span class="tex-math">\sum_{k=0}^{\infty} \psi_k \left(\frac{1}{2}\right)^k = \underline{\hspace{3.5cm}}</span>。</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p><span class="tex-math">\mathrm{AR}(2)</span> 模型，设自相关系数为 <span class="tex-math">\rho_1 = 0.6</span>，<span class="tex-math">\rho_2 = 0.5</span>。则 2 阶偏自相关系数 <span class="tex-math">\phi_{22} = \underline{\hspace{2.5cm}}</span>。</p>
</dd>
</dl>
</div>

## 二、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\xi(t) = A \cos(\lambda t + \Theta)</span>，其中相角 <span class="tex-math">\Theta</span> 为 <span class="tex-math">(-\pi, \pi)</span> 内均匀分布的随机变量，<span class="tex-math">\lambda</span> 为与 <span class="tex-math">\Theta</span> 相互独立的随机变量，概率密度为 <span class="tex-math">f_\lambda(x)</span>。<span class="tex-math">A</span> 为确定性常数。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证 <span class="tex-math">\{\xi(t)\}</span> 是平稳过程。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求证 <span class="tex-math">\xi(t)</span> 的功率谱密度为 <span class="tex-math tex-display">S_\xi(\omega) = \frac{A^2 \pi}{2}\bigl[f_\lambda(\omega) + f_\lambda(-\omega)\bigr]</span></p>
</dd>
</dl>
</div>

## 三、（20 分）

<div class="exam-body" v-pre>
<p>考虑如下的时间序列模型 <span class="tex-math">\mathrm{ARMA}(1, 2)</span> <span class="tex-math tex-display">X_t = 0.8 X_{t-1} + \epsilon_t + 0.7 \epsilon_{t-1} + 0.6 \epsilon_{t-2}, \quad \epsilon_t \sim \mathrm{WN}(0, \sigma^2),</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出 <span class="tex-math">k</span> 阶自相关系数 <span class="tex-math">\rho_k</span>，<span class="tex-math">k \ge 0</span> 满足的递推式。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>说明该序列的因果性和可逆性。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>如果是可逆的，写出该模型的可逆形式。</p>
</dd>
</dl>
</div>

## 四、（18 分）

<div class="exam-body" v-pre>
<p>考虑如下的时间序列模型 <span class="tex-math">\mathrm{AR}(2)</span> <span class="tex-math tex-display">X_t = \frac{1}{16} X_{t-2} + \varepsilon_t, \quad \epsilon \sim \mathrm{WN}(0, \sigma^2)</span></p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>已知 <span class="tex-math">X_t, X_{t-1}, \dots</span> 时，<span class="tex-math">X_{t+l}</span> 的最佳线性预测 <span class="tex-math">\hat{X}_t(l)</span>。</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>试求 1) 中 <span class="tex-math">\hat{X}_t(l)</span> 的均方误差 <span class="tex-math">E[e_t(l)^2]</span>，<span class="tex-math">l = 1, 2, \dots</span>。（用 <span class="tex-math">\{X_t, t = \pm 1, \pm 2, \dots\}</span> 的自协方差函数表示。）</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>试求极限 <span class="tex-math">\lim_{t \to \infty} E[e_t(l)^2]</span><span class="exam-errata">（勘误：原题下标误印为 <span class="tex-math">t \to \infty</span>，应为 <span class="tex-math">l \to \infty</span>。）</span>。</p>
</dd>
</dl>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>考虑平稳（因果）<span class="tex-math">\mathrm{AR}(3)</span> 模型 <span class="tex-math tex-display">X_t = 0.9 X_{t-3} + \varepsilon_t, \quad \varepsilon_t \sim \mathrm{WN}(0, \sigma^2),</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出 <span class="tex-math">X_t</span> 的谱密度 <span class="tex-math">f_X(\omega)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算滤波后过程 <span class="tex-math tex-display">Y_t = \frac{1}{3}(X_{t-1} + X_t + X_{t+1})</span> 的谱密度 <span class="tex-math">f_Y(\omega)</span>，并比较 <span class="tex-math">f_X(\omega)</span> 和 <span class="tex-math">f_Y(\omega)</span> 在频率 <span class="tex-math">\omega = 2\pi/3</span> 的值。</p>
</dd>
</dl>
</div>
