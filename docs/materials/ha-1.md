---
pageClass: material-page
title: "调和分析第 1 讲　Hardy–Littlewood 极大函数"
---

# 调和分析第 1 讲　Hardy–Littlewood 极大函数

<div class="exam-links">

[全部资料](/materials/) · [调和分析](/math/harmonic-analysis/) · [下载 PDF（263 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/notes/pdf/ha-1.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/notes/ha-1.tex)

</div>

> **课程笔记**　极大算子的弱型估计、覆盖引理与几乎处处收敛。 据 zhangjy9610.me 收录的 USTC 学习资料排印。

## Hardy–Littlewood 极大函数

### 逼近恒等的点态收敛

<div class="exam-body" v-pre>
<p><strong>定义</strong> 设 <span class="tex-math">\phi \in L^1(\mathbb{R}^d)</span>，<span class="tex-math">\int \phi = 1</span>，<span class="tex-math">\forall \varepsilon&gt; 0</span> 令 <span class="tex-math">\phi_\varepsilon(x) = \frac{1}{\varepsilon^d}\phi\left(\frac{x}{\varepsilon}\right)</span>，则称 <span class="tex-math">\{\phi_\varepsilon\}_{\varepsilon&gt; 0}</span> 是一族“逼近恒等”。</p>
<p>之所以称 <span class="tex-math">\{\phi_\varepsilon\}</span> 为“逼近恒等”，是因为用 <span class="tex-math">\phi</span> 与若干 <span class="tex-math">L^p</span> 函数 <span class="tex-math">f</span> 卷积后，<span class="tex-math">\varepsilon\to 0</span> 时，<span class="tex-math">\phi_\varepsilon* f</span> 会以某种方式趋近于 <span class="tex-math">f</span>。在 PDE 中，我们常取 <span class="tex-math tex-display">\phi(x) = C \exp\left(\frac{1}{|x|^2 - 1}\right)\chi_{\{|x| \le 1\}},</span> <span class="tex-math">\phi_\varepsilon* f</span>（<span class="tex-math">f</span> 为若干 <span class="tex-math">L^p</span> 或 Sobolev 函数）会是光滑函数（卷积的性质，因为 <span class="tex-math">\phi \in C_c^\infty(\mathbb{R}^d)</span>），且 <span class="tex-math tex-display">\phi_\varepsilon* f \longrightarrow f \quad
\begin{cases}
\text{in } L^p, \\
\text{a.e.},
\end{cases}</span> 从而达到用与粗糙函数相近的“光滑函数”逼近“粗糙函数”本身。</p>
<p>上面的 mollifier 例子中，<span class="tex-math">\phi_\varepsilon* f \to f\ \text{a.e.}</span> 是用到了 <span class="tex-math">\phi</span> 本身的光滑性，但对一般的 <span class="tex-math">\phi \in L^1(\mathbb{R}^d)</span>，并不一定有 <span class="tex-math">\text{a.e.}</span> 收敛，只有 <span class="tex-math">L^p</span> 收敛。</p>
<p><strong>定理 1.2（Thm 1.1.1）</strong> 设 <span class="tex-math">\{\phi_\varepsilon\}_{\varepsilon&gt; 0}</span> 是一族逼近恒等，则对任意 <span class="tex-math">f \in L^p(\mathbb{R}^d)</span>（<span class="tex-math">1 \le p &lt; \infty</span>），有 <span class="tex-math tex-display">\|\phi_\varepsilon* f - f\|_{L^p} \longrightarrow 0 \quad \text{as } \varepsilon\to 0^+.</span></p>
<p><strong>证明：</strong> 首先计算： <span class="tex-math tex-display">\begin{align*}
(\phi_\varepsilon* f)(x) - f(x) &amp;= \int_{\mathbb{R}^d} f(x-y)\phi_\varepsilon(y)\,\mathrm{d}y - \int_{\mathbb{R}^d} f(x)\phi(y)\,\mathrm{d}y \\
&amp;= \frac{1}{\varepsilon^d}\int_{\mathbb{R}^d} f(x-y)\phi\left(\frac{y}{\varepsilon}\right)\,\mathrm{d}y - \int_{\mathbb{R}^d} f(x)\phi(y)\,\mathrm{d}y \\
&amp;\overset{z = y/\varepsilon}{=} \int_{\mathbb{R}^d} f(x - \varepsilon z)\phi(z)\,\mathrm{d}z - \int_{\mathbb{R}^d} f(x)\phi(y)\,\mathrm{d}y \\
&amp;= \int_{\mathbb{R}^d} \phi(z)\bigl(f(x - \varepsilon z) - f(x)\bigr)\,\mathrm{d}z.
\end{align*}</span> 由 <span class="tex-math">L^p</span>（<span class="tex-math">1 \le p &lt; \infty</span>）范数的平移连续性得<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a>：<span class="tex-math">\forall \varepsilon&gt; 0</span>，<span class="tex-math">\exists \delta &gt; 0</span>，s.t. <span class="tex-math">\forall |h| &lt; \delta</span>， <span class="tex-math tex-display">\|f(\cdot + h) - f(\cdot)\|_p &lt; \frac{\varepsilon}{2}.</span> 又由于 <span class="tex-math">\int \phi = 1</span>，<span class="tex-math">\phi \in L^1</span> 知，对固定的 <span class="tex-math">\delta &gt; 0</span>，<span class="tex-math">\exists t</span> 充分小，使得 <span class="tex-math tex-display">\int_{|z| \ge \frac{\delta}{t}} |\phi(z)|\,\mathrm{d}z \le \frac{\varepsilon}{4\|f\|_p}.</span> 因此， <span class="tex-math tex-display">\begin{align*}
\|\phi_\varepsilon* f - f\|_{L^p} &amp;\le \int_{|z| &lt; \frac{\delta}{t}} |\phi(z)| \cdot \|f(\cdot + \varepsilon z) - f(\cdot)\|_{L^p}\,\mathrm{d}z + 2\|f\|_p \int_{|y| \ge \frac{\delta}{t}} |\phi(y)|\,\mathrm{d}y \\
&amp;\le \frac{\varepsilon}{2} + \frac{\varepsilon}{2} = \varepsilon.
\end{align*}</span></p>
<p>从而 <span class="tex-math">\exists</span> 子列 <span class="tex-math">\varepsilon_k \to 0^+</span>，s.t. <span class="tex-math">\phi_{\varepsilon_k} * f \to f\ \text{a.e.}</span> 但何时能使全序列收敛？这需要对 <span class="tex-math">\phi_\varepsilon* f</span> 的上界有一个一致的（与 <span class="tex-math">\varepsilon</span> 无关的）控制，而这个控制可以用 Hardy–Littlewood 极大函数完成。</p>
<p><strong>定义</strong> 设 <span class="tex-math">f \in L^1_{\mathrm{loc}}(\mathbb{R}^d)</span>，定义其 Hardy–Littlewood 极大函数为<a href="#fn2" class="footnote-ref" id="fnref2" role="doc-noteref"><sup>2</sup></a> <span class="tex-math tex-display">Mf(x) = \sup_{r &gt; 0} \frac{1}{\mathcal{L}^n(B(x,r))} \int_{B(x,r)} |f(y)|\,\mathrm{d}y = \sup_{r &gt; 0} \frac{1}{v_n r^n} \int_{|y| &lt; r} |f(x-y)|\,\mathrm{d}y.</span></p>
<p>此时，我们观察到 <span class="tex-math">K(x) = \frac{1}{v_n}\chi_{B(0,1)}(x) \in L^1(\mathbb{R}^d)</span> 且 <span class="tex-math">\int K(x) = 1</span>，于是 <span class="tex-math">K_\varepsilon(x) = \varepsilon^{-d} K\left(\frac{x}{\varepsilon}\right)</span> 也是一族逼近恒等，从而 <span class="tex-math tex-display">Mf(x) = \sup_{\varepsilon&gt; 0} (|f| * K_\varepsilon)(x).</span> 此时，我们猜测，若卷积核 <span class="tex-math">\phi</span> 是径向且递减的 <span class="tex-math">L^1</span> 函数，H–L 极大函数 <span class="tex-math">Mf</span> 也可以一致地控制住 <span class="tex-math">(f * \phi_\varepsilon)(x)</span>。</p>
<p><strong>定理 1.4（Thm 1.1.2）</strong> 设 <span class="tex-math">\phi(x) \in L^1(\mathbb{R}^d)</span>，径向、非负、递减，则 <span class="tex-math tex-display">\sup_{\varepsilon&gt; 0} |\phi_\varepsilon* f(x)| \le \|\phi\|_{L^1} Mf(x).</span></p>
<p><strong>证明：</strong> 只证 <span class="tex-math">\phi(x)</span> 是简单函数的情形。对一般满足如上条件的 <span class="tex-math">\phi</span>，我们可以找一列简单函数 <span class="tex-math">\phi^n \uparrow \phi\ \text{a.e.}</span>，从而可用 <span class="tex-math">\phi^n</span> 的结论逼近 <span class="tex-math">\phi</span> 的结论，具体细节略去。</p>
<p>设 <span class="tex-math">\phi(x) = \sum_j a_j \chi_{B_{r_j}}(x)</span>，<span class="tex-math">a_j &gt; 0</span>，则 <span class="tex-math tex-display">\begin{align*}
(\phi * f)(x) &amp;= \sum_j a_j (\chi_{B_{r_j}} * f)(x) = \sum_j a_j |B_{r_j}| \cdot \left(\frac{1}{|B_{r_j}|}\chi_{B_{r_j}} * f\right)(x) \\
&amp;\le \left(\sum_j a_j |B_{r_j}|\right) \cdot Mf(x) = \|\phi\|_{L^1} Mf(x).
\end{align*}</span></p>
<p>由此定理，再结合下面将要证明的 H–L 极大函数 <span class="tex-math">L^p</span> 有界性定理即得结论。</p>
<p>下面引进一个概念（强 <span class="tex-math">L^p \to L^q</span> / 弱 <span class="tex-math">L^p \to L^q</span> 有界）：</p>
<p><strong>定义</strong> 设 <span class="tex-math">(X,\mu)</span>，<span class="tex-math">(Y,\nu)</span> 是测度空间，<span class="tex-math">T : L^p(X,\mu) \longrightarrow \{f : Y \to \mathbb{C}\mid f \text{ 是 } \nu\text{-可测函数}\}</span>。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>称 <span class="tex-math">T</span> 是弱 <span class="tex-math">(p,q)</span> 有界的（<span class="tex-math">q &lt; \infty</span>），若 <span class="tex-math tex-display">\nu\{y \in Y \mid |Tf(y)| &gt; \alpha\} \le \left(\frac{C\|f\|_p}{\alpha}\right)^q.</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>称 <span class="tex-math">T</span> 是强 <span class="tex-math">(p,q)</span> 有界的，若 <span class="tex-math tex-display">\|Tf\|_q \le C\|f\|_p.</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>弱 <span class="tex-math">(p,\infty)</span> 有界的定义与强 <span class="tex-math">(p,\infty)</span> 一样。</p>
</dd>
</dl>
<p><strong>习题</strong> 证明：强 <span class="tex-math">(p,q) \implies</span> 弱 <span class="tex-math">(p,q)</span>。</p>
<p>借此概念，我们可以引入如下定理：</p>
<p><strong>定理 1.7（Thm 1.1.3）</strong> 设 <span class="tex-math">\{T_\varepsilon\}_{\varepsilon&gt; 0}</span> 是 <span class="tex-math">L^p(X,\mu)</span> 上的一族线性算子，令 <span class="tex-math">T^* f(x) = \sup_{\varepsilon&gt; 0} |T_\varepsilon f(x)|</span>。若 <span class="tex-math">T^*</span> 是弱 <span class="tex-math">(p,q)</span> 的，则（对某个 <span class="tex-math">\varepsilon_0</span>） <span class="tex-math tex-display">\mathcal{F} = \left\{f \in L^p(X,\mu) \;\middle|\; \lim_{\varepsilon\to \varepsilon_0} T_\varepsilon f(x) = f(x)\ \text{a.e.}\right\}</span> 是 <span class="tex-math">L^p(X,\mu)</span> 中的闭集。</p>
<p>先假设定理 1.7 正确，此时取 <span class="tex-math">(X,\mu) = (\mathbb{R}^d,\mathcal{L}^d)</span>，<span class="tex-math">T_\varepsilon f(x) = (\phi_\varepsilon* f)(x)</span>，易知 <span class="tex-math">\forall f \in C_c^\infty(\mathbb{R}^d)</span>，<span class="tex-math">T_\varepsilon f \to f\ \text{a.e.}</span> as <span class="tex-math">\varepsilon\to 0^+</span>，而 <span class="tex-math">C_c^\infty \overset{\text{dense}}{\longrightarrow} L^p</span>（<span class="tex-math">1 \le p &lt; \infty</span>）。故我们只需证 H–L 极大函数是弱 <span class="tex-math">(p,q)</span> 的，若 <span class="tex-math">\phi</span> 满足定理 1.4 的条件，由定理 1.4 得 <span class="tex-math">T^*</span> 是弱 <span class="tex-math">(p,q)</span> 的，再由定理 1.7 知 <span class="tex-math tex-display">C_c^\infty \subseteq \mathcal{F} \subseteq L^p \overset{\mathcal{F}\text{ 闭}}{\Longrightarrow} \overline{\mathcal{F}} = \mathcal{F} = L^p \implies \forall f \in L^p,\ \phi_\varepsilon* f \to f\ \text{a.e. as } \varepsilon\to 0^+.</span> 于是我们现在的任务只有：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明定理 1.7；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>证明 H–L 极大算子弱 <span class="tex-math">(p,q)</span>。</p>
</dd>
</dl>
<p><strong>定理 1.7 的证明：</strong> 设 <span class="tex-math">f_n \in \mathcal{F}</span>，<span class="tex-math">f_n \to f</span> in <span class="tex-math">L^p(X,\mu)</span>，则 <span class="tex-math">T_\varepsilon f_n(x) \to f_n(x)\ \text{a.e.}</span>（<span class="tex-math">\varepsilon\to \varepsilon_0</span>）。于是对任意 <span class="tex-math">\alpha &gt; 0</span>，由 <span class="tex-math">T_\varepsilon f_n \to f_n\ \text{a.e.}</span> 有 <span class="tex-math tex-display">\begin{align*}
&amp;\mu\left\{x \in X \;\middle|\; \limsup_{\varepsilon\to \varepsilon_0} |T_\varepsilon f(x) - f(x)| &gt; \alpha\right\} \\
&amp;\qquad \le \mu\left\{x \in X \;\middle|\; \limsup_{\varepsilon\to \varepsilon_0} |T_\varepsilon(f - f_n)(x) - (f - f_n)(x)| &gt; \alpha\right\} \\
&amp;\qquad \le \mu\left\{x \in X \;\middle|\; T^*(f - f_n)(x) &gt; \frac{\alpha}{2}\right\} + \mu\left\{x \in X \;\middle|\; |(f - f_n)(x)| &gt; \frac{\alpha}{2}\right\} \\
&amp;\qquad \le \underbrace{\left(\frac{2C}{\alpha}\|f - f_n\|_p\right)^q}_{T^*\text{ 弱 }(p,q)} + \underbrace{\left(\frac{2}{\alpha}\|f_n - f\|_p\right)^p}_{\text{Chebyshev 不等式}} \longrightarrow 0 \quad \text{as } n \to \infty.
\end{align*}</span> 因此， <span class="tex-math tex-display">\begin{align*}
&amp;\mu\left\{x \in X \;\middle|\; \limsup_{\varepsilon\to \varepsilon_0} |T_\varepsilon f(x) - f(x)| &gt; 0\right\} \\
&amp;\qquad \le \sum_{k=1}^\infty \mu\left\{x \in X \;\middle|\; \limsup_{\varepsilon\to \varepsilon_0} |T_\varepsilon f(x) - f(x)| &gt; \frac{1}{k}\right\} = 0.
\end{align*}</span></p>
</div>

