---
title: "2022 年春季学期概率论与数理统计期末试卷参考解答"
---

# 2022 年春季学期概率论与数理统计期末试卷参考解答

<div class="exam-links">

[试题](/math/probability-and-statistics/2022-spring-final) / **答案** / [试题+答案](/math/probability-and-statistics/2022-spring-final-with-answers) · [下载 PDF（86 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2022-spring-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2022-spring-final/2022-spring-final.tex)

</div>

## 一、填空题或单选题（共 30 分，每小题 3 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{k}{n}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">p_2 + p_3 - p_1</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\sqrt{\dfrac{\pi}{2}}</span>（或 <span class="tex-math">\dfrac{1}{2}\sqrt{2\pi}</span>）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">6</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{3}{16}</span></p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>A</p>
</dd>
</dl>
</div>

## 二、（16 分，每小题 4 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>由边缘概率密度函数 <span class="tex-math">f_X(x) = cx\mathrm{e}^{-x},\ x &gt; 0</span> 或 <span class="tex-math">f_Y(y) = \dfrac{c}{6}y^3\mathrm{e}^{-y},\ y &gt; 0</span>，即知 <span class="tex-math">c = 1</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>所求条件概率密度函数为<span class="exam-note">（注：没写变量取值范围，每处扣 1 分）</span> <span class="tex-math tex-display">\begin{align*}
f_{X|Y}(x|y) &amp;= \frac{f(x, y)}{f_Y(y)} = 6x(y - x)y^{-3}, \quad 0 \le x \le y; \\
f_{Y|X}(y|x) &amp;= \frac{f(x, y)}{f_X(x)} = (y - x)\mathrm{e}^{x-y}, \quad x \le y &lt; \infty.
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>可由 <span class="tex-math tex-display">\mathrm{E}[XY] = \int_{-\infty}^{\infty}\int_{-\infty}^{\infty} xyf(x, y)\,\mathrm{d}x\,\mathrm{d}y = \int_0^{\infty} y\mathrm{e}^{-y}\,\mathrm{d}y \int_0^y x^2(y - x)\,\mathrm{d}x</span> 及 <span class="tex-math">\Gamma</span> 函数的性质直接计算得出 <span class="tex-math">\mathrm{E}[XY] = 10</span>。但这里提供另一种方法，无需二重积分。首先，由第 <span class="tex-math">1</span> 小题中的边缘密度和 <span class="tex-math">\Gamma</span> 函数的性质直接可得 <span class="tex-math tex-display">\mathrm{E}X = 2, \quad \mathrm{Var}(X) = 2; \qquad \mathrm{E}Y = 4, \quad \mathrm{Var}(Y) = 4.</span> 另一方面，由 (2) 中结论可知 <span class="tex-math tex-display">\mathrm{E}[Y \mid X = x] = \int_x^{\infty} y(y - x)\mathrm{e}^{x-y}\,\mathrm{d}y = x + 2,</span> 亦即 <span class="tex-math">\mathrm{E}[Y \mid X] = X + 2</span>。由此可得， <span class="tex-math tex-display">\mathrm{E}[XY] = \mathrm{E}[\mathrm{E}(XY \mid X)] = \mathrm{E}[X\mathrm{E}(Y \mid X)] = \mathrm{E}[X^2] + 2\mathrm{E}X = 10.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>综上可知，<span class="tex-math">\mathrm{Corr}(X, Y) = (10 - 2 \times 4) / \sqrt{2 \times 4} = \dfrac{\sqrt{2}}{2}</span>。</p>
</dd>
</dl>
</div>

## 三、（18 分，每小题 6 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>所求答案为 <span class="tex-math">f(x, y) = \dfrac{1}{2}\mathrm{e}^{-y/2},\ 0 &lt; x &lt; 1,\ y &gt; 0</span>。<span class="exam-note">（注：没写变量取值范围扣 2 分。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="exam-note">（注：此小题方法有多种选择，如直接利用卷积公式，但必须注意变量的取值范围满足 <span class="tex-math">z - 1 \le y \le z,\ y &gt; 0</span>，故需对 <span class="tex-math">z</span> 进行分段讨论。）</span>所求答案为 <span class="tex-math tex-display">p(z) = \begin{cases}
1 - \mathrm{e}^{-z/2}, &amp; 0 &lt; z &lt; 1; \\
(\sqrt{\mathrm{e}} - 1)\mathrm{e}^{-z/2}, &amp; z \ge 1.
\end{cases}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>即求概率 <span class="tex-math">\mathrm{P}(Y \le X^2)</span>。设 <span class="tex-math">G</span> 为由曲线 <span class="tex-math">y = x^2,\ x = 1</span> 和 <span class="tex-math">y = 0</span> 所围成的区域，则 <span class="tex-math tex-display">\begin{align*}
\mathrm{P}(Y \le X^2) &amp;= \iint_G f(x, y)\,\mathrm{d}x\,\mathrm{d}y = \int_0^1 \,\mathrm{d}x \int_0^{x^2} \frac{1}{2}\mathrm{e}^{-y/2}\,\mathrm{d}y \\
&amp;= \int_0^1 \left(1 - \mathrm{e}^{-\frac{x^2}{2}}\right)\,\mathrm{d}x = 1 - \sqrt{2\pi}[\Phi(1) - \Phi(0)] \\
&amp;= 0.145.
\end{align*}</span> <span class="exam-errata">（勘误：按 <span class="tex-math">\Phi(1)=0.8413</span> 计算为 <span class="tex-math">0.1445</span>，精确值为 <span class="tex-math">0.1444</span>，保留 <span class="tex-math">3</span> 位小数应为 <span class="tex-math">0.144</span>）</span></p>
</dd>
</dl>
</div>

