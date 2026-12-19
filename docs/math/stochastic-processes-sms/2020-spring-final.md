---
title: "2020 年春季学期随机过程期末试卷"
---

# 2020 年春季学期随机过程期末试卷

<div class="exam-links">

[下载 PDF（42 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/stochastic-processes-sms/pdf/2020-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/stochastic-processes-sms/latex/2020-spring-final/2020-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(10 points) Let <span class="tex-math">(X_n)_{n \ge 0}</span> be a submartingale with <span class="tex-math">\sup_{n \ge 0} X_n &lt; \infty</span>. For any <span class="tex-math">n \ge 1</span>, let <span class="tex-math">\xi_n = X_n - X_{n-1}</span> and further suppose that <span class="tex-math">E(\sup_{n \ge 1} \xi_n^+) &lt; \infty</span>. Prove that <span class="tex-math">X_n</span> converges a.s.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(10 points) Let <span class="tex-math">X = (X_n)_{n \ge 0}</span> be a Markov chain with values in the countable state space <span class="tex-math">S</span>. Define <span class="tex-math">T_y = \inf\{n &gt; 0 : X_n = y\}</span> for any <span class="tex-math">y \in S</span> and <span class="tex-math">\rho_{xy} = P_x(T_y &lt; \infty)</span> for any <span class="tex-math">x, y \in S</span>. Use the strong Markov property to prove that <span class="tex-math">\rho_{xz} \ge \rho_{xy}\rho_{yz}</span> for any <span class="tex-math">x, y, z \in S</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(15 points) Let <span class="tex-math">(B_t)_{t \ge 0}</span> be a real Brownian motion started from <span class="tex-math">0</span>. Using a proper zero-one law, show that, a.s., <span class="tex-math tex-display">\limsup_{t \downarrow 0} \frac{B_t}{\sqrt{t}} = +\infty, \quad \liminf_{t \downarrow 0} \frac{B_t}{\sqrt{t}} = -\infty.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(15 points) Let <span class="tex-math">(B_t)_{t \ge 0}</span> be a real Brownian motion started from <span class="tex-math">x &gt; 0</span>. Set <span class="tex-math tex-display">T_0 = \inf\{t \ge 0 : B_t = 0\}.</span> Give the law of <span class="tex-math">\sup_{t \le T_0} B_t</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(15 points) Let <span class="tex-math">X = (X_n)_{n \ge 0}</span> be a Markov chain with values in the finite state space <span class="tex-math">S = (s_1, s_2, \dots, s_m)</span>, and define <span class="tex-math tex-display">\tau = \inf\{n &gt; 0 : X_n = X_0\}.</span> Suppose that <span class="tex-math">X</span> is irreducible, and <span class="tex-math">\pi = (\pi(s))_{s \in S}</span> is a stationary distribution of <span class="tex-math">X</span>. First show that <span class="tex-math">\pi(s) &gt; 0</span> for any <span class="tex-math">s \in S</span>, then compute <span class="tex-math">E_\pi \tau</span>.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>(15 points) Let <span class="tex-math">B = (B_t)_{t \ge 0}</span> be a real Brownian motion started from <span class="tex-math">0</span>. First show that a.s. local maxima exist for the sample paths of <span class="tex-math">B</span>, then show that for any <span class="tex-math">t \ge 0</span>, <span class="tex-math">P(A_t) = 0</span>, where <span class="tex-math tex-display">A_t = \{\text{the time } t \text{ is a time of a local maximum for the sample paths of } B\}.</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>(20 points) In this problem we interpret <span class="tex-math">\mathbb{R}^2</span> as the complex plane. Hence a <span class="tex-math">2</span>-dimensional Brownian motion becomes a complex Brownian motion. A complex-valued stochastic process is called a martingale, if its real and imaginary parts are martingales. Let <span class="tex-math">(B_t)_{t \ge 0}</span> be a complex Brownian motion started in <span class="tex-math">i</span>, the imaginary unit.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Show that <span class="tex-math">(\exp(i\lambda B_t))_{t \ge 0}</span> is a martingale, for any <span class="tex-math">\lambda \in \mathbb{R}</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Let <span class="tex-math">T</span> be the first time when <span class="tex-math">(B_t)_{t \ge 0}</span> hits the real axis. Using a proper optional stopping theorem, show that <span class="tex-math tex-display">E[\exp(i\lambda B_T)] = \exp(-\lambda).</span> <span class="exam-errata">（勘误：此处需限制 <span class="tex-math">\lambda \ge 0</span>；对一般 <span class="tex-math">\lambda \in \mathbb{R}</span> 应为 <span class="tex-math">\exp(-|\lambda|)</span>）</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
