---
title: "2016 年秋季学期概率论与数理统计（B）期末试卷参考解答"
---

# 2016 年秋季学期概率论与数理统计（B）期末试卷参考解答

<div class="exam-links">

阅读：[试题](/math/probability-and-statistics/2016-fall-final) / **答案** / [试题+答案](/math/probability-and-statistics/2016-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/pdf/2016-fall-final-answers.pdf) · [⬇️ 下载 PDF（66 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2016-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2016-fall-final/2016-fall-final.tex)

</div>

## 一、（30 分，每小题均 3 分）填空题或单选题，答案可以直接写在试卷上.

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">p^2/[p^2+(1-p)^2]</span> 或 <span class="tex-math">p^2/(1-2p+2p^2)</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\frac43 e^{-2}</span> 或 0.18</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>0.25 或 1/4</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>0.2 或 1/5</p>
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
<p>B</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p><span class="tex-math">-1</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>D</p>
</dd>
</dl>
</div>

## 二、（11 分）

<div class="exam-body" v-pre>
<p>常数 <span class="tex-math">A=6</span>.（5分）</p>
<p>由 <span class="tex-math">f_Y(y)=4y^3</span>，<span class="tex-math">0&lt;y&lt;1</span> 及 <span class="tex-math">f_{X|Y}(x|y)=\frac{3x^2}{2y^3}</span>，<span class="tex-math">-y&lt;x&lt;y</span>，可知 <span class="tex-math">f_{X|Y}(x|\frac12)=12x^2</span>，<span class="tex-math">-\frac12&lt;x&lt;\frac12</span>. 故 <span class="tex-math tex-display">\mathrm{P}(X\le 1/4|Y=1/2)=\int_{-1/2}^{1/4}12x^2\,\mathrm{d}x=\frac{9}{16}.\qquad\text{（6分）}</span></p>
</div>

## 三、（16 分）

<div class="exam-body" v-pre>
<p>1. 由 <span class="tex-math">\mathrm{E}Y=\frac23</span>，知 <span class="tex-math">\mathrm{P}(Y\le \mathrm{E}Y)=\int_0^{2/3}2y\,\mathrm{d}y=4/9</span>.（6分）</p>
<p>2. 对任意 <span class="tex-math">0&lt;z&lt;3</span>，由全概率公式可知 <span class="tex-math tex-display">\begin{align*}
\mathrm{P}(Z\le z)&amp;=\frac12\mathrm{P}(Y\le z)+\frac12\mathrm{P}(Y\le z-2)\\
&amp;=\begin{cases}
z^2/2, &amp; 0\le z&lt;1;\\
1/2, &amp; 1\le z&lt;2;\\
((z-2)^2+1)/2, &amp; 2\le z&lt;3.
\end{cases}\qquad\text{（5分）}
\end{align*}</span> 从而 <span class="tex-math">Z</span> 的概率密度函数为 <span class="tex-math tex-display">l(z)=\begin{cases}
z, &amp; 0\le z&lt;1;\\
z-2, &amp; 2\le z&lt;3;\\
0, &amp; \text{其它}.
\end{cases}\qquad\text{（5分）}</span></p>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<p>1. 概率密度函数为 <span class="tex-math">f(z)=\frac{2}{\sqrt{2\pi}\sigma}\exp\{-\frac{z^2}{2\sigma^2}\}</span>，<span class="tex-math">z&gt;0</span>.（5分）</p>
<p>2. 由于 <span class="tex-math">\mathrm{E}[Z_i]=\frac{2\sigma}{\sqrt{2\pi}}</span>，故 <span class="tex-math">\sigma</span> 的矩估计量为 <span class="tex-math">\hat\sigma=\sqrt{\frac{\pi}{2}}\,\overline{Z}</span>，其中 <span class="tex-math">\overline{Z}=\frac1n\sum_{i=1}^n Z_i</span>.（5分）</p>
<p>3. 由对数似然函数为 <span class="tex-math">l(\sigma)=c-n\ln\sigma-\frac{1}{2\sigma^2}\sum_{i=1}^n z_i^2</span>，其中 <span class="tex-math">c</span> 为一与 <span class="tex-math">\sigma</span> 无关的常数，令 <span class="tex-math">\frac{\mathrm{d}l(\sigma)}{\mathrm{d}\sigma}=0</span>，可知 <span class="tex-math">\sigma</span> 的极大似然估计量为 <span class="tex-math">\hat\sigma=\sqrt{\frac1n\sum_{i=1}^n Z_i^2}</span>.</p>
</div>

## 五、（18 分）

<div class="exam-body" v-pre>
<p>由样本观测值得 <span class="tex-math">\bar x=8.5</span>，<span class="tex-math">s_1^2=3.83</span>，<span class="tex-math">n_1=10</span>；<span class="tex-math">\bar y=7.1</span>，<span class="tex-math">s_2^2=4.99</span>，<span class="tex-math">n_2=10</span>.（4分）</p>
<p>先检验两总体的方差是否相等. 此时 <span class="tex-math">F=\frac{3.83}{4.99}=0.768</span>，而由附表可得 <span class="tex-math">F_{9,9}(0.025)=4.03</span>，<span class="tex-math">F_{9,9}(0.975)=1/4.03=0.248</span>. 因为 <span class="tex-math">0.248&lt;F&lt;4.03</span>，我们可以认为两总体方差相等.（7分）</p>
<p>再检验两总体均值是否相等. 此时 <span class="tex-math">s_w^2=4.411</span>，而统计量 <span class="tex-math">t=\frac{\bar x-\bar y}{s_w\sqrt{1/n_1+1/n_2}}=-1.235</span>（原文如此）. 故由 <span class="tex-math">|t|&lt;t_{18}(0.025)=2.101</span>，我们也可认为两总体均值相等. 综上可知，我们可以认为两厂所生产电视机的寿命没有显著性差异.（7分）</p>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p>首先建立假设 <span class="tex-math">H_0</span>：每个星座当上美国总统的可能性是一样的. 计算 <span class="tex-math">\chi^2</span> 统计量的值为 <span class="tex-math">2.91&lt;\chi^2_{11}(0.05)=24.725</span>. 接受 <span class="tex-math">H_0</span>，故我们可以认为该说法没有统计学上的依据.</p>
</div>

## 附录：上分位数表
