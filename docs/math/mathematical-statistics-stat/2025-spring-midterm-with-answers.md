---
title: "2025 年春季学期数理统计期中试卷及参考解答"
---

# 2025 年春季学期数理统计期中试卷及参考解答

<div class="exam-links">

[试题](/math/mathematical-statistics-stat/2025-spring-midterm) / [答案](/math/mathematical-statistics-stat/2025-spring-midterm-answers) / **试题+答案** · [下载 PDF（206 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-statistics-stat/pdf/2025-spring-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-statistics-stat/latex/2025-spring-midterm/2025-spring-midterm.tex)

</div>

## 一、填空选择题（每空 2 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>设 <span class="tex-math">X_1, X_2, \dots, X_n, X_{n+1}</span> 为来自同一正态总体的一组简单随机样本，且记 <span class="tex-math">\overline{X} = \frac{1}{n}\sum_{i=1}^{n} X_i</span> 及 <span class="tex-math">S^2 = \frac{1}{n-1}\sum_{i=1}^{n} (X_i - \overline{X})^2</span>．若统计量 <span class="tex-math">c_n(X_{n+1} - \overline{X})/S</span> 服从 <span class="tex-math">t</span> 分布，则常数 <span class="tex-math">c_n = \underline{\hspace{2cm}}</span>，<span class="tex-math">t</span> 分布的自由度为 <span class="blank"></span>，且与 <span class="tex-math">\sum_{i=1}^{n+1} X_i</span> 的相关系数为 <span class="blank"></span>．</p>
<p><strong>【解答】</strong> 答案：<span class="tex-math">\sqrt{\dfrac{n}{n+1}}</span>；<span class="tex-math">n-1</span>；<span class="tex-math">0</span>．<span class="exam-note">（注：因 <span class="tex-math">t</span> 分布对称，参考解答写为 <span class="tex-math">(\pm)\sqrt{\frac{n}{n+1}}</span>；<span class="tex-math">n-1</span>；<span class="tex-math">0</span>，即取负号亦成立。）</span></p>
<p>首先对于正态分布，<span class="tex-math">\overline{X}</span> 与 <span class="tex-math">S^2</span> 是独立的，这说明了 <span class="tex-math">t</span> 分布的分子分母的独立性．<span class="exam-note">（注：同时 <span class="tex-math">X_{n+1}</span> 与 <span class="tex-math">(X_1,\dots,X_n)</span> 独立，故 <span class="tex-math">X_{n+1}-\overline{X}</span> 与 <span class="tex-math">S^2</span> 独立。）</span></p>
<p>由 <span class="tex-math">t</span> 分布的定义： <span class="tex-math tex-display">\begin{equation*}
t_{n-1} = \frac{N(0,1)}{\sqrt{\dfrac{\chi^2(n-1)}{n-1}}} \tag{1}
\end{equation*}</span> 再有 <span class="tex-math tex-display">\begin{align*}
\frac{(n-1)S^2}{\sigma^2} &amp;\sim \chi^2(n-1) \qquad\text{(2)} \\
X_{n+1} - \overline{X} \sim N(\mu, \sigma^2) - N\!\left(\mu, \frac{\sigma^2}{n}\right) &amp;= N\!\left(0, \frac{n+1}{n}\sigma^2\right) \qquad\text{(3)}
\end{align*}</span> (3) 式来自两个变量的独立性．则 <span class="tex-math tex-display">\begin{equation*}
\sqrt{\frac{n}{n+1}}\,(X_{n+1} - \overline{X})/S \sim t_{n-1} \tag{4}
\end{equation*}</span> 特别的，正负号来自 <span class="tex-math">t</span> 分布是对称的（没有负号也没算错）．</p>
<p>数理统计涉及独立性的几乎只有 Basu 定理一个，猜测它们独立，即相关系数为 <span class="tex-math">0</span>．把 <span class="tex-math">(X_1, \dots, X_{n+1})</span> 视为样本，则由于指数族的性质，关于 <span class="tex-math">\lambda</span> <span class="exam-errata">（勘误：原文参数记号误写为 <span class="tex-math">\lambda</span>，固定 <span class="tex-math">\sigma^2</span> 时应为正态总体均值 <span class="tex-math">\mu</span>）</span> 有充分完全统计量 <span class="tex-math">T = \sum_{i=1}^{n+1} X_i</span>．我们不考虑常数部分，则 <span class="tex-math tex-display">\begin{equation*}
\frac{(X_{n+1}) - (\overline{X})}{S} = \frac{(X_{n+1} - \mu) - (\overline{X} - \mu)}{S} \tag{5}
\end{equation*}</span> 是与 <span class="tex-math">\mu</span> 无关的统计量（即辅助量），因此由 Basu 定理它们独立，进而相关系数为 <span class="tex-math">0</span>．</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>设统计量 <span class="tex-math">\hat{\theta}</span> 为总体参数 <span class="tex-math">\theta</span> 的一个点估计，下列说法一般不成立的是（）</p>
<dl class="exam-list">
<dt><span>（A）</span></dt>
<dd>
<p>若 <span class="tex-math">\hat{\theta}</span> 为 <span class="tex-math">\theta</span> 的矩估计，则 <span class="tex-math">\hat{\theta}^2</span> 为 <span class="tex-math">\theta^2</span> 的矩估计</p>
</dd>
<dt><span>（B）</span></dt>
<dd>
<p>若 <span class="tex-math">\hat{\theta}</span> 为 <span class="tex-math">\theta</span> 的最大似然估计，则 <span class="tex-math">\hat{\theta}^2</span> 为 <span class="tex-math">\theta^2</span> 的最大似然估计</p>
</dd>
<dt><span>（C）</span></dt>
<dd>
<p>若 <span class="tex-math">\hat{\theta}</span> 为 <span class="tex-math">\theta</span> 的无偏估计，则 <span class="tex-math">\hat{\theta}^2</span> 为 <span class="tex-math">\theta^2</span> 的无偏估计</p>
</dd>
<dt><span>（D）</span></dt>
<dd>
<p>若 <span class="tex-math">\hat{\theta}</span> 为 <span class="tex-math">\theta</span> 的相合估计，则 <span class="tex-math">\hat{\theta}^2</span> 为 <span class="tex-math">\theta^2</span> 的相合估计</p>
</dd>
</dl>
<p><strong>【解答】</strong> 答案：C．</p>
<p>一般一个随机变量的二阶矩不等于其一阶矩的平方，因此 C 错误．</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>如果极小充分统计量存在，那么充分完全统计量必是极小充分统计量，但是极小充分统计量不一定是完全的．这种说法（）</p>
<p>（A）正确 （B）错误</p>
<p><strong>【解答】</strong> 答案：A．</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>设 <span class="tex-math">X_1, \dots, X_n</span> 为来自于正态总体 <span class="tex-math">N(\mu, 1)</span> 的简单随机样本，若要求参数 <span class="tex-math">\mu</span> 的置信系数为 <span class="tex-math">95\%</span> 的置信区间长度不超过 <span class="tex-math">1</span>，则至少需要抽取的样本量 <span class="tex-math">n</span> 为（）</p>
<p>（A）<span class="tex-math">14</span> （B）<span class="tex-math">16</span> （C）<span class="tex-math">18</span> （D）<span class="tex-math">20</span></p>
<p><strong>【解答】</strong> 答案：B．</p>
<p>注意方差已知，则置信区间为 <span class="tex-math">\left[\overline{X} - \dfrac{\sigma}{\sqrt{n}} u_{\frac{\alpha}{2}},\, \overline{X} + \dfrac{\sigma}{\sqrt{n}} u_{\frac{\alpha}{2}}\right]</span>，代入数值 <span class="tex-math">\sigma = 1</span> 即可．<span class="exam-note">（注：区间长度 <span class="tex-math">\frac{2u_{0.025}}{\sqrt{n}} = \frac{3.92}{\sqrt{n}} \le 1 \implies n \ge 15.3664</span>，故至少取 <span class="tex-math">n = 16</span>。）</span></p>
</dd>
<dt><span>（5）</span></dt>
<dd>
<p>在给定一组样本值和先验下，采用后验期望作为感兴趣参数 <span class="tex-math">\theta</span> 的估计，得到估计值 <span class="tex-math">\hat{\theta} = 5</span>．下述说法正确的是（）<span class="exam-errata">（勘误：原文题干为 <span class="tex-math">\hat{\theta} = 5</span>，选项（A）–（D）均为 <span class="tex-math">1.5</span>，两者数值不一致，疑为排印笔误）</span></p>
<dl class="exam-list">
<dt><span>（A）</span></dt>
<dd>
<p>在重复抽取样本意义下 <span class="tex-math">\theta</span> 的无偏估计值为 <span class="tex-math">1.5</span></p>
</dd>
<dt><span>（B）</span></dt>
<dd>
<p><span class="tex-math">\hat{\theta} = 1.5</span> 是 <span class="tex-math">\theta</span> 的有效估计</p>
</dd>
<dt><span>（C）</span></dt>
<dd>
<p>估计值 <span class="tex-math">1.5</span> 是最小后验均方误差估计</p>
</dd>
<dt><span>（D）</span></dt>
<dd>
<p>估计值 <span class="tex-math">1.5</span> 是 <span class="tex-math">\theta</span> 的相合估计</p>
</dd>
</dl>
<p><strong>【解答】</strong> 答案：C．</p>
</dd>
</dl>
</div>

