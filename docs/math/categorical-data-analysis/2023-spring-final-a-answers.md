---
title: "2023 年春季学期属性数据分析期末试卷（A 卷）参考解答"
---

# 2023 年春季学期属性数据分析期末试卷（A 卷）参考解答

<div class="exam-links">

[试题](/math/categorical-data-analysis/2023-spring-final-a) / **答案** / [试题+答案](/math/categorical-data-analysis/2023-spring-final-a-with-answers) · [下载 PDF（85 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/categorical-data-analysis/pdf/2023-spring-final-a-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/categorical-data-analysis/latex/2023-spring-final-a/2023-spring-final-a.tex)

</div>

## 一、选择/填空题（共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p><span class="tex-math">-N\pi_1\pi_3</span>。</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>B。</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>C。</p>
</dd>
<dt><span>4)</span></dt>
<dd>
<p>A, D。</p>
</dd>
<dt><span>5)</span></dt>
<dd>
<p><span class="tex-math">\mathrm{OR}</span> 在病例-对照研究中可被相合估计，但 <span class="tex-math">\mathrm{RR}</span> 一般不能。</p>
</dd>
<dt><span>6)</span></dt>
<dd>
<p>标准正态分布；B。</p>
</dd>
<dt><span>7)</span></dt>
<dd>
<p>否；肺癌与吸烟的优势比与年龄有关，导致相关不齐次，因此 <span class="tex-math">x</span> 的系数应依赖于 <span class="tex-math">k</span>。</p>
</dd>
<dt><span>8)</span></dt>
<dd>
<p><span class="tex-math">\log(1 - p)</span>。</p>
</dd>
<dt><span>9)</span></dt>
<dd>
<p>是；是。</p>
</dd>
<dt><span>10)</span></dt>
<dd>
<p><span class="tex-math">\beta_1, \dots, \beta_K</span> 是否近似相等。</p>
</dd>
<dt><span>11)</span></dt>
<dd>
<p>A, B。</p>
</dd>
</dl>
</div>

## 二、解答题（共 75 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>前提假设是感染新冠病毒至少有轻症。封控前由于感染率很低，即使新冠病毒检测的准确度高，阳性预测率仍然可以比较低，导致大量的假阳性结果（归为无症状感染者）。但封控放开后，真实的感染率剧增，阳性预测率很低<span class="exam-errata">（勘误：此处“很低”疑为“很高”（感染率剧增使阳性预测率大幅提高））</span>，从而大部分检测阳性的人至少有轻症。</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>当两地在不同年龄段的人口分布存在很大差异的时候会出现这一看似矛盾的结果。为简单起见，假设只有两个年龄段，设甲地在低年龄段的人口占绝大多数比例，而乙地在高年龄段的人口占绝大多数比例，则甲地和乙地总的发病率分别主要取决于低年龄段和高年龄段的发病率，这两者的大小关系一般是前者小于后者，这样就解释了总发病率甲地反而低于甲地<span class="exam-errata">（勘误：此处应为“甲地反而低于乙地”；另题干表述为“死亡率”，原解答统一写为“发病率”）</span>（即使在不同年龄段上的发病率甲地都高于乙地）。</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>似然函数为 <span class="tex-math tex-display">L(\mu) = \prod_{i=1}^{n} \mu^{Y_i} \mathrm{e}^{-\mu} / Y_i! = \mu^{\sum_{i=1}^{n} Y_i} \mathrm{e}^{-n\mu} \Big/ \prod_{i=1}^{n} Y_i!,</span> 易得 <span class="tex-math">\mu</span> 的 MLE 为 <span class="tex-math">\bar{Y}</span>。因此 <span class="tex-math">\log\mu</span> 的 <span class="tex-math">(1 - \alpha)</span> Wald 置信区间为 <span class="tex-math">\log\bar{Y} \pm \widehat{\mathrm{sd}}(\log\bar{Y}) u_{\alpha/2}</span>，其中 <span class="tex-math">\widehat{\mathrm{sd}}(\log\bar{Y}) = 1/\sqrt{n\bar{Y}}</span>。即 <span class="tex-math">\log\mu</span> 的 <span class="tex-math">(1 - \alpha)</span> Wald 置信区间为 <span class="tex-math tex-display">\log\bar{Y} \pm u_{\alpha/2} / \sqrt{n\bar{Y}},</span> 进而得到 <span class="tex-math">\mu</span> 的 <span class="tex-math">(1 - \alpha)</span> Wald 置信区间为 <span class="tex-math tex-display">\bar{Y} \exp\!\left(\pm u_{\alpha/2} / \sqrt{n\bar{Y}}\right).</span></p>
</dd>
<dt><span>4)</span></dt>
<dd>
<p>对数似然函数为 <span class="tex-math tex-display">l(\alpha, \beta) = n_{11}(\alpha + \beta) - n_{1+}\log(1 + \mathrm{e}^{\alpha+\beta}) + n_{01}\alpha - n_{0+}\log(1 + \mathrm{e}^{\alpha}),</span> 易得在 <span class="tex-math">H_0 : \beta = 0</span> 之下 <span class="tex-math">\alpha</span> 的 MLE 为 <span class="tex-math tex-display">\hat{\alpha} = \log\frac{n_{+1}}{n_{+0}}.</span> 而 <span class="tex-math tex-display">\begin{align*}
  \frac{\partial l(\alpha, \beta)}{\partial \alpha}
    &amp;= n_{+1} - n_{1+}\frac{\mathrm{e}^{\alpha+\beta}}{1 + \mathrm{e}^{\alpha+\beta}} - n_{0+}\frac{\mathrm{e}^{\alpha}}{1 + \mathrm{e}^{\alpha}}, \\
  \frac{\partial l(\alpha, \beta)}{\partial \beta}
    &amp;= n_{11} - n_{1+}\frac{\mathrm{e}^{\alpha+\beta}}{1 + \mathrm{e}^{\alpha+\beta}}, \\
  \frac{\partial^2 l(\alpha, \beta)}{\partial \alpha^2}
    &amp;= -n_{1+}\frac{\mathrm{e}^{\alpha+\beta}}{(1 + \mathrm{e}^{\alpha+\beta})^2} - n_{0+}\frac{\mathrm{e}^{\alpha}}{(1 + \mathrm{e}^{\alpha})^2}, \\
  \frac{\partial^2 l(\alpha, \beta)}{\partial \alpha \partial \beta}
    &amp;= \frac{\partial^2 l(\alpha, \beta)}{\partial \beta \partial \alpha}
     = \frac{\partial^2 l(\alpha, \beta)}{\partial \beta^2}
     = -n_{1+}\frac{\mathrm{e}^{\alpha+\beta}}{(1 + \mathrm{e}^{\alpha+\beta})^2}.
