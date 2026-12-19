---
title: "2022 年春季学期概率论与数理统计期末试卷及参考解答"
---

# 2022 年春季学期概率论与数理统计期末试卷及参考解答

<div class="exam-links">

[试题](/math/probability-and-statistics/2022-spring-final) / [答案](/math/probability-and-statistics/2022-spring-final-answers) / **试题+答案** · [下载 PDF（110 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2022-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2022-spring-final/2022-spring-final.tex)

</div>

## 一、填空题或单选题（共 30 分，每小题 3 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>抛掷一枚均匀的硬币 <span class="tex-math">n</span> 次，已知出现正面的次数为 <span class="tex-math">k</span>，则第 <span class="tex-math">1</span> 次抛掷结果为正面的概率是<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{k}{n}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知随机变量 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 满足 <span class="tex-math tex-display">\mathrm{P}(X = 1) = p_1, \quad \mathrm{P}(\max\{X, Y\} = 1) = p_2, \quad \mathrm{P}(\min\{X, Y\} = 1) = p_3,</span> 则 <span class="tex-math">\mathrm{P}(Y = 1) = \underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">p_2 + p_3 - p_1</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设随机向量 <span class="tex-math">(X, Y)</span> 服从二维正态分布 <span class="tex-math">N(0, 0; 1, 1; 0)</span>，则 <span class="tex-math">\mathrm{E}\bigl[\sqrt{X^2 + Y^2}\bigr] = \underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\sqrt{\dfrac{\pi}{2}}</span>（或 <span class="tex-math">\dfrac{1}{2}\sqrt{2\pi}</span>）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 为随机变量，<span class="tex-math">Y \sim N(2, 2)</span>，且满足 <span class="tex-math">\mathrm{E}[X \mid Y] = Y^2</span>，则 <span class="tex-math">\mathrm{E}X = \underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">6</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>在任一三角形 <span class="tex-math">\triangle ABC</span> 内部随机取一点记为 <span class="tex-math">P</span>，然后在边 <span class="tex-math">BC</span> 上随机取一点记为 <span class="tex-math">Q</span>，则直线 <span class="tex-math">PQ</span> 与边 <span class="tex-math">AB</span> 相交的概率为（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">\dfrac{1}{2}</span></td>
<td style="text-align: left;">(B) <span class="tex-math">\dfrac{AB}{AB+AC}</span></td>
<td style="text-align: left;">(C) <span class="tex-math">\dfrac{AB + \frac{1}{2}BC}{AB+AC+BC}</span></td>
<td style="text-align: left;">(D) <span class="tex-math">\dfrac{AB^2}{AB^2+AC^2}</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 为两个独立的标准正态随机变量，则 <span class="tex-math">(X + Y)^2 / (X - Y)^2</span> 的分布为（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">\chi_1^2</span> 分布</td>
<td style="text-align: left;">(B) <span class="tex-math">F_{1,1}</span> 分布</td>
<td style="text-align: left;">(C) <span class="tex-math">F_{2,2}</span> 分布</td>
<td style="text-align: left;">(D) 以上均不对</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设 <span class="tex-math">X_1, X_2, \cdots, X_n</span> 是来自正态总体 <span class="tex-math">N(0, \sigma^2)</span> 的一组简单随机样本，其中 <span class="tex-math">\sigma^2</span> 已知，且以 <span class="tex-math">S^2</span> 表示样本方差，则（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">\displaystyle\sum_{i=1}^n X_i^2 \sim \chi_n^2</span></td>
<td style="text-align: left;">(B) <span class="tex-math">\displaystyle\left(\frac{X_i}{\sigma}\right)^2 + \frac{(n-1)S^2}{\sigma^2} \sim \chi_n^2</span></td>
</tr>
<tr>
<td style="text-align: left;">(C) <span class="tex-math">\displaystyle\frac{1}{n}\sum_{i=1}^n \left(\frac{X_i}{\sigma}\right)^2 + \frac{(n-1)S^2}{\sigma^2} \sim \chi_n^2</span></td>
<td style="text-align: left;">(D) <span class="tex-math">\displaystyle\frac{1}{n}\left(\sum_{i=1}^n \frac{X_i}{\sigma}\right)^2 + \frac{(n-1)S^2}{\sigma^2} \sim \chi_n^2</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设总体 <span class="tex-math">X</span> 的期望为 <span class="tex-math">\mu</span>，而 <span class="tex-math">\hat{\mu}_1</span> 和 <span class="tex-math">\hat{\mu}_2</span> 分别为 <span class="tex-math">\mu</span> 的两个无偏估计量，它们的方差分别为 <span class="tex-math">1</span> 和 <span class="tex-math">2</span>，相关系数为 <span class="tex-math">\dfrac{\sqrt{2}}{4}</span>。若使 <span class="tex-math">\alpha\hat{\mu}_1 + \beta\hat{\mu}_2</span> 也为 <span class="tex-math">\mu</span> 的一个无偏估计且方差尽可能小，则两常数之积 <span class="tex-math">\alpha\beta = \underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{3}{16}</span></p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>设 <span class="tex-math">X_1, X_2, \cdots, X_n</span> 是来自正态总体 <span class="tex-math">N(\mu, \sigma^2)</span> 的一组简单随机样本，其中方差 <span class="tex-math">\sigma^2</span> 未知。在置信水平 <span class="tex-math">\alpha</span> 下，设 <span class="tex-math">\mu</span> 的置信区间为 <span class="tex-math">[\hat{\mu}_1, \hat{\mu}_2]</span>，单侧置信下限和上限分别为 <span class="tex-math">\hat{\mu}_1^*</span> 和 <span class="tex-math">\hat{\mu}_2^*</span>，则下列关系中错误的是（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">\hat{\mu}_1 &lt; \hat{\mu}_1^*</span></td>
<td style="text-align: left;">(B) <span class="tex-math">\hat{\mu}_2 &gt; \hat{\mu}_2^*</span></td>
<td style="text-align: left;">(C) <span class="tex-math">\hat{\mu}_2 - \hat{\mu}_1 = \hat{\mu}_2^* - \hat{\mu}_1^*</span></td>
<td style="text-align: left;">(D) <span class="tex-math">\hat{\mu}_2 - \hat{\mu}_2^* = \hat{\mu}_1^* - \hat{\mu}_1</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>现对正态总体 <span class="tex-math">N(\mu, \sigma^2)</span> 中的参数 <span class="tex-math">\mu</span> 进行假设检验，若在显著性水平 <span class="tex-math">\alpha = 0.05</span> 下接受了原假设 <span class="tex-math">H_0 : \mu = \mu_0</span>，则在显著性水平 <span class="tex-math">\alpha = 0.01</span> 下，下列说法正确的是（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) 依然接受 <span class="tex-math">H_0</span></td>
<td style="text-align: left;">(B) 拒绝 <span class="tex-math">H_0</span></td>
</tr>
<tr>
<td style="text-align: left;">(C) 可能接受或拒绝 <span class="tex-math">H_0</span></td>
<td style="text-align: left;">(D) 犯第一类错误概率变大</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> A</p>
</dd>
</dl>
</div>

