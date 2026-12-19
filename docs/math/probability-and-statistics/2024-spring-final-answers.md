---
title: "2024 年春季学期概率论与数理统计期末试卷参考解答"
---

# 2024 年春季学期概率论与数理统计期末试卷参考解答

<div class="exam-links">

[试题](/math/probability-and-statistics/2024-spring-final) / **答案** / [试题+答案](/math/probability-and-statistics/2024-spring-final-with-answers) · [下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2024-spring-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2024-spring-final/2024-spring-final.tex)

</div>

## 一、（30 分，每小题 3 分）填空题或单选题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{2}{5}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{5}{104}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1}{36}</span></p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math">1</span></p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>(9)</span></dt>
<dd>
<p><span class="tex-math">[0.006, 0.021]</span></p>
</dd>
<dt><span>(10)</span></dt>
<dd>
<p>A</p>
</dd>
</dl>
</div>

## 二、（18 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>由联合密度和边缘密度的关系可知<span class="exam-note">（注：本大题每小题 6 分；变量取值范围缺失或出错，一处扣 1 分）</span>， <span class="tex-math tex-display">\begin{align*}
f_1(x) &amp;= \int_0^\infty x\mathrm{e}^{-x(y+1)}\,\mathrm{d}y = \mathrm{e}^{-x}, &amp; x &amp;&gt; 0, \\
f_2(y) &amp;= \int_0^\infty x\mathrm{e}^{-x(y+1)}\,\mathrm{d}x = \frac{1}{(y+1)^2}, &amp; y &amp;&gt; 0.
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由条件密度函数公式和 (1)，可知在 <span class="tex-math">X = x &gt; 0</span> 的条件下 <span class="tex-math">Y</span> 的条件密度函数为 <span class="tex-math tex-display">f_{Y|X}(y \mid x) = \frac{f(x, y)}{f_1(x)} = \frac{x\mathrm{e}^{-x(y+1)}}{\mathrm{e}^{-x}} = x\mathrm{e}^{-xy},\quad y &gt; 0,</span> 即此时 <span class="tex-math">Y</span> 的条件分布是参数为 <span class="tex-math">x</span> 的指数分布．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>由 (1) 可知，<span class="tex-math">\mathrm{E}Y = \int_0^\infty \frac{y}{(y+1)^2}\,\mathrm{d}y = \infty</span>，即期望 <span class="tex-math">\mathrm{E}Y</span> 不存在。而由 (2) 及指数分布的性质可知，对任一 <span class="tex-math">x &gt; 0</span>，有 <span class="tex-math">\mathrm{E}[Y \mid X = x] = \frac{1}{x}</span>，故 <span class="tex-math">\mathrm{E}[Y \mid X] = \frac{1}{X}</span>。再由全期望公式， <span class="tex-math tex-display">\mathrm{E}[XY] = \mathrm{E}[\mathrm{E}(XY \mid X)] = \mathrm{E}[X\mathrm{E}(Y \mid X)] = \mathrm{E}\!\left[X \cdot \frac{1}{X}\right] = 1.</span> 上述结果也可由 <span class="tex-math">\mathrm{E}[XY] = \int_0^\infty \int_0^\infty xyf(x, y)\,\mathrm{d}x\,\mathrm{d}y</span> 直接计算得出．</p>
</dd>
</dl>
</div>

