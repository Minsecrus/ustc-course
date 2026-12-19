---
title: "2024 年春季学期概率论与数理统计期末试卷及参考解答"
---

# 2024 年春季学期概率论与数理统计期末试卷及参考解答

<div class="exam-links">

[试题](/math/probability-and-statistics/2024-spring-final) / [答案](/math/probability-and-statistics/2024-spring-final-answers) / **试题+答案** · [下载 PDF（122 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2024-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2024-spring-final/2024-spring-final.tex)

</div>

## 一、（30 分，每小题 3 分）填空题或单选题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设事件 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 相互独立且 <span class="tex-math">\mathrm{P}(A) = \mathrm{P}(B)</span>，若 <span class="tex-math">\mathrm{P}(A \cup B) = 0.64</span>，则 <span class="tex-math">\mathrm{P}(A) = \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{2}{5}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>已知现在的电子邮件里有一半是垃圾邮件，而某软件能以 <span class="tex-math">99\%</span> 的概率正确识别垃圾邮件，但也会以 <span class="tex-math">5\%</span> 的概率误将常规邮件识别为垃圾邮件。若一封电子邮件被该软件识别为垃圾邮件，则它其实是常规邮件的概率是 <span class="blank"></span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{5}{104}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">x, y</span> 为任意给定的实数，对独立的随机变量 <span class="tex-math">X, Y</span>，下列中不一定正确的是（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) 若 <span class="tex-math">\mathrm{P}(Y = y) &gt; 0</span>，则 <span class="tex-math">\mathrm{P}(X \le x \mid Y = y) = \mathrm{P}(X \le x)</span></td>
<td style="text-align: left;">(B) <span class="tex-math">X^2</span> 与 <span class="tex-math">Y^2</span> 相互独立</td>
</tr>
<tr>
<td style="text-align: left;">(C) 随机事件 <span class="tex-math">\{X = x\}</span> 与 <span class="tex-math">\{Y = y\}</span> 相互独立</td>
<td style="text-align: left;">(D) <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 不相关</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>将 <span class="tex-math">n</span> 根短绳的 <span class="tex-math">2n</span> 个端头随机两两连接，以 <span class="tex-math">a_n</span> 表示最终所连成圈的个数的期望（注意圈也可由多根绳子构成），则 <span class="tex-math">\lim_{n\to\infty}(a_n/\ln n) =</span>（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">0</span></td>
<td style="text-align: left;">(B) <span class="tex-math">\dfrac{1}{2}</span></td>
<td style="text-align: left;">(C) <span class="tex-math">1</span></td>
<td style="text-align: left;">(D) <span class="tex-math">2</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">X, Y</span> 为相互独立且服从均匀分布 <span class="tex-math">U(0, 1)</span> 的随机变量。若分别记随机变量 <span class="tex-math">Z = \max\{X, Y\},\ W = \min\{X, Y\}</span>，则协方差 <span class="tex-math">\mathrm{Cov}(Z, W) = \underline{\hspace{2cm}}</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{1}{36}</span></p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X_n</span> 服从自由度为 <span class="tex-math">n</span> 的 <span class="tex-math">\chi^2</span> 分布，则当 <span class="tex-math">n \to \infty</span> 时，<span class="tex-math">X_n/n</span> 依概率收敛到 <span class="blank"></span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">1</span></p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>设 <span class="tex-math">X_1, X_2, \cdots, X_n</span> 为来自正态总体 <span class="tex-math">N(0, \sigma^2)</span> 的简单随机样本，且以 <span class="tex-math">\overline{X}</span> 和 <span class="tex-math">S^2</span> 分别表示样本均值和样本方差，则下列统计量中服从 <span class="tex-math">F</span> 分布的是（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">(n-1)\overline{X}^2/S^2</span></td>
<td style="text-align: left;">(B) <span class="tex-math">n\overline{X}^2/S^2</span></td>
<td style="text-align: left;">(C) <span class="tex-math">(n+1)\overline{X}^2/S^2</span></td>
<td style="text-align: left;">(D) <span class="tex-math">\overline{X}^2/S^2</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p>对一给定总体的某个参数的无偏估计，下述表述一定正确的是（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) 无偏估计优于有偏估计</td>
<td style="text-align: left;">(B) 无偏估计的个数至多有限个</td>
</tr>
<tr>
<td style="text-align: left;">(C) 无偏估计一定存在</td>
<td style="text-align: left;">(D) 若总体期望存在但未知，则样本均值为无偏估计</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>(9)</span></dt>
<dd>
<p>已知一设备生产出的零件的长度服从正态分布 <span class="tex-math">N(\mu, \sigma^2)</span>，其中 <span class="tex-math">\mu, \sigma^2</span> 均未知。现从中随机抽取 <span class="tex-math">16</span> 个产品，测得样本均值和样本标准差分别为 <span class="tex-math">20</span> 厘米和 <span class="tex-math">0.1</span> 厘米，则方差 <span class="tex-math">\sigma^2</span> 的置信系数为 <span class="tex-math">0.9</span> 的置信区间为 <span class="blank"></span>（精确到小数点后三位）．</p>
<p><strong>【解答】</strong> <span class="tex-math">[0.006, 0.021]</span></p>
</dd>
<dt><span>(10)</span></dt>
<dd>
<p>设 <span class="tex-math">Z_n</span> 为服从 <span class="tex-math">\chi^2_n</span> 分布的随机变量，若在 <span class="tex-math">3 \times 5</span> 列联表独立性检验中，由样本求得的检验统计量的值为 <span class="tex-math">z_0</span>，则该假设检验的 <span class="tex-math">p</span> 值大约为（）．</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">\mathrm{P}(Z_8 \ge z_0)</span></td>
<td style="text-align: left;">(B) <span class="tex-math">\mathrm{P}(Z_8 \le z_0)</span></td>
<td style="text-align: left;">(C) <span class="tex-math">\mathrm{P}(Z_{14} \ge z_0)</span></td>
<td style="text-align: left;">(D) <span class="tex-math">\mathrm{P}(Z_{14} \le z_0)</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> A</p>
</dd>
</dl>
</div>

