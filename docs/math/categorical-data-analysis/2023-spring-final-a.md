---
title: "2023 年春季学期属性数据分析期末试卷（A 卷）"
---

# 2023 年春季学期属性数据分析期末试卷（A 卷）

<div class="exam-links">

**试题** / [答案](/math/categorical-data-analysis/2023-spring-final-a-answers) / [试题+答案](/math/categorical-data-analysis/2023-spring-final-a-with-answers) · [下载 PDF（99 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/categorical-data-analysis/pdf/2023-spring-final-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/categorical-data-analysis/latex/2023-spring-final-a/2023-spring-final-a.tex)

</div>

## 一、选择/填空题（共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>（2 分）设 <span class="tex-math">(Y_1, Y_2, Y_3)</span> 服从参数为 <span class="tex-math">N</span> 和 <span class="tex-math">(\pi_1, \pi_2, \pi_3)</span> 的三项分布，则 <span class="tex-math">Y_1 + Y_2</span> 和 <span class="tex-math">Y_3 + Y_2</span> 之间的协方差等于 <span class="blank"></span>。</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>（2 分）假设 <span class="tex-math">X</span> 是一个属性变量，什么情况下似然函数依赖于 <span class="tex-math">X</span> 的编码方式？（）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p>任何情况下都是</p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p>任何情况下都不是</p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p>对名义属性变量</p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p>对次序属性变量</p>
</dd>
</dl>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>（2 分）在病例-对照研究下，假设二值响应变量与自变量之间的关系满足逻辑模型，则哪些参数可以有相合估计？（）（可多选）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p>所有回归参数</p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p>没有任何参数</p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p>只有斜率参数</p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p>只有截距参数</p>
</dd>
</dl>
</dd>
<dt><span>4)</span></dt>
<dd>
<p>（2 分）对风险比 <span class="tex-math">\mathrm{RR}</span> 与优势比 <span class="tex-math">\mathrm{OR}</span>，下列说法正确的是（）（可多选）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p><span class="tex-math">|\log \mathrm{OR}| \ge |\log \mathrm{RR}|</span></p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p><span class="tex-math">|\log \mathrm{OR}| \le |\log \mathrm{RR}|</span></p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p><span class="tex-math">(\log \mathrm{OR})(\log \mathrm{RR}) \le 0</span></p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p><span class="tex-math">(\log \mathrm{OR})(\log \mathrm{RR}) \ge 0</span></p>
</dd>
</dl>
</dd>
<dt><span>5)</span></dt>
<dd>
<p>（2 分）在实际应用中，<span class="tex-math">\mathrm{OR}</span> 比 <span class="tex-math">\mathrm{RR}</span> 应用更广泛，其原因是 <span class="blank"></span>。</p>
</dd>
<dt><span>6)</span></dt>
<dd>
<p>（1+2 分）对列联表的独立性检验问题，记第 <span class="tex-math">(i, j)</span> 格的标准化残差为 <span class="tex-math">e_{ij}</span>，给定边缘计数条件下 <span class="tex-math">e_{ij}</span> 的极限分布为 <span class="blank"></span>，无条件分布的零极限方差（）（可多选）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p>可能大于 1</p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p>等于 1</p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p>可能小于 1</p>
</dd>
</dl>
</dd>
<dt><span>7)</span></dt>
<dd>
<p>（1+2 分）有证据表明，吸烟与肺癌的优势比随年龄增长有增加的趋势，则是否可以用逻辑模型 <span class="tex-math">P(Y = 1 \mid X = x, Z = k) = \mathrm{expit}(\alpha_k + \beta x)</span> <span class="blank"></span>（填“是”或“否”），其中 <span class="tex-math">Y</span> 表示肺癌发病情况（<span class="tex-math">1 = \text{发病}</span>，<span class="tex-math">0 = \text{正常}</span>），<span class="tex-math">X</span> 表示吸烟历史（<span class="tex-math">1 = \text{有吸烟史}</span>，<span class="tex-math">0 = \text{无吸烟史}</span>），<span class="tex-math">Z</span> 表示年龄段，理由是 <span class="blank"></span>。</p>
</dd>
<dt><span>8)</span></dt>
<dd>
<p>（2 分）负二项分布的概率函数为 <span class="tex-math">f(k) = \binom{k + r - 1}{r - 1} p^r (1 - p)^k</span>，<span class="tex-math">k = 0, 1, 2, \dots</span>（<span class="tex-math">p</span> 为感兴趣参数，<span class="tex-math">r</span> 为冗余参数），则该分布作为指数族分布的自然参数为 <span class="blank"></span>。</p>
</dd>
<dt><span>9)</span></dt>
<dd>
<p>（1+2 分）已知在无偏抽样情形下，逻辑回归与 probit 回归结果是否很接近？<span class="blank"></span>，这一结论对有偏抽样是否仍然成立？<span class="blank"></span>（填“是”或“否”）。</p>
</dd>
<dt><span>10)</span></dt>
<dd>
<p>（2 分）对 <span class="tex-math">2 \times 2 \times K</span> 列联表数据，假设模型 <span class="tex-math">P(Y = 1 \mid X = x, Z = k) = \mathrm{expit}(\alpha_k + \beta_k x)</span> 成立，则 Cochran-Mantel-Haenszel 检验在所有检验中是否近似最高<span class="exam-errata">（勘误：疑漏“功效”二字，应为“功效是否近似最高”）</span>最主要取决于什么？（只列出一条）<span class="blank"></span>。</p>
</dd>
<dt><span>11)</span></dt>
<dd>
<p>（2 分）在实际问题中，何时可以采用条件似然进行统计推断？（）（可多选）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p>为简便起见</p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p>不过分损失感兴趣问题的信息</p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p>为了显得有技术含量</p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p>能严格控制 I 型错误率在名义水平</p>
</dd>
</dl>
</dd>
</dl>
</div>

