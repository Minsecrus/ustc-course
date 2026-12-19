---
title: "2015 年春季学期多元统计分析期末试卷参考解答"
---

# 2015 年春季学期多元统计分析期末试卷参考解答

<div class="exam-links">

[试题](/math/multivariate-statistical-analysis/2015-spring-final) / **答案** / [试题+答案](/math/multivariate-statistical-analysis/2015-spring-final-with-answers) · [下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/multivariate-statistical-analysis/pdf/2015-spring-final-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/multivariate-statistical-analysis/latex/2015-spring-final/2015-spring-final.tex)

</div>

## 一、（计 26 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
\operatorname{Cov}(X_1, X_2) = -2 &amp;\quad \therefore \text{不独立}\\
\operatorname{Cov}((X_1, X_2), X_3) = 0 &amp;\quad \therefore \text{独立}\\
\because (X_1, X_2) \text{ 与 } X_3 \text{ 独立} &amp;\quad \therefore \frac{X_1 + X_2}{2} \text{ 与 } X_3 \text{ 独立}\\
\operatorname{Cov}\!\left(X_2, X_2 - \frac{5}{2}X_1 - X_3\right) = 10 &amp;\quad \therefore \text{不独立}
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{pmatrix} X_1 - 2X_2 \\ X_2 + 2X_3 \end{pmatrix} = AX \sim N(A\mu, A\Sigma A^T) = N\!\left(\begin{pmatrix} -5 \\ 9 \end{pmatrix}, \begin{pmatrix} 29 &amp; -12 \\ -12 &amp; 13 \end{pmatrix}\right)</span> 其中 <span class="tex-math tex-display">A = \begin{pmatrix} 1 &amp; -2 &amp; 0 \\ 0 &amp; 1 &amp; 2 \end{pmatrix}</span> <span class="tex-math tex-display">\operatorname{Corr}(X_1 - 2X_2, X_2 + 2X_3) = -\frac{12}{\sqrt{377}}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">\because X_3</span> 与 <span class="tex-math">(X_1, X_2)</span> 独立，<span class="tex-math">\therefore X_3 \mid (X_1 = x_1, X_2 = x_2) \sim N(4, 2)</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">E(X_3 \mid X_1, X_2) = 4</span>，<span class="tex-math">\therefore \operatorname{Corr}(E(X_3 \mid X_1, X_2), X_1) = 0</span>。<span class="exam-errata">（勘误：严格而言常数 <span class="tex-math">4</span> 的方差为 <span class="tex-math">0</span>，与 <span class="tex-math">X_1</span> 的相关系数无定义；此处协方差为 <span class="tex-math">0</span>。）</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>正确，<span class="tex-math">S</span> 是以 <span class="tex-math">\mu</span> 为中心的椭球。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>正确。 <span class="tex-math tex-display">(X - \mu)^T \Sigma^{-1}(X - \mu) \sim \chi^2_3,</span> <span class="tex-math tex-display">\therefore P\!\left((X - \mu)^T \Sigma^{-1}(X - \mu) \le \chi^2_{0.05}(3)\right) = 0.95.</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>错误，与 <span class="tex-math">|\Sigma|^{-\frac{1}{2}}</span> 成正比。<span class="exam-errata">（勘误：原参考解答指数符号有误：椭球体积公式与 <span class="tex-math">|\Sigma|^{\frac{1}{2}}</span> 成正比（并非与 <span class="tex-math">|\Sigma|</span> 成正比，故结论“错误”不变）。）</span></p>
</dd>
</dl>
</dd>
</dl>
</div>