## 二、（16 分）

<div class="exam-body" v-pre>
<p>随机调查了某保险公司 <span class="tex-math">n</span> 个独立的车险索赔额 <span class="tex-math">X_1, \dots, X_n</span>（单位：千元），得到如下样本直方图和正态 Q–Q 图．据此回答：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/mathematical-statistics-stat/2025-spring-midterm-with-answers-img-01.png" alt="图 1" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>该样本来自的总体分布有何特点？可以选择什么分布作为总体分布？给出理由．</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>试选择合适的参数统计模型，并讨论参数的充分完全统计量．</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）总体分布为单峰且峰偏左（右偏分布），且正态 Q–Q 图在第一象限对角线 <span class="tex-math">y = x</span> 的下方<span class="exam-errata">（勘误：由图可见，正态 Q–Q 图中样本点整体呈上凹弯曲，在右端（第一象限）位于参考直线（并非 <span class="tex-math">y = x</span>）的上方而非下方）</span>；我们可以选择 <span class="tex-math">\Gamma</span> 分布、卡方分布（也是一种 <span class="tex-math">\Gamma</span> 分布）等符合要求的分布．</p>
<p>（2）以总体分布为 <span class="tex-math">\Gamma</span> 分布：<span class="tex-math">X \sim \Gamma(\alpha, \beta)</span> 为例．</p>
<p>样本 <span class="tex-math">(X_1, \dots, X_n)</span> 有联合密度： <span class="tex-math tex-display">\begin{equation*}
f(\vec{x}; \alpha, \beta) = \frac{\beta^{n\alpha}}{\Gamma(\alpha)^n} \prod_{i=1}^{n} x_i^{\alpha-1} \mathrm{e}^{-\beta \sum_{i=1}^{n} x_i} \tag{6}
\end{equation*}</span> 把密度写成指数族的形式： <span class="tex-math tex-display">\begin{equation*}
f(\vec{x}; \alpha, \beta) = \frac{\beta^{n\alpha}}{\Gamma(\alpha)^n} \mathrm{e}^{(\alpha-1)\sum_{i=1}^{n} \ln(x_i) - \beta \sum_{i=1}^{n} x_i} \tag{7}
\end{equation*}</span> 自然参数分别为 <span class="tex-math">\alpha - 1,\ \beta</span><span class="exam-errata">（勘误：若对应充分完全统计量取 <span class="tex-math">\bigl(\sum_{i=1}^n \ln(X_i), \sum_{i=1}^n X_i\bigr)</span>，则第二个自然参数应为 <span class="tex-math">-\beta</span>）</span>，自然空间显然有内点，同时由因子分解定理<span class="exam-note">（注：因子分解定理给出充分性；完全性由满秩指数族定理（自然参数空间含内点）得出）</span>，有充分完全统计量 <span class="tex-math tex-display">T = \left(\sum_{i=1}^{n} \ln(X_i),\ \sum_{i=1}^{n} X_i\right).</span> 特别的，若选择了卡方分布，则充分完全统计量为 <span class="tex-math">T = \sum_{i=1}^{n} \ln(X_i)</span>．<span class="exam-note">（注：此处将卡方分布自由度视为连续正实参数，则自然参数空间含内点；若自由度仅取正整数，需另行验证完全性。）</span></p>
</div>

