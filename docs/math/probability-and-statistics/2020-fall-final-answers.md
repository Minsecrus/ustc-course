---
title: "2020 年秋季学期概率论与数理统计（B）期末试卷参考解答"
---

# 2020 年秋季学期概率论与数理统计（B）期末试卷参考解答

<div class="exam-links">

[试题](/math/probability-and-statistics/2020-fall-final) / **答案** / [试题+答案](/math/probability-and-statistics/2020-fall-final-with-answers) · [下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2020-fall-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2020-fall-final/2020-fall-final.tex)

</div>

## 一、（30分，每小题3分）填空题或单选题，答案可以直接写在试卷上.

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{n}{2(n-1)}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{3}{4}</span></p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{n\lambda}{\lambda+\mu}</span></p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p><span class="tex-math">(a^2+\sigma^2)\sigma^2</span></p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p><span class="tex-math">\sqrt{\dfrac{n-1}{n+1}}</span></p>
</dd>
<dt><span>(9)</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>(10)</span></dt>
<dd>
<p>B</p>
</dd>
</dl>
</div>

## 二、（10分）

<div class="exam-body" v-pre>
<p>以 <span class="tex-math">A</span> 表示选取的罐子为甲罐（<span class="tex-math">m</span> 红 <span class="tex-math">n</span> 黑）的事件，<span class="tex-math">B</span> 表示第一次取出的球为红球的事件，则由 Bayes 公式可知 <span class="tex-math tex-display">\mathrm{P}(A|B)=\frac{\mathrm{P}(B|A)\mathrm{P}(A)}{\mathrm{P}(B|A)\mathrm{P}(A)+\mathrm{P}(B|A^c)\mathrm{P}(A^c)}=\frac{m}{m+n}.</span> 再由全概率公式可知，第二次抽取的球仍为红色的概率为 <span class="tex-math tex-display">\frac{m}{m+n}\mathrm{P}(A|B)+\frac{n}{m+n}\mathrm{P}(A^c|B)=\frac{m^2+n^2}{(m+n)^2}&gt;\frac{1}{2}.</span></p>
</div>

## 三、（20分）

<div class="exam-body" v-pre>
<p>(1) 由 <span class="tex-math">\mathrm{P}(X+Y=2)=1</span> 立知 <span class="tex-math">\mathrm{Corr}(X,Y)=-1</span>.</p>
<p>(2) 设随机变量 <span class="tex-math">U\sim U(0,2)</span>，而 <span class="tex-math">X</span> 取值范围为 <span class="tex-math">(0,1)</span>，故对任意 <span class="tex-math">0&lt;x&lt;1</span>， <span class="tex-math tex-display">\mathrm{P}(X\le x)=\mathrm{P}(U\le x)+\mathrm{P}(2-U\le x)=\frac{x}{2}+\frac{x}{2}=x,</span> 即 <span class="tex-math">X\sim U(0,1)</span>. 故 <span class="tex-math">X</span> 的概率密度函数 <span class="tex-math">f(x)=1</span>，<span class="tex-math">0&lt;x&lt;1</span>.</p>
<p>(3) 易知 <span class="tex-math">Z=\frac{Y}{X}=\frac{2-X}{X}</span> 及 <span class="tex-math">X=\frac{2}{Z+1}</span>，由 (2) 和密度变换公式可知 <span class="tex-math">g(z)=\frac{2}{(z+1)^2}</span>，<span class="tex-math">z&gt;1</span>.</p>
<p>(4) 利用密度变换公式或者几何概型，可知 <span class="tex-math">V</span> 的概率密度函数为 <span class="tex-math tex-display">h(v)=\begin{cases}
v, &amp; 0&lt;v\le 1;\\
2-v, &amp; 1&lt;v&lt;2.
\end{cases}</span> <span class="exam-errata">（勘误：对于 <span class="tex-math">V=2|X-X^*|</span>，正确密度应为 <span class="tex-math">h(v)=1-\frac{v}{2}</span>（<span class="tex-math">0&lt;v&lt;2</span>））</span></p>
<p>注：若上述密度函数表达式中变量范围缺乏或不正确，按每处扣分.</p>
</div>

## 四、（16分）

