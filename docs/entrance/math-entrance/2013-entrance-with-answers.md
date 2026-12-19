---
title: "2013 年新生入学考试（数学）试卷及参考解答"
---

# 2013 年新生入学考试（数学）试卷及参考解答

<div class="exam-links">

[试题](/entrance/math-entrance/2013-entrance) / [答案](/entrance/math-entrance/2013-entrance-answers) / **试题+答案** · [下载 PDF（85 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/entrance/math-entrance/pdf/2013-entrance-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/entrance/math-entrance/latex/2013-entrance/2013-entrance.tex)

</div>

## 一、解答题（共六题，每题 20 分，共 120 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\triangle ABC</span> 中，<span class="tex-math">D</span> 为 <span class="tex-math">BC</span> 中点，<span class="tex-math">AB = 5</span>，<span class="tex-math">AC = 7</span>，<span class="tex-math">AD = 4</span>，求 <span class="tex-math">\triangle ABC</span> 的面积。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\overline{BD} = \overline{CD} = x</span>，利用余弦公式解方程得 <span class="tex-math">x = \sqrt{21}</span>，进而 <span class="tex-math">S = 10\sqrt{3}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>正方体 <span class="tex-math">ABCD - EFGH</span> 棱长为 <span class="tex-math">1</span>，<span class="tex-math">P, Q</span> 为 <span class="tex-math">AB, CB</span> 中点，求平面 <span class="tex-math">HPQ</span> 截该正方体所得面积。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
S_{\text{投影}} &amp;= \frac{7}{8}, \\
\cos\theta_{\text{面面角}} &amp;= \frac{3}{\sqrt{17}}, \\
S &amp;= \frac{S_{\text{投影}}}{\cos\theta_{\text{面面角}}} = \frac{7\sqrt{17}}{24}.
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>抛物线 <span class="tex-math">y = x^2</span> 交一圆于四点 <span class="tex-math">A, B, C, D</span>，证明：<span class="tex-math">AB, CD</span> 斜率互为相反数。</p>
<p><strong>【解答】</strong> <strong>思路 1</strong></p>
<p>将抛物线方程 <span class="tex-math">y = x^2</span> 代入圆方程 <span class="tex-math">x^2 + y^2 + 2Ax + 2By + C = 0</span>，得到 <span class="tex-math">x^4 + (2B + 1)x^2 + 2Ax + C = 0</span>，因此 <span class="tex-math">x_1 + x_2 + x_3 + x_4 = 0</span>。</p>
<p>另一方面， <span class="tex-math tex-display">k_1 + k_2 = \frac{x_a - x_b}{y_a - y_b} + \frac{x_c - x_d}{y_c - y_d} = \frac{1}{x_a + x_b} + \frac{1}{x_c + x_d},</span> <span class="exam-errata">（勘误：此处斜率写反，应为 <span class="tex-math">k_1 + k_2 = \frac{y_a - y_b}{x_a - x_b} + \frac{y_c - y_d}{x_c - x_d} = (x_a + x_b) + (x_c + x_d) = 0</span>，原式亦未排除 <span class="tex-math">x_a + x_b = 0</span> 的情形）</span>所以无论 <span class="tex-math">(x_a, y_a), (x_b, y_b), (x_c, y_c), (x_d, y_d)</span> 与 <span class="tex-math">(x_1, y_1), (x_2, y_2), (x_3, y_3), (x_4, y_4)</span> 如何对应，都有 <span class="tex-math">k_1 + k_2 = 0</span>。证毕。</p>
<p><strong>思路 2</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明 <span class="tex-math">AB /\!/ CD \Leftrightarrow AC /\!/ BD \Leftrightarrow AD /\!/ BC</span><span class="exam-errata">（勘误：原解此处将“斜率互为相反数”误写为平行，且后续步骤仅给出逆命题（斜率相反 <span class="tex-math">\Rightarrow</span> 四点共圆）的思路，仍需补充唯一性论证）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设有两条斜率相反的直线 <span class="tex-math">AB, CD</span> 分别交抛物线 <span class="tex-math">y = x^2</span> 于 <span class="tex-math">A, B</span> 和 <span class="tex-math">C, D</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>利用曲线系方程证明 <span class="tex-math">A, B, C, D</span> 四点共圆</p>
</dd>
</dl>
<p>具体地，设 <span class="tex-math tex-display">\begin{cases}
l_{AB} : \mathrm{eq1} \\
l_{CD} : \mathrm{eq2} \\
y = x^2 : \mathrm{eq3}
\end{cases}</span> 则曲线系方程为 <span class="tex-math">\lambda \cdot \mathrm{eq1} \cdot \mathrm{eq2} + \mu \cdot \mathrm{eq3} = 0</span>。分析二次项 <span class="tex-math">xy</span> 的系数即可得到结果。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>试求 <span class="tex-math">a</span> 范围，使得关于 <span class="tex-math">x</span> 的一元三次方程 <span class="tex-math">x^3 + ax^2 + 1 = 0</span> 有唯一实根。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">a = -\frac{x^3 + 1}{x^2} = -x - \frac{1}{x^2}.</span> 求导得 <span class="tex-math">\dfrac{\mathrm{d}a}{\mathrm{d}x} = -1 + \dfrac{2}{x^3}</span>。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">x \in</span></th>
<th style="text-align: center;"><span class="tex-math">(-\infty, 0)</span></th>
<th style="text-align: center;"><span class="tex-math">(0, \sqrt[3]{2})</span></th>
<th style="text-align: center;"><span class="tex-math">(\sqrt[3]{2}, +\infty)</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">趋势</td>
<td style="text-align: center;"><span class="tex-math">\searrow</span></td>
<td style="text-align: center;"><span class="tex-math">\nearrow</span></td>
<td style="text-align: center;"><span class="tex-math">\searrow</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">a \in</span></td>
<td style="text-align: center;"><span class="tex-math">(-\infty, +\infty)</span></td>
<td style="text-align: center;"><span class="tex-math">\left(-\infty, -\dfrac{2}{3}\sqrt[3]{2}\right)</span></td>
<td style="text-align: center;"><span class="tex-math">\left(-\infty, -\dfrac{2}{3}\sqrt[3]{2}\right)</span> <span class="blank"></span></td>
</tr>
</tbody>
</table>
</div>
<p>所以 <span class="tex-math">a \in \left(-\dfrac{2}{3}\sqrt[3]{2}, +\infty\right)</span>。<span class="exam-errata">（勘误：原文计算有误：当 <span class="tex-math">x = \sqrt[3]{2}</span> 时，<span class="tex-math">a = -\sqrt[3]{2} - \frac{1}{(\sqrt[3]{2})^2} = -\frac{3}{2}\sqrt[3]{2}</span>，故表中两处及结论均应为 <span class="tex-math">-\frac{3}{2}\sqrt[3]{2}</span>，正确范围为 <span class="tex-math">a \in \left(-\frac{3}{2}\sqrt[3]{2}, +\infty\right)</span>）</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>数列 <span class="tex-math">a_n</span> 满足：<span class="tex-math">a_1 = 1</span>，<span class="tex-math">a_{n+1} = a_n + 2n + 1</span>，证明： <span class="tex-math tex-display">\sum_{k=1}^{n} \frac{1}{a_k} &lt; \frac{5}{3}.</span></p>
<p><strong>【解答】</strong> 易证 <span class="tex-math">a_n = n^2</span>。</p>
<p>所以 <span class="tex-math tex-display">\begin{align*}
\sum_{k=1}^{n} \frac{1}{a_k} &amp;= 1 + \sum_{k=2}^{n} \frac{1}{n^2} \\
&amp;&lt; 1 + \sum_{k=2}^{n} \frac{1}{(n - 0.5)(n + 0.5)} \\
&amp;= 1 + \sum_{k=2}^{n} \frac{1}{n - 0.5} - \frac{1}{n + 0.5} \\
&amp;= 1 + \frac{1}{2 - 0.5} - \frac{1}{n + 0.5} \\
&amp;= \frac{5}{3} - \frac{1}{n + 0.5} \\
&amp;&lt; \frac{5}{3}.
\end{align*}</span> <span class="exam-errata">（勘误：前三行求和式中的哑变量应为 <span class="tex-math">k</span>（即 <span class="tex-math">\frac{1}{k^2}</span>、<span class="tex-math">\frac{1}{(k - 0.5)(k + 0.5)}</span>、<span class="tex-math">\left(\frac{1}{k - 0.5} - \frac{1}{k + 0.5}\right)</span>），且第二步严格不等号仅在 <span class="tex-math">n \ge 2</span> 时成立（<span class="tex-math">n = 1</span> 时 <span class="tex-math">\frac{1}{a_1} = 1 &lt; \frac{5}{3}</span> 显然成立））</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设集合 <span class="tex-math">I = 1, 2, \ldots, n</span><span class="exam-errata">（勘误：原文漏写集合花括号，应为 <span class="tex-math">I = \{1, 2, \ldots, n\}</span>）</span>，<span class="tex-math">A, B \subseteq I</span>，<span class="tex-math">|A| = |B| = k</span>，若正整数 <span class="tex-math">n, k</span> 给定（<span class="tex-math">1 \le k \le n</span>），令 <span class="tex-math">\xi = |A \cap B|</span>，求 <span class="tex-math">\xi</span> 的分布列和数学期望。</p>
<p><strong>【解答】</strong> </p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">\xi</span></th>
<th style="text-align: center;"><span class="tex-math">0</span></th>
<th style="text-align: center;"><span class="tex-math">1</span></th>
<th style="text-align: center;"><span class="tex-math">\cdots</span></th>
<th style="text-align: center;"><span class="tex-math">m</span></th>
<th style="text-align: center;"><span class="tex-math">\cdots</span></th>
<th style="text-align: center;"><span class="tex-math">k</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">P(\xi)</span></td>
<td style="text-align: center;"><span class="tex-math">\dfrac{C_{n-k}^k}{C_n^k}</span></td>
<td style="text-align: center;"><span class="tex-math">\dfrac{C_k^1 C_{n-k}^{k-1}}{C_n^k}</span></td>
<td style="text-align: center;"><span class="tex-math">\cdots</span></td>
<td style="text-align: center;"><span class="tex-math">\dfrac{C_k^m C_{n-k}^{k-m}}{C_n^k}</span></td>
<td style="text-align: center;"><span class="tex-math">\cdots</span></td>
<td style="text-align: center;"><span class="tex-math">\dfrac{1}{C_n^k}</span> <span class="blank"></span></td>
</tr>
</tbody>
</table>
</div>
<p><span class="tex-math">P(\xi) = \dfrac{k^2}{n}</span><span class="exam-errata">（勘误：此处符号误写，应为数学期望 <span class="tex-math">E(\xi) = \frac{k^2}{n}</span>）</span></p>
<p>注意到，当 <span class="tex-math">k &gt; \dfrac{1}{2}n</span> 时，如果延伸定义 <span class="tex-math">C_n^m = 0</span>（当 <span class="tex-math">n &lt; m</span> 或 <span class="tex-math">n &lt; 0</span> 或 <span class="tex-math">m &lt; 0</span> 时），则分布列不需要更改仍然成立。</p>
</dd>
</dl>
</div>
