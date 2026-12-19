---
title: "2024 年春季学期属性数据分析期末试卷（A 卷）及参考解答"
---

# 2024 年春季学期属性数据分析期末试卷（A 卷）及参考解答

<div class="exam-links">

[试题](/math/categorical-data-analysis/2024-spring-final-a) / [答案](/math/categorical-data-analysis/2024-spring-final-a-answers) / **试题+答案** · [下载 PDF（114 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/categorical-data-analysis/pdf/2024-spring-final-a-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/categorical-data-analysis/latex/2024-spring-final-a/2024-spring-final-a.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（2 分）设 <span class="tex-math">(Y_1, Y_2, Y_3)</span> 服从参数为 <span class="tex-math">N</span> 和 <span class="tex-math">(\pi_1, \pi_2, \pi_3)</span> 的三项分布，则 <span class="tex-math">Y_1 + 2Y_2</span> 和 <span class="tex-math">Y_3 - Y_2</span> 之间的相关系数为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">-\frac{\pi_1\pi_3 + \pi_1\pi_2 - 2\pi_2\pi_3 - 2\pi_2(1 - \pi_1)}{\sqrt{[\pi_1(1 - \pi_1) + 4\pi_2(1 - \pi_2) - 4\pi_1\pi_2][\pi_3(1 - \pi_3) + \pi_2(1 - \pi_2) + \pi_2\pi_3]}}.</span> <span class="exam-errata">（勘误：分子应为 <span class="tex-math">-[\pi_1\pi_3 - \pi_1\pi_2 + 2\pi_2\pi_3 + 2\pi_2(1 - \pi_2)]</span>（原解答误写 <span class="tex-math">\pi_1\pi_2</span>、<span class="tex-math">2\pi_2\pi_3</span> 的符号且将末项 <span class="tex-math">1 - \pi_2</span> 误写为 <span class="tex-math">1 - \pi_1</span>）；分母第二因子末项应为 <span class="tex-math">+2\pi_2\pi_3</span>）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（3 分）记 Fisher 精确检验的 P 值为 <span class="tex-math">p</span>，则 <span class="tex-math">p</span> 是否为一个统计量？<span class="blank"></span>（填“是”或“否”），当 <span class="tex-math">p</span> 小于 <span class="tex-math">0.05</span> 时拒绝原假设导致的第一类错误率（）（单选）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p>等于 <span class="tex-math">0.05</span></p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p>大于 <span class="tex-math">0.05</span></p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p>小于 <span class="tex-math">0.05</span></p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p>不能确定</p>
</dd>
</dl>
<p><strong>【解答】</strong> D。<span class="exam-note">（注：原解答未填写第一空（<span class="tex-math">p</span> 仅依赖样本观测值，故为统计量）；另因分布离散性，Fisher 精确检验的实际第一类错误率保证不超过 <span class="tex-math">0.05</span>）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（4 分）负二项分布关于计数测度的密度函数为 <span class="tex-math">\dfrac{\Gamma(y + k)}{\Gamma(k)\Gamma(y + 1)}\left(\dfrac{k}{\mu + k}\right)^k \left(1 - \dfrac{k}{\mu + k}\right)^y</span>，<span class="tex-math">y = 0, 1, 2, \dots</span>，其为指数族分布（至少一个未知参数）的一个条件是 <span class="blank"></span>，此时自然参数为 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">k</span> 固定，<span class="tex-math">\log\!\left(1 - \dfrac{k}{\mu + k}\right)</span>（或 <span class="tex-math">\log\dfrac{\mu}{\mu + k}</span>）。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（3 分）在回溯性研究中，关于 logistic 回归和 probit 回归的说法正确的有（）（多选）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p>斜率同时等于 <span class="tex-math">0</span> 或同时不等于 <span class="tex-math">0</span></p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p>斜率可以一个为 <span class="tex-math">0</span> 一个不为 <span class="tex-math">0</span></p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p>预测结果一般接近</p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p>预测结果一般相差较大</p>
</dd>
</dl>
<p><strong>【解答】</strong> B, C。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（4 分）在实际问题中，为避免估计高维冗余参数，可以采用条件似然进行统计推断，其关键步骤是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> （1）找冗余参数的充分统计量，（2）求给定该充分统计量时的条件似然函数并极大化之。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（8 分）假设在两场比赛中姚明的投篮命中率均比易建联高，则易建联的平均投篮命中率是否可能比姚明更高？如果可能，请构造一个具体的数值例子加以说明。</p>
<p><strong>【解答】</strong> 可能。构造的例子需确保：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>单场比赛中姚明的投篮命中率高于易建联；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>易建联在两场比赛的平均命中率高于姚明。</p>
</dd>
</dl>
<p><span class="exam-note">（注：原解答未给出具体数值例子）</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（16 分）用 <span class="tex-math">D</span> 表示个体患某疾病这一事件，<span class="tex-math">E</span> 表示个体暴露于某风险这一事件，则称 <span class="tex-math tex-display">AR = 1 - P(D \mid \bar{E}) / P(D)</span> 为可归因风险。现随机地从人群中找 <span class="tex-math">n</span> 个暴露于风险的个体和 <span class="tex-math">n</span> 个未暴露于风险的个体，发现其中分别有 <span class="tex-math">n_1</span> 和 <span class="tex-math">n_2</span> 个人患病，设人群中暴露于风险的比例 <span class="tex-math">\pi</span> 已知。</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>求 <span class="tex-math">AR</span> 的一个相合估计量 <span class="tex-math">\widehat{AR}</span>；</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>求 <span class="tex-math">\widehat{AR}</span> 的渐近分布，据此构造 <span class="tex-math">AR</span> 的近似水平为 <span class="tex-math">1 - \alpha</span> 的置信区间；</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>将 <span class="tex-math">AR</span> 写成关于相对风险 <span class="tex-math">RR = P(D \mid E) / P(D \mid \bar{E})</span> 的函数，则 <span class="tex-math">\pi</span> 未知时能否利用该关系式估计 <span class="tex-math">RR</span>？简要说明理由。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>因为 <span class="tex-math tex-display">\begin{align*}
    P(D) &amp;= P(D \mid \bar{E})P(\bar{E}) + P(D \mid \bar{E})P(\bar{E}) \\
         &amp;= P(D \mid \bar{E})\pi + P(D \mid \bar{E})(1 - \pi),
\end{align*}</span> <span class="exam-errata">（勘误：两行首项中的 <span class="tex-math">\bar{E}</span> 均应为 <span class="tex-math">E</span>，即 <span class="tex-math">P(D \mid E)P(E) = P(D \mid E)\pi</span>）</span> 所以 <span class="tex-math tex-display">\widehat{AR} = 1 - \frac{n_2/n}{(n_1/n)\pi + (n_2/n)(1 - \pi)} = 1 - \frac{n_2}{n_1\pi + n_2(1 - \pi)}.</span></p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>记 <span class="tex-math">\hat{\pi} = (\hat{\pi}_1, \hat{\pi}_2) = \left(\dfrac{n_1}{n}, \dfrac{n_2}{n}\right)</span>，则 <span class="tex-math tex-display">\hat{\pi} \to AR\left(\begin{pmatrix} \pi_1 \\ \pi_2 \end{pmatrix}, \frac{1}{n}\begin{pmatrix} \pi_1(1 - \pi_1) &amp; 0 \\ 0 &amp; \pi_2(1 - \pi_2) \end{pmatrix}\right),</span> <span class="exam-errata">（勘误：此处 <span class="tex-math">AR</span> 应为渐近正态记号 <span class="tex-math">AN</span>）</span> 从而由 <span class="tex-math">\delta</span> 法知 <span class="tex-math">\widehat{AR} \to AN(AR, \sigma^2(\pi))</span>，其中 <span class="tex-math tex-display">\sigma^2(\pi) = \frac{\pi^2 n_1 n_2 \bigl[n_2(1 - n_1/n) + n_1(1 - n_2/n)\bigr]}{[(1 - \pi)n_1 + \pi n_2]^4}.</span> <span class="exam-errata">（勘误：此式实为渐近方差的代入估计量，且分母误将 <span class="tex-math">\pi</span> 与 <span class="tex-math">1 - \pi</span> 互换，应为 <span class="tex-math">[\pi n_1 + (1 - \pi)n_2]^4</span>）</span> 所以 <span class="tex-math">AR</span> 的近似水平 <span class="tex-math">(1 - \alpha)100\%</span> 的 CI 为 <span class="tex-math">\widehat{AR} \pm u_{\alpha/2}\sigma(\pi)</span>。</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p><span class="tex-math">AR</span> 在 <span class="tex-math">\pi</span> 未知时不可相合估计，但 <span class="tex-math">RR</span> 可相合估计。<span class="exam-note">（注：原解答未写出 <span class="tex-math">AR</span> 关于 <span class="tex-math">RR</span> 的显式函数及简要理由）</span></p>
</dd>
</dl>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（15 分）配对随机变量 <span class="tex-math">(X, Y)</span> 的 <span class="tex-math">n</span> 个 i.i.d. 观测结果可以汇总为 <span class="tex-math">2 \times 2</span> 列联表（总体平均表），也可以表示成 <span class="tex-math">n</span> 个 <span class="tex-math">2 \times 2</span> 列联表（特定个体表）。</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>试证明相应的 McNemar 检验统计量和 CMH 检验统计量相等： <span class="tex-math tex-display">\frac{(n_{12} - n_{21})^2}{n_{12} + n_{21}} = \frac{\left[\sum_{k=1}^{n}(n_{11k} - n_{1+k}n_{+1k}/n_{++k})\right]^2}{\sum_{k=1}^{n} n_{1+k}n_{+1k}n_{2+k}n_{+2k}/[n_{++k}^2(n_{++k} - 1)]},</span> 其中 <span class="tex-math">n_{ij}</span> 为总体列联表计数，<span class="tex-math">n_{ijk}</span> 为特定个体表计数，<span class="tex-math">n_{i+k} = \sum_{j=1}^{2} n_{ijk}</span>，<span class="tex-math">n_{+jk} = \sum_{i=1}^{2} n_{ijk}</span>，<span class="tex-math">n_{++k} = \sum_{i=1}^{2}\sum_{j=1}^{2} n_{ijk}</span>。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>上述两个检验统计量是否适用于配对病例-对照数据？简要说明理由。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>首先，<span class="tex-math">n_{1+k} = n_{2+k} = 1</span>，<span class="tex-math">n_{++k} = 2</span>。其次，根据 4 种不同情形得到下表：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">n_{11k}</span></th>
<th style="text-align: center;"><span class="tex-math">n_{+1k}</span></th>
<th style="text-align: center;"><span class="tex-math">n_{11k} - \frac{1}{2}n_{+1k}</span></th>
<th style="text-align: center;"><span class="tex-math">n_{+1k}(2 - n_{+1k})</span></th>
<th style="text-align: center;">计数</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">2</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">n_{11}</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">\frac{1}{2}</span></td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">n_{12}</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">-\frac{1}{2}</span></td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">n_{21}</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">n_{22}</span></td>
</tr>
</tbody>
</table>
</div>
<p>因此 <span class="tex-math tex-display">\begin{align*}
    \text{左式} &amp;= \Bigl[\sum_k \bigl(n_{11k} - \tfrac{1}{2}n_{+1k}\bigr)\Bigr]^2 \Big/ \sum_k n_{+1k}(2 - n_{+1k})/4 \\
                &amp;= \bigl(\tfrac{1}{2}n_{12} - \tfrac{1}{2}n_{21}\bigr)^2 \Big/ \tfrac{1}{4}(n_{12} + n_{21}) \\
                &amp;= \frac{(n_{12} - n_{21})^2}{n_{12} + n_{21}} = \text{右边}.
\end{align*}</span> <span class="exam-errata">（勘误：此处“左式”与“右边”写反，应分别对应题干等式的右式（CMH）与左式（McNemar））</span></p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>适用，因为检验对象是优势比，其在病例-对照研究中可相合估计。</p>
</dd>
</dl>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>（20 分）考虑如下一类特殊的相依 <span class="tex-math">k</span>（<span class="tex-math">&gt; 1</span>）重 Bernoulli 试验：记 <span class="tex-math">k</span> 个试验结果为 <span class="tex-math">Y_1, \dots, Y_k</span>，设给定 <span class="tex-math">p</span> 时 <span class="tex-math">Y_1, \dots, Y_k</span> 相互独立且都服从参数为 <span class="tex-math">p</span> 的 Bernoulli 分布，并且 <span class="tex-math">p</span> 服从均值为 <span class="tex-math">\mu</span>、标准差为 <span class="tex-math">\sigma</span>（<span class="tex-math">&gt; 0</span>）的 beta 分布。</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>试求 <span class="tex-math">Y = \sum_{l=1}^{k} Y_l</span> 的均值与方差。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>(i) 中结果与参数为 <span class="tex-math">k</span> 和 <span class="tex-math">\mu</span> 的二项分布的均值和方差比较有何异同？试直观解释造成差异的原因。</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>考虑将 <span class="tex-math">\bm{Y} = (Y_1, \dots, Y_k)</span> 作为响应变量，<span class="tex-math">X</span> 作为自变量，对 <span class="tex-math">(\bm{Y}, X)</span> 的 <span class="tex-math">n</span> 个独立观测建立多类别 logit 回归模型，则相应统计推断应如何进行适当调整？</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>因为 <span class="tex-math">Y_l \mid p \sim B(1, p)</span>，<span class="tex-math">p \sim (\mu, \sigma^2)</span>，所以 <span class="tex-math tex-display">EY_l = E[E(Y_l \mid p)] = Ep = \mu \implies EY = k\mu.</span> <span class="tex-math tex-display">\begin{align*}
    \mathrm{var}(Y) &amp;= E[\mathrm{var}(Y \mid p)] + \mathrm{var}[E(Y \mid p)] \\
                    &amp;= E[kp(1 - p)] + \mathrm{var}(kp) \\
                    &amp;= k\mu - k(\sigma^2 + \mu^2) + k^2\sigma^2 \\
                    &amp;= k\mu(1 - \mu) + k(k - 1)\sigma^2.
\end{align*}</span></p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>两者均值都是 <span class="tex-math">k\mu</span>。当 <span class="tex-math">k &gt; 1</span> 时，<span class="tex-math">Y</span> 的方差大于 <span class="tex-math">B(k, \mu)</span> 的方差 <span class="tex-math">k\mu(1 - \mu)</span>，差异来源于 <span class="tex-math">p</span> 的随机性。</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>方差估计应进行调整，可考虑引入一个散布参数。</p>
</dd>
</dl>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>（25 分）设某基因座上有两个等位基因 <span class="tex-math">\mathrm{A}</span> 和 <span class="tex-math">\mathrm{B}</span>（在人群中的频率分别为 <span class="tex-math">p</span> 和 <span class="tex-math">q = 1 - p</span>），记基因型 <span class="tex-math">\mathrm{AA}</span>、<span class="tex-math">\mathrm{AB}</span>、<span class="tex-math">\mathrm{BB}</span> 的频率为 <span class="tex-math">p^2 + fpq</span>、<span class="tex-math">2(1 - f)pq</span> 和 <span class="tex-math">q^2 + fpq</span>，其中 <span class="tex-math">f</span> 为近交系数。从人群中抽得一个简单随机样本，统计得到样本中基因型为 <span class="tex-math">\mathrm{AA}</span>、<span class="tex-math">\mathrm{AB}</span>、<span class="tex-math">\mathrm{BB}</span> 的个体数分别为 <span class="tex-math">n_0</span>、<span class="tex-math">n_1</span>、<span class="tex-math">n_2</span>。求假设检验问题 <span class="tex-math">H_0 : f = 0 \leftrightarrow H_1 : f \ne 0</span> 的似然比统计量 <span class="tex-math">\mathrm{LR}</span>、Wald 统计量 <span class="tex-math">W</span> 和得分统计量 <span class="tex-math">S</span>。</p>
<p><strong>【解答】</strong> 似然函数为 <span class="tex-math tex-display">L(p, f) = (p^2 + fpq)^{n_0}[2(1 - f)pq]^{n_1}(q^2 + fpq)^{n_2},</span> 故似然比统计量为 <span class="tex-math tex-display">LR = 2\log\frac{(n_0/n)^{n_0}(n_1/n)^{n_1}(n_2/n)^{n_2}}{\tilde{p}^{2n_0}[2\tilde{p}(1 - \tilde{p})]^{n_1}(1 - \tilde{p})^{2n_1}},\qquad \text{其中 } \tilde{p} = \frac{2n_0 + n_1}{2n} \text{ 为 } H_0 \text{ 之下 } p \text{ 的 MLE。}</span> <span class="exam-errata">（勘误：分母末项指数误写为 <span class="tex-math">2n_1</span>，应为 <span class="tex-math">2n_2</span>）</span></p>
<p>记 <span class="tex-math">p_0 = p^2 + fpq</span>，<span class="tex-math">p_1 = 2(1 - f)pq</span>，<span class="tex-math">p_2 = q^2 + fpq</span>，则 <span class="tex-math">\hat{p}_0 = n_0/n</span>，<span class="tex-math">\hat{p}_1 = n_1/n</span>，<span class="tex-math">\hat{p}_2 = n_2/n</span> 分别为 <span class="tex-math">p_0, p_1, p_2</span> 的 MLE。联立 <span class="tex-math">\hat{p}_0 = p + fpq</span>，<span class="tex-math">\hat{p}_1 = 2(1 - f)pq</span>，解得 <span class="tex-math">p</span> 与 <span class="tex-math">f</span> 的 MLE<span class="exam-errata">（勘误：联立首式右端 <span class="tex-math">p</span> 漏写平方，应为 <span class="tex-math">\hat{p}_0 = p^2 + fpq</span>）</span>： <span class="tex-math tex-display">\hat{p} = \frac{2\hat{p}_0 + \hat{p}_1}{2} = \tilde{p}, \qquad \hat{f} = \frac{\hat{p}_0 - \hat{p}^2}{\hat{p}\hat{q}} = \frac{4n_0 n_2 - n_1^2}{(2n_0 + n_1)(2n_2 + n_1)}.</span> 计算 <span class="tex-math">l(p, f) = \log L(p, f)</span> 的一、二阶导函数，代入 Wald 与得分统计量表达式： <span class="tex-math tex-display">\begin{align*}
  W &amp;= \hat{f}^2\bigl[\ddot{l}_{ff}(\hat{p}, \hat{f}) - \ddot{l}_{fp}^2(\hat{p}, \hat{f})\ddot{l}_{pp}^{-1}(\hat{p}, \hat{f})\bigr], \\
  S &amp;= \ddot{l}_f^2(\tilde{p}, 0) \Big/ \bigl[\ddot{l}_{ff}(\tilde{p}, 0) - \ddot{l}_{fp}^2(\tilde{p}, 0)\ddot{l}_{pp}^{-1}(\tilde{p}, 0)\bigr].
\end{align*}</span> <span class="exam-errata">（勘误：样本 Fisher 信息阵为 <span class="tex-math">-\ddot{l}</span>，故 <span class="tex-math">W</span> 的方括号前及 <span class="tex-math">S</span> 的分母前均漏写负号；另 <span class="tex-math">S</span> 分子中的 <span class="tex-math">\ddot{l}_f^2</span> 应为一阶导数的平方 <span class="tex-math">\dot{l}_f^2</span>）</span><span class="exam-note">（注：原解答未将 <span class="tex-math">W</span> 与 <span class="tex-math">S</span> 进一步展开为关于 <span class="tex-math">n_0, n_1, n_2</span> 的显式表达式）</span></p>
</dd>
</dl>
</div>
