---
title: "2025 年春季学期实用随机过程期中试卷"
---

# 2025 年春季学期实用随机过程期中试卷

<div class="exam-links">

**试题** / [答案](/math/applied-stochastic-processes-stat/2025-spring-midterm-answers) / [试题+答案](/math/applied-stochastic-processes-stat/2025-spring-midterm-with-answers) · [下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2025-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2025-spring-midterm/2025-spring-midterm.tex)

</div>

## 一、（18 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{N(t), t \ge 0\}</span> 表示一个速率为 <span class="tex-math">\lambda</span> 的 Poisson 过程，而 <span class="tex-math">S_n</span> 为其第 <span class="tex-math">n</span> 个事件的发生时刻，<span class="tex-math">n \ge 1</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对任意 <span class="tex-math">s &gt; 0</span>，求 <span class="tex-math">\mathbb{E}[S_2 \mid N(s) = 1]</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对任意 <span class="tex-math">s, t &gt; 0</span>，求协方差 <span class="tex-math">\operatorname{Cov}(N(s), N(s + t))</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>对任意整数 <span class="tex-math">n \ge 1</span>，在 <span class="tex-math">N(t) = n</span> 的条件下，求 <span class="tex-math">N(2t/3) - N(t/3)</span> 的条件分布律。</p>
</dd>
</dl>
</div>

## 二、（18 分）

<div class="exam-body" v-pre>
<p>设在某区间上，轿车、卡车和客车<span class="exam-note">（注：原试题卷此处漏印“轿车、”，据题意及参考解答补回。）</span>独立地分别以速率 <span class="tex-math">\lambda_1, \lambda_2</span> 和 <span class="tex-math">\lambda_3</span> 的 Poisson 过程到达且立即通过。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求这些汽车到达的时间间隔的分布。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设在 <span class="tex-math">t_0</span> 时刻观察到一辆轿车通过，求下一辆通过的汽车仍为轿车的概率。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求在连续两辆轿车通过该路口期间非轿车通过数量的期望。</p>
</dd>
</dl>
</div>

## 三、（12 分）

<div class="exam-body" v-pre>
<p>设顾客以 <span class="tex-math">\lambda = 2</span> 人每小时的速度到达某个自动取款机，且每个顾客取走的金额相互独立，期望为 <span class="tex-math">\mu = 500</span> 元，方差为 <span class="tex-math">\sigma^2 = 6000</span>。以 <span class="tex-math">X(t)</span> 表示到 <span class="tex-math">t</span> 为止顾客取走的总金额（忽略顾客取钱的时间）。求 <span class="tex-math">X(5)</span> 的期望和标准差。</p>
</div>

## 四、（12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{N(t), t \ge 0\}</span> 表示一个速率为 <span class="tex-math">\lambda</span> 的 Poisson 过程，而 <span class="tex-math">X</span> 为一独立于该过程的非负随机变量，且 <span class="tex-math">\mathbb{E}X = \mu</span>，<span class="tex-math">\operatorname{Var}(X) = \sigma^2</span>。求 <span class="tex-math">\mathbb{E}[N(X)]</span> 和 <span class="tex-math">\operatorname{Var}[N(X)]</span>。</p>
</div>

## 五、（20 分）

<div class="exam-body" v-pre>
<p>考虑一组独立可重复的随机试验，设每次只能出现 <span class="tex-math">\mathrm{A}</span>、<span class="tex-math">\mathrm{B}</span> 和 <span class="tex-math">\mathrm{C}</span> 三种结果之一，且发生的概率依次为 <span class="tex-math">0.5</span>、<span class="tex-math">0.3</span> 和 <span class="tex-math">0.2</span>。对花样 <span class="tex-math">\mathrm{AAA}</span> 和 <span class="tex-math">\mathrm{ABCAB}</span>，分别求它们首次出现所需平均试验次数。</p>
</div>

## 六、（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{N(t), t \ge 0\}</span> 为一更新过程，且其到达间隔时间 <span class="tex-math">X_1, X_2, \dots</span> 均服从均匀分布 <span class="tex-math">U[1, 3]</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求更新函数 <span class="tex-math">m(t)</span> 的表达式，其中 <span class="tex-math">0 &lt; t &lt; 3</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用关键更新定理求 <span class="tex-math">\lim_{t \to \infty} \int_0^t \mathrm{e}^{-(t-s)} \,\mathrm{d}m(s)</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">Y(t)</span> 表示时刻 <span class="tex-math">t</span> 的剩余寿命，求 <span class="tex-math">\lim_{t \to \infty} \int_0^t Y(s) \,\mathrm{d}s / t</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求 <span class="tex-math">\lim_{t \to \infty} \mathbb{E}[Y(t)]</span>。</p>
</dd>
</dl>
</div>

## 七、（附加题，10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{N_D(t), t \ge 0\}</span> 为一延迟更新过程，且其到达间隔时间 <span class="tex-math">X_1</span> 和 <span class="tex-math">X_2</span> 分别服从参数为 <span class="tex-math">\lambda</span> 和 <span class="tex-math">\mu</span> 的指数分布。试求更新函数 <span class="tex-math">m_d(t)</span> 的精确表达式。</p>
</div>