\end{align*}</span> 故 <span class="tex-math">H_0 : \beta = 0</span> 之下，用 <span class="tex-math">\hat{\alpha}</span> 代替 <span class="tex-math">\alpha</span>，即得到得分统计量 <span class="tex-math tex-display">S = \frac{(n_{11} - n_{1+} n_{+1} / n)^2}{n_{1+} n_{+1} n_{+0} n_{0+} / n^3},</span> 经对比可以发现 <span class="tex-math">S = X^2</span>。</p>
</dd>
<dt><span>5)</span></dt>
<dd>
<p>似然函数为 <span class="tex-math tex-display">L(\pi_{11}, q, r) = \pi_{11}^{n_{11}} (1 - \pi_{11} - r)^{n_{22}} r^{n_{12}+n_{21}} q^{n_{12}} (1 - q)^{n_{21}}.</span> 上述似然函数是感兴趣的参数 <span class="tex-math">q</span> 的函数乘以冗余参数的函数，因此 <span class="tex-math">H_0 : q = 1/2</span> 的 Wald 统计量为 <span class="tex-math tex-display">W = -\frac{(\hat{q} - 1/2)^2}{\partial^2 \log L(\pi_{11}, q, r)/\partial q^2 \big|_{q=1/2}} = \frac{(n_{12} - n_{21})^2}{n_{12} + n_{21}}.</span> <span class="exam-errata">（勘误：中间等式将二阶导错置于分母，应为 <span class="tex-math">W = -(\hat{q} - 1/2)^2 \bigl[\partial^2 \log L(\pi_{11}, q, r)/\partial q^2\big|_{q=1/2}\bigr] = (\hat{q} - 1/2)^2 \cdot 4(n_{12} + n_{21})</span>；最终结果 <span class="tex-math">(n_{12} - n_{21})^2/(n_{12} + n_{21})</span> 正确）</span></p>
<p>因为 <span class="tex-math">W</span> 的零极限分布为 <span class="tex-math">\chi_1^2</span>，所以 P 值为 <span class="tex-math tex-display">P(\chi_1^2 &gt; W) = 1 - F(W),</span> 其中 <span class="tex-math">F</span> 为 <span class="tex-math">\chi_1^2</span> 的分布函数，从而 P 值在 <span class="tex-math">H_0</span> 之下的分布函数为 <span class="tex-math tex-display">P_{H_0}(1 - F(W) \le x) = P_{H_0}(F(W) \ge 1 - x).</span> 注意到 <span class="tex-math">W</span> 的零极限分布是 <span class="tex-math">\chi_1^2</span>，从而 <span class="tex-math">F(W)</span> 的零极限分布为均匀分布，进而 <span class="tex-math">P_{H_0}(F(W) \ge 1 - x) \to x</span>，<span class="tex-math">x \in (0, 1)</span>。这表明 P 值的零极限分布为均匀分布。</p>
</dd>
</dl>
</div>
