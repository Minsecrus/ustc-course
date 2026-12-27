---
pageClass: material-page
title: "调和分析第 5 讲　Littlewood–Paley 理论与几乎正交性"
---

# 调和分析第 5 讲　Littlewood–Paley 理论与几乎正交性

<div class="exam-links">

[全部资料](/materials/) · [调和分析](/math/harmonic-analysis/) · [下载 PDF（316 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/notes/pdf/ha-5.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/notes/ha-5.tex)

</div>

> **课程笔记**　频率分解、平方函数与几乎正交原理。 据 zhangjy9610.me 收录的 USTC 学习资料排印。

## Littlewood–Paley 理论与几乎正交性

### Mikhlin–Hörmander 乘子定理

<div class="exam-body" v-pre>
<p>在 §3 中，我们研究了卷积型奇异积分 <span class="tex-math">Tf = K * f</span> 的 <span class="tex-math">L^p</span> 有界性。而利用“Fourier 变换将卷积变成乘积”这个性质，我们又可以将 <span class="tex-math">Tf</span> 视作 <span class="tex-math">Tf = (m\hat{f})^\vee</span>，其中 <span class="tex-math">\check{m} = K</span>。从而我们研究的对象变成了 <span class="tex-math tex-display">T_m f(x) = \int_{\mathbb{R}^d} \mathrm{e}^{2\pi\mathrm{i}x\cdot\xi} m(\xi)\hat{f}(\xi)\,\mathrm{d}\xi</span> 这样的算子。</p>
<p>设 <span class="tex-math">m : \mathbb{R}^d \to \mathbb{C}</span> 有界，则由 Plancherel 知 <span class="tex-math">\|T_m\|_{2\to 2} \le \|m\|_\infty</span>。设 <span class="tex-math">K = \check{m} \in \mathcal{S}'</span>，则 <span class="tex-math">T_m : L^1</span> 有界 <span class="tex-math">\iff K \in L^1</span>，<span class="tex-math">\|T_m\|_{1\to 1} \le \|K\|_1</span>。当然，很多时候，积分核未必 <span class="tex-math">L^1</span>（例如 Hilbert 变换）；因此，我们需要给出对乘子 <span class="tex-math">m</span> 更弱的要求，使尽可能多的乘子 <span class="tex-math">m</span> 满足 <span class="tex-math">T_m</span> <span class="tex-math">L^p</span> 有界，<span class="tex-math">1 &lt; p &lt; \infty</span>。</p>
<p>在此之前，我们先要引入 Littlewood–Paley 分解，这是用于“频率局部化”。</p>
<p><strong>引理 5.1（Lem 5.1.1）</strong> <span class="tex-math">\exists\,\psi \in C_c^\infty(\mathbb{R}^d)</span>，s.t. <span class="tex-math tex-display">\begin{cases}
    \operatorname{Spt}(\psi) \subseteq \mathbb{R}^d \setminus \{0\}, \\[6pt]
    \displaystyle\sum_{j=-\infty}^{+\infty} \psi\!\left(\frac{x}{2^j}\right) = 1, \qquad \forall x \neq 0,
  \end{cases}</span> 且 <span class="tex-math">\forall x \neq 0</span>，至多只有 <span class="tex-math">2</span> 个 <span class="tex-math">j \in \mathbb{Z}</span> 使 <span class="tex-math">\psi\!\left(\frac{x}{2^j}\right) \neq 0</span>。进一步地，<span class="tex-math">\psi</span> 可以是径向、非负函数。</p>
<p><strong>证明：</strong> 令 <span class="tex-math">\chi \in C_c^\infty(\mathbb{R}^d)</span>， <span class="tex-math tex-display">\chi(x) =
  \begin{cases}
    1, &amp; \forall |x| \le 1, \\
    0, &amp; |x| \ge 2.
  \end{cases}</span> 令 <span class="tex-math">\psi(x) = \chi(x) - \chi(2x)</span>，则 <span class="tex-math">\forall N</span>， <span class="tex-math tex-display">\sum_{j=-N}^{N} \psi(2^{-j} x) = \chi(2^{-N} x) - \chi(2^{N+1} x).</span> 对 <span class="tex-math">x \neq 0</span>，取 <span class="tex-math">N</span> 充分大，使 <span class="tex-math">\chi(2^{-N} x) = 1</span>，<span class="tex-math">\chi(2^{N+1} x) = 0</span>。</p>
<p>我们可以画个图来了解：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/ha-5-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><span class="tex-math">\psi(2^{-j} x)</span> 相当于把 <span class="tex-math">x</span> 限制在 <span class="tex-math">2^j</span> 附近（支于 <span class="tex-math">2^{j-1} \le |x| \le 2^{j+1}</span>）。在实际应用中，<span class="tex-math">x</span> 往往取成频率变量 <span class="tex-math">\xi</span>， <span class="tex-math tex-display">P_j f := \left(\psi\!\left(\frac{\xi}{2^j}\right)\hat{f}(\xi)\right)^\vee</span> 即为对 <span class="tex-math">f</span> 的“频率局部化”。</p>
<p>下面我们将叙述并证明 Mikhlin 乘子定理。</p>
<p><strong>定理 5.2（Thm 5.1.1，Mikhlin）</strong> 设 <span class="tex-math">m : \mathbb{R}^d \setminus \{0\} \to \mathbb{C}</span> 满足：对任何长度 <span class="tex-math">\le d+2</span> 的多重指标 <span class="tex-math">\gamma</span>， <span class="tex-math tex-display">|\partial^\gamma m(\xi)| \le B |\xi|^{-|\gamma|}, \qquad \forall \xi \neq 0,</span> 则 <span class="tex-math">\forall\, 1 &lt; p &lt; \infty</span>，<span class="tex-math">\exists\, C = C(d,p) &gt; 0</span>，s.t. <span class="tex-math tex-display">\|(m\hat{f})^\vee\|_p \le C B \|f\|_p, \qquad \forall f \in \mathcal{S}.</span></p>
<p><strong>证明：</strong> 设 <span class="tex-math">\psi</span> 如引理 5.1（Lem 5.1.1）中所述。令 <span class="tex-math tex-display">m_j(\xi) := \psi\!\left(\frac{\xi}{2^j}\right) m(\xi), \qquad K_j(x) = \check{m}_j(x),</span> 再令 <span class="tex-math">K(x) = \sum_{j=-N}^{N} K_j(x)</span>。</p>
<p><strong>Claim：</strong> <span class="tex-math tex-display">|K(x)| \le \frac{CB}{|x|^d}, \qquad |\nabla K(x)| \le \frac{CB}{|x|^{d+1}}.</span> 若 Claim 成立，则 <span class="tex-math">K</span> 是 Calderón–Zygmund 核。由 <span class="tex-math">C, B</span> 与 <span class="tex-math">N</span> 无关，令 <span class="tex-math">N \to \infty</span>；又 <span class="tex-math">\|m\|_\infty \le B</span>，故 <span class="tex-math">\|(m\hat{f})^\vee\|_2 \le B \|f\|_2</span>，从而<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a> <span class="tex-math tex-display">\|(m\hat{f})^\vee\|_p \lesssim_{p,d} \|f\|_p, \qquad \forall f \in \mathcal{S},\ 1 &lt; p &lt; \infty.</span></p>
<p><strong>Claim 的证明：</strong>只证第一条。由于 <span class="tex-math">|\partial^\gamma m(\xi)| \le B |\xi|^{-|\gamma|}</span>，知 <span class="tex-math tex-display">\begin{align*}
  |\partial^\gamma m_j(\xi)| &amp;\le C B \cdot 2^{-j|\gamma|} \\
  \implies \|\partial^\gamma m_j\|_1 &amp;\lesssim C B \cdot 2^{-j|\gamma|} \cdot \underbrace{2^{jd}}_{\substack{\text{半径 } 2^j \text{ 的} \\ \text{annulus 的测度}}}, \qquad \forall |\gamma| \le d+2.
\end{align*}</span></p>
<p>所以，<span class="tex-math">\|x^\gamma \check{m}_j(x)\|_\infty \le C B \cdot 2^{j(d-|\gamma|)}</span>。而 <span class="tex-math">|x|^k \lesssim_{k,d} \sum_{|\gamma|=k} |x^\gamma|</span>，故 <span class="tex-math tex-display">|\check{m}_j(x)| \le C B \cdot 2^{j(d-k)} |x|^{-k}, \qquad \forall\, 0 \le k \le d+2,\ \forall j \in \mathbb{Z},\ \forall x \in \mathbb{R}^d \setminus \{0\}.</span> 从而 <span class="tex-math tex-display">\begin{align*}
  |K(x)| &amp;\le \sum_j |\check{m}_j(x)| \\
  &amp;= \sum_{2^j \le |x|^{-1}} |\check{m}_j(x)| + \sum_{2^j &gt; |x|^{-1}} |\check{m}_j(x)| \\
  &amp;\le \underbrace{C B \sum_{2^j \le |x|^{-1}} 2^{jd}}_{\text{取 } k=0} + \underbrace{C B \sum_{2^j &gt; |x|^{-1}} 2^{jd} (2^j |x|)^{-d-2}}_{\text{取 } k=d+2} \\
  &amp;\le C B |x|^{-d}.
\end{align*}</span></p>
<p><strong>注</strong> Mikhlin 乘子定理对 <span class="tex-math">m</span> 导数的要求可以减弱为： <span class="tex-math tex-display">\sup_{R &gt; 0} R^{2|\alpha|} \fint_{R &lt; |\xi| &lt; 2R} |\partial_\xi^\alpha m(\xi)|^2 \,\mathrm{d}\xi \le A^2 &lt; \infty, \qquad \forall |\alpha| \le k,</span> 其中 <span class="tex-math">k = \left\lceil \frac{d}{2} \right\rceil</span>，该条件称作 Hörmander 条件<a href="#fn2" class="footnote-ref" id="fnref2" role="doc-noteref"><sup>2</sup></a>。</p>
<p><strong>Recall（Riesz 变换）：</strong> <span class="tex-math tex-display">\widehat{\frac{\partial^2 u}{\partial x_i \partial x_j}}(\xi) = \frac{\xi_i \xi_j}{|\xi|^2}\widehat{\Delta u}(\xi).</span> 乘子 <span class="tex-math">\dfrac{\xi_i \xi_j}{|\xi|^2}</span> 满足定理 5.2（Thm 5.1.1）条件，从而 <span class="tex-math tex-display">\sup_{i,j} \|\partial_i \partial_j u\|_p \lesssim_{p,d} \|\Delta u\|_p</span> 可直接由 Mikhlin 乘子定理导出。同时，此例也说明：Mikhlin 乘子定理在 <span class="tex-math">p = 1</span> 和 <span class="tex-math">\infty</span> 都不对。</p>
<p><strong>注</strong> Mikhlin 乘子定理要求 <span class="tex-math">f \in \mathcal{S}(\mathbb{R}^d)</span>，此时必有 <span class="tex-math">m\hat{f} \in \mathcal{S}'</span>，从而 <span class="tex-math">(m\hat{f})^\vee \in \mathcal{S}'</span>。现在想问：<span class="tex-math">(m\hat{f})^\vee</span> 是否对 <span class="tex-math">f \in L^p(\mathbb{R}^d)</span> 有意义（至少是缓增分布）？</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">1 \le p \le 2</span>，则 <span class="tex-math">\hat{f} \in L^{p'}</span>（Hausdorff–Young）<span class="tex-math">\implies m\hat{f} \in \mathcal{S}' \implies (m\hat{f})^\vee \in \mathcal{S}'</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">p &gt; 2</span>，<span class="tex-math">(m\hat{f})^\vee</span> 一般不是缓增分布。</p>
</dd>
</dl>
</div>

### Littlewood–Paley 平方函数

