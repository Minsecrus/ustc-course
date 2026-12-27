---
pageClass: material-page
title: "调和分析第 6 讲　T1 定理及其应用"
---

# 调和分析第 6 讲　T1 定理及其应用

<div class="exam-links">

[全部资料](/materials/) · [调和分析](/math/harmonic-analysis/) · [下载 PDF（262 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/notes/pdf/ha-6.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/notes/ha-6.tex)

</div>

> **课程笔记**　奇异积分算子的判别方法、Lipschitz 曲线上的柯西积分与 Tb 定理。 据 zhangjy9610.me 收录的 USTC 学习资料排印。

<div class="exam-body" v-pre>
<h2 class="unnumbered" id="t1-定理及其应用">§6　<span class="tex-math">T1</span> 定理及其应用</h2>
</div>

### §6.1　卡尔松测度（Carleson）

<div class="exam-body" v-pre>
<p><strong>定义</strong><span class="tex-math">\mathbb{R}_+^{d+1}</span> 上的正测度 <span class="tex-math">\nu</span> 称作 <strong>Carleson 测度</strong>，若 <span class="tex-math">\forall</span> 方体 <span class="tex-math">Q \subseteq \mathbb{R}^d</span>， <span class="tex-math tex-display">\nu\bigl(Q \times (0, \ell(Q))\bigr) \le C |Q|,</span> 最佳常数 <span class="tex-math">C</span> 记作 <span class="tex-math">\|\nu\|</span>，称作 <span class="tex-math">\nu</span> 的 Carleson 常数。</p>
<p>例如，<span class="tex-math">\mathbb{R}_+^2</span> 上的 <span class="tex-math">\,\mathrm{d}r \,\mathrm{d}\theta</span> 为 Carleson 测度。</p>
<p>实际上，Carleson 测度定义中所涉及的不等式，对一般的可测集也有类似结果。具体，我们有：</p>
<p><strong>命题 6.1.1</strong>设 <span class="tex-math">\nu</span> 为 <span class="tex-math">\mathbb{R}_+^{1+d}</span> 中的 Carleson 测度，<span class="tex-math">E \subset \mathbb{R}^d</span> 为开集，定义 <span class="tex-math tex-display">\widehat{E} = \bigl\{(x, t) \in \mathbb{R}_+^{d+1} \;\big|\; B(x, t) \subseteq E\bigr\},</span> 则 <span class="tex-math">\nu(\widehat{E}) \le C \|\nu\| \mathcal{L}^d(E)</span>。</p>
<p><strong>证明：</strong> 对 <span class="tex-math">\chi_E</span> 作水平为 <span class="tex-math">1/2</span> 的 Calderón–Zygmund 分解，则得到一列不交的二进方体 <span class="tex-math">\{Q_j\}</span>，s.t. <span class="tex-math">E \subseteq \bigcup_j Q_j</span>， <span class="tex-math tex-display">\mathcal{L}^d(E) \le \sum_j |Q_j| \le 2 \mathcal{L}^d(E).</span> 设 <span class="tex-math">(x, t) \in \widehat{E}</span>，则 <span class="tex-math">\exists\, j</span>，<span class="tex-math">x \in Q_j</span>。记 <span class="tex-math">\widetilde{Q}_j = 2 Q_j</span>，则 <span class="tex-math">\widetilde{Q}_j \cap E^c \neq \emptyset</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/ha-6-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>因此，由 <span class="tex-math">B(x, t) \subseteq E</span> 知， <span class="tex-math tex-display">t &lt; \sqrt{d}\,\ell(\widetilde{Q}_j) = 2\sqrt{d}\,\ell(Q_j),</span> <span class="tex-math tex-display">\Longrightarrow\quad \widehat{E} \subseteq \bigcup_j Q_j \times \bigl(0, 2\sqrt{d}\,\ell(Q_j)\bigr).</span> 从而 <span class="tex-math tex-display">\begin{align*}
  \nu(\widehat{E})
  &amp;\le \sum_j \nu\Bigl(Q_j \times \bigl(0, 2\sqrt{d}\,\ell(Q_j)\bigr)\Bigr) \\
  &amp;\le \|\nu\| (2\sqrt{d})^d \sum_j \mathcal{L}^d(Q_j) \\
  &amp;\le \|\nu\| \cdot 2(2\sqrt{d})^d \mathcal{L}^d(E).
\end{align*}</span></p>
<p><strong>注</strong>该命题的逆也是对的。</p>
<p>下面给出 Carleson 测度的两种刻画：</p>
<p><strong>1.</strong><span class="tex-math">\nu</span> 为 <span class="tex-math">\mathbb{R}_+^{1+d}</span> 的 Carleson 测度 <span class="tex-math">\Longleftrightarrow</span> Poisson 积分算子为 <span class="tex-math">L^p(\mathbb{R}^d, \mathcal{L}^d) \to L^p(\mathbb{R}_+^{d+1}, \nu)</span> 的有界算子。</p>
<p><strong>命题 6.1.2</strong>设 <span class="tex-math">\phi</span> 有界、可积、正值、径向递减，对 <span class="tex-math">t &gt; 0</span> 令 <span class="tex-math">\phi_t(x) = t^{-d}\phi\!\left(\dfrac{x}{t}\right)</span>。则 <span class="tex-math">\nu</span> 为 Carleson 测度 <span class="tex-math">\Longleftrightarrow</span> <span class="tex-math">\forall\, 1 &lt; p &lt; \infty</span>， <span class="tex-math tex-display">\int_{\mathbb{R}_+^{1+d}} |\phi_t * f(x)|^p \,\mathrm{d}\nu(x, t) \le C \int_{\mathbb{R}^d} |f(x)|^p \,\mathrm{d}x, \qquad C \approx \|\nu\|.</span></p>
<p><strong>证明：</strong> <span class="tex-math">\Longrightarrow)</span>：若 <span class="tex-math">\nu</span> 为 Carleson 测度，令 <span class="tex-math tex-display">M_\phi f(x) = \sup\bigl\{|\phi_t * f(y)| : |x - y| &lt; t\bigr\}.</span> 由 <span class="tex-math">\phi</span> 的条件知，<span class="tex-math">M_\phi f(x) \le C M f(x)</span>。从而 <span class="tex-math tex-display">\int_{\mathbb{R}_+^{1+d}} |\phi_t * f(x)|^p \,\mathrm{d}\nu(x, t)
  = p \int_0^\infty \lambda^{p-1} \nu\bigl\{(x, t) \;\big|\; |\phi_t * f(x)| &gt; \lambda\bigr\} \,\mathrm{d}\lambda.</span> 令 <span class="tex-math">E_\lambda = \bigl\{x \in \mathbb{R}^d \;\big|\; M_\phi f(x) &gt; \lambda\bigr\}</span>，则 <span class="tex-math">\bigl\{(x, t) \;\big|\; |\phi_t * f(x)| &gt; \lambda\bigr\} \subseteq \widehat{E}_\lambda</span>。故由命题 6.1.1， <span class="tex-math tex-display">\begin{align*}
  \text{上式}
  &amp;\le p \int_0^\infty \lambda^{p-1} \cdot C \|\nu\| \mathcal{L}^d(E_\lambda) \,\mathrm{d}\lambda \\
  &amp;= C \|\nu\| \int_{\mathbb{R}^d} M_\phi f(x)^p \,\mathrm{d}x \\
  &amp;\le C \|\nu\| \int_{\mathbb{R}^d} |f(x)|^p \,\mathrm{d}x.
\end{align*}</span></p>
<p><span class="tex-math">\Longleftarrow)</span>：设 <span class="tex-math">B \subseteq \mathbb{R}^d</span> 是中心 <span class="tex-math">x_0</span>、半径 <span class="tex-math">r</span> 的球。设 <span class="tex-math">(x, t) \in \widehat{B}</span>（i.e. <span class="tex-math">B(x, t) \subseteq B</span>）。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/ha-6-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p>则 <span class="tex-math tex-display">|\phi_t * \chi_B(x)|
  = \int_{B(x_0, r)} \phi_t(x - y) \,\mathrm{d}y
  \ge \int_{B(0, t)} \phi_t(y) \,\mathrm{d}y
  = \int_{B(0, 1)} \phi(y) \,\mathrm{d}y = A.</span> 于是 <span class="tex-math tex-display">\nu(\widehat{B})
  \le \frac{1}{A^p} \int_{\mathbb{R}_+^{d+1}} |\phi_t * \chi_B(x)|^p \,\mathrm{d}\nu(x, t)
  \lesssim C \mathcal{L}^d(B).</span> 由命题 6.1.1 的注知，结论成立。</p>
<p><strong>2.Carleson 测度的 <span class="tex-math">\mathrm{BMO}</span> 刻画</strong></p>
<p><strong>命题 6.1.3</strong>设 <span class="tex-math">b \in \mathrm{BMO}</span>，<span class="tex-math">\psi \in \mathcal{S}</span>，<span class="tex-math">\displaystyle\int \psi = 0</span>。则 <span class="tex-math tex-display">\,\mathrm{d}\nu := |b * \psi_t(x)|^2 \frac{\,\mathrm{d}x \,\mathrm{d}t}{t}</span> 是 Carleson 测度，且 <span class="tex-math">\|\nu\| \lesssim \|b\|_{\mathrm{BMO}}^2</span>。</p>
<p><strong>推论 6.1.1</strong>设 <span class="tex-math">\phi, \psi</span> 如上，<span class="tex-math">b \in \mathrm{BMO}</span>，则 <span class="tex-math tex-display">\int_{\mathbb{R}^d} \int_0^\infty |\phi_t * f(x)|^p |\psi_t * b(x)|^2 \frac{\,\mathrm{d}x \,\mathrm{d}t}{t}
  \lesssim \|b\|_{\mathrm{BMO}}^2 \int_{\mathbb{R}^d} |f(x)|^p \,\mathrm{d}x.</span></p>
<p>下面证明命题 6.1.3。</p>
<p><strong>证明：</strong> 任固定一个 <span class="tex-math">\mathbb{R}^d</span> 中的方体 <span class="tex-math">Q</span>，不妨设 <span class="tex-math">Q</span> 中心在原点（因 <span class="tex-math">\mathrm{BMO}</span> 函数平移之后仍为 <span class="tex-math">\mathrm{BMO}</span> 函数）。令 <span class="tex-math">Q^* = 2\sqrt{d}\, Q</span>，<span class="tex-math">b_{Q^*} = \fint_{Q^*} b</span>。则<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a> <span class="tex-math tex-display">\begin{align*}
  \nu\bigl(Q \times (0, \ell(Q))\bigr)
  &amp;= \int_Q \int_0^{\ell(Q)} |b * \psi_t(x)|^2 \frac{\,\mathrm{d}x \,\mathrm{d}t}{t} \\
  &amp;\le 2 \int_Q \int_0^{\ell(Q)} \bigl|(b - b_{Q^*})\chi_{Q^*} * \psi_t(x)\bigr|^2 \frac{\,\mathrm{d}x \,\mathrm{d}t}{t} \\
  &amp;\quad + 2 \int_Q \int_0^{\ell(Q)} \bigl|(b - b_{Q^*})\chi_{(Q^*)^c} * \psi_t(x)\bigr|^2 \frac{\,\mathrm{d}x \,\mathrm{d}t}{t} \\
  &amp;= I_1 + I_2.
\end{align*}</span> 对 <span class="tex-math">I_1</span>，有 <span class="tex-math tex-display">I_1 \le 2 \int_{\mathbb{R}^d} \int_0^\infty \bigl|\bigl((b - b_{Q^*})\chi_{Q^*}\bigr)^{\wedge}(\xi)\bigr|^2 |\hat{\psi}(t\xi)|^2 \frac{\,\mathrm{d}\xi \,\mathrm{d}t}{t}.</span> 由于 <span class="tex-math">\hat{\psi}(0) = \int \psi = 0</span>，有 <span class="tex-math">|\hat{\psi}(t\xi)| \le C \min\bigl\{|t\xi|,\, |t\xi|^{-1}\bigr\}</span>，故 <span class="tex-math tex-display">\int_0^\infty |\hat{\psi}(t\xi)|^2 \frac{\,\mathrm{d}t}{t}
  \lesssim \int_0^{1/|\xi|} |t\xi|^2 \frac{\,\mathrm{d}t}{t}
  + \int_{1/|\xi|}^\infty |t\xi|^{-2} \frac{\,\mathrm{d}t}{t}
  \lesssim 1.</span> 因此 <span class="tex-math tex-display">I_1 \lesssim \int_{Q^*} |b - b_{Q^*}|^2 \lesssim |Q| \cdot \|b\|_{\mathrm{BMO}}^2.</span></p>