## 二、（计 19 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{gather*}
n(\bar{x} - \mu_0)^T S^{-1}(\bar{x} - \mu_0) = 1.703\\
\frac{(n - 1)p}{n - p} F_{p, n - p}(\alpha) = 6.626\\
n(\bar{x} - \mu_0)^T S^{-1}(\bar{x} - \mu_0) &lt; \frac{(n - 1)p}{n - p} F_{p, n - p}(\alpha)
\end{gather*}</span> <span class="tex-math">\therefore</span> 接受 <span class="tex-math">H_0</span>。<span class="exam-errata">（勘误：使用原题给出的近似特征值 <span class="tex-math">0.026</span> 与 <span class="tex-math">0.002</span>（及相应特征向量）计算得 <span class="tex-math">1.703</span>；若直接求 <span class="tex-math">S^{-1}</span> 计算，则 <span class="tex-math">n(\bar{x} - \mu_0)^T S^{-1}(\bar{x} - \mu_0) \approx 1.274</span>（<span class="tex-math">S</span> 的较小特征值约为 <span class="tex-math">0.0028</span>），两种算法均接受 <span class="tex-math">H_0</span>。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\mu</span> 的 <span class="tex-math">95\%</span> 置信域为 <span class="tex-math tex-display">n(\bar{x} - \mu_0)^T S^{-1}(\bar{x} - \mu_0) &lt; \frac{(n - 1)p}{n - p} F_{p, n - p}(\alpha) = 6.626</span> <span class="exam-errata">（勘误：此处 <span class="tex-math">\mu_0</span> 应为 <span class="tex-math">\mu</span>；置信域一般含边界（取 <span class="tex-math">\le</span>），且原参考解答未附草图。）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>同时 <span class="tex-math">T^2</span> 区间： <span class="tex-math tex-display">\bar{x}_i - \sqrt{\frac{p(n - 1)}{n - p} F_{p, n - p}(\alpha)}\sqrt{\frac{S_{ii}}{n}} \le \mu_i \le \bar{x}_i + \sqrt{\frac{p(n - 1)}{n - p} F_{p, n - p}(\alpha)}\sqrt{\frac{S_{ii}}{n}}</span> 代入得 <span class="tex-math tex-display">\begin{align*}
0.516 &amp;\le \mu_1 \le 0.612\\
0.555 &amp;\le \mu_2 \le 0.651
\end{align*}</span> 同时庞弗罗尼区间： <span class="tex-math tex-display">\bar{x}_i - t_{n - 1}\!\left(\frac{\alpha}{2p}\right)\sqrt{\frac{S_{ii}}{n}} \le \mu_i \le \bar{x}_i + t_{n - 1}\!\left(\frac{\alpha}{2p}\right)\sqrt{\frac{S_{ii}}{n}}</span> 代入得 <span class="tex-math tex-display">\begin{align*}
0.521 &amp;\le \mu_1 \le 0.607\\
0.560 &amp;\le \mu_2 \le 0.646
\end{align*}</span></p>
</dd>
</dl>
</div>

## 三、（计 21 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math tex-display">\frac{\lambda_2}{7} = 0.213</span> <span class="tex-math tex-display">\operatorname{Corr}(Y_1, Y_2) = 0</span> <span class="tex-math tex-display">Y_1 = e_1^T X = 0.285 X_1 + 0.211 X_2 + 0.294 X_3 + 0.435 X_4 + 0.453 X_5 + 0.453 X_6 + 0.434 X_7</span> <span class="exam-errata">（勘误：由样本相关系数矩阵 <span class="tex-math">R</span> 求得的主成分应作用在标准化变量 <span class="tex-math">Z = (Z_1, \dots, Z_7)^T</span> 上，即 <span class="tex-math">Y_1 = e_1^T Z</span>。）</span> <span class="tex-math tex-display">\operatorname{Corr}(Y_1, Z_7) = 0.434</span> <span class="exam-errata">（勘误：漏乘 <span class="tex-math">\sqrt{\lambda_1}</span>，应为 <span class="tex-math">\operatorname{Corr}(Y_1, Z_7) = e_{17}\sqrt{\lambda_1} = 0.434\sqrt{3.82} \approx 0.848</span>。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">\Sigma = LL^T + \Psi</span> 求得相应于 <span class="tex-math">X_7</span> 的共性方差为 <span class="tex-math">0.687</span>，特殊方差为 <span class="tex-math">0.313</span>。 <span class="tex-math tex-display">\operatorname{Corr}(X_5, X_6) = 0.808</span> 因子得分的回归方法是指：</p>
<p>我们先把 <span class="tex-math">L</span> 和 <span class="tex-math">\Psi</span> 当作已知的处理，假设 <span class="tex-math">F</span> 和 <span class="tex-math">\epsilon</span> 为联合正态分布的，于是利用多元正态分布的性质有 <span class="tex-math tex-display">E(F \mid x) = L^T \Sigma^{-1}(x - \mu)</span> 我们取极大似然估计 <span class="tex-math">\hat{L}</span> 和 <span class="tex-math">\hat{\Psi}</span> 为真值，得到 <span class="tex-math tex-display">\hat{f}_j = \hat{L}^T S^{-1}(x_j - \bar{x}), \quad j = 1, 2, \dots, n</span></p>
</dd>
</dl>
</div>