## 二、（16 分，每小题 4 分）

<div class="exam-body" v-pre>
<p>设随机向量 <span class="tex-math">(X, Y)</span> 的联合概率密度函数为 <span class="tex-math tex-display">f(x, y) = cx(y - x)\mathrm{e}^{-y}, \quad 0 \le x \le y &lt; \infty.</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求常数 <span class="tex-math">c</span>。</p>
<p><strong>【解答】</strong> 由边缘概率密度函数 <span class="tex-math">f_X(x) = cx\mathrm{e}^{-x},\ x &gt; 0</span> 或 <span class="tex-math">f_Y(y) = \dfrac{c}{6}y^3\mathrm{e}^{-y},\ y &gt; 0</span>，即知 <span class="tex-math">c = 1</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>分别求条件概率密度函数 <span class="tex-math">f_{X|Y}(x|y)</span> 和 <span class="tex-math">f_{Y|X}(y|x)</span>。</p>
<p><strong>【解答】</strong> 所求条件概率密度函数为<span class="exam-note">（注：没写变量取值范围，每处扣 1 分）</span> <span class="tex-math tex-display">\begin{align*}
f_{X|Y}(x|y) &amp;= \frac{f(x, y)}{f_Y(y)} = 6x(y - x)y^{-3}, \quad 0 \le x \le y; \\
f_{Y|X}(y|x) &amp;= \frac{f(x, y)}{f_X(x)} = (y - x)\mathrm{e}^{x-y}, \quad x \le y &lt; \infty.
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求期望 <span class="tex-math">\mathrm{E}[XY]</span>。</p>
<p><strong>【解答】</strong> 可由 <span class="tex-math tex-display">\mathrm{E}[XY] = \int_{-\infty}^{\infty}\int_{-\infty}^{\infty} xyf(x, y)\,\mathrm{d}x\,\mathrm{d}y = \int_0^{\infty} y\mathrm{e}^{-y}\,\mathrm{d}y \int_0^y x^2(y - x)\,\mathrm{d}x</span> 及 <span class="tex-math">\Gamma</span> 函数的性质直接计算得出 <span class="tex-math">\mathrm{E}[XY] = 10</span>。但这里提供另一种方法，无需二重积分。首先，由第 <span class="tex-math">1</span> 小题中的边缘密度和 <span class="tex-math">\Gamma</span> 函数的性质直接可得 <span class="tex-math tex-display">\mathrm{E}X = 2, \quad \mathrm{Var}(X) = 2; \qquad \mathrm{E}Y = 4, \quad \mathrm{Var}(Y) = 4.</span> 另一方面，由 (2) 中结论可知 <span class="tex-math tex-display">\mathrm{E}[Y \mid X = x] = \int_x^{\infty} y(y - x)\mathrm{e}^{x-y}\,\mathrm{d}y = x + 2,</span> 亦即 <span class="tex-math">\mathrm{E}[Y \mid X] = X + 2</span>。由此可得， <span class="tex-math tex-display">\mathrm{E}[XY] = \mathrm{E}[\mathrm{E}(XY \mid X)] = \mathrm{E}[X\mathrm{E}(Y \mid X)] = \mathrm{E}[X^2] + 2\mathrm{E}X = 10.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 的相关系数 <span class="tex-math">\mathrm{Corr}(X, Y)</span>。</p>
<p><strong>【解答】</strong> 综上可知，<span class="tex-math">\mathrm{Corr}(X, Y) = (10 - 2 \times 4) / \sqrt{2 \times 4} = \dfrac{\sqrt{2}}{2}</span>。</p>
</dd>
</dl>
</div>

