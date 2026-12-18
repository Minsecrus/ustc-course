---
title: "2022 年春季学期回归分析期中试卷（A 卷）"
---

# 2022 年春季学期回归分析期中试卷（A 卷）

<div class="exam-links">

[下载 PDF（100 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/regression-analysis-sms/pdf/2022-spring-midterm-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/regression-analysis-sms/latex/2022-spring-midterm-a/2022-spring-midterm-a.tex)

</div>

### 一、简答题（共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>（5 分）考虑简单线性回归模型 <span class="tex-math">Y = \beta_0 + \beta_1 X + e</span>，<span class="tex-math">\mathbf{e} \sim \mathrm{N}(\mu, \sigma^2 \mathbf{I})</span>，OLS 估计 <span class="tex-math">\hat{\beta}_0</span> 是否是 <span class="tex-math">\beta_0</span> 的最佳线性无偏估计？说明理由。</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>（5 分）考虑简单线性回归模型 <span class="tex-math">Y = \beta_0 + \beta_1 X + e</span>，随机误差项 <span class="tex-math">\mathbf{e}</span> 服从正态分布，<span class="tex-math">\mathbb{E}\mathbf{e} = \mathbf{0}</span>，<span class="tex-math">\mathrm{Cov}(\mathbf{e}) = \sigma^2 \mathbf{I}</span>。观察下图，请问模型中哪个假设最有可能不成立？</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/regression-analysis-sms/2022-spring-midterm-a-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>（5 分）观察如下由响应变量 <span class="tex-math">Y</span> 和预测变量 <span class="tex-math">X</span> 的观测值经 Box-Cox 变换后其 <span class="tex-math">\log</span> 似然关于参数 <span class="tex-math">\lambda</span> 的函数图，请对 <span class="tex-math">Y</span> 给出合适的 Box-Cox 变换，进而给出变换后的线性回归模型（包括模型假设）。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/regression-analysis-sms/2022-spring-midterm-a-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>（5 分）考虑无截距简单线性回归模型 <span class="tex-math">Y = \beta X + e</span>，<span class="tex-math">e_1, \cdots, e_n</span> 独立且 <span class="tex-math">\mathbb{E}e_i = 0</span>，<span class="tex-math">\mathrm{Var}(e_i) = c\sigma_i^2</span>，<span class="tex-math">i = 1, \cdots, n</span>。其中 <span class="tex-math">\sigma_i^2</span> 已知，<span class="tex-math">c &gt; 0</span> 未知。请给出 <span class="tex-math">\beta</span> 的唯一最小方差无偏估计。</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>（10 分）考虑线性回归模型 <span class="tex-math">\bm{y} = \bm{X}\bm{\beta} + \bm{e}</span>，<span class="tex-math">\mathbf{e} \sim \mathrm{N}(\mu, \sigma^2 \mathbf{I}_n)</span>。记 <span class="tex-math">h_{ii}, \hat{e}_i</span> 分别为第 <span class="tex-math">i</span> 个案例的位势和 OLS 拟合后第 <span class="tex-math">i</span> 个案例的残差，<span class="tex-math">\hat{\sigma}_{(i)}^2</span> 是剔除第 <span class="tex-math">i</span> 个案例后，剩余 <span class="tex-math">n - 1</span> 个案例 OLS 拟合得到的残差均方。证明： <span class="tex-math tex-display">r_i^* = \frac{\hat{e}_i}{\hat{\sigma}_{(i)}\sqrt{1 - h_{ii}}} \sim t_{n-p-1}.</span> 提示：记 <span class="tex-math">\bm{x}_i^T</span> 为 <span class="tex-math">\bm{X}</span> 的第 <span class="tex-math">i</span> 行，<span class="tex-math">\widehat{\bm{\beta}}</span> 和 <span class="tex-math">\widehat{\bm{\beta}}_{(i)}</span> 分别为用 <span class="tex-math">n</span> 个案例和剔除第 <span class="tex-math">i</span> 个案例后剩余 <span class="tex-math">n - 1</span> 个案例拟合得到的 <span class="tex-math">\bm{\beta}_{p\times 1}</span> 的 OLS 估计，满足 <span class="tex-math">\widehat{\bm{\beta}} - \widehat{\bm{\beta}}_{(i)} = \frac{\hat{e}_i}{1 - h_{ii}}(\bm{X}^T \bm{X})^{-1}\bm{x}_i</span>。</p>
</dd>
</dl>
</div>