## 二、（18 分）

<div class="exam-body" v-pre>
<p>设随机向量 <span class="tex-math">(X, Y)</span> 的联合概率密度函数为 <span class="tex-math">f(x, y) = x\mathrm{e}^{-x(y+1)},\ x, y &gt; 0</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>分别求 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 的边缘密度函数 <span class="tex-math">f_1(x)</span> 和 <span class="tex-math">f_2(y)</span>．</p>
<p><strong>【解答】</strong> 由联合密度和边缘密度的关系可知<span class="exam-note">（注：本大题每小题 6 分；变量取值范围缺失或出错，一处扣 1 分）</span>， <span class="tex-math tex-display">\begin{align*}
f_1(x) &amp;= \int_0^\infty x\mathrm{e}^{-x(y+1)}\,\mathrm{d}y = \mathrm{e}^{-x}, &amp; x &amp;&gt; 0, \\
f_2(y) &amp;= \int_0^\infty x\mathrm{e}^{-x(y+1)}\,\mathrm{d}x = \frac{1}{(y+1)^2}, &amp; y &amp;&gt; 0.
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>通过计算说明在给定 <span class="tex-math">X = x\ (x &gt; 0)</span> 的条件下 <span class="tex-math">Y</span> 服从指数分布，并指出参数．</p>
<p><strong>【解答】</strong> 由条件密度函数公式和 (1)，可知在 <span class="tex-math">X = x &gt; 0</span> 的条件下 <span class="tex-math">Y</span> 的条件密度函数为 <span class="tex-math tex-display">f_{Y|X}(y \mid x) = \frac{f(x, y)}{f_1(x)} = \frac{x\mathrm{e}^{-x(y+1)}}{\mathrm{e}^{-x}} = x\mathrm{e}^{-xy},\quad y &gt; 0,</span> 即此时 <span class="tex-math">Y</span> 的条件分布是参数为 <span class="tex-math">x</span> 的指数分布．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>计算期望 <span class="tex-math">\mathrm{E}Y,\ \mathrm{E}[Y \mid X]</span> 和 <span class="tex-math">\mathrm{E}[XY]</span>．</p>
<p><strong>【解答】</strong> 由 (1) 可知，<span class="tex-math">\mathrm{E}Y = \int_0^\infty \frac{y}{(y+1)^2}\,\mathrm{d}y = \infty</span>，即期望 <span class="tex-math">\mathrm{E}Y</span> 不存在。而由 (2) 及指数分布的性质可知，对任一 <span class="tex-math">x &gt; 0</span>，有 <span class="tex-math">\mathrm{E}[Y \mid X = x] = \frac{1}{x}</span>，故 <span class="tex-math">\mathrm{E}[Y \mid X] = \frac{1}{X}</span>。再由全期望公式， <span class="tex-math tex-display">\mathrm{E}[XY] = \mathrm{E}[\mathrm{E}(XY \mid X)] = \mathrm{E}[X\mathrm{E}(Y \mid X)] = \mathrm{E}\!\left[X \cdot \frac{1}{X}\right] = 1.</span> 上述结果也可由 <span class="tex-math">\mathrm{E}[XY] = \int_0^\infty \int_0^\infty xyf(x, y)\,\mathrm{d}x\,\mathrm{d}y</span> 直接计算得出．</p>
</dd>
</dl>
</div>

