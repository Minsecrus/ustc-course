---
title: "2022 年秋季学期概率论与数理统计期末试卷参考解答"
---

# 2022 年秋季学期概率论与数理统计期末试卷参考解答

<div class="exam-links">

[试题](/math/probability-and-statistics/2022-fall-final) / **答案** / [试题+答案](/math/probability-and-statistics/2022-fall-final-with-answers) · [下载 PDF（82 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2022-fall-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2022-fall-final/2022-fall-final.tex)

</div>

## 一、填空题或单选题（共 30 分，每小题 3 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{7}{15}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">15</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">1 - \ln\lambda</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p><span class="tex-math">0.98</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p><span class="tex-math">1</span></p>
</dd>
</dl>
</div>

## 二、（16 分，每小题 4 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>所求为 <span class="tex-math">f(x, y) = 2,\ 0 &lt; x &lt; y &lt; 1</span>。<span class="exam-note">（注：取值范围出错扣 2 分。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>由 (1) 可知，随机变量 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 的边缘密度函数分别为 <span class="tex-math tex-display">f_X(x) = 2(1 - x)I_{(0,1)}(x), \qquad f_Y(y) = 2y I_{(0,1)}(y).</span> 再通过分别计算 <span class="tex-math">U</span> 和 <span class="tex-math">V</span> 的概率密度函数<span class="exam-errata">（勘误：疑指分别计算 <span class="tex-math">\min\{U, V\}</span> 和 <span class="tex-math">\max\{U, V\}</span> 的概率密度函数）</span>，即可得结论。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>服从。由 <span class="tex-math">f_{Y|X}(y|x) = \dfrac{1}{1 - x}I_{(x,1)}(y)</span> 可知 <span class="tex-math">Y</span> 的条件分布为 <span class="tex-math">U(x, 1)</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>简单计算知 <span class="tex-math tex-display">\mathrm{E}X = \frac{1}{3}, \qquad \mathrm{E}Y = \frac{2}{3}, \qquad \mathrm{Var}(X) = \mathrm{Var}(Y) = \frac{1}{18}, \qquad \mathrm{E}(XY) = \frac{1}{4},</span> 故由定义可知 <span class="tex-math tex-display">\rho_{X,Y} = \frac{\frac{1}{4} - \frac{1}{3}\cdot\frac{2}{3}}{\frac{1}{18}} = \frac{1}{2}.</span></p>
</dd>
</dl>
</div>

## 三、（18 分，每小题 6 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\mathrm{P}(M \le x \mid Y = n) = \mathrm{P}(U_i \le x,\ i = 1, \ldots, n) = x^n</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>由 (1) 及全概率公式可知，对任一实数 <span class="tex-math">0 \le x \le 1</span>， <span class="tex-math tex-display">\mathrm{P}(M \le x) = \sum_{n=1}^{\infty} \mathrm{P}(M \le x \mid Y = n)\mathrm{P}(Y = n) = \sum_{n=1}^{\infty} \frac{x^n}{(\mathrm{e}- 1)n!} = \frac{\mathrm{e}^x - 1}{\mathrm{e}- 1}.</span> 对上式求导，即得 <span class="tex-math">M</span> 的概率密度函数 <span class="tex-math tex-display">f_M(x) = \frac{\mathrm{e}^x}{\mathrm{e}- 1}I_{(0,1)}(x).</span> <span class="exam-note">（注：取值范围出错扣 1 分。）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>以 <span class="tex-math">\lfloor z \rfloor</span> 表示不大于 <span class="tex-math">z</span> 的最大整数，注意到 <span class="tex-math">0 &lt; M &lt; 1</span>，则对任一 <span class="tex-math">z &gt; 0</span>， <span class="tex-math tex-display">\begin{align*}
\mathrm{P}(Z &gt; z) &amp;= \mathrm{P}(X \ge \lfloor z \rfloor + 2) + \mathrm{P}(X = \lfloor z \rfloor + 1,\ M \le \lfloor z \rfloor + 1 - z) \\
&amp;= \frac{(\mathrm{e}- 1)\mathrm{e}^{-\lfloor z \rfloor - 2}}{1 - 1/\mathrm{e}} + (\mathrm{e}- 1)\mathrm{e}^{-\lfloor z \rfloor - 1} \cdot \frac{\mathrm{e}^{\lfloor z \rfloor + 1 - z} - 1}{\mathrm{e}- 1} \\
&amp;= \mathrm{e}^{-z}.
\end{align*}</span> 由上可知，随机变量 <span class="tex-math">Z</span> 的分布函数为 <span class="tex-math">F(z) = (1 - \mathrm{e}^{-z})I_{(0,\infty)}(z)</span>，即 <span class="tex-math">Z</span> 服从参数为 <span class="tex-math">1</span> 的指数分布。</p>
</dd>
</dl>
</div>

