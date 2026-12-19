---
title: "2024 年春季学期数理统计期中试卷及参考解答"
---

# 2024 年春季学期数理统计期中试卷及参考解答

<div class="exam-links">

[试题](/math/mathematical-statistics-stat/2024-spring-midterm) / [答案](/math/mathematical-statistics-stat/2024-spring-midterm-answers) / **试题+答案** · [下载 PDF（139 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-statistics-stat/pdf/2024-spring-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-statistics-stat/latex/2024-spring-midterm/2024-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span><strong>一、</strong></span></dt>
<dd>
<p><strong>（20分）</strong> 设从总体 <span class="tex-math tex-display">
  \begin{array}{c|ccc}
    \mathrm{X} &amp; 0 &amp; 1 &amp; 2 \\ \hline
    P &amp; (1 - \theta)/3 &amp; 1/3 &amp; (1 + \theta)/3
  \end{array}</span> （其中 <span class="tex-math">-1 &lt; \theta &lt; 1</span> 为未知参数）中抽取的一个简单样本 <span class="tex-math">X_1, \dots, X_n</span>，试</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\theta</span> 的充分统计量，其是否为完全统计量？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\theta</span> 的矩估计 <span class="tex-math">\tilde{\theta}</span> 和最大似然估计 <span class="tex-math">\hat{\theta}</span>，是否为无偏估计？</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">n_0, n_1, n_2</span> 分别为 <span class="tex-math">\{x_n\}</span> 中为取值为 <span class="tex-math">1, 2, 3</span> 的个数<span class="exam-errata">（勘误：总体取值应为 <span class="tex-math">0, 1, 2</span>，且多写“为”字）</span>，则 <span class="tex-math tex-display">n = n_0 + n_1 + n_2</span> 样本联合密度为 <span class="tex-math tex-display">f(x_1, \cdots, x_n; \theta) = \left(\frac{1-\theta}{3}\right)^{n_0} \left(\frac{1}{3}\right)^{n_1} \left(\frac{1+\theta}{3}\right)^{n_2}</span> 注意这是指数族，改写为 <span class="tex-math tex-display">f(x_1, \cdots, x_n; \theta) = \left(\frac{1}{3}\right)^{n_1} e^{n_0 \ln\frac{1-\theta}{3} + n_2 \ln\frac{1+\theta}{3}}</span> 即 <span class="tex-math">\bigl(\ln\frac{1-\theta}{3},\, \ln\frac{1+\theta}{3}\bigr)</span> 作为自然参数，显然其在 <span class="tex-math">\mathbb{R}^2</span> 中有内点，则 <span class="tex-math">T(\bm{X}) = (n_0, n_2)</span> 是充分完全统计量<span class="exam-errata">（勘误：参数 <span class="tex-math">\theta</span> 为一维，自然参数像集在 <span class="tex-math">\mathbb{R}^2</span> 中无内点，<span class="tex-math">(n_0, n_2)</span> 并不完全）</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>矩估计： <span class="tex-math tex-display">\mathbb{E}[X] = 1 + \frac{2\theta}{3}</span> 令 <span class="tex-math tex-display">\hat{\theta}_M = \frac{3}{2}(\bar{X} - 1)</span> 即可，显然无偏.</p>
<p><span class="tex-math">\mathrm{MLE}</span>： <span class="tex-math tex-display">\begin{align*}
    \ln f(x_1, \cdots, x_n; \theta) &amp;= n_1 \ln\frac{1}{3} + n_0 \ln\frac{1-\theta}{3} + n_2 \ln\frac{1+\theta}{3} \\
    \frac{\partial \ln f}{\partial \theta} &amp;= \frac{-n_0}{1-\theta} + \frac{n_2}{1+\theta} = 0 \\
    \hat{\theta}_{MLE} &amp;= \frac{n_2 - n_0}{n_2 + n_0}
\end{align*}</span> 用 <span class="tex-math">n = 1,\, \theta = 0.5</span> 验证知非无偏<span class="exam-errata">（勘误：<span class="tex-math">n=1</span> 且 <span class="tex-math">X=1</span> 时 <span class="tex-math">n_0=n_2=0</span>，<span class="tex-math">\hat{\theta}_{MLE}</span> 为 <span class="tex-math">0/0</span> 无定义）</span>.</p>
</dd>
</dl>
</dd>
<dt><span><strong>二、</strong></span></dt>
<dd>
<p><strong>（20分）</strong> 一个移动通讯公司随机抽取了其 <span class="tex-math">900</span> 个包月客户，计算得知他们一个月平均使用时间是 <span class="tex-math">220</span> 分钟，样本标准差是 <span class="tex-math">90</span> 分钟。假设使用时间服从正态分布。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求包月客户平均使用时间和标准差的 <span class="tex-math">95\%</span> 置信区间，并解释所得区间的含义。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>如果要求客户平均使用时间的 <span class="tex-math">95\%</span> 置信区间的长度不超过 <span class="tex-math">5</span> 分钟，应至少抽取多少个客户？该公司的抽样规模是否满足要求？</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\mu, \sigma^2</span> 均未知.</p>
<p>利用 <span class="tex-math tex-display">\frac{\sqrt{n}(\bar{X} - \mu)}{S} \to t_{n-1}</span> 估计 <span class="tex-math">\mu</span>，进而有置信区间 <span class="tex-math tex-display">\left[\bar{X} - t_{n-1}\!\left(\frac{\alpha}{2}\right)\frac{S}{\sqrt{n}},\, \bar{X} + t_{n-1}\!\left(\frac{\alpha}{2}\right)\frac{S}{\sqrt{n}}\right]</span> 代值有<span class="exam-errata">（勘误：按 <span class="tex-math">u_{0.025}=1.960</span> 计算上端应为 <span class="tex-math">225.88</span>）</span> <span class="tex-math tex-display">[214.12,\, 225.885]</span> 这里因为 <span class="tex-math">t_n \to N(0, 1)</span>，用 <span class="tex-math">u_{\frac{\alpha}{2}}</span> 代替 <span class="tex-math">t_{n-1}\!\left(\frac{\alpha}{2}\right)</span>.</p>
<p>再利用 <span class="tex-math tex-display">\frac{(n-1)S^2}{\sigma^2} \to \chi_{(n-1)}^2</span> <span class="tex-math">\sigma^2</span> 有置信区间 <span class="tex-math tex-display">\left[\frac{(n-1)S^2}{\chi_{(n-1)}^2\!\left(\frac{\alpha}{2}\right)},\, \frac{(n-1)S^2}{\chi_{(n-1)}^2\!\left(1 - \frac{\alpha}{2}\right)}\right]</span> 开方有 <span class="tex-math">\sigma</span> 的置信区间 <span class="tex-math tex-display">\left[\sqrt{\frac{(n-1)S^2}{\chi_{(n-1)}^2\!\left(\frac{\alpha}{2}\right)}},\, \sqrt{\frac{(n-1)S^2}{\chi_{(n-1)}^2\!\left(1 - \frac{\alpha}{2}\right)}}\right]</span> 代值为<span class="exam-errata">（勘误：按附表 <span class="tex-math">\chi_{899}^2</span> 分位数计算结果应为 <span class="tex-math">[86.03, 94.36]</span>）</span> <span class="tex-math tex-display">[88.15,\, 92.02]</span> 区间的含义：使用这个区间充分大次数后，落在置信区间的频率接近于置信系数.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>即需要 <span class="tex-math tex-display">2 \times u_{\frac{\alpha}{2}} \frac{S}{\sqrt{n}} \le 5</span> 这里同样因为 <span class="tex-math">t_n \to N(0, 1)</span>，用 <span class="tex-math">u_{\frac{\alpha}{2}}</span> 代替 <span class="tex-math">t_{n-1}\!\left(\frac{\alpha}{2}\right)</span> 解得 <span class="tex-math tex-display">n \ge 4979</span> 不满足要求.</p>
</dd>
</dl>
</dd>
<dt><span><strong>三、</strong></span></dt>
<dd>
<p><strong>（20分）</strong> 下表统计了某铁路局 <span class="tex-math">122</span> 个扳道员五年内由于操作失误引起的严重事故情况，其中 <span class="tex-math">r</span> 表示一扳道员某五年内引起严重事故的次数，<span class="tex-math">s</span> 表示扳道员人数。假设扳道员由于操作失误在五年内所引起的严重事故的次数服从 Poisson 分布。求</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">r</span></th>
<th style="text-align: center;"><span class="tex-math">0</span></th>
<th style="text-align: center;"><span class="tex-math">1</span></th>
<th style="text-align: center;"><span class="tex-math">2</span></th>
<th style="text-align: center;"><span class="tex-math">3</span></th>
<th style="text-align: center;"><span class="tex-math">4</span></th>
<th style="text-align: center;"><span class="tex-math">5</span></th>
<th style="text-align: center;"><span class="tex-math">\ge 6</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">s</span></td>
<td style="text-align: center;"><span class="tex-math">44</span></td>
<td style="text-align: center;"><span class="tex-math">42</span></td>
<td style="text-align: center;"><span class="tex-math">21</span></td>
<td style="text-align: center;"><span class="tex-math">9</span></td>
<td style="text-align: center;"><span class="tex-math">4</span></td>
<td style="text-align: center;"><span class="tex-math">2</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
</tr>
</tbody>
</table>
</div>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>一个扳道员在五年内未引起严重事故的概率 <span class="tex-math">p</span> 的最小方差无偏估计 <span class="tex-math">\hat{p}_1</span> 和最大似然估计 <span class="tex-math">\hat{p}_2</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">p</span> 的一个（渐近）<span class="tex-math">95\%</span> 水平的置信上界。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>下面记 Poisson 分布的参数为 <span class="tex-math">\lambda</span>.</p>
<p><span class="tex-math">\mathrm{MLE}</span>：样本联合密度为 <span class="tex-math tex-display">f(x_1, \cdots, x_n; \lambda) = \frac{e^{-n\lambda} \lambda^{x_1 + \cdots + x_n}}{x_1! \cdots x_n!}</span> 进而 <span class="tex-math tex-display">\ln f(x_1, \cdots, x_n; \lambda) \propto \left(\sum_{i=1}^n x_i\right)\ln\lambda - n\lambda</span> 则令 <span class="tex-math tex-display">\frac{\partial \ln f}{\partial \lambda} = \frac{\sum_{i=1}^n x_i}{\lambda} - n = 0</span> 解得 <span class="tex-math tex-display">\hat{\lambda}_{MLE} = \frac{\sum_{i=1}^n x_i}{n}</span> 由于 <span class="tex-math">\mathrm{MLE}</span> 的不变性有 <span class="tex-math tex-display">\hat{p}_2 = e^{\hat{-\lambda}_{MLE}} = e^{-\frac{\sum_{i=1}^n x_i}{n}} = 0.325</span></p>
<p><span class="tex-math">\mathrm{UMVUE}</span>：先找一个无偏估计，又由于 Poisson 分布是指数族，充分完全统计量是明显的，即 <span class="tex-math">T(\bm{X}) = \sum_{i=1}^n X_i</span>，对无偏估计取充分完全统计量的条件期望即得 <span class="tex-math">\mathrm{UMVUE}</span>.</p>
<p>选取 <span class="tex-math tex-display">\mathbb{I}_{\{X_1 = 0\}}</span> 作为无偏估计，因为 <span class="tex-math">\mathbb{E}\big[\mathbb{I}_{\{X_1 = 0\}}\big] = P(X_1 = 0)</span>.</p>
<p>下一步取条件期望 <span class="tex-math tex-display">\begin{align*}
    \mathbb{E}\big[\mathbb{I}_{\{X_1 = 0\}} \mid T(\bm{X}) = t\big]
    &amp;= P(X_1 = 0 \mid T(\bm{X}) = t) \\
    &amp;= \frac{P\!\left(X_1 = 0,\, \sum_{i=2}^n X_i = t\right)}{P(T(\bm{X}) = t)}
\end{align*}</span> 利用 Poisson 分布的可加性，有 <span class="tex-math tex-display">\sum_{i=2}^n X_i \sim \mathrm{P}((n-1)\lambda) \qquad \sum_{i=1}^n X_i \sim \mathrm{P}(n\lambda)</span> 则 <span class="tex-math tex-display">\mathbb{E}\big[\mathbb{I}_{\{X_1 = 0\}} \mid T(\bm{X}) = t\big] = \left(\frac{n-1}{n}\right)^t</span> 即 <span class="tex-math">\mathrm{UMVUE}</span> 为 <span class="tex-math tex-display">\hat{p}_1 = \left(\frac{n-1}{n}\right)^{\sum_{i=1}^n X_i}</span> 代值为<span class="exam-errata">（勘误：由 <span class="tex-math">n=122,\sum X_i=137</span> 计算应为 <span class="tex-math">0.324</span>）</span> <span class="tex-math tex-display">\hat{p}_1 = 0.325</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><strong>解一</strong>：利用 <span class="tex-math">\mathrm{MLE}</span> 的渐近正态性 <span class="tex-math tex-display">\sqrt{n}(\hat{\lambda}_{MLE} - \lambda) \to N\left(0, \frac{1}{I(\lambda)}\right)</span> 其中 <span class="tex-math">I(\lambda)</span> 为总体（单个样本）的 Fisher 信息量，为 <span class="tex-math tex-display">I(\lambda) = -\mathbb{E}\left[\frac{\partial^2 \ln f(x, \lambda)}{\partial \lambda^2}\right] = \frac{1}{\lambda}</span> 这里 <span class="tex-math tex-display">f(x, \lambda) = P(X = x, \lambda) = \frac{\lambda^x}{x!} e^{-\lambda}</span> 得到 <span class="tex-math tex-display">\sqrt{n}(\hat{\lambda}_{MLE} - \lambda) \to N(0, \lambda)</span> <strong>法一</strong>：因为 <span class="tex-math">e^{-\lambda}</span> 单调递减，因此只需要求出 <span class="tex-math">\lambda</span> 的置信下界即可 <span class="tex-math tex-display">\frac{\sqrt{n}(\hat{\lambda}_{MLE} - \lambda)}{\sqrt{\lambda}} \le u_\alpha</span> 处理一：直接解一元二次方程，较复杂.</p>
<p>处理二：利用 <span class="tex-math">\mathrm{MLE}</span> 做二次近似.</p>
<p>用 <span class="tex-math">\sqrt{\bar{X}}</span> 代替 <span class="tex-math">\sqrt{\lambda}</span> <span class="tex-math tex-display">\frac{\sqrt{n}(\hat{\lambda}_{MLE} - \lambda)}{\sqrt{\bar{X}}} \le u_\alpha</span> 得到 <span class="tex-math tex-display">\lambda \ge \bar{X} - \frac{\sqrt{\bar{X}} u_\alpha}{\sqrt{n}}</span> 则 <span class="tex-math">e^\lambda</span><span class="exam-errata">（勘误：此处应为 <span class="tex-math">e^{-\lambda}</span>）</span>的置信上界为 <span class="tex-math tex-display">e^{-\bar{X} + \frac{\sqrt{\bar{X}} u_\alpha}{\sqrt{n}}}</span> <strong>法二</strong>：使用 <span class="tex-math">\Delta</span> 方法，取 <span class="tex-math">g(x) = e^{-x}</span>，则 <span class="tex-math tex-display">\sqrt{n}\bigl(e^{\hat{-\lambda}_{MLE}} - e^{-\lambda}\bigr) \to N(0, e^{-2\lambda}\lambda)</span> 即 <span class="tex-math tex-display">\frac{\sqrt{n}\bigl(e^{\hat{-\lambda}_{MLE}} - e^{-\lambda}\bigr)}{\sqrt{\lambda e^{-2\lambda}}} \to N(0, 1)</span> 仍类似处理二，利用 <span class="tex-math">\mathrm{MLE}</span> 做二次近似<span class="exam-errata">（勘误：下式右侧应为 <span class="tex-math">-u_\alpha</span>，且指数上应为 <span class="tex-math">-\hat{\lambda}_{MLE}</span>）</span> <span class="tex-math tex-display">\frac{\sqrt{n}\bigl(e^{\hat{-\lambda}_{MLE}} - e^{-\lambda}\bigr)}{\sqrt{\bar{X} e^{-2\bar{X}}}} \ge u_\alpha</span> 解得置信上界为<span class="exam-errata">（勘误：下式应为 <span class="tex-math">+</span> 号而非 <span class="tex-math">-</span> 号）</span> <span class="tex-math tex-display">e^{-\bar{X}} - \frac{\sqrt{\bar{X} e^{-2\bar{X}}}\, u_\alpha}{\sqrt{n}}</span></p>
<p><strong>解二</strong>：利用 CLT <span class="tex-math tex-display">\sqrt{n}(\bar{X} - \lambda) \to N(0, \lambda)</span> 余下解法同解一.</p>
<p><strong>解三</strong>：把 <span class="tex-math">p</span> 看作成功概率，则问题变为求两点分布的参数 <span class="tex-math">p</span> 的置信上界 <span class="tex-math tex-display">Y_i = \mathbb{I}_{\{X_1 = 0\}} \sim \mathrm{B}(1, p)</span> <span class="exam-errata">（勘误：上式指示变量下标应为 <span class="tex-math">X_i = 0</span>）</span> 则有 <span class="tex-math tex-display">\frac{\sqrt{n}(\bar{Y} - p)}{\sqrt{\bar{Y}(1 - \bar{Y})}} \xrightarrow{D} N(0, 1)</span> 直接可以得到 <span class="tex-math">p</span> 的置信上界.</p>
</dd>
</dl>
</dd>
<dt><span><strong>四、</strong></span></dt>
<dd>
<p><strong>（15分）</strong> 设 <span class="tex-math">X_1, \dots, X_n</span> 为来自正态总体 <span class="tex-math">N(1, \sigma^2)</span> 一组简单样本，<span class="tex-math">\sigma^2 &gt; 0</span> 为参数。试</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\sigma^2</span> 的最小方差无偏估计 <span class="tex-math">\hat{\sigma}^2</span>，其是否达到 Cramer-Rao 下界？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给出一个比最小方差无偏估计 <span class="tex-math">\hat{\sigma}^2</span> 在均方误差准则下更优的估计。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">N(1, \sigma^2)</span> 是指数族，样本联合密度为 <span class="tex-math tex-display">f(x_1, \cdots, x_n; \sigma^2) = \left(\frac{1}{\sqrt{2\pi\sigma^2}}\right)^n \cdot e^{-\frac{\sum_{i=1}^n (x_i - 1)^2}{2\sigma^2}}</span> 显然自然参数空间有内点，进而 <span class="tex-math tex-display">T(\bm{X}) = \sum_{i=1}^n (X_i - 1)^2</span> 为 <span class="tex-math">\sigma^2</span> 的充分完全统计量.</p>
<p>注意当 <span class="tex-math">\mu = 1</span> 已知的时候，<span class="tex-math">\sigma^2</span> 有无偏估计 <span class="tex-math tex-display">\frac{\sum_{i=1}^n (X_i - \mu)^2}{n} = \frac{\sum_{i=1}^n (X_i - 1)^2}{n}</span> 它正是充分完全统计量的函数，因此 <span class="tex-math">\mathrm{UMVUE}</span> 就是 <span class="tex-math tex-display">\hat{\sigma}^2 = \frac{\sum_{i=1}^n (X_i - 1)^2}{n}</span> 对 <span class="tex-math">\mathrm{C\text{-}R}</span> 下界，注意 <span class="tex-math">N(1, \sigma^2)</span> 是单参数指数族，且 <span class="tex-math">\mathrm{UMVUE}</span> 为充分完全统计量的线性函数，那么 <span class="tex-math">\mathrm{UMVUE}</span> 可以达到 <span class="tex-math">\mathrm{C\text{-}R}</span> 下界.</p>
<p>下面进行数值验证：<span class="tex-math">n</span> 个样本的 Fisher 信息量为 <span class="tex-math tex-display">\begin{align*}
    I(\sigma^2) &amp;= -\mathbb{E}\left[\frac{\partial^2}{\partial (\sigma^2)^2} \ln f(x_1, \cdots, x_n; \sigma^2)\right] \\
                &amp;= \frac{n}{2\sigma^4}
\end{align*}</span> 因此 <span class="tex-math">\mathrm{C\text{-}R}</span> 下界为 <span class="tex-math tex-display">\frac{1}{I(\sigma^2)} = \frac{2\sigma^4}{n}</span> 另外一方面 <span class="tex-math tex-display">\operatorname{Var}(\hat{\sigma}^2) = \operatorname{Var}\!\left(\frac{T(\bm{X})}{n}\right) = \frac{1}{n^2}\operatorname{Var}(T(\bm{X}))</span> 注意 <span class="tex-math tex-display">\frac{\sum_{i=1}^n (X_i - \mu)^2}{\sigma^2} \sim \chi^2(n)</span> 即 <span class="tex-math tex-display">\operatorname{Var}\!\left(\frac{T(\bm{X})}{\sigma^2}\right) = 2n</span> 也就是 <span class="tex-math tex-display">\operatorname{Var}(\hat{\sigma}^2) = \frac{2\sigma^4}{n}</span> 达到 <span class="tex-math">\mathrm{C\text{-}R}</span> 下界.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>这时我们不要求无偏性.</p>
<p>对估计 <span class="tex-math">\hat{\theta}</span>，均方误差 <span class="tex-math tex-display">\begin{align*}
    \operatorname{MSE}(\hat{\theta})
    &amp;= \mathbb{E}\big[(\hat{\theta} - \mathbb{E}[\hat{\theta}])^2\big] + (\mathbb{E}[\hat{\theta}] - \theta)^2 \\
    &amp;= \operatorname{Var}(\hat{\theta}) + (\mathbb{E}[\hat{\theta}] - \theta)^2
\end{align*}</span> 考虑 <span class="tex-math tex-display">\tilde{\sigma}^2 = c\hat{\sigma}^2</span> 则<span class="exam-errata">（勘误：下式 <span class="tex-math">\operatorname{Var}(c\hat{\sigma}^2)</span> 应为 <span class="tex-math">c^2 \cdot \frac{2\sigma^4}{n}</span>）</span> <span class="tex-math tex-display">\begin{align*}
    \operatorname{MSE}(\widetilde{\sigma^2})
    &amp;= \operatorname{Var}(c\hat{\sigma}^2) + (c\sigma^2 - \sigma^2)^2 \\
    &amp;= c^2 \cdot \frac{2\sigma^2}{4} + (c\sigma^2 - \sigma^2)^2
\end{align*}</span> 对 <span class="tex-math">c</span> 求导数并令其为 <span class="tex-math">0</span> <span class="tex-math tex-display">\frac{4c\sigma^4}{n} + 2(c - 1)\sigma^4 = 0</span> 得到 <span class="tex-math tex-display">c = \frac{n}{n + 2}</span> 即 <span class="tex-math tex-display">\tilde{\sigma}^2 = \frac{1}{n + 2}\sum_{i=1}^n (X_i - 1)^2</span> 且满足 <span class="tex-math">\operatorname{MSE}(\tilde{\sigma}^2) &lt; \operatorname{MSE}(\hat{\sigma}^2)</span>.</p>
</dd>
</dl>
</dd>
<dt><span><strong>五、</strong></span></dt>
<dd>
<p><strong>（25分）</strong> 设 <span class="tex-math">X_1, \dots, X_n</span> 为来自如下指数总体的简单样本，总体密度函数为 <span class="tex-math tex-display">f(x \mid a) = e^{-(x - a)} I(x \ge a), \quad -\infty &lt; a &lt; 1</span> 其中 <span class="tex-math">a</span> 为未知参数。试</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">a</span> 的最大似然估计，并讨论其相合性和极限分布。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明 <span class="tex-math">T = X_{(1)}</span> 为 <span class="tex-math">a</span> 的充分统计量但不是完全统计量。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">a</span> 的最小方差无偏估计。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>样本联合密度为 <span class="tex-math tex-display">f(x_1, \cdots, x_n; a) = e^{-\sum_{i=1}^n x_i} \cdot e^{na} \cdot \mathbb{I}_{\{x_{(1)} \ge a\}}</span> 由单调性 <span class="tex-math tex-display">\hat{a}_{MLE} = X_{(1)}</span> <span class="tex-math">X_{(1)}</span> 有密度 <span class="tex-math tex-display">f(x) = n e^{-n(x - a)}, \quad x \ge a</span> 有分布函数 <span class="tex-math tex-display">F(x) = 1 - e^{-n(x - a)}</span> 进一步 <span class="tex-math tex-display">P(|\hat{a}_{MLE} - a| \geqslant \varepsilon) = P(X_{(1)} \geqslant a + \varepsilon) = e^{-n\varepsilon} \to 0</span> 这就说明了弱收敛.</p>
<p><strong>RK</strong>：进一步的 <span class="tex-math tex-display">\sum_{i=1}^{\infty} P(|\hat{a}_{MLE} - a| \geqslant \varepsilon) &lt; \infty</span> 由 B-C 引理可知强收敛.</p>
<p>极限分布： <span class="tex-math tex-display">X_i - a \sim \operatorname{Exp}(1) \triangleq Y_i</span> 而 <span class="tex-math tex-display">Y_{(1)} \sim \operatorname{Exp}(n)</span> 则 <span class="tex-math tex-display">n(X_{(1)} - a) \sim \operatorname{Exp}(1)</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由因子分解定理知 <span class="tex-math">T(\bm{X}) = X_{(1)}</span> 充分.</p>
<p>下面证明它不是完全的，即存在 <span class="tex-math">\phi(T)</span> 使得 <span class="tex-math">\mathbb{E}[\phi(T)] = 0</span> 但是 <span class="tex-math">\phi(T)</span> 不恒为 <span class="tex-math">0</span>.</p>
<p>条件 <span class="tex-math tex-display">\begin{align*}
    \mathbb{E}[\phi(T)] &amp;= \int_a^{+\infty} \phi(t) \cdot n e^{-n(t - a)}\,\mathrm{d}t \\
                        &amp;= \int_a^1 \phi(t) \cdot n e^{-n(t - a)}\,\mathrm{d}t + \int_1^{+\infty} \phi(t) \cdot n e^{-n(t - a)}\,\mathrm{d}t \\
                        &amp;= 0
\end{align*}</span> 求导有 <span class="tex-math tex-display">\phi(t) = 0 \qquad \forall t &lt; 1</span> 下面构造 <span class="tex-math">t \ge 1</span> 的部分，把积分分段成有限和无限的两段，这两段都不能为 <span class="tex-math">0</span>，且两段的积分之和为 <span class="tex-math">0</span>，去掉常数部分，只需要满足 <span class="tex-math tex-display">\int_1^c \phi(t) \cdot e^{-nt}\,\mathrm{d}t = -\int_c^{+\infty} \phi(t) \cdot e^{-nt}\,\mathrm{d}t</span> 不妨就设 <span class="tex-math">c = 2</span> 且 <span class="tex-math">\phi(t) = 1,\, t \ge 2</span>，则 <span class="tex-math tex-display">\int_2^{+\infty} \phi(t) \cdot e^{-nt}\,\mathrm{d}t = \frac{e^{-2n}}{n}</span> 另一方面 <span class="tex-math tex-display">\int_1^2 e^{-nt}\,\mathrm{d}t = \frac{-e^{-2n} + e^{-n}}{n}</span> 那么只需要令 <span class="tex-math tex-display">\phi(t) = \begin{cases}
      0, &amp; a \le t &lt; 1, \\[4pt]
      1 - e^{nt} \cdot \dfrac{e^{-n}}{n}, &amp; 1 \le t \le 2, \\[6pt]
      1, &amp; t &gt; 2
    \end{cases}</span> 就构造出了这个反例，进而说明 <span class="tex-math">T(\bm{X}) = X_{(1)}</span> 为 <span class="tex-math">a</span> 的充分统计量但不是完全统计量.</p>
<p><strong>RK</strong>：构造的 <span class="tex-math">\phi(T)</span> 不应该与未知参数有关.</p>
<p>另外地，对于包含无穷长区间的分布都可以类似地使用这个办法，将有限部分和无限部分分成两段再构造反例（这么做是为了让任何无限长的区间内 <span class="tex-math">\phi(t)</span> 不为 <span class="tex-math">0</span>，否则 <span class="tex-math">\phi(t)</span> 仍然有可能以概率 <span class="tex-math">1</span> 地为 <span class="tex-math">0</span>，如平均地从 <span class="tex-math">\mathbb{R}</span> 中取得区间 <span class="tex-math">(0, 1)</span> 中的实数的概率为 <span class="tex-math">0</span>）.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>对于充分但不完全的统计量，用零无偏法，注意参数取值范围 <span class="tex-math">a &lt; 1</span>.</p>
<p>设 <span class="tex-math">\mathbb{E}[\delta(T)] = 0</span>，且 <span class="tex-math">h(T)</span> 为所求的 <span class="tex-math">\mathrm{UMVUE}</span>，则有 <span class="tex-math tex-display">\mathbb{E}[\delta(T)] = \int_a^{+\infty} \delta(t) \cdot n e^{-n(t - a)}\,\mathrm{d}t = 0</span> 也就是 <span class="tex-math tex-display">\int_a^{+\infty} \delta(t) \cdot e^{-nt}\,\mathrm{d}t = 0</span> 即 <span class="tex-math tex-display">\int_a^1 \delta(t) \cdot e^{-nt}\,\mathrm{d}t + \int_1^{+\infty} \delta(t) \cdot e^{-nt}\,\mathrm{d}t = 0</span> 求导有 <span class="tex-math tex-display">\delta(t) = 0 \qquad \forall t \le 1</span> 另一方面 <span class="tex-math">\mathbb{E}[\delta(T) h(T)] = 0</span>，即 <span class="tex-math tex-display">\int_a^1 \delta(t) h(t) f(t)\,\mathrm{d}t + \int_1^{+\infty} \delta(t) h(t) f(t)\,\mathrm{d}t = 0</span> 也就是 <span class="tex-math tex-display">\int_1^{+\infty} \delta(t) h(t) f(t)\,\mathrm{d}t = 0</span> 为了满足这个要求，待定 <span class="tex-math">h(T) = c,\, T &gt; 1</span>.</p>
<p>又需要无偏性，即 <span class="tex-math tex-display">\mathbb{E}[h(T)] = a</span> 待定 <span class="tex-math tex-display">h(t) = \begin{cases}
      bt + d, &amp; a \le t \le 1, \\
      c, &amp; t &gt; 1
    \end{cases}</span> 对积分逐项计算得到<span class="exam-errata">（勘误：由无偏性计算应得 <span class="tex-math">c = 1</span> 而非 <span class="tex-math">-1</span>）</span> <span class="tex-math tex-display">b = 1 \qquad d = -\frac{1}{n} \qquad c = -1</span> 最后<span class="exam-errata">（勘误：<span class="tex-math">t &gt; 1</span> 时应为 <span class="tex-math">1</span> 而非 <span class="tex-math">-1</span>）</span> <span class="tex-math tex-display">h(t) = \begin{cases}
      t - \dfrac{1}{n}, &amp; a \le t \le 1, \\[6pt]
      -1, &amp; t &gt; 1.
    \end{cases}</span></p>
</dd>
</dl>
</dd>
</dl>
<p><strong>附表：上分位数</strong> <span class="tex-math tex-display">u_{0.025} = 1.960, \quad u_{0.05} = 1.645, \quad \chi_{899}^2(0.025) = 984, \quad \chi_{899}^2(0.975) = 817.8.</span></p>
</div>
