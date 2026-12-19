---
title: "2022 年秋季学期回归分析期末试卷"
---

# 2022 年秋季学期回归分析期末试卷

<div class="exam-links">

**试题** / [答案](/math/regression-analysis-stat/2022-fall-final-answers) / [试题+答案](/math/regression-analysis-stat/2022-fall-final-with-answers) · [下载 PDF（100 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/regression-analysis-stat/pdf/2022-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/regression-analysis-stat/latex/2022-fall-final/2022-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20分）二选一</p>
<div class="minipage">
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>右图中 <span class="blank"></span> 是回归直线（A：实线 B：虚线）。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>两个以上自变量的回归模型中回归系数与 <span class="blank"></span> 成正比（A：相关系数 B：偏相关系数）。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>线性回归模型中，若某一个自变量与其它变量高度相关，则该变量的回归系数 LS 估计的方差 <span class="blank"></span>（A：很大 B：很大）。<span class="exam-errata">（勘误：原卷 A、B 两选项印重，均为“很大”。）</span></p>
</dd>
</dl>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/regression-analysis-stat/2022-fall-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>(d)</span></dt>
<dd>
<p>简单线性回归中，若自变量的样本方差越大，则斜率项（自变量的回归系数）的最小二乘估计的方差 <span class="blank"></span>（A：越大 B：越小）。</p>
</dd>
<dt><span>(e)</span></dt>
<dd>
<p>若样本点 <span class="tex-math">i</span> 的 <span class="tex-math">h_{ii}</span> 接近于 <span class="tex-math">1</span>，则该点的 <span class="blank"></span> 对回归分析影响较大（A：自变量 B：响应变量）。</p>
</dd>
<dt><span>(f)</span></dt>
<dd>
<p>回归分析中删除一个数据点会导致回归平方和不变或 <span class="blank"></span>（A：增大 B：减少）。</p>
</dd>
<dt><span>(g)</span></dt>
<dd>
<p>回归分析中增加一个变量会导致决定系数不变或 <span class="blank"></span>（A：增大 B：减少）。</p>
</dd>
<dt><span>(h)</span></dt>
<dd>
<p>单因素方差分析模型假定各组的 <span class="blank"></span> 相同（A：均值 B：方差）。</p>
</dd>
<dt><span>(i)</span></dt>
<dd>
<p>两因素方差分析模型同时考虑处理和区组是因为它们可能 <span class="blank"></span>（A：相关 B：不相关）。</p>
</dd>
<dt><span>(j)</span></dt>
<dd>
<p>假设随机选取若干长宽独立的长方形，测量其中一条边的长度 <span class="tex-math">L</span>，并以某种方式近似测得面积 <span class="tex-math">S</span>。拟合回归模型 <span class="tex-math">\log(S) = a + b\log(L) + \epsilon</span>，则 LS 估计 <span class="tex-math">\widehat{b}</span> 的期望等于 <span class="blank"></span>（A：<span class="tex-math">1</span> B：<span class="tex-math">2</span>）。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15分）简要回答</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>假设随机向量 <span class="tex-math">\begin{pmatrix} \mathbf{x} \\ \mathbf{y} \end{pmatrix}</span> 的方差-协方差矩阵为 <span class="tex-math">\begin{pmatrix} \Sigma_{\mathbf{x}\mathbf{x}} &amp; \Sigma_{\mathbf{x}\mathbf{y}} \\ \Sigma_{\mathbf{y}\mathbf{x}} &amp; \Sigma_{\mathbf{y}\mathbf{y}} \end{pmatrix}</span>，写出 <span class="tex-math">\mathbf{y}</span> 关于 <span class="tex-math">\mathbf{x}</span> 的去相关化及其方差。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>应用简单线性回归模型分析 2001 年家庭人口调查数据，拟合得到妻子教育水平（WifeEdLevel，上学的年数）与丈夫教育水平（HusbandEdLevel）的关系如下 <span class="tex-math tex-display">\mathrm{WifeEdLevel} = 5.60 + 0.57 \times \mathrm{HusbandEdLevel} + \mathrm{Residual},</span> 如果公司今年计划送王先生到大学在职培训一年，你是否预期王太太的教育水平会相应地提高 <span class="tex-math">0.57</span>（年）？若不是，解释 <span class="tex-math">0.57</span> 的含义。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>你打算应用简单回归模型 <span class="tex-math">y = a + bx + \epsilon</span> 分析体重 <span class="tex-math">y</span> 与身高 <span class="tex-math">x</span> 的关系，但你的朋友认为需要控制性别 <span class="tex-math">z</span>，分析你的朋友为什么要考虑控制 <span class="tex-math">z</span>？如何在模型中实现对 <span class="tex-math">z</span> 的控制？</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>线性回归分析中，回归平方和度量了所有拟合值关于其中心的分散程度：<span class="tex-math">SS_{\text{回}} = \|\widehat{\mathbf{y}} - \mathbf{1}\bar{y}\|^2 = \sum_{i=1}^n (\widehat{y}_i - \bar{y})^2</span>，其中 <span class="tex-math">\widehat{\mathbf{y}} = (\widehat{y}_1, \dots, \widehat{y}_n)^\top</span> 是响应变量向量 <span class="tex-math">\mathbf{y} = (y_1, \dots, y_n)^\top</span> 的 LS 拟合值，<span class="tex-math">\bar{y}</span> 是 <span class="tex-math">y_1, \dots, y_n</span> 的样本均值。解释为什么所有拟合值的中心取为 <span class="tex-math">\bar{y}</span>。</p>
</dd>
<dt><span>(e)</span></dt>
<dd>
<p>假设线性模型 <span class="tex-math tex-display">\mathbf{y} = X\bm{\beta} + \bm{\epsilon} = \mathbf{x}_k \beta_k + X_{-k}\bm{\beta}_{-k} + \bm{\epsilon}, \quad \bm{\epsilon} \sim (\mathbf{0}, \sigma^2 I_n),</span> 其中设计阵 <span class="tex-math">X</span> 的第 <span class="tex-math">k</span> 列记为 <span class="tex-math">\mathbf{x}_k</span>（<span class="tex-math">\|\mathbf{x}_k\| = 1</span>），对应的回归系数为 <span class="tex-math">\beta_k</span>，其它各列组成的矩阵记为 <span class="tex-math">X_{-k}</span>，对应的回归系数为 <span class="tex-math">\bm{\beta}_{-k}</span>。记 <span class="tex-math">\mathbf{x}_k^\perp = \mathbf{x}_k - P_{X_{-k}}\mathbf{x}_k</span>，其中 <span class="tex-math">P_{X_{-k}}</span> 为 <span class="tex-math">X_{-k}</span> 张成的子空间对应的投影矩阵。写出 <span class="tex-math">\beta_k</span> 的 LS 估计及其方差，该方差何时最小？给出最小值。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（20分）数据 <em>brains</em> 给出了 62 种哺乳动物的平均脑重量（BrainWt，单位：g）和平均体重（BodyWt，单位：kg）。R 分析该数据得到如下回归分析结果：</p>
<div class="center">
</div>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>填上 – 处的数字（其中 是回归方程显著性的 <span class="tex-math">F</span> 检验统计量， 和 为其自由度）。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">\log(\mathrm{BrainWt})</span> 与 <span class="tex-math">\log(\mathrm{BodyWt})</span> 是正相关还是负相关，其样本相关系数等于多少？<span class="tex-math">\log(\mathrm{BrainWt})</span> 与其拟合值的样本相关系数等于多少？</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15分）设有数据 <span class="tex-math">(x_i, y_i), \; i = 1, 2, \dots, 50</span>，其样本相关系数为 <span class="tex-math">r = 0.5</span>，样本均值分别为 <span class="tex-math">\bar{x} = 1.0, \; \bar{y} = 2.0</span>，样本标准差分别为 <span class="tex-math">s_x = 1.0, \; s_y = 0.8</span>。现假设数据满足线性回归模型 <span class="tex-math tex-display">y_i = a + b x_i + \epsilon_i, \quad \epsilon_i \text{ iid} \sim N(0, \sigma^2) \text{ 且与 } x_i \text{ 独立}, \quad i = 1, \dots, 50.</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>求 <span class="tex-math">a, b, \sigma^2</span> 的 LS 估计 <span class="tex-math">\widehat{a}, \widehat{b}, \widehat{\sigma^2}</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>计算 <span class="tex-math">H_0 : b = 0</span> 的 <span class="tex-math">t</span> 检验统计量的值，并说明该检验在原假设下服从什么分布。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15分）假设线性模型 <span class="tex-math">\mathbf{y}_{n \times 1} = X_{n \times p}\bm{\beta}_{p \times 1} + \bm{\epsilon}_{n \times 1} = \mathbf{1}\beta_0 + Z\bm{\gamma} + \bm{\epsilon}</span>，其中 <span class="tex-math">\bm{\epsilon} \sim (\mathbf{0}, \sigma^2 I_n)</span>，<span class="tex-math">\bm{\beta} = \begin{pmatrix} \beta_0 \\ \bm{\gamma} \end{pmatrix}</span>，<span class="tex-math">X = (\mathbf{1}, Z)</span> 列满秩，<span class="tex-math">\mathbf{1}</span> 是分量全为 <span class="tex-math">1</span> 的向量，<span class="tex-math">Z</span> 为 <span class="tex-math">n \times (p - 1)</span> 矩阵，其中心化矩阵记作 <span class="tex-math">Z_c</span>。记 <span class="tex-math">\widehat{\bm{\beta}}</span> 为 <span class="tex-math">\bm{\beta}</span> 的 LS 估计，<span class="tex-math">\widehat{\mathbf{y}} = X\widehat{\bm{\beta}}</span> 为 LS 拟合值。定义 <span class="tex-math">\widetilde{\mathbf{y}} = \mathbf{1}\bar{y}</span>，均方误差 <span class="tex-math">m(\widehat{\mathbf{y}}) = E\|\widehat{\mathbf{y}} - X\bm{\beta}\|^2</span>，<span class="tex-math">m(\widetilde{\mathbf{y}}) = E\|\widetilde{\mathbf{y}} - X\bm{\beta}\|^2</span>。证明当 <span class="tex-math">\|Z_c \bm{\gamma}\|^2 \le (p - 1)\sigma^2</span> 时，<span class="tex-math">m(\widetilde{\mathbf{y}}) \le m(\widehat{\mathbf{y}})</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（15分）假设 <span class="tex-math">n</span> 个样本点 <span class="tex-math">(y_i, \mathbf{x}_i), \; i = 1, 2, \dots, n</span>（<span class="tex-math">\mathbf{x}_i</span> 的第一分量为 <span class="tex-math">1</span>）满足线性回归模型 <span class="tex-math tex-display">y_i = \mathbf{x}_i^\top \bm{\beta} + \epsilon_i, \quad \epsilon_i \sim (0, \sigma^2) \text{ 与 } \mathbf{x}_i \text{ 独立}, \quad i = 1, \dots, n,</span> 得到残差 <span class="tex-math">e_i, \; i = 1, 2, \dots, n</span>，拟合值 <span class="tex-math">\widehat{y}_i, \; i = 1, 2, \dots, n</span>，残差平方和 <span class="tex-math">\mathit{RSS} = \sum_{i=1}^n e_i^2</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明如下结论：如果第 <span class="tex-math">k</span>（<span class="tex-math">1 \le k \le n</span>）个数据点的自变量 <span class="tex-math">\mathbf{x}_k = \bar{\mathbf{x}}</span>，则 <span class="tex-math">\widehat{y}_k = \bar{y}</span>。进一步，若 <span class="tex-math">y_k = \bar{y}</span>，则删除该点不影响回归系数估计和残差平方和。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>现删除数据点 <span class="tex-math">(y_k, \mathbf{x}_k)</span>，<span class="tex-math">1 \le k \le n</span>，重新拟合前述模型得到残差平方和 <span class="tex-math">\mathit{RSS}_{-k}</span>，证明 <span class="tex-math">\mathit{RSS}_{-k} \le \mathit{RSS} - e_k^2</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
