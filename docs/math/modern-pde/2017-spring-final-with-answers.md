---
title: "2017 年春季学期微分方程 II 期末试卷及参考解答"
---

# 2017 年春季学期微分方程 II 期末试卷及参考解答

<div class="exam-links">

[试题](/math/modern-pde/2017-spring-final) / [答案](/math/modern-pde/2017-spring-final-answers) / **试题+答案** · [下载 PDF（140 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2017-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2017-spring-final/2017-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>注 1：</strong>本试卷中，<span class="tex-math">U \subseteq \mathbb{R}^n</span> 是边界 <span class="tex-math">C^\infty</span> 的有界开集. 称开集 <span class="tex-math">V \subset\subset U</span>，是指 <span class="tex-math">\overline{V} \subset U</span>，且 <span class="tex-math">\overline{V}</span> 是 <span class="tex-math">\mathbb{R}^n</span> 中的紧集.</p>
<p><strong>注 2：</strong><span class="tex-math">C_1^2(U \times (0, \infty)) := \{u : U \times (0, \infty) \to \mathbb{R}\mid u, \partial_{x_i} u, \partial_{x_i x_j} u, \partial_t u \in C(U \times (0, \infty))\}</span>.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对任意 <span class="tex-math">u, v \in H_0^1(U)</span>，定义双线性型（20分） <span class="tex-math tex-display">B[u, v] := \int_U Du \cdot Dv + \sum_{i=1}^n b^i(x) u_{x_i} v + cuv\,\mathrm{d}x,</span> 其中 <span class="tex-math">b^i, c \in L^\infty(U)</span>.</p>
<p>证明：存在常数 <span class="tex-math">\alpha, \beta &gt; 0</span>，<span class="tex-math">\gamma \ge 0</span>，使得对任意 <span class="tex-math">u, v \in H_0^1(U)</span>，成立不等式：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">|B[u, v]| \le \alpha \|u\|_{H_0^1(U)} \|v\|_{H_0^1(U)}</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\beta \|u\|_{H_0^1(U)}^2 \le B[u, u] + \gamma \|u\|_{L^2(U)}^2</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>证明：</strong>(1) 直接计算可得： <span class="tex-math tex-display">\begin{align*}
  |B[u, v]|
  &amp;\le \int_U |Du||Dv| + \sum_{i=1}^n \|b^i\|_{L^\infty}|u_{x_i}||v| + \|c\|_{L^\infty}|u||v|\,\mathrm{d}x \\
  &amp;\le \|Du\|_{L^2}\|Dv\|_{L^2} + C(\|Du\|_{L^2}\|v\|_{L^2} + \|u\|_{L^2}\|v\|_{L^2}) \\
  &amp;\le \alpha \|u\|_{H_0^1}\|v\|_{H_0^1}
\end{align*}</span></p>
<p>(2) 直接计算可得： <span class="tex-math tex-display">\begin{align*}
  B[u, u]
  &amp;= \int_U |Du|^2 + \sum_{i=1}^n b^i(x) u_{x_1} u + cu^2\,\mathrm{d}x \\
  &amp;\ge \int_U |Du|^2 - C(\|Du\|_{L^2}\|u\|_{L^2} + \|u\|_{L^2}^2) \\
  &amp;\ge \int_U |Du|^2 - \varepsilon\|Du\|_{L^2}^2 - C(\varepsilon)\|u\|_{L^2}^2.
\end{align*}</span> <span class="exam-errata">（勘误：第一行求和项中的 <span class="tex-math">u_{x_1}</span> 应为 <span class="tex-math">u_{x_i}</span>）</span></p>
<p>取 <span class="tex-math">\varepsilon= \frac{1}{2}</span>，可得存在 <span class="tex-math">\beta &gt; 0</span>，<span class="tex-math">\gamma \ge 0</span>，使得 <span class="tex-math tex-display">\beta \|u\|_{H_0^1(U)}^2 \le B[u, u] + \gamma \|u\|_{L^2(U)}^2.</span> <span class="tex-math">\square</span></p>
<p><strong>评分标准：</strong>每一问 <span class="tex-math">10</span> 分.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">U = (0, 1)</span>.（20分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>方程 <span class="tex-math tex-display">\begin{cases}
      u'' + \lambda u = 0 &amp; \text{in } U, \\
      u = 0 &amp; \text{on } \partial U.
    \end{cases}</span> 在 <span class="tex-math">\lambda</span> 取何值时有非零解？并计算此时的 <span class="tex-math">\lambda</span> 及对应的解 <span class="tex-math">u</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对于方程 <span class="tex-math tex-display">\begin{cases}
      u'' + \dfrac{\pi^2}{2} u = x &amp; \text{in } U, \\
      u = 0 &amp; \text{on } \partial U.
    \end{cases}</span> 证明：该方程的 <span class="tex-math">H_0^1(U)</span> 弱解 <span class="tex-math">u</span> 存在且唯一，并满足 <span class="tex-math tex-display">\int_0^1 u^2\,\mathrm{d}x \le \frac{4}{3\pi^4}.</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>证明：</strong>(1) 若 <span class="tex-math">\lambda = 0</span>，则 <span class="tex-math">u = 0</span>，不合要求.</p>
<p>若 <span class="tex-math">\lambda &lt; 0</span>，则 <span class="tex-math">u'' + \lambda u = 0</span> 推出 <span class="tex-math">u = C\mathrm{e}^{\sqrt{-\lambda}x}</span><span class="exam-errata">（勘误：通解应为 <span class="tex-math">u = C_1\mathrm{e}^{\sqrt{-\lambda}x} + C_2\mathrm{e}^{-\sqrt{-\lambda}x}</span>；代入 <span class="tex-math">u(0) = u(1) = 0</span> 仍得 <span class="tex-math">C_1 = C_2 = 0</span>）</span>，这不可能满足边界条件，除非 <span class="tex-math">C = 0</span>，仍不合要求.</p>
<p>若 <span class="tex-math">\lambda &gt; 0</span>，则可以直接解得 <span class="tex-math">u = C_1\cos(\sqrt{\lambda}x) + C_2\sin(\sqrt{\lambda}x)</span>. 代入 <span class="tex-math">u(0) = u(1) = 0</span> 可得 <span class="tex-math tex-display">\lambda_k = (k\pi)^2, \quad u_k = C_k\sin(k\pi x).</span></p>
<p>(2) 由第一问可知，二阶椭圆算子 <span class="tex-math">-\frac{\mathrm{d}^2}{\mathrm{d}x^2}</span> 在此条件下的特征值为 <span class="tex-math">\{(k\pi)^2\}_{k \in \mathbb{Z}_+}</span>. 而 <span class="tex-math">\frac{\pi^2}{2}</span> 不是特征值，据第三存在定理，可得方程 <span class="tex-math tex-display">\begin{cases}
    u'' + \dfrac{\pi^2}{2} u = x &amp; \text{in } U, \\
    u = 0 &amp; \text{on } \partial U.
  \end{cases}</span> 存在唯一的 <span class="tex-math">H_0^1</span> 弱解 <span class="tex-math">u</span>.</p>
<p>下面估计 <span class="tex-math">\int_U u^2\,\mathrm{d}x</span>. 为此，方程两边同时乘以 <span class="tex-math">u</span> 并积分可得： <span class="tex-math tex-display">\int_0^1 uu''\,\mathrm{d}x + \frac{\pi^2}{2}\int_0^1 u^2\,\mathrm{d}x = \int_0^1 xu\,\mathrm{d}x.</span> 分部积分可得： <span class="tex-math tex-display">\int_0^1 (u')^2\,\mathrm{d}x = \frac{\pi^2}{2}\int_0^1 u^2\,\mathrm{d}x - \int_0^1 xu\,\mathrm{d}x.</span> 据主特征值变分原理可得： <span class="tex-math tex-display">\lambda_1 = \pi^2 = \inf_{u \in H_0^1,\, u \neq 0} \frac{\|Du\|_{L^2}^2}{\|u\|_{L^2}^2}.</span> 这说明 <span class="tex-math">\int_0^1 (u')^2\,\mathrm{d}x \ge \pi^2 \int_0^1 u^2\,\mathrm{d}x</span>.</p>
<p>于是 <span class="tex-math tex-display">\frac{\pi^2}{2}\int_0^1 u^2\,\mathrm{d}x \le -\int_0^1 xu\,\mathrm{d}x \le \|x\|_{L^2}\|u\|_{L^2} \Rightarrow \int_0^1 u^2\,\mathrm{d}x \le \frac{4}{3\pi^4}.</span> <span class="tex-math">\square</span></p>
<p><strong>评分标准：</strong>每一问 <span class="tex-math">10</span> 分. 第一问：<span class="tex-math">\lambda = 0</span>，<span class="tex-math">\lambda &lt; 0</span> 每种情况各 <span class="tex-math">2</span> 分，或者直接说明 <span class="tex-math">-\frac{\mathrm{d}^2}{\mathrm{d}x^2}</span> 的特征值非负. <span class="tex-math">\lambda &gt; 0</span> 的情况 <span class="tex-math">6</span> 分. 第二问：证明弱解存在唯一，得 <span class="tex-math">3</span> 分. 想到主特征值变分原理并解决问题，<span class="tex-math">7</span> 分. 第二问可以直接把方程解出来并估计，正确计算的，不扣分.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">U</span> 是有界连通开集，称 <span class="tex-math">u \in H^1(U)</span> 是如下 Neumann 边值问题（20分） <span class="tex-math tex-display">\begin{cases}
    -\Delta u = f &amp; \text{in } U, \\
    \dfrac{\partial u}{\partial \nu} = 0 &amp; \text{on } \partial U
  \end{cases}</span> 的弱解，是指对任意 <span class="tex-math">v \in H^1(U)</span> 成立 <span class="tex-math tex-display">\int_U Du \cdot Dv\,\mathrm{d}x = \int_U fv\,\mathrm{d}x.</span> 现设 <span class="tex-math">f \in L^2(U)</span>. 证明：上述方程弱解存在当且仅当 <span class="tex-math">\int_U f\,\mathrm{d}x = 0</span>.</p>
<p><strong>【解答】</strong> <strong>证明：</strong></p>
<p><span class="tex-math">(\Rightarrow)</span>：令 <span class="tex-math">v = 1</span> 即可.</p>
<p><span class="tex-math">(\Leftarrow)</span>：令 <span class="tex-math tex-display">B[u, v] = \int_U Du \cdot Dv\,\mathrm{d}x, \quad H_\sigma^1(U) := \left\{u \in H^1(U) \;\middle|\; \int_U u\,\mathrm{d}x = 0\right\}.</span></p>
<p><strong>Step 1:</strong> <span class="tex-math">H_\sigma^1(U)</span> 是 Hilbert 空间，内积为 <span class="tex-math">B[\cdot, \cdot]</span>.</p>
<p>事实上，<span class="tex-math">H^1(U)</span> 上的连续线性泛函 <span class="tex-math">l : H^1(U) \to \mathbb{R}</span>，<span class="tex-math">l(u) := \int_U u\,\mathrm{d}x</span> 满足 <span class="tex-math">H_\sigma^1(U) = l^{-1}(0)</span>，这是 <span class="tex-math">H^1(U)</span> 中的闭集. 从而 <span class="tex-math">H_\sigma^1(U)</span> 是 <span class="tex-math">H^1(U)</span> 的闭子空间（闭集在连续映射下的原像是闭集），进而是 Hilbert 空间.</p>
<p><span class="tex-math">B[\cdot, \cdot]</span> 的双线性是显然的. 下面只要证明 <span class="tex-math">B[u, u] = 0</span> 当且仅当 <span class="tex-math">u = 0</span> in <span class="tex-math">H_\sigma^1</span>. 事实上由连通集的 Poincaré 不等式即有 <span class="tex-math">\|u - \langle u \rangle_U\|_{L^2} \le \|Du\|_{L^2} = \sqrt{B[u, u]} = 0</span>，而 <span class="tex-math">\langle u \rangle_U = 0</span>，这就证明了第一步.<span class="exam-errata">（勘误：此处有两处疏漏：(i) Poincaré 不等式应带常数 <span class="tex-math">C</span>，即 <span class="tex-math">\|u - \langle u \rangle_U\|_{L^2} \le C\|Du\|_{L^2}</span>；(ii) 除验证正定性（以及对称性）外，还需说明 <span class="tex-math">\sqrt{B[u, u]} = \|Du\|_{L^2}</span> 与原 <span class="tex-math">H^1(U)</span> 范数等价（同样由 Poincaré 不等式得出），从而保证以 <span class="tex-math">B[\cdot, \cdot]</span> 为内积时完备）</span></p>
<p><strong>Step 2:</strong> 据 Riesz 表示定理，对任意 <span class="tex-math">f \in L^2(U)</span> with <span class="tex-math">\int_U f = 0</span>，存在唯一的 <span class="tex-math">u_f \in H_\sigma^1(U)</span>，使得对任意 <span class="tex-math">v \in H_\sigma^1(U)</span>，成立 <span class="tex-math tex-display">\int_U Du_f \cdot Dv\,\mathrm{d}x = B[u_f, v] = (f, v).</span></p>
<p><strong>Step 3:</strong> 对任意的 <span class="tex-math">v \in H^1(U)</span>，我们知道 <span class="tex-math">v - \langle v \rangle_U \in H_\sigma^1(U)</span>. 于是由 Step 2，给定 <span class="tex-math">f \in L^2</span>，存在唯一的 <span class="tex-math">u_f \in H_\sigma^1 \subset H^1</span>，满足 <span class="tex-math tex-display">(f, v - \langle v \rangle_U) = \int_U Du_f \cdot D(v - \langle v \rangle_U)\,\mathrm{d}x.</span> 又因为 <span class="tex-math">\int_U f = 0</span>，所以上式左边 <span class="tex-math">= (f, v)</span>. 这样我们就证明了结论. <span class="tex-math">\square</span></p>
<p><strong>评分标准：</strong>左边推右边，<span class="tex-math">5</span> 分. 后面每个 Step 各 <span class="tex-math">5</span> 分. 用 Fredholm 二择一只能得出左边推右边，正确证明的得 <span class="tex-math">5</span> 分，否则得零分.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设（20分） <span class="tex-math tex-display">\begin{cases}
    \mathbf{u}_k \rightharpoonup \mathbf{u} &amp; \text{in } L^2(0, T; H_0^1(U)), \\
    \mathbf{u}_k' \rightharpoonup \mathbf{v} &amp; \text{in } L^2(0, T; H^{-1}(U)).
  \end{cases}</span> 证明：<span class="tex-math">\mathbf{u}' = \mathbf{v}</span> in <span class="tex-math">L^2(0, T; H^{-1}(U))</span>.</p>
<p><strong>【解答】</strong> <strong>证明：</strong>我们断言：</p>
<p><strong>Claim:</strong> 对任意 <span class="tex-math">\varphi \in C_c^\infty(0, T)</span>，<span class="tex-math">w \in H_0^1(U)</span>，成立： <span class="tex-math tex-display">\left\langle \int_0^T \varphi'(t)\mathbf{u}(t)\,\mathrm{d}t, w \right\rangle = \left\langle -\int_0^T \mathbf{v}(t)\varphi(t)\,\mathrm{d}t, w \right\rangle,</span> 其中 <span class="tex-math">\langle \cdot, \cdot \rangle</span> 代表 <span class="tex-math">H^{-1}(U), H_0^1(U)</span> 中元素之间的作用（pairing）.</p>
<p>若 Claim 获证，那么在 <span class="tex-math">H^{-1}(U)</span> 中（即作为 <span class="tex-math">H_0^1(U)</span> 上的连续线性泛函）成立： <span class="tex-math tex-display">\int_0^T \varphi'(t)\mathbf{u}(t)\,\mathrm{d}t = -\int_0^T \mathbf{v}(t)\varphi(t)\,\mathrm{d}t.</span> 再由时间弱导数定义知 <span class="tex-math tex-display">\int_0^T \varphi'(t)\mathbf{u}(t)\,\mathrm{d}t = -\int_0^T \mathbf{u}'(t)\varphi(t)\,\mathrm{d}t.</span> 这样就有 <span class="tex-math">\mathbf{u}' = \mathbf{v}</span> in <span class="tex-math">L^2(0, T; H^{-1}(U))</span>.</p>
<p>Claim 的证明仍然由直接计算可得：注意到 <span class="tex-math">t \mapsto \pi(t)w \in L^2(0, T; H_0^1)</span><span class="exam-errata">（勘误：原文误写 <span class="tex-math">\pi(t)w</span>，应为 <span class="tex-math">\varphi(t)w</span> 与 <span class="tex-math">\varphi'(t)w</span>）</span>，那么： <span class="tex-math tex-display">\begin{align*}
  \left\langle \int_0^T \varphi'(t)\mathbf{u}(t)\,\mathrm{d}t, w \right\rangle
  &amp;= \int_0^T \langle \varphi'(t)\mathbf{u}(t), w \rangle\,\mathrm{d}t \\
  &amp;= \int_0^T \langle \mathbf{u}(t), \varphi'(t)w \rangle\,\mathrm{d}t \\
  \bigl(\mathbf{u}_k \rightharpoonup \mathbf{u}\ \text{in } L^2(0, T; H_0^1(U))\bigr)
  &amp;= \lim_{k \to \infty} \int_0^T \langle \mathbf{u}_k(t), \varphi'(t)w \rangle\,\mathrm{d}t \\
  &amp;= \lim_{k \to \infty} \int_0^T \langle \mathbf{u}_k(t)\varphi'(t), w \rangle\,\mathrm{d}t \\
  &amp;= \lim_{k \to \infty} \left\langle \int_0^T \mathbf{u}_k(t)\varphi'(t)\,\mathrm{d}t, w \right\rangle \\
  &amp;= -\lim_{k \to \infty} \left\langle \int_0^T \mathbf{u}_k'(t)\varphi(t)\,\mathrm{d}t, w \right\rangle \\
  &amp;= -\lim_{k \to \infty} \int_0^T \langle \mathbf{u}_k'(t)\varphi(t), w \rangle\,\mathrm{d}t \\
  \bigl(\mathbf{u}_k' \rightharpoonup \mathbf{v}\ \text{in } L^2(0, T; H^{-1}(U))\bigr)
  &amp;= -\int_0^T \langle \mathbf{v}(t), \varphi(t)w \rangle\,\mathrm{d}t \\
  &amp;= \left\langle -\int_0^T \mathbf{v}(t)\varphi(t)\,\mathrm{d}t, w \right\rangle
\end{align*}</span> <span class="tex-math">\square</span></p>
<p><strong>注：</strong>断言的证明占 <span class="tex-math">15</span> 分. 要注意到 <span class="tex-math">\mathbf{u}' = \mathbf{v}</span> 的定义是 <span class="tex-math">\int_0^T \varphi'(t)\mathbf{u}(t)\,\mathrm{d}t = -\int_0^T \mathbf{u}'(t)\varphi(t)\,\mathrm{d}t</span>. 写错定义或者写错要证内容的，扣 <span class="tex-math">15</span> 分以上. Claim 证明之后的论述占 <span class="tex-math">5</span> 分.</p>
<p>Claim 的证明中，两次取弱极限各 <span class="tex-math">5</span> 分，分部积分那一步占 <span class="tex-math">5</span> 分. 如果没有出现时间积分与空间积分交换但其它过程正确，扣 <span class="tex-math">3</span> 分.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设具有紧支集的函数 <span class="tex-math">u \in H^1(\mathbb{R}^n) \cap L^6(\mathbb{R}^n)</span> 是半线性方程（15分） <span class="tex-math tex-display">-\Delta u + u^3 = f \quad \text{in } \mathbb{R}^n</span> 的弱解，其中 <span class="tex-math">f \in L^2(\mathbb{R}^n)</span>，证明：<span class="tex-math">u \in H^2(\mathbb{R}^n)</span>.</p>
<p><strong>【解答】</strong> <strong>证明一：</strong>设 <span class="tex-math">U</span> 是有界开集，边界光滑，<span class="tex-math">\operatorname{Spt}(u) \subset U</span>. 由于 <span class="tex-math">f - u^3 \in L^2(U)</span>，由椭圆方程正则性定理即有 <span class="tex-math">u \in H^2</span>.</p>
<p><strong>证明二：</strong>由弱解定义知：对任意 <span class="tex-math">v \in H^1(\mathbb{R}^n)</span>，成立： <span class="tex-math tex-display">\int Du \cdot Dv + u^3 v\,\mathrm{d}x = \int fv\,\mathrm{d}x.</span> 设 <span class="tex-math">0 &lt; |h| \ll 1</span>，令 <span class="tex-math">v = -D_k^{-h} D_k^h u</span>，则据 <span class="tex-math">u \in H^1</span> 且紧支可得 <span class="tex-math">v \in H^1</span>，代入上式可得： <span class="tex-math tex-display">-\int \bigl(Du \cdot D D_k^{-h} D_k^h u + u^3 D_k^{-h} D_k^h u\bigr)\,\mathrm{d}x = -\int f D_k^{-h} D_k^h u\,\mathrm{d}x.</span> 首先： <span class="tex-math tex-display">-\int Du \cdot D D_k^{-h} D_k^h u\,\mathrm{d}x = -\int Du \cdot D_k^{-h} D_k^h Du\,\mathrm{d}x = \int |D_k^h Du|^2\,\mathrm{d}x.</span> 其次： <span class="tex-math tex-display">\begin{align*}
  -\int u^3 D_k^{-h} D_k^h u\,\mathrm{d}x
  &amp;= \int D_k^h(u^3) D_k^h u\,\mathrm{d}x = \int \frac{u^3(x + he_k) - u^3(x)}{h} \cdot \frac{u(x + he_k) - u(x)}{h}\,\mathrm{d}x \\
  &amp;= \int \frac{u^3(x + he_k) - u^3(x)}{u(x + he_k) - u(x)} \cdot \left(\frac{u(x + he_k) - u(x)}{h}\right)^2\,\mathrm{d}x \\
  (\text{中值定理}) &amp;= 3u^2(\zeta)\|D_k^h u\|_{L^2}^2 \ge 0.
\end{align*}</span> <span class="exam-errata">（勘误：此处不能对 <span class="tex-math">u</span> 用中值定理（<span class="tex-math">u</span> 未必连续）且 <span class="tex-math">\zeta</span> 依赖于 <span class="tex-math">x</span>，不能提到积分号外；同时应避免 <span class="tex-math">u(x + he_k) = u(x)</span> 时分母为零。更严谨的写法是直接分解 <span class="tex-math">u^3(x + he_k) - u^3(x) = \bigl(u(x + he_k) - u(x)\bigr)\bigl(u^2(x + he_k) + u(x + he_k)u(x) + u^2(x)\bigr)</span>，由 <span class="tex-math">a^2 + ab + b^2 \ge 0</span> 直接得原积分 <span class="tex-math">\ge 0</span>）</span></p>
<p>这样的话， <span class="tex-math tex-display">\int |D_k^h Du|^2\,\mathrm{d}x \le \int fv\,\mathrm{d}x \le \frac{1}{2}\int f^2 + \frac{1}{2}\int v^2 \le \frac{1}{2}\int f^2 + \frac{1}{2}\int |DD_k^h u|^2\,\mathrm{d}x.</span> 也就是 <span class="tex-math tex-display">\int |D_k^h Du|^2\,\mathrm{d}x \le \int f^2.</span> 所以 <span class="tex-math tex-display">\|D^2 u\|_{L^2} \le \|f\|_{L^2} &lt; \infty.</span> <span class="exam-errata">（勘误：此处对单个 <span class="tex-math">k</span> 应得 <span class="tex-math">\|Du_{x_k}\|_{L^2} \le \|f\|_{L^2}</span>，对 <span class="tex-math">k = 1, \dots, n</span> 求和后应为 <span class="tex-math">\|D^2 u\|_{L^2} \le \sqrt{n}\|f\|_{L^2}</span>）</span> <span class="tex-math">\square</span></p>
<p><strong>评分标准：</strong></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>正则性定理使用正确，得 <span class="tex-math">15</span> 分；使用错误，扣 <span class="tex-math">9</span> 分以上；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>不能通过证明 <span class="tex-math">\Delta u \in L^2</span> 来证明 <span class="tex-math">\|D^2 u\|_{L^2} &lt; \infty</span>. 因为这依赖于分部积分，而 <span class="tex-math">H^2</span> 函数不能分部积分<span class="exam-errata">（勘误：此处表述有误，意指在尚未证得 <span class="tex-math">u \in H^2</span> 时不能对 <span class="tex-math">\int (\Delta u)^2\,\mathrm{d}x</span> 分部积分转化为 <span class="tex-math">\int |D^2 u|^2\,\mathrm{d}x</span>）</span>. 另外，有同学用紧支集光滑函数逼近，但只能做到 <span class="tex-math">H^1 \cap L^6</span> 的逼近，无法做到二阶导逼近. 对紧支光滑函数证到结论的，得 <span class="tex-math">7</span>–<span class="tex-math">9</span> 分.</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>方法 2：弱解定义，<span class="tex-math">3</span> 分. 对 <span class="tex-math">\int Du \cdot Dv</span> 的化简，<span class="tex-math">3</span> 分. <span class="tex-math">u^3 v</span> 的估计，<span class="tex-math">3</span> 分. 右边的估计，<span class="tex-math">3</span> 分. 最后差商的估计，<span class="tex-math">3</span> 分. 其它方法也可，因为可以用 <span class="tex-math">u</span> 的 <span class="tex-math">L^6</span>，<span class="tex-math">Du</span> 的 <span class="tex-math">L^2</span> 控制.</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>考虑热方程：（25分） <span class="tex-math tex-display">\begin{cases}
    \partial_t u - \Delta u = 0 &amp; \text{in } U \times (0, \infty), \\
    u = 0 &amp; \text{on } \partial U \times [0, \infty),
  \end{cases}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">u_1(x, t), u_2(x, t) \in C_1^2(U \times (0, \infty)) \cap C(\overline{U} \times [0, \infty))</span> 是上述热方程的解，初值分别为 <span class="tex-math tex-display">u_1(x, 0) := g_1(x) \in C^1(\overline{U}), \quad u_2(x, 0) := g_2(x) \in C^1(\overline{U}).</span> 设 <span class="tex-math">g_1(x) \le g_2(x)</span> 对任意 <span class="tex-math">x \in U</span> 成立，证明： <span class="tex-math tex-display">u_1(x, t) \le u_2(x, t) \quad (\forall t \ge 0,\ x \in U).</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">u(x, t) \in C_1^2(U \times (0, \infty)) \cap C(\overline{U} \times [0, \infty))</span> 是上述热方程的解，初值为 <span class="tex-math">u(x, 0) := u_0(x) \in C^1(\overline{U})</span>. 证明： <span class="tex-math tex-display">\lim_{t \to \infty} \|u(\cdot, t)\|_{L^2(U)} = 0.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>在 (2) 的条件下，证明：对任意 <span class="tex-math">x \in U</span>，一致地成立： <span class="tex-math tex-display">\lim_{t \to \infty} |u(x, t)| = 0.</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>证明：</strong>(1) 令 <span class="tex-math">v = u_1 - u_2</span>，则 <span class="tex-math">v(0) = g_1 - g_2 \le 0</span>. <span class="tex-math">v</span> 满足 <span class="tex-math tex-display">\begin{cases}
    \partial_t v - \Delta v = 0 &amp; \text{in } U \times (0, \infty), \\
    v = 0 &amp; \text{on } \partial U \times [0, \infty), \\
    v = g_1 - g_2 \le 0 &amp; \text{on } U \times \{t = 0\}.
  \end{cases}</span> 据弱极大值原理，对任意 <span class="tex-math">T &gt; 0</span>，在 <span class="tex-math">\overline{U}_T</span> 上显然有 <span class="tex-math">v(x, t) \le 0</span>. 由 <span class="tex-math">T</span> 任意性即得结论.</p>
<p>(2) 方程两边乘以 <span class="tex-math">u</span>，对 <span class="tex-math">x</span> 变量积分可得： <span class="tex-math tex-display">\frac{1}{2}\frac{\mathrm{d}}{\mathrm{d}t}\|u(t)\|_{L^2}^2 - \int_U u\Delta u\,\mathrm{d}x = 0.</span> 分部积分可得 <span class="tex-math tex-display">\frac{\mathrm{d}}{\mathrm{d}t}\|u(t)\|_{L^2}^2 = -\|Du(t)\|_{L^2}^2.</span> <span class="exam-errata">（勘误：左侧漏写系数 <span class="tex-math">\frac{1}{2}</span>（或右侧漏写系数 <span class="tex-math">2</span>），应为 <span class="tex-math">\frac{1}{2}\frac{\mathrm{d}}{\mathrm{d}t}\|u(t)\|_{L^2}^2 = -\|Du(t)\|_{L^2}^2</span>）</span></p>
<p>据主特征值变分原理知 <span class="tex-math">\lambda_1 = \pi^2 = \inf_{u \in H_0^1,\, u \neq 0} \frac{\|Du\|_{L^2}^2}{\|u\|_{L^2}^2} &gt; 0</span>，所以 <span class="tex-math">\|Du\|_{L^2}^2 \ge \lambda \|u\|_{L^2}^2</span><span class="exam-errata">（勘误：此处 <span class="tex-math">U \subseteq \mathbb{R}^n</span> 为一般有界开集，主特征值 <span class="tex-math">\lambda_1</span> 未必等于 <span class="tex-math">\pi^2</span>（仅在 <span class="tex-math">U = (0, 1)</span> 时成立），但仍有 <span class="tex-math">\lambda_1 &gt; 0</span>；且 <span class="tex-math">\lambda \|u\|_{L^2}^2</span> 漏写下标 <span class="tex-math">1</span>，应为 <span class="tex-math">\lambda_1 \|u\|_{L^2}^2</span>）</span>，这就说明 <span class="tex-math tex-display">\frac{\mathrm{d}}{\mathrm{d}t}\frac{1}{2}\|u(t)\|_{L^2}^2 \le -\lambda_1 \|u(t)\|_{L^2}^2.</span> 由 Gronwall 不等式即得 <span class="tex-math tex-display">\|u(\cdot, t)\|_{L^2} \le \mathrm{e}^{-\lambda_1 t}\|u_0\|_{L^2} \to 0 \quad \text{as } t \to 0.\text{{\color{#000}（勘误：原文误写 $t \to 0$，应为 $t \to \infty$）}}</span></p>
<p>(3) 设 <span class="tex-math">\lambda_1 &gt; 0</span> 是 <span class="tex-math">-\Delta</span>（零边值问题）的主特征值，<span class="tex-math">0 &lt; w_1 \in C^\infty(\overline{U})</span> 是对应的特征函数.</p>
<p>注意到，<span class="tex-math">u_s(x, t) := s\mathrm{e}^{-\lambda_1 t} w_1(x)</span> 是原方程以初值 <span class="tex-math">u_{s,0}(x) = s w_1(x)</span> 演化时的解.</p>
<p>而对任一给定的初值 <span class="tex-math">u_0 \in C^1(\overline{U})</span>，存在实数 <span class="tex-math">s, r</span> 使得对任意 <span class="tex-math">x \in U</span>，成立 <span class="tex-math tex-display">sw_1(x) \le u_0(x) \le rw_1(x).</span> 再由第一问（比较原理）知， <span class="tex-math tex-display">s\mathrm{e}^{-\lambda_1 t} w_1(x) \le u(x, t) \le r\mathrm{e}^{-\lambda_1 t} w_1(x).</span> 证毕.<span class="exam-note">（注：此处默认 <span class="tex-math">U</span> 连通（否则需在各连通分支上分别取主特征函数）；由 <span class="tex-math">u \in C(\overline{U} \times [0, \infty))</span> 与边界条件知 <span class="tex-math">u_0|_{\partial U} = 0</span>，结合 <span class="tex-math">u_0 \in C^1(\overline{U})</span> 与 Hopf 引理（<span class="tex-math">\frac{\partial w_1}{\partial \nu} &lt; 0</span> on <span class="tex-math">\partial U</span>）可保证存在常数 <span class="tex-math">s, r</span>；再由 <span class="tex-math">w_1 \in C^\infty(\overline{U})</span> 有界及 <span class="tex-math">\lambda_1 &gt; 0</span> 即得 <span class="tex-math">u(x, t)</span> 关于 <span class="tex-math">x \in U</span> 一致收敛于 <span class="tex-math">0</span>）</span></p>
<p><strong>评分标准：</strong>第一问 <span class="tex-math">10</span> 分，其中得出方程 <span class="tex-math">3</span> 分，极大值原理 <span class="tex-math">7</span> 分. 第二问 <span class="tex-math">6</span> 分，得到 <span class="tex-math">\frac{\mathrm{d}}{\mathrm{d}t}\|u(t)\|^2</span> 得 <span class="tex-math">2</span> 分，主特征值变分原理 <span class="tex-math">2</span> 分，Gronwall 不等式 <span class="tex-math">2</span> 分. 第三问 <span class="tex-math">9</span> 分，“注意到” <span class="tex-math">2</span> 分；对初值的估计，<span class="tex-math">6</span> 分；用第一问，<span class="tex-math">1</span> 分. 第三问用 Harnack 不等式（然而大家都用错了，而且证不出来），得 <span class="tex-math">4</span> 分；用特征函数系展开，得 <span class="tex-math">4</span> 分（因为有一个级数的绝对收敛证不出来）. 其它用反证法和一致连续的做法的全是错的，得分在 <span class="tex-math">2</span> 分以下.</p>
</dd>
</dl>
</div>
