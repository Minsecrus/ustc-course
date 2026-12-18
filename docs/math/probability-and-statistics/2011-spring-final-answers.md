---
title: "2011 年春季学期概率论与数理统计期末试卷参考解答"
---

# 2011 年春季学期概率论与数理统计期末试卷参考解答

<div class="exam-links">

阅读：[试题](/math/probability-and-statistics/2011-spring-final) / **答案** / [试题+答案](/math/probability-and-statistics/2011-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/pdf/2011-spring-final-answers.pdf) · [⬇️ 下载 PDF（52 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2011-spring-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2011-spring-final/2011-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>（考期：2011 年 6 月 4 日，闭卷，可用计算器）</p>
</div>
</div>

## 一、填空判断选择题。

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p><span class="tex-math">a+b=1</span>，<span class="tex-math">af(x)+bg(x)\geq 0,\ \forall x</span></p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>（5）</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>（6）</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>（7）</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>（8）</span></dt>
<dd>
<p>当 <span class="tex-math">\bar{X}&gt;u_\alpha/\sqrt{n}</span> 时拒绝 <span class="tex-math">H_0</span>，否则不足以拒绝。<span class="tex-math">\Phi(u_\alpha-\sqrt{n})</span></p>
</dd>
<dt><span>（9）</span></dt>
<dd>
<p>0.05，拒绝</p>
</dd>
<dt><span>（10）</span></dt>
<dd>
<p>4</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>二、</span></dt>
<dd>
<p>（1）<span class="tex-math">\dfrac14\Bigl[0+\dfrac23+\dfrac23+0\Bigr]=\dfrac13</span>；（2）<span class="tex-math">\dfrac12</span>。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（1）<span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 的边际密度分别为，<span class="tex-math">f_X(x)=2xI(0&lt;x&lt;1)</span>，<span class="tex-math">f_Y(y)=\bigl[1-\frac{y}{2}\bigr]I(0&lt;y&lt;2)</span>。</p>
<p>（2）<span class="tex-math">f_Z(z)=\bigl[1-\frac{z}{2}\bigr]I(0&lt;z&lt;2)</span>。</p>
<p>（3）<span class="tex-math">1/2</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（1）<span class="tex-math">\sum\limits_{k=3}^{7}\dfrac{5^k}{k!}\mathrm{e}^{-5}=0.742</span></p>
<p>（2）<span class="tex-math">2\Phi\Bigl(\dfrac{2}{\sqrt{5\times 0.995}}\Bigr)-1=2\Phi(0.897)-1=0.63</span>。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（1）<span class="tex-math">\hat{\mu}=\dfrac{\sum_i a_iy_i}{\sum_i a_i^2}</span>，<span class="tex-math">\widehat{\sigma^2}=\dfrac1n\sum_i(y_i-a_i\hat{\mu})^2</span>。</p>
<p>（2）是无偏估计。</p>
<p>（3）不是无偏估计，由于 <span class="tex-math tex-display">\begin{align*}
E\widehat{\sigma^2}&amp;=\frac1n\sum_i E(y_i-a_i\hat{\mu})^2=\frac1n\sum_i E\bigl(y_i-a_i\mu+a_i(\mu-\hat{\mu})\bigr)^2\\
&amp;=\frac1n\Bigl[\sum_i E(y_i-a_i\mu)^2-\sum_i a_i^2E(\mu-\hat{\mu})^2\Bigr]=\frac1n\Bigl[\sum_i Var(y_i)-\sum_i a_i^2Var(\hat{\mu})\Bigr]=\frac{n-1}{n}\sigma^2.
\end{align*}</span> 从而可以修正为 <span class="tex-math">\overline{\sigma^2}=\dfrac{n}{n-1}\widehat{\sigma^2}</span>。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>记 <span class="tex-math">X_i,Y_j</span> 分别为甲企业和乙企业的样本，则由 <span class="tex-math">\bar{X}=1081.429</span>，<span class="tex-math">S_X^2=129447.6</span>，<span class="tex-math">\bar{Y}=1456.25</span>，<span class="tex-math">S_Y^2=181026.8</span>，有</p>
<p>（1）假设可以表述为 <span class="tex-math">H_0:\sigma_1^2=\sigma_2^2\leftrightarrow H_1:\sigma_1^2\neq\sigma_2^2</span>。检验统计量 <span class="tex-math">0.175=F_{0.975}(6,7)&lt;T=\dfrac{S_X^2}{S_Y^2}=0.7151&lt;F_{0.025}(6,7)=5.119</span>，故没有足够的理由认为两家企业工人工资方差不同。</p>
<p>（2）由 (1) 的结果，可以认为两组样本方差是相同的，故对假设 <span class="tex-math">H_0:\mu_1\geq\mu_2\leftrightarrow H_1:\mu_1&lt;\mu_2</span>，检验统计量 <span class="tex-math tex-display">T=\frac{\bar{X}-\bar{Y}}{\sqrt{\frac{15}{728}\bigl(6S_X^2+7S_Y^2\bigr)}}=-1.8265&lt;t_{0.05}(13)=1.771\text{（原文如此）}</span> 所以拒绝零假设，故有充足的理由认为甲企业的平均工资低于乙企业的平均工资。</p>
</dd>
</dl>
</div>
