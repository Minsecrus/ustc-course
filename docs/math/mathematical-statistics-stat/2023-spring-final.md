---
title: "2023 年春季学期数理统计期末试卷（残卷）"
---

# 2023 年春季学期数理统计期末试卷（残卷）

<div class="exam-links">

**试题** / [答案](/math/mathematical-statistics-stat/2023-spring-final-answers) / [试题+答案](/math/mathematical-statistics-stat/2023-spring-final-with-answers) · [下载 PDF（58 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-statistics-stat/pdf/2023-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-statistics-stat/latex/2023-spring-final/2023-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>一个移动通讯公司随机抽取了其 900 个包月客户，计算得知他们一个月平均使用时间是 220 分钟，样本标准差是 90 分钟. 假设使用时间服从正态分布 <span class="tex-math">N(\mu, \sigma^2)</span>.</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求包月客户平均使用时间和标准差的 95% 置信区间。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>如果要求客户平均使用时间的 95% 置信区间的长度不超过 5 分钟，应至少抽取多少个客户？该公司的抽样规模是否满足要求？</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>假设总体标准差为 90 分钟，取 <span class="tex-math">\mu</span> 的先验分布为无信息先验，求 <span class="tex-math">\mu</span> 的后验分布并据此给出 <span class="tex-math">\mu</span> 的可信系数为 95% 的可信区间。</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>解释 (1) 和 (3) 中关于平均使用时间所得区间的含义与区别。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">X_1, \dots, X_n\ \mathrm{i.i.d.} \sim N(\theta, 1)</span>，<span class="tex-math">Y_1, \dots, Y_n\ \mathrm{i.i.d.} \sim N(2\theta, 1)</span>，<span class="tex-math">\theta</span> 为未知参数. 又设合样本 <span class="tex-math">X_1, \dots, X_n, Y_1, \dots, Y_n</span> 独立. 试</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求 <span class="tex-math">\theta</span> 的 UMVUE.</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>如果要求 <span class="tex-math">\theta</span> 的置信系数为 <span class="tex-math">1 - \alpha</span> 的置信区间宽不超过指定的 <span class="tex-math">d</span>，则样本量 <span class="tex-math">n</span> 应该至少多大？</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>随机地从一批铁钉中抽取 16 枚，测得它们的平均长度（单位：cm）<span class="tex-math">\bar{x} = 3.035</span>. 已知铁钉长度 <span class="tex-math">X</span> 服从正态分布 <span class="tex-math">N(\mu, 0.1^2)</span>. 考虑假设检验问题 <span class="tex-math tex-display">H_0 : \mu \le 3 \longleftrightarrow H_1 : \mu &gt; 3 \tag{$\star$}</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>在 <span class="tex-math">\alpha = 0.05</span> 水平下对检验问题 (<span class="tex-math">\star</span>) 进行检验，并给出检验的 <span class="tex-math">p</span> 值。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>如果行动 <span class="tex-math">a = 0</span> 和 <span class="tex-math">a = 1</span> 分别表示接受 <span class="tex-math">H_0</span> 和拒绝 <span class="tex-math">H_0</span>，<span class="tex-math">\mu</span> 的先验分布为 <span class="tex-math">N(3, 0.1^2)</span>，损失函数取为 <span class="tex-math tex-display">L(a, \mu) = \begin{cases}
      11, &amp; a = 1,\ \mu \le 3, \\
      1, &amp; a = 0,\ \mu &gt; 3, \\
      0, &amp; \text{其他}.
    \end{cases}</span> 基于后验风险最小原则给出检验问题 (<span class="tex-math">\star</span>) 的最优决策行动，并与 (1) 中检验结论进行对比。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设总体 <span class="tex-math">X</span> 的密度函数为 <span class="tex-math tex-display">f(x; \theta) = \begin{cases}
    \theta, &amp; 0 &lt; x &lt; 1, \\
    1 - \theta, &amp; 1 \le x &lt; 2, \\
    0, &amp; \text{其他},
  \end{cases}</span> 其中 <span class="tex-math">0 &lt; \theta &lt; 1</span> 为未知参数. 现从此总体中抽出一样本量为 <span class="tex-math">n</span> 的样本 <span class="tex-math">X_1, \dots, X_n</span>.</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>试求参数 <span class="tex-math">\theta</span> 的充分统计量，并说明它是否为完全统计量？</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>求假设检验问题 <span class="tex-math">H_0 : \theta = \theta_0 \leftrightarrow H_1 : \theta \ne \theta_0</span> 的水平 <span class="tex-math">\alpha</span> 似然比检验，其中 <span class="tex-math">0 &lt; \theta_0, \alpha &lt; 1</span> 已知。</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>上述假设是否存在 UMPT？为什么？</p>
</dd>
</dl>
</dd>
</dl>
<p>附表：<span class="tex-math">u_{0.025} = 1.960,\ u_{0.05} = 1.645,\ \chi^2_{899}(0.025) = 984,\ \chi^2_{899}(0.975) = 817.8</span>.</p>
</div>
