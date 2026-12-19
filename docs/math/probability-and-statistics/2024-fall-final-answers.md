---
title: "2024 年秋季学期概率论与数理统计期末试卷参考解答"
---

# 2024 年秋季学期概率论与数理统计期末试卷参考解答

<div class="exam-links">

[试题](/math/probability-and-statistics/2024-fall-final) / **答案** / [试题+答案](/math/probability-and-statistics/2024-fall-final-with-answers) · [下载 PDF（82 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2024-fall-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2024-fall-final/2024-fall-final.tex)

</div>

## 一、（30 分，每小题 3 分）填空题或单选题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">[0.5, 0.7]</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{90}{97}</span>（或 <span class="tex-math">0.93</span>）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{4}{3}</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math">\Phi(\sqrt{2})</span> 或 <span class="tex-math">0.9213</span></p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p><span class="tex-math">\sqrt{\dfrac{n}{n+1}}</span></p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>(9)</span></dt>
<dd>
<p><span class="tex-math">139</span></p>
</dd>
<dt><span>(10)</span></dt>
<dd>
<p>B</p>
</dd>
</dl>
</div>

## 二、（16 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>由于当 <span class="tex-math">0 &lt; x &lt; 1</span> 时，随机变量 <span class="tex-math">Y</span> 的条件密度函数为 <span class="tex-math">f_{Y|X}(y \mid x) = \frac{1}{1-x},\ x &lt; y &lt; 1</span>，从而 <span class="tex-math">(X, Y)</span> 的联合密度函数为<span class="exam-note">（注：本大题每小题 4 分；密度函数的取值范围遗漏或者不正确，每处扣 1 分，共 2 处）</span> <span class="tex-math tex-display">f(x, y) = 2,\quad 0 &lt; x &lt; y &lt; 1.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由 (1) 可知，随机变量 <span class="tex-math">Y</span> 的边缘密度函数为 <span class="tex-math tex-display">f_Y(y) = \int_0^y 2\,\mathrm{d}x = 2y,\quad 0 &lt; y &lt; 1.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>由题目条件可知当 <span class="tex-math">0 &lt; x &lt; 1</span> 时， <span class="tex-math tex-display">\mathrm{E}[XY \mid X = x] = x\mathrm{E}[Y \mid X = x] = \frac{1}{2}x(x + 1).</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>易算得 <span class="tex-math">\mathrm{E}X = \int_0^1 2x(1 - x)\,\mathrm{d}x = \frac{1}{3}</span>，<span class="tex-math">\mathrm{E}[X^2] = \int_0^1 2x^2(1 - x)\,\mathrm{d}x = \frac{1}{6}</span>，故由 (3) 可知 <span class="tex-math tex-display">\mathrm{E}[XY] = \frac{1}{2}(\mathrm{E}[X^2] + \mathrm{E}X) = \frac{1}{4}.</span> 再由 (2) 可知 <span class="tex-math">\mathrm{E}Y = \frac{2}{3}</span>，故所求协方差 <span class="tex-math">\mathrm{Cov}(X, Y) = \frac{1}{4} - \frac{1}{3} \cdot \frac{2}{3} = \frac{1}{36}</span>．</p>
</dd>
</dl>
</div>

## 三、（18 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>首先，由课本例 2.15 可知，随机变量 <span class="tex-math">Y</span> 服从参数为 <span class="tex-math">\lambda p</span> 的 Poisson 分布。对任意 <span class="tex-math">n = m, m+1, \dots</span>，故我们有<span class="exam-note">（注：本大题每小题 6 分；注意 (1)(3) 中的变量取值范围，若遗漏或者不正确，每处扣 1 分）</span> <span class="tex-math tex-display">\begin{align*}
\mathrm{P}(X = n \mid Y = m) &amp;= \frac{\mathrm{P}(Y = m \mid X = n)\mathrm{P}(X = n)}{\mathrm{P}(Y = m)} \\
&amp;= \frac{\binom{n}{m}p^m(1-p)^{n-m} \cdot \mathrm{e}^{-\lambda}\lambda^n / n!}{\mathrm{e}^{-\lambda p}(\lambda p)^m / m!} = \mathrm{e}^{-\lambda(1-p)}\frac{[\lambda(1-p)]^{n-m}}{(n-m)!},
\end{align*}</span> 即在条件 <span class="tex-math">Y = m</span> 下，<span class="tex-math">X - m</span> 服从参数为 <span class="tex-math">\lambda(1 - p)</span> 的 Poisson 分布．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由题目条件可知，<span class="tex-math">Y \mid X = n</span> 服从二项分布 <span class="tex-math">B(n, p)</span>，故所求为 <span class="tex-math">\mathrm{E}[Y \mid X = n] = np</span>．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>对任意非负整数 <span class="tex-math">n \ge m</span>， <span class="tex-math tex-display">\begin{align*}
\mathrm{P}(X = n, Y = m) &amp;= \mathrm{P}(Y = m \mid X = n)\mathrm{P}(X = n) \\
&amp;= \binom{n}{m}p^m(1-p)^{n-m} \cdot \mathrm{e}^{-\lambda}\lambda^n / n! \\
&amp;= \mathrm{e}^{-\lambda}\frac{\lambda^n p^m (1-p)^{n-m}}{m!(n-m)!}.
\end{align*}</span></p>
</dd>
</dl>
</div>

