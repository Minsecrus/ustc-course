---
title: "2026 年春季学期数理统计期末试卷（回忆版）"
---

# 2026 年春季学期数理统计期末试卷（回忆版）

<div class="exam-links">

[下载 PDF（65 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-statistics-stat/pdf/2026-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-statistics-stat/latex/2026-spring-final/2026-spring-final.tex)

</div>

## 第一题：选择题

<div class="exam-body" v-pre>
<p><span class="exam-recall-note">（回忆版注：共十道选择题，覆盖 PPT 中的主要知识点，侧重概念理解。）</span></p>
</div>

## 第二题

<div class="exam-body" v-pre>
<p><span class="exam-recall-note">（回忆版注：记不清，略。）</span></p>
</div>

## 第三题

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">X_1, X_2, \ldots, X_n</span> 独立同分布，服从 Pareto 分布 <span class="tex-math">\mathrm{Pareto}(\theta)</span>。</p>
<p><strong>3.1</strong></p>
<p>求 <span class="tex-math">\mathbf{X} = (X_1, \ldots, X_n)</span> 的一个充分统计量。</p>
</div>

## 第四题

<div class="exam-body" v-pre>
<p>背景：现有降压药 A、B 两种，研究者希望比较二者疗效是否存在差异。</p>
<p><strong>4.1</strong></p>
<p>已知药 A、B 的疗效数据分别作了关于正态分布的 Q-Q 图，且已知两组数据的 Shapiro-Wilk 正态性检验统计量分别为 <span class="tex-math">a</span>、<span class="tex-math">b</span><span class="exam-recall-note">（回忆版注：图形和具体数值记不清了，但结论是：两组药效数据均可视为服从正态分布）</span>。</p>
<p>请结合以上信息，针对“两种药物疗效是否存在差异”这一问题，给出你所构造的检验模型（包括原假设与备择假设，以及所选用的检验方法）。</p>
<p><strong>4.2</strong></p>
<p>基于你在 4.1 中给出的模型，在显著性水平 <span class="tex-math">\alpha</span> 下进行检验，并给出结论。</p>
</div>

## 第五题

<div class="exam-body" v-pre>
<p>背景：研究某政客发表演讲前后，选民支持态度的变化，以考察演讲是否对选民意愿产生影响。数据如下表：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;"></th>
<th style="text-align: left;">支持</th>
<th style="text-align: left;">反对</th>
<th style="text-align: left;">小计</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">演讲前</td>
<td style="text-align: left;"><span class="tex-math">n_{00}</span></td>
<td style="text-align: left;"><span class="tex-math">n_{01}</span></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">演讲后</td>
<td style="text-align: left;"><span class="tex-math">n_{10}</span></td>
<td style="text-align: left;"><span class="tex-math">n_{11}</span></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">小计</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><span class="tex-math">n</span></td>
</tr>
</tbody>
</table>
</div>
<p><span class="exam-errata">（勘误：原表行列标签写作“演讲前/演讲后”与“支持/反对”，但按 5.1–5.2 题意应为配对列联表（<span class="tex-math">n_{00}</span>、<span class="tex-math">n_{11}</span> 对应立场未发生改变者，<span class="tex-math">n_{01}</span>、<span class="tex-math">n_{10}</span> 对应立场发生改变者））</span></p>
<p><strong>5.1</strong></p>
<p>基于上述背景，给出原假设 <span class="tex-math">H_0</span> 与备择假设 <span class="tex-math">H_1</span>。并说明：为什么该假设检验的结果与演讲前后立场未发生改变的人群（即对应 <span class="tex-math">n_{00}</span>、<span class="tex-math">n_{11}</span> 的两类人）无关。</p>
<p><strong>5.2</strong></p>
<p>利用似然比检验，在显著性水平 <span class="tex-math">\alpha</span> 下对 5.1 中提出的假设进行检验，并结合具体参数（如 <span class="tex-math">n_{01}</span>、<span class="tex-math">n_{10}</span> 等）给出你的结论。</p>
<p><strong>5.3</strong></p>
<p><span class="exam-recall-note">（回忆版注：记不清，大致是）</span>采用无信息先验，计算相应的后验似然比（贝叶斯因子）。</p>
</div>
