---
title: "2021 年春季学期时间序列分析期末试卷（B 卷）"
---

# 2021 年春季学期时间序列分析期末试卷（B 卷）

<div class="exam-links">

[下载 PDF（67 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/time-series-analysis/pdf/2021-spring-final-b.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/time-series-analysis/latex/2021-spring-final-b/2021-spring-final-b.tex)

</div>

## 一、(32 分) 填空选择题（每空 2 分，答案请写在答题纸上）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>为了判断一个平稳序列中是否含有信息，是否可以继续分析，需要对该序列进行<span class="blank"></span>检验，该检验用到的统计量是<span class="blank"></span>分布. 原假设为<span class="blank"></span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设<span class="tex-math">\mathrm{ARMA}(2, 1)</span>：<span class="tex-math">X_t - 0.1X_{t-1} + aX_{t-2} = \epsilon_t - 0.5\epsilon_{t-1}</span>，当<span class="tex-math">a</span>满足<span class="blank"></span>条件时，模型是平稳的的.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设<span class="tex-math">Y_t</span>是个白噪声序列，模拟一条<span class="tex-math">n = 400</span>的<span class="tex-math">Y_t</span>序列. 若我们进行研究其一阶协方差<span class="tex-math">\gamma_1</span>的估计<span class="tex-math">\hat{\gamma}_1</span>，则<span class="tex-math">\hat{\gamma}_1</span>的<span class="tex-math">95\%</span>的置信区间<span class="blank"></span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>考虑如下的平稳过程，<span class="tex-math">EA = EB = EAB = 0, EA^2 = EB^2 = \sigma^2</span>， <span class="tex-math tex-display">X_t = A\cos(\omega t) + B\sin(\omega t), \quad \omega \in [0, \pi]</span> 证明基于<span class="tex-math">X_1, X_2, X_3</span>作最佳线性预测<span class="tex-math">E[X_4 | X_3, X_2, X_1] =</span> <span class="blank"></span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>对平稳的<span class="tex-math">\mathrm{AR}(2)</span>模型<span class="tex-math">X_t = a_1 X_{t-1} + a_2 X_{t-2} + \epsilon_t</span>，则偏相关系数<span class="tex-math">\phi_{11} =</span> <span class="blank"></span>，<span class="tex-math">\phi_{22} =</span> <span class="blank"></span>，<span class="tex-math">\phi_{33} =</span> <span class="blank"></span>.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设<span class="tex-math">X_t</span>是随机游走序列，即<span class="tex-math">X_t = X_{t-1} + \varepsilon_t, \varepsilon_t \sim WN(0, \sigma^2)</span>. 则该序列的的自相关系数<span class="tex-math">\rho(t, s) = Corr(X_t, X_s) =</span> <span class="blank"></span>.</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>对于可逆的<span class="tex-math">\mathrm{MA}(q)</span>模型，它的传递形式可写为 <span class="tex-math tex-display">X_t = \sum_{k=0}^{q} b_k \epsilon_{t-k}, \text{ 其中}, b_0 = 1, \epsilon_t \sim N(0, \sigma^2).</span> 则基于<span class="tex-math">t</span>及之前对<span class="tex-math">X_{t+l}</span>预测均方误差为<span class="blank"></span>.</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><span class="tex-math">\mathrm{AR}(2)</span>模型的自相关系数<span class="tex-math">\rho_1 = 0.6</span>, <span class="tex-math">\rho_2 = 0.5</span>, 则该模型系数<span class="tex-math">a_1 =</span> <span class="blank"></span>, <span class="tex-math">a_2 =</span> <span class="blank"></span>.</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>考虑如下的时间序列模型<span class="tex-math">\mathrm{MA}(2)</span> <span class="tex-math tex-display">Y_t = 40 + \epsilon_t - 0.6\epsilon_{t-1} + 0.8\epsilon_{t-2}, \quad \epsilon_t \sim N(0, 20),</span> <span class="tex-math">\epsilon_t = 2, \epsilon_{t-1} = -4, \epsilon_{t-2} = -6</span>. 则未来两期的值<span class="tex-math">Y_{t+1} =</span> <span class="blank"></span>, <span class="tex-math">Y_{t+2} =</span> <span class="blank"></span>.</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>当且仅当<span class="tex-math">\theta_2</span>满足<span class="blank"></span>时，<span class="tex-math">\mathrm{MA}(2)</span>模型 <span class="tex-math tex-display">X_t = \mu + \epsilon_t - \epsilon_{t-1} - \theta_2 \epsilon_{t-2}</span> 可逆.</p>
</dd>
</dl>
</div>

