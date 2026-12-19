---
title: "回归分析期末样卷参考解答"
---

# 回归分析期末样卷参考解答

<div class="exam-links">

[试题](/math/regression-analysis-stat/sample-final) / **答案** / [试题+答案](/math/regression-analysis-stat/sample-final-with-answers) · [下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/regression-analysis-stat/pdf/sample-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/regression-analysis-stat/latex/sample-final/sample-final.tex)

</div>

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：原卷注明：这是一份样本试卷，不代表期末试卷与此相同或类似。）</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="exam-note">（注：原参考解答未给出 (a) 小问的解答，并将 (b)–(e) 依次编号为 (a)–(d)；此处按题干编号对应，分值标注沿用原解答。）</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><strong>【5】</strong> <span class="tex-math">t = 3.76 / 1.88 = 2</span>，原假设下 <span class="tex-math">t</span> 统计量服从 <span class="tex-math">t_{n-7} = t_{50}</span>。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p><strong>【5】</strong> <span class="tex-math">F = \dfrac{n-p}{p-1} \times \dfrac{R^2}{1-R^2} = \dfrac{57-7}{7-1} \times \dfrac{0.81}{1-0.81} = 35.526</span>。分布为 <span class="tex-math">F_{p-1, n-p} = F_{6, 50}</span>。</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p><strong>【5】</strong> <span class="tex-math">r_{y\hat{y}} = \sqrt{R^2} = 0.9</span>。</p>
</dd>
<dt><span>(e)</span></dt>
<dd>
<p><strong>【5】</strong> 简单回归的 <span class="tex-math">b</span> 估计的方差 <span class="tex-math">v = \sigma^2 / s_{xx}</span>，而全模型下的 <span class="tex-math">b</span> 估计的方差为 <span class="tex-math">v \times \dfrac{1}{1-R_x^2} = 1.88^2 = 3.534</span>，所以 <span class="tex-math">v = (1 - R_x^2) \times 4.534 = 1.767</span>。<span class="exam-errata">（勘误：原文误印为 <span class="tex-math">4.534</span>，按前式应为 <span class="tex-math">3.534</span>；后续结果 <span class="tex-math">0.5 \times 3.5344 = 1.7672 \approx 1.767</span> 正确。）</span></p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">z_i = 0</span> 时，模型为 <span class="tex-math">y_i = \beta_0 + \beta_1 x_i + \epsilon_i, \; \epsilon_i \sim (0, \sigma^2), \; i = 1, \dots, n_0</span>，此即第一个模型。</p>
<p><span class="tex-math">z_i = 1</span> 时，模型为 <span class="tex-math">y_i = (\beta_0 + \gamma_0) + (\beta_1 + \gamma_1) x_i + \epsilon_i, \; \epsilon_i \sim (0, \sigma^2), \; i = n_0 + 1, \dots, n</span>，此即第二个模型，其中 <span class="tex-math">\alpha_0 = \beta_0 + \gamma_0, \; \alpha_1 = \beta_1 + \gamma_1</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>由 (a) 知，<span class="tex-math">\alpha_1 - \beta_1 = \gamma_1</span>，故 <span class="tex-math">H_0 : \alpha_1 = \beta_1 \Leftrightarrow</span> 在合并后的模型中 <span class="tex-math">H_0 : \gamma_1 = 0</span>。<span class="exam-note">（注：原参考解答未写出具体的检验统计量及其在原假设下的分布。）</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><strong>【10】</strong> 给定 <span class="tex-math">X</span> 条件下 <span class="tex-math">E(\widetilde{\beta} \mid X) = E\bigl((AX)^{-1} AY\bigr) = (AX)^{-1} AX\beta = \beta</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><strong>【10】</strong> 由 GM 定理： <span class="tex-math tex-display">\operatorname{var}(\widetilde{Y}) = (AX)^{-1} A A' (AX)^{-1} \ge \operatorname{var}(\widehat{Y}) = \sigma^2 P_X</span> <span class="exam-errata">（勘误：原文漏写 <span class="tex-math">\sigma^2</span>、左右因子 <span class="tex-math">X</span> 与 <span class="tex-math">X'</span>，以及右侧逆矩阵的转置；应为 <span class="tex-math">\operatorname{var}(\widetilde{Y}) = \sigma^2 X (AX)^{-1} A A' \bigl((AX)^{-1}\bigr)' X'</span>。）</span></p>
<p>因为无偏，<span class="tex-math">M = \operatorname{var}</span>， <span class="tex-math tex-display">m(\widetilde{Y}) = \operatorname{tr} M(\widetilde{Y}) = \operatorname{tr}\bigl(\operatorname{var}(\widetilde{Y})\bigr) \ge \operatorname{tr}\bigl(\operatorname{var}(\widehat{Y})\bigr) = m(\widehat{Y}).</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">M(\widetilde{\beta}) = E(\widetilde{\beta} - \beta)(\widetilde{\beta} - \beta)' = \operatorname{var}(\widetilde{\beta}) + \mathbf{b}\mathbf{b}'</span>，其中 <span class="tex-math">\mathbf{b}</span> 为 <span class="tex-math">\widetilde{\beta}</span> 的偏差： <span class="tex-math tex-display">\mathbf{b} = E(\widetilde{\beta}) - \beta = \begin{pmatrix} E(\widetilde{\beta}_1) - \beta_1 \\ E(\widetilde{\beta}_2) - \beta_2 \end{pmatrix} = \begin{pmatrix} 0 \\ -\beta_2 \end{pmatrix},</span> 其中我们用到了事实 <span class="tex-math">E(\widetilde{\beta}_1) = E\bigl[(X_1' X_1)^{-1} X_1' Y\bigr] = E\bigl[(X_1' X_1)^{-1} X_1' (X_1 \beta_1 + X_2 \beta_2)\bigr] = \beta_1 + (X_1' X_1)^{-1} X_1' X_2 \beta_2 = \beta_1</span>（因为 <span class="tex-math">X_1' X_2 = 0</span>）。另外，<span class="tex-math">\operatorname{var}(\beta_1) = \operatorname{var}\bigl((X_1' X_1)^{-1} X_1' Y\bigr) = \sigma^2 (X_1' X_1)^{-1}</span><span class="exam-errata">（勘误：原文左侧漏写波浪号，应为 <span class="tex-math">\operatorname{var}(\widetilde{\beta}_1)</span>。）</span>，<span class="tex-math">\widetilde{\beta}_2 = 0</span>，故 <span class="tex-math tex-display">\operatorname{var}(\widetilde{\beta}) = \operatorname{var}\begin{pmatrix} \widetilde{\beta}_1 \\ \widetilde{\beta}_2 \end{pmatrix} = \begin{pmatrix} \sigma^2 (X_1' X_1)^{-1} &amp; 0 \\ 0 &amp; 0 \end{pmatrix}</span> 两者相加即得： <span class="tex-math tex-display">M(\widetilde{\beta}) = \begin{pmatrix} \sigma^2 (X_1' X_1)^{-1} &amp; 0 \\ 0 &amp; \beta_2 \beta_2' \end{pmatrix}</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">M(\widehat{\beta}) = \operatorname{var}(\widehat{\beta}) = \sigma^2 (X' X)^{-1}</span>，因为 <span class="tex-math">X_1' X_2 = 0</span>，故 <span class="tex-math tex-display">M(\widehat{\beta}) = \sigma^2 \begin{pmatrix} X_1' X_1 &amp; 0 \\ 0 &amp; X_2' X_2 \end{pmatrix}^{-1} = \begin{pmatrix} \sigma^2 (X_1' X_1)^{-1} &amp; 0 \\ 0 &amp; \sigma^2 (X_2' X_2)^{-1} \end{pmatrix}</span> 由引理，条件 <span class="tex-math">\|X_2 \beta_2\|^2 = \beta_2' X_2' X_2 \beta_2 \le \sigma^2</span> 等价于 <span class="tex-math">\beta_2 \beta_2' \le \sigma^2 (X_2' X_2)^{-1}</span>，所以 <span class="tex-math">M(\widetilde{\beta}) \le M(\widehat{\beta})</span>。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><strong>【8】</strong> <span class="tex-math">Y = X\gamma + \epsilon, \; \epsilon \sim N(0, \sigma^2 I_4)</span>，其中 <span class="tex-math">X = \begin{pmatrix} 1 &amp; 1 \\ 1 &amp; 1 \\ 1 &amp; -1 \\ 1 &amp; -1 \end{pmatrix}</span>。</p>
<p><span class="tex-math">\hat{\alpha} = \dfrac{y_1 + y_2 + y_3 + y_4}{4}</span>，<span class="tex-math">\hat{\beta} = \dfrac{y_1 + y_2 - y_3 - y_4}{4}</span>，<span class="tex-math">\operatorname{var}(\hat{\alpha}) = \operatorname{var}(\hat{\beta}) = \dfrac{\sigma^2}{4}</span>。总方差 <span class="tex-math">= \dfrac{\sigma^2}{2}</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><strong>【8】</strong> <span class="tex-math">\hat{Y} = (\hat{\alpha} + \hat{\beta}, \, \hat{\alpha} + \hat{\beta}, \, \hat{\alpha} - \hat{\beta}, \, \hat{\alpha} - \hat{\beta})' = \left(\dfrac{y_1 + y_2}{2}, \, \dfrac{y_1 + y_2}{2}, \, \dfrac{y_3 + y_4}{2}, \, \dfrac{y_3 + y_4}{2}\right)'</span>。</p>
<p>原假设下 <span class="tex-math">\hat{\beta} = \dfrac{y_1 + y_2}{2}</span><span class="exam-errata">（勘误：原文如此，原假设 <span class="tex-math">H_0:\alpha=\beta</span> 下应为 <span class="tex-math">\hat{\beta} = \dfrac{y_1 + y_2}{4}</span>（即 <span class="tex-math">2\hat{\beta} = \dfrac{y_1 + y_2}{2}</span>）；后续 <span class="tex-math">\hat{Y}_0</span> 与 <span class="tex-math">F</span> 统计量均正确。）</span>，拟合值 <span class="tex-math">\hat{Y}_0 = \left(\dfrac{y_1 + y_2}{2}, \, \dfrac{y_1 + y_2}{2}, \, 0, \, 0\right)'</span>，所以 <span class="tex-math tex-display">F = \frac{\|\hat{Y} - \hat{Y}_0\|^2 / 1}{\|Y - \hat{Y}\|^2 / (4 - 2)} = \frac{2(y_3 + y_4)^2}{(y_1 - y_2)^2 + (y_3 - y_4)^2}</span> <span class="tex-math">H_0</span> 下，<span class="tex-math">F \sim F_{1, 2}</span>。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p><strong>【4】</strong> 方案 2 总方差 <span class="tex-math">= \left(\dfrac{1}{m} + \dfrac{1}{n}\right)\sigma^2 \le \dfrac{\sigma^2}{2}</span>，因为 <span class="tex-math">(m + n)(1/m + 1/n) \ge 4</span>，所以 <span class="tex-math">m + n \ge 8</span>。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（20分）</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>模型写成向量形式 <span class="tex-math">Y = \mathbf{1}a + \mathbf{x}b + \mathbf{z}c + \bm{\epsilon}</span>，令 <span class="tex-math">\mathbf{z}^{\perp} = \mathbf{z} - P_{\mathbf{1}}\mathbf{z} = \mathbf{z} - \mathbf{1}\bar{z}</span> 以及 <span class="tex-math tex-display">\mathbf{x}^{\perp} = \mathbf{x} - P_{(\mathbf{1}, \mathbf{z})}\mathbf{x} = \mathbf{x} - P_{\mathbf{1}}\mathbf{x} - P_{\mathbf{z}^{\perp}}\mathbf{x} = \mathbf{x} - \mathbf{1}\bar{x} - P_{\mathbf{z} - \mathbf{1}\bar{z}}\mathbf{x} = \mathbf{x} - \mathbf{1}\bar{x} - (\mathbf{z} - \mathbf{1}\bar{z})\hat{\gamma}</span> 代入 <span class="tex-math">\hat{b} = \mathbf{x}^{\perp\prime} Y \big/ \|\mathbf{x}^\perp\|^2</span> 即得。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>由 (a) 的结论知 <span class="tex-math tex-display">\operatorname{var}(\hat{b} \mid x, z) = \sigma^2 \Big/ \sum_{i=1}^n \bigl(x_i - \bar{x} - (z_i - \bar{z})\hat{\gamma}\bigr)^2</span> 而由 <span class="tex-math">\hat{\gamma} = s_{xz} / s_{zz}</span>， <span class="tex-math tex-display">\sum_{i=1}^n \bigl(x_i - \bar{x} - (z_i - \bar{z})\hat{\gamma}\bigr)^2 = s_{xx} - 2\hat{\gamma} s_{xz} + \hat{\gamma}^2 s_{zz} = s_{xx} - \frac{s_{xz}^2}{s_{zz}} = s_{xx}(1 - r_{xz}^2).</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>相比于独立情形，<span class="tex-math">\hat{b}</span> 的方差增大了 <span class="tex-math">\mathit{VIF} = 1 / (1 - r_{xz}^2)</span> 倍。</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p><span class="tex-math">x, z</span> 高度相关（比如 <span class="tex-math">r_{xz}^2 \approx 1</span>）而且误差方差较小时，回归方程的显著性检验会比较显著，而 <span class="tex-math">H_0 : b = 0</span> 的检验 <span class="tex-math">t_x = \sqrt{s_{xx}(1 - r_{xz}^2)} \dfrac{\hat{b}}{\hat{\sigma}}</span> 可能会不显著，同样 <span class="tex-math">H_0 : c = 0</span> 的检验 <span class="tex-math">t_z = \sqrt{s_{zz}(1 - r_{xz}^2)} \dfrac{\hat{c}}{\hat{\sigma}}</span> 可能会不显著。</p>
</dd>
</dl>
</dd>
</dl>
</div>
