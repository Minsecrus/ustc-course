---
title: "2024 年春季学期数理统计期末试卷"
---

# 2024 年春季学期数理统计期末试卷

<div class="exam-links">

**试题** / [答案](/math/mathematical-statistics-stat/2024-spring-final-answers) / [试题+答案](/math/mathematical-statistics-stat/2024-spring-final-with-answers) · [下载 PDF（73 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-statistics-stat/pdf/2024-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-statistics-stat/latex/2024-spring-final/2024-spring-final.tex)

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
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设 <span class="tex-math">X_1,\dots,X_n</span> 为来自正态总体 <span class="tex-math">N(\mu,1)</span> 的简单样本，考虑假设检验问题 <span class="tex-math">H_0:\mu=0 \leftrightarrow H_1:\mu=0.5</span>。如果要求检验的第一类和第二类错误均不超过 <span class="tex-math">\alpha\ (0&lt;\alpha&lt;1)</span>，则样本量 <span class="tex-math">n</span> 应满足 <span class="blank"></span>（结果用分位数表示）。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>设某种产品的质量等级可以划分为“优”、“合格”和“不合格”，为了判断生产此产品的三家工厂的产品是否有差异，使用拟合优度检验方法时的原假设为 <span class="blank"></span>，渐近卡方分布的自由度为 <span class="blank"></span>。</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>设 <span class="tex-math">X_1,\dots,X_n</span> 为来自均匀分布 <span class="tex-math">U(0,\theta),\ \theta&gt;0</span> 的一组简单样本，<span class="tex-math">\theta</span> 的先验密度为 <span class="tex-math">\pi(\theta)=1/(2\theta^2),\ \theta\ge 1/2</span>。考虑假设检验问题 <span class="tex-math">H_0:\theta\le 1 \leftrightarrow H_1:\theta&gt;1</span>，则其 Bayes 因子 <span class="tex-math">\mathrm{BF}_{01}</span> 为 <span class="blank"></span>。</p>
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
</div>
