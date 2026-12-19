---
title: "2023 年秋季学期概率论与数理统计期末试卷参考解答"
---

# 2023 年秋季学期概率论与数理统计期末试卷参考解答

<div class="exam-links">

[试题](/math/probability-and-statistics/2023-fall-final) / **答案** / [试题+答案](/math/probability-and-statistics/2023-fall-final-with-answers) · [下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2023-fall-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2023-fall-final/2023-fall-final.tex)

</div>

## 一、填空题或单选题（30 分，每小题 3 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1}{4}</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>D.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>D.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\lambda</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>C.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>B.</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>B.</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{n+2}{n+1}</span>.</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>保持不变.</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p><span class="tex-math">44</span>.</p>
</dd>
</dl>
</div>

## 二、（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="exam-note">（注：本题每小题 5 分。）</span>对任意 <span class="tex-math">1 \le k \le n</span>，由 <span class="tex-math tex-display">f_k(x_k) = \int_{-1/2}^{1/2}\cdots\int_{-1/2}^{1/2} \left(1 + \prod_{i \ne k} x_i\right)\,\mathrm{d}x_1\cdots\,\mathrm{d}x_{k-1}\,\mathrm{d}x_{k+1}\cdots\,\mathrm{d}x_n = 1, \quad -\frac{1}{2} \le x_k \le \frac{1}{2},</span> <span class="exam-errata">（勘误：被积函数漏乘 <span class="tex-math">x_k</span>，应为 <span class="tex-math">1 + \prod_{i=1}^n x_i = 1 + x_k\prod_{i \ne k} x_i</span>；积分结果仍为 <span class="tex-math">1</span>。）</span></p>
<p>知 <span class="tex-math">X_k \sim U(-1/2, 1/2)</span>，即 <span class="tex-math">X_k</span> 服从区间 <span class="tex-math">(-1/2, 1/2)</span> 上的均匀分布.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由密度函数的基本性质可知 <span class="tex-math tex-display">\begin{align*}
\mathrm{P}(X_1 &gt; 0, X_2 &gt; 0, \cdots, X_n &gt; 0)
&amp;= \int_0^{1/2}\cdots\int_0^{1/2}\left(1 + \prod_{i=1}^n x_i\right)\,\mathrm{d}x_1\cdots\,\mathrm{d}x_n \\
&amp;= \frac{1}{2^n} + \left(\int_0^{1/2} x\,\mathrm{d}x\right)^n = \frac{1}{2^n} + \frac{1}{8^n} = \frac{4^n + 1}{8^n}.
\end{align*}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>对 <span class="tex-math">2 \le m &lt; n</span>，类似 (1) 可知 <span class="tex-math">X_1, X_2, \cdots, X_m</span> 的联合密度函数为 <span class="tex-math tex-display">f_{1,2,\cdots,m}(x_1, x_2, \cdots, x_m) = 1, \quad -\frac{1}{2} \le x_1, x_2, \cdots, x_m \le \frac{1}{2}.</span> 再由 (1) 可知 <span class="tex-math">X_1, X_2, \cdots, X_m</span> 相互独立. 而当 <span class="tex-math">x_1, x_2, \cdots, x_n</span> 均不为 <span class="tex-math">0</span> 时，联合密度函数 <span class="tex-math">f(x_1, x_2, \cdots, x_n) \ne 1</span>，从而知 <span class="tex-math">X_1, X_2, \cdots, X_n</span> 不相互独立.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">f_{m+1,\cdots,n}(x_{m+1}, \cdots, x_n)</span> 为 <span class="tex-math">\bm{X}^{(2)}</span> 的边缘密度函数，则类似于 (3) 中结论可知 <span class="tex-math tex-display">f_{m+1,\cdots,n}(x_{m+1}, \cdots, x_n) = 1, \quad -1/2 \le x_{m+1}, \cdots, x_n \le 1/2.</span> 故由条件密度基本公式 <span class="tex-math tex-display">f(x_1, \cdots, x_m \mid x_{m+1}, \cdots, x_n) = \frac{f(x_1, x_2, \cdots, x_n)}{f_{m+1,\cdots,n}(x_{m+1}, \cdots, x_n)},</span> 可知结论成立.</p>
</dd>
</dl>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<p>记 <span class="tex-math">Z = |Y|</span>，函数 <span class="tex-math">u = \frac{1}{\sigma^2}(x^2 + z^2),\; v = z/x</span>. 注意到 <span class="tex-math">(x, z) \longmapsto (u, v)</span> 为一一映射，且 Jacobi 行列式为 <span class="tex-math tex-display">J^{-1} = \left|\frac{\partial(u, v)}{\partial(x, z)}\right| = \begin{vmatrix} 2x/\sigma^2 &amp; 2z/\sigma^2 \\ -z/x^2 &amp; 1/x \end{vmatrix} = \frac{2}{\sigma^2}\left(1 + \frac{z^2}{x^2}\right) = \frac{2(1 + v^2)}{\sigma^2}.</span> 由 <span class="tex-math">(X, Z)</span> 的联合密度函数为 <span class="tex-math">f(x, z) = \frac{1}{\pi\sigma^2}\mathrm{e}^{-(x^2 + z^2)/(2\sigma^2)},\; -\infty &lt; x &lt; \infty,\; z &gt; 0</span> 及密度变换公式可知 <span class="tex-math">(U, V)</span> 的联合密度为 <span class="tex-math tex-display">g(u, v) = f(x, z)|J| = \frac{1}{2\pi(1 + v^2)}\mathrm{e}^{-u/2}, \quad u &gt; 0, \; -\infty &lt; v &lt; \infty.</span> <span class="exam-note">（注：变量取值范围不写或写错扣 1 分。）</span>由 <span class="tex-math">g(u, v)</span> 可分离变量知，<span class="tex-math">U</span> 服从参数为 <span class="tex-math">1/2</span> 的指数分布（或自由度为 <span class="tex-math">2</span> 的 <span class="tex-math">\chi^2</span> 分布），<span class="tex-math">V</span> 服从 Cauchy 分布，且两者相互独立.</p>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="exam-note">（注：本题每小题 5 分。）</span>由 <span class="tex-math">\mathrm{E}X = \theta + \sigma</span> 可知所求矩估计 <span class="tex-math">\hat{\theta} = \overline{X} - \sigma</span>，其中 <span class="tex-math">\overline{X}</span> 为样本均值. 再由似然函数 <span class="tex-math tex-display">L(\theta) = \frac{1}{\sigma^n}\exp\left\{-\sum_{i=1}^n \frac{x_i - \theta}{\sigma}\right\}I_{[\theta,\infty)}(x_1, x_2, \cdots, x_n)</span> 可知最大似然估计 <span class="tex-math">\tilde{\theta} = X_{(1)} = \min\{X_1, \cdots, X_n\}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>通过计算知 <span class="tex-math">\mathrm{E}(\hat{\theta}) = \theta</span> 及 <span class="tex-math">\mathrm{E}(\tilde{\theta}) = \theta + \sigma/n</span>，故 <span class="tex-math">\hat{\theta}</span> 是 <span class="tex-math">\theta</span> 的无偏估计，而 <span class="tex-math">\tilde{\theta}</span> 则不是，可修正为 <span class="tex-math">\tilde{\theta}^* = X_{(1)} - \sigma/n</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>由 <span class="tex-math">\hat{\theta} = \frac{1}{n}\sum_{i=1}^n (X_i - \sigma)</span> 及独立同分布场合下的中心极限定理可知 <span class="tex-math tex-display">b/\sqrt{n} = \sqrt{\mathrm{Var}(\hat{\theta})} = \sigma/\sqrt{n},</span> 故 <span class="tex-math">b = \sigma</span>.</p>
</dd>
</dl>
</div>

