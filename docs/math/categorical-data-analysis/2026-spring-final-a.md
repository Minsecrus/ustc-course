---
title: "2026 年春季学期属性数据分析期末试卷（A 卷）"
---

# 2026 年春季学期属性数据分析期末试卷（A 卷）

<div class="exam-links">

[下载 PDF（83 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/categorical-data-analysis/pdf/2026-spring-final-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/categorical-data-analysis/latex/2026-spring-final-a/2026-spring-final-a.tex)

</div>

## 一、选择/填空题（共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>（3 分）问题“您对本课程的总体满意度如何？”答案有 5 个选项：1=很不满意，2=不满意，3=一般，4=满意，5=很满意，则均值还是中位数更适用于度量多个同学答案的集中程度？为什么？<span class="blank"></span>。</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>（3 分）对列联表的拟合优度检验，当似然比检验和 Wald 检验得到的 <span class="tex-math">P</span> 值差异很大时，应该更相信哪个？<span class="blank"></span>，有无更合适的检验方法？如有请问是什么方法？<span class="blank"></span>。</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>（3 分）下面针对优势比 <span class="tex-math">\mathrm{OR}</span> 和相对风险 <span class="tex-math">\mathrm{RR}</span> 的说法中正确的是（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">\mathrm{OR}</span> 一般比较接近于 <span class="tex-math">\mathrm{RR}</span></td>
<td style="text-align: left;">(B) <span class="tex-math">\mathrm{OR}</span> 一般大于 <span class="tex-math">\mathrm{RR}</span></td>
</tr>
<tr>
<td style="text-align: left;">(C) <span class="tex-math">\mathrm{OR}</span> 一般小于 <span class="tex-math">\mathrm{RR}</span></td>
<td style="text-align: left;">(D) 以上都不是</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>4)</span></dt>
<dd>
<p>（3 分）相对风险 <span class="tex-math">\mathrm{RR}</span> 在哪些研究中可以相合估计（）（可多选）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) 病例对照研究</td>
<td style="text-align: left;">(B) 队列研究</td>
</tr>
<tr>
<td style="text-align: left;">(C) 横断面研究</td>
<td style="text-align: left;">(D) 随机对照试验</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>5)</span></dt>
<dd>
<p>（3 分）设从某总体中抽得简单样本，响应变量为计数数据，如果发现均值与方差相差很大，则下面哪个模型最适用？（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) 泊松线性模型</td>
<td style="text-align: left;">(B) 负二项线性模型</td>
</tr>
<tr>
<td style="text-align: left;">(C) 泊松线性模型+超散布参数</td>
<td style="text-align: left;">(D) 以上都是</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>6)</span></dt>
<dd>
<p>（5 分）在抽样严重有偏的病例对照研究中，假设总体中真实数据是在 probit 模型下生成的，分别用逻辑回归和 probit 回归拟合模型。下列说法正确的是（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) probit 模型的预测概率一般更优</td>
<td style="text-align: left;">(B) 逻辑回归的预测概率排序一般更优</td>
</tr>
<tr>
<td style="text-align: left;">(C) 两个模型的预测概率差不多</td>
<td style="text-align: left;">(D) 以上都不对</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>7)</span></dt>
<dd>
<p>（5 分）对 <span class="tex-math">2 \times 2 \times 2</span> 列联表数据，假设模型 <span class="tex-math">P(Y = 1 \mid X = x, Z = k) = \operatorname{expit}(\alpha_k + \beta_k x)</span> 成立，则对 (1) <span class="tex-math">\beta_1 = -1, \beta_2 = 1</span> (2) <span class="tex-math">\beta_1 = \beta_2 = 0</span> (3) <span class="tex-math">\beta_1 = -1, \beta_2 = 0</span> (4) <span class="tex-math">\beta_1 = \beta_2 = 1</span> 这四个情形，直觉上似然比检验功效的顺序应该是（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">(1)&lt;(2)&lt;(3)&lt;(4)</span></td>
<td style="text-align: left;">(B) <span class="tex-math">(1)&lt;(3)&lt;(2)&lt;(4)</span></td>
</tr>
<tr>
<td style="text-align: left;">(C) <span class="tex-math">(2)&lt;(1)&lt;(3)&lt;(4)</span></td>
<td style="text-align: left;">(D) <span class="tex-math">(2)&lt;(3)&lt;(1)&lt;(4)</span></td>
</tr>
</tbody>
</table>
</dd>
</dl>
</div>