<div class="exam-body" v-pre>
<p>本节来给出 Mikhlin 乘子定理的一个重要应用。设 <span class="tex-math">\psi</span> 如引理 5.1（Lem 5.1.1），令 <span class="tex-math tex-display">P_j f = (\psi_j \hat{f})^\vee, \qquad \psi_j(\xi) = \psi(2^{-j}\xi).</span> 则由 Plancherel 定理知： <span class="tex-math tex-display">c^{-1}\|f\|_2^2 \le \sum_{j \in \mathbb{Z}} \|P_j f\|_2^2 \le \|f\|_2^2, \qquad \forall f \in L^2(\mathbb{R}^d).</span> 令 <span class="tex-math">Sf = \left(\sum_j |P_j f|^2\right)^{1/2}</span> 为 <span class="tex-math">f</span> 的 Littlewood–Paley 平方函数。那么上式表明 <span class="tex-math">\|Sf\|_2 \approx \|f\|_2</span>。那么对一般的 <span class="tex-math">p</span>，是否也有 <span class="tex-math">\|Sf\|_p \approx_{p,d} \|f\|_p</span> 的结论呢？对 <span class="tex-math">1 &lt; p &lt; \infty</span>，<span class="tex-math">f \in \mathcal{S}</span>，答案是肯定的。</p>
<p><strong>定理 5.5（Thm 5.2.1，平方函数定理）</strong> 对 <span class="tex-math">1 &lt; p &lt; \infty</span>，有 <span class="tex-math tex-display">\|Sf\|_p \sim_{p,d} \|f\|_p, \qquad \forall f \in \mathcal{S}.</span></p>
<p>在证明之前，我们需要证明 Khinchine 不等式，并借此说明为什么能预测到平方函数定理的结论。</p>
<p><strong>引理 5.6（Lemma 5.2.1，Khinchine 不等式）</strong> 对 <span class="tex-math">1 \le p &lt; \infty</span>，<span class="tex-math">\exists\, C = C(p)</span>，s.t. <span class="tex-math tex-display">C^{-1}\left(\sum_{j=1}^N |a_j|^2\right)^{p/2} \le \mathbb{E}\left|\sum_{j=1}^N r_j a_j\right|^p \le C\left(\sum_{j=1}^N |a_j|^2\right)^{p/2}</span> 对 <span class="tex-math">\forall N</span>，<span class="tex-math">\{a_j\}_1^N \subseteq \mathbb{C}</span> 成立。其中 <span class="tex-math">\{r_j\}</span> 为 Rademacher 函数，<span class="tex-math">r_j(t) = \operatorname{sgn}(\sin(2\pi \cdot 2^j t))</span>，<span class="tex-math">0 &lt; t &lt; 1</span>。</p>
<p><strong>注</strong> 若令 <span class="tex-math">\Omega = [0,1]</span>，<span class="tex-math">\mathbb{P}</span> 为 <span class="tex-math">[0,1]</span> 上的 Lebesgue 测度，则 <span class="tex-math">(\Omega, \mathcal{B}_{[0,1]}, \mathbb{P})</span> 为概率空间，<span class="tex-math">\{r_j(t)\}</span> 是一列独立的随机变量，这是因为 <span class="tex-math tex-display">\mathbb{P}\{r_{j_1} = \varepsilon_1, \dots, r_{j_n} = \varepsilon_n\} = 2^{-n}, \qquad \varepsilon_i = \pm 1.</span> 直观上来看也是能理解的，我们只需注意到，在知道某一个（有限个）<span class="tex-math">r_j</span> 的取值的情况下，不能判断其它任何一个 <span class="tex-math">r_{j'}</span> 的取值。</p>
<p>Khinchine 不等式的证明，可参见……</p>
<p>下面来证明 Littlewood–Paley 平方函数定理：</p>
<p><strong>定理 5.5 的证明：</strong> 设 <span class="tex-math">\{r_j\}</span> 为 Rademacher 函数。令 <span class="tex-math">m(\xi) = \sum_{j=-N}^N r_j \cdot \psi_j(\xi)</span>，则 <span class="tex-math tex-display">\begin{align*}
  |\partial^\gamma m(\xi)| &amp;\le \sum_{j=-N}^N |\partial^\gamma \psi_j(\xi)| \\
  &amp;= \sum_{j=-N}^N 2^{-j|\gamma|} \left|(\partial^\gamma \psi)\!\left(\frac{\xi}{2^j}\right)\right| \\
  &amp;\sim \sum_{j=-N}^N |\xi|^{-|\gamma|} \underbrace{\left|(\partial^\gamma \psi)\!\left(\frac{\xi}{2^j}\right)\right|}_{\substack{\text{对每个 fix 的 } \xi\text{，} \\ \text{只有二项不是 } 0}} \\
  &amp;\lesssim |\xi|^{-|\gamma|}, \qquad \forall \xi \neq 0.
\end{align*}</span> 故 <span class="tex-math">m</span> 为 Mikhlin 乘子。从而 <span class="tex-math tex-display">\begin{align*}
  \int_{\mathbb{R}^d} |Sf(x)|^p \,\mathrm{d}x &amp;\lesssim \limsup_{N \to \infty} \mathbb{E} \int_{\mathbb{R}^d} \left|\sum_{j=-N}^N r_j (P_j f)(x)\right|^p \,\mathrm{d}x \\
  &amp;\mathrel{\underset{\mathclap{\text{Mikhlin}}}{\lesssim}} \|f\|_p^p.
\end{align*}</span></p>
<p>不等式另一边的证明较为简单：任取 bump 函数 <span class="tex-math">\tilde{\psi} \in C_c^\infty(\mathbb{R}^d)</span>，s.t. <span class="tex-math">\tilde{\psi} = 1</span> on <span class="tex-math">\operatorname{Spt}\psi</span>，<span class="tex-math">\operatorname{Spt}\tilde{\psi} \subseteq \mathbb{R}^d \setminus \{0\}</span>。设 <span class="tex-math">\tilde{P}_j</span> 为 <span class="tex-math">\tilde{\psi}</span> 对应的 Littlewood–Paley 投影，则 <span class="tex-math">\tilde{P}_j P_j = P_j</span>。</p>
<p>现在， <span class="tex-math tex-display">\|f\|_p = \sup_{\|g\|_{p'} \le 1} |\langle f, g \rangle|,</span> 而 <span class="tex-math">\forall f, g \in \mathcal{S}</span>，<span class="tex-math">1 &lt; p &lt; \infty</span>，有<a href="#fn3" class="footnote-ref" id="fnref3" role="doc-noteref"><sup>3</sup></a> <span class="tex-math tex-display">\begin{align*}
  |\langle f, g \rangle| &amp;= \left|\sum_j \langle P_j f, \tilde{P}_j g \rangle\right| \\
  &amp;\le \int_{\mathbb{R}^d} \|P_j f\|_{\ell^2} \cdot \|\tilde{P}_j g\|_{\ell^2} \,\mathrm{d}x \\
  &amp;\le \bigl\|\|P_j f\|_{\ell^2}\bigr\|_{L^p} \bigl\|\|\tilde{P}_j g\|_{\ell^2}\bigr\|_{L^{p'}} \\
  &amp;= \|Sf\|_p \|\tilde{S}g\|_{p'} \\[6pt]
  &amp;\mathrel{\overset{\mathclap{\text{用上一部分}}}{\lesssim}} \|Sf\|_p \|g\|_{p'}.
\end{align*}</span></p>
<p>那么显然我们想把定理的结论推广到一般的 <span class="tex-math">L^p</span> 函数上，结论如下：</p>
<p><strong>推论 5.8（Cor 5.2.1）</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">1 &lt; p &lt; \infty</span>，则 <span class="tex-math">\forall f \in L^p(\mathbb{R}^d)</span>，<span class="tex-math">Sf \in L^p</span>，且 <span class="tex-math">\|Sf\|_p \sim_{p,d} \|f\|_p</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">f \in \mathcal{S}'</span>，且 <span class="tex-math">Sf \in L^p(\mathbb{R}^d)</span> for some <span class="tex-math">1 &lt; p &lt; \infty</span>，则 <span class="tex-math">f = g + P</span>，其中 <span class="tex-math">g \in L^p(\mathbb{R}^d)</span>，<span class="tex-math">P</span> 为多项式。进一步：<span class="tex-math">Sf = Sg</span>， <span class="tex-math tex-display">\|Sf\|_p \sim_{p,d} \|g\|_p.</span></p>
</dd>
</dl>
<p><strong>证明：</strong> (1) 设 <span class="tex-math">f \in L^p(\mathbb{R}^d)</span>，则 <span class="tex-math">\exists\,\{f_n\} \subseteq \mathcal{S}(\mathbb{R}^d)</span>，<span class="tex-math">f_n \to f</span> in <span class="tex-math">L^p</span>。只用证：<span class="tex-math">Sf_k \to Sf</span> in <span class="tex-math">L^p</span>。若有此，则在 <span class="tex-math">\|Sf_k\|_p \sim \|f_k\|_p</span> 中令 <span class="tex-math">k \to \infty</span> 即可。事实上， <span class="tex-math tex-display">\begin{align*}
  |Sf_k(x) - Sf(x)| &amp;= \Bigl|\|P_j f_k\|_{\ell_j^2} - \|P_j f\|_{\ell_j^2}\Bigr| \\
  &amp;\le \|P_j(f_k - f)\|_{\ell_j^2} \\
  &amp;\le S(f_k - f)(x) \\
  &amp;\le \liminf_{m \to \infty} S(f_k - f_m)(x),
\end{align*}</span> 从而 <span class="tex-math tex-display">\begin{align*}
  \|Sf_k - Sf\|_p &amp;\le \liminf_{m \to \infty} \|S(f_k - f_m)\|_p \\
  &amp;\le C_{p,d} \liminf_{m \to \infty} \|f_k - f_m\|_p \longrightarrow 0 \quad \text{as } k \to \infty.
\end{align*}</span></p>
<p>(2) 只用证：<span class="tex-math">\forall h \in \mathcal{S}(\mathbb{R}^d)</span> with <span class="tex-math">\operatorname{Spt}(\hat{h}) \subseteq \mathbb{R}^d \setminus \{0\}</span>，<span class="tex-math">\langle f, h \rangle = \langle g, h \rangle</span> 即可（说明二者差一个支原点分布）。</p>
<p>设 <span class="tex-math">f \in \mathcal{S}'</span>，<span class="tex-math">h</span> 如上，则 <span class="tex-math tex-display">\begin{align*}
  |\langle f, h \rangle| &amp;\le C_p \|Sf\|_p \|\tilde{S}h\|_{p'} \\
  &amp;\le C_p \|Sf\|_p \|h\|_{p'}.
\end{align*}</span> 由 Hahn–Banach 定理，<span class="tex-math">\exists\, g \in L^p</span>：<span class="tex-math">\|g\|_p \lesssim_p \|Sf\|_p</span>，且 <span class="tex-math tex-display">\langle f, \bar{h} \rangle = \langle g, h \rangle, \qquad \forall h \text{ 如上。}</span> 从而 <span class="tex-math">f = g + P</span>，<span class="tex-math">Sf = Sg</span>（<span class="tex-math">S(P) = 0</span>，因 <span class="tex-math tex-display">\widehat{P_j(P)} = \psi_j(\xi)\underbrace{\sum c_\alpha \partial^\alpha \delta}_{\text{支原点}},</span> 与 <span class="tex-math">\psi_j</span> 支【原件此处模糊】<a href="#fn4" class="footnote-ref" id="fnref4" role="doc-noteref"><sup>4</sup></a>），进而 <span class="tex-math tex-display">\|Sf\|_p = \|Sg\|_p \sim \|g\|_p. </span></p>
<p><strong>注</strong>在概率论中，我们有如下结论：</p>
<p><strong>命题 5.2.1</strong>设 <span class="tex-math">\{X_j\}</span> 为可积 r.v. 且独立，<span class="tex-math">\mathbb{E} X_j = 0</span>，则对 <span class="tex-math">1 \le p &lt; \infty</span>， <span class="tex-math tex-display">\left\| \sum_{j=1}^n X_j \right\|_p \sim_p \left\| \left( \sum_{j=1}^n |X_j|^2 \right)^{1/2} \right\|_p.</span></p>
<p>在此，我们将 <span class="tex-math">X_j</span> 取作 <span class="tex-math">P_j f</span>，<span class="tex-math">n \to \infty</span>。那么 <span class="tex-math">|k - j| &gt; 10</span> 时，<span class="tex-math">P_k f</span>【原件此处模糊】<span class="tex-math">P_j f</span> 也可视作随机变量。从而，若我们站在命题 5.2.1 的高度来看，在证明中引入概率论是比较自然的。</p>
<p><strong>注</strong>平方函数定理对 <span class="tex-math">p = 1</span> 和 <span class="tex-math">\infty</span> 都不对，验证留作习题：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">p = 1</span> 时，不严格地看取 <span class="tex-math">f = \delta_0</span>，则 <span class="tex-math">Sf(x) \approx |x|^{-d} \notin L^1(\mathbb{R}^d)</span>。但实际操作时应取一族 <span class="tex-math">L^1</span>-normalised 的逼近恒等。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">p = \infty</span> 时，用 <span class="tex-math">p = 1</span> 的结果与对偶即可。 <span class="tex-math">\square</span></p>
</dd>
</dl>
<p><strong>注</strong>设 <span class="tex-math">1 \le q \le \infty</span>，<span class="tex-math">1 \le p \le \infty</span>。若我们有 <span class="tex-math">\forall\, f \in \mathcal{S}(\mathbb{R}^d)</span>，成立不等式： <span class="tex-math tex-display">\bigl\| \|P_j f\|_{\ell^q(\mathbb{Z})} \bigr\|_{L^p(\mathbb{R}^d)} \approx \|f\|_p,</span> 则 <span class="tex-math">q</span> 必为 <span class="tex-math">2</span>，这相当于是平方函数定理的逆。</p>
<p><strong>证明：</strong> 若 <span class="tex-math">q &lt; 2</span>，令 <span class="tex-math">f_j(x) = \mathrm{e}^{2\pi\mathrm{i}\cdot \frac{3}{2} \cdot 2^j x} \varphi(x)</span>，其中 <span class="tex-math">\varphi \in \mathcal{S}(\mathbb{R}^d)</span>，<span class="tex-math">\widehat{\varphi}</span> 支于 <span class="tex-math">\dfrac{11}{8} \le |\xi| \le \dfrac{13}{8}</span>。取 <span class="tex-math">f = \displaystyle\sum_{j=3}^N f_j</span>（<span class="tex-math">N \ge 3</span>），则 <span class="tex-math tex-display">\widehat{f}_j(\xi) = \widehat{\varphi}\!\left(\xi - \frac{12}{8} \cdot 2^j\right),
  \quad \text{支于 } \left[\frac{11}{8} + \frac{12}{8} \cdot 2^j,\; \frac{13}{8} + \frac{12}{8} \cdot 2^j\right]
  \subseteq \left[\frac{9}{8} \cdot 2^j,\; \frac{15}{8} \cdot 2^j\right],\quad \forall\, j \ge 3.</span> 故 <span class="tex-math">\widehat{\psi}\!\left(\dfrac{\xi}{2^j}\right)</span> 在 <span class="tex-math">\operatorname{spt} \widehat{f}_j</span> 上 <span class="tex-math">\equiv 1</span>（这里 <span class="tex-math">\psi \in C^\infty</span>，<span class="tex-math">\widehat{\psi}</span> 支于 <span class="tex-math">\left[\dfrac{7}{8},\, \dfrac{17}{8}\right]</span>）。从而 <span class="tex-math">P_j f_j = f_j</span>（<span class="tex-math">\forall\, j \ge 3</span>），于是 <span class="tex-math tex-display">\begin{align*}
  \left\| \sum_{j=3}^N f_j \right\|_p
  &amp;= \left\| \sum_{j=3}^N P_j f_j \right\|_p
  \lesssim_p \left\| \left( \sum_{j=3}^N |f_j|^2 \right)^{1/2} \right\|_p \\
  &amp;\lesssim_p \|\varphi\|_p \cdot (N - 2)^{1/2}.
\end{align*}</span></p>
<p>但左边同样可算得 <span class="tex-math">= \|\varphi\|_{L^p} (N - 2)^{1/q}</span>。<a href="#fn5" class="footnote-ref" id="fnref5" role="doc-noteref"><sup>5</sup></a>因 <span class="tex-math">q &lt; 2</span>，令 <span class="tex-math">N \to \infty</span> 会有矛盾！</p>
<p>若 <span class="tex-math">2 &lt; q &lt; \infty</span>，我们证明 <span class="tex-math">\|g\|_{L^p} \lesssim_{p,q} \bigl\| \|P_j g\|_{\ell^q} \bigr\|_{L^p}</span> 不成立。反证：若成立，则考虑对偶范数<a href="#fn6" class="footnote-ref" id="fnref6" role="doc-noteref"><sup>6</sup></a>： <span class="tex-math tex-display">\begin{align*}
  \bigl\| \|P_j g\|_{\ell^{q'}} \bigr\|_{L^{p'}}
  &amp;= \sup_{\|\|h_j\|_{\ell^q}\|_{L^p} \le 1} \left| \int_{\mathbb{R}^d} \sum_{j \in \mathbb{Z}} P_j g \, \overline{h_j} \,\mathrm{d}x \right| \\
  &amp;\le \|g\|_{L^{p'}} \sup_{\|\|h_j\|_{\ell^q}\|_{L^p} \le 1} \left\| \sum_{j \in \mathbb{Z}} \overline{P_j h_j} \right\|_{L^p} \\
  &amp;\lesssim_{p,q} \|g\|_{L^{p'}} \sup_{\|\|h_j\|_{\ell^q}\|_{L^p} \le 1} \left\| \left( \sum_{j \in \mathbb{Z}} \left| P_j \left( \sum_{k \in \mathbb{Z}} P_k h_k \right) \right|^q \right)^{1/q} \right\|_{L^p} \\
  &amp;\lesssim \|g\|_{L^{p'}} \sup_{\|\|h_j\|_{\ell^q}\|_{L^p} \le 1} \sum_{\ell = -1}^{1} \left\| \left( \sum_{j \in \mathbb{Z}} \bigl| P_j P_{j+\ell}(h_{j+\ell}) \bigr|^q \right)^{1/q} \right\|_p \\
  &amp;\lesssim \|g\|_{p'} \sup_{\|\|h_j\|_{\ell^q}\|_{L^p} \le 1} \left\| \left( \sum_{j \in \mathbb{Z}} |h_j|^q \right)^{1/q} \right\|_p \\
  &amp;\lesssim \|g\|_{p'}.
\end{align*}</span> 但 <span class="tex-math">q' &lt; 2</span>，矛盾！<a href="#fn7" class="footnote-ref" id="fnref7" role="doc-noteref"><sup>7</sup></a></p>
<p><strong>注回顾（Recall）：</strong>熟知结论，若 <span class="tex-math">\{f_j\}</span> 是一列 Fourier 支集不交的函数，则 <span class="tex-math tex-display">\left\| \sum_j f_j \right\|_2^2 = \sum_j \|f_j\|_2^2,</span> 但 <span class="tex-math">p \neq 2</span> 时，<span class="tex-math">\left\| \sum_j f_j \right\|_p \sim \sum_j \|f_j\|_p</span> 未必成立，这便说明 <span class="tex-math">L^p</span> 空间缺乏正交性，而平方函数作出了弥补。</p>
<p><strong>习题</strong><span class="tex-math">\left\| \sum_j f_j \right\|_p^p \sim_p \sum_j \|f_j\|_p^p</span> 不成立。</p>
<p><strong>参考（Ref）：</strong>Grafakos。 <span class="tex-math">\square</span></p>
</div>

### §5.3　函数空间的 Littlewood–Paley 刻画

<div class="exam-body" v-pre>
<h4 class="unnumbered" id="hölder-空间">1.Hölder 空间</h4>
<p>在 §3 中，我们曾经证明过强 Calderón–Zygmund 奇异积分的 <span class="tex-math">C^\alpha</span> 有界性，现在，我们可以借用 <span class="tex-math">C^\alpha</span> 的 Littlewood–Paley 刻画来去掉 <span class="tex-math">|\nabla K(x)| \lesssim |x|^{-d-1}</span> 这样的条件。</p>
<p><strong>引理 5.3.1</strong>设 <span class="tex-math">|f| \le 1</span>，<span class="tex-math">0 &lt; \alpha &lt; 1</span>，则 <span class="tex-math tex-display">f \in C^\alpha(\mathbb{R}^d) \iff \sup_{j \in \mathbb{Z}} 2^{j\alpha} \|P_j f\|_{L^\infty} \le A,</span> 并且，使上式成立的最小的 <span class="tex-math">A \sim [f]_{C^\alpha}</span>。</p>
<p><strong>证明：</strong> 令 <span class="tex-math">\varphi_j(x) = \check{\psi}_j(x) = 2^{jd} \check{\psi}(2^j x)</span>，则 <span class="tex-math">\|\varphi_j\|_1 = \|\check{\psi}\|_1</span>（<span class="tex-math">\forall\, j</span>）。又因 <span class="tex-math">\psi</span> 是径向、偶函数，故 <span class="tex-math">\forall</span> 多重指标 <span class="tex-math">\gamma</span>，<span class="tex-math">\displaystyle\int_{\mathbb{R}^d} \varphi_j(x) x^\gamma \,\mathrm{d}x = 0</span>。</p>
<p>(<span class="tex-math">\Rightarrow</span>) 若 <span class="tex-math">f \in C^\alpha(\mathbb{R}^d)</span>，则 <span class="tex-math tex-display">\begin{align*}
  |P_j f(x)|
  &amp;\le \int_{\mathbb{R}^d} |f(x - y) - f(x)| \, |\varphi_j(y)| \,\mathrm{d}y \\
  &amp;\le \int_{\mathbb{R}^d} [f]_{C^\alpha} \cdot |y|^\alpha \cdot |\varphi_j(y)| \,\mathrm{d}y \\
  &amp;= \int_{\mathbb{R}^d} [f]_{C^\alpha} |y|^\alpha \cdot 2^{jd} |\check{\psi}(2^j y)| \,\mathrm{d}y \\
  &amp;\overset{\eta = 2^j y}{=} [f]_{C^\alpha} \cdot \int_{\mathbb{R}^d} 2^{-j\alpha} |\eta|^\alpha |\check{\psi}(\eta)| \,\mathrm{d}\eta.
\end{align*}</span> 从而<a href="#fn8" class="footnote-ref" id="fnref8" role="doc-noteref"><sup>8</sup></a> <span class="tex-math tex-display">2^{j\alpha} |P_j f(x)|
  \lesssim [f]_{C^\alpha} \cdot \int_{\mathbb{R}^d} |\eta|^\alpha |\check{\psi}(\eta)| \,\mathrm{d}\eta
  \lesssim [f]_{C^\alpha}.</span></p>
<p>(<span class="tex-math">\Leftarrow</span>) 反之，令 <span class="tex-math">g_\ell(x) = \displaystyle\sum_{-\ell \le j \le \ell} (P_j f)(x)</span>，<span class="tex-math">\forall\, \ell \ge 0</span>。</p>
<p><strong>Claim：</strong><span class="tex-math">\displaystyle\sup_\ell |g_\ell(x - y) - g_\ell(x)| \lesssim_\alpha A |y|^\alpha</span>。</p>
<p>若 Claim 成立，则 <span class="tex-math">\{g_\ell(x) - g_\ell(0)\}</span> 在任意 <span class="tex-math">C^\alpha(K)</span> 中是一致有界集，其中 <span class="tex-math">K \subset\subset \mathbb{R}^d</span>。又由 Claim 可知其等度连续。由 Ascoli–Arzelà 引理知：存在子列使得 <span class="tex-math">g_\ell - g_\ell(0) \rightrightarrows g</span> 在任何紧集上成立，for some <span class="tex-math">g \in C^\alpha</span> with <span class="tex-math">[g]_{C^\alpha} \le C A</span>。</p>
<p>现在还要证 <span class="tex-math">f</span> 有同样的性质。由于 <span class="tex-math">g_\ell - g_\ell(0) \to g</span> in <span class="tex-math">\mathcal{S}'</span>，作 Fourier 变换： <span class="tex-math tex-display">\widehat{g}_\ell - \delta_0 g_\ell(0) \to \widehat{g} \quad \text{in } \mathcal{S}' \qquad (\text{因}\ \widehat{1} = \delta),</span> <span class="tex-math tex-display">\implies \sum_{-\ell \le j \le \ell} \psi(2^{-j}\xi) \widehat{f}(\xi) - \delta_0 g_\ell(0) \to \widehat{g} \quad \text{in } \mathcal{S}'.</span> 所以，若 <span class="tex-math">h \in \mathcal{S}</span>，<span class="tex-math">\operatorname{spt} h \subseteq \mathbb{R}^d \setminus \{0\}</span>，则 <span class="tex-math">\langle \widehat{f} - \widehat{g},\, h \rangle = 0</span>。从而 <span class="tex-math tex-display">\begin{align*}
  \widehat{f} &amp;= \widehat{g} + \sum_{|\alpha| \le M} a_\alpha \partial^\alpha \delta_0, \\
  f &amp;= g + \sum_{|\alpha| \le M} \widetilde{a}_\alpha x^\alpha.
\end{align*}</span> 由于 <span class="tex-math">g(0) = 0</span>， <span class="tex-math tex-display">|(f - g)(x)| \le \|f\|_\infty + |g(x) - g(0)| \le 1 + C A |x|^\alpha.</span> 因为 <span class="tex-math">\alpha &lt; 1</span>，故 <span class="tex-math">f - g</span> 只能为 <span class="tex-math">\mathrm{const}</span>。</p>
<p>此时，我们还剩下 Claim 没证<a href="#fn9" class="footnote-ref" id="fnref9" role="doc-noteref"><sup>9</sup></a>：固定 <span class="tex-math">y \neq 0</span>， <span class="tex-math tex-display">\begin{align*}
  |g_\ell(x - y) - g_\ell(x)|
  &amp;\le \sum_{2^{-\ell} \le 2^j \le |y|^{-1}} |P_j f(x - y) - P_j f(x)|
     + \sum_{|y|^{-1} &lt; 2^j \le 2^\ell} 2 \|P_j f\|_{L^\infty} \\
  &amp;\le \sum_{2^{-\ell} \le 2^j \le |y|^{-1}} \underbrace{\|\nabla P_j f\|_{L^\infty}}_{\lesssim 2^j \|P_j f\|_{L^\infty}} |y|
     + \sum_{|y|^{-1} &lt; 2^j} 2 \cdot A \cdot 2^{-j\alpha} \\
  &amp;\lesssim \sum_{2^j \le |y|^{-1}} \|P_j f\|_{L^\infty} 2^j \cdot |y|
     + \sum_{|y|^{-1} &lt; 2^j} 2 A \cdot 2^{-j\alpha} \\
  &amp;\lesssim C A |y|^\alpha \qquad (\text{uniformly in } \ell \ge 1).
\end{align*}</span></p>
<p>接下来我们介绍关键性的引理：</p>
<p><strong>引理 5.3.2</strong>设 <span class="tex-math">K</span> 为 C–Z kernel，<span class="tex-math">\forall\, \eta \in \mathcal{S}(\mathbb{R}^d)</span> 且 <span class="tex-math">\displaystyle\int \eta(x) \,\mathrm{d}x = 0</span>，必有 <span class="tex-math">\|T\eta\|_1 \le C B</span>，<span class="tex-math">C</span> 依赖于 <span class="tex-math">\eta</span>。</p>
<p>先承认上述引理，此时我们可以证明 C–Z 在 <span class="tex-math">C^\alpha</span> 中的有界性。</p>
<p><strong>定理 5.3.1</strong>设 <span class="tex-math">K</span> 是 Calderón–Zygmund 核，<span class="tex-math">0 &lt; \alpha &lt; 1</span>。则 <span class="tex-math">\forall\, f \in L^2 \cap C^\alpha(\mathbb{R}^d)</span>，<span class="tex-math">Tf \in C^\alpha(\mathbb{R}^d)</span>，且 <span class="tex-math tex-display">[Tf]_{C^\alpha} \le C_\alpha B [f]_\alpha, \qquad \text{with } C_\alpha = C(\alpha, d).</span></p>
<p><strong>证明：</strong> <strong>Claim：</strong><span class="tex-math">\|Tf\|_{L^\infty} \le C B \bigl([f]_{C^\alpha} + \|f\|_{L^2}\bigr)</span>。</p>
<p>承认 Claim 成立，那么我们只用证： <span class="tex-math tex-display">\sup_j 2^{j\alpha} \|P_j Tf\|_{L^\infty} \le C B [f]_{C^\alpha},</span> 因为这给出的是 <span class="tex-math">[Tf]_{C^\alpha}</span> 的估计。</p>
<p>设 <span class="tex-math">\widetilde{\psi} \in C_c^\infty(\mathbb{R}^d \setminus \{0\})</span>，<span class="tex-math">\widetilde{\psi} = 1</span> on <span class="tex-math">\operatorname{spt} \psi</span>。设 <span class="tex-math">\widetilde{P}_j</span> 为 <span class="tex-math">\widetilde{\psi}</span> 对应的第 <span class="tex-math">j</span> 个 Littlewood–Paley 投影，则 <span class="tex-math">\widetilde{\psi}_j \psi_j = \psi_j</span>，<span class="tex-math">\widetilde{P}_j P_j = P_j</span>。</p>
<p>因此： <span class="tex-math tex-display">\begin{align*}
  \|P_j Tf\|_{L^\infty}
  &amp;= \|\widetilde{P}_j P_j Tf\|_{L^\infty}
   = \|\widetilde{P}_j T(P_j f)\|_{L^\infty} \\
  &amp;\le \|\widetilde{P}_j T\|_{L^\infty \to L^\infty} \|P_j f\|_{L^\infty} \\
  &amp;\le \|\widetilde{P}_j T\|_{L^\infty \to L^\infty} \cdot 2^{-j\alpha} C [f]_\alpha.
\end{align*}</span> 下证：<span class="tex-math">\displaystyle\sup_j \|\widetilde{P}_j T\|_{L^\infty \to L^\infty} \le C B</span>。</p>
<p><span class="tex-math">\widetilde{P}_j T</span> 对应的积分核应为 <span class="tex-math tex-display">\left( \widetilde{\psi}\!\left(\frac{\xi}{2^j}\right) \widehat{K}(\xi) \right)^{\!\vee}
  = 2^{jd} \check{\widetilde{\psi}}(2^j \cdot) * K.</span> 故由 Young 不等式知， <span class="tex-math tex-display">\begin{align*}
  \|\widetilde{P}_j T\|_{L^\infty \to L^\infty}
  &amp;\le \bigl\| 2^{jd} \check{\widetilde{\psi}}(2^j \cdot) * K \bigr\|_{L^1} \\
  &amp;= \bigl\| \check{\widetilde{\psi}} * 2^{-jd} K(2^{-j} \cdot) \bigr\|_{L^1}.
\end{align*}</span> 令 <span class="tex-math">\eta = \check{\widetilde{\psi}}</span>，则 <span class="tex-math">\eta \in \mathcal{S}(\mathbb{R}^d)</span>，且 <span class="tex-math tex-display">\int \eta(x) \,\mathrm{d}x
  = \langle 1,\, \check{\widetilde{\psi}} \rangle
  = \langle \check{1},\, \widetilde{\psi} \rangle
  = \langle \delta,\, \widetilde{\psi} \rangle
  = \widetilde{\psi}(0) = 0.</span> 故由引理 5.3.2 知，上式 <span class="tex-math">= \|T\eta\|_{L^1} \le C B</span>。而且，该上界对 <span class="tex-math">j</span> 一致成立。从而 <span class="tex-math tex-display">\sup_j 2^{j\alpha} \|P_j Tf\|_{L^\infty} \le C B [f]_{C^\alpha}
  \implies [Tf]_{C^\alpha} \le C B [f]_{C^\alpha}.</span></p>
<p>于是现在只欠证明 Claim<a href="#fn10" class="footnote-ref" id="fnref10" role="doc-noteref"><sup>10</sup></a>：设 <span class="tex-math">0 &lt; \varepsilon\ll 1</span>， <span class="tex-math tex-display">\begin{align*}
  \left| \int_{\varepsilon&lt; |x - y| &lt; 1} K(x - y) f(y) \,\mathrm{d}y \right|
  &amp;\xlongequal{\text{利用 cancellation}} \left| \int_{\varepsilon&lt; |x - y| &lt; 1} K(x - y) \bigl(f(y) - f(x)\bigr) \,\mathrm{d}y \right| \\
  &amp;\le \int_{\varepsilon&lt; |x - y| &lt; 1} \frac{B}{|x - y|^{d - \alpha}} \cdot \frac{|f(y) - f(x)|}{|x - y|^\alpha} \,\mathrm{d}y \\
  &amp;\lesssim_{d, \alpha} B [f]_{C^\alpha}.
\end{align*}</span> 注意：这对 <span class="tex-math">\varepsilon</span> 一致成立。取 <span class="tex-math">\varepsilon\to 0</span> 即有 <span class="tex-math">\displaystyle\int_{|x - y| &lt; 1}</span> 的估计。另一方面， <span class="tex-math tex-display">\begin{align*}
  \left| \int_{|x - y| &gt; 1} K(x - y) f(y) \,\mathrm{d}y \right|
  &amp;\lesssim B \int_{|x - y| &gt; 1} \frac{|f(y)|}{|x - y|^d} \,\mathrm{d}y \\
  &amp;\le B \left( \int_{|x - y| &gt; 1} \frac{1}{|x - y|^{2d}} \,\mathrm{d}y \right)^{1/2} \|f\|_2
   \lesssim_d B \|f\|_2.
\end{align*}</span></p>
<p>现在我们来证明引理 5.3.2，其方法是对函数进行“原子分解”，将一个函数拆成可列个紧支的原子之和，再分别对每个的作估计。</p>
<p><strong>引理 5.3.3</strong>设 <span class="tex-math">f \in L^\infty(\mathbb{R}^d)</span>，<span class="tex-math">\displaystyle\int f(x) \,\mathrm{d}x = 0</span>，<span class="tex-math">\operatorname{spt}(f) \subseteq B(0, R)</span>，且 <span class="tex-math">\|f\|_{L^\infty} \lesssim R^{-d}</span>，则 <span class="tex-math">\|Tf\|_{L^1} \le C B</span>。</p>
<p><strong>证明：</strong> <span class="tex-math tex-display">\begin{align*}
  \int_{\mathbb{R}^d} |Tf(x)| \,\mathrm{d}x
  &amp;= \int_{|x| \le 2R} |Tf(x)| \,\mathrm{d}x + \int_{|x| &gt; 2R} |Tf(x)| \,\mathrm{d}x \\
  &amp;\overset{\text{H\"older}}{\lesssim} \|Tf\|_2 \, R^{d/2} + \int_{\mathbb{R}^d} \int_{|x| &gt; 2|y|} |K(x - y) - K(x)| \,\mathrm{d}x \, |f(y)| \,\mathrm{d}y \\
  &amp;\lesssim C B \|f\|_2 R^{d/2} + B \|f\|_1 \\
  &amp;\overset{f\text{ 紧支}}{\lesssim} C B \, R^{-d} R^{d/2} R^{d/2} + C B \\
  &amp;\lesssim C B.
\end{align*}</span></p>
<p>于是，单个“原子”的情况已得到证明。下面再对 <span class="tex-math">\eta</span> 进行原子分解。</p>
<p><strong>引理 5.3.4</strong>设 <span class="tex-math">\eta \in \mathcal{S}(\mathbb{R}^d)</span>，<span class="tex-math">\displaystyle\int_{\mathbb{R}^d} \eta(x) \,\mathrm{d}x = 0</span>，则有分解 <span class="tex-math">\eta = \displaystyle\sum_{\ell = 1}^\infty c_\ell a_\ell</span>，其中 <span class="tex-math">\displaystyle\int a_\ell = 0</span>，<span class="tex-math">\|a_\ell\|_{L^\infty} \le \ell^{-d}</span>，<span class="tex-math">\operatorname{spt} a_\ell \subseteq B(0, \ell)</span>（<span class="tex-math">\forall\, \ell \ge 1</span>），且 <span class="tex-math">\displaystyle\sum_{\ell = 1}^\infty |c_\ell| \le C</span>，<span class="tex-math">C</span> 依赖于 <span class="tex-math">\eta</span>。</p>
<p><strong>证明：</strong>记号：设 <span class="tex-math">S \subseteq \mathbb{R}^d</span>，<span class="tex-math">\mathcal{L}^d(S) &lt; \infty</span>，<span class="tex-math">g \in L^1</span>。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>令 <span class="tex-math">\langle g \rangle_S := \dfrac{1}{|S|} \displaystyle\int_S g(x) \,\mathrm{d}x</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">B_\ell = B(0, \ell)</span>，<span class="tex-math">\chi_\ell = \chi_{B_\ell}</span>。</p>
</dd>
</dl>
<p>先在 <span class="tex-math">B_1</span> 上构造： <span class="tex-math tex-display">\begin{align*}
  f_1 &amp;= (\eta - \langle \eta \rangle_{B_1}) \chi_1, \\
  \eta_1 &amp;= \eta - f_1.
\end{align*}</span> 之后，设 <span class="tex-math">f_\ell, \eta_\ell</span> 已经构造好了，归纳地构造 <span class="tex-math tex-display">\begin{cases}
    f_{\ell+1} = (\eta_\ell - \langle \eta_\ell \rangle_{B_{\ell+1}}) \chi_{\ell+1}, \\
    \eta_{\ell+1} = \eta_\ell - f_{\ell+1},
  \end{cases}
  \qquad \ell \ge 1.</span> <span class="tex-math tex-display">\begin{align*}
  \implies \eta
  &amp;= \eta_1 + f_1 \\
  &amp;= \eta_2 + f_2 + f_1 \\
  &amp;= \cdots = \sum_{\ell=1}^M f_\ell + \eta_M.
\end{align*}</span> 现在要验证的有：<a href="#fn11" class="footnote-ref" id="fnref11" role="doc-noteref"><sup>11</sup></a></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">M \to \infty</span> 时，<span class="tex-math">\eta</span> 定义合理；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">a_\ell := f_\ell \dfrac{\ell^{-d}}{\|f_\ell\|_{L^\infty}}</span> 满足条件。</p>
</dd>
</dl>
<p><span class="tex-math tex-display">\begin{aligned}
    &amp;\int a_\ell = 0, \\
    &amp;\operatorname{spt} a_\ell \subseteq B_\ell, \\
    &amp;\|a_\ell\|_{L^\infty} \le \ell^{-d}
  \end{aligned}
  \qquad \text{是显然的。}</span> 现在，令 <span class="tex-math">c_\ell = \ell^d \|f_\ell\|_{L^\infty}</span>，还要 check <span class="tex-math tex-display">\begin{cases}
    \displaystyle\sum c_\ell &lt; \infty, \\
    \|\eta_M\|_\infty \to 0.
  \end{cases}</span> <span class="tex-math tex-display">\eta_1 =
  \begin{cases}
    \langle \eta \rangle_{B_1}, &amp; \text{on } B_1, \\
    \eta, &amp; \text{on } \mathbb{R}^d \setminus B_1
  \end{cases}
  \implies
  \eta_2 =
  \begin{cases}
    \langle \eta_1 \rangle_{B_2}, &amp; \text{in } B_2, \\
    \eta, &amp; \text{in } \mathbb{R}^d \setminus B_2.
  \end{cases}</span> 归纳地有： <span class="tex-math tex-display">\eta_{\ell+1} =
  \begin{cases}
    \langle \eta_\ell \rangle_{B_{\ell+1}}, &amp; \text{on } B_{\ell+1}, \\
    \eta, &amp; \text{on } B_{\ell+1}^c
  \end{cases}
  \implies \int_{\mathbb{R}^d} \eta_\ell = 0.</span></p>
<p>又： <span class="tex-math tex-display">\begin{align*}
  \bigl|\langle \eta_\ell \rangle_{B_{\ell+1}}\bigr|
  &amp;\le \frac{1}{|B_{\ell+1}|} \int_{\mathbb{R}^d \setminus B_{\ell+1}} |\eta_\ell(x)| \,\mathrm{d}x \\
  &amp;= \frac{1}{|B_{\ell+1}|} \int_{\mathbb{R}^d \setminus B_{\ell+1}} |\eta(x)| \,\mathrm{d}x \\
  &amp;\lesssim \ell^{-20d}.
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
  \implies \|\eta_{\ell+1}\|_\infty &amp;\lesssim \ell^{-20d}, \\
  \|f_{\ell+1}\|_\infty &amp;\lesssim \ell^{-20d}.
\end{align*}</span> 而 <span class="tex-math">\eta = \sum f_\ell = \sum c_\ell a_\ell</span>， <span class="tex-math tex-display">\therefore \sum |c_\ell| = \sum \ell^d \|f_\ell\|_\infty \lesssim \sum \ell^{-19d} &lt; \infty.
  \tag*{$\square$}</span></p>
<p>至此，我们完成了 Calderón–Zygmund 奇异积分算子的 <span class="tex-math">C^\alpha</span> 有界性证明，顺带给出了 <span class="tex-math">C^\alpha</span> 的 Littlewood–Paley 刻画。</p>
<p>作为推论，我们可以得到一个简单的 Schauder 估计。</p>
<p><strong>推论 5.3.1</strong><span class="tex-math">f \in C_0^{2,\alpha}(\mathbb{R}^d)</span>，则 <span class="tex-math tex-display">\sup_{i,j} [\partial_i \partial_j f]_\alpha \lesssim_{\alpha,d} [\Delta f]_\alpha, \qquad \forall\, 0 &lt; \alpha &lt; 1.</span></p>
<p><strong>证明：</strong> 注意：<span class="tex-math">\partial_i \partial_j f = R_{ij}(\Delta f)</span>，因为<a href="#fn12" class="footnote-ref" id="fnref12" role="doc-noteref"><sup>12</sup></a> <span class="tex-math tex-display">\widehat{\partial_i \partial_j f}
  = -\xi_i \xi_j \widehat{f}
  = \frac{\xi_i \xi_j}{|\xi|^2} \bigl(-|\xi|^2 \widehat{f}\bigr)
  = \widehat{R_{ij}(\Delta f)}.</span> 再由 <span class="tex-math">R_{ij}</span> 的 <span class="tex-math">C^\alpha</span> 有界性即得。</p>
<h4 class="unnumbered" id="sobolev-空间-hsmathbbrd">2.Sobolev 空间 <span class="tex-math">H^s(\mathbb{R}^d)</span></h4>
<p>Sobolev 空间是 PDE 研究中最为常见的空间之一。在 §2 中我们给出了其 Fourier 刻画。但 Fourier 刻画的缺点是：无法对频率变量作局部化。因此，我们需考虑 Littlewood–Paley 刻画。</p>
<p><strong>记号：</strong>设 <span class="tex-math">\varphi_0 \in C_c^\infty(B(0, 2))</span>，<span class="tex-math">\varphi_0|_{B(0, 1)} = 1</span>，<span class="tex-math">\psi(x) = \varphi_0(x) - \varphi_0(2x)</span>。<a href="#fn13" class="footnote-ref" id="fnref13" role="doc-noteref"><sup>13</sup></a>令 <span class="tex-math">\psi_k(x) = \psi\!\left(\dfrac{x}{2^k}\right)</span>，<span class="tex-math">\varphi_k(x) = \varphi_0\!\left(\dfrac{x}{2^k}\right)</span>，则</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\operatorname{spt} \psi_k \subseteq \{2^{k-1} \le |\xi| \le 2^{k+1}\}</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\operatorname{spt} \varphi_k \subseteq \{|\xi| \le 2^{k+1}\}</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{k \in \mathbb{Z}} \psi_k = 1</span>（<span class="tex-math">\forall\, x \neq 0</span>），<span class="tex-math">\displaystyle\sum_{k &gt; 0} \psi_k + \varphi_0 = 1</span>（<span class="tex-math">\forall\, x \in \mathbb{R}^d</span>）。</p>
</dd>
</dl>
<p>由于 <span class="tex-math">\psi_i \psi_j = 0</span> if <span class="tex-math">|i - j| \ge 2</span>，<a href="#fn14" class="footnote-ref" id="fnref14" role="doc-noteref"><sup>14</sup></a>所以 <span class="tex-math tex-display">\begin{align*}
  \frac{1}{3} &amp;\le \sum_k \psi_k^2(x) \le 1, \\
  \frac{1}{3} &amp;\le \varphi_0^2 + \sum_{k &gt; 0} \psi_k^2 \le 1.
\end{align*}</span></p>
<p><strong>定理 5.3.2</strong> <span class="tex-math tex-display">\begin{align*}
  \|f\|_{\dot{H}^s} &amp;\sim \bigl\| 2^{ks} \|P_k f\|_{L^2} \bigr\|_{\ell^2}, \\
  \|f\|_{H^s} &amp;\sim \left( \|P_{\le 0} f\|_{L^2}^2 + \sum_{k &gt; 0} 2^{2ks} \|P_k f\|_{L^2}^2 \right)^{1/2}.
\end{align*}</span></p>
<p><strong>证明：</strong> 只证第一条<a href="#fn15" class="footnote-ref" id="fnref15" role="doc-noteref"><sup>15</sup></a>： <span class="tex-math tex-display">\begin{align*}
  \|f\|_{\dot{H}^s}^2
  &amp;= \bigl\| |\xi|^s \widehat{f}(\xi) \bigr\|_{L^2}^2
   \sim \sum_{k \in \mathbb{Z}} \bigl\| |\xi|^s \widehat{f}(\xi) \psi_k(\xi) \bigr\|_2^2 \\
  &amp;\overset{|\xi| \le 2^{k+1}}{\lesssim} \sum_k 2^{2ks} \|\psi_k \widehat{f}\|_2^2
   \overset{\text{Plancherel}}{=} \sum_k 2^{2ks} \|P_k f\|_2^2,
\end{align*}</span> 且反向同样有 <span class="tex-math tex-display">\sum_{k \in \mathbb{Z}} \bigl\| |\xi|^s \widehat{f}(\xi) \psi_k(\xi) \bigr\|_2^2
  \overset{|\xi| \ge 2^{k-1}}{\gtrsim} \sum_k 2^{2ks} \|\psi_k \widehat{f}\|_2^2
  = \sum_k 2^{2ks} \|P_k f\|_2^2. </span></p>
<p>类似地，<span class="tex-math">\|f\|_{\dot{W}^{s,p}} \approx \bigl\| 2^{js} \|P_j f\|_{L^p} \bigr\|_{\ell^2}</span>。<a href="#fn16" class="footnote-ref" id="fnref16" role="doc-noteref"><sup>16</sup></a></p>
<p>在使用 Sobolev 空间的 Littlewood–Paley 刻画时，我们经常会用到如下 Bernstein 不等式：</p>
<p><strong>定理 5.3.3（Bernstein 不等式）</strong>设 <span class="tex-math">\mathcal{C} \subseteq \mathbb{R}^d</span> 是圆环状区域，<span class="tex-math">B \subseteq \mathbb{R}^d</span> 为球（中心均为原点）。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\forall</span> 非负整数 <span class="tex-math">k</span>，<span class="tex-math">\forall\, 1 \le p \le q \le \infty</span>，<span class="tex-math">\forall\, u \in L^p</span>，有 <span class="tex-math tex-display">\begin{align*}
    \operatorname{spt} \widehat{u} \subseteq \lambda B &amp;\implies \|\partial^k u\|_{L^q} \lesssim \lambda^{k + d\left(\frac{1}{p} - \frac{1}{q}\right)} \|u\|_{L^p}, \\
    \operatorname{spt} \widehat{u} \subseteq \lambda \mathcal{C} &amp;\implies \|\partial^k u\|_{L^p} \sim \lambda^k \|u\|_{L^p}.
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">m \in \mathbb{R}</span>，<span class="tex-math">k = 2\bigl[1 + \frac{d}{2}\bigr]</span>，<span class="tex-math">\sigma \in C^k(\mathbb{R}^d \setminus \{0\})</span> 满足：<span class="tex-math">\forall</span> 多重指标 <span class="tex-math">|\alpha| \le k</span>，<span class="tex-math">\forall\, \xi \in \mathbb{R}^d</span>，<span class="tex-math">|\partial^\alpha \sigma(\xi)| \lesssim_\alpha |\xi|^{m - |\alpha|}</span>。则 <span class="tex-math">\forall\, 1 \le p \le \infty</span>，<span class="tex-math">\forall\, \lambda &gt; 0</span>，<span class="tex-math">\forall</span> Fourier 变换支于 <span class="tex-math">\lambda \mathcal{C}</span> 中的 <span class="tex-math">L^p</span> 函数 <span class="tex-math">u</span>，均有 <span class="tex-math tex-display">\|\sigma(D) u\|_{L^p} \lesssim \lambda^m \|u\|_{L^p}, \qquad \text{其中 } \sigma(D)u := (\sigma \widehat{u})^\vee.</span></p>
</dd>
</dl>
<p><strong>推论 5.3.2（实用的 Bernstein 不等式）</strong><a href="#fn17" class="footnote-ref" id="fnref17" role="doc-noteref"><sup>17</sup></a></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\|P_{\ge N} f\|_{L^p(\mathbb{R}^d)} \lesssim_{p,s,d} 2^{-Ns} \bigl\| |\nabla|^s P_{\ge N} f \bigr\|_{L^p(\mathbb{R}^d)}</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\bigl\| P_{\le N} |\nabla|^s f \bigr\|_{L^p(\mathbb{R}^d)} \lesssim_{p,s,d} 2^{Ns} \|P_{\le N} f\|_{L^p(\mathbb{R}^d)}</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\bigl\| P_N |\nabla|^{\pm s} f \bigr\|_{L^p(\mathbb{R}^d)} \lesssim_{p,s,d} 2^{\pm Ns} \|P_N f\|_{L^p(\mathbb{R}^d)}</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\|P_{\le N} f\|_{L^q(\mathbb{R}^d)} \lesssim_{p,q,d} 2^{Nd\left(\frac{1}{p} - \frac{1}{q}\right)} \|P_{\le N} f\|_{L^p(\mathbb{R}^d)}</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\|P_N f\|_{L^q(\mathbb{R}^d)} \lesssim_{p,q,d} 2^{Nd\left(\frac{1}{p} - \frac{1}{q}\right)} \|P_N f\|_{L^p(\mathbb{R}^d)}</span>。 <span class="tex-math">\square</span></p>
</dd>
</dl>
<p><strong>定理 5.3.3 的证明：</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>不妨 <span class="tex-math">\lambda = 1</span>。设 <span class="tex-math">\phi \in C_c^\infty(\mathbb{R}^d)</span>，且 <span class="tex-math">\phi = 1</span> near <span class="tex-math">B</span>。则 <span class="tex-math">\widehat{u}(\xi) = \phi(\xi) \widehat{u}(\xi) \implies \partial^\alpha u = \partial^\alpha \check{\phi} * u</span>，从而 <span class="tex-math tex-display">\|\partial^\alpha u\|_{L^q} \le \|\partial^\alpha \check{\phi}\|_{L^r} \|u\|_{L^p}, \qquad \text{其中 } 1 + \frac{1}{q} = \frac{1}{r} + \frac{1}{p}.</span> 由 <span class="tex-math">\check{\phi} \in \mathcal{S}(\mathbb{R}^d)</span> 知 <span class="tex-math">\|\partial^\alpha \check{\phi}\|_{L^r} \lesssim 1</span>。</p>
<p>注意：这里可以“不妨令”<span class="tex-math">\lambda = 1</span> 是伸缩的结果。一般情况下<a href="#fn18" class="footnote-ref" id="fnref18" role="doc-noteref"><sup>18</sup></a>： <span class="tex-math tex-display">\begin{align*}
    \|\partial^\alpha u\|_{L^q}
    &amp;\le \bigl\| \bigl((\cdot)^\alpha \psi_\lambda\bigr)^\vee \bigr\|_{L^r} \|u\|_{L^p} \\
    &amp;= \lambda^{d + |\alpha|} \bigl\| \bigl((\cdot)^\alpha \psi\bigr)^\vee(\lambda x) \bigr\|_{L_x^r} \|u\|_{L^p} \\
    &amp;\overset{y = \lambda x}{=} \lambda^{d + |\alpha| - \frac{d}{r}} \bigl\| \bigl((\cdot)^\alpha \psi\bigr)^\vee \bigr\|_{L^r} \|u\|_{L^p} \\
    &amp;\underset{1 - \frac{1}{r} = \frac{1}{p} - \frac{1}{q}}{\lesssim} \lambda^{|\alpha| + d\left(\frac{1}{p} - \frac{1}{q}\right)} \|u\|_{L^p}.
\end{align*}</span></p>
<p>对 <span class="tex-math">\operatorname{spt} \widehat{u} \subseteq \lambda \mathcal{C}</span> 的情况：考虑 <span class="tex-math">\widetilde{\phi} \in C_c^\infty(\mathbb{R}^d \setminus \{0\})</span>，<span class="tex-math">\widetilde{\phi} = 1</span> in a nbhd of <span class="tex-math">\mathcal{C}</span>，则 <span class="tex-math">\widehat{u} = \widetilde{\phi} \widehat{u}</span>。又由 <span class="tex-math">\dot{H}^{-k}</span> 的刻画定理知，<span class="tex-math">\exists\, \{A_\alpha\}</span>，使得 <span class="tex-math tex-display">u = \sum_{|\alpha| = k} g_\alpha * \partial^\alpha u, \qquad \text{其中 } g_\alpha = A_\alpha \cdot \bigl((-\mathrm{i}\xi)^\alpha |\xi|^{-2k} \widetilde{\phi}(\xi)\bigr)^\vee.</span> 余下的证明是一样的。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>考虑支于 annulus 的 <span class="tex-math">\widetilde{\varphi}</span>，<span class="tex-math">\widetilde{\varphi} = 1</span> on <span class="tex-math">\mathcal{C}</span>。因此 <span class="tex-math tex-display">\sigma(D)u = \lambda^d K_\lambda(\lambda \cdot) * u, \qquad \text{其中 } K_\lambda(x) := (2\pi)^{-d} \int_{\mathbb{R}^d} \mathrm{e}^{\mathrm{i}x \cdot \xi} \widetilde{\varphi}(\xi) \sigma(\lambda\xi) \,\mathrm{d}\xi.</span> 令 <span class="tex-math">M = \bigl[1 + \frac{d}{2}\bigr]</span>，则<a href="#fn19" class="footnote-ref" id="fnref19" role="doc-noteref"><sup>19</sup></a> <span class="tex-math tex-display">\begin{align*}
    \langle x \rangle^{2M} K_\lambda(x)
    &amp;= \int (\mathrm{Id} - \Delta_\xi)^M \mathrm{e}^{\mathrm{i}x \cdot \xi} \, \widetilde{\varphi}(\xi) \sigma(\lambda\xi) \,\mathrm{d}\xi \\
    &amp;= \int \mathrm{e}^{\mathrm{i}x \cdot \xi} (\mathrm{Id} - \Delta_\xi)^M \bigl(\widetilde{\varphi}(\xi) \cdot \sigma(\lambda\xi)\bigr) \,\mathrm{d}\xi \\
    &amp;= \sum_{|\alpha| + |\beta| \le 2M} C_{\alpha\beta} \, \lambda^{|\beta|} \int_{\operatorname{spt}\widetilde{\varphi}} \mathrm{e}^{\mathrm{i}x \cdot \xi} \, \partial^\alpha \widetilde{\varphi}(\xi) \, (\partial^\beta \sigma)(\lambda\xi) \,\mathrm{d}\xi.
\end{align*}</span> 在 <span class="tex-math">\operatorname{spt} \widetilde{\varphi}</span> 上，<span class="tex-math">|\partial^\beta \sigma(\lambda\xi)| \lesssim_\beta \lambda^{m - |\beta|}</span>，从而 <span class="tex-math">\langle x \rangle^{2M} |K_\lambda(x)| \lesssim_M \lambda^m</span>。由于 <span class="tex-math">2M &gt; d</span>，所以 <span class="tex-math">\|K_\lambda\|_{L^1} \lesssim \lambda^m</span>。用 Young 不等式即可。</p>
</dd>
</dl>
<p>借此，我们可以证明一些常用的不等式：</p>
<p><strong>定理 5.3.4（Hardy 不等式）</strong><span class="tex-math">0 \le s &lt; d/2</span> 时， <span class="tex-math tex-display">\bigl\| |x|^{-s} f \bigr\|_{L^2} \lesssim_{s,d} \|f\|_{\dot{H}^s}.</span></p>
<p><strong>证明：</strong> 不妨 <span class="tex-math">s &gt; 0</span>。只用证： <span class="tex-math tex-display">\int \frac{|f(x)|^2}{|x|^{2s}} \,\mathrm{d}x \lesssim_{s,d} \sum_k 2^{2ks} \|P_k f\|_{L^2}^2.</span> <span class="tex-math tex-display">\begin{align*}
  \text{左边}
  &amp;= \int \frac{|f(x)|^2}{|x|^{2s}} \,\mathrm{d}x
   = \sum_k \int_{2^{k-1} \le |x| \le 2^{k+1}} \frac{|f(x)|^2}{|x|^{2s}} \,\mathrm{d}x \\
  &amp;\lesssim \sum_k 2^{-2ks} \int_{|x| \le 2^{k+1}} |f(x)|^2 \,\mathrm{d}x \\
  &amp;\overset{\text{L--P 分解}}{\lesssim} \sum_k 2^{-2ks} \left( \sum_j \left( \int_{|x| \le 2^{k+1}} |P_j f|^2 \,\mathrm{d}x \right)^{1/2} \right)^2.
\end{align*}</span> 此时<a href="#fn20" class="footnote-ref" id="fnref20" role="doc-noteref"><sup>20</sup></a>， <span class="tex-math tex-display">\left( \int_{|x| \le R} |P_j f(x)|^2 \,\mathrm{d}x \right)^{1/2} \le \|P_j f\|_{L^2}.</span> 另一方面，由 Bernstein 不等式， <span class="tex-math tex-display">\begin{align*}
  \left( \int_{|x| \le R} |P_j f(x)|^2 \,\mathrm{d}x \right)^{1/2}
  &amp;\lesssim_d R^{d/2} \|P_j f\|_{L^\infty} \\
  &amp;\lesssim_d (2^j R)^{d/2} \|P_j f\|_{L^2}.
\end{align*}</span> 所以，只需证 <span class="tex-math tex-display">\sum_k 2^{-2ks} \left( \sum_j \min\bigl\{1,\, (2^j R)^{d/2}\bigr\} \|P_j f\|_{L^2} \right)^2
  \lesssim_{s,d} \sum_j 2^{2js} \|P_j f\|_{L^2}^2,</span> i.e., <span class="tex-math tex-display">\left\| \sum_j \underbrace{\min\bigl\{ (2^j R)^{-s},\, (2^j R)^{\frac{d}{2} - s} \bigr\}}_{\text{绝对收敛}} \cdot 2^{js} \|P_j f\|_{L^2} \right\|_{\ell^2}
  \lesssim_{s,d} \bigl\| 2^{js} \|P_j f\|_{L^2} \bigr\|_{\ell^2}.</span> <span class="tex-math">\therefore</span> 证毕！</p>
<p><strong>定理 5.3.5（Gagliardo–Nirenberg–Sobolev）</strong>设 <span class="tex-math">1 &lt; p &lt; q \le \infty</span>，<span class="tex-math">s &gt; 0</span>，<span class="tex-math">\dfrac{1}{q} = \dfrac{1}{p} - \dfrac{\theta s}{d}</span> for some <span class="tex-math">0 \le \theta \le 1</span>。则 <span class="tex-math">\forall\, u \in W_x^{s,p}(\mathbb{R}^d)</span>， <span class="tex-math tex-display">\|u\|_{L_x^q(\mathbb{R}^d)} \lesssim_{d,p,q,s} \|u\|_{L_x^p}^{1-\theta} \|u\|_{\dot{W}_x^{s,p}(\mathbb{R}^d)}^\theta.</span> 若 <span class="tex-math">q = \infty</span>，则 <span class="tex-math">u \in C_x^0(\mathbb{R}^d)</span>。</p>
<p><strong>证明：</strong> 首先可以证明，在 scaling <span class="tex-math">u(x) \mapsto \lambda u(x)</span>，<span class="tex-math">u(x) \mapsto u(x/\lambda)</span> 之下，不等式保持不变。所以我们不妨设 <span class="tex-math">\|u\|_{L^p} = \|u\|_{\dot{W}^{s,p}} = 1</span>。</p>
<p>下面对 <span class="tex-math">u</span> 作 Littlewood–Paley 分解：<span class="tex-math">u = \sum_k P_k u</span>，则 <span class="tex-math tex-display">\begin{align*}
  \|u\|_{L^q}
  &amp;\le \sum_k \|P_k u\|_{L^q} \\
  &amp;\overset{\text{Bernstein}}{\lesssim} \sum_k 2^{kd\left(\frac{1}{p} - \frac{1}{q}\right)} \|P_k u\|_{L^p} \\
  &amp;\overset{\text{条件}}{=} \sum_k 2^{k\theta s} \|P_k u\|_{L^p}.
\end{align*}</span> 又： <span class="tex-math tex-display">\begin{align*}
  \|P_k u\|_{L^p} &amp;\lesssim_{d,p} \|u\|_{L^p} = 1, \\
  \|P_k u\|_{L^p} &amp;\lesssim_{d,p,s} 2^{-ks} \bigl\| |\nabla|^s u \bigr\|_{L^p} = 2^{-ks}.
\end{align*}</span> 故<a href="#fn21" class="footnote-ref" id="fnref21" role="doc-noteref"><sup>21</sup></a> <span class="tex-math tex-display">\|u\|_{L^q}
  \lesssim_{d,p,s} \sum_k 2^{k\theta s} \min\{1,\, 2^{-ks}\}
  \lesssim_{\theta,s} 1. </span></p>
<p><strong>推论 5.3.3</strong>设 <span class="tex-math">1 &lt; p &lt; q &lt; \infty</span>，<span class="tex-math">s &gt; 0</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1}{p} = \dfrac{1}{q} + \dfrac{s}{d}</span> 时，<span class="tex-math">\|f\|_{L^q} \lesssim \|f\|_{\dot{W}^{s,p}(\mathbb{R}^d)}</span>；<a href="#fn22" class="footnote-ref" id="fnref22" role="doc-noteref"><sup>22</sup></a></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1}{p} \le \dfrac{1}{q} + \dfrac{s}{d}</span> 时，<span class="tex-math">\|f\|_{L_x^q} \lesssim_{p,q,s,d} \|f\|_{W_x^{s,p}(\mathbb{R}^d)}</span>。 <span class="tex-math">\square</span></p>
</dd>
</dl>
<p><strong>注</strong>Sobolev 嵌入定理 5.3.5 是 sharp 的。实际上我们取个伸缩后的 bump 函数，例如 <span class="tex-math">f = 2^{k\alpha} \psi(2^k x)</span>，<span class="tex-math">\psi \in \mathcal{S}(\mathbb{R}^d)</span>，<span class="tex-math">k &gt; 0</span>，<span class="tex-math">\alpha \in \mathbb{R}</span>，则<a href="#fn23" class="footnote-ref" id="fnref23" role="doc-noteref"><sup>23</sup></a> <span class="tex-math tex-display">\begin{align*}
  \|f\|_{L^q} &amp;\sim 2^{-\frac{d}{q}k} 2^{k\alpha} = 2^{k\left(\alpha - \frac{d}{q}\right)}, \\
  \|f\|_{\dot{W}^{s,p}} &amp;\sim 2^{k\left(s + \alpha - \frac{d}{p}\right)},
\end{align*}</span> 所以这正好对上了 <span class="tex-math">\dfrac{1}{p} = \dfrac{1}{q} + \dfrac{s}{d}</span>（临界 Sobolev 嵌入指标）。</p>
<p>凭经验来说，bump 函数几乎是唯一一种构造 Sobolev 嵌入达到最佳估计时的例子。</p>
<p><strong>习题</strong>设 <span class="tex-math">1 &lt; p &lt; q &lt; \infty</span>，<span class="tex-math">s &gt; 0</span>，<span class="tex-math">0 &lt; \eta \le 1</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">\dfrac{1}{p} = \dfrac{1}{q} + \dfrac{s}{d}</span>，<span class="tex-math">\|f\|_{\dot{W}_x^{s,p}} \lesssim 1</span>，<span class="tex-math">\|f\|_{L_x^q} \gtrsim \eta</span>，则 <span class="tex-math">\exists\, k</span>，<span class="tex-math">\exists\, x_0 \in \mathbb{R}^d</span>，s.t. <span class="tex-math tex-display">|P_k f(x_0)| \sim 2^{k \cdot \frac{d}{q}},
    \qquad
    \left( \int_{|x - x_0| \le \frac{c}{2^k}} |P_k f(x)|^r \,\mathrm{d}x \right)^{1/r} \sim N^{d\left(\frac{1}{q} - \frac{1}{r}\right)},</span> 对任何 <span class="tex-math">1 \le r \le \infty</span> 和某个大常数 <span class="tex-math">c(p, q, d, \eta) &gt; 0</span> 成立。<a href="#fn24" class="footnote-ref" id="fnref24" role="doc-noteref"><sup>24</sup></a></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">\dfrac{1}{p} &lt; \dfrac{1}{q} + \dfrac{s}{d}</span>，<span class="tex-math">\|f\|_{W_x^{s,p}(\mathbb{R}^d)} \lesssim 1</span>，<span class="tex-math">\|f\|_{L_x^q(\mathbb{R}^d)} \gtrsim \eta</span>，则 <span class="tex-math">\exists\, k</span>，s.t. <span class="tex-math">2^k \sim_{p,q,s,d,\eta} 1</span>，<span class="tex-math">\exists\, x_0 \in \mathbb{R}^d</span>，s.t. <span class="tex-math tex-display">|P_k f(x_0)| \sim 1,
    \qquad
    \left( \int_{|x - x_0| \le c} |P_k f(x)|^r \,\mathrm{d}x \right)^{1/r} \sim 1.</span></p>
</dd>
</dl>
<p><strong>Hint (For (2))：</strong>先设法证明存在 <span class="tex-math">k \sim 1</span>，s.t. <span class="tex-math">\|P_k f\|_{L^q} \gtrsim 1</span>，再证 <span class="tex-math">\|P_k f\|_{L^\infty} \gtrsim 1</span>，从而 <span class="tex-math">\exists\, x_0 \in \mathbb{R}^d</span>，<span class="tex-math">|P_k f(x_0)| \gtrsim 1</span>。之后，注意到 <span class="tex-math">P_k f = P_{k-2 &lt; \cdot &lt; k+2} P_k f</span>，从而我们可将 <span class="tex-math">P_k f(x_0)</span> 写成 <span class="tex-math">P_k f</span> 与一个在 <span class="tex-math">x_0</span> 取 <span class="tex-math">1</span> 的速降函数的乘积。<a href="#fn25" class="footnote-ref" id="fnref25" role="doc-noteref"><sup>25</sup></a></p>
<p><strong>注</strong>不严格地说，为了使 Sobolev 嵌入 <span class="tex-math">\dot{W}^{s,p} \hookrightarrow L^q</span> 尽可能 sharp，<span class="tex-math">f</span> 必定包含一个在 <span class="tex-math">x_0</span> 处经过很大 scaling 的 bump 函数，并且 <span class="tex-math">\hat{f}</span> 至少在某一频率 <span class="tex-math">2^k</span> 附近聚集。对 <span class="tex-math">W^{s,p} \hookrightarrow L^q</span> 也是一样，只是 <span class="tex-math">k \approx 1</span>。</p>
<p>至此，我们用 Littlewood–Paley 分解和 Bernstein 不等式证明了一些分数阶导数的估计。除此之外，我们将会看到，Littlewood–Paley 方法在处理非线性项（例如 <span class="tex-math">(f, g) \mapsto fg</span>，<span class="tex-math">u \mapsto F(u)</span>）时，也十分有用。但在具体介绍之前，我们有必要总结一下 Littlewood–Paley 是如何刻画导数的。</p>
<p><strong>不确定性原理：</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><strong>低频部分：</strong>若 <span class="tex-math">\hat{f}(\xi)</span> 支于 <span class="tex-math">\{|\xi| \le 2^k\}</span>（例如 <span class="tex-math">f = P_{\le k} g</span>），则存在一个小的常数 <span class="tex-math">c &gt; 0</span>，<span class="tex-math">f</span> 在半径为 <span class="tex-math">c / 2^k</span> 的球内差不多为 <span class="tex-math">\mathrm{const}</span>（不严格地说）。<span class="tex-math">\nabla^s f</span> 应被 <span class="tex-math">2^{ks} f</span> 控制住，从而在频率 <span class="tex-math">N \approx 2^k</span> 处作局部化，会带来空间变量大约 <span class="tex-math">1/N</span> 的不确定度，这也是 Heisenberg 不确定性原理的机制。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><strong>高频部分：</strong>若 <span class="tex-math">\hat{f}</span> 支于 <span class="tex-math">\{|\xi| \ge 2^k\}</span>，e.g. <span class="tex-math">f = P_{\ge k} g</span>，则 <span class="tex-math">\exists</span> 一个大的常数 <span class="tex-math">C &gt; 0</span>，<span class="tex-math">f</span> 在半径为 <span class="tex-math">C / N</span> 的球内的均值为 <span class="tex-math">0</span>。<span class="tex-math">\nabla^{-s} f</span> 被 <span class="tex-math">N^{-s} f</span> 控制（<span class="tex-math">N \approx 2^k</span>）。从而，排除一个 <span class="tex-math">N \approx 2^k</span> 的频率，会带来空间变量大约 <span class="tex-math">1/N</span> 的振荡。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><strong>中频：</strong><span class="tex-math">|\xi| \sim 2^k = N</span>，则 <span class="tex-math">\nabla^s f \sim N^s f</span>。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/ha-5-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p>下面，我们简要介绍一下 Bony 仿积分解的方法，它可被用于给出“分数阶 Leibniz rule”和“链式法则”。</p>
<p>(1)Leibniz rule 希望做到的事情是， <span class="tex-math tex-display">\partial^\alpha(fg) \approx f\,\partial^\alpha g + \partial^\alpha f \cdot g,</span> 其中中间的低阶导数项会被高阶项控制，从而成为上式的样子。其具体机制如下：设 <span class="tex-math">|\alpha| &gt; 0</span>，为多重指标。</p>
<p>将 <span class="tex-math">fg</span> 分解为如下形式： <span class="tex-math tex-display">fg = \sum_{k, j} P_k f \, P_j g
  = \left( \sum_{k \ge j + 3} + \sum_{k \le j - 3} + \sum_{|k - j| \le 2} \right) P_k f \, P_j g,</span> <span class="tex-math tex-display">T_g f := \sum_{k \ge j + 3} P_k f \, P_j g,
  \qquad
  T_f g = \sum_{j \ge k + 3} P_k f \, P_j g,
  \qquad
  R(f, g) = \sum_{|k - j| \le 2} P_k f \, P_j g,</span> 分别称作 high-low、low-high、equi-frequency interaction。第 <span class="tex-math">3</span> 项又称作仿积余项，该分解被称作 Bony 仿积分解。</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p><strong>High-low interaction：</strong><span class="tex-math">f</span> 的频率远高于 <span class="tex-math">g</span>，or <span class="tex-math">f</span> 比 <span class="tex-math">g</span>“粗糙”得多（例如 <span class="tex-math">f = P_N F</span>，<span class="tex-math">g = P_{&lt; N/10} f</span>；例如 <span class="tex-math">f = \nabla u</span>，<span class="tex-math">g = u</span>）。则 <span class="tex-math">fg</span> 的频率大致与 <span class="tex-math">f</span> 一样，且有： <span class="tex-math tex-display">P_N(f \cdot g) \approx P_N f \cdot g,
    \qquad
    \partial^\alpha(fg) \approx \partial^\alpha f \cdot g.</span></p>
</dd>
<dt><span>②</span></dt>
<dd>
<p><strong>Low-high interaction：</strong><span class="tex-math">f, g</span> 调换一下。</p>
</dd>
<dt><span>③</span></dt>
<dd>
<p><strong>equi-frequency：</strong>则 <span class="tex-math">fg</span> 的频率 <span class="tex-math">\le f</span> 与 <span class="tex-math">g</span> 的频率，且 <span class="tex-math tex-display">\partial^\alpha(fg) \approx (\partial^\alpha f) g \approx f \cdot (\partial^\alpha g).</span></p>
</dd>
</dl>
<p>具体地，分数阶 Leibniz rule 由如下 Moser 不等式刻画。</p>
<p><strong>定理 5.3.6（Moser 不等式）</strong>设 <span class="tex-math">s \ge 0</span>，则 <span class="tex-math tex-display">\|fg\|_{H^s} \lesssim_{s,d} \|f\|_{H^s} \|g\|_{L^\infty} + \|f\|_{L^\infty} \|g\|_{H^s},</span> <span class="tex-math">\forall\, f, g \in H^s \cap L^\infty(\mathbb{R}^d)</span> 成立。从而 <span class="tex-math">s &gt; d/2</span> 时，<span class="tex-math">\|fg\|_{H^s} \lesssim_{s,d} \|f\|_{H^s} \|g\|_{H^s}</span>。</p>
<p>从而这表明，在 <span class="tex-math">L^2</span> 意义下，<span class="tex-math">\langle \nabla \rangle^s (fg) \approx (\langle \nabla \rangle^s f) g + f (\langle \nabla \rangle^s g)</span>。</p>
<p><strong>证明：</strong> 不妨 <span class="tex-math">s &gt; 0</span>。 <span class="tex-math tex-display">\begin{equation}
\tag{$*$}
  \|fg\|_{H^s} \lesssim \|P_{\le 0}(fg)\|_{L^2} + \left( \sum_{k &gt; 0} 2^{2ks} \|P_k(fg)\|_{L^2}^2 \right)^{1/2}.
\end{equation}</span> 将 <span class="tex-math">P_k(fg)</span> 分解： <span class="tex-math tex-display">\|P_k(fg)\|_{L^2} \lesssim \bigl\|P_k\bigl((P_{&lt; k - 3} f) g\bigr)\bigr\|_{L^2}
  + \sum_{j \ge k - 3} \bigl\|P_k\bigl((P_j f) g\bigr)\bigr\|_{L^2}.</span></p>
<p><strong>第一项（High-Low estimate）：</strong> <span class="tex-math tex-display">\begin{align*}
  \bigl\|P_k\bigl((P_{\le k - 3} f) g\bigr)\bigr\|_{L^2}
  &amp;\lesssim \|P_{\le k - 3} f \cdot P_{k - 2 \sim k + 2} g\|_{L^2} \\
  &amp;\lesssim \|f\|_{L^\infty} \sum_{|j - k| \le 2} \|P_j g\|_{L^2}.
\end{align*}</span> 乘以 <span class="tex-math">2^{ks}</span> 再代入 <span class="tex-math">(*)</span>，此项在 <span class="tex-math">(*)</span> 贡献为 <span class="tex-math">\|f\|_{L^\infty} \|g\|_{H^s}</span>。</p>
<p><strong>第 <span class="tex-math">2</span> 项：</strong><a href="#fn26" class="footnote-ref" id="fnref26" role="doc-noteref"><sup>26</sup></a> <span class="tex-math tex-display">\begin{align*}
  \sum_{j \ge k - 3} \bigl\|P_k\bigl((P_j f) g\bigr)\bigr\|_{L^2}
  &amp;\lesssim_d \sum_{j \ge k - 3} \|(P_j f) g\|_{L^2} \\
  &amp;\lesssim_d \|g\|_{L^\infty} \sum_{j \gtrsim k} 2^{-js} \|P_j f\|_{L^2}.
\end{align*}</span> 从而， <span class="tex-math tex-display">\left( 2^{ks} \sum_{j \ge k - 3} \bigl\|P_k\bigl((P_j f) g\bigr)\bigr\|_{L^2} \right)^2
  \lesssim_d \|g\|_{L^\infty}^2 \sum_{j \gtrsim k} 2^{(k - j)s} \|P_j f\|_{L^2}^2.</span> 对 <span class="tex-math">k</span> 求和（并开方）：<span class="tex-math">\approx \|f\|_{H^s} \|g\|_{L^\infty}</span>。</p>
<p>以下定理是 Bony 仿积分解的实用结论，自证：</p>
<p><strong>定理 5.3.7（Bony）</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\forall\, s \in \mathbb{R}</span>，<span class="tex-math">\|T_f g\|_{H^s} \lesssim \|f\|_{L^\infty} \|g\|_{H^s}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\forall\, s, t \in \mathbb{R}</span>，<span class="tex-math">s + t &gt; 0</span>，<span class="tex-math">\|R(f, g)\|_{H^{s + t - d/2}} \lesssim \|f\|_{H^s} \|g\|_{H^t}</span>。</p>
</dd>
</dl>
<p>证明见骁哥笔记。</p>
<p>(2)<strong>分数阶 chain rule。</strong></p>
<p><span class="tex-math">F : \mathbb{R}\to \mathbb{R}</span> 是一个（非线性），具有一定光滑性的函数，例如 <span class="tex-math">F(x) = |x|^{p - 1} x</span>。则我们希望有： <span class="tex-math tex-display">\begin{align*}
  \partial^\alpha F(u) &amp;\approx F'(u)\,\partial^\alpha u, \qquad \alpha &gt; 0, \\
  P_{&lt; N}(F(u)) &amp;\approx F(P_{&lt; N} u), \\
  P_N(F(u)) &amp;\approx F'(P_{&lt; N} u) P_N u.
\end{align*}</span></p>
<p><strong>定理 5.3.8（Schauder 估计）</strong><span class="tex-math">V</span> 为有限维 <span class="tex-math">B^*</span> 空间，<span class="tex-math">s \ge 0</span>，<span class="tex-math">f \in H^s(\mathbb{R}^d \to V) \cap L^\infty(\mathbb{R}^d \to V)</span>，<span class="tex-math">k = \lceil s \rceil</span>，<span class="tex-math">F \in C_{\mathrm{loc}}^k(V \to V)</span>，<span class="tex-math">F(0) = 0</span>。则 <span class="tex-math">F(f) \in H^s(\mathbb{R}^d \to V)</span>，且 <span class="tex-math tex-display">\|F(f)\|_{H^s} \lesssim \|f\|_{H^s}.</span></p>
<p><strong>证明：</strong> <span class="tex-math">|F(f)| \lesssim |f|</span>（因 <span class="tex-math">F \in C_{\mathrm{loc}}^k</span>，<span class="tex-math">f \in L^\infty</span>），<span class="tex-math">\therefore s = 0\ \checkmark</span>。</p>
<p>只用证：<span class="tex-math">\forall\, s &gt; 0</span>， <span class="tex-math tex-display">\left( \sum_{k \ge 0} 2^{2ks} \|P_k F(f)\|_{L^2}^2 \right)^{1/2}
  \lesssim_{F, \|f\|_{L^\infty}, V, s} \|f\|_{H^s(\mathbb{R}^d)}.</span></p>
<p>首先，我们要设法抛掉 <span class="tex-math">P_N(F(f))</span> 中，<span class="tex-math">F(f)</span> 的“粗糙部分”（即将 <span class="tex-math">F(f)</span> 拆开为 <span class="tex-math">\text{smooth main term} + \text{rough erratum}</span>）： <span class="tex-math tex-display">f = P_{&lt; k} f + P_{\ge k} f.</span> 由于 <span class="tex-math">f, P_{&lt; k} f</span> 由 <span class="tex-math">\|f\|_{L^\infty}</span> 控制，且 <span class="tex-math">F \in C_{\mathrm{loc}}^k</span>（故 <span class="tex-math">F</span> 在 <span class="tex-math">B(0, C\|f\|_\infty)</span> 上 Lipschitz），则 <span class="tex-math tex-display">F(f) = F(P_{&lt; k} f) + O_{F, \|f\|_\infty, V, d}\bigl(|P_{\ge k} f|\bigr),</span> <span class="tex-math tex-display">\|P_k F(f)\|_{L^2} \lesssim \|P_k F(P_{&lt; k} f)\|_{L^2} + \|P_{\ge k} f\|_{L^2}.</span></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><strong>第 <span class="tex-math">2</span> 项：</strong><a href="#fn27" class="footnote-ref" id="fnref27" role="doc-noteref"><sup>27</sup></a> <span class="tex-math tex-display">2^{2ks} \|P_{\ge k} f\|_{L^2}^2 \lesssim \sum_{k' \ge k} (k')^s k^s \|P_{k'} f\|_{L^2}^2.</span> 对 <span class="tex-math">k</span> 求和即有 <span class="tex-math">\lesssim \|f\|_{H^s}</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>第一项：</strong>要证 <span class="tex-math tex-display">\left( \sum_{k \ge 0} 2^{2ks} \|P_k F(P_{&lt; k} f)\|_{L^2}^2 \right)^{1/2}
    \lesssim_{F, \|f\|_\infty, V, s} \|f\|_{H^s}.</span> 记导数阶数为 <span class="tex-math">\ell</span>（原定理叙述中记为 <span class="tex-math">k = \lceil s \rceil</span>），有<a href="#fn28" class="footnote-ref" id="fnref28" role="doc-noteref"><sup>28</sup></a> <span class="tex-math tex-display">\begin{align*}
    \|P_k F(P_{&lt; k} f)\|_{L^2}
    &amp;\lesssim_{d, k} 2^{-2k\ell} \|\nabla^\ell F(P_{&lt; k} f)\|_{L^2} \\
    &amp;\underset{\substack{\text{不断用} \\ \text{chain rule}}}{\lesssim}
      2^{-2k\ell} \left\| \sup_{\substack{\ell_1 + \dots + \ell_r = \ell \\ 1 \le r \le \ell}}
      |\nabla^{\ell_1} (P_{&lt; k} f)| \cdots |\nabla^{\ell_r} (P_{&lt; k} f)| \right\|_{L^2}.
\end{align*}</span> 令 <span class="tex-math">\widetilde{P}_0 = P_{\le 0}</span>，<span class="tex-math">\widetilde{P}_k = P_k</span>（<span class="tex-math">k &gt; 0</span>），则上式 <span class="tex-math">\lesssim 2^{-2k\ell} \|\sup \cdots\|_{L^2}</span>。</p>
<p>而由 Bernstein 不等式， <span class="tex-math tex-display">\|\nabla^{\ell_i}(\widetilde{P}_{k_i} f)\|_{L^\infty} \lesssim_{d, \ell} 2^{k_i \ell_i} \|f\|_{L^\infty},</span> 当 <span class="tex-math">1 \le i \le \ell - 1</span> 时，<span class="tex-math">\lesssim 2^{k_i \ell_i}</span>；当 <span class="tex-math">i = \ell</span> 时，<span class="tex-math">\lesssim 2^{k_i \ell_i} \|\widetilde{P}_{k_r} f\|_{L^2}</span>。<a href="#fn29" class="footnote-ref" id="fnref29" role="doc-noteref"><sup>29</sup></a> <span class="tex-math tex-display">\begin{align*}
    \therefore\quad \|\nabla^\ell F(P_{&lt; k} f)\|_{L^2}
    &amp;\lesssim \sup_{\substack{\ell_1 + \dots + \ell_r = \ell \\ k_1 \le \dots \le k_r &lt; k}}
      2^{k_1 \ell_1} \cdots 2^{k_r \ell_r} \|\widetilde{P}_{k_r} f\|_{L^2} \\
    &amp;= \sum_{1 \le k_r &lt; k} 2^{k_r \ell} \|\widetilde{P}_{k_r} f\|_{L^2}^2, \\
    \therefore\quad \|P_k F(P_{&lt; k} f)\|_{L^2}
    &amp;\lesssim \sum_{1 \le k_r &lt; k} 2^{k_r \ell} \cdot 2^{-k\ell} \|\widetilde{P}_{k_r} f\|_{L^2}^2.
\end{align*}</span> 对 <span class="tex-math">k</span> 求和，即得所求。</p>
</dd>
</dl>
</div>

### §5.4　几乎正交性：Cotlar 引理

<div class="exam-body" v-pre>
<p>回顾 §3 中 C–Z 奇异积分 <span class="tex-math">L^2</span> 有界性的证明，我们用到了 Fourier 变换化卷积为乘子，这要求 C–Z 核是平移不变的。下面我们介绍一种方法，避开了上面这种局限性，其方法是 Cotlar 引理。该引理也是调和分析中不可或缺的工具，尤其是在 <span class="tex-math">T1</span> 定理（非卷积型奇异积分 <span class="tex-math">L^p</span> 有界性）的证明中，更是统领性的 idea。</p>
<h4 class="unnumbered" id="几乎正交性">1.几乎正交性</h4>
<p>先从“正交性”一步步说起：</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p>考虑 <span class="tex-math">T : \ell^2(\mathbb{Z}) \to \ell^2(\mathbb{Z})</span>， <span class="tex-math tex-display">\{\xi_j\}_{j \in \mathbb{Z}} \longmapsto \{\lambda_j \xi_j\}_{j \in \mathbb{Z}},</span> <span class="tex-math">\{\lambda_j\}_{j \in \mathbb{Z}}</span> 是一列固定的复数列。则 <span class="tex-math">\|T\|_{\ell^2 \to \ell^2} = \sup_j |\lambda_j|</span>。</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p>一般地，对一个 Hilbert 空间 <span class="tex-math">\mathcal{H}</span>，它可以写作 <span class="tex-math">\mathcal{H} = \bigoplus_{j \in \mathbb{Z}} \mathcal{H}_j</span>，任一 <span class="tex-math">f \in \mathcal{H}</span> 可分解作 <span class="tex-math">f = \sum_j f_j</span>，<span class="tex-math">f_j \in \mathcal{H}_j</span>。现设 <span class="tex-math">T_j</span> 为 <span class="tex-math">\mathcal{H}</span> 上的算子且 <span class="tex-math">T_j \mathcal{H}_k = 0</span> if <span class="tex-math">k \neq j</span>，并进一步假设 <span class="tex-math">T_j</span> 的值域在 <span class="tex-math">\mathcal{H}_j</span> 中。则 <span class="tex-math tex-display">\begin{align*}
    \|Tf\|_{\mathcal{H}}^2
    &amp;= \sum_{j, k} \langle T_j f_j, T_k f_k \rangle
     = \sum_j \|T_j f_j\|_{\mathcal{H}_j}^2 \\
    &amp;\le \sup_j \|T_j\|_{\mathcal{H}_j \to \mathcal{H}_j}^2 \sum_j \|f_j\|_{\mathcal{H}_j}^2 \\
    &amp;\le M^2 \|f\|_{\mathcal{H}}^2.
\end{align*}</span></p>
</dd>
<dt><span>③</span></dt>
<dd>
<p>若 <span class="tex-math">T = \sum_j T_j</span>，仅是 <span class="tex-math tex-display">\begin{cases}
      \operatorname{Im}(T_j) \perp \operatorname{Im}(T_k), \\
      \operatorname{Im}(T_j^*) \perp \operatorname{Im}(T_k^*),
    \end{cases}
    \qquad \text{i.e.\ } T_k^* T_j = T_k T_j^* = 0, \quad \forall\, j \neq k.</span> 注意到 <span class="tex-math">\overline{\operatorname{Im}(T_j^*)} = (\operatorname{Ker} T_j)^\perp</span>。设 <span class="tex-math">P_j : \mathcal{H} \to \overline{\operatorname{Im}(T_j^*)}</span> 为投影，则 <span class="tex-math">\forall\, f \in \mathcal{H}</span>，<span class="tex-math">Tf = \sum_j T_j P_j f = \sum_j T_j f_j</span>，<span class="tex-math">f_j := P_j f</span>，从而<a href="#fn30" class="footnote-ref" id="fnref30" role="doc-noteref"><sup>30</sup></a> <span class="tex-math tex-display">\begin{align*}
    \|Tf\|_{\mathcal{H}}^2
    &amp;= \sum_j \|T_j f_j\|_{\mathcal{H}}^2
     \le \sup_j \|T_j\|^2 \sum_j \|f_j\|_{\mathcal{H}}^2 \\
    &amp;= M^2 \|f\|_{\mathcal{H}}^2.
\end{align*}</span></p>
</dd>
</dl>
<p>从 ① <span class="tex-math">\to</span> ③，我们逐步放宽了对正交性的要求至 <span class="tex-math">T_j T_k^* = T_j^* T_k = 0</span>（<span class="tex-math">\forall\, j \neq k</span>），但仍然对“正交性”要求过高。例如，我们考虑 <span class="tex-math">T_j = P_j</span> 为 Littlewood–Paley 投影，<span class="tex-math">P_j</span> 不满足 ①–③ 中任一条。但是我们发现，<span class="tex-math">\|T_j^* T_k\|</span> 随着 <span class="tex-math">|j - k|</span> 增大会衰减（到 <span class="tex-math">0</span>），这也是所谓的“几乎正交”。那么是否有类似的定理来刻画 <span class="tex-math">\sum P_j</span> 的算子范数呢？下面的 Cotlar 引理给出了答案。</p>
<p><strong>引理 5.9（Lemma 5.4.1，Cotlar）</strong> 设 <span class="tex-math">\mathcal{H}</span> 为 Hilbert 空间，<span class="tex-math">\{T_j\}_{j=1}^N</span> 是有限多个 <span class="tex-math">\mathcal{H}</span> 上的算子，<span class="tex-math">\gamma : \mathbb{Z}\to \mathbb{R}^+</span> 满足： <span class="tex-math tex-display">\begin{align*}
  \|T_j^* T_k\| &amp;\le \gamma^2(j - k), \\
  \|T_j T_k^*\| &amp;\le \gamma^2(j - k), \qquad \forall\, 1 \le k, j \le N, \\
  \sum_{\ell \in \mathbb{Z}} \gamma(\ell) &amp;=: A &lt; \infty.
\end{align*}</span> 则 <span class="tex-math tex-display">\left\| \sum_{j=1}^N T_j \right\| \le A.</span></p>
<p><strong>证明：</strong> 令 <span class="tex-math">T = \displaystyle\sum_{j=1}^N T_j</span>。为证 <span class="tex-math">\|T\| \le A</span>，只用证 <span class="tex-math">\|T^* T\| \le A^2</span>。注意到 <span class="tex-math tex-display">(T^* T)^n = \sum_{\substack{j_1, \dots, j_n = 1 \\ k_1, \dots, k_n = 1}}^N T_{j_1}^* T_{k_1} \cdots T_{j_n}^* T_{k_n}.</span> 而 <span class="tex-math tex-display">\begin{align*}
  \|T_{j_1}^* T_{k_1} \cdots T_{j_n}^* T_{k_n}\|
  &amp;\le \|T_{j_1}\| \cdot \|T_{k_1} T_{j_2}^*\| \cdots \|T_{k_{n-1}} T_{j_n}^*\| \cdot \|T_{k_n}\|, \\
  \|T_{j_1}^* T_{k_1} \cdots T_{j_n}^* T_{k_n}\|
  &amp;\le \|T_{j_1}^* T_{k_1}\| \cdots \|T_{j_n}^* T_{k_n}\|,
\end{align*}</span> 从而 <span class="tex-math tex-display">\|T_{j_1}^* T_{k_1} \cdots T_{j_n}^* T_{k_n}\|
  \le \bigl(\|T_{j_1}\| \cdot \|T_{k_n}\|\bigr)^{1/2}
      \cdot \prod_{i=1}^{n-1} \|T_{k_i} T_{j_{i+1}}^*\|^{1/2}
      \cdot \prod_{i=1}^{n} \|T_{j_i}^* T_{k_i}\|^{1/2}.</span> 令 <span class="tex-math">B = \displaystyle\sup_{1 \le j \le N} \|T_j\| \le A</span>，有 <span class="tex-math tex-display">\begin{align*}
  \|(T^* T)^n\|
  &amp;\le \sum_{\substack{j_1, \dots, j_n = 1 \\ k_1, \dots, k_n = 1}}^N
       \|T_{j_1}\|^{1/2} \cdot
       \bigl(\|T_{j_1}^* T_{k_1}\|^{1/2} \|T_{k_1} T_{j_2}^*\|^{1/2}\bigr) \cdots \\
  &amp;\qquad\qquad\qquad\qquad \cdot
       \bigl(\|T_{k_{n-1}} T_{j_n}^*\|^{1/2} \|T_{j_n}^* T_{k_n}\|^{1/2}\bigr)
       \|T_{k_n}\|^{1/2} \\
  &amp;\le \sum_{\substack{j_1, \dots, j_n = 1 \\ k_1, \dots, k_n = 1}}^N
       \sqrt{B} \cdot \gamma(j_1 - k_1) \gamma(k_1 - j_2) \cdots
       \gamma(k_{n-1} - j_n) \gamma(j_n - k_n) \sqrt{B} \\
  &amp;\le N B A^{2n-1}.
\end{align*}</span> 开 <span class="tex-math">n</span> 次方，令 <span class="tex-math">n \to \infty</span> 即可。</p>
<p>下面来看 Cotlar 引理几个应用，首先是 C–Z 奇异积分的 <span class="tex-math">L^2</span> 有界性。</p>
<p><strong>推论 5.10（Corollary 5.4.1）</strong> 设 <span class="tex-math">K</span> 为 Calderón–Zygmund 核，<span class="tex-math">|\nabla K(x)| \le \dfrac{B}{|x|^{d+1}}</span>，则 <span class="tex-math">\|T\|_{2 \to 2} \le C B</span>。</p>
<p><strong>证明：</strong> 不妨 <span class="tex-math">B = 1</span>。下面开始“凑” Cotlar 引理的条件。</p>
<p>取 <span class="tex-math">\psi</span> 为 Littlewood–Paley bump 函数，<span class="tex-math">K_j(x) := K(x)\psi\!\left(\dfrac{x}{2^j}\right)</span>。则 <span class="tex-math">\forall\, j</span>：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int K_j(x) \,\mathrm{d}x = 0</span>；</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p><span class="tex-math">\|\nabla K_j\|_{L^\infty} \lesssim 2^{-j(d+1)}</span>；</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int |K_j(x)| \,\mathrm{d}x \lesssim 1</span>；</p>
</dd>
<dt><span>(iv)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int |x| \cdot |K_j(x)| \,\mathrm{d}x \lesssim 2^j</span>。</p>
</dd>
</dl>
<p>令 <span class="tex-math">T_j f(x) = \displaystyle\int_{\mathbb{R}^d} K_j(x - y) f(y) \,\mathrm{d}y</span>，<span class="tex-math">\forall\, f \in L^1_{\mathrm{loc}}(\mathbb{R}^d)</span>。</p>
<p>下面对 <span class="tex-math">T_j</span> 验证 Cotlar 引理的条件。注意到 <span class="tex-math">\widetilde{K}_j(x) = \overline{K_j}(-x)</span>，则 <span class="tex-math tex-display">\begin{align*}
  (T_j^* T_k f)(x) &amp;:= \int_{\mathbb{R}^d} (\widetilde{K}_j * K_k)(y) f(x - y) \,\mathrm{d}y, \\
  (T_j T_k^* f)(x) &amp;:= \int_{\mathbb{R}^d} (K_j * \widetilde{K}_k)(y) f(x - y) \,\mathrm{d}y.
\end{align*}</span> 由 Young 不等式： <span class="tex-math tex-display">\begin{align*}
  \|T_j^* T_k\|_{2 \to 2} &amp;\le \|\widetilde{K}_j * K_k\|_{L^1}, \\
  \text{也} &amp;\le \|K_j * \widetilde{K}_k\|_{L^1}.
\end{align*}</span> 不妨 <span class="tex-math">j \ge k</span>。由于 <span class="tex-math">\displaystyle\int K_k(y) \,\mathrm{d}y = 0</span>，我们有<a href="#fn31" class="footnote-ref" id="fnref31" role="doc-noteref"><sup>31</sup></a> <span class="tex-math tex-display">\begin{align*}
  |(\widetilde{K}_j * K_k)(x)|
  &amp;= \left| \int_{\mathbb{R}^d} \overline{K_j}(y - x) K_k(y) \,\mathrm{d}y \right| \\
  &amp;= \left| \int_{\mathbb{R}^d} \bigl(\overline{K_j}(y - x) - \overline{K_j}(-x)\bigr) K_k(y) \,\mathrm{d}y \right| \\
  &amp;\le \int_{\mathbb{R}^d} \|\nabla K_j\|_{L^\infty} \, |y| \, |K_k(y)| \,\mathrm{d}y \\
  &amp;\lesssim 2^{-j(d+1)} \cdot 2^k = 2^{-j(d+1) + k}.
\end{align*}</span> 由于 <span class="tex-math">\operatorname{Spt}(\widetilde{K}_j * K_k) \subseteq \operatorname{Spt}(\widetilde{K}_j) + \operatorname{Spt}(K_k) \subseteq B(0, C \cdot 2^j)</span> 知， <span class="tex-math tex-display">\|\widetilde{K}_j * K_k\|_{L^1} \lesssim 2^{-|j - k|}.</span></p>
<p>取 <span class="tex-math">\gamma^2(\ell) = C \cdot 2^{-|\ell|}</span>，由 Cotlar 引理即有： <span class="tex-math tex-display">\left\| \sum_{j=-N}^N T_j \right\|_{2 \to 2} \le C, \qquad \forall\, N \ge 1.</span> 而对 <span class="tex-math">f \in \mathcal{S}(\mathbb{R}^d)</span>，<span class="tex-math">\displaystyle\sum_{j=-N}^N T_j f(x) \to Tf(x)</span>（<span class="tex-math">\forall\, x \in \mathbb{R}^d</span>），则<a href="#fn32" class="footnote-ref" id="fnref32" role="doc-noteref"><sup>32</sup></a> <span class="tex-math tex-display">\int |Tf|^2 \,\mathrm{d}x
  \le \liminf_{N \to \infty} \int \left| \sum_{j=-N}^N T_j f(x) \right|^2 \,\mathrm{d}x
  \le C^2 \|f\|_2^2.</span> 由 BLT 定理即得 <span class="tex-math">\|T\|_{2 \to 2} \le C</span>。</p>
<h4 class="unnumbered" id="calderónvaillancourt-定理">2.Calderón–Vaillancourt 定理</h4>
<p>设 <span class="tex-math">a(x, \xi) \in C^\infty(\mathbb{R}^d \times \mathbb{R}^d)</span>，满足 <span class="tex-math tex-display">\sup_{x, \xi} \bigl(|\partial_x^\alpha a(x, \xi)| + |\partial_\xi^\alpha a(x, \xi)|\bigr) \le B,
  \qquad \forall\, |\alpha| \le 1 + 2d,</span> <span class="tex-math tex-display">Tf(x) = \int_{\mathbb{R}^d} \mathrm{e}^{\mathrm{i}x \cdot \xi} a(x, \xi) \hat{f}(\xi) \,\mathrm{d}\xi,
  \qquad \forall\, f \in \mathcal{S}(\mathbb{R}^d).</span> 对此类拟微分算子 <span class="tex-math">T</span>，我们可利用 Cotlar 引理巧证。</p>
<p><strong>定理 5.11（Thm 5.4.1）</strong> 在如上条件下，<span class="tex-math">T : L^2 \to L^2</span> 有界。</p>
<p><strong>证明：</strong> 不妨 <span class="tex-math">B = 1</span>。设 <span class="tex-math">\chi \in C_c^\infty(\mathbb{R}^d)</span>，s.t. <span class="tex-math">\displaystyle\sum_{k \in \mathbb{Z}^d} \chi(\xi - k) = 1</span>（<span class="tex-math">\forall\, \xi \in \mathbb{R}^d</span>），i.e. <span class="tex-math">\{\chi(\cdot - k)\}</span> 是 <span class="tex-math">\mathbb{R}^d</span> 的一组 pou。</p>
<p><span class="tex-math">\chi</span> 的存在性可直接构造：设 <span class="tex-math">\eta \ge 0</span> 是 <span class="tex-math">C_c^\infty(\mathbb{R}^d)</span> 的，满足 <span class="tex-math">\psi(x) = \displaystyle\sum_{k \in \mathbb{Z}^d} \eta(x - k) &gt; 0</span>。由于 <span class="tex-math">\psi</span> 一致正下界，则 <span class="tex-math">\chi = \eta / \psi</span> 良定。</p>
<p>令 <span class="tex-math tex-display">\begin{align*}
  \chi_{k\ell}(x, \xi) &amp;= \chi(x - k)\chi(\xi - \ell), \\
  a_{k\ell}(x, \xi) &amp;= a(x, \xi)\chi_{k\ell}(x, \xi), \\
  (T_{k,\ell} f)(x) &amp;= \int_{\mathbb{R}^d} \mathrm{e}^{\mathrm{i}x \cdot \xi} a_{k\ell}(x, \xi) f(\xi) \,\mathrm{d}\xi,
  \qquad \forall\, f \in \mathcal{S}(\mathbb{R}^d).{}^{\ast}
\end{align*}</span> <a href="#fn33" class="footnote-ref" id="fnref33" role="doc-noteref"><sup>33</sup></a></p>
<p>下面的引理保证了 <span class="tex-math">\displaystyle\sup_{k,\ell} \|T_{k,\ell}\|_{2 \to 2} \le C</span>。</p>
<p><strong>引理 5.12（Lemma 5.4.2，Schur’s Test）</strong> 在 <span class="tex-math">(X \times Y,\, \mu \otimes \nu)</span> 上定义 <span class="tex-math tex-display">Tf(x) = \int_Y K(x, y) f(y) \nu(\mathrm{d}y),</span> <span class="tex-math">K</span> 可测，则：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><span class="tex-math">\|T\|_{1 \to 1} \le \displaystyle\sup_{y \in Y} \int_X |K(x, y)| \mu(\mathrm{d}x) =: A</span>；</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p><span class="tex-math">\|T\|_{\infty \to \infty} \le \displaystyle\sup_{x \in X} \int_Y |K(x, y)| \nu(\mathrm{d}y) =: B</span>；</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p><span class="tex-math">\|T\|_{p \to p} \le A^{1/p} B^{1/p'}</span>，<span class="tex-math">1 \le p \le \infty</span>；<a href="#fn34" class="footnote-ref" id="fnref34" role="doc-noteref"><sup>34</sup></a></p>
</dd>
<dt><span>(iv)</span></dt>
<dd>
<p><span class="tex-math">\|T\|_{1 \to \infty} \le \|K\|_{L^\infty(X \times Y)}</span>。</p>
</dd>
</dl>
<p>下面 <strong>Claim</strong>： <span class="tex-math tex-display">\begin{align*}
  \|T_{k',\ell'}^* T_{k,\ell}\|_{2 \to 2} &amp;\lesssim \langle k' - k \rangle^{-2d-1} \langle \ell' - \ell \rangle^{-2d-1}, \\
  \|T_{k',\ell'} T_{k,\ell}^*\|_{2 \to 2} &amp;\lesssim \langle k' - k \rangle^{-2d-1} \langle \ell' - \ell \rangle^{-2d-1},
  \qquad \forall\, k, k', \ell, \ell' \in \mathbb{Z}^d.
\end{align*}</span> 若 Claim 成立，则对 <span class="tex-math">k, \ell</span> 求和后 <span class="tex-math">&lt; \infty</span>。<a href="#fn35" class="footnote-ref" id="fnref35" role="doc-noteref"><sup>35</sup></a>由 Cotlar 引理即有： <span class="tex-math tex-display">\left\| \sum_{|k| &lt; N} \sum_{|\ell| &lt; N} T_{k,\ell} f \right\|_2 \le C \|f\|_{L^2},
  \qquad \forall\, f \in \mathcal{S}(\mathbb{R}^d).</span> 令 <span class="tex-math">N \to \infty</span> 即可完成证明。</p>
<p><strong>证明 Claim：</strong>注意到 <span class="tex-math tex-display">T_{k,\ell}^* g(\xi) = \int_{\mathbb{R}^d} \mathrm{e}^{-\mathrm{i}x \cdot \xi} \overline{a_{k\ell}(x, \xi)} g(x) \,\mathrm{d}x,</span> 则 <span class="tex-math">T_{k,\ell}^* T_{k',\ell'} \neq 0 \implies |k - k'| \le C</span>。同样，<span class="tex-math">T_{k,\ell} T_{k',\ell'}^* \neq 0 \implies |\ell - \ell'| \le C</span>。</p>
<p><span class="tex-math">T_{k,\ell}^* T_{k',\ell'}</span> 的积分核为 <span class="tex-math tex-display">K_{k,\ell,k',\ell'}(\xi, \eta)
  = \int_{\mathbb{R}^d} \mathrm{e}^{-\mathrm{i}x \cdot (\xi - \eta)} \overline{a_{k\ell}(x, \xi)} a_{k'\ell'}(x, \eta) \,\mathrm{d}x.</span> 此时由于相函数没有临界点（将 <span class="tex-math">\ell, \ell'</span> 取成使得在 <span class="tex-math">\overline{a_{k,\ell}(x, \xi)} a_{k',\ell'}(x, \eta)</span> 支集上 <span class="tex-math">|\xi - \eta| \ge 1</span>），由震荡积分估计，分部积分 <span class="tex-math">2d + 1</span> 次， <span class="tex-math tex-display">|K_{k,\ell,k',\ell'}(\xi, \eta)| \lesssim |\ell - \ell'|^{-2d-1}.</span> 而积分核关于 <span class="tex-math">\xi, \eta</span> 的支集有界，由 Schur test，<span class="tex-math">\|T_{k,\ell}^* T_{k',\ell'}\| \lesssim \langle \ell' - \ell \rangle^{-2d-1}</span>。对 <span class="tex-math">k</span> 也是同理。</p>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>此处 <span class="tex-math">\lesssim_{p,d}</span> 中的隐含常数亦线性依赖于 <span class="tex-math">B</span>，即 <span class="tex-math">\|(m\hat{f})^\vee\|_p \lesssim_{p,d} B\|f\|_p</span>。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn2"><p>严格来说，Hörmander 条件要求 <span class="tex-math">k = \lfloor d/2 \rfloor + 1</span>（即严格大于 <span class="tex-math">d/2</span> 的最小整数；当 <span class="tex-math">d</span> 为偶数时需取 <span class="tex-math">d/2 + 1</span>）。<a href="#fnref2" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn3"><p>原注笔误将“用上一部分 <span class="tex-math">\lesssim</span>”标在倒数第二行的等号处，此处已顺正至最后一步。<a href="#fnref3" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn4"><p>此处原件因折痕阴影略模糊，按上下文意为“与 <span class="tex-math">\psi_j</span> 支集无交/不相交”，故 <span class="tex-math">\widehat{P_j(P)} = 0</span>，从而 <span class="tex-math">S(P) = 0</span>。<a href="#fnref4" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn5"><p>原件此处笔误写作 <span class="tex-math">\|\varphi\|_{L^q}</span>。<a href="#fnref5" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn6"><p>下式第四行原件笔误写作 <span class="tex-math">P_j P_{j+\ell}(h_j)</span>，由上行展开 <span class="tex-math">\sum_{k \in \mathbb{Z}} P_k h_k</span> 仅 <span class="tex-math">k = j + \ell</span>（<span class="tex-math">\ell \in \{-1, 0, 1\}</span>）项与 <span class="tex-math">P_j</span> 支集相交，应为 <span class="tex-math">P_j P_{j+\ell}(h_{j+\ell})</span>。<a href="#fnref6" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn7"><p>原件此处笔误写作 <span class="tex-math">p' &lt; 2</span>，由 <span class="tex-math">2 &lt; q &lt; \infty</span> 应为 <span class="tex-math">q' &lt; 2</span>，与前文 <span class="tex-math">q &lt; 2</span> 情形的结论矛盾。<a href="#fnref7" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn8"><p>原件下式积分微元笔误写作 <span class="tex-math">\,\mathrm{d}y</span>，应为 <span class="tex-math">\,\mathrm{d}\eta</span>。<a href="#fnref8" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn9"><p>下式第一行第二项求和上限原件笔误写作 <span class="tex-math">2^{-\ell}</span>，由 <span class="tex-math">g_\ell = \sum_{-\ell \le j \le \ell} P_j f</span> 应为 <span class="tex-math">2^\ell</span>。<a href="#fnref9" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn10"><p>以下两个估计中，原件均将绝对值写在积分号外且略去核常数 <span class="tex-math">B</span>，现按 <span class="tex-math">|K(x-y)| \le B|x-y|^{-d}</span> 将绝对值移入积分号内并补出常数 <span class="tex-math">B</span>。<a href="#fnref10" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn11"><p>上式末项及下方条件中的 <span class="tex-math">\eta_M</span>，原件均笔误写作 <span class="tex-math">\eta_{M+1}</span>，由归纳关系 <span class="tex-math">\eta = \eta_1 + f_1 = \eta_2 + f_2 + f_1</span> 应为 <span class="tex-math">\eta_M</span>。<a href="#fnref11" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn12"><p>原件此处略去了 <span class="tex-math">f</span> 上的 Fourier 变换记号 <span class="tex-math">\widehat{\,\cdot\,}</span>。<a href="#fnref12" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn13"><p>原件此处写作 <span class="tex-math">\psi(x) = \varphi_0(2x) - \varphi_0(x)</span>，但要使下文 <span class="tex-math">\sum \psi_k = 1</span>（<span class="tex-math">x \neq 0</span>）且 <span class="tex-math">\varphi_0 + \sum_{k &gt; 0} \psi_k = 1</span>，应取 <span class="tex-math">\psi(x) = \varphi_0(x) - \varphi_0(2x)</span>（相应地，下文非齐次分解中的求和指标应为 <span class="tex-math">k &gt; 0</span>，原件此处写作 <span class="tex-math">k \ge 0</span>，而定理 5.3.2 中写作 <span class="tex-math">k &gt; 0</span>）。<a href="#fnref13" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn14"><p>原件此处笔误写作 <span class="tex-math">\psi_i \psi_j \neq 0</span>，由支集位置知应为 <span class="tex-math">\psi_i \psi_j = 0</span>。<a href="#fnref14" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn15"><p>原件下式第二项略去了 <span class="tex-math">f(\xi)</span> 上的 Fourier 变换记号 <span class="tex-math">\widehat{\,\cdot\,}</span>。<a href="#fnref15" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn16"><p>注：对一般 <span class="tex-math">1 &lt; p &lt; \infty</span>，<span class="tex-math">\dot{W}^{s,p}</span> 的 Littlewood–Paley 刻画应将 <span class="tex-math">\ell^2</span> 范数置于 <span class="tex-math">L^p</span> 内部，即 <span class="tex-math">\bigl\| \|2^{js} P_j f\|_{\ell^2} \bigr\|_{L^p}</span>；此处 <span class="tex-math">L^p</span> 在内、<span class="tex-math">\ell^2</span> 在外对应的实际上是齐次 Besov 空间 <span class="tex-math">\dot{B}^s_{p,2}</span> 范数。<a href="#fnref16" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn17"><p>下述第三式左端角标原件笔误写作 <span class="tex-math">P_K</span>，应为 <span class="tex-math">P_N</span>。<a href="#fnref17" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn18"><p>原件下式第一、二行中多重指标幂写作 <span class="tex-math">|x|^\alpha</span>，由 Fourier 变换性质 <span class="tex-math">\widehat{\partial^\alpha u}(\xi) = (\mathrm{i}\xi)^\alpha \widehat{u}(\xi)</span> 应为 <span class="tex-math">(\mathrm{i}\xi)^\alpha</span>（记作 <span class="tex-math">(\cdot)^\alpha</span>，取模后与 <span class="tex-math">\mathrm{i}^{|\alpha|}</span> 无关）；此处记 <span class="tex-math">\psi_\lambda(\xi) = \psi(\xi/\lambda)</span>。<a href="#fnref18" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn19"><p>下式略去了常数因子 <span class="tex-math">(2\pi)^{-d}</span>。<a href="#fnref19" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn20"><p>此处记 <span class="tex-math">R = 2^{k+1}</span>，下文末式对 <span class="tex-math">k</span> 取 <span class="tex-math">\ell^2</span> 范数时由离散 Young 卷积不等式（<span class="tex-math">\ell^1 * \ell^2 \to \ell^2</span>）即得。<a href="#fnref20" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn21"><p>原件此处笔误写作 <span class="tex-math">\min\{1, N^{-s}\}</span>（沿用了二进频率记号 <span class="tex-math">N = 2^k</span>），应为 <span class="tex-math">\min\{1, 2^{-ks}\}</span>。此外，该级数收敛要求 <span class="tex-math">0 &lt; \theta &lt; 1</span>；端点 <span class="tex-math">\theta = 1</span>（且 <span class="tex-math">q &lt; \infty</span>）为临界 Sobolev 嵌入，需另作论证。<a href="#fnref21" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn22"><p>原件此处手写紧凑，略去了 <span class="tex-math">W</span> 上方的齐次记号点，由定理 5.3.5 取 <span class="tex-math">\theta = 1</span> 及下文注记知此处应为齐次空间 <span class="tex-math">\dot{W}^{s,p}(\mathbb{R}^d)</span>。<a href="#fnref22" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn23"><p>下式第二行原件分母笔误写作 <span class="tex-math">q</span>，由 <span class="tex-math">L^p</span> 伸缩性质应为 <span class="tex-math">p</span>。<a href="#fnref23" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn24"><p>此处记号 <span class="tex-math">N := 2^k</span>。<a href="#fnref24" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn25"><p>准确地说，<span class="tex-math">P_k f(x_0)</span> 可表为 <span class="tex-math">P_k f</span> 与该速降函数乘积的积分（即卷积在 <span class="tex-math">x_0</span> 处的取值）。<a href="#fnref25" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn26"><p>下式原件在第二、三步漏写了与 <span class="tex-math">2^{-js}</span> 配对的权重 <span class="tex-math">2^{js}</span>（及平方后的 <span class="tex-math">2^{2js}</span>）：严格写法为 <span class="tex-math">2^{ks}\sum_{j \ge k-3}\|(P_j f)g\|_{L^2} \le \|g\|_{L^\infty}\sum_{j \ge k-3} 2^{(k-j)s}(2^{js}\|P_j f\|_{L^2})</span>，由 Cauchy–Schwarz 得其平方 <span class="tex-math">\lesssim_{s,d} \|g\|_{L^\infty}^2 \sum_{j \ge k-3} 2^{(k-j)s} \cdot 2^{2js}\|P_j f\|_{L^2}^2</span>，再对 <span class="tex-math">k</span> 求和并开方即得 <span class="tex-math">\lesssim_{s,d} \|f\|_{H^s}\|g\|_{L^\infty}</span>。<a href="#fnref26" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn27"><p>下式中 <span class="tex-math">(k')^s k^s</span> 为 <span class="tex-math">2^{k's} 2^{ks}</span> 之笔误（来自二进记号 <span class="tex-math">N = 2^k, M = 2^{k'}</span> 下的 <span class="tex-math">M^s N^s</span>）：由 Cauchy–Schwarz 有 <span class="tex-math">2^{2ks}\bigl(\sum_{k' \ge k} \|P_{k'} f\|_{L^2}\bigr)^2 \lesssim_s 2^{ks}\sum_{k' \ge k} 2^{k's}\|P_{k'} f\|_{L^2}^2</span>，再对 <span class="tex-math">k</span> 求和并开方即得 <span class="tex-math">\lesssim_s \|f\|_{H^s}</span>。<a href="#fnref27" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn28"><p>由 Bernstein 不等式，此处频率衰减因子应为 <span class="tex-math">2^{-k\ell}</span>（见下页末式），原件本页三处均笔误写作 <span class="tex-math">2^{-2k\ell}</span>。<a href="#fnref28" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn29"><p>此处原件将乘积项数 <span class="tex-math">r</span> 与总导数阶数 <span class="tex-math">\ell</span> 混写：应对前 <span class="tex-math">r - 1</span> 个因子（<span class="tex-math">1 \le i \le r - 1</span>）取 <span class="tex-math">L^\infty</span> 估计 <span class="tex-math">\lesssim 2^{k_i \ell_i}\|f\|_{L^\infty}</span>，对第 <span class="tex-math">r</span> 个因子（<span class="tex-math">i = r</span>）取 <span class="tex-math">L^2</span> 估计 <span class="tex-math">\lesssim 2^{k_r \ell_r}\|\widetilde{P}_{k_r} f\|_{L^2}</span>。下两行指标范围严格应为 <span class="tex-math">0 \le k_1 \le \dots \le k_r &lt; k</span>（并对 <span class="tex-math">k_1, \dots, k_r</span> 求和），且 <span class="tex-math">\|\widetilde{P}_{k_r} f\|_{L^2}</span> 上方的平方系笔误，应为一次方；最终两边同乘 <span class="tex-math">2^{ks}</span> 并利用 <span class="tex-math">\ell &gt; s</span> 的 Schur 检验即得 <span class="tex-math">\|f\|_{H^s}</span> 界。<a href="#fnref29" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn30"><p>一般情形由各子空间 <span class="tex-math">\overline{\operatorname{Im}(T_j^*)}</span> 两两正交及 Bessel 不等式有 <span class="tex-math">\sum_j \|f_j\|_{\mathcal{H}}^2 \le \|f\|_{\mathcal{H}}^2</span>，故最后一步一般为 <span class="tex-math">\le M^2 \|f\|_{\mathcal{H}}^2</span>。<a href="#fnref30" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn31"><p>下式第二行原件笔误写作 <span class="tex-math">\overline{K_j}(x)</span>，为与前项 <span class="tex-math">\overline{K_j}(y - x)</span> 应用中值定理，应为 <span class="tex-math">\overline{K_j}(-x)</span>。<a href="#fnref31" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn32"><p>原件此处由 Fatou 引理所得右端漏写积分号 <span class="tex-math">\int</span>。<a href="#fnref32" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn33"><p>由 Plancherel 定理，将原算子定义中的 <span class="tex-math">\hat{f}(\xi)</span> 替换为 <span class="tex-math">f(\xi)</span> 不改变其 <span class="tex-math">L^2 \to L^2</span> 有界性。<a href="#fnref33" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn34"><p>原件此处笔误写作 <span class="tex-math">\|T\|_{p \to p'}</span>，由 (i)、(ii) 经 Riesz–Thorin 插值应为 <span class="tex-math">\|T\|_{p \to p} \le A^{1/p} B^{1/p'}</span>。<a href="#fnref34" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn35"><p>即对 Claim 右端开方后满足 Cotlar 引理的绝对可和条件：<span class="tex-math">\sum_{k,\ell \in \mathbb{Z}^d} \langle k \rangle^{-d-1/2} \langle \ell \rangle^{-d-1/2} &lt; \infty</span>。<a href="#fnref35" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
