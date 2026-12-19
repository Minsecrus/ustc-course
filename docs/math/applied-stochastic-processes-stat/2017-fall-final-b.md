---
title: "2017 年秋季学期随机过程（B）期末试卷"
---

# 2017 年秋季学期随机过程（B）期末试卷

<div class="exam-links">

[下载 PDF（77 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2017-fall-final-b.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2017-fall-final-b/2017-fall-final-b.tex)

</div>

## 一、判断是非与填空（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>（每空 2 分）设 <span class="tex-math">X = \{X_n, \ge 0\}</span><span class="exam-errata">（勘误：原文漏写 <span class="tex-math">n</span>，应为 <span class="tex-math">\{X_n, n \ge 0\}</span>）</span>为一不可约、有限（<span class="tex-math">N</span> 个）状态的马氏链，且其转移概率矩阵 <span class="tex-math">P</span> 为双随机的（行和与列和均为 <span class="tex-math">1</span>），则：</p>
<table>
<tbody>
<tr>
<td style="text-align: left;"><span class="tex-math">a.</span> <span class="tex-math">X</span> 的平稳分布不一定存在（）；</td>
<td style="text-align: left;"><span class="tex-math">b.</span> <span class="tex-math">X</span> 的平稳分布存在但不必唯一（）；</td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">c.</span> <span class="tex-math">X</span> 的平稳分布为 <span class="tex-math">\left(\frac{1}{N}, \frac{1}{N}, \dots, \frac{1}{N}\right)</span>（）；</td>
<td style="text-align: left;"><span class="tex-math">d.</span> <span class="tex-math">X</span> 的极限分布为 <span class="tex-math">\left(\frac{1}{N}, \frac{1}{N}, \dots, \frac{1}{N}\right)</span>（）。</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>（每空 3 分）设公路上某观察站红、黄、蓝三种颜色的汽车到达数分别是强度为 <span class="tex-math">2</span>、<span class="tex-math">3</span> 和 <span class="tex-math">5</span>（辆/分钟）的泊松过程。则：</p>
<p><span class="tex-math">a.</span> 第一辆车到达的平均时间为（）； <span class="tex-math">b.</span> 红车首先到达的概率为（）；</p>
<p><span class="tex-math">c.</span> 在第一辆红车到达之前恰好到达 <span class="tex-math">k</span> 辆非红车的概率为（）。</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>（3 分）有关某种商品的销售状况共有 <span class="tex-math">24</span> 个季度的连续数据（<span class="tex-math">1</span>——畅销，<span class="tex-math">0</span>——滞销）：</p>
<div class="center">
<p><span class="tex-math">1,\, 1,\, 0,\, 1,\, 0,\, 0,\, 1,\, 1,\, 1,\, 0,\, 1,\, 0,</span><br />
<span class="tex-math">1,\, 1,\, 0,\, 0,\, 1,\, 1,\, 0,\, 1,\, 0,\, 1,\, 1,\, 1,</span></p>
</div>
<p>若该商品销售状况满足齐次马氏链，则据以上数据可估计出该马氏链的转移概率矩阵 <span class="tex-math">P</span> 为（）。</p>
</dd>
</dl>
</div>

## 二、（15 分）

<div class="exam-body" v-pre>
<p>设到达某计数器的脉冲数 <span class="tex-math">\{N(t), t \ge 0\}</span> 是一速率为 <span class="tex-math">\lambda</span> 的泊松过程，每个脉冲被记录的概率均为 <span class="tex-math">p</span>，且各脉冲是否被记录是相互独立的。现以 <span class="tex-math">N_1(t)</span> 表示被记录的脉冲数，试求 <span class="tex-math">N_1(t)</span> 的矩母函数 <span class="tex-math">g_{N_1(t)}(v)</span> 以及 <span class="tex-math">EN_1(t)</span>、<span class="tex-math">\operatorname{Var}[N_1(t)]</span> 和 <span class="tex-math">\operatorname{Cov}(N_1(s), N_1(t))</span>。</p>
</div>

## 三、（20 分）