## 四、（计 10 分）

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{pmatrix}
0 &amp; 33 &amp; 37 &amp; 24           &amp; 31 &amp; 36 &amp; 39 \\
  &amp; 0  &amp; 42 &amp; \circled{22} &amp; 39 &amp; 42 &amp; 35 \\
  &amp;    &amp; 0  &amp; 41           &amp; 45 &amp; 30 &amp; 42 \\
  &amp;    &amp;    &amp; 0            &amp; 41 &amp; 32 &amp; 40 \\
  &amp;    &amp;    &amp;              &amp; 0  &amp; 46 &amp; 48 \\
  &amp;    &amp;    &amp;              &amp;    &amp; 0  &amp; 34 \\
  &amp;    &amp;    &amp;              &amp;    &amp;    &amp; 0
\end{pmatrix}
\begin{array}{c} 7 \\ 6 \\ 5 \\ 4 \\ 3 \\ 2 \\ 1 \end{array}</span> 将 <span class="tex-math">4, 6</span> 聚为一类 <span class="tex-math">\circled{46}</span>： <span class="tex-math tex-display">\begin{align*}
d_{(46)1} &amp;= \max\{d_{41}, d_{61}\} = 40\\
d_{(46)2} &amp;= \max\{d_{42}, d_{62}\} = 42\\
d_{(46)3} &amp;= \max\{d_{43}, d_{63}\} = 41\\
d_{(46)5} &amp;= \max\{d_{45}, d_{65}\} = 42\\
d_{(46)7} &amp;= \max\{d_{47}, d_{67}\} = 33
\end{align*}</span> 新的距离矩阵为： <span class="tex-math tex-display">\begin{pmatrix}
0 &amp; 37 &amp; 31 &amp; 36           &amp; 39 &amp; 33 \\
  &amp; 0  &amp; 45 &amp; \circled{30} &amp; 42 &amp; 42 \\
  &amp;    &amp; 0  &amp; 46           &amp; 48 &amp; 41 \\
  &amp;    &amp;    &amp; 0            &amp; 34 &amp; 42 \\
  &amp;    &amp;    &amp;              &amp; 0  &amp; 40 \\
  &amp;    &amp;    &amp;              &amp;    &amp; 0
\end{pmatrix}
\begin{array}{c} 7 \\ 5 \\ 3 \\ 2 \\ 1 \\ \circled{46} \end{array}</span> 将 <span class="tex-math">2, 5</span> 聚为一类 <span class="tex-math">\circled{25}</span>： <span class="tex-math tex-display">\begin{align*}
d_{(25)(46)} &amp;= \max\{d_{2(46)}, d_{5(46)}\} = 42\\
d_{(25)1} &amp;= \max\{d_{21}, d_{51}\} = 42\\
d_{(25)3} &amp;= \max\{d_{23}, d_{53}\} = 46\\
d_{(25)7} &amp;= \max\{d_{27}, d_{57}\} = 37
\end{align*}</span> 新的距离矩阵为： <span class="tex-math tex-display">\begin{pmatrix}
0 &amp; \circled{31} &amp; 39 &amp; 33 &amp; 37 \\
  &amp; 0            &amp; 48 &amp; 41 &amp; 46 \\
  &amp;              &amp; 0  &amp; 40 &amp; 42 \\
  &amp;              &amp;    &amp; 0  &amp; 42 \\
  &amp;              &amp;    &amp;    &amp; 0
\end{pmatrix}
\begin{array}{c} 7 \\ 3 \\ 1 \\ \circled{46} \\ \circled{25} \end{array}</span> 将 <span class="tex-math">3, 7</span> 聚为一类 <span class="tex-math">\circled{37}</span>： <span class="tex-math tex-display">\begin{align*}
d_{(37)(25)} &amp;= \max\{d_{3(25)}, d_{7(25)}\} = 46\\
d_{(37)46} &amp;= \max\{d_{3(46)}, d_{7(46)}\} = 41\\
d_{(37)1} &amp;= \max\{d_{31}, d_{71}\} = 48
\end{align*}</span> 新的距离矩阵为： <span class="tex-math tex-display">\begin{pmatrix}
0 &amp; \circled{40} &amp; 42 &amp; 48 \\
  &amp; 0            &amp; 42 &amp; 41 \\
  &amp;              &amp; 0  &amp; 46 \\
  &amp;              &amp;    &amp; 0