<p>设 <span class="tex-math">Q_k^* = 2^k Q^*</span> 是中心在原点的方体（相当于把方体外一圈一圈地分层），则 <span class="tex-math tex-display">I_2 \le 2 \int_Q \int_0^{\ell(Q)} \left| \sum_{k=0}^\infty \int_{Q_{k+1}^* \setminus Q_k^*} \bigl(b(y) - b_{Q^*}\bigr) \psi_t(x - y) \,\mathrm{d}y \right|^2 \frac{\,\mathrm{d}x \,\mathrm{d}t}{t}.</span> 因 <span class="tex-math">x \in Q</span>，若 <span class="tex-math">y \notin Q_k^*</span>，则 <span class="tex-math">|x - y| \ge 2^{k-1}\ell(Q)</span>。因为 <span class="tex-math">\psi \in \mathcal{S}</span>，故 <span class="tex-math tex-display">|\psi_t(x - y)| \lesssim t^{-d} \bigl(t^{-1} 2^k \ell(Q)\bigr)^{-d-1}.</span> 代入 <span class="tex-math">I_2</span> 有<a href="#fn2" class="footnote-ref" id="fnref2" role="doc-noteref"><sup>2</sup></a> <span class="tex-math tex-display">\begin{align*}
  I_2
  &amp;\lesssim \int_Q \int_0^{\ell(Q)} \left( \sum_{k=0}^\infty \frac{t}{2^k \ell(Q)} \|b\|_{\mathrm{BMO}} \right)^2 \frac{\,\mathrm{d}x \,\mathrm{d}t}{t} \\
  &amp;\lesssim |Q| \cdot \|b\|_{\mathrm{BMO}}^2.
\end{align*}</span></p>
<p><strong>注</strong>命题 6.1.3 的逆也对，即：<span class="tex-math">\psi, \nu</span> 如上，若 <span class="tex-math">\nu</span> 为 Carleson 测度，则 <span class="tex-math">b \in \mathrm{BMO}</span>。证明见 Stein《调和分析》Ch. 4。</p>
<p>接下来可以叙述 <span class="tex-math">T1</span> 定理。</p>
<h3 class="unnumbered" id="t1-定理及其应用-1">§6.2　<span class="tex-math">T1</span> 定理及其应用</h3>
<p><span class="tex-math">T1</span> 定理实际上讲的是非卷积型奇异积分算子的 <span class="tex-math">L^2</span> 有界性（进而容易得到 <span class="tex-math">L^p</span> 有界）。具体地，设函数 <span class="tex-math">K \colon \mathbb{R}^d \times \mathbb{R}^d \setminus \Delta \to \mathbb{C}</span>（<span class="tex-math">\Delta</span> 为 <span class="tex-math">\mathbb{R}^d \times \mathbb{R}^d</span> 的对角线）满足：</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p><span class="tex-math">|K(x, y)| \lesssim \dfrac{1}{|x - y|^d}</span>；</p>
<p><span class="tex-math">\exists\, \delta &gt; 0</span> s.t.</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p><span class="tex-math">|K(x, y) - K(x, z)| \lesssim \dfrac{|y - z|^\delta}{|x - y|^{d + \delta}}</span>，if <span class="tex-math">|x - y| &gt; 2|y - z|</span>；</p>
</dd>
<dt><span>③</span></dt>
<dd>
<p><span class="tex-math">|K(x, y) - K(w, y)| \lesssim \dfrac{|x - w|^\delta}{|x - y|^{d + \delta}}</span>，if <span class="tex-math">|x - y| &gt; 2|x - w|</span>。</p>
</dd>
</dl>
<p>称这样的 <span class="tex-math">K</span> 为<strong>标准核</strong>（standard kernel）。</p>
<p>由 ①–③ 知，<span class="tex-math">K</span> 满足： <span class="tex-math tex-display">\begin{align*}
  \text{\textcircled{2}}':\qquad &amp;\int_{|x - y| &gt; 2|y - z|} |K(x, y) - K(x, z)| \,\mathrm{d}x \lesssim 1, \\
  \text{\textcircled{3}}':\qquad &amp;\int_{|x - y| &gt; 2|x - w|} |K(x, y) - K(w, y)| \,\mathrm{d}y \lesssim 1.
\end{align*}</span></p>
<p>类似于 C–Z 奇异积分 <span class="tex-math">L^p</span> 有界性的证明，我们有如下结论：</p>
<p><strong>定理 6.2.1</strong>设 <span class="tex-math">T \colon L^2 \to L^2</span> 有界，<span class="tex-math">K \colon \mathbb{R}^d \times \mathbb{R}^d \setminus \Delta \to \mathbb{C}</span> 满足：<span class="tex-math">\forall</span> 紧支 <span class="tex-math">L^2</span> 函数 <span class="tex-math">f</span>， <span class="tex-math tex-display">Tf(x) = \int_{\mathbb{R}^d} K(x, y) f(y) \,\mathrm{d}y, \qquad x \notin \operatorname{spt} f.</span> 若 <span class="tex-math">T</span> 满足 ②<span class="tex-math">'</span>、③<span class="tex-math">'</span>，则 <span class="tex-math">T</span> 弱 <span class="tex-math">(1, 1)</span>，强 <span class="tex-math">(p, p)</span>，<span class="tex-math">1 &lt; p &lt; \infty</span>。 <span class="tex-math">\square</span></p>
<p>现定义关于 <span class="tex-math">K</span> 的奇异积分核算子 <span class="tex-math">T</span>：<span class="tex-math">\forall\, f, g \in \mathcal{S}(\mathbb{R}^d)</span> 且 <span class="tex-math">\operatorname{spt} f, \operatorname{spt} g</span> 紧且不交，有<a href="#fn3" class="footnote-ref" id="fnref3" role="doc-noteref"><sup>3</sup></a> <span class="tex-math tex-display">\begin{equation}
  \langle Tf, g \rangle = \int_{\mathbb{R}^d} \int_{\mathbb{R}^d} K(x, y) f(y) g(x) \,\mathrm{d}x \,\mathrm{d}y. \tag{$*$}