## 三、（18 分）

<div class="exam-body" v-pre>
<p>设随机变量 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 相互独立，且分别服从参数为 <span class="tex-math">\lambda</span> 和 <span class="tex-math">\mu</span> 的指数分布。记随机变量 <span class="tex-math">Z = \min\{X, Y\}</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>试求概率 <span class="tex-math">\mathrm{P}(Z = X)</span>．</p>
<p><strong>【解答】</strong> 易知 <span class="tex-math">\mathrm{P}(Z = X) = \mathrm{P}(X &lt; Y)</span>，故由连续型全概率公式可知<span class="exam-note">（注：本大题每小题 6 分）</span> <span class="tex-math tex-display">\mathrm{P}(Z = X) = \int_0^\infty \mathrm{P}(Y &gt; x \mid X = x)f_X(x)\,\mathrm{d}x = \int_0^\infty \lambda\mathrm{e}^{-(\lambda+\mu)x}\,\mathrm{d}x = \frac{\lambda}{\lambda+\mu}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>试求随机变量 <span class="tex-math">W = \max\{X - Y, 0\}</span> 的分布函数 <span class="tex-math">F_W(w)</span>．</p>
<p><strong>【解答】</strong> 首先由 (1) 可知，<span class="tex-math">\mathrm{P}(W = 0) = \mathrm{P}(X &lt; Y) = \frac{\lambda}{\lambda+\mu}</span>。而对任一 <span class="tex-math">w &gt; 0</span>， <span class="tex-math tex-display">\mathrm{P}(W &gt; w) = \mathrm{P}(X - Y &gt; w) = \int_0^\infty \mathrm{P}(X &gt; y + w)\mu\mathrm{e}^{-\mu y}\,\mathrm{d}y = \int_0^\infty \mu\mathrm{e}^{-\lambda(y+w)-\mu y}\,\mathrm{d}y = \frac{\mu}{\lambda+\mu}\mathrm{e}^{-\lambda w}.</span> 从而，分布函数 <span class="tex-math">F_W(w)</span> 为<span class="exam-note">（注：注意下式的完整性，不完整至少扣 1 分）</span> <span class="tex-math tex-display">F_W(w) = \begin{cases}
0, &amp; w &lt; 0; \\[4pt]
\dfrac{\lambda}{\lambda+\mu}, &amp; w = 0; \\[8pt]
1 - \dfrac{\mu}{\lambda+\mu}\mathrm{e}^{-\lambda w}, &amp; w &gt; 0.
\end{cases}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>问 <span class="tex-math">Z</span> 是否与示性变量 <span class="tex-math">I_{\{X &lt; Y\}}</span>（亦即与随机事件 <span class="tex-math">\{X &lt; Y\}</span>）独立？需写出证明过程．</p>
<p><strong>【解答】</strong> 独立。我们只需证明对任一 <span class="tex-math">z &gt; 0</span>，事件 <span class="tex-math">\{Z &gt; z\}</span> 与 <span class="tex-math">\{X &lt; Y\}</span> 相互独立即可。由 <span class="tex-math tex-display">\mathrm{P}(X &lt; Y, Z &gt; z) = \mathrm{P}(z &lt; X &lt; Y) = \frac{\lambda}{\lambda+\mu}\mathrm{e}^{-(\lambda+\mu)z} = \mathrm{P}(X &lt; Y) \cdot \mathrm{P}(Z &gt; z),</span> 即知结论成立．<span class="exam-note">（注：结论 2 分，证明过程 4 分）</span></p>
</dd>
</dl>
</div>

