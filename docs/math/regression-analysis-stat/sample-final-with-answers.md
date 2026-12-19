---
title: "回归分析期末样卷及参考解答"
---

# 回归分析期末样卷及参考解答

<div class="exam-links">

[试题](/math/regression-analysis-stat/sample-final) / [答案](/math/regression-analysis-stat/sample-final-answers) / **试题+答案** · [下载 PDF（109 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/regression-analysis-stat/pdf/sample-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/regression-analysis-stat/latex/sample-final/sample-final.tex)

</div>

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：原卷注明：这是一份样本试卷，不代表期末试卷与此相同或类似。）</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20分）某同学分析数据时假设了如下线性模型 <span class="tex-math tex-display">y_i = a + b x_i + \gamma' \mathbf{z}_i + \epsilon_i, \quad i = 1, \dots, n, \quad n = 57</span> 其中 <span class="tex-math">x_i</span> 是感兴趣的自变量，<span class="tex-math">\mathbf{z}_i</span> 是 <span class="tex-math">5 \times 1</span> 的控制变量（向量），<span class="tex-math">\gamma</span> 是 <span class="tex-math">5 \times 1</span> 的参数向量。她认为 <span class="tex-math">b \ne 0</span>，其原假设为 <span class="tex-math">H_0 : b = 0</span>。假设 <span class="tex-math">\epsilon_i, \; i = 1, \dots, n</span> iid <span class="tex-math">\sim N(0, \sigma^2)</span>，且与 <span class="tex-math">x_i</span> 和 <span class="tex-math">\mathbf{z}_i</span> 独立。应用最小二乘法拟合数据得到 <span class="tex-math">\widehat{b} = 3.76</span>，其标准差为 <span class="tex-math">1.88</span>，复相关系数平方 <span class="tex-math">R^2 = 0.81</span>。假设自变量 <span class="tex-math">x</span> 与 <span class="tex-math">\mathbf{z}</span> 的相关性度量 <span class="tex-math">R_x^2 = \frac{\|\widehat{\mathbf{x}} - \mathbf{1}\bar{x}\|^2}{\|\mathbf{x} - \mathbf{1}\bar{x}\|^2} = 0.5</span>（这里 <span class="tex-math">\widehat{\mathbf{x}}</span> 是 <span class="tex-math">\mathbf{x} = (x_1, \dots, x_n)'</span> 在其它自变量张成空间上的投影）。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>所有拟合值的算术平均大于、等于还是小于 <span class="tex-math">\bar{y}</span>？</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>计算 <span class="tex-math">H_0</span> 的 <span class="tex-math">t</span>-检验统计量的值，它在原假设下服从什么分布？</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>计算回归方程的显著性的 <span class="tex-math">F</span> 检验统计量的值，它在原假设下服从什么分布？</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>计算响应变量与拟合值的样本相关系数。</p>
</dd>
<dt><span>(e)</span></dt>
<dd>
<p>求在模型中删除变量 <span class="tex-math">\mathbf{z}_i</span> 之后 <span class="tex-math">x_i</span> 的回归系数估计的方差。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-note">（注：原参考解答未给出 (a) 小问的解答，并将 (b)–(e) 依次编号为 (a)–(d)；此处按题干编号对应，分值标注沿用原解答。）</span></p>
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
<p>（10分）数据 <span class="tex-math">(y_i, x_i, z_i), \; i = 1, \dots, n</span> 中 <span class="tex-math">y_i</span> 是体重，<span class="tex-math">x_i</span> 是身高，<span class="tex-math">z_i = 0, \; i = 1, \dots, n_0</span> 代表女性；<span class="tex-math">z_i = 1, \; i = n_0 + 1, \dots, n</span> 代表男性。对女性和男性分别假设模型： <span class="tex-math tex-display">\begin{align*}
y_i &amp;= \beta_0 + \beta_1 x_i + \epsilon_i, \quad \epsilon_i \sim (0, \sigma^2), \quad i = 1, \dots, n_0, \\
y_i &amp;= \alpha_0 + \alpha_1 x_i + \epsilon_i, \quad \epsilon_i \sim (0, \sigma^2), \quad i = n_0 + 1, \dots, n.
\end{align*}</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>试说明上述两个模型可以合并成一个模型： <span class="tex-math tex-display">y_i = \beta_0 + \beta_1 x_i + \gamma_0 z_i + \gamma_1 z_i x_i + \epsilon_i, \quad \epsilon_i \sim (0, \sigma^2), \quad i = 1, 2, \dots, n,</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>在合并模型中如何检验 <span class="tex-math">H_0 : \beta_1 = \alpha_1</span>？检验统计量在原假设下服从什么分布？</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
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
<p>（10分）假设线性模型 <span class="tex-math">Y_{n \times 1} = X_{n \times p} \beta_{p \times 1} + \epsilon_{n \times 1}, \; \epsilon \sim (0, \sigma^2)</span>，假设 <span class="tex-math">X</span> 列满秩。记 <span class="tex-math">\beta</span> 的 LS 估计为 <span class="tex-math">\widehat{\beta}</span>，<span class="tex-math">\widehat{Y} = X\widehat{\beta}</span>。设 <span class="tex-math">A</span> 为任意一个 <span class="tex-math">p \times n</span> 矩阵，使得 <span class="tex-math">AX</span> 可逆。令 <span class="tex-math">\widetilde{\beta} = (AX)^{-1} AY</span> 以及 <span class="tex-math">\widetilde{Y} = X\widetilde{\beta}</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明 <span class="tex-math">\widetilde{\beta}</span> 是 <span class="tex-math">\beta</span> 无偏估计。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>对任何随机向量 <span class="tex-math">Y^*_{n \times 1}</span>，其均方误差定义为 <span class="tex-math">m(Y^*) = E\|Y^* - X\beta\|^2</span>。证明 <span class="tex-math">m(\widetilde{Y}) \ge m(\widehat{Y})</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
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
<p>（20分）假设线性模型 <span class="tex-math">Y_{n \times 1} = X_{n \times p} \beta_{p \times 1} + \epsilon_{n \times 1}, \; \epsilon \sim (0, \sigma^2)</span>，假设 <span class="tex-math">X</span> 列满秩。记 <span class="tex-math">\beta</span> 的 LS 估计为 <span class="tex-math">\widehat{\beta}</span>，<span class="tex-math">\widehat{Y} = X\widehat{\beta}</span>。划分 <span class="tex-math">X = (X_1, X_2)</span>，其中 <span class="tex-math">X_1</span> 为 <span class="tex-math">n \times k</span> 矩阵，<span class="tex-math">X_2</span> 为 <span class="tex-math">n \times (p - k)</span> 矩阵（<span class="tex-math">1 \le k &lt; p</span>），划分 <span class="tex-math">\beta = (\beta_1', \beta_2')'</span>，<span class="tex-math">\beta_1</span> 和 <span class="tex-math">\beta_2</span> 分别为 <span class="tex-math">k \times 1</span> 和 <span class="tex-math">(p - k) \times 1</span> 向量。记 <span class="tex-math">\widetilde{\beta} = (\widetilde{\beta}_1, \widetilde{\beta}_2)'</span>，其中 <span class="tex-math">\widetilde{\beta}_1 = (X_1' X_1)^{-1} X_1' Y, \; \widetilde{\beta}_2 = 0</span>。假设 <span class="tex-math">X_1' X_2 = 0</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>记 <span class="tex-math">\widetilde{\beta}</span> 的均方误差矩阵为 <span class="tex-math">M(\widetilde{\beta}) = E(\widetilde{\beta} - \beta)(\widetilde{\beta} - \beta)'</span>，证明 <span class="tex-math tex-display">M(\widetilde{\beta}) = \begin{pmatrix} \sigma^2 (X_1' X_1)^{-1} &amp; 0 \\ 0 &amp; \beta_2 \beta_2' \end{pmatrix}</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>证明当 <span class="tex-math">\|X_2 \beta_2\|^2 \le \sigma^2</span> 时，<span class="tex-math">M(\widetilde{\beta}) \le M(\widehat{\beta})</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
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
<p>（20分）为了使用天平测量两个物体的重量 <span class="tex-math">\alpha</span> 和 <span class="tex-math">\beta</span>，现测量 <span class="tex-math">\alpha + \beta</span> 两次，得到测量值 <span class="tex-math">y_1, y_2</span>；测量 <span class="tex-math">\alpha - \beta</span> 两次，得到测量值 <span class="tex-math">y_3, y_4</span>。假设各次测量误差独立，服从 <span class="tex-math">N(0, \sigma^2)</span> 分布且与真实重量是可加的。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>写出上述测量方案的线性回归模型的矩阵形式，特别地，设计阵 <span class="tex-math">X</span> 的具体形式。并求出 <span class="tex-math">\alpha, \beta</span> 的 LS 估计及其方差。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>求出原假设 <span class="tex-math">H_0 : \alpha = \beta</span> 的 <span class="tex-math">F</span> 检验统计量（以 <span class="tex-math">y_1, \dots, y_4</span> 表示），该统计量在原假设下的分布是什么？</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>另外一种方案是单独测量 <span class="tex-math">\alpha, \beta</span> 各 <span class="tex-math">m</span> 和 <span class="tex-math">n</span> 次，为了得到不大于第一种方案的总估计方差（<span class="tex-math">\alpha, \beta</span> 的 LS 估计的方差之和），那么总测量次数 <span class="tex-math">m + n</span> 最少应该是多少？</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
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
<p>（20分）假设数据 <span class="tex-math">(x_i, y_i, z_i), \; i = 1, 2, \dots, n</span> 满足线性模型 <span class="tex-math tex-display">y_i = a + b x_i + c z_i + \epsilon_i, \quad \epsilon_1, \dots, \epsilon_n \text{ iid} \sim (0, \sigma^2),</span> 其中 <span class="tex-math">a, b, c, \sigma^2</span> 为未知参数，误差项 <span class="tex-math">\epsilon_i</span> 与 <span class="tex-math">(x_i, z_i)</span> 独立。模型也可等价地写成 <span class="tex-math tex-display">\mathbf{y} = \mathbf{1}a + \mathbf{x}b + \mathbf{z}c + \bm{\epsilon}, \quad \bm{\epsilon} \sim (0, \sigma^2 I_n),</span> 其中 <span class="tex-math">\mathbf{y} = (y_1, \dots, y_n)'</span>，<span class="tex-math">\mathbf{1} = (1, 1, \dots, 1)'</span>，<span class="tex-math">\mathbf{x} = (x_1, \dots, x_n)'</span>，<span class="tex-math">\mathbf{z} = (z_1, \dots, z_n)'</span>，<span class="tex-math">\bm{\epsilon} = (\epsilon_1, \dots, \epsilon_n)'</span>。已知 <span class="tex-math">b</span> 的最小二乘估计 <span class="tex-math tex-display">\begin{equation}
\widehat{b} = \mathbf{x}^{\perp\prime}\mathbf{y} \big/ \|\mathbf{x}^{\perp\prime}\mathbf{x}^{\perp}\|^2,
\end{equation}</span> <span class="exam-errata">（勘误：原文如此，(1) 式分母应为 <span class="tex-math">\|\mathbf{x}^\perp\|^2</span>（即 <span class="tex-math">\mathbf{x}^{\perp\prime}\mathbf{x}^\perp</span>）。）</span></p>
<p>其中 <span class="tex-math">\mathbf{x}^{\perp} = \mathbf{x} - P_{\mathbf{1}, \mathbf{z}}\mathbf{x}</span>，其中 <span class="tex-math">P_{\mathbf{1}, \mathbf{z}}</span> 是 <span class="tex-math">\mathbf{1}, \mathbf{z}</span> 张成的空间对应的投影阵。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>由上述 <span class="tex-math">\widehat{b}</span> 的公式 (1)，证明 <span class="tex-math">b</span> 的最小二乘估计为 <span class="tex-math tex-display">\widehat{b} = \frac{\sum_{i=1}^n \bigl(x_i - \bar{x} - (z_i - \bar{z})\widehat{\gamma}\bigr) y_i}{\sum_{i=1}^n \bigl(x_i - \bar{x} - (z_i - \bar{z})\widehat{\gamma}\bigr)^2},</span> 其中 <span class="tex-math">\widehat{\gamma} = s_{xz} / s_{zz} = \sum_{i=1}^n (z_i - \bar{z}) x_i \big/ \sum_{i=1}^n (z_i - \bar{z})^2</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>证明 <span class="tex-math">b</span> 的最小二乘估计的方差 <span class="tex-math tex-display">\operatorname{var}(\widehat{b} \mid x, z) = \frac{\sigma^2}{(1 - r_{xz}^2) s_{xx}},</span> 其中 <span class="tex-math">s_{xx} = \sum_{i=1}^n (x_i - \bar{x})^2</span>，<span class="tex-math">r_{xz}</span> 为 <span class="tex-math">(x_i, z_i), \; i = 1, \dots, n</span> 的样本相关系数。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>相比于 <span class="tex-math">x_i</span> 与 <span class="tex-math">z_i</span> 不相关的情形，<span class="tex-math">b</span> 的 LS 估计的方差增加还是减少了多少倍？</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>假设已知回归方程的显著性检验是高度显著的，即 <span class="tex-math">H_0 : b = c = 0</span> 的 <span class="tex-math">F</span>-检验高度显著。利用 (b) 和 (c) 的结果，说明什么情况下有可能原假设 <span class="tex-math">H_{01} : b = 0</span> 和 <span class="tex-math">H_{02} : c = 0</span> 的 <span class="tex-math">t</span>-检验都不显著。</p>
</dd>
</dl>
<p><strong>【解答】</strong> （20分）</p>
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