\end{equation}</span> 则 <span class="tex-math">T^*</span> 对应的积分核 <span class="tex-math">\widetilde{K}(x, y) = K(y, x)</span>。</p>
<p>注意到，若 <span class="tex-math">T \colon L^2 \to L^2</span> 有界，则对 <span class="tex-math">f \in L^\infty</span>，我们可以定义 <span class="tex-math">Tf \in \mathrm{BMO}</span>。但现在问题是，我们事先并不知 <span class="tex-math">T</span> 是 <span class="tex-math">L^2</span> 有界的。作为替代，我们可以对 <span class="tex-math">f \in C_b^\infty</span> 函数先定义 <span class="tex-math">Tf</span>，<span class="tex-math">Tf \in C_c^\infty</span> 且积分平均为 <span class="tex-math">0</span><a href="#fn4" class="footnote-ref" id="fnref4" role="doc-noteref"><sup>4</sup></a>。</p>
<p>现固定 <span class="tex-math">g \in C_{c,0}^\infty</span>，<span class="tex-math">\operatorname{spt} g \subseteq B(0, R)</span>，<span class="tex-math">f \in L^\infty \cap C^\infty</span>。固定 <span class="tex-math">\psi_1, \psi_2 \in C^\infty(\mathbb{R}^d)</span>，<span class="tex-math">\operatorname{spt} \psi_1 \subseteq B(0, 3R)</span>，<span class="tex-math">\psi_1 = 1</span> in <span class="tex-math">B(0, 2R)</span>，<span class="tex-math">\psi_1 + \psi_2 = 1</span>。则 <span class="tex-math">f\psi_1 \in \mathcal{S}(\mathbb{R}^d)</span>，<span class="tex-math">\langle T(f\psi_1), g \rangle</span> 是可以定义的。</p>
<p>若 <span class="tex-math">f</span> 紧支，则由 <span class="tex-math">(*)</span> 知 <span class="tex-math tex-display">\langle T(f\psi_2), g \rangle = \int_{\mathbb{R}^d} \int_{\mathbb{R}^d} K(x, y) f(y) \psi_2(y) g(x) \,\mathrm{d}x \,\mathrm{d}y.</span> 但对一般的 <span class="tex-math">f</span>，并不一定紧支，此时我们定义 <span class="tex-math">\langle T(f\psi_2), g \rangle</span> 为 <span class="tex-math tex-display">\int_{\mathbb{R}^d} \int_{\mathbb{R}^d} \bigl(K(x, y) - K(0, y)\bigr) f(y) \psi_2(y) g(x) \,\mathrm{d}x \,\mathrm{d}y</span> （由于 <span class="tex-math">\int g = 0</span> 知，当 <span class="tex-math">f</span> 紧支时，以上两式契合）。</p>
<p>上面这个积分对 <span class="tex-math">f \in C_b^\infty</span> 也是有意义的，因为 <span class="tex-math">\psi_2</span> 的支集远离原点，从而 <span class="tex-math tex-display">|K(x, y) - K(0, y)| \lesssim \frac{|x|^\delta}{|y|^{d + \delta}},</span> 可积。</p>
<p>所以，现在我们可以定义 <span class="tex-math">Tf</span> 如下： <span class="tex-math tex-display">\begin{equation}
  \langle Tf, g \rangle = \langle T(f\psi_1), g \rangle + \langle T(f\psi_2), g \rangle. \tag{$\#$}
\end{equation}</span> 由于 <span class="tex-math">\int g = 0</span>，所以上式与 <span class="tex-math">\psi_1, \psi_2</span> 选取无关。</p>
<p>下面我们利用 <span class="tex-math">(\#)</span> 式定义 <span class="tex-math">T1</span> 和 <span class="tex-math">T^* 1</span>。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>给定 <span class="tex-math">f \in C^\infty \cap L^\infty</span>，我们称 <span class="tex-math">Tf \in \mathrm{BMO}</span> 是指 <span class="tex-math">\exists\, b \in \mathrm{BMO}</span> s.t. <span class="tex-math">\forall\, g \in C_{c,0}^\infty</span>，<span class="tex-math">\langle Tf, g \rangle = \langle b, g \rangle</span>。又由 <span class="tex-math">C_{c,0}^\infty</span> 在 <span class="tex-math">H^1</span> 中稠密，以及 <span class="tex-math">H^1</span>–<span class="tex-math">\mathrm{BMO}</span> duality，我们知，这等价于 <span class="tex-math">|\langle Tf, g \rangle| \le C \|g\|_{H^1}</span>。</p>
</dd>
</dl>
<p>为了陈述 <span class="tex-math">T1</span> 定理，我们还需要引入一个定义。</p>
<p><strong>定义</strong>称算子 <span class="tex-math">T</span> 具有“弱有界”（<span class="tex-math">\mathrm{WBP}</span>），若对 <span class="tex-math">C_c^\infty(\mathbb{R}^d)</span> 中的任一有界集 <span class="tex-math">B</span>，<span class="tex-math">\exists\, C_B &gt; 0</span>，s.t. <span class="tex-math">\forall\, \phi_1, \phi_2 \in B</span>，<span class="tex-math">x \in \mathbb{R}^d</span>，<span class="tex-math">R &gt; 0</span>，有 <span class="tex-math tex-display">\bigl|\langle T \phi_1^{x, R},\, \phi_2^{x, R} \rangle\bigr| \le C_B R^d,</span> 其中 <span class="tex-math">\phi_i^{x, R}(y) := \phi_i\!\left(\dfrac{y - x}{R}\right)</span>。</p>
<p>即：若算子 <span class="tex-math">T</span> 是 <span class="tex-math">L^p</span> 有界，则 <span class="tex-math">T \in \mathrm{WBP}</span>。</p>
<p>现给定一个斜对称标准核 <span class="tex-math">K</span>（i.e. <span class="tex-math">K(x, y) = -K(y, x)</span>），则我们可以定义 <span class="tex-math tex-display">\begin{equation}
\begin{aligned}
  \langle Tf, g \rangle
  &amp;= \lim_{\varepsilon\to 0} \int_{|x - y| \ge \varepsilon} K(x, y) f(y) g(x) \,\mathrm{d}y \,\mathrm{d}x \\[4pt]
  &amp;\xlongequal{K\text{ 斜对称}} \frac{1}{2} \int_{\mathbb{R}^d} \int_{\mathbb{R}^d} K(x, y) \bigl(f(y) g(x) - f(x) g(y)\bigr) \,\mathrm{d}y \,\mathrm{d}x.
\end{aligned} \tag{$**$}
\end{equation}</span> 易证，该积分绝对收敛（插项 <span class="tex-math">f(y)g(y)</span>，中值定理）。</p>
<p><span class="tex-math">(**)</span> 是 <span class="tex-math">\mathrm{WBP}</span> 的。实际上，只用注意 <span class="tex-math tex-display">\langle T \phi_1^{z, R},\, \phi_2^{z, R} \rangle = R^d \langle T_{z, R}\phi_1,\, \phi_2 \rangle,</span> 其中 <span class="tex-math">T_{z, R}</span> 是 <span class="tex-math">(**)</span> 中的 <span class="tex-math">T</span> 将积分核换成 <span class="tex-math">R^d K(Rx + z,\, Ry + z)</span> 所对应的算子，它也是标准核。</p>
<p>现在可以叙述 <span class="tex-math">T1</span> 定理：</p>
<p><strong>定理 6.2.2</strong>设 <span class="tex-math">T \colon \mathcal{S}(\mathbb{R}^d) \to \mathcal{S}'(\mathbb{R}^d)</span> 是对应标准核 <span class="tex-math">K</span> 的奇异积分算子，它能延拓为 <span class="tex-math">L^2 \to L^2</span> 的有界算子 <span class="tex-math">\Longleftrightarrow</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">T1 \in \mathrm{BMO}</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">T^* 1 \in \mathrm{BMO}</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">T \in \mathrm{WBP}</span>。</p>
</dd>
</dl>
<p><strong>注</strong>(1)、(2) 是必要的，这由奇异积分 <span class="tex-math">L^\infty \to \mathrm{BMO}</span> 有界性即可得出。</p>
<p>(3) 的必要性：考虑 <span class="tex-math">d = 1</span> 的微分算子 <span class="tex-math">\partial \colon \mathcal{S}(\mathbb{R}) \to \mathcal{S}'(\mathbb{R})</span>，与 kernel <span class="tex-math">0</span> 对应，但 <span class="tex-math">\partial</span> 不可能为 <span class="tex-math">L^2 \to L^2</span> 有界算子，这是因为 <span class="tex-math">\partial</span> 不满足 <span class="tex-math">\mathrm{WBP}</span>。</p>
<p><strong>推论 6.2.1</strong>设 <span class="tex-math">K</span> 为标准核（standard kernel）且斜对称，<span class="tex-math">T</span> 如 <span class="tex-math">(**)</span> 所述，则 <span class="tex-math">T</span> 是 <span class="tex-math">L^2</span> 有界的 <span class="tex-math">\Longleftrightarrow T1 \in \mathrm{BMO}</span>。 <span class="tex-math">\square</span></p>
<p>现在证明 <span class="tex-math">T1</span> 定理：</p>
<p><strong>Proof：Step 1：</strong>若 <span class="tex-math">T1 = T^* 1 = 0</span>，<span class="tex-math">T\ \mathrm{WBP}</span>。</p>
<p>我们要设法构造一列算子 <span class="tex-math">R_N</span>，每个 <span class="tex-math">R_N</span> 均是有限和的形式。</p>
<p>要求：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">R_N \to T</span> in some sense；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>能对 <span class="tex-math">\{R_N\}</span> 用 Cotlar 引理（取 <span class="tex-math">\mathcal{H} = L^2</span>）。</p>
</dd>
</dl>
<p>(1) 构造 Cotlar 引理条件。</p>
<p>现固定一个径向函数 <span class="tex-math">\phi \in \mathcal{S}(\mathbb{R}^d)</span>：<span class="tex-math">\operatorname{Spt}\phi \subseteq B(0,1)</span>，<span class="tex-math">\int \phi = 1</span>，<span class="tex-math">\phi_j(x) = 2^{-jd}\phi\!\left(\frac{x}{2^j}\right)</span>。 <span class="tex-math tex-display">S_j f := \phi_j * f, \qquad \Delta_j = S_j - S_{j-1}.</span> 则我们形式上有 <span class="tex-math">T = \sum_{j=-\infty}^{+\infty} (S_j T \Delta_j + \Delta_j T S_j - \Delta_j T \Delta_j)</span>。具体而言，是：</p>
<p><strong>Lemma 6.2.1</strong>令 <span class="tex-math">R_N = \sum_{j=-N}^{N} (S_j T \Delta_j + \Delta_j T S_j - \Delta_j T \Delta_j)</span>，则 <span class="tex-math">\forall\, f, g \in C_c^\infty(\mathbb{R}^d)</span>，<span class="tex-math">\langle R_N f, g \rangle \to \langle Tf, g \rangle</span>。<a href="#fn5" class="footnote-ref" id="fnref5" role="doc-noteref"><sup>5</sup></a></p>
<p>Lemma 6.2.1 表明，证明 <span class="tex-math">T\colon L^2 \to L^2</span> 有界，只用证 <span class="tex-math">\{R_N\}</span> 是 <span class="tex-math">L^2 \to L^2</span> 一致有界的。这样的话，对 <span class="tex-math">\{R_N\}</span> 用 Cotlar 引理即可。<span class="tex-math">R_N</span> 的每个求和项中有三项，我们只对 <span class="tex-math">T_j = S_j T \Delta_j</span> 作估计，余下两项的估计是类似的。</p>
<p><strong>Lemma 6.2.1 的证明：</strong> 将 <span class="tex-math">\Delta_j = S_j - S_{j-1}</span> 代入，知 <span class="tex-math tex-display">\begin{align*}
  R_N
  &amp;= \sum_{j=-N}^{N} \Big( S_j T (S_j - S_{j-1}) + (S_j - S_{j-1}) T S_j - (S_j - S_{j-1}) T (S_j - S_{j-1}) \Big) \\
  &amp;= S_N T S_N - \cancel{S_N T S_{N-1}} + \cancel{S_N T S_N} - \cancel{S_{N-1} T S_N} \\
  &amp;\quad - \cancel{S_N T S_N} + \cancel{S_N T S_{N-1}} + \cancel{S_{N-1} T S_N} - \cancel{S_{N-1} T S_{N-1}} + \cdots \\
  &amp;= S_N T S_N - S_{-N-1} T S_{-N-1},
\end{align*}</span> （原件于 <span class="tex-math">-\cancel{S_{N-1} T S_{N-1}}</span> 旁注【原件此处模糊】，表示该项与后续项裂项相消）。</p>
<p>由于 <span class="tex-math">S_{-N-1} f \to f</span> in <span class="tex-math">\mathcal{S}(\mathbb{R}^d)</span>，以及 <span class="tex-math">T\colon \mathcal{S} \to \mathcal{S}'</span> 连续，知 <span class="tex-math tex-display">\langle S_{-N-1} T S_{-N-1} f, g \rangle \to \langle Tf, g \rangle \quad \text{as } N \to \infty.</span> 故只用证 <span class="tex-math">\langle S_N T S_N f, g \rangle \to 0</span> as <span class="tex-math">N \to +\infty</span><a href="#fn6" class="footnote-ref" id="fnref6" role="doc-noteref"><sup>6</sup></a>，这会用到 <span class="tex-math">T</span> 是 <span class="tex-math">\mathrm{WBP}</span> 的。</p>
<p>对 <span class="tex-math">N \ge 1</span>，定义函数 <span class="tex-math">f_N(x) = 2^{dN}\big(\phi * f(2^N \cdot)\big)(x)</span>。则 <span class="tex-math">\{f_N\}</span> 是 <span class="tex-math">C_c^\infty(\mathbb{R}^d)</span> 中的有界集（<span class="tex-math">\|\partial^\alpha f_N\|_{L^\infty} \lesssim \|f\|_{L^1}\|\partial^\alpha \phi\|_{L^\infty}</span> 有一致上界，且 <span class="tex-math">\{f_N\}</span> 支于一个固定紧集中）。</p>
<p>类似对 <span class="tex-math">g</span> 定义 <span class="tex-math">g_N</span>，则由 <span class="tex-math">\mathrm{WBP}</span> 性质： <span class="tex-math tex-display">\big|\langle T f_N(2^{-N}\cdot),\, g_N(2^{-N}\cdot) \rangle\big| \lesssim 2^{dN}.</span> 而<a href="#fn7" class="footnote-ref" id="fnref7" role="doc-noteref"><sup>7</sup></a> <span class="tex-math tex-display">\begin{align*}
  f_N(2^{-N} x) &amp;= 2^{dN}\big(\phi * f(2^N \cdot)\big)(2^{-N} x) = 2^{dN} S_N f(x), \\
  g_N(2^{-N} x) &amp;= 2^{dN} S_N g(x),
\end{align*}</span> 所以 <span class="tex-math">|\langle T S_N f, S_N g \rangle| \lesssim 2^{-dN}</span>，令 <span class="tex-math">N \to \infty</span> 即可。</p>
<p>(2) 对 <span class="tex-math">T_j = S_j T \Delta_j</span> 的积分核进行估计。</p>
<p>令 <span class="tex-math">\psi = \phi - \phi_1</span>，<a href="#fn8" class="footnote-ref" id="fnref8" role="doc-noteref"><sup>8</sup></a> <span class="tex-math tex-display">\phi_j^x(u) = 2^{-jd}\phi\!\left(\frac{x - u}{2^j}\right), \qquad \psi_j^y(u) = 2^{-jd}\psi\!\left(\frac{u - y}{2^j}\right).</span> 则 <span class="tex-math">\forall\, f, g \in C_c^\infty(\mathbb{R}^d)</span>， <span class="tex-math tex-display">\langle T_j f, g \rangle = \langle T \Delta_j f, S_j g \rangle = \int_{\mathbb{R}^d}\int_{\mathbb{R}^d} \langle T \psi_j^y, \phi_j^x \rangle\, f(y) g(x) \,\mathrm{d}y \,\mathrm{d}x.</span> 故积分核为：<span class="tex-math">K_j(x, y) = \langle T \psi_j^y, \phi_j^x \rangle</span>。</p>
<p>现在开始估计 <span class="tex-math">K_j</span>。</p>
<p><strong>Lemma 6.2.2</strong>设 <span class="tex-math">p(x) = \langle x \rangle^{-d-\delta}</span>，<span class="tex-math">\delta &gt; 0</span> 是标准核定义中出现的常数，<span class="tex-math">p_j(x) = 2^{-jd} p(2^{-j} x)</span>，则</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">|K_j(x, y)| \lesssim p_j(x - y)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">|K_j(x, y) - K_j(w, y)| \lesssim \min\big\{1,\, 2^{-j}|x - w|\big\}\big(p_j(x - y) + p_j(w - y)\big)</span>，对 <span class="tex-math">y</span> 变量也有类似结论；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\forall\, x, y</span>，<span class="tex-math">\displaystyle\int_{\mathbb{R}^d} K_j(x, y) \,\mathrm{d}y = \int_{\mathbb{R}^d} K_j(x, y) \,\mathrm{d}x = 0</span>。</p>
</dd>
</dl>
<p><strong>证明：</strong> <strong>(1)</strong> ① 当 <span class="tex-math">|x - y| \le 10 \cdot 2^j</span> 时，令 <span class="tex-math">\widetilde{\phi}(u) = \phi\big(u - 2^{-j}(x - y)\big)</span>，则 <span class="tex-math">\widetilde{\phi}</span> 跑遍了 <span class="tex-math">C_c^\infty(\mathbb{R}^d)</span> 中的一个有界集，又 <span class="tex-math">\phi_j^x = \widetilde{\phi}_j^y</span>。故由 <span class="tex-math">\mathrm{WBP}</span> 性质： <span class="tex-math tex-display">|K_j(x, y)| = \big|\langle T \psi_j^y, \widetilde{\phi}_j^y \rangle\big| \le C \cdot 2^{-jd} \le C \cdot p_j(x - y).</span></p>
<p>② 当 <span class="tex-math">|x - y| \ge 10 \cdot 2^j</span> 时，<span class="tex-math">\phi_j^x, \psi_j^y</span> 支集不交，从而 <span class="tex-math tex-display">\begin{align*}
  K_j(x, y)
  &amp;= \int_{\mathbb{R}^d}\int_{\mathbb{R}^d} \phi_j(x - u) K(u, v) \psi_j(v - y) \,\mathrm{d}u \,\mathrm{d}v \\
  &amp;\xlongequal{\int \psi = 0} \int_{\mathbb{R}^d}\int_{\mathbb{R}^d} \phi_j(x - u)\big(K(u, v) - K(u, y)\big)\psi_j(v - y) \,\mathrm{d}u \,\mathrm{d}v.
\end{align*}</span> 由于 <span class="tex-math">|x - u|,\ |v - y| \le 2^j</span>，<span class="tex-math">|u - y| \approx |x - y|</span>，故上式满足 <span class="tex-math tex-display">\begin{align*}
  |K_j(x, y)|
  &amp;\lesssim \int_{\mathbb{R}^d}\int_{\mathbb{R}^d} |\phi_j(x - u)\psi_j(v - y)| \cdot \frac{\overbrace{|v - y|^\delta}^{\le 2^{j\delta}}}{|u - y|^{d+\delta}} \,\mathrm{d}u \,\mathrm{d}v \\
  &amp;\lesssim \frac{2^{j\delta}}{|x - y|^{d+\delta}} \lesssim p_j(x - y).
\end{align*}</span> (1) 至此得证。</p>
<p><strong>(2)</strong> 若 <span class="tex-math">|w - x| \ge 2^j</span>，则由 (1) 即得。所以设 <span class="tex-math">|w - x| &lt; 2^j</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/ha-6-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p>若 <span class="tex-math">u</span> 在线段 <span class="tex-math">\overline{wx}</span> 上，则 <span class="tex-math">p_j(u - y) \le C\big(p_j(x - y) + p_j(w - y)\big)</span>，故只用证 <span class="tex-math tex-display">|\nabla_x K_j(x, y)| \lesssim 2^{-j} p_j(x - y).</span></p>
<p>这是显然的，因为<a href="#fn9" class="footnote-ref" id="fnref9" role="doc-noteref"><sup>9</sup></a> <span class="tex-math tex-display">\nabla_x K_j(x, y) = \langle T \psi_j^y, \nabla_x \phi_j^x \rangle = 2^{-j}\langle T \psi_j^y, (\nabla \phi)_j^x \rangle.</span></p>
<p><strong>(3)</strong> 实际上， <span class="tex-math tex-display">\begin{align*}
  \int K_j(x, y) \,\mathrm{d}y = 0 &amp;\Longleftrightarrow T(1) = 0, \\
  \int K_j(x, y) \,\mathrm{d}x = 0 &amp;\Longleftrightarrow T^* 1 = 0.
\end{align*}</span> 考虑 <span class="tex-math tex-display">\int_{|y| \le R} K_j(x, y) \,\mathrm{d}y = \langle T h, \phi_j^x \rangle, \qquad h(u) = 2^{-jd}\int_{|y| \le R} \psi\!\left(\frac{u - y}{2^j}\right) \,\mathrm{d}y.</span> 若 <span class="tex-math">|u| &gt; R + 2^{j+1}</span>，则由 <span class="tex-math">\operatorname{Spt}\psi \subseteq B(0,2)</span> 知，<span class="tex-math">|u - y| &gt; 2^{j+1}</span> 时 <span class="tex-math">\psi = 0</span>，<a href="#fn10" class="footnote-ref" id="fnref10" role="doc-noteref"><sup>10</sup></a>所以此时 <span class="tex-math">h = 0</span>。又因 <span class="tex-math">\int \psi = 0</span> 且 <span class="tex-math">\psi</span> 紧支，所以 <span class="tex-math">|u| \le R - 2^{j+1}</span> 时，<span class="tex-math">h</span> 也是 <span class="tex-math">0</span>。让 <span class="tex-math">R</span> 充分大，这样 <span class="tex-math">h, \phi_j^x</span> 支集不交，进而我们可用 <span class="tex-math">(*)</span> 来估计<a href="#fn11" class="footnote-ref" id="fnref11" role="doc-noteref"><sup>11</sup></a>： <span class="tex-math tex-display">\begin{align*}
  |\langle T h, \phi_j^x \rangle|
  &amp;\lesssim \int_{\big||u| - R\big| &lt; 2^{j+1}} \int_{\mathbb{R}^d} \frac{2^{-jd}}{|u - v|^d} \left|\phi\!\left(\frac{v - x}{2^j}\right)\right| \,\mathrm{d}v \,\mathrm{d}u \\
  &amp;\lesssim 2^{-j} R^{d-1} R^{-d} \to 0 \quad \text{as } R \to \infty.
\end{align*}</span></p>
<p>对 <span class="tex-math">\int K_j(x, y) \,\mathrm{d}x = 0</span>：若 <span class="tex-math">R &gt; 2^j</span>，则<a href="#fn12" class="footnote-ref" id="fnref12" role="doc-noteref"><sup>12</sup></a> <span class="tex-math tex-display">\begin{align*}
  \int_{|x| \le R} K_j(x, y) \,\mathrm{d}x
  &amp;= \int_{|x| \le R} K_j(x, y) \,\mathrm{d}x - \underbrace{\langle T \psi_j^y, 1 \rangle}_{T^* 1 = 0} \\
  &amp;= \langle \psi_j^y, T^* h \rangle, \qquad \text{其中}\ h(u) = 2^{-jd}\int_{|x| \le R} \phi\!\left(\frac{u - x}{2^j}\right) \,\mathrm{d}x - 1.
\end{align*}</span> 由于 <span class="tex-math">\int \phi = 1</span>，<span class="tex-math">\operatorname{Spt}\phi \subseteq B(0,1)</span>，故 <span class="tex-math">|u| \le R - 2^j</span> 时，<span class="tex-math">h(u) = 0</span>。对 <span class="tex-math">R</span> 充分大，<span class="tex-math">\psi_j^y, h</span> 支集不交<a href="#fn13" class="footnote-ref" id="fnref13" role="doc-noteref"><sup>13</sup></a>，故由 <span class="tex-math">(*)</span>， <span class="tex-math tex-display">\langle \psi_j^y, T^* h \rangle
  = \int_{|v - y| \le 2^{j+1}} \int_{|u| &gt; R - 2^j} \big(K(u, v) - K(u, y)\big) h(u)\, 2^{-jd}\psi\!\left(\frac{v - y}{2^j}\right) \,\mathrm{d}u \,\mathrm{d}v.</span> 故由 <span class="tex-math">K</span> 的标准估计，知 <span class="tex-math tex-display">\begin{align*}
  |\text{上式}|
  &amp;\lesssim 2^{-jd} \int_{|v - y| \le 2^{j+1}} \int_{|u| &gt; R - 2^j} \frac{|v - y|^\delta}{|u - y|^{d+\delta}} \,\mathrm{d}u \,\mathrm{d}v \\
  &amp;\lesssim 2^{j\delta} \int_{|u| &gt; R/2} \frac{\,\mathrm{d}u}{|u|^{d+\delta}} \to 0 \quad \text{as } R \to \infty.
\end{align*}</span></p>
<p>(3) 验证 Cotlar 引理条件。</p>
<p>目前只差对 <span class="tex-math">\|T_j T_k^*\|_{L^2 \to L^2}</span> 的估计。易得 <span class="tex-math">T_j T_k^*</span> 对应的积分核是 <span class="tex-math tex-display">A_{j,k}(x, y) = \int_{\mathbb{R}^d} K_j(x, z) K_k(y, z) \,\mathrm{d}z,</span> 它实际上满足如下估计：</p>
<p><strong>Lemma 6.2.3</strong><span class="tex-math">\forall\, x, y</span>， <span class="tex-math tex-display">\begin{align*}
  \int_{\mathbb{R}^d} |A_{j,k}(x, y)| \,\mathrm{d}y &amp;\lesssim 2^{-\delta |j - k|}, \\
  \int_{\mathbb{R}^d} |A_{j,k}(x, y)| \,\mathrm{d}x &amp;\lesssim 2^{-\delta |j - k|}.
\end{align*}</span></p>
<p><strong>证明：</strong> （不妨设 <span class="tex-math">j \le k</span>；当 <span class="tex-math">k &lt; j</span> 时由对称性 <span class="tex-math">A_{j,k}(x, y) = A_{k,j}(y, x)</span> 同理可得。） <span class="tex-math tex-display">\begin{align*}
  |A_{j,k}(x, y)|
  &amp;= \left| \int_{\mathbb{R}^d} K_j(x, z)\big(K_k(y, z) - K_k(y, x)\big) \,\mathrm{d}z \right| \\
  &amp;\overset{\mathclap{\text{6.2.2}}}{\lesssim} \int_{\mathbb{R}^d} p_j(x - z)\min\big\{1,\, 2^{-k}|x - z|\big\}\big(p_k(z - y) + p_k(x - y)\big) \,\mathrm{d}z.
\end{align*}</span> 易见： <span class="tex-math tex-display">\int_{\mathbb{R}^d} p_k(z - y) \,\mathrm{d}y \lesssim 1, \qquad \int_{\mathbb{R}^d} p_j(x - z)\min\big\{1,\, 2^{-k}|x - z|\big\} \,\mathrm{d}z \lesssim 2^{-\delta |k - j|}.</span> 那么， <span class="tex-math tex-display">\begin{align*}
  \int_{\mathbb{R}^d} |A_{j,k}(x, y)| \,\mathrm{d}y
  &amp;\lesssim \int_{\mathbb{R}^d} p_j(x - z)\min\big\{1,\, 2^{-k}|x - z|\big\} \left(\int_{\mathbb{R}^d} \big(p_k(z - y) + p_k(x - y)\big) \,\mathrm{d}y\right) \,\mathrm{d}z \\
  &amp;\lesssim 2^{-\delta |k - j|}.
\end{align*}</span> 对第二式， <span class="tex-math tex-display">\begin{align*}
  \int_{\mathbb{R}^d} |A_{j,k}(x, y)| \,\mathrm{d}x
  &amp;\lesssim \int_{\mathbb{R}^d} p_k(z - y) \left(\int_{\mathbb{R}^d} p_j(x - z)\min\big\{1,\, 2^{-k}|x - z|\big\} \,\mathrm{d}x\right) \,\mathrm{d}z + \text{（$x$ 与 $z$ 换个位置）} \\
  &amp;\lesssim 2^{-\delta |k - j|}.
\end{align*}</span></p>
<p>(4) 套用 Cotlar 引理：</p>
<p>现在只用证 <span class="tex-math">\|T_j T_k^*\|_{2 \to 2} \lesssim 2^{-\delta |j - k|}</span>。实际上，<span class="tex-math">\forall\, f \in \mathcal{S}(\mathbb{R}^d)</span>， <span class="tex-math tex-display">\begin{align*}
  \|T_j T_k^* f\|_2^2
  &amp;= \int_{\mathbb{R}^d} \left| \int_{\mathbb{R}^d} A_{j,k}(x, y) f(y) \,\mathrm{d}y \right|^2 \,\mathrm{d}x \\
  &amp;\le \int_{\mathbb{R}^d} \left(\int_{\mathbb{R}^d} |A_{j,k}(x, y)| \,\mathrm{d}y\right) \left(\int_{\mathbb{R}^d} |A_{j,k}(x, y)|\, |f(y)|^2 \,\mathrm{d}y\right) \,\mathrm{d}x \\
  &amp;\lesssim 2^{-2\delta |j - k|} \|f\|_2^2.
\end{align*}</span> 对 <span class="tex-math">T_j^* T_k</span> 也是一样<a href="#fn14" class="footnote-ref" id="fnref14" role="doc-noteref"><sup>14</sup></a>，不再重复证明。这样对 <span class="tex-math">R_N</span> 使用 Cotlar 引理，便完成了证明。</p>
<p><strong>Step 2：</strong><span class="tex-math">T1, T^* 1</span> 未必为 <span class="tex-math">0</span>。</p>
<p>此时我们希望从 <span class="tex-math">T</span> 出发，构造一个 <span class="tex-math">\widetilde{T}</span>，使 <span class="tex-math">\widetilde{T} 1 = \widetilde{T}^* 1 = 0</span>，从而先对 <span class="tex-math">\widetilde{T}</span> 证明 <span class="tex-math">L^2</span> 有界性，再对 <span class="tex-math">T</span> 证。这得益于如下引理：</p>
<p><strong>Lemma 6.2.4</strong>任给定 <span class="tex-math">b \in \mathrm{BMO}</span>，都存在一个 C–Z 算子 <span class="tex-math">L</span>，s.t. <span class="tex-math">L1 = b</span>，<span class="tex-math">L^* 1 = 0</span>。</p>
<p>若该引理正确，则设 <span class="tex-math">T1 = b_1</span>，<span class="tex-math">T^* 1 = b_2</span>。由 6.2.4 知，<span class="tex-math">\exists\, L_1, L_2</span> s.t. <span class="tex-math tex-display">\begin{align*}
  L_1 1 &amp;= b_1, &amp; L_1^* 1 &amp;= 0, \\
  L_2 1 &amp;= b_2, &amp; L_2^* 1 &amp;= 0.
\end{align*}</span> 令 <span class="tex-math">\widetilde{T} = T - L_1 - L_2^*</span>，便有 <span class="tex-math">\widetilde{T} 1 = \widetilde{T}^* 1 = 0</span>。由 Step 1 <span class="tex-math">\Longrightarrow \widetilde{T}</span> <span class="tex-math">L^2</span> 有界，<a href="#fn15" class="footnote-ref" id="fnref15" role="doc-noteref"><sup>15</sup></a>又 <span class="tex-math">L_1, L_2</span> 为 C–Z 核<a href="#fn16" class="footnote-ref" id="fnref16" role="doc-noteref"><sup>16</sup></a>也 <span class="tex-math">L^2</span> 有界，故 <span class="tex-math">T</span> <span class="tex-math">L^2</span> 有界。至此，<span class="tex-math">T1</span> 定理得证。 <span class="tex-math">\square</span></p>
<p>余下只用证 Lemma 6.2.4。实际上，<span class="tex-math">L</span> 被称作“仿积算子”。</p>
<p><strong>Pf：</strong>要证的有：</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p><span class="tex-math">L</span> 满足 <span class="tex-math">T</span> 的类似估计；</p>
</dd>
<dt><span>②</span></dt>
<dd>
<p><span class="tex-math">L^2</span> 有界性；</p>
</dd>
<dt><span>③</span></dt>
<dd>
<p><span class="tex-math">L1 = b</span>，<span class="tex-math">L^* 1 = 0</span>。</p>
</dd>
</dl>
<p>① <span class="tex-math">L</span> 的积分核是 <span class="tex-math tex-display">\begin{align*}
  K(x, y)
  &amp;= c \int_0^\infty \underbrace{\int_{\mathbb{R}^d} \psi_t(x - z)\cdot (\psi_t * b)(z)\,\phi_t(z - y) \,\mathrm{d}z}_{=: K_t(x, y)} \frac{\,\mathrm{d}t}{t} \\
  &amp;=: c \int_0^\infty K_t(x, y) \frac{\,\mathrm{d}t}{t}.
\end{align*}</span> Fix <span class="tex-math">z \in \mathbb{R}^d</span>，设 <span class="tex-math">Q</span> 为以 <span class="tex-math">z</span> 为中心、边长 <span class="tex-math">2t</span> 的方体，<span class="tex-math">b_Q = \fint_Q b</span>，则由 <span class="tex-math">\int \psi = 0</span> 知， <span class="tex-math tex-display">\begin{align*}
  |(\psi_t * b)(z)|
  &amp;= \left| \int_Q \psi_t(z - y) b(y) \,\mathrm{d}y \right| \\
  &amp;= \left| \int_Q \psi_t(z - y)\big(b(y) - b_Q\big) \,\mathrm{d}y \right| \\
  &amp;\le 2^d \|b\|_{\mathrm{BMO}} \|\psi\|_{L^\infty}.
\end{align*}</span> 因此<a href="#fn17" class="footnote-ref" id="fnref17" role="doc-noteref"><sup>17</sup></a> <span class="tex-math tex-display">\begin{align*}
  |K_t(x, y)|
  &amp;\le 2^d \int_{\mathbb{R}^d} |\psi_t(x - z)\cdot \phi_t(z - y)| \,\mathrm{d}z \cdot \|b\|_{\mathrm{BMO}} \|\psi\|_{L^\infty} \\
  &amp;\lesssim 2^d \|\psi\|_{L^\infty} \|\psi_t\|_{L^\infty} \|b\|_{\mathrm{BMO}} \|\phi_t\|_{L^1} \\
  &amp;\lesssim \frac{1}{t^d} \|b\|_{\mathrm{BMO}}.
\end{align*}</span> 而在 <span class="tex-math">|x - y| \gg 2t</span> 时，<span class="tex-math">K_t(x, y) = 0</span>。故实际上，我们证明了 <span class="tex-math tex-display">|K_t(x, y)| \lesssim \|b\|_{\mathrm{BMO}}\, t^{-d}\left(1 + \frac{|x - y|}{t}\right)^{-d-2}
  \Longrightarrow |K(x, y)| \lesssim \frac{\|b\|_{\mathrm{BMO}}}{|x - y|^d}.</span></p>
<p>类似地，我们可以证明： <span class="tex-math tex-display">|\nabla_x K(x, y)| + |\nabla_y K(x, y)| \lesssim \frac{\|b\|_*}{|x - y|^{d+1}}.</span> 令 <span class="tex-math">\delta = 1</span> 知，积分核 <span class="tex-math">K</span> 是 Standard Kernel。</p>
<p>② <span class="tex-math">L^2</span> 有界性：令 <span class="tex-math">g \in \mathcal{S}(\mathbb{R}^d)</span>，<span class="tex-math">\|g\|_{L^2} \le 1</span>。则 <span class="tex-math tex-display">\begin{align*}
\langle Lf, g \rangle
&amp;= c \int_{\mathbb{R}^d} \int_0^\infty (\psi_t * b)(x)(\phi_t * f)(x)(\psi_t * g)(x) \frac{\,\mathrm{d}t \,\mathrm{d}x}{t} \\
&amp;\lesssim \left( \int_{\mathbb{R}^d} \int_0^\infty |\psi_t * b(x)|^2 |\phi_t * f(x)|^2 \frac{\,\mathrm{d}t \,\mathrm{d}x}{t} \right)^{1/2}
\left( \int_{\mathbb{R}^d} \int_0^\infty |\psi_t * g(x)|^2 \frac{\,\mathrm{d}x \,\mathrm{d}t}{t} \right)^{1/2}.
\end{align*}</span> 由 Cor 6.1.1 知：第 1 项 <span class="tex-math">\lesssim \|b\|_{\mathrm{BMO}} \|f\|_{L^2}</span>。</p>
<p>第 2 项： <span class="tex-math tex-display">\begin{align*}
\int_{\mathbb{R}^d} \int_0^\infty |\psi_t * g(x)|^2 \frac{\,\mathrm{d}x \,\mathrm{d}t}{t}
&amp;= \int_0^\infty \int_{\mathbb{R}^d} |\hat{\psi}_t \hat{g}|^2 \,\mathrm{d}\xi \cdot \frac{\,\mathrm{d}t}{t} \\
&amp;= \int_0^\infty \int_{\mathbb{R}^d} |\hat{g}(\xi)|^2 |\hat{\psi}(t\xi)|^2 \,\mathrm{d}\xi \frac{\,\mathrm{d}t}{t} \\
&amp;\lesssim \|g\|_2^2.
\end{align*}</span> <span class="tex-math">\therefore |\langle Lf, g \rangle| \lesssim \|b\|_{\mathrm{BMO}} \|f\|_2 \|g\|_2</span>，<span class="tex-math">\therefore</span> <span class="tex-math">L^2</span> 有界。</p>
<p>③ <span class="tex-math">L1 = b</span>，<span class="tex-math">L^* 1 = 0</span>。</p>
<p><span class="tex-math">\forall t &gt; 0</span>，我们有： <span class="tex-math tex-display">\bigl(\psi_t * ((\psi_t * b)(\phi_t * \cdot))\bigr)^* = \phi_t * \bigl((\psi_t * b)(\psi_t * \cdot)\bigr).</span> 由 <span class="tex-math">\int \psi = 0</span> 知，<span class="tex-math">\psi * 1 = 0</span>，<span class="tex-math">\therefore L^* 1 = 0</span>。</p>
<p>下求 <span class="tex-math">L1</span>。<span class="tex-math">\forall g \in C_{c,0}^\infty</span>，由于 <span class="tex-math">\forall x</span>，<span class="tex-math">(\phi_t * 1)(x) = 1</span>，故： <span class="tex-math tex-display">\begin{align*}
\langle L1, g \rangle
&amp;= c \int_0^\infty \int_{\mathbb{R}^d} (\psi_t * b)(x) \underbrace{(\phi_t * 1)(x)}_{= 1} (\psi_t * g)(x) \frac{\,\mathrm{d}x \,\mathrm{d}t}{t} \\
&amp;= c \int_0^\infty \int_{\mathbb{R}^d} b(x) (\psi_t * \psi_t * g)(x) \frac{\,\mathrm{d}x \,\mathrm{d}t}{t}.
\end{align*}</span> 欲使上式 <span class="tex-math">= \langle b, g \rangle</span>，我们要求： <span class="tex-math tex-display">c \int_0^\infty \psi_t * \psi_t * g \frac{\,\mathrm{d}t}{t} = g \quad \text{in } H^1.</span> 作 Fourier 变换知，这等价于 <span class="tex-math">\forall \xi \neq 0</span>， <span class="tex-math tex-display">c \int_0^\infty |\hat{\psi}(t\xi)|^2 \frac{\,\mathrm{d}t}{t} = 1.</span> 由 <span class="tex-math">\psi</span> 径向知，该积分不依赖于 <span class="tex-math">\xi</span>，故 <span class="tex-math">c</span> 的值得以确定。 <span class="tex-math">\square</span></p>
<p>至此，<span class="tex-math">T1</span> 定理证明结束。</p>
<p>接下来看 <span class="tex-math">T1</span> 定理的应用。首先要看，什么样的积分核满足 Standard Kernel 的条件。在此，我们着重介绍 Lipschitz 曲线上的 Cauchy 积分：</p>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">\mathbb{R}</span> 上的 Lipschitz 函数，<span class="tex-math">\Gamma = (t, A(t))</span> 为复平面上的曲线。任给 <span class="tex-math">f \in \mathcal{S}(\mathbb{R})</span>，令 <span class="tex-math tex-display">C_\Gamma f(z) = \frac{1}{2\pi \mathrm{i}} \int_{-\infty}^{+\infty} \frac{f(t)(1 + \mathrm{i}a(t))}{t + \mathrm{i}A(t) - z} \,\mathrm{d}t.</span></p>
<p><span class="tex-math">C_\Gamma f(z)</span> 定义了开集 <span class="tex-math">\Omega_+ = \{ z = x + \mathrm{i}y \in \mathbb{C}\mid y &gt; A(x) \}</span> 上的全纯函数。它在 <span class="tex-math">\Gamma</span> 上的边值由 <span class="tex-math">\lim_{\varepsilon \to 0} C_\Gamma f(x + \mathrm{i}(A(x) + \varepsilon))</span> 给出， <span class="tex-math tex-display">\text{i.e.}\quad \frac{1}{2} f(x) + \frac{\mathrm{i}}{2\pi} \lim_{\varepsilon \to 0} \int_{|x-t| &gt; \varepsilon} \frac{f(t)(1 + \mathrm{i}a(t))}{x - t + \mathrm{i}(A(x) - A(t))} \,\mathrm{d}t.</span> 于是，我们考虑 <span class="tex-math tex-display">T f(x) = \lim_{\varepsilon \to 0} \int_{|x-y| &gt; \varepsilon} \frac{f(y)}{x - y + \mathrm{i}(A(x) - A(y))} \,\mathrm{d}y.</span> 其积分核为 <span class="tex-math tex-display">K(x, y) = \frac{1}{x - y + \mathrm{i}(A(x) - A(y))}, \quad \text{满足}\,\delta = 1\,\text{的估计。}</span> 进一步，我们可以展开 <span class="tex-math">K</span> 的分母级数（<span class="tex-math">\|A'\|_{L^\infty} &lt; 1</span> 时）： <span class="tex-math tex-display">K(x, y) = \frac{1}{x - y} \sum_{k=0}^\infty \left( \mathrm{i}\frac{A(x) - A(y)}{x - y} \right)^k.</span> <span class="tex-math">\forall k \ge 0</span>，令 <span class="tex-math tex-display">T_k f(x) = \lim_{\varepsilon \to 0} \int_{|x-y| &gt; \varepsilon} \left( \frac{A(x) - A(y)}{x - y} \right)^k \frac{f(y)}{x - y} \,\mathrm{d}y.</span> 对应的核为 <span class="tex-math tex-display">K_k(x, y) = \left( \frac{A(x) - A(y)}{x - y} \right)^k \frac{1}{x - y}, \quad \text{满足}\,\delta = 1\,\text{的估计。}</span> <span class="tex-math">T_k</span> 被称作 Calderón 交换子。</p>
<p><strong>Corollary 6.2.2</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">T_k</span>：<span class="tex-math">L^2</span> 有界，且 <span class="tex-math">\exists C &gt; 0</span>，<span class="tex-math">\|T_k\|_{2 \to 2} \lesssim C^k \|A'\|_\infty^k</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\exists \varepsilon &gt; 0</span>，若 <span class="tex-math">\|A'\|_\infty \le \varepsilon</span>，则 <span class="tex-math">K</span> 为 C-Z 算子。</p>
</dd>
</dl>
<p><strong>Pf：</strong> (2) 由 (1) 显见，只用证 (1)。</p>
<p>由 <span class="tex-math">T1</span> 定理证明知，<span class="tex-math">T</span> 的算子 norm 线性依赖于假设中的常数。在 Cor 6.2.1 中，<span class="tex-math">\|T\|_{L^2 \to L^2}</span> 依赖于 <span class="tex-math">\|T_k 1\|_{\mathrm{BMO}}</span> 和 <span class="tex-math">K</span> 的常数。由于 <span class="tex-math">K_k</span> 是 Standard kernel，<span class="tex-math">|K_k| \le C_1 (k+1) \|A'\|_\infty^k</span>。</p>
<p>故只用证 <span class="tex-math">\exists C &gt; 0</span>，<span class="tex-math">\forall k</span>， <span class="tex-math tex-display">\|T_k 1\|_* \le C^{k+1} \|A'\|_{L^\infty}^k. \tag{$*$}</span> 若证得 <span class="tex-math">(*)</span>，则设 <span class="tex-math">C \ge C_1</span>， <span class="tex-math tex-display">\begin{align*}
\implies \|T_k\| &amp;\le C_2 \bigl(C_1(k+1) + C^{k+1}\bigr) \|A'\|_{L^\infty}^k \\
&amp;\le 2 C_2 C^{k+1} \|A'\|_{L^\infty}^k.
\end{align*}</span></p>
<p>我们对 <span class="tex-math">k</span> 归纳来证明 <span class="tex-math">(*)</span>。</p>
<p>① <span class="tex-math">k = 0</span> 时，<span class="tex-math">T_0</span> 是 Hilbert 变换，<span class="tex-math">\implies T_0 1 = 0</span>。</p>
<p>设对 <span class="tex-math">k</span> 成立，对 <span class="tex-math">k+1</span>： <span class="tex-math tex-display">T_{k+1} 1 = T_k A' \quad \text{（细节自证）}</span> <span class="tex-math tex-display">\begin{align*}
\implies \|T_{k+1} 1\|_{\mathrm{BMO}} &amp;= \|T_k A'\|_{\mathrm{BMO}} \le \|T_k\|_{L^\infty \to \mathrm{BMO}} \|A'\|_{L^\infty} \\
&amp;\le C_3 \left( C_1(k+1) \|A'\|_{L^\infty}^k + \|T_k\|_{L^2 \to L^2} \right) \|A'\|_{L^\infty} \\
&amp;\le C^{k+2} \cdot \|A'\|_{L^\infty}^{k+1}.
\end{align*}</span></p>
<h2 class="unnumbered" id="lipschitz-曲线上的柯西积分与-tb-定理">§ 6.3Lipschitz 曲线上的柯西积分与 <span class="tex-math">Tb</span> 定理</h2>
<p>设 <span class="tex-math">\Gamma = \{ (x, A(x)) \mid x \in \mathbb{R}\}</span> 是 <span class="tex-math">\mathbb{C}</span> 上一条 Lipschitz 曲线。沿 <span class="tex-math">\Gamma</span> 的柯西积分为 <span class="tex-math tex-display">C_\Gamma(f)(z) := \lim_{\varepsilon \to 0^+} \frac{1}{\pi \mathrm{i}} \int_{\substack{\zeta \in \Gamma \\ |\operatorname{Re}\zeta - \operatorname{Re} z| &gt; \varepsilon}} \frac{f(\zeta)}{\zeta - z} \,\mathrm{d}\zeta. \tag{$*$}</span> 其定义的合理性由如下命题保证，证明见 GTM 250。</p>
<p><strong>Prop 6.3.1</strong>设 <span class="tex-math">f \in C^\infty(\Gamma)</span> 且 <span class="tex-math">|\zeta| \to \infty</span> 时，<span class="tex-math">f(\zeta) \to 0</span>。则对 a.e. <span class="tex-math">z \in \Gamma</span>，<span class="tex-math">C_\Gamma(f)(z)</span> 可按上式 <span class="tex-math">(*)</span> 定义。进一步地，对 a.e. <span class="tex-math">z \in \Gamma</span>， <span class="tex-math tex-display">\begin{align*}
\lim_{\delta \downarrow 0} F(z + \mathrm{i}\delta) &amp;= \frac{1}{2} C_\Gamma(f)(z) - \frac{1}{2} f(z), \\
\lim_{\delta \downarrow 0} F(z - \mathrm{i}\delta) &amp;= \frac{1}{2} C_\Gamma(f)(z) + \frac{1}{2} f(z). \tag*{$\square$}
\end{align*}</span></p>
<p>这一节我们希望证明的是 <span class="tex-math">C_\Gamma</span> 的 <span class="tex-math">L^2</span> 有界性。</p>
<p><strong>Thm 6.3.1</strong><span class="tex-math">C_\Gamma</span> maps <span class="tex-math">L^2(\mathbb{R})</span> to itself.</p>
<p>为证明这个定理，我们要作出大量的铺垫工作。</p>
</div>

### 1. Cauchy 积分的预解式

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">H</span> 是 <span class="tex-math">\Gamma</span> 上的函数，令 <span class="tex-math tex-display">C_\Gamma(H)(x + \mathrm{i}A(x)) = \lim_{\varepsilon \to 0} \frac{1}{\pi \mathrm{i}} \int_{|x-y| &gt; \varepsilon} \frac{H(y + \mathrm{i}A(y))(1 + \mathrm{i}A'(y))}{y + \mathrm{i}A(y) - x - \mathrm{i}A(x)} \,\mathrm{d}y.</span> 令 <span class="tex-math">h(y) = H(y + \mathrm{i}A(y))</span>，则 <span class="tex-math tex-display">\begin{align*}
\int_\Gamma |H(y)|^2 \,\mathrm{d}y &amp;= \int_\mathbb{R}|h(y)|^2 \bigl(1 + |A'(y)|^2\bigr)^{1/2} \,\mathrm{d}y \\
&amp;\approx \int_\mathbb{R}|h(y)|^2 \,\mathrm{d}y.
\end{align*}</span> 故等价于考虑 <span class="tex-math tex-display">C_\Gamma h(x) = \lim_{\varepsilon \to 0} \frac{1}{\pi \mathrm{i}} \int_{|x-y| &gt; \varepsilon} \frac{h(y)(1 + \mathrm{i}A'(y))}{y - x + \mathrm{i}(A(y) - A(x))} \,\mathrm{d}y. \tag{$\#$}</span></p>
<p><u>Recall</u>：<span class="tex-math">\dfrac{1}{y - x + \mathrm{i}(A(y) - A(x))}</span> 是 <span class="tex-math">\mathbb{R}\times \mathbb{R}\setminus \Delta</span> 上的标准核。</p>
<p><strong>Note</strong>：<span class="tex-math">\dfrac{1 + \mathrm{i}A'(y)}{y - x + \mathrm{i}(A(y) - A(x))}</span> 不是，因 <span class="tex-math">1 + \mathrm{i}A'(y)</span> 没有光滑性。</p>
<p>但 <span class="tex-math">C_\Gamma</span> 的 <span class="tex-math">L^p</span> 有界性仍等价于 <span class="tex-math tex-display">\widetilde{C}_\Gamma(h)(x) = \lim_{\varepsilon \to 0} \frac{1}{\pi \mathrm{i}} \int_{|x-y| &gt; \varepsilon} \frac{h(y)}{y - x + \mathrm{i}(A(y) - A(x))} \,\mathrm{d}y.</span></p>
<p>这是因为 <span class="tex-math">1 + \mathrm{i}A'</span> 上、下有界且可被 <span class="tex-math">h</span> 吸收。</p>
<p>尽管 <span class="tex-math">\widetilde{C}_\Gamma</span> 看上去形式简单，但较为实用的是 <span class="tex-math">(\#)</span> 式，<span class="tex-math">1 + \mathrm{i}A'(y)</span> 的出现是非常关键的。</p>
<p>在 <span class="tex-math">T1</span> 定理证明中，我们曾用到了形如 <span class="tex-math">\int_0^\infty P_t T_t Q_t \frac{\,\mathrm{d}t}{t}</span> 的“预解式”，<span class="tex-math">P_t, Q_t</span> 为恒等逼近算子。在此，我们也希望能照搬此法，构造 <span class="tex-math">C_\Gamma</span> 相关的“预解式”。</p>
<p><span class="tex-math">\forall s &gt; 0</span>，令 <span class="tex-math tex-display">C_\Gamma(h)(x; s) = \frac{1}{\mathrm{i}\pi} \int_\mathbb{R}\frac{h(y)(1 + \mathrm{i}A'(y))}{y - x + \mathrm{i}(A(y) - A(x)) + \mathrm{i}s} \,\mathrm{d}y. \tag{$\# 1$}</span> 则：<strong>Fact</strong>：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>① <span class="tex-math">C_\Gamma(h)(x; s) \to 0</span> as <span class="tex-math">s \to \infty</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>② <span class="tex-math">C_\Gamma(h)(x; s) \to C_\Gamma(h)(x) + h(x)</span> as <span class="tex-math">s \to 0</span>。</p>
</dd>
</dl>
<p>验证略去，细节见 GTM 250。</p>
<h3 class="unnumbered" id="l2-估计的约化">2. <span class="tex-math">L^2</span> 估计的约化</h3>
<p>在 ② 的验证中，我们实际上可以证明 <span class="tex-math tex-display">\begin{align*}
C_\Gamma h(x) + h(x)
&amp;= \int_0^\infty s^2 \frac{\,\mathrm{d}^2}{\,\mathrm{d}s^2} C_\Gamma(h)(x; s) \frac{\,\mathrm{d}s}{s} \\
&amp;= 4 \int_0^\infty s^2 \frac{\,\mathrm{d}^2}{\,\mathrm{d}s^2} C_\Gamma(h)(x; 2s) \frac{\,\mathrm{d}s}{s} \\
&amp;= -\frac{8}{\pi \mathrm{i}} \int_0^\infty \int_\mathbb{R}\frac{s^2 h(y)(1 + \mathrm{i}A'(y))}{(y - x + \mathrm{i}(A(y) - A(x)) + 2\mathrm{i}s)^3} \,\mathrm{d}y \frac{\,\mathrm{d}s}{s} \\
&amp;\xlongequal[H(z) = h(x)]{z = x + \mathrm{i}A(x)} -\frac{8}{\pi \mathrm{i}} \int_0^\infty \int_\Gamma \frac{s^2 H(\zeta)}{(\zeta - z + 2\mathrm{i}s)^3} \,\mathrm{d}\zeta \frac{\,\mathrm{d}s}{s}.
\end{align*}</span></p>
<p><strong>Fact</strong>： <span class="tex-math tex-display">\frac{1}{(\zeta - z + 2\mathrm{i}s)^3} = -\frac{1}{4\pi \mathrm{i}} \int_\Gamma \frac{1}{(\zeta - w + \mathrm{i}s)^2} \frac{1}{(w - z + \mathrm{i}s)^2} \,\mathrm{d}w.</span> 代入知 <span class="tex-math tex-display">C_\Gamma(h)(x) + h(x) = -\frac{2}{\pi^2} \int_0^\infty \left( \int_\Gamma \frac{s}{(w - z + \mathrm{i}s)^2} \left( \int_\Gamma \frac{s H(\zeta)}{(\zeta - w + \mathrm{i}s)^2} \,\mathrm{d}\zeta \right) \,\mathrm{d}w \right) \frac{\,\mathrm{d}s}{s}.</span> 将 <span class="tex-math">z = x + \mathrm{i}A(x)</span> 代入，并记： <span class="tex-math tex-display">\begin{align*}
\theta_s(x, y) &amp;= \frac{s}{(y - x + \mathrm{i}(A(y) - A(x)) + \mathrm{i}s)^2}, \\
\Theta_s(h)(x) &amp;= \int_\mathbb{R}\theta_s(x, y) h(y) \,\mathrm{d}y,
\end{align*}</span> 则我们有： <span class="tex-math tex-display">C_\Gamma h(x) + h(x) = -\frac{2}{\pi^2} \int_0^\infty \Theta_s\bigl((1 + \mathrm{i}A') \Theta_s((1 + \mathrm{i}A') h)\bigr)(x) \frac{\,\mathrm{d}s}{s}.</span> 令 <span class="tex-math">M_b(h) = b \cdot h</span>，则 <span class="tex-math tex-display">C_\Gamma(h) + h = -\frac{2}{\pi^2} \int_0^\infty \Theta_s M_{1 + \mathrm{i}A'} \Theta_s M_{1 + \mathrm{i}A'}(h) \frac{\,\mathrm{d}s}{s}. \tag{$**$}</span></p>
<p>下面用 <span class="tex-math">L^2</span> norm 对偶表示来估计： <span class="tex-math tex-display">\begin{align*}
\left\langle \int_0^\infty \Theta_s M_{1 + \mathrm{i}A'} \Theta_s M_{1 + \mathrm{i}A'}(h) \frac{\,\mathrm{d}s}{s},\, g \right\rangle
&amp;= \int_0^\infty \left\langle M_{1 + \mathrm{i}A'} \Theta_s M_{1 + \mathrm{i}A'}(h),\, \Theta_s^*(g) \right\rangle \frac{\,\mathrm{d}s}{s} \\
&amp;\lesssim \left( \int_0^\infty \|\Theta_s M_{1 + \mathrm{i}A'}(h)\|_2^2 \frac{\,\mathrm{d}s}{s} \right)^{1/2}
\left( \int_0^\infty \|\Theta_s(g)\|_2^2 \frac{\,\mathrm{d}s}{s} \right)^{1/2}.
\end{align*}</span> 因此，我们要证明的是： <span class="tex-math tex-display">\left( \int_0^\infty \|\Theta_s(h)\|_{L^2}^2 \frac{\,\mathrm{d}s}{s} \right)^{1/2} \lesssim \|h\|_{L^2}.</span></p>
<h4 class="unnumbered" id="一种特殊情况">3. 一种特殊情况</h4>
<p>至此，我们已将原问题化成了一个“<span class="tex-math">T_1</span>-type”问题。本节的讨论将在 <span class="tex-math">\mathbb{R}^d</span> 中进行：</p>
<p>设 <span class="tex-math">\forall\, s &gt; 0</span>，<span class="tex-math">\exists</span> 一列函数 <span class="tex-math">\{\theta_s\}</span> on <span class="tex-math">\mathbb{R}^d \times \mathbb{R}^d</span> s.t. <span class="tex-math tex-display">\begin{align*}
\text{\textcircled{1}}' : \quad
&amp;|\theta_s(x, y)| \lesssim \frac{1}{s^d} \frac{1}{\left(1 + \dfrac{|x - y|}{s}\right)^{d + \delta}}, \\
\text{\textcircled{2}}' : \quad
&amp;|\theta_s(x, y) - \theta_s(x, y')| \lesssim \frac{1}{s^d} \frac{|y - y'|^\gamma}{s^\gamma},
\qquad 0 &lt; \gamma, \delta &lt; \infty,
\end{align*}</span> <span class="tex-math tex-display">\begin{equation*}
\Theta_s(h)(x) = \int_{\mathbb{R}^d} \theta_s(x, y)\, h(y)\,\mathrm{d}y, \tag{$\#\#$}
\end{equation*}</span> 这对任何 <span class="tex-math">h \in L^p</span>（<span class="tex-math">\forall\, 1 \le p \le \infty</span>）都对。</p>
<p><strong>引理（Lemma 6.3.1）</strong> <span class="tex-math">s &gt; 0</span>，<span class="tex-math">\theta_s, \Theta_s</span> 如上，设 <span class="tex-math">\forall\, s &gt; 0</span>，<span class="tex-math">\Theta_s(1) = 0</span>。则 <span class="tex-math">\forall\, f \in L^2</span>， <span class="tex-math tex-display">\left(\int_0^\infty \|\Theta_s f\|_{L^2}^2 \frac{\,\mathrm{d}s}{s}\right)^{1/2} \lesssim_{d, \delta} \|f\|_{L^2}.</span></p>
<p><strong>注</strong> <span class="tex-math">\Theta_s 1 = 0</span> 并不是一个容易成立的条件（至少对 Cauchy 积分而【原件此处模糊】不对的），但是加上此条件，我们的证明可以得到简化，最后再设法去掉这条假设。这条假设给出了一个思路：应该寻找 <span class="tex-math">\Theta_s</span> 在某个特定函数上的作用。</p>
<p><strong>证明：</strong> 设 <span class="tex-math">\psi</span> 是支于 <span class="tex-math">\left\{\frac{1}{2} \le |\xi| \le 2\right\}</span> 的 bump<a href="#fn18" class="footnote-ref" id="fnref18" role="doc-noteref"><sup>18</sup></a>，<span class="tex-math">\psi_s = s^{-d}\psi\left(\dfrac{\cdot}{s}\right)</span>。记 <span class="tex-math">Q_s</span> 为对应 <span class="tex-math">\psi_s</span> 的 Littlewood–Paley 投影，且： <span class="tex-math tex-display">\int_0^\infty Q_s^2 \frac{\,\mathrm{d}s}{s}
= \lim_{\substack{\varepsilon\to 0 \\ N \to \infty}} \int_\varepsilon^N Q_s^2 \frac{\,\mathrm{d}s}{s}
= \mathrm{Id}, \qquad \text{in } \mathcal{S}'/\mathcal{P}.</span> <span class="tex-math tex-display">\implies \Theta_t = \Theta_t \int_0^\infty Q_s^2 \frac{\,\mathrm{d}s}{s} = \int_0^\infty \Theta_t Q_s^2 \frac{\,\mathrm{d}s}{s}.</span></p>
<p>证明该引理的关键一步是<a href="#fn19" class="footnote-ref" id="fnref19" role="doc-noteref"><sup>19</sup></a> <span class="tex-math tex-display">\begin{equation*}
\|\Theta_t Q_s\|_{L^2 \to L^2} \lesssim_{d, \psi} \min\left\{\frac{s}{t}, \frac{t}{s}\right\}^\varepsilon. \tag{$*1$}
\end{equation*}</span></p>
<p>若 <span class="tex-math">(*1)</span> 成立，则引理的证明是容易的：选取 <span class="tex-math">G(x, t)</span> s.t. <span class="tex-math tex-display">\int_0^\infty \int_{\mathbb{R}^d} |G(x, t)|^2 \,\mathrm{d}x \frac{\,\mathrm{d}t}{t} \le 1.</span> 我们利用对偶表示来完成证明： <span class="tex-math tex-display">\begin{align*}
&amp;\int_0^\infty \int_{\mathbb{R}^d} G(x, t)\,\Theta_t(f)(x)\,\mathrm{d}x \frac{\,\mathrm{d}t}{t} \\
&amp;\quad = \int_0^\infty \int_{\mathbb{R}^d} G(x, t) \int_0^\infty \Theta_t Q_s^2(f)(x) \frac{\,\mathrm{d}s}{s} \,\mathrm{d}x \frac{\,\mathrm{d}t}{t} \\
&amp;\quad \lesssim \left(\int_0^\infty \int_0^\infty \int_{\mathbb{R}^d} |G(x, t)|^2 \,\mathrm{d}x \cdot \min\left\{\frac{s}{t}, \frac{t}{s}\right\}^\varepsilon\frac{\,\mathrm{d}t}{t} \frac{\,\mathrm{d}s}{s}\right)^{1/2} \\
&amp;\qquad \cdot \left(\int_0^\infty \int_0^\infty \int_{\mathbb{R}^d} \bigl|\Theta_t Q_s(Q_s(f))(x)\bigr|^2 \,\mathrm{d}x \min\left\{\frac{s}{t}, \frac{t}{s}\right\}^{-\varepsilon} \frac{\,\mathrm{d}t}{t} \frac{\,\mathrm{d}s}{s}\right)^{1/2}.
\end{align*}</span> 注意到 <span class="tex-math">\displaystyle \sup_{t &gt; 0} \int_0^\infty \min\left\{\frac{t}{s}, \frac{s}{t}\right\}^\varepsilon\frac{\,\mathrm{d}s}{s} \lesssim_\varepsilon 1</span>。则 <span class="tex-math tex-display">\begin{align*}
\text{上式}
&amp;\lesssim \left(\int_0^\infty \int_0^\infty \int_{\mathbb{R}^d} \bigl|\Theta_t Q_s(Q_s(f))(x)\bigr|^2 \,\mathrm{d}x \min\left\{\frac{s}{t}, \frac{t}{s}\right\}^{-\varepsilon} \frac{\,\mathrm{d}t}{t} \frac{\,\mathrm{d}s}{s}\right)^{1/2} \\
&amp;\lesssim \left(\int_0^\infty \int_0^\infty \int_{\mathbb{R}^d} |Q_s(f)|^2 \,\mathrm{d}x \min\left\{\frac{s}{t}, \frac{t}{s}\right\}^{2\varepsilon- \varepsilon} \frac{\,\mathrm{d}t}{t} \frac{\,\mathrm{d}s}{s}\right)^{1/2} \\
&amp;\lesssim \left(\int_0^\infty \int_{\mathbb{R}^d} |Q_s(f)(x)|^2 \,\mathrm{d}x \frac{\,\mathrm{d}s}{s}\right)^{1/2} \\
&amp;\lesssim \|f\|_{L^2}.
\end{align*}</span> 对 <span class="tex-math">G(x, t)</span> 取 <span class="tex-math">\sup</span> 即得。</p>
<p>于是只用证 <span class="tex-math">(*1)</span> 式。首先，需要寻找积分核，并验证 Standard Kernel 的估计：</p>
<p>证明的关键是用到了 <span class="tex-math">\Theta_t(1) = 0</span>，<span class="tex-math">Q_s(1) = 0</span>。</p>
<p>积分核为 <span class="tex-math tex-display">L_{t,s}(x, y) = \int_{\mathbb{R}^d} \theta_t(x, z)\,\psi_s(z - y)\,\mathrm{d}z.</span> 由于 <span class="tex-math">(y, z) \mapsto \psi_s(z - y)</span> 满足 ①’ 和 ②’ 中 <span class="tex-math">\delta = 1</span> 的情况，则只用证： <span class="tex-math tex-display">\begin{align*}
\sup_{x \in \mathbb{R}^d} \int_{\mathbb{R}^d} |L_{t,s}(x, y)|\,\mathrm{d}y &amp;\lesssim \min\left\{\frac{t}{s}, \frac{s}{t}\right\}^c, \qquad\text{(\textcircled{3})} \\
\sup_{y \in \mathbb{R}^d} \int_{\mathbb{R}^d} |L_{t,s}(x, y)|\,\mathrm{d}x &amp;\lesssim \min\left\{\frac{t}{s}, \frac{s}{t}\right\}^c, \qquad\text{(\textcircled{4})}
\end{align*}</span> 其中 <span class="tex-math">c = \dfrac{1}{4}\dfrac{\min(\delta, 1)}{d + \min(\delta, 1)}\min(\gamma, \delta, 1)</span>，就可用 Schur’s test 导出结果。</p>
<p>首先，我们观察到<a href="#fn20" class="footnote-ref" id="fnref20" role="doc-noteref"><sup>20</sup></a>， <span class="tex-math tex-display">\begin{align*}
s \le t \text{ 时，}\quad
&amp;\int_{\mathbb{R}^d} \frac{s^{-d}\min\left\{2, (t^{-1}|u|)^\gamma\right\}}{\left(1 + \dfrac{|u|}{s}\right)^{d + 1}} \,\mathrm{d}u
\lesssim_d \left(\frac{s}{t}\right)^{\frac{1}{2}\min\{\gamma, 1\}}, \\
t \le s \text{ 时，}\quad
&amp;\int_{\mathbb{R}^d} \frac{t^{-d}\min\left\{2, s^{-1}|u|\right\}}{\left(1 + \dfrac{|u|}{t}\right)^{d + \delta}} \,\mathrm{d}u
\lesssim_d \left(\frac{t}{s}\right)^{\frac{1}{2}\min\{\delta, 1\}}.
\end{align*}</span></p>
<p>现在，若 <span class="tex-math">s \le t</span>，我们用 <span class="tex-math">Q_s(1) = 0</span>（<span class="tex-math">\forall\, s &gt; 0</span>）可得， <span class="tex-math tex-display">\begin{align*}
|L_{t,s}(x, y)|
&amp;= \left|\int_{\mathbb{R}^d} \bigl(\theta_t(x, z) - \theta_t(x, y)\bigr)\psi_s(z - y)\,\mathrm{d}z\right| \\
&amp;\lesssim \int_{\mathbb{R}^d} \frac{\min\left\{2, \left(\dfrac{|z - y|}{t}\right)^\gamma\right\}}{t^d} \cdot \frac{s^{-d}}{\left(1 + \dfrac{|z - y|}{s}\right)^{d + 1}} \,\mathrm{d}z \\
&amp;\lesssim_d \frac{1}{t^d}\left(\frac{s}{t}\right)^{\frac{1}{2}\min\{\gamma, 1\}} \\
&amp;\lesssim_d \min\left\{\frac{1}{t}, \frac{1}{s}\right\}^d \min\left\{\frac{t}{s}, \frac{s}{t}\right\}^{\frac{1}{2}\min\{\gamma, \delta, 1\}}.
\end{align*}</span></p>
<p>类似，利用 <span class="tex-math">\Theta_t(1) = 0</span> 可在 <span class="tex-math">0 &lt; t \le s</span> 时有 <span class="tex-math tex-display">|L_{t,s}(x, y)| \lesssim \min\left\{\frac{1}{t}, \frac{1}{s}\right\}^d \min\left\{\frac{t}{s}, \frac{s}{t}\right\}^{\frac{1}{2}\min\{\gamma, \delta, 1\}}.</span></p>
<p>又<a href="#fn21" class="footnote-ref" id="fnref21" role="doc-noteref"><sup>21</sup></a>： <span class="tex-math tex-display">\begin{align*}
|L_{t,s}(x, y)|
&amp;\le \int_{\mathbb{R}^d} |\theta_t(x, z)|\,|\psi_s(z - y)|\,\mathrm{d}z \\
&amp;\lesssim \frac{\min\left\{\dfrac{1}{t}, \dfrac{1}{s}\right\}^d}{\left(1 + \min\left\{\dfrac{1}{t}, \dfrac{1}{s}\right\}|x - y|\right)^{d + \min\{\delta, 1\}}}.
\end{align*}</span> 因此，对 <span class="tex-math">\forall\, 0 &lt; \beta &lt; 1</span>， <span class="tex-math tex-display">|L_{t,s}(x, y)|
\lesssim \frac{\min\left\{\dfrac{s}{t}, \dfrac{t}{s}\right\}^{\frac{1}{2}\min\{\gamma, \delta, 1\}(1 - \beta)} \min\left\{\dfrac{1}{t}, \dfrac{1}{s}\right\}^d}{\left(1 + \min\left\{\dfrac{1}{t}, \dfrac{1}{s}\right\}|x - y|\right)^{(d + \min\{\delta, 1\})\beta}}.</span> 取 <span class="tex-math">\beta = \dfrac{d + \frac{1}{2}\min(\delta, 1)}{d + \min(\delta, 1)}</span>，对 <span class="tex-math">x</span> or <span class="tex-math">y</span> 积分即得。</p>
<h4 class="unnumbered" id="tb-定理">4. <span class="tex-math">T(b)</span> 定理</h4>
<p>现在将 <span class="tex-math">\Theta_s(1) = 0</span> 去掉，这需要引入如下定义：</p>
<p><strong>定义</strong> <span class="tex-math">b : \mathbb{R}^d \to \mathbb{C}</span> 有界，若还 <span class="tex-math">\exists\, C_0 &gt; 0</span> s.t. <span class="tex-math">\operatorname{Re} b(x) \ge C_0</span> 对 <span class="tex-math">\text{a.e.}\ x \in \mathbb{R}^d</span> 成立，则称 <span class="tex-math">b</span> 为堆积函数（accretive function）。</p>
<p>Thm 6.3.1 的证明将由下一引理完成。</p>
<p><strong>引理（Lemma 6.3.2）</strong> 设 <span class="tex-math">\theta_s</span> 如 6.3.1 所述，<span class="tex-math">\Theta_s</span> 为核为 <span class="tex-math">\theta_s</span> 的奇异积分算子。若存在堆积函数 <span class="tex-math">b</span> s.t. <span class="tex-math">\Theta_s(b) = 0</span> 对任何 <span class="tex-math">s &gt; 0</span> 成立，则 <span class="tex-math tex-display">\left(\int_0^\infty \|\Theta_s f\|_{L^2}^2 \frac{\,\mathrm{d}s}{s}\right)^{1/2} \lesssim_{b, d} \|f\|_{L^2},
\qquad \forall\, f \in L^2(\mathbb{R}^d).</span></p>
<p>若 Lemma 6.3.2 成立，则我们取 <span class="tex-math">b = 1 + \mathrm{i}A'</span>，并验证： <span class="tex-math tex-display">\begin{align*}
\Theta_s(1 + \mathrm{i}A')(x)
&amp;= \int_{\mathbb{R}} \frac{s\bigl(1 + \mathrm{i}A'(y)\bigr)}{\bigl(y - x + \mathrm{i}(A(y) - A(x)) + \mathrm{i}s\bigr)^2} \,\mathrm{d}y \\
&amp;= \left.\frac{-s}{y - x + \mathrm{i}(A(y) - A(x)) + \mathrm{i}s}\right|_{-\infty}^{+\infty} \\
&amp;= 0 - 0 = 0.
\end{align*}</span></p>
<p>完全胜利！</p>
<p>至此我们也能看见，在约化原积分时不丢掉 <span class="tex-math">1 + \mathrm{i}A'</span> 这项是有原因的。否则 <span class="tex-math">\Theta_s(1) \ne 0</span>，我们用不了 <span class="tex-math">T1</span> or <span class="tex-math">Tb</span> 定理。</p>
<p>下面来证明 Lem 6.3.2：</p>
<p><strong>证明：</strong> 设 <span class="tex-math">\Phi \ge 0</span> 是 Schwartz 函数，<span class="tex-math">\Phi_s(x) = s^{-d}\Phi(s^{-1}x)</span>，<span class="tex-math">\int \Phi = 1</span>。</p>
<p><span class="tex-math">P_s(f)(x) = \displaystyle\int_{\mathbb{R}^d} \Phi_s(x - y)f(y)\,\mathrm{d}y</span> 是恒等逼近<a href="#fn22" class="footnote-ref" id="fnref22" role="doc-noteref"><sup>22</sup></a>，<span class="tex-math">P_s(1) = 1</span>。</p>
<p>则： <span class="tex-math tex-display">\Theta_s = \bigl(\Theta_s - M_{\Theta_s(1)} P_s\bigr) + M_{\Theta_s(1)} P_s.</span> 这样，我们强行构造了 <span class="tex-math">\Theta_s - M_{\Theta_s(1)} P_s</span> 这个满足 <span class="tex-math">\widetilde{\Theta}_s(1) = 0</span> 的算子，因为 <span class="tex-math tex-display">\bigl(\Theta_s - M_{\Theta_s(1)} P_s\bigr)(1) = \Theta_s(1) - \Theta_s(1) P_s(1) = 0.</span> 于是，只用对 <span class="tex-math">M_{\Theta_s(1)} P_s</span> 进行估计。</p>
<p>而这只用证 <span class="tex-math tex-display">\begin{equation*}
|\Theta_s(1)(x)|^2 \frac{\,\mathrm{d}x\,\mathrm{d}s}{s} \quad \text{是 Carleson 测度}. \tag{$*$}
\end{equation*}</span> 此时我们会用到 <span class="tex-math">\Theta_s(b) = 0</span>。 <span class="tex-math tex-display">P_s(b)\Theta_s(1) = P_s(b)\Theta_s(1) - \Theta_s P_s(b) + \bigl(\Theta_s P_s(b) - \Theta_s b\bigr).</span> 这样只用证 <span class="tex-math tex-display">\begin{align*}
\bigl|\Theta_s(b)(x) - \Theta_s P_s(b)(x)\bigr|^2 \frac{\,\mathrm{d}x\,\mathrm{d}s}{s}, \qquad\text{(\textcircled{1})} \\
\bigl|\Theta_s P_s(b)(x) - P_s(b)(x)\Theta_s(1)(x)\bigr|^2 \frac{\,\mathrm{d}x\,\mathrm{d}s}{s} \qquad\text{(\textcircled{2})}
\end{align*}</span> 为 Carleson 测度即可。</p>
<p>若 ①、② 成立 <span class="tex-math">\implies \bigl|P_s(b)(x)\Theta_s(1)(x)\bigr|^2 \dfrac{\,\mathrm{d}x\,\mathrm{d}s}{s}</span> 也是 Carleson 测度。再利用 <span class="tex-math">b</span> 是堆积函数： <span class="tex-math tex-display">\begin{align*}
|P_s(b)| \ge \operatorname{Re} P_s(b) &amp;= P_s(\operatorname{Re} b) \\
&amp;\ge P_s(C_0) = C_0,
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
&amp;\implies |\Theta_s(1)(x)|^2 \le \frac{1}{C_0^2}\bigl|P_s(b)(x)\Theta_s(1)(x)\bigr|^2 \\
&amp;\implies (*)\text{ 是 Carleson 测度}. \qquad \checkmark
\end{align*}</span></p>
<p>先证 ①：</p>
<p><span class="tex-math">\Theta_s P_s</span> 的积分核为 <span class="tex-math tex-display">L_s(x, y) = \int_{\mathbb{R}^d} \theta_s(x, z)\,\Phi_s(z - y)\,\mathrm{d}z</span> 满足 <span class="tex-math">\times\times</span>、<span class="tex-math">\times\times</span><a href="#fn23" class="footnote-ref" id="fnref23" role="doc-noteref"><sup>23</sup></a>。</p>
<p>从而 <span class="tex-math">R_s = \Theta_s - \Theta_s P_s</span> 也满足。又 <span class="tex-math">R_s(1) = 0</span>，故 <span class="tex-math">R_s</span> 满足 Lem 6.3.1 的要求 <span class="tex-math">\implies</span> ① Carleson。</p>
<p>对 ②，令 <span class="tex-math">T_s(f)(x) = \Theta_s P_s(f)(x) - P_s(f)(x)\Theta_s(1)(x)</span><a href="#fn24" class="footnote-ref" id="fnref24" role="doc-noteref"><sup>24</sup></a>，其积分核 <span class="tex-math">L_s(x, y) - \Theta_s(1)(x)\Phi_s(x - y)</span> 也满足 <span class="tex-math">\times\times</span>、<span class="tex-math">\times\times</span>，且 <span class="tex-math">T_s(1) = 0</span>，再用 Lem 6.3.1 即可。</p>
<p><strong>注</strong> 若将 <span class="tex-math">\Theta_s</span> 换成 <span class="tex-math">\widetilde{\Theta}_s = \Theta_s M_{1 + \mathrm{i}A'}</span>，<span class="tex-math">\widetilde{\Theta}_s(1) = 0</span> 成立，但 <span class="tex-math">\operatorname{Ker}\widetilde{\Theta}_s</span> 不满足 <span class="tex-math">\times\times</span><a href="#fn25" class="footnote-ref" id="fnref25" role="doc-noteref"><sup>25</sup></a>。</p>
<p><span class="tex-math">T(b)</span> 定理证毕。 <span class="tex-math">\square</span></p>
<p>关于 Calderón 交换子估计、Cauchy 积分 <span class="tex-math">L^p</span> 有界性（Coifman–McIntosh–Meyer Thm），会用到仿积方法，它也是多线性调和分析的开端。Ref: Muscalu &amp; Schlag Vol 2 Ch 4，此处不作过多介绍！</p>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原件第一行外层积分限笔误写作 <span class="tex-math">\int_0^\infty</span>，结合定义及下一行拆分，应为 <span class="tex-math">\int_Q</span>。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn2"><p>严格估计中由 <span class="tex-math">|b_{Q_{k+1}^*} - b_{Q^*}| \lesssim (k+1)\|b\|_{\mathrm{BMO}}</span> 会在求和项中出现 <span class="tex-math">(k+1)</span> 因子，因 <span class="tex-math">\sum_{k=0}^\infty (k+1)2^{-k} &lt; \infty</span>，结论不变。<a href="#fnref2" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn3"><p>原件此处笔误写作 <span class="tex-math">f(x)g(y)</span>；结合前文 <span class="tex-math">Tf(x)=\int_{\mathbb{R}^d} K(x,y)f(y)\,\mathrm{d}y</span> 及后文对 <span class="tex-math">(*)</span> 式的应用，应为 <span class="tex-math">f(y)g(x)</span>。<a href="#fnref3" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn4"><p>此处为课堂笔记简写，意指先将 <span class="tex-math">Tf</span> 定义为测试函数空间 <span class="tex-math">C_{c,0}^\infty</span>（即 <span class="tex-math">C_c^\infty</span> 中积分为 <span class="tex-math">0</span> 的函数）上的线性泛函，见下文。<a href="#fnref4" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn5"><p>按此处记号 <span class="tex-math">\phi_j(x) = 2^{-jd}\phi(x/2^j)</span> 与 <span class="tex-math">\Delta_j = S_j - S_{j-1}</span>，裂项后得 <span class="tex-math">R_N = S_N T S_N - S_{-N-1} T S_{-N-1}</span>，故当 <span class="tex-math">N \to \infty</span> 时实际上有 <span class="tex-math">\langle R_N f, g \rangle \to -\langle Tf, g \rangle</span>（与 <span class="tex-math">\langle Tf, g \rangle</span> 仅差一负号，不影响后文 <span class="tex-math">L^2</span> 有界性论证；若取 <span class="tex-math">\Delta_j = S_{j-1} - S_j</span> 或 <span class="tex-math">\phi_j(x) = 2^{jd}\phi(2^j x)</span> 则无负号）。<a href="#fnref5" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn6"><p>原件此处漏写 <span class="tex-math">f</span>，写作 <span class="tex-math">\langle S_N T S_N, g \rangle \to 0</span>。<a href="#fnref6" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn7"><p>原件第一行末尾笔误作 <span class="tex-math">(x)</span>，实为 <span class="tex-math">(2^{-N}x)</span>。<a href="#fnref7" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn8"><p>原件如此；严格而言，<span class="tex-math">\Delta_j = S_j - S_{j-1}</span> 对应 <span class="tex-math">\psi = \phi - \phi_{-1}</span>（<span class="tex-math">\operatorname{Spt}\psi \subseteq B(0,1)</span>），而 <span class="tex-math">\psi = \phi - \phi_1</span> 对应 <span class="tex-math">\Delta_j = S_j - S_{j+1}</span>（<span class="tex-math">\operatorname{Spt}\psi \subseteq B(0,2)</span>，与后文第 11 页一致）。<a href="#fnref8" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn9"><p>原件此处笔误作 <span class="tex-math">2^j</span>，由 <span class="tex-math">\phi_j^x(u) = 2^{-jd}\phi((x-u)/2^j)</span> 对 <span class="tex-math">x</span> 求梯度应得因子 <span class="tex-math">2^{-j}</span>。<a href="#fnref9" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn10"><p>原件此处不等号方向笔误作 <span class="tex-math">|u - y| \le 2^{j+1}</span>。<a href="#fnref10" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn11"><p>原件末行系数笔误作 <span class="tex-math">2^{-j}</span>（壳层体积为 <span class="tex-math">O(2^j R^{d-1})</span>，而 <span class="tex-math">\int 2^{-jd}|\phi((v-x)/2^j)|\,\mathrm{d}v = \|\phi\|_{L^1}</span>，因 <span class="tex-math">j</span> 固定故不影响 <span class="tex-math">R \to \infty</span> 的极限）。<a href="#fnref11" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn12"><p>原件首行积分变量笔误作 <span class="tex-math">\,\mathrm{d}y</span>，次行已改正为 <span class="tex-math">\,\mathrm{d}x</span>。<a href="#fnref12" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn13"><p>原件此处笔误作 <span class="tex-math">\psi_j^x</span>。<a href="#fnref13" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn14"><p>原件此处笔误重复写作 <span class="tex-math">T_j T_k^*</span>。<a href="#fnref14" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn15"><p>原件此处将“由 Step 1 <span class="tex-math">\Rightarrow</span>”简记作“旧 <span class="tex-math">\Rightarrow</span>”，指代前文 Step 1 的结论。<a href="#fnref15" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn16"><p>原件此处写作“C–Z 核”，即 C–Z 算子。<a href="#fnref16" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn17"><p>原件第一行将绝对值符号误置于积分号外，写作 <span class="tex-math">\left|\int_{\mathbb{R}^d}\psi_t(x-z)\cdot\phi_t(z-y)\,\mathrm{d}z\right|</span>。<a href="#fnref17" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn18"><p>原手稿此处实指 <span class="tex-math">\widehat{\psi}</span> 支于 <span class="tex-math">\left\{\frac{1}{2} \le |\xi| \le 2\right\}</span>，从而 <span class="tex-math">\psi \in \mathcal{S}(\mathbb{R}^d)</span> 且 <span class="tex-math">\int \psi = 0</span>。<a href="#fnref18" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn19"><p>原手稿下式 <span class="tex-math">\lesssim</span> 下标将维数 <span class="tex-math">d</span> 写作 <span class="tex-math">n</span>（记作 <span class="tex-math">\lesssim_{n,\psi}</span>）。<a href="#fnref19" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn20"><p>原手稿第二式（<span class="tex-math">t \le s</span> 时）分子右上方多写了一个指数 <span class="tex-math">\gamma</span>（因 <span class="tex-math">\psi_s</span> 光滑故正则性指数为 <span class="tex-math">1</span>，与右端 <span class="tex-math">\frac{1}{2}\min\{\delta, 1\}</span> 吻合），且分母中 <span class="tex-math">|u|</span> 笔迹略似 <span class="tex-math">|w|</span>。<a href="#fnref20" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn21"><p>原手稿以下两式分子中将维数 <span class="tex-math">d</span> 写作 <span class="tex-math">n</span>；且第二式中将 <span class="tex-math">\min\left\{\frac{s}{t}, \frac{t}{s}\right\}</span> 笔误写为 <span class="tex-math">\min\left\{\frac{s}{t}, \frac{s}{t}\right\}</span>，并将分母略写作 <span class="tex-math">(\quad)^\beta</span>，此处均已据上下文补全修正。<a href="#fnref21" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn22"><p>原手稿此处略写作“恒逼近”。<a href="#fnref22" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn23"><p>原手稿此处及下页以占位符“<span class="tex-math">\times\times</span>、<span class="tex-math">\times\times</span>”代指前文（第 22 页）核函数条件①’ 与②’。<a href="#fnref23" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn24"><p>原手稿等式右端第一项略写作 <span class="tex-math">\Theta_s P_s(f)</span>。<a href="#fnref24" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn25"><p>指不满足前文核函数在 <span class="tex-math">y</span> 变元上的 Hölder 光滑性条件②’（因 <span class="tex-math">A' \in L^\infty</span> 未必 Hölder 连续）。<a href="#fnref25" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
