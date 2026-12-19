---
title: "2021 年春季学期实用随机过程期中试卷"
---

# 2021 年春季学期实用随机过程期中试卷

<div class="exam-links">

**试题** / [答案](/math/applied-stochastic-processes-stat/2021-spring-midterm-answers) / [试题+答案](/math/applied-stochastic-processes-stat/2021-spring-midterm-with-answers) · [下载 PDF（53 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2021-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2021-spring-midterm/2021-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（14 分）设 <span class="tex-math">\{X_n, n \ge 1\}</span> 和 <span class="tex-math">\{Y_n, n \ge 1\}</span> 是两个独立同分布的随机变量序列，满足 <span class="tex-math">\mathrm{E}X_1 = \mu_1</span>，<span class="tex-math">\mathrm{E}Y_1 = \mu_2</span>，再设 <span class="tex-math">N \sim \mathrm{Poisson}(\lambda)</span> 且独立于 <span class="tex-math">\{X_n, Y_n, n \ge 1\}</span>，求 <span class="tex-math">\mathrm{Cov}\!\left(\sum_{i=1}^N X_i, \sum_{j=1}^N Y_j\right)</span>．</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（总 16 分，每小题 8 分）设 <span class="tex-math">X_1, \ldots, X_n</span> 相互独立，<span class="tex-math">X_k \sim \mathrm{Exp}(\lambda_k)</span>，<span class="tex-math">k = 1, \ldots, n</span>．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathrm{P}\!\left(X_i = \min\limits_{1 \le j \le n} X_j\right)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathrm{P}\!\left(X_i = \min\limits_{1 \le j \le n} X_j \,\middle|\, \min\limits_{1 \le k \le n} X_k &gt; t\right)</span>，其中 <span class="tex-math">t &gt; 0</span>．</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（16 分）设 <span class="tex-math">\{N(t), t \ge 0\}</span> 是强度 <span class="tex-math">\lambda = 2</span> 的齐次 Poisson 过程，第 <span class="tex-math">i</span> 个事件发生时刻记为 <span class="tex-math">S_i</span>，<span class="tex-math">i \ge 1</span>．求 <span class="tex-math tex-display">\mathrm{E}\!\left[\sum_{i=1}^{\infty} Z_i \max\{10 - S_i, 0\}\right],</span> 其中 <span class="tex-math">\{Z_n, n \ge 1\}\ \text{iid} \sim N(5, 10)</span>，该序列独立于过程 <span class="tex-math">\{N(t), t \ge 0\}</span>．</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（16 分，第一小题 10 分，第二小题 6 分）假设系统故障的发生规律可以用齐次 Poisson 过程来描述，单位时间平均发生 <span class="tex-math">12</span> 次故障，每次故障都要造成损失，分别以概率 <span class="tex-math">1/2</span>、<span class="tex-math">1/3</span> 和 <span class="tex-math">1/6</span> 损失 <span class="tex-math">\$1</span>、<span class="tex-math">\$5</span> 和 <span class="tex-math">\$10</span>．设 <span class="tex-math">X(t)</span> 表示到时刻 <span class="tex-math">t</span> 系统因故障累计造成的损失大小．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathrm{P}(X(t) = 11)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathrm{Cov}(X(t), X(t+5))</span>．</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（总 22 分，前三小题每题 5 分，最后一小题 7 分）假设一个元件于时刻 <span class="tex-math">0</span> 开始投入使用，该元件易于受到外界的冲击，在前 <span class="tex-math">5</span> 个小时内冲击以每小时 <span class="tex-math">4</span> 个的泊松速率到达，在随后的时间段中冲击是每小时 <span class="tex-math">2</span> 个的泊松速率到达．泊松速率到达是指不可能有两个或多个冲击同时到达．</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>问冲击到达可以用什么样的过程来描述？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求时间段 <span class="tex-math">(2, 4]</span> 有 <span class="tex-math">1</span> 个冲击发生的概率．</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求时间段 <span class="tex-math">(4, 6]</span> 有 <span class="tex-math">1</span> 个冲击发生的概率．</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求第三个冲击发生时刻 <span class="tex-math">S_3</span> 的概率密度函数．</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（16 分）设 <span class="tex-math">\{X_n, n \ge 1\}</span> 是独立同分布的非负随机变量序列，共同的分布具有概率密度函数 <span class="tex-math">f(x)</span>，<span class="tex-math">M \sim \mathrm{Poisson}(\lambda_0)</span>，<span class="tex-math">\lambda_0 &gt; 0</span>，且独立于 <span class="tex-math">\{X_n, n \ge 1\}</span>，定义 <span class="tex-math tex-display">N(t) = \#\{k : X_k \le t,\ k \le M\}, \quad t \ge 0,</span> 证明 <span class="tex-math">\{N(t), t \ge 0\}</span> 是非齐次 Poisson 过程，其强度函数为 <span class="tex-math">\lambda(t) = \lambda_0 f(t)</span>．</p>
</dd>
</dl>
</div>
