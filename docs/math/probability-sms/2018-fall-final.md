---
title: "2018 年秋季学期概率论期末试卷"
---

# 2018 年秋季学期概率论期末试卷

<div class="exam-links">

[下载 PDF（53 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-sms/pdf/2018-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-sms/latex/2018-fall-final/2018-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">X_1 \sim N(0,1)</span>，<span class="tex-math">X_2 \sim N(\mu, 1)</span>，且 <span class="tex-math">X_1</span> 与 <span class="tex-math">X_2</span> 独立，求 <span class="tex-math">Y = X_1^2 + X_2^2</span> 的特征函数.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15 分）设随机变量 <span class="tex-math">X</span> 的分布列为 <span class="tex-math">P(X = x_k) = p_k,\; k = 1, 2, \dots, n</span>，证明对任一可测函数 <span class="tex-math">g</span> 有熵不等式 <span class="tex-math">H(g(X)) \le H(X)</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">X, Y</span> 为独立同分布的非负随机变量，其密度函数 <span class="tex-math">f</span> 在 <span class="tex-math">(0, +\infty)</span> 上连续. 若对任何 <span class="tex-math">u &gt; 0</span> 给定 <span class="tex-math">X + Y = u</span> 时 <span class="tex-math">X</span> 为 <span class="tex-math">[0, u]</span> 上均匀分布，试证 <span class="tex-math">X</span> 服从指数分布.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15 分）<span class="tex-math">S_n = \sum_{k=1}^{n} X_k</span> 为独立同分布随机变量之和，若矩母函数 <span class="tex-math">M(t) = \mathbb{E}(\mathrm{e}^{tX_1})</span> 存在，证明对 <span class="tex-math">t &gt; 0</span> 有 <span class="tex-math tex-display">P(X_1 \ge a) \le \mathrm{e}^{-at} M(t),</span> 并进一步对 <span class="tex-math">P(X_1 = 1) = P(X_1 = -1) = \frac{1}{2}</span> 证明 <span class="tex-math tex-display">P(S_n \ge a) \le \mathrm{e}^{-\frac{a^2}{2n}}, \qquad a &gt; 0.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">\{X_k\}</span> 为相互独立的随机变量列，<span class="tex-math">P(X_k = 1) = \frac{1}{k}</span>，<span class="tex-math">P(X_k = 0) = 1 - \frac{1}{k}</span>，记 <span class="tex-math">S_n = \sum_{k=1}^{n} X_k</span>. 试选择适当的数列 <span class="tex-math">\mu_n, \sigma_n</span> 并验证 <span class="tex-math tex-display">\frac{1}{\sigma_n}(S_n - \mu_n) \xrightarrow{D} N(0,1).</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">\{X_k\}_{k \ge 1}</span> 为非负随机变量列<span class="exam-errata">（勘误：原文漏写“独立同分布”条件）</span>，<span class="tex-math">\mathbb{E}(X_1) = \mu &gt; 0</span>，<span class="tex-math">S_n = \sum_{k=1}^{n} X_k</span>，令 <span class="tex-math">N(t) = \max\{n : S_n \le t\}</span>. 试证</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">P(\lim_{t \to \infty} N(t) = \infty) = 1</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1}{t} N(t) \xrightarrow{\mathrm{a.s.}} \dfrac{1}{\mu}, \quad t \to \infty.</span></p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（10 分）实对称随机矩阵 <span class="tex-math">A_n = [a_{ij}]_{i,j=1}^{n}</span>，这里 <span class="tex-math">\{a_{ij} : 1 \le i \le j \le n\}</span> 相互独立且与 <span class="tex-math">Y</span> 同分布. 假设 <span class="tex-math">\mathbb{E}(Y) = 0</span>，<span class="tex-math">\mathbb{E}(Y^2) = 1</span>，且 <span class="tex-math">\mathbb{E}(|Y|^k) &lt; \infty\;(\forall k \ge 3)</span>. 令 <span class="tex-math">X_{n,k} = \frac{1}{n}\operatorname{Tr}\!\left(\left(\frac{A_n}{\sqrt{n}}\right)^k\right)</span>，试证当 <span class="tex-math">n \to \infty</span> 时</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">X_{n,k} \xrightarrow{P} \gamma_k := \begin{cases} 0, &amp; k\text{ 为奇数}, \\[4pt] \dfrac{1}{1+k/2}\dbinom{k}{k/2}, &amp; k\text{ 为偶数}. \end{cases}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>进一步假设 <span class="tex-math">Y</span> 各奇阶矩为零，则有 <span class="tex-math">X_{n,3} \xrightarrow{\mathrm{a.s.}} 0</span>.</p>
</dd>
</dl>
</dd>
</dl>
</div>