## 三、（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">X_1, \dots, X_n</span> 为来自均匀总体 <span class="tex-math">U(\theta, \theta + 1)</span> 的简单样本，其中 <span class="tex-math">\theta \in \mathbb{R}</span> 为未知参数．试：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>证明 <span class="tex-math">T = \bigl(X_{(1)}, X_{(n)}\bigr)</span> 为 <span class="tex-math">\theta</span> 的极小充分统计量但不是完全统计量．</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>求 <span class="tex-math">\theta</span> 的最大似然估计，并讨论其相合性．</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）首先要利用因子分解定理证明 <span class="tex-math">\bigl(X_{(1)}, X_{(n)}\bigr)</span> 是充分统计量．</p>
<p>样本联合密度： <span class="tex-math tex-display">\begin{equation*}
f(\vec{x}; \theta) = \mathbb{I}_{\theta &lt; X_{(1)} &lt; X_{(n)} &lt; \theta + 1} \tag{8}
\end{equation*}</span> <span class="exam-note">（注：此处默认 <span class="tex-math">n \ge 2</span>，且严格按样本实现值记号应写为 <span class="tex-math">\mathbb{I}_{\theta &lt; x_{(1)} &lt; x_{(n)} &lt; \theta + 1}</span>。）</span> 则 <span class="tex-math">h(\bm{X}) = 1</span>，<span class="tex-math">g\bigl(X_{(1)}, X_{(n)}; \theta\bigr) = \mathbb{I}_{\theta &lt; X_{(1)} &lt; X_{(n)} &lt; \theta + 1}</span>．由因子分解定理可以知道 <span class="tex-math">\bigl(X_{(1)}, X_{(n)}\bigr)</span> 是充分统计量．</p>
<p>下面再取相同总体中的 <span class="tex-math">n</span> 个样本 <span class="tex-math">(Y_1, \dots, Y_n)</span>，构造似然比： <span class="tex-math tex-display">\begin{align*}
\frac{f(\vec{x}; \theta)}{f(\vec{y}; \theta)} = C(\vec{x}, \vec{y})
&amp;\iff \frac{\mathbb{I}_{\theta &lt; X_{(1)} &lt; X_{(n)} &lt; \theta + 1}}{\mathbb{I}_{\theta &lt; Y_{(1)} &lt; Y_{(n)} &lt; \theta + 1}} = C(\vec{x}, \vec{y}) \\
&amp;\iff \bigl(X_{(1)}, X_{(n)}\bigr) = \bigl(Y_{(1)}, Y_{(n)}\bigr) \tag{9}
\end{align*}</span> 其中 <span class="tex-math">C(\vec{x}, \vec{y})</span> 表示仅与 <span class="tex-math">\vec{x}, \vec{y}</span> 有关的常数，这就说明了 <span class="tex-math">\bigl(X_{(1)}, X_{(n)}\bigr)</span> 是极小充分统计量．</p>
<p>下面通过充分统计量来构造辅助量（与 <span class="tex-math">\theta</span> 无关的统计量）来说明 <span class="tex-math">T = \bigl(X_{(1)}, X_{(n)}\bigr)</span> 不是完全统计量．</p>
<p>设 <span class="tex-math">Z_i = X_i - \theta \sim U(0,1)</span>，则 <span class="tex-math tex-display">Z_{(n)} - Z_{(1)} = \bigl((X_{(n)} - \theta) - (X_{(1)} - \theta)\bigr) \sim \beta(n-1, 2)</span> 与 <span class="tex-math">\theta</span> 无关．上面的结论来自 <span class="tex-math">U(0,1)</span> 的极差分布为 <span class="tex-math">\beta(n-1, 2)</span>．</p>
<p>取 <span class="tex-math">a, b</span> 使得 <span class="tex-math tex-display">P(Z_{(n)} - Z_{(1)} &gt; a) = P(Z_{(n)} - Z_{(1)} &lt; b) &gt; 0,</span> 再取 <span class="tex-math tex-display">\varphi(x) = \begin{cases}
1, &amp; x &gt; a,\\
1, &amp; x &lt; b,\\
0, &amp; \text{其他},
\end{cases}</span> 则 <span class="tex-math">\mathbb{E}[\varphi(T)] = 0</span> 但是 <span class="tex-math">\varphi(T)</span> 显然不处处为 <span class="tex-math">0</span>，<span class="exam-errata">（勘误：第二分段应为 <span class="tex-math">-1</span> 而非 <span class="tex-math">1</span>，且需取 <span class="tex-math">0 &lt; b &lt; a &lt; 1</span> 使两区间不重叠，并将 <span class="tex-math">\varphi(T)</span> 理解为 <span class="tex-math">\varphi(X_{(n)} - X_{(1)})</span>（同时结论要求 <span class="tex-math">n \ge 2</span>））</span>则 <span class="tex-math">T</span> 不是完全统计量．</p>
<p><strong>RK</strong>：对于二元的充分统计量要说明其不是完全的，往往通过相减和相除构造辅助量，再取如 <span class="tex-math">\varphi</span> 这样的函数进行说明．</p>
<p>（2）接下来求 <span class="tex-math">\theta</span> 的最大似然估计．由式 (8) 可以看出 <span class="tex-math tex-display">\begin{equation*}
f(\vec{x}; \theta) = \begin{cases}
1, &amp; X_{(n)} - 1 &lt; \theta &lt; X_{(1)},\\
0, &amp; \text{其他}.
\end{cases} \tag{10}
\end{equation*}</span> 则 <span class="tex-math">\theta</span> 的最大似然估计 <span class="tex-math">\hat{\theta}_{\mathrm{MLE}}</span> 为 <span class="tex-math">\bigl(X_{(n)} - 1, X_{(1)}\bigr)</span> 中的任何值．</p>
<p>下面利用 Markov 不等式证明其弱相合性．只需说明 <span class="tex-math">t X_{(1)} + (1-t)(X_{(n)} - 1)</span> 对于 <span class="tex-math">\theta</span> 的相合性即可，其中 <span class="tex-math">0 &lt; t &lt; 1</span><span class="exam-note">（注：即使 <span class="tex-math">t</span> 依赖样本，因 <span class="tex-math">X_{(n)}-1 &lt; \hat{\theta}_{\mathrm{MLE}} &lt; X_{(1)}</span>，亦有 <span class="tex-math">|\hat{\theta}_{\mathrm{MLE}} - \theta| \le (X_{(1)} - \theta) + (\theta + 1 - X_{(n)})</span>，同样可证相合性）</span>： <span class="tex-math tex-display">\begin{align*}
P\bigl(\bigl|t X_{(1)} + (1-t)(X_{(n)} - 1) - \theta\bigr| \ge \varepsilon\bigr)
&amp;\le \frac{\mathbb{E}\bigl[\bigl|t X_{(1)} + (1-t)(X_{(n)} - 1) - \theta\bigr|\bigr]}{\varepsilon} \\
&amp;\le \frac{\mathbb{E}\bigl[|t X_{(1)} - t\theta|\bigr] + \mathbb{E}\bigl[|(1-t)(X_{(n)} - 1) - (1-t)\theta|\bigr]}{\varepsilon}.
\end{align*}</span> 而 <span class="tex-math tex-display">\begin{align*}
X_{(1)} - \theta &amp;\sim \beta(1, n), \qquad\text{(11)} \\
X_{(n)} - \theta &amp;\sim \beta(n, 1). \qquad\text{(12)}
\end{align*}</span> 则 <span class="tex-math">\mathbb{E}[X_{(1)}] = \theta + \frac{1}{n+1}</span>，<span class="tex-math">\mathbb{E}[X_{(n)}] = \theta + \frac{n}{n+1}</span>．注意关系 <span class="tex-math">\theta &lt; X_{(1)} &lt; X_{(n)} &lt; \theta + 1</span>，代入 Markov 不等式后令 <span class="tex-math">n \to \infty</span> 即证弱收敛．<span class="exam-note">（注：即上界等于 <span class="tex-math">\frac{1}{(n+1)\varepsilon} \to 0</span>。）</span></p>
</div>

