---
title: "2024 年春季学期数理统计期末试卷及参考解答"
---

# 2024 年春季学期数理统计期末试卷及参考解答

<div class="exam-links">

[试题](/math/mathematical-statistics-stat/2024-spring-final) / [答案](/math/mathematical-statistics-stat/2024-spring-final-answers) / **试题+答案** · [下载 PDF（142 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-statistics-stat/pdf/2024-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-statistics-stat/latex/2024-spring-final/2024-spring-final.tex)

</div>

## 一、（20 分）单项选择填空题（每题 2 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">X_1,\dots,X_n</span> 为来自均匀分布 <span class="tex-math">U(-\theta,\theta)</span> 的一组样本，<span class="tex-math">\theta</span> 为未知参数，则下述量为统计量的是（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">\overline{X}-\theta</span></td>
<td style="text-align: left;">(B) <span class="tex-math">\max\limits_{1\le i\le n}(X_i-\theta)-\min\limits_{1\le i\le n}(X_i-\theta)</span></td>
</tr>
<tr>
<td style="text-align: left;">(C) <span class="tex-math">\max\limits_{1\le i\le n}(X_i-\theta)</span></td>
<td style="text-align: left;">(D) <span class="tex-math">\min\limits_{1\le i\le n}(X_i-\theta)</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> (B) <span class="tex-math">\max\limits_{1\le i\le n}(X_i-\theta)-\min\limits_{1\le i\le n}(X_i-\theta)</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\hat{\theta}_n</span> 为未知参数 <span class="tex-math">\theta</span> 的一个估计量，如果 <span class="tex-math">\lim\limits_{n\to\infty}\mathsf{E}|\hat{\theta}_n-\theta|=0</span>，则 <span class="tex-math">\hat{\theta}_n</span> 为 <span class="tex-math">\theta</span> 的（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) 无偏估计</td>
<td style="text-align: left;">(B) 有效估计</td>
<td style="text-align: left;">(C) 相合估计</td>
<td style="text-align: left;">(D) 渐近正态估计</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> (C) 相合估计</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>假设样本 <span class="tex-math">X</span> 的密度为 <span class="tex-math">f_\theta(x)</span>，其中 <span class="tex-math">\theta</span> 为参数，则下列表述不正确的是（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) 固定 <span class="tex-math">x</span> 时 <span class="tex-math">f_\theta(x)</span> 为似然函数</td>
<td style="text-align: left;">(B) 固定 <span class="tex-math">\theta</span> 时 <span class="tex-math">f_\theta(x)</span> 为似然函数</td>
</tr>
<tr>
<td style="text-align: left;">(C) 固定 <span class="tex-math">\theta</span> 时 <span class="tex-math">f_\theta(x)</span> 为密度函数</td>
<td style="text-align: left;">(D) <span class="tex-math">f_\theta(x)</span> 衡量了不同 <span class="tex-math">\theta</span> 下观测到值 <span class="tex-math">x</span> 的可能性大小</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> (B) 固定 <span class="tex-math">\theta</span> 时 <span class="tex-math">f_\theta(x)</span> 为似然函数</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>一个参数 <span class="tex-math">\theta</span> 的 <span class="tex-math">95\%</span> 区间估计为 <span class="tex-math">[0.1,0.3]</span>，则下列表述正确的是（）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p>若该区间为置信区间，则表明 <span class="tex-math">\theta</span> 位于该区间的概率是 <span class="tex-math">0.95</span></p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p>该区间的边际误为 <span class="tex-math">0.2</span></p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p>对假设 <span class="tex-math">H_0:\theta=0.2 \leftrightarrow H_1:\theta\ne 0.2</span>，会在 <span class="tex-math">0.05</span> 水平下拒绝原假设</p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p>若该区间为贝叶斯可信区间，则表明 <span class="tex-math">\theta</span> 位于该区间的概率是 <span class="tex-math">0.95</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> (D) 若该区间为贝叶斯可信区间，则表明 <span class="tex-math">\theta</span> 位于该区间的概率是 <span class="tex-math">0.95</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>下列表述错误的是（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) 矩估计量一般不唯一</td>
<td style="text-align: left;">(B) 无偏估计总是优于有偏估计</td>
</tr>
<tr>
<td style="text-align: left;">(C) 相合性是一个估计量的基本性质</td>
<td style="text-align: left;">(D) 最大似然估计可以不存在</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> (B) 无偏估计总是优于有偏估计</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>若 <span class="tex-math">\delta(X)</span> 是一个损失下的 Bayes 法则，则下列表述正确的是（）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p><span class="tex-math">\delta(X)</span> 的贝叶斯风险不超过 Minimax 风险</p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p><span class="tex-math">\delta(X)</span> 不可能是一个 Minimax 法则</p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p><span class="tex-math">\delta(X)</span> 是可容许的</p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p><span class="tex-math">\delta(X)</span> 的风险为常数</p>
</dd>
</dl>
<p><strong>【解答】</strong> (A) <span class="tex-math">\delta(X)</span> 的贝叶斯风险不超过 Minimax 风险</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>下述对一个显著性检验方法的描述错误的是（）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p>原假设与对立假设地位不均等，原假设被保护起来</p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p><span class="tex-math">p</span> 值越显著表明原假设成立的依据越强烈</p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p>在一个检验结果是不能拒绝零假设时，检验只可能会犯第二类错误</p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p>双边假设的接受域等价于参数的置信区间</p>
</dd>
</dl>
<p><strong>【解答】</strong> (B) <span class="tex-math">p</span> 值越显著表明原假设成立的依据越强烈</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设 <span class="tex-math">X_1,\dots,X_n</span> 为来自正态总体 <span class="tex-math">N(\mu,1)</span> 的简单样本，考虑假设检验问题 <span class="tex-math">H_0:\mu=0 \leftrightarrow H_1:\mu=0.5</span>。如果要求检验的第一类和第二类错误均不超过 <span class="tex-math">\alpha\ (0&lt;\alpha&lt;1)</span>，则样本量 <span class="tex-math">n</span> 应满足 <span class="blank"></span>（结果用分位数表示）。</p>
<p><strong>【解答】</strong> <span class="tex-math">n\ge\lceil 16u_\alpha^2\rceil</span>。</p>
<p>解析：两点假设的拒绝域形如 <span class="tex-math">R=\{\bm{X}:\overline{X}&gt;c\}</span>。按要求 <span class="tex-math tex-display">\begin{align*}
\alpha &amp;\ge \mathsf{P}(\bm{X}\in R\mid H_0) = \mathsf{P}_{\mu=0}(\overline{X}&gt;c) = 1-\Phi(\sqrt{n}c), \\
\alpha &amp;\ge \mathsf{P}(\bm{X}\notin R\mid H_1) = \mathsf{P}_{\mu=0.5}(\overline{X}\le c) = \Phi(\sqrt{n}(c-0.5)).
\end{align*}</span> 于是我们有 <span class="tex-math tex-display">\begin{cases}
\sqrt{n}c \ge u_\alpha, \\
\sqrt{n}(c-0.5) \le -u_\alpha,
\end{cases}
\implies 0.5\sqrt{n} \ge 2u_\alpha, \implies n \ge \lceil 16u_\alpha^2 \rceil.</span></p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>设某种产品的质量等级可以划分为“优”、“合格”和“不合格”，为了判断生产此产品的三家工厂的产品是否有差异，使用拟合优度检验方法时的原假设为 <span class="blank"></span>，渐近卡方分布的自由度为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 三家工厂生产的产品质量无差异；<span class="tex-math">4</span>。</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>设 <span class="tex-math">X_1,\dots,X_n</span> 为来自均匀分布 <span class="tex-math">U(0,\theta),\ \theta&gt;0</span> 的一组简单样本，<span class="tex-math">\theta</span> 的先验密度为 <span class="tex-math">\pi(\theta)=1/(2\theta^2),\ \theta\ge 1/2</span>。考虑假设检验问题 <span class="tex-math">H_0:\theta\le 1 \leftrightarrow H_1:\theta&gt;1</span>，则其 Bayes 因子 <span class="tex-math">\mathrm{BF}_{01}</span> 为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">[(x_{(n)}\vee 0.5)^{-n-1}-1]\vee 0</span>。</p>
<p>解析：样本联合密度与先验分别为 <span class="tex-math tex-display">f(\bm{x}\mid\theta) = \theta^{-n}\cdot I(0&lt;x_{(n)}&lt;\theta), \qquad \pi(\theta) = 0.5\theta^{-2}\cdot I(\theta\ge 0.5).</span> 因此 <span class="tex-math">\theta</span> 的后验密度为 <span class="tex-math tex-display">\pi(\theta\mid\bm{x}) \propto \theta^{-n-2}\cdot I(\theta &gt; x_{(n)}\vee 0.5).</span> 归一化后可得后验密度，进而求得后验分布函数为 <span class="tex-math tex-display">\Pi(\theta\mid\bm{x}) =
\begin{cases}
1 - \left(\dfrac{\theta_*}{\theta}\right)^{n+1}, &amp; \theta \ge \theta_*, \\[8pt]
0, &amp; \theta &lt; \theta_*,
\end{cases}</span> 其中 <span class="tex-math">\theta_* = x_{(n)}\vee 0.5</span>。于是当 <span class="tex-math">\theta_*&lt;1</span>，即 <span class="tex-math">x_{(n)}&lt;1</span> 时， <span class="tex-math tex-display">\alpha_0 = \mathsf{P}(\theta\le 1\mid\bm{x}) = \Pi(1\mid\bm{x}) = 1-\theta_*^{n+1}, \qquad \alpha_1 = 1-\alpha_0 = \theta_*^{n+1}.</span> 当 <span class="tex-math">\theta_*\ge 1</span>，即 <span class="tex-math">x_{(n)}\ge 1</span> 时，<span class="tex-math">\alpha_0=0,\ \alpha_1=1</span>。又因为 <span class="tex-math">\pi_0=\mathsf{P}(\theta\le 1)=0.5,\ \pi_1=\mathsf{P}(\theta&gt;1)=0.5</span>，所以贝叶斯因子为 <span class="tex-math tex-display">\mathrm{BF}_{01} = \frac{\alpha_0/\alpha_1}{\pi_0/\pi_1} =
\begin{cases}
\theta_*^{-n-1}-1, &amp; \theta_*&lt;1, \\
0, &amp; \theta_*\ge 1
\end{cases}
= [(x_{(n)}\vee 0.5)^{-n-1}-1]\vee 0.</span></p>
</dd>
</dl>
</div>

