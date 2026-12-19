---
title: "2023 年春季学期数理统计期末试卷（残卷）及参考解答"
---

# 2023 年春季学期数理统计期末试卷（残卷）及参考解答

<div class="exam-links">

[试题](/math/mathematical-statistics-stat/2023-spring-final) / [答案](/math/mathematical-statistics-stat/2023-spring-final-answers) / **试题+答案** · [下载 PDF（118 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-statistics-stat/pdf/2023-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-statistics-stat/latex/2023-spring-final/2023-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>一个移动通讯公司随机抽取了其 900 个包月客户，计算得知他们一个月平均使用时间是 220 分钟，样本标准差是 90 分钟. 假设使用时间服从正态分布 <span class="tex-math">N(\mu, \sigma^2)</span>.</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求包月客户平均使用时间和标准差的 95% 置信区间。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>如果要求客户平均使用时间的 95% 置信区间的长度不超过 5 分钟，应至少抽取多少个客户？该公司的抽样规模是否满足要求？</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>假设总体标准差为 90 分钟，取 <span class="tex-math">\mu</span> 的先验分布为无信息先验，求 <span class="tex-math">\mu</span> 的后验分布并据此给出 <span class="tex-math">\mu</span> 的可信系数为 95% 的可信区间。</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>解释 (1) 和 (3) 中关于平均使用时间所得区间的含义与区别。</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）<span class="tex-math">\mu, \sigma^2</span> 均未知</p>
<p>利用 <span class="tex-math tex-display">\frac{\sqrt{n}(\overline{X} - \mu)}{S} \to t_{n-1}</span> <span class="exam-errata">（勘误：此处 <span class="tex-math">\to</span> 应为 <span class="tex-math">\sim</span>）</span></p>
<p>估计 <span class="tex-math">\mu</span>，进而有置信区间 <span class="tex-math tex-display">\left[\overline{X} - t_{n-1}\!\left(\frac{\alpha}{2}\right)\frac{S}{\sqrt{n}},\ \overline{X} + t_{n-1}\!\left(\frac{\alpha}{2}\right)\frac{S}{\sqrt{n}}\right]</span> 代值有 <span class="tex-math tex-display">[214.12,\ 225.885]</span> <span class="exam-errata">（勘误：按 <span class="tex-math">u_{0.025} = 1.960</span> 计算应为 <span class="tex-math">[214.12, 225.88]</span>）</span></p>
<p>这里因为 <span class="tex-math">t_n \to N(0, 1)</span>，用 <span class="tex-math">u_{\frac{\alpha}{2}}</span> 代替 <span class="tex-math">t_{n-1}\!\left(\frac{\alpha}{2}\right)</span></p>
<p>再利用 <span class="tex-math tex-display">\frac{(n - 1)S^2}{\sigma^2} \to \chi^2_{(n-1)}</span> <span class="exam-errata">（勘误：此处 <span class="tex-math">\to</span> 应为 <span class="tex-math">\sim</span>）</span></p>
<p><span class="tex-math">\sigma^2</span> 有置信区间 <span class="tex-math tex-display">\left[\frac{(n - 1)S^2}{\chi^2_{(n-1)}\!\left(\frac{\alpha}{2}\right)},\ \frac{(n - 1)S^2}{\chi^2_{(n-1)}\!\left(1 - \frac{\alpha}{2}\right)}\right]</span> 开方有 <span class="tex-math">\sigma</span> 的置信区间 <span class="tex-math tex-display">\left[\sqrt{\frac{(n - 1)S^2}{\chi^2_{(n-1)}\!\left(\frac{\alpha}{2}\right)}},\ \sqrt{\frac{(n - 1)S^2}{\chi^2_{(n-1)}\!\left(1 - \frac{\alpha}{2}\right)}}\right]</span> 代值为 <span class="tex-math tex-display">[88.15,\ 92.02]</span> <span class="exam-errata">（勘误：按附表 <span class="tex-math">\chi^2_{899}(0.025) = 984</span>、<span class="tex-math">\chi^2_{899}(0.975) = 817.8</span> 计算应为 <span class="tex-math">[86.03, 94.36]</span>）</span></p>
<p>（2）即需要 <span class="tex-math tex-display">2 \times u_{\frac{\alpha}{2}} \frac{S}{\sqrt{n}} \le 5</span> 这里同样因为 <span class="tex-math">t_n \to N(0, 1)</span>，用 <span class="tex-math">u_{\frac{\alpha}{2}}</span> 代替 <span class="tex-math">t_{n-1}\!\left(\frac{\alpha}{2}\right)</span> 解得 <span class="tex-math tex-display">n \ge 4979</span> 不满足要求</p>
<p>（3）位置参数的无信息先验为 <span class="tex-math tex-display">\pi(\mu) = 1</span> 样本联合密度为 <span class="tex-math tex-display">\begin{align*}
  f(x_1, \cdots, x_n; \mu) &amp;= (2\pi\sigma^2)^{-\frac{n}{2}} \exp\left\{-\frac{1}{2\sigma^2}\sum_{i=1}^{n}(x_i - \mu)^2\right\} \\
  &amp;= (2\pi\sigma^2)^{-\frac{n}{2}} \exp\left\{-\frac{1}{2\sigma^2}\sum_{i=1}^{n}(x_i - \overline{X})^2 + n(\overline{X} - \mu)^2\right\}
\end{align*}</span> <span class="exam-errata">（勘误：大括号内漏括号，应为 <span class="tex-math">-\frac{1}{2\sigma^2}\bigl[\sum_{i=1}^{n}(x_i - \overline{X})^2 + n(\overline{X} - \mu)^2\bigr]</span>）</span></p>
<p>则 <span class="tex-math tex-display">\pi(\mu \mid \vec{X}) \propto \exp\left\{-\frac{n}{2\sigma^2}(\overline{X} - \mu)^2\right\}</span> 也就是 <span class="tex-math tex-display">\mu \mid \vec{X} \sim N\!\left(\overline{X}, \frac{\sigma^2}{n}\right)</span> 则可信区间为 <span class="tex-math tex-display">\left[\overline{X} - \frac{\sigma}{\sqrt{n}}u_{\alpha/2},\ \overline{X} + \frac{\sigma}{\sqrt{n}}u_{\alpha/2}\right]</span> 代入数值为 <span class="tex-math tex-display">[214.12,\ 225.88]</span></p>
<p>（4）置信区间：经过多次重复实验，<span class="tex-math">\mu</span> 落在置信区间的频率趋于 95%，参数是一个真实的固定值</p>
<p>可信区间：相当于把 <span class="tex-math">\mu</span> 视为随机变量，一次试验后 <span class="tex-math">\mu</span> 落在可信区间的概率为 95%</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">X_1, \dots, X_n\ \mathrm{i.i.d.} \sim N(\theta, 1)</span>，<span class="tex-math">Y_1, \dots, Y_n\ \mathrm{i.i.d.} \sim N(2\theta, 1)</span>，<span class="tex-math">\theta</span> 为未知参数. 又设合样本 <span class="tex-math">X_1, \dots, X_n, Y_1, \dots, Y_n</span> 独立. 试</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求 <span class="tex-math">\theta</span> 的 UMVUE.</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>如果要求 <span class="tex-math">\theta</span> 的置信系数为 <span class="tex-math">1 - \alpha</span> 的置信区间宽不超过指定的 <span class="tex-math">d</span>，则样本量 <span class="tex-math">n</span> 应该至少多大？</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）样本联合密度为 <span class="tex-math tex-display">\begin{align*}
  f(X_1, \cdots, X_n, Y_1, \cdots, Y_n; \theta) &amp;= \left(\frac{1}{\sqrt{2\pi}}\right)^{-2n} \cdot e^{\frac{-\sum_{i=1}^{n}(X_i - \theta)^2 - \sum_{i=1}^{n}(Y_i - 2\theta)^2}{2}} \\
  &amp;= \left(\frac{1}{2\pi}\right)^n \cdot e^{-\frac{5n\theta^2}{2}} \cdot e^{\theta \cdot \left(\sum_{i=1}^{n}(X_i + 2Y_i)\right)} \cdot e^{-\frac{1}{2}\sum_{i=1}^{n}(X_i^2 + Y_i^2)}
\end{align*}</span> <span class="exam-errata">（勘误：第一行首因子指数符号有误，应为 <span class="tex-math">\left(\frac{1}{\sqrt{2\pi}}\right)^{2n}</span>）</span></p>
<p>显然自然参数空间有内点，则 <span class="tex-math">T(\bm{X}) = \sum_{i=1}^{n}(X_i + 2Y_i)</span> 为充分完全统计量</p>
<p>注意独立性，有 <span class="tex-math tex-display">T(\bm{X}) \sim N(5n\theta, 5n)</span> 则有无偏估计 <span class="tex-math tex-display">\frac{T(\bm{X})}{5n} = \frac{\overline{X} + 2\overline{Y}}{5}</span> 它也是充分完全统计量的函数，则其为 UMVUE</p>
<p>（2）取 <span class="tex-math tex-display">\frac{\frac{\overline{X} + 2\overline{Y}}{5} - \theta}{\frac{1}{\sqrt{5n}}} \sim N(0, 1)</span> 作为枢轴变量</p>
<p>则区间长度 <span class="tex-math tex-display">\frac{2u_{\alpha/2}}{\sqrt{5n}} \le d</span> 得到 <span class="tex-math tex-display">n \ge \left\lceil\frac{4u_{\alpha/2}^2}{5d^2}\right\rceil</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>随机地从一批铁钉中抽取 16 枚，测得它们的平均长度（单位：cm）<span class="tex-math">\bar{x} = 3.035</span>. 已知铁钉长度 <span class="tex-math">X</span> 服从正态分布 <span class="tex-math">N(\mu, 0.1^2)</span>. 考虑假设检验问题 <span class="tex-math tex-display">H_0 : \mu \le 3 \longleftrightarrow H_1 : \mu &gt; 3 \tag{$\star$}</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>在 <span class="tex-math">\alpha = 0.05</span> 水平下对检验问题 (<span class="tex-math">\star</span>) 进行检验，并给出检验的 <span class="tex-math">p</span> 值。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>如果行动 <span class="tex-math">a = 0</span> 和 <span class="tex-math">a = 1</span> 分别表示接受 <span class="tex-math">H_0</span> 和拒绝 <span class="tex-math">H_0</span>，<span class="tex-math">\mu</span> 的先验分布为 <span class="tex-math">N(3, 0.1^2)</span>，损失函数取为 <span class="tex-math tex-display">L(a, \mu) = \begin{cases}
      11, &amp; a = 1,\ \mu \le 3, \\
      1, &amp; a = 0,\ \mu &gt; 3, \\
      0, &amp; \text{其他}.
    \end{cases}</span> 基于后验风险最小原则给出检验问题 (<span class="tex-math">\star</span>) 的最优决策行动，并与 (1) 中检验结论进行对比。</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）给出检验统计量 <span class="tex-math tex-display">U(\bm{X}) = \frac{\overline{X} - \mu_0}{\sigma/\sqrt{n}} \stackrel{H_0}{\sim} N(0, 1)</span> 由检验问题的形式知拒绝域为 <span class="tex-math tex-display">D = \{\bm{X} : U(\bm{X}) &gt; u_\alpha\}</span> 现有 <span class="tex-math">\bar{x} = 3.035,\ \mu_0 = 3,\ \sigma = 0.1,\ n = 16</span>，查表得 <span class="tex-math">u_{0.05} = 1.645</span>，因此 <span class="tex-math tex-display">u(\bm{x}) = \frac{3.035 - 3}{0.1/\sqrt{16}} = 1.4 &lt; 1.645</span> 因此不能拒绝原假设.</p>
<p>检验的 <span class="tex-math">p</span> 值为 <span class="tex-math tex-display">p = P(U(\bm{X}) &gt; u(\bm{x})) = 1 - \Phi(1.4) = 0.0808</span></p>
<p>（2）在先验分布 <span class="tex-math">\mu \sim N(\mu_0, \tau^2)</span> 下，正确计算出 <span class="tex-math">\mu</span> 的后验分布 <span class="tex-math tex-display">\mu \mid \bm{x} \sim N\!\left(\frac{n\tau^2\bar{x} + \sigma^2\mu_0}{n\tau^2 + \sigma^2},\ \frac{\tau^2\sigma^2}{n\tau^2 + \sigma^2}\right) \stackrel{\text{代入数据}}{=} N\!\left(\frac{1289}{425},\ \frac{1}{1700}\right).</span> 后验风险 <span class="tex-math tex-display">R(a_0, \mu) = \mathbb{P}(\mu &gt; 3 \mid \bm{x}) = 0.9131 \qquad R(a_1, \mu) = 11\,\mathbb{P}(\mu \le 3 \mid \bm{x}) = 0.9559</span> 结论：按后验风险最小原则，应采取行动 <span class="tex-math">a_0</span>，即接受原假设 <span class="tex-math">H_0</span>。</p>
<p>这与 (1) 中检验结果一致，这是因为我们对拒绝 <span class="tex-math">H_0</span> 赋予了较大的惩罚。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设总体 <span class="tex-math">X</span> 的密度函数为 <span class="tex-math tex-display">f(x; \theta) = \begin{cases}
    \theta, &amp; 0 &lt; x &lt; 1, \\
    1 - \theta, &amp; 1 \le x &lt; 2, \\
    0, &amp; \text{其他},
  \end{cases}</span> 其中 <span class="tex-math">0 &lt; \theta &lt; 1</span> 为未知参数. 现从此总体中抽出一样本量为 <span class="tex-math">n</span> 的样本 <span class="tex-math">X_1, \dots, X_n</span>.</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>试求参数 <span class="tex-math">\theta</span> 的充分统计量，并说明它是否为完全统计量？</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>求假设检验问题 <span class="tex-math">H_0 : \theta = \theta_0 \leftrightarrow H_1 : \theta \ne \theta_0</span> 的水平 <span class="tex-math">\alpha</span> 似然比检验，其中 <span class="tex-math">0 &lt; \theta_0, \alpha &lt; 1</span> 已知。</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>上述假设是否存在 UMPT？为什么？</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）样本联合密度 <span class="tex-math tex-display">f(x_1, \cdots, x_n; \theta) = \theta^{n_1} \cdot (1 - \theta)^{n_2} \mathbb{I}_{\{0 &lt; X_{(1)} &lt; X_{(n)} &lt; 2\}}</span> 其中 <span class="tex-math tex-display">n_1 = \sum_{i=1}^{n} \mathbb{I}_{\{0 &lt; X_i &lt; 1\}} \qquad n_2 = n - n_1</span> 则 <span class="tex-math tex-display">n_1 \sim \mathrm{B}(n, \theta)</span> 将联合密度改写成指数族形式 <span class="tex-math tex-display">\begin{align*}
  f(x_1, \cdots, x_n; \theta) &amp;= e^{n_1\ln\theta + n_2\ln(1 - \theta)} \mathbb{I}_{\{0 &lt; X_{(1)} &lt; X_{(n)} &lt; 2\}} \\
  &amp;= (1 - \theta)^n \cdot e^{n_1\ln\frac{\theta}{1 - \theta}} \cdot h(\bm{X})
\end{align*}</span> 由因子分解定理和自然参数空间有内点，<span class="tex-math">T(\bm{X}) = n_1</span> 为充分完全统计量</p>
<p>（2）对全空间 <span class="tex-math">0 &lt; \theta &lt; 1</span>，易得 <span class="tex-math tex-display">\hat{\theta}_{\mathrm{MLE}} = \frac{n_1}{n}</span> 则 <span class="tex-math tex-display">\sup_{0 &lt; \theta &lt; 1} f(x_1, \cdots, x_n; \theta) = \left(\frac{n_1}{n}\right)^{n_1} \left(1 - \frac{n_1}{n}\right)^{n - n_1} \mathbb{I}_{\{0 &lt; X_{(1)} &lt; X_{(n)} &lt; 2\}}</span> 另一方面 <span class="tex-math tex-display">\sup_{\theta = \theta_0} f(x_1, \cdots, x_n; \theta) = f(x_1, \cdots, x_n; \theta_0)</span> 则似然比为 <span class="tex-math tex-display">\lambda(\bm{X}) = \frac{\sup\limits_{0 &lt; \theta &lt; 1} f(x_1, \cdots, x_n; \theta)}{\sup\limits_{\theta = \theta_0} f(x_1, \cdots, x_n; \theta)} = \left(\frac{n_1}{\theta_0 n}\right)^{n_1} \left(\frac{n - n_1}{(1 - \theta_0)n}\right)^{n - n_1}</span> 则 <span class="tex-math tex-display">2\log\lambda(\bm{X}) \xrightarrow{H_0} \chi^2(1)</span> <span class="exam-note">（注：此处给出的是大样本渐近似然比检验（Wilks 定理））</span></p>
<p>拒绝域为 <span class="tex-math tex-display">\left\{(X_1, \cdots, X_n) : 2\log\lambda(\bm{X}) &gt; \chi_1^2(\alpha)\right\}</span></p>
<p>（3）设 <span class="tex-math">\varphi_1</span> 为假设检验问题 <span class="tex-math tex-display">H_0 : \theta = \theta_0 \leftrightarrow H_1' : \theta = \theta_1</span> 的 UMPT，这里 <span class="tex-math">\theta_1 &gt; \theta_0</span></p>
<p>则由 N-P 引理 <span class="tex-math tex-display">\varphi_1(\bm{x}) = \begin{cases}
    1, &amp; f(x, \theta_1)/f(x, \theta_0) &gt; c_1 \\
    r_1, &amp; f(x, \theta_1)/f(x, \theta_0) = c_1 \\
    0, &amp; f(x, \theta_1)/f(x, \theta_0) &lt; c_1
  \end{cases}</span> 同理对假设检验问题 <span class="tex-math tex-display">H_0 : \theta = \theta_0 \leftrightarrow H_1'' : \theta = \theta_2</span> 这里 <span class="tex-math">\theta_2 &lt; \theta_0</span></p>
<p>有 UMPT <span class="tex-math tex-display">\varphi_2(\bm{x}) = \begin{cases}
    1, &amp; f(x, \theta_2)/f(x, \theta_0) &gt; c_2 \\
    r_2, &amp; f(x, \theta_2)/f(x, \theta_0) = c_2 \\
    0, &amp; f(x, \theta_2)/f(x, \theta_0) &lt; c_2
  \end{cases}</span> 另一方面 <span class="tex-math tex-display">\begin{align*}
  f(\vec{x}, \theta_1)/f(\vec{x}, \theta_0) &amp;= \left(\frac{\theta_1}{\theta_0}\right)^{n_1} \left(\frac{1 - \theta_1}{1 - \theta_0}\right)^{n - n_1} \\
  &amp;= \left(\frac{1 - \theta_1}{1 - \theta_0}\right)^n \left(\frac{\theta_1(1 - \theta_0)}{\theta_0(1 - \theta_1)}\right)^{n_1}
\end{align*}</span> 关于 <span class="tex-math">n_1</span> 单调递增</p>
<p>则 <span class="tex-math">\varphi_1(\bm{x})</span> 可以改写为 <span class="tex-math tex-display">\varphi_1(\bm{x}) = \begin{cases}
    1, &amp; n_1 &gt; c_1 \\
    r_1, &amp; n_1 = c_1 \\
    0, &amp; n_1 &lt; c_1
  \end{cases}</span> 同理 <span class="tex-math tex-display">f(\vec{x}, \theta_2)/f(\vec{x}, \theta_0) = \left(\frac{1 - \theta_2}{1 - \theta_0}\right)^n \cdot \left(\frac{\theta_2 - \theta_2\theta_0}{\theta_0 - \theta_0\theta_2}\right)^{n_1}</span> 关于 <span class="tex-math">n_1</span> 单调递减</p>
<p>则 <span class="tex-math">\varphi_2(\bm{x})</span> 可以改写为 <span class="tex-math tex-display">\varphi_2(\bm{x}) = \begin{cases}
    1, &amp; n_1 &lt; c_2 \\
    r_2, &amp; n_1 = c_2 \\
    0, &amp; n_1 &gt; c_2
  \end{cases}</span> 如果假设检验问题 <span class="tex-math tex-display">H_0 : \theta = \theta_0 \leftrightarrow H_1 : \theta \ne \theta_0</span> 的 UMPT 存在，记为 <span class="tex-math">\varphi_0(\bm{x})</span></p>
<p>则由 N-P 引理的唯一性 <span class="tex-math tex-display">\begin{align*}
  \theta_1 &gt; \theta_0 \text{ 时} \quad &amp;\varphi_1 = \varphi_0 \quad a.e. \\
  \theta_2 &lt; \theta_0 \text{ 时} \quad &amp;\varphi_2 = \varphi_0 \quad a.e.
\end{align*}</span> 但这与 <span class="tex-math">\varphi_1, \varphi_2</span> 的形式矛盾，也就不存在假设检验问题 <span class="tex-math">H_0 : \theta = \theta_0 \leftrightarrow H_1 : \theta \ne \theta_0</span> 的 UMPT</p>
</dd>
</dl>
<p>附表：<span class="tex-math">u_{0.025} = 1.960,\ u_{0.05} = 1.645,\ \chi^2_{899}(0.025) = 984,\ \chi^2_{899}(0.975) = 817.8</span>.</p>
</div>
