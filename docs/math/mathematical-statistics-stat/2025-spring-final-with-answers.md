---
title: "2025 年春季学期数理统计期末试卷及参考解答"
---

# 2025 年春季学期数理统计期末试卷及参考解答

<div class="exam-links">

[试题](/math/mathematical-statistics-stat/2025-spring-final) / [答案](/math/mathematical-statistics-stat/2025-spring-final-answers) / **试题+答案** · [下载 PDF（155 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-statistics-stat/pdf/2025-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-statistics-stat/latex/2025-spring-final/2025-spring-final.tex)

</div>

## 一、填空及判断题（15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">X_1,\cdots,X_n,X_{n+1} \stackrel{\mathrm{i.i.d.}}{\sim} N(\mu,\sigma^2)</span>，若 <span class="tex-math tex-display">\frac{\overline{X}_n - X_{n+1}}{\sqrt{b_n \sum_{i=1}^n X_i^2 - c_n (\overline{X}_n)^2}} \sim t_{n-1}</span> 其中 <span class="tex-math">\overline{X}_n = \frac{1}{n}\sum_{i=1}^n X_i</span>，则 <span class="tex-math">b_n = \underline{\hspace{2cm}}</span>，<span class="tex-math">c_n = \underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> 答案：<span class="tex-math">b_n = \dfrac{n+1}{n(n-1)}</span>，<span class="tex-math">c_n = \dfrac{n+1}{n-1}</span>。</p>
<p>先将分子归一化为 <span class="tex-math">N(0,1)</span>： <span class="tex-math tex-display">\overline{X}_n \sim N\!\left(\mu, \frac{\sigma^2}{n}\right), \qquad \overline{X}_n - X_{n+1} \sim N\!\left(0, \frac{(n+1)\sigma^2}{n}\right)</span> 则 <span class="tex-math tex-display">\frac{\overline{X}_n - X_{n+1}}{\sqrt{\frac{(n+1)\sigma^2}{n}}} \sim N(0,1)</span> 再处理分母： <span class="tex-math tex-display">\frac{\sum_{i=1}^n (X_i - \overline{X}_n)^2}{\sigma^2} \sim \chi^2(n-1)</span> 其中 <span class="tex-math tex-display">\begin{align*}
\sum_{i=1}^n (X_i - \overline{X}_n)^2
&amp;= \sum_{i=1}^n X_i^2 - 2\overline{X}_n \sum_{i=1}^n X_i + n\overline{X}_n^2 \\
&amp;= \sum_{i=1}^n X_i^2 - n\overline{X}_n^2
\end{align*}</span> 则 <span class="tex-math tex-display">\frac{\sum_{i=1}^n X_i^2 - n\overline{X}_n^2}{(n-1)\sigma^2} \sim \frac{\chi^2(n-1)}{n-1}</span> 也就是 <span class="tex-math tex-display">\frac{\dfrac{\overline{X}_n - X_{n+1}}{\sqrt{\frac{(n+1)\sigma^2}{n}}}}{\sqrt{\dfrac{\sum_{i=1}^n X_i^2 - n\overline{X}_n^2}{(n-1)\sigma^2}}} \sim t_{n-1}</span> 其中分子分母的独立性来自正态总体的 <span class="tex-math">\overline{X}_n</span> 与 <span class="tex-math">S^2</span> 独立<span class="exam-note">（注：且 <span class="tex-math">X_{n+1}</span> 与 <span class="tex-math">(X_1,\ldots,X_n)</span> 独立，从而亦与 <span class="tex-math">S^2</span> 独立）</span>。</p>
<p>化简得到 <span class="tex-math tex-display">\frac{\overline{X}_n - X_{n+1}}{\sqrt{\frac{n+1}{n(n-1)}\sum_{i=1}^n X_i^2 - \frac{n+1}{n-1}(\overline{X}_n)^2}} \sim t_{n-1}</span> 就有 <span class="tex-math tex-display">b_n = \frac{n+1}{n(n-1)}, \qquad c_n = \frac{n+1}{n-1}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">X \sim N(\mu, 2)</span>，求 <span class="tex-math">\mu</span> 的 <span class="tex-math">95\%</span> 置信区间长度小于 <span class="tex-math">1</span> 所需的最小样本量 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 答案：<span class="tex-math">n \ge 31</span>。</p>
<p>已知方差，则置信区间为 <span class="tex-math tex-display">\left[\overline{X} - \sqrt{\frac{2}{n}}\,u_{\alpha/2},\; \overline{X} + \sqrt{\frac{2}{n}}\,u_{\alpha/2}\right]</span> 代入数值即得。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="exam-note">（注：原卷未收录本题题干，仅保留参考答案。）</span></p>
<p><strong>【解答】</strong> <span class="tex-math">\times</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="exam-note">（注：原卷未收录本题题干，仅保留参考答案。）</span></p>
<p><strong>【解答】</strong> <span class="tex-math">\times</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="exam-note">（注：原卷未收录本题题干，仅保留参考答案。）</span></p>
<p><strong>【解答】</strong> <span class="tex-math">\times</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="exam-note">（注：原卷未收录本题题干，仅保留参考答案。）</span></p>
<p><strong>【解答】</strong> <span class="tex-math">\checkmark;\,\checkmark;\,\times</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><span class="exam-note">（注：原卷未收录本题题干，仅保留参考答案。）</span></p>
<p><strong>【解答】</strong> 样本量小导致有些格子计数小于 5。</p>
</dd>
</dl>
</div>

