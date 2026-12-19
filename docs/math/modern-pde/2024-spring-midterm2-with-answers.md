---
title: "2024 年春季学期现代偏微分方程第二次测验试卷及参考解答"
---

# 2024 年春季学期现代偏微分方程第二次测验试卷及参考解答

<div class="exam-links">

[试题](/math/modern-pde/2024-spring-midterm2) / [答案](/math/modern-pde/2024-spring-midterm2-answers) / **试题+答案** · [下载 PDF（121 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2024-spring-midterm2-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2024-spring-midterm2/2024-spring-midterm2.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20 分）</p>
<dl class="exam-list">
<dt><span>(a).</span></dt>
<dd>
<p>设 <span class="tex-math">n \ge 2</span>，<span class="tex-math">p \ge 1</span>，若 <span class="tex-math">\log|x| \in W^{1,p}(B_1^n)</span>，求 <span class="tex-math">p</span> 的取值范围．</p>
<p><strong>【解答】</strong> <strong>解：</strong>要证 <span class="tex-math">\log|x| \in W^{1,p}(B_1^n)</span>，只须证 <span class="tex-math">\log|x| \in L^p</span>，其弱导数 <span class="tex-math">D\log|x| \in L^p</span> 即可． <span class="tex-math tex-display">\int_{B_1(0)} |\log|x||^p \,\mathrm{d}x = |S^{n-1}| \int_0^1 |\log r|^p \cdot r^{n-1} \,\mathrm{d}r &lt; +\infty \quad (n \ge 2,\ p \ge 1).</span> <span class="tex-math tex-display">D_i \log|x| = \frac{1}{|x|} \cdot \frac{x_i}{|x|} = \frac{x_i}{|x|^2}, \qquad |D\log|x|| = \frac{1}{|x|}.</span> 容易验证其也为弱导数． <span class="tex-math tex-display">\int_{B_1(0)} |D\log|x||^p \,\mathrm{d}x = |S^{n-1}| \int_0^1 \left(\frac{1}{r}\right)^p \cdot r^{n-1} \,\mathrm{d}r = |S^{n-1}| \int_0^1 r^{n-1-p} \,\mathrm{d}r.</span> 则 <span class="tex-math">D\log|x| \in L^p \Leftrightarrow n - 1 - p &gt; -1</span>，即 <span class="tex-math">p &lt; n</span>．</p>
<p>综上所述，<span class="tex-math">1 \le p &lt; n</span> 时，<span class="tex-math">\log|x| \in W^{1,p}(B_1^n)</span>．</p>
</dd>
<dt><span>(b).</span></dt>
<dd>
<p>设 <span class="tex-math">U \subset \mathbb{R}^n</span> 是连通区域，<span class="tex-math">u \in W^{1,p}(U)</span> 且 <span class="tex-math">Du = 0\text{ a.e. in } U</span>，求证：<span class="tex-math">u = C\text{ a.e. in } U</span>．</p>
<p><strong>【解答】</strong> <strong>证明：</strong>设 <span class="tex-math">u_\varepsilon= \eta_\varepsilon* u</span>，其中 <span class="tex-math">\eta_\varepsilon(x) = \dfrac{1}{\varepsilon^n} \eta\left(\dfrac{x}{\varepsilon}\right)</span> 是标准磨光算子，则对 <span class="tex-math">\forall V \subset\subset U</span>，有 <span class="tex-math">u_\varepsilon\in C^\infty(V)</span>．由 <span class="tex-math">Du = 0\text{ a.e.}</span> 可知 <span class="tex-math tex-display">Du_\varepsilon= \eta_\varepsilon* Du = 0 \quad \text{a.e.}</span> 则 <span class="tex-math">u_\varepsilon= C_\varepsilon\text{ in } V</span>，<span class="tex-math">C_\varepsilon</span> 为常数．</p>
<p>在任意 <span class="tex-math">V \subset\subset U</span> 中，有 <span class="tex-math">u_\varepsilon\xrightarrow{L^p} u</span>，而 <span class="tex-math">C_\varepsilon</span> 有界即 <span class="tex-math">C_\varepsilon\to C</span> 当 <span class="tex-math">\varepsilon\to 0</span>，即 <span class="tex-math">u = C\text{ a.e. in } V</span>．</p>
<p>由 <span class="tex-math">V</span> 的任意性，<span class="tex-math">u = C\text{ a.e. in } U</span>．</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（20 分）</p>
<dl class="exam-list">
<dt><span>(a).</span></dt>
<dd>
<p>设 <span class="tex-math">U \subset \mathbb{R}^n</span> 是有界开集，<span class="tex-math">\partial U \in C^1</span>，<span class="tex-math">u \in W_0^{1,p}(U)</span> 且 <span class="tex-math">1 \le p &lt; n</span>，则对任意 <span class="tex-math">q \in [1, p^*]</span>，存在只依赖于 <span class="tex-math">p, q, n, U</span> 的常数 <span class="tex-math">C</span> 使得 <span class="tex-math tex-display">\|u\|_{L^q(U)} \le C\|Du\|_{L^p(U)}.</span></p>
<p><strong>【解答】</strong> <strong>解：</strong><span class="tex-math">U \subset \mathbb{R}^n</span> 有界，则由 Hölder 不等式只须证 <span class="tex-math">q = p^*</span> 时不等式成立即可．</p>
<p>因为 <span class="tex-math">u \in W_0^{1,p}(U)</span>，则存在 <span class="tex-math">u_m \in C_c^\infty(U)</span> s.t. <span class="tex-math">u_m \to u\text{ in } W^{1,p}(U)</span>．对每个 <span class="tex-math">u_m</span> 由 GNS 不等式可知 <span class="tex-math tex-display">\|u_m\|_{L^{p^*}(U)} \le C\|Du_m\|_{L^p(U)} \tag*{\circled{$*$}}</span> （只须将 <span class="tex-math">u_m</span> 在 <span class="tex-math">\mathbb{R}^n - U</span> 外零延拓即可）．</p>
<p>因为 <span class="tex-math">u_m</span> 是 <span class="tex-math">L^{p^*}(U)</span> 中的 Cauchy 列，则有 <span class="tex-math">u_m \to u\text{ in } L^{p^*}(U)</span>．在  中令 <span class="tex-math">m \to +\infty</span> 可得 <span class="tex-math tex-display">\|u\|_{L^{p^*}(U)} \le C\|Du\|_{L^p(U)}.</span> 进而由 <span class="tex-math">U</span> 有界和 Hölder 不等式可得 <span class="tex-math tex-display">\|u\|_{L^q(U)} \le C\|u\|_{L^{p^*}(U)}, \qquad \forall\, 1 \le q \le p^*. \tag*{$\square$}</span></p>
</dd>
<dt><span>(b).</span></dt>
<dd>
<p>仿照 Poincaré 不等式的证明过程，证明：<span class="tex-math">U \subset \mathbb{R}^n</span> 是有界 <span class="tex-math">C^1</span> 区域，设 <span class="tex-math">V \subset\subset U</span> 开，则对 <span class="tex-math">\forall u \in W^{1,2}(U)</span> 有 <span class="tex-math tex-display">\int_U u^2 \,\mathrm{d}x \le C\left(\int_U |Du|^2 \,\mathrm{d}x + \int_V u^2 \,\mathrm{d}x\right).</span></p>
<p><strong>【解答】</strong> <strong>证明：</strong>（参考第十八次课时，对 Poincaré 不等式的证明方法，即反证法）．</p>
<p>假设不成立，则存在 <span class="tex-math">\{u_k\} \in W^{1,2}(U)</span> 使得 <span class="tex-math tex-display">\int_U u_k^2 \,\mathrm{d}x \ge k\left(\int_U |Du_k|^2 \,\mathrm{d}x + \int_V u_k^2 \,\mathrm{d}x\right).</span> 不妨令 <span class="tex-math">\int_U u_k^2 \,\mathrm{d}x = 1</span>， <span class="tex-math tex-display">\Rightarrow \int_U |Du_k|^2 \,\mathrm{d}x \le \frac{1}{k}, \qquad \int_V u_k^2 \,\mathrm{d}x \le \frac{1}{k}</span> <span class="tex-math">\Rightarrow Du_k \to 0\text{ in } L^2(U)</span>，则 <span class="tex-math">\{u_k\} \subset W^{1,2}(U)</span> 有界，<span class="tex-math">\exists</span> 子列 <span class="tex-math">u_k \rightharpoonup u\text{ in } W^{1,2}(U) \Rightarrow Du = 0</span>．</p>
<p>由于 <span class="tex-math">W^{1,2}(U) \hookrightarrow L^2(U)</span> 紧，则 <span class="tex-math">u_k \to u\text{ in } L^2(U)</span>，即 <span class="tex-math tex-display">\int_U u^2 \,\mathrm{d}x = 1 \quad \text{且} \quad u \stackrel{\text{a.e.}}{=} 0\text{ in } V.</span> 因为 <span class="tex-math">Du = 0\text{ in } U</span> 及 <span class="tex-math">u \stackrel{\text{a.e.}}{=} 0\text{ in } V \Rightarrow u = 0\text{ a.e. in } U</span>，与 <span class="tex-math">\int_U u^2 \,\mathrm{d}x = 1</span> 矛盾． <span class="tex-math">\square</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（30 分）设 <span class="tex-math">a_{ij} \in C^1(\overline{U})</span>，<span class="tex-math">0 &lt; \lambda I \le (a_{ij}) \le \Lambda I</span>，<span class="tex-math">b_i \in L^\infty(U)</span>，<span class="tex-math">\partial U \in C^1</span>，<span class="tex-math">f \in L^\infty(U)</span>，若 <span class="tex-math">u</span> 是方程 <span class="tex-math tex-display">\begin{equation}
  \begin{cases}
    -\sum_{i,j} (a_{ij} u_i)_j + \sum_i b_i u_i = f, &amp; \text{in } U \\
    u = 0, &amp; \text{on } \partial U
  \end{cases}
\end{equation}</span> 的光滑解：</p>
<dl class="exam-list">
<dt><span>(a).</span></dt>
<dd>
<p>对 <span class="tex-math">\forall V \subset\subset U</span>，求证：<span class="tex-math">\int_V |Du|^2 \,\mathrm{d}x \le C \int_U (u^2 + f^2) \,\mathrm{d}x</span>，这里 <span class="tex-math">C</span> 依赖于 <span class="tex-math">V, U, L</span> 的系数；</p>
<p>对 <span class="tex-math">\forall x_0 \in \partial U</span>，<span class="tex-math">r \le \operatorname{diam}(U)</span>，有 <span class="tex-math">\int_{B_{r/2}(x_0)\cap U} |Du|^2 \,\mathrm{d}x \le C \int_{B_r(x_0)\cap U} (u^2 + f^2) \,\mathrm{d}x</span>，这里 <span class="tex-math">C</span> 依赖于 <span class="tex-math">r</span> 和 <span class="tex-math">L</span> 的系数；</p>
<p><strong>【解答】</strong> <strong>证明：</strong>因为 <span class="tex-math">u</span> 是方程的光滑解，则对 <span class="tex-math">\forall v \in C_0^\infty(U)</span> 有 <span class="tex-math tex-display">\int_U a_{ij} D_i u D_j v + \int_U b_i u_i v = \int_U f v. \tag*{\circled{$\star$}}</span> 令 <span class="tex-math">2d = \operatorname{dist}(V, \partial U)</span>，<span class="tex-math">W = \{x \in U : \operatorname{dist}(x, \partial U) \ge d\}</span>，取 <span class="tex-math">\zeta \in C_0^\infty(U)</span> s.t. <span class="tex-math tex-display">\begin{cases}
    \zeta = 1 &amp; \text{in } V, \\
    0 \le \zeta \le 1, \\
    \zeta = 0 &amp; \text{in } W^c.
  \end{cases}</span> 在  中取 <span class="tex-math">v = \zeta^2 u</span>，则 <span class="tex-math tex-display">\underbrace{\int_U a_{ij} u_i \cdot 2\zeta \zeta_j u \,\mathrm{d}x}_{\circled{2}}
  + \underbrace{\int_U a_{ij} u_i u_j \cdot \zeta^2 \,\mathrm{d}x}_{\circled{1}}
  + \underbrace{\int_U b_i u_i \zeta^2 u \,\mathrm{d}x}_{\circled{3}}
  = \underbrace{\int_U \zeta^2 f u \,\mathrm{d}x}_{\circled{4}}.</span> 由此可得： <span class="tex-math tex-display">\begin{align*}
  \circled{1} &amp;\ge \int_U \zeta^2 \lambda |Du|^2 \,\mathrm{d}x, \\
  |\circled{2}| &amp;\le \frac{\lambda}{4} \int_U \zeta^2 |Du|^2 + \frac{1}{\lambda} \int_U a_{ij}^2 \zeta_i^2 u^2 \,\mathrm{d}x \le \frac{\lambda}{4} \int_U \zeta^2 |Du|^2 + \frac{\Lambda^2}{\lambda} \int_U \zeta_i^2 u^2 \,\mathrm{d}x, \\
  |\circled{3}| &amp;\le \frac{\lambda}{4} \int_U \zeta^2 |Du|^2 + C \int_U \zeta^2 u^2 \,\mathrm{d}x, \\
  |\circled{4}| &amp;\le \int_U \frac{1}{2}\zeta^2 f^2 + \int_U \frac{1}{2}\zeta^2 u^2 \,\mathrm{d}x.
\end{align*}</span> 则可得 <span class="tex-math tex-display">\frac{\lambda}{2} \int_U \zeta^2 |Du|^2 \,\mathrm{d}x \le \tilde{C} \int_U u^2 + \frac{1}{2}\int_U f^2 + \frac{1}{2}\int_U u^2 \,\mathrm{d}x.</span> 则有 <span class="tex-math tex-display">\int_V |Du|^2 \,\mathrm{d}x \le C\left(\int_U u^2 + \int_U f^2\right).</span></p>
<p>因为 <span class="tex-math">\partial U \in C^1</span>，则 <span class="tex-math">\exists</span> 微分同胚，设 <span class="tex-math">W = B_r(x_0)</span>，<span class="tex-math">y = \Phi(x)</span>，<span class="tex-math">x = \Psi(y)</span>，<span class="tex-math">x = (x', x_n)</span>，<span class="tex-math">y = (y', y_n)</span>， <span class="tex-math tex-display">\det\left|\frac{\partial \Phi}{\partial x}\right| = 1, \qquad \det\left|\frac{\partial \Psi}{\partial y}\right| = 1, \qquad
  \begin{cases}
    y' = x', \\
    y_n = x_n - \varphi(x').
  \end{cases}</span> 记 <span class="tex-math">\bar{u}(y) := u(\Psi(y))</span>，则 <span class="tex-math">\bar{u}</span> 满足方程 <span class="tex-math tex-display">\sum (\tilde{a}_{ij} \bar{u}_i)_j + \sum (\tilde{b}_i \bar{u}_i) = \tilde{f},</span> 其中 <span class="tex-math tex-display">\tilde{a}_{ij} \xi_i \xi_j = a_{kl}\left(\frac{\partial \Phi_i}{\partial x_k}\xi_i\right)\left(\frac{\partial \Phi_j}{\partial x_l}\xi_j\right) = a_{kl}\eta_i\eta_l \ge \lambda|\eta|^2 \quad \text{一致椭圆．}</span> 则由平坦边界估计以及微分同胚可得 <span class="tex-math tex-display">\int_{B_{\frac{r}{2}}(x_0)\cap U} |Du|^2 \le \int_{B_r(x_0)\cap U} (u^2 + f^2) \,\mathrm{d}x.</span></p>
<p><strong>注记：</strong>关于 3(a) 第二小问，是近边估计，实际上依然可取 <span class="tex-math">v = \zeta^2 u</span>，<span class="tex-math">\zeta \in C^\infty</span>， <span class="tex-math tex-display">\zeta = \begin{cases}
    1 &amp; \text{in } B_{\frac{1}{2}}(x_0), \\
    0 &amp; \text{in } B_{\frac{3}{4}}^c(x_0), \\
    |D\zeta| \le C.
  \end{cases}</span></p>
</dd>
<dt><span>(b).</span></dt>
<dd>
<p>对 <span class="tex-math">\forall V \subset\subset U</span>，求证：<span class="tex-math">\int_V |D^2 u|^2 \,\mathrm{d}x \le C \int_U (u^2 + f^2) \,\mathrm{d}x</span>，这里 <span class="tex-math">C</span> 依赖于 <span class="tex-math">V, U, L</span> 的系数．</p>
<p><strong>【解答】</strong> <strong>证明：</strong>取 <span class="tex-math">\zeta</span> 同 (a)．因为 <span class="tex-math">u</span> 是光滑解，取 <span class="tex-math">v = -D_k(\zeta^2 D_k u)</span> 则可得 <span class="tex-math tex-display">\int_U a_{ij} u_i \bigl(-D_k(\zeta^2 D_k u)\bigr)_j + \underbrace{\int_U b_i u_i \bigl(-D_k(\zeta^2 D_k u)\bigr)}_{\circled{6}} = \underbrace{\int_U f\bigl(-D_k(\zeta^2 D_k u)\bigr)}_{\circled{5}}.</span> 而 <span class="tex-math tex-display">\begin{align*}
  \int_U a_{ij} u_i \bigl(-D_k(\zeta^2 D_k u)\bigr)_j
  &amp;= \int_U (\zeta^2 D_k u)_j (a_{ij} u_i)_k \,\mathrm{d}x \\
  &amp;= \underbrace{\int_U a_{ij} \zeta^2 u_{ik} u_{jk}}_{\circled{1}}
    + \underbrace{\int_U a_{ij,k} u_i u_k \cdot 2\zeta \zeta_j}_{\circled{2}} \\
  &amp;\quad + \underbrace{\int_U a_{ij} u_k u_{ki} \cdot 2\zeta \zeta_j}_{\circled{3}}
    + \underbrace{\int_U a_{ij,k} u_i \zeta^2 u_{kj}}_{\circled{4}}.
\end{align*}</span> 对各项进行估计： <span class="tex-math tex-display">\begin{align*}
  \circled{1} &amp;\ge \lambda \int \zeta^2 |D_k Du|^2 \,\mathrm{d}x, \\
  |\circled{2}| &amp;\le C_0 \int_W |Du|^2 \,\mathrm{d}x, \\
  |\circled{3} + \circled{4}| &amp;\le \frac{\lambda}{4} \int_W \zeta^2 |D_k Du|^2 \,\mathrm{d}x + C_0 \int_W |Du|^2 \,\mathrm{d}x, \\
  |\circled{5}| &amp;\le \frac{\lambda}{8} \int_U \zeta^2 |D_k Du|^2 \,\mathrm{d}x + C_0\bigl(\|f\|_{L^2(U)}^2 + \|Du\|_{L^2(W)}^2\bigr), \\
  |\circled{6}| &amp;\le \frac{\lambda}{8} \int_U \zeta^2 |D_k Du|^2 \,\mathrm{d}x + C_0 \|Du\|_{L^2(W)}^2.
\end{align*}</span> 综合 ①②③④⑤⑥ 以及 (a) 的结果可得 <span class="tex-math tex-display">\int_V |D_k Du|^2 \,\mathrm{d}x \le \tilde{C} \int (u^2 + f^2) \,\mathrm{d}x,</span> 从而 <span class="tex-math tex-display">\int_V |D^2 u|^2 \,\mathrm{d}x \le C \int_U (u^2 + f^2) \,\mathrm{d}x. \tag*{$\square$}</span></p>
</dd>
<dt><span>(c).</span></dt>
<dd>
<p>求证：<span class="tex-math">\int_U |D^2 u|^2 \,\mathrm{d}x \le C \int_U (u^2 + f^2) \,\mathrm{d}x</span>，这里 <span class="tex-math">C</span> 依赖于 <span class="tex-math">U</span> 和 <span class="tex-math">L</span> 的系数．</p>
<p><strong>【解答】</strong> 由单位分解定理可得，只须再做边界正则性即可．</p>
<p>对 <span class="tex-math">\forall x_0 \in \partial U</span>，取小邻域 <span class="tex-math">W</span>，由于 <span class="tex-math">\partial U \in C^1</span>，则存在微分同胚 <span class="tex-math">\Phi: W \to \Phi(W)</span> s.t. <span class="tex-math">\Phi(W) = B_r^+(0)</span>，<span class="tex-math">y = \Phi(x)</span>，<span class="tex-math">x = \Psi(y)</span>， <span class="tex-math tex-display">\det\left|\frac{\partial \Phi}{\partial x}\right| = 1, \qquad \det\left|\frac{\partial \Psi}{\partial y}\right| = 1, \qquad
  \begin{cases}
    y' = x', \\
    y_n = x_n - \varphi(x'),
  \end{cases}
  \quad y = (y', y_n),\ x = (x', x_n).</span> 记 <span class="tex-math">\tilde{u}(y) := u(\Psi(y))</span>．则仍有一致椭圆方程 <span class="tex-math tex-display">-(\tilde{a}_{ij} \tilde{u}_i)_j + \sum \tilde{b}_i \tilde{u}_i = \tilde{f}.</span> 而在 <span class="tex-math">B_{\frac{r}{2}}^+(0)</span> 上，对于 <span class="tex-math">\tilde{u}_{ij}</span>，<span class="tex-math">i + j \le 2n - 1</span>，取 (b) 中类似的测试函数即可得 <span class="tex-math">L^2</span> 估计．而对于 <span class="tex-math">\tilde{u}_{nn}</span>，因为 <span class="tex-math">\tilde{a}_{ij} \in C^1</span>， <span class="tex-math tex-display">\tilde{a}_{nn} \tilde{u}_{nn} = -\sum_{i+j \le 2n-1} \tilde{a}_{ij} \tilde{u}_{ij} + (\tilde{b}_i - \tilde{a}_{ij,j})\tilde{u}_i - \tilde{f}.</span> 由一致椭圆性 <span class="tex-math">\exists \tilde{\lambda}</span> s.t. <span class="tex-math">a_{nn} \ge \tilde{\lambda} &gt; 0</span>，于是 <span class="tex-math tex-display">\tilde{u}_{nn} = -\frac{1}{\tilde{a}_{nn}}\left(\sum_{i+j \le 2n-1} \tilde{a}_{ij} \tilde{u}_{ij} + (\tilde{b}_i - \tilde{a}_{ij,j})\tilde{u}_i - \tilde{f}\right),</span> 则有 <span class="tex-math tex-display">\int_{B_{\frac{r}{2}}^+(0)} |\tilde{u}_{nn}|^2 \le C\bigl(\|\tilde{u}\|_{L^2}^2 + \|\tilde{f}\|_{L^2}^2\bigr).</span> 即对平坦边界成立估计，而由微分同胚即可得 <span class="tex-math tex-display">\int_W |D^2 u|^2 \,\mathrm{d}x \le C_0\bigl(\|u\|_{L^2}^2 + \|f\|_{L^2}^2\bigr),</span> 再结合 (b) 即可得整体估计．</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（30 分）</p>
<dl class="exam-list">
<dt><span>(a).</span></dt>
<dd>
<p>考虑特征值问题 <span class="tex-math tex-display">\begin{equation}
  \begin{cases}
    \Delta u + \lambda u = 0, &amp; \text{in } U = [0, 2\pi] \times [0, 2\pi] \\
    u = 0, &amp; \text{on } \partial U
  \end{cases}
\end{equation}</span> 试求第一、第二特征值及特征函数．</p>
<p><strong>【解答】</strong> <strong>解：</strong>由分离变量法，设 <span class="tex-math">u = X(x)Y(y)</span>，则由方程可得 <span class="tex-math tex-display">X''Y + XY'' + \lambda XY = 0,</span> 即 <span class="tex-math tex-display">\overset{=\alpha}{\frac{X''}{X}} + \overset{=\mu}{\frac{Y''}{Y}} = -\lambda.</span> 即有 <span class="tex-math tex-display">\begin{cases}
    Y'' + \mu Y = 0, \\
    Y(0) = Y(2\pi) = 0,
  \end{cases}</span> 可得 <span class="tex-math">\mu = \dfrac{m^2}{4}</span>，<span class="tex-math">Y_m = \sin\left(\dfrac{m}{2} y\right)</span>．</p>
<p>设 <span class="tex-math">\lambda - \mu = \alpha</span>，同理有 <span class="tex-math tex-display">\begin{cases}
    X'' + \alpha X = 0, \\
    X(0) = X(2\pi) = 0,
  \end{cases}</span> 可得 <span class="tex-math">\alpha = \dfrac{n^2}{4}</span>，<span class="tex-math">X_m = \sin\left(\dfrac{n}{2} x\right)</span>．则 <span class="tex-math">\lambda = \dfrac{1}{4}(m^2 + n^2)</span>．</p>
<p>第一特征值为 <span class="tex-math">\lambda_1 = \dfrac{1}{2}</span>，对应特征函数为 <span class="tex-math">C\sin\left(\dfrac{x}{2}\right)\sin\left(\dfrac{y}{2}\right)</span>．</p>
<p>第二特征值为 <span class="tex-math">\lambda_2 = \dfrac{5}{4}</span>，对应特征函数为 <span class="tex-math">C_1\sin\left(\dfrac{x}{2}\right)\sin(y) + C_2\sin(x)\sin\left(\dfrac{y}{2}\right)</span>．</p>
</dd>
<dt><span>(b).</span></dt>
<dd>
<p>考虑方程 <span class="tex-math tex-display">\begin{equation}
  \begin{cases}
    \Delta u + \dfrac{5}{4} u = x - a\sin x, &amp; \text{in } U = [0, 2\pi] \times [0, 2\pi] \\
    u = 0, &amp; \text{on } \partial U
  \end{cases}
\end{equation}</span> 问 <span class="tex-math">a</span> 取多少时，方程存在解？</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\mathcal{L} u = \Delta u + \dfrac{5}{4} u</span>，则 <span class="tex-math">\mathcal{L}^* v = \Delta v + \dfrac{5}{4} v</span>．则根据 Fredholm 二择一定理可得 <span class="tex-math tex-display">\begin{cases}
    \mathcal{L} u = x - a\sin x &amp; \text{in } U, \\
    u = 0 &amp; \text{on } \partial U
  \end{cases}</span> 有解当且仅当 <span class="tex-math">f(x, y) = x - a\sin x</span> 与 <span class="tex-math tex-display">\begin{cases}
    \mathcal{L}^* v = 0 &amp; \text{in } U, \\
    v = 0 &amp; \text{in } U
  \end{cases}</span> <span class="exam-errata">（勘误：第二行边界条件“in <span class="tex-math">U</span>”应为“on <span class="tex-math">\partial U</span>”）</span> 的解空间正交．由 (a) 结论可得 <span class="tex-math tex-display">\int_0^{2\pi} \int_0^{2\pi} (x - a\sin x)\sin\left(\frac{x}{2}\right)\sin y = 0 \tag*{\circled{1}}</span> 且 <span class="tex-math tex-display">\int_0^{2\pi} \int_0^{2\pi} (x - a\sin x)\sin x \sin\frac{y}{2} = 0. \tag*{\circled{2}}</span> 其中 <span class="tex-math">\circled{1} = 0</span> 平凡； <span class="tex-math tex-display">\circled{2} = \int_0^{2\pi} (x - a\sin x)\sin x \,\mathrm{d}x \int_0^{2\pi} \sin\frac{y}{2} \,\mathrm{d}y = 4 \int_0^{2\pi} (x - a\sin x)\sin x \,\mathrm{d}x \implies a = -2. \tag*{$\square$}</span></p>
</dd>
<dt><span>(c).</span></dt>
<dd>
<p>考虑 <span class="tex-math tex-display">\begin{equation}
  \begin{cases}
    \Delta u + u = f, &amp; \text{in } U = [0, 2\pi] \times [0, 2\pi] \\
    u = 0, &amp; \text{on } \partial U
  \end{cases}
\end{equation}</span> 这里 <span class="tex-math">f \in L^2(U)</span>，求证：该方程存在唯一弱解 <span class="tex-math">u \in H_0^1(U)</span> 且 <span class="tex-math">\|u\|_{L^2} \le C\|f\|_{L^2}</span>，并求出合适的 <span class="tex-math">C</span>．</p>
<p><strong>【解答】</strong> <span class="tex-math">\mathcal{L} u = \Delta u + u</span>，<span class="tex-math">\lambda = 1</span> 不为特征值，则由 Fredholm 二择一定理可得存在唯一弱解．由 Hilbert–Schmidt 定理，记 <span class="tex-math">u = \sum_{k=1}^\infty d_k u_k</span>，其中 <span class="tex-math">u_k</span> 满足 <span class="tex-math tex-display">\begin{cases}
    \Delta u + \lambda_k u = 0, \\
    u|_{\partial U} = 0,
  \end{cases}
  \qquad \|u_k\|_{L^2} = 1,</span> <span class="tex-math">d_k = \langle u, u_k \rangle_{L^2}</span>，<span class="tex-math">\sum_{k=1}^\infty d_k^2 = \|u\|_{L^2}^2</span>．而 <span class="tex-math tex-display">f = \mathcal{L} u = \sum_{k=1}^\infty d_k \mathcal{L} u_k = \sum_{k=1}^\infty d_k (1 - \lambda_k) u_k.</span> 因此 <span class="tex-math tex-display">\|f\|_{L^2}^2 = \sum d_k^2 (1 - \lambda_k)^2 \ge \frac{1}{16}\|u\|_{L^2}^2,</span> i.e. <span class="tex-math">\|u\|_{L^2} \le 4\|f\|_{L^2}</span>． <span class="tex-math">\square</span></p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">n \ge 3</span>，<span class="tex-math">a_{ij} \in L^\infty(B_1)</span>，<span class="tex-math">0 &lt; \lambda I \le (a_{ij}) \le \Lambda I</span>，<span class="tex-math">c \in L^\infty(B_1)</span>，考虑方程 <span class="tex-math">-\sum_{i,j} (a_{ij} u_i)_j + c u = 0\text{ in } B_1(0)</span>，设 <span class="tex-math">u &gt; 0</span>，<span class="tex-math">u \in C^\infty(B_1)</span> 是方程的弱解，</p>
<dl class="exam-list">
<dt><span>(a).</span></dt>
<dd>
<p>证明：对 <span class="tex-math">\forall p \ge 2</span>，<span class="tex-math">0 &lt; r &lt; R \le 1</span>，有 <span class="tex-math tex-display">\left(\int_{B_r} u^{\frac{np}{n-2}} \,\mathrm{d}x\right)^{\frac{n-2}{np}} \le \frac{C}{(R-r)^{\frac{2}{p}}} \left(\int_{B_R} u^p\right)^{\frac{1}{p}}</span> 其中，<span class="tex-math">C</span> 依赖于 <span class="tex-math">n, p, |c|_{L^\infty}, \lambda, \Lambda</span>；</p>
<p><strong>【解答】</strong> <strong>证明：</strong>设 <span class="tex-math">\zeta</span> 为截断函数满足 <span class="tex-math">\zeta \in C_c^\infty(B_R)</span>， <span class="tex-math tex-display">\begin{cases}
    \zeta = 1 &amp; \text{in } B_r, \\
    0 \le \zeta \le 1, \\
    \zeta = 0 &amp; \text{on } B_R^c,
  \end{cases}
  \qquad |D\zeta| \le \frac{C}{R - r}.</span> 由弱解的定义得 <span class="tex-math tex-display">\int a_{ij} u_i v_j + c u v = 0 \quad \text{in } B_1, \qquad \forall v \in C_c^\infty(B_1).</span> 取 <span class="tex-math">v = \zeta^2 u^{p-1}</span> 可得 <span class="tex-math tex-display">\int_{B_1} a_{ij} u_i (\zeta^2 u^{p-1})_j = \int_{B_1} a_{ij} u_i\bigl(\underbrace{2\zeta\zeta_j u^{p-1}}_{\circled{2}} + (p-1)\zeta^2 u^{p-2} u_j\bigr) = \int_{B_1} c\zeta^2 u^p.</span> 又 <span class="tex-math tex-display">\int_{B_1} a_{ij} u_i u_j \cdot (p-1)\zeta^2 u^{p-2} \ge \underbrace{\lambda(p-1) \int_{B_1} \zeta^2 u^{p-2} |Du|^2}_{\circled{1}}.</span> 因为 <span class="tex-math">\left|Du^{\frac{p}{2}}\right| = \dfrac{p}{2} u^{\frac{p-2}{2}} |Du|</span>，则得 <span class="tex-math">\left|Du^{\frac{p}{2}}\right|^2 = \dfrac{p^2}{4} u^{p-2} |Du|^2</span>，即 <span class="tex-math tex-display">\circled{1} = \frac{4\lambda(p-1)}{p^2} \int \zeta^2 \left|Du^{\frac{p}{2}}\right|^2,</span> <span class="tex-math tex-display">|\circled{2}| \le \varepsilon\Lambda \int \zeta^2 u^{p-2} |Du|^2 + \frac{\Lambda}{\varepsilon} \int |D\zeta|^2 u^p \,\mathrm{d}x.</span> 令 <span class="tex-math">\varepsilon= \dfrac{\lambda(p-1)}{2\Lambda}</span>，则利用方程有 <span class="tex-math tex-display">\frac{2\lambda(p-1)}{p^2} \int_{B_1} \zeta^2 \left|Du^{\frac{p}{2}}\right|^2 \le \frac{2\Lambda^2}{\lambda^2(p-1)} \int_{B_1} |D\zeta|^2 u^p \,\mathrm{d}x + \int_{B_1} c\zeta^2 u^p</span> <span class="exam-errata">（勘误：上式右端分母中 <span class="tex-math">\lambda^2</span> 应为 <span class="tex-math">\lambda</span>）</span>．因为 <span class="tex-math">\left|D\left(\zeta u^{\frac{p}{2}}\right)\right|^2 \le 2\zeta^2 \left|Du^{\frac{p}{2}}\right|^2 + 2|D\zeta|^2 u^p</span>，则可得 <span class="tex-math tex-display">\int_{B_1} \left|D\left(\zeta u^{\frac{p}{2}}\right)\right|^2 \le C \int_{B_1} \bigl(|D\zeta|^2 + \zeta^2\bigr) u^p.</span> 再由 Poincaré 不等式以及 <span class="tex-math">\zeta</span> 的定义得 <span class="tex-math tex-display">\left(\int_{B_r} u^{\frac{np}{n-2}} \,\mathrm{d}x\right)^{\frac{n-2}{np}} \le \frac{C}{(R-r)^{\frac{2}{p}}} \left(\int_{B_R} u^p\right)^{\frac{1}{p}}.</span></p>
</dd>
<dt><span>(b).</span></dt>
<dd>
<p>记 <span class="tex-math">\chi = \dfrac{n}{n-2}</span>，取合适的 <span class="tex-math">P_k = p\chi^k</span>，<span class="tex-math">r_k = \dfrac{1}{2} + \dfrac{1}{2^{k+1}}</span> 迭代 (a) 得到：对 <span class="tex-math">\forall p \ge 2</span> 有 <span class="tex-math tex-display">\|u\|_{L^\infty(B_{\frac{1}{2}})} \le C \|u\|_{L^p(B_1)}</span> 其中，<span class="tex-math">C</span> 依赖于 <span class="tex-math">n, p, |c|_{L^\infty}, \lambda, \Lambda</span>．</p>
<p><strong>【解答】</strong> 我们有 <span class="tex-math">r_0 = 1</span>，<span class="tex-math">r_\infty = \dfrac{1}{2}</span>．对每一个 <span class="tex-math">r_i</span> 与 <span class="tex-math">r_{i-1}</span> 我们有 <span class="tex-math tex-display">\left(\int_{B_{r_i}} u^{\frac{np_i}{n-2}}\right)^{\frac{n-2}{np_i}}
  \le \frac{C^{\frac{1}{p_i}}}{(r_{i-1} - r_i)^{\frac{2}{p_i}}} \left(\int_{B_{r_{i-1}}} u^{p_i}\right)^{\frac{1}{p_i}}
  \le C^{\frac{1}{p_i}} \cdot 4^{\frac{i}{p_i}} \left(\int_{B_{r_{i-1}}} u^{p_i}\right)^{\frac{1}{p_i}}.</span> 依次迭代有 <span class="tex-math tex-display">\left(\int_{B_{r_m}} u^{p_{m+1}}\right)^{\frac{1}{p_{m+1}}}
  \le C^{\sum_{i=1}^m \frac{1}{p_i}} 4^{\sum_{i=1}^m \frac{i}{p_i}} \left(\int_{B_1} u^p\right)^{\frac{1}{p}}.</span> 因为 <span class="tex-math">P_k</span> 为等比数列， <span class="tex-math tex-display">\sum_{i=1}^m \frac{1}{p_i} = p \cdot \frac{\frac{1}{\chi^m} - 1}{\frac{1}{\chi} - 1} \xrightarrow{m \to +\infty} \frac{-p}{\frac{1}{\chi} - 1} &lt; \infty,</span> <span class="tex-math tex-display">\sum_{i=1}^\infty \frac{i}{p_i} &lt; +\infty \quad \text{（由错位相减求和取极限）．}</span> 综上，令 <span class="tex-math">m \to +\infty</span> 可得 <span class="tex-math tex-display">\|u\|_{L^\infty(B_{\frac{1}{2}})} \le C\|u\|_{L^p(B_1)}. \tag*{$\square$}</span></p>
<p><strong>注记：</strong>关于 5(b)，<span class="tex-math">C</span> 实际依赖于 <span class="tex-math">p_i</span>，但 <span class="tex-math">C</span> 可分解为类似 <span class="tex-math">1 + \dfrac{b}{p_i - 1}</span> 形式，<span class="tex-math">a, b</span> 不依赖于 <span class="tex-math">p_i</span>，乘积形式收敛性与 <span class="tex-math">\sum \dfrac{1}{p_i}</span> 类似．</p>
</dd>
</dl>
</dd>
</dl>
</div>
