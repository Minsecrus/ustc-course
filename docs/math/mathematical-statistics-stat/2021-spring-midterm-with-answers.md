---
title: "2021 年春季学期数理统计期中试卷及参考解答"
---

# 2021 年春季学期数理统计期中试卷及参考解答

<div class="exam-links">

[试题](/math/mathematical-statistics-stat/2021-spring-midterm) / [答案](/math/mathematical-statistics-stat/2021-spring-midterm-answers) / **试题+答案** · [下载 PDF（123 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-statistics-stat/pdf/2021-spring-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-statistics-stat/latex/2021-spring-midterm/2021-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span><strong>一、</strong></span></dt>
<dd>
<p><strong>（20分）</strong> 假设 <span class="tex-math">X_1, X_2, \cdots, X_n</span> 为来自 <span class="tex-math">\mathrm{Poisson}</span> 总体 <span class="tex-math">P(\lambda)</span> 的一组简单样本，试</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>将抽样分布表示为指数族的自然形式，并给出自然参数空间；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明统计量 <span class="tex-math">T = \sum_{i=1}^{n} X_i</span> 为充分完备统计量.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明 <span class="tex-math">g(\lambda) = e^{-\lambda}</span> 不存在可以达到 <span class="tex-math">\mathrm{C\text{-}R}</span> 不等式下界的无偏估计.</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>样本联合密度 <span class="tex-math tex-display">f(x_1, \cdots, x_n; \lambda) = e^{-n\lambda} \frac{\lambda^{\sum_{i=1}^n x_i}}{x_1! \cdots x_n!}</span> 写成指数族的自然形式为 <span class="tex-math tex-display">f(x_1, \cdots, x_n; \lambda) = e^{-n\lambda} \cdot \frac{1}{x_1! \cdots x_n!} \cdot e^{\sum_{i=1}^n x_i \ln\lambda}</span> 这里<span class="exam-errata">（勘误：下式自变量记号混用，<span class="tex-math">C(\theta)</span> 与 <span class="tex-math">h(\bm{X})</span> 宜写作 <span class="tex-math">C(\lambda)</span> 与 <span class="tex-math">h(\bm{x})</span>）</span> <span class="tex-math tex-display">C(\theta) = e^{-n\lambda} \qquad h(\bm{X}) = \frac{1}{x_1! \cdots x_n!}</span> 自然参数为 <span class="tex-math">\ln\lambda</span>，又 <span class="tex-math">\lambda \in (0, +\infty)</span>，则自然参数空间为 <span class="tex-math tex-display">\Theta = \{\ln\lambda : \ln\lambda \in \mathbb{R}\}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由因子分解定理和自然参数空间有内点，则 <span class="tex-math">T(\bm{X}) = \sum_{i=1}^n X_i</span> 为充分完全统计量.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>无偏估计能达到 <span class="tex-math">\mathrm{C\text{-}R}</span> 下界 <span class="tex-math">\iff</span> 分布为单参数指数族且 <span class="tex-math">\mathrm{UMVUE}</span> 为充分完全统计量 <span class="tex-math">T(\bm{X})</span> 的线性函数.</p>
<p>先求 <span class="tex-math">\mathrm{UMVUE}</span>.</p>
<p><strong>解一</strong>：注意到 <span class="tex-math tex-display">e^{-\lambda} = P(X_1 = 0)</span> 再仿照 24 期中 3（1）可以得到 <span class="tex-math">\mathrm{UMVUE}</span> <span class="tex-math tex-display">e^{\hat{-\lambda}} = \hat{g}(T) = \left(\frac{n-1}{n}\right)^T</span></p>
<p><strong>解二</strong>：首先 <span class="tex-math tex-display">T(\bm{X}) \sim \mathrm{P}(n\lambda)</span> 设 <span class="tex-math">\mathrm{UMVUE}</span> 为 <span class="tex-math">\hat{g}(T)</span>，则<span class="exam-errata">（勘误：下式分子 <span class="tex-math">(nk)^k</span> 应为 <span class="tex-math">(n\lambda)^k</span>）</span> <span class="tex-math tex-display">\mathbb{E}[\hat{g}(T)] = \sum_{k=0}^{\infty} \hat{g}(k) \frac{(nk)^k}{k!} \cdot e^{-n\lambda} = e^{-\lambda}</span> 也就是 <span class="tex-math tex-display">\sum_{k=0}^{\infty} \hat{g}(k) \frac{(n\lambda)^k}{k!} = e^{(n-1)\lambda} = \sum_{k=0}^{\infty} \frac{(n-1)^k \lambda^k}{k!}</span> 就能得到 <span class="tex-math tex-display">\hat{g}(T) = \left(\frac{n-1}{n}\right)^T</span> 显然 <span class="tex-math">\mathrm{UMVUE}</span> 不是充分完全统计量的线性函数，因此不能达到 <span class="tex-math">\mathrm{C\text{-}R}</span> 下界.</p>
<p>数值验证：下面求总体（单个样本）的 Fisher 信息量<span class="exam-errata">（勘误：下式二阶偏导记号误写为 <span class="tex-math">\frac{\partial \ln f(x;\lambda)^2}{\partial^2 \lambda}</span>，应为 <span class="tex-math">\frac{\partial^2 \ln f(x;\lambda)}{\partial \lambda^2}</span>）</span> <span class="tex-math tex-display">I(\lambda) = -\mathbb{E}\left[\frac{\partial \ln f(x;\lambda)^2}{\partial^2 \lambda}\right] = -\mathbb{E}\left[-\frac{X}{\lambda^2}\right] = \frac{1}{\lambda}</span> 这里 <span class="tex-math">X</span> 为总体分布，且密度为 <span class="tex-math tex-display">f(x;\lambda) = \frac{\lambda^x}{x!} e^{-\lambda}</span> 因此 <span class="tex-math">\mathrm{C\text{-}R}</span> 下界为 <span class="tex-math tex-display">\frac{\left(\frac{\partial(e^{-\lambda})}{\partial \lambda}\right)^2}{n I(\lambda)} = \frac{\lambda e^{-2\lambda}}{n}</span> 再计算 <span class="tex-math">\mathrm{UMVUE}</span> 的方差 <span class="tex-math tex-display">\begin{align*}
    \operatorname{Var}(\hat{g}(T))
    &amp;= \mathbb{E}\left[\left(\frac{n-1}{n}\right)^{2T}\right] - (\mathbb{E}[\hat{g}(T)])^2 \\
    &amp;= \mathbb{E}\left[\left(\frac{n-1}{n}\right)^{2T}\right] - e^{-2\lambda}
\end{align*}</span> 其中 <span class="tex-math tex-display">\begin{align*}
    E\left[\left(\frac{n-1}{n}\right)^{2T}\right]
    &amp;= \sum_{k=0}^{\infty} \left(\frac{n-1}{n}\right)^{2k} \frac{(n\lambda)^k}{k!} e^{-n\lambda} \\
    &amp;= e^{-n\lambda} \sum_{k=0}^{\infty} \frac{\left(\frac{(n-1)^2 \lambda}{n}\right)^k}{k!} \\
    &amp;= e^{-n\lambda} \cdot e^{\frac{(n-1)^2 \lambda}{n}} \\
    &amp;= e^{-2\lambda + \frac{\lambda}{n}}
\end{align*}</span> 最后 <span class="tex-math tex-display">\operatorname{Var}(\hat{g}(T)) = e^{-2\lambda + \frac{\lambda}{n}} - e^{-2\lambda}</span> 不能达到 <span class="tex-math">\mathrm{C\text{-}R}</span> 下界.</p>
</dd>
</dl>
</dd>
<dt><span><strong>二、</strong></span></dt>
<dd>
<p><strong>（30分）</strong> 设 <span class="tex-math">X_1, \ldots, X_n</span> 为来自 <span class="tex-math">0\text{-}1</span> 分布 <span class="tex-math">B(1,p),\, 0 &lt; p &lt; 1</span> 的一组简单样本，试</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">g(p) = (1-p)^2</span> 的矩估计量和极大似然估计量，并说明是否为无偏估计.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">g(p)</span> 的 <span class="tex-math">\mathrm{UMVUE}</span>，其方差是否达到 <span class="tex-math">\mathrm{C\text{-}R}</span> 不等式的下界？</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明 <span class="tex-math">g(p)</span> 的极大似然估计量具有渐近正态性.</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>由于 <span class="tex-math">\mathbb{E}[X] = p</span>，矩估计量为 <span class="tex-math tex-display">g(\hat{p})_M = (1 - \bar{X})^2</span> 又样本联合密度 <span class="tex-math tex-display">f(x_1, \cdots, x_n; p) = p^{\sum_{i=1}^n x_i} (1-p)^{n - \sum_{i=1}^n x_i}</span> 求导有 <span class="tex-math tex-display">\frac{\partial \ln f}{\partial p} = \frac{\sum_{i=1}^n x_i}{p} - \frac{n - \sum_{i=1}^n x_i}{1-p} = 0.</span> 解得 <span class="tex-math tex-display">\hat{p}_{MLE} = \bar{X}</span> 再由 <span class="tex-math">\mathrm{MLE}</span> 的不变性，有 <span class="tex-math tex-display">g(\hat{p})_{MLE} = (1 - \bar{X})^2</span> 无偏性： <span class="tex-math tex-display">\begin{align*}
    \mathbb{E}\big[(1 - \bar{X})^2\big]
    &amp;= \mathbb{E}\big[1 - 2\bar{X} + \bar{X}^2\big] \\
    &amp;= 1 - 2\mathbb{E}[\bar{X}] + \frac{1}{n^2}\mathbb{E}\!\left[\left(\sum_{i=1}^n X_i\right)^2\right] \\
    &amp;= 1 - 2p + p^2 + \frac{p(1-p)}{n} \\
    &amp;\ne (1-p)^2
\end{align*}</span> 这就说明两个估计均不无偏.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>注意二项分布为指数族，且自然参数空间有内点，易知 <span class="tex-math">T(\bm{X}) = \sum_{i=1}^n X_i</span> 为充分完全统计量.</p>
<p>先找一个无偏估计 <span class="tex-math tex-display">\mathbb{I}_{\{X_1 = 0, X_2 = 0\}}</span> 则 <span class="tex-math">\mathrm{UMVUE}</span> 为 <span class="tex-math tex-display">\begin{align*}
    \hat{g}(p)_{UMVUE}
    &amp;= \mathbb{E}\left[\mathbb{I}_{\{X_1 = 0, X_2 = 0\}} \;\middle|\; \sum_{i=1}^n x_i = t\right] \\
    &amp;= P\left(X_1 = 0, X_2 = 0 \;\middle|\; \sum_{i=1}^n X_i = t\right) \\
    &amp;= \frac{P\left(X_1 = 0, X_2 = 0, \sum_{i=3}^n X_i = t\right)}{P\left(\sum_{i=1}^n X_i = t\right)} \\
    &amp;= \frac{(n-t)(n-t-1)}{n(n-1)}
\end{align*}</span> 也就是 <span class="tex-math tex-display">\hat{g}(p)_{UMVUE} = \frac{(n-T)(n-T-1)}{n(n-1)}</span> 它不是 <span class="tex-math">T(\bm{X}) = \sum_{i=1}^n X_i</span> 的线性函数，因此不能达到 <span class="tex-math">\mathrm{C\text{-}R}</span> 下界.</p>
<p>数值验证：先求总体（单个样本）的 Fisher 信息量 <span class="tex-math tex-display">\begin{align*}
    I(p) &amp;= -\mathbb{E}\left[\frac{\partial^2}{\partial p^2} \ln f(x;p)\right] \\
         &amp;= \frac{1}{p(1-p)}
\end{align*}</span> 这里总体的密度为 <span class="tex-math tex-display">f(x;p) = p^x (1-p)^{1-x}</span> 因此 <span class="tex-math">\mathrm{C\text{-}R}</span> 下界为 <span class="tex-math tex-display">\frac{\frac{\partial g(p)}{\partial p}}{n I(p)} = \frac{4p(1-p)^3}{n}</span> <span class="exam-errata">（勘误：上式分子原文未写平方号，应为 <span class="tex-math">\left(\frac{\partial g(p)}{\partial p}\right)^2</span>）</span></p>
<p>又 <span class="tex-math tex-display">\operatorname{Var}(\hat{g}(p)_{UMVUE})
    = \operatorname{Var}\left(\frac{(n-T)(n-T-1)}{n(n-1)}\right)
    = \frac{\operatorname{Var}(n^2 - n + (1-2n)T + T^2)}{n^2 (n-1)^2}</span> 其中 <span class="tex-math tex-display">\begin{align*}
    \operatorname{Var}(n^2 - n + (1-2n)T + T^2)
    &amp;= \operatorname{Var}((1-2n)T + T^2) \\
    &amp;= \mathbb{E}\big[((1-2n)T + T^2)^2\big] - (\mathbb{E}[(1-2n)T + T^2])^2
\end{align*}</span> 这里由于 <span class="tex-math">T \sim \mathrm{B}(n, p)</span><span class="exam-errata">（勘误：下式 <span class="tex-math">\mathbb{E}[T^3]</span> 缺因子 <span class="tex-math">np</span>，<span class="tex-math">\mathbb{E}[T^4]</span> 展开有误）</span>， <span class="tex-math tex-display">\begin{align*}
    \mathbb{E}\big[((1-2n)T + T^2)^2\big]
    &amp;= \mathbb{E}\big[(1-2n)^2 T^2 + (2-4n)T^3 + T^4\big] \\
    &amp;= \mathbb{E}\big[(1-2n)^2 T^2\big] + \mathbb{E}\big[(2-4n)T^3\big] + \mathbb{E}\big[T^4\big] \\
    &amp;= (1-2n)^2 np(1-p+np) \\
    &amp;\quad + (2-4n)(1-3p+3np+(2-3n+n^2)p^2) \\
    &amp;\quad + np(1-p)(1-6p+6p^2) + 7np(1-p)(n-1)p \\
    &amp;\quad + 6n(n-1)(n-2)p^3 + n^3 p^4
\end{align*}</span> 另一方面<span class="exam-errata">（勘误：下式首项 <span class="tex-math">(1-2n)p</span> 应为 <span class="tex-math">(1-2n)np</span>）</span> <span class="tex-math tex-display">\mathbb{E}[(1-2n)T + T^2] = (1-2n)p + np(1-p+np)</span> 这就说明了 <span class="tex-math">\mathrm{UMVUE}</span> 不能达到 <span class="tex-math">\mathrm{C\text{-}R}</span> 下界.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><strong>解一</strong>：直接利用 <span class="tex-math">\mathrm{MLE}</span> 的渐近正态性 <span class="tex-math tex-display">\sqrt{n}(\hat{p}_{MLE} - p) \xrightarrow{D} N\left(0, \frac{1}{I(p)}\right)</span> 也就是 <span class="tex-math tex-display">\sqrt{n}(\hat{p}_{MLE} - p) \xrightarrow{D} N(0, p(1-p))</span> 再使用 <span class="tex-math">\Delta</span> 方法 <span class="tex-math tex-display">\sqrt{n}(g(\hat{p})_{MLE} - g(p)) \xrightarrow{D} N(0, 4p(1-p)^3)</span> <strong>解二</strong>：<span class="tex-math">\bar{X}</span> 有 CLT <span class="tex-math tex-display">\sqrt{n}(\bar{X} - p) \xrightarrow{D} N(0, p(1-p))</span> 再使用 <span class="tex-math">\Delta</span> 方法 <span class="tex-math tex-display">\sqrt{n}(g(\hat{p})_{MLE} - g(p)) \xrightarrow{D} N(0, 4p(1-p)^3)</span></p>
</dd>
</dl>
</dd>
<dt><span><strong>三、</strong></span></dt>
<dd>
<p><strong>（15分）</strong> 设 <span class="tex-math">X_1, \ldots, X_n</span> 来自正态总体 <span class="tex-math">N(\mu, 1)</span> 的一组简单随机样本，试（<span class="tex-math">0 &lt; \alpha &lt; 1</span>）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明样本平均值 <span class="tex-math">\bar{X}</span> 与统计量 <span class="tex-math">X_1 - \bar{X}</span> 相互独立.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求概率 <span class="tex-math">P(X_1 \le 0)</span> 的 <span class="tex-math">\mathrm{UMVUE}</span> 以及其置信水平为 <span class="tex-math">1 - \alpha</span> 的置信区间.</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>注意方差已知，由 <span class="tex-math">N(\mu, 1)</span> 为指数族，容易得到 <span class="tex-math">T(\bm{X}) = \bar{X}</span> 为充分完全统计量.</p>
<p>设 <span class="tex-math tex-display">Y_i = X_i - \mu \sim N(0, 1)</span> 则 <span class="tex-math tex-display">X_1 - \bar{X} = (X_1 - \mu) - \frac{\sum_{i=1}^n (X_i - \mu)}{n} = Y_1 - \bar{Y}</span> 分布与 <span class="tex-math">\mu</span> 无关，是辅助量，由 Basu 定理知二者独立.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>显然 <span class="tex-math">\mathbb{I}_{\{X_1 \le 0\}}</span> 就是无偏估计，设要求的 <span class="tex-math">\mathrm{UMVUE}</span> 为 <span class="tex-math">h(T)</span> <span class="tex-math tex-display">\begin{align*}
    h(T) &amp;= \mathbb{E}\big[\mathbb{I}_{\{X_1 \le 0\}} \mid T(X)\big] \\
         &amp;= P(X_1 \leqslant 0 \mid T(X)) \\
         &amp;= P(X_1 - \bar{X} \leqslant -\bar{X} \mid \bar{X}) \\
         &amp;\xlongequal{\text{独立性}} P(X_1 - \bar{X} \leqslant -\bar{X})
\end{align*}</span> 注意 <span class="tex-math">Y_1</span> 与 <span class="tex-math">\bar{Y}</span> 不独立，有<span class="exam-errata">（勘误：下式正态分布均值应为 <span class="tex-math">0</span>，即 <span class="tex-math">N(0, 1 - \frac{1}{n})</span>）</span> <span class="tex-math tex-display">X_1 - \bar{X} \sim Y_1 - \bar{Y} \sim N\left(1, 1 - \frac{1}{n}\right)</span> 则 <span class="tex-math tex-display">h(T) = \Phi\!\left(-\frac{\bar{X}}{\sqrt{1 - \frac{1}{n}}}\right)</span> 这里 <span class="tex-math">\Phi(x)</span> 为 <span class="tex-math">N(0, 1)</span> 的分布函数，又 <span class="tex-math tex-display">\bar{X} \sim N\left(\mu, \frac{1}{n}\right) \qquad \sqrt{n}(\bar{X} - \mu) \sim N(0, 1)</span> 则 <span class="tex-math tex-display">P(X_1 \le 0) = \Phi(-\mu)</span> 即 <span class="tex-math">P(X_1 \le 0)</span> 关于 <span class="tex-math">\mu</span> 单调递减，只需要求 <span class="tex-math">\mu</span> 的置信区间即可. 另外 <span class="tex-math">\mu</span> 有置信系数为 <span class="tex-math">1 - \alpha</span> 的置信区间 <span class="tex-math tex-display">\left[\bar{X} - \frac{u_{\frac{\alpha}{2}}}{\sqrt{n}},\, \bar{X} + \frac{u_{\frac{\alpha}{2}}}{\sqrt{n}}\right]</span> 则 <span class="tex-math">P(X_1 \le 0)</span> 有置信区间 <span class="tex-math tex-display">\left[\Phi\!\left(-\left(\bar{X} + \frac{u_{\frac{\alpha}{2}}}{\sqrt{n}}\right)\right),\, \Phi\!\left(-\left(\bar{X} - \frac{u_{\frac{\alpha}{2}}}{\sqrt{n}}\right)\right)\right]</span></p>
</dd>
</dl>
</dd>
<dt><span><strong>四、</strong></span></dt>
<dd>
<p><strong>（15分）</strong> 设 <span class="tex-math">X_1, X_2, \cdots, X_n</span> 为来自如下分布的一组简单样本</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">X</span></th>
<th style="text-align: center;"><span class="tex-math">0</span></th>
<th style="text-align: center;"><span class="tex-math">1</span></th>
<th style="text-align: center;"><span class="tex-math">2</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">P</span></td>
<td style="text-align: center;"><span class="blank"></span><span class="tex-math">\dfrac{1}{2}\bigl[(1-\theta)^2 + \theta^2\bigr]</span></td>
<td style="text-align: center;"><span class="tex-math">2\theta(1-\theta)</span></td>
<td style="text-align: center;"><span class="tex-math">\dfrac{1}{2}\bigl[(1-\theta)^2 + \theta^2\bigr]</span></td>
</tr>
</tbody>
</table>
</div>
<p>其中 <span class="tex-math">0 &lt; \theta &lt; 1/2</span> 为参数. 试利用重参数化方法和极大似然估计的不变性</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\theta</span> 的极大似然估计量，并求其渐近分布.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由此给出 <span class="tex-math">\theta</span> 的一个（渐近）置信水平为 <span class="tex-math">1 - \alpha</span> 的置信区间（<span class="tex-math">0 &lt; \alpha &lt; 1</span>）.</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>重参数化<span class="exam-errata">（勘误：题设 <span class="tex-math">X</span> 取值为 <span class="tex-math">0,1,2</span>，下式误写为 <span class="tex-math">X=1,3</span>）</span> <span class="tex-math tex-display">P(X = 1) = P(X = 3) \triangleq \mu = \frac{1}{2}\big[(1-\theta)^2 + \theta^2\big]</span> 则<span class="exam-errata">（勘误：下式应为 <span class="tex-math">P(X = 1) = 1 - 2\mu</span>）</span> <span class="tex-math tex-display">P(X = 2) = 1 - 2\mu</span> 同时令 <span class="tex-math">n_0, n_1, n_2</span> 为 <span class="tex-math">n</span> 个样本中取值为 <span class="tex-math">0, 1, 2</span> 的样本个数，有 <span class="tex-math">n_0 + n_1 + n_2 = n</span>，则样本联合密度为 <span class="tex-math tex-display">f(x_1, \cdots, x_n; \mu) = \mu^{n_0} (1 - 2\mu)^{n_1} \mu^{n_2}</span> 进而 <span class="tex-math tex-display">\begin{align*}
    \ln f(x_1, \cdots, x_n; \mu) &amp;= n_0 \ln\mu + n_1 \ln(1 - 2\mu) + n_2 \ln\mu \\
    \frac{\partial \ln f}{\partial \mu} &amp;= \frac{n_0}{\mu} + \frac{n_2}{\mu} - \frac{2n_1}{1 - 2\mu} = 0
\end{align*}</span> 得到 <span class="tex-math tex-display">\hat{\mu}_{MLE} = \frac{n_0 + n_2}{2n}</span> 注意 <span class="tex-math">\theta &lt; \frac{1}{2}</span>，反解 <span class="tex-math">\theta</span> 有<span class="exam-errata">（勘误：下式末项 <span class="tex-math">\hat{\theta}_{MLE}</span> 漏写平方）</span> <span class="tex-math tex-display">\hat{\mu}_{MLE} = \frac{1}{2}\big[(1 - \hat{\theta}_{MLE})^2 + \hat{\theta}_{MLE}\big]</span> 得到 <span class="tex-math tex-display">\hat{\theta}_{MLE} = \frac{1 - \sqrt{1 - \frac{2n_1}{n}}}{2}</span> 由 <span class="tex-math">\mathrm{MLE}</span> 的渐近正态性 <span class="tex-math tex-display">\sqrt{n}(\hat{\theta}_{MLE} - \theta) \xrightarrow{D} N\left(0, \frac{1}{I(\theta)}\right)</span> 这里总体（单个样本）的 Fisher 信息量为 <span class="tex-math tex-display">\begin{align*}
    I(\theta) &amp;= -\mathbb{E}\big[\ln'' f(x;\theta)\big] \\
              &amp;= -\big[P(x=0)\cdot \ln'' f(x=0;\theta) + P(x=1)\cdot \ln'' f(x=1;\theta) \\
              &amp;\quad + P(x=2)\cdot \ln'' f(x=2;\theta)\big]
\end{align*}</span> 对 <span class="tex-math">X = 0</span> 或 <span class="tex-math">2</span> <span class="tex-math tex-display">f(x;\theta) = \frac{(1-\theta)^2 + \theta^2}{2}</span> 进而 <span class="tex-math tex-display">\frac{\partial^2}{\partial \theta^2} \ln f = \frac{4(2\theta^2 - 2\theta + 1) - 2(2\theta - 1)(4\theta - 2)}{(2\theta^2 - 2\theta + 1)^2}</span> 而对 <span class="tex-math">X = 1</span> <span class="tex-math tex-display">\frac{\partial^2}{\partial \theta^2} \ln f(x=1;\theta) = -\frac{1}{\theta^2} - \frac{1}{(1-\theta)^2}</span> 则<span class="exam-errata">（勘误：下式 <span class="tex-math">I(\theta)</span> 有误，应为 <span class="tex-math">\frac{2(1-2\theta)^2}{\theta(1-\theta)(2\theta^2-2\theta+1)}</span>）</span> <span class="tex-math tex-display">I(\theta) = \frac{2}{2\theta^2 - 2\theta + 1} + \frac{1}{\theta(1-\theta)}</span> 就有<span class="exam-errata">（勘误：下式方差沿用上式有误的 <span class="tex-math">I(\theta)</span>）</span> <span class="tex-math tex-display">\sqrt{n}(\hat{\theta}_{MLE} - \theta) \xrightarrow{D} N\left(0, \frac{1}{\frac{2}{2\theta^2 - 2\theta + 1} + \frac{1}{\theta(1-\theta)}}\right)</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>置信区间为<span class="exam-errata">（勘误：下式分母中 <span class="tex-math">I(\theta)</span> 应代入 <span class="tex-math">\hat{\theta}_{MLE}</span>，即 <span class="tex-math">I(\hat{\theta}_{MLE})</span>）</span> <span class="tex-math tex-display">\left[\hat{\theta}_{MLE} - \frac{u_{\frac{\alpha}{2}}}{\sqrt{n I(\theta)}},\, \hat{\theta}_{MLE} + \frac{u_{\frac{\alpha}{2}}}{\sqrt{n I(\theta)}}\right]</span></p>
</dd>
</dl>
</dd>
<dt><span><strong>五、</strong></span></dt>
<dd>
<p><strong>（20分）</strong> 设 <span class="tex-math">X_1, \ldots, X_n,\, \mathit{i.i.d.} \sim U(0, \theta)</span>，其中 <span class="tex-math">\theta &gt; 1</span> 为未知参数. 记 <span class="tex-math">X_{(n)} = \max_{1 \le i \le n} X_i</span>，试</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">X_{(n)}</span> 是充分但不完备的统计量.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\theta</span> 的 <span class="tex-math">\mathrm{UMVUE}</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>样本联合密度为 <span class="tex-math tex-display">f(x_1, \cdots, x_n; \theta) = \frac{1}{\theta^n}\mathbb{I}_{\{x_{(n)} &lt; \theta\}}</span> 取 <span class="tex-math">g(T(\bm{X}); \theta) = \theta^{-n} \cdot I_{\{x_{(n)} &lt; \theta\}},\, h(\bm{X}) = 1</span>，由因子分解定理知道 <span class="tex-math">T(\bm{X}) = X_{(n)}</span> 为充分统计量.</p>
<p>注意 <span class="tex-math">\theta &gt; 1</span>，为了证明 <span class="tex-math">T(\bm{X}) = X_{(n)}</span> 不是 <span class="tex-math">\theta</span> 的完全统计量，只需寻找 <span class="tex-math">t</span> 的某一实函数 <span class="tex-math">\varphi(t)</span>，满足 <span class="tex-math">\mathbb{E}_\theta[\varphi(T)] = 0</span>，即 <span class="tex-math tex-display">\int_0^\theta \varphi(t) t^{n-1}\,\mathrm{d}t = 0, \qquad \theta &gt; 1</span> 但 <span class="tex-math">\mathbb{P}_\theta(\varphi(X_{(n)}) = 0) &lt; 1</span>.</p>
<p>注意到上式对 <span class="tex-math">\theta</span> 求导后只能得到 <span class="tex-math">\varphi(t) = 0,\, t &gt; 1</span>. 因此我们只要构造合适的 <span class="tex-math">\varphi(t),\, t \le 1</span>，使得 <span class="tex-math tex-display">\int_0^1 \varphi(t) t^{n-1}\,\mathrm{d}t = 0</span> 即可，例如 <span class="tex-math tex-display">\varphi(t) = \begin{cases}
      t^{1-n}, &amp; t \le \dfrac{1}{2}, \\[6pt]
      -t^{1-n}, &amp; \dfrac{1}{2} &lt; t \le 1, \\[4pt]
      0, &amp; 1 &lt; t \le \theta.
    \end{cases}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>统计量只充分不完全，考虑零无偏法.</p>
<p><span class="tex-math">X_{(n)}</span> 有密度 <span class="tex-math tex-display">g(t) = n\theta^{-n} t^{n-1} \mathbb{I}_{(0, \theta)}(t)</span> 设 <span class="tex-math">\mathbb{E}[\delta(t)] = 0</span>，即 <span class="tex-math tex-display">\int_0^\theta \delta(t) n\theta^{-n} t^{n-1}\,\mathrm{d}t = 0</span> 也就是 <span class="tex-math tex-display">\int_0^\theta \delta(t) t^{n-1}\,\mathrm{d}t = 0</span> 进而 <span class="tex-math tex-display">\int_0^1 \delta(t) t^{n-1}\,\mathrm{d}t + \int_1^\theta \delta(t) t^{n-1}\,\mathrm{d}t = 0</span> 求导有 <span class="tex-math tex-display">\delta(t) \equiv 0 \qquad \forall t &gt; 1</span> 设要求的 <span class="tex-math">\mathrm{UMVUE}</span> 为 <span class="tex-math">h(T)</span>，它要满足以下条件 <span class="tex-math tex-display">\mathbb{E}[h(T)\delta(T)] = 0</span> <span class="tex-math tex-display">\int_0^\theta \delta(t) h(t) n\theta^{-n} t^{n-1}\,\mathrm{d}t = 0</span> 注意 <span class="tex-math">\delta(t) \equiv 0\;\; \forall t &gt; 1</span>，上式也就说明 <span class="tex-math tex-display">\int_0^1 \delta(t) h(t) n\theta^{-n} t^{n-1}\,\mathrm{d}t = 0</span> 又 <span class="tex-math">h(T)</span> 无偏，即 <span class="tex-math">\mathbb{E}[h(T)] = \theta</span> <span class="tex-math tex-display">\theta = \int_0^\theta h(t) n\theta^{-n} t^{n-1}\,\mathrm{d}t</span> 待定 <span class="tex-math">h(T) = c,\, 0 \le T &lt; 1</span>，有 <span class="tex-math tex-display">c \int_0^1 \frac{n t^{n-1}}{\theta^n}\,\mathrm{d}t = c\theta^{-n}</span> 想要 <span class="tex-math tex-display">\int_1^\theta h(t) \frac{n t^{n-1}}{\theta^n}\,\mathrm{d}t</span> 含有 <span class="tex-math">\theta^{-n}</span> 及 <span class="tex-math">\theta</span> 项，待定剩下部分为 <span class="tex-math tex-display">h(T) = \begin{cases}
      c, &amp; 0 \le T &lt; 1, \\
      bT + d, &amp; T \ge 1
    \end{cases}</span> 代入积分的值则有 <span class="tex-math tex-display">c = 1 \qquad b = \frac{n+1}{n} \qquad d = 0</span> 最后 <span class="tex-math tex-display">h(T) = \begin{cases}
      1, &amp; 0 \le T &lt; 1, \\[4pt]
      \dfrac{n+1}{n} T, &amp; T \ge 1.
    \end{cases}</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