## 四、（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">X_1, X_2, \cdots, X_n</span> 为抽自总体 <span class="tex-math">X</span> 的一组简单随机样本，且 <span class="tex-math">X</span> 的概率密度函数为 <span class="tex-math">f(x; \theta) = -\theta^x \ln\theta \cdot I_{(0,\infty)}(x)</span>，其中 <span class="tex-math">0 &lt; \theta &lt; 1</span> 为一未知参数．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>试求 <span class="tex-math">\theta</span> 的矩估计 <span class="tex-math">\hat{\theta}</span>．</p>
<p><strong>【解答】</strong> 由于总体期望<span class="exam-note">（注：本大题每小题 5 分）</span> <span class="tex-math tex-display">\mathrm{E}X = \int_0^\infty -x\theta^x \ln\theta\,\mathrm{d}x = -\frac{1}{\ln\theta},</span> 可知 <span class="tex-math">\theta</span> 的矩估计 <span class="tex-math">\hat{\theta} = \exp\{-1/\overline{X}\}</span>，其中 <span class="tex-math">\overline{X}</span> 为样本均值．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>试求 <span class="tex-math">h(\theta) = (\ln\theta)^{-1}</span> 的最大似然估计 <span class="tex-math">\hat{h}</span>．</p>
<p><strong>【解答】</strong> 先求 <span class="tex-math">\theta</span> 的最大似然估计。由似然函数 <span class="tex-math">L(\theta) = -\theta^{\sum_{i=1}^n X_i}(\ln\theta)^n</span><span class="exam-errata">（勘误：原文漏写因子 <span class="tex-math">(-1)^n</span>，应为 <span class="tex-math">L(\theta) = (-\ln\theta)^n \theta^{\sum_{i=1}^n X_i}</span>）</span>知对数似然函数为 <span class="tex-math tex-display">l(\theta) = -\ln\theta \sum_{i=1}^n X_i - n\ln\ln\theta.</span> <span class="exam-errata">（勘误：因 <span class="tex-math">0 &lt; \theta &lt; 1</span> 故 <span class="tex-math">\ln\theta &lt; 0</span>，且原式整体符号有误（实为 <span class="tex-math">-l(\theta)</span>）；应为 <span class="tex-math">l(\theta) = \ln\theta \sum_{i=1}^n X_i + n\ln(-\ln\theta)</span>）</span></p>
<p>令 <span class="tex-math tex-display">\frac{\partial l}{\partial\theta} = -\frac{1}{\theta}\sum_{i=1}^n X_i - \frac{n}{\theta\ln\theta} = 0,</span> <span class="exam-errata">（勘误：承上式整体符号有误，应为 <span class="tex-math">\frac{\partial l}{\partial\theta} = \frac{1}{\theta}\sum_{i=1}^n X_i + \frac{n}{\theta\ln\theta} = 0</span>，不影响驻点方程）</span></p>
<p>再化简可得 <span class="tex-math">\overline{X} + \frac{1}{\ln\theta} = 0</span>。由此可知，<span class="tex-math">\theta</span> 的最大似然估计也为 <span class="tex-math">\exp\{-1/\overline{X}\}</span>。从而，<span class="tex-math">h(\theta) = (\ln\theta)^{-1}</span> 的最大似然估计 <span class="tex-math">\hat{h} = -\overline{X}</span>．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>上一小题中，估计量 <span class="tex-math">\hat{h}</span> 是否为无偏估计？证明你的结论．</p>
<p><strong>【解答】</strong> 为无偏估计。这是因为由 (1) 和 (2) 可知， <span class="tex-math tex-display">\mathrm{E}[\hat{h}] = -\mathrm{E}[\overline{X}] = -\mathrm{E}X = (\ln\theta)^{-1}.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>试求常数 <span class="tex-math">b &gt; 0</span>，使得对任一实数 <span class="tex-math">x</span>，均有 <span class="tex-math tex-display">\lim_{n\to\infty} \mathrm{P}\!\left(\frac{\sqrt{n}\bigl(\hat{h} - (\ln\theta)^{-1}\bigr)}{b} \le x\right) = \Phi(x)</span> 成立，其中 <span class="tex-math">\Phi(\cdot)</span> 为标准正态分布函数．</p>
<p><strong>【解答】</strong> 由独立同分布场合下的中心极限定理（或 Lindeberg-Lévy CLT）可知 <span class="tex-math">b = \sqrt{\mathrm{Var}(X)}</span>。而由 <span class="tex-math tex-display">\mathrm{E}[X^2] = \int_0^\infty -x^2 \theta^x \ln\theta\,\mathrm{d}x = \frac{2}{\ln^2\theta}</span> 及 (1) 可知，<span class="tex-math">\mathrm{Var}(X) = 1/(\ln^2\theta)</span>。故 <span class="tex-math">b = -(\ln\theta)^{-1}</span>．</p>
</dd>
</dl>
</div>

## 五、（14 分）

