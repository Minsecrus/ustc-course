---
title: "2023 年春季学期概率论与数理统计期末试卷及参考解答"
---

# 2023 年春季学期概率论与数理统计期末试卷及参考解答

<div class="exam-links">

[试题](/math/probability-and-statistics/2023-spring-final) / [答案](/math/probability-and-statistics/2023-spring-final-answers) / **试题+答案** · [下载 PDF（118 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2023-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2023-spring-final/2023-spring-final.tex)

</div>

## 一、填空题或单选题（30 分，每小题 3 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 是一随机试验的两个互斥结果，且 <span class="tex-math">\mathrm{P}(A)=p, \mathrm{P}(B)=q, 0 &lt; p+q \le 1</span>. 现独立重复这一试验时，则结果 <span class="tex-math">A</span> 比 <span class="tex-math">B</span> 先出现的概率为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{p}{p+q}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X</span> 的概率密度函数 <span class="tex-math">f(x)</span> 满足 <span class="tex-math">f(2+x)=f(2-x)</span> 及 <span class="tex-math">\int_0^2 f(x)\,\mathrm{d}x = 0.3</span>，则 <span class="tex-math">\mathrm{P}(X \le 0) = (\qquad)</span></p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">0.1</span></td>
<td style="text-align: left;">(B) <span class="tex-math">0.2</span></td>
<td style="text-align: left;">(C) <span class="tex-math">0.3</span></td>
<td style="text-align: left;">(D) <span class="tex-math">0.4</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> B.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 分别为离散型和连续型随机变量且相互独立. 则 <span class="tex-math">X+Y</span> 的类型为（）.</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) 连续型</td>
<td style="text-align: left;">(B) 离散型</td>
<td style="text-align: left;">(C) 非离散型也非连续型</td>
<td style="text-align: left;">(D) 以上皆有可能</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> A.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>掷一枚均匀的骰子，欲使 <span class="tex-math">1</span> 至 <span class="tex-math">6</span> 点均出现至少一次，则平均需要掷<span class="blank"></span>次.</p>
<p><strong>【解答】</strong> <span class="tex-math">14.7</span>.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>在单位圆盘上独立地随机取两点 <span class="tex-math">A</span> 和 <span class="tex-math">B</span>，则以 <span class="tex-math">A</span> 为圆心，线段 <span class="tex-math">AB</span> 为半径的圆完全落在该单位圆盘内的概率是（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">\dfrac{1}{2}</span></td>
<td style="text-align: left;">(B) <span class="tex-math">\dfrac{1}{3}</span></td>
<td style="text-align: left;">(C) <span class="tex-math">\dfrac{1}{4}</span></td>
<td style="text-align: left;">(D) <span class="tex-math">\dfrac{1}{6}</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> D.</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>设 <span class="tex-math">X_1, X_2, \cdots, X_n</span> 是来自指数总体 <span class="tex-math">\operatorname{Exp}(2)</span> 的一组简单随机样本，则当 <span class="tex-math">n \to \infty</span> 时，统计量 <span class="tex-math">Y_n = \sum_{i=1}^n X_i^2 / n</span> 依概率收敛到（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">\dfrac{1}{2}</span></td>
<td style="text-align: left;">(B) <span class="tex-math">\dfrac{1}{4}</span></td>
<td style="text-align: left;">(C) <span class="tex-math">2</span></td>
<td style="text-align: left;">(D) <span class="tex-math">4</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> A.</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>设 <span class="tex-math">X_1, X_2, X_3, X_4, X_5</span> 是来自正态总体 <span class="tex-math">N(0, \sigma^2)</span> 的一组简单随机样本，若统计量 <span class="tex-math">T = a(X_1 + X_2) / \sqrt{X_3^2 + X_4^2 + X_5^2}</span> 服从 <span class="tex-math">t</span> 分布，则常数 <span class="tex-math">a = (\qquad)</span></p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">\dfrac{1}{2}</span></td>
<td style="text-align: left;">(B) <span class="tex-math">\dfrac{\sqrt{2}}{2}</span></td>
<td style="text-align: left;">(C) <span class="tex-math">\dfrac{\sqrt{6}}{2}</span></td>
<td style="text-align: left;">(D) <span class="tex-math">\dfrac{\sqrt{6}}{6}</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> C.</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p>已知一批零件的长度 <span class="tex-math">X</span>（单位：<span class="tex-math">\mathrm{cm}</span>）服从正态分布，从中随机抽取 <span class="tex-math">25</span> 个零件，得到样本的平均长度为 <span class="tex-math">36\,\mathrm{cm}</span>，样本方差为 <span class="tex-math">4\,\mathrm{cm}^2</span>，则总体均值 <span class="tex-math">\mathrm{E}X</span> 的置信水平为 <span class="tex-math">0.95</span> 的置信区间为<span class="blank"></span>（精确到小数点后三位）.</p>
<p><strong>【解答】</strong> <span class="tex-math">(35.174, 36.826)</span>.</p>
</dd>
<dt><span>(9)</span></dt>
<dd>
<p>从电信公司用户每月话费账单中随机抽取 <span class="tex-math">25</span> 张，算得平均消费为 <span class="tex-math">32.8</span> 元，标准差为 <span class="tex-math">20.8</span> 元. 设用户每月话费服从均值为 <span class="tex-math">\mu</span> 的正态分布，对假设检验 <span class="tex-math">H_0:\mu \le 30 \leftrightarrow H_1:\mu &gt; 30</span>，则在显著性水平 <span class="tex-math">\alpha = 0.5</span><span class="exam-errata">（勘误：疑为 <span class="tex-math">\alpha = 0.05</span>，参见附录所给 <span class="tex-math">t_{24}(0.05)=1.711</span>）</span>下我们<span class="blank"></span>拒绝原假设（填“可以”或“不能”）.</p>
<p><strong>【解答】</strong> 不能.<span class="exam-errata">（勘误：若按原卷 <span class="tex-math">\alpha = 0.5</span>，临界值 <span class="tex-math">t_{24}(0.5)=0</span>，而检验统计量 <span class="tex-math">t = \frac{32.8-30}{20.8/5} \approx 0.673 &gt; 0</span>，应拒绝原假设；此处参考答案对应 <span class="tex-math">\alpha = 0.05</span>，此时 <span class="tex-math">t \approx 0.673 &lt; t_{24}(0.05) = 1.711</span>，不能拒绝原假设。）</span></p>
</dd>
<dt><span>(10)</span></dt>
<dd>
<p>设一总体分布函数为 <span class="tex-math">F(x;\theta)</span>，其中 <span class="tex-math">\theta</span> 为一未知参数，而 <span class="tex-math">\theta_0</span> 为一已知常数. 若一假设检验 <span class="tex-math">H_0:\theta = \theta_0 \leftrightarrow H_1:\theta \ne \theta_0</span> 在显著性水平 <span class="tex-math">\alpha</span> 下的拒绝域为 <span class="tex-math">|\overline{X} - \theta_0| &gt; 1</span>，这里 <span class="tex-math">\overline{X}</span> 为样本均值，则 <span class="tex-math">\theta</span> 的置信系数为 <span class="tex-math">1-\alpha</span> 的置信区间为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">[\overline{X}-1, \overline{X}+1]</span>.</p>
</dd>
</dl>
</div>