## 五、（12 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="exam-note">（注：本题每小题 6 分。注意 <span class="tex-math">H_0, H_1</span> 的设置（1 分），检验统计量的选取（1 分），数值计算（1 分），分位数的使用（1 分），决策结果（2 分）各步骤是否正确。）</span><span class="tex-math">H_0:\mu \ge \mu_0 = 22</span>（或 <span class="tex-math">\mu = \mu_0</span>）<span class="tex-math">\leftrightarrow H_1:\mu &lt; \mu_0</span>. 由检验统计量 <span class="tex-math tex-display">t = \frac{\bar{x} - \mu_0}{s/\sqrt{n}} = \frac{17.9 - 22}{\sqrt{25.4/10}} = -2.57 &lt; -t_9(0.05) = -1.8331,</span> 故拒绝 <span class="tex-math">H_0</span>，即可以认为新药的副作用显著变小.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">H_0:\sigma^2 \ge \sigma_0^2 = 84.64</span>（或 <span class="tex-math">\sigma^2 = \sigma_0^2</span>）<span class="tex-math">\leftrightarrow H_1:\sigma^2 &lt; \sigma_0^2</span>. 由检验统计量 <span class="tex-math tex-display">\chi^2 = \frac{(n - 1)s^2}{\sigma_0^2} = \frac{9 \times 25.4}{84.64} = 2.7 &lt; \chi_9^2(0.95) = 3.325,</span> 故拒绝 <span class="tex-math">H_0</span>，即可以认为新药的方差显著变小.</p>
</dd>
</dl>
</div>

## 六、（8 分）

<div class="exam-body" v-pre>
<p>齐次性检验. 原假设 <span class="tex-math">H_0</span>：这三部作品在选择这些常用词的习惯没有差异. 检验统计量为 <span class="tex-math tex-display">\chi^2 = \sum_{i=1}^4 \sum_{j=1}^3 \frac{(n_{ij} - n_{i\cdot}n_{\cdot j}/n)^2}{n_{i\cdot}n_{\cdot j}/n}.</span> 在原假设成立条件下，该统计量的极限分布是自由度为 <span class="tex-math">(4 - 1) \times (3 - 1) = 6</span> 的卡方分布. 代入数据计算可得 <span class="tex-math tex-display">\chi^2 = 19.722 &gt; \chi_{0.05}^2(6) = 12.592,</span> 故在 <span class="tex-math">\alpha = 0.05</span> 下，我们可以拒绝原假设，即认为这三部作品在选择常用词的习惯上有显著差异.</p>
</div>
