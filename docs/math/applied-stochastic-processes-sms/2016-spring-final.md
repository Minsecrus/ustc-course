---
title: "2016 年春季学期应用随机过程期末试卷"
---

# 2016 年春季学期应用随机过程期末试卷

<div class="exam-links">

[下载 PDF（64 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/applied-stochastic-processes-sms/pdf/2016-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/applied-stochastic-processes-sms/latex/2016-spring-final/2016-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<p>本试卷总假设 <span class="tex-math">(\Omega, \mathcal{F}, \mathbb{P})</span> 是一个概率空间，<span class="tex-math">(\mathcal{F}_t)_{t \ge 0}</span> 是它上面一个递增的 <span class="tex-math">\sigma</span> 代数流，<span class="tex-math">B = (B(t))_{t \ge 0}</span> 是一个 <span class="tex-math">(\mathcal{F}_t)</span>-布朗运动.</p>
<p><strong>题目 1</strong>(a) 设 <span class="tex-math">\Delta : 0 = t_0 &lt; t_1 &lt; \cdots &lt; t_n = t</span> 是 <span class="tex-math">[0, t]</span> 的一个划分，证明 <span class="tex-math tex-display">\lim_{|\Delta| \to 0} \mathbb{E}\left|\sum_{i \in \Delta} |B_{t_i} - B_{t_{i-1}}|^2 - t\right|^2 = 0.</span></p>
<dl class="exam-list">
<dt><span>(b)</span></dt>
<dd>
<p>构造出 <span class="tex-math">[0, t]</span> 的一列划分 <span class="tex-math">\Delta_1 \subset \Delta_2 \subset \cdots</span> 满足 <span class="tex-math">|\Delta_n| \to 0</span>，并且对任意的 <span class="tex-math">t \ge 0</span>， <span class="tex-math tex-display">\lim_{n \to \infty} \sum_{i \in \Delta_n} |B_{t_i} - B_{t_{i-1}}|^2 = t, \quad \textit{a.s.}</span></p>
</dd>
</dl>
<p><strong>题目 2</strong>对任意的 <span class="tex-math">a \in \mathbb{R}</span>，定义 <span class="tex-math">\tau_a = \inf\{t &gt; 0 : B(t) = a\}</span>. 对 <span class="tex-math">-\infty &lt; a &lt; x &lt; b &lt; \infty</span>，令 <span class="tex-math">\tau = \min\{\tau_a, \tau_b\}</span>.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>在初始条件 <span class="tex-math">B(0) = x</span> 下，写出 <span class="tex-math">\tau_b</span> 的分布<u>（仅写答案）</u>，并且计算 <span class="tex-math">\mathbb{P}_x(\tau_b &lt; \infty)</span> 和 <span class="tex-math">\mathbb{E}_x \tau_b</span>. 这里 <span class="tex-math">\mathbb{P}_x</span> 和 <span class="tex-math">\mathbb{E}_x</span> 分别表示在初始条件为 <span class="tex-math">B(0) = x</span> 下的概率和期望.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>证明 <span class="tex-math">\mathbb{P}_x(\tau &lt; \infty) = 1</span>，<span class="tex-math">\mathbb{E}_x \tau &lt; \infty</span>.（提示：首先证明 <span class="tex-math">\mathbb{P}_x(\tau &gt; 1) \le \theta &lt; 1</span>，然后利用强马氏性证明 <span class="tex-math">\mathbb{P}_x(\tau &gt; n) \le \theta^n</span>.）</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>证明 <span class="tex-math">(B_{t \wedge \tau_a \wedge \tau_b})_{t \ge 0}</span> 是一致可积鞅.</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>求 <span class="tex-math">\mathbb{P}_x(\tau_a &gt; \tau_b)</span>?</p>
</dd>
</dl>
<p><strong>题目 3</strong>分别利用鞅的定义和 <em>Itô</em> 公式两种方法证明下列过程是鞅：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">M_1(t) = B^2(t) - t</span>,</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">M_2(t) = B^3(t) - 3tB(t)</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p><span class="tex-math">M_3(t) = e^{\lambda B_t - \frac{\lambda^2}{2}t}</span>，<span class="tex-math">\lambda &gt; 0</span> 是常数.</p>
</dd>
</dl>
<p><strong>题目 4</strong>考虑下列随机微分方程 <span class="tex-math tex-display">dX(t) = -X(t)\,dt + dB(t), \quad X(0) = 1.</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>求出它的解 <span class="tex-math">X(t)</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>计算 <span class="tex-math">X(t)</span> 的期望和方差.</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>给出 <span class="tex-math">X(t)</span> 的分布，和它的极限分布.</p>
</dd>
</dl>
<p><span>注：原卷题目 1(b) 中 <span class="tex-math">[0, t]</span> 及题目 2(b) 提示中两处 <span class="tex-math">\le</span> 均为原卷手写订正（原印刷体分别为 <span class="tex-math">[0, 1]</span> 与 <span class="tex-math">&lt;</span>）；题目 2(a) 中“（仅写答案）”下有手写下划线。</span></p>
</div>