## 二、（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">X_1, X_2, \cdots, X_n</span> 为一列独立的随机变量，且同分布于参数为 <span class="tex-math">\lambda</span> 的指数分布 <span class="tex-math">\operatorname{Exp}(\lambda)</span>. 记 <span class="tex-math">Y = \min(X_1, X_2, \cdots, X_n)</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">Y</span> 的分布.</p>
<p><strong>【解答】</strong> <span class="exam-note">（注：本题每小题 5 分。）</span>对任一 <span class="tex-math">y &gt; 0</span>，由 <span class="tex-math">\mathrm{P}(Y &gt; y) = [\mathrm{P}(X_1 &gt; y)]^n = \mathrm{e}^{-n\lambda y}</span>，可知 <span class="tex-math">Y \sim \operatorname{Exp}(n\lambda)</span>，即 <span class="tex-math">Y</span> 服从参数为 <span class="tex-math">n\lambda</span> 的指数分布.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求概率 <span class="tex-math">\mathrm{P}(X_1 = Y)</span>.</p>
<p><strong>【解答】</strong> 由对称性可知 <span class="tex-math">\mathrm{P}(X_1 = Y) = \cdots = \mathrm{P}(X_n = Y)</span>，且各项之和为 <span class="tex-math">1</span>. 从而所求概率为 <span class="tex-math tex-display">\mathrm{P}(X_1 = Y) = \frac{1}{n}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求随机向量 <span class="tex-math">(X_1, Y)</span> 的联合分布函数 <span class="tex-math">F(x, y)</span>.</p>
<p><strong>【解答】</strong> 当 <span class="tex-math">0 &lt; y &lt; x</span> 时，由独立性可知 <span class="tex-math tex-display">\begin{align*}
\mathrm{P}(X_1 \le x, Y &gt; y)
&amp;= \mathrm{P}(y &lt; X_1 \le x, X_2 &gt; y, \cdots, X_n &gt; y) \\
&amp;= (\mathrm{e}^{-\lambda y} - \mathrm{e}^{-\lambda x})\mathrm{e}^{-(n-1)\lambda y} \\
&amp;= \mathrm{e}^{-n\lambda y} - \mathrm{e}^{-\lambda[x + (n-1)\lambda y]}.
\end{align*}</span> 从而， <span class="tex-math tex-display">\begin{align*}
\mathrm{P}(X_1 \le x, Y \le y)
&amp;= \mathrm{P}(X_1 \le x) - \mathrm{P}(X_1 \le x, Y &gt; y) \\
&amp;= 1 - \mathrm{e}^{-\lambda x} - \mathrm{e}^{-n\lambda y} + \mathrm{e}^{-\lambda[x + (n-1)\lambda y]}.
\end{align*}</span> 而当 <span class="tex-math">0 &lt; x \le y</span> 时，<span class="tex-math">\mathrm{P}(X_1 \le x, Y \le y) = \mathrm{P}(X_1 \le x) = 1 - \mathrm{e}^{-\lambda x}</span>. 综上可知，随机向量 <span class="tex-math">(X_1, Y)</span> 的联合分布函数为 <span class="tex-math tex-display">F(x, y) = \begin{cases}
1 - \mathrm{e}^{-\lambda x} - \mathrm{e}^{-n\lambda y} + \mathrm{e}^{-\lambda[x + (n-1)\lambda y]}, &amp; 0 &lt; y &lt; x; \\
1 - \mathrm{e}^{-\lambda x}, &amp; 0 &lt; x \le y; \\
0, &amp; \text{其它}.
\end{cases}</span> <span class="exam-errata">（勘误：以上三处指数中的 <span class="tex-math">[x + (n-1)\lambda y]</span> 均多写了一个 <span class="tex-math">\lambda</span>，应为 <span class="tex-math">[x + (n-1)y]</span>。）</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>对任一实数 <span class="tex-math">y &gt; 0</span>，求条件期望 <span class="tex-math">\mathrm{E}[X_1 \mid Y = y]</span>.</p>
<p><strong>【解答】</strong> 由 (2) 及指数分布的无记忆性可知 <span class="tex-math tex-display">\mathrm{E}[X_1 \mid Y = y] = y \cdot \frac{1}{n} + \left(y + \frac{1}{\lambda}\right)\frac{n-1}{n} = y + \frac{n-1}{n\lambda}.</span></p>
</dd>
</dl>
</div>