## 四、（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>由于正态总体均值和方差的最大似然估计为样本均值和样本二阶中心矩，经计算可得所求<span class="exam-note">（注：本大题各小题分值为 <span class="tex-math">7 + 7 + 6 = 20</span> 分）</span> <span class="tex-math tex-display">\bar{x}_A = 91.00,\quad \sqrt{m_A^2} = 28.34;\qquad \bar{x}_B = 93.59,\quad \sqrt{m_B^2} = 30.33.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>考虑假设检验问题：<span class="tex-math">H_0 : \sigma_A^2 = \sigma_B^2 \leftrightarrow H_1 : \sigma_A^2 \ne \sigma_B^2</span>。通过样本计算可得 <span class="tex-math">S_A^2 = 883.58,\ S_B^2 = 1011.89</span>，而 <span class="tex-math tex-display">\frac{1}{3.72} = \frac{1}{F_{10,10}(0.025)} &lt; \frac{S_A^2}{S_B^2} = 0.873 &lt; F_{10,10}(0.025) = 3.72,</span> 故我们不能拒绝 <span class="tex-math">H_0</span>，即可认为两城市销售门店季度销量的标准差没有差异．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>由于 <span class="tex-math">\mu_B - \mu_A</span> 的置信区间为 <span class="tex-math tex-display">\bar{x}_B - \bar{x}_A \pm \sqrt{\frac{11 + 11}{11 \times 11}}\,s_T\,t_{20}(0.025),</span> 及混合标准差 <span class="tex-math">s_T = \sqrt{(883.58 + 1011.89)/2} = 30.785</span>，代入其它数值可得所求置信区间为 <span class="tex-math">[-24.79, 29.97]</span>．</p>
</dd>
</dl>
</div>

## 五、（16 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>拟合优度检验。原假设 <span class="tex-math">H_0</span>：男性和女性对啤酒类型无偏好<span class="exam-note">（注：本大题各小题分值为 <span class="tex-math">10 + 6 = 16</span> 分；原假设严谨表述应为“男性和女性对啤酒类型的偏好无差异”）</span>。仿照课本，通过计算理论值可得下表．</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"></th>
<th style="text-align: center;">淡啤酒</th>
<th style="text-align: center;">普通啤酒</th>
<th style="text-align: center;">黑啤酒</th>
<th style="text-align: center;">人数</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">男性</td>
<td style="text-align: center;"><span class="tex-math">49(60)</span></td>
<td style="text-align: center;"><span class="tex-math">31(30.6)</span></td>
<td style="text-align: center;"><span class="tex-math">100(89.4)</span></td>
<td style="text-align: center;"><span class="tex-math">180</span></td>
</tr>
<tr>
<td style="text-align: center;">女性</td>
<td style="text-align: center;"><span class="tex-math">51(40)</span></td>
<td style="text-align: center;"><span class="tex-math">20(20.4)</span></td>
<td style="text-align: center;"><span class="tex-math">49(59.6)</span></td>
<td style="text-align: center;"><span class="tex-math">120</span></td>
</tr>
<tr>
<td style="text-align: center;"></td>
<td style="text-align: center;"><span class="tex-math">100</span></td>
<td style="text-align: center;"><span class="tex-math">51</span></td>
<td style="text-align: center;"><span class="tex-math">149</span></td>
<td style="text-align: center;"></td>
</tr>
</tbody>
</table>
</div>
<p>从而，可得检验统计量 <span class="tex-math tex-display">\begin{align*}
Z &amp;= \frac{(49 - 60)^2}{60} + \frac{(31 - 30.6)^2}{30.6} + \frac{(100 - 89.4)^2}{89.4} + \frac{(51 - 40)^2}{40} + \frac{(20 - 20.4)^2}{20.4} \\
&amp;\quad + \frac{(49 - 59.6)^2}{59.6} = 8.197 &gt; \chi^2_2(0.05) = 5.991.
\end{align*}</span> 故我们应拒绝 <span class="tex-math">H_0</span>，即可认为男性和女性对啤酒类型有偏好<span class="exam-note">（注：严谨表述应为“偏好有差异”）</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>该实验为齐一性检验实验，因此在实验前确定要调查的男性和女性人数（各组人数需要足够多），实验时需要分别在男性和女性人群中独立地进行简单随机抽样。如果理解该问题为对啤酒的偏好与性别无关，则使用独立性检验，此时在实验前确定要调查的总人数（人数需要足够多），实验中需要进行简单随机抽样。答清楚一个即可．</p>
</dd>
</dl>
<p><strong>附录</strong>标准正态分布函数：<span class="tex-math">\Phi(1) = 0.8413</span>，<span class="tex-math">\Phi(1.414) = 0.9213</span>，<span class="tex-math">\Phi(1.645) = 0.95</span>，<span class="tex-math">\Phi(1.96) = 0.975</span>．<br />
上分位数：<span class="tex-math">t_{20}(0.05) = 1.7247</span>，<span class="tex-math">t_{20}(0.025) = 2.086</span>，<span class="tex-math">F_{10,10}(0.05) = 2.98</span>，<span class="tex-math">F_{10,10}(0.025) = 3.72</span>，<span class="tex-math">\chi^2_2(0.05) = 5.991</span>，<span class="tex-math">\chi^2_2(0.95) = 0.103</span>．</p>
</div>