## 三、（18 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>易知 <span class="tex-math">\mathrm{P}(Z = X) = \mathrm{P}(X &lt; Y)</span>，故由连续型全概率公式可知<span class="exam-note">（注：本大题每小题 6 分）</span> <span class="tex-math tex-display">\mathrm{P}(Z = X) = \int_0^\infty \mathrm{P}(Y &gt; x \mid X = x)f_X(x)\,\mathrm{d}x = \int_0^\infty \lambda\mathrm{e}^{-(\lambda+\mu)x}\,\mathrm{d}x = \frac{\lambda}{\lambda+\mu}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>首先由 (1) 可知，<span class="tex-math">\mathrm{P}(W = 0) = \mathrm{P}(X &lt; Y) = \frac{\lambda}{\lambda+\mu}</span>。而对任一 <span class="tex-math">w &gt; 0</span>， <span class="tex-math tex-display">\mathrm{P}(W &gt; w) = \mathrm{P}(X - Y &gt; w) = \int_0^\infty \mathrm{P}(X &gt; y + w)\mu\mathrm{e}^{-\mu y}\,\mathrm{d}y = \int_0^\infty \mu\mathrm{e}^{-\lambda(y+w)-\mu y}\,\mathrm{d}y = \frac{\mu}{\lambda+\mu}\mathrm{e}^{-\lambda w}.</span> 从而，分布函数 <span class="tex-math">F_W(w)</span> 为<span class="exam-note">（注：注意下式的完整性，不完整至少扣 1 分）</span> <span class="tex-math tex-display">F_W(w) = \begin{cases}
0, &amp; w &lt; 0; \\[4pt]
\dfrac{\lambda}{\lambda+\mu}, &amp; w = 0; \\[8pt]
1 - \dfrac{\mu}{\lambda+\mu}\mathrm{e}^{-\lambda w}, &amp; w &gt; 0.
\end{cases}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>独立。我们只需证明对任一 <span class="tex-math">z &gt; 0</span>，事件 <span class="tex-math">\{Z &gt; z\}</span> 与 <span class="tex-math">\{X &lt; Y\}</span> 相互独立即可。由 <span class="tex-math tex-display">\mathrm{P}(X &lt; Y, Z &gt; z) = \mathrm{P}(z &lt; X &lt; Y) = \frac{\lambda}{\lambda+\mu}\mathrm{e}^{-(\lambda+\mu)z} = \mathrm{P}(X &lt; Y) \cdot \mathrm{P}(Z &gt; z),</span> 即知结论成立．<span class="exam-note">（注：结论 2 分，证明过程 4 分）</span></p>
</dd>
</dl>
</div>

## 四、（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>由于总体期望<span class="exam-note">（注：本大题每小题 5 分）</span> <span class="tex-math tex-display">\mathrm{E}X = \int_0^\infty -x\theta^x \ln\theta\,\mathrm{d}x = -\frac{1}{\ln\theta},</span> 可知 <span class="tex-math">\theta</span> 的矩估计 <span class="tex-math">\hat{\theta} = \exp\{-1/\overline{X}\}</span>，其中 <span class="tex-math">\overline{X}</span> 为样本均值．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>先求 <span class="tex-math">\theta</span> 的最大似然估计。由似然函数 <span class="tex-math">L(\theta) = -\theta^{\sum_{i=1}^n X_i}(\ln\theta)^n</span><span class="exam-errata">（勘误：原文漏写因子 <span class="tex-math">(-1)^n</span>，应为 <span class="tex-math">L(\theta) = (-\ln\theta)^n \theta^{\sum_{i=1}^n X_i}</span>）</span>知对数似然函数为 <span class="tex-math tex-display">l(\theta) = -\ln\theta \sum_{i=1}^n X_i - n\ln\ln\theta.</span> <span class="exam-errata">（勘误：因 <span class="tex-math">0 &lt; \theta &lt; 1</span> 故 <span class="tex-math">\ln\theta &lt; 0</span>，且原式整体符号有误（实为 <span class="tex-math">-l(\theta)</span>）；应为 <span class="tex-math">l(\theta) = \ln\theta \sum_{i=1}^n X_i + n\ln(-\ln\theta)</span>）</span></p>
<p>令 <span class="tex-math tex-display">\frac{\partial l}{\partial\theta} = -\frac{1}{\theta}\sum_{i=1}^n X_i - \frac{n}{\theta\ln\theta} = 0,</span> <span class="exam-errata">（勘误：承上式整体符号有误，应为 <span class="tex-math">\frac{\partial l}{\partial\theta} = \frac{1}{\theta}\sum_{i=1}^n X_i + \frac{n}{\theta\ln\theta} = 0</span>，不影响驻点方程）</span></p>
<p>再化简可得 <span class="tex-math">\overline{X} + \frac{1}{\ln\theta} = 0</span>。由此可知，<span class="tex-math">\theta</span> 的最大似然估计也为 <span class="tex-math">\exp\{-1/\overline{X}\}</span>。从而，<span class="tex-math">h(\theta) = (\ln\theta)^{-1}</span> 的最大似然估计 <span class="tex-math">\hat{h} = -\overline{X}</span>．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>为无偏估计。这是因为由 (1) 和 (2) 可知， <span class="tex-math tex-display">\mathrm{E}[\hat{h}] = -\mathrm{E}[\overline{X}] = -\mathrm{E}X = (\ln\theta)^{-1}.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>由独立同分布场合下的中心极限定理（或 Lindeberg-Lévy CLT）可知 <span class="tex-math">b = \sqrt{\mathrm{Var}(X)}</span>。而由 <span class="tex-math tex-display">\mathrm{E}[X^2] = \int_0^\infty -x^2 \theta^x \ln\theta\,\mathrm{d}x = \frac{2}{\ln^2\theta}</span> 及 (1) 可知，<span class="tex-math">\mathrm{Var}(X) = 1/(\ln^2\theta)</span>。故 <span class="tex-math">b = -(\ln\theta)^{-1}</span>．</p>
</dd>
</dl>
</div>

