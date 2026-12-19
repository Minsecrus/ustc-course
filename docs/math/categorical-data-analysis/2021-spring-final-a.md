---
title: "2021 年春季学期属性数据分析期末试卷（A 卷）"
---

# 2021 年春季学期属性数据分析期末试卷（A 卷）

<div class="exam-links">

**试题** / [答案](/math/categorical-data-analysis/2021-spring-final-a-answers) / [试题+答案](/math/categorical-data-analysis/2021-spring-final-a-with-answers) · [下载 PDF（91 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/categorical-data-analysis/pdf/2021-spring-final-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/categorical-data-analysis/latex/2021-spring-final-a/2021-spring-final-a.tex)

</div>

## 一、选择/填空题（第 5 小题 3 分，其余每小题 2 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>记 <span class="tex-math">\mu</span> 为响应变量的均值，<span class="tex-math">g</span> 为联系函数，<span class="tex-math">X_1</span> 和 <span class="tex-math">X_2</span> 为预测变量，考虑如下 4 个广义线性模型：<span class="tex-math">g(\mu) = \alpha + \beta_1 x_1</span>；<span class="tex-math">g(\mu) = \alpha + \beta_2 x_2</span>；<span class="tex-math">g(\mu) = \alpha + \beta_1 x_1 + \beta_2 x_2</span>；<span class="tex-math">g(\mu) = \alpha + \beta_1 x_1 + \beta_2 x_2 + \beta_{12} x_1 x_2</span>。则可以采用离差比较的模型共有<span class="blank"></span>对。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在存在高维冗余参数 <span class="tex-math">\eta</span> 时，通常采用条件极大似然估计感兴趣参数 <span class="tex-math">\theta</span>，即采用给定某统计量 <span class="tex-math">T</span> 条件下的似然函数，<span class="tex-math">T</span> 应该取为<span class="blank"></span></p>
<p>该条件极大似然估计在什么情况下相对于极大似然估计不会损失估计效率？</p>
<p><span class="blank"></span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>为研究某暴露因素对感兴趣的疾病的作用，现从感兴趣的人群中随机收集了 10 万个人的风险信息，计算结果得到相对风险（暴露因素水平 2 相对于水平 1）和优势比分别为 <span class="tex-math">2.5</span> 和 <span class="tex-math">1.5</span>，据此你可以做出哪些判断？（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">（A）该疾病比较常见；</td>
<td style="text-align: left;">（B）水平 2 相对水平 1 风险更高；</td>
</tr>
<tr>
<td style="text-align: left;">（C）该疾病比较罕见；</td>
<td style="text-align: left;">（D）水平 2 相对水平 1 风险更低。</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>在用 R 软件分析有 <span class="tex-math">k</span> 个类别的属性预测变量 <span class="tex-math">X</span> 时，有两种编码方式，一种是用 <code>factor</code> 将 <span class="tex-math">X</span> 强行转换成属性变量，一种是自定义 <span class="tex-math">k-1</span> 个哑变量，这两种方式在用似然比检验时有什么差异？<span class="blank"></span></p>
<p><span class="blank"></span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>对数线性模型 <span class="tex-math">(XYZ, XW)</span> 对应的以 <span class="tex-math">Y</span> 为响应变量的 logistic 回归模型是（假设四个变量均为二分的，采用课本表 7.12 的记号）<span class="blank"></span>，两个模型下优势比估计结果是否一致？<span class="blank"></span>（“是”或“否”）。你的理由是：<span class="blank"></span></p>
<p><span class="blank"></span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>比较课本上表 10.5 的显著性结果，请在选择模型时能给出合理的建议</p>
<p><span class="blank"></span></p>
<p><span class="blank"></span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>在分析课本上表 9.6 的失眠数据时，发现采用独立结构的广义估计方程法（GEE）得到的药物-时间交互效应估计标准差低于直接采用广义线性模型得到结果，其直观的原因是<span class="blank"></span></p>
<p><span class="blank"></span></p>
</dd>
</dl>
<h2 class="unnumbered" id="二解答题56101212-分">二、解答题（<span class="tex-math">5+6+10+12+12</span> 分）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>2020 年 A 大学在大部分省份的高考录取平均分低于 B 大学，但根据媒体披露，A 大学的整体生源优于 B 大学，试仿照属性响应变量情形解释这一辛普森悖论形成的原因。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>从某方差大于均值的离散总体 <span class="tex-math">\mu</span>（可以取值非负整数）抽得样本 <span class="tex-math">X</span>，考虑假设检验问题 <span class="tex-math">H_0 : \mu = \mu_0 \leftrightarrow H_1 : \mu \ne \mu_0</span>，试证明，基于泊松总体假定的 Wald 检验（检验统计量为 <span class="tex-math">T = (X - \mu_0)^2/\mu_0</span>）的实际极限第一类错误率大于名义检验水平 <span class="tex-math">\alpha</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>为研究吸烟是否为心肌梗死的危险因素，进行了一项<strong>病例-对照</strong>研究，收集的数据中，心肌梗死患者中曾经吸烟和不曾经吸烟的人数分别为 <span class="tex-math">n_{11}</span> 和 <span class="tex-math">n_{21}</span>，而正常人中曾经吸烟和不曾经吸烟的人数分别为 <span class="tex-math">n_{12}</span> 和 <span class="tex-math">n_{22}</span>，记 <span class="tex-math">n_{+1} = n_{11} + n_{21}</span>，<span class="tex-math">n_{+2} = n_{12} + n_{22}</span>。试利用 <span class="tex-math">\delta</span> 法证明样本对数优势比 <span class="tex-math">\log\dfrac{n_{11}n_{22}}{n_{12}n_{21}}</span> 的方差估计可取为 <span class="tex-math">1/n_{11} + 1/n_{12} + 1/n_{21} + 1/n_{22}</span>。【注】<span class="tex-math">n_{+1}</span> 和 <span class="tex-math">n_{+2}</span> 是非随机的。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>记配对二分变量 <span class="tex-math">(X, Y)</span> 的 <span class="tex-math">n</span> 个独立复制为 <span class="tex-math">(X_i, Y_i)</span>，<span class="tex-math">i = 1, \dots, n</span>。记 <span class="tex-math">n_{jk} = \sum_{i=1}^n I(X_i = j, Y_i = k)</span>，<span class="tex-math">\pi_{jk} = P(X = j, Y = k)</span>。证明 <span class="tex-math">(\pi_{12} + \pi_{21}, \pi_{12}/(\pi_{12} + \pi_{21}))</span> 的充分统计量为 <span class="tex-math">(n_{12}, n_{21})</span>，且 <span class="tex-math">n_{12} \mid (n_{12} + n_{21}, n_{11}, n_{22}) \sim B(n_{12} + n_{21}, \pi_{12}/(\pi_{12} + \pi_{21}))</span>，并基于此条件分布推导假设检验问题 <span class="tex-math">H_0 : \pi_{12} = \pi_{21} \leftrightarrow H_1 : \pi_{12} \ne \pi_{21}</span> 的得分统计量。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>假设总体是参数为 <span class="tex-math">2</span> 和 <span class="tex-math">\beta</span> 的伽马分布（参数为 <span class="tex-math">\alpha</span> 和 <span class="tex-math">\beta</span> 的伽马分布密度函数为 <span class="tex-math">\dfrac{\beta^\alpha}{\Gamma(\alpha)} x^{\alpha-1}\mathrm{e}^{-\beta x}</span>，<span class="tex-math">x &gt; 0</span>），记 <span class="tex-math">X_1, \dots, X_n</span> 为从中抽得的简单随机样本。考虑假设检验问题 <span class="tex-math">H_0 : \beta = 1 \leftrightarrow H_1 : \beta \ne 1</span>，试给出得分检验统计量及检验 P-值的表达式，并证明该 P 值的零极限分布为均匀分布。</p>
</dd>
</dl>
</div>
