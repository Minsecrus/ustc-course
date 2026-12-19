---
title: "2026 年属性数据分析模拟试卷参考解答"
---

# 2026 年属性数据分析模拟试卷参考解答

<div class="exam-links">

[试题](/math/categorical-data-analysis/2026-mock) / **答案** / [试题+答案](/math/categorical-data-analysis/2026-mock-with-answers) · [下载 PDF（94 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/categorical-data-analysis/pdf/2026-mock-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/categorical-data-analysis/latex/2026-mock/2026-mock.tex)

</div>

## 一、填空/选择题（共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>因 <span class="tex-math">A = N - Y_3</span>，<span class="tex-math">B = N - Y_1</span>， <span class="tex-math tex-display">\operatorname{Cov}(A, B) = \operatorname{Cov}(Y_3, Y_1) = -N\pi_1\pi_3.</span> 又 <span class="tex-math">\operatorname{Var}(A) = N(1 - \pi_3)\pi_3</span>，<span class="tex-math">\operatorname{Var}(B) = N(1 - \pi_1)\pi_1</span>，故 <span class="tex-math tex-display">\rho(A, B) = -\frac{\pi_1\pi_3}{\sqrt{\pi_3(1 - \pi_3)\pi_1(1 - \pi_1)}} = -\sqrt{\frac{\pi_1\pi_3}{(1 - \pi_1)(1 - \pi_3)}}.</span></p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>是；不大于。Fisher 精确检验在离散分布下通常偏保守，拒绝概率不超过名义水平。</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>可相合估计斜率参数 <span class="tex-math">\beta</span> 以及由斜率给出的暴露优势比；通常不能直接相合估计截距 <span class="tex-math">\alpha</span>、发病概率或风险比。</p>
</dd>
<dt><span>4)</span></dt>
<dd>
<p>随机部分、系统部分、联系函数；二项分布典则联系为 <span class="tex-math">\operatorname{logit}</span>。</p>
</dd>
<dt><span>5)</span></dt>
<dd>
<p>offset（偏置项/暴露量偏置项）；乘以 <span class="tex-math">\exp(\beta)</span>。</p>
</dd>
<dt><span>6)</span></dt>
<dd>
<p><span class="tex-math tex-display">W = \frac{(n_{10} - n_{01})^2}{n_{10} + n_{01}}, \qquad n_{10} \mid n^* \sim B(n^*, 1/2).</span></p>
</dd>
<dt><span>7)</span></dt>
<dd>
<p><span class="tex-math tex-display">\pi_1 = \frac{\mathrm{e}^{\eta_1}}{1 + \mathrm{e}^{\eta_1} + \mathrm{e}^{\eta_2}}, \qquad \pi_2 = \frac{\mathrm{e}^{\eta_2}}{1 + \mathrm{e}^{\eta_1} + \mathrm{e}^{\eta_2}}, \qquad \pi_3 = \frac{1}{1 + \mathrm{e}^{\eta_1} + \mathrm{e}^{\eta_2}}.</span></p>
</dd>
<dt><span>8)</span></dt>
<dd>
<p><span class="tex-math">\hat{\phi} = X^2/\mathit{df}</span>；乘以 <span class="tex-math">\sqrt{\hat{\phi}}</span>。</p>
</dd>
<dt><span>9)</span></dt>
<dd>
<p>独立；<span class="tex-math">\mathrm{RR}</span>；<span class="tex-math">\mathrm{OR}</span>；<span class="tex-math">\mathrm{RR}</span> 或风险本身。</p>
</dd>
<dt><span>10)</span></dt>
<dd>
<p>找到冗余参数的充分统计量；给定该统计量构造条件似然并对感兴趣参数极大化。</p>
</dd>
</dl>
</div>

