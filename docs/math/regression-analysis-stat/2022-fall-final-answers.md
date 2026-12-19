---
title: "2022 年秋季学期回归分析期末试卷参考解答"
---

# 2022 年秋季学期回归分析期末试卷参考解答

<div class="exam-links">

[试题](/math/regression-analysis-stat/2022-fall-final) / **答案** / [试题+答案](/math/regression-analysis-stat/2022-fall-final-with-answers) · [下载 PDF（90 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/regression-analysis-stat/pdf/2022-fall-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/regression-analysis-stat/latex/2022-fall-final/2022-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20分）</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>A（实线）</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>B（偏相关系数）</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>A/B（很大）</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>B（越小）</p>
</dd>
<dt><span>(e)</span></dt>
<dd>
<p>A（自变量）</p>
</dd>
<dt><span>(f)</span></dt>
<dd>
<p>B（减小）</p>
</dd>
<dt><span>(g)</span></dt>
<dd>
<p>A（变量越多，残差平方和越小，决定系数越大）</p>
</dd>
<dt><span>(h)</span></dt>
<dd>
<p>B（方差分析模型假定各组的方差相同，即方差齐性）</p>
</dd>
<dt><span>(i)</span></dt>
<dd>
<p>A（相关）—— 该题含义不清，忽略</p>
</dd>
<dt><span>(j)</span></dt>
<dd>
<p>A（<span class="tex-math">1</span>，这是因为真实面积公式 <span class="tex-math">S_{\mathrm{true}} = \text{长} \times \text{宽} = L \times W</span>，<span class="tex-math">\log(S_{\mathrm{true}}) = \log(L) + \log(W)</span>，而我们假设了 <span class="tex-math">W \perp L</span>，故未测量的 <span class="tex-math">W</span> 可以放到误差项 <span class="tex-math">\epsilon</span> 中，所以模型 <span class="tex-math">\log(S) = a + b\log(L) + \epsilon</span> 中误差项 <span class="tex-math">\epsilon</span> 与自变量 <span class="tex-math">\log(L)</span> 独立，且 <span class="tex-math">b</span> 的真值为 <span class="tex-math">1</span>，则 <span class="tex-math">b</span> 的 LS 估计是无偏的，其期望等于 <span class="tex-math">b = 1</span>）</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15分）简要回答</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">\mathbf{y}^\perp = \mathbf{y} - \Sigma_{\mathbf{y}\mathbf{x}}\Sigma_{\mathbf{x}\mathbf{x}}^{-1}\mathbf{x}</span>，<span class="tex-math">\operatorname{var}(\mathbf{y}^\perp) = \Sigma_{\mathbf{y}\mathbf{y}\bullet\mathbf{x}}</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>不是，<span class="tex-math">0.57</span> 的含义是：若研究对象中某人比另外一人多上一年学，则其妻子期望比另外一人的妻子多上 <span class="tex-math">0.57</span> 年学。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p><span class="tex-math">z</span> 可能是干扰因素（既与响应 <span class="tex-math">y</span> 有关，也与自变量 <span class="tex-math">x</span> 有关）。在线性模型中添加变量 <span class="tex-math">z</span>：<span class="tex-math">y = a + bx + cz + \epsilon</span> 即控制了 <span class="tex-math">z</span> 的干扰。</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p><span class="tex-math">\bar{y}</span> 也是所有拟合值的平均值，这是因为 LS 方法的正则方程 <span class="tex-math">\sum (y_i - \hat{y}_i) = 0</span>。</p>
</dd>
<dt><span>(e)</span></dt>
<dd>
<p><span class="tex-math">\hat{\beta}_k = \mathbf{x}_k^{\perp\prime}\mathbf{y} \big/ \|\mathbf{x}_k^\perp\|^2</span>，<span class="tex-math">\operatorname{var}(\hat{\beta}_k \mid X) = \sigma^2 \big/ \|\mathbf{x}_k^\perp\|^2</span>。</p>
<p>因为 <span class="tex-math">\|\mathbf{x}_k^\perp\|^2 \le \|\mathbf{x}_k\|^2 = 1</span>，当 <span class="tex-math">\mathbf{x}_k^\perp = \mathbf{x}_k</span> 即 <span class="tex-math">\mathbf{x}_k</span> 与其它各列正交时，<span class="tex-math">\hat{\beta}_k</span> 的方差最小（最小值为 <span class="tex-math">\sigma^2</span>）。（参见 1(c)）</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（20分）</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>：<span class="tex-math">21.4</span> ：<span class="tex-math">0.75</span> ：<span class="tex-math">60</span></p>
<p>：<span class="tex-math">0.91</span>（<span class="tex-math">F = t^2 = 25^2 = 615 = (n - p) \times R^2 / (1 - R^2) = 60 R^2 / (1 - R^2) \to R^2 = 625 / 685 = 0.91</span>）<span class="exam-errata">（勘误：原文误印为 <span class="tex-math">615</span>，实为 <span class="tex-math">25^2 = 625</span>；后文 <span class="tex-math">625 / 685 \approx 0.91</span> 正确。）</span> ：<span class="tex-math">625</span>（<span class="tex-math">25^2</span>） ：<span class="tex-math">60 = n - p</span> ：<span class="tex-math">1 = p - 1</span><span class="exam-errata">（勘误：原参考解答将自由度顺序写反；R 输出中分子自由度在前、分母自由度在后，应为 ：<span class="tex-math">1 = p - 1</span>，：<span class="tex-math">60 = n - p</span>。）</span></p>
<p>：<span class="tex-math">2\mathrm{e}{-34}</span>（与斜率显著性检验的 <span class="tex-math">p</span> 值相同）</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>正相关（因为 <span class="tex-math">\log(\mathrm{BodyWt})</span> 的系数估计为 <span class="tex-math">0.75</span>，所以正相关）。相关系数都是 <span class="tex-math">\sqrt{R^2} = \sqrt{0.91} = 0.95</span>。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15分）</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">\hat{b} = s_{xy} / s_{xx} = r s_x s_y / s_x^2 = 0.5 \times 0.8 / 1 = 0.4</span>。</p>
<p><span class="tex-math">\hat{a} = \bar{y} - \bar{x}\hat{b} = 2 - 0.4 = 1.6</span>。</p>
<p><span class="tex-math">\hat{\sigma}^2 = \dfrac{n - 1}{n - 2}(1 - r^2)s_y^2 = \dfrac{49}{48} \times (1 - 0.25) \times 0.8^2 = 0.49</span>，或略去 <span class="tex-math">\dfrac{n - 1}{n - 2}</span>，<span class="tex-math">\hat{\sigma}^2 = 0.48</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">t = \sqrt{s_{xx}}\,\hat{b} / \hat{\sigma} = \sqrt{(n - 1)s_x^2}\,\widehat{b} / \hat{\sigma} = \sqrt{50 - 1} \times 0.4 / \sqrt{0.49} = 4</span>。原假设下 <span class="tex-math">t \sim t_{n-2} = t_{48}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15分）证明：（MSE 的分解）</p>
<p>首先注意到 LS 拟合 <span class="tex-math">\widehat{\mathbf{y}}</span> 的 MSE 等于其方差： <span class="tex-math tex-display">M(\widehat{\mathbf{y}}) = \operatorname{var}(\widehat{\mathbf{y}}) = P_X \sigma^2</span> 所以 <span class="tex-math">m(\widehat{\mathbf{y}}) = \operatorname{tr}(M) = p\sigma^2</span>。</p>
<p>另一方面，<span class="tex-math">\widetilde{\mathbf{y}} = P_{\mathbf{1}}\mathbf{y}</span>，<span class="tex-math">M(\widetilde{\mathbf{y}}) = \operatorname{var}(\widetilde{\mathbf{y}}) + \mathbf{b}\mathbf{b}^\top</span>，其中方差： <span class="tex-math tex-display">\operatorname{var}(\widetilde{\mathbf{y}}) = P_{\mathbf{1}}\sigma^2</span> 偏差： <span class="tex-math tex-display">\mathbf{b} = E\widetilde{\mathbf{y}} - X\bm{\beta} = -(I_n - P_{\mathbf{1}})X\bm{\beta} = -Z_c\bm{\gamma},</span> 其中 <span class="tex-math">(I_n - P_{\mathbf{1}})X\bm{\beta} = (I_n - P_{\mathbf{1}})(\mathbf{1}\beta_0 + Z\bm{\gamma}) = (I_n - P_{\mathbf{1}})Z\bm{\gamma} = Z_c\bm{\gamma}</span>。所以 <span class="tex-math tex-display">\begin{align*}
M(\widetilde{\mathbf{y}}) &amp;= P_{\mathbf{1}}\sigma^2 + \bm{\gamma}^\top Z_c^\top Z_c \bm{\gamma}, \\
m(\widetilde{\mathbf{y}}) &amp;= \operatorname{tr}(M) = \sigma^2 + \|Z_c \bm{\gamma}\|^2.
\end{align*}</span> 所以当 <span class="tex-math">\|Z_c \bm{\gamma}\|^2 \le (p - 1)\sigma^2</span> 时，<span class="tex-math">m(\widetilde{\mathbf{y}}) \le m(\widehat{\mathbf{y}})</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（15分）</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证：因为 <span class="tex-math">\mathbf{1} \in C(X)</span>，所以 <span class="tex-math">P_X \mathbf{1} = \mathbf{1}</span>，所以 <span class="tex-math tex-display">\hat{y}_k = \bar{\mathbf{x}}_k^\top \hat{\bm{\beta}} = (\mathbf{1}^\top X / n)(X^\top X)^{-1} X^\top \mathbf{y} = \mathbf{1}^\top P_X \mathbf{y} / n = \mathbf{1}^\top \mathbf{y} / n = \bar{y}.</span> <span class="exam-note">（注：此处 <span class="tex-math">\bar{\mathbf{x}}_k</span> 原文如此，按题设即 <span class="tex-math">\mathbf{x}_k = \bar{\mathbf{x}}</span>。）</span></p>
<p>若 <span class="tex-math">y_k = \bar{y} = \hat{y}_k</span>，则完全数据的 LS 估计 <span class="tex-math">\hat{\bm{\beta}}</span> 满足正则方程 <span class="tex-math tex-display">\mathbf{0} = \sum_{i=1}^n \mathbf{x}_i (y_i - \mathbf{x}_i^\top \hat{\bm{\beta}}) = \sum_{i \ne k}^n \mathbf{x}_i (y_i - \mathbf{x}_i^\top \hat{\bm{\beta}})</span> 后者说明 <span class="tex-math">\hat{\bm{\beta}}</span> 也满足删除数据点 <span class="tex-math">k</span> 后的正则方程，所以 <span class="tex-math">\hat{\bm{\beta}}_{-k} = \hat{\bm{\beta}}</span>，且 <span class="tex-math">\mathit{RSS}_{-k} = \mathit{RSS}</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>证明： <span class="tex-math tex-display">\mathit{RSS}_{-k} = \min_{\bm{\beta}} \sum_{i \ne k} (y_i - \mathbf{x}_k^\top \bm{\beta})^2 \le \sum_{i \ne k} (y_i - \mathbf{x}_k^\top \hat{\bm{\beta}})^2 = \mathit{RSS} - e_k^2</span> <span class="exam-errata">（勘误：原文两处求和项中的下标误印为 <span class="tex-math">k</span>，应为 <span class="tex-math">\mathbf{x}_i^\top</span>。）</span></p>
</dd>
</dl>
<p><span class="blank"></span><br />
(a), (b) 也可直接用课件中的如下结论（但我们不要求记忆这类复杂公式）：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\widehat{\bm{\beta}_k} = \widehat{\bm{\beta}} - (X^\top X)^{-1} \mathbf{x}_k e_k / (1 - h_{kk})</span><span class="exam-note">（注：此处 <span class="tex-math">\widehat{\bm{\beta}_k}</span> 即上文删除第 <span class="tex-math">k</span> 个数据点后的估计 <span class="tex-math">\hat{\bm{\beta}}_{-k}</span>。）</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\mathit{RSS}_{-k} = \mathit{RSS} - e_k^2 / (1 - h_{kk})</span>.</p>
</dd>
</dl>
</dd>
</dl>
</div>
