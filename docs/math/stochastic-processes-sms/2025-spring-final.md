---
title: "2025 年春季学期随机过程期末试卷"
---

# 2025 年春季学期随机过程期末试卷

<div class="exam-links">

[下载 PDF（61 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/stochastic-processes-sms/pdf/2025-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/stochastic-processes-sms/latex/2025-spring-final/2025-spring-final.tex)

</div>

## 一、（15 分）

<div class="exam-body" v-pre>
<p>Customers arrive at a post office according to a Poisson process <span class="tex-math">(N(t), t \ge 0)</span> of rate <span class="tex-math">\lambda = 4</span>. When a customer arrives, with probability <span class="tex-math">\frac{1}{5}</span> he receives service immediately. Let <span class="tex-math">\tilde{N}(t)</span> denote the number of customers who arrive in the time interval <span class="tex-math">[0,t]</span> and are serviced immediately.</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>Explain why <span class="tex-math">\tilde{N}(t), t \ge 0</span> has independent increments.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>Determine the probability <span class="tex-math">\mathbb{P}(\tilde{N}(t) = k)</span> for <span class="tex-math">t &gt; 0, k \ge 1</span>.</p>
</dd>
</dl>
</div>

## 二、（20 分）

<div class="exam-body" v-pre>
<p>Let <span class="tex-math">\{B_t\}_{t \ge 0}</span> be a Brownian motion. Show that for <span class="tex-math">\alpha &gt; \frac{1}{2}</span>, <span class="tex-math tex-display">\lim_{n \to \infty} \frac{\sup_{n \le t \le n+1} B_t}{n^\alpha} = 0, \quad \text{a.s.}</span> (Hint: you may use the fact that <span class="tex-math">S_t = \sup_{0 \le s \le t} B_s</span> has the same distribution as <span class="tex-math">|B_t|</span>) <span class="exam-note">（注：Part of GTM274, Exercise 2.25.）</span></p>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<p>Let <span class="tex-math">(\Omega, \mathcal{F}, \{\mathcal{F}_t\}, \mathbb{P})</span> be a filtered probability space.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Let <span class="tex-math">S</span> be a stopping time and <span class="tex-math">T</span> an <span class="tex-math">\mathcal{F}_S</span>-measurable random variable with <span class="tex-math">S \le T</span>. Prove that <span class="tex-math">T</span> is a stopping time.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Let <span class="tex-math">\{X(t)\}_{t \ge 0}</span> be an adapted, right continuous stochastic process. Let <span class="tex-math">O</span> be an open set. Define <span class="tex-math tex-display">T_O = \inf\{t \ge 0; X_t \in O\}</span> Prove that <span class="tex-math">T_O</span> is a stopping time w.r.t. <span class="tex-math">\{\mathcal{F}_{t+}\}_{t \ge 0}</span>.</p>
</dd>
</dl>
<p><span class="exam-note">（注：GTM274, Proposition 3.9.）</span></p>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p>Let <span class="tex-math">\{X_t\}_{t \in [0,\infty)}</span> be an <span class="tex-math">(\mathcal{F}_t)</span> submartingale. Show that for <span class="tex-math">T &gt; 0</span>, <span class="tex-math tex-display">\sup_{0 \le t \le T} \mathbb{E}[|X_t|] &lt; \infty</span> <span class="exam-note">（注：GTM274, Proposition 3.13.）</span></p>
</div>

## 五、（20 分）

<div class="exam-body" v-pre>
<p>Let <span class="tex-math">\{B_t\}_{t \ge 0}</span> be an <span class="tex-math">(\mathcal{F}_t)</span> Brownian motion started from <span class="tex-math">0</span>. For <span class="tex-math">x \in \mathbb{R}</span>, let <span class="tex-math">T_x = \inf\{t \ge 0; B_t = x\}</span>. Fix two real numbers <span class="tex-math">a</span> and <span class="tex-math">b</span> with <span class="tex-math">a &lt; 0 &lt; b</span> and set <span class="tex-math">T = T_a \wedge T_b</span>. Show that for <span class="tex-math">\lambda &gt; 0</span> <span class="tex-math tex-display">\mathbb{E}[\exp(-\lambda T)] = \frac{\cosh\bigl(\frac{b+a}{2}\sqrt{\lambda}\bigr)}{\cosh\bigl(\frac{b-a}{2}\sqrt{\lambda}\bigr)}</span> <span class="exam-errata">（勘误：原文两处根号内为 <span class="tex-math">\sqrt{\lambda}</span>；对标准布朗运动应为 <span class="tex-math">\sqrt{2\lambda}</span>，即 <span class="tex-math">\frac{\cosh\bigl(\frac{b+a}{2}\sqrt{2\lambda}\bigr)}{\cosh\bigl(\frac{b-a}{2}\sqrt{2\lambda}\bigr)}</span>）</span> <span class="exam-note">（注：GTM274, Exercise 3.27(1).）</span></p>
</div>

## 六、（20 分）

<div class="exam-body" v-pre>
<p>Let <span class="tex-math">E</span> be a compact Polish space. Let <span class="tex-math">\{Q_t\}</span> be a Feller semigroup on <span class="tex-math">C(E)</span><span class="exam-note">（注：原注：apparently referring to <span class="tex-math">C_0(E)</span>, similarly hereinafter）</span> with the generator <span class="tex-math">L</span>. Denote by <span class="tex-math">(X_t, t \ge 0)</span> the right continuous Markov process with the semigroup <span class="tex-math">\{Q_t\}</span>.</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>Let <span class="tex-math">f \in D(L)</span> with <span class="tex-math">h = Lf</span>. Show that under the probability measure <span class="tex-math">\mathbb{P}_x</span>, <span class="tex-math tex-display">M_t = f(X_t) - \int_0^t h(X_s)\,\mathrm{d}s, \quad t \ge 0</span> is a martingale w.r.t. <span class="tex-math">\mathcal{F}_t = \sigma(X_s, 0 \le s \le t), t \ge 0</span> and deduce that for <span class="tex-math">s &lt; t</span>, <span class="tex-math tex-display">\mathbb{E}_x[f(X_t) \mid \mathcal{F}_s] = f(X_s) + \mathbb{E}_x\left[\int_s^t h(X_u)\,\mathrm{d}u \;\middle|\; \mathcal{F}_s\right]</span></p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>Use (i) to prove that for any <span class="tex-math">f, g \in C(E)</span>, <span class="tex-math tex-display">\mathbb{E}_x[f(X_t)g(X_{t-})] = \mathbb{E}_x[f(X_{t-})g(X_{t-})]</span></p>
</dd>
</dl>
<p><span class="exam-note">（注：GTM274, Exercise 6.27.）</span></p>
</div>
