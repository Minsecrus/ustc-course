---
pageClass: material-page
title: "调和分析第 7 讲　Tomas–Stein 限制性估计"
---

# 调和分析第 7 讲　Tomas–Stein 限制性估计

<div class="exam-links">

[全部资料](/materials/) · [调和分析](/math/harmonic-analysis/) · [下载 PDF（172 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/notes/pdf/ha-7.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/notes/ha-7.tex)

</div>

> **课程笔记**　球面上的 Fourier 限制问题与 Tomas–Stein 估计。 据 zhangjy9610.me 收录的 USTC 学习资料排印。

## §7　Tomas–Stein 限制性估计

### §7.1　问题的由来与简化

<div class="exam-body" v-pre>
<p>问：<span class="tex-math">1 \le p \le 2</span> 时，能否将一个 <span class="tex-math">L^p(\mathbb{R}^d)</span> 中的函数 <span class="tex-math">f</span> 的 Fourier 变换 <span class="tex-math">\hat{f}</span> 限制在 <span class="tex-math">S^{d-1}</span> 上，使之成为一个 <span class="tex-math">L^q(S^{d-1})</span>（<span class="tex-math">1 \le q \le \infty</span>）函数？</p>
<p>由共鸣定理知，这和 <span class="tex-math tex-display">\begin{equation}
\|\hat{f}|_{S^{d-1}}\|_{L^q(S^{d-1})} \lesssim \|f\|_{L^p(\mathbb{R}^d)} \tag*{\textcircled{1}}
\end{equation}</span> 是一样的。</p>
<p><span class="tex-math">p = 1</span>，<span class="tex-math">q = \infty</span>，这是显然的。但 <span class="tex-math">p = 2</span>，不可能。</p>
<p><span class="tex-math">1 &lt; p &lt; 2</span> 时，1960s Stein 给出了一部分答案。</p>
<p>在 §2 的 Sobolev 空间章节中，由 trace lemma【原件此处模糊】知： <span class="tex-math tex-display">\begin{equation}
\|\hat{f}|_{S^{d-1}}\|_2 \lesssim \|\langle x \rangle^\sigma f\|_2, \qquad \sigma &gt; 1/2. \tag*{\textcircled{2}}
\end{equation}</span> 但①式是平移不变的，②不是。①在非线性 PDE 中会更加有用。</p>
<p>在本章的证明中，我们会看到①的关键是曲率的存在，而 Trace lemma 并不区分平坦/弯曲。</p>
<p><span class="tex-math">q = 2</span> 时，答案由 Tomas–Stein 限制性定理给出。</p>
<p><strong>定理 7.1.1（Tomas–Stein）</strong><span class="tex-math">d \ge 2</span> 时，<span class="tex-math">\exists\, C_d &gt; 0</span> s.t. <span class="tex-math">\forall f \in L^p(\mathbb{R}^d)</span>， <span class="tex-math tex-display">\|\hat{f}|_{S^{d-1}}\|_{L^2(S^{d-1})} \lesssim_d \|f\|_{L^p(\mathbb{R}^d)}, \qquad p \le p_d := \frac{2d+2}{d+3}.</span> <span class="tex-math">p &gt; p_d</span> 必定不对。 <span class="tex-math">\square</span></p>
<p>在证明之前，我们要指出：<span class="tex-math">S^{d-1}</span> 可以换成任何 <span class="tex-math">\mathbb{R}^d</span> 中的高斯曲率非 <span class="tex-math">0</span> 的超曲面 <span class="tex-math">S</span> 的紧子集 <span class="tex-math">S_0</span>。</p>
<p>例如：<span class="tex-math">S_0 := \{(\xi', |\xi'|^2) \mid \xi' \in \mathbb{R}^{d-1},\, |\xi'| \le 1\}</span> 是 Schrödinger 方程的特征曲面，它的 Gauss 曲率 <span class="tex-math">\ne 0</span>（是截了一部分抛物面）。</p>
<p><span class="tex-math">\tilde{S}_0 := \{(\xi', |\xi'|) \mid \xi' \in \mathbb{R}^{d-1},\, 1 \le |\xi'| \le 2\}</span>，有一个方向曲率为 <span class="tex-math">0</span> <span class="tex-math">\Rightarrow</span> Tomas–Stein 估计在 <span class="tex-math">\tilde{S}_0</span> 上不成立。</p>
<p>下面我们尝试做一些简化。</p>
<p><span class="tex-math">p = 1</span> 时， <span class="tex-math tex-display">\begin{align*}
\|\hat{f}|_{S^{d-1}}\|_{L^2(S^{d-1})} &amp;\le \|\hat{f}|_{S^{d-1}}\|_{L^\infty} |S^{d-1}|^{1/2} \\
&amp;\le \|f\|_{L^1(\mathbb{R}^d)} |S^{d-1}|^{1/2}.
\end{align*}</span> 所以，只用证 <span class="tex-math">p = p_d</span> 的情况，便可用 Riesz–Thorin 插值得到结论。但 <span class="tex-math">p = p_d</span> 是最难证的情况，我们后面会介绍非端点 case 的简单证明。</p>
<p>由于我们考虑的是 <span class="tex-math">L^2</span> 估计，所以可以考虑利用对偶。</p>
<p>首先，由乘法公式，我们可以得到如下结果：对 <span class="tex-math">\forall f, g \in \mathcal{S}(\mathbb{R}^d)</span>，<span class="tex-math">\forall \mu</span>：有限测度，成立： <span class="tex-math tex-display">\int_{\mathbb{R}^d} \hat{f}(\xi) \overline{\hat{g}(\xi)} \,\mathrm{d}\mu(\xi) = \int_{\mathbb{R}^d} f(x)(\overline{g} * \hat{\mu})(x) \,\mathrm{d}x.</span></p>
<p>之后，我们有如下引理：</p>
<p><strong>引理 7.1.1</strong>设 <span class="tex-math">\mu</span> 为 <span class="tex-math">\mathbb{R}^d</span> 上的有限测度，<span class="tex-math">d \ge 2</span>，则 TFAE：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\|\widehat{f\mu}\|_{L^q(\mathbb{R}^d)} \lesssim \|f\|_{L^2(\mu)}</span>，<span class="tex-math">\forall f \in \mathcal{S}(\mathbb{R}^d)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\|\hat{g}\|_{L^2(\mu)} \lesssim \|g\|_{L^{q'}(\mathbb{R}^d)}</span>，<span class="tex-math">\forall g \in \mathcal{S}(\mathbb{R}^d)</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\|\hat{\mu} * f\|_{L^q(\mathbb{R}^d)} \lesssim \|f\|_{L^{q'}(\mathbb{R}^d)}</span>，<span class="tex-math">\forall f \in \mathcal{S}(\mathbb{R}^d)</span>。</p>
</dd>
</dl>
<p><strong>证明：</strong> <span class="tex-math">(1) \Rightarrow (2)</span>：<span class="tex-math">\forall g \in \mathcal{S}(\mathbb{R}^d)</span>， <span class="tex-math tex-display">\begin{align*}
\|\hat{g}\|_{L^2(\mu)} &amp;= \sup_{\substack{f \in \mathcal{S} \\ \|f\|_{L^2(\mu)} = 1}} \left| \int_{\mathbb{R}^d} \hat{g}(\xi) f(\xi) \, \mu(\,\mathrm{d}\xi) \right| \\
&amp;= \sup_f \left| \int_{\mathbb{R}^d} g(x) \widehat{f\mu}(x) \,\mathrm{d}x \right| \\
&amp;\le \sup_f \|g\|_{L^{q'}} \|\widehat{f\mu}\|_{L^q} \\
&amp;\lesssim \sup_f \|f\|_2 \|g\|_{q'} \lesssim \|g\|_{q'}.
\end{align*}</span> <span class="tex-math">(2) \Rightarrow (1)</span> 也是一样的。</p>
<p>从而 <span class="tex-math tex-display">\begin{align*}
\|\widehat{\hat{g}\mu}\|_{L^q(\mathbb{R}^d)} &amp;\lesssim \|\hat{g}\|_{L^2(\mu)} \\
&amp;\lesssim \|g\|_{L^{q'}(\mathbb{R}^d)}, \qquad \forall g \in \mathcal{S}(\mathbb{R}^d).
\end{align*}</span> 而由 <span class="tex-math">\widehat{\hat{g}\mu} = g * \hat{\mu}</span> 知： <span class="tex-math tex-display">\begin{align*}
\|\hat{\mu} * f\|_{L^q(\mathbb{R}^d)} &amp;= \|\widehat{\hat{f}\mu}\|_{L^q(\mathbb{R}^d)} \\
&amp;\lesssim \|\hat{f}\|_{L^2(\mu)} \lesssim \|f\|_{L^{q'}(\mathbb{R}^d)}.
\end{align*}</span> <span class="tex-math">(1),(2) \Rightarrow (3)</span> 得证。</p>
<p><span class="tex-math">(3) \Rightarrow (2)</span>：只需注意： <span class="tex-math tex-display">\begin{align*}
\int g(x)(\hat{\mu} * f)(x) \,\mathrm{d}x &amp;= \int g(x)(\mu \check{f})^{\wedge}(x) \,\mathrm{d}x \\
&amp;= \int \hat{g}(\xi)\check{f}(\xi) \, \mu(\,\mathrm{d}\xi).
\end{align*}</span> 且 <span class="tex-math">|\mathrm{RHS}| \lesssim \|g\|_{L^{q'}} \|f\|_{q'}</span>。</p>
<p>令 <span class="tex-math">f(x) = g(-x)</span>，就有 <span class="tex-math">\|\hat{g}\|_{L^2(\mu)} \lesssim \|g\|_{L^{q'}(\mathbb{R}^d)}^2</span><a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a>。</p>
<p>取 <span class="tex-math">\mu = \sigma_{S^{d-1}}</span>，就有</p>
<p><strong>推论 7.1.1</strong>TFAE：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\|\hat{f}|_{S^{d-1}}\|_{L^2(\sigma)} \lesssim \|f\|_{L^{q'}(\mathbb{R}^d)}</span>，for <span class="tex-math">q' = \dfrac{2d+2}{d+3}</span>，<span class="tex-math">\forall f \in \mathcal{S}(\mathbb{R}^d)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\|\widehat{g\sigma_{S^{d-1}}}\|_{L^q(\mathbb{R}^d)} \lesssim \|g\|_{L^2(\sigma)}</span>，for <span class="tex-math">q = \dfrac{2d+2}{d-1}</span>，<span class="tex-math">g \in \mathcal{S}(\mathbb{R}^d)</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>由 <span class="tex-math">(1),(2)</span>：<span class="tex-math">f \in \mathcal{S}(\mathbb{R}^d)</span>，<span class="tex-math">q = \dfrac{2d+2}{d-1}</span> <span class="tex-math tex-display">\Rightarrow \|f * \widehat{\sigma_{S^{d-1}}}\|_{L^q(\mathbb{R}^d)} \lesssim \|f\|_{L^{q'}(\mathbb{R}^d)}.</span></p>
</dd>
</dl>
<p><strong>注：</strong>实际上： <span class="tex-math tex-display">\begin{align*}
&amp;\|\hat{f}|_{S^{d-1}}\|_{L^p(\sigma)} \lesssim \|f\|_{L^{q'}(\mathbb{R}^d)}, \qquad \forall f \in \mathcal{S} \\
\Longleftrightarrow\quad &amp;\forall g \in \mathcal{S}, \quad \|\widehat{g\sigma_{S^{d-1}}}\|_{L^q(\mathbb{R}^d)} \lesssim \|g\|_{L^{p'}(\sigma)}.
\end{align*}</span> <span class="tex-math">\square</span></p>
</div>

### §7.2　Tomas–Stein 非端点情形

<div class="exam-body" v-pre>
<p>本节证明 <span class="tex-math">p &lt; p_d = \dfrac{2d+2}{d+3}</span> 时的情况。</p>
<p>设 <span class="tex-math">\psi</span> 为 Littlewood–Paley bump，支于 <span class="tex-math">\left\{\dfrac{1}{2} \le |\xi| \le 2\right\}</span>，则 <span class="tex-math">\forall x \ne 0</span>，<span class="tex-math">\sum_j \psi\!\left(\dfrac{x}{2^j}\right) = 1</span>。 <span class="tex-math tex-display">\varphi(x) := 1 - \sum_{j \ge 0} \psi\!\left(\frac{x}{2^j}\right) \in C_0^\infty(\mathbb{R}^d).</span></p>
<p>由推论 7.1.1 知，只用证 <span class="tex-math tex-display">\|f * \widehat{\sigma_{S^{d-1}}}\|_{L^{p'}} \lesssim \|f\|_{L^p(\mathbb{R}^d)}, \qquad \forall f \in \mathcal{S}(\mathbb{R}^d).</span> 由 Young 不等式： <span class="tex-math tex-display">\|f * (\varphi \widehat{\sigma_{S^{d-1}}})\|_{L^{p'}(\mathbb{R}^d)} \le \|f\|_{L^p(\mathbb{R}^d)} \|\varphi \widehat{\sigma_{S^{d-1}}}\|_{L^r},</span> 其中 <span class="tex-math">1 + \dfrac{1}{p'} = \dfrac{1}{r} + \dfrac{1}{p} \Rightarrow \dfrac{2}{p'} = \dfrac{1}{r}</span>。</p>
<p>所以，只用求 <span class="tex-math">\psi_j</span> 对应积分核 <span class="tex-math">K_j(x) = \psi\!\left(\dfrac{x}{2^j}\right)\widehat{\sigma_{S^{d-1}}}(x)</span> 的估计。</p>
<p>具体而言，我们要证： <span class="tex-math tex-display">\|f * K_j\|_{L^{p'}(\mathbb{R}^d)} \lesssim 2^{-j\varepsilon} \|f\|_{L^p(\mathbb{R}^d)}, \qquad \forall f \in \mathcal{S}(\mathbb{R}^d),\; \forall j \ge 0,\; \text{for some small } \varepsilon&gt; 0.</span> 之后，对 <span class="tex-math">j</span> 求和即可。</p>
<p>为此，我们只用证 <span class="tex-math">L^2 \to L^2</span>，<span class="tex-math">L^1 \to L^\infty</span> 估计，之后插值即可。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">L^2 \to L^2</span> 估计<a href="#fn2" class="footnote-ref" id="fnref2" role="doc-noteref"><sup>2</sup></a>： <span class="tex-math tex-display">\begin{align*}
    \|f * K_j\|_{L^2} &amp;= \|\hat{f}\|_{L^2} \|\widehat{K_j}\|_{L^\infty} \\
    &amp;= \|f\|_{L^2} \|2^{jd} \hat{\psi}(2^j \cdot) * \sigma_{S^{d-1}}\|_{L^\infty} \\
    &amp;\lesssim \|f\|_{L^2} \, 2^{jd} 2^{-j(d-1)} \\
    &amp;= 2^j \|f\|_{L^2}.
\end{align*}</span></p>
</dd>
</dl>
<p>又： <span class="tex-math tex-display">\begin{align*}
\|f * K_j\|_{L^\infty} &amp;\le \|f\|_{L^1} \|K_j\|_{L^\infty} \\
&amp;\lesssim 2^{-j\frac{d-1}{2}} \|f\|_1.
\end{align*}</span></p>
<p>故插值得： <span class="tex-math tex-display">\|f * K_j\|_{p'} \lesssim 2^{-j\theta \frac{d-1}{2} + j(1-\theta)} \|f\|_p,</span> <span class="tex-math tex-display">\frac{1}{p'} = \frac{\theta}{\infty} + \frac{1-\theta}{2} = \frac{1-\theta}{2}.</span> <span class="tex-math tex-display">\begin{align*}
\Longleftrightarrow\quad &amp;\frac{d-1}{2}\theta - (1-\theta) = \frac{d+1}{2}\theta - 1 &gt; 0 \\
\Longleftrightarrow\quad &amp;(d+1) \cdot \left(\frac{1}{2} - \frac{1}{p'}\right) - 1 &gt; 0 \\
\Longleftrightarrow\quad &amp;p' &gt; \frac{2d+2}{d-1} \\
\Longleftrightarrow\quad &amp;p &lt; \frac{2d+2}{d+3} = p_d.{}^{\ast}
\end{align*}</span> <a href="#fn3" class="footnote-ref" id="fnref3" role="doc-noteref"><sup>3</sup></a> <span class="tex-math">\square</span></p>
</div>

### §7.3　端点估计与 Knapp 反例

<div class="exam-body" v-pre>
<p>在 §7.2 非端点估计证明中，若将 <span class="tex-math">p</span> 设为 <span class="tex-math">p_d</span>，则求和会发散。那么，我们可以考虑“先求和，后插值”。</p>
<p>具体而言：<u>Recall</u>：Riesz–Thorin 插值定理的证明基于三线引理，其核心 idea 搬到现在是对 <span class="tex-math">T_j : f \mapsto f * K_j</span>，以某种权重求和：i.e. <span class="tex-math">T_z := \sum_{j \ge 0} w_j(z) T_j</span>。<span class="tex-math">T_z</span> 在 <span class="tex-math">0 \le \operatorname{Re} z \le 1</span> 中收敛到一个算子值的解析函数，且： <span class="tex-math tex-display">\begin{align*}
&amp;T_z : L^1 \to L^\infty \qquad \text{for } \operatorname{Re} z = 1, \\
&amp;T_z : L^2 \to L^2 \qquad \text{for } \operatorname{Re} z = 0, \\
\Rightarrow\quad &amp;T_\theta : L^p \to L^{p'} \qquad \text{for } \frac{1}{p'} = \frac{1-\theta}{2},\quad 0 \le \theta \le 1.
\end{align*}</span></p>
<p>所以，<span class="tex-math">w_j(z)</span> 的选择一定要慎重，使得 <span class="tex-math">T_\theta</span> 在某个 <span class="tex-math">\theta</span> 处，正好是“与 <span class="tex-math">\widehat{\sigma_{S^{d-1}}}</span> 卷积”。</p>
<p><strong>复插值证明法：</strong></p>
<p>考虑超曲面 <span class="tex-math">\xi_d = h(\xi')</span>，非零曲率，<span class="tex-math">\xi' \in \mathbb{R}^{d-1}</span>。</p>
<p>定义： <span class="tex-math tex-display">M_z(\xi) = \frac{1}{\Gamma(z)} (\xi_d - h(\xi'))_+^{z-1} \chi_1(\xi') \chi_2(\xi_d - h(\xi')),</span> 其中 <span class="tex-math">\chi_1 \in C_0^\infty(\mathbb{R}^{d-1})</span>，<span class="tex-math">\chi_2 \in C_0^\infty(\mathbb{R})</span> 是光滑的截断函数，<span class="tex-math">\operatorname{Re} z &gt; 0</span>。</p>
<p>我们证明，<span class="tex-math">(*)</span>：<span class="tex-math">T_z f := (M_z \hat{f})^{\vee}</span> 可以由向 <span class="tex-math">\operatorname{Re} z \le 0</span> 作全纯开拓的方式定义。</p>
<p>主要的估计是： <span class="tex-math tex-display">\begin{align}
\|T_z\|_{2 \to 2} &amp;\le B(z) \qquad \text{for } \operatorname{Re} z = 1, \qquad\text{\textcircled{1}} \\*
\|T_z\|_{1 \to \infty} &amp;\le A(z) \qquad \text{for } \operatorname{Re} z = -\frac{d-1}{2}. \qquad\text{\textcircled{2}}
\end{align}</span> <span class="tex-math">A(z), B(z)</span> 在 <span class="tex-math">|\operatorname{Im} z| \to \infty</span> 时增长比 <span class="tex-math">\mathrm{e}^{c|z|^2}</span> 快<a href="#fn4" class="footnote-ref" id="fnref4" role="doc-noteref"><sup>4</sup></a>。</p>
<p>我们将会看见，<span class="tex-math">(\xi_d - h(\xi'))_+^{z-1}</span> 在 <span class="tex-math">z = 0</span> 处的奇性会与 <span class="tex-math">\dfrac{1}{\Gamma(z)}</span> 的 <span class="tex-math">z = 0</span> 处零点抵消， <span class="tex-math tex-display">\begin{equation}
\Rightarrow M_0(\xi) = \chi_1(\xi') \delta_0(\xi_d - h(\xi')) \qquad \text{（后面会证）} \tag*{\textcircled{3}}
\end{equation}</span> 这说明 <span class="tex-math">M_0(\xi) \approx</span> 曲面测度。</p>
<p>再用 Stein 复插值，知：<span class="tex-math">f \mapsto \widehat{M_0} * f</span> 是 <span class="tex-math">L^p \to L^{p'}</span> 有界的。由之前一节计算知，<span class="tex-math">\dfrac{1}{p'} = \dfrac{d-1}{2d+2} \Rightarrow p = p_d</span>。</p>
<p>因此，现在待证的只有 ①、②、③。</p>
<p>首先：<u>Recall</u>：<span class="tex-math">\Gamma(z)^{-1}</span> 是整函数，有一阶零点 <span class="tex-math">z = 0, -1, -2, \dots</span> <span class="tex-math tex-display">\frac{1}{\Gamma(z)} = z \mathrm{e}^{\gamma z} \prod_{\nu=1}^{\infty} \left(1 + \frac{z}{\nu}\right) \mathrm{e}^{-z/\nu}, \qquad \forall z = x + \mathrm{i}y,\quad \frac{1}{\Gamma(z)} \text{ converge.}</span> <span class="tex-math tex-display">\begin{align*}
\therefore \left|\frac{1}{\Gamma(z)}\right|^2 &amp;\le |z|^2 \mathrm{e}^{2\gamma x} \prod_{\nu=1}^{\infty} \left(\left(1 + \frac{x}{\nu}\right)^2 + \left(\frac{y}{\nu}\right)^2\right) \mathrm{e}^{-2x/\nu} \\
&amp;\le |z|^2 \mathrm{e}^{2\gamma x} \prod_{\nu=1}^{\infty} \left(\mathrm{e}^{\frac{|z|^2}{\nu^2} + \frac{2x}{\nu} - \frac{2x}{\nu}}\right) \\
&amp;= |z|^2 \mathrm{e}^{2\gamma x} \mathrm{e}^{\pi^2 |z|^2 / 6}.
\end{align*}</span></p>
<p>特别，<span class="tex-math">\operatorname{Re} z = 1</span> 时，<span class="tex-math">\forall \xi \in \mathbb{R}^d</span>， <span class="tex-math tex-display">\begin{align*}
|M_z(\xi)| &amp;\le (1 + y^2) \mathrm{e}^{2\gamma} \mathrm{e}^{\frac{\pi^2}{6}(1 + y^2)} \chi_1(\xi') \chi_2(\xi_d - h(\xi')) \\
&amp;\le C \mathrm{e}^{c y^2}.
\end{align*}</span></p>
<p>从而①得证。实际上 optimal 的界是 <span class="tex-math">|y|^{1/2}\mathrm{e}^{\pi |y|/2}</span> as <span class="tex-math">|y| \to \infty</span>。</p>
<p>再证③。设 <span class="tex-math">\varphi \in \mathcal{S}(\mathbb{R}^d)</span>，则 <span class="tex-math">\forall \operatorname{Re} z &gt; 0</span>， <span class="tex-math tex-display">\begin{align}
\int_{\mathbb{R}^d} M_z(\xi)\varphi(\xi)\,\mathrm{d}\xi
&amp;\overset{t=\xi_d - h(\xi')}{=}
\frac{1}{\Gamma(z)} \int_{\mathbb{R}^{d-1}} \int_0^\infty \chi_2(t)\varphi\bigl(\xi', t + h(\xi')\bigr) t^{z-1}\,\mathrm{d}t\,\chi_1(\xi')\,\mathrm{d}\xi' \\
&amp;\underset{\text{分部积分}}{\overset{t^{z-1}=\frac{\mathrm{d}}{\mathrm{d}t}\left(\frac{t^z}{z}\right)}{=}}
-\frac{1}{z\Gamma(z)} \int_{\mathbb{R}^{d-1}} \int_0^\infty \partial_t\Bigl(\chi_2(t)\varphi\bigl(\xi', t + h(\xi')\bigr)\Bigr) t^z\,\mathrm{d}t\,\chi_1(\xi')\,\mathrm{d}\xi'. \tag{$\#$}
\end{align}</span> 右边在 <span class="tex-math">\operatorname{Re} z &gt; -1</span> 时良定。</p>
<p>在 <span class="tex-math">z = 0</span> 时，由于 <span class="tex-math">z\Gamma(z) = 1</span> at <span class="tex-math">z = 0</span>， <span class="tex-math tex-display">\implies \int_{\mathbb{R}^d} M_0(\xi)\varphi(\xi)\,\mathrm{d}\xi
= \int_{\mathbb{R}^{d-1}} \chi_2(0)\varphi\bigl(\xi', h(\xi')\bigr)\chi_1(\xi')\,\mathrm{d}\xi'.</span> <span class="tex-math">\implies M_z</span> 在 <span class="tex-math">z = 0</span> 处的全纯开拓取值的确如③所示。</p>
<p>易见 <span class="tex-math">M_0 \approx \sigma_S</span>，<span class="tex-math">S = \{(\xi', h(\xi')) \mid \xi' \in \mathbb{R}^{d-1}\}</span>。这正是我们想要的 <span class="tex-math">(\widehat{\sigma_S} * f)</span>。</p>
<p>注意到，<span class="tex-math">(\#)</span> 是对 <span class="tex-math">\operatorname{Re} z &gt; -1</span> 的全纯开拓。不断地分部积分，有（<span class="tex-math">M_z</span> 全纯）： <span class="tex-math tex-display">\begin{align*}
\int_{\mathbb{R}^d} M_z(\xi)\varphi(\xi)\,\mathrm{d}\xi
&amp;= \frac{(-1)^k}{z(z+1)\cdots(z+k-1)\Gamma(z)} \int_{\mathbb{R}^{d-1}} \chi_1(\xi') \\
&amp;\qquad \cdot \int_0^\infty t^{z+k-1} \partial_t^k\Bigl(\chi_2(t)\varphi\bigl(\xi', t + h(\xi')\bigr)\Bigr)\,\mathrm{d}t\,\mathrm{d}\xi', \qquad \operatorname{Re} z &gt; -k.
\end{align*}</span></p>
<p>最后还差②的证明，i.e. <span class="tex-math">\operatorname{Re} z = -\dfrac{d-1}{2}</span> 时， <span class="tex-math tex-display">\|T_z\|_{1 \to \infty} \le A(z).</span> 记：<span class="tex-math">T_z f = \check{M}_z * f</span>（注意 <span class="tex-math">+</span>、<span class="tex-math">-</span> 号！）。 <span class="tex-math tex-display">\begin{align*}
\|T_z f\|_{L^\infty} &amp;= \|\check{M}_z * f\|_{L^\infty} \\
&amp;\le \|\check{M}_z\|_{L^\infty} \|f\|_{L^1} \\
&amp;= \|\widehat{M}_z\|_{L^\infty} \|f\|_{L^1}.
\end{align*}</span> 因此，需估计的是 <span class="tex-math">\|\widehat{M}_z\|_{L^\infty}</span>。</p>
<p><strong>Claim：</strong>设 <span class="tex-math">N \in \mathbb{Z}_+</span>，<span class="tex-math">N &gt; \operatorname{Re} z + 1 &gt; 0</span>，则 <span class="tex-math tex-display">\left| \int_0^\infty \mathrm{e}^{-2\pi\mathrm{i}t\tau} t^z \chi_2(t)\,\mathrm{d}t \right|
\lesssim_N \frac{(1 + |z|)^N}{1 + \operatorname{Re} z}(1 + |\tau|)^{-\operatorname{Re} z - 1}.</span></p>
<p>先假设 Claim 成立，下面来计算 <span class="tex-math">\widehat{M}_z(x)</span>。</p>
<p>设 <span class="tex-math">k \in \mathbb{Z}^+</span>，<span class="tex-math">\operatorname{Re} z &gt; -k</span>，则 <span class="tex-math tex-display">\begin{align*}
\widehat{M}_z(x)
&amp;= \int \mathrm{e}^{-2\pi\mathrm{i}x\cdot\xi} \frac{1}{\Gamma(z)}
\underbrace{\bigl(\xi_d - h(\xi')\bigr)_+^{z-1}}_{\text{令 } t = \xi_d - h(\xi')}
\chi_1(\xi')\chi_2\bigl(\xi_d - h(\xi')\bigr)\,\mathrm{d}\xi'\,\mathrm{d}\xi_d \\
&amp;= \frac{1}{\Gamma(z)} \int_0^\infty \mathrm{e}^{-2\pi\mathrm{i}x_d t} t^{z-1}\chi_2(t)\,\mathrm{d}t
\int_{\mathbb{R}^{d-1}} \mathrm{e}^{-2\pi\mathrm{i}(x'\cdot\xi' + x_d h(\xi'))}\chi_1(\xi')\,\mathrm{d}\xi' \\
&amp;\underset{\text{分部 } k \text{ 次}}{\overset{\text{第 1 个积分}}{=}}
\frac{(-1)^k}{\Gamma(z)\,z(z+1)\cdots(z+k-1)}
\int_0^\infty \bigl(\mathrm{e}^{-2\pi\mathrm{i}x_d t}\chi_2(t)\bigr)^{(k)} t^{z+k-1}\,\mathrm{d}t \\
&amp;\qquad \cdot \int_{\mathbb{R}^{d-1}} \mathrm{e}^{-2\pi\mathrm{i}(x'\cdot\xi' + x_d h(\xi'))}\chi_1(\xi')\,\mathrm{d}\xi',
\qquad \forall \operatorname{Re} z &gt; -k.
\end{align*}</span></p>
<p>现设 <span class="tex-math">\operatorname{Re} z = -\dfrac{d-1}{2}</span>，取 <span class="tex-math">k</span> s.t. <span class="tex-math">1 - k \le \operatorname{Re} z &lt; 2 - k</span>。这样在 Claim 中，用 <span class="tex-math">z + k - 1</span> 替换 <span class="tex-math">z</span>，令 <span class="tex-math">N = 2</span>，对 <span class="tex-math">\widehat{M}_z(x)</span> 中第一项积分有估计： <span class="tex-math tex-display">\left| \int_0^\infty \bigl(\mathrm{e}^{-2\pi\mathrm{i}x_d t}\chi_2(t)\bigr)^{(k)} t^{z+k-1}\,\mathrm{d}t \right|
\lesssim_k \frac{(1 + |z|)^2}{k + \operatorname{Re} z}(1 + |x_d|)^{-\operatorname{Re} z}.</span></p>
<p>第 2 项，用震荡积分固相法知， <span class="tex-math tex-display">\left| \int_{\mathbb{R}^{d-1}} \mathrm{e}^{-2\pi\mathrm{i}(x'\cdot\xi' + h(\xi')x_d)} \chi_1(\xi')\,\mathrm{d}\xi' \right|
\lesssim (1 + |x_d|)^{-\frac{d-1}{2}}.</span> 要注意，以上二式中，<span class="tex-math">|x_d|</span> 的增长被抵消。</p>
<p><span class="tex-math">\therefore \operatorname{Re}(z) = -\dfrac{d-1}{2}</span> 时<a href="#fn5" class="footnote-ref" id="fnref5" role="doc-noteref"><sup>5</sup></a>， <span class="tex-math tex-display">\begin{align*}
\|\widehat{M}_z\|_\infty
&amp;\lesssim_d \left| \frac{1}{\Gamma(z)\,z(z+1)\cdots(z+k-1)} \right| (1 + |z|)^2 \\
&amp;\lesssim |z|\langle z \rangle^2 \mathrm{e}^{\gamma\operatorname{Re} z} \mathrm{e}^{\frac{\pi^2 |z|^2}{12}} \\
&amp;=: A(z).\tag*{$\square$}
\end{align*}</span></p>
<p>所以现在只差验证 Claim。这需要分两段：<span class="tex-math">t\tau \gg 1</span> or <span class="tex-math">\lesssim 1</span>。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><u><span class="tex-math">t\tau</span> 小</u>：设 <span class="tex-math">\varphi \in C_0^\infty(\mathbb{R})</span>，满足 <span class="tex-math tex-display">\varphi(t) = \begin{cases}
1, &amp; |t| \le 1, \\
0, &amp; |t| \ge 2.
\end{cases}</span> <span class="tex-math">0 \le \chi_2 \le 1</span>，有： <span class="tex-math tex-display">\begin{align*}
\left| \int_0^\infty \mathrm{e}^{-2\pi\mathrm{i}t\tau} t^z \varphi(t\tau)\chi_2(t)\,\mathrm{d}t \right|
&amp;\le \int_0^\infty t^{\operatorname{Re} z} \varphi(t|\tau|)\,\mathrm{d}t \\
&amp;\le |\tau|^{-\operatorname{Re} z - 1} \int_0^2 t^{\operatorname{Re} z}\,\mathrm{d}t \\
&amp;\lesssim \frac{(1 + |\tau|)^{-\operatorname{Re} z - 1}}{\operatorname{Re} z + 1}.
\end{align*}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">t\tau</span> 大： <span class="tex-math tex-display">\begin{align*}
\left| \int_0^\infty \mathrm{e}^{-2\pi\mathrm{i}t\tau} t^z \bigl(1 - \varphi(t\tau)\bigr)\chi_2(t)\,\mathrm{d}t \right|
&amp;\lesssim |\tau|^{-N} \int_0^\infty \left| \partial_t^N\Bigl(t^z\bigl(1 - \varphi(t\tau)\bigr)\chi_2(t)\Bigr) \right|\,\mathrm{d}t \\
&amp;\lesssim_N |\tau|^{-N}|z(z-1)\cdots(z-N+1)| \int_{\frac{1}{|\tau|}}^\infty t^{\operatorname{Re} z - N}\,\mathrm{d}t \\
&amp;\quad + |\tau|^{-N}|\tau|^N |\tau|^{-\operatorname{Re} z - 1} \\
&amp;\quad + |\tau|^{-N} \int_0^1 t^{\operatorname{Re} z}|\chi_2^{(N)}(t)|\,\mathrm{d}t \\
&amp;\lesssim_N \bigl(|z(z-1)\cdots(z-N+1)| + 1\bigr)|\tau|^{-\operatorname{Re} z - 1} + |\tau|^{-N}.
\end{align*}</span></p>
</dd>
</dl>
<p>由于 <span class="tex-math">\operatorname{Re} z &lt; N - 1</span>，知 Claim <span class="tex-math">\checkmark</span>。 <span class="tex-math">\square</span></p>
<p>后面我们会用 HLS 不等式大大简化这个利用复插值的证明。</p>
<p>现在来看 Knapp 构造的一个例子，表明 <span class="tex-math">p_d = \dfrac{2d+2}{d+3}</span> 是 optimal 的<a href="#fn6" class="footnote-ref" id="fnref6" role="doc-noteref"><sup>6</sup></a>。利用 Cor 7.1.1 (2) 知这等价于证明<a href="#fn7" class="footnote-ref" id="fnref7" role="doc-noteref"><sup>7</sup></a> <span class="tex-math tex-display">\|\widehat{g\sigma_{S^{d-1}}}\|_{L^q(\mathbb{R}^d)} \lesssim \|g\|_{L^2(\sigma)},
\qquad q = \frac{2d+2}{d-1}\text{ 是 optimal 的}.</span></p>
<p>Fix <span class="tex-math">\delta &gt; 0</span>，设 <span class="tex-math">g \in \mathcal{S}</span>，<span class="tex-math">g = 1</span> on <span class="tex-math">B\bigl(e_d = (0,\dots,0,1), \sqrt{\delta}\bigr)</span>，<span class="tex-math">g \ge 0</span>，<span class="tex-math">\operatorname{spt} g \subset B(e_d, 2\sqrt{\delta})</span>。则 <span class="tex-math tex-display">\begin{align*}
|\widehat{g\sigma}(\xi)|
&amp;= \left| \int \mathrm{e}^{-2\pi\mathrm{i}\left(x'\cdot\xi' + \xi_d(\sqrt{1-|x'|^2} - 1)\right)}
\frac{g\bigl(x', \sqrt{1-|x'|^2}\bigr)}{\sqrt{1-|x'|^2}}\,\mathrm{d}x' \right| \\
&amp;\ge \left| \int \cos\Bigl(2\pi\bigl(x'\cdot\xi' + \xi_d(\sqrt{1-|x'|^2} - 1)\bigr)\Bigr)
\underbrace{g\bigl(x', \sqrt{1-|x'|^2}\bigr)\frac{\,\mathrm{d}x'}{\sqrt{1-|x'|^2}}}_{\ge 0\text{（正）}} \right|.
\end{align*}</span> 要注意，此时 <span class="tex-math">x'</span> 很小（<span class="tex-math">|x'| \le 2\sqrt{\delta}</span>）。设 <span class="tex-math">|\xi'| \le \dfrac{(\sqrt{\delta})^{-1}}{100}</span>，<span class="tex-math">|\xi_d| \le \dfrac{1}{100\delta}</span>，则 <span class="tex-math tex-display">\bigl|x'\cdot\xi' + \xi_d(\sqrt{1-|x'|^2} - 1)\bigr|
\le \sqrt{\delta}\cdot\frac{1}{100\sqrt{\delta}} + \frac{\delta^{-1}}{100}(\sqrt{\delta})^2
\le \frac{1}{50}.</span> <span class="tex-math">\therefore \text{上式} \ge \cos\dfrac{\pi}{4}\int g\,\mathrm{d}\sigma \gtrsim \delta^{\frac{d-1}{2}}</span>。</p>
<p><span class="tex-math">\widehat{g\sigma}(\xi)</span> 的支集大约是一个 <span class="tex-math">\delta^{-\frac{1}{2}} \times \cdots \times \delta^{-\frac{1}{2}} \times \delta^{-1}</span> 的长方体。所以 <span class="tex-math tex-display">\begin{align*}
\|\widehat{g\sigma_{S^{d-1}}}\|_{L^q}
&amp;\gtrsim \delta^{\frac{d-1}{2}} \bigl(\delta^{-\frac{d-1}{2}}\delta^{-1}\bigr)^{\frac{1}{q}} \\
&amp;= \delta^{\frac{d-1}{2} - \frac{d+1}{2q}}.
\end{align*}</span> 又 <span class="tex-math">\|g\|_{L^2} \lesssim \delta^{\frac{d-1}{4}}</span>，所以 <span class="tex-math tex-display">\frac{d-1}{4} \le \frac{d-1}{2} - \frac{d+1}{2q}
\implies q \ge \frac{2d+2}{d-1}.\tag*{$\square$}</span></p>
<p><strong>Rmk：</strong>我们在此对上述证明步骤解释一下（尤其关于 Fourier 支集）。可以这么想象： <span class="tex-math tex-display">\bigl(f(\lambda\,\cdot)\bigr)^\wedge(\xi) = \lambda^{-d}\hat{f}\Bigl(\frac{\xi}{\lambda}\Bigr).</span> 从而若 <span class="tex-math">f</span> 支集在 <span class="tex-math">|x| \lesssim \dfrac{1}{\lambda}</span>，则 <span class="tex-math">\hat{f}</span> 支集在 <span class="tex-math">|\xi| \lesssim \lambda</span>。</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/materials/ha-7-fig-01.svg" alt="图 1" loading="lazy" /></span> <span class="tex-math">\square</span></p>
</div>
<p>下面来看 HLS 不等式的巧证。我们要证的是 <span class="tex-math tex-display">\|f * \hat{\mu}\|_{L^{p'}(\mathbb{R}^d)} \lesssim_d \|f\|_{L^p(\mathbb{R}^d)}, \qquad \forall f \in \mathcal{S}(\mathbb{R}^d),</span> 其中，<span class="tex-math">p = p_d = \dfrac{2d+2}{d+3}</span>，<span class="tex-math">\mu = \psi\sigma_S</span>，<span class="tex-math">\psi \in C_c^\infty</span>，支集很小。</p>
<p>不妨，局部曲面 <span class="tex-math">S</span> 可写作 <span class="tex-math">x_d = \phi(x')</span>（在 <span class="tex-math">x' = 0 \in \mathbb{R}^{d-1}</span> 附近），<span class="tex-math">\phi(0) = 0</span>，<span class="tex-math">\nabla\phi(0) = 0</span>，<span class="tex-math">\left.\operatorname{Hess}\phi(x')\right|_{x'=0} \neq 0</span>。</p>
<p>令 <span class="tex-math">x = (x', t)</span>，则 <span class="tex-math tex-display">(f * \hat{\mu})(x) = \int_{\mathbb{R}^d} K(x' - y', t - s) f(y', s)\,\mathrm{d}y'\,\mathrm{d}s.</span> <span class="tex-math">K = \hat{\mu}</span>。由震荡积分固相法可得 <span class="tex-math tex-display">|K(x' - y', t - s)| \lesssim \langle t - s \rangle^{-\frac{d-1}{2}}, \qquad \forall x', y' \in \mathbb{R}^{d-1}.</span></p>
<p>因此，令 <span class="tex-math">U(t)g(x') := \int_{\mathbb{R}^{d-1}} K(x' - y', t) g(y')\,\mathrm{d}y'</span>，<span class="tex-math">g \in \mathcal{S}(\mathbb{R}^{d-1})</span>。 <span class="tex-math tex-display">\begin{align*}
\|U(t)g\|_{L^\infty} &amp;\lesssim \langle t \rangle^{-\frac{d-1}{2}} \|g\|_1, \\
\|U(t)g\|_{L^2} &amp;\lesssim \|g\|_{L^2}, \qquad \forall t \in \mathbb{R}\quad \bigl(K(\hat{\cdot}, t) \in L^\infty(\mathbb{R}^{d-1})\text{ uniformly in } t\bigr).
\end{align*}</span> 插值即有<a href="#fn8" class="footnote-ref" id="fnref8" role="doc-noteref"><sup>8</sup></a>： <span class="tex-math tex-display">\|U(t)g\|_{p'} \lesssim \langle t \rangle^{-\frac{d-1}{2}\left(\frac{1}{p} - \frac{1}{p'}\right)} \|g\|_p,</span> <span class="tex-math tex-display">\|f * \hat{\mu}\|_{L^{p'}(\mathbb{R}^d)}
\lesssim \left\| \int_{-\infty}^\infty \langle t - s \rangle^{-\frac{d-1}{2}\left(\frac{1}{p} - \frac{1}{p'}\right)} \|f(s)\|_{L^p(\mathbb{R}^{d-1})}\,\mathrm{d}s \right\|_{L_t^{p'}}.</span></p>
<p>由 Hardy–Littlewood–Sobolev 不等式便有 <span class="tex-math tex-display">\text{上式} \lesssim \|f\|_{L^p(\mathbb{R}^d)}</span> <span class="tex-math tex-display">\left(p = p_d \implies \frac{d-1}{2}\left(\frac{1}{p} - \frac{1}{p'}\right) = \frac{d-1}{d+1}\right).\tag*{$\square$}</span></p>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原件此处写作 <span class="tex-math">f(x)=g(-x)</span> 且左侧未写平方；严格而言取 <span class="tex-math">f(x)=\overline{g(-x)}</span> 可得 <span class="tex-math">\|\hat{g}\|_{L^2(\mu)}^2 \lesssim \|g\|_{L^{q'}(\mathbb{R}^d)}^2</span>。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn2"><p>原件第一行写作等号，严格而言由 Plancherel 定理应为 <span class="tex-math">\|f * K_j\|_{L^2} = \|\hat{f}\widehat{K_j}\|_{L^2} \le \|\hat{f}\|_{L^2}\|\widehat{K_j}\|_{L^\infty}</span>。<a href="#fnref2" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn3"><p>原件末行笔误写作 <span class="tex-math">p_d &lt; \frac{2d+2}{d+3} = p_d</span>，此处已修正为 <span class="tex-math">p &lt; \frac{2d+2}{d+3} = p_d</span>。<a href="#fnref3" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn4"><p>原件此处写作“快”，实为笔误，Stein 复插值定理要求允许增长条件（不比 <span class="tex-math">\mathrm{e}^{c|z|^2}</span> 快，即慢于双指数增长），下文亦给出了上界 <span class="tex-math">|M_z(\xi)| \le C\mathrm{e}^{cy^2}</span>。<a href="#fnref4" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn5"><p>原手稿下式分母笔误写为 <span class="tex-math">\Gamma(z)(z-1)\cdots(z-k+1)</span>，据上页分部积分结果应为 <span class="tex-math">\Gamma(z)\,z(z+1)\cdots(z+k-1)</span>。<a href="#fnref5" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn6"><p>原手稿此处将 <span class="tex-math">p_d</span> 笔误写为 <span class="tex-math">\frac{2d+3}{d+1}</span>。<a href="#fnref6" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn7"><p>原手稿下式右端略似 <span class="tex-math">\|g\|_{L^1(\sigma)}</span>，结合上下文及后文 <span class="tex-math">\|g\|_{L^2}</span> 估计应为 <span class="tex-math">\|g\|_{L^2(\sigma)}</span>。<a href="#fnref7" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn8"><p>原手稿下面第二式积分下限笔误写为 <span class="tex-math">0</span>，结合上页定义应对 <span class="tex-math">s \in \mathbb{R}</span> 积分。<a href="#fnref8" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