<div class="exam-body" v-pre>
<p>(1) 由 <span class="tex-math">\mathrm{E}X=\frac{\theta+1}{\theta+2}</span>，解方程 <span class="tex-math">\frac{\theta+1}{\theta+2}=\overline{X}</span> 可知 <span class="tex-math">\theta</span> 的矩估计量 <span class="tex-math">\hat\theta=\frac{2\overline{X}-1}{1-\overline{X}}</span>.</p>
<p>(2) 由题意，似然函数 <span class="tex-math">L(\theta)=(\theta+1)^n\prod_{i=1}^{n}x_i^{\theta}</span>，从而对数似然函数为 <span class="tex-math tex-display">l(\theta)=\ln L(\theta)=n\ln(\theta+1)+\theta\sum_{i=1}^{n}\ln x_i.</span> 令 <span class="tex-math">\frac{\mathrm{d}l(\theta)}{\mathrm{d}\theta}=0</span>，可得 <span class="tex-math">\frac{n}{\theta+1}+\sum_{i=1}^{n}\ln x_i=0</span>. 由此可知，<span class="tex-math">g(\theta)=\frac{1}{\theta+1}</span> 的极大似然估计量 <span class="tex-math tex-display">\hat g=-\frac{1}{n}\sum_{i=1}^{n}\ln X_i.</span></p>
<p>(3) 记 <span class="tex-math">Y_i=-\ln X_i</span>，<span class="tex-math">i=1,2,\cdots,n</span>，则易知 <span class="tex-math">\{Y_i,1\le i\le n\}</span> 独立同分布于参数为 <span class="tex-math">\theta+1</span> 的指数分布，由此即知 <span class="tex-math">\mathrm{E}\hat g=\frac{1}{\theta+1}</span>. 故 <span class="tex-math">\hat g</span> 是 <span class="tex-math">g(\theta)</span> 的一个无偏估计.</p>
<p>(4) 由上可知，<span class="tex-math">\hat g</span> 可表示为一列独立同分布随机变量 <span class="tex-math">\{Y_i,1\le i\le n\}</span> 的平均，故由经典场合下的中心极限定理可知，常数 <span class="tex-math">b=\sqrt{\mathrm{Var}(Y_1)}=\frac{1}{\theta+1}</span>.</p>
</div>

## 五、（14分）

<div class="exam-body" v-pre>
<p>先计算一些统计量的值. 旧工艺：<span class="tex-math">n_1=12</span>，<span class="tex-math">\overline{x}=5.25</span>，<span class="tex-math">(n_1-1)S_1^2=10.25</span>；新工艺：<span class="tex-math">n_2=12</span>，<span class="tex-math">\overline{y}=1.5</span>，<span class="tex-math">(n_2-1)S_2^2=11</span>；<span class="tex-math">S_w^2=0.983^2</span>.</p>
<p>(1) <span class="tex-math">H_0:\sigma_1^2=\sigma_2^2\ \leftrightarrow\ H_1:\sigma_1^2\ne\sigma_2^2</span>. 由 <span class="tex-math tex-display">\frac{1}{3.474}=\frac{1}{F_{11,11}(0.025)}&lt;\frac{S_1^2}{S_2^2}=0.932&lt;F_{11,11}(0.025)=3.474,</span> 接受 <span class="tex-math">H_0</span>，即可以认为两个总体的方差相等.</p>
<p>(2) <span class="tex-math">H_0:\overline{X}-\overline{Y}\le 3\ \leftrightarrow\ H_1:\overline{X}-\overline{Y}&gt;3</span>. 由 <span class="tex-math tex-display">t=\frac{\overline{X}-\overline{Y}-3}{S_w\sqrt{\frac{1}{n_1}+\frac{1}{n_2}}}=1.867&gt;t_{22}(0.05)=1.717,</span> 拒绝 <span class="tex-math">H_0</span>，即可以认为旧工艺下 NDMA 平均含量比新工艺下显著地大 3.</p>
</div>

## 六、（10分）

<div class="exam-body" v-pre>
<p>(1) 对几何分布总体，易知其参数 <span class="tex-math">p</span> 的极大似然估计值为 <span class="tex-math tex-display">\hat p=\frac{1}{\overline{X}}=\frac{130}{363}=0.358.</span></p>
<p>(2) 合并后的数据为</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">k</span></th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">2</th>
<th style="text-align: center;">3</th>
<th style="text-align: center;">4</th>
<th style="text-align: center;">5</th>
<th style="text-align: center;">6</th>
<th style="text-align: center;"><span class="tex-math">\ge 7</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">频数</td>
<td style="text-align: center;">48</td>
<td style="text-align: center;">31</td>
<td style="text-align: center;">20</td>
<td style="text-align: center;">9</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">5</td>
<td style="text-align: center;">11</td>
</tr>
</tbody>
</table>
</div>
<p>从而检验统计量 <span class="tex-math tex-display">\begin{aligned}
\chi^2&amp;=\frac{(48-130\times\hat p)^2}{130\times\hat p}+\frac{[31-130\times\hat p(1-\hat p)]^2}{130\times\hat p(1-\hat p)}+\cdots+\frac{[11-130\times(1-\hat p)^6]^2}{130\times(1-\hat p)^6}\\
&amp;=1.868&lt;\chi^2_5(0.05)=11.071.
\end{aligned}</span> 故接受原假设.</p>
</div>

## 附录

<div class="exam-body" v-pre>
<p><span class="tex-math">t_{22}(0.025)=2.074</span>，<span class="tex-math">t_{22}(0.05)=1.717</span>，<span class="tex-math">t_{23}(0.025)=2.069</span>，<span class="tex-math">t_{23}(0.05)=1.714</span></p>
<p><span class="tex-math">F_{11,11}(0.025)=3.474</span>，<span class="tex-math">F_{11,11}(0.05)=2.818</span>，<span class="tex-math">F_{12,12}(0.025)=3.277</span>，<span class="tex-math">F_{12,12}(0.05)=2.687</span></p>
<p><span class="tex-math">\chi^2_5(0.05)=11.071</span>，<span class="tex-math">\chi^2_5(0.95)=1.145</span>，<span class="tex-math">\chi^2_6(0.05)=12.592</span>，<span class="tex-math">\chi^2_6(0.95)=1.635</span></p>
</div>
