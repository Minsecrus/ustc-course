---
title: "2026 年春季学期随机过程期末试卷"
---

# 2026 年春季学期随机过程期末试卷

<div class="exam-links">

[下载 PDF（31 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/stochastic-processes-sms/pdf/2026-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/stochastic-processes-sms/latex/2026-spring-final/2026-spring-final.tex)

</div>

## 一、【15 分】

<div class="exam-body" v-pre>
<p>Let <span class="tex-math">N_t, t \ge 0</span> be a Poisson process of rate <span class="tex-math">\lambda</span>. <span class="tex-math">N_t</span> denotes the number of customers who arrive at a certain supermarket by time <span class="tex-math">t</span>. Suppose that the probability that a customer buys something from the supermarket is <span class="tex-math">\frac{2}{3}</span>. Let <span class="tex-math">\widetilde{N}_t</span> denote the number of customers who buy something from the supermarket by time <span class="tex-math">t</span>. Determine the probability <span class="tex-math">P(\widetilde{N}_t = k)</span>.</p>
</div>

## 二、【30 分】

<div class="exam-body" v-pre>
<p>Let <span class="tex-math">\{B_t\}_{t \ge 0}</span> be a Brownian motion started from <span class="tex-math">0</span>.</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>Prove <span class="tex-math tex-display">\lim_{t \to \infty} \frac{B_t}{t} = 0</span> almost surely.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>Define the stopping time <span class="tex-math tex-display">T = \inf\{t \ge 0; B_t \le 2t - 2\}.</span> Explain why <span class="tex-math">T &lt; \infty</span> almost surely.</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>For <span class="tex-math">\lambda &gt; 0</span>, determine the Laplace transform <span class="tex-math tex-display">E[\exp(-\lambda T)].</span></p>
</dd>
</dl>
</div>

## 三、【15 分】

<div class="exam-body" v-pre>
<p>Let <span class="tex-math">\{X_t, t \ge 0\}</span> be an adapted process with continuous paths on a filtered probability space <span class="tex-math">(\Omega, \mathcal{F}, \mathcal{F}_t, P)</span>. Let <span class="tex-math">T</span> be a finite stopping time. Show that <span class="tex-math">X_T</span> is <span class="tex-math">\mathcal{F}_T</span>-measurable.</p>
</div>

## 四、【15 分】

<div class="exam-body" v-pre>
<p>Let <span class="tex-math">\{X_t\}_{t \in [0,\infty)}</span> be an <span class="tex-math">(\mathcal{F}_t)</span>-nonnegative supermartingale with right continuous paths. Prove that as <span class="tex-math">t \to \infty</span>, <span class="tex-math">X_t</span> converges almost surely to a random variable <span class="tex-math">X_\infty</span>, and moreover <span class="tex-math tex-display">E[X_\infty \mid \mathcal{F}_t] \le X_t, \quad t \ge 0.</span></p>
</div>

## 五、【25 分】

<div class="exam-body" v-pre>
<p>Let <span class="tex-math">B = (B_t)_{t \ge 0}</span> be a Brownian motion and define <span class="tex-math">X_t = |B_t|, t \ge 0</span>. For <span class="tex-math">t &gt; 0</span>, we set <span class="tex-math tex-display">p_t(z) = \frac{1}{\sqrt{2\pi t}}\exp\!\left(-\frac{z^2}{2t}\right), \quad z \in \mathbb{R}.</span> For a bounded measurable function <span class="tex-math">f</span> on <span class="tex-math">\mathbb{R}_+</span>, define the operator <span class="tex-math tex-display">Q_t f(x) = \int_0^\infty (p_t(y - x) + p_t(y + x))f(y)\,\mathrm{d}y, \quad x \ge 0,</span> and <span class="tex-math">Q_0 f = f</span>. Let <span class="tex-math tex-display">\mathcal{F}_t = \sigma(B_u, u \le t).</span> Prove that <span class="tex-math">(X_t)_{t \ge 0}</span> is a Markov process with respect to the filtration <span class="tex-math">(\mathcal{F}_t)_{t \ge 0}</span> with the transition semigroup <span class="tex-math">(Q_t)_{t \ge 0}</span>, namely <span class="tex-math tex-display">E[f(X_{t+s}) \mid \mathcal{F}_s] = Q_t f(X_s)</span> for any bounded function <span class="tex-math">f</span> on <span class="tex-math">\mathbb{R}_+</span>.</p>
</div>
