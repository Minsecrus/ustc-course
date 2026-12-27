---
pageClass: material-page
title: "调和分析第 2 讲　Fourier 变换与振荡积分"
---

# 调和分析第 2 讲　Fourier 变换与振荡积分

<div class="exam-links">

[全部资料](/materials/) · [调和分析](/math/harmonic-analysis/) · [下载 PDF（405 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/notes/pdf/ha-2.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/notes/ha-2.tex)

</div>

> **课程笔记**　从 Schwartz 空间和插值定理到振荡积分与驻相法。 据 zhangjy9610.me 收录的 USTC 学习资料排印。

<div class="exam-body" v-pre>
<h2 id="mathbbrd-中的-fourier-变换"><span class="tex-math">\mathbb{R}^d</span> 中的 Fourier 变换</h2>
</div>

### Schwartz 空间

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\mu</span> 是 <span class="tex-math">\mathbb{R}^d</span> 上的复 Borel 测度，则我们定义 <span class="tex-math tex-display">\hat{\mu}(\xi) = \int_{\mathbb{R}^d} \mathrm{e}^{-2\pi\mathrm{i}x\cdot\xi}\,\mu(\,\mathrm{d}x), \qquad \forall \xi \in \mathbb{R}^d</span> 为测度 <span class="tex-math">\mu</span> 的 Fourier 变换。显见 <span class="tex-math">\|\hat{\mu}\|_\infty \le \|\mu\|</span>（全变差）。</p>
<p>若 <span class="tex-math">\mu(\,\mathrm{d}x) = f(x)\,\mathrm{d}x</span>（<span class="tex-math">f \in L^1(\mathbb{R}^d)</span>），则上式变为 <span class="tex-math tex-display">\hat{f}(\xi) = \int_{\mathbb{R}^d} \mathrm{e}^{-2\pi\mathrm{i}x\cdot\xi} f(x)\,\mathrm{d}x,</span> 这就给出了 <span class="tex-math">L^1</span> 函数的 Fourier 变换。易见 <span class="tex-math">\mathcal{F} : L^1(\mathbb{R}^d) \to C(\mathbb{R}^d)</span>。实际上，我们将会证明 Riemann–Lebesgue 引理，得到 <span class="tex-math">\mathcal{F} : L^1(\mathbb{R}^d) \to C_0(\mathbb{R}^d)</span>。</p>
<p><strong>引理 2.1</strong> 设 <span class="tex-math">\mu</span> 如上，定义 <span class="tex-math">\tau_y \mu(E) := \mu(E - y)</span>。则：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\widehat{\tau_y \mu}(\xi) = \mathrm{e}^{-2\pi\mathrm{i}\xi\cdot y} \hat{\mu}(\xi)</span>，<span class="tex-math">\forall \xi \in \mathbb{R}^d</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>令 <span class="tex-math">e_\eta(x) = \mathrm{e}^{2\pi\mathrm{i}x\cdot\eta}</span>，则 <span class="tex-math">\widehat{e_\eta \mu}(\xi) = \hat{\mu}(\xi - \eta)</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若 <span class="tex-math">f, g \in L^1(\mathbb{R}^d)</span>，则 <span class="tex-math">f * g</span> 对 <span class="tex-math">\mathrm{a.e.}\, x</span> 绝对收敛，<span class="tex-math">f * g \in L^1(\mathbb{R}^d)</span>，且 <span class="tex-math">\widehat{f * g} = \hat{f} \cdot \hat{g}</span>。<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>若 <span class="tex-math">f \in L^p</span>（<span class="tex-math">1 \le p \le \infty</span>），<span class="tex-math">g \in L^1</span>，则 <span class="tex-math">f * g \in L^p</span>，且 <span class="tex-math">\|f * g\|_p \le \|f\|_p \|g\|_1</span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">d \times d</span> 实方阵，<span class="tex-math">\det A \neq 0</span>，则 <span class="tex-math">\widehat{f \circ A} = \dfrac{1}{|\det A|} \hat{f} \circ (A^{-1})^{\mathsf{T}}</span>。特别地，令 <span class="tex-math">f_\lambda(x) = f(\lambda x)</span>（<span class="tex-math">\lambda &gt; 0</span>），则 <span class="tex-math">\widehat{f_\lambda}(\xi) = \lambda^{-d} \hat{f}(\xi / \lambda)</span>。</p>
</dd>
</dl>
<p><strong>证明：</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>直接换元得 <span class="tex-math tex-display">\begin{align*}
    \widehat{\tau_y \mu}(\xi)
    &amp;= \int_{\mathbb{R}^d} \mathrm{e}^{-2\pi\mathrm{i}x\cdot\xi} \,\mathrm{d}\mu(x - y)
     = \int_{\mathbb{R}^d} \mathrm{e}^{-2\pi\mathrm{i}(x + y)\cdot\xi} \,\mathrm{d}\mu(x) \\
    &amp;= \mathrm{e}^{-2\pi\mathrm{i}y\cdot\xi} \hat{\mu}(\xi).
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>直接计算得 <span class="tex-math tex-display">\widehat{e_\eta \mu}(\xi)
    = \int_{\mathbb{R}^d} \mathrm{e}^{-2\pi\mathrm{i}x\cdot\xi} \mathrm{e}^{2\pi\mathrm{i}x\cdot\eta} \,\mathrm{d}\mu(x)
    = \int_{\mathbb{R}^d} \mathrm{e}^{-2\pi\mathrm{i}x\cdot(\xi - \eta)} \,\mathrm{d}\mu(x)
    = \hat{\mu}(\xi - \eta).</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>只需证 <span class="tex-math">f * g \in L^1</span>（由此即得 <span class="tex-math">|(f * g)(x)| &lt; \infty\;\mathrm{a.e.}</span>）且 <span class="tex-math">\widehat{f * g} = \hat{f} \cdot \hat{g}</span>。首先， <span class="tex-math tex-display">\begin{align*}
    \int_{\mathbb{R}^d} |f * g(x)| \,\mathrm{d}x
    &amp;= \int_{\mathbb{R}^d} \left| \int_{\mathbb{R}^d} f(x - y) g(y) \,\mathrm{d}y \right| \,\mathrm{d}x
     \le \int_{\mathbb{R}^d} \int_{\mathbb{R}^d} |f(x - y)| \, |g(y)| \,\mathrm{d}y \,\mathrm{d}x \\
    &amp;\xlongequal{\text{Tonelli}} \int_{\mathbb{R}^d} |g(y)| \,\mathrm{d}y \left( \int_{\mathbb{R}^d} |f(x - y)| \,\mathrm{d}x \right)
     = \|g\|_1 \|f\|_1 &lt; \infty,
\end{align*}</span> 从而 <span class="tex-math">|f * g(x)| &lt; \infty\;\mathrm{a.e.}</span>。进一步，由 Fubini 定理得 <span class="tex-math tex-display">\begin{align*}
    \widehat{f * g}(\xi)
    &amp;= \int_{\mathbb{R}^d} \mathrm{e}^{-2\pi\mathrm{i}x\cdot\xi} \int_{\mathbb{R}^d} f(x - y) g(y) \,\mathrm{d}y \,\mathrm{d}x \\
    &amp;= \int_{\mathbb{R}^d} \int_{\mathbb{R}^d} \mathrm{e}^{-2\pi\mathrm{i}(x - y)\cdot\xi} f(x - y) \cdot \mathrm{e}^{-2\pi\mathrm{i}y\cdot\xi} g(y) \,\mathrm{d}y \,\mathrm{d}x \\
    &amp;= \int_{\mathbb{R}^d} g(y) \mathrm{e}^{-2\pi\mathrm{i}y\cdot\xi} \,\mathrm{d}y \int_{\mathbb{R}^d} f(x - y) \mathrm{e}^{-2\pi\mathrm{i}(x - y)\cdot\xi} \,\mathrm{d}x \\
    &amp;= \hat{g}(\xi) \hat{f}(\xi).
\end{align*}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>由广义 Minkowski 不等式， <span class="tex-math tex-display">\begin{align*}
    \|f * g\|_p
    &amp;\le \left\| \int_{\mathbb{R}^d} |f(x - y)| \, |g(y)| \,\mathrm{d}y \right\|_{L^p_x} \\
    &amp;= \left\| \, \|f(x - y) g(y)\|_{L^1_y} \, \right\|_{L^p_x} \\
    &amp;\overset{\text{广义 Minkowski}}{\le} \left\| \, \|f(x - y) g(y)\|_{L^p_x} \, \right\|_{L^1_y}
     = \|f\|_p \|g\|_1.
\end{align*}</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>作变量替换 <span class="tex-math">y = Ax</span>（即 <span class="tex-math">x = A^{-1} y</span>，<span class="tex-math">\,\mathrm{d}x = \dfrac{\,\mathrm{d}y}{|A|}</span>，其中 <span class="tex-math">|A| := |\det A|</span>），得 <span class="tex-math tex-display">\begin{align*}
    \widehat{f \circ A}(\xi)
    &amp;= \int_{\mathbb{R}^d} \mathrm{e}^{-2\pi\mathrm{i}x\cdot\xi} f(Ax) \,\mathrm{d}x
     \xlongequal{\substack{y = Ax,\; x = A^{-1}y \\ \,\mathrm{d}x = \,\mathrm{d}y / |A|}}
     \int_{\mathbb{R}^d} \mathrm{e}^{-2\pi\mathrm{i}(A^{-1}y)\cdot\xi} f(y) \frac{\,\mathrm{d}y}{|A|} \\
    &amp;= \int_{\mathbb{R}^d} \mathrm{e}^{-2\pi\mathrm{i}y\cdot (A^{-1})^{\mathsf{T}}\xi} f(y) \frac{\,\mathrm{d}y}{|A|}
     = \frac{1}{|A|} \hat{f}\bigl((A^{-1})^{\mathsf{T}} \xi\bigr).
\end{align*}</span></p>
</dd>
</dl>
<p>下面我们希望证明 <span class="tex-math">\|\hat{f}\|_{L^2(\mathbb{R}^d)} = \|f\|_{L^2(\mathbb{R}^d)}</span>，这与 Parseval 等式的本质是一样的。但上式只对 <span class="tex-math">f \in L^1 \cap L^2</span> 有定义，否则积分会不收敛。为了证明此，我们引入一个“好的”函数空间，让 Fourier 变换在此空间上可以无障碍进行，这就是 Schwartz 空间。</p>
<p><strong>记号：</strong>对任意多重指标 <span class="tex-math">\alpha = (\alpha_1, \dots, \alpha_d)</span>，记 <span class="tex-math">|\alpha| := \alpha_1 + \dots + \alpha_d</span>；对任意 <span class="tex-math">x = (x_1, \dots, x_d) \in \mathbb{R}^d</span>，记 <span class="tex-math tex-display">x^\alpha = x_1^{\alpha_1} \cdots x_d^{\alpha_d}, \qquad
  \partial^\alpha = \partial_{x_1}^{\alpha_1} \cdots \partial_{x_d}^{\alpha_d}.</span></p>
<p><strong>定义 2.2</strong> 定义 Schwartz 空间为 <span class="tex-math tex-display">\mathcal{S}(\mathbb{R}^d) = \left\{ f \in C^\infty(\mathbb{R}^d) \;\middle|\; \forall \text{ 多重指标 } \alpha, \beta,\; x^\alpha \partial^\beta f(x) \in L^\infty(\mathbb{R}^d) \right\}.</span></p>
<p>从而，Schwartz 函数即为那些自身和各阶导数速降的函数（衰减比任何阶多项式都快）。</p>
<p>称 <span class="tex-math">f_n \to g</span> in <span class="tex-math">\mathcal{S}(\mathbb{R}^d)</span>，若 <span class="tex-math">\|x^\alpha \partial^\beta (f_n - g)\|_{L^\infty} \to 0</span>（<span class="tex-math">n \to \infty</span>），<span class="tex-math">\forall \alpha, \beta</span>。令 <span class="tex-math">p_{\alpha,\beta}(f) = \|x^\alpha \partial^\beta f\|_{L^\infty}</span>（<span class="tex-math">p_{\alpha,\beta}(\cdot)</span> 为 <span class="tex-math">\mathcal{S}(\mathbb{R}^d)</span> 上的半范数），则 <span class="tex-math">(\mathcal{S}(\mathbb{R}^d), p_{\alpha,\beta})</span> 是 Fréchet 空间，而 Fréchet 空间可度量化，从而如此 Schwartz 半范数完全刻画了 <span class="tex-math">\mathcal{S}(\mathbb{R}^d)</span> 的拓扑。</p>
<p>由于 <span class="tex-math">C_c^\infty(\mathbb{R}^d) \subseteq \mathcal{S}(\mathbb{R}^d)</span>，故对任意 <span class="tex-math">1 \le p &lt; \infty</span>，有 <span class="tex-math">\mathcal{S}(\mathbb{R}^d) \overset{\text{dense}}{\subseteq} L^p(\mathbb{R}^d)</span>。显见 <span class="tex-math">f \mapsto x^\alpha \partial^\beta f</span> 是 <span class="tex-math">\mathcal{S}(\mathbb{R}^d)</span> 到自身的连续线性算子。但不仅如此，Fourier 变换也有类似的性质。</p>
<p><strong>命题 2.3</strong> Fourier 变换是 Schwartz 空间 <span class="tex-math">\mathcal{S}(\mathbb{R}^d)</span> 到自身的连续线性算子。</p>
<p><strong>证明：</strong> 易见： <span class="tex-math tex-display">\begin{align*}
  \widehat{\partial^\alpha f}(\xi) &amp;= (2\pi\mathrm{i})^{|\alpha|} \xi^\alpha \hat{f}(\xi) &amp;&amp; \text{（分部积分可得），} \\
  \partial^\beta \hat{f}(\xi) &amp;= (-2\pi\mathrm{i})^{|\beta|} \widehat{x^\beta f}(\xi) &amp;&amp; \text{（积分号下求导）。}
\end{align*}</span> 对任意 <span class="tex-math">f \in \mathcal{S}(\mathbb{R}^d)</span>，我们有 <span class="tex-math">\hat{f} \in C^\infty(\mathbb{R}^d)</span>，且 <span class="tex-math">\xi^\alpha \partial_\xi^\beta \hat{f} \in L^\infty(\mathbb{R}^d)</span>，从而 <span class="tex-math">\hat{f} \in \mathcal{S}(\mathbb{R}^d)</span>。</p>
<p><strong>连续性：</strong>设 <span class="tex-math">f_n \to 0</span> in <span class="tex-math">\mathcal{S}(\mathbb{R}^d)</span>，则 <span class="tex-math tex-display">\|\xi^\alpha \partial_\xi^\beta \hat{f}_n\|_{L^\infty}
  \lesssim_{\alpha,\beta} \|\partial_x^\alpha (x^\beta f_n)\|_{L^1}
  \xrightarrow{\text{DCT}} 0 \qquad (n \to \infty). </span></p>
</div>

### Fourier 逆变换公式

<div class="exam-body" v-pre>
<p>至此，我们自然会问：Fourier 变换是否是 <span class="tex-math">\mathcal{S}(\mathbb{R}^d)</span> 到自身的“满射”？答案是肯定的。</p>
<p><strong>命题 2.4（Fourier 逆变换公式）</strong> Fourier 变换是 <span class="tex-math">\mathcal{S}(\mathbb{R}^d)</span> 到自身的满射，且对任意 <span class="tex-math">f \in \mathcal{S}(\mathbb{R}^d)</span>，有 <span class="tex-math tex-display">f(x) = \int_{\mathbb{R}^d} \mathrm{e}^{2\pi\mathrm{i}x\cdot\xi} \hat{f}(\xi) \,\mathrm{d}\xi.</span></p>
<p><strong>证明：</strong> 我们希望将 <span class="tex-math">\hat{f}(\xi) = \int_{\mathbb{R}^d} \mathrm{e}^{-2\pi\mathrm{i}x\cdot\xi} f(x) \,\mathrm{d}x</span> 代入上式得到 <span class="tex-math">f(x)</span>。但代回去之后，若换序就会有 <span class="tex-math tex-display">\int_{\mathbb{R}^d} f(y) \left( \int_{\mathbb{R}^d} \mathrm{e}^{2\pi\mathrm{i}(x - y)\cdot\xi} \,\mathrm{d}\xi \right) \,\mathrm{d}y</span> 这样的项；而 <span class="tex-math">\int_{\mathbb{R}^d} \mathrm{e}^{2\pi\mathrm{i}(x - y)\cdot\xi} \,\mathrm{d}\xi = \delta(x - y)</span>，这在目前并不良定。那么我们插入一族逼近恒等来规避这个问题。</p>
<p><strong>习题</strong> 证明 <span class="tex-math">\widehat{\mathrm{e}^{-\pi |x|^2}}(\xi) = \mathrm{e}^{-\pi |\xi|^2}</span>。</p>
<p><em>Hint：</em>设 <span class="tex-math">\varphi(x) = \mathrm{e}^{-\pi x^2}</span>（不妨先取 <span class="tex-math">d = 1</span>），则 <span class="tex-math">\varphi'(x) = -2\pi x \varphi(x)</span>。作 Fourier 变换后有 <span class="tex-math">(\hat{\varphi})'(\xi) = -2\pi\xi \hat{\varphi}(\xi)</span>。解这个 ODE，并注意 <span class="tex-math">\hat{\varphi}(0) = \int_{\mathbb{R}} \mathrm{e}^{-\pi x^2}\,\mathrm{d}x = 1</span>。高维情形拆成乘积（用 Fubini 定理）化成重积分即可。</p>
<p>于是由缩放性质得 <span class="tex-math tex-display">\widehat{\mathrm{e}^{-\pi \varepsilon^2 |x|^2}}(\xi) = \varepsilon^{-d} \mathrm{e}^{-\pi |\xi|^2 / \varepsilon^2}, \qquad \forall \varepsilon&gt; 0.</span> 现在固定 <span class="tex-math">f \in \mathcal{S}(\mathbb{R}^d)</span>。由 <span class="tex-math">\hat{f}(\xi) \in L^1(\mathbb{R}^d)</span> 用 DCT 可得（令 <span class="tex-math">\varepsilon\to 0</span>）： <span class="tex-math tex-display">\int_{\mathbb{R}^d} \mathrm{e}^{2\pi\mathrm{i}x\cdot\xi} \mathrm{e}^{-\pi \varepsilon^2 |\xi|^2} \hat{f}(\xi) \,\mathrm{d}\xi
  \longrightarrow \int_{\mathbb{R}^d} \mathrm{e}^{2\pi\mathrm{i}x\cdot\xi} \hat{f}(\xi) \,\mathrm{d}\xi.</span> 而左边 <span class="tex-math tex-display">\begin{align*}
  &amp;= \int_{\mathbb{R}^d} \int_{\mathbb{R}^d} \mathrm{e}^{2\pi\mathrm{i}(x - y)\cdot\xi} \mathrm{e}^{-\pi \varepsilon^2 |\xi|^2} \,\mathrm{d}\xi \, f(y) \,\mathrm{d}y \\
  &amp;= \int_{\mathbb{R}^d} \varepsilon^{-d} \mathrm{e}^{-\pi |x - y|^2 / \varepsilon^2} f(y) \,\mathrm{d}y.
\end{align*}</span> 令<a href="#fn2" class="footnote-ref" id="fnref2" role="doc-noteref"><sup>2</sup></a> <span class="tex-math">\phi_\varepsilon(x) = \varepsilon^{-d} \mathrm{e}^{-\pi |x|^2 / \varepsilon^2}</span>，则 <span class="tex-math">\{\phi_\varepsilon\}_{\varepsilon&gt; 0}</span> 是一族逼近恒等（因 <span class="tex-math">\phi_1 \in L^1(\mathbb{R}^d)</span> 且 <span class="tex-math">\int_{\mathbb{R}^d} \phi_1 = 1</span>）。令 <span class="tex-math">\varepsilon\to 0</span> 知上式 <span class="tex-math">\to f(x)</span>。</p>
<p><strong>推论 2.6</strong> 对任意 <span class="tex-math">f \in \mathcal{S}(\mathbb{R}^d)</span>，有 <span class="tex-math">\|\hat{f}\|_2 = \|f\|_2</span>。从而由 B.L.T. 定理知，对任意 <span class="tex-math">f \in L^2(\mathbb{R}^d)</span>，均有 <span class="tex-math">\|\hat{f}\|_2 = \|f\|_2</span>。</p>
<p><strong>证明：</strong> 对任意 <span class="tex-math">f, g \in \mathcal{S}(\mathbb{R}^d)</span>，由 Fubini 定理即得 <span class="tex-math tex-display">\int_{\mathbb{R}^d} f(\xi) \hat{g}(\xi) \,\mathrm{d}\xi = \int_{\mathbb{R}^d} \hat{f}(x) g(x) \,\mathrm{d}x.</span> 由此推得 <span class="tex-math tex-display">\int_{\mathbb{R}^d} \hat{f}(\xi) \overline{\hat{g}(\xi)} \,\mathrm{d}\xi
  = \int_{\mathbb{R}^d} f(x) \widehat{\overline{\hat{g}}}(x) \,\mathrm{d}x.</span> 但 <span class="tex-math">\widehat{\overline{\hat{g}}} = \overline{\check{\hat{g}}} = \overline{g}</span>，故 <span class="tex-math tex-display">\langle \hat{f}, \hat{g} \rangle_{L^2} = \langle f, g \rangle_{L^2}
  \implies \|f\|_2 = \|\hat{f}\|_2. </span></p>
<p><strong>推论 2.7</strong> 设 <span class="tex-math">f \in L^1(\mathbb{R}^d)</span>，若 <span class="tex-math">\hat{f} = 0\;\mathrm{a.e.}</span>，则 <span class="tex-math">f = 0</span>。<a href="#fn3" class="footnote-ref" id="fnref3" role="doc-noteref"><sup>3</sup></a></p>
<p><strong>推论 2.8</strong> 设 <span class="tex-math">\mu</span> 是紧支于 <span class="tex-math">\mathbb{R}^d</span> 的测度，则 <span class="tex-math">\hat{\mu}</span> 可以延拓为 <span class="tex-math">\mathbb{C}^d</span> 上的整函数。从而 <span class="tex-math">\hat{\mu}</span> 不可能在 <span class="tex-math">\mathbb{R}^d</span> 中的任一开集中为 <span class="tex-math">0</span>（当 <span class="tex-math">\mu \neq 0</span> 时）。</p>
<p><strong>证明：</strong> <span class="tex-math">\hat{\mu}</span> 可以延拓为 <span class="tex-math tex-display">F(\xi) = \int_{\mathbb{R}^d} \mathrm{e}^{-2\pi\mathrm{i}z\cdot\xi} f(z) \,\mathrm{d}z,</span> 再由 Liouville 定理即可。<a href="#fn4" class="footnote-ref" id="fnref4" role="doc-noteref"><sup>4</sup></a></p>
<h3 id="lp-函数的-fourier-变换"><span class="tex-math">L^p</span> 函数的 Fourier 变换</h3>
<p>现在我们已有了 <span class="tex-math tex-display">\begin{align*}
  \mathcal{F} &amp;: L^1(\mathbb{R}^d) \to C_0(\mathbb{R}^d) \subseteq L^\infty(\mathbb{R}^d), &amp;&amp; \|\mathcal{F}\|_{L^1 \to L^\infty} \le 1, \\
  \mathcal{F} &amp;: L^2(\mathbb{R}^d) \to L^2(\mathbb{R}^d), &amp;&amp; \|\mathcal{F}\|_{L^2 \to L^2} = 1.
