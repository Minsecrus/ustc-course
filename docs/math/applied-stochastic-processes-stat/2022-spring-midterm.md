---
title: "2022 年春季学期实用随机过程期中试卷"
---

# 2022 年春季学期实用随机过程期中试卷

<div class="exam-links">

**试题** / [答案](/math/applied-stochastic-processes-stat/2022-spring-midterm-answers) / [试题+答案](/math/applied-stochastic-processes-stat/2022-spring-midterm-with-answers) · [下载 PDF（61 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-stat/pdf/2022-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-stat/latex/2022-spring-midterm/2022-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（总 16 分，每小题 4 分）设 <span class="tex-math">\{N(t), t \ge 0\}</span> 是速率为 <span class="tex-math">\lambda = 2</span> 的齐次 Poisson 过程，以 <span class="tex-math">S_n</span> 表示第 <span class="tex-math">n</span> 个事件发生时刻。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathrm{E}[N(4) - N(2) \mid N(1) = 5]</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给定 <span class="tex-math">N(5) = 10</span>，求 <span class="tex-math">N(2)</span> 的条件分布。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathrm{E}[S_5 \mid N(1) = 2]</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathrm{Cov}(N(6), N(10))</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（总 25 分，每小题 5 分）假设男性顾客和女性顾客分别以速率 <span class="tex-math">\lambda_1</span> 和 <span class="tex-math">\lambda_2</span> 独立地进入某个酒店，而每个男顾客和女顾客会购物的概率分别为 <span class="tex-math">p_1</span> 和 <span class="tex-math">p_2</span>，且与其他人相互独立。其中，<span class="tex-math">p_1 &gt; 0</span>，<span class="tex-math">p_2 &gt; 0</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">N(t)</span> 表示到时刻 <span class="tex-math">t</span> 为止会购物顾客的人数，问 <span class="tex-math">\{N(t), t \ge 0\}</span> 为一个 Poisson 过程吗？若是，则写出其速率；若否，请说明理由。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>试求第 <span class="tex-math">1</span> 位会购物的顾客是女性的概率。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>试求在第 <span class="tex-math">1</span> 个男顾客进入酒店之前已进入该酒店的女性顾客数的分布律。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>试求在第 <span class="tex-math">1</span> 个会购物的男顾客进入酒店之前已进入该酒店的女性顾客数的分布律。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>假设 <span class="tex-math">\lambda_2 = 8</span>，<span class="tex-math">p_2 = \frac{1}{2}</span>，且会购物的女性顾客以概率 <span class="tex-math">\frac{1}{4}</span> 采购 <span class="tex-math">1</span> 元的商品，以概率 <span class="tex-math">\frac{3}{4}</span> 采购 <span class="tex-math">2</span> 元的商品。以 <span class="tex-math">S(t)</span> 表示时刻 <span class="tex-math">t</span> 之前到达的女性顾客采购的商品总金额，求 <span class="tex-math">\mathrm{P}(S(1) = 4)</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（总 20 分，每小题 5 分）某公司的一部售后服务电话的呼叫次数服从速率为 <span class="tex-math">\lambda</span> 的 Poisson 过程，通话时间 <span class="tex-math">\{X_n, n \ge 1\}</span> 是一列独立随机变量，且均服从参数为 <span class="tex-math">\mu</span> 的指数分布。假设这部售后服务电话在通话时，其它电话打不进来，而空闲时一定会接听呼叫电话。以 <span class="tex-math">N(t)</span> 表示到时刻 <span class="tex-math">t</span> 为止电话打进来的次数。（呼叫速度单位：次/分钟。通话时间单位：分钟。）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>问 <span class="tex-math">\{N(t), t \ge 0\}</span> 是何种随机过程？请说明理由。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>试求一次通话时没能打进来的电话的平均次数。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>对充分大的 <span class="tex-math">t</span>，试求时刻 <span class="tex-math">t</span> 电话处于通话中的概率。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>试求下列极限： <span class="tex-math tex-display">\lim_{n \to \infty} \frac{\mathrm{E}[N(t)]}{t}</span> <span class="exam-errata">（勘误：原文极限下标误写为 <span class="tex-math">n \to \infty</span>，应为 <span class="tex-math">t \to \infty</span>。）</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（总 24 分，每种解法各 12 分）现考虑一系列独立重复试验，每次试验抛掷一枚均匀的骰子，以 <span class="tex-math">W_n</span> 表示第 <span class="tex-math">n</span> 次抛骰子掷出的点数。试验一直进行到连续抛出四个点数同奇数或者同偶数为止。试用两种不同的方法求抛掷次数 <span class="tex-math">T</span> 的期望。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（总 15 分，第 <span class="tex-math">1</span> 小题 5 分，第二小题每种解法各 5 分）现考虑独立重复试验，每次试验抛掷一枚均匀骰子，试验一直进行到抛出点数 <span class="tex-math">6</span> 为止。记 <span class="tex-math">N</span> 为抛掷骰子的总次数，<span class="tex-math">S</span> 为到试验结束时累计抛出的点数之和。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>当 <span class="tex-math">n &gt; 1</span> 时，求 <span class="tex-math">\mathrm{E}[S \mid N = n]</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>试用两种方法求 <span class="tex-math">\mathrm{E}[S]</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
