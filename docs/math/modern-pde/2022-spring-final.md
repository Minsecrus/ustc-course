---
title: "2022 年春季学期微分方程 II 期末试卷"
---

# 2022 年春季学期微分方程 II 期末试卷

<div class="exam-links">

[下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2022-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2022-spring-final/2022-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>Suppose <span class="tex-math">U</span> is open, bounded, and <span class="tex-math">\partial U</span> is smooth. Suppose <span class="tex-math">u \in L^2(0,T; H^2(U))</span>, <span class="tex-math">u' \in L^2(0,T; L^2(U))</span>. Show that <span class="tex-math">u \in C([0,T]; H^1(U))</span> (after possibly being redefined on a set of measure zero).</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>Let <span class="tex-math">k \in \mathbb{Z}</span>, <span class="tex-math">T &gt; 0</span>.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Give the definition of weak solution to the wave equation <span class="tex-math tex-display">(W) \begin{cases}
u_{tt} - \displaystyle\sum_{j,k=1}^n g^{jk}(t,x)\partial_j\partial_k u = F &amp; \text{in } [0,T)\times \mathbb{R}^n, \\
u(x,0) = f, \quad \partial_t u(x,0) = g &amp; \text{in } \mathbb{R}^n.
\end{cases}</span> Here <span class="tex-math">g^{jk}</span> is smooth and symmetric on <span class="tex-math">[0,T]\times\mathbb{R}^n</span> and there exists <span class="tex-math">0 &lt; \lambda &lt; \Lambda &lt; \infty</span> such that <span class="tex-math tex-display">\lambda|\xi|^2 \le g^{jk}(x,t)\xi_j\xi_k \le \Lambda|\xi|^2 \quad \text{for any } (t,x) \in [0,T]\times\mathbb{R}^n.</span> <span class="exam-errata">（勘误：求和指标 <span class="tex-math">k</span> 与 Sobolev 阶数 <span class="tex-math">k</span> 重名；且 <span class="tex-math">g^{jk}(x,t)</span> 与上式 <span class="tex-math">g^{jk}(t,x)</span> 参数次序不一致，<span class="tex-math">u(x,0)</span>、<span class="tex-math">\partial_t u(x,0)</span> 亦为 <span class="tex-math">(x,t)</span> 次序）</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Assume there holds the energy estimate <span class="tex-math tex-display">\sum_{|\alpha|\le 1} \|\partial^\alpha u(t)\|_{H^k} \le C\left(\sum_{|\alpha|\le 1} \|\partial^\alpha u(0)\|_{H^k} + \int_0^T \|F(\tau)\|_{H^k}\,\mathrm{d}\tau\right)</span> when <span class="tex-math">f = g = 0</span> and <span class="tex-math">F \in C_c^\infty([0,T)\times\mathbb{R}^n)</span>, prove by the Hahn-Banach method that (W) has a unique weak solution <span class="tex-math">u \in C([0,T]; H^{k+1}(\mathbb{R}^n)) \cap C^1([0,T]; H^k(\mathbb{R}^n))</span>.</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>Suppose <span class="tex-math">U \subset \mathbb{R}^n</span> is a bounded open set with smooth boundary. Let <span class="tex-math">2 &lt; p &lt; \frac{2n}{n-2}</span>, <span class="tex-math">n \ge 3</span>. Consider the nonlinear elliptic equation <span class="tex-math tex-display">\begin{cases}
-\Delta u + \lambda u = |u|^{p-2}u &amp; \text{in } U, \\
u &gt; 0 &amp; \text{in } U, \\
u = 0 &amp; \text{on } \partial U.
\end{cases}</span> Prove that for any <span class="tex-math">\lambda &gt; -\lambda_1</span>, there exists a positive solution <span class="tex-math">u \in C^2(U) \cap C(\bar{U})</span>, where <span class="tex-math">\lambda_1</span> is the principal eigenvalue of <span class="tex-math">-\Delta</span> in <span class="tex-math">H_0^1(U)</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>State the Hille-Yosida Theorem for the semigroups of operators and use this theorem to prove that there exists a unique solution <span class="tex-math">u \in X = L^1((0,+\infty),\mathbb{R})</span> to the equation <span class="tex-math tex-display">\begin{cases}
\dfrac{\partial u(x,t)}{\partial t} + \dfrac{\partial u(x,t)}{\partial x} = 0 &amp; t &gt; 0,\ x &gt; 0, \\[6pt]
u(t,0) = 0 &amp; t &gt; 0, \\[4pt]
u(0,\cdot) = \varphi \in L^1((0,+\infty),\mathbb{R}).
\end{cases}</span> <span class="exam-errata">（勘误：原文首行写作 <span class="tex-math">u(x,t)</span>，而第 2、3 行按 <span class="tex-math">u(t,x)</span> 次序写作 <span class="tex-math">u(t,0)=0</span>、<span class="tex-math">u(0,\cdot)=\varphi</span>；且严格表述应为解 <span class="tex-math">u \in C([0,+\infty); X)</span>）</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>Let <span class="tex-math">U = (0,1) \subset \mathbb{R}</span>. For any <span class="tex-math">\varepsilon&gt; 0</span>, take for granted that there is a smooth solution <span class="tex-math">u = u^\varepsilon(x,t)</span> of the parabolic equation <span class="tex-math tex-display">(P) \begin{cases}
u_t^\varepsilon- \varepsilon u_{xx}^\varepsilon- a(x,t)u_x^\varepsilon= 0 &amp; 0 &lt; x &lt; 1,\ 0 \le t &lt; T, \\
u^\varepsilon(0,t) = u^\varepsilon(1,t) = 0 &amp; 0 \le t &lt; T, \\
u^\varepsilon(x,0) = g(x) \in C_c^\infty(U).
\end{cases}</span> <span class="exam-note">（注：原卷旁注：这个地方边界条件可能不对，应该改成 <span class="tex-math">u_x = 0</span>）</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Suppose <span class="tex-math">\sup_{[0,1]\times[0,T]}(|a(x,t)| + |\partial_{t,x} a(x,t)|) \le M</span>. Prove that there exists <span class="tex-math">C &gt; 0</span> such that <span class="tex-math tex-display">\max_{0\le t\le T}\bigl(\|u^\varepsilon(t)\|_{H_0^1(U)} + \|u^{\varepsilon\prime}(t)\|_{L^2(U)}\bigr) \le C\|g\|_{H^1(U)},\quad \forall\, 0 &lt; \varepsilon\le 1.</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>There exists a weak solution <span class="tex-math">u \in L^2(0,T; H_0^1(U))</span> with <span class="tex-math">u' \in L^2(0,T; L^2(U))</span> of the above equation with <span class="tex-math">\varepsilon= 0</span> in the sense that <span class="tex-math tex-display">(u', v) - \int_U a(x,t)u_x v\,\mathrm{d}x = 0</span> for each <span class="tex-math">v \in H_0^1(U)</span> and a.e. <span class="tex-math">0 \le t \le T</span>, and <span class="tex-math tex-display">u(0) = g.</span> (Hint: Note that <span class="tex-math">u^\varepsilon</span> is a weak solution to the parabolic equation (P) and take some subsequence <span class="tex-math">\varepsilon_k \downarrow 0</span>.)</p>
</dd>
</dl>
</dd>
</dl>
</div>