## 五、（14 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>首先通过计算可以得到两班成绩的样本均值分别为 <span class="tex-math">\bar{x} = 81.0769,\ \bar{y} = 83.4167</span>。在原假设 <span class="tex-math">H_0</span> 成立条件下，检验统计量<span class="exam-note">（注：本大题每小题 7 分）</span> <span class="tex-math tex-display">T = \frac{\bar{x} - \bar{y}}{\sqrt{\dfrac{195}{13} + \dfrac{120}{12}}} = \frac{\bar{x} - \bar{y}}{5} \sim N(0, 1).</span> 故在显著性水平 <span class="tex-math">\alpha = 0.05</span> 下，拒绝域为 <span class="tex-math">T &lt; -u_{0.05} = -1.645</span>。代入数值后计算可得 <span class="tex-math">T = -0.4679 &gt; -1.645</span>，从而我们应接受 <span class="tex-math">H_0</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>在备择假设 <span class="tex-math">H_1</span> 成立下，检验统计量 <span class="tex-math">T \sim N(-1.8, 1)</span><span class="exam-errata">（勘误：因 <span class="tex-math">T = (\bar{x} - \bar{y})/5</span>，在 <span class="tex-math">H_1 \colon \mu_1 - \mu_2 = -1.8</span> 下应为 <span class="tex-math">T \sim N(-0.36, 1)</span>；下文计算已按 <span class="tex-math">-1.8/5</span> 正确处理）</span>，故功效函数值为 <span class="tex-math tex-display">\begin{align*}
\mathrm{P}_{H_1}(T &lt; -u_{0.05}) &amp;= \mathrm{P}_{H_1}\!\left(\frac{\bar{x} - \bar{y}}{5} &lt; -u_{0.05}\right) \\
&amp;= \mathrm{P}_{H_1}\!\left(\frac{\bar{x} - \bar{y} + 1.8}{5} &lt; \frac{1.8}{5} - 1.645\right) \\
&amp;= \Phi(-1.285) \\
&amp;= 1 - \Phi(1.285) \\
&amp;= 0.1.
\end{align*}</span></p>
</dd>
</dl>
<p><strong>附录</strong>上分位数：<span class="tex-math">u_{0.025} = 1.96</span>，<span class="tex-math">u_{0.05} = 1.645</span>，<span class="tex-math">u_{0.1} = 1.285</span>，<span class="tex-math">u_{0.2} = 0.845</span>，<span class="tex-math">u_{0.3} = 0.525</span>，<span class="tex-math">t_{23}(0.05) = 1.7139</span>，<span class="tex-math">t_{23}(0.025) = 2.0687</span>，<span class="tex-math">t_{24}(0.05) = 1.7109</span>，<span class="tex-math">t_{24}(0.025) = 2.0639</span>，<span class="tex-math">\chi^2_{15}(0.05) = 24.996</span>，<span class="tex-math">\chi^2_{15}(0.95) = 7.261</span>，<span class="tex-math">\chi^2_{15}(0.10) = 22.307</span>，<span class="tex-math">\chi^2_{15}(0.90) = 8.547</span>．</p>
</div>