## 二、（20 分）

<div class="exam-body" v-pre>
<p>设从总体</p>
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
<td style="text-align: center;"><span class="tex-math">\mathsf{P}</span></td>
<td style="text-align: center;"><span class="tex-math">p_1</span></td>
<td style="text-align: center;"><span class="tex-math">p_2</span></td>
<td style="text-align: center;"><span class="tex-math">p_3</span></td>
</tr>
</tbody>
</table>
</div>
<p>（其中 <span class="tex-math">0&lt;p_1,p_2,p_3&lt;1,\ p_1+p_2+p_3=1</span> 为未知参数）中抽取的一个简单样本 <span class="tex-math">X_1,\dots,X_n</span>，试</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">p_1-p_2</span> 的最大似然估计，并证明其为最小方差无偏估计。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求检验问题 <span class="tex-math">H_0:p_1=p_2 \leftrightarrow H_1:p_1\ne p_2</span> 的一个（渐近）水平 <span class="tex-math">\alpha</span> 检验。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>最大似然估计：</strong>似然函数 <span class="tex-math tex-display">L(p_1,p_2;\bm{x}) = p_1^{n_0} p_2^{n_1} (1-p_1-p_2)^{n-n_0-n_1},</span> 其中 <span class="tex-math">n_i=\sum_{j=1}^n I(X_j=i),\ i=0,1</span>。由对数似然方程 <span class="tex-math tex-display">\begin{cases}
\dfrac{\partial l(p_1,p_2;\bm{x})}{\partial p_1} = \dfrac{n_0}{p_1} - \dfrac{n-n_0-n_1}{1-p_1-p_2} = 0, \\[10pt]
\dfrac{\partial l(p_1,p_2;\bm{x})}{\partial p_2} = \dfrac{n_1}{p_2} - \dfrac{n-n_0-n_1}{1-p_1-p_2} = 0,
\end{cases}</span> 解得 <span class="tex-math">p_1,p_2</span> 的最大似然估计分别为 <span class="tex-math tex-display">\hat{p}_1 = \frac{n_0}{n}, \qquad \hat{p}_2 = \frac{n_1}{n}.</span> 进一步由最大似然估计的不变性可知 <span class="tex-math">p_1-p_2</span> 的最大似然估计为 <span class="tex-math">\hat{p}_1-\hat{p}_2=(n_0-n_1)/n</span>。</p>
<p><strong>最小方差无偏估计：</strong>将样本联合密度函数写成指数族形式如下 <span class="tex-math tex-display">f(\bm{x};p_1,p_2) = \exp\left\{n_0\log\frac{p_1}{1-p_1-p_2} + n_1\log\frac{p_2}{1-p_1-p_2}\right\}\cdot(1-p_1-p_2)^n.</span> 令 <span class="tex-math">\eta_1=\log\frac{p_1}{1-p_1-p_2},\ \eta_2=\log\frac{p_2}{1-p_1-p_2}</span>，于是自然参数空间 <span class="tex-math">\Theta^*=\{(\eta_1,\eta_2):-\infty&lt;\eta_1&lt;\infty,\ -\infty&lt;\eta_2&lt;\infty\}</span> 有内点，因此 <span class="tex-math">(n_0,n_1)</span> 是 <span class="tex-math">(p_1,p_2)</span> 的充分完全统计量。又注意到 <span class="tex-math">\hat{p}_1</span> 和 <span class="tex-math">\hat{p}_2</span> 分别是 <span class="tex-math">p_1</span> 和 <span class="tex-math">p_2</span> 的无偏估计，因此由 Lehmann-Scheffé 定理知 <span class="tex-math">p_1-p_2</span> 的最大似然估计是最小方差无偏估计。</p>
<p><strong>检验问题的（渐近）水平 <span class="tex-math">\alpha</span> 检验：</strong>（法一：拟合优度检验）取检验统计量为 <span class="tex-math tex-display">K(\bm{X}) = \sum_{r=1}^3 \frac{(n_{r-1}-n\hat{p}_r)^2}{n\hat{p}_r} \xrightarrow{H_0} \chi_{3-1-1}^2,</span> 其中 <span class="tex-math">\hat{p}_r</span> 为 <span class="tex-math">H_0</span> 下的极大似然估计。注意到当 <span class="tex-math">p_1=p_2=p</span> 时，样本的似然函数为 <span class="tex-math tex-display">L(p;\bm{x}) = p^{n_0+n_1}(1-2p)^{n_2}.</span> 由对数似然方程可得 <span class="tex-math">\hat{p}=(n_0+n_1)/(2n)</span>。代入检验统计量表达式得 <span class="tex-math tex-display">K(\bm{X}) = \frac{(n_0-n_1)^2}{n_0+n_1}.</span> 因此检验问题渐近水平 <span class="tex-math">\alpha</span> 检验为 <span class="tex-math tex-display">\phi(\bm{X}) =
\begin{cases}
1, &amp; \text{当}\; (n_0-n_1)^2 &gt; (n_0+n_1)\chi_1^2(\alpha), \\
0, &amp; \text{当}\; (n_0-n_1)^2 \le (n_0+n_1)\chi_1^2(\alpha).
\end{cases}</span></p>
<p>（法二：似然比检验）注意到似然比 <span class="tex-math tex-display">\lambda(\bm{X}) = \frac{\sup_{\theta\in\Theta} L(\theta)}{\sup_{\theta\in\Theta_0} L(\theta)} = \frac{\hat{p}_1^{n_0}\hat{p}_2^{n_1}(1-\hat{p}_1-\hat{p}_2)^{n_2}}{\hat{p}^{(n_0+n_1)}(1-2\hat{p})^{n_2}}.</span> 在大样本下，我们有 <span class="tex-math">2\log\lambda(\bm{X}) \xrightarrow{H_0} \chi_1^2</span>。代入检验统计量表达式得 <span class="tex-math tex-display">2\log\lambda(\bm{X}) = 2\log\frac{(n_0/n)^{n_0}\cdot(n_1/n)^{n_1}}{(n_0+n_1)^{n_0+n_1}/(2n)^{n_0+n_1}} = 2n_0\log\frac{2n_0}{n_0+n_1} + 2n_1\log\frac{2n_1}{n_0+n_1}.</span> 因此检验问题渐近水平 <span class="tex-math">\alpha</span> 检验为 <span class="tex-math tex-display">\phi(\bm{X}) =
\begin{cases}
1, &amp; \text{当}\; 2n_0\log\dfrac{2n_0}{n_0+n_1} + 2n_1\log\dfrac{2n_1}{n_0+n_1} &gt; \chi_1^2(\alpha), \\[10pt]
0, &amp; \text{当}\; 2n_0\log\dfrac{2n_0}{n_0+n_1} + 2n_1\log\dfrac{2n_1}{n_0+n_1} \le \chi_1^2(\alpha).
\end{cases}</span></p>
<p>（法三：利用渐近正态检验）注意到 <span class="tex-math tex-display">\hat{p}_1-\hat{p}_2 = \frac{n_0-n_1}{n} = \frac{1}{n}\sum_{j=1}^n [I(X_j=0)-I(X_j=1)]</span> 是独立随机变量之平均，于是由中心极限定理知 <span class="tex-math tex-display">\frac{\sqrt{n}\bigl(\hat{p}_1-\hat{p}_2-\mathsf{E}[I(X_1=0)-I(X_1=1)]\bigr)}{\sqrt{\mathsf{Var}[I(X_1=0)-I(X_1=1)]}} \xrightarrow{d} N(0,1),</span> 其中 <span class="tex-math">\mathsf{E}[I(X_1=0)-I(X_1=1)]=p_1-p_2</span>，<span class="tex-math">\mathsf{Var}[I(X_1=0)-I(X_1=1)]=p_1+p_2-(p_1-p_2)^2</span>。结合 Slutsky 定理，因此考虑取检验统计量为 <span class="tex-math tex-display">U(\bm{X}) = \frac{\sqrt{n}(\hat{p}_1-\hat{p}_2)}{\sqrt{\hat{p}_1+\hat{p}_2-(\hat{p}_1-\hat{p}_2)^2}}.</span> 在 <span class="tex-math">H_0</span> 下，我们有 <span class="tex-math">U(\bm{X}) \xrightarrow{d} N(0,1)</span>。于是检验问题渐近水平 <span class="tex-math">\alpha</span> 检验为 <span class="tex-math tex-display">\phi(\bm{X}) =
\begin{cases}
1, &amp; \text{当}\; |U(\bm{X})| &gt; u_{\alpha/2}, \\
0, &amp; \text{当}\; |U(\bm{X})| \le u_{\alpha/2}.
\end{cases}</span></p>
<p>（法四：利用 Wald 检验）记 <span class="tex-math">\bm{\theta}=(p_1,p_2)^\top,\ \hat{\bm{\theta}}=(\hat{p}_1,\hat{p}_2)^\top</span>，于是由中心极限定理有 <span class="tex-math tex-display">\sqrt{n}(\hat{\bm{\theta}}-\bm{\theta}) \xrightarrow{d} N\bigl(0,\bm{I}^{-1}(\bm{\theta})\bigr),</span> 其中 Fisher 信息阵为 <span class="tex-math tex-display">\bm{I}(\bm{\theta}) =
\begin{pmatrix}
p_1^{-1}+p_3^{-1} &amp; p_3^{-1} \\
p_3^{-1} &amp; p_2^{-1}+p_3^{-1}
\end{pmatrix}.</span> 注意 <span class="tex-math">h(\bm{\theta})=p_1-p_2,\ \bm{B}=\partial h/\partial\bm{\theta}=(1,-1)</span>，因此取检验统计量为 <span class="tex-math tex-display">W_n = n h(\hat{\bm{\theta}})\left[\bm{B}(\hat{\bm{\theta}})\bm{I}^{-1}(\hat{\bm{\theta}})\bm{B}^\top(\hat{\bm{\theta}})\right]^{-1} h(\hat{\bm{\theta}}) = \frac{n(\hat{p}_1-\hat{p}_2)^2}{\hat{p}_1+\hat{p}_2-(\hat{p}_1-\hat{p}_2)^2}.</span> 在 <span class="tex-math">H_0</span> 下，我们有 <span class="tex-math">W_n \xrightarrow{d} \chi_1^2</span>。于是检验问题渐近水平 <span class="tex-math">\alpha</span> 检验为 <span class="tex-math tex-display">\phi(\bm{X}) =
\begin{cases}
1, &amp; \text{当}\; W_n &gt; \chi_1^2(\alpha), \\
0, &amp; \text{当}\; W_n \le \chi_1^2(\alpha).
\end{cases}</span></p>
</div>