## 三、（18 分，每小题 6 分）

<div class="exam-body" v-pre>
<p>设随机变量 <span class="tex-math">X</span> 服从区间 <span class="tex-math">(0, 1)</span> 上的均匀分布，<span class="tex-math">Y</span> 服从均值为 <span class="tex-math">2</span> 的指数分布，且它们相互独立。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写出随机向量 <span class="tex-math">(X, Y)</span> 的联合概率密度函数 <span class="tex-math">f(x, y)</span>。</p>
<p><strong>【解答】</strong> 所求答案为 <span class="tex-math">f(x, y) = \dfrac{1}{2}\mathrm{e}^{-y/2},\ 0 &lt; x &lt; 1,\ y &gt; 0</span>。<span class="exam-note">（注：没写变量取值范围扣 2 分。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求随机变量 <span class="tex-math">Z = X + Y</span> 的概率密度函数 <span class="tex-math">p(z)</span>。</p>
<p><strong>【解答】</strong> <span class="exam-note">（注：此小题方法有多种选择，如直接利用卷积公式，但必须注意变量的取值范围满足 <span class="tex-math">z - 1 \le y \le z,\ y &gt; 0</span>，故需对 <span class="tex-math">z</span> 进行分段讨论。）</span>所求答案为 <span class="tex-math tex-display">p(z) = \begin{cases}
1 - \mathrm{e}^{-z/2}, &amp; 0 &lt; z &lt; 1; \\
(\sqrt{\mathrm{e}} - 1)\mathrm{e}^{-z/2}, &amp; z \ge 1.
\end{cases}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求关于 <span class="tex-math">t</span> 的一元二次方程 <span class="tex-math">t^2 + 2Xt + Y = 0</span> 有实根的概率（精确到小数点后 <span class="tex-math">3</span> 位）。</p>
<p><strong>【解答】</strong> 即求概率 <span class="tex-math">\mathrm{P}(Y \le X^2)</span>。设 <span class="tex-math">G</span> 为由曲线 <span class="tex-math">y = x^2,\ x = 1</span> 和 <span class="tex-math">y = 0</span> 所围成的区域，则 <span class="tex-math tex-display">\begin{align*}
\mathrm{P}(Y \le X^2) &amp;= \iint_G f(x, y)\,\mathrm{d}x\,\mathrm{d}y = \int_0^1 \,\mathrm{d}x \int_0^{x^2} \frac{1}{2}\mathrm{e}^{-y/2}\,\mathrm{d}y \\
&amp;= \int_0^1 \left(1 - \mathrm{e}^{-\frac{x^2}{2}}\right)\,\mathrm{d}x = 1 - \sqrt{2\pi}[\Phi(1) - \Phi(0)] \\
&amp;= 0.145.
\end{align*}</span> <span class="exam-errata">（勘误：按 <span class="tex-math">\Phi(1)=0.8413</span> 计算为 <span class="tex-math">0.1445</span>，精确值为 <span class="tex-math">0.1444</span>，保留 <span class="tex-math">3</span> 位小数应为 <span class="tex-math">0.144</span>）</span></p>
</dd>
</dl>
</div>