\end{pmatrix}
\begin{array}{c} 1 \\ \circled{46} \\ \circled{25} \\ \circled{37} \end{array}</span> 将 <span class="tex-math">1</span> 和 <span class="tex-math">\circled{46}</span> 聚为 <span class="tex-math">\circled{146}</span>： <span class="tex-math tex-display">\begin{align*}
d_{(146)(25)} &amp;= \max\{d_{1(25)}, d_{(46)(25)}\} = 42\\
d_{(146)37} &amp;= \max\{d_{1(37)}, d_{(46)(37)}\} = 48
\end{align*}</span> 新的距离矩阵为： <span class="tex-math tex-display">\begin{pmatrix}
0 &amp; 46 &amp; 48 \\
  &amp; 0  &amp; \circled{42} \\
  &amp;    &amp; 0
\end{pmatrix}
\begin{array}{c} \circled{37} \\ \circled{25} \\ \circled{146} \end{array}</span> 将 <span class="tex-math">\circled{25}</span> 和 <span class="tex-math">\circled{146}</span> 聚为 <span class="tex-math">(25146)</span>： <span class="tex-math tex-display">d_{(25146)(37)} = \max\{d_{(25)(37)}, d_{(146)(37)}\} = 48</span> 新的距离矩阵为： <span class="tex-math tex-display">\begin{pmatrix}
0 &amp; \circled{48} \\
  &amp; 0
\end{pmatrix}
\begin{array}{c} \circled{37} \\ (25146) \end{array}</span> 最后 <span class="tex-math">\circled{37}</span> 和 <span class="tex-math">(25146)</span> 聚为 <span class="tex-math">(3725146)</span>。</p>
</div>

## 五、（计 10 分）

<div class="exam-body" v-pre>
<p>记有病为 <span class="tex-math">1</span>，无病为 <span class="tex-math">0</span>，则 <span class="tex-math tex-display">\mathrm{ECM} = c(1 \mid 0)P(1 \mid 0)\pi_0 + c(0 \mid 1)P(0 \mid 1)\pi_1</span> 由题意 <span class="tex-math">\pi_0 = 0.9</span>，<span class="tex-math">\pi_1 = 0.1</span>，<span class="tex-math">\dfrac{c(0 \mid 1)}{c(1 \mid 0)} = 20</span>，不妨设 <span class="tex-math">c(0 \mid 1) = 20</span>，<span class="tex-math">c(1 \mid 0) = 1</span>，则 <span class="tex-math tex-display">\mathrm{ECM} = 0.9 P(1 \mid 0) + 2 P(0 \mid 1)</span> 要使得 <span class="tex-math">\mathrm{ECM}</span> 最小，则 <span class="tex-math">A</span>、<span class="tex-math">B</span> 均为阳性应判为 <span class="tex-math">1</span>，<span class="tex-math">A</span>、<span class="tex-math">B</span> 均为阴性应判为 <span class="tex-math">0</span>，所以共有四种情况列举如下：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">A</span>、<span class="tex-math">B</span> 均为阳性</th>
<th style="text-align: center;"><span class="tex-math">A</span> 阴，<span class="tex-math">B</span> 阳</th>
<th style="text-align: center;"><span class="tex-math">A</span> 阳，<span class="tex-math">B</span> 阴</th>
<th style="text-align: center;"><span class="tex-math">A</span>、<span class="tex-math">B</span> 均为阴性</th>
<th style="text-align: center;"><span class="tex-math">\mathrm{ECM}</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">0.242</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">0.270</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">0.208</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">0.236</span></td>
</tr>
</tbody>
</table>
</div>
<p><span class="exam-errata">（勘误：原参考解答表格第二、三行的 <span class="tex-math">\mathrm{ECM}</span> 数值写反：第 2 行（判 <span class="tex-math">A,B</span> 均为阳性或 <span class="tex-math">A</span> 阴 <span class="tex-math">B</span> 阳为 <span class="tex-math">1</span>）应为 <span class="tex-math">0.9(0.04+0.08)+2(0.01+0.04)=0.208</span>，第 3 行（判 <span class="tex-math">A,B</span> 均为阳性或 <span class="tex-math">A</span> 阳 <span class="tex-math">B</span> 阴为 <span class="tex-math">1</span>）应为 <span class="tex-math">0.9(0.04+0.06)+2(0.05+0.04)=0.270</span>；下文给出的最优决策 <span class="tex-math">\delta(x)</span> 本身正确（对应 <span class="tex-math">\mathrm{ECM}=0.208</span>）。）</span></p>
<p><span class="tex-math">\mathrm{ECM}</span> 最小对应的决策为 <span class="tex-math tex-display">\delta(x) = \begin{cases} 1, &amp; A\text{、}B\text{ 均为阳性或 }A\text{ 阴 }B\text{ 阳} \\ 0, &amp; A\text{、}B\text{ 均为阴性或 }A\text{ 阳 }B\text{ 阴} \end{cases}</span></p>
</div>