## 三、（30 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">X_1,\dots,X_n\ \mathrm{i.i.d.}\sim N(\mu,1)</span>，其中 <span class="tex-math">\mu</span> 为参数。对水平 <span class="tex-math">\alpha</span>，试</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathsf{P}(X_1&gt;0)</span> 的最大似然估计，并求其渐近方差。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明检验问题 <span class="tex-math">H_0:\mu=\mu_0 \leftrightarrow H_1:\mu\ne\mu_0</span> 不存在 UMPT，其中 <span class="tex-math">\mu_0</span> 为一已知数。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若参数 <span class="tex-math">\mu</span> 在 <span class="tex-math">\mu=\mu_0</span> 上的先验概率为 <span class="tex-math">0.6</span>，在 <span class="tex-math">\mu\ne\mu_0</span> 上的先验分布为 <span class="tex-math">N(\mu_0,4)</span>，损失函数取为 0-1 损失，求 (2) 中的假设检验问题的 Bayes 决策。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>最大似然估计及其渐近方差：</strong>似然函数 <span class="tex-math tex-display">\begin{align*}
L(\mu;\bm{x}) &amp;= (2\pi)^{-\frac{n}{2}}\exp\left\{-\frac{1}{2}\sum_{i=1}^n (x_i-\mu)^2\right\} \\
&amp;= (2\pi)^{-\frac{n}{2}}\exp\left\{-\frac{1}{2}\sum_{i=1}^n (x_i-\overline{x})^2 - \frac{n(\mu-\overline{x})^2}{2}\right\}.
\end{align*}</span> 因此 <span class="tex-math">\mu</span> 的最大似然估计为 <span class="tex-math">\hat{\mu}=\overline{X}</span>。由最大似然估计的不变性可知，<span class="tex-math">p=\mathsf{P}(X_1&gt;0)=\Phi(\mu)</span> 的最大似然估计为 <span class="tex-math">\hat{p}=\Phi(\hat{\mu})=\Phi(\overline{X})</span>。注意到 <span class="tex-math">\overline{X}\sim N(\mu,1/n)</span>，由 Delta 方法可知 <span class="tex-math">\hat{p}</span> 的渐近方差为 <span class="tex-math tex-display">[\phi(\mu)]^2\cdot\frac{1}{n} = \frac{\exp\{-\mu^2\}}{2n\pi}.</span></p>
<p><strong>双边假设不存在 UMPT：</strong>首先注意到正态分布族（方差已知，均值为未知参数）关于 <span class="tex-math">T=\overline{X}</span> 是单调似然比族。因而对检验问题 <span class="tex-math">H_0:\mu=\mu_0 \leftrightarrow H_1':\mu&gt;\mu_0</span>，存在 UMPT 形如 <span class="tex-math tex-display">\phi_1(\bm{x}) =
\begin{cases}
1, &amp; \text{当}\; \overline{x} &gt; \mu_0 + u_\alpha/\sqrt{n}, \\
0, &amp; \text{其他}.
\end{cases}</span> 对检验问题 <span class="tex-math">H_0:\mu=\mu_0 \leftrightarrow H_1'':\mu&lt;\mu_0</span>，存在 UMPT 形如 <span class="tex-math tex-display">\phi_2(\bm{x}) =
\begin{cases}
1, &amp; \text{当}\; \overline{x} &lt; \mu_0 - u_\alpha/\sqrt{n}, \\
0, &amp; \text{其他}.
\end{cases}</span> 显然 <span class="tex-math">\phi_1</span> 和 <span class="tex-math">\phi_2</span> 都是检验问题 <span class="tex-math">H_0\leftrightarrow H_1</span> 的水平 <span class="tex-math">\alpha</span> 检验。假设检验问题 <span class="tex-math">H_0\leftrightarrow H_1</span> 的 UMPT 存在，令其为 <span class="tex-math">\phi_0</span>。对固定 <span class="tex-math">\mu_1&gt;\mu_0</span> 和 <span class="tex-math">\mu_2&lt;\mu_0</span>，检验 <span class="tex-math">\phi_0</span> 也是简单假设 <span class="tex-math">H_0:\mu=\mu_0 \leftrightarrow K_1:\mu=\mu_1</span> 和 <span class="tex-math">H_0:\mu=\mu_0 \leftrightarrow K_2:\mu=\mu_2</span> 的 UMPT。因此由 Neyman-Pearson 引理可知 <span class="tex-math">\phi_0</span> 有形式 <span class="tex-math tex-display">\begin{align*}
\phi_0(\bm{x}) &amp;=
\begin{cases}
1, &amp; \text{当}\; f(\bm{x};\mu_1) &gt; k_1 f(\bm{x};\mu_0), \\
0, &amp; \text{当}\; f(\bm{x};\mu_1) \le k_1 f(\bm{x};\mu_0),
\end{cases} \\[4pt]
\phi_0(\bm{x}) &amp;=
\begin{cases}
1, &amp; \text{当}\; f(\bm{x};\mu_2) &gt; k_2 f(\bm{x};\mu_0), \\
0, &amp; \text{当}\; f(\bm{x};\mu_2) \le k_2 f(\bm{x};\mu_0).
\end{cases}
\end{align*}</span> （法一）考虑 <span class="tex-math">\bm{x}\in\{\bm{x}:\phi_0(\bm{x})=1\}</span>，由单调似然比的性质可知</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>如果 <span class="tex-math">T(\bm{y})&gt;T(\bm{x})</span>，则由第一个检验形式知 <span class="tex-math">\phi_0(\bm{y})=1</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>如果 <span class="tex-math">T(\bm{y})&lt;T(\bm{x})</span>，则由第二个检验形式知 <span class="tex-math">\phi_0(\bm{y})=1</span>。</p>
</dd>
</dl>
<p>于是要么 <span class="tex-math">\phi_0(\bm{y})=1</span> 对所有 <span class="tex-math">\bm{y}</span> 成立，要么 <span class="tex-math">\phi_0(\bm{x})\ne 1</span> 对所有 <span class="tex-math">\bm{x}</span> 成立。这时 <span class="tex-math">\phi_0</span> 的功效比 <span class="tex-math">\phi_1</span> 和 <span class="tex-math">\phi_2</span> 在各自的检验问题 <span class="tex-math">H_0\leftrightarrow K_1</span> 和 <span class="tex-math">H_0\leftrightarrow K_2</span> 都要小，导出矛盾。（法二）由唯一性可知，在 <span class="tex-math">\mu_1&gt;\mu_0</span> 上，<span class="tex-math">\phi_0=\phi_1,\ \mathrm{a.e.}</span>；在 <span class="tex-math">\mu_2&lt;\mu_0</span> 上，<span class="tex-math">\phi_0=\phi_2,\ \mathrm{a.e.}</span>。由 <span class="tex-math">\phi_1</span> 和 <span class="tex-math">\phi_2</span> 的形式知这不可能成立。</p>
<p><strong>假设检验问题中的 Bayes 决策：</strong>由题意知两个假设的后验概率分别为 <span class="tex-math tex-display">\alpha_0 = \mathsf{P}(\mu=\mu_0\mid\bm{x}) = \frac{\pi_0 f(\bm{x}\mid\mu_0)}{m(\bm{x})}, \qquad \alpha_1 = \mathsf{P}(\mu\ne\mu_0\mid\bm{x}) = \frac{\pi_1 m_1(\bm{x})}{m(\bm{x})},</span> 或者直接注意到简单假设对复杂假设的贝叶斯因子有形式 <span class="tex-math tex-display">\mathrm{BF}_{01}(\bm{x}) = \frac{f(\bm{x}\mid\mu_0)}{m_1(\bm{x})}, \implies \frac{\alpha_0}{\alpha_1} = \frac{\pi_0 f(\bm{x}\mid\mu_0)}{\pi_1 m_1(\bm{x})},</span> 其中 <span class="tex-math">m(\bm{x})=\pi_0 f(\bm{x}\mid\mu_0)+\pi_1 m_1(\bm{x})</span>，<span class="tex-math">m_1(\bm{x})=\int_{\mu\ne\mu_0} f(\bm{x}\mid\mu)\pi(\mu)\,\mathrm{d}\mu</span>。下面计算 <span class="tex-math">m_1(\bm{x})</span> 如下 <span class="tex-math tex-display">\begin{align*}
m_1(\bm{x}) &amp;= \int_{\mu\ne\mu_0} f(\bm{x}\mid\mu)\pi(\mu)\,\mathrm{d}\mu \\
&amp;= \int_{\mu\ne\mu_0} (2\pi)^{-\frac{n}{2}}\exp\left\{-\frac{1}{2}\sum_{i=1}^n (x_i-\overline{x})^2 - \frac{n(\mu-\overline{x})^2}{2}\right\} \\
&amp;\qquad \cdot (8\pi)^{-\frac{1}{2}}\exp\left\{-\frac{(\mu-\mu_0)^2}{8}\right\}\,\mathrm{d}\mu \\
&amp;= \frac{(2\pi)^{-\frac{n+1}{2}}}{2}\exp\left\{-\frac{(n-1)s^2}{2}\right\}\int_{\mu\ne\mu_0}\exp\left\{-\frac{A\mu^2-2B\mu+C}{2}\right\}\,\mathrm{d}\mu \\
&amp;= \frac{(2\pi)^{-\frac{n+1}{2}}}{2}\exp\left\{-\frac{(n-1)s^2}{2}\right\}\cdot(2\pi/A)^{\frac{1}{2}}\exp\left\{-\frac{1}{2}\left(C-\frac{B^2}{A}\right)\right\} \\
&amp;= \frac{(2\pi)^{-\frac{n}{2}}}{\sqrt{4n+1}}\exp\left\{-\frac{(n-1)s^2}{2}-\frac{n(\overline{x}-\mu_0)^2}{2(4n+1)}\right\},
\end{align*}</span> 其中 <span class="tex-math">A=n+\frac{1}{4},\ B=n\overline{x}+\frac{\mu_0}{4},\ C=n\overline{x}^2+\frac{\mu_0^2}{4}</span>。因此 <span class="tex-math tex-display">\begin{align*}
\frac{\alpha_0}{\alpha_1} &amp;= \frac{0.6(2\pi)^{-\frac{n}{2}}\exp\left\{-\frac{(n-1)s^2}{2}-\frac{n(\overline{x}-\mu_0)^2}{2}\right\}}{0.4\frac{(2\pi)^{-\frac{n}{2}}}{\sqrt{4n+1}}\exp\left\{-\frac{(n-1)s^2}{2}-\frac{n(\overline{x}-\mu_0)^2}{2(4n+1)}\right\}} \\
&amp;= \frac{3\sqrt{4n+1}}{2}\exp\left\{-\frac{2n^2(\overline{x}-\mu_0)^2}{4n+1}\right\}.
\end{align*}</span> 在 0-1 损失下，该检验问题的贝叶斯决策为 <span class="tex-math tex-display">\delta(\bm{x}) =
\begin{cases}
a_0, &amp; \text{当}\; (\overline{x}-\mu_0)^2 \le \dfrac{4n+1}{2n^2}\log\dfrac{3\sqrt{4n+1}}{2}, \\[8pt]
a_1, &amp; \text{其他},
\end{cases}</span> 其中 <span class="tex-math">a_0</span> 表示接受假设 <span class="tex-math">H_0</span>，<span class="tex-math">a_1</span> 表示接受假设 <span class="tex-math">H_1</span>。</p>
</div>