## 二、（15 分）

<div class="exam-body" v-pre>
<p>证明来自总体分布 <span class="tex-math">U(\theta, 2\theta)</span> 的 <span class="tex-math">n</span> 个样本 <span class="tex-math">(X_1,\ldots,X_n)</span> 的统计量 <span class="tex-math">(X_{(1)}, X_{(n)})</span> 是极小充分统计量但不是完全统计量。</p>
<p><strong>【解答】</strong> 均匀总体下的充分完全统计量。</p>
<p>通过因子分解定理说明充分统计量：根据题意有样本联合密度 <span class="tex-math tex-display">f(\bm{x};\theta) = \frac{\mathbb{I}_{\{\theta &lt; x_i &lt; 2\theta,\, i=1,2,\ldots,n\}}}{\theta^n} = \theta^{-n}\mathbb{I}_{\{x_{(n)}/2 &lt; \theta &lt; x_{(1)}\}}.</span> 因此由因子分解定理知 <span class="tex-math">T = (X_{(1)}, X_{(n)})</span> 是 <span class="tex-math">\theta</span> 的充分统计量。</p>
<p>通过定理 2.6.2 说明极小充分统计量：对任意 <span class="tex-math">\bm{x}</span> 和 <span class="tex-math">\bm{y}</span>， <span class="tex-math tex-display">\frac{f(\bm{x};\theta)}{f(\bm{y};\theta)} = \frac{\mathbb{I}_{\{x_{(n)}/2 &lt; \theta &lt; x_{(1)}\}}}{\mathbb{I}_{\{y_{(n)}/2 &lt; \theta &lt; y_{(1)}\}}}</span> 要使得上式与 <span class="tex-math">\theta</span> 无关，当且仅当 <span class="tex-math tex-display">(x_{(1)}, x_{(n)}) = (y_{(1)}, y_{(n)})</span> 因此由定理 2.6.2 知 <span class="tex-math">T = (X_{(1)}, X_{(n)})</span> 是 <span class="tex-math">\theta</span> 的极小充分统计量。</p>
<p>构造函数或利用辅助统计量说明不完全性：</p>
<p>法一：注意到 <span class="tex-math tex-display">\mathbb{E}_\theta[X_{(1)}] = \theta + \frac{1}{n+1}\theta = \frac{n+2}{n+1}\theta, \qquad \mathbb{E}_\theta[X_{(n)}] = \theta + \frac{n}{n+1}\theta = \frac{2n+1}{n+1}\theta,</span> 上式来自 <span class="tex-math">n</span> 个独立同分布的 <span class="tex-math">U(0,1)</span> 的次序统计量满足 <span class="tex-math tex-display">U_{(1)} \sim \beta(1,n), \qquad U_{(n)} \sim \beta(n,1).</span> 取 <span class="tex-math">g(x_{(1)}, x_{(n)}) = (2n+1)x_{(1)} - (n+2)x_{(n)}</span>，则 <span class="tex-math tex-display">\mathbb{E}_\theta[g(X_{(1)}, X_{(n)})] = 0, \qquad \forall\,\theta &gt; 0,</span> 但函数 <span class="tex-math">g</span> 并不几乎处处为零。因此 <span class="tex-math">(X_{(1)}, X_{(n)})</span> 不是 <span class="tex-math">\theta</span> 的完全统计量。</p>
<p>法二：注意到 <span class="tex-math">X_i/\theta \sim U(1,2)</span>，构造辅助统计量 <span class="tex-math tex-display">T = \frac{X_{(n)}}{X_{(1)}} = \frac{X_{(n)}/\theta}{X_{(1)}/\theta},</span> 于是 <span class="tex-math">T</span> 的分布与 <span class="tex-math">\theta</span> 无关，是一个辅助统计量。因此 <span class="tex-math">(X_{(1)}, X_{(n)})</span> 不是 <span class="tex-math">\theta</span> 的完全统计量<span class="exam-note">（注：由 Basu 定理的逆否命题：若 <span class="tex-math">(X_{(1)}, X_{(n)})</span> 为完全充分统计量，则其应与任意辅助统计量独立，与非常数辅助统计量 <span class="tex-math">T</span> 为其函数矛盾）</span>。</p>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">X</span> 的概率分布为：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">X</span></th>
<th style="text-align: center;"><span class="tex-math">1</span></th>
<th style="text-align: center;"><span class="tex-math">2</span></th>
<th style="text-align: center;"><span class="tex-math">3</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">P(X)</span></td>
<td style="text-align: center;"><span class="tex-math">2\theta</span></td>
<td style="text-align: center;"><span class="tex-math">3\theta</span></td>
<td style="text-align: center;"><span class="tex-math">1 - 5\theta</span></td>
</tr>
</tbody>
</table>
</div>
<p>取出 <span class="tex-math">20</span> 个样本，其中有 <span class="tex-math">6</span> 个取值为 <span class="tex-math">1</span>，有 <span class="tex-math">8</span> 个取值为 <span class="tex-math">2</span>，有 <span class="tex-math">6</span> 个取值为 <span class="tex-math">3</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\theta</span> 的最大似然估计和矩估计，并判断该估计是否无偏；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\theta</span> 的一致最小方差无偏估计（UMVUE），并比较其方差与 C-R 下界。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 矩估计：根据题意有 <span class="tex-math tex-display">\mathbb{E}[X] = 1 \times 2\theta + 2 \times 3\theta + 3 \times (1 - 5\theta) = 3 - 7\theta.</span> 因此反解得 <span class="tex-math">\theta</span> 的矩估计量为 <span class="tex-math tex-display">\hat{\theta}_M(\bm{X}) = \frac{3 - \overline{X}}{7}.</span> 由 <span class="tex-math">\overline{x} = \dfrac{1 \times 6 + 2 \times 8 + 3 \times 6}{20} = 2</span> 知 <span class="tex-math">\theta</span> 的矩估计值为 <span class="tex-math tex-display">\hat{\theta}_M(\bm{x}) = 1/7.</span> 而 <span class="tex-math tex-display">\mathbb{E}_\theta\!\left[\hat{\theta}_M(\bm{X})\right] = \mathbb{E}_\theta\!\left(\frac{3 - \overline{X}}{7}\right) = \frac{3 - \mathbb{E}(\overline{X})}{7} = \theta.</span> 所以矩估计 <span class="tex-math">\hat{\theta}_M(\bm{X})</span> 是 <span class="tex-math">\theta</span> 的无偏估计。</p>
<p>最大似然估计：记 <span class="tex-math">n_j = \sum_{i=1}^n \mathbb{I}_{(X_i = j)},\; j = 1, 2, 3</span>。由分布列知 <span class="tex-math">\theta</span> 的似然函数为 <span class="tex-math tex-display">L(\theta) = (2\theta)^{n_1}(3\theta)^{n_2}(1 - 5\theta)^{n_3} = 2^{n_1}3^{n_2}\theta^{n - n_3}(1 - 5\theta)^{n_3}.</span> 由对数似然方程 <span class="tex-math tex-display">\frac{\partial \log L(\theta)}{\partial \theta} = \frac{n - n_3}{\theta} - \frac{5n_3}{1 - 5\theta} = 0 \Rightarrow \theta = \frac{n - n_3}{5n}.</span> 经微分检验其确为似然函数的最大值点，因此 <span class="tex-math">\theta</span> 的最大似然估计为 <span class="tex-math tex-display">\hat{\theta}_L(\bm{X}) = \frac{1}{5n}\sum_{i=1}^n \mathbb{I}_{(X_i \ne 3)}.</span> 由样本观测值知其估计值为 <span class="tex-math tex-display">\hat{\theta}_L(\bm{x}) = 0.14.</span> 而 <span class="tex-math tex-display">\mathbb{E}_\theta\!\left[\hat{\theta}_L(\bm{X})\right] = \mathbb{E}_\theta\!\left(\frac{1}{5n}\sum_{i=1}^n \mathbb{I}_{(X_i \ne 3)}\right) = \frac{1}{5n}\sum_{i=1}^n (5\theta) = \theta.</span> 所以最大似然估计 <span class="tex-math">\hat{\theta}_L(\bm{X})</span> 也是 <span class="tex-math">\theta</span> 的无偏估计。</p>
<p>(2) 一致最小方差无偏估计：样本联合密度函数为 <span class="tex-math tex-display">f(\bm{x};\theta) = (2\theta)^{n_1}(3\theta)^{n_2}(1 - 5\theta)^{n_3} = 2^{n_1}3^{n_2}\theta^n \exp\!\left\{n_3 \log\frac{1 - 5\theta}{\theta}\right\}.</span> 自然参数空间 <span class="tex-math">\Theta^* = \{\eta : -\infty &lt; \eta &lt; \infty\}</span> 有内点，于是 <span class="tex-math">T(\bm{X}) = n_3</span> 是 <span class="tex-math">\theta</span> 的充分完全统计量。从而由 Lehmann-Scheffé 定理知，<span class="tex-math">\hat{\theta}_L(\bm{X})</span> 作为基于 <span class="tex-math">n_3</span> 的无偏估计是 <span class="tex-math">\theta</span> 的 UMVUE，其方差 <span class="tex-math tex-display">\operatorname{Var}_\theta\!\left[\hat{\theta}_L(\bm{X})\right] = \frac{\operatorname{Var}_\theta(I(X_1 \ne 3))}{25n} = \frac{5\theta(1 - 5\theta)}{25n} = \frac{\theta(1 - 5\theta)}{5n}.</span> 而 <span class="tex-math">n</span> 个样本的 Fisher 信息量 <span class="tex-math tex-display">I(\theta) = -\mathbb{E}_\theta\!\left[\frac{\partial^2 \log L(\theta)}{\partial \theta^2}\right] = \mathbb{E}_\theta\!\left[\frac{n - n_3}{\theta^2} - \frac{25n_3}{(1 - 5\theta)^2}\right] = \frac{5n\theta}{\theta^2} - \frac{25n(1 - 5\theta)}{(1 - 5\theta)^2} = \frac{5n}{\theta(1 - 5\theta)}.</span> <span class="exam-errata">（勘误：原文两处减号均应为加号：<span class="tex-math">\frac{\partial^2 \log L(\theta)}{\partial \theta^2} = -\frac{n-n_3}{\theta^2} - \frac{25n_3}{(1-5\theta)^2}</span>，故 <span class="tex-math">I(\theta) = \mathbb{E}_\theta\!\left[\frac{n-n_3}{\theta^2} + \frac{25n_3}{(1-5\theta)^2}\right] = \frac{5n\theta}{\theta^2} + \frac{25n(1-5\theta)}{(1-5\theta)^2} = \frac{5n}{\theta(1-5\theta)}</span>，最终结果不变）</span></p>
<p>因而 Cramér-Rao 下界为 <span class="tex-math tex-display">1 / I(\theta) = \operatorname{Var}_\theta\!\left[\hat{\theta}_L(\bm{X})\right],</span> 即一致最小方差无偏估计 <span class="tex-math">\hat{\theta}_L(\bm{X})</span> 的方差达到 <span class="tex-math">\theta</span> 的无偏估计方差的下界。</p>
</div>