## 四、（25 分）

<div class="exam-body" v-pre>
<p>某厂生产的产品分为三个质量等级（<span class="tex-math">X = 1, 2, 3</span>），各等级产品的分布如下：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">X</span></th>
<th style="text-align: center;"><span class="tex-math">1</span></th>
<th style="text-align: center;"><span class="tex-math">2</span></th>
<th style="text-align: center;"><span class="tex-math">3</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">P</span></td>
<td style="text-align: center;"><span class="tex-math">\theta</span></td>
<td style="text-align: center;"><span class="tex-math">2\theta</span></td>
<td style="text-align: center;"><span class="tex-math">1 - 3\theta</span></td>
</tr>
</tbody>
</table>
</div>
<p>其中 <span class="tex-math">\theta \in (0, 1/3)</span> 未知．为了解该厂产品的质量分布情况，从该厂产品中随机有放回抽取 <span class="tex-math">20</span> 件产品检测后发现一等品有 <span class="tex-math">5</span> 件，二等品有 <span class="tex-math">7</span> 件，三等品有 <span class="tex-math">8</span> 件．试：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求 <span class="tex-math">\theta</span> 的矩估计和最大似然估计量，是否都为无偏估计？给出估计值．</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>求 <span class="tex-math">\theta</span> 的最小方差无偏估计量，其方差是否达到了 Cramér–Rao 下界？</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）<span class="tex-math">\mathbb{E}[X] = 3 - 4\theta</span>，则 <span class="tex-math">\theta</span> 的矩估计为 <span class="tex-math">\hat{\theta}_M = \dfrac{3 - \overline{X}}{4}</span>，它自然是无偏的（因为就是拿期望算出来的）．</p>
<p>记 <span class="tex-math">n_k = \sum_{i=1}^{n} \mathbb{I}_{X_i = k}</span>，则 <span class="tex-math">(X_1, \dots, X_n)</span> 有联合密度： <span class="tex-math tex-display">f(\vec{x}; \theta) = \theta^{n_1} (2\theta)^{n_2} (1 - 3\theta)^{n_3}.</span> 则 <span class="tex-math tex-display">\begin{align*}
\ln f(\vec{x}; \theta) &amp;= n_1 \ln\theta + n_2 \ln(2\theta) + n_3 \ln(1 - 3\theta) \qquad\text{(13)} \\
\frac{\partial \ln f(\vec{x}; \theta)}{\partial \theta} &amp;= \frac{n_1}{\theta} + \frac{n_2}{\theta} - \frac{3n_3}{1 - 3\theta} = 0 \qquad\text{(14)}
\end{align*}</span> 有 <span class="tex-math tex-display">\hat{\theta}_{\mathrm{MLE}} = \frac{n - n_3}{3n}.</span> 又 <span class="tex-math">n_3 \sim B(n, 1 - 3\theta)</span>，则 <span class="tex-math tex-display">\mathbb{E}[\hat{\theta}_{\mathrm{MLE}}] = \frac{1}{3} - \frac{\mathbb{E}[n_3]}{3n} = \frac{1}{3} - \frac{n(1 - 3\theta)}{3n} = \theta,</span> 即 <span class="tex-math">\hat{\theta}_{\mathrm{MLE}}</span> 为无偏估计．代入数值有 <span class="tex-math">\hat{\theta}_M = 0.2125</span>，<span class="tex-math">\hat{\theta}_{\mathrm{MLE}} = 0.2</span>．</p>
<p>（2）化为自然指数族的形式： <span class="tex-math tex-display">\begin{align*}
f(\vec{x}; \theta) &amp;= \mathrm{e}^{n_2 \ln 2} \mathrm{e}^{n_1 \ln\theta + n_2 \ln\theta + n_3 \ln(1 - 3\theta)} \qquad\text{(15)} \\
&amp;= \mathrm{e}^{n_2 \ln 2} \mathrm{e}^{\ln\theta} \mathrm{e}^{n_3 \ln\!\left(\frac{1 - 3\theta}{\theta}\right)} \qquad\text{(16)}
\end{align*}</span> 其中 <span class="tex-math">h(\bm{X}) = \mathrm{e}^{n_2 \ln 2}</span>，<span class="tex-math">C(\theta) = \mathrm{e}^{\ln\theta} = \theta</span>，<span class="exam-errata">（勘误：由 <span class="tex-math">n_1 + n_2 = n - n_3</span>，式 (16) 中间因子应为 <span class="tex-math">\mathrm{e}^{n\ln\theta}</span>，故 <span class="tex-math">C(\theta) = \mathrm{e}^{n\ln\theta} = \theta^n</span>）</span>自然参数为 <span class="tex-math">\ln\!\left(\dfrac{1 - 3\theta}{\theta}\right)</span>．</p>
<p>又 <span class="tex-math">\theta \in \left(0, \frac{1}{3}\right)</span>，则自然参数空间有内点，且由因子分解定理<span class="exam-note">（注：同第二题，完全性由满秩指数族定理得出）</span>，<span class="tex-math">T = n_3</span> 为 <span class="tex-math">\theta</span> 的充分完全统计量．同时注意到 <span class="tex-math">\hat{\theta}_{\mathrm{MLE}}</span> 无偏且为充分完全统计量的函数，它也就是 <span class="tex-math">\theta</span> 的 UMVUE．</p>
<p>注意 UMVUE 能达到 C–R 下界 <span class="tex-math">\iff</span> 分布为单参数指数族且 UMVUE 为充分完全统计量 <span class="tex-math">T(\vec{x})</span> 的线性函数．所以本题的 UMVUE 能达到 C–R 下界．</p>
<p>下面额外给出数值验证： <span class="tex-math tex-display">\begin{equation*}
\operatorname{Var}(\hat{\theta}_{\mathrm{MLE}}) = \frac{\operatorname{Var}(n_3)}{9n^2} = \frac{3n\theta(1 - 3\theta)}{9n^2} = \frac{\theta(1 - 3\theta)}{3n}, \tag{17}
\end{equation*}</span> <span class="tex-math">n</span> 个样本的 Fisher 信息量： <span class="tex-math tex-display">\begin{align*}
I(\theta) &amp;= -\mathbb{E}\!\left[\frac{\partial^2}{\partial \theta^2} \ln f(\vec{x}; \theta)\right] \\
&amp;= -\mathbb{E}\!\left[-\frac{n_1}{\theta^2} - \frac{n_2}{\theta^2} - \frac{9n_3}{(1 - 3\theta)^2}\right] \tag{18} \\
&amp;= \frac{3n}{\theta(1 - 3\theta)}.
\end{align*}</span> 对于 <span class="tex-math">\theta</span> 和 <span class="tex-math">n</span> 个样本的 Fisher 信息量 <span class="tex-math">I(\theta)</span>，其 C–R 下界为 <span class="tex-math tex-display">\frac{1}{I(\theta)} = \frac{\theta(1 - 3\theta)}{3n}.</span> 这就说明了 UMVUE 的方差能达到 C–R 下界．</p>
<p><strong>RK</strong>：对于 <span class="tex-math">n</span> 个样本的 Fisher 信息量 <span class="tex-math">I(\theta)</span>，<span class="tex-math">g(\theta)</span> 的 C–R 下界为 <span class="tex-math">\dfrac{[g'(\theta)]^2}{I(\theta)}</span>；对于单个样本（总体）的 Fisher 信息量 <span class="tex-math">\widetilde{I(\theta)}</span>，<span class="tex-math">g(\theta)</span> 的 C–R 下界为 <span class="tex-math">\dfrac{[g'(\theta)]^2}{n I(\theta)}</span><span class="exam-errata">（勘误：分母中的 <span class="tex-math">I(\theta)</span> 应为单样本 Fisher 信息量 <span class="tex-math">\widetilde{I(\theta)}</span>）</span>．这实际上是因为 <span class="tex-math">I(\theta)</span> 是 <span class="tex-math">\widetilde{I(\theta)}</span> 的 <span class="tex-math">n</span> 倍，另外对于 Fisher 信息阵仍有相同的规律．</p>
</div>