<div class="exam-body" v-pre>
<p>从甲乙两班中随机抽取部分同学，获得他们的《概率论与数理统计》期末考试成绩如下：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">甲</th>
<th style="text-align: center;">85</th>
<th style="text-align: center;">72</th>
<th style="text-align: center;">94</th>
<th style="text-align: center;">69</th>
<th style="text-align: center;">88</th>
<th style="text-align: center;">87</th>
<th style="text-align: center;">64</th>
<th style="text-align: center;">74</th>
<th style="text-align: center;">63</th>
<th style="text-align: center;">86</th>
<th style="text-align: center;">99</th>
<th style="text-align: center;">91</th>
<th style="text-align: center;">82</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">乙</td>
<td style="text-align: center;">93</td>
<td style="text-align: center;">96</td>
<td style="text-align: center;">70</td>
<td style="text-align: center;">82</td>
<td style="text-align: center;">71</td>
<td style="text-align: center;">99</td>
<td style="text-align: center;">84</td>
<td style="text-align: center;">95</td>
<td style="text-align: center;">78</td>
<td style="text-align: center;">68</td>
<td style="text-align: center;">77</td>
<td style="text-align: center;">88</td>
<td style="text-align: center;"></td>
</tr>
</tbody>
</table>
</div>
<p>假设甲班和乙班的学生成绩独立地分别服从 <span class="tex-math">N(\mu_1, 195)</span> 和 <span class="tex-math">N(\mu_2, 120)</span> 分布，其中 <span class="tex-math">\mu_1, \mu_2</span> 均未知．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>在显著性水平 <span class="tex-math">\alpha = 0.05</span> 下，对如下检验问题做出决策： <span class="tex-math tex-display">H_0 : \mu_1 = \mu_2 \longleftrightarrow H_1 : \mu_1 - \mu_2 = -1.8.</span></p>
<p><strong>【解答】</strong> 首先通过计算可以得到两班成绩的样本均值分别为 <span class="tex-math">\bar{x} = 81.0769,\ \bar{y} = 83.4167</span>。在原假设 <span class="tex-math">H_0</span> 成立条件下，检验统计量<span class="exam-note">（注：本大题每小题 7 分）</span> <span class="tex-math tex-display">T = \frac{\bar{x} - \bar{y}}{\sqrt{\dfrac{195}{13} + \dfrac{120}{12}}} = \frac{\bar{x} - \bar{y}}{5} \sim N(0, 1).</span> 故在显著性水平 <span class="tex-math">\alpha = 0.05</span> 下，拒绝域为 <span class="tex-math">T &lt; -u_{0.05} = -1.645</span>。代入数值后计算可得 <span class="tex-math">T = -0.4679 &gt; -1.645</span>，从而我们应接受 <span class="tex-math">H_0</span>．</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>在 <span class="tex-math">H_1</span> 成立条件下计算上述检验的功效函数值．</p>
<p><strong>【解答】</strong> 在备择假设 <span class="tex-math">H_1</span> 成立下，检验统计量 <span class="tex-math">T \sim N(-1.8, 1)</span><span class="exam-errata">（勘误：因 <span class="tex-math">T = (\bar{x} - \bar{y})/5</span>，在 <span class="tex-math">H_1 \colon \mu_1 - \mu_2 = -1.8</span> 下应为 <span class="tex-math">T \sim N(-0.36, 1)</span>；下文计算已按 <span class="tex-math">-1.8/5</span> 正确处理）</span>，故功效函数值为 <span class="tex-math tex-display">\begin{align*}
\mathrm{P}_{H_1}(T &lt; -u_{0.05}) &amp;= \mathrm{P}_{H_1}\!\left(\frac{\bar{x} - \bar{y}}{5} &lt; -u_{0.05}\right) \\
&amp;= \mathrm{P}_{H_1}\!\left(\frac{\bar{x} - \bar{y} + 1.8}{5} &lt; \frac{1.8}{5} - 1.645\right) \\
&amp;= \Phi(-1.285) \\
&amp;= 1 - \Phi(1.285) \\
&amp;= 0.1.
\end{align*}</span></p>
</dd>
</dl>
<p><strong>附录</strong>上分位数：<span class="tex-math">u_{0.025} = 1.96</span>，<span class="tex-math">u_{0.05} = 1.645</span>，<span class="tex-math">u_{0.1} = 1.285</span>，<span class="tex-math">u_{0.2} = 0.845</span>，<span class="tex-math">u_{0.3} = 0.525</span>，<span class="tex-math">t_{23}(0.05) = 1.7139</span>，<span class="tex-math">t_{23}(0.025) = 2.0687</span>，<span class="tex-math">t_{24}(0.05) = 1.7109</span>，<span class="tex-math">t_{24}(0.025) = 2.0639</span>，<span class="tex-math">\chi^2_{15}(0.05) = 24.996</span>，<span class="tex-math">\chi^2_{15}(0.95) = 7.261</span>，<span class="tex-math">\chi^2_{15}(0.10) = 22.307</span>，<span class="tex-math">\chi^2_{15}(0.90) = 8.547</span>．</p>
</div>
