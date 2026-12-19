---
title: "回归分析期末样卷"
---

# 回归分析期末样卷

<div class="exam-links">

**试题** / [答案](/math/regression-analysis-stat/sample-final-answers) / [试题+答案](/math/regression-analysis-stat/sample-final-with-answers) · [下载 PDF（77 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/regression-analysis-stat/pdf/sample-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/regression-analysis-stat/latex/sample-final/sample-final.tex)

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
</dd>
</dl>
</div>