### Marcinkiewicz 插值定理

<div class="exam-body" v-pre>
<p>现在我们只需证明 Hardy–Littlewood 极大函数是弱 <span class="tex-math">(1,1)</span>、强 <span class="tex-math">(p,p)</span> 的（<span class="tex-math">1 &lt; p \le \infty</span>）。若证得以上结论，则我们可以得出：</p>
<p><strong>推论 1.8（Cor 1.2.1）</strong> 设 <span class="tex-math">\phi \in L^1(\mathbb{R}^d)</span>，<span class="tex-math">\phi</span> 有径向、非负、递减的 <span class="tex-math">L^1</span> 控制函数 <span class="tex-math">\psi</span>，<span class="tex-math">f \in L^p</span>（<span class="tex-math">1 \le p &lt; \infty</span>），则 <span class="tex-math tex-display">(\phi_\varepsilon* f)(x) \longrightarrow f(x) \cdot \int \phi \quad \text{a.e. as } \varepsilon\to 0^+.</span></p>
<p><strong>定理 1.9（Thm 1.2.1）</strong> <span class="tex-math">Mf</span> 是弱 <span class="tex-math">(1,1)</span>、强 <span class="tex-math">(p,p)</span> 的（<span class="tex-math">1 &lt; p \le \infty</span>）。</p>
<p>先证弱 <span class="tex-math">(1,1)</span>，这需要用到 Vitali 覆盖引理：</p>
<p><strong>引理 1.10（Vitali 覆盖引理, Lemma 1.2.1）</strong> 设 <span class="tex-math">\{B_1, \dots, B_k\}</span> 是 <span class="tex-math">\mathbb{R}^d</span> 中有限个开球，则存在子集 <span class="tex-math">\{B_{j_1}, \dots, B_{j_\ell}\}</span>，其中任两球不交，且 <span class="tex-math tex-display">\sum_{r=1}^\ell |B_{j_r}| \ge \frac{1}{3^d}\left|\bigcup_{i=1}^k B_i\right|.</span></p>
<p><strong>证明：</strong> 不妨设 <span class="tex-math">|B_1| \ge \dots \ge |B_k|</span>。下面归纳构造 <span class="tex-math">\{B_{j_1}, \dots, B_{j_\ell}\}</span>：<span class="tex-math">j_1 = 1</span> 已构造，设 <span class="tex-math">j_1, j_2, \dots, j_{\ell-1}</span> 已经选取好了，现取 <span class="tex-math tex-display">j_\ell = \inf\left\{s &gt; j_{\ell-1} \;\middle|\; B_s \cap \bigcup_{m=1}^{\ell-1} B_{j_m} = \emptyset\right\}.</span> 由于总共只有有限个球，所以如上操作必然在有限步内停止。现在注意到，若 <span class="tex-math">m \notin \{j_1, \dots, j_\ell\}</span>，则 <span class="tex-math">B_m</span> 必与某比它大的 <span class="tex-math">B_{j_r}</span> 相交（<span class="tex-math">j_r &lt; m</span>），这样 <span class="tex-math">3B_{j_r} \supset B_m</span>。于是， <span class="tex-math tex-display">\left|\bigcup_{i=1}^k B_i\right| \le \left|\bigcup_{r=1}^\ell 3B_{j_r}\right| \le 3^d \sum_{r=1}^\ell |B_{j_r}|. </span></p>
<p>在证明弱 <span class="tex-math">(1,1)</span> 时，为了计算上的方便，我们令 <span class="tex-math tex-display">\widetilde{M}f(x) = \sup_{B \ni x} \frac{1}{|B|} \int_B |f(y)|\,\mathrm{d}y.</span></p>
<p><strong>习题</strong> <span class="tex-math">\widetilde{M}</span> 弱 <span class="tex-math">(1,1)</span>、强 <span class="tex-math">(p,p)</span> 均与 <span class="tex-math">M</span> 等价。</p>
<p><strong>Claim.</strong> <span class="tex-math">|\{\widetilde{M}f &gt; \alpha\}| \le \frac{3^d}{\alpha} \int_{\{\widetilde{M}f &gt; \alpha\}} |f(y)|\,\mathrm{d}y \le \frac{3^d}{\alpha}\|f\|_{L^1}</span>。</p>
<p><strong>Claim 的证明：</strong> 首先，<span class="tex-math">E_\alpha = \{x \in \mathbb{R}^d \mid \widetilde{M}f(x) &gt; \alpha\}</span> 是开集。事实上，<span class="tex-math">\forall x \in E_\alpha</span>，<span class="tex-math">\exists B_x \ni x</span>，s.t. <span class="tex-math">\fint_{B_x} |f| &gt; \alpha</span>，从而 <span class="tex-math">B_x</span> 中任一点处 <span class="tex-math">\widetilde{M}f &gt; \alpha \implies B_x \subseteq E_\alpha \implies E_\alpha</span> 开。</p>
<p>设 <span class="tex-math">K</span> 是 <span class="tex-math">E_\alpha</span> 的紧子集，<span class="tex-math">\forall x \in K</span>，<span class="tex-math">\exists B_x \ni x</span>，使得 <span class="tex-math">\frac{1}{|B_x|}\int_{B_x} |f(y)|\,\mathrm{d}y &gt; \alpha</span>。由 <span class="tex-math">K</span> 紧知，<span class="tex-math">K</span> 可由 <span class="tex-math">\{B_x\}_{x \in K}</span> 有限覆盖，设 <span class="tex-math">K \subset \bigcup_{i=1}^k B_{x_i}</span>。由 Vitali 覆盖引理知，存在两两不交的子族 <span class="tex-math">\{B_{x_{j_1}}, \dots, B_{x_{j_\ell}}\}</span>，使得 <span class="tex-math tex-display">|K| \le \left|\bigcup_{i=1}^k B_{x_i}\right| \le 3^d \sum_{i=1}^\ell |B_{x_{j_i}}| \le \frac{3^d}{\alpha} \sum_{i=1}^\ell \int_{B_{x_{j_i}}} |f(y)|\,\mathrm{d}y \le \frac{3^d}{\alpha} \int_{E_\alpha} |f(y)|\,\mathrm{d}y.</span> 对全体紧子集 <span class="tex-math">K \subset E_\alpha</span> 取 <span class="tex-math">\sup</span> 即得（因 Lebesgue 测度内正则），从而弱 <span class="tex-math">(1,1)</span> 证毕。</p>
<p>显然，<span class="tex-math">Mf</span> 是 <span class="tex-math">(\infty,\infty)</span> 型的，于是由下面的 Marcinkiewicz 插值定理即可证明 <span class="tex-math">M</span> 强 <span class="tex-math">(p,p)</span>（<span class="tex-math">1 &lt; p &lt; \infty</span>）。</p>
<p><strong>定理 1.12（Marcinkiewicz 插值, Thm 1.2.2）</strong> 设 <span class="tex-math">(X,\mu)</span>，<span class="tex-math">(Y,\nu)</span> 是两个测度空间，<span class="tex-math">1 \le p_0 &lt; p_1 \le \infty</span>，设 <span class="tex-math tex-display">T : L^{p_0}(X,\mu) + L^{p_1}(X,\mu) \longrightarrow \{f : Y \to \mathbb{C}\mid f \text{ 为 } \nu\text{-可测函数}\}</span> 是弱 <span class="tex-math">(p_0,p_0)</span>、弱 <span class="tex-math">(p_1,p_1)</span> 的次线性算子※，则 <span class="tex-math">\forall p_0 &lt; p &lt; p_1</span>，<span class="tex-math">T</span> 是强 <span class="tex-math">(p,p)</span> 的。</p>
<p><a href="#fn3" class="footnote-ref" id="fnref3" role="doc-noteref"><sup>3</sup></a></p>
<p><strong>证明：</strong> 给定 <span class="tex-math">f \in L^p</span>，<span class="tex-math">\forall \alpha &gt; 0</span>，<span class="tex-math">f</span> 可作分拆 <span class="tex-math">f = f_0 + f_1</span>，其中 <span class="tex-math tex-display">f_0 = f\chi_{\{|f(x)| &gt; c\alpha\}}, \qquad f_1 = f\chi_{\{|f(x)| \le c\alpha\}},</span> <span class="tex-math">c</span> 是待定的正常数。则 <span class="tex-math">f_0 \in L^{p_0}(\mu)</span>，<span class="tex-math">f_1 \in L^{p_1}(\mu)</span>，且 <span class="tex-math">|Tf(x)| \le |Tf_0(x)| + |Tf_1(x)|</span>。从而<a href="#fn4" class="footnote-ref" id="fnref4" role="doc-noteref"><sup>4</sup></a> <span class="tex-math tex-display">\mu\{x : |Tf(x)| &gt; \alpha\} \le \mu\left\{x : |Tf_0(x)| &gt; \frac{\alpha}{2}\right\} + \mu\left\{x : |Tf_1(x)| &gt; \frac{\alpha}{2}\right\}.</span></p>
<p>(1) 若 <span class="tex-math">p_1 = \infty</span>，则设 <span class="tex-math">\|Tf\|_{L^\infty} \le A_1 \|f\|_{L^\infty}</span>（<span class="tex-math">\forall f \in L^\infty</span>）。此时，取 <span class="tex-math">c = \frac{1}{2A_1}</span>，则 <span class="tex-math tex-display">\mu\left\{x : |Tf_1(x)| &gt; \frac{\alpha}{2}\right\} = 0 \qquad \left(\text{因为 } |Tf_1(x)| \le A_1\|f_1\|_{L^\infty} \le A_1 \cdot \frac{\alpha}{2A_1} = \frac{\alpha}{2}\right),</span> 而 <span class="tex-math">\mu\left\{x : |Tf_0(x)| &gt; \frac{\alpha}{2}\right\} \le \left(\frac{2A_0}{\alpha}\|f_0\|_{p_0}\right)^{p_0}</span>。因此， <span class="tex-math tex-display">\begin{align*}
\|Tf\|_p^p &amp;= \int_0^\infty p \alpha^{p-1} \mu\{x : |Tf(x)| &gt; \alpha\}\,\mathrm{d}\alpha \\
&amp;\le \int_0^\infty p \alpha^{p-1} \frac{2^{p_0} A_0^{p_0}}{\alpha^{p_0}} \|f_0\|_{p_0}^{p_0}\,\mathrm{d}\alpha \\
&amp;= \int_0^\infty p \alpha^{p-1-p_0} \cdot (2A_0)^{p_0} \int_{\{|f(x)| &gt; c\alpha\}} |f(x)|^{p_0}\,\mathrm{d}\mu\,\mathrm{d}\alpha \\
&amp;\overset{\text{Tonelli}}{=} p(2A_0)^{p_0} \int_X |f(x)|^{p_0} \int_0^{|f(x)|/c} \alpha^{p-1-p_0}\,\mathrm{d}\alpha\,\mathrm{d}\mu \\
&amp;= \frac{p}{p - p_0} (2A_0)^{p_0} \cdot (2A_1)^{p - p_0} \|f\|_p^p.
\end{align*}</span></p>
<p>(2) 若 <span class="tex-math">p_1 &lt; \infty</span>，则 <span class="tex-math">\mu\left\{x : |Tf_i(x)| &gt; \frac{\alpha}{2}\right\} \le \left(\frac{2A_i}{\alpha}\|f_i\|_{p_i}\right)^{p_i}</span>（<span class="tex-math">i = 0,1</span>），于是<a href="#fn5" class="footnote-ref" id="fnref5" role="doc-noteref"><sup>5</sup></a> <span class="tex-math tex-display">\begin{align*}
\|Tf\|_p^p &amp;\le \int_0^\infty p \alpha^{p-1-p_0} (2A_0)^{p_0} \int_{\{x : |f(x)| &gt; c\alpha\}} |f(x)|^{p_0}\,\mathrm{d}\mu\,\mathrm{d}\alpha \\
&amp;\quad + \int_0^\infty p \alpha^{p-1-p_1} (2A_1)^{p_1} \int_{\{x : |f(x)| \le c\alpha\}} |f(x)|^{p_1}\,\mathrm{d}\mu\,\mathrm{d}\alpha \\
&amp;= \left(\frac{p}{p - p_0} \cdot \frac{(2A_0)^{p_0}}{c^{p - p_0}} + \frac{p}{p_1 - p} \cdot \frac{(2A_1)^{p_1}}{c^{p - p_1}}\right) \|f\|_p^p.
\end{align*}</span></p>
<p>于是我们证明了 Hardy–Littlewood 极大算子是强 <span class="tex-math">(p,p)</span>（<span class="tex-math">1 &lt; p \le \infty</span>）、弱 <span class="tex-math">(1,1)</span> 的次线性算子。</p>
<p><strong>注（原注页边补充提纲）</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>逼近恒等与 Lebesgue 微分定理；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>不强 <span class="tex-math">L^1</span> 有界的反例；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">L \log L</span> 有界。</p>
</dd>
</dl>
<h3 id="极大函数与-a_p-权">极大函数与 <span class="tex-math">A_p</span> 权</h3>
<p>设 <span class="tex-math">\mu</span> 为 <span class="tex-math">\mathbb{R}^d</span> 上的正值 Borel 测度，我们可以类似定义<a href="#fn6" class="footnote-ref" id="fnref6" role="doc-noteref"><sup>6</sup></a> <span class="tex-math tex-display">(M_\mu f)(x) = \sup_{B \ni x} \frac{1}{\mu(B)} \int_B |f(y)|\,\mathrm{d}\mu(y), \qquad \forall f \in L^1_{\mathrm{loc}}(\mu).</span></p>
<p>问：为什么要把 Lebesgue 测度换成一般的 Borel 测度讨论？</p>
<p>这是因为我们接下来要讨论含权的极大函数，设权函数 <span class="tex-math">w(x) \ge 0</span>，则 <span class="tex-math">\,\mathrm{d}\mu = w(x)\,\mathrm{d}x</span> 也即定义了一个 <span class="tex-math">\mathbb{R}^d</span> 上的正值 Borel 测度。在实际应用中 <span class="tex-math">w(x)</span> 常取作 <span class="tex-math">|x|^a</span>，以得到奇异积分或 Sobolev 估计。</p>
<p>接下来，我们希望加权极大函数仍有 <span class="tex-math">L^p</span> 有界性。从之前的证明，我们知道这依赖于弱 <span class="tex-math">(1,1)</span>，而要成立弱 <span class="tex-math">(1,1)</span>，我们必须对测度 <span class="tex-math">\mu</span> 作出如下要求： <span class="tex-math tex-display">\mu(2B) \le A\,\mu(B), \qquad \forall\text{ 球 } B \subseteq \mathbb{R}^d.</span> 在此条件下：</p>
<p><strong>命题 1.14（Prop 1.3.1）</strong> 设 <span class="tex-math">\mu</span> 满足如上条件，则 <span class="tex-math tex-display">\begin{align*}
\mu\{x \in \mathbb{R}^d \mid (M_\mu f)(x) &gt; \alpha\} &amp;\le C_A \frac{1}{\alpha}\|f\|_{L^1(\mu)}, &amp;&amp; \forall \alpha &gt; 0, \\
\|M_\mu f\|_{L^p(\mu)} &amp;\le C_{p,A}\|f\|_{L^p(\mu)}, &amp;&amp; 1 &lt; p \le \infty.
\end{align*}</span></p>
<p><strong>证明：</strong> 留作习题。</p>
<p>设 <span class="tex-math">w \ge 0</span> 是 <span class="tex-math">\mathbb{R}^d</span> 上的可测函数，我们希望：<span class="tex-math">\forall 1 &lt; p &lt; \infty</span>，<span class="tex-math">\forall f \in L^p(w)</span>， <span class="tex-math tex-display">\int_{\mathbb{R}^d} (Mf)^p w(x)\,\mathrm{d}x \lesssim_p \int_{\mathbb{R}^d} |f|^p w(x)\,\mathrm{d}x.</span> 即使无法做到强 <span class="tex-math">L^p</span>，那么也要求弱 <span class="tex-math">L^p</span>： <span class="tex-math tex-display">w\{Mf &gt; \alpha\} \lesssim_p \frac{1}{\alpha^p} \int |f|^p w(x)\,\mathrm{d}x,</span> 其中 <span class="tex-math">w(E) = \int_E w(x)\,\mathrm{d}x</span>。</p>
<p>现假设含权弱 <span class="tex-math">L^p</span> 对 <span class="tex-math">1 \le p &lt; \infty</span> 成立，设 <span class="tex-math">B</span> 为任一球，<span class="tex-math">f \ge 0</span>，且 <span class="tex-math">f(B) := \int_B f(y)\,\mathrm{d}y &gt; 0</span>。令 <span class="tex-math">\alpha \in \left(0, \frac{f(B)}{|B|}\right)</span>，则 <span class="tex-math">B \subseteq \{x \mid M(f\chi_B)(x) &gt; \alpha\}</span>，从而 <span class="tex-math tex-display">\begin{align*}
w(B) &amp;\le w\{x \mid M(f\chi_B)(x) &gt; \alpha\} \\
&amp;\le C_p \cdot \frac{1}{\alpha^p} \int_B |f(y)|^p w(y)\,\mathrm{d}y,
\end{align*}</span> 进而得 <span class="tex-math tex-display">w(B)\left(\frac{f(B)}{|B|}\right)^p \le C_p \int_B |f(y)|^p w(y)\,\mathrm{d}y.</span> 令 <span class="tex-math">f = \chi_E</span>，<span class="tex-math">\forall E</span> 为 <span class="tex-math">B</span> 的可测子集，则 <span class="tex-math tex-display">w(B)\left(\frac{|E|}{|B|}\right)^p \le C_p\, w(E).</span></p>
<p><strong>习题</strong> 从上式证明：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>要么 <span class="tex-math">w &gt; 0\ \text{a.e.}</span>，要么 <span class="tex-math">w = 0\ \text{a.e.}</span>；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>要么 <span class="tex-math">w \in L^1_{\mathrm{loc}}(\mathbb{R}^d)</span>，要么 <span class="tex-math">w = \infty\ \text{a.e.}</span></p>
</dd>
</dl>
<p><strong>证明：</strong> (1) 令 <span class="tex-math">E = \{x \in \mathbb{R}^d \mid w(x) = 0\}</span>，则 <span class="tex-math">w(E) = \int_E w(y)\,\mathrm{d}y \equiv 0</span>。因此上式左边必 <span class="tex-math">= 0</span>：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>要么 <span class="tex-math">\forall</span> 球 <span class="tex-math">B</span>，<span class="tex-math">w(B) = 0 \implies w = 0\ \text{a.e.}</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>要么 <span class="tex-math">|E| = 0 \implies w &gt; 0\ \text{a.e.}</span></p>
</dd>
</dl>
<p>(2) 若 <span class="tex-math">\forall B</span>，<span class="tex-math">w(B) &lt; \infty</span>，则 <span class="tex-math">w \in L^1_{\mathrm{loc}}(\mathbb{R}^d)</span>。否则 <span class="tex-math">\exists B</span>，<span class="tex-math">w(B) = \infty</span>，从而对包含 <span class="tex-math">B</span> 的更大球成立。于是，<span class="tex-math">\forall</span> 正测集 <span class="tex-math">S</span>（至少是小集），<span class="tex-math">\exists</span> 包含 <span class="tex-math">B</span> 与 <span class="tex-math">S</span> 的大球 <span class="tex-math">B'</span> 满足 <span class="tex-math">S \subseteq B'</span>，从而<a href="#fn7" class="footnote-ref" id="fnref7" role="doc-noteref"><sup>7</sup></a> <span class="tex-math tex-display">w(S) = \infty \implies w = \infty\ \text{a.e.} </span></p>
<p>为了使含权极大函数做强/弱 <span class="tex-math">L^p</span> 有界，我们需要对 <span class="tex-math">w</span> 加上限制条件，这些条件称作 <span class="tex-math">A_p</span> 条件，它是由 <span class="tex-math tex-display">w(B)\left(\frac{f(B)}{|B|}\right)^p \le C(p) \int_B |f(y)|^p w(y)\,\mathrm{d}y</span> 得到，而且我们将会看到，这个条件 <span class="tex-math">\Longleftrightarrow</span> <span class="tex-math">Mf</span> 含权弱 <span class="tex-math">L^p</span> 有界。</p>
<p><strong>命题 1.3.2</strong>若 <span class="tex-math tex-display">w\{Mf &gt; \lambda\} \le C(p)\lambda^{-p} \int |f(x)|^p w(x)\,\mathrm{d}x</span> 对 <span class="tex-math">p = 1</span> 成立<a href="#fn8" class="footnote-ref" id="fnref8" role="doc-noteref"><sup>8</sup></a>，则 <span class="tex-math">Mw \le C(1) w</span> a.e.；若上式对 <span class="tex-math">1 &lt; p &lt; \infty</span> 成立，则 <span class="tex-math tex-display">\fint_B w \left(\fint_B w^{1-p'}\right)^{p-1} \le C(p), \qquad \forall\text{ 球 } B \subseteq \mathbb{R}^d.</span></p>
<p><strong>注</strong><span class="tex-math">Mw \le C(1) w</span> a.e. 称作 <span class="tex-math">A_1</span> 条件；<span class="tex-math">\displaystyle\fint_B w \left(\fint_B w^{1-p'}\right)^{p-1} \le C(p)</span> 称作 <span class="tex-math">A_p</span> 条件。</p>
<p><strong>定理 1.3.1</strong>反之：若 <span class="tex-math">w \in A_p</span>（<span class="tex-math">1 \le p &lt; \infty</span>），则 <span class="tex-math tex-display">w\{Mf &gt; \lambda\} \le C(p)\lambda^{-p} \int |f(x)|^p w(x)\,\mathrm{d}x, \qquad 1 \le p &lt; \infty.</span> 从而 <span class="tex-math">w \in A_p</span> 与 <span class="tex-math">Mf</span> 含权 <span class="tex-math">w</span> 弱 <span class="tex-math">L^p</span> 有界等价。</p>
<p><strong>命题 1.3.2 的证明：</strong> 由于 <span class="tex-math">w\,\mathrm{d}x</span> 是 doubling measure，那么仍有 Lebesgue 微分定理成立。设 <span class="tex-math">x</span> 为 <span class="tex-math">w\,\mathrm{d}x</span> 的一个 Lebesgue 点。在 <span class="tex-math tex-display">w(B)\left(\frac{|E|}{|B|}\right)^p \le C(p) w(E)</span> 中取 <span class="tex-math">p = 1</span>，<span class="tex-math">E \subseteq B</span>，便有 <span class="tex-math tex-display">\frac{w(B)}{|B|} \le C(1)\frac{w(E)}{|E|}.</span> 取 <span class="tex-math">E = B(x, r)</span>，<span class="tex-math">r \to 0</span>，由 Lebesgue 微分定理， <span class="tex-math tex-display">\frac{w(B)}{|B|} \le C(1) w(x), \qquad \forall\, B \ni x,\ \text{a.e. } x \in B.</span> 这与 <span class="tex-math">Mw(x) \le C(1) w(x)</span> a.e. 等价。</p>
<p>首先，<span class="tex-math">Mw(x) \le C(1) w(x) \Longrightarrow \dfrac{w(B)}{|B|} \le C(1) w(x)</span> 是显见的。</p>
<p>反之，若 <span class="tex-math">Mw(x) &gt; C w(x)</span>（存在 <span class="tex-math">x</span> 属于正测度集），那么 <span class="tex-math">\exists</span> 一个包含 <span class="tex-math">x</span> 的小球 <span class="tex-math">B</span>，使得 <span class="tex-math">\dfrac{w(B)}{|B|} &gt; C w(x)</span>（<span class="tex-math">x</span> 含于 <span class="tex-math">B</span> 的一个开球，把 <span class="tex-math">B</span> 换成一个包含 <span class="tex-math">B</span> 的“有理球”也可），而后者为 <span class="tex-math">\mathbb{R}^d</span> 的可数拓扑基，所以使 <span class="tex-math">\dfrac{w(B)}{|B|} &gt; C w(x)</span> 的 <span class="tex-math">x</span> 零测。</p>
<p>若 <span class="tex-math">1 &lt; p &lt; \infty</span>，则由 <span class="tex-math">w(B)\left(\dfrac{f(B)}{|B|}\right)^p \le C(p)\displaystyle\int_B |f(y)|^p w(y)\,\mathrm{d}y</span>，令 <span class="tex-math">f = w^{1-p'} \chi_B</span>，便有 <span class="tex-math tex-display">\begin{align*}
  w(B)\left(\frac{1}{|B|}\int_B w^{1-p'}\right)^p &amp;\le C(p)\int_B w^{1-p'} \\
  \Longrightarrow \quad \fint_B w \left(\fint_B w^{1-p'}\right)^{p-1} &amp;\le C(p), \qquad \forall\, B \subseteq \mathbb{R}^d.
\end{align*}</span></p>
<p><strong>命题 1.3.3</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">A_p \subset A_q</span>，若 <span class="tex-math">1 \le p &lt; q</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">w \in A_p \Longleftrightarrow w^{1-p'} \in A_{p'}</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">w_0, w_1 \in A_1 \Longrightarrow w_0 w_1^{1-p} \in A_p</span>。</p>
</dd>
</dl>
<p><strong>证明：</strong> (1) 若 <span class="tex-math">p = 1</span>，要证 <span class="tex-math">\displaystyle\fint_B w \left(\fint_B w^{1-q'}\right)^{q-1} \le C(q)</span>。现有 <span class="tex-math">Mw \le C(1) w</span>，从而 <span class="tex-math">\forall\, B \ni x</span>，<span class="tex-math">\displaystyle\fint_B w \le C(1) w(x)</span> a.e.。注意到 <span class="tex-math">q' = \dfrac{q}{q-1}</span>，<span class="tex-math">1 - q' = \dfrac{-1}{q-1}</span>，于是 <span class="tex-math tex-display">\begin{align*}
  \left(\frac{1}{|B|}\int_B w^{1-q'}\right)^{q-1}
  &amp;\le \sup_{x \in B} w^{(1-q')(q-1)} = \sup_{x \in B} w^{-1} \\
  &amp;= \left(\inf_{x \in B} w(x)\right)^{-1}
   \le C(1)\frac{|B|}{w(B)}.
\end{align*}</span> 因此 <span class="tex-math tex-display">\fint_B w \left(\frac{1}{|B|}\int_B w^{1-q'}\right)^{q-1}
  \le C(1)\cdot \frac{|B|}{w(B)} \cdot \frac{1}{|B|}\int_B w\,\mathrm{d}x
  \le C(1).</span></p>
<p>若 <span class="tex-math">p &gt; 1</span>，注意到 <span class="tex-math">1 - p' = \dfrac{-1}{p-1}</span>，利用 Hölder 不等式，有 <span class="tex-math tex-display">\begin{align*}
  \left(\fint_B w^{1-q'}\right)^{q-1}
  &amp;= \left(\frac{1}{|B|}\int_B w^{-\frac{1}{q-1}}\,\mathrm{d}x\right)^{q-1} \\
  &amp;= |B|^{1-q}\left(\int_B (w^{-1})^{\frac{1}{q-1}}\,\mathrm{d}x\right)^{q-1} \\
  &amp;\overset{\text{H\"older}}{\le} |B|^{1-q}
     \left(\left(\int_B w^{-\frac{1}{q-1}\cdot\frac{q-1}{p-1}}\right)^{\frac{p-1}{q-1}}\right)^{q-1}
     \cdot \left(\int_B 1^{\frac{q-1}{q-p}}\right)^{\frac{q-p}{q-1}\cdot(q-1)} \\
  &amp;= |B|^{1-q} |B|^{q-p} \left(\int_B w^{-\frac{1}{p-1}}\right)^{p-1} \\
  &amp;= \left(\frac{1}{|B|}\int_B w^{1-p'}\right)^{p-1}.
\end{align*}</span> 从而 <span class="tex-math">w \in A_q</span>。</p>
<p>(2) <span class="tex-math">w^{1-p'}</span> 的 <span class="tex-math">A_{p'}</span> 条件为 <span class="tex-math tex-display">\left(\frac{1}{|B|}\int_B w^{1-p'}\right)\left(\frac{1}{|B|}\int_B w\right)^{p'-1} \le C.</span> 两边 <span class="tex-math">p - 1</span> 次方即知。</p>
<p>(3) 要证 <span class="tex-math tex-display">\left(\frac{1}{|B|}\int_B w_0 w_1^{1-p}\right)\left(\frac{1}{|B|}\int_B w_0^{1-p'} w_1\right)^{p-1} \le C.</span> 由 <span class="tex-math">A_1</span> 条件，<span class="tex-math">\forall\, x \in B</span>，<span class="tex-math">i = 0, 1</span>， <span class="tex-math tex-display">\frac{1}{w_i(x)} \le \sup_{x \in B}\frac{1}{w_i(x)}
  = \bigl(\inf_{x \in B} w_i(x)\bigr)^{-1}
  \le C\left(\frac{w_i(B)}{|B|}\right)^{-1}
  = C\frac{|B|}{w_i(B)}.</span> 代入上式，注意到 <span class="tex-math">p' - 1 = \dfrac{1}{p - 1}</span>，有 <span class="tex-math tex-display">\begin{align*}
  \text{左}
  &amp;\le \left(\frac{1}{|B|}\int_B C^{p-1} w_0 \frac{|B|^{p-1}}{w_1(B)^{p-1}}\right)
       \left(\frac{1}{|B|}\int_B C^{p'-1} \frac{|B|^{p'-1}}{w_0(B)^{p'-1}} w_1\,\mathrm{d}x\right)^{p-1} \\
  &amp;\lesssim \frac{1}{|B|} w_0(B) \cdot \frac{|B|^{p-1}}{w_1(B)^{p-1}}
            \cdot \left(\frac{w_1(B)}{|B|}\right)^{p-1}
            \cdot \left(\frac{|B|}{w_0(B)}\right)
   \lesssim 1.
\end{align*}</span></p>
<p>特别，<span class="tex-math">p = 2</span>，<span class="tex-math">A_2</span> 条件为 <span class="tex-math tex-display">\fint_B w \fint_B \frac{1}{w} \le C, \qquad \forall\, B \subseteq \mathbb{R}^d.</span></p>
<p>为了证明定理 1.3.1，我们需要引入如下技巧：Calderón–Zygmund 分解，其思想与概率论中的“停时”类似。</p>
<p><strong>引理 1.3.1（Calderón–Zygmund 分解）</strong>设 <span class="tex-math">f \in L^1(\mathbb{R}^d)</span>，<span class="tex-math">\lambda &gt; 0</span>，则 <span class="tex-math">f</span> 可以分解为 <span class="tex-math">f = g + b</span>，满足：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">|g(x)| \le \lambda</span>（a.e.）；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle b = \sum_{Q \in \mathcal{B}} \chi_Q f</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\mathcal{B} = \{Q\}</span> 是不交的方体，且 <span class="tex-math">\displaystyle \lambda &lt; \frac{1}{|Q|}\int_Q |f| \le 2^d \lambda</span>；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \left|\bigcup_{Q \in \mathcal{B}} Q\right| &lt; \frac{1}{\lambda}\|f\|_{L^1}</span>。</p>
</dd>
</dl>
<p><strong>证明：</strong> <span class="tex-math">\forall\, l \in \mathbb{Z}</span>，令 <span class="tex-math">\mathcal{D}_l</span> 是如下二进方体的集合： <span class="tex-math tex-display">\mathcal{D}_l = \left\{ \prod_{i=1}^d \bigl[2^l m_i,\, 2^l(m_i + 1)\bigr) \;\middle|\; m_1, \dots, m_d \in \mathbb{Z}\right\}.</span> 于是：若 <span class="tex-math">Q \in \mathcal{D}_l</span>，<span class="tex-math">Q' \in \mathcal{D}_{l'}</span>，则 <span class="tex-math">Q \cap Q' = \varnothing</span> 或 <span class="tex-math">Q \subset Q'</span> 或 <span class="tex-math">Q' \subset Q</span>。也就是说：任 <span class="tex-math">2</span> 个二进方体要么不交，要么有包含关系。</p>
<p>设 <span class="tex-math">l_0</span> 充分大，使得 <span class="tex-math">\displaystyle \frac{1}{|Q|}\int_Q |f|\,\mathrm{d}x \le \lambda</span>，<span class="tex-math">\forall\, Q \in \mathcal{D}_{l_0}</span>。对每个 <span class="tex-math">Q \in \mathcal{D}_{l_0}</span>，考虑其子方体，即由 <span class="tex-math">Q</span> 分割出来的边长为 <span class="tex-math">2^{l_0 - 1}</span> 的方体（共 <span class="tex-math">2^d</span> 个），任取其中一个 <span class="tex-math">Q'</span>，必有 <span class="tex-math tex-display">\frac{1}{|Q'|}\int_{Q'} |f(x)|\,\mathrm{d}x \le \lambda
  \qquad \text{或} \qquad
  \frac{1}{|Q'|}\int_{Q'} |f(x)|\,\mathrm{d}x &gt; \lambda.</span> 若 <span class="tex-math">&gt;</span>，则把 <span class="tex-math">Q'</span> 归入 <span class="tex-math">\mathcal{B}</span> 中，结束 <span class="tex-math">\mathcal{B}</span> 的选取，否则接着割 <span class="tex-math">Q'</span>。此时 <span class="tex-math tex-display">\frac{1}{|Q'|}\int_{Q'} |f|\,\mathrm{d}x \le \frac{2^d}{|Q|}\int_Q |f|\,\mathrm{d}x \le 2^d \lambda,</span> 故 (3) 成立。若 <span class="tex-math">\le</span>，接着割 <span class="tex-math">Q'</span>，不断重复此过程。这样得到的 <span class="tex-math">\mathcal{B}</span> 满足 (3)。</p>
<p>且 <span class="tex-math tex-display">\left|\bigcup_{Q \in \mathcal{B}} Q\right|
  \le \sum_{Q \in \mathcal{B}} |Q|
  &lt; \sum_{Q \in \mathcal{B}} \frac{1}{\lambda}\int_Q |f(x)|\,\mathrm{d}x
  \le \frac{1}{\lambda}\int_{\mathbb{R}^d} |f(x)|\,\mathrm{d}x
  = \frac{\|f\|_1}{\lambda}.</span> 设 <span class="tex-math">x_0 \in F := \mathbb{R}^d \setminus \bigcup_{Q \in \mathcal{B}} \overline{Q}</span>，则 <span class="tex-math">\exists\, Q_j \ni x_0</span>，<span class="tex-math">Q_j \downarrow x_0</span>，使得 <span class="tex-math">\displaystyle \frac{1}{|Q_j|}\int_{Q_j} |f(x)|\,\mathrm{d}x \le \lambda</span>。由 Lebesgue 微分定理，<span class="tex-math">|f(x_0)| \le \lambda</span> a.e. <span class="tex-math">x_0 \in F</span>。令 <span class="tex-math tex-display">g = f - \sum_{Q \in \mathcal{B}} \chi_{\overline{Q}} f,</span> 即有 <span class="tex-math">|g| \le \lambda</span> a.e.。</p>
<p><span class="tex-math">\lambda</span> 称作 C–Z 分解的“高度”，从 (3) 可以看出，C–Z 分解与 H–L 极大函数有着密切的关系。显见，我们有 <span class="tex-math tex-display">\{Mf &gt; C(d)\lambda\} \supset \bigcup_{Q \in \mathcal{B}} Q.</span> 下面我们证明：把方体扩成边长为之前的 <span class="tex-math">2</span> 倍，便有反向的包含关系。</p>
<p><strong>引理 1.3.2</strong> <span class="tex-math tex-display">\bigl\{ x \in \mathbb{R}^d : Mf(x) &gt; C(d)\lambda \bigr\} \subseteq \bigcup_{Q \in \mathcal{B}} 2Q.</span></p>
<p><strong>证明：</strong> 我们令 <span class="tex-math tex-display">M'f(x) = \sup_{r &gt; 0} \frac{1}{|Q_r|}\int_{Q_r} |f(x - y)|\,\mathrm{d}y, \qquad \text{其中}\; Q_r = [-r, r]^d.</span> 易证 <span class="tex-math">M, M'</span> 相互控制，下面只用证 <span class="tex-math">\displaystyle \bigl\{ x \in \mathbb{R}^d \;\big|\; M'f(x) &gt; 4^d \lambda \bigr\} \subseteq \bigcup_{Q \in \mathcal{B}} 2Q</span>。</p>
<p>固定 <span class="tex-math">x \notin \bigcup_{Q \in \mathcal{B}} 2Q</span>，并设 <span class="tex-math">\widetilde{Q}</span> 是任一以 <span class="tex-math">x</span> 为中心的方体，其边长记为 <span class="tex-math">l(\widetilde{Q})</span>。选取 <span class="tex-math">k \in \mathbb{Z}</span>，使得 <span class="tex-math">2^{k-1} \le l(\widetilde{Q}) &lt; 2^k</span>，于是 <span class="tex-math">\widetilde{Q}</span> 与 <span class="tex-math">m \le 2^d</span> 个 <span class="tex-math">\mathcal{D}_k</span> 中的方体相交，记它们为 <span class="tex-math">R_1, \dots, R_m</span>。任一 <span class="tex-math">R_i</span> 不会包含于任一 <span class="tex-math">Q \in \mathcal{B}</span> 中，否则 <span class="tex-math">x \in \bigcup_{Q \in \mathcal{B}} 2Q</span>（二维情形几何示意如下图所示）。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/ha-1-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>因此 <span class="tex-math">\displaystyle \fint_{R_i} |f| \le \lambda</span>。于是 <span class="tex-math tex-display">\begin{align*}
  \frac{1}{|\widetilde{Q}|}\int_{\widetilde{Q}} |f|
  &amp;= \frac{1}{|\widetilde{Q}|}\sum_{i=1}^m \int_{\widetilde{Q} \cap R_i} |f| \\
  &amp;\le \sum_{i=1}^m \frac{2^{kd}}{|\widetilde{Q}|} \cdot \frac{1}{|R_i|}\int_{R_i} |f|
   \le \frac{2^{kd}}{2^{(k-1)d}} m\lambda
   \le 4^d \lambda.
\end{align*}</span></p>
<p><strong>引理 1.3.3</strong><span class="tex-math">\forall</span> 可测函数 <span class="tex-math">w \ge 0</span>，<span class="tex-math">1 \le p &lt; \infty</span>，<span class="tex-math">\exists\, C_p</span>（仅与 <span class="tex-math">p, d</span> 有关），使得 <span class="tex-math tex-display">\int_{\{Mf &gt; \lambda\}} w(x)\,\mathrm{d}x \le \frac{C}{\lambda}\int_{\mathbb{R}^d} |f(x)| (Mw)(x)\,\mathrm{d}x,</span> <span class="tex-math tex-display">\int_{\mathbb{R}^d} (Mf)^p(x) w(x)\,\mathrm{d}x \le C_p \int_{\mathbb{R}^d} |f(x)|^p (Mw)(x)\,\mathrm{d}x, \qquad 1 &lt; p &lt; \infty.</span></p>
<p><strong>证明：</strong> 若第一个成立，只用再证 <span class="tex-math">\|Mf\|_{L^\infty(w(x))} \lesssim \|f\|_{L^\infty(Mw)}</span>，便可由 Marcinkiewicz 插值定理得到 <span class="tex-math">1 &lt; p &lt; \infty</span> 的估计式。</p>
<p>先证 <span class="tex-math">L^\infty</span> 估计。若 <span class="tex-math">Mw(x) = 0</span>，<span class="tex-math">\forall\, x</span>，则 <span class="tex-math">w = 0</span> a.e.，结论显然成立。于是不妨设 <span class="tex-math">\forall\, x</span>，<span class="tex-math">Mw(x) &gt; 0</span>。若 <span class="tex-math">a &gt; \|f\|_{L^\infty(Mw)}</span>，则 <span class="tex-math tex-display">\int_{\{x : |f(x)| &gt; a\}} Mw(x)\,\mathrm{d}x = Mw\{x : |f(x)| &gt; a\} = 0</span> <span class="tex-math tex-display">\begin{align*}
  \Longrightarrow \quad |f(x)| \le a \quad \text{a.e. } (\mathcal{L}^d)
  &amp;\Longrightarrow Mf(x) \le a \quad \text{a.e.} \\
  &amp;\Longrightarrow \|Mf\|_{L^\infty(w)} \le a.
\end{align*}</span> 令 <span class="tex-math">a \downarrow \|f\|_{L^\infty(Mw)}</span> 即可。</p>
<p>再证弱 <span class="tex-math">(1, 1)</span> 估计。不妨设 <span class="tex-math">f \in L^1(\mathbb{R}^d)</span> 且非负（若 <span class="tex-math">f \in L^1(Mw)</span>，则 <span class="tex-math">f_n = f \chi_{B(0, n)} \in L^1 \uparrow f</span>）。</p>
<p>固定 <span class="tex-math">\lambda &gt; 0</span>，设 <span class="tex-math">\mathcal{B} = \{Q\}</span> 是 <span class="tex-math">f</span> 在高度 <span class="tex-math">\lambda</span> 的 Calderón–Zygmund 分解。由上一引理，有 <span class="tex-math tex-display">\bigl\{ x \in \mathbb{R}^d \;\big|\; Mf(x) &gt; C(d)\lambda \bigr\} \subset \bigcup_{Q \in \mathcal{B}} 2Q.</span> 于是 <span class="tex-math tex-display">\begin{align*}
  \int_{\{Mf &gt; C_d \lambda\}} w(x)\,\mathrm{d}x
  &amp;\le \sum_{Q \in \mathcal{B}} 2^d |Q| \fint_{2Q} w(x)\,\mathrm{d}x
    &amp;&amp; \text{（由引理 1.3.2）} \\
  &amp;\le \frac{2^d}{\lambda}\sum_{Q \in \mathcal{B}} \int_Q |f(y)| \left(\fint_{Q^*} w(x)\,\mathrm{d}x\right)\,\mathrm{d}y
    &amp;&amp; \text{（由 C--Z 分解）} \\
  &amp;\le \frac{2^d}{\lambda}\int_{\mathbb{R}^d} |f(y)|\, Mw(y)\,\mathrm{d}y.
    &amp;&amp; \text{（由 $Mw$ 定义以及方体不交）}
\end{align*}</span></p>
<p>下面可以证明定理 1.3.1：若 <span class="tex-math">w \in A_p</span>，则 <span class="tex-math tex-display">w\{Mf &gt; \lambda\} \le C(p)\frac{1}{\lambda^p}\int |f(x)|^p w(x)\,\mathrm{d}x.</span></p>
<p><strong>定理 1.3.1 的证明：</strong> <span class="tex-math">p = 1</span> 时，由引理 1.3.3 <span class="tex-math">+</span> <span class="tex-math">A_1</span> 条件 <span class="tex-math">Mw \le C(1) w</span> a.e. 即得。</p>
<p>下设 <span class="tex-math">1 &lt; p &lt; \infty</span>。先从 <span class="tex-math">A_p</span> 条件推出 <span class="tex-math tex-display">w(B)\left(\frac{f(B)}{|B|}\right)^p \le C(p)\int_B |f(y)|^p w(y)\,\mathrm{d}y.</span> 实际上， <span class="tex-math tex-display">\begin{align*}
  \left(\frac{1}{|B|}\int_B |f|\right)^p
  &amp;= \left(\frac{1}{|B|}\int_B |f| w^{\frac{1}{p}} w^{-\frac{1}{p}}\right)^p \\
  &amp;\overset{\text{H\"older}}{\le}
     \left(\frac{1}{|B|}\int_B |f|^p w\right)\left(\frac{1}{|B|}\int_B w^{1-p'}\right)^{p-1} \\
  &amp;\le C\left(\frac{1}{|B|}\int_B |f(x)|^p w(x)\,\mathrm{d}x\right)\frac{|B|}{w(B)} \\
  \Longrightarrow \quad
  w(B)\left(\frac{1}{|B|}\int_B |f|\right)^p
  &amp;\le C\int_B |f(x)|^p w(x)\,\mathrm{d}x.
\end{align*}</span> 再令 <span class="tex-math">f = \chi_E</span>，<span class="tex-math">E \subseteq B</span>，便有 <span class="tex-math tex-display">w(B)\left(\frac{|E|}{|B|}\right)^p \le C(p) w(E).</span></p>
<p>下面固定 <span class="tex-math">f \in L^p(w(x))</span>，不妨设 <span class="tex-math">f \ge 0</span>，<span class="tex-math">f \in L^1(\mathbb{R}^d)</span>。对 <span class="tex-math">f</span> 作高度为 <span class="tex-math">c(d)\lambda</span> 的 Calderón–Zygmund 分解，<span class="tex-math">c(d)</span> 是一个很小的常数，则 <span class="tex-math tex-display">\{Mf &gt; \lambda\} \subset \bigcup_{Q \in \mathcal{B}} 2Q.</span> 于是（记 <span class="tex-math">Q^* = 2Q</span>） <span class="tex-math tex-display">\begin{align*}
  w\{Mf &gt; \lambda\}
  &amp;\le \sum_{Q \in \mathcal{B}} w(Q^*)
   \le C\sum_{Q \in \mathcal{B}} w(Q)
   \overset{\text{刚刚证得}}{\le} C\sum_{Q \in \mathcal{B}} \left(\frac{|Q|}{f(Q)}\right)^p \int_Q |f|^p w \\
  &amp;\le C\lambda^{-p} \int_{\mathbb{R}^d} |f|^p w.
\end{align*}</span></p>
<p><strong>定理 1.3.2</strong>下面我们证明：<span class="tex-math">1 &lt; p &lt; \infty</span> 时，<span class="tex-math">w \in A_p \Longleftrightarrow M : L^p(w) \to L^p(w)</span> 强有界，即 <span class="tex-math tex-display">\int_{\mathbb{R}^d} (Mf)^p(x) w(x)\,\mathrm{d}x \le C(p)\int_{\mathbb{R}^d} |f(x)|^p w(x)\,\mathrm{d}x.</span></p>
<p>这个证明会采用两种方法，一是根据 Calderón–Zygmund 分解引进“二进极大函数” <span class="tex-math">M_d</span>，另一是对 <span class="tex-math">w \in A_p</span> 引入倒向 Hölder 不等式。我们先用二进极大函数法证明强 <span class="tex-math">L^p</span> 有界。</p>
<p><strong>定义</strong> <span class="tex-math tex-display">(M_d f)(x) := \sup_{\substack{Q \ni x \\ Q\text{ 为二进方体}}} \fint_Q |f(y)|\,\mathrm{d}y.</span></p>
<p><strong>习题</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \{M_d f &gt; \lambda\} = \bigcup_{Q \in \mathcal{B}} Q</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">M_d</span> 弱 <span class="tex-math">(1, 1)</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\forall</span> doubling measure <span class="tex-math">\mu</span>，<span class="tex-math">\mu\{Mf &gt; C(d)\lambda\} \le C(d)\mu\{M_d f &gt; \lambda\}</span>。</p>
</dd>
</dl>
<p><strong>提示（Hint）</strong></p>
<dl class="exam-list">
<dt><span>(2)</span></dt>
<dd>
<p>将 <span class="tex-math">M_d f</span> 写成 <span class="tex-math">(M_d f)(x) = \sup_k |E_k f(x)|</span>，其中 <span class="tex-math">\displaystyle E_k f = \sum_{Q \in \mathcal{D}_k} \left(\frac{1}{|Q|}\int_Q f\right)\chi_Q(x)</span>。令 <span class="tex-math tex-display">\Omega_k = \bigl\{ x \in \mathbb{R}^d \;\big|\; E_k f(x) &gt; \lambda \text{ 且 } \forall\, j &lt; k,\; E_j f(x) \le \lambda \bigr\},</span> 于是 <span class="tex-math">\displaystyle \mathcal{B} = \bigsqcup_k \Omega_k</span>。之后，利用 (1) 即可。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>结合引理 1.3.2。</p>
</dd>
</dl>
<p><em>定理 1.3.2 的证明.</em>由习题知，只用证： <span class="tex-math tex-display">\int_{\mathbb{R}^d} (M_d f)^p(x) w(x)\,\mathrm{d}x \le C\int_{\mathbb{R}^d} |f(x)|^p w(x)\,\mathrm{d}x.</span> <span class="tex-math">\forall\, k \in \mathbb{Z}</span>，对 <span class="tex-math">f</span> 作高度为 <span class="tex-math">C_0^k</span>（<span class="tex-math">C_0 := C_0(d)</span> 是一个常数）的 Calderón–Zygmund 分解，每次 C–Z 分解会得到“坏方体”，记作 <span class="tex-math">\mathcal{B}_k</span>，<span class="tex-math">\displaystyle \mathcal{B} := \bigcup_{k \in \mathbb{Z}} \mathcal{B}_k</span>。</p>
<p><span class="tex-math">\forall\, Q \in \mathcal{B}</span>，令 <span class="tex-math tex-display">E(Q) := Q \setminus \bigcup_{\substack{Q' \in \mathcal{B} \\ Q' \subsetneq Q}} Q',</span> 即 <span class="tex-math">Q</span> 挖去 <span class="tex-math">Q</span> 中所有坏的真子块。</p>
<p>于是 <span class="tex-math tex-display">\begin{align*}
\int_{\mathbb{R}^d} (M_d f)^p(x) w(x)\,\mathrm{d}x
&amp;= \int_0^\infty p\lambda^{p-1} \left(\int_{\{x \in \mathbb{R}^d \mid M_d f(x) &gt; \lambda\}} w(x)\,\mathrm{d}x\right)\,\mathrm{d}\lambda \\
&amp;= \int_0^\infty p\lambda^{p-1} \left(\int_{\bigcup_{Q \in \mathcal{B}} \{x \in Q \mid \fint_Q f &gt; \lambda\}} w(x)\,\mathrm{d}x\right)\,\mathrm{d}\lambda
&amp;&amp;\text{（Exercise）} \\
&amp;\overset{(*)}{=} \int_0^\infty p\lambda^{p-1} \left(\sum_{Q \in \mathcal{B}} \int_{\{x \in \mathbb{R}^d \mid \fint_Q f &gt; \lambda\}} \chi_{E(Q)}(x) w(x)\,\mathrm{d}x\right)\,\mathrm{d}\lambda \\
&amp;\overset{\text{Tonelli}}{\le} \sum_{Q \in \mathcal{B}} \int_{\mathbb{R}^d} \chi_{E(Q)}(x) w(x) \left(\int_0^{\fint_Q f} p\lambda^{p-1}\,\mathrm{d}\lambda\right)\,\mathrm{d}x \\
&amp;= \sum_{Q \in \mathcal{B}} w(E(Q)) \cdot \left(\fint_Q |f|\right)^p. \tag{$*$}
\end{align*}</span></p>
<p><strong>旁注（关于上式 <span class="tex-math">(*)</span> 处乘以 <span class="tex-math">\chi_{E(Q)}</span>）：</strong>乘以 <span class="tex-math">E(Q)</span> 是为了去掉 <span class="tex-math">\mathcal{B}</span> 中各 <span class="tex-math">Q</span> 的重合部分。易知：若 <span class="tex-math">Q</span> 是高度为 <span class="tex-math">C_0^k</span> 的 Calderón–Zygmund 分解中的一个方体，则 <span class="tex-math">Q</span> 可能有子方体 <span class="tex-math">Q'</span> 成为 <span class="tex-math">C_0^{k'}</span>（<span class="tex-math">k' \gg k</span>）的 Calderón–Zygmund 分解中的坏方体（<span class="tex-math">Q' \subsetneq Q</span> 表明 <span class="tex-math">Q'</span> 比 <span class="tex-math">Q</span> 坏得多）。Recall 坏方体定义。</p>
<p>由构造，只要 <span class="tex-math">C_0</span> 充分大，我们可以使 <span class="tex-math tex-display">|E(Q)| &gt; \frac{|Q|}{2}, \qquad \forall Q \in \mathcal{B}.</span> （旁注：这样，一个方体变得更坏，它要缩小很多。因 <span class="tex-math">C_0^k</span> 的坏方体满足 <span class="tex-math">C_0^k &lt; \fint_Q |f| &lt; 2^d C_0^k</span>；若更高坏，那么 <span class="tex-math">k'</span> 应有 <span class="tex-math">2^d C_0^k &lt; C_0^{k'} &lt; \fint_{Q'} |f| &lt; \cdots</span>。当 <span class="tex-math">C_0</span> 大时，<span class="tex-math">C_0^{k'}</span> 越来越接近 <span class="tex-math">\infty</span>，<span class="tex-math">f</span> 在方体 <span class="tex-math">Q'</span> 上积分平均值 <span class="tex-math">&gt; C_0^{k'}</span> 的点更少。）</p>
<p>因此，若我们令 <span class="tex-math">\sigma = w^{1-p'}</span>，则 <span class="tex-math">\sigma \in A_{p'}</span>，可得 <span class="tex-math">\sigma(E(Q)) &gt; c_0 \sigma(Q)</span>（for some <span class="tex-math">c_0</span>）。验证如下： <span class="tex-math tex-display">\sigma(E(Q)) = \int_{E(Q)} \sigma(x)\,\mathrm{d}x,</span> 由 <span class="tex-math">\sigma \in A_{p'}</span> 条件 <span class="tex-math tex-display">\left(\fint_B \sigma\right)\left(\fint_B \sigma^{1-p}\right)^{p'-1} \le C(p')
\implies \sigma(B)\left(\frac{|E|}{|B|}\right)^{p'} \le C(p')\sigma(E),</span> 将 <span class="tex-math">E</span> 取成 <span class="tex-math">E(Q)</span>，<span class="tex-math">B</span> 取成 <span class="tex-math">Q</span> 的外接球即可。</p>
<p>由此对 <span class="tex-math">(*)</span> 式右端估计如下： <span class="tex-math tex-display">\begin{align*}
(*)\ \text{RHS}
&amp;= \sum_{Q \in \mathcal{B}}
   \underbrace{\left(\frac{1}{\sigma(Q)}\int_Q |f|\sigma^{-1}\cdot \sigma\,\mathrm{d}x\right)^p \sigma(E(Q))}_{\text{为的是强行凑出它}}
   \cdot \left(\frac{w(E(Q))}{\sigma(E(Q))}\right)\left(\frac{\sigma(Q)}{|Q|}\right)^p \\
&amp;\lesssim \sum_{Q \in \mathcal{B}}
   \left(\frac{1}{\sigma(Q)}\int_Q |f|\sigma^{-1}\cdot \sigma\,\mathrm{d}x\right)^p \sigma(E(Q))
   \cdot \underbrace{\left(\frac{w(Q)}{|Q|}\right)\left(\frac{\sigma(Q)}{|Q|}\right)^{p-1}}_{\substack{\lesssim C(p) \\ \text{（用 } A_p \text{ 条件及 } \sigma(E(Q)) \sim \sigma(Q)\text{）}}} \\
&amp;\lesssim C \int_{\mathbb{R}^d} \bigl(M_\sigma(f\sigma^{-1})\bigr)^p \sigma \\
&amp;\lesssim \int_{\mathbb{R}^d} |f|^p \sigma^{1-p} = \int_{\mathbb{R}^d} |f|^p w.
\qquad\text{（由\,} M_\mu \text{\,极大函数\,} L^p \text{\,有界）} \tag*{$\square$}
\end{align*}</span></p>
<p>下面再介绍利用倒向 Hölder 不等式法。</p>
<p>为了方便，下面我们提到的 <span class="tex-math">A_p</span> 条件均是把“球”换成了“包含 <span class="tex-math">x</span> 的方体 <span class="tex-math">Q</span>”。</p>
<p>首先 <span class="tex-math">\|Mf\|_{L^\infty(w)} \le \|f\|_{L^\infty(w)}</span> 是显然的，因 <span class="tex-math">w(E) = 0 \iff \mathcal{L}^d(E) = 0</span>。又若 <span class="tex-math">w \in A_q</span>，则 <span class="tex-math">M : L^q(w) \to L^q(w)</span> 弱有界，再由 Marcinkiewicz 插值便有 <span class="tex-math">M</span> 强 <span class="tex-math">(p,p)</span>，<span class="tex-math">\forall p &gt; q</span>。而我们要证的结论表明 <span class="tex-math">p = q</span> 也对。</p>
<p><strong>定理 1.3.1 的证明：</strong> 设 <span class="tex-math">w \in A_p</span>。</p>
<p><strong>注！</strong>若 <span class="tex-math">\exists q \in (1,p)</span>，使得 <span class="tex-math">w \in A_q</span>，则由上述结论表明，<span class="tex-math">\forall p &gt; q</span>，<span class="tex-math">M</span> 强 <span class="tex-math">(p,p)</span> 有界，再用 <span class="tex-math">M</span> 弱 <span class="tex-math">(1,1)</span> 和强 <span class="tex-math">(p,p)</span> 把 <span class="tex-math">(1,q]</span> 间的强有界性插值出来即可，那么我们只用证明这个 <span class="tex-math">q</span> 的存在性，而它由倒向 Hölder 不等式给出。</p>
<p><strong>定理 1.3.3（倒向 Hölder 不等式）.</strong>设 <span class="tex-math">w \in A_p</span>（对某个 <span class="tex-math">1 \le p &lt; \infty</span>），则 <span class="tex-math">\exists C &gt; 0, \varepsilon &gt; 0</span>（仅与 <span class="tex-math">p</span> 和 <span class="tex-math">C(p)</span> 有关），使得对任意方体 <span class="tex-math">Q</span>， <span class="tex-math tex-display">\left(\frac{1}{|Q|}\int_Q w^{1+\varepsilon}\right)^{\frac{1}{1+\varepsilon}} \le \frac{C}{|Q|}\int_Q w.</span></p>
<p>先假设定理 1.3.3 成立，那么我们有如下推论。</p>
<p><strong>推论 1.3.1.</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">A_p = \bigcup_{q &lt; p} A_q</span>（<span class="tex-math">1 &lt; p &lt; \infty</span>）。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">w \in A_p</span>（<span class="tex-math">1 \le p &lt; \infty</span>），则 <span class="tex-math">\exists \varepsilon &gt; 0</span>，使 <span class="tex-math">w^{1+\varepsilon} \in A_p</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若 <span class="tex-math">w \in A_p</span>（<span class="tex-math">1 \le p &lt; \infty</span>），则 <span class="tex-math">\exists \delta &gt; 0</span>，使得给定方体 <span class="tex-math">Q</span> 和它的一个可测子集 <span class="tex-math">S</span>，成立 <span class="tex-math tex-display">\frac{w(S)}{w(Q)} \le C\left(\frac{|S|}{|Q|}\right)^\delta.</span> 该式称作 <span class="tex-math">A_\infty</span> 条件，记作 <span class="tex-math">w \in A_\infty</span>。</p>
</dd>
</dl>
<p><strong>推论 1.3.1 的证明：</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">w \in A_p</span>，则 <span class="tex-math">w^{1-p'} \in A_{p'}</span>，因此 <span class="tex-math">\exists \varepsilon &gt; 0</span>，由倒向 Hölder 不等式： <span class="tex-math tex-display">\left(\frac{1}{|Q|}\int_Q w^{(1-p')(1+\varepsilon)}\right)^{\frac{1}{1+\varepsilon}}
  \le \frac{C}{|Q|}\int_Q w^{1-p'}.</span> 取指标 <span class="tex-math">q</span> 使得 <span class="tex-math">q' - 1 = (p' - 1)(1 + \varepsilon)</span>，则 <span class="tex-math">q &lt; p</span>，且在上式两边乘以 <span class="tex-math">\fint_Q w</span>（取 <span class="tex-math">p-1</span> 次幂后）即得 <span class="tex-math">w \in A_q</span>，从而 <span class="tex-math">A_p = \bigcup_{q &lt; p} A_q</span>（这样定理 1.3.2 中 <span class="tex-math">q</span> 的存在性即得证）。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">p &gt; 1</span>，则我们选取 <span class="tex-math">\varepsilon &gt; 0</span> 充分小，使 <span class="tex-math">w</span>、<span class="tex-math">w^{1-p'}</span> 均满足指数为 <span class="tex-math">1 + \varepsilon</span> 的倒向 Hölder 不等式。</p>
<p>若 <span class="tex-math">p = 1</span>，则对任意方体 <span class="tex-math">Q</span> 及 a.e. <span class="tex-math">x \in Q</span>， <span class="tex-math tex-display">\frac{1}{|Q|}\int_Q w^{1+\varepsilon}
  \overset{\text{Reverse H\"older}}{\le} C\left(\fint_Q w\right)^{1+\varepsilon}
  \le C w(x)^{1+\varepsilon}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>固定 <span class="tex-math">S \subseteq Q</span>， <span class="tex-math tex-display">w(S) = \int_Q \chi_S w
  \le \left(\int_Q w^{1+\varepsilon}\right)^{\frac{1}{1+\varepsilon}} |S|^{\frac{\varepsilon}{1+\varepsilon}}
  \le C w(Q)\left(\frac{|S|}{|Q|}\right)^{\frac{\varepsilon}{1+\varepsilon}},</span> 取 <span class="tex-math">\delta = \frac{\varepsilon}{1+\varepsilon}</span> 即可。</p>
</dd>
</dl>
<p>下面只证倒向 Hölder 不等式。</p>
<p>证明需要一个引理：</p>
<p><strong>引理 1.3.4.</strong>设 <span class="tex-math">w \in A_p</span>（<span class="tex-math">1 \le p &lt; \infty</span>），则 <span class="tex-math">\forall \alpha \in (0,1)</span>，<span class="tex-math">\exists \beta \in (0,1)</span>，使得给定方体 <span class="tex-math">Q</span> 和可测子集 <span class="tex-math">S</span>，若 <span class="tex-math">|S| \le \alpha |Q|</span>，则 <span class="tex-math">w(S) \le \beta w(Q)</span>。</p>
<p><strong>证明：</strong> 证明是显然的，留作习题（在 <span class="tex-math">w(Q)\left(\frac{|S|}{|Q|}\right)^p \le C_p w(S)</span> 中将 <span class="tex-math">S</span> 换成 <span class="tex-math">Q \setminus S</span>）。</p>
<p><strong>定理 1.3.3（倒向 Hölder 不等式）的证明：</strong> 固定方体 <span class="tex-math">Q</span>，记 <span class="tex-math">\frac{w(Q)}{|Q|} = \lambda_0</span>，并选取待定常数 <span class="tex-math tex-display">\lambda_0 &lt; \lambda_1 &lt; \cdots &lt; \lambda_k &lt; \cdots.</span> 对 <span class="tex-math">w</span> 作高度为 <span class="tex-math">\lambda_0 &lt; \lambda_1 &lt; \cdots &lt; \lambda_k</span> 的关于方体 <span class="tex-math">Q</span> 的 Calderón–Zygmund 分解。对任意 <span class="tex-math">\lambda_k</span>，我们得到一列方体 <span class="tex-math">\mathcal{B}_k = \{Q_{k,j}\}_{j \in \mathbb{Z}}</span>，使得 <span class="tex-math tex-display">w(x) \le \lambda_k, \qquad \forall x \notin \Omega_k = \bigcup_j Q_{k,j},</span> <span class="tex-math tex-display">\lambda_k &lt; \frac{1}{|Q_{k,j}|}\int_{Q_{k,j}} w \le 2^d \lambda_k.</span> 则 <span class="tex-math">\Omega_{k+1} \subset \Omega_k</span>。</p>
<p>固定某个高度为 <span class="tex-math">\lambda_k</span> 的方体 <span class="tex-math">Q_{k,j_0}</span>，则 <span class="tex-math">Q_{k,j_0} \cap \Omega_{k+1} = \bigcup_{\text{某些 } i} Q_{k+1,i}</span>，从而 <span class="tex-math tex-display">\begin{align*}
|Q_{k,j_0} \cap \Omega_{k+1}| &amp;= \sum_i |Q_{k+1,i}| \\
&amp;\le \frac{1}{\lambda_{k+1}}\sum_i \int_{Q_{k+1,i}} w
\le \frac{1}{\lambda_{k+1}}\int_{Q_{k,j_0}} w
\le \frac{2^d \lambda_k}{\lambda_{k+1}}|Q_{k,j_0}|.
\end{align*}</span> 固定 <span class="tex-math">\alpha &lt; 1</span>，选取 <span class="tex-math">\lambda_k</span> 使得 <span class="tex-math">\lambda_k / \lambda_{k+1} = \alpha \cdot 2^{-d}</span>，从而 <span class="tex-math">\lambda_k = \left(\frac{2^d}{\alpha}\right)^k \frac{w(Q)}{|Q|}</span>，由此得 <span class="tex-math tex-display">|Q_{k,j_0} \cap \Omega_{k+1}| \le \alpha |Q_{k,j_0}|.</span> 则由引理 1.3.4，<span class="tex-math">\exists \beta &lt; 1</span>，使得 <span class="tex-math">w(Q_{k,j_0} \cap \Omega_{k+1}) \le \beta w(Q_{k,j_0})</span>，进而 <span class="tex-math tex-display">w(\Omega_{k+1}) \le \beta w(\Omega_k) \implies w(\Omega_k) \le \beta^k w(\Omega_0).</span> 同理 <span class="tex-math">|\Omega_k| \le \alpha^k |\Omega_0|</span>，因此 <span class="tex-math">\left|\bigcap_k \Omega_k\right| = 0</span>。于是 <span class="tex-math tex-display">\begin{align*}
\frac{1}{|Q|}\int_Q w^{1+\varepsilon}
&amp;= \frac{1}{|Q|}\int_{Q \setminus \Omega_0} w^{1+\varepsilon}
   + \frac{1}{|Q|}\sum_{k=0}^\infty \int_{\Omega_k \setminus \Omega_{k+1}} w^{1+\varepsilon} \\
&amp;\le \lambda_0^\varepsilon \frac{w(Q)}{|Q|}
   + \frac{1}{|Q|}\sum_{k=0}^\infty \lambda_{k+1}^\varepsilon w(\Omega_k) \\
&amp;\le \lambda_0^\varepsilon \frac{w(Q)}{|Q|}
   + \frac{1}{|Q|}\sum_{k=0}^\infty \left(\frac{2^d}{\alpha}\right)^{\varepsilon(k+1)} \lambda_0^\varepsilon \beta^k w(\Omega_0).
\end{align*}</span> 再固定 <span class="tex-math">\varepsilon &gt; 0</span>，使得 <span class="tex-math">\left(\frac{2^d}{\alpha}\right)^\varepsilon \beta &lt; \frac{1}{2}</span> 即可。</p>
<h3 class="unnumbered" id="a_p-权的极大函数刻画与外插不等式">§1.4　<span class="tex-math">A_p</span> 权的极大函数刻画与外插不等式</h3>
<p>本节我们利用 H–L 极大函数来刻画 <span class="tex-math">A_p</span> 权条件，并具体构造出权数。最后证明，若一个算子 <span class="tex-math">L^r(w)</span> 有界，且 <span class="tex-math">w \in A_r</span>，则 <span class="tex-math">\forall p</span>，<span class="tex-math">w \in A_p</span>，且该算子 <span class="tex-math">L^p(w)</span> 有界，这个结果称作外插定理。</p>
<p><strong><span class="tex-math">A_1</span> 权的极大函数刻画</strong></p>
<p><strong>定理 1.4.1.</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">f \in L^1_{\mathrm{loc}}(\mathbb{R}^d)</span>，满足 <span class="tex-math">Mf(x) &lt; \infty</span> a.e.。若 <span class="tex-math">0 \le \delta &lt; 1</span>，则 <span class="tex-math">w(x) = Mf(x)^\delta \in A_1</span>，其 <span class="tex-math">A_1</span> 常数仅依赖于 <span class="tex-math">\delta</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>反之，若 <span class="tex-math">w \in A_1</span>，则 <span class="tex-math">\exists f \in L^1_{\mathrm{loc}}(\mathbb{R}^d)</span>，<span class="tex-math">\exists \delta &lt; 1</span>，<span class="tex-math">\exists</span> 正函数 <span class="tex-math">K(x)</span>，满足 <span class="tex-math">K(x), K^{-1}(x) \in L^\infty(\mathbb{R}^d)</span>，使得 <span class="tex-math tex-display">w(x) = K(x) Mf(x)^\delta.</span></p>
</dd>
</dl>
<p><strong>定理 1.4.1 的证明：</strong> <strong>(1)</strong> 只用证：<span class="tex-math">\forall f \in L^1_{\mathrm{loc}}(\mathbb{R}^d)</span>（满足 <span class="tex-math">Mf &lt; \infty</span> a.e.），<span class="tex-math">\forall</span> 方体 <span class="tex-math">Q</span>，成立下式： <span class="tex-math tex-display">\frac{1}{|Q|}\int_Q (Mf)^\delta \le C Mf(x)^\delta, \qquad \text{a.e. } x \in Q.</span> 固定 <span class="tex-math">Q</span>。将 <span class="tex-math">f</span> 分解为 <span class="tex-math">f_1 = f\chi_{2Q}</span> 与 <span class="tex-math">f_2 = f\chi_{(2Q)^c}</span>，则 <span class="tex-math">Mf \le Mf_1 + Mf_2</span>（<span class="tex-math">\forall x</span>），从而 <span class="tex-math">\forall 0 \le \delta &lt; 1</span>， <span class="tex-math tex-display">(Mf(x))^\delta \le Mf_1(x)^\delta + Mf_2(x)^\delta.</span> 由 <span class="tex-math">M</span> 弱 <span class="tex-math">(1,1)</span>，我们有：<span class="tex-math">\forall 0 &lt; \nu &lt; 1</span>，<span class="tex-math">E</span> 为有限测度集，<span class="tex-math">\exists C(\nu) &gt; 0</span>，使得 <span class="tex-math tex-display">\int_E |Mf(x)|^\nu \,\mathrm{d}x \le C(\nu)|E|^{1-\nu}\|f\|_{L^1}^\nu.</span> 事实上， <span class="tex-math tex-display">\begin{align*}
\int_E |Mf(x)|^\nu \,\mathrm{d}x
&amp;= \int_0^\infty \nu\lambda^{\nu-1}\bigl|\{x \in E \mid |Mf(x)| &gt; \lambda\}\bigr|\,\mathrm{d}\lambda \\
&amp;\le \int_0^\infty \nu\lambda^{\nu-1}\min\left\{|E|,\;\frac{C}{\lambda}\|f\|_{L^1}\right\}\,\mathrm{d}\lambda \\
&amp;= \nu\int_0^{C\|f\|_1/|E|} \lambda^{\nu-1}|E|\,\mathrm{d}\lambda
   + \nu\int_{C\|f\|_1/|E|}^\infty C\lambda^{\nu-2}\|f\|_1 \,\mathrm{d}\lambda \\
&amp;\lesssim_\nu |E|^{1-\nu}\|f\|_1^\nu.
\end{align*}</span> 现在， <span class="tex-math tex-display">\begin{align*}
\frac{1}{|Q|}\int_Q |Mf_1(x)|^\delta \,\mathrm{d}x
&amp;\le \frac{C_\delta}{|Q|}|Q|^{1-\delta}\|f_1\|_{L^1}^\delta
\le C_\delta\left(\frac{1}{|Q|}\int_{2Q}|f|\right)^\delta \\
&amp;\le 2^{d\delta} C_\delta Mf(x)^\delta.
\end{align*}</span></p>
<p>再估计 <span class="tex-math">Mf_2</span>。注意到，若 <span class="tex-math">y \in Q</span>，<span class="tex-math">R</span> 是方体且 <span class="tex-math">y \in R</span>，<span class="tex-math">\int_R |f_2| &gt; 0</span>，则必有 <span class="tex-math">\ell(R) &gt; \frac{1}{2}\ell(Q)</span>（画个图看即可，如下图所示）。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/ha-1-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p>于是，<span class="tex-math">\exists</span> 常数 <span class="tex-math">c_d</span>（仅依赖于 <span class="tex-math">d</span>），使得只要 <span class="tex-math">x \in Q</span>，就有 <span class="tex-math">x \in c_d R</span>。从而 <span class="tex-math tex-display">\frac{1}{|R|}\int_R |f_2| \le \frac{c_d^d}{|c_d R|}\int_{c_d R} |f_2| \le c_d^d Mf(x)
\implies Mf_2(y) \le c_d^d Mf(x), \qquad \forall y \in Q,</span> <span class="tex-math tex-display">\implies \frac{1}{|Q|}\int_Q Mf_2(y)^\delta \,\mathrm{d}y \le c_d^{d\delta} Mf(x)^\delta.</span></p>
<p><strong>(2)</strong> 反之，现设 <span class="tex-math">w \in A_1</span>，那么由倒向 Hölder 不等式知，<span class="tex-math">\exists \varepsilon &gt; 0</span>，使得 <span class="tex-math tex-display">\left(\frac{1}{|Q|}\int_Q w^{1+\varepsilon}\right)^{\frac{1}{1+\varepsilon}} \le \frac{C}{|Q|}\int_Q w.</span> 再由 <span class="tex-math">A_1</span> 条件 <span class="tex-math">Mw(x) \le C(1)w(x)</span> a.e. 知， <span class="tex-math tex-display">\bigl(M(w^{1+\varepsilon})(x)\bigr)^{\frac{1}{1+\varepsilon}} \le C Mw(x) \le C C(1) w(x), \qquad \text{a.e. } x \in \mathbb{R}^d.</span> 但由 Lebesgue 微分定理知， <span class="tex-math tex-display">w(x) \le \bigl(M(w^{1+\varepsilon})(x)\bigr)^{\frac{1}{1+\varepsilon}}.</span> 因此令 <span class="tex-math">\delta = \frac{1}{1+\varepsilon}</span>，<span class="tex-math">f = w^{1+\varepsilon}</span>，就有 <span class="tex-math">w(x) \le Mf(x)^\delta \le C w(x)</span>。令 <span class="tex-math">K(x) = \frac{w(x)}{Mf(x)^\delta}</span> 即得 (2)。</p>
<p><strong>注.</strong>定理 1.4.1 (1) 中 <span class="tex-math">f \in L^1_{\mathrm{loc}}(\mathbb{R}^d)</span> 可以换成任一 doubling Borel 测度 <span class="tex-math">\mu</span>（需满足 <span class="tex-math">M\mu(x) &lt; \infty</span> a.e.），这是因为弱 <span class="tex-math">(1,1)</span> 条件仍成立。特别地，<span class="tex-math">M\delta(x) = C|x|^{-d}</span>，则 <span class="tex-math">|x|^a \in A_1 \iff -d &lt; a \le 0</span>。再由 <span class="tex-math">w_0, w_1 \in A_1 \implies w_0 w_1^{1-p} \in A_p</span> 知，<span class="tex-math">|x|^a \in A_p \iff -d &lt; a &lt; d(p-1)</span>，且此范围 sharp。</p>
<p>下面证明 <span class="tex-math">A_p</span> 权的外插定理。</p>
<p><strong>定理 1.4.2.</strong>固定 <span class="tex-math">r</span>（<span class="tex-math">1 &lt; r &lt; \infty</span>）。若对任意 <span class="tex-math">w \in A_r</span>，有 <span class="tex-math">T : L^r(w) \to L^r(w)</span> 有界，且 <span class="tex-math">\|T\|_{r \to r}</span> 仅与 <span class="tex-math">w</span> 的 <span class="tex-math">A_r</span> 常数有关，则对任意 <span class="tex-math">1 &lt; p &lt; \infty</span> 及任意 <span class="tex-math">w \in A_p</span>，有 <span class="tex-math">T : L^p(w) \to L^p(w)</span> 有界。</p>
<p><strong>定理 1.4.2 的证明：</strong> 外插定理的证明分两步：</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p>先证：若 <span class="tex-math">1 &lt; q &lt; r</span>，<span class="tex-math">w \in A_1</span>，则 <span class="tex-math">T</span> 是 <span class="tex-math">L^q(w)</span> 有界的。</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p>再证：任给 <span class="tex-math">1 &lt; p &lt; \infty</span>，<span class="tex-math">1 &lt; q &lt; \min(p,r)</span>，若 <span class="tex-math">w \in A_{p/q}</span>，则 <span class="tex-math">T</span> 是 <span class="tex-math">L^p(w)</span> 有界的。</p>
</dd>
</dl>
<p>若 ① 、 ② 得证，那么任给 <span class="tex-math">w \in A_p</span>，我们由推论 1.3.1 知，<span class="tex-math">\exists q &gt; 1</span> 使得 <span class="tex-math">w \in A_{p/q}</span>，再由 ② 即得结论。下面依次证明 ① 、 ②。</p>
<p><strong>① 的证明：</strong>由定理 1.4.1 知，因为 <span class="tex-math">r - q &lt; r - 1</span>，所以 <span class="tex-math">(Mf)^{\frac{r-q}{r-1}} \in A_1</span>，由 Exercise 结论可得 <span class="tex-math">w(Mf)^{q-r} \in A_r</span>。因此，利用 Hölder 不等式（<span class="tex-math">\frac{r-q}{r} + \frac{q}{r} = 1</span>）， <span class="tex-math tex-display">\begin{align*}
\int_{\mathbb{R}^d} |Tf|^q w
&amp;= \int_{\mathbb{R}^d} |Tf|^q (Mf)^{-\frac{(r-q)q}{r}} w^{\frac{q}{r}}
   \underbrace{(Mf)^{\frac{(r-q)q}{r}} w^{\frac{r-q}{r}}}_{\text{强行构造}} \\
&amp;\overset{\text{H\"older}}{\le}
   \left(\int_{\mathbb{R}^d} |Tf|^r w (Mf)^{q-r}\right)^{q/r}
   \left(\int_{\mathbb{R}^d} |Mf|^q w\right)^{(r-q)/r} \\
&amp;\le C\left(\int_{\mathbb{R}^d} |f|^r w (Mf)^{q-r}\right)^{q/r}
   \left(\int_{\mathbb{R}^d} |f|^q w\right)^{(r-q)/r} \\
&amp;\le C\int_{\mathbb{R}^d} |f|^q w.
\end{align*}</span> 其中倒数第二步利用了 <span class="tex-math">T</span> 在 <span class="tex-math">L^r(\tilde{w})</span> 上的有界性（<span class="tex-math">\tilde{w} = w(Mf)^{q-r} \in A_r</span>）以及由 Exercise 所得的 <span class="tex-math">w \in A_q</span>（故 <span class="tex-math">M</span> 在 <span class="tex-math">L^q(w)</span> 上有界）；最后一步利用了 <span class="tex-math">|f(x)| \le Mf(x)</span> a.e. 且 <span class="tex-math">q - r &lt; 0</span>。故 ① 得证。</p>
<p><strong>② 的证明：</strong>固定 <span class="tex-math">w \in A_{p/q}</span>，则 <span class="tex-math tex-display">\bigl\||Tf|^q\bigr\|_{L^{p/q}(w)} = \left(\int_{\mathbb{R}^d} |Tf|^p w\,\mathrm{d}x\right)^{q/p}.</span> 由对偶表示知，<span class="tex-math">\exists u \in L^{(p/q)'}(w)</span>，<span class="tex-math">\|u\|_{L^{(p/q)'}(w)} = 1</span>，使得 <span class="tex-math tex-display">\text{上式} = \int_{\mathbb{R}^d} |Tf|^q \cdot u \cdot w(x)\,\mathrm{d}x.</span> 对任意 <span class="tex-math">s &gt; 1</span>，有 <span class="tex-math">wu \le \bigl(M((wu)^s)\bigr)^{1/s} \in A_1</span>。又由于 <span class="tex-math">w \in A_{p/q}</span>，所以 <span class="tex-math">w^{1-(p/q)'} \in A_{(p/q)'}</span>，从而对充分接近于 <span class="tex-math">1</span> 的 <span class="tex-math">s &gt; 1</span>，有 <span class="tex-math">w^{1-(p/q)'} \in A_{(p/q)'/s}</span>。故由 ① 与 Hölder 不等式可得 <span class="tex-math tex-display">\begin{align*}
\int_{\mathbb{R}^d} |Tf|^q wu
&amp;\le \int_{\mathbb{R}^d} |Tf|^q \bigl(M((wu)^s)\bigr)^{1/s} \\
&amp;\le C\int_{\mathbb{R}^d} |f|^q \bigl(M((wu)^s)\bigr)^{1/s} \\
&amp;= C\int_{\mathbb{R}^d} |f|^q w^{q/p} \bigl(M((wu)^s)\bigr)^{1/s} w^{-q/p} \\
&amp;\le C\left(\int_{\mathbb{R}^d} |f|^p w\right)^{q/p}
   \left(\int_{\mathbb{R}^d} \bigl(M((wu)^s)\bigr)^{\frac{(p/q)'}{s}} w^{1-(p/q)'}\,\mathrm{d}x\right)^{\frac{1}{(p/q)'}} \\
&amp;\le C\left(\int_{\mathbb{R}^d} |f|^p w\right)^{q/p}
   \left(\int_{\mathbb{R}^d} (wu)^{(p/q)'} w^{1-(p/q)'}\,\mathrm{d}x\right)^{\frac{1}{(p/q)'}} \\
&amp;= C\|f\|_{L^p(w)}^q
   \left(\underbrace{\int_{\mathbb{R}^d} u^{(p/q)'} w(x)\,\mathrm{d}x}_{= 1}\right)^{\frac{1}{(p/q)'}}
= C\|f\|_{L^p(w)}^q.
\end{align*}</span> 两边开 <span class="tex-math">q</span> 次方即可。</p>
<p><strong>注.</strong>外插定理也可以按以下方式叙述：给定 <span class="tex-math">s \ge 1</span>，若对任意 <span class="tex-math">w \in A_{r/s}</span>，<span class="tex-math">T</span> 是 <span class="tex-math">L^r(w) \to L^r(w)</span> 的有界线性算子，则对任意 <span class="tex-math">p &gt; s</span> 及任意 <span class="tex-math">w \in A_{p/s}</span>，<span class="tex-math">T : L^p(w) \to L^p(w)</span> 有界。</p>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>注：对一般不必非负的 <span class="tex-math">\phi \in L^1(\mathbb{R}^d)</span>，此处应取 <span class="tex-math">\frac{\varepsilon}{2\|\phi\|_{L^1}}</span>；另外下文原注临时将逼近恒等参数改记为 <span class="tex-math">t</span> 以区分误差 <span class="tex-math">\varepsilon</span>，但最后一步左侧仍沿写作 <span class="tex-math">\phi_\varepsilon</span> 与 <span class="tex-math">f(\cdot + \varepsilon z)</span>（实应为 <span class="tex-math">\phi_t</span> 与 <span class="tex-math">f(\cdot - t z)</span>）。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn2"><p>原注此处将空间维数 <span class="tex-math">d</span> 临时写作 <span class="tex-math">n</span>，<span class="tex-math">v_n</span> 表示 <span class="tex-math">\mathbb{R}^n</span> 中单位球的体积。<a href="#fnref2" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn3"><p>原注左侧旁记“Def 次线性”，即满足 <span class="tex-math">|T(f_0 + f_1)(x)| \le |Tf_0(x)| + |Tf_1(x)|</span>。<a href="#fnref3" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn4"><p>原注证明中简记 <span class="tex-math">(Y,\nu)</span> 上的测度与变量为 <span class="tex-math">\mu, x</span>，并记 <span class="tex-math">T</span> 的弱 <span class="tex-math">(p_0,p_0)</span>、弱 <span class="tex-math">(p_1,p_1)</span> 常数分别为 <span class="tex-math">A_0, A_1</span>。<a href="#fnref4" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn5"><p>原注此处第二项内层积分区域笔误作 <span class="tex-math">\{x : |f(x)| &gt; c\alpha\}</span>，末行分母笔误作 <span class="tex-math">p - p_1</span>，现据 <span class="tex-math">f_1</span> 定义与 <span class="tex-math">p_0 &lt; p &lt; p_1</span> 修正为 <span class="tex-math">\{x : |f(x)| \le c\alpha\}</span> 与 <span class="tex-math">p_1 - p</span>。<a href="#fnref5" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn6"><p>原注此处积分微元笔误作 <span class="tex-math">\,\mathrm{d}y</span>，实应为 <span class="tex-math">\,\mathrm{d}\mu(y)</span>。<a href="#fnref6" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn7"><p>原注左侧旁记 <span class="tex-math">E = \{w(x) &lt; \infty\}</span>，意即对任意有界正测子集 <span class="tex-math">S</span> 均有 <span class="tex-math">w(S) = \infty</span>，从而 <span class="tex-math">|E| = 0</span>，即 <span class="tex-math">w = \infty\ \text{a.e.}</span>。<a href="#fnref7" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn8"><p>原笔记此处及下文定理 1.3.1 陈述中漏写积分内的权函数 <span class="tex-math">w(x)</span>，依上下文及后文定理 1.3.1 证明补全。<a href="#fnref8" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
