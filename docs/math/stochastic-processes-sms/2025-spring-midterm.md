---
title: "2025 年春季学期随机过程中期试卷"
---

# 2025 年春季学期随机过程中期试卷

<div class="exam-links">

[下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/stochastic-processes-sms/pdf/2025-spring-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/stochastic-processes-sms/latex/2025-spring-midterm/2025-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<p><span>注：原试卷为英文，试题主要由回忆得到，部分记号可能与原题不同</span></p>
<p><strong>题目 1.</strong>对于 <span class="tex-math">\sigma</span> 域 <span class="tex-math">\mathcal{F}</span> 和随机变量 <span class="tex-math">X \in \mathcal{F}</span>，<span class="tex-math">E|X| &lt; \infty</span>，考虑有界凸函数 <span class="tex-math">\varphi(x)</span>，若已知 <span class="tex-math tex-display">E[\varphi(X)] = E[\varphi(E[X \mid \mathcal{F}])],</span> 证明 <span class="tex-math tex-display">E[\varphi(X) \mid \mathcal{F}] = \varphi(E[X \mid \mathcal{F}]).</span> （提示：你可以使用 Jensen 不等式）</p>
<p><strong>题目 2.</strong>考虑一列平方可积的随机变量 <span class="tex-math">\{X_n\}</span>，若 <span class="tex-math">\{S_n = \sum_{k=0}^n X_k\}</span> 为关于一族 <span class="tex-math">\sigma</span> 域 <span class="tex-math">\{\mathcal{F}_n, n \ge 0\}</span> 的鞅，证明 <span class="tex-math tex-display">E[S_n^2] = E\left[\sum_{k=0}^n X_k^2\right].</span></p>
<p><strong>题目 3.</strong><span class="tex-math">\{X_n\}</span> 为一列独立同分布的随机变量，满足 <span class="tex-math">P(X_n = -1) = \frac{1}{2}, P(X_n = 1) = \frac{1}{2}</span>；<span class="tex-math">\mathcal{F}_n = \sigma(X_1, \dots, X_n)</span> 为自然滤流；考虑简单对称随机游走 <span class="tex-math">S_n = \sum_{k=1}^n X_k, S_0 = 0</span> 和停时 <span class="tex-math">T</span> 满足 <span class="tex-math">ET &lt; \infty</span>，证明：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><span class="tex-math">\{S_n^2 - n\}</span> 是关于 <span class="tex-math">\mathcal{F}_n</span> 的鞅；</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p><span class="tex-math">ET = E[S_T^2]</span></p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p><span class="tex-math">E[S_T] = 0</span></p>
</dd>
</dl>
<p><strong>题目 4.</strong><span class="tex-math">\{X_n\}</span> 为 Markov 链，转移矩阵为 <span class="tex-math">(p(x, y))</span>；记 <span class="tex-math">p^n(x, y) = P_x(X_n = y)</span>，<span class="tex-math">T_x = \inf\{k \ge 0;\, {X_k = x}\}</span>，<span class="tex-math">f^n(x, y) = P_x(T_y = n)</span>，证明 <span class="tex-math tex-display">p^n(x, y) = \sum_{k=1}^n f^k(x, y) p^{n-k}(y, y).</span></p>
<p><strong>题目 5.</strong><span class="tex-math">\{X_n\}</span> 是状态空间为 <span class="tex-math">S</span> 的 Markov 链，转移矩阵为 <span class="tex-math">(p(x, y))</span>；对 <span class="tex-math">a \in S</span>，记 <span class="tex-math">\tau_a = \inf\{k; X_k = a\}</span>；<span class="tex-math">\mathcal{F}_n = \sigma(X_1, \dots, X_n)</span> 为自然滤流；对于 <span class="tex-math">\alpha &gt; 0</span>，满足以下条件的有界函数 <span class="tex-math">h</span> 被称作 <span class="tex-math">\alpha</span>-上调和函数（<span class="tex-math">\alpha</span>-superharmonic function） <span class="tex-math tex-display">\sum_{y \in S} p(x, y) h(y) \le e^{\alpha} h(x)</span> 证明：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>对于 <span class="tex-math">\alpha</span>-上调和函数 <span class="tex-math">h(y)</span>，<span class="tex-math">\{e^{-\alpha n} h(X_n)\}</span> 是关于 <span class="tex-math">\mathcal{F}_n</span> 的上鞅</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>对于 <span class="tex-math">\alpha</span>-上调和函数 <span class="tex-math">h(y)</span>，记 <span class="tex-math">p^n(x, y) = P_x(X_n = y)</span>，有 <span class="tex-math tex-display">\sum_{y \in S} p^n(x, y) h(y) \le e^{n\alpha} h(x)</span></p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p><span class="tex-math">h(y) = E_y[e^{-\alpha \tau_a}]</span> 为 <span class="tex-math">\alpha</span>-上调和函数。</p>
</dd>
</dl>
<p><strong>题目 6.</strong><span class="tex-math">\{X_n\}</span> 是状态空间为 <span class="tex-math">S</span> 的 Markov 链，转移矩阵为 <span class="tex-math">(p(x, y))</span>；给定其平稳分布 <span class="tex-math">\pi(y)</span>，证明：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><span class="tex-math tex-display">\sum_{x \in S} p^n(x, y) \pi(x) = \pi(y)</span></p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>如果 <span class="tex-math">p</span> 不可约，则对任意的 <span class="tex-math">x \in S</span> 有 <span class="tex-math">\pi(x) &gt; 0</span></p>
</dd>
</dl>
</div>

## 英文原卷

<div class="exam-body" v-pre>
<p><strong>一、【10 分】</strong></p>
<p>Let <span class="tex-math">\mathcal{F}</span> be a <span class="tex-math">\sigma</span>-field. Let <span class="tex-math">X</span> be a bounded random variable and <span class="tex-math">\psi</span> a convex function. Prove that if <span class="tex-math">E[\psi(X)] = E\bigl[\psi\bigl(E[X \mid \mathcal{F}]\bigr)\bigr]</span>, then <span class="tex-math tex-display">E[\psi(X) \mid \mathcal{F}] = \psi\bigl(E[X \mid \mathcal{F}]\bigr).</span> (You may use Jensen’s inequality.)</p>
<p><strong>二、【15 分】</strong></p>
<p>Let <span class="tex-math">\{X_n\}_{n \ge 0}</span> be a sequence of square integrable random variables. Suppose <span class="tex-math">\{S_n = \sum_{k=0}^n X_k\}_{n \ge 0}</span> is a martingale w.r.t. a family of <span class="tex-math">\sigma</span>-fields <span class="tex-math">\mathcal{F}_n, n \ge 0</span>. Prove <span class="tex-math tex-display">E[S_n^2] = E\left[\sum_{k=0}^n X_k^2\right].</span></p>
<p><strong>三、【25 分】</strong></p>
<p>Let <span class="tex-math">\{X_n\}_{n \ge 0}</span> be i.i.d. random variables with <span class="tex-math">P(X_i = 1) = P(X_i = -1) = \frac{1}{2}</span>. <span class="tex-math">\{S_n\}_{n \ge 0}</span> denotes the simple symmetric random walk, i.e. <span class="tex-math">S_n = X_1 + X_2 + \cdots + X_n</span> with <span class="tex-math">S_0 = 0</span>. Introduce the <span class="tex-math">\sigma</span>-fields <span class="tex-math">\mathcal{F}_n = \sigma(X_1, \dots, X_n)</span> for <span class="tex-math">n \ge 1</span>. Let <span class="tex-math">T</span> be a stopping time with <span class="tex-math">E[T] &lt; \infty</span>.</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>Prove that <span class="tex-math">\{S_n^2 - n, n \ge 1\}</span> is a martingale.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>Prove that <span class="tex-math">E[T] = E[S_T^2]</span>.</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>Prove that <span class="tex-math">E[S_T] = 0</span>.</p>
</dd>
</dl>
<p><strong>四、【10 分】</strong></p>
<p>Let <span class="tex-math">(X_n, n \ge 0)</span> be a Markov chain with state space <span class="tex-math">S</span>. Let <span class="tex-math">T_y = \inf\{m \ge 1; X_m = y\}</span> and <span class="tex-math">f^k(x, y) = P_x(T_y = k)</span>. Recall <span class="tex-math">p^n(x, y) = P_x(X_n = y)</span>. Show that for <span class="tex-math">n \ge 1</span>, <span class="tex-math tex-display">p^n(x, y) = \sum_{k=1}^n f^k(x, y) p^{n-k}(y, y).</span></p>
<p><strong>五、【25 分】</strong></p>
<p>Let <span class="tex-math">(X_n, n \ge 0)</span> be a Markov chain with state space <span class="tex-math">S</span> and the transition matrix <span class="tex-math">(p(x, y))</span>. For <span class="tex-math">a \in S</span>, define <span class="tex-math">\tau_a = \inf\{k \ge 0; X_k = a\}</span>. For <span class="tex-math">\alpha &gt; 0</span>, we say that a bounded function <span class="tex-math">h</span> is <span class="tex-math">\alpha</span>-superharmonic if for any <span class="tex-math">x \in S</span>, <span class="tex-math tex-display">\sum_y p(x, y) h(y) \le e^{\alpha} h(x).</span></p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>If a function <span class="tex-math">h</span> is <span class="tex-math">\alpha</span>-superharmonic, prove that under <span class="tex-math">P_\mu</span>, <span class="tex-math">\{e^{-\alpha n} h(X_n)\}_{n \ge 0}</span> is a supermartingale with respect to <span class="tex-math">\{\mathcal{F}_n = \sigma(X_k, k \le n)\}_{n \ge 0}</span>, where <span class="tex-math">\mu</span> is the distribution of <span class="tex-math">X_0</span>.</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>If a function <span class="tex-math">h</span> is <span class="tex-math">\alpha</span>-superharmonic, prove <span class="tex-math tex-display">\sum_y p^n(x, y) h(y) \le e^{\alpha n} h(x),</span> where <span class="tex-math">p^n(x, y) = P_x(X_n = y)</span> is the <span class="tex-math">n</span>-steps transition probabilities.</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>Define <span class="tex-math">h(y) = E_y[e^{-\alpha \tau_a}]</span> for <span class="tex-math">y \in S</span>. Prove that <span class="tex-math">h</span> is <span class="tex-math">\alpha</span>-superharmonic.</p>
</dd>
</dl>
<p><strong>六、【15 分】</strong></p>
<p>Let <span class="tex-math">(X_n, n \ge 0)</span> be a Markov chain with state space <span class="tex-math">S</span> and transition matrix <span class="tex-math">(p(x, y))</span>. Recall <span class="tex-math">p^n(x, y) = P_x(X_n = y)</span>. Let <span class="tex-math">\{\pi(x)\}</span> be a stationary distribution.</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>Prove <span class="tex-math tex-display">\sum_{x \in S} \pi(x) p^n(x, y) = \pi(y).</span></p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>If the Markov chain is irreducible, prove that <span class="tex-math">\pi(y) &gt; 0</span> for <span class="tex-math">y \in S</span>.</p>
</dd>
</dl>
</div>
