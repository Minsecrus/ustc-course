---
title: "2012 年秋季学期概率论与数理统计期末试卷参考解答"
---

# 2012 年秋季学期概率论与数理统计期末试卷参考解答

<div class="exam-links">

[试题](/math/probability-and-statistics/2012-fall-final) / **答案** / [试题+答案](/math/probability-and-statistics/2012-fall-final-with-answers) · [下载 PDF（69 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2012-fall-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2012-fall-final/2012-fall-final.tex)

</div>

## 一、判断选择题（每题 3 分，答题请写在试卷上）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>C</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>二、</span></dt>
<dd>
<p>（1） <span class="tex-math tex-display">\begin{align*}
P(X=m)&amp;=\sum_{n=m}^{\infty}P(X=m|Y=n)P(Y=n)=\sum_{n=m}^{\infty}\binom{n}{m}p^mq^{n-m}\frac{1}{n!}\mathrm{e}^{-1}\\
&amp;=\frac{p^m}{m!}\mathrm{e}^{-p},\quad m=0,1,2,\ldots
\end{align*}</span></p>
<p>（2） <span class="tex-math tex-display">\begin{align*}
P(Y=n|X=m)&amp;=\frac{P(X=m|Y=n)P(Y=n)}{P(X=m)}\\
&amp;=\frac{q^{n-m}}{(n-m)!}\mathrm{e}^{-q},\quad n=m,m+1,\ldots
\end{align*}</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（1）由于 <span class="tex-math">EZX=E[X(X+1)]EY=1/6</span>，<span class="tex-math">Var(Z)=5/12</span>，因此 <span class="tex-math tex-display">\rho_{Z,X}=[EZX-EZ\cdot EX]\Big/\sqrt{Var(Z)Var(X)}=1/\sqrt{5}</span> 求随机变量 <span class="tex-math">Z=(X+1)Y</span> 的期望和方差.<span class="exam-note">（注：原参考解答此处混入一句未改写的设问）</span></p>
<p>（2）<span class="tex-math">P(Z&gt;1|X=0)=P(Y&gt;1)=\mathrm{e}^{-2}</span>.</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（1）由于 <span class="tex-math">\bar{x}=33.004</span>，<span class="tex-math">s=3.95</span>，在题设下易知日均 PM2.5 的 95% 置信上限为 <span class="tex-math">\bar{x}+\frac{S}{\sqrt{n}}t_{0.05}(n-1)</span>，带入样本值得到 35.5.</p>
<p>（2）<span class="tex-math">p=P(X\leq 35)=P\bigl(\frac{x-\mu}{\sigma}\leq\frac{35-\mu}{\sigma}\bigr)=\Phi\bigl(\frac{35-\mu}{\sigma}\bigr)</span>，而 <span class="tex-math">\bar{x}</span> 和 <span class="tex-math">\sqrt{(n-1)/ns^2}=\sqrt{9/10}\,s=3.75</span> 为 <span class="tex-math">\mu</span> 和 <span class="tex-math">\sigma</span> 的似然估计值，因此 <span class="tex-math">p</span> 的极大似然估计值为 <span class="tex-math">\hat{p}=\Phi\bigl(\frac{\bar{x}-\hat{\mu}}{\hat{\sigma}}\bigr)</span><span class="exam-errata">（勘误：分子应为 <span class="tex-math">35-\hat{\mu}</span>）</span><span class="tex-math">=\Phi(0.53)=0.70</span>.</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>记 <span class="tex-math">N(\mu_1,\sigma_1^2)</span> 和 <span class="tex-math">N(\mu_1,\sigma_1^2)</span><span class="exam-errata">（勘误：第二个分布应为 <span class="tex-math">N(\mu_2,\sigma_2^2)</span>）</span> 分别表示两家工厂袋装盐的重量分布</p>
<p>（1）考虑方差是否一致：对假设 <span class="tex-math">H_0:\sigma_1^2=\sigma_2^2\leftrightarrow H_1:\sigma_1^2\neq\sigma_2^2</span>，由检验统计量 <span class="tex-math">F=S_x^2/S_y^2=14.71/19.6=0.75&gt;F_{0.975}(9,9)=1/F_{0.025}(9,9)=1/4.03=0.25</span>，因此在 0.05 水平下不能拒绝零假设。</p>
<p>（2）考虑均值是否一致：考虑假设 <span class="tex-math">H_0:\mu_1=\mu_2\leftrightarrow H_1:\mu_1\neq\mu_2</span>，由 (1) 结果知可以使用两样本 <span class="tex-math">t</span> 检验，由检验统计量 <span class="tex-math">T=|\bar{x}-\bar{y}|\big/\sqrt{(s_x^2+s_y^2)/10}=2.16&gt;t_{0.025}(18)=2.10</span>，因此拒绝零假设。即在 0.05 水平下拒绝“两家工厂的袋装食盐平均重量一致”这一假设。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>假设每天阅读电子书时间长短与购买实体书之间无关，则由 Pearson 卡方检验有 <span class="tex-math">T=\sum\frac{(O-E)^2}{E}=39.60&gt;\chi_{0.05}(2)=5.99</span>，因此在 0.05 水平下拒绝“每天阅读电子书时间长短与购买实体书之间无关”这一假设。注意到在三类阅读时间下，购买实体书人的比例分别为 0.23，0.71 和 0.33，因此每天阅读电子书时间在 1 小时和 3 小时之间的人群购买实体书的比例最高，而当每天阅读电子书时间长于 3 小时后，购买实体书的人比例反而下降为 0.33.</p>
</dd>
</dl>
</div>