## 六、（计 14 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
\text{似然比} = \Lambda &amp;= \frac{\max\limits_{\Sigma} L(\mu_0, \Sigma)}{\max\limits_{\mu, \Sigma} L(\mu, \Sigma)} = \left(\frac{|\hat{\Sigma}|}{|\hat{\Sigma}_0|}\right)^{\frac{n}{2}}\\
\Lambda^{\frac{2}{n}} = \frac{|\hat{\Sigma}|}{|\hat{\Sigma}_0|} &amp;= \frac{\left|\sum_{j=1}^n (x_j - \bar{x})(x_j - \bar{x})'\right|}{\left|\sum_{j=1}^n (x_j - \mu_0)(x_j - \mu_0)'\right|}
\end{align*}</span> 令 <span class="tex-math tex-display">A = \begin{bmatrix} \sum_{j=1}^n (x_j - \bar{x})(x_j - \bar{x})' &amp; \sqrt{n}(\bar{x} - \mu_0) \\ \sqrt{n}(\bar{x} - \mu_0)' &amp; -1 \end{bmatrix} = \begin{bmatrix} A_{11} &amp; A_{12} \\ A_{21} &amp; A_{22} \end{bmatrix}</span> <span class="tex-math">\because |A| = |A_{22}||A_{11} - A_{12} A_{22}^{-1} A_{21}| = |A_{11}||A_{22} - A_{21} A_{11}^{-1} A_{12}|</span></p>
<p><span class="tex-math">\therefore (-1)\left|\sum_{j=1}^n (x_j - \bar{x})(x_j - \bar{x})' + n(\bar{x} - \mu_0)(\bar{x} - \mu_0)'\right|</span> <span class="tex-math tex-display">= \left|\sum_{j=1}^n (x_j - \bar{x})(x_j - \bar{x})'\right| \left|-1 - n(\bar{x} - \mu_0)'\!\left(\sum_{j=1}^n (x_j - \bar{x})(x_j - \bar{x})'\right)^{-1}(\bar{x} - \mu_0)\right|</span> 又因为 <span class="tex-math tex-display">\begin{align*}
\sum_{j=1}^n (x_j - \mu_0)(x_j - \mu_0)'
&amp;= \sum_{j=1}^n (x_j - \bar{x} + \bar{x} - \mu_0)(x_j - \bar{x} + \bar{x} - \mu_0)'\\
&amp;= \sum_{j=1}^n (x_j - \bar{x})(x_j - \bar{x})' + n(\bar{x} - \mu_0)(\bar{x} - \mu_0)'
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
\therefore |n\hat{\Sigma}_0| &amp;= |n\hat{\Sigma}|\left(1 + \frac{T^2}{n - 1}\right)\\
\therefore \Lambda^{\frac{2}{n}} &amp;= \frac{|\hat{\Sigma}|}{|\hat{\Sigma}_0|} = \left(1 + \frac{T^2}{n - 1}\right)^{-1}
\end{align*}</span> <span class="tex-math">\therefore</span> 似然比检验与基于 <span class="tex-math">T^2</span> 统计量的检验等价。</p>
</dd>
</dl>
</div>