## 四、（12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">(X_1,\ldots,X_m)</span> 来自某总体分布；<span class="tex-math">(Y_1,\ldots,Y_n)</span> 来自另外的总体分布；设 <span class="tex-math">\overline{X} = 70</span>，<span class="tex-math">\overline{Y} = 80</span>，样本容量 <span class="tex-math">n = m = 26</span>，样本方差 <span class="tex-math">S_1^2 = 10</span>，<span class="tex-math">S_2^2 = 12</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>假设总体服从正态分布：判断两总体方差是否相同；判断两总体均值是否相同。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若去掉正态性假设，检验两总体均值是否相同。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-note">（注：原题未指定显著性水平与实际背景，参考解答中方差齐性检验取 <span class="tex-math">\alpha = 0.2</span>、均值检验取 <span class="tex-math">\alpha = 0.05</span>，并将两总体表述为“两班学生成绩”。）</span></p>
<p>(1)</p>
<p>i. 两正态总体方差齐性检验：假设检验问题为 <span class="tex-math tex-display">H_0 : \sigma_1^2 = \sigma_2^2 \longleftrightarrow H_1 : \sigma_1^2 \ne \sigma_2^2.</span> 取检验统计量为 <span class="tex-math tex-display">F(\bm{X}, \bm{Y}) = \frac{S_2^2}{S_1^2} \stackrel{H_0}{\sim} F_{n-1, m-1}.</span> 由 <span class="tex-math">F</span> 检验知水平 <span class="tex-math">\alpha = 0.2</span> 的检验拒绝域为 <span class="tex-math tex-display">D = \left\{(\bm{X}, \bm{Y}) : F(\bm{X}, \bm{Y}) &gt; F_{25,25}(0.1)\text{ 或 } F(\bm{X}, \bm{Y}) &lt; F_{25,25}(0.9) = \frac{1}{F_{25,25}(0.1)}\right\}.</span> 现有 <span class="tex-math tex-display">F(\bm{x}, \bm{y}) = s_2^2 / s_1^2 = 1.2 \in (1/1.68,\, 1.68)</span> 所以不能拒绝原假设，可认为方差齐性。</p>
<p>ii. 两正态总体均值差的检验：假设检验问题为 <span class="tex-math tex-display">H_0 : \mu_1 = \mu_2 \longleftrightarrow H_1 : \mu_1 \ne \mu_2.</span> 由于我们认为方差齐性，所以可取检验统计量为 <span class="tex-math tex-display">T(\bm{X}, \bm{Y}) = \frac{\overline{Y} - \overline{X}}{S_w\sqrt{1/m + 1/n}} \stackrel{H_0}{\sim} t_{m+n-2}</span> 其中 <span class="tex-math">(m+n-2)S_w^2 = (m-1)S_1^2 + (n-1)S_2^2</span>。由 <span class="tex-math">t</span> 检验知水平 <span class="tex-math">\alpha = 0.05</span> 的检验拒绝域为 <span class="tex-math tex-display">D = \left\{(\bm{X}, \bm{Y}) : |T(\bm{X}, \bm{Y})| &gt; t_{50}(0.025)\right\}</span> 现有 <span class="tex-math tex-display">T(\bm{x}, \bm{y}) = \frac{80 - 70}{\sqrt{11} \times \sqrt{1/13}} = 10.9 &gt; 2.01</span> 所以拒绝原假设，认为两班学生成绩均值有显著差异。</p>
<p>(2) 两一般总体均值差的检验：假设检验问题仍为 <span class="tex-math tex-display">H_0 : \mu_1 = \mu_2 \longleftrightarrow H_1 : \mu_1 \ne \mu_2.</span> 此时可用大样本检验，取检验统计量为 <span class="tex-math tex-display">Z(\bm{X}, \bm{Y}) = \frac{\overline{Y} - \overline{X}}{\sqrt{S_1^2/m + S_2^2/n}} \xrightarrow{H_0} N(0,1), \qquad \text{as } m, n \to \infty.</span> 由 <span class="tex-math">z</span> 检验知水平 <span class="tex-math">\alpha = 0.05</span> 的检验拒绝域为 <span class="tex-math tex-display">D = \left\{(\bm{X}, \bm{Y}) : |Z(\bm{X}, \bm{Y})| &gt; u_{0.025}\right\}.</span> 现有 <span class="tex-math tex-display">Z(\bm{x}, \bm{y}) = \frac{80 - 70}{\sqrt{10/26 + 12/26}} = 10.9 &gt; 1.96</span> 所以拒绝原假设，认为两班学生成绩均值有显著差异。</p>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>设有 <span class="tex-math">n</span> 个样本 <span class="tex-math">(X_1,\ldots,X_n)</span> 来自 <span class="tex-math">\mathrm{Beta}(2,\beta)</span> 分布<span class="exam-errata">（勘误：题干写作 <span class="tex-math">\mathrm{Beta}(2,\beta)</span>，但参考解答实际按伽马分布 <span class="tex-math">\Gamma(2,\beta)</span>（密度 <span class="tex-math">\beta^2 x\,\mathrm{e}^{-\beta x},\; x &gt; 0</span>）求解）</span>。检验假设： <span class="tex-math tex-display">H_0 : \beta = 1 \;\leftrightarrow\; H_1 : \beta \ne 1</span> 求似然比检验，Wald 检验和得分检验。</p>
<p><strong>【解答】</strong> 伽马总体下的三大检验。</p>
<p>似然比检验：由题意知似然函数 <span class="tex-math tex-display">L(\beta) = \prod_{i=1}^n \beta^2 x \exp\{-\beta x\} = \beta^{2n}\exp\!\left\{-\beta \sum_{i=1}^n x_i\right\}\prod_{i=1}^n x_i, \qquad \beta &gt; 0</span> <span class="exam-errata">（勘误：连乘号内 <span class="tex-math">x</span> 漏写下标 <span class="tex-math">i</span>，应为 <span class="tex-math">x_i</span>）</span></p>
<p>由对数似然方程 <span class="tex-math tex-display">\frac{\partial \log L(\beta)}{\partial \beta} = \frac{2n}{\beta} - \sum_{i=1}^n x_i = 0 \Rightarrow \beta = \frac{2n}{\sum_{i=1}^n x_i}.</span> 经微分检验其确为似然函数的最大值点，因此 <span class="tex-math">\beta</span> 的最大似然估计为 <span class="tex-math">\hat{\beta} = 2/\overline{X}</span>。于是似然比检验统计量 <span class="tex-math tex-display">\Lambda(\bm{X}) = \frac{\sup_{\beta &gt; 0} L(\beta)}{\sup_{\beta = 1} L(\beta)} = \frac{L(\hat{\beta})}{L(1)} = \frac{(2/\overline{X})^{2n}\exp\{-2n\}}{\exp\{-\overline{X}\}} = (2/\overline{X})^{2n}\exp\{\overline{X} - 2n\}</span> <span class="exam-errata">（勘误：分母 <span class="tex-math">L(1)</span> 漏写因子 <span class="tex-math">n</span>，应为 <span class="tex-math">\exp\{-n\overline{X}\}</span>，故 <span class="tex-math">\Lambda(\bm{X}) = (2/\overline{X})^{2n}\exp\{n\overline{X} - 2n\}</span>）</span></p>
<p>由似然比检验统计量的极限分布知 <span class="tex-math tex-display">2\log \Lambda(\bm{X}) = 4n\log\frac{2}{\overline{X}} + 2\overline{X} - 4n \xrightarrow{H_0} \chi_1^2, \qquad \text{as } n \to \infty</span> <span class="exam-errata">（勘误：同上，应为 <span class="tex-math">4n\log\frac{2}{\overline{X}} + 2n\overline{X} - 4n</span>）</span></p>
<p>因此水平为 <span class="tex-math">\alpha</span> 的似然比检验的拒绝域为 <span class="tex-math tex-display">D = \left\{\bm{X} : 4n\log\frac{2}{\overline{X}} + 2\overline{X} - 4n &gt; \chi_1^2(\alpha)\right\}.\text{{\color{#000}（勘误：同上，应为 $2n\overline{X}$）}}</span></p>
<p>Wald 检验：由似然函数计算 <span class="tex-math">n</span> 个样本的 Fisher 信息量为 <span class="tex-math tex-display">I_n(\beta) = -\mathbb{E}_\beta\!\left[\frac{\partial^2 \log L(\beta)}{\partial \beta^2}\right] = \frac{2n}{\beta^2}</span> 所以 Wald 检验统计量为 <span class="tex-math tex-display">W(\bm{X}) = (\hat{\beta} - 1)^2 I_n(\hat{\beta}) = 2n(1 - 1/\hat{\beta})^2 = 2n(1 - \overline{X}/2)^2 \xrightarrow{H_0} \chi_1^2, \qquad \text{as } n \to \infty.</span> 因此水平为 <span class="tex-math">\alpha</span> 的 Wald 检验的拒绝域为 <span class="tex-math tex-display">D = \left\{\bm{X} : 2n(1 - \overline{X}/2)^2 &gt; \chi_1^2(\alpha)\right\}.</span></p>
<p>得分检验：得分函数为 <span class="tex-math tex-display">U_n(\beta) = \frac{\partial \log L(\beta)}{\partial \beta} = \frac{2n}{\beta} - \sum_{i=1}^n x_i.</span> 所以得分检验统计量为 <span class="tex-math tex-display">S(\bm{X}) = [U_n(1)]^2 I_n^{-1}(1) = \left(2n - \sum_{i=1}^n X_i\right)^2 / (2n) = n(2 - \overline{X})^2 / 2 \xrightarrow{H_0} \chi_1^2, \qquad \text{as } n \to \infty.</span> 因此水平为 <span class="tex-math">\alpha</span> 的得分检验的拒绝域为 <span class="tex-math tex-display">D = \left\{\bm{X} : n(2 - \overline{X})^2 / 2 &gt; \chi_1^2(\alpha)\right\}.</span> 该形式与 Wald 检验的形式是一致的。</p>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p>男女舒张压检测数据如下：共检测男性 <span class="tex-math">16</span> 人，其中舒张压 <span class="tex-math">&lt; 60</span> 的有 <span class="tex-math">4</span> 人，<span class="tex-math">&gt; 90</span> 的有 <span class="tex-math">2</span> 人；共检测女性 <span class="tex-math">21</span> 人，其中舒张压 <span class="tex-math">&lt; 60</span> 的有 <span class="tex-math">5</span> 人，<span class="tex-math">&gt; 90</span> 的有 <span class="tex-math">2</span> 人。</p>
<p>是否能认为男女舒张压分布相同？</p>
<p><strong>【解答】</strong> 未合并列的齐性检验（酌情扣分）：首先根据题目描述写出列联表如下：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">舒张压</th>
<th style="text-align: center;"><span class="tex-math">&lt; 60</span></th>
<th style="text-align: center;"><span class="tex-math">60 \sim 90</span></th>
<th style="text-align: center;"><span class="tex-math">&gt; 90</span></th>
<th style="text-align: center;">合计</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">男性人数</td>
<td style="text-align: center;"><span class="tex-math">4</span></td>
<td style="text-align: center;"><span class="tex-math">10</span></td>
<td style="text-align: center;"><span class="tex-math">2</span></td>
<td style="text-align: center;"><span class="tex-math">16</span></td>
</tr>
<tr>
<td style="text-align: center;">女性人数</td>
<td style="text-align: center;"><span class="tex-math">5</span></td>
<td style="text-align: center;"><span class="tex-math">14</span></td>
<td style="text-align: center;"><span class="tex-math">2</span></td>
<td style="text-align: center;"><span class="tex-math">21</span></td>
</tr>
<tr>
<td style="text-align: center;">合计</td>
<td style="text-align: center;"><span class="tex-math">9</span></td>
<td style="text-align: center;"><span class="tex-math">24</span></td>
<td style="text-align: center;"><span class="tex-math">4</span></td>
<td style="text-align: center;"><span class="tex-math">37</span></td>
</tr>
</tbody>
</table>
</div>
<p>要检验的假设为 <span class="tex-math">H_0</span>：男女性舒张压分布没有显著差异。取检验统计量为 <span class="tex-math tex-display">K(\bm{X}) = n\sum_{i=1}^r \sum_{j=1}^s \frac{(n_{ij} - n_{i\cdot}n_{\cdot j}/n)^2}{n_{i\cdot}n_{\cdot j}} \xrightarrow{H_0} \chi_{(r-1)(s-1)}^2, \qquad \text{as } n \to \infty.</span> 因此水平 <span class="tex-math">\alpha</span> 的检验拒绝域为 <span class="tex-math tex-display">D = \left\{\bm{X} : K(\bm{X}) &gt; \chi_{(r-1)(s-1)}^2(\alpha)\right\}.</span> 由样本观测值计算检验统计量值时，可以考虑等价形式 <span class="tex-math tex-display">K(\bm{x}) = n\left(\sum_{i=1}^r \sum_{j=1}^s \frac{n_{ij}^2}{n_{i\cdot}n_{\cdot j}} - 1\right) = 0.1040 &lt; \chi_2^2(0.2) = 3.22.</span> 因此不拒绝原假设，认为男女性舒张压没有显著差异。</p>
<p>合并列的齐性检验：由于有格子点计数过小，需要合并首尾两列得列联表如下：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">舒张压</th>
<th style="text-align: center;">正常</th>
<th style="text-align: center;">过低或过高</th>
<th style="text-align: center;">合计</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">男性人数</td>
<td style="text-align: center;"><span class="tex-math">10</span></td>
<td style="text-align: center;"><span class="tex-math">6</span></td>
<td style="text-align: center;"><span class="tex-math">16</span></td>
</tr>
<tr>
<td style="text-align: center;">女性人数</td>
<td style="text-align: center;"><span class="tex-math">14</span></td>
<td style="text-align: center;"><span class="tex-math">7</span></td>
<td style="text-align: center;"><span class="tex-math">21</span></td>
</tr>
<tr>
<td style="text-align: center;">合计</td>
<td style="text-align: center;"><span class="tex-math">24</span></td>
<td style="text-align: center;"><span class="tex-math">13</span></td>
<td style="text-align: center;"><span class="tex-math">37</span></td>
</tr>
</tbody>
</table>
</div>
<p>要检验的假设为 <span class="tex-math">H_0</span>：男女性舒张压分布没有显著差异。取检验统计量为 <span class="tex-math tex-display">K(\bm{X}) = n\sum_{i=1}^r \sum_{j=1}^s \frac{(n_{ij} - n_{i\cdot} \cdot n_{\cdot j}/n)^2}{n_{i\cdot} \cdot n_{\cdot j}} \xrightarrow{H_0} \chi_{(r-1)(s-1)}^2, \qquad \text{as } n \to \infty.</span> 因此水平 <span class="tex-math">\alpha</span> 的检验拒绝域为 <span class="tex-math tex-display">D = \left\{\bm{X} : K(\bm{X}) &gt; \chi_{(r-1)(s-1)}^2(\alpha)\right\}.</span> 由样本观测值计算检验统计量值时，可以考虑 <span class="tex-math">2 \times 2</span> 列联表的等价形式 <span class="tex-math tex-display">K(\bm{x}) = \frac{n\,(n_{11}n_{22} - n_{12}n_{21})^2}{n_{1\cdot}n_{\cdot 1}n_{2\cdot}n_{\cdot 2}} = 0.0692 &lt; \chi_1^2(0.2) = 1.64.</span> 因此不拒绝原假设，认为男女性舒张压没有显著差异。</p>
</div>

## 七、（18 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">n</span> 个样本 <span class="tex-math">(X_1,\ldots,X_n)</span> 来自总体分布 <span class="tex-math">X \sim \Gamma\!\left(\alpha, \frac{1}{\theta}\right)</span>，其中 <span class="tex-math">\alpha</span> 已知，先验密度为 <span class="tex-math">\pi(\theta) = \frac{1}{\theta}</span>，损失函数为 <span class="tex-math tex-display">L^2(d,\theta) = \frac{1}{\theta^2}(d - \theta)^2</span> 求贝叶斯解并证明其为 Minimax 解。</p>
<p><strong>【解答】</strong> 后验分布的计算：样本 <span class="tex-math">\bm{X} = (X_1,\ldots,X_n)</span> 的联合概率密度函数为 <span class="tex-math tex-display">f(\bm{x}\mid\theta) = \prod_{i=1}^n \frac{1}{\theta^\alpha \Gamma(\alpha)} x_i^{\alpha - 1}\exp\!\left\{-\frac{x_i}{\theta}\right\} = \frac{\theta^{-n\alpha}}{[\Gamma(\alpha)]^n}\exp\!\left\{-\frac{1}{\theta}\sum_{i=1}^n x_i\right\}\prod_{i=1}^n x_i^{\alpha - 1}.</span> 因此在无信息先验 <span class="tex-math">\pi(\theta) = (1/\theta)I_{(0,\infty)}(\theta)</span> 下，<span class="tex-math">\theta</span> 的后验密度为 <span class="tex-math tex-display">\pi(\theta\mid\bm{x}) \propto f(\bm{x}\mid\theta)\pi(\theta) \propto \theta^{-n\alpha - 1}\exp\!\left\{-\frac{1}{\theta}\sum_{i=1}^n x_i\right\}, \qquad \theta &gt; 0.</span> 添加归一化常数后可知 <span class="tex-math">\theta</span> 的后验分布为 <span class="tex-math tex-display">\theta \mid \bm{X} = \bm{x} \sim \Gamma^{-1}\!\left(n\alpha,\; \sum_{i=1}^n x_i\right).</span> 加权平方损失下的 Bayes 估计：在加权平方损失下，<span class="tex-math">\theta</span> 的 Bayes 估计为 <span class="tex-math tex-display">\hat{\theta}_B(\bm{X}) = \frac{\mathbb{E}(\theta^{-1}\mid\bm{X})}{\mathbb{E}(\theta^{-2}\mid\bm{X})} = \frac{\dfrac{n\alpha}{n\overline{X}}}{\dfrac{n\alpha(n\alpha + 1)}{(n\overline{X})^2}} = \frac{n\overline{X}}{n\alpha + 1}.</span> <strong>RK</strong>：在矩存在的条件下有 <span class="tex-math tex-display">\begin{align*}
X &amp;\sim \Gamma(\alpha, \beta) &amp; &amp;\text{有 } \forall\, n \in \mathbb{Z},\quad \mathbb{E}[X^n] = \frac{\Gamma(\alpha + n)}{\Gamma(\alpha)\beta^n} \\
Y &amp;\sim \Gamma^{-1}(\alpha, \beta) &amp; &amp;\text{有 } \forall\, n \in \mathbb{Z},\quad \mathbb{E}[Y^n] = \frac{\Gamma(\alpha - n)\beta^n}{\Gamma(\alpha)}
\end{align*}</span> 事实上，<span class="tex-math">\Gamma</span> 分布的 <span class="tex-math">n</span> 阶矩就是 <span class="tex-math">\Gamma^{-1}</span> 分布的 <span class="tex-math">-n</span> 阶矩。</p>
<p>验证该 Bayes 估计为 Minimax 估计：Bayes 估计 <span class="tex-math">\hat{\theta}_B(\bm{X})</span> 的风险函数，注意 <span class="tex-math">n\overline{X} = \sum_{i=1}^n X_i \sim \Gamma\!\left(n\alpha, \frac{1}{\theta}\right)</span>， <span class="tex-math tex-display">\begin{align*}
R\!\left(\hat{\theta}_B(\bm{X}), \theta\right)
&amp;= \mathbb{E}\!\left[\frac{(n\overline{X}/(n\alpha + 1) - \theta)^2}{\theta^2}\right] \\
&amp;= \frac{1}{\theta^2}\mathbb{E}\!\left(\frac{n\overline{X} + \theta}{n\alpha + 1} - \theta - \frac{\theta}{n\alpha + 1}\right)^2 \\
&amp;= \frac{1}{\theta^2}\left[\operatorname{Var}\!\left(\frac{n\overline{X} + \theta}{n\alpha + 1}\right) + \frac{\theta^2}{(n\alpha + 1)^2}\right] \\
&amp;= \frac{1}{n\alpha + 1}
\end{align*}</span> 为常数，所以 <span class="tex-math">\theta</span> 的 Bayes 估计 <span class="tex-math">\hat{\theta}_B(\bm{X}) = n\overline{X}/(n\alpha + 1)</span> 是 <span class="tex-math">\theta</span> 的 Minimax 估计<span class="exam-note">（注：因 <span class="tex-math">\pi(\theta)=1/\theta</span> 为广义（非正常）先验，严格证明极小极大性通常还需构造适当先验序列（如 <span class="tex-math">\theta \sim \Gamma^{-1}(\varepsilon,\varepsilon)</span>，令 <span class="tex-math">\varepsilon\to 0^+</span>）验证其极限贝叶斯风险等于 <span class="tex-math">\frac{1}{n\alpha+1}</span>）</span>。</p>
</div>

## 八、（20 分，附加题）

<div class="exam-body" v-pre>
<p>将 Hardy-Weinberg 定律简化如下：<span class="tex-math">n</span> 个样本 <span class="tex-math">(X_1,\ldots,X_n)</span> 来自总体分布 <span class="tex-math">X</span>，设 <span class="tex-math">X</span> 的概率分布为：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">X</span></th>
<th style="text-align: center;"><span class="tex-math">1</span></th>
<th style="text-align: center;"><span class="tex-math">2</span></th>
<th style="text-align: center;"><span class="tex-math">3</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">P(X)</span></td>
<td style="text-align: center;"><span class="tex-math">p^2</span></td>
<td style="text-align: center;"><span class="tex-math">2p(1-p)</span></td>
<td style="text-align: center;"><span class="tex-math">(1-p)^2</span></td>
</tr>
</tbody>
</table>
</div>
<p>对于检验问题： <span class="tex-math tex-display">H_0 : p \le p_0 \;\leftrightarrow\; H_1 : p &gt; p_0</span> 求 UMPT。</p>
<p><strong>【解答】</strong> 先说明样本分布族是单参数指数族：样本联合概率质量函数为 <span class="tex-math tex-display">\begin{align*}
f(\bm{x}; p)
&amp;= (p^2)^{n_0}\,[2p(1 - p)]^{n_1}\,[(1 - p)^2]^{n_2} \\
&amp;= 2^{n_1} p^{2n_0 + n_1}(1 - p)^{n_1 + 2n_2} \\
&amp;= 2^{n_1}(1 - p)^{2n}\exp\!\left\{(2n_0 + n_1)\log\frac{p}{1 - p}\right\}.
\end{align*}</span> 这是单参数指数族，且 <span class="tex-math">Q(p) = \log\frac{p}{1 - p}</span> 为 <span class="tex-math">p</span> 的严格单调增函数，<span class="tex-math">T = T(\bm{X}) = 2n_0 + n_1</span>。</p>
<p>根据推论 5.4.2 给出检验的 UMPT：注意到原检验问题等价于 <span class="tex-math tex-display">H_0 : \theta \le \theta_0 \longleftrightarrow H_1 : \theta &gt; \theta_0</span> 其中 <span class="tex-math">\theta_0 = \log\frac{p_0}{1 - p_0}</span>。由推论 5.4.2 知，离散型要补上随机化常数，假设检验的 UMPT 可取为 <span class="tex-math tex-display">\phi(T) = \begin{cases}
1, &amp; T &gt; c \\
r, &amp; T = c \\
0, &amp; T &lt; c
\end{cases}</span></p>
<div class="samepage">
<p>其中常数 <span class="tex-math">c</span> 和 <span class="tex-math">r</span> 满足条件 <span class="tex-math tex-display">c = \arg\min_{c'} \left\{\mathrm{P}_{p_0}(T &gt; c) \le \alpha\right\}, \qquad r = \frac{\alpha - \mathrm{P}_{p_0}(T &gt; c)}{\mathrm{P}_{p_0}(T = c)}.</span> <span class="exam-errata">（勘误：大括号内 <span class="tex-math">c</span> 应为 <span class="tex-math">c'</span>）</span></p>
</div>
<p>确定检验函数中的常数 <span class="tex-math">c</span> 和 <span class="tex-math">r</span>：记 <span class="tex-math tex-display">p_t = \sum_{1 \le i, j \le n,\, i + j \le n,\, 2i + j = t} \frac{n!}{i!\,j!\,(n - i - j)!}\,2^i p_0^{2i + j}(1 - p_0)^{j + 2(n - i - j)},</span> <span class="exam-errata">（勘误：求和下界应为 <span class="tex-math">0 \le i, j \le n</span>，且系数 <span class="tex-math">2^i</span> 应为 <span class="tex-math">2^j</span>（对应 <span class="tex-math">n_1 = j</span> 的因子 <span class="tex-math">2^{n_1}</span>）；事实上 <span class="tex-math">T \sim B(2n, p_0)</span>，故 <span class="tex-math">p_t = \binom{2n}{t}p_0^t(1 - p_0)^{2n - t}</span>）</span></p>
<p>则 <span class="tex-math tex-display">\mathrm{P}_{p_0}(T = c) = p_c, \qquad \mathrm{P}_{p_0}(T &gt; c) = \sum_{t = c + 1}^{n} p_t.</span> <span class="exam-errata">（勘误：求和上界应为 <span class="tex-math">2n</span>（因 <span class="tex-math">T = 2n_0 + n_1</span> 的最大取值为 <span class="tex-math">2n</span>））</span></p>
</div>