<div class="exam-body" v-pre>
<p>设马氏链 <span class="tex-math">\{X_n, n \ge 0\}</span> 的转移概率矩阵为： <span class="tex-math tex-display">P = \begin{array}{cc}
\begin{array}{c} 1\vphantom{\frac{1}{3}} \\[6pt] 2\vphantom{\frac{1}{3}} \\[6pt] 3\vphantom{\frac{1}{3}} \end{array} &amp;
\begin{pmatrix}
\frac{1}{3} &amp; \frac{2}{3} &amp; 0 \\[6pt]
\frac{1}{3} &amp; 0 &amp; \frac{2}{3} \\[6pt]
0 &amp; \frac{1}{3} &amp; \frac{2}{3}
\end{pmatrix}
\end{array}</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>设 <span class="tex-math">X_0 = 3</span>，试求：<span class="tex-math">\pi_i(1) = P\{X_1 = i\}</span>，<span class="tex-math">\pi_i(2) = P\{X_2 = i\}</span>（<span class="tex-math">i = 1, 2, 3</span>），并求：<span class="tex-math">E(X_1)</span> 和 <span class="tex-math">E(X_2)</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>试求该马氏链的极限分布：<span class="tex-math">\pi_j = \lim_{n \to \infty} p_{i,j}^{(n)}</span>（<span class="tex-math">i, j = 1, 2, 3</span>）；</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>当初始分布 <span class="tex-math">\pi_i(0)</span>（<span class="tex-math">i = 1, 2, 3</span>）为什么分布时，该马氏链为严格平稳过程？并求此时的 <span class="tex-math">E(X_n)</span>。</p>
</dd>
</dl>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<p>把一些球逐个随机地放到 <span class="tex-math">a</span> 个格子中去，若 <span class="tex-math">n</span> 个球放进了 <span class="tex-math">k</span> 个格子，则称系统在时刻 <span class="tex-math">n</span> 的状态为 <span class="tex-math">k</span>。试用一马氏链 <span class="tex-math">\{X_n, n \ge 0\}</span> 描述此系统，并且</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>写出该马氏链的转移概率矩阵 <span class="tex-math">P</span>，并讨论其状态分类；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>证明过程由状态 <span class="tex-math">k</span>（<span class="tex-math">0 \le k \le a - 1</span>）出发，必然进入状态 <span class="tex-math">a</span>；</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>试求放满 <span class="tex-math">a</span> 个格子的平均时间（假定 <span class="tex-math">X_0 = 0</span>）。</p>
</dd>
</dl>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>设有随机过程 <span class="tex-math">X(t) = A\cos(\omega_0 t + \Theta)</span>，其中 <span class="tex-math">\Theta</span> 服从均匀分布 <span class="tex-math">U(0, 2\pi)</span>，<span class="tex-math">A</span> 服从瑞利分布： <span class="tex-math tex-display">A \sim f(x) = \frac{x}{\sigma^2} \exp\!\left(-\frac{x^2}{2\sigma^2}\right), \quad (x &gt; 0)</span> 且 <span class="tex-math">A</span> 与 <span class="tex-math">\Theta</span> 独立，</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>证明 <span class="tex-math">\{X(t), t \in \mathbb{R}\}</span> 为宽平稳过程；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>试求 <span class="tex-math">\{X(t), t \in \mathbb{R}\}</span> 的功率谱密度函数 <span class="tex-math">S(\omega)</span>。</p>
</dd>
</dl>
</div>

## 六、（15 分）

<div class="exam-body" v-pre>
<p>在下列四个关于 <span class="tex-math">\omega</span> 的函数中： <span class="tex-math tex-display">\begin{align*}
S_1(\omega) &amp;= \frac{\omega^2 + 9}{(\omega^2 + 4)(\omega + 1)^2}, &amp;
S_2(\omega) &amp;= \frac{\omega^2 + 64}{\omega^4 + 29\omega^2 + 100}, \\[6pt]
S_3(\omega) &amp;= \frac{\omega^2 - 4}{\omega^4 + 4\omega^2 + 3}, &amp;
S_4(\omega) &amp;= \frac{\omega^2 \cos\omega}{\omega^4 + 1}.
\end{align*}</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>哪一个可以作为一个平稳过程 <span class="tex-math">\{X(t), t \in \mathbb{R}\}</span>（均值为 <span class="tex-math">0</span>）的功率谱密度函数？并求其所对应的协方差函数 <span class="tex-math">R(\tau)</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>该平稳过程的均值是否具有遍历性？为什么？</p>
</dd>
</dl>
</div>