## 三、（14 分）

<div class="exam-body" v-pre>
<p>设随机变量 <span class="tex-math">X, Y, Z</span> 为相互独立的标准正态随机变量，且记 <span class="tex-math tex-display">U = \frac{X - Y}{\sqrt{2}}, \quad V = \frac{X + Y - 2Z}{\sqrt{6}}, \quad W = \frac{X + Y + Z}{\sqrt{3}}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>试求随机向量 <span class="tex-math">(U, V, W)</span> 的联合概率密度函数 <span class="tex-math">f(u, v, w)</span>.</p>
<p><strong>【解答】</strong> <span class="exam-note">（注：本题每小题 7 分。）</span>由计算可知 Jacobi 行列式绝对值为 <span class="tex-math">1</span>，且 <span class="tex-math">u^2 + v^2 + w^2 = x^2 + y^2 + z^2</span>，故由密度变换公式可知随机向量 <span class="tex-math">(U, V, W)</span> 的概率密度函数为 <span class="tex-math tex-display">f(u, v, w) = \frac{1}{(2\pi)^{3/2}} \exp\left\{-\frac{u^2 + v^2 + w^2}{2}\right\}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>随机变量 <span class="tex-math">U, V, W</span> 是否相互独立？需说明理由.</p>
<p><strong>【解答】</strong> 由上式中的概率密度函数 <span class="tex-math">f(u, v, w)</span> 可分离变量即知随机变量 <span class="tex-math">U, V, W</span> 相互独立.</p>
</dd>
</dl>
</div>