## 五、（25 分）

<div class="exam-body" v-pre>
<p>调查发现人们每天使用手机的时间（单位：分钟）服从正态分布 <span class="tex-math">N(\mu, \sigma^2)</span>，其中 <span class="tex-math">\mu \in \mathbb{R}, \sigma^2 &gt; 0</span> 为未知参数．现随机调查了 <span class="tex-math">25</span> 个人每天使用手机时间，得到样本均值 <span class="tex-math">\overline{x} = 180</span> 分钟，样本标准差 <span class="tex-math">s = 20</span> 分钟．若取先验分布为 <span class="tex-math">\pi(\mu, \sigma^2) \propto \sigma^{-2}</span>．试：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求 <span class="tex-math">\sigma^2</span> 的边际后验分布，并给出 <span class="tex-math">\sigma^2</span> 的后验期望估计值．</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>求一个人每天平均使用手机时长 <span class="tex-math">\mu</span> 的 <span class="tex-math">95\%</span> 置信区间和可信区间，两者的解释有何不同？</p>
</dd>
</dl>
<p>附表：上分位数 <span class="tex-math">u_{0.025} = 1.960</span>，<span class="tex-math">u_{0.05} = 1.645</span>，<span class="tex-math">t_{24}(0.025) = 2.06</span>，<span class="tex-math">t_{24}(0.05) = 1.71</span>．</p>
<p>伽马分布、逆伽马分布与 <span class="tex-math">t</span> 分布概率密度函数： <span class="tex-math tex-display">\begin{align*}
\mathrm{Ga}(\alpha, \beta) &amp;: f(x) = \frac{\beta^\alpha}{\Gamma(\alpha)} x^{\alpha-1} \mathrm{e}^{-\beta x}, \quad \alpha, \beta, x &gt; 0. \\
\mathrm{Inv\,Ga}(\alpha, \beta) &amp;: f(x) = \frac{\beta^\alpha}{\Gamma(\alpha)} x^{-\alpha-1} \mathrm{e}^{-\frac{\beta}{x}}, \quad \alpha, \beta, x &gt; 0. \\
t_n &amp;: f(x) = \frac{\Gamma\!\left(\dfrac{n+1}{2}\right)}{\Gamma\!\left(\dfrac{n}{2}\right)\sqrt{n\pi}} \left(1 + \frac{x^2}{n}\right)^{-(n+1)/2}, \quad -\infty &lt; x &lt; \infty.
\end{align*}</span></p>
<p><strong>【解答】</strong> （1）先解释一下 <span class="tex-math">\pi(\mu, \sigma^2) \propto \sigma^{-2}</span> 的含义，它表示先验分布与 <span class="tex-math">\mu</span> 成常数倍的关系，但不意味着先验分布给出的只有 <span class="tex-math">\sigma</span> 的信息，因此按照这个先验分布算出来的后验分布是 <span class="tex-math">\mu</span> 与 <span class="tex-math">\sigma</span> 的联合分布，如果要求某一个参数的分布还需要对另一个参数进行积分．</p>
<p>样本联合密度为： <span class="tex-math tex-display">\begin{equation*}
f(\vec{x}; \mu, \sigma^2) = (2\pi\sigma^2)^{-\frac{n}{2}} \mathrm{e}^{-\frac{\sum_{i=1}^{n}(x_i - \mu)^2}{2\sigma^2}} \tag{19}
\end{equation*}</span> 后验联合密度为： <span class="tex-math tex-display">\begin{equation*}
\pi(\mu, \sigma^2 \mid \vec{x}) \propto f(\vec{x}; \mu, \sigma^2) \cdot \pi(\mu, \sigma^2) \propto (\sigma^2)^{-\frac{n}{2}-1} \mathrm{e}^{-\frac{\sum(x_i - \overline{X})^2 + n(\overline{X} - \mu)^2}{2\sigma^2}} \tag{20}
\end{equation*}</span> 其中用到了 <span class="tex-math tex-display">\sum_{i=1}^{n} (x_i - \mu)^2 = \sum_{i=1}^{n} (x_i - \overline{X})^2 + n(\overline{X} - \mu)^2.</span> 接下来对参数 <span class="tex-math">\mu</span> 做积分来得到 <span class="tex-math">\sigma^2</span> 的后验密度： <span class="tex-math tex-display">\begin{align*}
\pi(\sigma^2 \mid \vec{x}) &amp;= \int_{-\infty}^{+\infty} \pi(\mu, \sigma^2 \mid \vec{x}) \,\mathrm{d}\mu \\
&amp;= (\sigma^2)^{-\frac{n}{2}-1} \mathrm{e}^{-\frac{\sum_{i=1}^{n}(x_i - \overline{X})^2}{2\sigma^2}} \int_{-\infty}^{+\infty} \mathrm{e}^{-\frac{n(\overline{X} - \mu)^2}{2\sigma^2}} \,\mathrm{d}\mu \tag{21} \\
&amp;= (\sigma^2)^{-\frac{n}{2}-\frac{1}{2}} \mathrm{e}^{-\frac{\sum_{i=1}^{n}(x_i - \overline{X})^2}{2\sigma^2}}
\end{align*}</span> <span class="exam-errata">（勘误：第 2、3 个等号略去了归一化常数，严格应写为 <span class="tex-math">\propto</span>。）</span></p>
<p>式 (26)<span class="exam-errata">（勘误：原文误引为“式 (26)”，实际指上式 (21) 右端的积分）</span>来自 <span class="tex-math">N\!\left(\overline{X}, \dfrac{\sigma^2}{n}\right)</span> 的密度的积分为 <span class="tex-math">1</span>，即 <span class="tex-math tex-display">\int_{-\infty}^{+\infty} \mathrm{e}^{-\frac{n(\overline{X} - \mu)^2}{2\sigma^2}} \,\mathrm{d}\mu = \left(\frac{2\pi\sigma^2}{n}\right)^{\frac{1}{2}}.</span> 则 <span class="tex-math tex-display">\sigma^2 \mid \vec{x} \sim \Gamma^{-1}\!\left(-\frac{n}{2} + \frac{1}{2},\ \frac{\sum(x_i - \overline{X})^2}{2}\right)</span> <span class="exam-errata">（勘误：由 <span class="tex-math">(\sigma^2)^{-\frac{n}{2}-\frac{1}{2}} = (\sigma^2)^{-\alpha-1}</span> 得第一参数应为 <span class="tex-math">\alpha = \frac{n}{2} - \frac{1}{2} = \frac{n-1}{2}</span>（而非 <span class="tex-math">-\frac{n}{2} + \frac{1}{2}</span>），代入 <span class="tex-math">n = 25, s = 20</span> 得 <span class="tex-math">\sigma^2 \mid \vec{x} \sim \mathrm{Inv\,Ga}(12, 4800)</span>。）</span></p>
<p>最后 <span class="tex-math tex-display">\hat{\sigma}^2_E = \frac{\sum_{i=1}^{n}(x_i - \overline{X})^2}{2\left(-\frac{n}{2} - \frac{1}{2}\right)} = 480</span> <span class="exam-errata">（勘误：逆伽马分布 <span class="tex-math">\mathrm{Inv\,Ga}(\alpha, \beta)</span> 的期望为 <span class="tex-math">\frac{\beta}{\alpha - 1}</span>（<span class="tex-math">\alpha &gt; 1</span>），故应为 <span class="tex-math">\hat{\sigma}^2_E = \frac{(n-1)s^2}{n - 3} = \frac{24 \times 400}{22} = \frac{4800}{11} \approx 436.36</span>（原文分母符号及数值均有误）。）</span></p>
<p><strong>RK</strong>：在矩存在的条件下有 <span class="tex-math tex-display">\begin{align*}
X \sim \Gamma(\alpha, \beta) &amp;\quad \text{有 }\forall n \in \mathbb{Z}\quad \mathbb{E}[X^n] = \frac{\Gamma(\alpha + n)}{\Gamma(\alpha)\beta^n}, \\
Y \sim \Gamma^{-1}(\alpha, \beta) &amp;\quad \text{有 }\forall n \in \mathbb{Z}\quad \mathbb{E}[Y^n] = \frac{\Gamma(\alpha - n)\beta^n}{\Gamma(\alpha)}.
\end{align*}</span> 事实上，<span class="tex-math">\Gamma</span> 分布的 <span class="tex-math">n</span> 阶矩就是 <span class="tex-math">\Gamma^{-1}</span> 分布的 <span class="tex-math">-n</span> 阶矩．</p>
<p>（2）先解释一下置信区间与可信区间的区别：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>置信区间：经过多次重复实验，<span class="tex-math">\mu</span> 落在置信区间的频率趋于 <span class="tex-math">95\%</span>．<span class="exam-note">（注：严格来说，置信区间中 <span class="tex-math">\mu</span> 为固定未知常数，随机区间在重复抽样中覆盖 <span class="tex-math">\mu</span> 的频率趋于 <span class="tex-math">95\%</span>。）</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>可信区间：相当于把 <span class="tex-math">\mu</span> 视为随机变量，<span class="tex-math">\mu</span> 落在可信区间的概率为 <span class="tex-math">95\%</span>．</p>
</dd>
</dl>
<p>构造置信区间：未知 <span class="tex-math">\mu, \sigma^2</span>，取 <span class="tex-math tex-display">\frac{\sqrt{n}(\overline{X} - \mu)}{S} \sim t_{n-1},</span> 那么置信区间为： <span class="tex-math tex-display">\left[\overline{X} - \frac{t_{n-1}(\frac{\alpha}{2}) S}{\sqrt{n}},\ \overline{X} + \frac{t_{n-1}(\frac{\alpha}{2}) S}{\sqrt{n}}\right].</span> 代入数值为 <span class="tex-math">[171.76, 188.24]</span>．</p>
<p>构造可信区间：首先要求出 <span class="tex-math">\mu</span> 的后验分布： <span class="tex-math tex-display">\begin{align*}
\pi(\mu \mid \vec{x}) &amp;= \int_0^{+\infty} \pi(\mu, \sigma^2 \mid \vec{x}) \,\mathrm{d}\sigma^2 \\
&amp;= \int_0^{+\infty} (\sigma^2)^{-\frac{n}{2}-1} \mathrm{e}^{-\frac{\sum(x_i - \overline{X})^2 + n(\overline{X} - \mu)^2}{2\sigma^2}} \,\mathrm{d}\sigma^2 \tag{22} \\
&amp;\stackrel{t = \frac{1}{\sigma^2}}{=} \int_0^{+\infty} t^{\frac{n}{2}-1} \mathrm{e}^{-\frac{t\left(\sum(x_i - \overline{X})^2 + n(\overline{X} - \mu)^2\right)}{2}} \,\mathrm{d}t
\end{align*}</span> <span class="exam-errata">（勘误：第 2、3 个等号略去了归一化常数，严格应写为 <span class="tex-math">\propto</span>。）</span></p>
<p>设 <span class="tex-math">\alpha = \dfrac{n}{2}</span>，<span class="tex-math">\beta = \dfrac{\sum_{i=1}^{n}(x_i - \overline{X})^2 + n(\overline{X} - \mu)^2}{2}</span>，有 <span class="tex-math">\Gamma(\alpha, \beta)</span> 的密度的积分为 <span class="tex-math">1</span>，即 <span class="tex-math tex-display">\int_0^{+\infty} \frac{\beta^\alpha}{\Gamma(\alpha)} x^{\alpha-1} \mathrm{e}^{-\beta x} = 1\text{，}</span> <span class="exam-errata">（勘误：上式原文漏写积分微元 <span class="tex-math">\mathrm{d}x</span>。）</span> 则 <span class="tex-math tex-display">\begin{align*}
\pi(\mu \mid \vec{x}) &amp;\propto \frac{\Gamma(\alpha)}{\beta^\alpha} \\
&amp;= \frac{\Gamma\!\left(\frac{n}{2}\right)}{\left(\dfrac{\sum_{i=1}^{n}(x_i - \overline{X})^2 - n(\overline{X} - \mu)^2}{2}\right)^{\frac{n}{2}}} \tag{23}
\end{align*}</span> <span class="exam-errata">（勘误：分母括号内应为加号 <span class="tex-math">+</span>（即 <span class="tex-math">\sum_{i=1}^{n}(x_i - \overline{X})^2 + n(\overline{X} - \mu)^2</span>），而非减号 <span class="tex-math">-</span>。）</span></p>
<p>接下来的计算意义不大，因为考试时没有提供非标准 <span class="tex-math">t</span> 分布的密度： <span class="tex-math tex-display">t_v(\mu, \sigma^2) \sim f(x) = \frac{\Gamma\!\left(\frac{v+1}{2}\right)}{\sigma\sqrt{v\pi}\,\Gamma\!\left(\frac{v}{2}\right)} \left(1 + \frac{(x + \mu)^2}{v\sigma^2}\right)^{-\frac{v+1}{2}}</span> <span class="exam-errata">（勘误：分子中的 <span class="tex-math">(x + \mu)^2</span> 应为 <span class="tex-math">(x - \mu)^2</span>。）</span></p>
<p>代入数值可以得到 <span class="tex-math tex-display">\begin{align*}
\mu \mid \vec{x} &amp;\sim t_{24}(180, 16), \\
\frac{\mu \mid \vec{x} - 180}{4} &amp;\sim t_{24}.
\end{align*}</span> 取其上下 <span class="tex-math">\dfrac{\alpha}{2}</span> 分位数，得到的可信区间也为 <span class="tex-math">[171.76, 188.24]</span>．</p>
</div>