## 二、解答题（共 75 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>（8 分）据统计，美国佛罗里达州的死亡率高于美国平均水平，但该州作为热门度假、养老胜地，人们趋之若鹜。请运用统计学相关知识解释这一看似矛盾的现象。</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>（17 分）设 <span class="tex-math">Y_1, \dots, Y_n</span> 是来自二项分布总体 <span class="tex-math">B(n, p)</span> 的简单样本，试先构造 <span class="tex-math">\operatorname{logit}(p)</span> 的 <span class="tex-math">(1 - \alpha)</span> Wald 置信区间，进而得到 <span class="tex-math">p</span> 的 <span class="tex-math">(1 - \alpha)</span> 置信区间，所得结果相对于直接基于 <span class="tex-math">p</span> 的 MLE 的正态性构造的置信区间有何优势？</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>（25 分）记 <span class="tex-math">(X_1, Y_1), \dots, (X_n, Y_n)</span> 为二元总体 <span class="tex-math">(X, Y)</span>（<span class="tex-math">X, Y = 0, 1</span>）的简单样本，相应的配对列联表数据记为 <span class="tex-math">n_{jk} = \#(i : X_i = j, Y_i = k)</span>（<span class="tex-math">j, k = 0, 1</span>）。记 <span class="tex-math">\pi_{jk} = P(X = j, Y = k)</span>（<span class="tex-math">j, k = 0, 1</span>），<span class="tex-math">q = \pi_{10}/(\pi_{10} + \pi_{01})</span>。考虑假设检验问题 <span class="tex-math">H_0 : q = 1/2 \leftrightarrow H_1 : q \neq 1/2</span>。</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>写出观测数据 <span class="tex-math">(n_{00}, n_{01}, n_{10}, n_{11})</span> 的似然函数（参数包含 <span class="tex-math">q</span> 和若干冗余参数）；</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>推导 Wald 检验统计量（不是得分检验统计量），其零极限分布是什么？</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>写出相应检验的 <span class="tex-math">P</span> 值表达式，并推导其零极限分布。</p>
</dd>
</dl>
</dd>
<dt><span>4)</span></dt>
<dd>
<p>（25 分）某研究者为分析企业创新专利申请数量的影响因素，随机选取国内 <span class="tex-math">n</span> 家制造业企业连续 <span class="tex-math">T</span> 年的平衡面板数据进行实证研究。记 <span class="tex-math">y_{it}</span> 为第 <span class="tex-math">i</span> 家企业在第 <span class="tex-math">t</span> 年申请的专利数（响应变量），<span class="tex-math">z_{it}</span> 为 <span class="tex-math">p</span> 维解释变量（包含企业当年研发投入强度、企业规模、资产负债率等）。假设 <span class="tex-math">y_{it} \sim \operatorname{Poisson}(\lambda_{it})</span>，<span class="tex-math">\lambda_{it} = \exp(\alpha_i + \beta' z_{it})</span>，<span class="tex-math">i = 1, \dots, n</span>，<span class="tex-math">t = 1, \dots, T</span>。</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>应用条件似然法构造 <span class="tex-math">\beta</span> 的 MLE <span class="tex-math">\hat{\beta}</span> 满足的方程；</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>求 <span class="tex-math">\hat{\beta}</span> 的渐近分布。</p>
</dd>
</dl>
</dd>
</dl>
</div>