\end{align*}</span> （<strong>Exercise：</strong>证明 Riemann–Lebesgue 引理，即 <span class="tex-math">\mathcal{F} : L^1(\mathbb{R}^d) \to C_0(\mathbb{R}^d)</span>。）</p>
<p>那么，我们是否可以对一般的 <span class="tex-math">L^p</span> 函数定义 Fourier 变换呢？下面本节将证明：若 <span class="tex-math">1 &lt; p &lt; 2</span>，<span class="tex-math">f \in L^p(\mathbb{R}^d)</span>，则 <span class="tex-math">\hat{f} \in L^{p'}(\mathbb{R}^d)</span>。这个结论称作 Hausdorff–Young 不等式。</p>
<p><strong>定理 2.9（Hausdorff–Young 不等式）</strong> 若 <span class="tex-math">1 \le p \le 2</span>，则 <span class="tex-math">\|\hat{f}\|_{p'} \le \|f\|_p</span>。</p>
<p>我们观察到，<span class="tex-math">\mathcal{F}</span> 在 <span class="tex-math">(1, \infty)</span>、<span class="tex-math">(2, 2)</span> 两处有界。对一般的 <span class="tex-math">(p, p')</span>（<span class="tex-math">1 &lt; p &lt; 2</span>），它介于两个已知的端点之间。实际上，我们考虑 <span class="tex-math">x + y = 1</span>，则上述关系如图所示（Hausdorff–Young 不等式的结果本质是一个“插值”结果）：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/ha-2-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>若我们用 Marcinkiewicz 插值，那样只能得到 <span class="tex-math">L^p \to L^{p'}</span> 有界，但 <span class="tex-math">\|\mathcal{F}\|_{p \to p'} \le 1</span> 并不能得出。所以，我们需要一个条件、结论更强的插值定理，即 Riesz–Thorin 插值。</p>
<p><strong>定理 2.10（Riesz–Thorin 插值定理）</strong> 设有测度空间 <span class="tex-math">(X, \mu)</span>、<span class="tex-math">(Y, \nu)</span>，线性算子 <span class="tex-math">T : L^{p_0}(X, \mu) \to L^{q_0}(Y, \nu)</span> 及 <span class="tex-math">L^{p_1}(X, \mu) \to L^{q_1}(Y, \nu)</span> 有界，且 <span class="tex-math">\|T\|_{p_i \to q_i} = M_i</span>（<span class="tex-math">i = 0, 1</span>）。则 <span class="tex-math">T : L^p(X, \mu) \to L^q(Y, \nu)</span> 有界，且 <span class="tex-math tex-display">\|T\|_{p \to q} \le M_0^{1 - \theta} M_1^\theta,</span> 其中 <span class="tex-math">p, q, \theta</span>（<span class="tex-math">0 \le \theta \le 1</span>）满足 <span class="tex-math tex-display">\frac{1}{p} = \frac{1 - \theta}{p_0} + \frac{\theta}{p_1}, \qquad
  \frac{1}{q} = \frac{1 - \theta}{q_0} + \frac{\theta}{q_1}.</span></p>
<p><strong>注</strong> 需要指出的是，Riesz–Thorin 插值定理对复值函数仍成立，其证明是复分析方法。我们从复平面上的条状区域 <span class="tex-math">0 \le \operatorname{Re}(z) \le 1</span> 出发，上述算子 <span class="tex-math">T</span> 会给出一个全纯函数 <span class="tex-math">\Phi</span>，从而 <span class="tex-math">\|Tf\|_{q_i} \le M_i \|f\|_{p_i}</span>（<span class="tex-math">i = 0, 1</span>）可以转化为 <span class="tex-math">\Phi</span> 在 <span class="tex-math">\operatorname{Re} z = 0</span>、<span class="tex-math">\operatorname{Re} z = 1</span> 上的有界性，结论则是 <span class="tex-math">\Phi</span> 在 <span class="tex-math">(\theta, 0)</span> 处的有界性。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/ha-2-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p>我们的关键步骤如下：</p>
<p><strong>引理 2.12（Hadamard 三线引理）</strong> 设 <span class="tex-math">\Phi(z)</span> 是如上带状区域（不含边界）<span class="tex-math">S = \{z \in \mathbb{C}: 0 &lt; \operatorname{Re} z &lt; 1\}</span> 中的全纯函数，且在 <span class="tex-math">\overline{S}</span> 上连续有界。若 <span class="tex-math tex-display">M_0 = \sup_{y \in \mathbb{R}} |\Phi(\mathrm{i}y)|, \qquad
  M_1 = \sup_{y \in \mathbb{R}} |\Phi(1 + \mathrm{i}y)|,</span> 则 <span class="tex-math tex-display">\sup_{y \in \mathbb{R}} |\Phi(\theta + \mathrm{i}y)| \le M_0^{1 - \theta} M_1^\theta, \qquad \forall\, 0 \le \theta \le 1.</span></p>
<p><strong>证明：</strong> <strong>Step 1：</strong>先假设 <span class="tex-math">M_0 = M_1 = 1</span> 且 <span class="tex-math">\sup_{0 \le x \le 1} |\Phi(x + \mathrm{i}y)| \to 0</span>（<span class="tex-math">|y| \to \infty</span>）。</p>
<p>如此作出假设是有原因的，尤其是对 <span class="tex-math">\Phi</span> 的衰减性假设。该假设使得 <span class="tex-math">\Phi</span> 的极大模必在一个有界集中达到，从而我们可以使用极大值原理（极大值原理在无界区域上不成立）。</p>
<p>设 <span class="tex-math">M = \sup_{z \in \overline{S}} |\Phi(z)| &gt; 0</span>，设 <span class="tex-math">\{z_n\}</span> 是 <span class="tex-math">S</span> 中的一列点，使得 <span class="tex-math">|\Phi(z_n)| \to M</span>。由于我们假设了 <span class="tex-math">\Phi</span> 的衰减性，故 <span class="tex-math">\{z_n\}</span> 不可能趋于 <span class="tex-math">\infty</span>，从而 <span class="tex-math">\{z_n\}</span> 是有界点列，从而有收敛子列 <span class="tex-math">z_{n_j} \to z_0 \in \overline{S}</span>。</p>
<p>据极大值原理（在 <span class="tex-math">D</span> 中使用，且 <span class="tex-math">D \supseteq \{z_n\}</span>，<span class="tex-math">D</span> 是个大矩形，如下图所示），知 <span class="tex-math">z_0 \in \partial S \implies M = |\Phi(z_0)| \le M_1 = 1</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/ha-2-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p>那么在加上 <span class="tex-math">M_0 = M_1 = 1</span> 及 <span class="tex-math">\sup_{0 \le x \le 1} |\Phi(x + \mathrm{i}y)| \to 0</span>（<span class="tex-math">|y| \to \infty</span>）的条件下，结论成立。</p>
<p><strong>Step 2：</strong>若只假设 <span class="tex-math">M_0 = M_1 = 1</span>，去掉 Step 1 中对 <span class="tex-math">\Phi</span> 附加的衰减性条件。</p>
<p>我们令 <span class="tex-math">\Phi_\varepsilon(z) = \Phi(z) \mathrm{e}^{\varepsilon(z^2 - 1)}</span>（<span class="tex-math">\forall \varepsilon&gt; 0</span>）。由于 <span class="tex-math tex-display">\mathrm{e}^{\varepsilon(z^2 - 1)} = \mathrm{e}^{\varepsilon((x + \mathrm{i}y)^2 - 1)} = \mathrm{e}^{\varepsilon((x^2 - 1 - y^2) + 2\mathrm{i}xy)},</span> 故 <span class="tex-math">x = 0, 1</span> 时 <span class="tex-math">|\Phi_\varepsilon(z)| \le 1</span> 都成立，且 <span class="tex-math tex-display">\sup_{0 \le x \le 1} |\Phi_\varepsilon(x + \mathrm{i}y)| \to 0 \qquad (|y| \to \infty)</span> （因 <span class="tex-math">x^2 - 1 - y^2 &lt; 0</span>，且 <span class="tex-math">\Phi_\varepsilon</span> 有界）。故由 Step 1 知， <span class="tex-math tex-display">\sup_{0 \le \theta \le 1} |\Phi_\varepsilon(\theta + \mathrm{i}y)| \le 1.</span> 令 <span class="tex-math">\varepsilon\to 0</span> 即得结论。</p>
<p><strong>Step 3：</strong>去掉 <span class="tex-math">M_0 = M_1 = 1</span> 的条件。</p>
<p>令 <span class="tex-math">\widetilde{\Phi}(z) = M_0^{z - 1} M_1^{-z} \Phi(z)</span>，则 <span class="tex-math">\widetilde{\Phi}</span> 满足 Step 2 的条件，故可得<a href="#fn5" class="footnote-ref" id="fnref5" role="doc-noteref"><sup>5</sup></a> <span class="tex-math tex-display">|\widetilde{\Phi}(z)| \le 1 \quad (z \in S)
  \implies |\Phi(z)| \le M_0^{1 - \operatorname{Re} z} M_1^{\operatorname{Re} z}. </span></p>
<p><strong>定理 2.10（Riesz–Thorin 插值定理）的证明：</strong> 现在我们可以严格证明 Riesz–Thorin 插值定理了。</p>
<p>由 <span class="tex-math">L^p</span> 范数的对偶表示知： <span class="tex-math tex-display">\|Tf\|_q \le M \|f\|_p \iff
  \left| \int (Tf) g \,\mathrm{d}\nu \right| \le M \|f\|_p \|g\|_{q'}, \qquad \text{对任意满足 } \|g\|_{q'} = 1 \text{ 的 } g.</span> 下面我们不妨设 <span class="tex-math">p &lt; \infty</span>，<span class="tex-math">q &gt; 1</span>（其它情况方法类似，比这容易）。先设 <span class="tex-math">f \in L^p</span>（<span class="tex-math">\|f\|_p = 1</span>）且是简单函数，<span class="tex-math">g</span> 也是简单函数（且 <span class="tex-math">\|g\|_{q'} = 1</span>）。令<a href="#fn6" class="footnote-ref" id="fnref6" role="doc-noteref"><sup>6</sup></a> <span class="tex-math tex-display">\begin{align*}
  f_z &amp;= |f|^{\gamma(z)} \frac{f}{|f|}, &amp; \gamma(z) &amp;= p \left( \frac{1 - z}{p_0} + \frac{z}{p_1} \right), \\
  g_z &amp;= |g|^{\delta(z)} \frac{g}{|g|}, &amp; \delta(z) &amp;= q' \left( \frac{1 - z}{q_0'} + \frac{z}{q_1'} \right).
\end{align*}</span> 则：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\forall \theta \in (0, 1)</span>（实数），<span class="tex-math">f_\theta \equiv f</span>（Recall 插值指标的条件；同理 <span class="tex-math">g_\theta \equiv g</span>）。</p>
</dd>
<dt></dt>
<dd>
<p><span class="tex-math">\left.\begin{aligned}
    \text{(2)}\quad &amp;\begin{cases}
      \|f_z\|_{p_0} = 1, &amp; \text{if } \operatorname{Re} z = 0, \\
      \|f_z\|_{p_1} = 1, &amp; \text{if } \operatorname{Re} z = 1,
    \end{cases} \\[4pt]
    \text{(3)}\quad &amp;\begin{cases}
      \|g_z\|_{q_0'} = 1, &amp; \text{if } \operatorname{Re} z = 0, \\
      \|g_z\|_{q_1'} = 1, &amp; \text{if } \operatorname{Re} z = 1,
    \end{cases}
  \end{aligned}\right\}\quad\text{（直接算）。}</span></p>
</dd>
</dl>
<p>现在令 <span class="tex-math">\Phi(z) = \int (T f_z) g_z \,\mathrm{d}\nu</span>，设 <span class="tex-math">f = \sum_k a_k \chi_{E_k}</span>，<span class="tex-math">g = \sum_j b_j \chi_{F_j}</span>（均是有限和）。则 <span class="tex-math tex-display">f_z = \sum_k |a_k|^{\gamma(z)} \frac{a_k}{|a_k|} \chi_{E_k}, \qquad
  g_z = \sum_j |b_j|^{\delta(z)} \frac{b_j}{|b_j|} \chi_{F_j},</span> 从而 <span class="tex-math tex-display">\Phi(z) = \sum_{j, k} |a_k|^{\gamma(z)} |b_j|^{\delta(z)} \frac{a_k}{|a_k|} \frac{b_j}{|b_j|}
  \left( \int T(\chi_{E_k}) \chi_{F_j} \,\mathrm{d}\nu \right).</span> 可以证明：<span class="tex-math">\Phi(z) \in H(S) \cap C(\overline{S})</span>（且在 <span class="tex-math">\overline{S}</span> 上有界）。由 Hölder 不等式知： <span class="tex-math tex-display">\begin{align*}
  \operatorname{Re} z = 0 \text{ 时，}\quad |\Phi(z)| &amp;\le \|T f_z\|_{q_0} \|g_z\|_{q_0'} \le M_0, \\
  \operatorname{Re} z = 1 \text{ 时，}\quad |\Phi(z)| &amp;\le \|T f_z\|_{q_1} \|g_z\|_{q_1'} \le M_1.
\end{align*}</span> 由三线引理（引理 2.12）便有 <span class="tex-math">|\Phi(z)| \le M_0^{1 - \theta} M_1^\theta</span> on <span class="tex-math">\operatorname{Re} z = \theta</span>。特别地，取 <span class="tex-math">z = \theta</span>， <span class="tex-math tex-display">|\Phi(\theta)| = \left| \int (Tf) g \,\mathrm{d}\nu \right| \le M_0^{1 - \theta} M_1^\theta,</span> 这恰好是我们要找的。</p>
<p>对一般的 <span class="tex-math">f \in L^p(\mathbb{R}^d)</span>，由于现设 <span class="tex-math">p &lt; \infty</span>，故简单函数在 <span class="tex-math">L^p</span> 中稠密，则由 B.L.T. 定理即可对 <span class="tex-math">T</span> 作保范延拓。<span class="tex-math">p = \infty</span> 时，直接用 Hölder 不等式即可。其余情况略去。证毕。</p>
<p><strong>定理 2.9（Hausdorff–Young 不等式）的证明：</strong> 从而取 <span class="tex-math">T = \mathcal{F}</span>（Fourier 变换），则 Hausdorff–Young 不等式成立。</p>
<p>利用 Riesz–Thorin 插值，我们可以证明卷积 Young 不等式，这是个极有用的结论。</p>
<p><strong>命题 2.13（Young 不等式）</strong> 设 <span class="tex-math">1 \le p, q, r \le \infty</span> 且 <span class="tex-math">1 + \dfrac{1}{q} = \dfrac{1}{p} + \dfrac{1}{r}</span>，则<a href="#fn7" class="footnote-ref" id="fnref7" role="doc-noteref"><sup>7</sup></a> <span class="tex-math tex-display">\|f * g\|_q \le \|f\|_p \|g\|_r.</span></p>
<p><strong>证明：</strong> 对固定的 <span class="tex-math">g \in L^r</span>，令 <span class="tex-math">T(f) = f * g</span>，记 <span class="tex-math">M = \|g\|_{L^r}</span>。易证/已知： <span class="tex-math tex-display">\begin{align*}
  \|Tf\|_{L^\infty} &amp;\le M \|f\|_{L^{r'}} &amp;&amp; \text{（H\"older 不等式），} \\
  \|Tf\|_{L^r} &amp;\le M \|f\|_{L^1} &amp;&amp; \text{（引理~2.1~(4)）。}
\end{align*}</span> 设一般的 <span class="tex-math">q</span>，有 <span class="tex-math tex-display">\frac{1}{q} = \frac{\theta}{r} + \frac{1 - \theta}{\infty} \implies \theta = \frac{r}{q}.</span> 则对应的 <span class="tex-math tex-display">\begin{align*}
  \frac{1}{p}
  &amp;= \frac{\theta}{1} + \frac{1 - \theta}{r'}
   = \frac{r}{q} + \frac{1 - \frac{r}{q}}{r'}
   = \frac{r}{q} + 1 - \frac{1}{r} - \frac{r}{q} \cdot \frac{1}{r'} \\
  &amp;= \left(1 - \frac{1}{r}\right) + \frac{r}{q} \cdot \frac{1}{r} \\
  &amp;\implies 1 + \frac{1}{q} = \frac{1}{p} + \frac{1}{r} \qquad \text{符合！}
\end{align*}</span> 即应用 Riesz–Thorin 插值即可。</p>
<p><strong>注</strong> Riesz–Thorin 插值看似简单，实际有着较深刻的背景，它已经具有抽象插值方法的雏形。在证明 Tomas–Stein 限制性估计时，我们会用到解析算子族的 Stein 复插值定理（相关定义稍后给出），叙述如下。</p>
<p><strong>定理 2.15（Thm 2.3.3, Stein 复插值）</strong> 设 <span class="tex-math">(X,\mu)</span>，<span class="tex-math">(Y,\nu)</span> 是 <span class="tex-math">\sigma</span>-有限测度空间，<span class="tex-math">1 \le p_0, p_1, q_0, q_1 \le \infty</span>。<span class="tex-math">S</span> 是三线引理中的区域。设 <span class="tex-math">T(\cdot)</span> 是定义在 <span class="tex-math">\bar{S}</span> 上、取值于 <span class="tex-math">\mathcal{L}\bigl(L^{p_0}(X,\mu) + L^{p_1}(X,\mu) \to L^{q_0}(Y,\nu) + L^{q_1}(Y,\nu)\bigr)</span> 上的一致有界的连续函数，且在 <span class="tex-math">S</span> 中解析。<span class="tex-math">T</span> 满足：</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p><span class="tex-math">T(z) : L^{p_0} \cap L^{p_1} \to L^{q_0} \cap L^{q_1}</span>，<span class="tex-math">\forall z \in \bar{S}</span>；</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p><span class="tex-math">\forall y \in \mathbb{R}</span>， <span class="tex-math tex-display">\begin{align*}
  T(\mathrm{i}y) &amp;\in \mathcal{L}\bigl(L^{p_0}(X,\mu) \to L^{q_0}(Y,\nu)\bigr) &amp;&amp;\text{且} &amp; M_0 &amp;= \sup_{y \in \mathbb{R}} \|T(\mathrm{i}y)\|_{p_0 \to q_0} &lt; \infty, \\
  T(1+\mathrm{i}y) &amp;\in \mathcal{L}(L^{p_1} \to L^{q_1}) &amp;&amp;\text{且} &amp; M_1 &amp;= \sup_{y \in \mathbb{R}} \|T(1+\mathrm{i}y)\|_{p_1 \to q_1} &lt; \infty.
\end{align*}</span></p>
</dd>
</dl>
<p>则 <span class="tex-math">\forall 0 &lt; \theta &lt; 1</span>，<span class="tex-math">T(\theta) : L^{p_\theta}(X,\mu) \to L^{q_\theta}(Y,\nu)</span>，且 <span class="tex-math tex-display">\|T(\theta)\|_{p_\theta \to q_\theta} \le M_0^{1-\theta} M_1^{\theta}, \qquad \frac{1}{p_\theta} = \frac{1-\theta}{p_0} + \frac{\theta}{p_1}, \qquad \frac{1}{q_\theta} = \frac{1-\theta}{q_0} + \frac{\theta}{q_1}.</span></p>
<p>Banach 空间的抽象插值理论主要由 Gagliardo、Lions、Calderón、Peetre 等人证明，其中以 Calderón–Lions 抽象插值最为实用。在叙述定理之前，我们先介绍基本框架。</p>
<p>现设 <span class="tex-math">V</span> 是拓扑线性空间，<span class="tex-math">A^0, A^1</span> 是两个 Banach 空间（分别赋予范数 <span class="tex-math">\|\cdot\|^{(0)},\|\cdot\|^{(1)}</span>），<span class="tex-math">A^0, A^1</span> 可连续嵌入 <span class="tex-math">V</span>。定义 <span class="tex-math tex-display">\|a\|_{A^0 \cap A^1} = \max\bigl\{\|a\|^{(0)},\ \|a\|^{(1)}\bigr\},</span> 则 <span class="tex-math">(A^0 \cap A^1, \|\cdot\|_{A^0 \cap A^1})</span> 是 Banach 空间。定义 <span class="tex-math tex-display">\|a\|_{A^0 + A^1} = \inf\bigl\{\|a_0\|^{(0)} + \|a_1\|^{(1)} \;\big|\; a = a_0 + a_1,\ a_0 \in A_0,\ a_1 \in A_1\bigr\},</span> 则 <span class="tex-math">(A^0 + A^1, \|\cdot\|_{A^0 + A^1})</span> 是 Banach 空间。</p>
<p>例如 <span class="tex-math">A^0 = L^{p_0}</span>，<span class="tex-math">A^1 = L^{p_1}</span>，<span class="tex-math">1 \le p_0 &lt; p_1 \le \infty</span>，则 <span class="tex-math">L^{p_\theta}</span> 为 <span class="tex-math">L^{p_0}, L^{p_1}</span> 的“中间”空间。</p>
<p><strong>定义</strong> 设 <span class="tex-math">T : A^0 + A^1 \to A^0 + A^1</span> 是线性算子，且满足：<a href="#fn8" class="footnote-ref" id="fnref8" role="doc-noteref"><sup>8</sup></a></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">T</span> 在每个 <span class="tex-math">A^j</span> 上的限制是 <span class="tex-math">A^j</span> 到自身的有界线性算子；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">T|_A : A \to A</span> 有界线性，</p>
</dd>
</dl>
<p>则称 <span class="tex-math">A</span> 为 <span class="tex-math">A^0</span> 与 <span class="tex-math">A^1</span> 的线性插值空间。</p>
<p>那么 Riesz–Thorin 插值表明 <span class="tex-math">L^{p_\theta}</span> 是 <span class="tex-math">L^{p_0}</span> 与 <span class="tex-math">L^{p_1}</span> 的线性插值空间。</p>
<p>插值空间理论包含如下问题：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>给定两个 Banach 空间 <span class="tex-math">A^0, A^1</span>，如何表示 <span class="tex-math">A^0, A^1</span> 之间所有的线性插值空间？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给定两个 Banach 空间 <span class="tex-math">A^0, A^1</span>，如何构造插值空间？</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">T : A^0 + A^1 \to B^0 + B^1</span> 且 <span class="tex-math">T|_{A_j} : A_j \to B_j</span> 有界线性。若 <span class="tex-math">A</span> 为 <span class="tex-math">A^0, A^1</span> 的插值空间，那么是否 <span class="tex-math">\exists B</span>，<span class="tex-math">B</span> 是 <span class="tex-math">B^0, B^1</span> 的插值空间，且 <span class="tex-math">T|_A : A \to B</span> 有界线性？</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 是 <span class="tex-math">A^0, A^1</span> 按某种方式构造的插值空间，<span class="tex-math">B</span> 是 <span class="tex-math">B^0, B^1</span> 按同种方式构造的插值空间，是否每个线性算子 <span class="tex-math">T : A^0 + A^1 \to B^0 + B^1</span>（<span class="tex-math">T|_{A_j} : A_j \to B_j</span> 连续）也把 <span class="tex-math">A</span> 映到 <span class="tex-math">B</span>？</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>(1) 由 Gagliardo 给出；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>(1), (3) 由 Gagliardo、Lions、Calderón 给出（复插值法）；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>(2), (4)：Lions–Peetre–Calderón 插值。</p>
</dd>
</dl>
<p>下面介绍 Calderón 复插值法：</p>
<p><strong>定义</strong> 设 <span class="tex-math">B</span> 是 Banach 空间，区域 <span class="tex-math">D \subseteq \mathbb{C}</span>，<span class="tex-math">T : D \to B</span>（<span class="tex-math">z \mapsto b(z)</span>）称作解析算子是指 <span class="tex-math">\forall l \in B^*</span>，<span class="tex-math">z \mapsto l(b(z))</span> 是 <span class="tex-math">D</span> 上的全纯函数。</p>
<p><strong>定义</strong> <span class="tex-math">\mathcal{F}(X_0, X_1)</span> 表示全体满足以下条件的 <span class="tex-math">f : \bar{S} \to X_0 + X_1</span>：</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p><span class="tex-math">f \in H(S) \cap C(\bar{S})</span>；</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p><span class="tex-math">\|f\|_{X_0 + X_1}</span> 有界；</p>
</dd>
<dt><span>③</span></dt>
<dd>
<p><span class="tex-math">\forall t \in \mathbb{R}</span>，<span class="tex-math">f(\mathrm{i}t) \in X_0</span>，<span class="tex-math">t \mapsto f(\mathrm{i}t)</span> 是 <span class="tex-math">\mathbb{R}\to X_0</span> 的连续函数且 <span class="tex-math">\|f(\mathrm{i}t)\|_{X_0}</span> 有界；<span class="tex-math">\forall t \in \mathbb{R}</span>，<span class="tex-math">f(1+\mathrm{i}t) \in X_1</span>，<span class="tex-math">t \mapsto f(1+\mathrm{i}t)</span> 是 <span class="tex-math">\mathbb{R}\to X_1</span> 的连续函数且 <span class="tex-math">\|f(1+\mathrm{i}t)\|_{X_1}</span> 有界。</p>
</dd>
</dl>
<p>令 <span class="tex-math tex-display">\lvert\!\lvert\!\lvert f \rvert\!\rvert\!\rvert = \|f\|_{\mathcal{F}(X_0, X_1)} = \max\left\{\sup_{t} \|f(\mathrm{i}t)\|_{X_0},\ \sup_{t} \|f(1+\mathrm{i}t)\|_{X_1}\right\},</span> 则 <span class="tex-math">(\mathcal{F}(X_0, X_1), \lvert\!\lvert\!\lvert \cdot \rvert\!\rvert\!\rvert)</span> 是 Banach 空间。</p>
<p><span class="tex-math">\forall 0 \le t \le 1</span>，记 <span class="tex-math">N_t = \{f \mid f \in \mathcal{F},\ f(t) = 0\}</span>，<span class="tex-math">X_t = \mathcal{F}(X_0, X_1) / N_t</span>。令 <span class="tex-math tex-display">\|a\|_{X_t} = \inf\bigl\{\|f\|_{\mathcal{F}(X_0, X_1)} \;\big|\; f \in \mathcal{F}(X_0, X_1),\ f(t) = a\bigr\},</span> 则 <span class="tex-math">(X_t, \|\cdot\|_{X_t})</span> 是 Banach 空间，且是 <span class="tex-math">X_0, X_1</span> 的插值空间。</p>
<p>同时我们有：</p>
<p><strong>定理 2.19（Thm 2.3.4, Calderón）</strong> 设 <span class="tex-math">Y_0, Y_1</span> 是 Banach 空间，<span class="tex-math">T : X_0 + X_1 \to Y_0 + Y_1</span> 线性，且 <span class="tex-math">T|_{X_j} : X_j \to Y_j</span> 有界（界为 <span class="tex-math">M_j</span>），则 <span class="tex-math">T : X_t \to Y_t</span>，且 <span class="tex-math tex-display">\|T\|_{X_t \to Y_t} \le M_0^{1-t} M_1^{t}.</span></p>
<p>引入 Calderón–Lions 插值定理之前，我们先来说明些基本概念。</p>
<p><strong>定义</strong> 设 <span class="tex-math">X</span> 是复线性空间，称 <span class="tex-math">X</span> 上两个范数 <span class="tex-math">\|\cdot\|^{(0)}, \|\cdot\|^{(1)}</span> 是一致范数，若 <span class="tex-math">\lim_{n \to \infty} \|x_n\|^{(i)} = 0</span> 且 <span class="tex-math">\{x_n\}</span> 是 <span class="tex-math">\|\cdot\|^{(j)}</span> 下的柯西列可推出 <span class="tex-math">\|x_n\|^{(j)} \to 0</span>（<span class="tex-math">i, j = 0, 1,\ i \ne j</span>）。</p>
<p>若 <span class="tex-math">\|\cdot\|^{(0)}, \|\cdot\|^{(1)}</span> 一致，则定义 <span class="tex-math tex-display">\|x\|_+ = \inf\bigl\{\|y\|^{(0)} + \|z\|^{(1)} \;\big|\; x = y + z\bigr\}.</span> 这里 <span class="tex-math">X_0, X_1</span> 分别是复线性空间 <span class="tex-math">X</span> 在 <span class="tex-math">\|\cdot\|^{(0)}, \|\cdot\|^{(1)}</span> 下的完备化空间。</p>
<p>则我们可以证明：<span class="tex-math">\|\cdot\|_+</span> 是范数。设 <span class="tex-math">X_0, X_1, X_+</span> 是 <span class="tex-math">X</span> 在 <span class="tex-math">\|\cdot\|^{(0)}, \|\cdot\|^{(1)}, \|\cdot\|_+</span> 下的完备化空间，那么 <span class="tex-math">X</span> 的恒等映射可以延拓为 <span class="tex-math">X_0 \to X_+,\ X_1 \to X_+</span> 上的连续嵌入单射。</p>
<p>令 <span class="tex-math">\mathcal{F}(X) = \mathcal{F}(X_0, X_1)</span>，则 <span class="tex-math">(\mathcal{F}(X), \lvert\!\lvert\!\lvert \cdot \rvert\!\rvert\!\rvert)</span> 是 Banach 空间，且 <span class="tex-math">\forall t \in [0, 1]</span>，<span class="tex-math">N_t = \ker f</span> 在 <span class="tex-math">\lvert\!\lvert\!\lvert \cdot \rvert\!\rvert\!\rvert</span> 下是闭空间。<a href="#fn9" class="footnote-ref" id="fnref9" role="doc-noteref"><sup>9</sup></a></p>
<p>现在可以叙述：</p>
<p><strong>定理 2.21（Thm 2.3.5, Calderón–Lions 插值）</strong> 设 <span class="tex-math">\|\cdot\|_X^{(0)}, \|\cdot\|_X^{(1)}</span> 是复线性空间 <span class="tex-math">X</span> 的一致范数，<span class="tex-math">X_0, X_1</span> 是对应的完备化空间；类似定义 <span class="tex-math">Y_0, Y_1</span>。</p>
<p>设 <span class="tex-math">T : \bar{S} \to \mathcal{L}(X_+, Y_+)</span> 是一致有界、连续、全纯的算子，且满足：</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p><span class="tex-math">T(t) : X \to Y</span>，<span class="tex-math">\forall 0 &lt; t &lt; 1</span>；</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p><span class="tex-math">\forall y \in \mathbb{R}</span>， <span class="tex-math tex-display">\begin{align*}
  T(\mathrm{i}y) &amp;\in \mathcal{L}(X_0, Y_0) &amp;&amp;\text{且} &amp; M_0 &amp;= \sup_{y \in \mathbb{R}} \|T(\mathrm{i}y)\|_{\mathcal{L}(X_0, Y_0)} &lt; \infty, \\
  T(1+\mathrm{i}y) &amp;\in \mathcal{L}(X_1, Y_1) &amp;&amp;\text{且} &amp; M_1 &amp;= \sup_{y \in \mathbb{R}} \|T(1+\mathrm{i}y)\|_{\mathcal{L}(X_1, Y_1)} &lt; \infty.
\end{align*}</span></p>
</dd>
</dl>
<p>则 <span class="tex-math">\forall 0 &lt; t &lt; 1</span>，有 <span class="tex-math">T(t) : X_t \to Y_t</span>，且 <span class="tex-math tex-display">\|T(t)\|_{\mathcal{L}(X_t, Y_t)} \le M_0^{1-t} M_1^{t}.</span></p>
<p>特别地，令 <span class="tex-math">X_t = L^{p_t}</span>，<span class="tex-math">Y_t = L^{q_t}</span> 便得到 Stein 复插值定理。</p>
<p>本节这些定理的证明均可参见苗长兴教授所著的《调和分析及其在偏微分方程中的应用》一书 §4.5。</p>
</div>

### 缓增分布与 Sobolev 空间

<div class="exam-body" v-pre>
<p><strong>定义</strong> <span class="tex-math">\mathcal{S}' = \mathcal{S}</span> 上的全体连续线性泛函，称作缓增分布。<span class="tex-math">u_n \to u</span> in <span class="tex-math">\mathcal{S}'</span> 定义为 <span class="tex-math">\forall \phi \in \mathcal{S}</span>，<span class="tex-math">\langle u_n, \phi \rangle \to \langle u, \phi \rangle</span> as <span class="tex-math">n \to \infty</span>。<span class="tex-math">\mathcal{S}'</span> 赋予弱-<span class="tex-math">*</span> 拓扑。</p>
<p>显然 <span class="tex-math">L^p(\mathbb{R}^d) \hookrightarrow \mathcal{S}'(\mathbb{R}^d)</span>， <span class="tex-math tex-display">\langle f, \phi \rangle := \int_{\mathbb{R}^d} f(x)\phi(x)\,\mathrm{d}x.</span></p>
<p>显然，由定义 <span class="tex-math tex-display">u \in \mathcal{S}' \iff |\langle u, \phi \rangle| \le C \sum_{|\alpha|, |\beta| \le N} \|x^\alpha \partial^\beta \phi\|_{L^\infty}, \qquad \forall \phi \in \mathcal{S}.</span></p>
<p>显然：若 <span class="tex-math">u \in \mathcal{S}'</span>，则 <span class="tex-math">\partial^\alpha u \in \mathcal{S}'</span>（这里 <span class="tex-math">\partial^\alpha u</span> 是分布导数，其定义为 <span class="tex-math">\langle \partial^\alpha u, \phi \rangle = (-1)^{|\alpha|} \langle u, \partial^\alpha \phi \rangle</span>）；<span class="tex-math">\psi u \in \mathcal{S}'</span>，其中 <span class="tex-math">\psi</span> 是慢增函数（多项式增长）。</p>
<p>显然，任何全变差有限的 Borel 测度 <span class="tex-math">\in \mathcal{S}'</span>，从而 <span class="tex-math">\delta \in \mathcal{S}'</span>。实际上，<span class="tex-math">\widehat{\delta} = 1</span>，<span class="tex-math">\widehat{1} = \delta</span>。 <span class="tex-math tex-display">\begin{align*}
\text{Check：}\quad \langle \widehat{\delta}, \varphi \rangle &amp;= \langle \delta, \widehat{\varphi} \rangle = \widehat{\varphi}(0) = \int_{\mathbb{R}^d} 1 \cdot \varphi(x)\,\mathrm{d}x = \langle 1, \varphi \rangle.
\end{align*}</span></p>
<p>至此，任何 <span class="tex-math">L^p</span> 函数的 Fourier 变换都有定义，它至少是个缓增分布。</p>
<p><strong>习题</strong> <span class="tex-math">u \in \mathcal{S}'(\mathbb{R}^d)</span>，若 <span class="tex-math">x^\alpha \partial^\beta u \in L^2(\mathbb{R}^d)</span>，<span class="tex-math">\forall \alpha, \beta</span>，则 <span class="tex-math">u \in \mathcal{S}(\mathbb{R}^d)</span>。（只需证 <span class="tex-math">x^\alpha \partial^\beta u \in L^1(\mathbb{R}^d)</span> 即可，乘以 <span class="tex-math">\langle x \rangle^{-\frac{d+1}{2}}</span> 再乘以 <span class="tex-math">\langle x \rangle^{\frac{d+1}{2}}</span>，用 Cauchy–Schwarz 不等式。）</p>
<p>下面的引理表明，支于原点的缓增分布是 <span class="tex-math">\delta</span> 及其各阶导数的有限线性组合。这里，一个分布 <span class="tex-math">F</span> 的支集是 <span class="tex-math">\operatorname{supp}F =</span> 使 <span class="tex-math">F = 0</span> 的最大开集的补集。</p>
<p><strong>命题 2.24（Prop 2.4.1）</strong> 设 <span class="tex-math">u, v \in \mathcal{S}'</span>，<span class="tex-math">\langle u, \widehat{\varphi} \rangle = \langle v, \widehat{\varphi} \rangle</span> 对 <span class="tex-math">\forall \varphi \in \mathcal{S}</span> 且 <span class="tex-math">\operatorname{supp}\widehat{\varphi} \subset \mathbb{R}^d \setminus \{0\}</span> 成立<a href="#fn10" class="footnote-ref" id="fnref10" role="doc-noteref"><sup>10</sup></a>，则 <span class="tex-math">u - v =</span> 某个多项式 <span class="tex-math">P</span>。</p>
<p><strong>证：</strong>换言之，我们需要证明：设 <span class="tex-math">F</span> 为支于原点的分布（由于是紧分布，故一定是缓增分布），则 <span class="tex-math tex-display">F = \sum_{|\alpha| \le N} a_\alpha \partial_x^\alpha \delta,</span> i.e. <span class="tex-math tex-display">\langle F, \varphi \rangle = \sum_{|\alpha| \le N} (-1)^{|\alpha|} a_\alpha (\partial_x^\alpha \varphi)(0), \qquad \forall \varphi \in \mathcal{S}\ (\text{换成 } C_c^\infty \text{ 也行}).</span></p>
<p><strong>引理 2.25（Lemma 2.4.1）</strong> 设 <span class="tex-math">F_1</span> 是支于原点的分布，且存在正整数 <span class="tex-math">N</span>，s.t.</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p><span class="tex-math">|\langle F_1, \varphi \rangle| \le C \|\varphi\|_N = C \sup_{|\alpha| + |\beta| \le N} |x^\alpha \partial^\beta \varphi|</span>，<span class="tex-math">\forall \varphi \in C_c^\infty</span>；</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p><span class="tex-math">F_1(x^\alpha) = 0</span>，<span class="tex-math">\forall |\alpha| \le N</span>。</p>
</dd>
</dl>
<p>则 <span class="tex-math">F_1 = 0</span>。</p>
<p><strong>引理 2.25 的证明：</strong> 设 <span class="tex-math">\eta \in C_c^\infty(\mathbb{R}^d)</span>， <span class="tex-math tex-display">\eta(x) =
\begin{cases}
1, &amp; |x| \le \frac{1}{2}, \\
0, &amp; |x| \ge 1,
\end{cases}
\qquad \eta_\varepsilon(x) = \eta\left(\frac{x}{\varepsilon}\right).</span> 由于 <span class="tex-math">F_1</span> 支于原点，故 <span class="tex-math">\langle F_1, \eta_\varepsilon\varphi \rangle = \langle F_1, \varphi \rangle</span>。同样， <span class="tex-math tex-display">\langle F_1, \eta_\varepsilon x^\alpha \rangle = \langle F_1, x^\alpha \rangle \equiv 0, \qquad \forall |\alpha| \le N.</span> 从而 <span class="tex-math tex-display">\langle F_1, \varphi \rangle = \biggl\langle F_1,\ \eta_\varepsilon\underbrace{\left(\varphi(x) - \sum_{|\alpha| \le N} \frac{\varphi^{(\alpha)}(0)}{\alpha!} x^\alpha\right)}_{\text{记作 } R(x)} \biggr\rangle,</span> 其中 <span class="tex-math tex-display">|R(x)| \lesssim |x|^{N+1}, \qquad |\partial_x^\beta R(x)| \lesssim_\beta |x|^{N+1-|\beta|}, \qquad |\beta| \le N.</span> 而 <span class="tex-math tex-display">|\partial_x^\beta \eta_\varepsilon(x)|
\begin{cases}
\lesssim_\beta \varepsilon^{-|\beta|}, \\
= 0, &amp; \forall |x| \ge \varepsilon.
\end{cases}</span> <span class="tex-math">\therefore</span> 由 Leibniz Rule，<span class="tex-math">\|\eta_\varepsilon R\|_N \lesssim \varepsilon</span>。由条件 ① 知，<span class="tex-math">|\langle F_1, \varphi \rangle| \lesssim \varepsilon\to 0</span>。</p>
<p><strong>命题 2.24 的证明：</strong> 令 <span class="tex-math tex-display">F_1 = F - \sum_{|\alpha| \le N} a_\alpha \partial_x^\alpha \delta, \qquad a_\alpha = \frac{(-1)^{|\alpha|}}{\alpha!} F(x^\alpha).</span> 这个 <span class="tex-math">N</span> 是如下结论中的 <span class="tex-math">N</span>：</p>
<p>“设 <span class="tex-math">F \in \mathcal{S}'(\mathbb{R}^d)</span>，则 <span class="tex-math">\exists N \in \mathbb{Z}_+</span>，<span class="tex-math">C</span> s.t. <span class="tex-math">\forall \varphi \in \mathcal{S}</span>，<span class="tex-math">|\langle F, \varphi \rangle| \lesssim \|\varphi\|_N</span>。”</p>
<p>由于 <span class="tex-math tex-display">\langle \partial_x^\alpha \delta, x^\beta \rangle =
\begin{cases}
(-1)^{|\alpha|} \alpha!, &amp; \alpha = \beta, \\
0, &amp; \text{否则},
\end{cases}</span> <span class="tex-math">\therefore</span> 对 <span class="tex-math">F_1</span> 用引理 2.25 即有 <span class="tex-math">F_1 = 0 \implies F = \sum_{|\alpha| \le N} a_\alpha \partial^\alpha \delta</span>。</p>
<p><strong>命题 2.26（Prop 2.4.2）</strong> <span class="tex-math">u \in \mathcal{S}'(\mathbb{R}^d)</span> 是度 <span class="tex-math">\sigma</span> 齐次的（i.e. <span class="tex-math">F_a = a^\sigma F</span>，其中 <span class="tex-math">\langle F_a, \varphi \rangle := \langle F, \varphi^a \rangle</span>，<span class="tex-math">\varphi^a(x) = a^{-d}\varphi\left(\frac{x}{a}\right)</span>；注：<span class="tex-math">\langle F^a, \varphi \rangle = \langle F, \varphi_a \rangle</span>，<span class="tex-math">\varphi_a(x) = \varphi(ax)</span>），则 <span class="tex-math">\widehat{u}</span> 是度 <span class="tex-math">-d - \sigma</span> 齐次的。</p>
<p><strong>证明：</strong> 计算可得 <span class="tex-math tex-display">\begin{align*}
\langle (\widehat{u})_a, \varphi \rangle &amp;= \langle \widehat{u}, \varphi^a \rangle = \langle u, (\varphi^a)^\wedge \rangle \\
&amp;= \langle u, (\varphi^\wedge)_a \rangle \\
&amp;= \langle u^a, \varphi^\wedge \rangle = a^{-d} \langle u_{a^{-1}}, \widehat{\varphi} \rangle \\
&amp;= a^{-d-\sigma} \langle u, \widehat{\varphi} \rangle = a^{-d-\sigma} \langle \widehat{u}, \varphi \rangle.
\end{align*}</span> <span class="tex-math">\therefore \widehat{u}</span> 是度 <span class="tex-math">-d - \sigma</span> 齐次的。</p>
<p><strong>推论 2.27（Cor 2.4.1）</strong> <span class="tex-math">|x|^\alpha</span> 的 Fourier 变换为 <span class="tex-math">C(\alpha, d) |x|^{-\alpha-d}</span>。</p>
<p>上面提到，任一 Borel 测度也可以作 Fourier 变换，实际上：</p>
<p><strong>引理 2.28（Lem 2.4.2）</strong> 若 <span class="tex-math">\mu</span> 为 <span class="tex-math">\mathbb{T}^d = \mathbb{R}^d / \mathbb{Z}^d</span> 上的 Borel 测度，且 <span class="tex-math">\int_{\mathbb{T}^d} \mathrm{e}^{-\mathrm{i}x \cdot k}\,\mathrm{d}\mu(x) = 0</span>，<span class="tex-math">\forall k \in \mathbb{Z}^d</span>，则 <span class="tex-math">\mu = 0</span>。<a href="#fn11" class="footnote-ref" id="fnref11" role="doc-noteref"><sup>11</sup></a></p>
<p><strong>证明：</strong> 由 Stone–Weierstrass 引理知，三角多项式在 <span class="tex-math">C(\mathbb{T}^d)</span> 中稠密，从而我们的假设表明，<span class="tex-math">\forall</span> 三角多项式 <span class="tex-math">P</span>， <span class="tex-math tex-display">\int_{\mathbb{T}^d} P(x)\,\mathrm{d}\mu(x) \equiv 0 \implies \int_{\mathbb{T}^d} f(x)\,\mathrm{d}\mu(x) = 0, \qquad \forall f \in C(\mathbb{T}^d).</span> 由 Riesz 表示定理，便有 <span class="tex-math">\mu \equiv 0</span>。（<span class="tex-math">C_0(X)</span>，<span class="tex-math">X</span> 紧度量空间，的对偶是符号 Radon 测度！）</p>
<p>据此，我们可以证明 Poisson 求和公式。</p>
<p><strong>定理 2.29（Thm 2.4.1）</strong> <span class="tex-math">\phi \in \mathcal{S}(\mathbb{R}^d)</span>，则 <span class="tex-math tex-display">\sum_{m \in \mathbb{Z}^d} \phi(x + m) = \sum_{m \in \mathbb{Z}^d} \widehat{\phi}(m) \mathrm{e}^{2\pi \mathrm{i}x \cdot m}.</span> 特别地，有 <span class="tex-math tex-display">\sum_{m \in \mathbb{Z}^d} \phi(m) = \sum_{m \in \mathbb{Z}^d} \widehat{\phi}(m).</span></p>
<p><strong>证明：</strong> 令 <span class="tex-math">Q = [0, 1]^d</span>，则 <span class="tex-math">g(x) := \sum_{m \in \mathbb{Z}^d} \phi(x + m)</span> 在 <span class="tex-math">L^1(Q)</span> 中一致收敛。<span class="tex-math">\therefore \forall k \in \mathbb{Z}^d</span>，其 Fourier 系数 <span class="tex-math tex-display">\begin{align*}
g_k &amp;= \int_Q \mathrm{e}^{-2\pi \mathrm{i}x \cdot k} g(x)\,\mathrm{d}x = \sum_{m \in \mathbb{Z}^d} \int_Q \phi(x + m)\mathrm{e}^{-2\pi \mathrm{i}x \cdot k}\,\mathrm{d}x \\
&amp;= \sum_{m \in \mathbb{Z}^d} \int_{[0, 1]^d + m} \phi(x)\mathrm{e}^{-2\pi \mathrm{i}x \cdot k}\,\mathrm{d}x = \int_{\mathbb{R}^d} \phi(x)\mathrm{e}^{-2\pi \mathrm{i}x \cdot k}\,\mathrm{d}x = \widehat{\phi}(k).
\end{align*}</span> 由 <span class="tex-math">g, \phi</span> Fourier 系数相同<a href="#fn12" class="footnote-ref" id="fnref12" role="doc-noteref"><sup>12</sup></a>，由引理 2.28 即得结论。</p>
<p>下面，我们借助 Fourier 变换，对 <span class="tex-math">\mathcal{S}'</span> 中元素的可微性进行刻画。</p>
<p><strong>定义</strong> 设 <span class="tex-math">s \in \mathbb{R}</span>，令 <span class="tex-math">\Lambda_s f = (\langle \xi \rangle^s \widehat{f})^\vee</span>，其中 <span class="tex-math">\langle \xi \rangle = (1 + |\xi|^2)^{\frac{1}{2}}</span>。</p>
<p><strong>定义</strong> <span class="tex-math">H^s(\mathbb{R}^d) = \{f \in \mathcal{S}'(\mathbb{R}^d) \mid \Lambda_s f \in L^2(\mathbb{R}^d)\}</span> 为（非齐次）Sobolev 空间。</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p><span class="tex-math">\xi \mapsto \langle \xi \rangle^s</span> 是 <span class="tex-math">C^\infty</span>、慢增的映射，则 <span class="tex-math">\Lambda_s : \mathcal{S}' \to \mathcal{S}'</span> 是连续线性算子。又 <span class="tex-math">\Lambda_s^{-1} = \Lambda_{-s}</span>，故 <span class="tex-math">\Lambda_s : \mathcal{S}' \to \mathcal{S}'</span> 是同构，<span class="tex-math">f \mapsto \Lambda_s f</span>。</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p><span class="tex-math">H^s(\mathbb{R}^d)</span> 是 Hilbert 空间，以 <span class="tex-math tex-display">\langle f, g \rangle_{(s)} := \int \Lambda_s f \overline{\Lambda_s g} = \int \langle \xi \rangle^{2s} \widehat{f}(\xi) \overline{\widehat{g}(\xi)}\,\mathrm{d}\xi</span> 为内积，且 <span class="tex-math tex-display">\|f\|_{H^s} = \|\Lambda_s f\|_2 \overset{\text{Plancherel}}{=} \|\langle \xi \rangle^s \widehat{f}\|_2.</span></p>
</dd>
<dt><span>③</span></dt>
<dd>
<p><span class="tex-math">(H^s(\mathbb{R}^d))' = H^{-s}(\mathbb{R}^d)</span>。证明见 Folland《实分析》Prop 9.16。</p>
</dd>
<dt><span>④</span></dt>
<dd>
<p><span class="tex-math">t &lt; s</span>，则 <span class="tex-math">H^s \overset{\text{dense}}{\hookrightarrow} H^t</span>（依 <span class="tex-math">H^t</span> norm），<span class="tex-math">\|\cdot\|_{H^t} \lesssim \|\cdot\|_{H^s}</span>。</p>
</dd>
<dt><span>⑤</span></dt>
<dd>
<p><span class="tex-math">\mathcal{S}(\mathbb{R}^d) \overset{\text{dense}}{\hookrightarrow} H^s(\mathbb{R}^d)</span>。</p>
</dd>
<dt><span>⑥</span></dt>
<dd>
<p><span class="tex-math">\Lambda_t : H^s \to H^{s-t}</span> 是酉等距。</p>
</dd>
</dl>
<p>①–⑥ 自行验证。</p>
<p><strong>注</strong> <span class="tex-math">\widehat{\Lambda_s f} = \langle \xi \rangle^s \widehat{f}</span>，这相当于是“<span class="tex-math">f</span> 的前 <span class="tex-math">s</span> 阶导数求 Fourier 变换”（Recall <span class="tex-math">\widehat{\partial^\alpha f} \approx \xi^\alpha \widehat{f}</span>）。实际上，可以证明，<span class="tex-math">\forall k \in \mathbb{Z}</span>，<span class="tex-math">\sum_{|\alpha| \le k} \|\partial^\alpha f\|_{L^2}</span> 与 <span class="tex-math">\|\Lambda_k f\|_2</span> 是等价范数。<a href="#fn13" class="footnote-ref" id="fnref13" role="doc-noteref"><sup>13</sup></a></p>
<p>下面我们着重讨论 Sobolev 空间与常见函数空间的嵌入关系，并在最后证明迹定理。先看一个简单且实用的结论：</p>
<p><strong>命题 2.33（Prop 2.4.2）</strong> 设 <span class="tex-math">s &gt; \frac{d}{2}</span>，<span class="tex-math">2 \le p \le \infty</span>，则 <span class="tex-math">\forall f \in H^s(\mathbb{R}^d)</span>， <span class="tex-math tex-display">\|f\|_p \lesssim_{s,d} \|f\|_{H^s}.</span> 事实上，此时 <span class="tex-math">H^s(\mathbb{R}^d) \hookrightarrow C_0(\mathbb{R}^d) \cap L^p(\mathbb{R}^d)</span>。<a href="#fn14" class="footnote-ref" id="fnref14" role="doc-noteref"><sup>14</sup></a></p>
<p><strong>证明：</strong> <span class="tex-math">p = 2</span> 是显然的。</p>
<p><span class="tex-math">p = \infty</span>：设 <span class="tex-math">f \in \mathcal{S}(\mathbb{R}^d)</span>， <span class="tex-math tex-display">\|f\|_{L^\infty} \le \|\widehat{f}\|_{L^1} \le \|\langle \xi \rangle^{-s}\|_2 \|\langle \xi \rangle^s \widehat{f}\|_2 \lesssim_{s,d} \|f\|_{H^s}</span> （因 <span class="tex-math">s &gt; \frac{d}{2} \implies \langle \xi \rangle^{-s} \in L^2</span>）。<a href="#fn15" class="footnote-ref" id="fnref15" role="doc-noteref"><sup>15</sup></a>再由 Riesz–Thorin 插值即可。</p>
<p><span class="tex-math">H^s(\mathbb{R}^d) \hookrightarrow C_0(\mathbb{R}^d)</span> 利用 Fourier 逆转公式、Riemann–Lebesgue 引理即可，自证。</p>
<p><strong>推论 2.4.2</strong>由对偶：<span class="tex-math">s &lt; -\dfrac{d}{2}</span> 时， <span class="tex-math tex-display">\|f\|_{H^s(\mathbb{R}^d)} \lesssim_{d,s} \|f\|_{L^1(\mathbb{R}^d)}.</span></p>
<p><strong>注意（Warning）</strong><span class="tex-math">s = \dfrac{d}{2}</span> 时，<span class="tex-math">H^{\frac{d}{2}}(\mathbb{R}^d) \mathrel{\cancel{\hookrightarrow}} L^\infty(\mathbb{R}^d)</span>！</p>
<p><strong>反例</strong>这里给出 <span class="tex-math">d = 2</span> 时的一个反例：设 <span class="tex-math">\chi(x) \in C_0^\infty(\mathbb{R}^2)</span> 支于 <span class="tex-math">B(0, 1)</span>，且在 <span class="tex-math">0</span> 附近 <span class="tex-math">= 1</span>。令 <span class="tex-math tex-display">u(x) = \chi(x)\log(-\log |x|).</span> 可以证明： <span class="tex-math tex-display">|\partial_j u(x)| \lesssim \frac{1}{|x|\,|\log |x||}
  \Longrightarrow u \in H^1(\mathbb{R}^2),</span> 但 <span class="tex-math">u \notin L^\infty(\mathbb{R}^2)</span>。我们后面会证明：<span class="tex-math">H^{d/2}</span> 的嵌入与 <span class="tex-math">\mathrm{BMO}</span> 空间有关。 <span class="tex-math">\square</span></p>
<p><strong>命题 2.4.3</strong><span class="tex-math">s &gt; \dfrac{d}{2}</span> 时，<span class="tex-math">\forall f, g \in H^s(\mathbb{R}^d)</span>， <span class="tex-math tex-display">\|fg\|_{H^s} \lesssim_{s,d} \|f\|_{H^s}\|g\|_{H^s}.</span> 说明 <span class="tex-math">s &gt; \dfrac{d}{2}</span> 时，Sobolev 空间是代数。</p>
<p><strong>证明：</strong> 只用证 <span class="tex-math">f, g \in \mathcal{S}(\mathbb{R}^d)</span> 的情况。有<a href="#fn16" class="footnote-ref" id="fnref16" role="doc-noteref"><sup>16</sup></a> <span class="tex-math tex-display">\begin{align*}
  \|fg\|_{H^s}
  &amp;= \bigl\|\widehat{(fg)}\langle\xi\rangle^s\bigr\|_2
   = \bigl\|(\hat{f} * \hat{g})\cdot\langle\xi\rangle^s\bigr\|_2 \\
  &amp;= \left\|\int \hat{f}(\xi - \eta)\hat{g}(\eta)\langle\xi\rangle^s \,\mathrm{d}\eta\right\|_{L^2_\xi}.
\end{align*}</span> 由于 <span class="tex-math">|\xi| \le |\xi - \eta| + |\eta|</span>，故 <span class="tex-math">\langle\xi\rangle^s \lesssim_s \langle\xi - \eta\rangle^s + \langle\eta\rangle^s</span>（可以分 <span class="tex-math">\dfrac{|\xi|}{|\eta|} \in \left[\dfrac{1}{2}, 2\right]</span> or not 分别求）。代入上式<a href="#fn17" class="footnote-ref" id="fnref17" role="doc-noteref"><sup>17</sup></a>： <span class="tex-math tex-display">\begin{align*}
  \|fg\|_{H^s}
  &amp;\lesssim_s \left\|\int |\hat{f}(\xi - \eta)|\,|\hat{g}(\eta)|\langle\xi - \eta\rangle^s \,\mathrm{d}\eta\right\|_{L^2_\xi}
   + \left\|\int |\hat{f}(\xi - \eta)|\,|\hat{g}(\eta)|\langle\eta\rangle^s \,\mathrm{d}\eta\right\|_{L^2_\xi} \\
  &amp;= \bigl\|(|\hat{f}|\langle\cdot\rangle^s) * |\hat{g}|\bigr\|_2
   + \bigl\||\hat{f}| * (\langle\cdot\rangle^s |\hat{g}|)\bigr\|_2 \\
  &amp;\le \bigl\|\hat{f}\langle\xi\rangle^s\bigr\|_2 \cdot \|\hat{g}\|_1
   + \|\hat{f}\|_1 \cdot \bigl\|\langle\xi\rangle^s \hat{g}\bigr\|_2 \\
  &amp;= \|f\|_{H^s}\bigl\|(\hat{g}\langle\xi\rangle^s)\langle\xi\rangle^{-s}\bigr\|_{L^1}
   + \bigl\|(\hat{f}\langle\xi\rangle^s)\langle\xi\rangle^{-s}\bigr\|_{L^1}\|g\|_{H^s} \\
  &amp;\lesssim_{s,d} \|f\|_{H^s}\|g\|_{H^s} \qquad\text{（用 Cauchy--Schwarz）}.
\end{align*}</span></p>
<p><strong>注（Rmk）</strong>对一般的 <span class="tex-math">s \ge 0</span>，<span class="tex-math">f, g \in H^s \cap L^\infty</span>，成立 Moser 不等式： <span class="tex-math tex-display">\|fg\|_{H^s} \lesssim_{s,d} \|f\|_{H^s}\|g\|_\infty + \|f\|_\infty\|g\|_{H^s}.</span> <span class="tex-math">s &gt; \dfrac{d}{2}</span> 时，由命题 2.4.2 也可推出命题 2.4.3。但 Moser 不等式要用 Littlewood–Paley 证明，此处暂时不讲。</p>
<p><strong>推论 2.4.3</strong>若 <span class="tex-math">s &gt; k + \dfrac{d}{2}</span>，则 <span class="tex-math">H^s \hookrightarrow C_0^k</span>。从而若 <span class="tex-math">f \in \bigcap_{s \in \mathbb{R}} H^s</span>，则 <span class="tex-math">f \in C^\infty</span>。</p>
<p><strong>证明：</strong> <span class="tex-math">H^s \hookrightarrow C_0^k</span> 同命题 2.4.2。后一半：显见。</p>
<p>至此，我们只知道了 <span class="tex-math">s</span> 很大（<span class="tex-math">s &gt; \dfrac{d}{2}</span>）时的 Sobolev 嵌入。对一般的 <span class="tex-math">s \in \mathbb{R}</span>，<span class="tex-math">H^s</span> 能否嵌入某些常见函数空间呢？（例如 <span class="tex-math">L^p</span>）。此时，我们需要借助齐次 Sobolev 空间来回答此问题：</p>
<p><strong>定义</strong> <span class="tex-math tex-display">\dot{H}^s(\mathbb{R}^d) = \bigl\{f \in \mathcal{S}_h'(\mathbb{R}^d) \bigm| |\xi|^s \hat{f} \in L^2(\mathbb{R}^d)\bigr\},</span> 其中 <span class="tex-math tex-display">\mathcal{S}_h'(\mathbb{R}^d)
  = \bigl\{f \in \mathcal{S}'(\mathbb{R}^d) \bigm| \forall\text{ 多项式 } P,\ (P(\partial)\hat{f})(0) = 0\bigr\}
  \cong \mathcal{S}' / \mathcal{P}</span> （<span class="tex-math">\mathcal{P}</span> 为全体多项式；相当于抹去了支于原点处的一堆 <span class="tex-math">\delta</span>）。</p>
<p><strong>注（Rmk）</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">f \in \mathcal{S}'(\mathbb{R}^d)</span>，且 <span class="tex-math">\hat{f}(\xi)</span> 在 <span class="tex-math">0</span> 附近可积，则 <span class="tex-math">f \in \mathcal{S}_h'(\mathbb{R}^d)</span>。所以，按这一条理解 <span class="tex-math">\mathcal{S}_h'</span> 也行——因为 <span class="tex-math">f \in \mathcal{S}'</span> 是否在 <span class="tex-math">\mathcal{S}_h'</span> 中，取决于低频（<span class="tex-math">\xi \approx 0</span>）部分的行为。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>非零常数 <span class="tex-math">\notin \mathcal{S}_h'(\mathbb{R}^d)</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\dot{H}^s</span> 刻画的是“第 <span class="tex-math">s</span> 阶导数 <span class="tex-math">\in L^2</span>”。</p>
</dd>
</dl>
<p>更多的细节，请移步 Bahouri 等人所著的 <em>Fourier Analysis and Nonlinear PDE</em> 一书。我们下面讨论 <span class="tex-math">\dot{H}^s</span> 的 Sobolev 嵌入，在这前，我们有几点要尤其注意！</p>
<p><strong>注意（Warning!）</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\dot{H}^s</span> 是 Hilbert 空间 <span class="tex-math">\Longleftrightarrow s &lt; \dfrac{d}{2}</span>。<span class="tex-math">s \ge \dfrac{d}{2}</span> 的反例见上面那书 26 页。</p>
<p>不过：<span class="tex-math">s &gt; \dfrac{d}{2}</span> 的情况，我们已经对 <span class="tex-math">H^s</span> 做出来了，所以不是很害怕！对一般的 <span class="tex-math">s</span>， <span class="tex-math tex-display">|\mkern-1.5mu|\mkern-1.5mu| u |\mkern-1.5mu|\mkern-1.5mu|_{\dot{H}^s}
    := \|\hat{u}\|_{L^1(B(0, 1))} + \|u\|_{\dot{H}^s}</span> 可使 <span class="tex-math">(\dot{H}^s, |\mkern-1.5mu|\mkern-1.5mu|\cdot|\mkern-1.5mu|\mkern-1.5mu|)</span> 成为 Banach 空间，但并不再是 Hilbert 空间，与 <span class="tex-math">\|\cdot\|_{\dot{H}^s}</span> 范数也不等价。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\mathcal{S}_h'(\mathbb{R}^d)</span> 依弱 <span class="tex-math">*</span> 拓扑<strong>不是</strong> <span class="tex-math">\mathcal{S}'(\mathbb{R}^d)</span> 的闭子空间。</p>
</dd>
</dl>
<p>下面证明：</p>
<p><strong>定理 2.4.2（Hardy–Littlewood–Sobolev 不等式）</strong> 设 <span class="tex-math">f \in L^p(\mathbb{R}^d)</span>，<span class="tex-math">0 &lt; \nu &lt; d</span>，<span class="tex-math">1 &lt; p &lt; q &lt; \infty</span>，<span class="tex-math">1 + \dfrac{1}{q} = \dfrac{1}{p} + \dfrac{\nu}{d}</span>，则 <span class="tex-math tex-display">\bigl\||\cdot|^{-\nu} * f\bigr\|_{L^q(\mathbb{R}^d)} \lesssim_{p,q,d} \|f\|_{L^p(\mathbb{R}^d)}.</span></p>
<p>若在 H-L-S 不等式中令 <span class="tex-math">s = d - \nu</span>，<span class="tex-math">p = 2</span>，则 <span class="tex-math tex-display">\frac{1}{q} + 1 = \frac{1}{2} + \frac{\nu}{d} = \frac{3}{2} - \frac{s}{d}
  \Longrightarrow \frac{1}{q} = \frac{1}{2} - \frac{s}{d} = \frac{d - 2s}{2d}
  \Longrightarrow q = \frac{2d}{d - 2s},</span> 记此指标为 <span class="tex-math">2^*</span>。代回 H-L-S 不等式为： <span class="tex-math tex-display">\bigl\||\cdot|^{s-d} * f\bigr\|_{2^*} \lesssim_{s,d} \|f\|_{L^2}.</span> Recall：<span class="tex-math">|\cdot|^{-\alpha}</span> 的 Fourier 变换为 <span class="tex-math">|\cdot|^{\alpha - d}</span>。由此 <span class="tex-math tex-display">\bigl\|(|\xi|^{-s}\hat{f})^\vee\bigr\|_{2^*} \lesssim_{s,d} \|\hat{f}\|_{L^2}.</span> 令 <span class="tex-math">f = \partial^s \phi</span><a href="#fn18" class="footnote-ref" id="fnref18" role="doc-noteref"><sup>18</sup></a>，则 <span class="tex-math tex-display">\|\phi\|_{2^*} \lesssim_{s,d} \bigl\||\xi|^s \hat{\phi}\bigr\|_2 = \|\phi\|_{\dot{H}^s}.</span> 所以，作为推论：</p>
<p><strong>定理 2.4.3（Gagliardo–Nirenberg–Sobolev）</strong> <span class="tex-math tex-display">\dot{H}^s(\mathbb{R}^d) \hookrightarrow L^{2^*}(\mathbb{R}^d)
  \qquad\text{with}\quad \|\phi\|_{2^*} \lesssim_{s,d} \|\phi\|_{\dot{H}^s}.</span></p>
<p><strong>推论 2.4.4</strong>由对偶知：当 <span class="tex-math">1 &lt; p &lt; 2</span> 时， <span class="tex-math tex-display">L^p(\mathbb{R}^d) \hookrightarrow \dot{H}^s(\mathbb{R}^d), \qquad s = \left(\frac{1}{2} - \frac{1}{p}\right)d &lt; 0.</span> <span class="tex-math">\square</span></p>
<p>于是现在只用证明 HLS 不等式，该不等式有多种证法，在此我们采用极大函数法。</p>
<p><strong>定理 2.4.2（HLS 不等式）的证明：</strong> <span class="tex-math tex-display">(|\cdot|^{-\nu} * f)(x)
  = \int f(x - y)\frac{1}{|y|^\nu}\,\mathrm{d}y
  = \underbrace{\int_{|y| &gt; R} f(x - y)\frac{1}{|y|^\nu}\,\mathrm{d}y}_{I_1}
  + \underbrace{\int_{|y| \le R} f(x - y)\frac{1}{|y|^\nu}\,\mathrm{d}y}_{I_2}.</span> <span class="tex-math">R</span> 目前待定，<span class="tex-math">R</span> 可以与 <span class="tex-math">x</span> 有关（注意上面只是对 <span class="tex-math">y</span> 积分而已）。</p>
<p>对 <span class="tex-math">I_1</span><a href="#fn19" class="footnote-ref" id="fnref19" role="doc-noteref"><sup>19</sup></a>： <span class="tex-math tex-display">\begin{align*}
  |I_1|
  &amp;\le \|f(x - y)\|_{L^p_y} \cdot \bigl\||y|^{-\nu}\chi_{\{|y| &gt; R\}}\bigr\|_{L^{p'}_y} \\
  &amp;= \|f\|_p \left(\int_{|y| &gt; R} \frac{1}{|y|^{p'\nu}}\,\mathrm{d}y\right)^{\frac{1}{p'}}.
\end{align*}</span> 而 <span class="tex-math">\dfrac{1}{p'} = \dfrac{\nu}{d} - \dfrac{1}{q} \Longrightarrow p'\nu = d\left(1 + \dfrac{p'}{q}\right) &gt; d</span>，故 <span class="tex-math tex-display">\text{上式} \lesssim_{p,q,d} R^{-\frac{d}{q}}\|f\|_p.</span></p>
<p>对 <span class="tex-math">I_2</span>：关键是消灭 <span class="tex-math">y \approx 0</span> 时的奇异性，我们对积分区间作二进分解，该技巧我们在证逼近恒等的逐点收敛时也用过： <span class="tex-math tex-display">\begin{align*}
  |I_2|
  &amp;\le \sum_{j=0}^\infty \int_{2^{-(j+1)}R \le |y| \le 2^{-j}R} |f(x - y)|\frac{\,\mathrm{d}y}{|y|^\nu} \\
  &amp;\le \sum_{j=0}^\infty \bigl(2^{-(j+1)}R\bigr)^{-\nu} \int_{2^{-(j+1)}R \le |y| \le 2^{-j}R} |f(x - y)|\,\mathrm{d}y \\
  &amp;\le \sum_{j=0}^\infty 2^{(j+1)\nu} R^{-\nu} \int_{|y| \le 2^{-j}R} \frac{|f(x - y)|}{(2^{-j}R)^d}\,\mathrm{d}y \cdot (2^{-j}R)^d
   \qquad\text{（这步强行构造极大函数）} \\
  &amp;\le \sum_{j=0}^\infty 2^{\nu - jd + j\nu} R^{d - \nu} Mf(x)
   \overset{\nu &lt; d}{=} C_{p,q,d} R^{d - \nu} Mf(x).
\end{align*}</span> 于是 <span class="tex-math tex-display">|I_1| + |I_2| \lesssim \|f\|_p R^{-\frac{d}{q}} + R^{d - \nu} Mf(x).</span> 取 <span class="tex-math">R = \|f\|_p^{p/d} / Mf(x)^{p/d}</span>（使两项相等），则上式 <span class="tex-math">\lesssim_p \|f\|_p^{1 - \frac{p}{q}}(Mf)^{\frac{p}{q}}</span>。现在， <span class="tex-math tex-display">\begin{align*}
  \bigl\||\cdot|^{-\nu} * f\bigr\|_q
  &amp;\lesssim_p \|f\|_p^{1 - \frac{p}{q}} \bigl\|(Mf)^{\frac{p}{q}}\bigr\|_q \\
  &amp;= \|f\|_p^{1 - \frac{p}{q}}\|Mf\|_p^{p/q}
   \overset{\text{极大函数 } L^p \text{ 有界性}}{\lesssim} \|f\|_p^{1 - \frac{p}{q}}\|f\|_p^{p/q} \\
  &amp;= \|f\|_p.
\end{align*}</span></p>
<p>而 <span class="tex-math">\|u\|_{\dot{H}^s} \le \|u\|_{H^s}</span>，所以 <span class="tex-math">\|u\|_{L^{2^*}} \lesssim \|u\|_{H^s}</span> 也对<a href="#fn20" class="footnote-ref" id="fnref20" role="doc-noteref"><sup>20</sup></a>（补到前面去）。</p>
<p><strong>旁注</strong>再提一句：<span class="tex-math">H^{\frac{d}{2}} \hookrightarrow \mathrm{Orlicz}</span>（Moser–Trudinger 不等式）。</p>
<p>若你学过 Evans 的 PDE，那么你应该了解紧嵌入，即 <span class="tex-math">W^{k,p}(U) \hookrightarrow\!\!\hookrightarrow L^q(U)</span>，<span class="tex-math">1 \le q &lt; \dfrac{dp}{d - kp}</span><a href="#fn21" class="footnote-ref" id="fnref21" role="doc-noteref"><sup>21</sup></a>。但那要求 <span class="tex-math">U</span> 有界。现在我们的 <span class="tex-math">U = \mathbb{R}^d</span>，这样的紧嵌入不再成立，因为我们可以通过平移到无穷远破坏掉紧性：</p>
<p>设 <span class="tex-math">f \in H^s(\mathbb{R}^d)</span>，<span class="tex-math">f_n(x) := f(x + n e_1)</span>，则 <span class="tex-math">f_n \rightharpoonup 0 \text{ in } H^s</span>。若 <span class="tex-math">H^s \hookrightarrow\!\!\hookrightarrow L^q</span>，则 <span class="tex-math">\|f_n\|_{L^q} \to 0</span>，这不可能，因 <span class="tex-math">\|f_n\|_q = \|f\|_q</span>。</p>
<p><span class="tex-math">H^s(\mathbb{R}^d)</span> 的紧嵌入可由乘一个 Schwartz 函数完成。</p>
<p><strong>定理 2.4.4（Rellich）</strong>设 <span class="tex-math">t &lt; s</span>，乘一个 Schwartz 函数是 <span class="tex-math">H^s \to H^t</span> 的紧算子。</p>
<p><strong>证明：</strong> 设 <span class="tex-math">\varphi \in \mathcal{S}</span>，要证的是：<span class="tex-math">\forall</span> 满足 <span class="tex-math">\sup_n \|u_n\|_{H^s} \le 1</span> 的 <span class="tex-math">H^s</span> 函数列 <span class="tex-math">\{u_n\}</span>，存在子列 <span class="tex-math">\{u_{n_k}\}</span> s.t. <span class="tex-math">\{\varphi u_{n_k}\}</span> 在 <span class="tex-math">H^t(\mathbb{R}^d)</span> 中收敛。</p>
<p>由 <span class="tex-math">H^s</span> 自反知，<span class="tex-math">\exists</span> 子列（仍记作 <span class="tex-math">u_n</span>），<span class="tex-math">u_n \rightharpoonup u \text{ in } H^s(\mathbb{R}^d)</span>，<span class="tex-math">\|u\|_{H^s} \le \liminf_{n\to\infty}\|u_n\|_{H^s} \le 1</span>。令 <span class="tex-math">v_n = u_n - u</span>，我们证明 <span class="tex-math">\sup_n \|\varphi v_n\|_{H^s} \le C</span>，这依赖于如下断言：</p>
<p><strong>引理 2.4.3</strong>乘一个 Schwartz 函数是 <span class="tex-math">H^s</span> 到自己的连续映射。</p>
<p>暂时承认引理 2.4.3，从而 <span class="tex-math">\sup_n \|\varphi v_n\|_{H^s} \le C</span>，下面要证 <span class="tex-math">\|\varphi v_n\|_{H^t} \to 0</span>。</p>
<p>直接计算：<span class="tex-math">\forall R &gt; 0</span> 有<a href="#fn22" class="footnote-ref" id="fnref22" role="doc-noteref"><sup>22</sup></a> <span class="tex-math tex-display">\begin{align*}
  \int \langle\xi\rangle^{2t} |\widehat{\varphi v_n}(\xi)|^2 \,\mathrm{d}\xi
  &amp;\le \int_{|\xi| \le R} (1 + |\xi|^2)^t |\widehat{\varphi v_n}(\xi)|^2 \,\mathrm{d}\xi \\
  &amp;\quad + \int_{|\xi| &gt; R} (1 + |\xi|^2)^{t - s}\underbrace{(1 + |\xi|^2)^s |\widehat{\varphi v_n}(\xi)|^2 \,\mathrm{d}\xi}_{H^s\text{ norm}} \\
  &amp;\le \int_{|\xi| \le R} (1 + |\xi|^2)^t |\widehat{\varphi v_n}(\xi)|^2 \,\mathrm{d}\xi
   + \frac{\|\varphi v_n\|_{H^s}^2}{(1 + R^2)^{s - t}}.
\end{align*}</span> 由 <span class="tex-math">\{\|\varphi v_n\|_{H^s}\}</span> 一致有界，<span class="tex-math">\therefore \forall \varepsilon&gt; 0</span>，<span class="tex-math">\exists R &gt; 0</span>，s.t. <span class="tex-math tex-display">\frac{1}{(1 + R^2)^{s - t}}\|\varphi v_n\|_{H^s}^2 &lt; \varepsilon.</span></p>
<p>下面对 <span class="tex-math">\displaystyle\int_{|\xi| \le R}</span> 估计，关键是拆掉 <span class="tex-math">\widehat{\varphi v_n}(\xi)</span>： <span class="tex-math tex-display">\widehat{\varphi v_n}(\xi)
  = \int \hat{\varphi}(\xi - \eta)\hat{v}_n(\eta)\,\mathrm{d}\eta
  = \int \langle\eta\rangle^{2s}\langle\eta\rangle^{-2s}\hat{\varphi}(\xi - \eta)\hat{v}_n(\eta)\,\mathrm{d}\eta.</span> 令 <span class="tex-math">\psi_\xi(\eta) = \bigl(\langle\eta\rangle^{-2s}\hat{\varphi}(\xi - \eta)\bigr)^\vee</span>，则上式 <span class="tex-math tex-display">= \int \langle\eta\rangle^{2s}\widehat{\psi_\xi}(\eta)\hat{v}_n(\eta)\,\mathrm{d}\eta
  = \langle\psi_\xi, v_n\rangle_{H^s}.</span> 由 <span class="tex-math">v_n \rightharpoonup 0 \text{ in } H^s(\mathbb{R}^d)</span>，<span class="tex-math">\therefore \forall \xi \in \mathbb{R}^d</span>，上式 <span class="tex-math">\to 0</span>，i.e. <span class="tex-math">\widehat{\varphi v_n}(\xi) \to 0</span>，<span class="tex-math">\forall \xi \in \mathbb{R}^d</span> as <span class="tex-math">n \to \infty</span>。</p>
<p>下面断言： <span class="tex-math tex-display">\sup_{\substack{|\xi| \le R \\ n \in \mathbb{Z}_+}} |\widehat{\varphi v_n}(\xi)| \le M &lt; \infty.</span> 若断言成立，则对 <span class="tex-math">\displaystyle\lim_{n\to\infty}\int_{|\xi| \le R}</span> 用控制收敛定理即可。</p>
<p>断言证明如下： <span class="tex-math tex-display">|\widehat{\varphi v_n}(\xi)|
  \le \|v_n\|_{H^s}\left(\int \langle\eta\rangle^{-2s}|\hat{\varphi}(\xi - \eta)|^2 \,\mathrm{d}\eta\right)^{\frac{1}{2}}.</span> 由 <span class="tex-math">\hat{\varphi} \in \mathcal{S}</span> 知，<span class="tex-math">|\hat{\varphi}(\xi - \eta)| \lesssim \dfrac{1}{(1 + |\xi - \eta|^2)^{\frac{d}{2} + |s| + 1}}</span>。代回去<a href="#fn23" class="footnote-ref" id="fnref23" role="doc-noteref"><sup>23</sup></a>： <span class="tex-math tex-display">\begin{align*}
  |\widehat{\varphi v_n}(\xi)|^2
  &amp;\lesssim \int_{|\eta| \le 2R} \langle\eta\rangle^{-2s}|\hat{\varphi}(\xi - \eta)|^2 \,\mathrm{d}\eta
   + \int_{|\eta| &gt; 2R} \langle\eta\rangle^{-2s}|\hat{\varphi}(\xi - \eta)|^2 \,\mathrm{d}\eta \\
  &amp;\lesssim \int_{|\eta| \le 2R} \langle\eta\rangle^{2|s|}\,\mathrm{d}\eta
   + \int_{|\eta| \ge 2R} \langle\eta\rangle^{2|s|}(1 + |\xi - \eta|^2)^{-\frac{d}{2} - |s| - 1}\,\mathrm{d}\eta.
\end{align*}</span> 这时注意， <span class="tex-math tex-display">\left.\begin{array}{l}
    |\xi| \le R, \\
    |\eta| \ge 2R
  \end{array}\right\}
  \Longrightarrow |\xi - \eta| \ge \frac{|\eta|}{2}.</span> <span class="tex-math">\therefore</span> 上式 <span class="tex-math tex-display">\lesssim (1 + R^2)^{|s| + \frac{d}{2}} + \int \langle\eta\rangle^{-d - 2}\,\mathrm{d}\eta.</span> 取 <span class="tex-math">R = 1</span>，上式 <span class="tex-math">\lesssim 1 \Longrightarrow</span> 断言成立，定理证毕！<a href="#fn24" class="footnote-ref" id="fnref24" role="doc-noteref"><sup>24</sup></a></p>
<p>余下还差引理 2.4.3 的证明：</p>
<p><strong>引理 2.4.3 的证明：</strong> <span class="tex-math">\widehat{\varphi u} = \hat{\varphi} * \hat{u}</span>。令 <span class="tex-math tex-display">U_s(\xi) = \langle\xi\rangle^s \int_{\mathbb{R}^d} |\hat{\varphi}(\xi - \eta)|\cdot|\hat{u}(\eta)|\,\mathrm{d}\eta.</span> 由于<a href="#fn25" class="footnote-ref" id="fnref25" role="doc-noteref"><sup>25</sup></a> <span class="tex-math tex-display">\langle\xi\rangle^s
  \le \bigl(1 + 2(|\xi - \eta|^2 + |\eta|^2)\bigr)^{s/2}
  \le 2^{s/2}\langle\xi - \eta\rangle^s\langle\eta\rangle^s,</span> 故 <span class="tex-math tex-display">\begin{align*}
  |U_s(\xi)|
  &amp;\le 2^{\frac{|s|}{2}}\int_{\mathbb{R}^d} \langle\xi - \eta\rangle^s |\hat{\varphi}(\xi - \eta)|\langle\eta\rangle^s |\hat{u}(\eta)|\,\mathrm{d}\eta \\
  &amp;= 2^{\frac{|s|}{2}}\bigl(\langle\cdot\rangle^s |\hat{\varphi}|\bigr) * \bigl(\langle\cdot\rangle^s |\hat{u}|\bigr).
\end{align*}</span> 由 Young 不等式， <span class="tex-math tex-display">\begin{align*}
  \|U_s(\xi)\|_{L^2}
  &amp;\lesssim 2^{\frac{|s|}{2}}\bigl\|\langle\cdot\rangle^s |\hat{u}|\bigr\|_{L^2}\cdot \bigl\|\langle\cdot\rangle^s |\hat{\varphi}|\bigr\|_{L^1} \\
  &amp;\le 2^{|s|/2}\|u\|_{H^s}\underbrace{\bigl\|\langle\cdot\rangle^s \hat{\varphi}\bigr\|_{L^1}}_{\lesssim 1\text{，因 }\varphi \in \mathcal{S}}.
\end{align*}</span></p>
<p>最后我们证明 Sobolev 迹定理。考虑 <span class="tex-math">\mathbb{R}^d</span> 中的 <span class="tex-math">d - 1</span> 维超平面 <span class="tex-math">\{x_1 = 0\}</span>。由于它是 <span class="tex-math">L^d</span>-零测的，我们无法对一个 <span class="tex-math">L^p</span> 函数 <span class="tex-math">u(x_1, x')</span>（<span class="tex-math">x' = (x_2, \dots, x_d)</span>，下同）定义它在该超平面上的取值，i.e. <span class="tex-math">\gamma u(x') := u(0, x')</span> 并不良定。但迹定理告诉我们，我们可以先定义 <span class="tex-math">\gamma : \mathcal{S}(\mathbb{R}^d) \to \mathcal{S}(\mathbb{R}^{d-1})</span>，<span class="tex-math">\phi \mapsto \phi(0, x')</span>，再设法连续延拓，延拓的最终结果是 <span class="tex-math">H^s(\mathbb{R}^d) \to H^{s - \frac{1}{2}}(\mathbb{R}^{d-1})</span>，即丢半阶导数。</p>
<div class="center">
<p>注意这个 <span class="tex-math">s</span> 是必须加以限制！</p>
</div>
<p><strong>定理 2.4.5（Trace lemma）</strong><span class="tex-math">\boxed{s &gt; \tfrac{1}{2}}</span>，则 <span class="tex-math tex-display">\gamma : \begin{cases}
    \mathcal{S}(\mathbb{R}^d) \longrightarrow \mathcal{S}(\mathbb{R}^{d-1}), \\
    \phi \longmapsto \gamma\phi := \phi(0, x')
  \end{cases}</span> 可以连续延拓到 <span class="tex-math">H^s(\mathbb{R}^d) \to H^{s - \frac{1}{2}}(\mathbb{R}^{d-1})</span>，<u><u>并成为满射</u></u>。</p>
<p><strong>证明：</strong> 先证 <span class="tex-math">\operatorname{Im}\gamma \subseteq H^{s - \frac{1}{2}}(\mathbb{R}^{d-1})</span>。由 <span class="tex-math">\mathcal{S} \overset{\text{dense}}{\hookrightarrow} H^s</span>，故我们要证：<span class="tex-math">\exists C &gt; 0</span>，s.t. <span class="tex-math">\forall \phi \in \mathcal{S}</span>，<span class="tex-math">\|\gamma(\phi)\|_{H^{s - \frac{1}{2}}} \le C\|\phi\|_{H^s}</span>。</p>
<p>注意到 <span class="tex-math tex-display">\begin{align*}
  \phi(0, x')
  &amp;= \int_{\mathbb{R}^d} \mathrm{e}^{2\pi\mathrm{i}x'\cdot\xi'}\hat{\phi}(\xi_1, \xi')\,\mathrm{d}\xi_1\,\mathrm{d}\xi'
   \qquad\text{（$x_1 = 0$ 所以 $\mathrm{e}^{\mathrm{i}x_1\xi_1}$ 没了）} \\
  &amp;= \int_{\mathbb{R}^{d-1}} \mathrm{e}^{2\pi\mathrm{i}x'\cdot\xi'}\left(\int_{\mathbb{R}} \hat{\phi}(\xi_1, \xi')\,\mathrm{d}\xi_1\right)\,\mathrm{d}\xi' \\
  \Longrightarrow \widehat{\gamma\phi}(\xi')
  &amp;= \int_{\mathbb{R}} \hat{\phi}(\xi_1, \xi')\,\mathrm{d}\xi_1 \\
  \Longrightarrow |\widehat{\gamma\phi}(\xi')|^2
  &amp;\le \int_{\mathbb{R}} (1 + \xi_1^2 + |\xi'|^2)^{-s}\,\mathrm{d}\xi_1 \cdot \int_{\mathbb{R}} |\hat{\phi}(\xi)|^2(1 + |\xi|^2)^s \,\mathrm{d}\xi_1.
\end{align*}</span> <span class="tex-math">*</span> <span class="tex-math">s &gt; \dfrac{1}{2}</span> 保证了第一个积分有限，直接计算有 <span class="tex-math tex-display">\int (1 + \xi_1^2 + |\xi'|^2)^{-s}\,\mathrm{d}\xi_1 = C_s(1 + |\xi'|^2)^{-s + \frac{1}{2}},
  \qquad C_s = \int (1 + \lambda^2)^{-s}\,\mathrm{d}\lambda.</span> <span class="tex-math">\Longrightarrow \|\gamma(\phi)\|_{H^{s - \frac{1}{2}}}^2 \lesssim_s \|\phi\|_{H^s}^2</span>。</p>
<p>再证满射，我们希望找到 <span class="tex-math">\gamma</span> 的“逆”，i.e. <span class="tex-math">R : H^{s - \frac{1}{2}}(\mathbb{R}^{d-1}) \to H^s(\mathbb{R}^d)</span>，s.t. <span class="tex-math tex-display">\gamma R v = v, \quad \forall v \in \mathcal{S}(\mathbb{R}^{d-1}),
  \qquad \|R v\|_{H^s(\mathbb{R}^d)} \lesssim \|v\|_{H^{s - \frac{1}{2}}(\mathbb{R}^{d-1})}.</span> 设 <span class="tex-math">\rho \in C_0^\infty(\mathbb{R})</span>，<span class="tex-math">\rho(0) = 1</span>。定义 <span class="tex-math tex-display">Rv(x) := \int_{\mathbb{R}^{d-1}} \mathrm{e}^{2\pi\mathrm{i}x'\cdot\xi'}\rho(x_1\langle\xi'\rangle)\hat{v}(\xi')\,\mathrm{d}\xi'.</span> 则<a href="#fn26" class="footnote-ref" id="fnref26" role="doc-noteref"><sup>26</sup></a> <span class="tex-math tex-display">\widehat{Rv}(\xi)
  = \int \mathrm{e}^{-2\pi\mathrm{i}t\xi_1}\rho(t\langle\xi'\rangle)\hat{v}(\xi')\,\mathrm{d}t
  = \langle\xi'\rangle^{-1}\hat{\rho}\!\left(\frac{\xi_1}{\langle\xi'\rangle}\right)\hat{v}(\xi').</span> 于是<a href="#fn27" class="footnote-ref" id="fnref27" role="doc-noteref"><sup>27</sup></a> <span class="tex-math tex-display">\begin{align*}
  \|Rv\|_{H^s}^2
  &amp;= \int_{\mathbb{R}^d} (1 + |\xi_1|^2 + |\xi'|^2)^s \langle\xi'\rangle^{-2}
     \left|\hat{\rho}\!\left(\frac{\xi_1}{\langle\xi'\rangle}\right)\right|^2 |\hat{v}(\xi')|^2 \,\mathrm{d}\xi \\
  &amp;\lesssim \int_{\mathbb{R}^d} \left(1 + \left(\frac{|\xi_1|}{\langle\xi'\rangle}\right)^2\right)^s
     \langle\xi'\rangle^{2s - 2}
     \left|\hat{\rho}\!\left(\frac{\xi_1}{\langle\xi'\rangle}\right)\right|^2 |\hat{v}(\xi')|^2 \,\mathrm{d}\xi \\
  &amp;= \int_{\mathbb{R}^{d-1}} \left(\int_{\mathbb{R}} \left(1 + \left(\frac{|\xi_1|}{\langle\xi'\rangle}\right)^2\right)^s
     \left|\hat{\rho}\!\left(\frac{\xi_1}{\langle\xi'\rangle}\right)\right|^2 \langle\xi'\rangle^{-1}\,\mathrm{d}\xi_1\right)
     \langle\xi'\rangle^{2s - 1}|\hat{v}(\xi')|^2 \,\mathrm{d}\xi'.
\end{align*}</span> 由 <span class="tex-math">\hat{\rho} \in \mathcal{S}</span> 知， <span class="tex-math tex-display">\left(1 + \left(\frac{|\xi_1|}{\langle\xi'\rangle}\right)^2\right)^s
  \left|\hat{\rho}\!\left(\frac{\xi_1}{\langle\xi'\rangle}\right)\right|^2
  \lesssim_N \left(1 + \left(\frac{|\xi_1|}{\langle\xi'\rangle}\right)^2\right)^{s - N}
  \qquad\text{（$N$ 充分大）}.</span> 代入上式 <span class="tex-math">\lesssim_N \|v\|_{H^{s - \frac{1}{2}}}^2</span>，且 <span class="tex-math">\gamma R v = v</span> 显见。证毕。</p>
</div>

### 第一型震荡积分（支撑曲面上的 Fourier 变换）

<div class="exam-body" v-pre>
<p>下面我们对“震荡积分”这一调和分析中最重要、最困难、也至今仍在发展的分支作一个入门介绍。震荡积分在色散方程，流体方程，以及数论的格点估计问题中十分重要，同时，至今仍未完全解决的调和分析四大猜想（限制性估计，Bochner–Riesz，局部光滑性，Kakeya 猜想）也都围绕震荡积分展开。</p>
<p>首先看一个例子，考虑 <span class="tex-math">\mathbb{R}^d</span> 上的 Schrödinger 方程， <span class="tex-math tex-display">\begin{cases}
  \mathrm{i}\partial_t \psi + \Delta\psi = 0, \\
  \psi(0) = \psi_0 \in \mathcal{S}(\mathbb{R}^d).
\end{cases}</span> 由 Fourier 变换可得：<span class="tex-math">\widehat{\psi}(\xi, t) = \mathrm{e}^{-4\mathrm{i}t\pi^2 |\xi|^2}\widehat{\psi}_0(\xi)</span>， <span class="tex-math tex-display">\implies \psi(x, t) = \int_{\mathbb{R}^d} \mathrm{e}^{2\pi\mathrm{i}x \cdot \xi} \mathrm{e}^{-4\mathrm{i}t\pi^2 |\xi|^2} \widehat{\psi}_0(\xi)\,\mathrm{d}\xi.</span> 现在，对上式右边的积分式，我们按如下方式看待：</p>
<p>令 <span class="tex-math">P = \{(\xi, -2\pi|\xi|^2) \mid \xi \in \mathbb{R}^d\} \subseteq \mathbb{R}^{d+1}</span>，定义 <span class="tex-math">P</span> 上的测度 <span class="tex-math">\mu(\,\mathrm{d}\xi, \,\mathrm{d}\tau) = \widehat{\psi}_0(\xi)\,\mathrm{d}\xi</span>。由于对任何连续函数 <span class="tex-math">F</span> 均有 <span class="tex-math tex-display">\int_{\mathbb{R}^{d+1}} F(\xi, \tau)\,\mu(\,\mathrm{d}\xi, \,\mathrm{d}\tau) = \int_{\mathbb{R}^d} F(\xi, -2\pi|\xi|^2)\,\widehat{\psi}_0(\xi)\,\mathrm{d}\xi,</span> 所以解可以写作 <span class="tex-math tex-display">\psi(x, t) = \int_{\mathbb{R}^{d+1}} \mathrm{e}^{2\pi\mathrm{i}(x \cdot \xi + t\tau)}\,\mu(\,\mathrm{d}\xi, \,\mathrm{d}\tau).</span> 换句话说，我们现在将 Schrödinger 方程的解写成了一个支撑在曲面 <span class="tex-math">P</span> 上的测度 <span class="tex-math">\mu</span> 的反 Fourier 变换。因此（本质上），要了解方程解的基本性质，就化为了研究支撑曲面上的测度的 Fourier 变换的性质，尤其是衰减性。</p>
<p><strong>习题</strong> 证明：上述 Schrödinger 方程解有衰减估计 <span class="tex-math tex-display">\|\psi(t)\|_{L^\infty} \lesssim_d t^{-\frac{d}{2}} \|\psi_0\|_{L^1}.</span></p>
<p>现在我们设 <span class="tex-math">S \subset \mathbb{R}^d</span> 是超曲面（i.e. <span class="tex-math">\dim S = d - 1</span>），<span class="tex-math">S</span> 的 Gauss 曲率（主曲率之积）非零，<span class="tex-math">\,\mathrm{d}\sigma</span> 是 <span class="tex-math">S</span> 上的 Lebesgue 测度。设 <span class="tex-math">\beta(x) \in C_c^\infty(\mathbb{R}^d)</span>，<span class="tex-math">\,\mathrm{d}\mu(x) := \beta(x)\,\mathrm{d}\sigma(x)</span>， <span class="tex-math tex-display">\implies \widehat{\mathrm{d}\mu}(\xi) = \int_S \mathrm{e}^{-2\pi\mathrm{i}x \cdot \xi}\,\mathrm{d}\mu(x).</span> 我们最终目的是证明： <span class="tex-math tex-display">\left|\widehat{\mathrm{d}\mu}(\xi)\right| \lesssim \langle\xi\rangle^{-\frac{d-1}{2}}.</span></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><strong>Gauss 曲率非零有什么用？</strong></p>
<p>考虑 <span class="tex-math">S</span> 是 <span class="tex-math">\mathbb{R}^d</span> 中的超平面，此时不妨 <span class="tex-math">S = \{x_d = 0\}</span>，<span class="tex-math">x' = (x_1, \dots, x_{d-1})</span>。则 <span class="tex-math">\forall\phi \in \mathcal{S}(\mathbb{R}^{d-1})</span>， <span class="tex-math tex-display">\widehat{\phi\,\mathrm{d}\sigma}(\xi) = \int_{\mathbb{R}^{d-1}} \mathrm{e}^{-2\pi\mathrm{i}x' \cdot \xi'} \phi(x')\,\mathrm{d}x'.</span> 这是一个 Schwartz 函数，但并不依赖于 <span class="tex-math">\xi_d</span>，从而沿 <span class="tex-math">\xi_d</span> 方向无任何衰减。i.e. 在超平面一点处，<span class="tex-math">\widehat{\mathrm{d}\mu}</span> 在该点（关于平面的）法向无衰减 <span class="tex-math">\implies</span> 做不出衰减估计。</p>
</dd>
</dl>
<p>局部来看，我们可将超曲面 <span class="tex-math">S</span> 参数化。我们不妨设 <span class="tex-math">S</span> 过原点，且 <span class="tex-math">S</span> 在原点处的切超平面为 <span class="tex-math">\{x_d = 0\}</span>。则在原点附近 <span class="tex-math">S</span> 可以表示成 <span class="tex-math">x_d = \phi(x_1, \dots, x_{d-1})</span>，<span class="tex-math">\phi \in C_c^\infty(\mathbb{R}^{d-1})</span>，满足 <span class="tex-math tex-display">\phi(0) = \nabla\phi(0) = 0.</span> 对 <span class="tex-math">(d-1)\times(d-1)</span> 方阵 <span class="tex-math">\left(\dfrac{\partial^2\phi}{\partial x_j \partial x_k}\right)(x_0)</span>，其特征值 <span class="tex-math">\lambda_1, \dots, \lambda_{d-1}</span><a href="#fn28" class="footnote-ref" id="fnref28" role="doc-noteref"><sup>28</sup></a>称作 <span class="tex-math">S</span> 在 <span class="tex-math">x_0</span> 处的主曲率，其乘积（Gaussian curvature）为 <span class="tex-math tex-display">K = \det\left(\frac{\partial^2\phi}{\partial x_j \partial x_k}\right)(x_0).</span></p>
<p>所以，我们要研究的积分化作（此处 <span class="tex-math">2\pi</span> 扔了无所谓） <span class="tex-math tex-display">\widehat{\mathrm{d}\mu}(\xi) = \int_{\mathbb{R}^{d-1}} \mathrm{e}^{\mathrm{i}\lambda\Phi(x', \eta)} a(x')\,\mathrm{d}x' \qquad \text{for some real-valued } a(x') \in C_0^\infty(\mathbb{R}^{d-1}),</span> 其中 <span class="tex-math">\lambda = |\xi| &gt; 0</span>，<span class="tex-math">\xi = \lambda\eta</span>，<span class="tex-math">\eta</span> 为 <span class="tex-math">\mathbb{R}^d</span> 中的单位向量，相函数为<a href="#fn29" class="footnote-ref" id="fnref29" role="doc-noteref"><sup>29</sup></a> <span class="tex-math tex-display">\Phi(x', \eta) = x_1\eta_1 + \dots + x_{d-1}\eta_{d-1} + \phi(x_1, \dots, x_{d-1})\eta_d,</span> 且满足 <span class="tex-math tex-display">\phi(0) = \nabla\phi(0) = 0, \qquad \det\left(\frac{\partial^2\phi}{\partial x_j \partial x_k}\right)(0) \neq 0.</span></p>
<p>该积分的估计分作两部分：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\eta</span> 充分接近 <span class="tex-math">\eta_N = (0, \dots, 0, 1)</span>，or <span class="tex-math">\eta_S = (0, \dots, 0, -1)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\eta</span> 不在 <span class="tex-math">\eta_N, \eta_S</span> 的小邻域内。</p>
</dd>
</dl>
<p>在 (1) 中：<span class="tex-math">\left.\nabla_{x'}\Phi(x', \eta_N)\right|_{x'=0} \equiv 0</span>（因 <span class="tex-math">\eta_N</span> 前 <span class="tex-math">d-1</span> 分量全是 <span class="tex-math">0</span>），且 <span class="tex-math tex-display">\det\left[\frac{\partial^2\Phi}{\partial x_j \partial x_k}\right](0, \eta_N) \neq 0 \qquad \left(\text{相当于是 } \begin{pmatrix} \left(\dfrac{\partial^2\phi}{\partial x_j \partial x_k}\right) &amp; 0 \\ 0 &amp; \partial_{dd}\Phi \end{pmatrix}\right),</span> 这来自于 Gauss 曲率 <span class="tex-math">\neq 0</span> 的假设<a href="#fn30" class="footnote-ref" id="fnref30" role="doc-noteref"><sup>30</sup></a>。从而对 <span class="tex-math">\eta_N</span> 的一个小邻域，必有 <span class="tex-math tex-display">\det\left[\frac{\partial^2\Phi}{\partial x_j \partial x_k}\right](x'(\eta), \eta) \neq 0.</span> 这种情形是：相函数有临界点，且此临界点非退化（二阶导方阵非奇异）。</p>
<p>在 (2) 中： <span class="tex-math tex-display">\nabla_{x'}\Phi(x', \eta) = (\eta_1, \dots, \eta_{d-1}) + \eta_d\nabla\phi(x').</span> 而 <span class="tex-math">(\eta_1^2 + \dots + \eta_{d-1}^2)^{\frac{1}{2}} \ge C &gt; 0</span>，<span class="tex-math">\nabla\phi(x') = O(x')</span> as <span class="tex-math">x' \to 0</span>， <span class="tex-math tex-display">\therefore\quad |\nabla_{x'}\Phi(x', \eta)| \ge C' &gt; 0.</span> 这属于：相函数没有临界点的情况。</p>
<p>现在我们的研究对象可以抽象成 <span class="tex-math tex-display">I(\lambda) = \int_{\mathbb{R}^d} \mathrm{e}^{\mathrm{i}\lambda\Phi(y)} a(\lambda, y)\,\mathrm{d}y,</span> 其中 <span class="tex-math">\Phi(0) = 0</span>，<span class="tex-math">\nabla\Phi(0) = 0</span>，且若 <span class="tex-math">y_0</span> 为 <span class="tex-math">\Phi</span> 的临界点，则 <span class="tex-math">\det\left(\dfrac{\partial^2\Phi}{\partial y_j \partial y_k}\right)(y_0) \neq 0</span>。区分两种情形：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\Phi</span> 无临界点，i.e. <span class="tex-math">|\nabla\Phi| \ge C &gt; 0</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\Phi</span> 有非退化临界点。</p>
</dd>
</dl>
<p>下面我们证明：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>(1) 情况：<span class="tex-math">|I(\lambda)| \lesssim \lambda^{-N}</span>，<span class="tex-math">\forall N \in \mathbb{Z}_+</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>(2) 情况：<span class="tex-math">|I(\lambda)| \lesssim \lambda^{-d/2}</span>。</p>
</dd>
</dl>
<p>若 (1)、(2) 对，那么支撑曲面上的测度的 Fourier 变换有 <span class="tex-math">|\xi|^{-\frac{d-1}{2}}</span> 衰减就得证了。</p>
<p><span class="tex-math">\Phi</span> 没有临界点的情况极其简单，只需不断地分部积分造出 <span class="tex-math">\lambda</span> 的衰减即可。</p>
<p><strong>定理 2.35（Thm 2.5.1, Nonstationary phase）</strong> 令 <span class="tex-math">I(\lambda) = \int_{\mathbb{R}^d} \mathrm{e}^{\mathrm{i}\lambda\Phi(\xi)} a(\xi)\,\mathrm{d}\xi</span>，且 <span class="tex-math">\nabla\Phi \neq 0</span>，则 <span class="tex-math tex-display">|I(\lambda)| \lesssim \lambda^{-N}, \qquad \forall N \in \mathbb{N}^+ \quad \text{as } \lambda \to \infty.</span></p>
<p><strong>证明：</strong> 只用注意到， <span class="tex-math tex-display">\frac{1}{\mathrm{i}\lambda}\frac{\nabla\Phi}{|\nabla\Phi|^2} \cdot \nabla\bigl(\mathrm{e}^{\mathrm{i}\lambda\Phi(\xi)}\bigr) = \mathrm{e}^{\mathrm{i}\lambda\Phi(\xi)}</span> （想象一维的情况：<span class="tex-math">\mathrm{e}^{\mathrm{i}\lambda\Phi(\xi)} = \dfrac{1}{\mathrm{i}\lambda\Phi'(\xi)}\bigl(\mathrm{e}^{\mathrm{i}\lambda\Phi(\xi)}\bigr)'</span>）。</p>
<p>令 <span class="tex-math">L = \dfrac{1}{\mathrm{i}\lambda}\dfrac{\nabla\Phi \cdot \nabla}{|\nabla\Phi|^2}</span>，则可以算出 <span class="tex-math">L^* = \dfrac{\mathrm{i}}{\lambda}\nabla\left(\dfrac{\nabla\Phi}{|\nabla\Phi|^2}\right)</span><a href="#fn31" class="footnote-ref" id="fnref31" role="doc-noteref"><sup>31</sup></a>。因此 <span class="tex-math">\forall N \in \mathbb{Z}_+</span>， <span class="tex-math tex-display">\begin{align*}
|I(\lambda)| = \left|\int_{\mathbb{R}^d} \mathrm{e}^{\mathrm{i}\lambda\Phi(\xi)} a(\xi)\,\mathrm{d}\xi\right|
&amp;= \left|\int_{\mathbb{R}^d} L^N\bigl(\mathrm{e}^{\mathrm{i}\lambda\Phi(\xi)}\bigr) a(\xi)\,\mathrm{d}\xi\right| \\
&amp;= \left|\int_{\mathbb{R}^d} \mathrm{e}^{\mathrm{i}\lambda\Phi(\xi)} (L^*)^N a(\xi)\,\mathrm{d}\xi\right| \\
&amp;\le \int_{\mathbb{R}^d} \left|(L^*)^N a(\xi)\right|\,\mathrm{d}\xi \lesssim \lambda^{-N}.
\end{align*}</span></p>
<p>下面来看有临界点的情况，这种情况下做不到任意多阶衰减是因为分部积分时，在临界点处 <span class="tex-math">\nabla\Phi = 0</span>（分母会出现 <span class="tex-math">0</span>），造成积分没意义。换句话说，我们不能直接对 <span class="tex-math">I(\lambda)</span> 作分部积分，但我们可以把临界点的一个小邻域抠掉，在剩下部分进行分部积分，之后单独处理临界点附近的部分。</p>
<p>我们先看一维震荡积分<a href="#fn32" class="footnote-ref" id="fnref32" role="doc-noteref"><sup>32</sup></a> <span class="tex-math tex-display">I(\lambda) = \int_0^\infty \mathrm{e}^{\mathrm{i}\lambda\Phi(\xi)} a(\lambda, \xi)\,\mathrm{d}\xi,</span> 满足 <span class="tex-math">\Phi(0) = \Phi'(0) = 0</span>，<span class="tex-math">\Phi'(\xi) \neq 0</span> on <span class="tex-math">\operatorname{Spt}_\xi a(\lambda, \cdot)\setminus\{0\}</span>，<span class="tex-math">\Phi''(0) \neq 0</span>，再假设 <span class="tex-math tex-display">|\partial_\xi^\gamma \partial_\lambda^\alpha a(\lambda, \xi)| \lesssim (1 + \lambda)^{-\alpha}.</span></p>
<p><strong>定理 2.36（Thm 2.5.2, 1d Stationary Phase）</strong> 此时，<span class="tex-math">\forall\alpha</span>， <span class="tex-math tex-display">|\partial_\lambda^\alpha I(\lambda)| \lesssim_\alpha (1 + \lambda)^{-\frac{1}{2} - \alpha}.</span></p>
<p><strong>证明：</strong> 在进入关键步骤之前，我们首先对 <span class="tex-math">I(\lambda)</span> 进行约化： <span class="tex-math tex-display">\partial_\lambda^\alpha I(\lambda) = \sum_{j + k = \alpha} \frac{\alpha!}{j!\,k!} \int_0^\infty \mathrm{e}^{\mathrm{i}\lambda\Phi(\xi)} (\mathrm{i}\Phi(\xi))^j \partial_\lambda^k a(\lambda, \xi)\,\mathrm{d}\xi.</span></p>
<p><span class="tex-math">\Phi</span> 只有临界点（非退化）<span class="tex-math">\xi = 0</span>，故在 <span class="tex-math">0</span> 处 Taylor 展开 <span class="tex-math">\Phi</span> 有 <span class="tex-math tex-display">\Phi(\xi) = \xi^2 \eta(\xi) \qquad \text{on } \operatorname{Spt}_\xi a,</span> 其中 <span class="tex-math">\eta</span> 是一个 <span class="tex-math">C^\infty</span> 函数，从而 <span class="tex-math">\Phi^\alpha = \xi^{2\alpha}\eta(\xi)^\alpha</span>。因此，Thm 2.5.2 可由如下引理直接得出（相当于把 <span class="tex-math">\Phi(\xi)</span> 化成了幂函数）。</p>
<p><strong>引理 2.37（Lemma 2.5.1, Van der Corput 引理）</strong> 设 <span class="tex-math">\Phi</span> 如上所述，则 <span class="tex-math">\forall k \in \mathbb{N}</span>， <span class="tex-math tex-display">\left|\int_0^\infty \mathrm{e}^{\mathrm{i}\lambda\Phi(\xi)} \xi^k a(\lambda, \xi)\,\mathrm{d}\xi\right| \lesssim_k \lambda^{-\frac{1+k}{2}}.</span></p>
<p><strong>证明：</strong> 现在开始抠临界点，要注意，不能直接将积分区域拆成 <span class="tex-math">\int_0^\varepsilon+ \int_\varepsilon^\infty</span>，因为那样的话 <span class="tex-math">a(\lambda, \xi)\chi_{\xi \in (0, \varepsilon)}</span> or <span class="tex-math">\chi_{\xi \in (\varepsilon, \infty)}</span> 的光滑性丢失，所以，我们引进一个 <span class="tex-math">0</span> 附近的光滑截断： <span class="tex-math tex-display">\begin{cases}
  \text{(1) 是为了保证振幅函数 } a \text{ 的光滑性}, \\
  \text{(2) 是为了频率局部化，将 } \xi \text{ 选取到我们想要的值}.
\end{cases}</span> (2) 是有目的的，因为在临界点附近，我们并没有太多处理手段，所能做的都只是硬算 or 提出 <span class="tex-math">L^\infty</span> norm。所以 <span class="tex-math">\xi</span> 的局部化显得极其重要，下面的证明细节能看出这一点。</p>
<p>现取 <span class="tex-math">\rho \in C_c^\infty(\mathbb{R}_{\ge 0})</span>，满足 <span class="tex-math tex-display">\rho(y) =
\begin{cases}
  1, &amp; 0 \le y \le 1, \\
  0 \le \rho \le 1 \text{ smooth}, &amp; 1 &lt; y &lt; 2, \\
  0, &amp; y \ge 2.
\end{cases}</span> 取一个 <span class="tex-math">\delta &gt; 0</span>（待定），将 <span class="tex-math">I_k = \int_0^\infty \mathrm{e}^{\mathrm{i}\lambda\Phi(\xi)} \xi^k a(\lambda, \xi)\,\mathrm{d}\xi</span> 拆成两部分： <span class="tex-math tex-display">\begin{align*}
I_k &amp;= \int_0^\infty \mathrm{e}^{\mathrm{i}\lambda\Phi(\xi)} \xi^k a(\lambda, \xi) \underbrace{\rho\left(\frac{\xi}{\delta}\right)}_{\text{相当于限制了 } \xi \lesssim \delta}\,\mathrm{d}\xi + \int_0^\infty \mathrm{e}^{\mathrm{i}\lambda\Phi(\xi)} \xi^k a(\lambda, \xi)\left(1 - \rho\left(\frac{\xi}{\delta}\right)\right)\,\mathrm{d}\xi \\
&amp;=: \mathrm{I} + \mathrm{II}.
\end{align*}</span> 对第一部分<a href="#fn33" class="footnote-ref" id="fnref33" role="doc-noteref"><sup>33</sup></a>， <span class="tex-math tex-display">|\mathrm{I}| \lesssim \int_0^{2\delta} \xi^k \,\mathrm{d}\xi \lesssim \delta^{k+1} \qquad (\text{所以我们对临界点附近的积分真的没什么可做的}).</span></p>
<p>在 <span class="tex-math">\mathrm{II}</span> 中，先令 <span class="tex-math">L = \dfrac{1}{\mathrm{i}\lambda\Phi'}\dfrac{\,\mathrm{d}}{\,\mathrm{d}\xi}</span>，则 <span class="tex-math">L^* = \dfrac{\partial}{\partial\xi}\dfrac{1}{\mathrm{i}\lambda\Phi'}</span><a href="#fn34" class="footnote-ref" id="fnref34" role="doc-noteref"><sup>34</sup></a>。于是 <span class="tex-math tex-display">\begin{align*}
|\mathrm{II}| &amp;\overset{\text{分部积分}}{=} \left|\int \mathrm{e}^{\mathrm{i}\lambda\Phi} (L^*)^N \left(\xi^k a(\lambda, \xi)\left(1 - \rho\left(\frac{\xi}{\delta}\right)\right)\right)\,\mathrm{d}\xi\right| \\
&amp;\le \int_{\xi &gt; \delta} \left|(L^*)^N \left(\xi^k a(\lambda, \xi)\left(1 - \rho\left(\frac{\xi}{\delta}\right)\right)\right)\right|\,\mathrm{d}\xi.
\end{align*}</span> <span class="tex-math">L^*</span> 中有 <span class="tex-math">\dfrac{1}{\Phi'}</span>。由于 <span class="tex-math">\Phi(\xi) = \xi^2\eta(\xi) \approx \xi^2</span> 知，<span class="tex-math">(\Phi'(\xi))^{-1} \lesssim \dfrac{1}{\xi}</span>。所以上式右边（被积函数）满足 <span class="tex-math tex-display">\left|(L^*)^N \left(\xi^k a(\lambda, \xi)\left(1 - \rho\left(\frac{\xi}{\delta}\right)\right)\right)\right| \lesssim \lambda^{-N} \max\left\{\xi^{k - 2N},\; \xi^{k - N}\delta^{-N}\right\}.</span></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\lambda^{-N}</span> 的出现是因为 <span class="tex-math">(L^*)^N</span> 带了 <span class="tex-math">\lambda^{-N}</span> 的 decay，这很容易看出。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\xi^{k - 2N}</span> 是 <span class="tex-math">N</span> 阶导全落在 <span class="tex-math">\xi^k</span> 头上，<span class="tex-math">L^*(\xi^k) = \dfrac{1}{\mathrm{i}\lambda\Phi'}\dfrac{\,\mathrm{d}}{\,\mathrm{d}\xi}(\xi^k) \sim \lambda^{-1}\xi^{k-2}</span><a href="#fn35" class="footnote-ref" id="fnref35" role="doc-noteref"><sup>35</sup></a>。即 <span class="tex-math">L^*</span> 作用一次，<span class="tex-math">\xi</span> 的幂次降低 <span class="tex-math">2</span>，作用 <span class="tex-math">N</span> 次自然降低 <span class="tex-math">2N</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\xi^{k - N}\delta^{-N}</span> 是 <span class="tex-math">N</span> 阶导全落在 <span class="tex-math">1 - \rho\left(\dfrac{\xi}{\delta}\right)</span> 头上，这个很容易看出。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">L^*</span> 落在 <span class="tex-math">a</span> 头上无所谓（回看 <span class="tex-math">a</span> 的假设，<span class="tex-math">a</span> 对 <span class="tex-math">\xi</span> 求导，有界性不变）。</p>
</dd>
</dl>
<p>设 <span class="tex-math">\operatorname{Spt} a \subseteq (-c, c)</span>，则取 <span class="tex-math">N \ge k + 2</span>，有 <span class="tex-math tex-display">|\mathrm{II}| \lesssim \lambda^{-N} \int_\delta^c \left(\xi^{k - 2N} + \xi^{k - N}\delta^{-N}\right)\,\mathrm{d}\xi \lesssim C\lambda^{-N}\delta^{1 + k - 2N}.</span> 从而 <span class="tex-math tex-display">|I_k(\lambda)| \le |\mathrm{I}| + |\mathrm{II}| \lesssim \delta^{1 + k} + \lambda^{-N}\delta^{1 + k - 2N}.</span> 让右边两项相等，取 <span class="tex-math">\delta = \dfrac{1}{\sqrt{\lambda}}</span> 即有 <span class="tex-math">|I_k(\lambda)| \lesssim \lambda^{-\frac{k+1}{2}}</span>。</p>
<p>很多时候，我们要用到变系数的 Thm 2.5.2。具体来说，设 <span class="tex-math">\Phi(x, y) \in C^\infty</span> 实值，<span class="tex-math">\partial_y\Phi(0, 0) = 0</span>，<span class="tex-math">\partial_y^2\Phi(0, 0) \neq 0</span>。那么对 <span class="tex-math">\partial_y\Phi</span> 用隐函数定理，有 <span class="tex-math">\exists!</span> 光滑函数 <span class="tex-math">y = y(x)</span> s.t. <span class="tex-math">\partial_y\Phi(x, y(x)) = 0</span>。对 <span class="tex-math">x</span> 求导： <span class="tex-math tex-display">\partial_{xy}\Phi(x, y(x)) + y'(x)\partial_y^2\Phi(x, y(x)) = 0 \implies y'(x) = -\frac{\partial_{xy}\Phi(x, y(x))}{\partial_y^2\Phi(x, y(x))}.</span> 此时我们考虑的是 <span class="tex-math tex-display">I(x, \lambda) = \int_{-\infty}^{\infty} \mathrm{e}^{\mathrm{i}\lambda\Phi(x, y)} a(\lambda, x, y)\,\mathrm{d}y,</span> 其中 <span class="tex-math">a \in C^\infty</span>，<span class="tex-math">\operatorname{Spt}_y a</span> 很小，s.t. <span class="tex-math">y(x)</span> 是 <span class="tex-math">\partial_y\Phi(x, y(x)) = 0</span> 的唯一解（由隐函数定理可以保证做到），且 <span class="tex-math tex-display">|\partial_\lambda^\alpha \partial_x^{\beta_1} \partial_y^{\beta_2} a(\lambda, x, y)| \lesssim (1 + \lambda)^{-\alpha}.</span></p>
<p><strong>推论 2.38（Corollary 2.5.1）</strong> 设 <span class="tex-math">a, \Phi</span> 如上，则 <span class="tex-math">\forall\alpha, \beta \ge 0</span>， <span class="tex-math tex-display">\left|\partial_\lambda^\alpha \partial_x^\beta \left(\mathrm{e}^{-\mathrm{i}\lambda\Phi(x, y(x))} I(x, \lambda)\right)\right| \le C_{\alpha\beta}(1 + \lambda)^{-\frac{1}{2} - \alpha}, \qquad x \text{ 充分小}.</span></p>
<p><strong>证明：</strong> 我们希望通过化简将问题归结到 Van der Corput 引理上，所以先算相函数。令 <span class="tex-math tex-display">\widetilde{\Phi}(x, y) = \Phi(x, y) - \Phi(x, y(x)),</span> 则 <span class="tex-math">\widetilde{\Phi}(x, y(x)) = 0</span>。</p>
<p>当 <span class="tex-math">\beta = 0</span> 时<a href="#fn36" class="footnote-ref" id="fnref36" role="doc-noteref"><sup>36</sup></a>， <span class="tex-math tex-display">\begin{align*}
\partial_\lambda^\alpha \left(\mathrm{e}^{-\mathrm{i}\lambda\Phi(x, y(x))} I(x, \lambda)\right)
&amp;= \sum_{j + k = \alpha} \frac{\alpha!}{j!\,k!} \int \partial_\lambda^j\left(\mathrm{e}^{\mathrm{i}\lambda\widetilde{\Phi}(x, y)}\right) \cdot \underbrace{\partial_\lambda^k a(\lambda, x, y)}_{\lesssim (1 + \lambda)^{-k}} \,\mathrm{d}y \\
&amp;\lesssim \int \partial_\lambda^j\left(\mathrm{e}^{\mathrm{i}\lambda\widetilde{\Phi}(x, y)}\right) (1 + \lambda)^{-k}\,\mathrm{d}y \\
&amp;\lesssim \partial_\lambda^j \int \mathrm{e}^{\mathrm{i}\lambda\widetilde{\Phi}(x, y)} \cdot (1 + \lambda)^{-k}\,\mathrm{d}y
\underset{\text{Thm 2.5.2}}{\lesssim} (1 + \lambda)^{-\frac{1}{2} - j - k} = (1 + \lambda)^{-\frac{1}{2} - \alpha}.
\end{align*}</span></p>
<p><strong>续证（<span class="tex-math">\beta \neq 0</span> 情形）：</strong> 当 <span class="tex-math">\beta \neq 0</span> 时，我们展开相函数，注意到 <span class="tex-math">y(x)</span> 为二阶点： <span class="tex-math tex-display">\begin{align*}
\widetilde{\Phi}(x, y) &amp;= \Phi(x, y) - \Phi(x, y(x)) \\
&amp;= \frac{1}{2}(y - y(x))^2 \psi(x, y) \qquad \bigl(\text{因 } \partial_y\Phi(x, y(x)) = 0\text{，for some smooth } \psi\bigr).
\end{align*}</span> 于是<a href="#fn37" class="footnote-ref" id="fnref37" role="doc-noteref"><sup>37</sup></a>： <span class="tex-math tex-display">\partial_x\left(\mathrm{e}^{\mathrm{i}\lambda\widetilde{\Phi}(x, y)}\right) = \mathrm{i}\lambda\left((y - y(x))y'(x)\psi(x, y) + (y - y(x))^2\partial_x\psi(x, y)\right).</span> 我们要证的是求一次 <span class="tex-math">\partial_x</span>，不改变 <span class="tex-math">\lambda</span> 的幂次。因此，要设法消灭掉上面的 <span class="tex-math">\lambda</span>。</p>
<p>回顾 Van der Corput 引理，当被积项出现 <span class="tex-math">y^k</span> 时，<span class="tex-math">\lambda</span> 衰减次数会增加 <span class="tex-math">\lambda^{-\frac{k}{2}}</span> 次。而 <span class="tex-math">y(x) \approx 0</span>（因为本来就在 <span class="tex-math">0</span> 附近用的隐函数定理），所以要设法造出 <span class="tex-math">(y - y(x))^2</span>，这样代入 Van der Corput 引理便能制造出额外的 <span class="tex-math">\lambda^{-1}</span> 与上面的 <span class="tex-math">\lambda</span> 抵消。</p>
<p>因此，唯一的困难在于怎么对付 <span class="tex-math">y'(x)</span>。由隐函数定理， <span class="tex-math tex-display">y'(x) = -\frac{\Phi_{xy}(x, y(x))}{\Phi_{yy}(x, y(x))}.</span> 现在，在 <span class="tex-math">y = y(x)</span> 处展开 <span class="tex-math">\Phi_y(x, y)</span>，有： <span class="tex-math tex-display">\Phi_y(x, y) = \underbrace{\Phi_y(x, y(x))}_{=\,0} + \Phi_{yy}(x, y(x))(y - y(x)).</span> 代入上式便有<a href="#fn38" class="footnote-ref" id="fnref38" role="doc-noteref"><sup>38</sup></a> <span class="tex-math tex-display">y'(x) = -\underbrace{\left(\frac{\Phi_{xy}}{\Phi_y}(x, y)\right)}_{\neq\,0} \cdot (y - y(x)).</span> 这样<a href="#fn39" class="footnote-ref" id="fnref39" role="doc-noteref"><sup>39</sup></a> <span class="tex-math tex-display">\begin{align*}
\partial_x\left(\int \mathrm{e}^{\mathrm{i}\lambda\widetilde{\Phi}(x, y)} a(\lambda, x, y)\,\mathrm{d}y\right)
&amp;\lesssim \lambda^1 \int \mathrm{e}^{\mathrm{i}\lambda\frac{(y - y(x))^2}{2}\psi} \cdot \underbrace{(y - y(x))^2}_{\approx\,y^2\text{，因 } y(x) \approx 0} \cdot \widetilde{a}(\lambda, x, y)\,\mathrm{d}y \\
&amp;\overset{\text{Van der Corput}}{\lesssim} \lambda^1 \cdot \lambda^{-1 - \frac{1}{2}} = \lambda^{-\frac{1}{2}}.
\end{align*}</span> 说明 <span class="tex-math">\partial_x</span> 作用上来，不改变 <span class="tex-math">\lambda</span> 幂次，于是化为 <span class="tex-math">\beta = 0</span> 的情况。证毕！</p>
<p><strong>注</strong> 类似于 Van der Corput 引理，我们可以证明：若 <span class="tex-math">\Phi^{(j)}(0) = 0</span>（<span class="tex-math">0 \le j \le k - 1</span>），且 <span class="tex-math">\Phi^{(k)}(0) \neq 0</span>，则 <span class="tex-math tex-display">|I(\lambda)| \lesssim \lambda^{-\frac{1}{k}}.</span> 具体证明见 Stein《调和分析》8.1 节。</p>
<p>下面讨论高维震荡积分： <span class="tex-math tex-display">I(\lambda) = \int_{\mathbb{R}^d} \mathrm{e}^{\mathrm{i}\lambda\Phi(\xi)} a(\lambda, \xi)\,\mathrm{d}\xi, \qquad \lambda &gt; 0.</span> 设 <span class="tex-math">\Phi</span> 实值 <span class="tex-math">C^\infty</span>，<span class="tex-math">\operatorname{Spt} a</span> 紧， <span class="tex-math tex-display">\nabla\Phi(\xi_0) = 0, \qquad \det\left(\frac{\partial^2\Phi}{\partial\xi_j \partial\xi_k}\right)(\xi_0) \neq 0,</span> i.e. <span class="tex-math">\xi_0</span> 为 <span class="tex-math">\Phi</span> 的唯一非退化临界点。设 <span class="tex-math tex-display">|\partial_\lambda^\alpha \partial_\xi^\gamma a(\lambda, \xi)| \lesssim (1 + \lambda)^{-\alpha}.</span></p>
<p>本节结果如下：</p>
<p><strong>定理 2.40（Thm 2.5.3, <span class="tex-math">\mathbb{R}^d</span> stationary phase）</strong> 设 <span class="tex-math">0</span> 是如上所述 <span class="tex-math">\Phi</span> 的一个非退化临界点，则若 <span class="tex-math">\nabla\Phi(\xi) \neq 0</span> on <span class="tex-math">\operatorname{Spt}_\xi a(\lambda, \cdot)\setminus\{0\}</span>，便有 <span class="tex-math tex-display">|\partial_\lambda^\alpha I(\lambda)| \lesssim (1 + \lambda)^{-\frac{d}{2} - \alpha}.</span></p>
<p><strong>证明：</strong> 我们希望将 <span class="tex-math">d</span> 维振荡积分化成一维的，再套用一维的结论，正好契合。但现在问题是：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>即使 <span class="tex-math">\Phi(\xi) \approx \xi^T \cdot H(0) \cdot \xi</span> 是个 <span class="tex-math">d</span> 重二次型，<span class="tex-math">\Phi</span> 也未必有变量分离的形式（除非 <span class="tex-math">\operatorname{Hess}(0)</span> 对角）；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Van der Corput 引理有无 <span class="tex-math">\mathbb{R}^d</span> 版本。</p>
</dd>
</dl>
<p>要知道 Van der Corput 引理是我们证明 Type I 震荡积分的核心工具，若 (1)(2) 有一个做不到，那么就寸步难行了。但幸运的是，(1)(2) 均可做到，这样 Thm 2.5.3 便由如下引理得出。</p>
<p>首先，</p>
<p><strong>引理 2.41（Lemma 2.5.2）</strong> 若 <span class="tex-math">Q(\xi) = \dfrac{1}{2}\left(\xi_1^2 + \dots + \xi_j^2 - \xi_{j+1}^2 - \dots - \xi_d^2\right)</span>，则 <span class="tex-math tex-display">\left|\partial_\lambda^\alpha \int_{\mathbb{R}^d} \mathrm{e}^{\mathrm{i}\lambda Q(\xi)} a(\lambda, \xi)\,\mathrm{d}\xi\right| \lesssim \lambda^{-\frac{d}{2} - |\alpha|}.</span></p>
<p>结论显然，特么都分离变量了。</p>
<p><strong>引理 2.42（Lemma 2.5.3, Van der Corput）</strong> 令 <span class="tex-math">\xi^\alpha = \xi_1^{\alpha_1} \cdots \xi_d^{\alpha_d}</span>，则 <span class="tex-math tex-display">\left|\int_{\mathbb{R}^d} \mathrm{e}^{\mathrm{i}\lambda Q(\xi)} a(\lambda, \xi)\xi^\alpha \,\mathrm{d}\xi\right| \lesssim_\alpha (1 + \lambda)^{-\frac{d + |\alpha|}{2}}.</span> 且若 <span class="tex-math">|\alpha|</span> 奇，右边可以改进为 <span class="tex-math">(1 + \lambda)^{-\frac{d + 1 + |\alpha|}{2}}</span>。</p>
<p><strong>证明：</strong> 对 <span class="tex-math">d</span> 归纳。<span class="tex-math">d = 1</span> 即为一维 Van der Corput 引理。设对 <span class="tex-math">d - 1</span> 成立，<span class="tex-math">d</span> 时，用 Fubini 定理， 记 <span class="tex-math">Q(\xi') := Q(\xi) - \dfrac{\xi_1^2}{2}</span>，则 <span class="tex-math tex-display">\int_{\mathbb{R}^d} \mathrm{e}^{\mathrm{i}\lambda Q(\xi)} a(\lambda, \xi)\xi^\alpha \,\mathrm{d}\xi
= \int_{\mathbb{R}^{d-1}} \mathrm{e}^{\mathrm{i}\lambda Q(\xi')} \underbrace{\left(\int_{\mathbb{R}} \mathrm{e}^{\mathrm{i}\lambda\frac{\xi_1^2}{2}} a(\lambda, \xi_1, \xi') \xi_1^{\alpha_1}\,\mathrm{d}\xi_1\right)}_{=\,\widetilde{a}(\lambda, \xi') \in C_c^\infty(\mathbb{R}^{d-1})} (\xi')^{\alpha'} \,\mathrm{d}\xi',</span> 且 <span class="tex-math tex-display">|\partial_\lambda^j \partial_{\xi'}^{\gamma'} \widetilde{a}| \lesssim (1 + \lambda)^{-\frac{1 + \alpha_1}{2} - j}.</span> 再用归纳假设便有<a href="#fn40" class="footnote-ref" id="fnref40" role="doc-noteref"><sup>40</sup></a> <span class="tex-math tex-display">\left|\lambda^{\frac{1 + \alpha_1}{2}} \int_{\mathbb{R}^{d-1}} \mathrm{e}^{\mathrm{i}\lambda Q(\xi')} \widetilde{a}(\lambda, \xi') (\xi')^{\alpha'} \,\mathrm{d}\xi'\right| \lesssim (1 + \lambda)^{-\frac{(d - 1) + |\alpha'|}{2}},</span> 从而 <span class="tex-math tex-display">\left|\int_{\mathbb{R}^d} \mathrm{e}^{\mathrm{i}\lambda Q(\xi)} a(\lambda, \xi)\xi^\alpha \,\mathrm{d}\xi\right| \lesssim (1 + \lambda)^{-\frac{d + |\alpha|}{2}}.</span></p>
<p>若 <span class="tex-math">|\alpha|</span> 奇，不妨 <span class="tex-math">\alpha_1</span> 奇，则 <span class="tex-math">\alpha_1 \ge 1</span>（说明可以承受一次分部积分带来的 <span class="tex-math">\xi_1^{-1}</span>）。于是<a href="#fn41" class="footnote-ref" id="fnref41" role="doc-noteref"><sup>41</sup></a> <span class="tex-math tex-display">\begin{align*}
\int_{-\infty}^{+\infty} \mathrm{e}^{\mathrm{i}\lambda\xi_1^2/2} a(\lambda, \xi_1, \xi') \xi_1^{\alpha_1}\,\mathrm{d}\xi_1
&amp;= \int_{-\infty}^{+\infty} \frac{1}{\mathrm{i}\lambda}\frac{\,\mathrm{d}}{\,\mathrm{d}\xi_1}\left(\mathrm{e}^{\mathrm{i}\lambda\frac{\xi_1^2}{2}}\right) a(\lambda, \xi_1, \xi') \xi_1^{\alpha_1 - 1}\,\mathrm{d}\xi_1 \\
&amp;\overset{\text{分部积分}}{=} -\frac{1}{\mathrm{i}\lambda}\int_{-\infty}^{+\infty} \mathrm{e}^{\mathrm{i}\lambda\frac{\xi_1^2}{2}} \partial_{\xi_1} a(\lambda, \xi_1, \xi') \xi_1^{\alpha_1 - 1}\,\mathrm{d}\xi_1 \\
&amp;\quad - \frac{\alpha_1 - 1}{\mathrm{i}\lambda}\int_{-\infty}^{+\infty} \mathrm{e}^{\mathrm{i}\lambda\frac{\xi_1^2}{2}} a(\lambda, \xi_1, \xi') \xi_1^{\alpha_1 - 2}\,\mathrm{d}\xi_1,
\end{align*}</span> 其中第二项若 <span class="tex-math">\alpha_1 = 1</span> 则没有这项（因 <span class="tex-math">1</span> 求导为 <span class="tex-math">0</span>）。从而这一层积分至少给出了 <span class="tex-math">\lambda^{-1}</span> 的衰减。之后，还剩 <span class="tex-math">d</span> 维常规积分（即化为上面的一般情况），按归纳假设 decay 应为 <span class="tex-math">\lambda^{-\frac{d}{2} - \frac{|\alpha| - 1}{2}}</span>。 <span class="tex-math tex-display">\therefore\quad \text{合起来} \lesssim \lambda^{-\frac{d + 1}{2} - \frac{|\alpha|}{2}}. </span></p>
<p>现在还差 (2)<a href="#fn42" class="footnote-ref" id="fnref42" role="doc-noteref"><sup>42</sup></a>，即任何一个满足条件的相函数，可否在 <span class="tex-math">\xi = 0</span> 附近找到合适的坐标卡，使之成为 <span class="tex-math">Q(\xi)</span> 的形式呢？那么 Morse 引理给出肯定的答案。</p>
<p><strong>引理 2.43（Lemma 2.5.4, Morse）</strong> 设 <span class="tex-math">\Phi</span> 在 <span class="tex-math">\xi = 0</span> 处有非退化临界点，<span class="tex-math">\Phi(0) = 0</span>，则在 <span class="tex-math">\xi = 0</span> 附近存在光滑坐标卡（smooth chart）<span class="tex-math">\xi \mapsto \widetilde{\xi}</span>，s.t. <span class="tex-math tex-display">\Phi(\widetilde{\xi}) = \frac{1}{2}\left(\widetilde{\xi}_1^2 + \dots + \widetilde{\xi}_j^2 - \widetilde{\xi}_{j+1}^2 - \dots - \widetilde{\xi}_d^2\right).</span></p>
<p><strong>证明：</strong> 由于 <span class="tex-math">\operatorname{Hess}\Phi(0)</span> 非退化，<span class="tex-math">\therefore</span> 可通过换基，使得 <span class="tex-math tex-display">\operatorname{Hess}\Phi(0) = \frac{\partial^2\Phi}{\partial\xi_j \partial\xi_k}(0) =
\begin{pmatrix}
  1 &amp; &amp; &amp; &amp; &amp; \\
  &amp; \ddots &amp; &amp; &amp; &amp; \\
  &amp; &amp; 1 &amp; &amp; &amp; \\
  &amp; &amp; &amp; -1 &amp; &amp; \\
  &amp; &amp; &amp; &amp; \ddots &amp; \\
  &amp; &amp; &amp; &amp; &amp; -1
\end{pmatrix}.</span> <span class="tex-math">\therefore\ \partial_{\xi_1}\Phi = 0</span>，<span class="tex-math">\partial_{\xi_1}^2\Phi \neq 0</span> at <span class="tex-math">\xi = 0</span>。由隐函数定理，<span class="tex-math">\exists</span> 光滑函数 <span class="tex-math">\overline{\xi}_1 = \overline{\xi}_1(\xi')</span>，s.t. <span class="tex-math">\partial_{\xi_1}\Phi(\overline{\xi}_1, \xi') = 0</span>。作变量代换：<span class="tex-math">\xi \mapsto (\xi_1 - \overline{\xi}_1, \xi')</span>，不妨 <span class="tex-math">\overline{\xi}_1 = 0 \implies \partial_{\xi_1}\Phi(0, \xi') = 0</span>。</p>
<p>Taylor 展开： <span class="tex-math tex-display">\Phi(\xi) = \Phi(0, \xi') + c(\xi)\frac{1}{2}\xi_1^2, \qquad c(\xi) \in C^\infty\text{，且在 } 0 \text{ 附近} &gt; 0.</span> <span class="tex-math">\therefore</span> 令 <span class="tex-math">\widetilde{\xi}_1(\xi) = \sqrt{c(\xi)}\,\xi_1</span>，便有 <span class="tex-math">\Phi(\xi) = \dfrac{1}{2}\widetilde{\xi}_1^2 + \widetilde{\Phi}(\xi')</span>。逐层归纳即得。</p>
<p><strong>注</strong> 需要注意，Morse 引理仅是 locally 的结果，但我们已假设 <span class="tex-math">\xi \neq 0</span> 时 <span class="tex-math">\nabla\Phi \neq 0</span>，从而不妨可设 <span class="tex-math">\operatorname{Spt}_\xi a</span> 充分小，化为 local 的情形。</p>
<p><span class="tex-math">\mathbb{R}^d</span> 版也有变系数的情况，证明如法炮制，我们只给出结果。</p>
<p>设 <span class="tex-math">\Phi(x, y) \in C^\infty</span>，<span class="tex-math">\nabla_y\Phi(0, 0) = 0</span><a href="#fn43" class="footnote-ref" id="fnref43" role="doc-noteref"><sup>43</sup></a>，<span class="tex-math">\det\left(\dfrac{\partial^2\Phi}{\partial y_j \partial y_k}\right) \neq 0</span> at <span class="tex-math">(0, 0)</span>。则据隐函数定理，<span class="tex-math">\nabla_y\Phi(x, y(x)) = 0</span> 在 <span class="tex-math">x</span> 小时有唯一解 <span class="tex-math">y = y(x)</span>，<span class="tex-math">y(x)</span> 称作 <span class="tex-math">\Phi</span> 的驻相点（Stationary phase point）。对 <span class="tex-math tex-display">I(x, \lambda) = \int_{\mathbb{R}^d} \mathrm{e}^{\mathrm{i}\lambda\Phi(x, y)} a(\lambda, x, y)\,\mathrm{d}y, \qquad \operatorname{Spt}_y a \text{ 充分小},</span> 且 <span class="tex-math">|\partial_\lambda^\alpha \partial_x^{\beta_1} \partial_y^{\beta_2} a(\lambda, x, y)| \lesssim (1 + \lambda)^{-\alpha}</span>，则<a href="#fn44" class="footnote-ref" id="fnref44" role="doc-noteref"><sup>44</sup></a> <span class="tex-math tex-display">|\partial_\lambda^\alpha \partial_x^\gamma I(x, \lambda)| \lesssim_{\alpha, \gamma} (1 + \lambda)^{-\frac{d}{2} - \alpha}.</span></p>
<p>最后，我们用震荡积分法来估计 <span class="tex-math">B(0, \lambda) \subseteq \mathbb{R}^d</span> 中格点个数。</p>
<p><strong>定理 2.45（Thm 2.5.5, Hlawka Thm）</strong> 设 <span class="tex-math">N(\lambda) = \#\{j \in \mathbb{Z}^d \mid |j| \le \lambda\}</span>，<span class="tex-math">B = B(0, 1) \subseteq \mathbb{R}^d</span>，则 <span class="tex-math tex-display">N(\lambda) = \operatorname{Vol}(B) \cdot \lambda^d + O\left(\lambda^{d - 2 + \frac{2}{d + 1}}\right).</span></p>
<p><strong>证明：</strong> <strong>Step 1：光滑化。</strong></p>
<p>Fix a <span class="tex-math">\beta \in C_c^\infty\left(B\left(0, \frac{1}{2}\right)\right)</span>，<span class="tex-math">\int \beta = 1</span>，<span class="tex-math">\beta \ge 0</span>。设 <span class="tex-math">\chi_\lambda = \chi_{B(0, \lambda)}</span>，则对 <span class="tex-math">\varepsilon&gt; 0</span>，定义光滑化：令 <span class="tex-math tex-display">\widetilde{\chi}_\lambda(\varepsilon, x) := \left(\varepsilon^{-d}\beta\left(\frac{\cdot}{\varepsilon}\right) * \chi_\lambda\right)(x),</span> <span class="tex-math tex-display">\widetilde{N}(\varepsilon, \lambda) = \sum_{j \in \mathbb{Z}^d} \widetilde{\chi}_\lambda(\varepsilon, j),</span> 而 <span class="tex-math">N(\lambda) = \sum_{j \in \mathbb{Z}^d} \chi_\lambda(j)</span>。</p>
<p><strong>Step 2：比较 <span class="tex-math">\widetilde{N}</span> 与 <span class="tex-math">N</span>。</strong></p>
<p>由 <span class="tex-math">\beta</span> 支集于 <span class="tex-math">B\left(0, \frac{1}{2}\right)</span> 中，所以 <span class="tex-math">\widetilde{\chi}_\lambda</span> 与 <span class="tex-math">\chi_\lambda</span> 支集至多差 <span class="tex-math">\varepsilon</span>，i.e. <span class="tex-math">\chi_\lambda(x) = \widetilde{\chi}_\lambda(\varepsilon, x)</span> if <span class="tex-math">|x| \notin [\lambda - \varepsilon, \lambda + \varepsilon]</span>。 <span class="tex-math tex-display">\implies \widetilde{N}(\varepsilon, \lambda - \varepsilon) \le N(\lambda) \le \widetilde{N}(\varepsilon, \lambda + \varepsilon),</span> 于是只用估计 <span class="tex-math">\widetilde{N}</span>。</p>
<p><strong>Step 3：</strong>Poisson 求和公式（Thm 2.4.1）表明： <span class="tex-math tex-display">\sum_{j \in \mathbb{Z}^d} f(j) = \sum_{j \in \mathbb{Z}^d} \widehat{f}(j).</span> 令 <span class="tex-math">f = \widetilde{\chi}_\lambda(\varepsilon, x)</span>，则 <span class="tex-math">\widehat{f} = \widehat{\chi}_\lambda(\xi)\widehat{\beta}(\varepsilon\xi)</span>。代入 Poisson 求和公式有： <span class="tex-math tex-display">\begin{align*}
\widetilde{N}(\varepsilon, \lambda) &amp;= \sum_{j \in \mathbb{Z}^d} \widehat{\chi}_\lambda(j)\widehat{\beta}(\varepsilon j) \\
&amp;= \lambda^d \sum_{j \in \mathbb{Z}^d} \widehat{\chi}_1(\lambda j)\widehat{\beta}(\varepsilon j).
\end{align*}</span> Recall：<span class="tex-math">\widehat{f}(0) = \int f\mathrm{e}^{-2\pi\mathrm{i}\cdot 0 \cdot x}\,\mathrm{d}x = \int f</span>。所以，单独拿出 <span class="tex-math">j = 0 \in \mathbb{Z}^d</span> 那项，得： <span class="tex-math tex-display">\widetilde{N}(\varepsilon, \lambda) = \operatorname{Vol}(B)\lambda^d + \lambda^d \sum_{j \in \mathbb{Z}^d \setminus \{0\}} \widehat{\chi}_1(\lambda j)\widehat{\beta}(\varepsilon j).</span> 由 <span class="tex-math tex-display">\begin{cases}
  \text{Cor~2.5.3：} \left|\widehat{\chi}_1(\xi)\right| \lesssim (1 + |\xi|)^{-\frac{d + 1}{2}}, \\
  \beta \in C_0^\infty \implies |\widehat{\beta}(\xi)| \lesssim (1 + |\xi|)^{-N}, \quad \forall N,
\end{cases}</span> 故<a href="#fn45" class="footnote-ref" id="fnref45" role="doc-noteref"><sup>45</sup></a> <span class="tex-math tex-display">\left|\widetilde{N}(\varepsilon, \lambda) - \operatorname{Vol}(B)\lambda^d\right| \lesssim \lambda^d \cdot \sum_{j \in \mathbb{Z}^d \setminus \{0\}} (1 + |\lambda j|)^{-\frac{d + 1}{2}} (1 + |\varepsilon j|)^{-N}.</span> 对求和项用黎曼积分近似： <span class="tex-math tex-display">\begin{align*}
\sum_{j \in \mathbb{Z}^d \setminus \{0\}} (1 + |\lambda j|)^{-\frac{d + 1}{2}} (1 + |\varepsilon j|)^{-N}
&amp;\approx \int_{|\xi| \ge 1} (1 + \lambda|\xi|)^{-\frac{d + 1}{2}} (1 + |\varepsilon\xi|)^{-N}\,\mathrm{d}\xi \\
&amp;= \underbrace{\int_{1 \le |\xi| \le \frac{1}{\varepsilon}}}_{\substack{\text{此时 } \varepsilon\xi \text{ 小，} \\ \text{只看本项}}} + \underbrace{\int_{|\xi| &gt; \frac{1}{\varepsilon}}}_{\substack{\text{此时 } |\xi| \approx \frac{1}{\varepsilon} \\ \text{直接代入}}} \\
&amp;\lesssim \lambda^{-\frac{d + 1}{2}} \varepsilon^{-\frac{d - 1}{2}} + \left(\frac{\lambda}{\varepsilon}\right)^{-\frac{d + 1}{2}} \varepsilon^{-d} \\
&amp;\lesssim \lambda^{-\frac{d + 1}{2}} \varepsilon^{-\frac{d - 1}{2}}.
\end{align*}</span> <span class="tex-math tex-display">\therefore\quad \widetilde{N}(\varepsilon, \lambda) = \operatorname{Vol}(B)\lambda^d + O\left(\lambda^{\frac{d - 1}{2}} \varepsilon^{-\frac{d - 1}{2}}\right).</span> <span class="tex-math">\lambda</span> 换成 <span class="tex-math">\lambda \pm \varepsilon</span>，而 <span class="tex-math">(\lambda \pm \varepsilon)^d = \lambda^d + O(\varepsilon\lambda^{d - 1})</span>， <span class="tex-math tex-display">\therefore\quad N(\lambda) = \operatorname{Vol}(B)\lambda^d + O\left(\varepsilon\lambda^{d - 1} + \lambda^{\frac{d - 1}{2}} \varepsilon^{-\frac{d - 1}{2}}\right).</span> 取 <span class="tex-math">\varepsilon= \lambda^{-\frac{d - 1}{d + 1}}</span> 使上述两项相等，便有余项 <span class="tex-math">= O\left(\lambda^{d - 2 + \frac{2}{d + 1}}\right)</span>。</p>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原手稿陈述中误将 <span class="tex-math">\hat{f} \cdot \hat{g}</span> 笔误写作 <span class="tex-math">\hat{f} * \hat{g}</span>，下文证明中已写为 <span class="tex-math">\hat{f} \cdot \hat{g}</span>。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn2"><p>原手稿此处上式及 <span class="tex-math">\phi_\varepsilon(x)</span> 的指数误写为 <span class="tex-math">-\pi \varepsilon^2 |x - y|^2</span>，由前式缩放公式应为 <span class="tex-math">-\pi |x - y|^2 / \varepsilon^2</span>（相应地 <span class="tex-math">\phi_\varepsilon(x) = \varepsilon^{-d}\mathrm{e}^{-\pi |x|^2 / \varepsilon^2}</span>）。<a href="#fnref2" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn3"><p>原手稿此处漏写 <span class="tex-math">\hat{f}</span> 上的尖号。<a href="#fnref3" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn4"><p>原手稿此处以密度函数 <span class="tex-math">f(z)\,\mathrm{d}z</span> 示意（一般情形为 <span class="tex-math">\,\mathrm{d}\mu(z)</span>），且由全纯函数在开集上为 <span class="tex-math">0</span> 推出恒为 <span class="tex-math">0</span> 实际应依据解析函数的唯一性定理，而非 Liouville 定理。<a href="#fnref4" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn5"><p>原手稿此处简记为 <span class="tex-math">|\Phi| \le M_0^{1 - z} M_1^z</span>，取模时指数应取实部 <span class="tex-math">\operatorname{Re} z</span>。<a href="#fnref5" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn6"><p>原手稿下方两式漏写 <span class="tex-math">|f|, |g|</span> 的绝对值符号，后文简单函数展开中已正确写为 <span class="tex-math">|a_k|^{\gamma(z)}, |b_j|^{\delta(z)}</span>。<a href="#fnref6" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn7"><p>原手稿此处误写为 <span class="tex-math">1 \le p \le q \le r \le \infty</span>；实际上由 <span class="tex-math">1 + \frac{1}{q} = \frac{1}{p} + \frac{1}{r}</span> 及 <span class="tex-math">p, r \ge 1</span> 必有 <span class="tex-math">q \ge \max\{p, r\}</span>。<a href="#fnref7" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn8"><p>准确含义为：设 <span class="tex-math">A^0 \cap A^1 \subset A \subset A^0 + A^1</span> 为 Banach 空间，若对任意满足 (1) 的线性算子 <span class="tex-math">T : A^0 + A^1 \to A^0 + A^1</span> 均满足 (2)，则称 <span class="tex-math">A</span> 为 <span class="tex-math">A^0</span> 与 <span class="tex-math">A^1</span> 的线性插值空间。<a href="#fnref8" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn9"><p>原注记为 <span class="tex-math">N_t = \ker f</span>，即求值映射 <span class="tex-math">f \mapsto f(t)</span> 的核 <span class="tex-math">\{f \in \mathcal{F}(X) \mid f(t) = 0\}</span>。<a href="#fnref9" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn10"><p>注：按证明思路，此处条件应为 <span class="tex-math">\operatorname{supp}\varphi \subset \mathbb{R}^d \setminus \{0\}</span>，从而 <span class="tex-math">F := \widehat{u} - \widehat{v}</span> 支于原点，进而其逆 Fourier 变换 <span class="tex-math">u - v</span> 为多项式。<a href="#fnref10" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn11"><p>注：在 <span class="tex-math">\mathbb{T}^d = \mathbb{R}^d / \mathbb{Z}^d</span> 上，积分中的指数因子应为 <span class="tex-math">\mathrm{e}^{-2\pi \mathrm{i}x \cdot k}</span>（如下文定理 2.29 中所用）。<a href="#fnref11" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn12"><p>注：此处 <span class="tex-math">\phi</span> 实指等式右端级数 <span class="tex-math">\sum_{m \in \mathbb{Z}^d} \widehat{\phi}(m)\mathrm{e}^{2\pi \mathrm{i}x \cdot m}</span>。<a href="#fnref12" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn13"><p>注：此处 <span class="tex-math">k</span> 应为非负整数 <span class="tex-math">k \in \mathbb{Z}_{\ge 0}</span>。<a href="#fnref13" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn14"><p>原注此处编号与前文齐次分布命题重复，均记为 Prop 2.4.2。<a href="#fnref14" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn15"><p>原注在 <span class="tex-math">\|\langle \xi \rangle^s \widehat{f}\|_2</span> 一项处漏写了 <span class="tex-math">\widehat{f}</span> 上的 Fourier 变换记号。<a href="#fnref15" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn16"><p>原笔记首行误留平方 <span class="tex-math">\|fg\|_{H^s}^2</span>（其后积分已划去），下文逐行实为 <span class="tex-math">\|fg\|_{H^s}</span> 的估计。<a href="#fnref16" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn17"><p>严格而言，代入不等式 <span class="tex-math">\langle\xi\rangle^s \lesssim_s \langle\xi - \eta\rangle^s + \langle\eta\rangle^s</span> 时需先对被积函数取绝对值 <span class="tex-math">|\hat{f}(\xi - \eta)|\,|\hat{g}(\eta)|</span>，下文卷积及 Young 不等式相应对 <span class="tex-math">|\hat{f}|, |\hat{g}|</span> 施行（原笔记此处略去绝对值记号）。<a href="#fnref17" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn18"><p>此处 <span class="tex-math">\partial^s \phi</span> 表示齐次分数阶导数 <span class="tex-math">(|\xi|^s \hat{\phi})^\vee</span>，即 <span class="tex-math">\hat{f}(\xi) = |\xi|^s \hat{\phi}(\xi)</span>。<a href="#fnref18" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn19"><p>不妨设 <span class="tex-math">f \ge 0</span>（或对 <span class="tex-math">I_1, I_2</span> 左端加绝对值）；此外原笔记在第 2 行漏写 <span class="tex-math">L^{p'}</span> 范数的外层 <span class="tex-math">1/p'</span> 次幂，下一行所得 <span class="tex-math">R^{-d/q}</span> 系取 <span class="tex-math">1/p'</span> 次幂后的正确结果。<a href="#fnref19" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn20"><p>原笔记此处简记为 <span class="tex-math">\le</span>，意指 <span class="tex-math">\lesssim_{s,d}</span>。<a href="#fnref20" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn21"><p>原笔记此处笔误写作 <span class="tex-math">\dfrac{dpk}{d - kp}</span>，按量纲计算应为 <span class="tex-math">\dfrac{dp}{d - kp}</span>。<a href="#fnref21" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn22"><p>原笔记在下面最后一步不等号上方标作 Cauchy–Schwarz，实为直接利用 <span class="tex-math">|\xi| &gt; R</span> 且 <span class="tex-math">t - s &lt; 0</span> 时 <span class="tex-math">(1 + |\xi|^2)^{t - s} \le (1 + R^2)^{t - s}</span> 将因子提出积分号外。<a href="#fnref22" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn23"><p>原笔记此处略去了左端的平方（即右端开方）以及一致有界因子 <span class="tex-math">\|v_n\|_{H^s}^2 \le 4</span>；此外下页第二行将 <span class="tex-math">(1 + |\eta|^2)^{-\frac{d}{2} - 1} = \langle\eta\rangle^{-d - 2}</span> 笔误写作 <span class="tex-math">\langle\eta\rangle^{-\frac{d}{2} - 1}</span>。<a href="#fnref23" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn24"><p>实际上对前文依 <span class="tex-math">\varepsilon</span> 固定下来的任意 <span class="tex-math">R &gt; 0</span>，上式右端均给出与 <span class="tex-math">n</span> 及 <span class="tex-math">|\xi| \le R</span> 无关的有限上界 <span class="tex-math">M(R) &lt; \infty</span>，从而断言成立（不必取 <span class="tex-math">R = 1</span>）。<a href="#fnref24" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn25"><p>此处推导对应 <span class="tex-math">s \ge 0</span>；对 <span class="tex-math">s &lt; 0</span>，由 Peetre 不等式 <span class="tex-math">\langle\xi\rangle^s \le 2^{|s|/2}\langle\xi - \eta\rangle^{|s|}\langle\eta\rangle^s</span>，将下文中 <span class="tex-math">\hat{\varphi}</span> 所乘权重改为 <span class="tex-math">\langle\cdot\rangle^{|s|}</span> 即可（因 <span class="tex-math">\varphi \in \mathcal{S}</span>，仍有 <span class="tex-math">\|\langle\cdot\rangle^{|s|}\hat{\varphi}\|_{L^1} &lt; \infty</span>）。<a href="#fnref25" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn26"><p>原笔记该行积分内误多抄了因子 <span class="tex-math">\mathrm{e}^{2\pi\mathrm{i}x'\cdot\xi'}</span>；对 <span class="tex-math">x'</span> 作 Fourier 变换后该因子即已消去，仅余对 <span class="tex-math">x_1 = t</span> 的一维 Fourier 变换。<a href="#fnref26" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn27"><p>原笔记在该推导的第 1、3、4 行中漏写了 <span class="tex-math">|\hat{\rho}(\xi_1/\langle\xi'\rangle)|^2</span> 的平方（第 2 行已正确写出）。<a href="#fnref27" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn28"><p>原注此处将第 <span class="tex-math">d-1</span> 个特征值笔误写作 <span class="tex-math">\lambda_d</span>；因方阵为 <span class="tex-math">(d-1)\times(d-1)</span> 阶，应为 <span class="tex-math">\lambda_{d-1}</span>。此外仅当 <span class="tex-math">S</span> 在 <span class="tex-math">x_0</span> 处的切超平面水平（如 <span class="tex-math">x_0 = 0</span> 处 <span class="tex-math">\nabla\phi(0)=0</span>）时，该 Hessian 矩阵的特征值与行列式才直接等于主曲率与 Gauss 曲率。<a href="#fnref28" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn29"><p>原注此处写作 <span class="tex-math">\Phi(x', \eta) = x' \cdot \eta = x_1\eta_1 + \dots + x_{d-1}\eta_{d-1} + \phi(x_1, \dots, x_{d-1})\eta_d</span>，意即 <span class="tex-math">(x', \phi(x')) \cdot \eta</span>（并可将常数 <span class="tex-math">-2\pi</span> 吸收进参数或符号中）。<a href="#fnref29" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn30"><p>原注括号内示意性写成了分块矩阵；严格而言 <span class="tex-math">\Phi(x', \eta_N) = \phi(x')</span> 仅依赖于 <span class="tex-math">x' \in \mathbb{R}^{d-1}</span>，其关于 <span class="tex-math">x'</span> 的 Hessian 矩阵直接就是 <span class="tex-math">(d-1)\times(d-1)</span> 方阵 <span class="tex-math">\left(\frac{\partial^2\phi}{\partial x_j \partial x_k}\right)(0)</span>，由原点处 Gauss 曲率非零即知其行列式非零。<a href="#fnref30" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn31"><p>此处 <span class="tex-math">L^*</span> 表示形式转置微分算子，作用于光滑紧支撑函数 <span class="tex-math">g</span> 时即 <span class="tex-math">L^* g = \dfrac{\mathrm{i}}{\lambda}\nabla \cdot \left(\dfrac{\nabla\Phi}{|\nabla\Phi|^2} g\right)</span>。<a href="#fnref31" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn32"><p>原注此处初记作 <span class="tex-math">I_0(\lambda)</span> 且相函数变量暂写作 <span class="tex-math">\Phi(y)</span>，下文均统一记为 <span class="tex-math">I(\lambda)</span> 与 <span class="tex-math">\Phi(\xi)</span>。<a href="#fnref32" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn33"><p>原注此处笔误写作 <span class="tex-math">\lesssim \xi^{k+1}</span>，按定积分上界应为 <span class="tex-math">\delta^{k+1}</span>（见下页合并估计）。<a href="#fnref33" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn34"><p>严格而言，分部积分所得形式转置算子带有负号，即 <span class="tex-math">L^* g = -\dfrac{\partial}{\partial\xi}\left(\dfrac{g}{\mathrm{i}\lambda\Phi'}\right)</span>；此处省略负号不影响绝对值估计。<a href="#fnref34" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn35"><p>注：按形式转置严格计算 <span class="tex-math">L^*(\xi^k) = -\dfrac{\,\mathrm{d}}{\,\mathrm{d}\xi}\left(\dfrac{\xi^k}{\mathrm{i}\lambda\Phi'}\right)</span>，由 <span class="tex-math">(\Phi')^{-1} \sim \xi^{-1}</span> 量级同样为 <span class="tex-math">\lambda^{-1}\xi^{k-2}</span>。<a href="#fnref35" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn36"><p>严格而言，下列推导应保留归一化光滑振幅 <span class="tex-math">b_k(\lambda, x, y) := (1 + \lambda)^k \partial_\lambda^k a(\lambda, x, y)</span> 在积分号内并对 <span class="tex-math">j + k = \alpha</span> 各项取绝对值求和：由 <span class="tex-math">|\partial_y^\gamma \partial_\lambda^m b_k| \lesssim (1 + \lambda)^{-m}</span>，对 <span class="tex-math">\int \mathrm{e}^{\mathrm{i}\lambda\widetilde{\Phi}(x, y)} b_k(\lambda, x, y)\,\mathrm{d}y</span> 应用 Thm 2.5.2 即得每项受 <span class="tex-math">(1 + \lambda)^{-\frac{1}{2} - j} \cdot (1 + \lambda)^{-k} = (1 + \lambda)^{-\frac{1}{2} - \alpha}</span> 控制。<a href="#fnref36" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn37"><p>严格按链式法则应为 <span class="tex-math">\partial_x\bigl(\mathrm{e}^{\mathrm{i}\lambda\widetilde{\Phi}(x, y)}\bigr) = \mathrm{i}\lambda\bigl(-(y - y(x))y'(x)\psi(x, y) + \frac{1}{2}(y - y(x))^2\partial_x\psi(x, y)\bigr)\mathrm{e}^{\mathrm{i}\lambda\widetilde{\Phi}(x, y)}</span>；原注此处略去了因子 <span class="tex-math">\mathrm{e}^{\mathrm{i}\lambda\widetilde{\Phi}(x, y)}</span> 及常数系数 <span class="tex-math">-1, \frac{1}{2}</span>。<a href="#fnref37" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn38"><p>原注此处写为 <span class="tex-math">y'(x) = -\bigl(\frac{\Phi_{xy}}{\Phi_y}(x, y)\bigr)(y - y(x))</span> 并标示括号内非零；严格而言 <span class="tex-math">\Phi_y(x, y)</span> 在 <span class="tex-math">y = y(x)</span> 处为零，因此 <span class="tex-math">\Phi_{xy}/\Phi_y</span> 在 <span class="tex-math">y = y(x)</span> 处奇异而非光滑有界。标准的严格处理是利用 <span class="tex-math">\partial_x\widetilde{\Phi}(x, y) = \Phi_x(x, y) - \Phi_x(x, y(x)) = (y - y(x))g(x, y)</span> 与 <span class="tex-math">\partial_y\widetilde{\Phi}(x, y) = \Phi_y(x, y) = (y - y(x))h(x, y)</span>（其中 <span class="tex-math">h(x, y) \neq 0</span>），写出 <span class="tex-math">\partial_x\bigl(\mathrm{e}^{\mathrm{i}\lambda\widetilde{\Phi}}\bigr) = \frac{g(x, y)}{h(x, y)}\partial_y\bigl(\mathrm{e}^{\mathrm{i}\lambda\widetilde{\Phi}}\bigr)</span>，再对 <span class="tex-math">y</span> 作一次分部积分即可消去 <span class="tex-math">\lambda</span>，直接化归为 <span class="tex-math">\beta = 0</span> 的情形。<a href="#fnref38" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn39"><p>原注此处两处指数中漏写了因子 <span class="tex-math">\lambda</span>，现予补齐。<a href="#fnref39" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn40"><p>将 <span class="tex-math">\widetilde{a}(\lambda, \xi')</span> 归一化为 <span class="tex-math">(1 + \lambda)^{\frac{1 + \alpha_1}{2}}\widetilde{a}(\lambda, \xi')</span> 即可套用 <span class="tex-math">d - 1</span> 维归纳假设；两端同除以 <span class="tex-math">(1 + \lambda)^{\frac{1 + \alpha_1}{2}}</span> 即得最终估计 <span class="tex-math">(1 + \lambda)^{-\frac{1 + \alpha_1}{2} - \frac{(d - 1) + |\alpha'|}{2}} = (1 + \lambda)^{-\frac{d + |\alpha|}{2}}</span>。<a href="#fnref40" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn41"><p>原注分部积分结果中略去了负号与求导系数 <span class="tex-math">(\alpha_1 - 1)</span>，不影响量级估计。此外当 <span class="tex-math">\alpha_1 \ge 3</span> 时第二项仍出现，此时剩余总次数 <span class="tex-math">|\alpha| - 2</span> 仍为奇数，对 <span class="tex-math">|\alpha|</span> 归纳同样可得衰减 <span class="tex-math">\lambda^{-1}\cdot\lambda^{-\frac{d + 1 + (|\alpha| - 2)}{2}} = \lambda^{-\frac{d + 1 + |\alpha|}{2}}</span>。<a href="#fnref41" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn42"><p>此处指前文问题 (1)，即如何通过局部坐标变换将一般相函数化为标准二次型 <span class="tex-math">Q(\xi)</span>。<a href="#fnref42" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn43"><p>原注此处笔误写作 <span class="tex-math">\nabla_x\Phi(0, 0) = 0</span>，由下一行隐函数定理条件知应为 <span class="tex-math">\nabla_y\Phi(0, 0) = 0</span>。<a href="#fnref43" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn44"><p>类比 Corollary 2.5.1，一般情形下对 <span class="tex-math">x</span> 求导时需先提取驻相因子 <span class="tex-math">\mathrm{e}^{-\mathrm{i}\lambda\Phi(x, y(x))}</span>，即 <span class="tex-math">\left|\partial_\lambda^\alpha \partial_x^\gamma\left(\mathrm{e}^{-\mathrm{i}\lambda\Phi(x, y(x))} I(x, \lambda)\right)\right| \lesssim_{\alpha, \gamma} (1 + \lambda)^{-\frac{d}{2} - \alpha}</span>。<a href="#fnref44" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn45"><p>原注此处写作 <span class="tex-math">\widetilde{N}(\varepsilon, \lambda) \lesssim \operatorname{Vol}(B) + \lambda^d \sum_{j \in \mathbb{Z}^d \setminus \{0\}} (1 + |\lambda j|)^{-\frac{d+1}{2}}(1 + |\varepsilon j|)^{-N}</span>，漏写了主项因子 <span class="tex-math">\lambda^d</span>，且后续实际估计的是余项 <span class="tex-math">\widetilde{N}(\varepsilon, \lambda) - \operatorname{Vol}(B)\lambda^d</span>。<a href="#fnref45" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