## 二、(20 分)

<div class="exam-body" v-pre>
<p>考虑以<span class="tex-math">\mathrm{MA}(2)</span>模型 <span class="tex-math tex-display">X_t = (1 - 0.8L + 0.64L^2)\varepsilon_t, \quad \varepsilon_t \sim N(0, \sigma^2),</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>请问该模型是否是可逆过程？若是，请写出该模型的逆转形式.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>已知<span class="tex-math">X_t, X_{t-1}, \dots</span>，求出<span class="tex-math">X_{t+l}</span>的最佳线性预测，并求出最佳预测的<span class="tex-math">95\%</span>的置信区间.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>写出该模型的谱密度函数.</p>
</dd>
</dl>
</div>

## 三、(18 分)

<div class="exam-body" v-pre>
<p>从<span class="tex-math">\mathrm{AR}(2)</span>模型<span class="tex-math">X_t = 1.5X_{t-1} - 0.75X_{t-2} + \epsilon_t</span>, <span class="tex-math">\epsilon_t \sim N(0, 1)</span>模拟产生了<span class="tex-math">n = 144</span>个数据，从这组数据计算的<span class="tex-math">\hat{\gamma}(0) = 8.434</span>, <span class="tex-math">\hat{\rho}(1) = 0.834</span>, <span class="tex-math">\hat{\rho}(2) = 0.476</span>, 求<span class="tex-math">a_1, a_2</span>及<span class="tex-math">\sigma^2</span>的估计以及<span class="tex-math">\mathrm{a} = (a_1, a_2)^T</span>估计的协差阵的渐近估计.</p>
</div>

## 四、(20 分)

<div class="exam-body" v-pre>
<p>对<span class="tex-math">\mathrm{ARMA}(p, q)</span>序列 <span class="tex-math tex-display">X_t = a_1 X_{t-1} + \dots + a_p X_{t-p} + \epsilon_t + b_1 \epsilon_{t-1} + \dots + b_q \epsilon_{t-q}, \quad \epsilon_t \sim WN(0, \sigma^2),</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>令<span class="tex-math">m = \max\{p, q\}</span> <span class="tex-math tex-display">Y_t = \begin{cases}
      X_t / \sigma, &amp; t = 1, \dots, m \\
      (X_t - aX_{t-1} - \dots - a_p X_{t-p}) / \sigma, &amp; t = m+1, \dots,
    \end{cases}</span> 求解<span class="tex-math">\mathbb{E} Y_t Y_s</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>令<span class="tex-math">\{\eta_t\}</span>是和<span class="tex-math">\{\epsilon_t\}</span>独立的白噪声<span class="tex-math">WN(0, \nu^2)</span>，试问 <span class="tex-math tex-display">Z_t = X_t + \eta_t</span> 还是<span class="tex-math">\mathrm{ARMA}</span>序列吗？如果是，阶数是多少？</p>
</dd>
</dl>
</div>

## 五、(10 分)

<div class="exam-body" v-pre>
<p>考虑平稳(因果)<span class="tex-math">\mathrm{AR}(p)</span>模型 <span class="tex-math tex-display">X_t = a_1 X_{t-1} + \cdots + a_p X_{t-p} + \varepsilon_t, \quad \varepsilon_t \sim WN(0, \sigma^2),</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出<span class="tex-math">X_t</span>的谱密度<span class="tex-math">f_X(\omega)</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">Y_t</span>为<span class="tex-math">X_t</span>的逆谱密度<span class="tex-math">f_Y(\omega) = \dfrac{1}{4\pi^2 f_X(\omega)}</span>所对应的随机序列，验证<span class="tex-math">Y_t</span>是<span class="tex-math">\mathrm{MA}(p)</span>序列.</p>
</dd>
</dl>
</div>
