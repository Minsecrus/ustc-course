---
title: "2021 年春季学期随机过程中期试卷"
---

# 2021 年春季学期随机过程中期试卷

<div class="exam-links">

[下载 PDF（31 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/stochastic-processes-sms/pdf/2021-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/stochastic-processes-sms/latex/2021-spring-midterm/2021-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(15 points) Let <span class="tex-math">(X_n)_{n\ge 0}</span> and <span class="tex-math">(Y_n)_{n\ge 0}</span> be nonnegative, integrable, and adapted to the filtration <span class="tex-math">(\mathcal{F}_n)_{n\ge 0}</span>. Suppose that <span class="tex-math tex-display">E(X_{n+1} \mid \mathcal{F}_n) \le X_n + Y_n, \quad n \ge 0,</span> with <span class="tex-math">\sum_{n\ge 0} Y_n &lt; \infty</span> a.s. Prove that <span class="tex-math">X_n</span> converges a.s. to a finite limit.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(15 points) Define <span class="tex-math">S_0 = 0</span> and <span class="tex-math">S_n = X_1 + \dots + X_n</span> for any <span class="tex-math">n \ge 1</span>, where <span class="tex-math">X_1, X_2, \dots</span> are independent with <span class="tex-math">EX_n = 0</span> and <span class="tex-math">\operatorname{var}(X_n) = \sigma^2</span> for any <span class="tex-math">n \ge 1</span>. Use the martingale <span class="tex-math">(S_n^2 - n\sigma^2)_{n\ge 0}</span> to prove that if <span class="tex-math">T</span> is a stopping time with <span class="tex-math">ET &lt; \infty</span>, then <span class="tex-math tex-display">ES_T^2 = \sigma^2 ET.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(15 points) Let <span class="tex-math">X = (X_n, n \ge 0)</span> be a Markov chain on the countable state space <span class="tex-math">S</span>. Define <span class="tex-math tex-display">T_x = \inf\{n \ge 1 : X_n = x\}, \quad x \in S,</span> and <span class="tex-math tex-display">N_{y,x} = \sum_{n=0}^{T_x - 1} \mathbf{1}\{X_n = y\}, \quad x, y \in S.</span> Also define <span class="tex-math tex-display">w_{x,y} = P_x(T_y &lt; T_x), \quad x, y \in S.</span> Suppose that <span class="tex-math">x, y \in S</span>, <span class="tex-math">x \ne y</span>, and <span class="tex-math">\rho_{y,x} = P_y(T_x &lt; \infty) = 1</span>. Show that <span class="tex-math tex-display">P_x(N_{y,x} \ge k) = w_{x,y}(1 - w_{y,x})^{k-1}, \quad k \ge 1.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(15 points) Let <span class="tex-math">p</span> be a transition probability on the countable state space <span class="tex-math">S</span>, and for the Markov chain <span class="tex-math">X = (X_n)_{n\ge 0}</span> with the transition probability <span class="tex-math">p</span>, define <span class="tex-math tex-display">T_y = \inf\{n \ge 1 : X_n = y\}, \quad y \in S.</span> Prove that if the transition probability <span class="tex-math">p</span> is irreducible and positive recurrent, then <span class="tex-math tex-display">E_x T_y &lt; \infty, \quad x, y \in S.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(20 points) Given a nonnegative supermartingale <span class="tex-math">X = (X_n)_{n\ge 0}</span> and some stopping times <span class="tex-math">{\tau_0 \le \tau_1 \le \cdots}</span>, show that the sequence <span class="tex-math">(X_{\tau_n})_{n\ge 0}</span> is again a supermartingale. (Hint: Truncate the times <span class="tex-math">\tau_n</span>, and use the conditional Fatou’s lemma.)</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>(20 points) Let <span class="tex-math">S</span> be a countable state space. Prove that for every irreducible, positive recurrent subset <span class="tex-math">S_k \subset S</span>, there exists a unique invariant distribution <span class="tex-math">\nu_k</span> restricted to <span class="tex-math">S_k</span>, and every invariant distribution is a convex combination <span class="tex-math">\sum_k c_k \nu_k</span>.</p>
</dd>
</dl>
</div>