### 二、计算题（共 70 分，写出必要的公式和计算过程）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>研究某种材料单位体积的质量指标 <span class="tex-math">Y</span> 与成分含量 <span class="tex-math">X</span> 之间的关系，现考虑如下线性回归模型， <span class="tex-math tex-display">Y = \beta_0 + \beta_1 X + e, \quad \mathbf{e} \sim \mathrm{N}(0, \sigma^2 \mathbf{I}_n).</span> 已知样本容量 <span class="tex-math">n = 25</span>，<span class="tex-math">\mathrm{SXX} = 150</span>，<span class="tex-math">\mathrm{SXY} = 450</span>，样本均值 <span class="tex-math">\bar{x} = 3</span>，<span class="tex-math">\bar{y} = 8</span>，利用 OLS 法拟合得到残差平方和 <span class="tex-math">\mathrm{RSS} = 147.2</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>（10 分）求 <span class="tex-math">(\beta_0, \beta_1)</span> 的 OLS 估计 <span class="tex-math">(\hat{\beta}_0, \hat{\beta}_1)</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>（10 分）请检验 <span class="tex-math">H_0\colon \beta_0 = 1</span>，检验水平 <span class="tex-math">\alpha = 0.10</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10 分）考虑某种材料单位体积的质量指标 <span class="tex-math">Y</span> 与成分含量 <span class="tex-math">X</span> 之间的关系，已知样本容量 <span class="tex-math">n = 50</span>，<span class="tex-math">\mathrm{SXX} = 50</span>，<span class="tex-math">\mathrm{SXY} = -30</span>，<span class="tex-math">\mathrm{SYY} = 100</span>，样本均值 <span class="tex-math">\bar{x} = 3</span>，<span class="tex-math">\bar{y} = 2</span>。现利用 OLS 法拟合如下线性回归模型 <span class="tex-math tex-display">Y = \beta_0 + \beta_1 X + e.</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>请给出测定系数 <span class="tex-math">R^2</span>；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>假设 <span class="tex-math">\beta_0 = 0</span>，请给出此时模型的 OLS 拟合回归方程并给出合适的测定系数 <span class="tex-math">R^2</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10 分）考虑某种材料单位体积的质量指标 <span class="tex-math">Y</span> 与成分含量 <span class="tex-math">X</span> 之间的关系，已知样本容量 <span class="tex-math">n = 20</span>，<span class="tex-math">\mathrm{SXX} = 80</span>，样本均值 <span class="tex-math">\bar{x} = 2</span>。现利用 OLS 法拟合得到如下线性拟合回归方程 <span class="tex-math tex-display">\widehat{Y} = 10 - 2X.</span> 已知残差均方 <span class="tex-math">\hat{\sigma}^2 = 9</span>，第 3 个案例数据 <span class="tex-math">x_3 = 6</span>，<span class="tex-math">y_3 = 10</span>，请检验第 3 个案例是否是强影响案例？检验水平 <span class="tex-math">\alpha = 0.10</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（10 分）调查一个家庭每年的生活支出（<span class="tex-math">Y</span>）关于本地人口密度（<span class="tex-math">X_1</span>），人口总数（<span class="tex-math">X_2</span>）以及人均收入（<span class="tex-math">X_3</span>）的线性回归关系：<span class="tex-math">Y = \beta_0 + \beta_1 X_1 + \beta_2 X_2 + \beta_3 X_3 + e</span>。现有一组样本，利用 R 语言中 <code>anova()</code> 函数对数据进行方差分析得到下表：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;">来源</th>
<th style="text-align: center;">自由度（d.f.）</th>
<th style="text-align: center;">平方和（SS）</th>
<th style="text-align: center;">均方（MS）</th>
<th style="text-align: left;"><span class="tex-math">F</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">关于 <span class="tex-math">X_1</span> 的回归</td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">3060</span></td>
<td style="text-align: center;"><span class="tex-math">\delta_3</span></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">经 <span class="tex-math">X_1</span> 调整后关于 <span class="tex-math">X_2</span> 的回归</td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">300</span></td>
<td style="text-align: center;"><span class="tex-math">\delta_4</span></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">经 <span class="tex-math">X_1, X_2</span> 调整后关于 <span class="tex-math">X_3</span> 的回归</td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">\delta_1</span></td>
<td style="text-align: center;"><span class="tex-math">\delta_5</span></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">残差</td>
<td style="text-align: center;"><span class="tex-math">\delta_2</span></td>
<td style="text-align: center;"><span class="tex-math">2400</span></td>
<td style="text-align: center;"><span class="tex-math">\delta_6</span></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">总的</td>
<td style="text-align: center;"><span class="tex-math">19</span></td>
<td style="text-align: center;"><span class="tex-math">6080</span></td>
<td style="text-align: center;"></td>
<td style="text-align: left;"></td>
</tr>
</tbody>
</table>
</div>
<p>部分数据被遮挡。请对如下两个模型比较问题进行 <span class="tex-math">F</span> 检验，并分别回答应选择哪一个模型进行拟合。检验水平 <span class="tex-math">\alpha = 0.10</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">\begin{aligned}[t]
      \text{模型 1：} &amp; Y = \beta_0 + e \\
      \text{模型 2：} &amp; Y = \beta_0 + \beta_1 X_1 + \beta_2 X_2 + e
    \end{aligned}</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">\begin{aligned}[t]
      \text{模型 3：} &amp; Y = \beta_0 + \beta_2 X_2 + \beta_3 X_3 + e \\
      \text{模型 4：} &amp; Y = \beta_0 + \beta_1 X_1 + \beta_2 X_2 + \beta_3 X_3 + e
    \end{aligned}</span></p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（10 分）一公司为了研究产品的营销策略，对产品的销售情况进行了调查。设 <span class="tex-math">Y</span> 表示某市该产品的人均购买量，<span class="tex-math">X_1</span> 表示人均收入，<span class="tex-math">X_2</span> 表示人口密度，共 <span class="tex-math">n = 25</span> 个城市。预测变量的样本均值和校正叉积和如下： <span class="tex-math tex-display">m_1 = 9, \quad m_2 = 8, \quad SX_1X_1 = 100, \quad SX_1X_2 = 50, \quad SX_2X_2 = 100.</span> OLS 拟合回归方程 <span class="tex-math tex-display">\widehat{Y} = 13 + X_1 - 2X_2</span> 残差平方和 <span class="tex-math">\mathrm{RSS} = 660</span>。现利用上述回归方程对第 26 个城市的人均购买量 <span class="tex-math">y_{21}</span> 进行预测，已知 <span class="tex-math">x_{26,1} = 11</span>，<span class="tex-math">x_{26,2} = 6</span>。假设这 26 个城市样本的随机误差项 <span class="tex-math">\vec{e} \sim \mathrm{N}_{26}(\vec{0}, \sigma^2 I_{26})</span>，求这第 26 个城市的人均购买量置信度为 <span class="tex-math">0.9</span> 的预测置信区间。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10 分）调查一个家庭每年的生活支出（<span class="tex-math">Y</span>）关于本地人口密度（<span class="tex-math">X_1</span>），人口总数（<span class="tex-math">X_2</span>）以及人均收入（<span class="tex-math">X_3</span>）的线性回归关系，共 <span class="tex-math">n = 22</span> 个样本，预测变量和响应变量样本均值 <span class="tex-math tex-display">m_1 = 8, \quad m_2 = 3, \quad m_3 = 2, \quad \bar{y} = 220</span> <span class="tex-math">X_1, X_2, X_3</span> 的校正叉积矩阵及其逆矩阵 <span class="tex-math tex-display">X_c^T X_c = \begin{bmatrix} 2140 &amp; 77 &amp; 354 \\ 77 &amp; 25 &amp; 17 \\ 354 &amp; 17 &amp; 112 \end{bmatrix}, \quad
    (X_c^T X_c)^{-1} = 10^{-3} \times \begin{bmatrix} 1 &amp; -1 &amp; -3 \\ -1 &amp; 46 &amp; -4 \\ -3 &amp; -4 &amp; 19 \end{bmatrix}</span> 模型 <span class="tex-math">Y = \beta_0 + \beta_1 X_1 + \beta_2 X_2 + \beta_3 X_3 + e</span> 的 OLS 拟合回归方程为 <span class="tex-math tex-display">\widehat{Y} = 170 + X_1 + 2X_2 + X_3</span> 残差均方 <span class="tex-math">\hat{\sigma}^2 = 4</span>。假设模型随机误差项 <span class="tex-math">\vec{e} \sim \mathrm{N}_n(\vec{0}, \sigma^2 I_n)</span>，请检验 <span class="tex-math">H_0\colon \beta_1 = \beta_2 = \beta_3</span>，检验水平 <span class="tex-math">\alpha = 0.10</span>。</p>
</dd>
</dl>
</div>
