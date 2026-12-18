---
title: "2018 年秋季学期概率论与数理统计（B）期末试卷参考解答"
---

# 2018 年秋季学期概率论与数理统计（B）期末试卷参考解答

<div class="exam-links">

阅读：[试题](/math/probability-and-statistics/2018-fall-final) / **答案** / [试题+答案](/math/probability-and-statistics/2018-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/pdf/2018-fall-final-answers.pdf) · [⬇️ 下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2018-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2018-fall-final/2018-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>（考试时间：2019 年 1 月 9 日上午 8:30–10:30；使用简单计算器）</p>
</div>
</div>

## 一、（30 分，每小题 3 分）填空题或单选题，答案可以直接写在试卷上.

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">3/8</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1}{\sqrt{\pi}}\mathrm{e}^{-\frac14}</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">1/3</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>A.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">18</span>.</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math">3</span>.</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>A.</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p>B.</p>
</dd>
<dt><span>(9)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{n}{2(n-2)}</span>.</p>
</dd>
<dt><span>(10)</span></dt>
<dd>
<p>D.</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>二、</span></dt>
<dd>
<p>(1)（6 分）由边缘密度和联合密度的关系可知， <span class="tex-math tex-display">\begin{align*}
f_X(x)&amp;=\int_0^1 f(x,y)\,dy=\frac25x+\frac1{10},\quad 0\le x\le 2;\\
f_Y(y)&amp;=\int_0^2 f(x,y)\,dx=\frac25y+\frac45,\quad 0\le y\le 1.
\end{align*}</span></p>
<p>(2)（6 分）由边缘密度、条件密度和联合密度的关系可知， <span class="tex-math tex-display">f_{Y|X}(0.5\,|\,1)=\frac{f(1,0.5)}{f_X(1)}=1.</span></p>
<p>(3)（6 分）由 <span class="tex-math tex-display">\mathrm{E}[XY]=\int_0^1\!\!\int_0^2 xyf(x,y)\,dx\,dy=\frac23,</span> 及 <span class="tex-math">\mathrm{E}X=\frac{19}{15}</span> 和 <span class="tex-math">\mathrm{E}Y=\frac{8}{15}</span>，可知 <span class="tex-math">\mathrm{Cov}(X,Y)=\mathrm{E}[XY]-\mathrm{E}X\mathrm{E}Y=-\frac{2}{225}</span>.</p>
<p>(4)（6 分）由 <span class="tex-math tex-display">F_Z(z)=\mathrm{P}(Z\le z)=\iint\limits_{x,y\le z}f(x,y)\,dx\,dy</span> 可知， <span class="tex-math tex-display">F_Z(z)=\begin{cases}
0, &amp; z&lt;0;\\[2pt]
\frac{3}{10}z^3, &amp; 0\le z&lt;1;\\[2pt]
\frac15z^2+\frac1{10}z, &amp; 1\le z&lt;2;\\[2pt]
1, &amp; z\ge 2.
\end{cases}</span> 从而，所求密度函数为 <span class="tex-math tex-display">f_Z(z)=\begin{cases}
\frac{9}{10}z^2, &amp; 0\le z&lt;1;\\[2pt]
\frac25z+\frac1{10}, &amp; 1\le z&lt;2.
\end{cases}</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>(1)（6 分）所求概率为 <span class="tex-math">\Phi(\sqrt2)=0.9214</span>.</p>
<p>(2)（6 分）不公平. 对药厂而言，在治疗有效率达到 80% 的情况下被批准的概率大约为 <span class="tex-math">\Phi(0)=0.5</span>，这相当于用掷硬币的方式来决定是否得到批准.</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>(1)（6 分）矩估计量 <span class="tex-math">\widehat{\theta}=\exp\{-\frac{1}{\overline{X}}\}</span>，其中 <span class="tex-math">\overline{X}</span> 为样本均值；</p>
<p>(2)（6 分）参数 <span class="tex-math">\theta</span> 的极大似然估计量同样为 <span class="tex-math">\exp\{-\frac{1}{\overline{X}}\}</span>，从而 <span class="tex-math">h(\theta)</span> 的极大似然估计量为 <span class="tex-math">\widehat{h}_\theta=-\overline{X}</span>；</p>
<p>(3)（6 分）由弱大数律可知，所求的实数 <span class="tex-math">a=-\mathrm{E}X=\frac{1}{\ln\theta}</span>.</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（8 分）两样本 <span class="tex-math">t</span> 检验，其检验统计量为 <span class="tex-math tex-display">T=\frac{\overline{X}-\overline{Y}-\mu_0}{S_w\sqrt{\frac{1}{n_1}+\frac{1}{n_2}}}.</span> 代入数据计算可知，<span class="tex-math">s_w=1.169</span>，<span class="tex-math">t=-2.209</span>. 由于 <span class="tex-math">|t|&gt;t_{28}(0.025)=2.0484</span>，在显著性水平 <span class="tex-math">\alpha=0.05</span> 下我们应该拒绝原假设 <span class="tex-math">H_0</span>.</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（8 分）拟合优度联列表检验. 原假设为鼻咽癌与血型无关，而其检验统计量为 <span class="tex-math tex-display">\chi^2=\sum_{i=1}^{2}\sum_{j=1}^{4}\frac{(nn_{ij}-n_{i\cdot}n_{\cdot j})^2}{nn_{i\cdot}n_{\cdot j}}.</span> 代入数据计算可知，<span class="tex-math">\chi^2=1.921&lt;\chi^2_3(0.05)=7.8147</span>. 故在显著性水平 <span class="tex-math">\alpha=0.05</span> 下我们不能拒绝原假设，即可以认为鼻咽癌与血型无关.</p>
</dd>
</dl>
<p><strong>附录：</strong>上分位数表</p>
<p><span class="tex-math">u_{0.025}=1.96</span>，<span class="tex-math">u_{0.05}=1.645</span>，<span class="tex-math">\Phi(1.414)=0.9214</span>；</p>
<p><span class="tex-math">t_{28}(0.025)=2.0484</span>，<span class="tex-math">t_{28}(0.05)=1.7011</span>，<span class="tex-math">t_{29}(0.025)=2.0452</span>，<span class="tex-math">t_{29}(0.05)=1.6991</span>；</p>
<p><span class="tex-math">\chi^2_3(0.95)=0.3518</span>，<span class="tex-math">\chi^2_3(0.05)=7.8147</span>.</p>
</div>
