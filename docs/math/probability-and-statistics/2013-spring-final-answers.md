---
title: "2013 年春季学期概率论与数理统计期末试卷参考解答"
---

# 2013 年春季学期概率论与数理统计期末试卷参考解答

<div class="exam-links">

阅读：[试题](/math/probability-and-statistics/2013-spring-final) / **答案** / [试题+答案](/math/probability-and-statistics/2013-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/pdf/2013-spring-final-answers.pdf) · [⬇️ 下载 PDF（57 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2013-spring-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2013-spring-final/2013-spring-final.tex)

</div>

## 一、判断选择题（每题 3 分，共 30 分，答题请写在试卷上）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>C</p>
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
</div>

## 二、（15 分）

<div class="exam-body" v-pre>
<p>(1) <span class="tex-math">A=</span> 从乙袋中取出白球，<span class="tex-math">B_i</span> 分别表示从甲袋中取出两只球中有 <span class="tex-math">i</span> 个白球 <span class="tex-math">(i=0,1,2)</span>，则由全概率公式有 <span class="tex-math tex-display">\begin{align*}
P(A) &amp;= P(A|B_0)P(B_0)+P(A|B_1)P(B_1)+P(A|B_2)P(B_2)\\
&amp;= \frac{4}{11}\cdot\frac{2}{42}+\frac{5}{11}\cdot\frac{20}{42}+\frac{6}{11}\cdot\frac{20}{42}\\
&amp;= \frac{38}{77}\approx 0.494.
\end{align*}</span></p>
<p>(2) 由 Bayes 公式有 <span class="tex-math tex-display">P(\bar B_0|A)=1-\frac{P(A|B_0)P(B_0)}{P(A)}=1-\frac{4/11\cdot 2/42}{38/77}=55/57\approx 0.965.</span></p>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<p>(1) 由联合概率密度函数 <span class="tex-math">f(x,y)=4y^2I(0&lt;x&lt;y&lt;1)</span> 易得 <span class="tex-math tex-display">f_X(x)=\frac43(1-x^3)I(0&lt;x&lt;1).</span></p>
<p>(2) 易得 <span class="tex-math">EX=2/5</span>，<span class="tex-math">Var(X)=14/225</span> 以及 <span class="tex-math">EY=4/5</span>，<span class="tex-math">Var(Y)=2/75</span>，<span class="tex-math">EXY=1/3</span>. 从而 <span class="tex-math tex-display">\rho_{XY}=\frac{1/3-8/25}{\sqrt{14/225\cdot 2/75}}=\sqrt{\frac{3}{28}}\approx 0.327.</span></p>
</div>

## 四、（20 分）

<div class="exam-body" v-pre>
<p>(1) <span class="tex-math">\hat p_1=\frac{a_2-1}{2}</span> 和极大似然估计量 <span class="tex-math">\hat p_2=\frac{n-n_1}{2n}</span>. 其中 <span class="tex-math">a_2=\frac1n\sum_{i=1}^n X_i^2</span>，<span class="tex-math">n_1</span> 为样本中等于 <span class="tex-math">1</span> 的个数.</p>
<p>(2) <span class="tex-math">E\hat p_1=p</span> 和 <span class="tex-math">E\hat p_2=p</span> 均为无偏估计. <span class="tex-math">Var(\hat p_1)=\frac{5p-2p^2}{2n}&gt;Var(\hat p_2)=\frac{p(1-2p)}{2n}</span>，故似然估计更有效.</p>
<p>(3) 卡方检验值为 <span class="tex-math">0.0213&lt;\chi^2_1(0.05)=3.841</span>，从而不能拒绝该组样本来自总体 <span class="tex-math">X</span> 的原假设.</p>
</div>

## 五、（20 分）

<div class="exam-body" v-pre>
<p>该批产品该指标的平均值为 <span class="tex-math">89.70</span> 和样本标准差为 <span class="tex-math">1.09</span>. 据此</p>
<p>(1) 检验统计量 <span class="tex-math">|\sqrt{n}(\bar X-90)/S|=1.946&lt;t_{49}(0.025)=2.010</span>，因此在 <span class="tex-math">0.05</span> 水平下不能拒绝该批产品该指标的平均值为 <span class="tex-math">90</span> 的原假设.</p>
<p>(2) 检验统计量 <span class="tex-math">(n-1)S^2=58.22&lt;\chi^2_{49}(0.05)=66.339</span>，因此在 <span class="tex-math">0.05</span> 水平下不能能否认（原文如此）该批产品该指标的标准差不超过 <span class="tex-math">1</span> 的原假设.</p>
<p>(3) 置信区间为 <span class="tex-math">\bigl[\bar X-\frac{S}{\sqrt n}t_{n-1}(0.025),\ \bar X+\frac{S}{\sqrt n}t_{n-1}(0.025)\bigr]=[89.39,90.01]</span> 其包含了 <span class="tex-math">90</span> 这一点，因此在 <span class="tex-math">0.05</span> 水平下不能拒绝该批产品该指标的平均值为 <span class="tex-math">90</span> 的原假设. 该置信区间为检验检验（原文如此）问题 (1) 的接受域.</p>
</div>
