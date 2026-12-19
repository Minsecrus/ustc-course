---
title: "2026 年春季学期实用随机过程期中试卷"
---

# 2026 年春季学期实用随机过程期中试卷

<div class="exam-links">

[下载 PDF（61 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2026-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2026-spring-midterm/2026-spring-midterm.tex)

</div>

## 一、（24 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{N(t), t \ge 0\}</span> 表示一个速率为 <span class="tex-math">\lambda</span> 的 Poisson 过程，而 <span class="tex-math">S_n</span> 为其第 <span class="tex-math">n</span> 个事件的发生时刻。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对任意 <span class="tex-math">s, t &gt; 0</span>，求 <span class="tex-math">\mathrm{E}[N(t) \mid N(s) = 1]</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对任意 <span class="tex-math">s, t &gt; 0</span>，求协方差 <span class="tex-math">\mathrm{Cov}(N(s), N(t))</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">S_{N(t)}</span> 的分布函数 <span class="tex-math">F_t(x)</span>，这里约定 <span class="tex-math">S_0 = 0</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求在 <span class="tex-math">N(t) = n</span> 条件下 <span class="tex-math">S_k</span> 的条件密度函数，其中 <span class="tex-math">1 \le k \le n</span>。</p>
</dd>
</dl>
</div>

## 二、（12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{N(t), t \ge 0\}</span> 是一个速率为 <span class="tex-math">\lambda</span> 的 Poisson 过程。若记随机变量 <span class="tex-math">X(t) = \frac{1}{t}\int_0^t N(s)\,\mathrm{d}s</span>，分别求其期望 <span class="tex-math">\mathrm{E}[X(t)]</span> 与方差 <span class="tex-math">\mathrm{Var}[X(t)]</span>。</p>
</div>

## 三、（16 分）

<div class="exam-body" v-pre>
<p>设一台机器受到的冲击服从一个速率为 <span class="tex-math">\lambda</span> 的 Poisson 过程，而每次冲击对机器造成的伤害为一列独立同分布的随机变量，且服从参数为 <span class="tex-math">\mu</span> 的指数分布。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">D(t)</span> 表示 <span class="tex-math">t &gt; 0</span> 时刻为止该机器受到的累积伤害，求其期望 <span class="tex-math">\mathrm{E}[D(t)]</span> 及方差 <span class="tex-math">\mathrm{Var}[D(t)]</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若累积伤害超过给定的阈值 <span class="tex-math">A &gt; 0</span>，则该机器就会立即停止工作。求该机器能正常工作的平均时间。</p>
</dd>
</dl>
</div>

## 四、（18 分）

<div class="exam-body" v-pre>
<p>设顾客以速率为 <span class="tex-math">\lambda</span> 的 Poisson 过程到达仅有一个服务窗口的银行。假定服务时间的期望为 <span class="tex-math">\mu</span>，且到达的顾客只在服务窗口空闲时才会进入，否则就离开。现以 <span class="tex-math">N(t)</span> 表示 <span class="tex-math">t</span> 时刻为止接受服务的顾客数。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若初始时刻为空闲状态，问 <span class="tex-math">\{N(t), t \ge 0\}</span> 为什么过程？简要说明理由。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\lim_{t \to \infty} m(t)/t</span>，其中 <span class="tex-math">m(t) = \mathrm{E}[N(t)]</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>当 <span class="tex-math">t \to \infty</span> 时，求到达的顾客会进入银行的极限概率。</p>
</dd>
</dl>
</div>

## 五、（20 分）

<div class="exam-body" v-pre>
<p>独立重复掷一枚均匀六面骰子，设模式 <span class="tex-math">A = 121</span> 和 <span class="tex-math">B = 112</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>分别求模式 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 首次出现所需平均抛掷次数。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求模式 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 至少有一个出现所需的平均抛掷次数。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求模式 <span class="tex-math">A</span> 比 <span class="tex-math">B</span> 先出现的概率。</p>
</dd>
</dl>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{N(t), t \ge 0\}</span> 为一更新过程，且其时间间隔的分布函数 <span class="tex-math">F</span> 非格点，且期望 <span class="tex-math">\mu</span> 有限。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对任意时刻 <span class="tex-math">t &gt; 0</span>，以 <span class="tex-math">A(t)</span> 和 <span class="tex-math">Y(t)</span> 分别表示年龄和剩余寿命。证明：对任意 <span class="tex-math">x, y &gt; 0</span>， <span class="tex-math tex-display">\lim_{t \to \infty} \mathrm{P}(A(t) &gt; x, Y(t) &gt; y) = \frac{1}{\mu} \int_{x+y}^{\infty} \bar{F}(s)\,\mathrm{d}s,</span> 其中 <span class="tex-math">\bar{F}(s) = 1 - F(s)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（附加题，10 分）若对任意 <span class="tex-math">t &gt; 0</span>，<span class="tex-math">A(t)</span> 与 <span class="tex-math">Y(t)</span> 均相互独立，证明：<span class="tex-math">\{N(t), t \ge 0\}</span> 为一 Poisson 过程。</p>
</dd>
</dl>
</div>