## 四、（21 分）

<div class="exam-body" v-pre>
<p>设某种电子器件的寿命（单位：小时）<span class="tex-math">T</span> 服从双参数指数分布，即其概率密度函数为 <span class="tex-math tex-display">f(t) = \frac{1}{\theta} \exp\left\{-\frac{t - c}{\theta}\right\} I_{(c,\infty)}(t),</span> 其中参数 <span class="tex-math">\theta, c &gt; 0</span>. 现自一批这种器件中随机地取 <span class="tex-math">n</span> 件进行寿命试验，记录它们的失效时间依次为 <span class="tex-math">t_1 &lt; t_2 &lt; \cdots &lt; t_n</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\theta</span> 和 <span class="tex-math">c</span> 的矩估计值.</p>
<p><strong>【解答】</strong> <span class="exam-note">（注：本题每小题 7 分。）</span>首先，可计算得 <span class="tex-math tex-display">\mathrm{E}T = \theta + c, \quad \mathrm{Var}(T) = \theta^2.</span> 然后通过联立方程 <span class="tex-math tex-display">\mathrm{E}T = \bar{t} = \frac{1}{n}\sum_{i=1}^n t_i, \quad \mathrm{Var}(T) = s^2 = \frac{1}{n-1}\sum_{i=1}^n (t_i - \bar{t})^2,</span> 可得 <span class="tex-math">\alpha</span><span class="exam-errata">（勘误：应为 <span class="tex-math">\theta</span>）</span>和 <span class="tex-math">c</span> 的矩估计值分别为 <span class="tex-math">\hat{\theta}_1 = s,\quad \hat{c}_1 = \bar{t} - s</span>.</p>
<p><span class="exam-note">（注：在本小题中，可将样本方差 <span class="tex-math">s^2</span> 替换成样本中心二阶矩 <span class="tex-math">m_2 = \frac{1}{n}\sum_{i=1}^n (t_i - \bar{t})^2</span>.）</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\theta</span> 和 <span class="tex-math">c</span> 的极大似然估计值.</p>
<p><strong>【解答】</strong> 可得似然函数为 <span class="tex-math tex-display">L(\theta, c) = \frac{1}{\theta^n}\exp\left\{-\frac{1}{\theta}\sum_{i=1}^n (t_i - c)\right\}, \quad c \le t_1 &lt; t_2 &lt; \cdots &lt; t_n.</span> 由于该函数关于 <span class="tex-math">c</span> 单调递增，可知参数 <span class="tex-math">c</span> 的极大似然估计值为 <span class="tex-math">\hat{c}_2 = t_1</span>. 然后，可求得对数似然函数为 <span class="tex-math tex-display">l(\alpha, c) = -n\ln\theta - \frac{1}{\theta}\sum_{i=1}^n (t_i - c).</span> <span class="exam-errata">（勘误：左端 <span class="tex-math">l(\alpha, c)</span> 应为 <span class="tex-math">l(\theta, c)</span>；将 <span class="tex-math">c = \hat{c}_2 = t_1</span> 代入后对 <span class="tex-math">\theta</span> 求导。）</span></p>
<p>故通过令 <span class="tex-math">\dfrac{\partial l(\theta, c)}{\partial \theta} = 0</span>，可得 <span class="tex-math">\theta</span> 的极大似然估计值为 <span class="tex-math">\hat{\theta}_2 = \bar{t} - t_1</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若已知参数 <span class="tex-math">\theta = \frac{1}{2}</span>，则 <span class="tex-math">c</span> 的极大似然估计是否无偏？若是，证明之；若否，修正之.</p>
<p><strong>【解答】</strong> 否. 若 <span class="tex-math">\theta = 1/2</span>，则可求得估计量 <span class="tex-math">\hat{c}_2 = T_1</span> 的概率密度函数为 <span class="tex-math tex-display">g(t) = 2n\mathrm{e}^{-2n(t-c)}I_{(c,\infty)}(t).</span> 由此可求得 <span class="tex-math">\mathrm{E}[\hat{c}_2] = c + \frac{1}{2n}</span>，从而 <span class="tex-math">\hat{c}_2</span> 不是 <span class="tex-math">c</span> 的无偏估计，但可修正为 <span class="tex-math">\hat{c}_2^* = t_1 - \frac{1}{2n}</span>.</p>
</dd>
</dl>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>某篮球爱好者每天进行 <span class="tex-math">5</span> 组投篮练习，每组练习均包含 <span class="tex-math">4</span> 次投篮，完成后他记录下每组投中的次数. 经过 <span class="tex-math">80</span> 天后，得到如下数据：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">投中数</th>
<th style="text-align: center;">0</th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">2</th>
<th style="text-align: center;">3</th>
<th style="text-align: center;">4</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">频数</td>
<td style="text-align: center;">25</td>
<td style="text-align: center;">118</td>
<td style="text-align: center;">139</td>
<td style="text-align: center;">93</td>
<td style="text-align: center;">25</td>
</tr>
</tbody>
</table>
</div>
<p>结合你所学的统计知识，我们能否认为该篮球爱好者每组投中的次数服从二项分布（显著性水平 <span class="tex-math">\alpha = 0.05</span>）？</p>
<p><strong>【解答】</strong> 拟合优度检验. 原假设为每组投中的次数服从二项分布 <span class="tex-math">B(4, p)</span>，其中 <span class="tex-math">0 &lt; p &lt; 1</span> 为某个常数. 我们先估计参数 <span class="tex-math">p</span>，利用极大似然估计或者矩估计，均有 <span class="tex-math tex-display">\hat{p} = \frac{1}{80 \times 5 \times 4}(25 + 118 \times 1 + 139 \times 2 + 93 \times 3 + 25 \times 4) = \frac{775}{1600} = 0.4844.</span> <span class="exam-errata">（勘误：括号中第一项“<span class="tex-math">25</span>”应为“<span class="tex-math">25 \times 0</span>”，后续分子 <span class="tex-math">775</span> 及 <span class="tex-math">\hat{p}=0.4844</span> 均正确。）</span></p>
<p>由此可计算得出投中次数 <span class="tex-math">0, 1, 2, 3, 4</span> 的理论频数分别为 <span class="tex-math">28.3, 106.2, 149.7, 93.8, 22.0</span>. 从而，由检验统计量 <span class="tex-math tex-display">\chi^2 = \frac{(25 - 28.3)^2}{28.3} + \cdots + \frac{(25 - 22.0)^2}{22.0} = 2.877 &lt; \chi_3^2(0.05) = 7.815,</span> 故我们应接受每组投中次数服从二项分布的说法.</p>
<p><span class="exam-note">（注：步骤分：估计 <span class="tex-math">p</span>，5 分；计算出检验统计量的值，5 分；临界值，3 分；统计决策，2 分。）</span></p>
<p><strong>附录</strong>上分位数：<span class="tex-math">t_{24}(0.025) = 2.064,\; t_{24}(0.05) = 1.711</span></p>
<p><span class="tex-math">\chi_3^2(0.05) = 7.815,\; \chi_3^2(0.95) = 0.352,\; \chi_4^2(0.05) = 9.488,\; \chi_4^2(0.95) = 0.711</span></p>
</div>
