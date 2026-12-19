---
title: "2025 年秋季学期数理统计进阶（MATH3016）期末试卷（回忆版）"
---

# 2025 年秋季学期数理统计进阶（MATH3016）期末试卷（回忆版）

<div class="exam-links">

[下载 PDF（64 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-statistics-sms/pdf/2025-fall-final-h.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-statistics-sms/latex/2025-fall-final-h/2025-fall-final-h.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（30 分）调查 <span class="tex-math">n</span> 个人对某件事是否支持：支持用“1”表示，不支持用“0”表示，假设每个人对该事件支持的可能性为 <span class="tex-math">p</span>，<span class="tex-math">0 &lt; p &lt; 1</span>. 各人之间相互独立，记调查结果为 <span class="tex-math">X_1, \cdots, X_n</span>（<span class="tex-math">X_i</span> 取值 <span class="tex-math">0</span> 或 <span class="tex-math">1</span>）. 当 <span class="tex-math">n \to \infty</span> 时，请分别给出：</p>
<dl class="exam-list">
<dt><span>a)</span></dt>
<dd>
<p><span class="tex-math">p</span> 和 <span class="tex-math">\eta = p(1 - p)</span> 的一个相合估计量 <span class="tex-math">\hat{p}_n</span> 和 <span class="tex-math">\hat{\eta}_n</span>，说明理由；</p>
</dd>
<dt><span>b)</span></dt>
<dd>
<p>上述 a) 中 <span class="tex-math">\hat{p}_n</span> 和 <span class="tex-math">\hat{\eta}_n</span> 的渐近分布，说明理由；</p>
</dd>
<dt><span>c)</span></dt>
<dd>
<p><span class="tex-math">p</span> 和 <span class="tex-math">\eta</span> 的置信水平为 <span class="tex-math">1 - \alpha</span> 的一个近似置信区间.</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（30 分）设样本 <span class="tex-math">X_1, \cdots, X_n\ \mathrm{i.i.d.} \sim \mathrm{Poisson}(\lambda)</span>，其 p.m.f. 为 <span class="tex-math tex-display">f(x \mid \lambda) = \frac{\lambda^x}{x!} e^{-\lambda}, \quad x = 0, 1, 2, \cdots</span> <span class="tex-math">\lambda &gt; 0</span> 未知.</p>
<dl class="exam-list">
<dt><span>a)</span></dt>
<dd>
<p>请给出 <span class="tex-math">\lambda</span> 的极大似然估计 <span class="tex-math">\hat{\lambda}_{\mathrm{MLE}}</span> 及其渐近分布；</p>
</dd>
<dt><span>b)</span></dt>
<dd>
<p>样本方差 <span class="tex-math">S^2</span> 是 <span class="tex-math">\lambda</span> 的矩估计之一，请给出 <span class="tex-math">S^2</span> 的渐近分布；</p>
<p>提示：<span class="tex-math">E X_i^3 = \lambda(\lambda^2 + 3\lambda + 1)</span>，<span class="tex-math">E X_i^4 = \lambda(\lambda^3 + 6\lambda^2 + 7\lambda + 1)</span></p>
</dd>
<dt><span>c)</span></dt>
<dd>
<p>求 <span class="tex-math">\hat{\lambda}_{\mathrm{MLE}}</span> 关于 <span class="tex-math">S^2</span> 的 <span class="tex-math">\mathrm{ARE}</span>.</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（25 分）设样本 <span class="tex-math">X_1, \cdots, X_n\ \mathrm{i.i.d.} \sim X</span>，<span class="tex-math">\varphi</span> 是 <span class="tex-math">(-\infty, \infty)</span> 上一个处处连续可微函数，满足：对参数空间任意 <span class="tex-math">\theta</span> 值，<span class="tex-math">E_\theta[\varphi(X - \theta)]</span>，<span class="tex-math">E_\theta|\varphi(X - \theta)|^2</span> 以及 <span class="tex-math">E_\theta \varphi'(X - \theta)</span> 均存在有限，且 <span class="tex-math">E_\theta \varphi'(X - \theta) \ne 0</span>. 假设 <span class="tex-math">\theta_0</span> 是方程 <span class="tex-math">E_\theta \varphi(X - \theta) = 0</span> 的唯一解，而 <span class="tex-math">\hat{\theta}_n</span> 是 <span class="tex-math">\sum_{i=1}^{n} \varphi(X_i - \theta) = 0</span> 的解（对一切 <span class="tex-math">n</span> 和样本均存在），并且满足 <span class="tex-math">\hat{\theta}_n \xrightarrow{\mathrm{a.s.}} \theta_0</span>.</p>
<dl class="exam-list">
<dt><span>a)</span></dt>
<dd>
<p>证明 <span class="tex-math">\sqrt{n}(\hat{\theta}_n - \theta_0) \xrightarrow{d} \mathcal{N}\!\left(0, \dfrac{E_{\theta_0}[\varphi(X - \theta_0)]^2}{|E_{\theta_0}\varphi'(X - \theta_0)|^2}\right)</span>；</p>
</dd>
<dt><span>b)</span></dt>
<dd>
<p>设 <span class="tex-math tex-display">\varphi(x) = \begin{cases}
      x, &amp; |x| \le 1/2, \\
      \operatorname{sgn}(x)/2, &amp; |x| &gt; 1/2,
    \end{cases}</span> 总体 <span class="tex-math">X \sim U(\theta - 1, \theta + 1)</span>，请给出 <span class="tex-math">\theta</span> 基于估计量 <span class="tex-math">\hat{\theta}_n</span> 的置信水平 <span class="tex-math">1 - \alpha</span> 的一个近似置信区间.</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15 分）观察一个四面体的骰子是否均匀，投掷了 100 次，记录数据如下</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">点数</th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">2</th>
<th style="text-align: center;">3</th>
<th style="text-align: center;">4</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">次数</td>
<td style="text-align: center;">20</td>
<td style="text-align: center;">30</td>
<td style="text-align: center;">40</td>
<td style="text-align: center;">10</td>
</tr>
</tbody>
</table>
</div>
<p>问：骰子是否均匀？请给出一个近似水平 <span class="tex-math">\alpha = 0.10</span> 的似然比检验结果.</p>
</dd>
</dl>
<p>后附 <span class="tex-math">\chi^2</span> 分布表（略）.</p>
<p><span class="exam-recall-note">（回忆版注：本次考试允许携带计算器，且考前通知了不考察 Wald 检验、计分检验和拟合优度检验。）</span></p>
</div>
