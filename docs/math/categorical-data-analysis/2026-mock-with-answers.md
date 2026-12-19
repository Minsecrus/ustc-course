---
title: "2026 年属性数据分析模拟试卷及参考解答"
---

# 2026 年属性数据分析模拟试卷及参考解答

<div class="exam-links">

[试题](/math/categorical-data-analysis/2026-mock) / [答案](/math/categorical-data-analysis/2026-mock-answers) / **试题+答案** · [下载 PDF（116 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/categorical-data-analysis/pdf/2026-mock-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/categorical-data-analysis/latex/2026-mock/2026-mock.tex)

</div>

## 一、填空/选择题（共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>（3 分）设 <span class="tex-math">(Y_1, Y_2, Y_3) \sim \operatorname{Mult}(N; \pi_1, \pi_2, \pi_3)</span>。令 <span class="tex-math">A = Y_1 + Y_2</span>，<span class="tex-math">B = Y_2 + Y_3</span>，则 <span class="tex-math">\operatorname{Cov}(A, B) = \underline{\hspace{2.5cm}}</span>，<span class="tex-math">\rho(A, B) = \underline{\hspace{3cm}}</span>。</p>
<p><strong>【解答】</strong> 因 <span class="tex-math">A = N - Y_3</span>，<span class="tex-math">B = N - Y_1</span>， <span class="tex-math tex-display">\operatorname{Cov}(A, B) = \operatorname{Cov}(Y_3, Y_1) = -N\pi_1\pi_3.</span> 又 <span class="tex-math">\operatorname{Var}(A) = N(1 - \pi_3)\pi_3</span>，<span class="tex-math">\operatorname{Var}(B) = N(1 - \pi_1)\pi_1</span>，故 <span class="tex-math tex-display">\rho(A, B) = -\frac{\pi_1\pi_3}{\sqrt{\pi_3(1 - \pi_3)\pi_1(1 - \pi_1)}} = -\sqrt{\frac{\pi_1\pi_3}{(1 - \pi_1)(1 - \pi_3)}}.</span></p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>（3 分）Fisher 精确检验的 <span class="tex-math">P</span> 值 <span class="tex-math">p</span> 是否为统计量？<span class="blank"></span>（填“是”或“否”）。采用规则 <span class="tex-math">p &lt; 0.05</span> 拒绝原假设时，第一类错误率 <span class="blank"></span> <span class="tex-math">0.05</span>（填“等于/不大于/不小于/不能确定”）。</p>
<p><strong>【解答】</strong> 是；不大于。Fisher 精确检验在离散分布下通常偏保守，拒绝概率不超过名义水平。</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>（2 分）在病例–对照研究中，若前瞻性关系满足 <span class="tex-math">\operatorname{logit} P(Y = 1 \mid x) = \alpha + \beta^\top x</span>，通常可以相合估计的是 <span class="blank"></span>，通常不能直接相合估计的是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 可相合估计斜率参数 <span class="tex-math">\beta</span> 以及由斜率给出的暴露优势比；通常不能直接相合估计截距 <span class="tex-math">\alpha</span>、发病概率或风险比。</p>
</dd>
<dt><span>4)</span></dt>
<dd>
<p>（3 分）广义线性模型由三部分构成：<span class="blank"></span>、<span class="blank"></span>、<span class="blank"></span>。二项分布的典则联系函数是 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 随机部分、系统部分、联系函数；二项分布典则联系为 <span class="tex-math">\operatorname{logit}</span>。</p>
</dd>
<dt><span>5)</span></dt>
<dd>
<p>（2 分）Poisson 回归 <span class="tex-math">\log \mu_i = \log t_i + \alpha + \beta x_i</span> 中，<span class="tex-math">\log t_i</span> 称为 <span class="blank"></span>；在暴露量相同且其他变量不变时，<span class="tex-math">x</span> 增加 1，均值/率乘以 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> offset（偏置项/暴露量偏置项）；乘以 <span class="tex-math">\exp(\beta)</span>。</p>
</dd>
<dt><span>6)</span></dt>
<dd>
<p>（3 分）配对二分数据表中，不一致对计数为 <span class="tex-math">n_{10}</span> 与 <span class="tex-math">n_{01}</span>。McNemar 检验统计量为 <span class="blank"></span>；在原假设下，给定 <span class="tex-math">n^* = n_{10} + n_{01}</span> 后，<span class="tex-math">n_{10} \mid n^* \sim \underline{\hspace{2.5cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">W = \frac{(n_{10} - n_{01})^2}{n_{10} + n_{01}}, \qquad n_{10} \mid n^* \sim B(n^*, 1/2).</span></p>
</dd>
<dt><span>7)</span></dt>
<dd>
<p>（3 分）名义三类别响应以第 3 类为基线：<span class="tex-math">\log(\pi_1/\pi_3) = \eta_1</span>，<span class="tex-math">\log(\pi_2/\pi_3) = \eta_2</span>。则 <span class="tex-math">\pi_1 = \underline{\hspace{2.8cm}}</span>，<span class="tex-math">\pi_2 = \underline{\hspace{2.8cm}}</span>，<span class="tex-math">\pi_3 = \underline{\hspace{2.8cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\pi_1 = \frac{\mathrm{e}^{\eta_1}}{1 + \mathrm{e}^{\eta_1} + \mathrm{e}^{\eta_2}}, \qquad \pi_2 = \frac{\mathrm{e}^{\eta_2}}{1 + \mathrm{e}^{\eta_1} + \mathrm{e}^{\eta_2}}, \qquad \pi_3 = \frac{1}{1 + \mathrm{e}^{\eta_1} + \mathrm{e}^{\eta_2}}.</span></p>
</dd>
<dt><span>8)</span></dt>
<dd>
<p>（2 分）Poisson GLM 出现超散布时，常用 <span class="tex-math">\hat{\phi} = \underline{\hspace{2.2cm}}</span> 估计散布参数，并将常规模型标准误乘以 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\hat{\phi} = X^2/\mathit{df}</span>；乘以 <span class="tex-math">\sqrt{\hat{\phi}}</span>。</p>
</dd>
<dt><span>9)</span></dt>
<dd>
<p>（2 分）<span class="tex-math">2 \times 2</span> 表中 <span class="tex-math">\mathrm{OR} = 1</span> 等价于 <span class="blank"></span>。在疾病罕见时，<span class="tex-math">\mathrm{OR}</span> 近似 <span class="blank"></span>；病例–对照研究通常能稳健估计 <span class="blank"></span>，而不能直接估计 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 独立；<span class="tex-math">\mathrm{RR}</span>；<span class="tex-math">\mathrm{OR}</span>；<span class="tex-math">\mathrm{RR}</span> 或风险本身。</p>
</dd>
<dt><span>10)</span></dt>
<dd>
<p>（2 分）采用条件似然处理高维冗余参数的关键步骤是：<span class="blank"></span>；</p>
<p>然后 <span class="blank"></span>。</p>
<p><strong>【解答】</strong> 找到冗余参数的充分统计量；给定该统计量构造条件似然并对感兴趣参数极大化。</p>
</dd>
</dl>
</div>

