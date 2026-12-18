---
title: "2021 年春季学期回归分析期末试卷"
---

# 2021 年春季学期回归分析期末试卷

<div class="exam-links">

[下载 PDF（112 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/regression-analysis-stat/pdf/2021-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/regression-analysis-stat/latex/2021-spring-final/2021-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20分）为了研究汽车汽油销售量与汽油税率的关系，一项研究对 2001 年美国 51 个州或地区的数据集 <code>fuel2001</code> 进行了回归分析。该数据的变量包括 <code>Fuel</code>（人均汽油销售量，单位：加仑）、<code>Tax</code>（汽油税率，单位：美分/加仑）、<code>Drivers</code>（1000 人中持驾照的平均人数）、<code>Income</code>（人均收入，单位 1000 美元）、<code>Miles</code>（国有公路长度，单位英里）。下面是 R 软件的部分输出结果汇总（含截距项，但下述结果中没有列出）：</p>
<div class="center">
<div class="tcolorbox">
<p><strong>Call:</strong> <code>lm(formula = Fuel ~ Tax + Drivers + Income + Miles, data = fuel2001)</code><br />
<strong>Coefficients:</strong><br />
</p>
<table>
<tbody>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: center;"><strong>Estimate</strong></td>
<td style="text-align: center;"><strong>Std. Error</strong></td>
<td style="text-align: center;"><strong>t value</strong></td>
<td style="text-align: center;"><strong>Pr(<span class="tex-math">&gt;|t|</span>)</strong></td>
</tr>
<tr>
<td style="text-align: left;">(Intercept)</td>
<td style="text-align: center;">-</td>
<td style="text-align: center;">-</td>
<td style="text-align: center;">-</td>
<td style="text-align: center;">-</td>
</tr>
<tr>
<td style="text-align: left;">Tax</td>
<td style="text-align: center;"><span class="tex-math">-4.200</span></td>
<td style="text-align: center;"><span class="tex-math">2.100</span></td>
<td style="text-align: center;"><span class="blank"></span></td>
<td style="text-align: center;"><span class="tex-math">0.0460</span></td>
</tr>
<tr>
<td style="text-align: left;">Drivers</td>
<td style="text-align: center;"><span class="tex-math">0.535</span></td>
<td style="text-align: center;"><span class="blank"></span></td>
<td style="text-align: center;"><span class="tex-math">3.898</span></td>
<td style="text-align: center;"><span class="tex-math">0.0003</span></td>
</tr>
<tr>
<td style="text-align: left;">Income</td>
<td style="text-align: center;"><span class="blank"></span></td>
<td style="text-align: center;"><span class="tex-math">2.205</span></td>
<td style="text-align: center;"><span class="tex-math">-3.236</span></td>
<td style="text-align: center;"><span class="tex-math">0.0020</span></td>
</tr>
<tr>
<td style="text-align: left;">Miles</td>
<td style="text-align: center;"><span class="tex-math">0.402</span></td>
<td style="text-align: center;"><span class="tex-math">0.187</span></td>
<td style="text-align: center;"><span class="blank"></span></td>
<td style="text-align: center;"><span class="blank"></span></td>
</tr>
</tbody>
</table>
<p><br />
Residual standard error: <span class="tex-math">67.17</span><br />
Multiple R-Squared: <span class="tex-math">0.476</span><br />
F-statistic: <span class="blank"></span> on <span class="blank"></span> and <span class="blank"></span> degrees of freedom</p>
</div>
</div>
<p>(a) 请填写 – 处的数字（其中 处填写大于还是小于 <span class="tex-math">0.05</span>， 为 <span class="tex-math">F</span> 检验的值， 和 处为 <span class="tex-math">F</span> 检验的两个自由度）。(b) 试解释 <code>Tax</code> 的回归系数估计值 <span class="tex-math">-4.2</span> 的含义。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15分）上题的部分回归诊断图如下。左图中标出了残差绝对值最大的 3 个异常点：WY (Wyoming, 怀俄明)、AK (Alaska, 阿拉斯加) 和 HI (Hawaii, 夏威夷)；右图标出了 Cook 距离最大的三个州或地区：AK、DC (Washington DC, 华盛顿特区) 和 WY。</p>
<div class="center">
<p>［ <span class="tikz-fig"><img src="/assets/math/regression-analysis-stat/2021-spring-final-fig-01.svg" alt="图 1" loading="lazy" /></span> ］</p>
</div>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>从残差图（左图）来看，线性模型的高斯-马尔可夫 (Gauss-Markov) 假设是否满足？如果你认为满足，说明理由；如果不满足，你拟采取什么措施？</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>左图表明 HI 和 AK 的人均汽油销售量偏低，右图表明 AK 是高影响点，而 HI 不是，为什么？</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>根据右图所标的 DC 的位置，说明 DC 的自变量和响应变量各有什么特点，在左图中它大概在哪个位置（边缘还是中间、上方还是下方）？</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（20分）假设独立样本 <span class="tex-math">(x_i, y_i) \in \mathbb{R}^2,\; i = 1, \dots, n</span> 满足下述模型 <span class="tex-math tex-display">y = f(x) + \epsilon, \quad \epsilon \sim (0, \sigma^2), \quad
    f(x) = \begin{cases}
      a, &amp; \text{若 } x \le t \\
      a + b(x - t), &amp; \text{若 } x &gt; t
    \end{cases},</span> 假设 <span class="tex-math">t</span> 已知，且 <span class="tex-math">x_1 \le \dots \le x_m \le t &lt; x_{m+1} \le \dots \le x_n</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>基于 <span class="tex-math">t</span> 之后的数据 <span class="tex-math">(x_i, y_i),\; i = m+1, \dots, n</span>，求出 <span class="tex-math">b</span> 的 LS 估计 <span class="tex-math">\tilde{b}</span> 及其方差。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>写出所有数据 <span class="tex-math">(x_i, y_i),\; i = 1, \dots, n</span> 满足的矩阵-向量形式的线性模型 <span class="tex-math">\mathbf{y} = X \boldsymbol{\beta} + \boldsymbol{\epsilon}</span>，特别地，写出设计阵 <span class="tex-math">X</span> 的具体形式。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>基于上述模型，求解 <span class="tex-math">b</span> 的 LS 估计 <span class="tex-math">\hat{b}</span> 及其方差，简单解释为什么它们与 <span class="tex-math">t</span> 之前的数据有关。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（20分）假设数据 <span class="tex-math">(\mathbf{x}_1, y_1), \dots, (\mathbf{x}_n, y_n)</span> 满足如下线性回归模型 <span class="tex-math tex-display">y_i = \mathbf{x}_i^\top \boldsymbol{\beta} + \epsilon_i, \qquad \epsilon_i,\; i = 1, \dots, n \;\text{iid}\; \sim (0, \sigma^2),</span> 其中 <span class="tex-math">\mathbf{x}_i</span> 为 <span class="tex-math">p \times 1</span> 自变量，其第一个元素为 <span class="tex-math">1</span>. 设 <span class="tex-math">\hat{\boldsymbol{\beta}}</span> 为 <span class="tex-math">\boldsymbol{\beta}</span> 的最小二乘估计。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>假设对某个 <span class="tex-math">1 \le i \le n</span>，<span class="tex-math">\mathbf{x}_i = \bar{\mathbf{x}}</span>，其中 <span class="tex-math">\bar{\mathbf{x}} = \sum_{j=1}^{n} \mathbf{x}_j / n</span> 为自变量的样本平均值。证明拟合值 <span class="tex-math">\hat{y}_i = \bar{y}</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>假设 <span class="tex-math">\mathbf{x}_i</span> 作为设计阵 <span class="tex-math">X</span> 的行向量共出现了 <span class="tex-math">m</span> 次（<span class="tex-math">m \ge 1</span>），假设 <span class="tex-math">X_{(-i)}^\top X_{(-i)}</span> 可逆，其中 <span class="tex-math">X_{(-i)}</span> 是删除 <span class="tex-math">X</span> 第 <span class="tex-math">i</span> 行后的矩阵，则杠杆值 <span class="tex-math">h_{ii} &lt; 1/m</span>。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（25分）假设模型 <span class="tex-math tex-display">\mathbf{y}_{n \times 1} = X_{n \times p} \boldsymbol{\beta}_{p \times 1} + \boldsymbol{\epsilon}_{n \times 1}
    = \sum_{j=1}^{p} \mathbf{x}_j \beta_j + \boldsymbol{\epsilon}, \qquad \boldsymbol{\epsilon} \sim (\mathbf{0}, \sigma^2 I_n),</span> 其中 <span class="tex-math">\boldsymbol{\beta} = (\beta_1, \dots, \beta_p)^\top</span> 为回归系数，设计阵 <span class="tex-math">X = (\mathbf{x}_1, \mathbf{x}_2, \dots, \mathbf{x}_p)</span> 满足条件 <span class="tex-math">X^\top X = I_p</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>基于数据 <span class="tex-math">\mathbf{y}</span> 和 <span class="tex-math">X</span>，求 <span class="tex-math">\beta_j</span> 的最小二乘估计 <span class="tex-math">\hat{\beta}_j</span> 及其方差。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>对任一下标集合 <span class="tex-math">A \subseteq \Omega = \{1, 2, \dots, p\}</span>，定义 <span class="tex-math tex-display">\tilde{\mathbf{y}}^{(A)} = \begin{cases}
        \sum_{j \in A} \mathbf{x}_j \hat{\beta}_j, &amp; \text{若 } A \neq \varnothing\ (\text{空集}) \\
        \mathbf{0}, &amp; \text{若 } A = \varnothing
      \end{cases}.</span> 其均方误差定义为 <span class="tex-math">m(A) = E \|\tilde{\mathbf{y}}^{(A)} - X \boldsymbol{\beta}\|^2</span>。证明：<span class="tex-math">m(A) = |A| \sigma^2 + \sum_{j \notin A} \beta_j^2</span>，其中 <span class="tex-math">|A|</span> 为集合 <span class="tex-math">A</span> 中元素的个数。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>证明如果 <span class="tex-math">\|\boldsymbol{\beta}\|^2 \le \sigma^2</span>，则对任何 <span class="tex-math">A \subseteq \Omega</span> 有 <span class="tex-math">m(\varnothing) \le m(A) \le m(\Omega)</span>。</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>令 <span class="tex-math">\hat{m}(A) = (2|A| - p)\hat{\sigma}^2 + \sum_{j \notin A} \hat{\beta}_j^2</span>，其中 <span class="tex-math">\hat{\sigma}^2 = \mathbf{y}^\top (I_n - X X^\top)\mathbf{y} / (n - p)</span>，证明 <span class="tex-math">\hat{m}(A)</span> 是 <span class="tex-math">m(A)</span> 的无偏估计。</p>
</dd>
<dt><span>(e)</span></dt>
<dd>
<p>最优子集 <span class="tex-math">A_{\mathrm{opt}}</span> 是 <span class="tex-math">\Omega</span> 所有 <span class="tex-math">2^p</span> 个子集中使得 <span class="tex-math">\hat{m}(A)</span> 达到最小的子集。试设计一种算法，只需搜索至多 <span class="tex-math">p+1</span> 个子集即可求出最优子集 <span class="tex-math">A_{\mathrm{opt}}</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
