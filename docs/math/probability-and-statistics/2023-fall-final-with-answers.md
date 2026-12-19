---
title: "2023 年秋季学期概率论与数理统计期末试卷及参考解答"
---

# 2023 年秋季学期概率论与数理统计期末试卷及参考解答

<div class="exam-links">

[试题](/math/probability-and-statistics/2023-fall-final) / [答案](/math/probability-and-statistics/2023-fall-final-answers) / **试题+答案** · [下载 PDF（123 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2023-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2023-fall-final/2023-fall-final.tex)

</div>

## 一、填空题或单选题（30 分，每小题 3 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">\mathrm{P}(A) = 0.7,\; \mathrm{P}(B) = 0.4,\; \mathrm{P}(A \mid B) = 0.5</span>，则 <span class="tex-math">\mathrm{P}(B \mid A \cup \overline{B}) = \underline{\hspace{2cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{1}{4}</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>下述表述正确的是（）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p>分布函数连续的随机变量即为连续型随机变量</p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p>将一个随机变量加上一个常数则熵会增加</p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p>一个参数的 <span class="tex-math">95\%</span> 置信区间为 <span class="tex-math">[0.1, 0.3]</span>，则该参数落入该区间的概率是 <span class="tex-math">0.95</span></p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p>一个假设检验问题中得到的 <span class="tex-math">p</span> 值为 <span class="tex-math">0.02</span>，则犯第一类错误的概率至多为 <span class="tex-math">0.02</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> D.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X, Y</span> 的密度函数分别为 <span class="tex-math">f(x), g(x)</span> 且均连续，而对应的分布函数分别为 <span class="tex-math">F(x), G(x)</span>，则下列中一定为密度函数的是（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">f(x)g(x)</span></td>
<td style="text-align: left;">(B) <span class="tex-math">2f(x)G(x)</span></td>
<td style="text-align: left;">(C) <span class="tex-math">F(x)g(x)</span></td>
<td style="text-align: left;">(D) <span class="tex-math">f(x)G(x) + F(x)g(x)</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> D.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X, Y</span> 相互独立且均服从参数为 <span class="tex-math">\lambda</span> 的 Poisson 分布，若记 <span class="tex-math">S = X + Y</span>，则 <span class="tex-math">\mathrm{Var}[\mathrm{E}(S \mid X)] = \underline{\hspace{2cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\lambda</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>如果随机变量序列 <span class="tex-math">\{X_n\}</span> 依分布收敛到随机变量 <span class="tex-math">X</span>，则下述表述正确的是（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">\lim\limits_{n\to\infty} X_n = X</span></td>
<td style="text-align: left;">(B) <span class="tex-math">\lim\limits_{n\to\infty} \mathrm{P}(X_n \le x) = \mathrm{P}(X \le x),\; \forall x \in \mathbb{R}</span></td>
</tr>
<tr>
<td style="text-align: left;">(C) <span class="tex-math">X_n + \dfrac{1}{n}</span> 依分布收敛到 <span class="tex-math">X</span></td>
<td style="text-align: left;">(D) <span class="tex-math">\lim\limits_{n\to\infty} \mathrm{P}(|X_n - X| \le \varepsilon) = 1,\; \forall \varepsilon&gt; 0</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> C.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>下述表述正确的是（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) 两个正态分布随机变量之和服从正态分布</td>
<td style="text-align: left;">(B) <span class="tex-math">t_{30}</span> 分布可近似为标准正态分布</td>
</tr>
<tr>
<td style="text-align: left;">(C) 标准正态分布的尾部比 <span class="tex-math">t</span> 分布的尾部高</td>
<td style="text-align: left;">(D) 标准正态分布密度的峰比 <span class="tex-math">t</span> 分布密度的峰要低</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> B.</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>下述表述错误的是（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) 矩估计量一般不唯一</td>
<td style="text-align: left;">(B) 无偏估计总是优于有偏估计</td>
</tr>
<tr>
<td style="text-align: left;">(C) 相合性是一个估计量应具有的性质</td>
<td style="text-align: left;">(D) 最大似然估计可以不存在</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> B.</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设 <span class="tex-math">X_1, X_2, \cdots, X_n</span> 为来自均匀总体 <span class="tex-math">U(0, \theta)</span> 的简单随机样本，其中 <span class="tex-math">\theta &gt; 0</span> 为未知参数. 记 <span class="tex-math">X_{(n)} = \max\{X_1, X_2, \cdots, X_n\}</span>，若使损失函数 <span class="tex-math">h(c) = \mathrm{E}[(cX_{(n)} - \theta)^2]</span> 最小，则 <span class="tex-math">c = \underline{\hspace{2cm}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{n+2}{n+1}</span>.</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>设正态总体 <span class="tex-math">N(\mu, \sigma^2)</span> 的方差 <span class="tex-math">\sigma^2</span> 已知，若样本容量 <span class="tex-math">n</span> 和置信水平不变，则对不同的观测样本，参数 <span class="tex-math">\mu</span> 的置信区间长度<span class="blank"></span>（填“保持不变”或“会改变”）.</p>
<p><strong>【解答】</strong> 保持不变.</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>设 <span class="tex-math">X_1, \dots, X_n</span> 为来自正态总体 <span class="tex-math">N(\mu, 1)</span> 的简单样本，考虑假设检验问题 <span class="tex-math">H_0:\mu = 0 \leftrightarrow H_1:\mu = 0.5</span>. 如果要求检验犯第一类和第二类错误的概率均不超过 <span class="tex-math">0.05</span>，则样本量 <span class="tex-math">n</span> 至少为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">44</span>.</p>
</dd>
</dl>
</div>

## 二、（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n\;(n \ge 3)</span> 维随机向量 <span class="tex-math">(X_1, X_2, \cdots, X_n)</span> 的密度函数为 <span class="tex-math tex-display">f(x_1, x_2, \cdots, x_n) = 1 + \prod_{i=1}^n x_i, \quad -0.5 \le x_i \le 0.5, \quad i = 1, 2, \cdots, n.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对任意 <span class="tex-math">1 \le k \le n</span>，试求 <span class="tex-math">X_k</span> 的边缘分布.</p>
<p><strong>【解答】</strong> <span class="exam-note">（注：本题每小题 5 分。）</span>对任意 <span class="tex-math">1 \le k \le n</span>，由 <span class="tex-math tex-display">f_k(x_k) = \int_{-1/2}^{1/2}\cdots\int_{-1/2}^{1/2} \left(1 + \prod_{i \ne k} x_i\right)\,\mathrm{d}x_1\cdots\,\mathrm{d}x_{k-1}\,\mathrm{d}x_{k+1}\cdots\,\mathrm{d}x_n = 1, \quad -\frac{1}{2} \le x_k \le \frac{1}{2},</span> <span class="exam-errata">（勘误：被积函数漏乘 <span class="tex-math">x_k</span>，应为 <span class="tex-math">1 + \prod_{i=1}^n x_i = 1 + x_k\prod_{i \ne k} x_i</span>；积分结果仍为 <span class="tex-math">1</span>。）</span></p>
<p>知 <span class="tex-math">X_k \sim U(-1/2, 1/2)</span>，即 <span class="tex-math">X_k</span> 服从区间 <span class="tex-math">(-1/2, 1/2)</span> 上的均匀分布.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>试求概率 <span class="tex-math">\mathrm{P}(X_1 &gt; 0, X_2 &gt; 0, \cdots, X_n &gt; 0)</span>.</p>
<p><strong>【解答】</strong> 由密度函数的基本性质可知 <span class="tex-math tex-display">\begin{align*}
\mathrm{P}(X_1 &gt; 0, X_2 &gt; 0, \cdots, X_n &gt; 0)
&amp;= \int_0^{1/2}\cdots\int_0^{1/2}\left(1 + \prod_{i=1}^n x_i\right)\,\mathrm{d}x_1\cdots\,\mathrm{d}x_n \\
&amp;= \frac{1}{2^n} + \left(\int_0^{1/2} x\,\mathrm{d}x\right)^n = \frac{1}{2^n} + \frac{1}{8^n} = \frac{4^n + 1}{8^n}.
\end{align*}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>对任一整数 <span class="tex-math">2 \le m &lt; n</span>，证明：<span class="tex-math">X_1, \cdots, X_m</span> 相互独立，但 <span class="tex-math">X_1, \cdots, X_n</span> 不相互独立.</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">2 \le m &lt; n</span>，类似 (1) 可知 <span class="tex-math">X_1, X_2, \cdots, X_m</span> 的联合密度函数为 <span class="tex-math tex-display">f_{1,2,\cdots,m}(x_1, x_2, \cdots, x_m) = 1, \quad -\frac{1}{2} \le x_1, x_2, \cdots, x_m \le \frac{1}{2}.</span> 再由 (1) 可知 <span class="tex-math">X_1, X_2, \cdots, X_m</span> 相互独立. 而当 <span class="tex-math">x_1, x_2, \cdots, x_n</span> 均不为 <span class="tex-math">0</span> 时，联合密度函数 <span class="tex-math">f(x_1, x_2, \cdots, x_n) \ne 1</span>，从而知 <span class="tex-math">X_1, X_2, \cdots, X_n</span> 不相互独立.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设随机向量 <span class="tex-math">\bm{X}^{(1)} = (X_1, \cdots, X_m),\; \bm{X}^{(2)} = (X_{m+1}, \cdots, X_n),\; 1 \le m &lt; n</span>. 对给定的常数 <span class="tex-math">-0.5 \le x_{m+1}, \cdots, x_n \le 0.5</span>，证明在条件 <span class="tex-math">\bm{X}^{(2)} = (x_{m+1}, \cdots, x_n)</span> 下，<span class="tex-math">\bm{X}^{(1)}</span> 的条件密度函数 <span class="tex-math">f(x_1, \cdots, x_m \mid x_{m+1}, \cdots, x_n)</span> 与 <span class="tex-math">f(x_1, x_2, \cdots, x_n)</span> 具有相同表达式.</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">f_{m+1,\cdots,n}(x_{m+1}, \cdots, x_n)</span> 为 <span class="tex-math">\bm{X}^{(2)}</span> 的边缘密度函数，则类似于 (3) 中结论可知 <span class="tex-math tex-display">f_{m+1,\cdots,n}(x_{m+1}, \cdots, x_n) = 1, \quad -1/2 \le x_{m+1}, \cdots, x_n \le 1/2.</span> 故由条件密度基本公式 <span class="tex-math tex-display">f(x_1, \cdots, x_m \mid x_{m+1}, \cdots, x_n) = \frac{f(x_1, x_2, \cdots, x_n)}{f_{m+1,\cdots,n}(x_{m+1}, \cdots, x_n)},</span> 可知结论成立.</p>
</dd>
</dl>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<p>设随机变量 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 相互独立且均服从正态分布 <span class="tex-math">\mathcal{N}(0, \sigma^2)</span>. 记随机变量 <span class="tex-math">U = (X^2 + Y^2)/\sigma^2</span> 及 <span class="tex-math">V = |Y|/X</span>. 试求 <span class="tex-math">(U, V)</span> 的联合密度函数，指出 <span class="tex-math">U</span> 和 <span class="tex-math">V</span> 各自服从的具体分布，并证明两者相互独立.</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">Z = |Y|</span>，函数 <span class="tex-math">u = \frac{1}{\sigma^2}(x^2 + z^2),\; v = z/x</span>. 注意到 <span class="tex-math">(x, z) \longmapsto (u, v)</span> 为一一映射，且 Jacobi 行列式为 <span class="tex-math tex-display">J^{-1} = \left|\frac{\partial(u, v)}{\partial(x, z)}\right| = \begin{vmatrix} 2x/\sigma^2 &amp; 2z/\sigma^2 \\ -z/x^2 &amp; 1/x \end{vmatrix} = \frac{2}{\sigma^2}\left(1 + \frac{z^2}{x^2}\right) = \frac{2(1 + v^2)}{\sigma^2}.</span> 由 <span class="tex-math">(X, Z)</span> 的联合密度函数为 <span class="tex-math">f(x, z) = \frac{1}{\pi\sigma^2}\mathrm{e}^{-(x^2 + z^2)/(2\sigma^2)},\; -\infty &lt; x &lt; \infty,\; z &gt; 0</span> 及密度变换公式可知 <span class="tex-math">(U, V)</span> 的联合密度为 <span class="tex-math tex-display">g(u, v) = f(x, z)|J| = \frac{1}{2\pi(1 + v^2)}\mathrm{e}^{-u/2}, \quad u &gt; 0, \; -\infty &lt; v &lt; \infty.</span> <span class="exam-note">（注：变量取值范围不写或写错扣 1 分。）</span>由 <span class="tex-math">g(u, v)</span> 可分离变量知，<span class="tex-math">U</span> 服从参数为 <span class="tex-math">1/2</span> 的指数分布（或自由度为 <span class="tex-math">2</span> 的 <span class="tex-math">\chi^2</span> 分布），<span class="tex-math">V</span> 服从 Cauchy 分布，且两者相互独立.</p>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">X_1, X_2, \cdots, X_n</span> 为来自总体 <span class="tex-math">X</span> 的简单随机样本，且 <span class="tex-math">X</span> 的密度函数为 <span class="tex-math">f(x) = \frac{1}{\sigma}\mathrm{e}^{-(x-\theta)/\sigma}I_{[\theta,\infty)}(x)</span>，其中 <span class="tex-math">\sigma &gt; 0</span> 为一已知的常数，而 <span class="tex-math">\theta</span> 为未知参数.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>试求 <span class="tex-math">\theta</span> 的矩估计 <span class="tex-math">\hat{\theta}</span> 和最大似然估计 <span class="tex-math">\tilde{\theta}</span>.</p>
<p><strong>【解答】</strong> <span class="exam-note">（注：本题每小题 5 分。）</span>由 <span class="tex-math">\mathrm{E}X = \theta + \sigma</span> 可知所求矩估计 <span class="tex-math">\hat{\theta} = \overline{X} - \sigma</span>，其中 <span class="tex-math">\overline{X}</span> 为样本均值. 再由似然函数 <span class="tex-math tex-display">L(\theta) = \frac{1}{\sigma^n}\exp\left\{-\sum_{i=1}^n \frac{x_i - \theta}{\sigma}\right\}I_{[\theta,\infty)}(x_1, x_2, \cdots, x_n)</span> 可知最大似然估计 <span class="tex-math">\tilde{\theta} = X_{(1)} = \min\{X_1, \cdots, X_n\}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>问 <span class="tex-math">\hat{\theta}</span> 和 <span class="tex-math">\tilde{\theta}</span> 是否为 <span class="tex-math">\theta</span> 的无偏估计？若是，请证明之；若否，请修正之.</p>
<p><strong>【解答】</strong> 通过计算知 <span class="tex-math">\mathrm{E}(\hat{\theta}) = \theta</span> 及 <span class="tex-math">\mathrm{E}(\tilde{\theta}) = \theta + \sigma/n</span>，故 <span class="tex-math">\hat{\theta}</span> 是 <span class="tex-math">\theta</span> 的无偏估计，而 <span class="tex-math">\tilde{\theta}</span> 则不是，可修正为 <span class="tex-math">\tilde{\theta}^* = X_{(1)} - \sigma/n</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>试求常数 <span class="tex-math">b</span>，使对任意 <span class="tex-math">x \in \mathbb{R}</span>，均有 <span class="tex-math">\lim\limits_{n\to\infty} \mathrm{P}(\sqrt{n}(\hat{\theta} - \theta)/b \le x) = \Phi(x)</span> 成立，其中 <span class="tex-math">\Phi(x)</span> 为标准正态分布函数.</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">\hat{\theta} = \frac{1}{n}\sum_{i=1}^n (X_i - \sigma)</span> 及独立同分布场合下的中心极限定理可知 <span class="tex-math tex-display">b/\sqrt{n} = \sqrt{\mathrm{Var}(\hat{\theta})} = \sigma/\sqrt{n},</span> 故 <span class="tex-math">b = \sigma</span>.</p>
</dd>
</dl>
</div>

## 五、（12 分）

<div class="exam-body" v-pre>
<p>某种内服药有使病人血压增高的副作用，且血压增高值的分布为 <span class="tex-math">N(22, 84.64)</span>. 现研制出一种新药，通过测试 <span class="tex-math">10</span> 名服用新药病人的血压，发现血压增高的样本均值和样本方差分别为 <span class="tex-math">17.9</span> 和 <span class="tex-math">25.4</span>. 在检验水平 <span class="tex-math">\alpha = 0.05</span> 下，</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>通过比较均值，所测数据能否支持“新药的副作用显著变小”这一结论？</p>
<p><strong>【解答】</strong> <span class="exam-note">（注：本题每小题 6 分。注意 <span class="tex-math">H_0, H_1</span> 的设置（1 分），检验统计量的选取（1 分），数值计算（1 分），分位数的使用（1 分），决策结果（2 分）各步骤是否正确。）</span><span class="tex-math">H_0:\mu \ge \mu_0 = 22</span>（或 <span class="tex-math">\mu = \mu_0</span>）<span class="tex-math">\leftrightarrow H_1:\mu &lt; \mu_0</span>. 由检验统计量 <span class="tex-math tex-display">t = \frac{\bar{x} - \mu_0}{s/\sqrt{n}} = \frac{17.9 - 22}{\sqrt{25.4/10}} = -2.57 &lt; -t_9(0.05) = -1.8331,</span> 故拒绝 <span class="tex-math">H_0</span>，即可以认为新药的副作用显著变小.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>所测数据能否支持“新药的方差显著变小”这一结论？</p>
<p><strong>【解答】</strong> <span class="tex-math">H_0:\sigma^2 \ge \sigma_0^2 = 84.64</span>（或 <span class="tex-math">\sigma^2 = \sigma_0^2</span>）<span class="tex-math">\leftrightarrow H_1:\sigma^2 &lt; \sigma_0^2</span>. 由检验统计量 <span class="tex-math tex-display">\chi^2 = \frac{(n - 1)s^2}{\sigma_0^2} = \frac{9 \times 25.4}{84.64} = 2.7 &lt; \chi_9^2(0.95) = 3.325,</span> 故拒绝 <span class="tex-math">H_0</span>，即可以认为新药的方差显著变小.</p>
</dd>
</dl>
</div>

## 六、（8 分）

<div class="exam-body" v-pre>
<p>英国女作家 Jane Austen (1775–1817) 的作品有 <em>Sense and Sensibility</em>、<em>Pride and Prejudice</em> 和 <em>Emma</em> 等，她哥哥在她去世后主持了遗作 <em>Persuasion</em> 和 <em>Northanger Abbey</em> 两部作品出版. 下面表格收集了 <em>Sense and Sensibility</em>、<em>Emma</em> 和 <em>Persuasion</em> 三部作品前两章中常用代表词的出现频数，根据你所学统计知识，我们能否认为这三部作品在选择这些常用词的习惯没有差异？（检验水平 <span class="tex-math">\alpha = 0.05</span>）</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">单词</th>
<th style="text-align: center;"><em>Sense and Sensibility</em></th>
<th style="text-align: center;"><em>Emma</em></th>
<th style="text-align: center;"><em>Persuasion</em></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">a</td>
<td style="text-align: center;">147</td>
<td style="text-align: center;">186</td>
<td style="text-align: center;">184</td>
</tr>
<tr>
<td style="text-align: center;">an</td>
<td style="text-align: center;">25</td>
<td style="text-align: center;">26</td>
<td style="text-align: center;">40</td>
</tr>
<tr>
<td style="text-align: center;">this</td>
<td style="text-align: center;">32</td>
<td style="text-align: center;">39</td>
<td style="text-align: center;">30</td>
</tr>
<tr>
<td style="text-align: center;">that</td>
<td style="text-align: center;">94</td>
<td style="text-align: center;">105</td>
<td style="text-align: center;">59</td>
</tr>
</tbody>
</table>
</div>
<p><strong>【解答】</strong> 齐次性检验. 原假设 <span class="tex-math">H_0</span>：这三部作品在选择这些常用词的习惯没有差异. 检验统计量为 <span class="tex-math tex-display">\chi^2 = \sum_{i=1}^4 \sum_{j=1}^3 \frac{(n_{ij} - n_{i\cdot}n_{\cdot j}/n)^2}{n_{i\cdot}n_{\cdot j}/n}.</span> 在原假设成立条件下，该统计量的极限分布是自由度为 <span class="tex-math">(4 - 1) \times (3 - 1) = 6</span> 的卡方分布. 代入数据计算可得 <span class="tex-math tex-display">\chi^2 = 19.722 &gt; \chi_{0.05}^2(6) = 12.592,</span> 故在 <span class="tex-math">\alpha = 0.05</span> 下，我们可以拒绝原假设，即认为这三部作品在选择常用词的习惯上有显著差异.</p>
<p><strong>附录</strong>标准正态分布函数：<span class="tex-math">\Phi(1.645) = 0.95,\; \Phi(1.96) = 0.975</span></p>
<p>上分位数：<span class="tex-math">t_9(0.025) = 2.2622,\; t_9(0.05) = 1.8331,</span></p>
<p><span class="tex-math">\chi_6^2(0.05) = 12.592,\; \chi_6^2(0.95) = 1.635,\; \chi_9^2(0.05) = 16.919,\; \chi_9^2(0.95) = 3.325.</span></p>
</div>