## 四、（24 分，每小题 8 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>首先，可计算得 <span class="tex-math tex-display">\mathrm{E}X = \frac{\alpha c}{\alpha - 1}, \qquad \mathrm{Var}(X) = \frac{\alpha c^2}{(\alpha - 1)^2(\alpha - 2)}.</span> 然后通过联立方程 <span class="tex-math">\mathrm{E}X = \overline{X},\ \mathrm{Var}(X) = S^2</span>，可得 <span class="tex-math">\alpha</span> 和 <span class="tex-math">c</span> 的矩估计分别为 <span class="tex-math tex-display">\hat{\alpha}_1 = 1 + \sqrt{1 + \overline{X}^2/S^2}, \qquad
\hat{c}_1 = \frac{\overline{X}\sqrt{1 + \overline{X}^2/S^2}}{1 + \sqrt{1 + \overline{X}^2/S^2}} \quad \text{或} \quad \frac{\overline{X}\sqrt{\overline{X}^2 + S^2}}{S + \sqrt{\overline{X}^2 + S^2}}.</span> 注：在本小题中，可将样本方差 <span class="tex-math">S^2</span> 替换成样本中心二阶矩 <span class="tex-math">m_2 = \dfrac{1}{n}\sum_{i=1}^n (X_i - \overline{X})^2</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>首先，可得似然函数为 <span class="tex-math tex-display">L(\alpha, c) = \prod_{i=1}^n \frac{\alpha c^{\alpha}}{x_i^{\alpha+1}}, \quad c \le x_1, x_2, \cdots, x_n,</span> 且由此可知参数 <span class="tex-math">c</span> 的极大似然估计为 <span class="tex-math">\hat{c}_2 = X_{(1)}</span>，即 <span class="tex-math">\min\{X_1, X_2, \cdots, X_n\}</span>。然后，可求得对数似然函数为 <span class="tex-math tex-display">l(\alpha, c) = n\ln\alpha + n\alpha\ln c - (\alpha + 1)\sum_{i=1}^n \ln x_i.</span> 最后，通过令 <span class="tex-math">\dfrac{\partial l(\alpha, c)}{\partial \alpha} = 0</span>，可得 <span class="tex-math">\alpha</span> 的极大似然估计为 <span class="tex-math">\hat{\alpha}_2 = n \Big/ \sum_{i=1}^n \ln(X_i / X_{(1)})</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>否。通过计算可知估计量 <span class="tex-math">\hat{c}_2 = X_{(1)}</span> 服从参数为 <span class="tex-math">n\alpha</span> 和 <span class="tex-math">c</span> 的 Pareto 分布。故由第 <span class="tex-math">1</span> 小问可知 <span class="tex-math">\mathrm{E}[\hat{c}_2] = \dfrac{n\alpha c}{n\alpha - 1}</span>，从而 <span class="tex-math">\hat{c}_2</span> 不是 <span class="tex-math">c</span> 的无偏估计，但可修正为 <span class="tex-math">\hat{c}_2^* = \dfrac{n\alpha - 1}{n\alpha}X_{(1)}</span>。<span class="exam-note">（注：此修正量 <span class="tex-math">\hat{c}_2^*</span> 仍依赖未知参数 <span class="tex-math">\alpha</span>）</span></p>
</dd>
</dl>
</div>

## 五、（12 分）

<div class="exam-body" v-pre>
<p>成对数据检验，且可认为成对数据之差来自正态总体 <span class="tex-math">N(\mu, \sigma^2)</span>。本题要求在显著性水平 <span class="tex-math">\alpha = 0.05</span> 下检验 <span class="tex-math">H_0 : \mu \le 0 \leftrightarrow H_1 : \mu &gt; 0</span>。对成对数据，样本容量 <span class="tex-math">n = 8</span>，<span class="tex-math">\bar{x} - \bar{y} = 1.25</span>，<span class="tex-math">s = 1.2817</span>，则由一样本 <span class="tex-math">t</span> 检验的检验统计量为 <span class="tex-math tex-display">t = \frac{\bar{x} - \bar{y}}{s / \sqrt{n}} = 2.758 &gt; t_7(0.05) = 1.895,</span> 故拒绝原假设，即认为“成人早晨的身高比晚上的身高要高”具有显著性。</p>
</div>
