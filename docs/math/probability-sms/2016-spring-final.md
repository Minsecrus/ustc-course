---
title: "2016 年春季学期概率论期末试卷"
---

# 2016 年春季学期概率论期末试卷

<div class="exam-links">

[下载 PDF（61 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-sms/pdf/2016-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-sms/latex/2016-spring-final/2016-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 的联合密度为 <span class="tex-math tex-display">f(x,y) = \frac{2x}{y}\mathrm{e}^{-y-\frac{x^2}{y}}, \quad 0 &lt; x, y &lt; \infty,</span> 求条件密度 <span class="tex-math">f_{X|Y}(x|y)</span> 与条件期望 <span class="tex-math">E(X|Y)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">X_1</span> 和 <span class="tex-math">X_2</span> 的联合密度为 <span class="tex-math tex-display">f(x,y) = \frac{1}{4}\bigl(1 + xy(x^2 - y^2)\bigr), \quad |x| \le 1,\; |y| \le 1,</span> 令 <span class="tex-math">X = X_1 + X_2</span>，记 <span class="tex-math">X, X_1, X_2</span> 的特征函数分别为 <span class="tex-math">\phi(t)</span>，<span class="tex-math">\phi_1(t)</span>，<span class="tex-math">\phi_2(t)</span>。证明： <span class="tex-math tex-display">\phi(t) = \phi_1(t)\phi_2(t),</span> 但 <span class="tex-math">X_1</span> 和 <span class="tex-math">X_2</span> 不独立。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">X_n \xrightarrow{d} X</span>，当 <span class="tex-math">X</span> 为常数 <span class="tex-math">c</span> 时，证明：<span class="tex-math">X_n \xrightarrow{P} X</span>。若 <span class="tex-math">X</span> 不为常数，举例说明结论一般不成立。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">\{X_n\}</span> 为相互独立的随机变量列，且 <span class="tex-math">P(X_k = -\sqrt{k}) = P(X_k = \sqrt{k}) = \frac{1}{2}</span>，试选择适当序列 <span class="tex-math">B_n</span> 并通过验证 Lindeberg 条件说明 <span class="tex-math">\frac{1}{B_n}\sum_{k=1}^{n} X_k \xrightarrow{D} N(0,1)</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 为独立同分布的随机变量，且 <span class="tex-math">\operatorname{Var}(X) = 1</span>。试证： <span class="tex-math tex-display">\text{“}\forall a, b \in \mathbb{R},\; aX + bY \xrightarrow{D} \sqrt{a^2 + b^2}\,X\text{”} \Longleftrightarrow \text{“}X \sim N(0,1)\text{”.}</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">X_k</span> 为独立同分布的随机变量列，且均值存在。若 <span class="tex-math">\frac{1}{\sqrt{n}}\sum_{k=1}^{n}(X_k - v)</span> 依分布收敛到某随机变量 <span class="tex-math">Z</span>，试证 <span class="tex-math">\frac{1}{n}\sum_{k=1}^{n} X_k \xrightarrow{\mathrm{a.s.}} v</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">(X,Y)</span> 服从标准二元正态分布，其相关系数 <span class="tex-math">\rho(X,Y) = r \in (-1,1)</span>。记 <span class="tex-math">\phi(x)</span> 为标准正态分布的密度函数。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>对 <span class="tex-math">n \ge 0</span>，定义如下函数列 <span class="tex-math">H_n(x)</span>：<span class="tex-math">H_0 = 1</span>，<span class="tex-math">(-1)^n H_n \phi = \phi^n</span><span class="exam-errata">（勘误：原文右端作 <span class="tex-math">\phi^n</span>，应为 <span class="tex-math">n</span> 阶导数 <span class="tex-math">\phi^{(n)}</span>）</span>。证明：<span class="tex-math">H_n(x)</span> 是主项为 <span class="tex-math">x^n</span> 的 <span class="tex-math">n</span> 次多项式，且满足正交关系： <span class="tex-math tex-display">\int_{-\infty}^{+\infty} H_m(x) H_n(x) \phi(x)\,\mathrm{d}x = n! I_{\{m=n\}}</span></p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>对 <span class="tex-math">m, n \ge 1</span>，试计算相关系数 <span class="tex-math">\rho(H_m(X), H_n(Y))</span>。</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>设 <span class="tex-math">P(x), Q(y)</span> 为非常数多项式，试证：<span class="tex-math">|\rho(P(X), Q(Y))| \le \rho(X,Y)</span><span class="exam-errata">（勘误：结合题设 <span class="tex-math">r \in (-1,1)</span>，右端应为 <span class="tex-math">|\rho(X,Y)|</span>）</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