## 四、（24 分，每小题 8 分）

<div class="exam-body" v-pre>
<p>已知总体 <span class="tex-math">X</span> 服从 Pareto 分布，即其概率密度函数为 <span class="tex-math tex-display">f(x) = \frac{\alpha c^{\alpha}}{x^{\alpha+1}}, \quad x \ge c,</span> 其中 <span class="tex-math">\alpha &gt; 2,\ c &gt; 0</span> 为未知参数。设 <span class="tex-math">X_1, X_2, \cdots, X_n</span> 是来自该总体的一组简单随机样本，且分别以 <span class="tex-math">\overline{X}</span> 和 <span class="tex-math">S^2</span> 表示样本均值和样本方差。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>分别求 <span class="tex-math">\alpha</span> 和 <span class="tex-math">c</span> 的矩估计 <span class="tex-math">\hat{\alpha}_1</span> 和 <span class="tex-math">\hat{c}_1</span>。</p>
<p><strong>【解答】</strong> 首先，可计算得 <span class="tex-math tex-display">\mathrm{E}X = \frac{\alpha c}{\alpha - 1}, \qquad \mathrm{Var}(X) = \frac{\alpha c^2}{(\alpha - 1)^2(\alpha - 2)}.</span> 然后通过联立方程 <span class="tex-math">\mathrm{E}X = \overline{X},\ \mathrm{Var}(X) = S^2</span>，可得 <span class="tex-math">\alpha</span> 和 <span class="tex-math">c</span> 的矩估计分别为 <span class="tex-math tex-display">\hat{\alpha}_1 = 1 + \sqrt{1 + \overline{X}^2/S^2}, \qquad
\hat{c}_1 = \frac{\overline{X}\sqrt{1 + \overline{X}^2/S^2}}{1 + \sqrt{1 + \overline{X}^2/S^2}} \quad \text{或} \quad \frac{\overline{X}\sqrt{\overline{X}^2 + S^2}}{S + \sqrt{\overline{X}^2 + S^2}}.</span> 注：在本小题中，可将样本方差 <span class="tex-math">S^2</span> 替换成样本中心二阶矩 <span class="tex-math">m_2 = \dfrac{1}{n}\sum_{i=1}^n (X_i - \overline{X})^2</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>分别求 <span class="tex-math">\alpha</span> 和 <span class="tex-math">c</span> 的极大似然估计 <span class="tex-math">\hat{\alpha}_2</span> 和 <span class="tex-math">\hat{c}_2</span>。</p>
<p><strong>【解答】</strong> 首先，可得似然函数为 <span class="tex-math tex-display">L(\alpha, c) = \prod_{i=1}^n \frac{\alpha c^{\alpha}}{x_i^{\alpha+1}}, \quad c \le x_1, x_2, \cdots, x_n,</span> 且由此可知参数 <span class="tex-math">c</span> 的极大似然估计为 <span class="tex-math">\hat{c}_2 = X_{(1)}</span>，即 <span class="tex-math">\min\{X_1, X_2, \cdots, X_n\}</span>。然后，可求得对数似然函数为 <span class="tex-math tex-display">l(\alpha, c) = n\ln\alpha + n\alpha\ln c - (\alpha + 1)\sum_{i=1}^n \ln x_i.</span> 最后，通过令 <span class="tex-math">\dfrac{\partial l(\alpha, c)}{\partial \alpha} = 0</span>，可得 <span class="tex-math">\alpha</span> 的极大似然估计为 <span class="tex-math">\hat{\alpha}_2 = n \Big/ \sum_{i=1}^n \ln(X_i / X_{(1)})</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>估计量 <span class="tex-math">\hat{c}_2</span> 是否为 <span class="tex-math">c</span> 的一个无偏估计？若是，证明之；若否，修正之。</p>
<p><strong>【解答】</strong> 否。通过计算可知估计量 <span class="tex-math">\hat{c}_2 = X_{(1)}</span> 服从参数为 <span class="tex-math">n\alpha</span> 和 <span class="tex-math">c</span> 的 Pareto 分布。故由第 <span class="tex-math">1</span> 小问可知 <span class="tex-math">\mathrm{E}[\hat{c}_2] = \dfrac{n\alpha c}{n\alpha - 1}</span>，从而 <span class="tex-math">\hat{c}_2</span> 不是 <span class="tex-math">c</span> 的无偏估计，但可修正为 <span class="tex-math">\hat{c}_2^* = \dfrac{n\alpha - 1}{n\alpha}X_{(1)}</span>。<span class="exam-note">（注：此修正量 <span class="tex-math">\hat{c}_2^*</span> 仍依赖未知参数 <span class="tex-math">\alpha</span>）</span></p>
</dd>
</dl>
</div>

