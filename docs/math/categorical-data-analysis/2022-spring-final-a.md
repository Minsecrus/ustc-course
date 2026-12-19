---
title: "2022 年春季学期属性数据分析期末试卷（A 卷）"
---

# 2022 年春季学期属性数据分析期末试卷（A 卷）

<div class="exam-links">

**试题** / [答案](/math/categorical-data-analysis/2022-spring-final-a-answers) / [试题+答案](/math/categorical-data-analysis/2022-spring-final-a-with-answers) · [下载 PDF（73 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/categorical-data-analysis/pdf/2022-spring-final-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/categorical-data-analysis/latex/2022-spring-final-a/2022-spring-final-a.tex)

</div>

## 一、选择/填空题（每空 2 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>记 <span class="tex-math">\mu</span> 为响应变量的均值，<span class="tex-math">g</span> 为联系函数，<span class="tex-math">X_1</span> 和 <span class="tex-math">X_2</span> 为预测变量，考虑如下 3 个广义线性模型：<span class="tex-math">g(\mu) = \alpha + \beta_1 x_1</span>；<span class="tex-math">g(\mu) = \alpha + \beta_1 x_1 + \beta_2 x_2</span>；<span class="tex-math">g(\mu) = \alpha + \beta_1 x_1 + \beta_2 x_2 + \beta_{12} x_1 x_2</span>。则可以采用离差比较的模型共有<span class="blank"></span>对。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设独立样本 <span class="tex-math">Y_1, \dots, Y_n</span> 分布为 <span class="tex-math">Y_i \sim B(n_i, \pi)</span>，<span class="tex-math">i = 1, \dots, n</span>，则 <span class="tex-math">\log\dfrac{\pi}{1-\pi}</span> 的极大似然估计是<span class="blank"></span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对数线性模型 <span class="tex-math">(XYZ, YW, XW)</span> 对应的逻辑模型（响应变量：<span class="tex-math">Y</span>）为<span class="blank"></span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">Y_1, \dots, Y_n</span> 为独立同分布样本，其公共的数学期望和方差分别为 <span class="tex-math">\mu</span> 和 <span class="tex-math">\varphi\mu</span>，则 <span class="tex-math">W = \sum_{i=1}^n \dfrac{(Y_i - \bar{Y})^2}{\varphi\bar{Y}}</span> 的极限分布是<span class="blank"></span>，据此给出 <span class="tex-math">\varphi</span> 的一个估计量：<span class="blank"></span>。</p>
</dd>
</dl>
<h2 class="unnumbered" id="二解答题5101520-分">二、解答题（<span class="tex-math">5+10+15+20</span> 分）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>我国已批准一些新冠病毒抗原检测试剂盒，其敏感度为 <span class="tex-math">75\%\sim 98\%</span>，特异度为 <span class="tex-math">95\%\sim 99\%</span>。由于我国疫情防控效果好，大部分地区的新冠病毒感染率低于 <span class="tex-math">10^{-6}</span>。请问这些试剂盒是否适用于我国大部分地区？简述理由。根据公开数据测算，最近朝鲜的新冠病毒感染率保守估计超过 <span class="tex-math">8\%</span>，请问这些试剂盒是否适用于朝鲜？简述理由。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设二元属性变量 <span class="tex-math">(X, Y)</span> 的 <span class="tex-math">n</span> 个 iid 样本计数构成一个 <span class="tex-math">I \times J</span> 列联表，其 <span class="tex-math">(i, j)</span> 元素记为 <span class="tex-math">n_{ij}</span>，相应概率为 <span class="tex-math">\pi_{ij}</span>。记 <span class="tex-math">\pi_{ij}</span> 在 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 独立的假定之下的极大似然估计为 <span class="tex-math">\hat{p}_{ij}</span>，而无独立性假定的极大似然估计记为 <span class="tex-math">\hat{\pi}_{ij}</span>。</p>
<dl class="exam-list">
<dt><span>a.</span></dt>
<dd>
<p>给出 <span class="tex-math">\hat{p}_{ij}</span> 和 <span class="tex-math">\hat{\pi}_{ij}</span> 的方差表达式；</p>
</dd>
<dt><span>b.</span></dt>
<dd>
<p>证明 <span class="tex-math">\lim_{n\to\infty}\operatorname{var}(\sqrt{n}\hat{p}_{ij}) \le \lim_{n\to\infty}\operatorname{var}(\sqrt{n}\hat{\pi}_{ij})</span>；</p>
</dd>
<dt><span>c.</span></dt>
<dd>
<p>什么时候上式等号成立？</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设样本 <span class="tex-math">Y_1</span> 和 <span class="tex-math">Y_2</span> 独立且分别服从参数为 <span class="tex-math">\pi_1</span> 和 <span class="tex-math">\pi_2</span> 的泊松分布。</p>
<dl class="exam-list">
<dt><span>a.</span></dt>
<dd>
<p>基于 <span class="tex-math">Y_1 \mid Y_1 + Y_2</span> 的条件分布推导假设检验问题 <span class="tex-math">H_0 : \pi_1 = \pi_2 \leftrightarrow H_1 : \pi_1 \ne \pi_2</span> 的 Wald 检验统计量；</p>
</dd>
<dt><span>b.</span></dt>
<dd>
<p>推导 <span class="tex-math">\pi_1/\pi_2</span> 的近似置信系数为 <span class="tex-math">1-\alpha</span> 的 Wald 置信区间（提示：应用 <span class="tex-math">\delta</span> 法）。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>考虑二元总体 <span class="tex-math">(X, Y)</span>（<span class="tex-math">X, Y = 1</span> 或 <span class="tex-math">2</span>）抽得的 <span class="tex-math">n</span> 个简单样本 <span class="tex-math">(X_i, Y_i)</span>，<span class="tex-math">i = 1, \dots, n</span>，其相应的配对列联表数据记为 <span class="tex-math">n_{jk} = \#(X_i = j, Y_i = k)</span>，记 <span class="tex-math">\pi_{jk} = P(X = j, Y = k)</span>，<span class="tex-math">n^* = n_{12} + n_{21}</span>，<span class="tex-math">r = \pi_{12} + \pi_{21}</span>，<span class="tex-math">q = \pi_{12}/(\pi_{12} + \pi_{21})</span>。</p>
<dl class="exam-list">
<dt><span>a.</span></dt>
<dd>
<p>写出基于 <span class="tex-math">q</span> 的充分统计量 <span class="tex-math">(n_{12}, n_{21})</span> 的似然函数 <span class="tex-math">L(q, r)</span>；</p>
</dd>
<dt><span>b.</span></dt>
<dd>
<p>基于 <span class="tex-math">L(q, r)</span>，求检验问题 <span class="tex-math">H_0 : q = 1/2 \leftrightarrow H_0 : q \ne 1/2</span><span class="exam-errata">（勘误：原文第二个 <span class="tex-math">H_0</span> 应为 <span class="tex-math">H_1</span>（或 <span class="tex-math">H_a</span>））</span> 的得分检验统计量（注：<span class="tex-math">r</span> 为冗余参数）；</p>
</dd>
<dt><span>c.</span></dt>
<dd>
<p>给出上述得分检验统计量的 P 值表达式，求该 P 值的零极限分布。</p>
</dd>
</dl>
</dd>
</dl>
</div>
