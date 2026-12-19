---
title: "2019 年春季学期随机过程期末试卷"
---

# 2019 年春季学期随机过程期末试卷

<div class="exam-links">

[下载 PDF（40 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/stochastic-processes-sms/pdf/2019-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/stochastic-processes-sms/latex/2019-spring-final/2019-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>Let <span class="tex-math">p</span> be a transition probability on a countable state space <span class="tex-math">S</span>. For the Markov chain <span class="tex-math">X = (X_n)_{n \ge 0}</span> with transition probability <span class="tex-math">p</span>, and <span class="tex-math">A \subset S</span>, define <span class="tex-math tex-display">V_A = \inf\{n \ge 0 : X_n \in A\}.</span> Also define <span class="tex-math">f(x) = E_x V_A</span> for <span class="tex-math">x \in S</span>. Clearly <span class="tex-math">f(x) = 0</span> for every <span class="tex-math">x \in A</span>. Now, first show that <span class="tex-math tex-display">f(x) = 1 + \sum_y p(x,y)f(y), \quad x \in A^c;</span> then for any bounded function <span class="tex-math">g</span> on <span class="tex-math">S</span> satisfying <span class="tex-math tex-display">g(x) = 1 + \sum_y p(x,y)g(y), \quad x \in A^c,</span> show that <span class="tex-math">g(X_{n \wedge V_A}) + n \wedge V_A</span> is a martingale.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>Let <span class="tex-math">(B_t)_{t \ge 0}</span> be a real Brownian motion started from <span class="tex-math">0</span> and for every <span class="tex-math">a \ge 0</span> set <span class="tex-math tex-display">T_a = \inf\{t \ge 0 : B_t = a\}.</span> Show that the process <span class="tex-math">(T_a)_{a \ge 0}</span> has stationary independent increments.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>Let <span class="tex-math">(B_t)_{t \ge 0}</span> be a real Brownian motion started from <span class="tex-math">0</span> and for every <span class="tex-math">a \ge 0</span> set <span class="tex-math tex-display">T_a = \inf\{t \ge 0 : B_t = a\}.</span> Show that the process <span class="tex-math">(T_a)_{a \ge 0}</span> has the following scaling property: For every <span class="tex-math">\lambda &gt; 0</span>, <span class="tex-math">(T_{\lambda a})_{a \ge 0} \overset{d}{=} (\lambda^2 T_a)_{a \ge 0}</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>Let <span class="tex-math">B_t = (B_t^1, B_t^2, \cdots, B_t^d)</span> be a <span class="tex-math">d</span>-dimensional Brownian motion started from <span class="tex-math">0</span>. Use <span class="tex-math">|x|</span> to denote the Euclidean distance between the two points <span class="tex-math">x</span> and <span class="tex-math">0</span> in <span class="tex-math">\mathbb{R}^d</span> and for every <span class="tex-math">a &gt; 0</span> set <span class="tex-math tex-display">U_a = \inf\{t \ge 0 : |B_t| = a\}.</span> Compute <span class="tex-math">E[U_a]</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>Let <span class="tex-math">(B_t)_{t \ge 0}</span> be an <span class="tex-math">(\mathscr{F}_t)</span>-Brownian motion started from <span class="tex-math">0</span>, and for <span class="tex-math">a &gt; 0</span> set <span class="tex-math tex-display">\sigma_a = \inf\{t \ge 0 : B_t \le t - a\}.</span> Assume that you have already shown that <span class="tex-math">\sigma_a</span> is a stopping time and that <span class="tex-math">\sigma &lt; \infty</span> a.s.<span class="exam-errata">（勘误：原文写作 <span class="tex-math">\sigma &lt; \infty</span>，疑为 <span class="tex-math">\sigma_a &lt; \infty</span>）</span> Now using an appropriate exponential martingale, show that, for every <span class="tex-math">\lambda \ge 0</span>, <span class="tex-math tex-display">E[\exp(-\lambda \sigma_a)] = \exp(-a(\sqrt{1+2\lambda} - 1)).</span></p>
</dd>
</dl>
</div>
