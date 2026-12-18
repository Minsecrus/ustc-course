---
title: "2017 年秋季学期时间序列分析期末试卷（A 卷）"
---

# 2017 年秋季学期时间序列分析期末试卷（A 卷）

<div class="exam-links">

阅读：**试题** / [答案](/math/time-series-analysis/2017-fall-final-a-answers) / [试题+答案](/math/time-series-analysis/2017-fall-final-a-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/time-series-analysis/pdf/2017-fall-final-a.pdf) · [⬇️ 下载 PDF（65 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/time-series-analysis/pdf/2017-fall-final-a.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/time-series-analysis/latex/2017-fall-final-a/2017-fall-final-a.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/time-series-analysis/raw/2017-fall-final-a-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/time-series-analysis/raw/2017-fall-final-a-2.pdf)

</div>

## 一、填空题（每空 2 分，答题请写在试卷上）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知 <span class="tex-math">\mathrm{AR}(1)</span> 模型：<span class="tex-math">X_t = 0.5 + 0.8 X_{t-1} + \epsilon_t</span>，<span class="tex-math">\epsilon_t \sim \mathrm{WN}(0, \sigma^2)</span>. <span class="tex-math">EX_t = \underline{\hspace{2.8cm}}</span>，自相关系数 <span class="tex-math">\rho_1 = \underline{\hspace{2.8cm}}</span>，偏相关系数 <span class="tex-math">\phi_{11} = \underline{\hspace{2.8cm}}</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>写出季节模型 <span class="tex-math">\mathrm{ARIMA}(0,0,1)\times(0,0,1)_{12}</span> 的表达式 <span class="blank"></span>，并计算 <span class="tex-math">\rho_1 = \underline{\hspace{2.8cm}}</span>，<span class="tex-math">\rho_{12} = \underline{\hspace{2.8cm}}</span>，<span class="tex-math">\rho_{13} = \underline{\hspace{2.8cm}}</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">U</span> 与 <span class="tex-math">V</span> 独立同分布，且二阶矩存在. 令 <span class="tex-math">X_t = U + Vt,\ t \in T</span>，则序列 <span class="tex-math">\{X_t, t \in T\}</span> 的自相关函数 <span class="tex-math">\rho(s, t) = \underline{\hspace{3.8cm}}</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>某一观测值序列 <span class="tex-math">t</span> 期的附近观测值为 <span class="tex-math">x_{t-2} = 5</span>，<span class="tex-math">x_{t-1} = 5.4</span>，<span class="tex-math">x_t = 5.8</span>，<span class="tex-math">x_{t+1} = 6.2</span>，<span class="tex-math">x_{t+2} = 6.3</span>，使用 <span class="tex-math">4</span> 期中心移动平均法估计 <span class="tex-math">\hat{x}_t = \underline{\hspace{4.2cm}}</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>平稳 <span class="tex-math">\mathrm{ARMA}(2, q)</span> 模型 <span class="tex-math tex-display">X_t = \phi_0 + \phi_1 X_{t-1} + \phi_2 X_{t-2} + \epsilon_t + \theta_1 \epsilon_{t-1} + \cdots \theta_q \epsilon_{t-q}</span> 平稳域为 <span class="blank"></span>，均值为 <span class="blank"></span>.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">X_t \sim \mathrm{ARIMA}(0, 1, 0)</span>，把 <span class="tex-math">X_t</span> 称为 <span class="blank"></span>，其序列 <span class="tex-math">X_t</span> 的的（原文如此）自相关函数 <span class="tex-math">\rho(s, t)</span> 为 <span class="blank"></span>. 为了检验序列是否是此 ARIMA <span class="tex-math">(0,1,0)</span> 序列，我们会对序列进行 <span class="blank"></span> 检验，该检验的备择假设为 <span class="blank"></span>.</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设平稳 <span class="tex-math">\mathrm{AR}(p)</span> 模型 <span class="tex-math tex-display">X_t = \phi_0 + \phi_1 X_{t-1} + \cdots + \phi_p X_{t-p} + \epsilon_t</span> 的传递形式为 <span class="tex-math">X_t = \mu + \sum_{k=0}^{\infty} \psi_k \epsilon_{t-k}</span>，则 <span class="tex-math">\sum_{k=0}^{\infty} \psi_k = \underline{\hspace{4.2cm}}</span>.（假设 <span class="tex-math">\phi_0, \phi_1, \dots, \phi_p</span> 已知）</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>对于满足平稳 <span class="tex-math">\mathrm{AR}(p)</span> 模型 <span class="tex-math tex-display">X_t = \phi_0 + \phi_1 X_{t-1} + \cdots + \phi_p X_{t-p}</span> （原文如此，式中无 <span class="tex-math">\epsilon_t</span> 项）的序列 <span class="tex-math">\{X_t, t = 0, \pm 1, \pm 2, \dots\}</span> 来说，已知 <span class="tex-math">X_t, X_{t-1}, \dots</span> 时，<span class="tex-math">X_{t+l}</span> 的最佳线性预测 <span class="tex-math">\hat{X}_t(l)</span> 的预测误差 <span class="tex-math">e_t(l)</span> 的均方误差 <span class="tex-math">E e_t(l)^2</span> 趋于 <span class="blank"></span>，<span class="tex-math">l \to \infty</span>.（用 <span class="tex-math">X_t</span> 的协方差函数表示）</p>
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
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出该模型的简便形式，并说明该序列的平稳性和可逆性.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>如果是平稳的，写出该模型的传递形式.</p>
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
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\theta_0, \theta_1, \theta_2</span> 的矩估计，给出推导过程.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>给定时间序列 <span class="tex-math">\{X_t, t \le T\}</span>，给出均方误差（MSE）最小准则的 <span class="tex-math">k</span> 步线性预测 <span class="tex-math">\hat{X}_{T+k}</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>计算 (3) 式的预测的误差 <span class="tex-math">e_{T+k} = X_{T+k} - \hat{X}_{T+k}</span> 的均值和方差.</p>
</dd>
</dl>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<p>下列样本的自相关系数和偏相关系数是基于零均值的平稳序列（样本量为 <span class="tex-math">500</span>）计算得到的，样本方差为 <span class="tex-math">2.997</span>，</p>
<p>ACF: <span class="tex-math">0.340</span>; <span class="tex-math">0.321</span>; <span class="tex-math">0.370</span>; <span class="tex-math">0.106</span>; <span class="tex-math">0.139</span>; <span class="tex-math">0.171</span>; <span class="tex-math">0.081</span>; <span class="tex-math">0.049</span>; <span class="tex-math">0.124</span>; <span class="tex-math">0.088</span>; <span class="tex-math">0.009</span>;</p>
<p>PACF: <span class="tex-math">0.340</span>; <span class="tex-math">0.494</span>; <span class="tex-math">0.058</span>; <span class="tex-math">0.086</span>; <span class="tex-math">0.040</span>; <span class="tex-math">0.008</span>; <span class="tex-math">0.063</span>; <span class="tex-math">0.025</span>; <span class="tex-math">0.030</span>; <span class="tex-math">0.032</span>; <span class="tex-math">0.038</span></p>
<p>根据所给的信息，给出模型的初步确定，并且根据自己得到的模型给出相应的参数估计，要求写出计算过程.</p>
</div>

## 五、（20 分）

<div class="exam-body" v-pre>
<p>考虑如下平稳时间序列模型 <span class="tex-math tex-display">X_t = \epsilon_t - 0.4 \epsilon_{t-1} + 0.6 \epsilon_{t-2},\quad \epsilon_t \sim \mathrm{WN}(0, 3)</span> 令 <span class="tex-math">U_t = X_t + X_{t+1}</span>，</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>仅依赖于 <span class="tex-math">X_{t-1}</span> 和 <span class="tex-math">X_t</span> 对 <span class="tex-math">U_{t+1}</span> 做最佳线性预测，给出表达式，并计算均方误差；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">X_t</span> 是可逆的 MA 序列吗？写出逆转形式.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>基于 <span class="tex-math">t</span> 之前历史信息 <span class="tex-math">\{X_s, s \le t\}</span> 预测 <span class="tex-math">U_{t+1}</span>，则最佳的线性预测是多少（求出表达式）？均方误差是多少？与 (1) 相比谁更优？</p>
</dd>
</dl>
</div>
