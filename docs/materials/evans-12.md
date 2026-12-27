---
pageClass: material-page
title: "Evans 第 12 章笔记　非线性波方程"
---

# Evans 第 12 章笔记　非线性波方程

<div class="exam-links">

[全部资料](/materials/) · [微分方程 2（现代偏微分方程）](/math/modern-pde/) · [配套习题解答](/materials/evans-12-exercises) · [下载 PDF（230 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/notes/pdf/evans-12.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/notes/evans-12.tex)

</div>

> **课程笔记**　第 12.1–12.5 节，涉及次临界与能量临界波方程、解的不存在性。 据 zhangjy9610.me 收录的 USTC 学习资料排印。

## Ch 12非线性波方程

### §12.1　能量守恒与有限传播速度

<div class="exam-body" v-pre>
<p>本章考虑如下形式的波方程： <span class="tex-math tex-display">\begin{equation}
\partial_{tt} u - \Delta u + f(u) = 0 \qquad \text{in } \mathbb{R}^d \times (0, \infty).
\tag{$*$}
\end{equation}</span> <span class="tex-math">f</span> may be <span class="tex-math">f(u)</span> or <span class="tex-math">f(Du, u_t, u)</span>.</p>
<p>令 <span class="tex-math">F(x) = \displaystyle\int_0^x f(\xi) \,\mathrm{d}\xi</span>，<span class="tex-math">x \in \mathbb{R}</span>，则 <span class="tex-math">F(0) = 0</span>，<span class="tex-math">F'(x) = f(x)</span>。</p>
<p><strong>Thm 12.1.1（能量守恒）</strong> 设 <span class="tex-math">u</span> 为 <span class="tex-math">(*)</span> 的光滑解，且 <span class="tex-math">u(\cdot, t)</span> 支集是紧的，则 <span class="tex-math tex-display">E(t) := \int \left(\frac{1}{2}\bigl(u_t^2 + |\nabla u|^2\bigr) + F(u)\right) \,\mathrm{d}x</span> 是常数（即与 <span class="tex-math">t</span> 无关）。</p>
<p><strong><strong>证明：</strong></strong> 由方程 <span class="tex-math">\partial_t^2 u - \Delta u + f(u) = 0</span>，两边乘 <span class="tex-math">u_t</span>，并对 <span class="tex-math">x</span> 积分有： <span class="tex-math tex-display">\int u_t\bigl(u_{tt} - \Delta u + f(u)\bigr) \,\mathrm{d}x = 0.</span> 对第 <span class="tex-math">2</span> 项分部积分，得 <span class="tex-math tex-display">\begin{align*}
&amp;\Rightarrow \frac{1}{2}\frac{\,\mathrm{d}}{\,\mathrm{d}t}\int u_t^2 \,\mathrm{d}x + \int \nabla u_t \cdot \nabla u \,\mathrm{d}x + \frac{\,\mathrm{d}}{\,\mathrm{d}t}\int F(u) \,\mathrm{d}x = 0 \\
&amp;\Rightarrow \frac{\,\mathrm{d}}{\,\mathrm{d}t}\left(\int \left(\frac{1}{2}\bigl(u_t^2 + |\nabla u|^2\bigr) + F(u)\right) \,\mathrm{d}x\right) = 0.
\end{align*}</span> 证毕！</p>
<p><strong>Thm 12.1.2（有限传播速度）</strong> 固定 <span class="tex-math">x_0 \in \mathbb{R}^d</span>，<span class="tex-math">t_0 &gt; 0</span>，定义 <span class="tex-math">(x_0, t_0)</span> 处的 <span class="tex-math tex-display">\begin{align*}
\text{倒向光锥}\quad K(x_0, t_0) &amp;:= \{(x, t) \mid 0 \le t \le t_0,\ |x - x_0| \le t_0 - t\}, \\
\text{边界}\quad \Gamma(x_0, t_0) &amp;:= \{(x, t) \mid 0 \le t \le t_0,\ |x - x_0| = t_0 - t\}.
\end{align*}</span> 设 <span class="tex-math">u</span> 为 <span class="tex-math">(*)</span> 的光滑解，则</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\forall (x_0, t_0) \in \mathbb{R}^d \times (0, \infty)</span>，有 <span class="tex-math tex-display">\frac{1}{\sqrt{2}} \int_{\Gamma(x_0, t_0)} \left(\frac{1}{2}|\partial_t u \cdot \vec{n} - Du|^2 + F(u)\right) \,\mathrm{d}S = e(0),</span> 其中 <span class="tex-math">\vec{n} := \dfrac{x - x_0}{|x - x_0|}</span>， <span class="tex-math tex-display">e(t) := \int_{B(x_0, t_0 - t)} \left(\frac{1}{2}\bigl((\partial_t u)^2 + |Du|^2\bigr) + F(u)\right) \,\mathrm{d}x, \qquad 0 \le t \le t_0.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">F \ge 0</span> 且在 <span class="tex-math">B(x_0, t_0)</span> 中，<span class="tex-math">u(\cdot, 0) = u_t(\cdot, 0) = 0</span>，则 <span class="tex-math">u \equiv 0 \text{ in } K(x_0, t_0)</span>。</p>
</dd>
</dl>
<p>其中 (1) 中的左边称作通过边界 <span class="tex-math">\Gamma(x_0, t_0)</span> 的能量流（Energy Flux）。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/evans-12-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong><strong>证明：</strong></strong> (1) 由 <span class="tex-math tex-display">e(t) = \int_{B(x_0, t_0 - t)} \left(\frac{1}{2}\bigl(u_t^2 + |\nabla u|^2\bigr) + F(u)\right) \,\mathrm{d}x,</span> 求导得 <span class="tex-math tex-display">\begin{align*}
e'(t) &amp;= \int_{B(x_0, t_0 - t)} \bigl(\partial_t u \cdot \partial_t^2 u + \nabla u \cdot \nabla u_t + f(u)\partial_t u\bigr) \,\mathrm{d}x \\
&amp;\quad - \int_{\partial B(x_0, t_0 - t)} \left(\frac{1}{2}\bigl(u_t^2 + |\nabla u|^2\bigr) + F(u)\right) \,\mathrm{d}S.
\end{align*}</span> 其中第一个积分 <span class="tex-math">= 0</span>（对第 <span class="tex-math">2</span> 项分部积分再代入方程）<span class="tex-math">+</span> 一个边界项，因此 <span class="tex-math tex-display">\begin{align*}
e'(t) &amp;= \int_{\partial B(x_0, t_0 - t)} \biggl(\underbrace{\frac{\partial u}{\partial \vec{n}}}_{=\,\nabla u \cdot \vec{n}} \cdot u_t - \frac{1}{2}\bigl(u_t^2 + |\nabla u|^2\bigr) - F(u)\biggr) \,\mathrm{d}S \\
&amp;= -\int_{\partial B(x_0, t_0 - t)} \left(\frac{1}{2}|u_t \vec{n} - \nabla u|^2 + F(u)\right) \,\mathrm{d}S.
\end{align*}</span> 从 <span class="tex-math">0</span> 到 <span class="tex-math">t_0</span> 积分： <span class="tex-math tex-display">\Rightarrow \underbrace{e(t_0)}_{\mathclap{=\,0\text{（因积分区域是一个点）}}} - e(0) = -\boxed{\frac{1}{\sqrt{2}}} \int_{\Gamma(x_0, t_0)} \left(\frac{1}{2}|u_t \vec{n} - \nabla u|^2 + F(u)\right) \,\mathrm{d}S</span> （其中 <span class="tex-math">\dfrac{1}{\sqrt{2}}</span> 在将 <span class="tex-math">\displaystyle\int_0^{t_0}\int_{\partial B(x_0, t_0 - t)}</span> 换成 <span class="tex-math">\displaystyle\int_{\Gamma(x_0, t_0)}</span> 时出现），从而 <span class="tex-math tex-display">\Rightarrow e(0) = \frac{1}{\sqrt{2}} \int_{\Gamma(x_0, t_0)} \left(\frac{1}{2}|u_t \vec{n} - \nabla u|^2 + F(u)\right) \,\mathrm{d}S.</span></p>
<p>(2) 若 <span class="tex-math">u(0) = \partial_t u(0) = 0 \text{ on } B(x_0, t_0)</span>，则 <span class="tex-math">F(0) = 0 \Rightarrow e(0) = 0</span>。 又 <span class="tex-math">F \ge 0</span>，<span class="tex-math">\therefore e'(t) \le 0 \Rightarrow e(t) \equiv 0 \Rightarrow \nabla u = 0,\ u_t = 0 \Rightarrow u = 0 \text{ in } K(x_0, t_0)</span>。</p>
<p>上述讨论表明，对非线性项形如 <span class="tex-math">f(u)</span> 时，波方程有能量守恒，但对一般的拟线性波方程 <span class="tex-math tex-display">\begin{equation}
\partial_t^2 u - \Delta u + f(\nabla u, u_t, u) = 0
\tag{$\#$}
\end{equation}</span> 而言，能量守恒不再成立，但仍具有有限传播速度。</p>
<p><strong>Thm 12.1.3</strong> 若 <span class="tex-math tex-display">\begin{cases}
f(0, 0, 0) = 0 \text{ 且 } u \text{ 为 } (\#) \text{ 的 } C^\infty \text{ 解，} \\
u(\cdot, 0) = 0 = \partial_t u(\cdot, 0) \quad \text{in } B(x_0, t_0),
\end{cases}</span> 则 <span class="tex-math">u</span> 在 <span class="tex-math">K(x_0, t_0)</span> 中恒为 <span class="tex-math">0</span>。</p>
<p><strong><strong>证明：</strong></strong> 令 <span class="tex-math tex-display">E(t) = \frac{1}{2}\int_{B(x_0, t_0 - t)} \bigl(u_t^2 + |\nabla u|^2 + u^2\bigr) \,\mathrm{d}x, \qquad 0 \le t \le t_0.</span> 求导得 <span class="tex-math tex-display">\begin{align*}
\Rightarrow E'(t) &amp;= \int_{B(x_0, t_0 - t)} \bigl(u_t u_{tt} + \nabla u \cdot \nabla u_t + u \cdot u_t\bigr) \,\mathrm{d}x \\
&amp;\quad - \frac{1}{2}\int_{\partial B(x_0, t_0 - t)} \bigl(u_t^2 + |\nabla u|^2 + u^2\bigr) \,\mathrm{d}S.
\end{align*}</span> 对第一个积分的第 <span class="tex-math">2</span> 项分部积分，得 <span class="tex-math tex-display">\begin{align*}
E'(t) &amp;= \int_{B(x_0, t_0 - t)} u_t (u_{tt} - \Delta u + u) \,\mathrm{d}x \\
&amp;\quad + \int_{\partial B(x_0, t_0 - t)} \frac{\partial u}{\partial \vec{n}} u_t \,\mathrm{d}S - \frac{1}{2}\int_{\partial B(x_0, t_0 - t)} \bigl(u_t^2 + |\nabla u|^2 + u^2\bigr) \,\mathrm{d}S.
\end{align*}</span> 因为 <span class="tex-math">\displaystyle\int_{\partial B(x_0, t_0 - t)} \frac{\partial u}{\partial \vec{n}} u_t \,\mathrm{d}S \le \frac{1}{2}\int_{\partial B(x_0, t_0 - t)} \bigl(|\nabla u|^2 + u_t^2\bigr) \,\mathrm{d}S</span>，故上式后两项加起来 <span class="tex-math">\le 0</span>，于是 <span class="tex-math tex-display">E'(t) \le \int_{B(x_0, t_0 - t)} u_t\bigl(u - f(\nabla u, u_t, u)\bigr) \,\mathrm{d}x.</span> 由 <span class="tex-math">f(0, 0, 0) = 0</span>，<span class="tex-math">u \in C^\infty</span>，有 <span class="tex-math">|f(\nabla u, u_t, u)| \le C\bigl(|\nabla u| + |u_t| + |u|\bigr)</span>，从而 <span class="tex-math tex-display">\Rightarrow E'(t) \le C \int_{B(x_0, t_0 - t)} \bigl(u_t^2 + |\nabla u|^2 + u^2\bigr) \,\mathrm{d}x = C E(t).</span> 又 <span class="tex-math">E(0) = 0</span>，由 Gronwall 不等式 <span class="tex-math">\Rightarrow E(t) = 0 \Rightarrow u = 0 \text{ in } K(x_0, t_0)</span>。</p>
</div>

### §12.2　拟线性方程解在 Sobolev 空间中的存在性

<div class="exam-body" v-pre>
<p>考虑初值问题 <span class="tex-math tex-display">\begin{equation}
\begin{cases}
u_{tt} - \Delta u + f(\nabla u, u_t, u) = 0 &amp; \text{in } \mathbb{R}^d \times (0, T], \\
u(0) = g,\quad u_t(0) = h &amp; \text{on } \mathbb{R}^d \times \{t = 0\}.
\end{cases}
\tag{$\#$}
\end{equation}</span></p>
<p><strong>Thm 12.2.1</strong> <span class="tex-math">f(0, 0, 0) = 0</span>，<span class="tex-math">f : \mathbb{R}^d \times \mathbb{R}\times \mathbb{R}\to \mathbb{R}</span> 是 Lipschitz 连续的。设初值 <span class="tex-math">g \in H_{\mathrm{loc}}^1(\mathbb{R}^d)</span>，<span class="tex-math">h \in L_{\mathrm{loc}}^2(\mathbb{R}^d)</span>。则 <span class="tex-math">\forall T &gt; 0</span>，<span class="tex-math">\exists!</span> 解 <span class="tex-math">u \in L^\infty(0, T; H^1(\mathbb{R}^d))</span> with <span class="tex-math">u_t \in L^\infty(0, T; L^2(\mathbb{R}^d))</span> 满足 IVP <span class="tex-math">(\#)</span>。</p>
<p><strong><strong>证明：</strong></strong> 设齐次波方程（<span class="tex-math">\Box := \partial_t^2 - \Delta</span>） <span class="tex-math tex-display">\begin{cases}
\Box u = 0, \\
u(0) = g,\quad u_t(0) = h
\end{cases}</span> 的解为 <span class="tex-math">S(t)(g, h)</span>，则 <span class="tex-math tex-display">S(t)(g, h) = \cos(t\sqrt{-\Delta})g + \frac{\sin(t\sqrt{-\Delta})}{\sqrt{-\Delta}}h,</span> i.e. <span class="tex-math tex-display">\hat{u}(\xi) = \cos(t|\xi|)\hat{g}(\xi) + \frac{\sin(t|\xi|)}{|\xi|}\hat{h}(\xi).</span> 再由 Duhamel 原理，知原方程 <span class="tex-math">(\#)</span> 的解为 <span class="tex-math tex-display">u(x, t) = S(t)(g, h) - \int_0^t S(t - \tau)\bigl(0,\, f(u_t, \nabla u, u)\bigr) \,\mathrm{d}\tau.</span> 设 <span class="tex-math">\chi \in C_0^\infty(\mathbb{R}^d)</span>， <span class="tex-math tex-display">\chi \begin{cases}
\equiv 1 &amp; \text{in } B(0, R), \\
\equiv 0 &amp; \text{in } B(0, 2R)^c,
\end{cases}
\qquad 0 \le \chi \le 1,</span> 则 <span class="tex-math">\chi g \in H^1(\mathbb{R}^d)</span>，<span class="tex-math">\chi h \in L^2(\mathbb{R}^d)</span>。</p>
<p>下面用压缩映像原理证明方程解存在唯一。令 <span class="tex-math tex-display">\begin{align*}
X_T &amp;= \left\{ u : \sup_{0 \le t \le T} \bigl(\|u\|_{H^1}^2 + \|u_t\|_{L^2}^2\bigr) \le 2\|g\|_{H^1}^2 + 2\|h\|_{L^2}^2 \right\}, \\
\Phi &amp;: u \mapsto S(t)(g, h) - \int_0^t S(t - \tau)\bigl(0,\, f(u_t, \nabla u, u)\bigr) \,\mathrm{d}\tau.
\end{align*}</span></p>
<p>① <span class="tex-math">\Phi(X_T) \subseteq X_T</span>。</p>
<p>先估计齐次项 <span class="tex-math">S(t)(g, h)</span>： <span class="tex-math tex-display">\begin{align*}
\|S(t)(g, h)\|_{\dot{H}^1 \times L^2}^2
&amp;\xlongequal{\text{Plancherel}} \bigl\|\cos(t|\xi|)\,|\xi|\hat{g}(\xi)\bigr\|_{L^2}^2 + \biggl\|\overbrace{\left(\frac{\sin(t|\xi|)}{|\xi|}\right)}^{\text{有界乘子}}\hat{h}(\xi)\biggr\|_{L^2}^2 \\
&amp;\le \|g\|_{\dot{H}^1}^2 + \|h\|_{L^2}^2.
\end{align*}</span> 又因 <span class="tex-math">\|\cos(t\sqrt{-\Delta})\hat{g}\|_{L^2} \le \|g\|_{L^2}</span>，所以有： <span class="tex-math tex-display">\|S(t)(g, h)\|_{H^1 \times L^2} \le \|g\|_{H^1} + \|h\|_{L^2}.</span></p>
<p>下面估计非齐次项： <span class="tex-math tex-display">\begin{align*}
\sup_{0 \le t \le T} \left\|\int_0^t S(t - \tau)\bigl(0,\, f(u_t, \nabla u, u)\bigr) \,\mathrm{d}\tau\right\|_{H^1}
&amp;\overset{\text{广义 Minkowski}}{\le} \int_0^T \left\|S(t - \tau)\bigl(0,\, f(u_t, \nabla u, u)\bigr)\right\|_{H^1 \times L^2} \,\mathrm{d}\tau \\
&amp;\overset{\text{同上面齐次项估计}}{\le} \int_0^T \bigl(\|0\|_{H^1} + \|f\|_{L^2}\bigr) \,\mathrm{d}\tau \\
&amp;= \int_0^T \|f(u_t, \nabla u, u)\|_{L^2} \,\mathrm{d}\tau \\
&amp;\underset{f(0,0,0)=0}{\overset{f\text{ Lipschitz}}{\le}} \int_0^T \bigl\||u_t| + |\nabla u| + |u|\bigr\|_{L^2} \,\mathrm{d}\tau \\
&amp;\le CT \sup_{0 \le t \le T} \bigl(\|u_t\|_{L^2} + \|\nabla u\|_{L^2} + \|u\|_{L^2}\bigr) \\
&amp;\le CT\bigl(\|g\|_{H^1} + \|h\|_{L^2}\bigr).
\end{align*}</span> <span class="tex-math">\therefore</span> 取 <span class="tex-math">CT &lt; 1</span> 即有 <span class="tex-math">\Phi(X_T) \subset X_T</span>。</p>
<p>② <span class="tex-math">\Phi : X_T \to X_T</span> 是压缩映像。</p>
<p>设 <span class="tex-math">u, v \in X_T</span>，则 <span class="tex-math tex-display">\Phi(u) - \Phi(v) = \int_0^t S(t - \tau)\bigl(0,\, f(\nabla u, u_t, u) - f(\nabla v, v_t, v)\bigr) \,\mathrm{d}\tau,</span> <span class="tex-math tex-display">\begin{align*}
\|\Phi(u) - \Phi(v)\|_{H^1 \times L^2}
&amp;\underset{\text{同 \textcircled{\tiny 1} 证明}}{\le} \int_0^T \|f(\nabla u, u_t, u) - f(\nabla v, v_t, v)\|_{L^2} \,\mathrm{d}\tau \\
&amp;\le \int_0^T \bigl(\|\nabla u - \nabla v\|_{L^2} + \|u_t - v_t\|_{L^2} + \|u - v\|_{L^2}\bigr) \,\mathrm{d}\tau \\
&amp;\le CT \left(\sup_{0 \le t \le T} \bigl(\|u - v\|_{H^1} + \|u_t - v_t\|_{L^2}\bigr)\right).
\end{align*}</span> 取 <span class="tex-math">CT &lt; \dfrac{1}{2}</span> 即知： <span class="tex-math tex-display">\|\Phi(u) - \Phi(v)\|_{H^1 \times L^2} \le \frac{1}{2}\|u - v\|_{H^1 \times L^2}.</span> <span class="tex-math">\Phi : X_T \to X_T</span> 是压缩映像。由压缩映像原理知，<span class="tex-math">\exists!</span> 不动点 <span class="tex-math">u</span>，<span class="tex-math">\Phi(u) = u \Rightarrow</span> 当 <span class="tex-math">T &lt; \dfrac{1}{2C}</span> 时，方程存在唯一解 <span class="tex-math">u</span>。</p>
<p>③ 最后我们要证对一般的 <span class="tex-math">T &gt; 0</span> 也有对应的唯一解。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/evans-12-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p><span class="tex-math">\forall \tilde{R} &gt; R</span>，我们仍可以构造 <span class="tex-math">B(0, \tilde{R})</span> 上的解 <span class="tex-math">\tilde{u}</span>，使 <span class="tex-math">\tilde{u} = u \text{ on } B(0, R)</span>。这里由于波方程的有限传播速度这一性质，由此性质就有，<span class="tex-math">B(0, R) \times [0, T]</span> 内的解，完全依赖于 <span class="tex-math">B(0, \tilde{R})</span> 中的初值。</p>
<p>于是，<span class="tex-math">\forall \mathbb{R}^d</span> 的紧子集 <span class="tex-math">K</span>，都存在 <span class="tex-math">K</span> 上的短时间解 <span class="tex-math">u</span>。</p>
<p>下面再通过将 <span class="tex-math">[0, T]</span>（这个 <span class="tex-math">T &lt; \frac{1}{2C}</span>）上的解延拓到任一 <span class="tex-math">[0, T]</span> 中，这只要以 <span class="tex-math">T</span> 为初值（因 <span class="tex-math">\|u\|_{H^1 \times L^2} \le \|g\|_{H^1} + \|h\|_{L^2}</span>），再将方程往后演化 <span class="tex-math">T</span> 时间，得 <span class="tex-math">[T, 2T]</span> 上的解，此后不断重复即可。可行性由 <span class="tex-math">T</span> 时刻 <span class="tex-math">\|u\|_{H^1 \times L^2} \le \|g\|_{H^1} + \|h\|_{L^2}</span> 保证。</p>
<p>将 <span class="tex-math">f</span> 的 Lipschitz 条件去掉，我们证明短时间的局部解存在。</p>
<p><strong>Thm 12.2.2</strong> 设 <span class="tex-math">f : \mathbb{R}^d \times \mathbb{R}\times \mathbb{R}\to \mathbb{R}</span> 光滑，<span class="tex-math">f(0, 0, 0) = 0</span>。设 <span class="tex-math">g \in H^k(\mathbb{R}^d)</span>，<span class="tex-math">h \in H^{k-1}(\mathbb{R}^d)</span>，<span class="tex-math">k &gt; \dfrac{d}{2} + 1</span>。则 <span class="tex-math">\exists T &gt; 0</span> s.t. IVP <span class="tex-math tex-display">\begin{equation}
\begin{cases}
\Box u + f(\nabla u, u_t, u) = 0 &amp; \text{in } \mathbb{R}^d \times (0, T], \\
u(0) = g,\quad u_t(0) = h &amp; \text{on } \mathbb{R}^d \times \{0\}
\end{cases}
\tag{$\#$}
\end{equation}</span> 存在唯一解 <span class="tex-math">u \in L^\infty(0, T; H^k(\mathbb{R}^d))</span>，<span class="tex-math">u' \in L^\infty(0, T; H^{k-1}(\mathbb{R}^d))</span>。</p>
<p><strong>证明.</strong> 方程的解为： <span class="tex-math tex-display">u(t, x) = S(t)(g, h) - \int_0^t S(t - \tau)\bigl(0,\, f(\nabla u, u_t, u)\bigr) \,\mathrm{d}\tau,</span> 其中 <span class="tex-math">S(t)(g, h) = \cos(t\sqrt{-\Delta})g + \dfrac{\sin(t\sqrt{-\Delta})}{\sqrt{-\Delta}}h</span>。</p>
<p>令 <span class="tex-math tex-display">\begin{align*}
X_T &amp;= \left\{ u : \operatorname*{ess\,sup}_{0 \le t \le T} \|u_t\|_{H^{k-1}} + \operatorname*{ess\,sup}_{0 \le t \le T} \|u\|_{H^k} \le 2\|g\|_{H^k} + 2\|h\|_{H^{k-1}} \right\}, \\
\Phi &amp;: u \mapsto S(t)(g, h) - \int_0^t S(t - \tau)\bigl(0,\, f(\nabla u, u_t, u)\bigr) \,\mathrm{d}\tau.
\end{align*}</span></p>
<p>与 12.2.1 一样，我们证明 <span class="tex-math">\Phi : X_T \to X_T</span> 是压缩映像。</p>
<p>① <span class="tex-math">\Phi(X_T) \subseteq X_T</span>。</p>
<p><span class="tex-math">\forall u \in X_T</span>， <span class="tex-math tex-display">\Phi(u) = S(t)(g, h) + \int_0^t S(t - \tau)(0, f) \,\mathrm{d}\tau.</span> <span class="tex-math tex-display">\begin{align*}
\|S(t)(g, h)\|_{H^k \times H^{k-1}}
&amp;= \|\cos(t\sqrt{-\Delta})g\|_{H^k} + \left\|\frac{\sin(t\sqrt{-\Delta})}{\sqrt{-\Delta}}h\right\|_{H^{k-1}} \\
&amp;= \bigl\|\cos(t|\xi|)\hat{g} \cdot \langle\xi\rangle^k\bigr\|_{L^2} + \biggl\|\underbrace{\left(\frac{\sin(t|\xi|)}{|\xi|}\right)}_{\text{此乘子的界与 } t \text{ 有关}}\hat{h}\langle\xi\rangle^{k-1}\biggr\|_{L^2}.
\end{align*}</span> 所以考虑：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">|\xi| \ge 1</span> 时，上式 <span class="tex-math">\le \|\langle\xi\rangle^k \hat{g}\|_{L^2} + \|1 \cdot \langle\xi\rangle^{k-1}\hat{h}\|_{L^2} = \|g\|_{H^k} + \|h\|_{H^{k-1}}</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">|\xi| &lt; 1</span> 时，由于 <span class="tex-math">\dfrac{\sin(t|\xi|)}{|\xi|} \le t</span>，<span class="tex-math">\langle\xi\rangle^{k-1} \le 1</span>，故上式 <span class="tex-math">\le t\bigl(\|g\|_{H^1} + \|h\|_{L^2}\bigr)</span>。</p>
</dd>
</dl>
<p>于是： <span class="tex-math tex-display">\begin{align*}
\|S(t)(g, h)\|_{H^k \times H^{k-1}}
&amp;\le \|g\|_{H^k} + \|h\|_{H^{k-1}} + t\bigl(\|g\|_{H^1} + \|h\|_{L^2}\bigr) \\
&amp;\le C_T\bigl(\|g\|_{H^k} + \|h\|_{H^{k-1}}\bigr).
\end{align*}</span></p>
<p>下面估计 <span class="tex-math">\displaystyle\left\|\int_0^t S(t - \tau)(0, f) \,\mathrm{d}\tau\right\|_{H^{k-1}}</span>。</p>
<p>我们只考虑最高阶导数的情况，即 <span class="tex-math">\dot{H}^{k-1}</span> 范数，低阶是同理的。 <span class="tex-math tex-display">\begin{align*}
\left\|\int_0^t S(t - \tau)\bigl(0,\, f(u_t, \nabla u, u)\bigr) \,\mathrm{d}\tau\right\|_{\dot{H}^{k-1}}
&amp;\le \int_0^T \|f(u_t, \nabla u, u)\|_{\dot{H}^{k-1}} \,\mathrm{d}\tau \\
&amp;= \int_0^T \|\nabla^{k-1} f(u_t, \nabla u, u)\|_{L^2} \,\mathrm{d}\tau.
\end{align*}</span> 而 <span class="tex-math tex-display">\begin{align*}
\nabla^{k-1} f(u_t, \nabla u, u)
&amp;= \nabla^{k-2}\bigl(\nabla f(u_t, \nabla u, u)\bigr) \\
&amp;= \nabla^{k-2}\bigl(f'(u_t, \nabla u, u) \cdot (\nabla u_t, \nabla^2 u, \nabla u)\bigr) \\
&amp;= \cdots,
\end{align*}</span> 写开来是一些形如 <span class="tex-math">C_\alpha f^{(\alpha)} \partial^{\beta_1} u_t\,\partial^{\beta_2} u</span> 的项求和。</p>
<p>（不是很严格地）每个 <span class="tex-math">\|C_\alpha f^{(\alpha)} \partial^{\beta_1} u_t \, \partial^{\beta_2} u\|_{L^2}</span> 满足： <span class="tex-math tex-display">\begin{align*}
\|C_\alpha f^{(\alpha)} \partial^{\beta_1} u_t \, \partial^{\beta_2} u\|_{L^2}
&amp;\le C\bigl(\alpha, \|f^{(\alpha)}\|_{L^\infty}\bigr) \cdot \|\partial^{\beta_1} u_t \, \partial^{\beta_2} u\|_{L^2} \qquad (\beta_1 + \beta_2 \le k-1) \\
&amp;= \underbrace{C\bigl(\alpha, \|f^{(\alpha)}\|_{L^\infty}\bigr)}_{=:\,\widetilde{C}} \cdot \bigl\| (|\xi|^{\beta_1} \widehat{u_t}) * (|\xi|^{\beta_2} \widehat{u}) \bigr\|_{L^2} \\
&amp;= \widetilde{C} \left\| \int_{\mathbb{R}^d} \underbrace{|\eta|^{\beta_1} |\xi - \eta|^{\beta_2}}_{\lesssim\, |\xi|^{k-1}} \widehat{u_t}(\eta)\,\widehat{u}(\xi - \eta) \,\mathrm{d}\eta \right\|_{L_\xi^2} \\
&amp;\lesssim_{k,\alpha,\|f^{(\alpha)}\|_{L^\infty}} \left\| \int_{\mathbb{R}^d} |\xi|^{k-1} \widehat{u_t}(\eta)\,\widehat{u}(\xi - \eta) \,\mathrm{d}\eta \right\|_{L_\xi^2} \\
&amp;\lesssim \bigl\| |\xi|^{k-1} (\widehat{u_t} * \widehat{\nabla u})(\xi) \bigr\|_{L^2} \\
&amp;\lesssim \bigl\| |\xi|^{k-1} \widehat{u_t \cdot \nabla u} \bigr\|_{L^2} \\
&amp;= \|u_t \cdot \nabla u\|_{\dot{H}^{k-1}} \\
&amp;\overset{k &gt; \frac{d}{2} + 1}{\underset{H^k\text{ 是代数}}{\lesssim}} \|u_t\|_{\dot{H}^{k-1}} \|u\|_{\dot{H}^k}
\lesssim \|u_t\|_{H^{k-1}}^2 + \|u\|_{H^k}^2
\le \|g\|_{H^k}^2 + \|h\|_{H^{k-1}}^2.
\end{align*}</span> 于是： <span class="tex-math tex-display">\left\| \int_0^t S(t - \tau)(u_t, \nabla u, u) \,\mathrm{d}\tau \right\|_{H^{k-1}}
\le C_1 T \left( \|g\|_{H^k}^2 + \|h\|_{H^{k-1}}^2 \right)</span> <span class="tex-math tex-display">\implies \|\Phi(u)\|_{X_T} \le C' T \left( \|g\|_{H^k}^2 + \|h\|_{H^{k-1}}^2 \right).</span> 取 <span class="tex-math">T \le \frac{1}{2}</span> 即可。</p>
<p>② <span class="tex-math">\Phi</span> 是压缩映像，这与 ① 是同理的。</p>
<p>从而 <span class="tex-math">\Phi</span> 存在唯一（<span class="tex-math">\exists!</span>）不动点 <span class="tex-math">u \in L_t^\infty H_x^k</span>，with <span class="tex-math">u_t \in L_t^\infty H_x^{k-1}</span>，成为方程的解。 <span class="tex-math">\square</span></p>
</div>

## §12.33　D 非线性波方程（散焦、次临界）

<div class="exam-body" v-pre>
<p>考虑： <span class="tex-math tex-display">(*) \quad
\begin{cases}
\Box u + |u|^{p-1} u = 0, &amp; \text{in } \mathbb{R}^3 \times (0,\infty), \\[4pt]
\begin{aligned} u &amp;= g, \\ u_t &amp;= h, \end{aligned} &amp; \text{on } \mathbb{R}^3 \times \{0\},
\end{cases}</span> 其中 <span class="tex-math">1 \le p &lt; 5</span>，<span class="tex-math">g, h \in C_c^\infty(\mathbb{R}^3)</span>。定义其能量为 <span class="tex-math tex-display">E(t) = \int_{\mathbb{R}^3} \left( \frac{1}{2}\bigl(u_t^2 + |\nabla u|^2\bigr) + \frac{|u|^{p+1}}{p+1} \right) \,\mathrm{d}y.</span></p>
<p><strong>定理 12.3.1</strong><span class="tex-math">1 &lt; p &lt; 5</span> 时，<span class="tex-math">(*)</span> 有整体光滑解。</p>
<p>在证明该定理之前，我们先证明一个短时间存在性的判定方法。</p>
<p><strong>引理 12.3.2</strong>对方程 <span class="tex-math">(\#)</span>： <span class="tex-math tex-display">\begin{cases}
u_{tt} - \Delta u + f(u) = 0, &amp; \text{in } \mathbb{R}^3 \times (0,\infty), \quad f\colon \mathbb{R}\to \mathbb{R}\text{ 光滑}, \\
u(0) = g,\quad u_t(0) = h, &amp; g, h \in C_c^\infty(\mathbb{R}^3),
\end{cases}</span> 有：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\exists T &gt; 0</span> 及唯一解 <span class="tex-math">u</span>，在 <span class="tex-math">\mathbb{R}^3 \times (0, T)</span> 上存在。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若极大存在时间 <span class="tex-math">T^* &lt; +\infty</span>，则 <span class="tex-math">\displaystyle \lim_{t \uparrow T^*} \|u(\cdot, t)\|_{L^\infty(\mathbb{R}^3)} = +\infty</span>。</p>
</dd>
</dl>
<p><strong>证明：</strong> (1) 由上一节 <span class="tex-math">H^k</span> 存在性即得。</p>
<p>(2) 反证：设 <span class="tex-math">\exists M &gt; 0</span> s.t. <span class="tex-math">\displaystyle \sup_{0 \le t &lt; T^*} \|u(\cdot, t)\|_{L^\infty(\mathbb{R}^3)} \le M &lt; +\infty</span>，则该解 <span class="tex-math">u</span> 可以延拓到 <span class="tex-math">(0, T^* + \varepsilon)</span> 上。</p>
<p>令 <span class="tex-math">f_1(x) = f(x)\,\chi_{\{|x| &lt; \frac{3M}{2}\}}</span>。由 <span class="tex-math">\|u\|_{L^\infty(\mathbb{R}^3)} \le M</span> 知，<span class="tex-math">(\#)</span> 的解正好是 <span class="tex-math tex-display">\begin{cases}
\Box v + f_1(v) = 0, &amp; \text{in } \mathbb{R}^3 \times (0,\infty), \\
v(0) = g,\quad v_t(0) = h, &amp; g, h \in C_c^\infty(\mathbb{R}^3)
\end{cases}</span> 的解。但 <span class="tex-math">f_1</span> 是 Lipschitz 连续的，所以有 <span class="tex-math tex-display">u \in L^\infty\bigl((0, T_*); H^2\bigr), \qquad u_t \in L^\infty\bigl((0, T_*); H^1\bigr).</span> 考虑： <span class="tex-math tex-display">0 = \bigl\langle (u - v)_t,\, u_{tt} - \Delta u + f_1(u) - v_{tt} + \Delta v - f(v) \bigr\rangle</span> <span class="tex-math tex-display">\begin{align*}
\implies \frac{1}{2}\frac{\,\mathrm{d}}{\,\mathrm{d}t}\Bigl(\|(u - v)_t\|_{L^2}^2 + \|\nabla u - \nabla v\|_{L^2}^2\Bigr)
&amp;= -\bigl\langle (u - v)_t,\, f_1(u) - f(v) \bigr\rangle \\
&amp;\le C\Bigl(\|(u - v)_t\|_{L^2}^2 + \|u - v\|_{L^2}^2\Bigr) \qquad (\text{$f$ 局部 Lip，$|u| \le M$}).
\end{align*}</span></p>
<p>由 Gronwall 不等式知，在 <span class="tex-math">t = T^*</span> 时， <span class="tex-math tex-display">\|u - v\|_{L^2}^2 + \|\nabla u - \nabla v\|_{L^2}^2 = 0 \qquad (\text{因二方程初值相同}).</span> 所以 <span class="tex-math">u</span> 可以像 <span class="tex-math">v</span> 一样向前续。</p>
<p>下面证明 <span class="tex-math">1 &lt; p &lt; 5</span> 时的光滑整体解存在性。</p>
<p><strong>证明：</strong> 由引理知，<span class="tex-math">\exists T &gt; 0</span>，使得 <span class="tex-math">(*)</span> 的解 <span class="tex-math">u</span> 在 <span class="tex-math">\mathbb{R}^3 \times (0, T)</span> 中存在。我们要证： <span class="tex-math tex-display">\|u\|_{L^\infty(\mathbb{R}^3 \times (0, T))} \le C(T) \qquad (\text{某与 $T$ 有关的常数}).</span> 由 <span class="tex-math tex-display">u(t, x) = S(t)(g, h) - \int_0^t S(t - \tau)\bigl(0, |u|^{p-1} u\bigr) \,\mathrm{d}\tau,</span> 第一项是齐次方程的解，由 <span class="tex-math">g, h \in C_c^\infty(\mathbb{R}^3)</span> 及有限传播速度知，<span class="tex-math">S(t)(g, h)</span> 是 <span class="tex-math">\mathbb{R}^3 \times [0, T]</span> 上的有界光滑函数，所以只用估计第 <span class="tex-math">2</span> 项： <span class="tex-math tex-display">\begin{align*}
\int_0^t S(t - \tau)\bigl(0, |u|^{p-1} u\bigr) \,\mathrm{d}\tau
&amp;\overset{\text{Evans Ch2 Kirchhoff 公式}}{=} \int_0^t \int_{S^2} (|u|^{p-1} u)\bigl(\tau,\, x - (t - \tau)\sigma\bigr) \,\mathrm{d}\sigma\,(t - \tau) \,\mathrm{d}\tau \\
&amp;= \int_{B(x, t)} \frac{1}{|x - y|} (|u|^{p-1} u)\bigl(y,\, t - |x - y|\bigr) \,\mathrm{d}y.
\end{align*}</span> 令 <span class="tex-math">u^*(y) = u\bigl(y,\, t - |y - x|\bigr)</span>，则 <span class="tex-math tex-display">\begin{align*}
\text{上式}
&amp;= \int_{B(x, t)} \frac{(u^*)^{p-1} |u^*|}{|x - y|} \bigl(y,\, t - |x - y|\bigr) \,\mathrm{d}y \\
&amp;\overset{\text{H\"older}}{\le} \left( \int_{B(x, t)} \frac{|u^*|^2}{|x - y|^2} \,\mathrm{d}y \right)^{\frac{1}{2}} \left( \int_{B(x, t)} |u^*|^{2p-2} \,\mathrm{d}y \right)^{\frac{1}{2}}. \tag*{$(**)$}
\end{align*}</span> 第一个积分，我们考虑使用 Hardy 不等式： <span class="tex-math tex-display">\begin{equation*}
\int_{B(x, t)} \frac{|u^*|^2}{|y - x|^2} \,\mathrm{d}y
\le C \int_{B(x, t)} \left( |\nabla u^*|^2 + \frac{(u^*)^2}{t^2} \right) \,\mathrm{d}y. \tag*{\textcircled{1}}
\end{equation*}</span> 由 <span class="tex-math">u^*(y) = u\bigl(y,\, t - |y - x|\bigr)</span> 知，<span class="tex-math">\nabla u^* = \nabla u - \nu \cdot u_t</span>，其中 <span class="tex-math">\nu = \dfrac{y - x}{|y - x|}</span>。由定理 12.1.2 知 <span class="tex-math tex-display">\begin{align*}
\int_{B(x, t)} |\nabla u^*|^2 \,\mathrm{d}y
&amp;= \int_{B(x, t)} |\nabla u - \nu \cdot u_t|^2 \,\mathrm{d}y \\
&amp;= \frac{1}{\sqrt{2}} \int_{\Gamma(x, t)} |\nabla u - u_t \nu|^2 \,\mathrm{d}S \le E(0). \tag*{\textcircled{2}}
\end{align*}</span></p>
<p>又由 Poincaré 不等式（<span class="tex-math">\|u - \langle u \rangle_{B(x, r)}\|_{L^p(B(x, r))} \lesssim r \cdot \|\nabla u\|_{L^p(B(x, r))}</span>）知， <span class="tex-math tex-display">\int_{B(x, t)} \bigl|u^* - \langle u^* \rangle_{x, t}\bigr|^2 \,\mathrm{d}y \lesssim t^2 \int_{B(x, t)} |\nabla u^*|^2 \,\mathrm{d}y.</span> 左边拆括号，移项有 <span class="tex-math tex-display">\begin{align*}
\int_{B(x, t)} (u^*)^2 \,\mathrm{d}y
&amp;\le C t^2 \int_{B(x, t)} |\nabla u^*|^2 \,\mathrm{d}y + 2 \int_{B(x, t)} u^* \langle u^* \rangle_{x, t} \,\mathrm{d}y - \int_{B(x, t)} \langle u^* \rangle_{x, t}^2 \,\mathrm{d}y \\
&amp;\le C t^2 \int_{B(x, t)} |\nabla u^*|^2 \,\mathrm{d}y + \varepsilon\int_{B(x, t)} (u^*)^2 \,\mathrm{d}y \\
&amp;\qquad + \frac{1}{2\varepsilon} \int_{B(x, t)} \underbrace{\langle u^* \rangle_{x, t}^2}_{\text{与 } y \text{ 无关}} \,\mathrm{d}y - \int_{B(x, t)} \underbrace{\langle u^* \rangle_{x, t}^2}_{\text{与 } y \text{ 无关}} \,\mathrm{d}y \qquad (\text{带 }\varepsilon\text{ Young 不等式}).
\end{align*}</span> 取 <span class="tex-math">\varepsilon= \frac{1}{4}</span>，有 <span class="tex-math tex-display">\begin{equation*}
\implies \frac{1}{t^2} \int_{B(x, t)} (u^*)^2 \,\mathrm{d}y
\le C \left( \int_{B(x, t)} |\nabla u^*|^2 \,\mathrm{d}y + t \bigl|\langle u^* \rangle_{x, t}\bigr|^2 \right). \tag*{\textcircled{3}}
\end{equation*}</span></p>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/evans-12-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<div class="minipage">
<p>下面估计 <span class="tex-math">\bigl|\langle u^* \rangle_{x, t}\bigr|</span>： <span class="tex-math tex-display">\begin{align*}
\bigl|\langle u^* \rangle_{x, t}\bigr|
&amp;= \left| \frac{1}{|B(x, t)|} \int_{B(x, t)} u \,\mathrm{d}x \right|
\lesssim \frac{1}{t^3} \int_{\Gamma(x, t)} |u| \,\mathrm{d}S \\
&amp;\lesssim \frac{1}{t^3} \left( \int_{K(x, t)} |u_t| \,\mathrm{d}y \,\mathrm{d}s + \int_{B(x, t)} |g| \,\mathrm{d}y \right) \\
&amp;\lesssim \frac{1}{t^3} \left( \int_{K(x, t)} |u_t|^2 \,\mathrm{d}y \,\mathrm{d}s \right)^{\frac{1}{2}} |K(x, t)|^{\frac{1}{2}} + C \|g\|_{L^\infty} \\
&amp;\lesssim \frac{E(0)^{\frac{1}{2}}}{t^{\frac{1}{2}}} + \|g\|_{L^\infty}. \tag*{\textcircled{4}}
\end{align*}</span></p>
</div>
<p>由 ①～④ 知： <span class="tex-math tex-display">|I(x, t)| \lesssim \left( \int_{B(x, t)} |u^*|^{2(p-1)} \,\mathrm{d}y \right)^{\frac{1}{2}}.</span></p>
<dl class="exam-list">
<dt><span>(1°)</span></dt>
<dd>
<p><span class="tex-math">1 &lt; p \le 4</span> 时，<span class="tex-math">2(p - 1) \le 6 = 2^*</span>。由 Sobolev 嵌入定理， <span class="tex-math tex-display">\|(u^*)^{p-1}\|_{L^2(B(x, t))} \lesssim \|u^*\|_{H^1(B(x, t))}^{p-1} \le C
  \implies |u(x, t)| \le C.</span></p>
</dd>
<dt><span>(2°)</span></dt>
<dd>
<p><span class="tex-math">4 &lt; p &lt; 5</span> 时，<span class="tex-math">2(p - 1) = 2(p - 4) + 2^*</span>。 <span class="tex-math tex-display">\begin{align*}
  \implies |I(x, t)|
  &amp;\le C \left( \int_{B(0, t)} |u^*|^{2(p-1)} \,\mathrm{d}y \right)^{\frac{1}{2}} \\
  &amp;= C \left( \int_{B(0, t)} |u^*|^{2(p-4)} |u^*|^{2^*} \,\mathrm{d}y \right)^{\frac{1}{2}} \\
  &amp;\le C \|u^*\|_{L^\infty}^{p-4} \left( \int_{B(0, t)} |u^*|^{2^*} \,\mathrm{d}y \right)^{\frac{1}{2}} \\
  &amp;\le C \|u^*\|_{L^\infty}^{p-4} \|u^*\|_{H^1} \\
  &amp;\lesssim \|u^*\|_{L^\infty}^{p-4}.
\end{align*}</span> <span class="tex-math tex-display">\therefore\quad |u(x, t)| \lesssim 1 + \|u^*\|_{L^\infty}^{p-4} \lesssim \|u^*\|_{L^\infty}.</span></p>
</dd>
</dl>
</div>

## §12.4　能量临界 3D NLW

<div class="exam-body" v-pre>
<p>考虑初值问题 <span class="tex-math tex-display">(*) \quad
\begin{cases}
\Box u + u^5 = 0, &amp; \text{in } \mathbb{R}^3 \times (0,\infty), \\
u = g,\quad u_t = h, &amp; \text{on } \mathbb{R}^3 \times \{t = 0\},\qquad g, h \in C_c^\infty(\mathbb{R}^3).
\end{cases}</span> 能量为 <span class="tex-math tex-display">E(t) = \int_{\mathbb{R}^3} \left( \frac{1}{2}\bigl(u_t^2 + |\nabla u|^2\bigr) + \frac{u^6}{6} \right) \,\mathrm{d}y.</span></p>
<p>首先是方程的线性估计：</p>
<p><strong>定理 12.4.1</strong>设 <span class="tex-math">v</span> 是初值问题 <span class="tex-math tex-display">\begin{cases}
\Box v = f, &amp; \text{in } \mathbb{R}^3 \times (0,\infty), \\
v(0) = g,\quad \partial_t v(0) = h, &amp; \text{on } \mathbb{R}^3 \times \{t = 0\}
\end{cases}</span> 的解，则 <span class="tex-math">\forall T &gt; 0</span>， <span class="tex-math tex-display">\|v\|_{L_t^\infty L_x^6([0, T] \times \mathbb{R}^3)} + \|v\|_{L_t^4 L_x^{12}}
\lesssim_T \|g\|_{\dot{H}^1} + \|h\|_{L^2} + \|f\|_{L_t^1 L_x^2}.</span> <strong>证明见：</strong> Christopher D. Sogge, Hans Lindblad: <em>On Existence and Scattering with Minimal Regularity for Semilinear Wave Equations</em>, Journal of Functional Analysis, 1995.（定理 3.2） <span class="tex-math">\square</span></p>
<p>下面对非线性项 <span class="tex-math">u^6</span> 进行估计。</p>
<p>给定 <span class="tex-math">(x_0, T) \in \mathbb{R}^3 \times (0,\infty)</span>，<span class="tex-math">0 &lt; s &lt; T</span>，定义函数 <span class="tex-math tex-display">\phi(s) = \phi(s, x_0, T) := \frac{1}{\sqrt{2}} \int_{\Gamma(x_0, t_0) \cap \{s \le t &lt; T\}} \left( \frac{1}{2}|u_t \nu - \nabla u|^2 + \frac{u^6}{6} \right) \,\mathrm{d}S,</span> 为时间 <span class="tex-math">s \to T</span> 内，流过 <span class="tex-math">\Gamma(x_0, t_0)</span> 的能量。</p>
<p><strong>定理 12.4.2</strong>设 <span class="tex-math">u</span> 为 <span class="tex-math">\Box u + u^5 = 0</span> 在 <span class="tex-math">\mathbb{R}^3 \times [0, T)</span> 的光滑解，则 <span class="tex-math tex-display">\int_{B(x_0, T - s)} u^6 \,\mathrm{d}x \le C \phi(s)^{\frac{1}{3}}, \qquad \forall x_0 \in \mathbb{R}^3,\; \forall s \in [0, T).</span></p>
<p><strong>注（Rmk）：</strong> 这表明，能量密度 <span class="tex-math">\frac{1}{2}\bigl(u_t^2 + |\nabla u|^2\bigr) + \frac{u^6}{6}</span> 不可能在 <span class="tex-math">(x_0, T)</span> 附近凝聚。</p>
<p><strong>证明：</strong>不妨 <span class="tex-math">x_0 = 0</span>，<span class="tex-math">s = 0</span>。对 <span class="tex-math">\Box u + u^5 = 0</span>，由 Noether 定理结论知，方程两边乘以 <span class="tex-math tex-display">m := (t - T) u_t + (x \cdot \nabla u) + u,</span> 可得 <span class="tex-math tex-display">\begin{equation*}
\partial_t p - \operatorname{div} \vec{q} = -\frac{u^6}{3}, \tag*{\textcircled{1}}
\end{equation*}</span> 其中 <span class="tex-math tex-display">\begin{align*}
p &amp;:= (t - T)\left( \frac{u_t^2 + |\nabla u|^2}{2} + \frac{u^6}{6} \right) + (x \cdot \nabla u) u_t + u u_t, \\
\vec{q} &amp;:= \bigl((t - T) u_t + (x \cdot \nabla u) + u\bigr) \nabla u + \left( \frac{u_t^2 - |\nabla u|^2}{2} - \frac{u^6}{6} \right) x.
\end{align*}</span></p>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/evans-12-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
<p>这个圆台有 <span class="tex-math">3</span> 个部分边界：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">B(0, T - \tau)</span>（顶，原边注作 <span class="tex-math">B(0, \tau)</span>）</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">B(0, T)</span>（底）</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\Gamma(0, T) \cap \{0 \le t \le \tau\}</span>（边上一圈）</p>
</dd>
</dl>
</div>
<div class="minipage">
<p>① 两边在 <span class="tex-math">K(0, T) \cap \{0 \le t \le \tau\}</span> 积分： <span class="tex-math tex-display">\begin{align*}
&amp;\int_{K(0, T) \cap \{0 \le t \le \tau\}} \left( -\frac{u^6}{3} \right) \,\mathrm{d}x \,\mathrm{d}t \\
&amp;\qquad = \int_{K(0, T) \cap \{0 \le t \le \tau\}} \bigl(\partial_t p - \nabla_x \cdot \vec{q}\bigr) \underbrace{\,\mathrm{d}x \,\mathrm{d}t}_{\text{看成乘积测度}}. \tag*{\textcircled{2}}
\end{align*}</span> 由分部积分与 Gauss–Green 公式，上式等于 <span class="tex-math tex-display">\begin{align*}
&amp;\underbrace{\int_{B(0, T - \tau)} p(\tau, \cdot) \,\mathrm{d}x}_{\text{圆台的顶（时刻 }\tau\text{）}}
- \underbrace{\int_{B(0, T)} p(0, \cdot) \,\mathrm{d}x}_{\text{底（时刻 }0\text{）}} \\
&amp;\qquad + \underbrace{\frac{1}{\sqrt{2}}}_{\substack{\text{换元换出来的} \\ \text{（倾角是 }45^\circ\text{）}}}
\int_{\Gamma(0, T) \cap \{0 \le t \le \tau\}} (p - \vec{q} \cdot \vec{n}) \underbrace{\,\mathrm{d}S}_{\substack{\text{斜面的 }\,\mathrm{d}S\text{，} \\ \text{所以会多 }\sqrt{2}}},
\end{align*}</span> 其中 <span class="tex-math">\vec{n} = \dfrac{x}{|x|}</span>。</p>
</div>
<p>令 <span class="tex-math">\tau \to T</span>，圆台顶端那项 <span class="tex-math">\to 0</span>。从而 <span class="tex-math tex-display">\begin{equation*}
0 \ge -\int_{K(0, T)} \frac{u^6}{3} \,\mathrm{d}x \,\mathrm{d}t
= \underbrace{\frac{1}{\sqrt{2}} \int_{\Gamma(0, T)} (p - \vec{q} \cdot \vec{n}) \,\mathrm{d}S}_{=:\, I_1}
- \underbrace{\int_{B(0, T)} p(\cdot, 0) \,\mathrm{d}x}_{=:\, I_2}. \tag*{\textcircled{1}$'$}
\end{equation*}</span></p>
<p><strong>Claim：</strong> <span class="tex-math tex-display">I_1 = \frac{1}{\sqrt{2}} \int_{\Gamma(0, T)} (t - T) \left| u_r - u_t + \frac{u}{|x|} \right|^2 \,\mathrm{d}S
+ \frac{1}{2} \int_{\partial B(0, T)} u^2(\cdot, 0) \,\mathrm{d}S,</span> 其中 <span class="tex-math">u_r = \dfrac{\nabla u \cdot x}{|x|}</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/evans-12-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
<p>先算 <span class="tex-math">p - \vec{q} \cdot \vec{\nu}</span>： <span class="tex-math tex-display">\begin{align*}
p - \vec{q} \cdot \vec{\nu}
&amp;= (t - T)\left( \frac{u_t^2 + |\nabla u|^2}{2} + \frac{u^6}{6} \right) + (x \cdot \nabla u) u_t + u u_t \\
&amp;\quad - \bigl((t - T) u_t + (x \cdot \nabla u) + u\bigr) \frac{\nabla u \cdot x}{|x|}
- \left( \frac{u_t^2 - |\nabla u|^2}{2} - \frac{u^6}{6} \right) \frac{\vec{x} \cdot \vec{x}}{|x|} \\
&amp;= -\left( \frac{u_t^2 + \cancel{|\nabla u|^2}}{2} + \cancel{\frac{u^6}{6}} \right) |x| + (x \cdot \nabla u) u_t + u u_t \\
&amp;\quad + u_t (\nabla u \cdot x) - \frac{(\nabla u \cdot x)^2}{|x|} - \frac{u}{|x|}(\nabla u \cdot x)
- \frac{u_t^2 - \cancel{|\nabla u|^2}}{2} |x| + \cancel{\frac{u^6}{6}} |x|
\qquad \bigl(|x| = T - t\text{ on }\Gamma(0, T)\bigr) \\
&amp;= -|x| \left( u_t^2 - 2\frac{\nabla u \cdot x}{|x|} u_t + \left(\frac{\nabla u \cdot x}{|x|}\right)^2 \right) + u \left( u_t - \frac{\nabla u \cdot x}{|x|} \right) \\
&amp;= -|x|(u_t - u_r)^2 + u(u_t - u_r) \qquad \text{on } \Gamma(0, T).
\end{align*}</span> <span class="tex-math tex-display">\begin{equation*}
\implies I_1 = \frac{1}{\sqrt{2}} \int_{\Gamma(0, T)} \Bigl( -|x|(u_t - u_r)^2 + u(u_t - u_r) \Bigr) \,\mathrm{d}S. \tag*{\textcircled{3}}
\end{equation*}</span></p>
<p>令 <span class="tex-math">u^*(y) = u\bigl(y,\, T - |y|\bigr)</span>，则 <span class="tex-math tex-display">\begin{align*}
u_r^*(y) := \nabla u^* \cdot \frac{y}{|y|}
&amp;= \nabla u \cdot \frac{y}{|y|} - \partial_t u \cdot \Biggl( \underbrace{\frac{y}{|y|}}_{\text{从 }\partial_y |y|\text{ 而来}} \cdot \frac{y}{|y|} \Biggr) \\
&amp;= u_r - u_t.
\end{align*}</span> 所以 <span class="tex-math tex-display">\begin{align*}
\text{\textcircled{3}}
&amp;= -\int_{B(0, T)} \Bigl( |y| (u_r^*)^2 + u^* u_r^* \Bigr) \,\mathrm{d}y \\
&amp;= -\int_{B(0, T)} |y| \left( (u_r^*)^2 + 2\frac{u^* u_r^*}{|y|} + \frac{(u^*)^2}{|y|^2} \right) \,\mathrm{d}y
+ \int_{B(0, T)} \left( \frac{(u^*)^2}{|y|} + u^* u_r^* \right) \,\mathrm{d}y \\
&amp;= -\int_{B(0, T)} |y| \left( u_r^* + \frac{u^*}{|y|} \right)^2 \,\mathrm{d}y
+ \int_{B(0, T)} \left( \frac{(u^*)^2}{|y|} + u^* u_r^* \right) \,\mathrm{d}y \\
&amp;= -\int_{B(0, T)} |y| \left( u_r^* + \frac{u^*}{|y|} \right)^2 \,\mathrm{d}y
+ \frac{1}{2} \int_{\partial B(0, T)} (u^*)^2 \,\mathrm{d}S
- \int_{B(0, T)} u^* u_r^* \,\mathrm{d}y + \int_{B(0, T)} u^* u_r^* \,\mathrm{d}y,
\end{align*}</span> 其中最后一步对第 <span class="tex-math">2</span> 个积分中的第 <span class="tex-math">1</span> 项利用 <span class="tex-math">\operatorname{div}\!\left(\dfrac{y}{|y|}\right) = \dfrac{2}{|y|}</span>（in <span class="tex-math">\mathbb{R}^3</span>）进行了分部积分。</p>
<p><span class="tex-math tex-display">\begin{align*}
&amp;= -\int_{B(0,T)} |y| \left( u_r^* + \frac{u^*}{|y|} \right)^2 \,\mathrm{d}y + \frac{1}{2} \underbrace{\int_{\partial B(0,T)} (u^*)^2 \,\mathrm{d}S}_{\partial B(0,T)\text{ 为底面的边}} \\
&amp;\overset{\substack{\text{换回}\\[1.5pt] x\text{ 坐标}}}{=} \frac{1}{\sqrt{2}} \int_{\Gamma(0,T)} (t - T) \left| u_r - u_t + \frac{u}{|x|} \right|^2 \,\mathrm{d}S + \frac{1}{2} \int_{\partial B(0,T)} u^2(\cdot, 0) \,\mathrm{d}S.
\end{align*}</span> Claim 1 获证。 <span class="tex-math">\square</span></p>
<p><strong>Claim 2:</strong> <span class="tex-math tex-display">I_2 = \int_{B(0,T)} p(\cdot, 0) \,\mathrm{d}x \le -T \int_{B(0,T)} \frac{u^6}{6} \,\mathrm{d}x + \frac{1}{2} \int_{\partial B(0,T)} u^2(\cdot, 0) \,\mathrm{d}S.</span></p>
<p>直接计算： <span class="tex-math tex-display">I_2 = \int_{B(0,T)} p(\cdot, 0) \,\mathrm{d}x = \int_{B(0,T)} \left[ (-T) \left( \frac{u_t^2 + |\nabla u|^2}{2} + \frac{u^6}{6} \right) + (x \cdot \nabla u + u) u_t \right] \,\mathrm{d}x.</span></p>
<p>当 <span class="tex-math">|x| \le T</span>，有 <span class="tex-math tex-display">\begin{align*}
|(x \cdot \nabla u + u) u_t| &amp;\le \frac{T u_t^2}{2} + \frac{1}{2T} (\nabla u \cdot x + u)^2 \\
&amp;= \frac{T u_t^2}{2} + \frac{|x|^2}{2T} \left( \frac{\nabla u \cdot x}{|x|} + \frac{u}{|x|} \right)^2 \\
&amp;\overset{|x| \le T}{\le} \frac{T u_t^2}{2} + \frac{T}{2} \left( \frac{(\nabla u \cdot x)^2}{|x|^2} + \frac{u^2}{|x|^2} + \frac{2 (\nabla u \cdot x) u}{|x|^2} \right) \\
&amp;\overset{\text{只动第 1 项}}{\le} \frac{T u_t^2}{2} + \frac{T}{2} \left( \nabla u \cdot \nabla u + \left( \frac{x}{|x|^2} \cdot \frac{x}{|x|^2} \right) u^2 + 2 \left( \nabla u \cdot \frac{x}{|x|^2} \right) u \right) \\
&amp;\overset{\text{配方}}{=} \frac{T u_t^2}{2} + \frac{T}{2} \left| \nabla u + \frac{x}{|x|^2} u \right|^2.
\end{align*}</span></p>
<p>从而 <span class="tex-math tex-display">\begin{align*}
I_2 &amp;\le -T \int_{B(0,T)} \frac{u^6}{6} \,\mathrm{d}x + \frac{T}{2} \int_{B(0,T)} \left[ \left| \nabla u + \frac{x}{|x|^2} u \right|^2 + u_t^2 - (u_t^2 + |\nabla u|^2) \right] \,\mathrm{d}x \\
&amp;= -T \int_{B(0,T)} \frac{u^6}{6} \,\mathrm{d}x + \frac{T}{2} \int_{B(0,T)} \left( \left| \nabla u + \frac{x}{|x|^2} u \right|^2 - |\nabla u|^2 \right) \,\mathrm{d}x \\
&amp;\overset{\substack{\text{拆掉平方项，}\\[1.5pt] |\nabla u|^2\text{ 没了}}}{=} -T \int_{B(0,T)} \frac{u^6}{6} \,\mathrm{d}x + \frac{T}{2} \int_{B(0,T)} \left( \frac{u^2}{|x|^2} + \frac{2}{|x|} u u_r \right) \,\mathrm{d}x.
\end{align*}</span></p>
<p>这又变成了上面的计算：由于 <span class="tex-math">\operatorname{div}\!\left(\dfrac{x}{|x|^2}\right) = \dfrac{1}{|x|^2}</span> in <span class="tex-math">\mathbb{R}^3</span>，我们又可以化成上面的计算。</p>
<p>类似，可得 <span class="tex-math tex-display">I_2 \le -T \int_{B(0,T)} \frac{u^6}{6} \,\mathrm{d}x + \frac{1}{2} \int_{\partial B(0,T)} u^2(\cdot, 0) \,\mathrm{d}S. \qquad \text{Claim 2 获证。}</span></p>
<p>由这 2 个 Claim 知<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a>： <span class="tex-math tex-display">\begin{align*}
\frac{1}{\sqrt{2}} \int_{\Gamma(0,T)} (t - T) \left| u_r - u_t + \frac{u}{|x|} \right|^2 \,\mathrm{d}S + T \int_{B(0,T)} \frac{u^6}{6} \,\mathrm{d}x &amp;\le I_1 - I_2 \\*
&amp;\overset{\text{\textcircled{2} 式}}{=} -\int_{K(0,T)} \frac{u^6}{3} \,\mathrm{d}x \le 0
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
\implies T \int_{B(0,T)} \frac{u^6}{6} \,\mathrm{d}x &amp;\le \frac{1}{\sqrt{2}} \int_{\Gamma(0,T)} (T - t) \left| u_r - u_t + \frac{u}{|x|} \right|^2 \,\mathrm{d}S \\
&amp;\le \sqrt{2} \int_{\Gamma(0,T)} (T - t) \left( |u_r - u_t|^2 + \frac{u^2}{|x|^2} \right) \,\mathrm{d}S \\
&amp;\le C \underbrace{T}_{\substack{\text{由 } T-t \\[1.5pt] \text{放缩而来}}} \phi(0) + C \underbrace{\int_{\Gamma(0,T)} \frac{u^2}{|x|} \,\mathrm{d}S}_{\text{因 } T-t=|x|\text{，放掉一个 } x}
\text{其中 $\displaystyle \phi(0) = \frac{1}{\sqrt{2}} \int_{\Gamma(0,T)} \biggl( \frac{1}{2} |u_t \nu - \nabla u|^2 + \underbrace{\frac{u^6}{6}}_{\substack{\ge 0\text{，所以这项}\\[1.5pt]\text{是硬加上去的}}} \biggr) \,\mathrm{d}S$。再由 H\"older 不等式，上式}
&amp;\overset{\text{H\"older}}{\le} C T \phi(0) + C \Biggl( \underbrace{\int_{\Gamma(0,T)} u^6 \,\mathrm{d}S}_{\lesssim\, \phi(0)} \Biggr)^{\!\frac{1}{3}} \Biggl( \underbrace{\int_{\Gamma(0,T)} |x|^{-\frac{3}{2}} \,\mathrm{d}S}_{=\, C T^{3/2}} \Biggr)^{\!\frac{2}{3}} \\
\implies \int_{B(0,T)} u^6 \,\mathrm{d}x &amp;\lesssim C \phi(0)^{\frac{1}{3}}.
\end{align*}</span></p>
<p>从而 <span class="tex-math">s = 0</span> 得证，<span class="tex-math">s \ne 0</span> 类似，omit。 <span class="tex-math">\square</span></p>
<p>下面可以证明 3D 能量临界 NLW 的解的存在性。</p>
<p><strong>Thm 12.4.3</strong>考虑方程 <span class="tex-math">(*)</span>： <span class="tex-math tex-display">(*) \quad \begin{cases}
\Box u + u^5 = 0 &amp; \text{in } \mathbb{R}^3 \times (0, \infty), \\
u(0) = g, \quad \partial_t u(0) = h &amp; \text{on } \mathbb{R}^3 \times \{0\}.
\end{cases}</span> 设 <span class="tex-math">g, h \in C_c^\infty(\mathbb{R}^3)</span>，则 <span class="tex-math">(*)</span> 存在唯一整体光滑解。</p>
<p><strong>证明：</strong> 设 <span class="tex-math">0 &lt; T &lt; \infty</span>，则 <span class="tex-math">(*)</span> 在 <span class="tex-math">\mathbb{R}^3 \times [0, T)</span> 上存在紧支光滑解 <span class="tex-math">u</span>。我们若能证明 <span class="tex-math">u \in L^\infty(\mathbb{R}^3; [0, T))</span>，就可以由 Lem 12.3.2 得出 <span class="tex-math">u</span> 在时间 <span class="tex-math">T</span> 之后的光滑延拓。</p>
<p><strong>Claim:</strong> <span class="tex-math">u \in L^4(0, T; L^{12}(\mathbb{R}^3))</span>。</p>
<p>若 Claim 成立，我们证明 <span class="tex-math">u \in L^\infty_t L^\infty_x(\mathbb{R}^3 \times [0, T))</span>。由 <span class="tex-math">\Box u + u^5 = 0</span> 知，<span class="tex-math">\Box(\nabla u) + 5 u^4 (\nabla u) = 0</span>。从而由 Thm 12.4.1 知：<span class="tex-math">\forall \tau \in [0, T]</span>， <span class="tex-math tex-display">\begin{align*}
\|\nabla u\|_{L^\infty_t L^6_x([0, \tau] \times \mathbb{R}^3)} &amp;\le C + C \int_0^\tau \|u^4 \nabla u\|_{L^2} \,\mathrm{d}t \\
&amp;\overset{\text{H\"older}}{\le} C + C \int_0^\tau \|u\|_{L^{12}}^4 \|\nabla u\|_{L^6} \,\mathrm{d}t \qquad \left( \frac{1}{12} + \frac{1}{12} + \frac{1}{12} + \frac{1}{12} + \frac{1}{6} = \frac{1}{2} \right) \\
&amp;\le C + C \|\nabla u\|_{L^\infty_t L^6_x} \int_0^\tau \|u\|_{L^{12}}^4 \,\mathrm{d}t \\
&amp;\le C + \frac{1}{2} \sup_{0 \le t \le \tau} \|\nabla u\|_{L^6}.
\end{align*}</span> （最后一步是让 <span class="tex-math">\tau &gt; 0</span> 充分小，使 <span class="tex-math">\displaystyle \int_0^\tau \|u\|_{L^{12}}^4 \,\mathrm{d}t \le \delta := \frac{1}{2C}</span>，由积分绝对连续性。）</p>
<p>由 <span class="tex-math">u \in L^4_t L^{12}_x</span> 知，<span class="tex-math">\exists \tau = \dfrac{T}{m} &gt; 0</span>（for some <span class="tex-math">m \in \mathbb{Z}_+</span>）s.t. <span class="tex-math tex-display">\int_{k\tau}^{(k+1)\tau} \|u\|_{L^{12}}^4 \,\mathrm{d}t \le \delta, \qquad 1 \le k \le m - 1.</span> 从而在 <span class="tex-math">[0, \tau], [\tau, 2\tau], \dots, [(m-1)\tau, T]</span> 上不断重复，有 <span class="tex-math tex-display">\|\nabla u\|_{L^\infty_t L^6_x([0, T) \times \mathbb{R}^3)} \le C.</span> 由 <span class="tex-math">u</span> 紧支，知 <span class="tex-math">\|u\|_{L^\infty_t L^\infty_x([0, T) \times \mathbb{R}^3)} \le C</span>。</p>
<p>下面证明 <span class="tex-math">u \in L^4_t L^{12}_x([0, T] \times \mathbb{R}^3)</span>。证明的思路是：</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p><span class="tex-math">u \in L^4_t L^{12}_x\bigl([0, T), B(x_0, T - t)\bigr)</span>；</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p><span class="tex-math">u \in L^4_t L^{12}_x\bigl([0, T), B(x_0, T - t + \delta)\bigr)</span>，<span class="tex-math">\forall x_0 \in \mathbb{R}^3,\; \exists \delta_{x_0}</span>。</p>
</dd>
</dl>
<p>若 ① ② 成立，则说明：<span class="tex-math">\forall x_0</span>，<span class="tex-math">\exists \delta = \delta(x_0) &gt; 0</span> s.t. <span class="tex-math">u \in L^4_t L^{12}_x\bigl([0, T) \times B(x_0, T - t + \delta)\bigr)</span>。由于 <span class="tex-math">u</span> 紧支，故 <span class="tex-math">\exists</span> 有限个 <span class="tex-math">\{x_k\}_{k=1}^N</span> s.t. <span class="tex-math">\operatorname{spt} u(\cdot, T) \subset \bigcup_{k=1}^N B\bigl(x_k, \delta(x_k)\bigr)</span> <span class="tex-math tex-display">\implies u \in L^4_t L^{12}_x([0, T) \times \mathbb{R}^3) \implies \text{Claim 成立。}</span> 再由之前的论证即得结论。</p>
<p>下面证明 ①，②。</p>
<p>①：<strong>Claim 1:</strong> <span class="tex-math">\forall x_0 \in \mathbb{R}^3</span>，<span class="tex-math">\displaystyle \lim_{s \to T} \int_{B(x_0, T - s)} u^6 \,\mathrm{d}x = 0</span>。</p>
<p><strong>Pf:</strong> 由 Thm 12.4.2 知 <span class="tex-math tex-display">\int_{B(x_0, T - s)} u^6 \,\mathrm{d}x \le C \phi(s)^{\frac{1}{3}},</span> 其中 <span class="tex-math tex-display">\phi(s) = \frac{1}{\sqrt{2}} \int_{\Gamma(x_0, T) \cap \{s \le t &lt; T\}} \left( \frac{1}{2} |\partial_t u \cdot \vec{\nu} - \nabla u|^2 + \frac{u^6}{6} \right) \,\mathrm{d}S.</span> 令 <span class="tex-math tex-display">e(t) := \int_{B(x_0, T - t)} \left( \frac{1}{2} (u_t^2 + |\nabla u|^2) + \frac{u^6}{6} \right) \,\mathrm{d}x.</span> 由 Thm 12.1.2 知，<span class="tex-math">\phi(s) = e(s) - \displaystyle \lim_{r \to T^-} e(r)</span><a href="#fn2" class="footnote-ref" id="fnref2" role="doc-noteref"><sup>2</sup></a>。由于 <span class="tex-math">t \mapsto e(t)</span> 不增，知 <span class="tex-math tex-display">\lim_{s \to T} \phi(s) = 0 \implies \lim_{s \to T} \int_{B(x_0, T - s)} u^6 \,\mathrm{d}x = 0.</span> Claim 1 证毕。</p>
<p>① 要计算的是 <span class="tex-math">\|u\|_{L^4(s, \tau; L^{12}(B(x_0, T - t)))}</span>。由 Thm 12.4.1 知 <span class="tex-math tex-display">\|u\|_{L^4(s, \tau; L^{12}(B(x_0, T - t)))} \le C + C \int_s^\tau \|u^5\|_{L^2(B(x_0, T - t))} \,\mathrm{d}t, \qquad \forall s \le \tau &lt; T.</span> 又：<span class="tex-math">\|u^5\|_{L^2} = \|u\|_{L^{10}}^5 \le \|u\|_{L^6} \|u\|_{L^{12}}^4</span>。从而：上式 <span class="tex-math tex-display">\begin{align*}
&amp;\le C + C \int_s^\tau \|u\|_{L^6(B(x_0, T - t))} \|u\|_{L^{12}(B(x_0, T - t))}^4 \,\mathrm{d}t \\
&amp;\le C + C \sup_{s \le t \le T} \|u\|_{L^6(B(x_0, T - t))} \int_s^\tau \|u\|_{L^{12}(B(x_0, T - t))}^4 \,\mathrm{d}t.
\end{align*}</span></p>
<p><span class="tex-math">\therefore\; \forall \varepsilon&gt; 0</span>，<span class="tex-math">\exists s \in (0, T)</span> s.t. <span class="tex-math tex-display">\|u\|_{L^4(s, \tau; L^{12}(B(x_0, T - t)))} \le C + \varepsilon\|u\|_{L^4(s, \tau; L^{12}(B(x_0, T - t)))}^4.</span> <span class="tex-math tex-display">\begin{cases}
\tilde{\phi}(\tau) \le C_1 + \varepsilon\tilde{\phi}(\tau)^4, \\
\tilde{\phi}(s) = 0,
\end{cases}
\qquad s \le \tau &lt; T \qquad \Bigl( \tilde{\phi}(\tau) = \|u\|_{L^4(s, \tau; L^{12}(B(x_0, T - t)))} \Bigr).</span> <span class="tex-math">\varepsilon</span> 充分小，有 <span class="tex-math">\tilde{\phi}(\tau) \le 2 C_1</span>，<span class="tex-math">s \le \tau &lt; T</span>。从而 <span class="tex-math">u \in L^4_t L^{12}_x\bigl([0, T) \times B(x_0, T - t)\bigr)</span>，① 成立。</p>
<p>① 成立了之后，同之前一样，我们可以证明： <span class="tex-math tex-display">\sup_{0 &lt; t &lt; T} \|\nabla u\|_{L^6(B(x_0, T - t))} \le C \quad \text{（或 } \|\partial_t u\| \text{）}</span> <span class="tex-math tex-display">\xRightarrow{\text{类似 Claim 1}} \lim_{s \to T} \int_{B(x_0, T - s)} \left( |\nabla u|^2 + |u_t|^2 \right) \,\mathrm{d}x = 0.</span></p>
<p>下面再证 ② 即可结束证明：</p>
<p>由上面证明知 <span class="tex-math">\displaystyle \lim_{s \to T} \int_{B(x_0, T - s)} \left( u_t^2 + |\nabla u|^2 + u^6 \right) \,\mathrm{d}x = 0</span>。<span class="tex-math">\forall \varepsilon&gt; 0</span>，<span class="tex-math">\exists s \in (0, T)</span>， <span class="tex-math tex-display">\begin{align*}
&amp;\implies \int_{B(x_0, T - s)} \left( u_t^2 + |\nabla u|^2 + u^6 \right) \,\mathrm{d}x \le \varepsilon\\
&amp;\implies \exists \delta &gt; 0 \text{（由积分绝对连续性），} \int_{B(x_0, T - s + \delta)} \left( u_t^2 + |\nabla u|^2 + u^6 \right) \,\mathrm{d}x \le 2\varepsilon{}^{\ast} \\
&amp;\implies \sup_{s \le t &lt; T} \int_{B(x_0, T - t + \delta)} u^6 \,\mathrm{d}x \le C \varepsilon.
\end{align*}</span> <a href="#fn3" class="footnote-ref" id="fnref3" role="doc-noteref"><sup>3</sup></a> 再同 ① 的方法可得 <span class="tex-math">u \in L^4_t L^{12}_x\bigl([0, T) \times B(x_0, T - t + \delta)\bigr)</span>。定理证毕。 <span class="tex-math">\square</span></p>
<p>从而我们证明了，<span class="tex-math">\mathbb{R}^3</span> 中初值紧支光滑的能量临界波方程，存在光滑的整体解。下面我们将证明一些解不存在的情况。</p>
</div>

## §12.5　解的不存在性

### 1. 初值能量为负

<div class="exam-body" v-pre>
<p>考虑 <span class="tex-math tex-display">(*) \quad \begin{cases}
\Box u + f(u) = 0 &amp; \text{in } \mathbb{R}^d \times (0, \infty), \\
u(0) = g, \quad \partial_t u(0) = h &amp; \text{on } \mathbb{R}^d \times \{0\}, \quad g, h \in C_c^\infty(\mathbb{R}^d).
\end{cases}</span></p>
<p><strong>Thm 12.5.1（初值负能量时，解不存在）。</strong>设 <span class="tex-math">\lambda &gt; 2</span> 是常数，且有 <span class="tex-math">z f(z) \le \lambda F(z)</span>，<span class="tex-math">z \in \mathbb{R}</span>。再设 <span class="tex-math tex-display">E(0) = \int_{\mathbb{R}^d} \left( \frac{1}{2} (|\nabla g|^2 + h^2) + F(g) \right) \,\mathrm{d}x &lt; 0,</span> 则 <span class="tex-math">(*)</span> 不可能存在整体光滑解。</p>
<p><strong>证明：</strong> 假设整体光滑解存在，令 <span class="tex-math">I(t) = \dfrac{1}{2} \displaystyle \int_{\mathbb{R}^d} u^2 \,\mathrm{d}x</span>， <span class="tex-math tex-display">\begin{align*}
\implies I''(t) &amp;= \int_{\mathbb{R}^d} \bigl( u_t^2 + u u_{tt} \bigr) \,\mathrm{d}x \\
&amp;= \int_{\mathbb{R}^d} \bigl( u_t^2 + u (\Delta u - f(u)) \bigr) \,\mathrm{d}x \\
&amp;\overset{\substack{\text{分部积分，}\\[1.5pt] u\text{ 紧支}}}{=} \int_{\mathbb{R}^d} \bigl( u_t^2 - |\nabla u|^2 - u f(u) \bigr) \,\mathrm{d}x.
\end{align*}</span></p>
<p>注意到，能量守恒表明： <span class="tex-math tex-display">E(t) = \int_{\mathbb{R}^d} \left( \frac{1}{2} (u_t^2 + |\nabla u|^2) + F(u) \right) \,\mathrm{d}x \overset{\forall t &gt; 0}{=} E(0).</span></p>
<p>从而： <span class="tex-math tex-display">\begin{align*}
I''(t) &amp;= \int_{\mathbb{R}^d} \left[ u_t^2 - |\nabla u|^2 - u f(u) + (2 + 4\alpha) \left( \frac{1}{2} (u_t^2 + |\nabla u|^2) + F(u) \right) \right] \,\mathrm{d}x \\
&amp;\quad - (2 + 4\alpha) E(0) \\
&amp;= (2 + 2\alpha) \int_{\mathbb{R}^d} u_t^2 \,\mathrm{d}x + 2\alpha \int_{\mathbb{R}^d} |\nabla u|^2 \,\mathrm{d}x + \int_{\mathbb{R}^d} \bigl( (2 + 4\alpha) F(u) - u f(u) \bigr) \,\mathrm{d}x \\
&amp;\quad - (2 + 4\alpha) E(0).
\end{align*}</span></p>
<p>选取 <span class="tex-math">\alpha &gt; 0</span> s.t. <span class="tex-math">2 + 4\alpha = \lambda &gt; 2</span>，从而第 3 个积分 <span class="tex-math">\ge 0</span>。 <span class="tex-math tex-display">\begin{align*}
\implies I''(t) &amp;\ge (2 + 2\alpha) \int_{\mathbb{R}^d} u_t^2 \,\mathrm{d}x + 2\alpha \int_{\mathbb{R}^d} |\nabla u|^2 \,\mathrm{d}x - \lambda E(0) \\
&amp;\ge (2 + 2\alpha) \int_{\mathbb{R}^d} u_t^2 \,\mathrm{d}x - \lambda E(0).
\end{align*}</span></p>
<p>又注意到：<span class="tex-math">I'(t) = \displaystyle \int_{\mathbb{R}^d} u \cdot u_t \,\mathrm{d}x</span>， <span class="tex-math tex-display">\begin{align*}
\implies (1 + \alpha) (I'(t))^2 &amp;\overset{\text{H\"older}}{\le} (1 + \alpha) \left( \int_{\mathbb{R}^d} u^2 \,\mathrm{d}x \right) \left( \int_{\mathbb{R}^d} u_t^2 \,\mathrm{d}x \right) \\
&amp;\le I(t) \cdot \bigl( I''(t) + \lambda E(0) \bigr) \\
&amp;\overset{\beta = -\lambda E(0) &gt; 0}{=} I(t) \bigl( I''(t) - \beta \bigr).
\end{align*}</span></p>
<p>令 <span class="tex-math">J = I^{-\alpha}</span>。 <span class="tex-math tex-display">\begin{align*}
\implies J'' &amp;= \alpha(\alpha + 1) I^{-(\alpha + 2)} (I')^2 - \alpha I^{-(\alpha + 1)} I'' \\
&amp;\le \alpha I^{-(\alpha + 2)} I (I'' - \beta) - \alpha I^{-(\alpha + 1)} I'' \\
&amp;= \alpha I^{-(\alpha + 2)} (I I'' - \beta I - I I'') \\
&amp;= -\alpha \beta I^{-(\alpha + 1)} \\
&amp;= -\alpha \beta J^{1 + \frac{1}{\alpha}} \le 0 \implies J \text{ 关于 } t \text{ 是凹函数。}
\end{align*}</span></p>
<p>设 <span class="tex-math">J'(t_0) &lt; 0</span>，则 <span class="tex-math">J(t) \le J(t_0) + (t - t_0) J'(t_0)</span>，<span class="tex-math">t \ge 0</span>， <span class="tex-math tex-display">\implies J(t) \le 0 \quad \text{as } t \to \infty, \quad \text{矛盾！}</span> <span class="tex-math">\therefore\; J' \ge 0\;\; \forall t</span>。但 <span class="tex-math">J'' \le -\alpha \beta J^{1 + \frac{1}{\alpha}}(0) =: -\gamma &lt; 0</span>， <span class="tex-math tex-display">\implies J'(t) \le J'(0) - \gamma t &lt; 0 \quad \text{as } t \to \infty, \quad \text{又矛盾。}</span> 所以 <span class="tex-math">(*)</span> 没有整体光滑解。 <span class="tex-math">\square</span></p>
</div>

### 2. 小初值光滑整体解的不存在性

<div class="exam-body" v-pre>
<p>考虑 <span class="tex-math tex-display">(*) \quad \begin{cases}
\Box u - |u|^p = 0 &amp; \text{in } \mathbb{R}^3 \times (0, \infty), \\
u(0) = g, \quad u_t(0) = h &amp; \text{on } \mathbb{R}^3 \times \{t = 0\},
\end{cases}</span> <span class="tex-math tex-display">g, h \in C_c^\infty(\mathbb{R}^3), \qquad \int_{\mathbb{R}^3} g \,\mathrm{d}x &gt; 0, \qquad \int_{\mathbb{R}^3} h \,\mathrm{d}x &gt; 0,</span> <span class="tex-math tex-display">\operatorname{spt} g \subset B(0, R), \qquad \operatorname{spt} h \subset B(0, R).</span></p>
<p><strong>定理（Thm 12.5.2）</strong> <span class="tex-math">1 &lt; p &lt; 1 + \sqrt{2}</span>，<span class="tex-math">g, h</span> 如上，则 <span class="tex-math">(*)</span> 没有光滑整体解。</p>
<p><strong>证明：</strong> 假设光滑整体解存在。由有限传播速度的结论，<span class="tex-math">\operatorname{Spt}\bigl(u(\cdot, t)\bigr) \subseteq B(0, R+t)</span>。令 <span class="tex-math tex-display">I(t) = \int_{\mathbb{R}^3} u \,\mathrm{d}x
  \implies I'' = \int_{\mathbb{R}^3} u_{tt} \,\mathrm{d}x = \int_{\mathbb{R}^3} |u|^p \,\mathrm{d}x.</span> 又 <span class="tex-math tex-display">\begin{align*}
  I(t)
  &amp;= \int_{B(0,\,R+t)} u \,\mathrm{d}x
   \le \left(\int_{\mathbb{R}^3} |u|^p \,\mathrm{d}x\right)^{\frac{1}{p}}
       \left(\int_{B(0,\,R+t)} 1 \,\mathrm{d}x\right)^{1-\frac{1}{p}} \\
  &amp;= \left(\int_{\mathbb{R}^3} |u|^p \,\mathrm{d}x\right)^{\frac{1}{p}} \cdot
     \underbrace{|B(0,\,R+t)|^{1-\frac{1}{p}}}_{\sim\,(R+t)^{3\left(1-\frac{1}{p}\right)}},
\end{align*}</span> 从而 <span class="tex-math tex-display">\begin{equation*}
  I'' \ge c\, I^p (1+t)^{-3(p-1)}. \tag*{\textcircled{1}}
\end{equation*}</span></p>
<p>设 <span class="tex-math tex-display">v = S(t)(g, h)
    = \cos\bigl(t\sqrt{-\Delta}\bigr) g
      + \frac{\sin\bigl(t\sqrt{-\Delta}\bigr)}{\sqrt{-\Delta}} h.</span> 从而 <span class="tex-math tex-display">\begin{align*}
  u(x, t)
  &amp;= v(x, t) + \int_0^t S(t-\tau) |u(\tau)|^p \,\mathrm{d}\tau \\
  &amp;\xlongequal{\text{Kirchhoff 公式}}
     v(x, t) + \frac{1}{4\pi} \int_{B(x,\,t)} \frac{|u|^p\bigl(y,\, t - |y-x|\bigr)}{|y-x|} \,\mathrm{d}y \\
  &amp;\ge v(x, t).
\end{align*}</span></p>
<p>又： <span class="tex-math tex-display">\partial_t^2 \int_{\mathbb{R}^3} v \,\mathrm{d}x
  = \int_{\mathbb{R}^3} \partial_t^2 v \,\mathrm{d}x
  = \int_{\mathbb{R}^3} \Delta v \,\mathrm{d}x = 0
  \implies \int_{\mathbb{R}^3} v \,\mathrm{d}x = C_1 + C_2 t.</span> 由于 <span class="tex-math">d = 3</span>，所以由 Huygens 原理， <span class="tex-math tex-display">\operatorname{Spt} v \subseteq \underbrace{B(0,\, t+R) \setminus \mathring{B}(0,\, t-R)}_{=\,A},
  \qquad \mathcal{L}^3(A) \le C(1+t)^2.</span> 因此 <span class="tex-math tex-display">C_1 + C_2 t
  = \int_A v \,\mathrm{d}x
  \le \int_A u \,\mathrm{d}x
  \overset{\text{H\"older}}{\le}
    C \left(\int_{\mathbb{R}^3} |u|^p \,\mathrm{d}x\right)^{\frac{1}{p}} \cdot (1+t)^{2 \cdot \frac{1}{p'}}.</span> 从而<a href="#fn4" class="footnote-ref" id="fnref4" role="doc-noteref"><sup>4</sup></a> <span class="tex-math tex-display">I'' = \int_{\mathbb{R}^3} |u|^p \,\mathrm{d}x \ge c(1+t)^{2-p}, \qquad \text{for some } c &gt; 0.</span> 又 <span class="tex-math">I(0),\, I'(0) &gt; 0</span>，故连续积分 <span class="tex-math">2</span> 次有 <span class="tex-math tex-display">\begin{equation*}
  I \gtrsim (1+t)^{4-p}. \tag*{\textcircled{2}}
\end{equation*}</span></p>
<p>但又由 ①： <span class="tex-math tex-display">\begin{align*}
  I''
  &amp;\ge c\, I^p (1+t)^{-3(p-1)} \\
  &amp;\ge C\, I^{1+\varepsilon} (1+t)^{(4-p)(p-1-\varepsilon)} (1+t)^{-3(p-1)} \\
  &amp;= C\, I^{1+\varepsilon} (1+t)^{-\mu}, \qquad \mu = (p-1)^2 + \varepsilon(4-p).
\end{align*}</span> 由 <span class="tex-math">1 &lt; p &lt; 1+\sqrt{2}</span> 知，我们让 <span class="tex-math">\varepsilon</span> 充分小，满足 <span class="tex-math">0 &lt; \mu &lt; 2</span> 即可。这么做是因为 <span class="tex-math">\mu = 2</span> 恰是一个导出矛盾的“临界值”。</p>
<p><span class="tex-math">I' &gt; 0</span>，故 <span class="tex-math tex-display">\underbrace{I'' I'}_{=\,\frac{1}{2}\bigl((I')^2\bigr)'}
  \ge C\, I' I^{1+\varepsilon} (1+t)^{-\mu}.</span> 其中 <span class="tex-math tex-display">\begin{align*}
  I' I^{1+\varepsilon} (1+t)^{-\mu}
  &amp;= \bigl(I \cdot I^{1+\varepsilon} (1+t)^{-\mu}\bigr)'
     - (1+\varepsilon) I^{1+\varepsilon} I' (1+t)^{-\mu}
     - I^{2+\varepsilon}(-\mu)(1+t)^{-\mu-1} \\
  \implies I' I^{1+\varepsilon} (1+t)^{-\mu}
  &amp;\gtrsim \bigl(I^{2+\varepsilon}(1+t)^{-\mu}\bigr)'
     + \underbrace{I^{2+\varepsilon}(1+t)^{-\mu-1}\cdot \mu}_{\text{这项又}\,\ge\, 0}.
\end{align*}</span> 从而 <span class="tex-math tex-display">\begin{align*}
  \bigl((I')^2\bigr)' &amp;\gtrsim \bigl(I^{2+\varepsilon}(1+t)^{-\mu}\bigr)' \\
  \implies (I')^2(t) &amp;\ge (I')^2(0) + c\bigl(I^{2+\varepsilon}(1+t)^{-\mu} - I^{2+\varepsilon}(0)\bigr).
\end{align*}</span> 但 ② 表明，当 <span class="tex-math">t</span> 充分大时（由 <span class="tex-math">I \gtrsim (1+t)^{4-p}</span>），上式又满足<a href="#fn5" class="footnote-ref" id="fnref5" role="doc-noteref"><sup>5</sup></a> <span class="tex-math tex-display">(I')^2(t) \ge \bigl(I'(0)\bigr)^2 + c\bigl(2 I^{2+\varepsilon}(0) - I^{2+\varepsilon}(0)\bigr),</span> 进而有 <span class="tex-math tex-display">(I')^2(t) \ge c\, I^{2+\varepsilon}(1+t)^{-\mu}, \qquad \forall\, t \ge t_0,\ \text{for some } t_0.</span> 于是 <span class="tex-math tex-display">\begin{align*}
  \bigl(I^{-\frac{\varepsilon}{2}}\bigr)'
  &amp;= -\frac{\varepsilon}{2} I^{-\frac{\varepsilon}{2}-1} I' \\
  &amp;\le -\frac{\varepsilon c}{2} (1+t)^{-\frac{\mu}{2}},
\end{align*}</span> 从而 <span class="tex-math tex-display">0 \le I^{-\frac{\varepsilon}{2}}(t)
  \le I^{-\frac{\varepsilon}{2}}(t_0)
      - \frac{c\varepsilon}{2} \int_{t_0}^{t} \frac{\,\mathrm{d}s}{(1+s)^{\mu/2}}
  \xrightarrow[\text{（因}\,\mu &lt; 2\text{）}]{} -\infty, \qquad \text{as } t \to \infty.</span> 这不可能，于是方程解不存在。</p>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原文此处写作 <span class="tex-math">I_1 - I_2 = \cdots</span>，由 Claim 2 的不等号方向应为左端 <span class="tex-math">\le I_1 - I_2</span>。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn2"><p>原文此处笔误写作 <span class="tex-math">\lim_{r \to 0} e(r)</span>，由能量通量恒等式应为 <span class="tex-math">\lim_{r \to T^-} e(r)</span>。<a href="#fnref2" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn3"><p>原文此行积分区域漏写 <span class="tex-math">+\delta</span>，结合积分绝对连续性及下一行应为 <span class="tex-math">B(x_0, T - s + \delta)</span>。<a href="#fnref3" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn4"><p>原笔记此处误将 <span class="tex-math">I''</span> 写为 <span class="tex-math">\bigl(\int_{\mathbb{R}^3} |u|^p \,\mathrm{d}x\bigr)^{\frac{1}{p}}</span>；实际系由上式结合 <span class="tex-math">C_1 + C_2 t \gtrsim 1+t</span> 得 <span class="tex-math">\bigl(\int_{\mathbb{R}^3} |u|^p \,\mathrm{d}x\bigr)^{\frac{1}{p}} \gtrsim (1+t)^{\frac{2}{p}-1}</span>，两端取 <span class="tex-math">p</span> 次幂即得 <span class="tex-math">I'' = \int_{\mathbb{R}^3} |u|^p \,\mathrm{d}x \ge c(1+t)^{2-p}</span>。<a href="#fnref4" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn5"><p>由 <span class="tex-math">I(t) \gtrsim (1+t)^{4-p}</span> 及 <span class="tex-math">(2+\varepsilon)(4-p)-\mu = 2(4-p)-(p-1)^2 &gt; 0</span> 知，存在 <span class="tex-math">t_0</span> 使 <span class="tex-math">\forall\, t \ge t_0</span> 有 <span class="tex-math">I^{2+\varepsilon}(t)(1+t)^{-\mu} \ge 2 I^{2+\varepsilon}(0)</span>，故一方面有 <span class="tex-math">(I')^2(t) \ge \bigl(I'(0)\bigr)^2 + c\bigl(2 I^{2+\varepsilon}(0) - I^{2+\varepsilon}(0)\bigr)</span>，另一方面由 <span class="tex-math">I^{2+\varepsilon}(t)(1+t)^{-\mu} - I^{2+\varepsilon}(0) \ge \frac{1}{2} I^{2+\varepsilon}(t)(1+t)^{-\mu}</span> 适当缩小常数 <span class="tex-math">c &gt; 0</span> 即得下式。<a href="#fnref5" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
