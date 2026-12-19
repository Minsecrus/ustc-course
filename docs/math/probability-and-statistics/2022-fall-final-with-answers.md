---
title: "2022 年秋季学期概率论与数理统计期末试卷及参考解答"
---

# 2022 年秋季学期概率论与数理统计期末试卷及参考解答

<div class="exam-links">

[试题](/math/probability-and-statistics/2022-fall-final) / [答案](/math/probability-and-statistics/2022-fall-final-answers) / **试题+答案** · [下载 PDF（109 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2022-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2022-fall-final/2022-fall-final.tex)

</div>

## 一、填空题或单选题（共 30 分，每小题 3 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>假设婴儿性别为男或女的概率相同，且出生在任一季节的概率也相同。在一个两孩家庭中，已知有在春季出生的男孩，则该家庭两个孩子都是男孩的概率为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{7}{15}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 的概率密度函数分别为 <span class="tex-math">f_1(x)</span> 和 <span class="tex-math">f_2(x)</span>，分布函数分别为 <span class="tex-math">F_1(x)</span> 和 <span class="tex-math">F_2(x)</span>，则下列说法中一定正确的是（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">f_1(x) + f_2(x)</span> 为概率密度函数</td>
<td style="text-align: left;">(B) <span class="tex-math">f_1(x)f_2(x)</span> 为概率密度函数</td>
</tr>
<tr>
<td style="text-align: left;">(C) <span class="tex-math">F_1(x) + F_2(x)</span> 为分布函数</td>
<td style="text-align: left;">(D) <span class="tex-math">F_1(x)F_2(x)</span> 为分布函数</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>平面上有 <span class="tex-math">10</span> 个不同的点，且任意三点不共线。设它们任意两点之间独立地以概率 <span class="tex-math">1/2</span> 连有一条边，则以这些点为顶点的三角形个数的期望为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">15</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 均服从标准正态分布，则下列说法错误的是（）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p>若它们相互独立，则 <span class="tex-math">(X, Y)</span> 服从二元正态分布</p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p>若它们相互独立，则 <span class="tex-math">X/Y</span> 服从 Cauchy 分布</p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p>若协方差 <span class="tex-math">\mathrm{Cov}(X, Y) = 0</span>，则它们相互独立</p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p>若它们相互独立，则 <span class="tex-math">X + Y</span> 与 <span class="tex-math">X - Y</span> 也相互独立</p>
</dd>
</dl>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X</span> 服从参数为 <span class="tex-math">\lambda</span> 的指数分布，则它的熵 <span class="tex-math">H(X) = \underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">1 - \ln\lambda</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X</span> 服从参数为 <span class="tex-math">3</span> 的 Poisson 分布，<span class="tex-math">Y</span> 服从正态分布 <span class="tex-math">N(3, 1)</span>，且它们相互独立，则由切比雪夫不等式可得概率 <span class="tex-math">\mathrm{P}(X - 3 &lt; Y &lt; X + 3)</span> 满足（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">\le \dfrac{1}{4}</span></td>
<td style="text-align: left;">(B) <span class="tex-math">\le \dfrac{4}{9}</span></td>
<td style="text-align: left;">(C) <span class="tex-math">\ge \dfrac{3}{4}</span></td>
<td style="text-align: left;">(D) <span class="tex-math">\ge \dfrac{5}{9}</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设 <span class="tex-math">X_1, X_2, \cdots, X_n</span>（<span class="tex-math">n \ge 2</span>）是来自正态总体 <span class="tex-math">N(\mu, 1)</span> 的简单随机样本，且记 <span class="tex-math">\overline{X}</span> 为样本均值，则下列中不服从 <span class="tex-math">\chi^2</span> 分布的是（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">\displaystyle\sum_{i=1}^n (X_i - \mu)^2</span></td>
<td style="text-align: left;">(B) <span class="tex-math">2(X_n - X_1)^2</span></td>
<td style="text-align: left;">(C) <span class="tex-math">\displaystyle\sum_{i=1}^n (X_i - \overline{X})^2</span></td>
<td style="text-align: left;">(D) <span class="tex-math">n(\overline{X} - \mu)^2</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>在假设检验中，下列关于显著性水平 <span class="tex-math">\alpha</span> 和 <span class="tex-math">p</span> 值的说法中正确的是（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) 若 <span class="tex-math">p &lt; \alpha</span>，则拒绝原假设 <span class="tex-math">H_0</span></td>
<td style="text-align: left;">(B) <span class="tex-math">p</span> 值可随 <span class="tex-math">\alpha</span> 的改变而改变</td>
</tr>
<tr>
<td style="text-align: left;">(C) <span class="tex-math">p</span> 值大小与原假设 <span class="tex-math">H_0</span> 无关</td>
<td style="text-align: left;">(D) <span class="tex-math">p</span> 值大小与备择假设 <span class="tex-math">H_1</span> 无关</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>已知 <span class="tex-math">X_1, X_2, \cdots, X_{16}</span> 是来自正态总体 <span class="tex-math">N(\mu, 4)</span> 的一组简单随机样本，且记 <span class="tex-math">\overline{X}</span> 为样本均值。若假设检验 <span class="tex-math">H_0 : \mu = \mu_0 \leftrightarrow H_1 : \mu \ne \mu_0</span> 的拒绝域为 <span class="tex-math">\{|\overline{X} - \mu_0| &gt; c\}</span>，则在显著性水平 <span class="tex-math">\alpha = 0.05</span> 下，临界值 <span class="tex-math">c = \underline{\hspace{2cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">0.98</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>假设总体 <span class="tex-math">X</span> 的分布律为 <span class="tex-math">\begin{pmatrix} -1 &amp; 0 &amp; 1 \\ p &amp; 0.5 &amp; 0.5 - p \end{pmatrix}</span>，其中 <span class="tex-math">0 &lt; p &lt; 0.5</span> 为参数。当使用拟合优度检验来检验一组简单随机样本是否来自总体 <span class="tex-math">X</span> 时，则检验统计量在原假设成立条件下的渐近 <span class="tex-math">\chi^2</span> 分布的自由度为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">1</span></p>
</dd>
</dl>
</div>

## 二、（16 分，每小题 4 分）

<div class="exam-body" v-pre>
<p>设二维随机向量 <span class="tex-math">(X, Y)</span> 服从平面上以 <span class="tex-math">(0, 0)</span>，<span class="tex-math">(0, 1)</span> 和 <span class="tex-math">(1, 1)</span> 为顶点的三角形区域上的均匀分布。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求随机向量 <span class="tex-math">(X, Y)</span> 的概率密度函数 <span class="tex-math">f(x, y)</span>。</p>
<p><strong>【解答】</strong> 所求为 <span class="tex-math">f(x, y) = 2,\ 0 &lt; x &lt; y &lt; 1</span>。<span class="exam-note">（注：取值范围出错扣 2 分。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">U, V \sim U(0, 1)</span> 且相互独立，以记号 <span class="tex-math">\stackrel{d}{=}</span> 表示同分布，证明： <span class="tex-math tex-display">X \stackrel{d}{=} \min\{U, V\}, \qquad Y \stackrel{d}{=} \max\{U, V\}.</span></p>
<p><strong>【解答】</strong> 由 (1) 可知，随机变量 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 的边缘密度函数分别为 <span class="tex-math tex-display">f_X(x) = 2(1 - x)I_{(0,1)}(x), \qquad f_Y(y) = 2y I_{(0,1)}(y).</span> 再通过分别计算 <span class="tex-math">U</span> 和 <span class="tex-math">V</span> 的概率密度函数<span class="exam-errata">（勘误：疑指分别计算 <span class="tex-math">\min\{U, V\}</span> 和 <span class="tex-math">\max\{U, V\}</span> 的概率密度函数）</span>，即可得结论。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对任一 <span class="tex-math">0 &lt; x &lt; 1</span>，在条件 <span class="tex-math">X = x</span> 下，<span class="tex-math">Y</span> 是否服从均匀分布？请通过计算说明。</p>
<p><strong>【解答】</strong> 服从。由 <span class="tex-math">f_{Y|X}(y|x) = \dfrac{1}{1 - x}I_{(x,1)}(y)</span> 可知 <span class="tex-math">Y</span> 的条件分布为 <span class="tex-math">U(x, 1)</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求随机变量 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 的相关系数 <span class="tex-math">\rho_{X,Y}</span>。</p>
<p><strong>【解答】</strong> 简单计算知 <span class="tex-math tex-display">\mathrm{E}X = \frac{1}{3}, \qquad \mathrm{E}Y = \frac{2}{3}, \qquad \mathrm{Var}(X) = \mathrm{Var}(Y) = \frac{1}{18}, \qquad \mathrm{E}(XY) = \frac{1}{4},</span> 故由定义可知 <span class="tex-math tex-display">\rho_{X,Y} = \frac{\frac{1}{4} - \frac{1}{3}\cdot\frac{2}{3}}{\frac{1}{18}} = \frac{1}{2}.</span></p>
</dd>
</dl>
</div>

## 三、（18 分，每小题 6 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">X, Y, U_1, U_2, \ldots</span> 为一列相互独立的随机变量，且 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 的分布律为 <span class="tex-math tex-display">\mathrm{P}(X = n) = (\mathrm{e}- 1)\mathrm{e}^{-n}, \qquad \mathrm{P}(Y = n) = \frac{1}{(\mathrm{e}- 1)\,n!}, \qquad n = 1, 2, \ldots,</span> 而 <span class="tex-math">U_i \sim U(0, 1),\ i = 1, 2, \ldots</span>。记随机变量 <span class="tex-math">M = \max\{U_1, U_2, \ldots, U_Y\}</span> 及 <span class="tex-math">Z = X - M</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对任一正整数 <span class="tex-math">n</span> 和 <span class="tex-math">0 \le x \le 1</span>，求条件概率 <span class="tex-math">\mathrm{P}(M \le x \mid Y = n)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\mathrm{P}(M \le x \mid Y = n) = \mathrm{P}(U_i \le x,\ i = 1, \ldots, n) = x^n</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求随机变量 <span class="tex-math">M</span> 的概率密度函数 <span class="tex-math">f_M(x)</span>。</p>
<p><strong>【解答】</strong> 由 (1) 及全概率公式可知，对任一实数 <span class="tex-math">0 \le x \le 1</span>， <span class="tex-math tex-display">\mathrm{P}(M \le x) = \sum_{n=1}^{\infty} \mathrm{P}(M \le x \mid Y = n)\mathrm{P}(Y = n) = \sum_{n=1}^{\infty} \frac{x^n}{(\mathrm{e}- 1)n!} = \frac{\mathrm{e}^x - 1}{\mathrm{e}- 1}.</span> 对上式求导，即得 <span class="tex-math">M</span> 的概率密度函数 <span class="tex-math tex-display">f_M(x) = \frac{\mathrm{e}^x}{\mathrm{e}- 1}I_{(0,1)}(x).</span> <span class="exam-note">（注：取值范围出错扣 1 分。）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对任一实数 <span class="tex-math">z &gt; 0</span>，求概率 <span class="tex-math">\mathrm{P}(Z &gt; z)</span> 并依此具体指出 <span class="tex-math">Z</span> 服从的分布。</p>
<p><strong>【解答】</strong> 以 <span class="tex-math">\lfloor z \rfloor</span> 表示不大于 <span class="tex-math">z</span> 的最大整数，注意到 <span class="tex-math">0 &lt; M &lt; 1</span>，则对任一 <span class="tex-math">z &gt; 0</span>， <span class="tex-math tex-display">\begin{align*}
\mathrm{P}(Z &gt; z) &amp;= \mathrm{P}(X \ge \lfloor z \rfloor + 2) + \mathrm{P}(X = \lfloor z \rfloor + 1,\ M \le \lfloor z \rfloor + 1 - z) \\
&amp;= \frac{(\mathrm{e}- 1)\mathrm{e}^{-\lfloor z \rfloor - 2}}{1 - 1/\mathrm{e}} + (\mathrm{e}- 1)\mathrm{e}^{-\lfloor z \rfloor - 1} \cdot \frac{\mathrm{e}^{\lfloor z \rfloor + 1 - z} - 1}{\mathrm{e}- 1} \\
&amp;= \mathrm{e}^{-z}.
\end{align*}</span> 由上可知，随机变量 <span class="tex-math">Z</span> 的分布函数为 <span class="tex-math">F(z) = (1 - \mathrm{e}^{-z})I_{(0,\infty)}(z)</span>，即 <span class="tex-math">Z</span> 服从参数为 <span class="tex-math">1</span> 的指数分布。</p>
</dd>
</dl>
</div>

## 四、（18 分，每小题 6 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">X_1, X_2, \ldots, X_m</span> 和 <span class="tex-math">Y_1, Y_2, \ldots, Y_n</span> 为分别来自正态总体 <span class="tex-math">N(\mu, \sigma^2)</span> 和 <span class="tex-math">N(\mu, 2\sigma^2)</span> 的两组独立简单随机样本，其中参数 <span class="tex-math">\mu</span> 已知而 <span class="tex-math">\sigma^2</span> 未知。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求 <span class="tex-math">\sigma^2</span> 的最大似然估计量 <span class="tex-math">\hat{\sigma}^2</span>。</p>
<p><strong>【解答】</strong> 由题意可知，似然函数为 <span class="tex-math tex-display">L(\sigma^2) = \frac{1}{(\sqrt{2\pi}\sigma)^m(2\sqrt{\pi}\sigma)^n}\prod_{i=1}^m \exp\left\{-\frac{(x_i - \mu)^2}{2\sigma^2}\right\}\prod_{j=1}^n \exp\left\{-\frac{(y_j - \mu)^2}{4\sigma^2}\right\}.</span> 故对数似然函数为 <span class="tex-math tex-display">\ell(\sigma^2) = C - \frac{m + n}{2}\ln\sigma^2 - \frac{1}{2\sigma^2}\left(\sum_{i=1}^m (x_i - \mu)^2 + \frac{1}{2}\sum_{j=1}^n (y_j - \mu)^2\right),</span> 这里 <span class="tex-math">C</span> 表示一个与 <span class="tex-math">\sigma^2</span> 无关的常数。对 <span class="tex-math">\ell(\sigma^2)</span> 求一阶导数，并令之为 <span class="tex-math">0</span>，解方程可得 <span class="tex-math">\sigma^2</span> 的最大似然估计为 <span class="tex-math tex-display">\hat{\sigma}^2 = \frac{1}{m + n}\left[\sum_{i=1}^m (X_i - \mu)^2 + \frac{1}{2}\sum_{j=1}^n (Y_j - \mu)^2\right].</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>上述估计量是否为无偏估计？若是，请证明你的结论；若否，请修正之。</p>
<p><strong>【解答】</strong> 估计量 <span class="tex-math">\hat{\sigma}^2</span> 为无偏的。对任意 <span class="tex-math">1 \le i \le m</span> 和 <span class="tex-math">1 \le j \le n</span>，由方差的定义可知 <span class="tex-math">\mathrm{E}[(X_i - \mu)^2] = \sigma^2</span> 及 <span class="tex-math">\mathrm{E}[(Y_j - \mu)^2] = 2\sigma^2</span> 成立，由此得 <span class="tex-math">\mathrm{E}(\hat{\sigma}^2) = \sigma^2</span>，故结论成立。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求枢轴变量 <span class="tex-math">(m + n)\hat{\sigma}^2 / \sigma^2</span> 的分布，并以此构造 <span class="tex-math">\sigma^2</span> 的置信系数为 <span class="tex-math">0.95</span> 的置信区间。</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">\chi^2</span> 分布的定义，可知 <span class="tex-math tex-display">\frac{(m + n)\hat{\sigma}^2}{\sigma^2} = \sum_{i=1}^m \left(\frac{x_i - \mu}{\sigma}\right)^2 + \sum_{j=1}^n \left(\frac{y_j - \mu}{\sqrt{2}\sigma}\right)^2 \sim \chi_{m+n}^2.</span> 故 <span class="tex-math">\sigma^2</span> 的置信系数为 <span class="tex-math">0.95</span> 的置信区间为 <span class="tex-math tex-display">\left[\frac{(m + n)\hat{\sigma}^2}{\chi_{m+n}^2(0.025)},\ \frac{(m + n)\hat{\sigma}^2}{\chi_{m+n}^2(0.925)}\right].</span> <span class="exam-errata">（勘误：右端分母上分位数应为 <span class="tex-math">\chi_{m+n}^2(0.975)</span>；上式中 <span class="tex-math">x_i, y_j</span> 应为随机变量 <span class="tex-math">X_i, Y_j</span>）</span></p>
</dd>
</dl>
</div>

## 五、（18 分，每小题 9 分）

<div class="exam-body" v-pre>
<p>为了检验成年人的体脂率是否存在性别差异，随机从某地区抽取了一些志愿者进行了测量，分组数据如下（单位：%）：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">男</th>
<th style="text-align: center;">13.3</th>
<th style="text-align: center;">6.0</th>
<th style="text-align: center;">20.0</th>
<th style="text-align: center;">8.0</th>
<th style="text-align: center;">14.0</th>
<th style="text-align: center;">19.0</th>
<th style="text-align: center;">18.0</th>
<th style="text-align: center;">25.0</th>
<th style="text-align: center;">16.0</th>
<th style="text-align: center;">24.0</th>
<th style="text-align: center;">15.0</th>
<th style="text-align: center;">1.0</th>
<th style="text-align: center;">15.0</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">女</td>
<td style="text-align: center;">22.0</td>
<td style="text-align: center;">16.0</td>
<td style="text-align: center;">21.7</td>
<td style="text-align: center;">21.0</td>
<td style="text-align: center;">30.0</td>
<td style="text-align: center;">26.0</td>
<td style="text-align: center;">12.0</td>
<td style="text-align: center;">23.2</td>
<td style="text-align: center;">28.0</td>
<td style="text-align: center;">23.0</td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
</tbody>
</table>
</div>
<p>已知成年男性和成年女性的体脂率均服从正态分布。在显著性水平 <span class="tex-math">\alpha = 0.05</span> 下，</p>
<p><strong>【解答】</strong> <span class="exam-note">（注：注意 <span class="tex-math">H_0, H_1</span> 的设置（2 分），检验统计量的选取（2 分），数值计算（2 分），分位数的使用（2 分），决策结果（1 分）各步骤是否正确。）</span></p>
<p>先做一些计算。男性总体：样本均值 <span class="tex-math">\bar{x} = 14.95</span>，样本方差 <span class="tex-math">s_1^2 = 6.84^2</span>，样本容量 <span class="tex-math">n_1 = 13</span>；女性总体：<span class="tex-math">\bar{y} = 22.29</span>，<span class="tex-math">s_2^2 = 5.32^2</span>，<span class="tex-math">n_2 = 10</span>；混合方差 <span class="tex-math">s_w^2 = 6.24^2</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>是否可以认为体脂率的方差没有性别差异？</p>
<p><strong>【解答】</strong> <span class="tex-math">H_0 : \sigma_1^2 = \sigma_2^2 \leftrightarrow H_1 : \sigma_1^2 \ne \sigma_2^2</span>。由 <span class="tex-math tex-display">\frac{1}{3.87} = \frac{1}{F_{9,12}(0.025)} &lt; \frac{s_1^2}{s_2^2} = 1.65 &lt; F_{12,9}(0.025) = 3.44,</span> 接受 <span class="tex-math">H_0</span>，即可以认为两个总体的方差相等。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>是否可以认为成年女性的体脂率显著地大于成年男性的体脂率？</p>
<p><strong>【解答】</strong> <span class="tex-math">H_0 : \mu_1 \ge \mu_2 \leftrightarrow H_1 : \mu_1 &lt; \mu_2</span>。由 <span class="tex-math tex-display">t = \frac{\bar{x} - \bar{y}}{S_w\sqrt{\frac{1}{n_1} + \frac{1}{n_2}}} = -2.80 &lt; -t_{21}(0.05) = -1.72,</span> 拒绝 <span class="tex-math">H_0</span>，即可认为成年女性的体脂率显著地大于男性的体脂率。</p>
</dd>
</dl>
<p><strong>附录</strong></p>
<p>标准正态分布函数：<span class="tex-math">\Phi(1.645) = 0.95,\ \Phi(1.96) = 0.975</span></p>
<p>上分位数：<span class="tex-math">t_{21}(0.025) = 2.08,\ t_{21}(0.05) = 1.72</span>,</p>
<p><span class="tex-math">F_{12,9}(0.025) = 3.44,\ F_{9,12}(0.025) = 3.87,\ F_{12,9}(0.05) = 2.8,\ F_{9,12}(0.05) = 3.07</span></p>
</div>