## 二、解答题（共 75 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>（7 分）2022 年 12 月“新十条”实施前各地封控期间的新冠病毒普筛中发现很大比例的“无症状”感染者，但在解除封控后发现大多数感染者至少都有轻症（如发烧）。试利用你在本课程所学知识合理解释这一矛盾。</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>（8 分）有证据表明，在每个年龄段，甲地的死亡率都高于乙地，但整体而言，乙地的死亡率更高。试利用你在本课程所学知识给出这一看似矛盾结果的一个合理解释。</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">Y_1, \dots, Y_n</span> 是来自期望为 <span class="tex-math">\mu</span> 的泊松分布的 i.i.d. 样本，试先构造 <span class="tex-math">\log(\mu)</span> 的 <span class="tex-math">(1 - \alpha)</span> Wald 置信区间，进而得到 <span class="tex-math">\mu</span> 的 <span class="tex-math">(1 - \alpha)</span> 置信区间。</p>
</dd>
<dt><span>4)</span></dt>
<dd>
<p>（20 分）记随机向量 <span class="tex-math">(X, Y)</span> 的 i.i.d. 样本为 <span class="tex-math">(X_i, Y_i)</span>，<span class="tex-math">i = 1, \dots, n</span>，其中 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 都是二值变量（均只能取值 <span class="tex-math">0</span> 或 <span class="tex-math">1</span>）。记 <span class="tex-math">n_{jk} = \#(i : X_i = j, Y_i = k)</span>，<span class="tex-math">j, k = 0, 1</span>，并记 <span class="tex-math">P(Y = 1 \mid X = x) = \mathrm{expit}(\alpha + \beta x)</span>。考虑假设检验问题 <span class="tex-math">H_0 : \beta = 0 \leftrightarrow H_1 : \beta \ne 0</span>。</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>求 <span class="tex-math">H_0</span> 之下 <span class="tex-math">\alpha</span> 的 MLE；</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>试证明得分检验统计量（采用样本 Fisher 信息阵）恰好为拟合优度统计量<br />
<span class="tex-math">X^2 = \sum_{j,k=0}^{1} \frac{(n_{jk} - e_{jk})^2}{e_{jk}}</span>，其中 <span class="tex-math">e_{jk} = (n_{j1} + n_{j0})(n_{1k} + n_{0k}) / n</span>。</p>
</dd>
</dl>
</dd>
<dt><span>5)</span></dt>
<dd>
<p>（25 分）从二元总体 <span class="tex-math">(X, Y)</span>（<span class="tex-math">X, Y = 1</span> 或 <span class="tex-math">2</span>）抽得一个简单样本 <span class="tex-math">(X_i, Y_i)</span>，<span class="tex-math">i = 1, \dots, n</span>，记 <span class="tex-math">n_{jk} = \#(i : X_i = j, Y_i = k)</span>，<span class="tex-math">\pi_{jk} = P(X = j, Y = k)</span>，<span class="tex-math">r = \pi_{12} + \pi_{21}</span>，<span class="tex-math">q = \pi_{12} / (\pi_{12} + \pi_{21})</span>。</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>写出似然函数 <span class="tex-math">L(\pi_{11}, r, q)</span>；</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>基于似然函数 <span class="tex-math">L(\pi_{11}, r, q)</span> 求假设检验问题 <span class="tex-math">H_0 : q = 1/2 \leftrightarrow H_0 : q \ne 1/2</span><span class="exam-errata">（勘误：右端应为 <span class="tex-math">H_1 : q \ne 1/2</span>）</span> 的 Wald 检验统计量 <span class="tex-math">W</span>（注：这是含有 2 个冗余参数的情形，采用原假设之下的样本信息阵）；</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>求 <span class="tex-math">W</span> 的零极限分布，据此给出相应 P 值的表达式，并求该 P 值的零极限分布。</p>
</dd>
</dl>
</dd>
</dl>
</div>