## 二、解答题（共 75 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>由 Bayes 公式， <span class="tex-math tex-display">\mathrm{PPV} = \frac{p \cdot \mathrm{sens}}{p \cdot \mathrm{sens} + (1 - p)(1 - \mathrm{spec})}.</span></p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>当 <span class="tex-math">p = 0.005</span>， <span class="tex-math tex-display">\mathrm{PPV} = \frac{0.005 \times 0.92}{0.005 \times 0.92 + 0.995 \times 0.04} \approx 0.104.</span> 即阳性者中真正患病比例约为 <span class="tex-math">10.4\%</span>，假阳性占多数，不适合仅凭阳性结果作大规模确诊决策，应复核或结合更高特异度检测。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>当 <span class="tex-math">p = 0.10</span>， <span class="tex-math tex-display">\mathrm{PPV} = \frac{0.10 \times 0.92}{0.10 \times 0.92 + 0.90 \times 0.04} \approx 0.719.</span> 患病率越高，阳性样本中真阳性来源越多；患病率很低时，即使特异度较高，庞大的非患病人群仍会产生大量假阳性。</p>
</dd>
</dl>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>一个例子如下：</p>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: center;"></td>
<td colspan="3" style="text-align: center;">甲地</td>
<td colspan="3" style="text-align: center;">乙地</td>
</tr>
<tr>
<td style="text-align: center;">年龄层</td>
<td style="text-align: right;">死亡</td>
<td style="text-align: right;">总数</td>
<td style="text-align: right;">死亡率</td>
<td style="text-align: right;">死亡</td>
<td style="text-align: right;">总数</td>
<td style="text-align: right;">死亡率</td>
</tr>
<tr>
<td style="text-align: center;">青年</td>
<td style="text-align: right;">99</td>
<td style="text-align: right;">9900</td>
<td style="text-align: right;">1.0%</td>
<td style="text-align: right;">5</td>
<td style="text-align: right;">1000</td>
<td style="text-align: right;">0.5%</td>
</tr>
<tr>
<td style="text-align: center;">老年</td>
<td style="text-align: right;">10</td>
<td style="text-align: right;">100</td>
<td style="text-align: right;">10.0%</td>
<td style="text-align: right;">720</td>
<td style="text-align: right;">9000</td>
<td style="text-align: right;">8.0%</td>
</tr>
<tr>
<td style="text-align: center;">合计</td>
<td style="text-align: right;">109</td>
<td style="text-align: right;">10000</td>
<td style="text-align: right;">1.09%</td>
<td style="text-align: right;">725</td>
<td style="text-align: right;">10000</td>
<td style="text-align: right;">7.25%</td>
</tr>
</tbody>
</table>
</div>
<p>分层看，甲地在青年和老年两层的死亡率都高于乙地；但甲地样本几乎都在低风险的青年层，乙地样本大多在高风险的老年层，因此合并后乙地总体死亡率更高。这是年龄构成混杂导致的 Simpson 悖论。</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>两组率分别为 <span class="tex-math tex-display">\hat{\lambda}_0 = \frac{24}{1200} = 0.020, \qquad \hat{\lambda}_1 = \frac{18}{1800} = 0.010.</span> 故 <span class="tex-math tex-display">\hat{\alpha} = \log(0.020) = -3.912, \qquad \hat{\beta} = \log(0.010) - \log(0.020) = \log(0.5) = -0.693.</span> <span class="tex-math">\exp(\hat{\beta}) = 0.5</span>，表示处理组事件发生率估计为对照组的一半。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>对两组 Poisson 率比， <span class="tex-math tex-display">\widehat{\mathit{SE}}(\hat{\beta}) = \sqrt{\frac{1}{18} + \frac{1}{24}} = 0.312.</span> 因此 <span class="tex-math tex-display">\begin{align*}
\beta &amp;: -0.693 \pm 1.96(0.312) = [-1.304, -0.082], \\
\exp(\beta) &amp;: [\mathrm{e}^{-1.304}, \mathrm{e}^{-0.082}] = [0.271, 0.921].
\end{align*}</span></p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p><span class="tex-math tex-display">Z = \frac{-0.693}{0.312} = -2.22, \qquad Z^2 = 4.94.</span> 近似 <span class="tex-math">P</span> 值为 <span class="tex-math">P(\chi_1^2 \ge 4.94) \approx 0.026</span>。在 <span class="tex-math">5\%</span> 水平下拒绝 <span class="tex-math">H_0</span>，处理组率显著较低。</p>
</dd>
</dl>
</dd>
<dt><span>4)</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><span class="tex-math tex-display">\hat{\alpha} = \log \frac{25}{75} = -1.099, \qquad \hat{\beta} = \log \frac{45/55}{25/75} = 0.898.</span> 优势比估计为 <span class="tex-math tex-display">\widehat{\mathrm{OR}} = \mathrm{e}^{0.898} = \frac{45 \times 75}{55 \times 25} = 2.455.</span> 其对数标准误为 <span class="tex-math tex-display">\widehat{\mathit{SE}}\{\log(\widehat{\mathrm{OR}})\} = \sqrt{\frac{1}{45} + \frac{1}{55} + \frac{1}{25} + \frac{1}{75}} = 0.306.</span> 故 <span class="tex-math">95\%</span> Wald 区间为 <span class="tex-math tex-display">\exp\{0.898 \pm 1.96(0.306)\} = [1.347, 4.473].</span></p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>在 <span class="tex-math">H_0</span> 下，公共成功概率估计为 <span class="tex-math">\hat{\pi} = 70/200 = 0.35</span>。得分为 <span class="tex-math tex-display">U_\beta = 45 - 100(0.35) = 10,</span> 校正掉截距后的信息量为 <span class="tex-math tex-display">I_{\beta\beta \cdot \alpha} = \frac{100 \times 100}{200}\hat{\pi}(1 - \hat{\pi}) = 11.375.</span> 故 <span class="tex-math tex-display">S = \frac{U_\beta^2}{I_{\beta\beta \cdot \alpha}} = \frac{100}{11.375} = 8.79.</span> 该统计量恰好等于此 <span class="tex-math">2 \times 2</span> 表独立性检验的 Pearson 卡方统计量，近似 <span class="tex-math">P</span> 值为 <span class="tex-math">P(\chi_1^2 \ge 8.79) \approx 0.0030</span>。</p>
</dd>
</dl>
</dd>
<dt><span>5)</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>当 <span class="tex-math">x = 2</span> 时， <span class="tex-math tex-display">\eta_A = -1 + 0.4(2) = -0.2, \qquad \eta_B = 0.5 - 0.2(2) = 0.1.</span> 分母 <span class="tex-math tex-display">1 + \mathrm{e}^{-0.2} + \mathrm{e}^{0.1} = 2.924.</span> 故 <span class="tex-math tex-display">\hat{\pi}_A = 0.280, \qquad \hat{\pi}_B = 0.378, \qquad \hat{\pi}_C = 0.342.</span></p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p><span class="tex-math">x</span> 增加 <span class="tex-math">1</span>，类别 <span class="tex-math">A</span> 相对基线 <span class="tex-math">C</span> 的 odds 乘以 <span class="tex-math">\mathrm{e}^{0.4} = 1.49</span>；类别 <span class="tex-math">B</span> 相对基线 <span class="tex-math">C</span> 的 odds 乘以 <span class="tex-math">\mathrm{e}^{-0.2} = 0.82</span>。</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>完整模型比约简模型少 <span class="tex-math">2</span> 个参数<span class="exam-errata">（勘误：原文为“少 <span class="tex-math">2</span> 个参数”，应为“多 <span class="tex-math">2</span> 个参数”）</span>，故 <span class="tex-math tex-display">\Delta D = 138.6 - 128.8 = 9.8, \qquad \mathit{df} = 2.</span> 近似 <span class="tex-math">P = P(\chi_2^2 \ge 9.8) = \mathrm{e}^{-9.8/2} \approx 0.00745</span>，说明 <span class="tex-math">x</span> 对名义响应的整体作用显著。</p>
</dd>
</dl>
</dd>
<dt><span>6)</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><span class="tex-math tex-display">\hat{d} = \hat{P}(X = 1) - \hat{P}(Y = 1) = \frac{28 - 12}{200} = 0.080.</span> 配对差的方差估计为 <span class="tex-math tex-display">\widehat{\operatorname{Var}}(\hat{d}) = \frac{1}{n}\left\{\frac{n_{10} + n_{01}}{n} - \hat{d}^2\right\} = \frac{1}{200}(0.2 - 0.0064) = 0.000968,</span> 标准误为 <span class="tex-math">0.0311</span>。<span class="tex-math">95\%</span> Wald 区间为 <span class="tex-math tex-display">0.080 \pm 1.96(0.0311) = [0.019, 0.141].</span></p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p><span class="tex-math tex-display">W = \frac{(28 - 12)^2}{28 + 12} = 6.40.</span> 近似 <span class="tex-math">P = P(\chi_1^2 \ge 6.40) \approx 0.0114</span>，在 <span class="tex-math">5\%</span> 水平下拒绝两个边缘成功率相同的原假设。</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>条件 logistic 中，只有不一致对提供关于 <span class="tex-math">\beta</span> 的信息。若 <span class="tex-math">\beta</span> 表示 <span class="tex-math">X</span> 相对 <span class="tex-math">Y</span> 的 log odds，则 <span class="tex-math tex-display">L_c(\beta) = \left(\frac{\mathrm{e}^\beta}{1 + \mathrm{e}^\beta}\right)^{28}\left(\frac{1}{1 + \mathrm{e}^\beta}\right)^{12}.</span> 因此 <span class="tex-math tex-display">\hat{\beta} = \log \frac{28}{12} = 0.847, \qquad \widehat{\mathrm{OR}}_{\mathrm{paired}} = \frac{28}{12} = 2.333.</span> 标准误为 <span class="tex-math tex-display">\widehat{\mathit{SE}}(\hat{\beta}) = \sqrt{\frac{1}{28} + \frac{1}{12}} = 0.345.</span> <span class="tex-math">95\%</span> Wald 区间为 <span class="tex-math tex-display">\exp\{0.847 \pm 1.96(0.345)\} = [1.187, 4.589].</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