## 四、（18 分，每小题 6 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>由题意可知，似然函数为 <span class="tex-math tex-display">L(\sigma^2) = \frac{1}{(\sqrt{2\pi}\sigma)^m(2\sqrt{\pi}\sigma)^n}\prod_{i=1}^m \exp\left\{-\frac{(x_i - \mu)^2}{2\sigma^2}\right\}\prod_{j=1}^n \exp\left\{-\frac{(y_j - \mu)^2}{4\sigma^2}\right\}.</span> 故对数似然函数为 <span class="tex-math tex-display">\ell(\sigma^2) = C - \frac{m + n}{2}\ln\sigma^2 - \frac{1}{2\sigma^2}\left(\sum_{i=1}^m (x_i - \mu)^2 + \frac{1}{2}\sum_{j=1}^n (y_j - \mu)^2\right),</span> 这里 <span class="tex-math">C</span> 表示一个与 <span class="tex-math">\sigma^2</span> 无关的常数。对 <span class="tex-math">\ell(\sigma^2)</span> 求一阶导数，并令之为 <span class="tex-math">0</span>，解方程可得 <span class="tex-math">\sigma^2</span> 的最大似然估计为 <span class="tex-math tex-display">\hat{\sigma}^2 = \frac{1}{m + n}\left[\sum_{i=1}^m (X_i - \mu)^2 + \frac{1}{2}\sum_{j=1}^n (Y_j - \mu)^2\right].</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>估计量 <span class="tex-math">\hat{\sigma}^2</span> 为无偏的。对任意 <span class="tex-math">1 \le i \le m</span> 和 <span class="tex-math">1 \le j \le n</span>，由方差的定义可知 <span class="tex-math">\mathrm{E}[(X_i - \mu)^2] = \sigma^2</span> 及 <span class="tex-math">\mathrm{E}[(Y_j - \mu)^2] = 2\sigma^2</span> 成立，由此得 <span class="tex-math">\mathrm{E}(\hat{\sigma}^2) = \sigma^2</span>，故结论成立。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>由 <span class="tex-math">\chi^2</span> 分布的定义，可知 <span class="tex-math tex-display">\frac{(m + n)\hat{\sigma}^2}{\sigma^2} = \sum_{i=1}^m \left(\frac{x_i - \mu}{\sigma}\right)^2 + \sum_{j=1}^n \left(\frac{y_j - \mu}{\sqrt{2}\sigma}\right)^2 \sim \chi_{m+n}^2.</span> 故 <span class="tex-math">\sigma^2</span> 的置信系数为 <span class="tex-math">0.95</span> 的置信区间为 <span class="tex-math tex-display">\left[\frac{(m + n)\hat{\sigma}^2}{\chi_{m+n}^2(0.025)},\ \frac{(m + n)\hat{\sigma}^2}{\chi_{m+n}^2(0.925)}\right].</span> <span class="exam-errata">（勘误：右端分母上分位数应为 <span class="tex-math">\chi_{m+n}^2(0.975)</span>；上式中 <span class="tex-math">x_i, y_j</span> 应为随机变量 <span class="tex-math">X_i, Y_j</span>）</span></p>
</dd>
</dl>
</div>

## 五、（18 分，每小题 9 分）

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：注意 <span class="tex-math">H_0, H_1</span> 的设置（2 分），检验统计量的选取（2 分），数值计算（2 分），分位数的使用（2 分），决策结果（1 分）各步骤是否正确。）</span></p>
<p>先做一些计算。男性总体：样本均值 <span class="tex-math">\bar{x} = 14.95</span>，样本方差 <span class="tex-math">s_1^2 = 6.84^2</span>，样本容量 <span class="tex-math">n_1 = 13</span>；女性总体：<span class="tex-math">\bar{y} = 22.29</span>，<span class="tex-math">s_2^2 = 5.32^2</span>，<span class="tex-math">n_2 = 10</span>；混合方差 <span class="tex-math">s_w^2 = 6.24^2</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">H_0 : \sigma_1^2 = \sigma_2^2 \leftrightarrow H_1 : \sigma_1^2 \ne \sigma_2^2</span>。由 <span class="tex-math tex-display">\frac{1}{3.87} = \frac{1}{F_{9,12}(0.025)} &lt; \frac{s_1^2}{s_2^2} = 1.65 &lt; F_{12,9}(0.025) = 3.44,</span> 接受 <span class="tex-math">H_0</span>，即可以认为两个总体的方差相等。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">H_0 : \mu_1 \ge \mu_2 \leftrightarrow H_1 : \mu_1 &lt; \mu_2</span>。由 <span class="tex-math tex-display">t = \frac{\bar{x} - \bar{y}}{S_w\sqrt{\frac{1}{n_1} + \frac{1}{n_2}}} = -2.80 &lt; -t_{21}(0.05) = -1.72,</span> 拒绝 <span class="tex-math">H_0</span>，即可认为成年女性的体脂率显著地大于男性的体脂率。</p>
</dd>
</dl>
</div>