## 四、（30 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">X_1,\dots,X_m\ \mathrm{i.i.d.}\sim \mathit{Exp}(\lambda_1)</span>（期望是 <span class="tex-math">1/\lambda_1</span> 的指数分布），<span class="tex-math">Y_1,\dots,Y_n\ \mathrm{i.i.d.}\sim \mathit{Exp}(\lambda_2)</span>，且样本 <span class="tex-math">X_1,\dots,X_m</span> 和 <span class="tex-math">Y_1,\dots,Y_n</span> 独立，其中 <span class="tex-math">\lambda_1,\lambda_2</span> 为正参数。记 <span class="tex-math">\overline{X}</span> 和 <span class="tex-math">\overline{Y}</span> 分别为两组样本的样本均值。试</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathsf{E}[(X_1-Y_1)^2\mid\overline{X},\overline{Y}]</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\lambda_1/\lambda_2</span> 的置信系数为 <span class="tex-math">1-\alpha</span> 的置信区间。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求检验问题 <span class="tex-math">H_0:\lambda_1=c\lambda_2 \leftrightarrow H_1:\lambda_1\ne c\lambda_2</span> 的水平 <span class="tex-math">\alpha</span> 似然比检验。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>条件期望：</strong>（法一）由指数分布的性质知 <span class="tex-math tex-display">\mathsf{E}[(X_1-Y_1)^2] = \mathsf{E}(X_1^2) - 2\mathsf{E}(X_1 Y_1) + \mathsf{E}(Y_1^2) = \frac{2}{\lambda_1^2} - \frac{2}{\lambda_1\lambda_2} + \frac{2}{\lambda_2^2}.</span> 注意到 <span class="tex-math">(\overline{X},\overline{Y})</span> 是 <span class="tex-math">(\lambda_1,\lambda_2)</span> 的充分完全统计量，由 UMVUE 的唯一性可知 <span class="tex-math tex-display">\mathsf{E}[(X_1-Y_1)^2\mid\overline{X},\overline{Y}] = \left(\frac{2}{\lambda_1^2}-\frac{2}{\lambda_1\lambda_2}+\frac{2}{\lambda_2^2}\right)_{\mathrm{UMVUE}}.</span> 显然地，我们有 <span class="tex-math tex-display">\mathsf{E}(\overline{X}^2) = \mathsf{Var}(\overline{X}) + [\mathsf{E}(\overline{X})]^2 = \frac{m+1}{m\lambda_1^2}, \qquad \mathsf{E}(\overline{Y}^2) = \mathsf{Var}(\overline{Y}) + [\mathsf{E}(\overline{Y})]^2 = \frac{n+1}{n\lambda_2^2}.</span> 因此 <span class="tex-math tex-display">\mathsf{E}[(X_1-Y_1)^2\mid\overline{X},\overline{Y}] = \frac{2m\overline{X}^2}{m+1} - 2\overline{X}\overline{Y} + \frac{2n\overline{Y}^2}{n+1}.</span></p>
<p>（法二）由条件期望的线性性及独立性可知 <span class="tex-math tex-display">\mathsf{E}[(X_1-Y_1)^2\mid\overline{X},\overline{Y}] = \mathsf{E}(X_1^2\mid\overline{X}) - 2\mathsf{E}(X_1 Y_1\mid\overline{X},\overline{Y}) + \mathsf{E}(Y_1^2\mid\overline{Y}).</span> 注意到 <span class="tex-math">X_1/(m\overline{X})\sim \mathrm{Be}(1,m-1)</span>，<span class="tex-math">Y_1/(n\overline{Y})\sim \mathrm{Be}(1,n-1)</span>，且 <span class="tex-math">(\overline{X},\overline{Y})</span> 是 <span class="tex-math">(\lambda_1,\lambda_2)</span> 的充分完全统计量，由 Basu 定理可知 <span class="tex-math tex-display">\begin{align*}
\mathsf{E}(X_1^2\mid\overline{X}) &amp;= \overline{X}^2\cdot\mathsf{E}\left(\frac{X_1^2}{\overline{X}^2}\;\middle|\;\overline{X}\right) = \overline{X}^2\cdot\mathsf{E}\left(\frac{X_1^2}{\overline{X}^2}\right), \\
\mathsf{E}(Y_1^2\mid\overline{Y}) &amp;= \overline{Y}^2\cdot\mathsf{E}\left(\frac{Y_1^2}{\overline{Y}^2}\right), \\
\mathsf{E}(X_1 Y_1\mid\overline{X},\overline{Y}) &amp;= \overline{X}\overline{Y}\mathsf{E}\left(\frac{X_1}{\overline{X}}\cdot\frac{Y_1}{\overline{Y}}\;\middle|\;\overline{X},\overline{Y}\right) = \overline{X}\overline{Y}\mathsf{E}\left(\frac{X_1}{\overline{X}}\right)\cdot\mathsf{E}\left(\frac{Y_1}{\overline{Y}}\right).
\end{align*}</span> 由贝塔分布性质知 <span class="tex-math tex-display">\mathsf{E}\left(\frac{X_1}{m\overline{X}}\right) = \frac{1}{m}, \quad \mathsf{E}\left(\frac{X_1^2}{m^2\overline{X}^2}\right) = \frac{2}{m(m+1)}, \quad \mathsf{E}\left(\frac{Y_1}{n\overline{Y}}\right) = \frac{1}{n}, \quad \mathsf{E}\left(\frac{Y_1^2}{n^2\overline{Y}^2}\right) = \frac{2}{n(n+1)}.</span> 于是代入可得 <span class="tex-math tex-display">\mathsf{E}[(X_1-Y_1)^2\mid\overline{X},\overline{Y}] = \frac{2m\overline{X}^2}{m+1} - 2\overline{X}\overline{Y} + \frac{2n\overline{Y}^2}{n+1}.</span></p>
<p><strong>置信区间：</strong>注意 <span class="tex-math">2m\lambda_1\overline{X}\sim\chi_{2m}^2,\ 2n\lambda_2\overline{Y}\sim\chi_{2n}^2</span>，取枢轴变量为 <span class="tex-math tex-display">\frac{\lambda_1\overline{X}}{\lambda_2\overline{Y}} \sim F_{2m,2n}.</span> 由 <span class="tex-math">\mathsf{P}\!\left(F_{2m,2n}(1-\alpha/2)\le\frac{\lambda_1\overline{X}}{\lambda_2\overline{Y}}\le F_{2m,2n}(\alpha/2)\right)=1-\alpha</span>，反解得到 <span class="tex-math">\lambda_1/\lambda_2</span> 的置信系数为 <span class="tex-math">1-\alpha</span> 的置信区间为 <span class="tex-math tex-display">\left[F_{2m,2n}(1-\alpha/2)\cdot\frac{\overline{Y}}{\overline{X}},\; F_{2m,2n}(\alpha/2)\cdot\frac{\overline{Y}}{\overline{X}}\right].</span></p>
<p><strong>似然比检验：</strong>似然函数 <span class="tex-math tex-display">L(\lambda_1,\lambda_2;\bm{x},\bm{y}) = \lambda_1^m\exp\left\{-\lambda_1\sum_{i=1}^m x_i\right\}\cdot\lambda_2^n\exp\left\{-\lambda_2\sum_{j=1}^n y_j\right\}.</span> 由似然比检验的思想，取检验统计量为 <span class="tex-math tex-display">\Lambda(\bm{x},\bm{y}) = \frac{\sup_{\lambda_1&gt;0,\lambda_2&gt;0} L(\lambda_1,\lambda_2;\bm{x},\bm{y})}{\sup_{\lambda_1/\lambda_2=c} L(\lambda_1,\lambda_2;\bm{x},\bm{y})}.</span> 注意到全空间下 <span class="tex-math">\hat{\lambda}_1=1/\overline{X},\ \hat{\lambda}_2=1/\overline{Y}</span>。在原假设空间下，记 <span class="tex-math">\lambda_1=c\lambda,\ \lambda_2=\lambda</span>，考虑 <span class="tex-math">\lambda</span> 的似然函数为 <span class="tex-math tex-display">L(\lambda;\bm{x},\bm{y}) = c^m\lambda^{m+n}\exp\{-\lambda(cm\overline{x}+n\overline{y})\}.</span> 此时最大似然估计 <span class="tex-math">\hat{\lambda}=(m+n)/(cm\overline{x}+n\overline{y})</span>。于是似然比可化简为 <span class="tex-math tex-display">\begin{aligned}
\Lambda(\bm{x},\bm{y}) = \frac{L(\hat{\lambda}_1,\hat{\lambda}_2;\bm{x},\bm{y})}{L(c\hat{\lambda},\hat{\lambda};\bm{x},\bm{y})}
&amp;= \frac{(cm\overline{x}+n\overline{y})^{m+n}}{c^m(m+n)^{m+n}\overline{x}^m\cdot\overline{y}^n} \\
&amp;= \frac{1}{(m+n)^{m+n}}\left(m+n\frac{\overline{y}}{c\overline{x}}\right)^m\left(n+m\frac{c\overline{x}}{\overline{y}}\right)^n \\
&amp;\triangleq \frac{1}{(m+n)^{m+n}}\left(m+nF^{-1}\right)^m\left(n+mF\right)^n,
\end{aligned}</span> 其中 <span class="tex-math">F:=F(\bm{x},\bm{y})=c\overline{x}/\overline{y}</span>。注意到 <span class="tex-math">\Lambda</span> 关于 <span class="tex-math">F</span> 先递减后递增，因此检验的拒绝域的形式为 <span class="tex-math tex-display">R = \{(\bm{X},\bm{Y}): F(\bm{X},\bm{Y})&lt;c_1\;\text{或}\; F(\bm{X},\bm{Y})&gt;c_2\}.</span> 注意到 <span class="tex-math">2m\lambda_1\overline{X}\sim\chi_{2m}^2,\ 2n\lambda_2\overline{Y}\sim\chi_{2n}^2</span>，所以在 <span class="tex-math">H_0</span> 下， <span class="tex-math tex-display">F(\bm{X},\bm{Y}) = \frac{c\overline{X}}{\overline{Y}} \sim F_{2m,2n}.</span> 由显著性水平 <span class="tex-math">\alpha</span> 要求知 <span class="tex-math">c_1=F_{2m,2n}(1-\alpha/2),\ c_2=F_{2m,2n}(\alpha/2)</span>。</p>
</div>
