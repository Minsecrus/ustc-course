---
title: "2019 年春季学期随机过程中期试卷"
---

# 2019 年春季学期随机过程中期试卷

<div class="exam-links">

[下载 PDF（28 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/stochastic-processes-sms/pdf/2019-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/stochastic-processes-sms/latex/2019-spring-midterm/2019-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>Suppose that <span class="tex-math">X^1 = (X^1_n)_{n \ge 0}</span> and <span class="tex-math">X^2 = (X^2_n)_{n \ge 0}</span> are two supermartingales with respect to the filtration <span class="tex-math">(\mathcal{F}_n)_{n \ge 0}</span>, and <span class="tex-math">N</span> is a stopping time with respect to <span class="tex-math">(\mathcal{F}_n)_{n \ge 0}</span> such that <span class="tex-math">X^1_N \ge X^2_N</span> on <span class="tex-math">\{N &lt; \infty\}</span>. Define <span class="tex-math">Y = (Y_n)_{n \ge 0}</span> by <span class="tex-math tex-display">Y_n = X^1_n 1_{\{n \le N\}} + X^2_n 1_{\{n &gt; N\}}.</span> Prove that <span class="tex-math">Y = (Y_n)_{n \ge 0}</span> is a supermartingale with respect to <span class="tex-math">(\mathcal{F}_n)_{n \ge 0}</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>Let <span class="tex-math">X = (X_n)_{n \ge 0}</span> be a Markov chain with values in the countable state space <span class="tex-math">S</span>. Define <span class="tex-math tex-display">T_y = \inf\{n &gt; 0 : X_n = y\}</span> for any <span class="tex-math">y \in S</span> and <span class="tex-math tex-display">\rho_{xy} = P_x(T_y &lt; \infty)</span> for any <span class="tex-math">x, y \in S</span>. Use the strong Markov property to prove that <span class="tex-math tex-display">\rho_{xz} \ge \rho_{xy}\rho_{yz}</span> for any <span class="tex-math">x, y, z \in S</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>Define <span class="tex-math">S_0 = 0</span> and <span class="tex-math">S_n = X_1 + \cdots + X_n</span> for any <span class="tex-math">n \ge 1</span>, where <span class="tex-math">X_1, X_2, \cdots</span> are independent with <span class="tex-math">EX_n = 0</span> and <span class="tex-math">\operatorname{var}(X_n) = \sigma^2</span> for any <span class="tex-math">n \ge 1</span>. Use the martingale <span class="tex-math">(S_n^2 - n\sigma^2)_{n \ge 0}</span> to prove that if <span class="tex-math">T</span> is a stopping time with <span class="tex-math">ET &lt; \infty</span>, then <span class="tex-math tex-display">ES_T^2 = \sigma^2 ET.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>Let <span class="tex-math">p</span> be a transition probability on the countable state space <span class="tex-math">S</span>, and for the Markov chain <span class="tex-math">X = (X_n)_{n \ge 0}</span> with the transition probability <span class="tex-math">p</span>, define <span class="tex-math tex-display">T_y = \inf\{n &gt; 0 : X_n = y\}</span> for any <span class="tex-math">y \in S</span>. Prove that if the transition probability <span class="tex-math">p</span> is irreducible and positive recurrent, then <span class="tex-math tex-display">E_x T_y &lt; \infty</span> for any <span class="tex-math">x, y \in S</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>Let <span class="tex-math">X = (X_n)_{n \ge 0}</span> be a martingale with values in <span class="tex-math">\mathbf{Z}_+ = \{0, 1, 2, \cdots\}</span>, such that <span class="tex-math">X_0 = a</span>, <span class="tex-math">|X_{n+1} - X_n| \le 1</span> for any <span class="tex-math">n \ge 0</span>, and <span class="tex-math">\lim_{n \to \infty} X_n = b \le a</span>. Define <span class="tex-math">M = \sup_{n \ge 0} X_n</span>. Compute <span class="tex-math">p_c = P(M = c)</span> for all <span class="tex-math">c \in \mathbf{Z}_+</span>.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>Let <span class="tex-math">X = (X_n)_{n \ge 0}</span> be a Markov chain with values in the countable state space <span class="tex-math">S</span>, and define <span class="tex-math tex-display">\tau = \inf\{n &gt; 0 : X_n = X_0\}.</span> Suppose that <span class="tex-math">\pi</span> is a stationary distribution of <span class="tex-math">X</span>. Compute <span class="tex-math">E_\pi \tau</span>.</p>
</dd>
</dl>
</div>