## 五、（12 分）

<div class="exam-body" v-pre>
<p>随机选取 <span class="tex-math">8</span> 个成人，分别测量了他们在早晨起床时和晚上就寝时的身高（单位：厘米），得到如下数据：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">序号</th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">2</th>
<th style="text-align: center;">3</th>
<th style="text-align: center;">4</th>
<th style="text-align: center;">5</th>
<th style="text-align: center;">6</th>
<th style="text-align: center;">7</th>
<th style="text-align: center;">8</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">早晨（<span class="tex-math">x_i</span>）</td>
<td style="text-align: center;">172</td>
<td style="text-align: center;">168</td>
<td style="text-align: center;">180</td>
<td style="text-align: center;">181</td>
<td style="text-align: center;">160</td>
<td style="text-align: center;">163</td>
<td style="text-align: center;">165</td>
<td style="text-align: center;">177</td>
</tr>
<tr>
<td style="text-align: center;">晚上（<span class="tex-math">y_i</span>）</td>
<td style="text-align: center;">172</td>
<td style="text-align: center;">167</td>
<td style="text-align: center;">177</td>
<td style="text-align: center;">179</td>
<td style="text-align: center;">159</td>
<td style="text-align: center;">161</td>
<td style="text-align: center;">166</td>
<td style="text-align: center;">175</td>
</tr>
</tbody>
</table>
</div>
<p>设成人身高服从正态分布，能否认为成人早晨的身高显著高于晚上的身高（显著性水平 <span class="tex-math">\alpha = 0.05</span>）？</p>
<p><strong>【解答】</strong> 成对数据检验，且可认为成对数据之差来自正态总体 <span class="tex-math">N(\mu, \sigma^2)</span>。本题要求在显著性水平 <span class="tex-math">\alpha = 0.05</span> 下检验 <span class="tex-math">H_0 : \mu \le 0 \leftrightarrow H_1 : \mu &gt; 0</span>。对成对数据，样本容量 <span class="tex-math">n = 8</span>，<span class="tex-math">\bar{x} - \bar{y} = 1.25</span>，<span class="tex-math">s = 1.2817</span>，则由一样本 <span class="tex-math">t</span> 检验的检验统计量为 <span class="tex-math tex-display">t = \frac{\bar{x} - \bar{y}}{s / \sqrt{n}} = 2.758 &gt; t_7(0.05) = 1.895,</span> 故拒绝原假设，即认为“成人早晨的身高比晚上的身高要高”具有显著性。</p>
<p><strong>附录</strong>标准正态分布函数：<span class="tex-math">\Phi(1) = 0.8413,\ \Phi(1.645) = 0.95,\ \Phi(1.96) = 0.975</span></p>
<p>上分位数：<span class="tex-math">t_7(0.025) = 2.365,\ t_7(0.05) = 1.895,\ t_{14}(0.025) = 2.145,\ t_{14}(0.05) = 1.761</span></p>
</div>
