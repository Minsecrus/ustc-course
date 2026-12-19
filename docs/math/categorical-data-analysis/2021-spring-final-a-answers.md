---
title: "2021 年春季学期属性数据分析期末试卷（A 卷）参考解答"
---

# 2021 年春季学期属性数据分析期末试卷（A 卷）参考解答

<div class="exam-links">

[试题](/math/categorical-data-analysis/2021-spring-final-a) / **答案** / [试题+答案](/math/categorical-data-analysis/2021-spring-final-a-with-answers) · [下载 PDF（86 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/categorical-data-analysis/pdf/2021-spring-final-a-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/categorical-data-analysis/latex/2021-spring-final-a/2021-spring-final-a.tex)

</div>

## 一、选择/填空题（第 5 小题 3 分，其余每小题 2 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>5</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\eta</span> 的充分统计量；总体分布（pdf 或 pmf）可以写成 <span class="tex-math">\eta</span> 的函数与 <span class="tex-math">\theta</span> 的函数的乘积。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>A, B<span class="exam-errata">（勘误：题干给定相对风险 <span class="tex-math">\mathrm{RR}=2.5</span>、优势比 <span class="tex-math">\mathrm{OR}=1.5</span>；但对 <span class="tex-math">p_1, p_2 \in (0,1)</span>，若 <span class="tex-math">\mathrm{RR} = p_2/p_1 &gt; 1</span> 则必有 <span class="tex-math">\mathrm{OR} &gt; \mathrm{RR}</span>，两者不可能同时为 <span class="tex-math">2.5</span> 与 <span class="tex-math">1.5</span>，疑两数值写反）</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>前者只能检验整个属性变量的效应，而后者还可以检验该属性变量任一水平的效应。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">(X*Z)</span>；否；尽管两个模型下真实优势比一样，但逻辑模型 <span class="tex-math">(X*Z)</span> 应与对数线性模型 <span class="tex-math">(XYZ)</span> 而不是 <span class="tex-math">(XYZ, XW)</span> 的估计结果一致。<span class="exam-errata">（勘误：按对数线性模型 <span class="tex-math">(XYZ, XW)</span> 的极大似然估计 <span class="tex-math">\hat{\mu}_{xyzw} = n_{xyz+} n_{x++w} / n_{x+++}</span>，其以 <span class="tex-math">Y</span> 为响应变量的条件优势比与逻辑模型 <span class="tex-math">(X*Z)</span> 及对数线性模型 <span class="tex-math">(XYZ)</span> 均一致；仅当要求全部联合拟合频数一致时才需包含解释变量饱和项 <span class="tex-math">(XZW)</span>）</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>当组内相关性非常显著时，更适宜选用 GLMM。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>GEE 利用了独立性，但 GLM 没有，因此直观上 GEE 更有效。</p>
</dd>
</dl>
<h2 class="unnumbered" id="二解答题56101212-分">二、解答题（<span class="tex-math">5+6+10+12+12</span> 分）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>考虑只有两个省份 I 和 II 的简单情形。假设 A 大学与 B 大学在省份 I 的成绩一致高于省份 II 的成绩，且 A 大学招生指标主要放在省份 I 而 B 大学主要在省份 II，则 A 大学的总平均成绩接近于其在省份 I 的平均成绩而 B 大学的总平均成绩接近于其在省份 II 的平均成绩。从而 A 大学的总平均成绩高于 B 大学，尽管在每个省 A 大学平均成绩低于 B 大学。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>记原假设下总体的真实方差为 <span class="tex-math">\lambda\mu_0</span>，其中 <span class="tex-math">\lambda &gt; 1</span>。则检验的第一类错误率为 <span class="tex-math tex-display">\begin{aligned}
P\!\left(T &gt; K_1^{-1}(1-\alpha)\right) &amp;= P\!\left(\frac{(X-\mu_0)^2}{\lambda\mu_0} &gt; \frac{K_1^{-1}(1-\alpha)}{\lambda}\right) \\
&amp;\to 1 - K_1\!\left(\frac{K_1^{-1}(1-\alpha)}{\lambda}\right) &gt; 1 - K_1\!\left(K_1^{-1}(1-\alpha)\right) = \alpha.
\end{aligned}</span> 也即检验的第一类错误率的极限大于名义水平。<span class="exam-note">（注：此处 <span class="tex-math">K_1</span> 表示自由度为 <span class="tex-math">1</span> 的卡方分布的分布函数）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>样本优势比<span class="exam-errata">（勘误：疑指“样本对数优势比”，下式 <span class="tex-math">\mathrm{OR}</span> 实为 <span class="tex-math">\log\mathrm{OR}</span>）</span>可以写成 <span class="tex-math tex-display">\mathrm{OR} = \log(n_{11}) - \log(n_{+1} - n_{11}) - \log(n_{12}) + \log(n_{+2} - n_{12}).</span> 因为 <span class="tex-math">n_{11} \mid n_{+1} \sim B(n_{+1}, p_1)</span>，<span class="tex-math">n_{12} \mid n_{+2} \sim B(n_{+2}, p_2)</span>，且 <span class="tex-math">n_{11} \perp n_{12} \mid n_{+1}, n_{+2}</span>，所以由 <span class="tex-math">\delta</span> 法知 <span class="tex-math tex-display">\widehat{\operatorname{var}}(\mathrm{OR}) = \left(\frac{1}{n_{11}} + \frac{1}{n_{21}}\right)^2 n_{+1}\frac{n_{11}}{n_{+1}}\frac{n_{21}}{n_{+1}} + \left(\frac{1}{n_{12}} + \frac{1}{n_{22}}\right)^2 n_{+2}\frac{n_{12}}{n_{+2}}\frac{n_{22}}{n_{+2}} = \frac{1}{n_{11}} + \frac{1}{n_{21}} + \frac{1}{n_{12}} + \frac{1}{n_{22}}.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>似然函数为 <span class="tex-math tex-display">L = \prod_{j=1}^2 \prod_{k=1}^2 \pi_{jk}^{n_{jk}}.</span> 记 <span class="tex-math">\theta = \dfrac{\pi_{12}}{\pi_{12}+\pi_{21}}</span>，<span class="tex-math">\eta = \pi_{12} + \pi_{21}</span>，则 <span class="tex-math">\pi_{12} = \theta\eta</span>，<span class="tex-math">\pi_{21} = (1-\theta)\eta</span>，从而 <span class="tex-math tex-display">L = \pi_{11}^{n_{11}} \pi_{22}^{n_{22}} \theta^{n_{12}} (1-\theta)^{n_{21}} \eta^{n_{12}+n_{21}}.</span> 所以由因子分解定理知 <span class="tex-math">n_{12} + n_{21}</span><span class="exam-errata">（勘误：原文写为 <span class="tex-math">n_{12}+n_{21}</span>，应为 <span class="tex-math">(n_{12}, n_{21})</span>；因为似然函数中含 <span class="tex-math">\theta^{n_{12}}(1-\theta)^{n_{21}}</span>）</span> 是 <span class="tex-math">(\theta, \eta)</span> 的充分统计量。另外，由于 <span class="tex-math">(n_{11}, n_{22}, n_{12}+n_{21}) \sim M(n; \pi_{11}, \pi_{22}, \eta)</span>，算得 <span class="tex-math">n_{12} \mid (n_{11}, n_{22}, n_{12}+n_{21})</span> 的分布为 <span class="tex-math">B(n_{12}+n_{21}, \theta)</span>。可以根据定义算得基于该条件分布的得分检验统计量为 <span class="tex-math">\dfrac{(n_{12}-n_{21})^2}{n_{12}+n_{21}}</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>根据定义容易算得得分检验统计量为 <span class="tex-math">S = \dfrac{(2n - \sum_{i=1}^n X_i)^2}{2n}</span>，因为在原假设之下，<span class="tex-math">S</span> 的零极限分布是自由度为 <span class="tex-math">1</span> 的卡方分布，所以 <span class="tex-math">p\text{ 值} = P(\chi_1^2 &gt; S) = 1 - K_1(S)</span>，其中 <span class="tex-math">K_1</span> 为自由度为 <span class="tex-math">1</span> 的卡方分布的分布函数。从而对 <span class="tex-math">0 &lt; x &lt; 1</span>，根据 <span class="tex-math">S</span> 的零极限分布是自由度为 <span class="tex-math">1</span> 的卡方分布这一事实，在零假设之下有 <span class="tex-math tex-display">P(p\text{ 值} \le x) = P(1 - K_1(S) \le x) = P\!\left(S \ge K_1^{-1}(1-x)\right) \to 1 - K_1\!\left(K_1^{-1}(1-x)\right) = x.</span> 而显然 <span class="tex-math">P(p\text{ 值} \le x) = 0</span>，<span class="tex-math">x &lt; 0</span>；<span class="tex-math">P(p\text{ 值} \le x) = 1</span>，<span class="tex-math">x &gt; 1</span>。这证明了 <span class="tex-math">p</span> 值的零极限分布为均匀分布。</p>
</dd>
</dl>
</div>
