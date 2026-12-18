---
title: "2017 年秋季学期概率论与数理统计（B）期末试卷参考解答"
---

# 2017 年秋季学期概率论与数理统计（B）期末试卷参考解答

<div class="exam-links">

阅读：[试题](/math/probability-and-statistics/2017-fall-final) / **答案** / [试题+答案](/math/probability-and-statistics/2017-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/pdf/2017-fall-final-answers.pdf) · [⬇️ 下载 PDF（61 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2017-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2017-fall-final/2017-fall-final.tex)

</div>

## 一、（30 分，每小题 3 分）填空题或单选题，答案可以直接写在试卷上。

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\dfrac14</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\dfrac13\Bigl[1-\Bigl(-\dfrac12\Bigr)^{n-1}\Bigr]</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>B。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">2</span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">\lambda</span>。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>B。</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>D。</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p>C。</p>
</dd>
<dt><span>(9)</span></dt>
<dd>
<p><span class="tex-math">[4.412,\,5.588]</span>。</p>
</dd>
<dt><span>(10)</span></dt>
<dd>
<p>A。</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>二、</span></dt>
<dd>
<p>（1）（8 分）由 <span class="tex-math tex-display">\int_{-\infty}^{\infty}\!\int_{-\infty}^{\infty}\mathrm{e}^{-2x^2+2xy-y^2}\,\mathrm{d}x\,\mathrm{d}y=\int_{-\infty}^{\infty}\mathrm{e}^{-x^2}\,\mathrm{d}x\int_{-\infty}^{\infty}\mathrm{e}^{-(x-y)^2}\,\mathrm{d}y=\pi</span> 可知 <span class="tex-math">C=\dfrac{1}{\pi}</span>；</p>
<p>（2）（8 分）由于 <span class="tex-math">X</span> 的边缘密度函数为 <span class="tex-math tex-display">f_X(x)=\int_{-\infty}^{\infty}f(x,y)\,\mathrm{d}y=\frac{1}{\sqrt{\pi}}\mathrm{e}^{-x^2},</span> 从而， <span class="tex-math tex-display">f_{Y|X}(y|x)=\frac{f(x,y)}{f_X(x)}=\frac{1}{\sqrt{\pi}}\mathrm{e}^{-(x-y)^2},\qquad -\infty&lt;y&lt;\infty.</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（1）（6 分）由 <span class="tex-math">\mathrm{E}(X-Y)=0</span>， <span class="tex-math tex-display">\begin{aligned}
\mathrm{Var}(X-Y)&amp;=\mathrm{Var}(X)+\mathrm{Var}(Y)-2\mathrm{Cov}(X,Y)\\
&amp;=0.5+0.5-2\times0.25=0.5,
\end{aligned}</span> 及二元正态分布的性质可知 <span class="tex-math">X-Y\sim N(0,0.5)</span>，从而 <span class="tex-math">Z=|X-Y|</span> 的密度函数为 <span class="tex-math tex-display">f_Z(z)=\frac{2}{\sqrt{\pi}}\mathrm{e}^{-z^2},\qquad z&gt;0.</span></p>
<p>（2）（4 分）易知，<span class="tex-math">\mathrm{E}(U+V)=\mathrm{E}(X+Y)=2</span>。</p>
<p>（3）（6 分）由 <span class="tex-math">\mathrm{E}U-\mathrm{E}V=\mathrm{E}Z=\frac{1}{\sqrt{\pi}}</span>，可知 <span class="tex-math">\mathrm{E}U=1+\frac{1}{2\sqrt{\pi}}</span>，<span class="tex-math">\mathrm{E}V=1-\frac{1}{2\sqrt{\pi}}</span>。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（1）（6 分）矩估计量 <span class="tex-math">\hat a_1=\frac32\overline{X}</span>，极大似然估计量 <span class="tex-math">\hat a_2=X_{(n)}</span>；</p>
<p>（2）（4 分）由 <span class="tex-math">p=\frac1a</span> 知其极大似然估计量为 <span class="tex-math">\hat p=1/X_{(n)}</span>；</p>
<p>（3）（8 分）矩估计 <span class="tex-math">\hat a_1</span> 是无偏的，因 <span class="tex-math">\mathrm{E}(\hat a_1)=\frac32\mathrm{E}(\overline{X})=\frac32\mathrm{E}(X)=a</span>；而由 <span class="tex-math">X_{(n)}</span> 的密度函数为 <span class="tex-math tex-display">h(x)=n[F(x)]^{n-1}f(x)=\frac{2n}{a^{2n}}x^{2n-1},\qquad 0&lt;x&lt;a,</span> 知 <span class="tex-math">\mathrm{E}(\hat a_2)=\frac{2n}{2n+1}a</span>。故 <span class="tex-math">\hat a_2</span> 不是无偏估计，可修正为 <span class="tex-math">\hat a_2^*=\frac{2n+1}{2n}X_{(n)}</span>。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（10 分）成对数据。首先可算得相减之后，有 <span class="tex-math">\overline{X}=2</span>，<span class="tex-math">S^2=28/9</span>。故由 <span class="tex-math tex-display">t=\frac{\sqrt{n}\,\overline{X}}{S}=3.59&gt;t_9(0.05)=1.833,</span> 可拒绝原假设（<span class="tex-math">H_0</span>：锻炼前后体重无显著变化），即认为该体育锻炼方法对降低体重具有显著性。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（10 分）列联表齐一性检验。两行的和分别为 <span class="tex-math">177</span> 和 <span class="tex-math">147</span>，每列之和均为 <span class="tex-math">27</span>。由此可算得 <span class="tex-math">\chi^2</span> 统计量的值为 <span class="tex-math">11.394&lt;\chi^2_{11}(0.05)=19.675</span>，故可认为“无充分证据表明上证指数的涨跌与月份有关”或“上证指数的涨跌与月份无关”。</p>
</dd>
</dl>
</div>

## 附录：上分位数表

<div class="exam-body" v-pre>
<p><span class="tex-math">u_{0.025}=1.96</span>，<span class="tex-math">u_{0.05}=1.645</span>；</p>
<p><span class="tex-math">t_8(0.025)=2.306</span>，<span class="tex-math">t_8(0.05)=1.86</span>，<span class="tex-math">t_9(0.025)=2.262</span>，<span class="tex-math">t_9(0.05)=1.833</span>；</p>
<p><span class="tex-math">\chi^2_{11}(0.05)=19.675</span>。</p>
</div>