## 二、解答题（共 75 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>（10 分）某疾病检测试剂的灵敏度为 <span class="tex-math">0.92</span>，特异度为 <span class="tex-math">0.96</span>。</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>若人群患病率为 <span class="tex-math">0.005</span>，求阳性预测值 <span class="tex-math">\mathrm{PPV}</span>，并说明阳性结果是否足以支持大规模确诊决策。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>若人群患病率为 <span class="tex-math">0.10</span>，再次求 <span class="tex-math">\mathrm{PPV}</span>。简要解释患病率为何会显著影响 <span class="tex-math">\mathrm{PPV}</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 由 Bayes 公式， <span class="tex-math tex-display">\mathrm{PPV} = \frac{p \cdot \mathrm{sens}}{p \cdot \mathrm{sens} + (1 - p)(1 - \mathrm{spec})}.</span></p>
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
<p>（10 分）构造一个具体数值例子说明 Simpson 悖论：在青年组和老年组内，甲地死亡率都高于乙地；但不分层合并后，乙地总体死亡率高于甲地。请给出表格并解释原因。</p>
<p><strong>【解答】</strong> 一个例子如下：</p>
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
<p>（15 分）两组随访数据如下，设事件数服从独立 Poisson 分布，并建立 <span class="tex-math">\log \mu_i = \log t_i + \alpha + \beta x_i</span>，其中 <span class="tex-math">x = 1</span> 表示处理组，<span class="tex-math">x = 0</span> 表示对照组。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;">组别</th>
<th style="text-align: center;"><span class="tex-math">x</span></th>
<th style="text-align: center;">事件数 <span class="tex-math">y</span></th>
<th style="text-align: center;">暴露量 <span class="tex-math">t</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">对照组</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">24</td>
<td style="text-align: center;">1200</td>
</tr>
<tr>
<td style="text-align: left;">处理组</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">18</td>
<td style="text-align: center;">1800</td>
</tr>
</tbody>
</table>
</div>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>求 <span class="tex-math">\hat{\alpha}, \hat{\beta}</span>，并解释 <span class="tex-math">\exp(\hat{\beta})</span>。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>构造率比 <span class="tex-math">\exp(\beta)</span> 的近似 <span class="tex-math">95\%</span> Wald 置信区间。</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>用 Wald 检验检验 <span class="tex-math">H_0 : \beta = 0</span>，给出统计量和近似 <span class="tex-math">P</span> 值。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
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
<p>（15 分）二值解释变量 <span class="tex-math">X</span> 与二值响应 <span class="tex-math">Y</span> 的独立样本列联表如下：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;"></th>
<th style="text-align: center;"><span class="tex-math">Y = 1</span></th>
<th style="text-align: center;"><span class="tex-math">Y = 0</span></th>
<th style="text-align: center;">合计</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><span class="tex-math">X = 1</span></td>
<td style="text-align: center;">45</td>
<td style="text-align: center;">55</td>
<td style="text-align: center;">100</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">X = 0</span></td>
<td style="text-align: center;">25</td>
<td style="text-align: center;">75</td>
<td style="text-align: center;">100</td>
</tr>
</tbody>
</table>
</div>
<p>考虑 logistic 模型 <span class="tex-math">P(Y = 1 \mid X = x) = \operatorname{expit}(\alpha + \beta x)</span>。</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>求 <span class="tex-math">\hat{\alpha}, \hat{\beta}</span>，并给出 <span class="tex-math">\mathrm{OR} = \exp(\beta)</span> 的估计及 <span class="tex-math">95\%</span> Wald 置信区间。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>在 <span class="tex-math">H_0 : \beta = 0</span> 下求得分检验统计量，并说明其与 <span class="tex-math">2 \times 2</span> 独立性 Pearson 卡方检验的关系。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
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
<p>（10 分）某名义三分类响应 <span class="tex-math">Y \in \{A, B, C\}</span> 以 <span class="tex-math">C</span> 为基线，拟合模型 <span class="tex-math tex-display">\log \frac{\pi_A}{\pi_C} = -1 + 0.4x, \qquad \log \frac{\pi_B}{\pi_C} = 0.5 - 0.2x.</span></p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>求 <span class="tex-math">x = 2</span> 时三个类别的拟合概率。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>解释两个斜率系数的含义。</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>若去掉 <span class="tex-math">x</span> 后模型离差为 <span class="tex-math">138.6</span>，完整模型离差为 <span class="tex-math">128.8</span>，检验 <span class="tex-math">x</span> 的整体作用。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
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
<p>（15 分）同一批 <span class="tex-math">n = 200</span> 个对象接受两种二分判断方法 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span>，配对结果如下：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;"></th>
<th style="text-align: center;"><span class="tex-math">Y = 1</span></th>
<th style="text-align: center;"><span class="tex-math">Y = 0</span></th>
<th style="text-align: center;">合计</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><span class="tex-math">X = 1</span></td>
<td style="text-align: center;">60</td>
<td style="text-align: center;">28</td>
<td style="text-align: center;">88</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">X = 0</span></td>
<td style="text-align: center;">12</td>
<td style="text-align: center;">100</td>
<td style="text-align: center;">112</td>
</tr>
</tbody>
</table>
</div>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>估计两个边缘成功率之差 <span class="tex-math">P(X = 1) - P(Y = 1)</span>，并给出近似 <span class="tex-math">95\%</span> Wald 置信区间。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>作 McNemar 检验，给出统计量与近似 <span class="tex-math">P</span> 值。</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>写出配对条件 logistic 模型中只由不一致对贡献的条件似然，并估计配对优势比及其 <span class="tex-math">95\%</span> Wald 置信区间。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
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
