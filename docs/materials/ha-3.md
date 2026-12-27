---
pageClass: material-page
title: "调和分析第 3 讲　Calderón–Zygmund 奇异积分"
---

# 调和分析第 3 讲　Calderón–Zygmund 奇异积分

<div class="exam-links">

[全部资料](/materials/) · [调和分析](/math/harmonic-analysis/) · [下载 PDF（268 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/notes/pdf/ha-3.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/notes/ha-3.tex)

</div>

> **课程笔记**　奇异积分的有界性、Riesz 变换、分数阶积分与含权估计。 据 zhangjy9610.me 收录的 USTC 学习资料排印。

## Calderón–Zygmund 奇异积分

### 特例：Hilbert 变换与 Riesz 变换

<div class="exam-body" v-pre>
<p>首先，我们考虑一个问题：任给 <span class="tex-math">\mathbb{R}</span> 上的函数 <span class="tex-math">f \in L^p(\mathbb{R})</span>，能否找到上半平面的全纯函数 <span class="tex-math">F_f(z)</span>，使得 <span class="tex-math">\operatorname{Re}(F_f(z))</span> 限制在实轴上的取值为 <span class="tex-math">f</span>？</p>
<p>由于上半平面是单连通的，所以只须找出一个调和函数，其限制在实轴上取 <span class="tex-math">f</span>，再计算其共轭调和函数即可。</p>
<p><span class="tex-math">\forall f \in L^p(\mathbb{R})</span>，<span class="tex-math">1 \le p &lt; \infty</span>，我们知： <span class="tex-math tex-display">(P_y * f)(x) = \frac{y}{\pi} \int_{-\infty}^{+\infty} \frac{f(t)}{(x - t)^2 + y^2}\,\mathrm{d}t</span> 是上半平面的调和函数。且由于 Poisson 核是一族逼近恒等，故 <span class="tex-math">y \to 0^+</span> 时 <span class="tex-math">P_y * f \to f\ \text{a.e.}</span> 下面来求共轭调和函数。</p>
<p>注意到： <span class="tex-math tex-display">\begin{align*}
(P_y * f)(x) &amp;= \operatorname{Re}\left(\frac{\mathrm{i}}{\pi} \int_{-\infty}^{+\infty} \frac{f(t)}{(x - t) + \mathrm{i}y}\,\mathrm{d}t\right) \\
&amp;= \operatorname{Re}\left(\frac{\mathrm{i}}{\pi} \int_{-\infty}^{+\infty} \frac{f(t)}{z - t}\,\mathrm{d}t\right),
\end{align*}</span> 令 <span class="tex-math tex-display">F_f(z) = \frac{\mathrm{i}}{\pi} \int_{-\infty}^{+\infty} \frac{f(t)}{z - t}\,\mathrm{d}t,</span> 则 <span class="tex-math">F_f(z)</span> 为 <span class="tex-math">\mathbb{R}_+^2</span> 上的全纯函数（因 <span class="tex-math">\dfrac{\partial}{\partial \bar{z}} F_f(z) = 0</span>），且 <span class="tex-math">\operatorname{Re}(F_f(z)) = (P_y * f)(x)</span>。</p>
<p>而 <span class="tex-math tex-display">\operatorname{Im}\left(\frac{\mathrm{i}}{\pi} \int_{-\infty}^{+\infty} \frac{f(t)}{x - t + \mathrm{i}y}\,\mathrm{d}t\right) = \frac{1}{\pi} \int_{-\infty}^{+\infty} \frac{f(t)(x - t)}{(x - t)^2 + y^2}\,\mathrm{d}t.</span> 令 <span class="tex-math">Q_y(x) = \dfrac{1}{\pi}\dfrac{x}{x^2 + y^2}</span>，则 <span class="tex-math">\operatorname{Im}(F_f(z)) = (Q_y * f)(x)</span>。</p>
<p>至此，我们自然会问，<span class="tex-math">y \to 0^+</span> 时，<span class="tex-math">Q_y * f</span> 是否有点态的极限？</p>
<p><strong>定理 3.1（Thm 3.1.1）</strong> 设 <span class="tex-math">1 \le p &lt; \infty</span>，<span class="tex-math">\forall f \in L^p(\mathbb{R})</span>，我们有 <span class="tex-math tex-display">f * Q_\varepsilon- H_\varepsilon(f) \longrightarrow 0 \quad \text{as } \varepsilon\to 0^+, \quad \text{a.e.\ \&amp; } L^p,</span> 其中 <span class="tex-math tex-display">H_\varepsilon(f)(x) = \frac{1}{\pi} \int_{|y| &gt; \varepsilon} \frac{f(x - y)}{y}\,\mathrm{d}y.</span></p>
<p><strong>证明：</strong> 直接计算： <span class="tex-math tex-display">\begin{align*}
(Q_\varepsilon* f)(x) - \frac{1}{\pi}\int_{|t| \ge \varepsilon} \frac{f(x - t)}{t}\,\mathrm{d}t
&amp;= \frac{1}{\pi}\left(\int \frac{t}{t^2 + \varepsilon^2} f(x - t)\,\mathrm{d}t - \int_{|t| \ge \varepsilon} \frac{f(x - t)}{t}\,\mathrm{d}t\right) \\
&amp;\overset{t = \varepsilon s}{=} \frac{1}{\pi}(f * \psi_\varepsilon)(x),
\end{align*}</span> 其中 <span class="tex-math">\psi_\varepsilon(s) = \dfrac{1}{\varepsilon}\psi\left(\dfrac{s}{\varepsilon}\right)</span>，且 <span class="tex-math tex-display">\psi(s) =
\begin{cases}
\dfrac{s}{s^2 + 1} - \dfrac{1}{s}, &amp; |s| \ge 1, \\[8pt]
\dfrac{s}{s^2 + 1}, &amp; |s| &lt; 1.
\end{cases}</span> 而 <span class="tex-math">\int \psi = 0</span>，且<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a> <span class="tex-math tex-display">|\psi(s)| \le \Phi(s) =
\begin{cases}
\dfrac{1}{s^2 + 1}, &amp; |s| \ge 1, \\[6pt]
1, &amp; |s| &lt; 1.
\end{cases}</span> 从而 <span class="tex-math">\psi</span> 有径向递减、非负、可积的控制，故 <span class="tex-math tex-display">f * \psi_\varepsilon\longrightarrow 0 \quad \text{in } L^p \text{ and a.e.\ as } \varepsilon\to 0^+. </span></p>
<p>上面定义的 <span class="tex-math">H_\varepsilon(f)</span> 称作 <span class="tex-math">f</span> 的截断 Hilbert 变换。当 <span class="tex-math">f \in \mathcal{S}(\mathbb{R})</span> 时，<span class="tex-math">\lim_{\varepsilon\to 0^+} H_\varepsilon(f)</span> 是存在的，i.e. <span class="tex-math">H(f)(x) = \lim_{\varepsilon\to 0} H_\varepsilon(f)(x)</span>。</p>
<p><strong>习题</strong> 验证如上极限存在。（Hint：令分布 <span class="tex-math">W_0</span> 为 <span class="tex-math tex-display">\langle W_0, \varphi \rangle = \frac{1}{\pi}\lim_{\varepsilon\to 0} \int_{\varepsilon\le |x| \le 1} \frac{\varphi(x)}{x}\,\mathrm{d}x + \frac{1}{\pi}\int_{|x| &gt; 1} \frac{\varphi(x)}{x}\,\mathrm{d}x, \qquad \forall \varphi \in \mathcal{S}(\mathbb{R}),</span> 去证明 <span class="tex-math">W_0 \in \mathcal{S}'(\mathbb{R})</span>。提示：对第一项积分利用 <span class="tex-math">\dfrac{1}{x}</span> 在 <span class="tex-math">\varepsilon\le |x| \le 1</span> 上积分为 <span class="tex-math">0</span>，写成 <span class="tex-math">\dfrac{\varphi(x) - \varphi(0)}{x}</span>。）</p>
<p>可以计算， <span class="tex-math tex-display">H(\chi_{[a,b]})(x) = \frac{1}{\pi}\log\left(\frac{|x - a|}{|x - b|}\right).</span></p>
<p>下面我们来证明 Hilbert 变换的 <span class="tex-math">L^p</span> 有界性。</p>
<p><strong>定理 3.3（Thm 3.1.2）</strong> 当 <span class="tex-math">1 &lt; p &lt; \infty</span> 时，<span class="tex-math">\exists\, C_p &gt; 0</span>，s.t. <span class="tex-math tex-display">\|Hf\|_{L^p} \le C_p \|f\|_{L^p}, \qquad \forall f \in \mathcal{S}(\mathbb{R}).</span></p>
<p><strong>证明：</strong> <strong>Step 1：<span class="tex-math">L^2</span> 有界性。</strong> 我们应该考虑计算 <span class="tex-math">H</span> 对应的 Fourier 乘子是否有界，再利用 Plancherel 恒等式证得 <span class="tex-math">L^2</span> 有界。</p>
<p>Fix any <span class="tex-math">\varphi \in \mathcal{S}(\mathbb{R})</span>，则 <span class="tex-math tex-display">\begin{align*}
\langle \widehat{W_0}, \varphi \rangle = \langle W_0, \hat{\varphi} \rangle
&amp;= \frac{1}{\pi}\lim_{\varepsilon\to 0} \int_{|\xi| \ge \varepsilon} \hat{\varphi}(\xi)\frac{\,\mathrm{d}\xi}{\xi} \\
&amp;= \frac{1}{\pi}\lim_{\varepsilon\to 0} \int_{\varepsilon\le |\xi| \le \frac{1}{\varepsilon}} \int_{\mathbb{R}} \varphi(x) \mathrm{e}^{-2\pi\mathrm{i}x\xi}\,\mathrm{d}x \frac{\,\mathrm{d}\xi}{\xi} \\
&amp;= \lim_{\varepsilon\to 0} \int_{\mathbb{R}} \varphi(x) \left(\frac{1}{\pi}\int_{\varepsilon\le |\xi| \le \frac{1}{\varepsilon}} \mathrm{e}^{-2\pi\mathrm{i}x\xi}\frac{\,\mathrm{d}\xi}{\xi}\right)\,\mathrm{d}x \\
&amp;= \lim_{\varepsilon\to 0} \int_{\mathbb{R}} \varphi(x) \left(-\frac{\mathrm{i}}{\pi}\int_{\varepsilon\le |\xi| \le \frac{1}{\varepsilon}} \frac{\sin(2\pi x\xi)}{\xi}\,\mathrm{d}\xi\right)\,\mathrm{d}x.
\end{align*}</span></p>
<p>不难证明： <span class="tex-math tex-display">\left|-\frac{\mathrm{i}}{\pi}\int_{\varepsilon\le |\xi| \le \frac{1}{\varepsilon}} \frac{\sin(2\pi x\xi)}{\xi}\,\mathrm{d}\xi\right| \le C \qquad (\text{与 } \varepsilon\text{ 无关}).</span> <span class="tex-math">\varepsilon\to 0</span> 时，由控制收敛， <span class="tex-math tex-display">\begin{align*}
\langle \widehat{W_0}, \varphi \rangle
&amp;= \int_{\mathbb{R}} \varphi(x) \lim_{\varepsilon\to 0^+} \left(-\frac{\mathrm{i}}{\pi}\int_{\varepsilon\le |\xi| \le \frac{1}{\varepsilon}} \frac{\sin(2\pi x\xi)}{\xi}\,\mathrm{d}\xi\right)\,\mathrm{d}x \\
&amp;= \int_{\mathbb{R}} \varphi(x)(-\mathrm{i}\operatorname{sgn}x)\,\mathrm{d}x.
\end{align*}</span> 因此 <span class="tex-math">\widehat{W_0}(\xi) = -\mathrm{i}\operatorname{sgn}(\xi)</span>。于是，<span class="tex-math">\forall f \in \mathcal{S}(\mathbb{R})</span>，有 <span class="tex-math">\widehat{(Hf)}(\xi) = \hat{f}(\xi)(-\mathrm{i}\operatorname{sgn}\xi)</span>，从而 <span class="tex-math tex-display">\|\widehat{Hf}\|_{L^2} = \|\hat{f}\|_{L^2} \implies \|Hf\|_2 = \|f\|_2.</span></p>
<p>至此，我们已证得：<span class="tex-math">H : L^2 \to L^2</span> 是等距同构。又因 <span class="tex-math">(-\mathrm{i}\operatorname{sgn}\xi)^2 = -1</span>，我们可得 <span class="tex-math">H^* = -H</span>。</p>
<p><strong>Step 2：再生公式。</strong> 对实值 Schwartz 函数 <span class="tex-math">f</span>，有 <span class="tex-math tex-display">H(f)^2 = f^2 + 2H(f H(f)).</span> 由之前的讨论知，<span class="tex-math">f + \mathrm{i}H(f)</span> 可以全纯开拓到 <span class="tex-math">\mathbb{R}_+^2</span> 上，从而 <span class="tex-math tex-display">(f + \mathrm{i}H(f))^2 = f^2 - H(f)^2 + \mathrm{i}\cdot (2f H(f))</span> 也可。因此 <span class="tex-math">f^2 - H(f)^2</span> 在上半平面中可延拓为调和函数 <span class="tex-math">u</span>，<span class="tex-math">u</span> 的共轭调和函数 <span class="tex-math">v</span> 必有边值 <span class="tex-math">H(f^2 - H(f)^2)</span>，故 <span class="tex-math tex-display">H(f^2 - H(f)^2) = 2f H(f).</span> 据 <span class="tex-math">H^2 = -\mathrm{Id}</span>，两边再用 <span class="tex-math">H</span> 作用，即得 <span class="tex-math tex-display">H(f)^2 - f^2 = 2H(f H(f)).</span></p>
<p><strong>Step 3：<span class="tex-math">L^{2^k}</span> 有界性。</strong> <span class="tex-math">k = 1</span> 已证。设对某个 <span class="tex-math">k \in \mathbb{N}^+</span>，记 <span class="tex-math">p = 2^k</span>，有 <span class="tex-math">\|Hf\|_{L^{2^k}} \le C_p \|f\|_{L^{2^k}}</span>。则对实值 Schwartz 函数 <span class="tex-math">f</span>， <span class="tex-math tex-display">\begin{align*}
\|Hf\|_{L^{2^{k+1}}} &amp;\overset{p = 2^k}{=} \|(Hf)^2\|_{L^p}^{\frac{1}{2}} = \|f^2 + 2H(f H(f))\|_{L^p}^{\frac{1}{2}} \\
&amp;\le \left(\|f^2\|_{L^p} + \|2H(f H(f))\|_{L^p}\right)^{\frac{1}{2}} \\
&amp;\le \left(\|f\|_{L^{2p}}^2 + 2C_p \|f H(f)\|_{L^p}\right)^{\frac{1}{2}} \\
&amp;\le \left(\|f\|_{L^{2p}}^2 + 2C_p \|f\|_{L^{2p}} \|Hf\|_{L^{2p}}\right)^{\frac{1}{2}}.{}^{\ast}
\end{align*}</span> <a href="#fn2" class="footnote-ref" id="fnref2" role="doc-noteref"><sup>2</sup></a> 由此推出 <span class="tex-math tex-display">\left(\frac{\|Hf\|_{L^{2p}}}{\|f\|_{L^{2p}}}\right)^2 - 2C_p \frac{\|Hf\|_{L^{2p}}}{\|f\|_{L^{2p}}} - 1 \le 0 \implies \|Hf\|_{L^{2p}} \le C' \|f\|_{L^{2p}}.</span></p>
<p><strong>Step 4：</strong> 由 Riesz–Thorin 插值知，<span class="tex-math">2 \le p &lt; \infty</span> 时，<span class="tex-math">\|Hf\|_p \le C_p \|f\|_p</span>。</p>
<p>对 <span class="tex-math">1 &lt; p \le 2</span>， <span class="tex-math tex-display">\begin{align*}
\|Hf\|_{L^p} &amp;= \sup_{\|g\|_{L^{p'}} \le 1} |\langle Hf, g \rangle| \\
&amp;= \sup_{\|g\|_{L^{p'}} \le 1} \bigl|\langle f, \underbrace{H^* g}_{= -Hg} \rangle\bigr| \\
&amp;\le \sup_{\|g\|_{L^{p'}} \le 1} \|f\|_{L^p} \|H^* g\|_{L^{p'}} \overset{2 \le p' &lt; \infty}{\le} \|f\|_{L^p} \cdot C_{p'}.
\end{align*}</span></p>
<p>Hilbert 变换在 <span class="tex-math">\mathbb{R}^d</span> 中也有推广：对 <span class="tex-math">f \in \mathcal{S}(\mathbb{R}^d)</span>，令 <span class="tex-math tex-display">R_j(f)(x) = C_d \, \operatorname{p.v.} \int_{\mathbb{R}^d} \frac{x_j - y_j}{|x - y|^{d+1}} f(y)\,\mathrm{d}y, \qquad C_d = \frac{\Gamma\left(\frac{d+1}{2}\right)}{\pi^{\frac{d+1}{2}}},</span> <span class="tex-math">R_j(f)</span> 称作 <span class="tex-math">f</span> 的（第 <span class="tex-math">j</span> 个）Riesz 变换。用与之前相同的方法，可证得：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\widehat{R_j f}(\xi) = -\dfrac{\mathrm{i}\xi_j}{|\xi|}\hat{f}(\xi)</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">R_j : L^p \to L^p</span> 有界（<span class="tex-math">1 &lt; p &lt; \infty</span>）；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{j=1}^d R_j^2 = -\mathrm{Id}</span>。</p>
</dd>
</dl>
</div>

### Calderón–Zygmund 奇异积分

<div class="exam-body" v-pre>
<p>§3.1 中，我们证明了一类特殊的“奇异积分” Hilbert 变换具有 <span class="tex-math">L^p</span> 有界性。但在证明中，我们用到了 Hilbert 变换独有的性质（再生公式）。对具有一般形式的奇异积分，我们需要引入 Calderón–Zygmund 分解来证明其 <span class="tex-math">L^p</span> 有界性。</p>
<p><strong>定义</strong> 设 <span class="tex-math">K : \mathbb{R}^d \setminus \{0\} \to \mathbb{C}</span> 满足如下条件：存在常数 <span class="tex-math">B</span>，使得</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">|K(x)| \le \dfrac{B}{|x|^d}</span>，<span class="tex-math">\forall x \in \mathbb{R}^d \setminus \{0\}</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{|x| &gt; 2|y|} |K(x) - K(x - y)|\,\mathrm{d}x \le B</span>，<span class="tex-math">\forall y \ne 0</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{r &lt; |x| &lt; s} K(x)\,\mathrm{d}x = 0</span>，<span class="tex-math">\forall\, 0 &lt; r &lt; s &lt; \infty</span>。</p>
</dd>
</dl>
<p>此时称 <span class="tex-math">K</span> 为 Calderón–Zygmund 核。并定义 <span class="tex-math tex-display">Tf(x) = \lim_{\varepsilon\to 0} \int_{|x - y| \ge \varepsilon} K(x - y) f(y)\,\mathrm{d}y, \qquad \forall f \in \mathcal{S}(\mathbb{R}^d).</span></p>
<p>条件 (2) 称作 Hörmander 条件。实际上，若 <span class="tex-math tex-display">\text{(2')}\qquad |\nabla K(x)| \le \frac{B}{|x|^{d+1}}, \qquad \forall x \ne 0,</span> 成立，则 (2) 自动满足（至多相差仅依赖于维数 <span class="tex-math">d</span> 的常数因子）。</p>
<p><strong>验证（check）：</strong> Fix <span class="tex-math">x, y \in \mathbb{R}^d</span>，<span class="tex-math">|x| &gt; 2|y|</span>。<span class="tex-math">x</span> 与 <span class="tex-math">x - y</span> 用线段 <span class="tex-math">x - ty</span>（<span class="tex-math">0 \le t \le 1</span>）连接，且 <span class="tex-math">\{x - ty \mid 0 \le t \le 1\}</span> 含于 <span class="tex-math">B\left(x, \dfrac{|x|}{2}\right)</span>。因此<a href="#fn3" class="footnote-ref" id="fnref3" role="doc-noteref"><sup>3</sup></a> <span class="tex-math tex-display">\begin{align*}
|K(x) - K(x - y)| &amp;= \left|-\int_0^1 \nabla K(x - ty) \cdot y \,\mathrm{d}t\right| \\
&amp;\le \int_0^1 |\nabla K(x - ty)| \cdot |y|\,\mathrm{d}t \\
&amp;\le |y| \cdot B \cdot \left(\frac{|x|}{2}\right)^{-d-1}.
\end{align*}</span> 我们称满足 (1)、(2’)、(3) 的积分核为强 Calderón–Zygmund 核。</p>
<p>易见：Hilbert 变换中的 <span class="tex-math">K(x) = \dfrac{1}{x}</span> 与 Riesz 变换中的 <span class="tex-math">K_j(x) = \dfrac{x_j}{|x|^{d+1}}</span> 满足 (1)–(3) 条件，所以它们是 Calderón–Zygmund 奇异积分。它们甚至使 (1)、(2) 的 <span class="tex-math">\le</span> 达到了 sharp。</p>
<p>下面逐步证明 <span class="tex-math">T : L^p \to L^p</span> 有界（<span class="tex-math">1 &lt; p &lt; \infty</span>）。</p>
<p><strong>定理 3.5（Thm 3.2.1）</strong> <span class="tex-math">T : L^p \to L^p</span> 有界（<span class="tex-math">1 &lt; p &lt; \infty</span>），且 <span class="tex-math tex-display">\|T\|_{L^p \to L^p} \le CB,</span> 其中 <span class="tex-math">C</span> 仅与 <span class="tex-math">p, d</span> 有关。</p>
<p><strong>证明：</strong> 我们要证的实际上只有 <span class="tex-math">L^2</span> 有界性和弱 <span class="tex-math">(1,1)</span> 有界性，之后利用 Marcinkiewicz 插值和对偶即可完成。具体来说，我们要证：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><strong>Claim 1：</strong> <span class="tex-math">\|T\|_{2 \to 2} \le CB</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>Claim 2：</strong> <span class="tex-math">\mathcal{L}^d\{x \in \mathbb{R}^d \mid |Tf(x)| &gt; \lambda\} \le \dfrac{CB}{\lambda}\|f\|_{L^1}</span>，<span class="tex-math">\forall \lambda &gt; 0</span>。</p>
</dd>
</dl>
<p>若两个 Claim 均成立，则由 Marcinkiewicz 插值知：<span class="tex-math">1 &lt; p \le 2</span> 时，<span class="tex-math">T : L^p \to L^p</span> 有界；而 <span class="tex-math">2 \le p &lt; \infty</span> 时，<span class="tex-math">1 &lt; p' \le 2</span>。<span class="tex-math">\forall f, g \in \mathcal{S}(\mathbb{R}^d)</span>， <span class="tex-math tex-display">\langle Tf, g \rangle = \langle f, T^* g \rangle, \qquad (T^* g)(x) = \lim_{\varepsilon\to 0} \int_{|x - y| &gt; \varepsilon} K^*(x - y) g(y)\,\mathrm{d}y.</span> 易证得 <span class="tex-math">K^*(x) = \overline{K(-x)}</span>，从而 <span class="tex-math">K^*</span> 也满足 (1)–(3)。因此， <span class="tex-math tex-display">\begin{align*}
\|Tf\|_p &amp;= \sup_{\|g\|_{p'} \le 1} |\langle Tf, g \rangle| = \sup_{\|g\|_{p'} \le 1} |\langle f, T^* g \rangle| \\
&amp;\le \sup_{\|g\|_{p'} \le 1} \|f\|_p \|T^* g\|_{p'} \\
&amp;\le \|f\|_p \cdot CB,
\end{align*}</span> 从而得到 <span class="tex-math">T</span> 的 <span class="tex-math">L^p</span> 有界性。</p>
<p><strong>Claim 1 的证明：</strong> 我们对积分作截断：对 <span class="tex-math">0 &lt; r &lt; s &lt; \infty</span>，令 <span class="tex-math tex-display">(T_{r,s} f)(x) = \int_{\mathbb{R}^d} K(y)\chi_{\{r &lt; |y| &lt; s\}}(y) f(x - y)\,\mathrm{d}y,</span> <span class="tex-math tex-display">m_{r,s}(\xi) = \int_{\mathbb{R}^d} \mathrm{e}^{-2\pi\mathrm{i}x \cdot \xi} \chi_{\{r &lt; |x| &lt; s\}}(x) K(x)\,\mathrm{d}x.</span> 由 Plancherel 定理，只用证 <span class="tex-math tex-display">\begin{equation}
\sup_{0 &lt; r &lt; s} \|m_{r,s}\|_\infty \le CB. \tag{$*$}
\end{equation}</span> 若 <span class="tex-math">(*)</span> 成立，则 <span class="tex-math">\|T_{r,s}\|_{2 \to 2} = \|m_{r,s}\|_\infty \le CB</span> 对 <span class="tex-math">r, s</span> 一致成立。而 <span class="tex-math">\forall f \in \mathcal{S}(\mathbb{R}^d)</span>，有 <span class="tex-math tex-display">Tf(x) = \lim_{\substack{r \to 0 \\ s \to \infty}} (T_{r,s} f)(x), \qquad \forall x \in \mathbb{R}^d.</span> 由 Fatou 引理（不妨 <span class="tex-math">f \ge 0</span>）<a href="#fn4" class="footnote-ref" id="fnref4" role="doc-noteref"><sup>4</sup></a>知 <span class="tex-math">\|T\|_{2 \to 2} \le CB</span>。</p>
<p>为证 <span class="tex-math">(*)</span>，我们分高、低频估计。首先，对低频部分 <span class="tex-math">r &lt; |x| &lt; \dfrac{1}{|\xi|}</span>， <span class="tex-math tex-display">\begin{align*}
\left|\int_{r &lt; |x| &lt; \frac{1}{|\xi|}} \mathrm{e}^{-2\pi\mathrm{i}x \cdot \xi} K(x)\,\mathrm{d}x\right|
&amp;\overset{\text{利用 (3)}}{=} \left|\int_{r &lt; |x| &lt; |\xi|^{-1}} \left(\mathrm{e}^{-2\pi\mathrm{i}x \cdot \xi} - 1\right) K(x)\,\mathrm{d}x\right| \\
&amp;\le \int_{|x| &lt; |\xi|^{-1}} 2\pi |x| \cdot |\xi| \cdot |K(x)|\,\mathrm{d}x \\
&amp;\le 2\pi |\xi| \int_{|x| &lt; |\xi|^{-1}} \frac{B}{|x|^{d-1}}\,\mathrm{d}x \\
&amp;\le CB \cdot |\xi| \cdot |\xi|^{-1} = CB.
\end{align*}</span></p>
<p><span class="tex-math">|\xi| &gt; \dfrac{1}{|x|}</span> 的估计不能采用如上方法，因 <span class="tex-math">\dfrac{1}{|x|^d}</span> 在无穷远附近不可积！此时，我们采用一个“扰动”，这个小技巧在证明 Riemann–Lebesgue 引理时用过（Stein《Real Analysis》, Exe 3.22）： <span class="tex-math tex-display">\begin{align*}
\int_{s &gt; |x| &gt; |\xi|^{-1}} K(x) \mathrm{e}^{-2\pi\mathrm{i}x \cdot \xi}\,\mathrm{d}x
&amp;= -\int_{s &gt; |x| &gt; |\xi|^{-1}} K(x) \mathrm{e}^{-2\pi\mathrm{i}\left(x + \frac{\xi}{2|\xi|^2}\right) \cdot \xi}\,\mathrm{d}x \\
&amp;= -\int_{|\xi|^{-1} &lt; \left|x - \frac{\xi}{2|\xi|^2}\right| &lt; s} K\left(x - \frac{\xi}{2|\xi|^2}\right) \mathrm{e}^{-2\pi\mathrm{i}x \cdot \xi}\,\mathrm{d}x.
\end{align*}</span> 设上式左边为 <span class="tex-math">A</span>，则 <span class="tex-math tex-display">2A = \int_{s &gt; |x| &gt; |\xi|^{-1}} \left(K(x) - K\left(x - \frac{\xi}{2|\xi|^2}\right)\right) \mathrm{e}^{-2\pi\mathrm{i}x \cdot \xi}\,\mathrm{d}x + \underbrace{O(1)}_{\substack{\text{类似于 } |x| &lt; |\xi|^{-1} \\ \text{的估计方法即可}}},{}^{\ast}</span> <a href="#fn5" class="footnote-ref" id="fnref5" role="doc-noteref"><sup>5</sup></a> 从而 <span class="tex-math tex-display">\begin{align*}
|2A| &amp;\le \underbrace{\int_{|x| &gt; |\xi|^{-1}} \left|K(x) - K\left(x - \frac{\xi}{2|\xi|^2}\right)\right|\,\mathrm{d}x}_{\text{利用条件 (2)}} {} + CB \\
&amp;\le CB.
\end{align*}</span> Claim 1 证毕！</p>
<p>下面来证明 Claim 2，即 <span class="tex-math">T</span> 是弱 <span class="tex-math">(1,1)</span> 的，这需要用到 Calderón–Zygmund 分解：</p>
<p><u>Recall</u> Lemma 1.3.1：设 <span class="tex-math">f \in L^1(\mathbb{R}^d)</span>，<span class="tex-math">\lambda &gt; 0</span>，则 <span class="tex-math">f</span> 可分解为 <span class="tex-math">f = g + b</span>，满足：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><span class="tex-math">|g(x)| \le \lambda</span>；</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle b = \sum_{Q \in \mathcal{B}} \chi_Q f</span>；</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p><span class="tex-math">\mathcal{B} = \{Q\}</span> 是一列不交的方体，<span class="tex-math">\displaystyle \lambda &lt; \frac{1}{|Q|} \int_Q |f| \le 2^d \lambda</span>；</p>
</dd>
<dt><span>(iv)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle \left|\bigcup_{Q \in \mathcal{B}} Q\right| \le \frac{\|f\|_{L^1}}{\lambda}</span>。</p>
</dd>
</dl>
<p>现在令 <span class="tex-math tex-display">\begin{align*}
  f_1 &amp;= g + \sum_{Q \in \mathcal{B}} \chi_Q \frac{1}{|Q|} \int_Q f, \\
  f_2 &amp;= b - \sum_{Q \in \mathcal{B}} \chi_Q \frac{1}{|Q|} \int_Q f
       \overset{b = \sum_{Q \in \mathcal{B}} \chi_Q f}{=}
       \sum_{Q \in \mathcal{B}} \chi_Q \left(f - \frac{1}{|Q|} \int_Q f\right).
\end{align*}</span> 则<a href="#fn6" class="footnote-ref" id="fnref6" role="doc-noteref"><sup>6</sup></a>： <span class="tex-math tex-display">\begin{gather*}
  f = f_1 + f_2, \qquad \|f_1\|_\infty \le 2^d \lambda, \\
  \|f_2\|_1 \le 2\|f\|_1, \qquad \|f_1\|_1 \le \|f\|_1, \\
  \int_Q f_Q = 0, \qquad \forall Q \in \mathcal{B}.
\end{gather*}</span></p>
<p>于是： <span class="tex-math tex-display">\begin{align*}
  \mathcal{L}^d\bigl\{x \in \mathbb{R}^d \mid |Tf(x)| &gt; \lambda\bigr\}
  &amp;\le \mathcal{L}^d\left\{x \in \mathbb{R}^d \;\middle|\; |Tf_1(x)| &gt; \frac{\lambda}{2}\right\} \\
  &amp;\quad + \mathcal{L}^d\left\{x \in \mathbb{R}^d \;\middle|\; |Tf_2(x)| &gt; \frac{\lambda}{2}\right\} \\
  &amp;\le \frac{C}{\lambda^2}\|Tf_1\|_2^2 + \mathcal{L}^d\left\{x \in \mathbb{R}^d \;\middle|\; |Tf_2(x)| &gt; \frac{\lambda}{2}\right\}.
\end{align*}</span></p>
<p>首先： <span class="tex-math tex-display">\begin{align*}
  \frac{C}{\lambda^2}\|Tf_1\|_2^2
  &amp;\le \frac{C}{\lambda^2}\|f_1\|_2^2
   \le \frac{C}{\lambda^2}\|f_1\|_\infty \|f_1\|_1 \\
  &amp;\le \frac{C}{\lambda}\|f\|_1. \qquad \checkmark
\end{align*}</span></p>
<p>其次：对 <span class="tex-math">Tf_2</span> 的估计，我们需要对方体进行伸缩。</p>
<p><span class="tex-math">\forall Q \in \mathcal{B}</span>，令 <span class="tex-math">Q^*</span> 是以 <span class="tex-math">Q</span> 的中心为中心，边长为 <span class="tex-math">2\sqrt{d}</span> 倍 <span class="tex-math">Q</span> 的边长的方体，且各边与 <span class="tex-math">Q</span> 的各边平行。于是： <span class="tex-math tex-display">\begin{align*}
  \mathcal{L}^d\left\{x \in \mathbb{R}^d \;\middle|\; |Tf_2(x)| &gt; \frac{\lambda}{2}\right\}
  &amp;\le \mathcal{L}^d\left(\bigcup_{\mathcal{B}} Q^*\right)
     + \mathcal{L}^d\left\{x \in \mathbb{R}^d \setminus \bigcup_{\mathcal{B}} Q^* \;\middle|\; |Tf_2(x)| &gt; \frac{\lambda}{2}\right\} \\
  &amp;\le C \sum_{Q \in \mathcal{B}} |Q|
     + \frac{2}{\lambda} \int_{\mathbb{R}^d \setminus \bigcup Q^*} |Tf_2(x)|\,\mathrm{d}x \\
  &amp;\overset{\text{C--Z (iv)}}{\le} \frac{C}{\lambda}\|f\|_{L^1}
     + \frac{2}{\lambda} \sum_{Q \in \mathcal{B}} \int_{\mathbb{R}^d \setminus Q^*} |Tf_Q(x)|\,\mathrm{d}x.
\end{align*}</span></p>
<p>此时我们要利用 <span class="tex-math">\int f_Q = 0</span>，强行在 <span class="tex-math">Tf_Q</span> 中插入一项，造出可以用 ② 的形式。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/ha-3-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><span class="tex-math">\forall x \in \mathbb{R}^d \setminus Q^*</span>， <span class="tex-math tex-display">\begin{align*}
  Tf_Q(x) &amp;= \int_Q K(x-y) f_Q(y)\,\mathrm{d}y \\
          &amp;= \int_Q \Bigl(K(x-y) - K\bigl(x - \underbrace{y_Q}_{Q\text{ 的中心}}\bigr)\Bigr) f_Q(y)\,\mathrm{d}y.
\end{align*}</span> 因此： <span class="tex-math tex-display">\begin{align*}
  \int_{\mathbb{R}^d \setminus Q^*} |Tf_Q(x)|\,\mathrm{d}x
  &amp;\le \int_{\mathbb{R}^d \setminus Q^*} \int_Q |K(x-y) - K(x-y_Q)|\,|f_Q(y)|\,\mathrm{d}y\,\mathrm{d}x \\
  &amp;\le \int_Q \int_{\mathbb{R}^d \setminus Q^*} |K(x-y) - K(x-y_Q)|\,\mathrm{d}x\,|f_Q(y)|\,\mathrm{d}y.
\end{align*}</span> 而 <span class="tex-math">x \in \mathbb{R}^d \setminus Q^*</span>，<span class="tex-math">y \in Q</span>，有 <span class="tex-math">|x - y_Q| \ge 2|y - y_Q|</span>，从而<a href="#fn7" class="footnote-ref" id="fnref7" role="doc-noteref"><sup>7</sup></a> <span class="tex-math tex-display">\therefore\quad \int_{\mathbb{R}^d \setminus Q^*} \bigl|K\bigl(x - y_Q + (y - y_Q)\bigr) - K(x - y_Q)\bigr|\,\mathrm{d}x \le B.</span> 因此： <span class="tex-math tex-display">\text{上式} \le B \int_Q |f_Q(y)|\,\mathrm{d}y \le 2B \int_Q |f(y)|\,\mathrm{d}y.</span> 从而<a href="#fn8" class="footnote-ref" id="fnref8" role="doc-noteref"><sup>8</sup></a>： <span class="tex-math tex-display">\sum_{Q \in \mathcal{B}} \int_{\mathbb{R}^d \setminus Q^*} |Tf_Q(x)|\,\mathrm{d}x \le \frac{4B}{\lambda} \int |f(y)|\,\mathrm{d}y</span> <span class="tex-math tex-display">\implies \mathcal{L}^d\bigl\{x \mid |Tf(x)| &gt; \lambda\bigr\} \le \frac{C}{\lambda}\|f\|_{L^1}. \tag*{$\square$}</span></p>
<p>至此，我们证明了 <span class="tex-math">\forall f \in \mathcal{S}(\mathbb{R}^d)</span>，<span class="tex-math">\|Tf\|_{L^p} \le C(p,d) B \|f\|_p</span>。而 <span class="tex-math">\mathcal{S}(\mathbb{R}^d)</span> 在 <span class="tex-math">L^p</span> 中稠密，所以 <span class="tex-math">\|T\|_{L^p \to L^p} \le C(p,d) B</span>。 <span class="tex-math">\square</span></p>
<p>下面再证明奇异积分的 <span class="tex-math">C^\alpha</span> 有界性，这与 Schauder 估计有关。</p>
<p>设 <span class="tex-math">0 &lt; \alpha &lt; 1</span>， <span class="tex-math tex-display">[f]_\alpha = \sup_{x \neq y} \frac{|f(x) - f(y)|}{|x - y|^\alpha}, \qquad \|f\|_{C^\alpha} := \|f\|_\infty + [f]_\alpha.</span> 由于 <span class="tex-math">C^\alpha</span> 函数未必在 <span class="tex-math">\infty</span> 处衰减，所以在用奇异积分算子作用到 <span class="tex-math">C^\alpha</span> 函数上时，我们不妨设函数紧支，来避免可能出现的问题。</p>
<p><strong>定理 3.6（Thm 3.2.2）</strong> 设 <span class="tex-math">K</span> 为强 Calderón–Zygmund 核，<span class="tex-math">0 &lt; \alpha &lt; 1</span>，则 <span class="tex-math">\forall f \in C^\alpha</span> 且 <span class="tex-math">\operatorname{Spt} f \subset B(0,1)</span>，成立 <span class="tex-math tex-display">\|Tf\|_{C^\alpha} \le C(\alpha, d)\|f\|_{C^\alpha}.</span></p>
<p><strong>证明：</strong> 不妨 <span class="tex-math">\|f\|_{C^\alpha} \le 1</span>，<span class="tex-math">B = 1</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/ha-3-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p>则 <span class="tex-math">\forall |x| \le 2</span>， <span class="tex-math tex-display">\begin{align*}
  |Tf(x)| &amp;= \left|\int K(x-y) f(y)\,\mathrm{d}y\right| \\
          &amp;= \left|\int K(x-y)\bigl(f(y) - f(x)\bigr)\,\mathrm{d}y\right| \\
          &amp;\overset{|x-y| \le 3}{\le} \int_{|x-y| \le 3} |K(x-y)|\,|f(y) - f(x)|\,\mathrm{d}y
           \le \int_{|x-y| \le 3} |x-y|^{-d+\alpha}\,\mathrm{d}y \le C.
\end{align*}</span></p>
<p>另一方面，若 <span class="tex-math">|x| &gt; 2</span>，则 <span class="tex-math">\forall |y| &lt; 1</span>，<span class="tex-math">|x-y| \ge 1 \implies |K(x-y)| \le \frac{1}{|x-y|^d} \le 1</span>，从而 <span class="tex-math tex-display">|Tf(x)| = \left|\int K(x-y) f(y)\,\mathrm{d}y\right| \le \int |K(x-y)|\,|f(y)|\,\mathrm{d}y \le C.</span></p>
<p>现在设 <span class="tex-math">x'</span> 满足 <span class="tex-math">|x' - x| = \delta &lt; 1</span>，来估计 <span class="tex-math">[Tf]_\alpha</span>。</p>
<p><span class="tex-math tex-display">\begin{align*}
  |Tf(x) - Tf(x')|
  &amp;\le \left|\int_{|y| &lt; 3\delta} K(y)\bigl(f(x-y) - f(x'-y)\bigr)\,\mathrm{d}y\right| &amp;&amp; (\longrightarrow I_1) \\
  &amp;\quad + \left|\int_{|y| \ge 3\delta} K(y)\bigl(f(x-y) - f(x'-y)\bigr)\,\mathrm{d}y\right|. &amp;&amp; (\longrightarrow I_2)
\end{align*}</span> 对于 <span class="tex-math">I_1</span>，有<a href="#fn9" class="footnote-ref" id="fnref9" role="doc-noteref"><sup>9</sup></a>： <span class="tex-math tex-display">\begin{align*}
  I_1 &amp;\le \int_{|y| &lt; 3\delta} |K(y)|\,|f(x-y) - f(x)|\,\mathrm{d}y
         + \int_{|y| \le 3\delta} |K(y)|\cdot |f(x'-y) - f(x')|\,\mathrm{d}y \\
      &amp;\quad + \underbrace{\left|\int_{|y| &lt; 3\delta} K(y)\bigl(f(x) - f(x')\bigr)\,\mathrm{d}y\right|}_{=\, 0\text{（由 Cancellation）}} \\
      &amp;\le \int_{|y| &lt; 3\delta} |y|^{-d+\alpha}\,\mathrm{d}y \le C_d \delta^\alpha.
\end{align*}</span> 对于 <span class="tex-math">I_2</span>： <span class="tex-math tex-display">\begin{align*}
  I_2 &amp;= \int_{\mathbb{R}^d} \underbrace{\bigl(\chi_{\{|y| \ge 3\delta\}}(y)\,K(y)\bigr)}_{\text{记作 } K_\delta(y)} \bigl(f(x-y) - f(x'-y)\bigr)\,\mathrm{d}y \\
      &amp;= \int_{\mathbb{R}^d} |K_\delta(x-y) - K_\delta(x'-y)|\cdot |f(y) - f(x)|\,\mathrm{d}y.
\end{align*}</span> （注：<span class="tex-math">f(x)</span> 的出现仍是利用 Cancellation<a href="#fn10" class="footnote-ref" id="fnref10" role="doc-noteref"><sup>10</sup></a>。）</p>
<p>为使上式 <span class="tex-math">\neq 0</span> 时，需要 <span class="tex-math">|x-y| &gt; 3\delta</span>，<span class="tex-math">|x'-y| &gt; 3\delta</span>。<a href="#fn11" class="footnote-ref" id="fnref11" role="doc-noteref"><sup>11</sup></a>此时，上式 <span class="tex-math tex-display">\le \int_{|x-y| &gt; 3\delta} \frac{\delta |x-y|^\alpha}{|x-y|^{d+1}}\,\mathrm{d}y \le C \delta^\alpha.</span> 这样便完成了证明。</p>
<p><strong>注</strong> 在 §5 中，我们会用 Littlewood–Paley 理论给出另一证明。那个证明更加复杂，但好处是不需要 <span class="tex-math">|\nabla K(x)| \lesssim \frac{1}{|x|^{d+1}}</span> 的条件。</p>
</div>

### §3.3　齐次奇异积分核的点态收敛

<div class="exam-body" v-pre>
<p>之前证明奇异积分 <span class="tex-math">L^p</span> 有界性时，我们都是先对 <span class="tex-math">f \in \mathcal{S}(\mathbb{R}^d)</span> 证明，再将其延拓到 <span class="tex-math">L^p(\mathbb{R}^d)</span> 上。这是因为 <span class="tex-math">f \in \mathcal{S}(\mathbb{R}^d)</span> 时，<span class="tex-math">Tf(x)</span> 的逐点取值有意义，但 <span class="tex-math">f</span> 仅在 <span class="tex-math">L^p(\mathbb{R}^d)</span> 中时，<span class="tex-math">Tf(x)</span> 的逐点取值未必有意义。</p>
<p>于是，本节就是为了搞清楚：当 <span class="tex-math">T</span> 满足何种条件时，对 <span class="tex-math">f \in L^p(\mathbb{R}^d)</span>， <span class="tex-math tex-display">Tf(x) = \mathrm{P.V.} \int_{\mathbb{R}^d} K(x-y) f(y)\,\mathrm{d}y</span> 对（a.e.）<span class="tex-math">x \in \mathbb{R}^d</span> 有定义？</p>
<p>回忆：在 §1 中证明 Lebesgue 微分定理时，我们利用 Hardy–Littlewood 极大算子（同时也是 <span class="tex-math">\frac{1}{|B|}\int_B f</span> 这族算子的极大算子）来界住 <span class="tex-math">\limsup_{\varepsilon\to 0^+} T_\varepsilon- \liminf_{\varepsilon\to 0^+} T_\varepsilon</span>，之后去证明极大算子是弱 <span class="tex-math">L^1</span> 有界，使上、下极限不相等的集合为零测，便完成证明。</p>
<p>对奇异积分，我们要考虑的是 <span class="tex-math tex-display">T^* f(x) = \sup_{\varepsilon&gt; 0} \left|\int_{|y| &gt; \varepsilon} K(y) f(x-y)\,\mathrm{d}y\right|.</span> 我们希望用 Hardy–Littlewood 极大函数控制 <span class="tex-math">T^*</span>，再用弱 <span class="tex-math">L^1</span> 有界性完成证明。但遗憾的是，最终的结论并不是对任何奇异积分算子成立。我们会证明：<span class="tex-math">K(x)</span> 为度 <span class="tex-math">-d</span> 齐次核时，结论成立，即 <span class="tex-math tex-display">K(x) = \frac{\Omega(x/|x|)}{|x|^d} \quad (x \neq 0), \qquad
  \Omega : S^{d-1} \to \mathbb{C}\ \text{为 } C^1\text{ 函数}, \qquad
  \int_{S^{d-1}} \Omega(x)\,\sigma(\,\mathrm{d}x) = 0.</span> 特别地，Riesz 变换的积分核就是这样的积分核。易证，如上 <span class="tex-math">K(x)</span> 是 Calderón–Zygmund 奇异积分核。</p>
<p><strong>定理 3.8（Thm 3.3.1）</strong> 设 <span class="tex-math">K(x) = \dfrac{\Omega(x/|x|)}{|x|^d}</span> 如上所述，则 <span class="tex-math">\forall 1 \le p &lt; \infty</span>，<span class="tex-math">f \in L^p(\mathbb{R}^d)</span>， <span class="tex-math tex-display">Tf(x) = \lim_{\varepsilon\to 0} T_\varepsilon f = \lim_{\varepsilon\to 0} \int_{|x-y| \ge \varepsilon} K(x-y) f(y)\,\mathrm{d}y</span> 对 a.e. <span class="tex-math">x \in \mathbb{R}^d</span> 成立。</p>
<p><strong>证明：</strong> 令 <span class="tex-math">\displaystyle T^* f = \sup_{\varepsilon&gt; 0} \left|\int_{|y| &gt; \varepsilon} K(y) f(x-y)\,\mathrm{d}y\right|</span>。</p>
<p><u><u>Claim</u></u>： <span class="tex-math tex-display">(T^* f)(x) \le C_d \bigl(M(Tf)(x) + Mf(x)\bigr),</span> 其中 <span class="tex-math">C_d</span> 为某个仅与 <span class="tex-math">d</span> 有关的绝对常数。</p>
<p>特别地，<span class="tex-math">T^*</span> 强 <span class="tex-math">L^p</span>（<span class="tex-math">1 &lt; p &lt; \infty</span>），弱 <span class="tex-math">L^1</span> 有界。</p>
<p>若 Claim 成立，则我们考虑 <span class="tex-math tex-display">\Lambda(f)(x) = \left|\limsup_{\varepsilon\to 0} T_\varepsilon f(x) - \liminf_{\varepsilon\to 0} T_\varepsilon f(x)\right|.</span> 显然，<span class="tex-math">\Lambda(f) \le 2 T^* f</span>。令 <span class="tex-math tex-display">X = \bigl\{f \in L^p(\mathbb{R}^d) \mid \Lambda(f) = 0\bigr\} \subset L^p(\mathbb{R}^d).</span> 显然，<span class="tex-math">\mathcal{S}(\mathbb{R}^d) \subseteq X</span>，所以只用证 <span class="tex-math">X</span> 是 <span class="tex-math">L^p(\mathbb{R}^d)</span> 中的闭集即可。为此，设 <span class="tex-math">\{f_n\} \subseteq X</span>，<span class="tex-math">f_n \to f</span> in <span class="tex-math">L^p(\mathbb{R}^d)</span>，则 <span class="tex-math">\Lambda(f) = \Lambda(f - f_n)</span>。</p>
<p>当 <span class="tex-math">1 &lt; p &lt; \infty</span> 时<a href="#fn12" class="footnote-ref" id="fnref12" role="doc-noteref"><sup>12</sup></a>： <span class="tex-math tex-display">\begin{align*}
  \|\Lambda f\|_p &amp;= \|\Lambda(f - f_n)\|_p \le \|2 T^*(f - f_n)\|_p \\
  &amp;\le \|f - f_n\|_p \qquad \text{（因为 $T, M$ 均 $L^p$ 有界（$1 &lt; p &lt; \infty$））} \\
  &amp;\longrightarrow 0.
\end{align*}</span></p>
<p>当 <span class="tex-math">p = 1</span> 时： <span class="tex-math tex-display">\mathcal{L}^d\bigl\{x \mid |\Lambda f| &gt; \alpha\bigr\}
  \le \mathcal{L}^d\left\{x \;\middle|\; |T^*(f - f_n)| &gt; \frac{\alpha}{2}\right\}
  \le \frac{2C}{\alpha}\|f - f_n\|_{L^1} \longrightarrow 0, \qquad \forall \alpha &gt; 0.</span> <span class="tex-math">\implies \Lambda f = 0</span>。 <span class="tex-math tex-display">\left.\begin{array}{l}
    \implies X \overset{\text{闭}}{\subset} L^p \\
    \phantom{\implies\ } \mathcal{S} \subseteq X
  \end{array}\right\} \implies X = L^p(\mathbb{R}^d).</span> （上述归约证毕。）此时只用证 Claim 成立。</p>
<p><u>Recall</u>：若 <span class="tex-math">\{\phi_\varepsilon\}_{\varepsilon&gt; 0}</span> 为一族逼近恒等，且 <span class="tex-math">\phi</span> 有径向、递减、非负、可积的控制，则 <span class="tex-math tex-display">\sup_{\varepsilon&gt; 0} |\phi_\varepsilon* f| \le C M(f).</span> 所以我们可以尝试利用此定理。</p>
<p>令 <span class="tex-math">\widetilde{K}(x) = K(x)\chi_{\{|x| \ge 1\}}</span>，<span class="tex-math">\widetilde{K}_\varepsilon(x) = \dfrac{1}{\varepsilon^d} K\left(\dfrac{x}{\varepsilon}\right) = K(x)\chi_{\{|x| \ge \varepsilon\}}</span>。<a href="#fn13" class="footnote-ref" id="fnref13" role="doc-noteref"><sup>13</sup></a></p>
<p>选取 bump 函数 <span class="tex-math">\varphi \in C_0^\infty(\mathbb{R}^d)</span>，<span class="tex-math">\varphi \ge 0</span>，<span class="tex-math">\int \varphi\,\mathrm{d}x = 1</span>。令 <span class="tex-math tex-display">\Phi = \underbrace{\varphi * K}_{\text{由 }\varphi\text{ 的定义知，}\varphi * K\text{ 有定义}} - \widetilde{K}.</span> 则 <span class="tex-math tex-display">\begin{align*}
  \Phi_\varepsilon&amp;= (\varphi * K)_\varepsilon- \widetilde{K}_\varepsilon\\
            &amp;= \varphi_\varepsilon* K_\varepsilon- \widetilde{K}_\varepsilon
             \xlongequal{K\text{ 度 }-d\text{ 齐次}} \varphi_\varepsilon* K - \widetilde{K}_\varepsilon.
\end{align*}</span> <span class="tex-math">\therefore\ \forall f \in \mathcal{S}(\mathbb{R}^d)</span>，有<a href="#fn14" class="footnote-ref" id="fnref14" role="doc-noteref"><sup>14</sup></a> <span class="tex-math tex-display">K_\varepsilon* f = \varphi_\varepsilon* (K * f) - \Phi_\varepsilon* f.</span> 所以，由 <span class="tex-math">\cdots</span> 可得， <span class="tex-math tex-display">T^* f \le C\bigl(M(Tf) + M(f)\bigr). </span></p>
<p>接下来我们简要说明一下，取 <span class="tex-math">K(x) = \dfrac{\Omega(x/|x|)}{|x|^d}</span> 是有道理的。</p>
<p>C–Z 奇异积分是卷积 <span class="tex-math">Tf = K * f</span>，若从乘子角度考虑，我们可以写成 <span class="tex-math">Tf = (\widehat{K}\widehat{f})^\vee</span>。因此，我们令 <span class="tex-math">T_m f = (m\widehat{f})^\vee</span>，其中 <span class="tex-math">m</span> 为度 <span class="tex-math">0</span> 齐次，<span class="tex-math">m \in C^\infty(\mathbb{R}^d \setminus \{0\})</span>。此时若 <span class="tex-math">f \in \mathcal{S}(\mathbb{R}^d)</span>，则 <span class="tex-math">T_m f = m^\vee * f</span>，<span class="tex-math">m^\vee \in \mathcal{S}'(\mathbb{R}^d)</span>。</p>
<p>由 <span class="tex-math">m</span> 度 <span class="tex-math">0</span> 齐次知 <span class="tex-math">K = m^\vee</span> 为度 <span class="tex-math">-d</span> 齐次，故 <span class="tex-math">\forall \lambda &gt; 0</span>， <span class="tex-math tex-display">\begin{align*}
  \bigl\langle \widehat{m(\lambda \cdot)}, \varphi \bigr\rangle
  &amp;= \bigl\langle m, \lambda^{-d}\widehat{\varphi}(\lambda^{-1}\cdot) \bigr\rangle
   = \bigl\langle m, \widehat{\varphi(\lambda \cdot)} \bigr\rangle \\
  &amp;= \bigl\langle \widehat{m}, \varphi(\lambda \cdot) \bigr\rangle
   = \bigl\langle \lambda^{-d}\widehat{m}(\lambda^{-1}\cdot), \varphi \bigr\rangle,
  \qquad \forall \varphi \in \mathcal{S}(\mathbb{R}^d).
\end{align*}</span> 特别地，常值函数度 <span class="tex-math">0</span> 齐次，把它选为 <span class="tex-math">m</span>，则 <span class="tex-math">m^\vee = c\delta</span> 为度 <span class="tex-math">-d</span> 齐次的分布。</p>
<p>下面我们对由乘子构造的积分核给出一个刻画。</p>
<p><strong>命题 3.9（Prop 3.3.1）</strong> 设 <span class="tex-math">m \in C^\infty(\mathbb{R}^d \setminus \{0\})</span> 为度 <span class="tex-math">0</span> 齐次，令 <span class="tex-math tex-display">\langle m \rangle_{S^{d-1}} := \frac{1}{|S^{d-1}|} \int_{S^{d-1}} m(x)\,\sigma(\,\mathrm{d}x),</span> 则 <span class="tex-math">\widehat{m} \in \mathcal{S}'(\mathbb{R}^d)</span>，且 <span class="tex-math tex-display">\widehat{m} = \langle m \rangle_{S^{d-1}} \delta_0 + \mathrm{P.V.}\, K_\Omega,</span> 其中 <span class="tex-math tex-display">K_\Omega = \frac{\Omega(x/|x|)}{|x|^d}, \qquad \langle \Omega \rangle_{S^{d-1}} = 0, \qquad \Omega \in C^\infty(S^{d-1}).</span></p>
<p><strong>证明：</strong> 不妨 <span class="tex-math">\langle m \rangle = 0</span>，令 <span class="tex-math">u_j = \partial_j^d m \in \mathcal{S}'(\mathbb{R}^d)</span>，则 <span class="tex-math">u_j</span> 度 <span class="tex-math">-d</span> 次齐次<a href="#fn15" class="footnote-ref" id="fnref15" role="doc-noteref"><sup>15</sup></a>，<span class="tex-math">\langle u_j \rangle_{S^{d-1}} = 0</span>。从而 <span class="tex-math">u_j</span> 的积分主值存在，且 <span class="tex-math tex-display">\begin{equation*}
  u_j = \mathrm{p.v.}\, u_j + \underbrace{\sum_{\alpha} c_{\alpha} \partial^{\alpha} \delta_0}_{\text{有限和}}. \tag{$*$}
\end{equation*}</span> <span class="tex-math">(*)</span> 的成立是因为：<span class="tex-math">\forall u, v \in \mathcal{S}'</span>，若满足 <span class="tex-math">\forall \varphi \in \mathcal{S}</span>（<span class="tex-math">\operatorname{spt} \varphi \subseteq \mathbb{R}^d \setminus \{0\}</span>），<span class="tex-math">\langle u, \hat{\varphi} \rangle = \langle v, \hat{\varphi} \rangle</span>，则 <span class="tex-math">u - v</span> 是一个多项式。从而 <span class="tex-math tex-display">\hat{u} - \hat{v} = \sum_{\alpha} c_{\alpha} \partial^{\alpha} \delta_0.</span> （本质上是：支于原点的分布必是 <span class="tex-math">\delta_0</span> 及其各阶分布导数的有限线性组合；此时 <span class="tex-math">u_j</span> 与 <span class="tex-math">\mathrm{p.v.}\, u_j</span> 之差就是支于原点的分布 <span class="tex-math">\implies</span> 相差 <span class="tex-math">\sum_{\alpha} c_{\alpha} \partial^{\alpha} \delta_0</span>。）</p>
<p>又因 <span class="tex-math">u_j</span> 度 <span class="tex-math">-d</span> 齐次，<span class="tex-math">\therefore \sum_{\alpha} c_{\alpha} \partial^{\alpha} \delta_0</span> 只能是 <span class="tex-math">c_j \delta_0</span>， <span class="tex-math tex-display">\implies \widehat{u_j} = \underbrace{\widehat{\mathrm{p.v.}\, u_j}}_{\in C^{\infty}(\mathbb{R}^d \setminus \{0\}),\;\text{度 } 0 \text{ 齐次}} + c_j.</span> check：<span class="tex-math">\exists \chi(\xi)</span> 支于 <span class="tex-math">0</span> 附近，<span class="tex-math">C_0^{\infty}</span> 且径向。<span class="tex-math">\forall x \neq 0</span>，<a href="#fn16" class="footnote-ref" id="fnref16" role="doc-noteref"><sup>16</sup></a> <span class="tex-math tex-display">\begin{align*}
  \widehat{\mathrm{p.v.}\, u_j}(x) &amp;= \int_{\mathbb{R}^d} \partial_j^d m(\xi)\, \chi(\xi)\left(\mathrm{e}^{-2\pi \mathrm{i}x \cdot \xi} - 1\right) \,\mathrm{d}\xi \\
  &amp;\quad + \sum_{k=1}^{d} \frac{x_k}{2\pi \mathrm{i}|x|^2} \int_{\mathbb{R}^d} \partial_k \Bigl(\partial_j^d m(\xi)\bigl(1 - \chi(\xi)\bigr)\Bigr) \mathrm{e}^{-2\pi \mathrm{i}x \cdot \xi} \,\mathrm{d}\xi.
\end{align*}</span> 由于 <span class="tex-math">\hat{m}</span> 度 <span class="tex-math">-d</span> 齐次，<span class="tex-math">\therefore</span> 令 <span class="tex-math">\hat{m}(x) = \dfrac{\Omega(x/|x|)}{|x|^d}</span>（<span class="tex-math">x \neq 0</span>），<span class="tex-math">\Omega \in C^{\infty}(S^{d-1})</span>。</p>
<p>设 <span class="tex-math">\varphi \in \mathcal{S}(\mathbb{R}^d)</span>，径向，则<a href="#fn17" class="footnote-ref" id="fnref17" role="doc-noteref"><sup>17</sup></a> <span class="tex-math tex-display">\langle \hat{m}, \varphi \rangle = \langle m, \hat{\varphi} \rangle = \int_0^{\infty} \int_{S^{d-1}} m(\rho\omega)\,\underbrace{\hat{\varphi}(\rho\omega)}_{\text{radial，可写出来}} \,\mathrm{d}S_{\omega} \,\mathrm{d}\rho = 0 \qquad \bigl(\text{因 } \langle m \rangle_{S^{d-1}} = 0\bigr).</span> <span class="tex-math">\therefore \langle \Omega \rangle_{S^{d-1}} = 0</span>， <span class="tex-math tex-display">\implies \hat{m} - \mathrm{p.v.}\, K_{\Omega} \text{ 支于 } 0,\quad \text{从而是 } \sum_{\alpha} c_{\alpha} \partial^{\alpha} \delta_0.</span> 再用 <span class="tex-math">\hat{m}</span> 度 <span class="tex-math">-d</span> 齐次知，<span class="tex-math">\hat{m} - \mathrm{p.v.}\, K_{\Omega} = c \cdot \delta_0</span>。两边在 <span class="tex-math">S^{d-1}</span> 积分有 <span class="tex-math">c = \langle m \rangle_{S^{d-1}}</span>。</p>
</div>

## §3.4　 Riesz 变换与分数阶积分

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\Delta u = f</span> in <span class="tex-math">\mathbb{R}^d</span>，<span class="tex-math">f \in \mathcal{S}(\mathbb{R}^d)</span>。由 PDE 理论知， <span class="tex-math tex-display">\left.\begin{aligned}
    d &amp;= 2 \text{ 时，} &amp; u(x) &amp;= C_2 \int_{\mathbb{R}^2} \log(|x-y|)\, f(y) \,\mathrm{d}y, \\[4pt]
    d &amp;\ge 3 \text{ 时，} &amp; u(x) &amp;= C_d \int_{\mathbb{R}^d} \frac{f(y)}{|x-y|^{d-2}} \,\mathrm{d}y
  \end{aligned}\right\} \quad \text{是 } \Delta u = f \text{ 的解。}</span> 积分核 <span class="tex-math">\log|x|</span>，<span class="tex-math">|x|^{2-d}</span> 称作牛顿位势。</p>
<p>求导后，可验证：</p>
<p><span class="tex-math">d \ge 3</span> 时， <span class="tex-math tex-display">\frac{\partial^2 u(x)}{\partial x_i \partial x_j} = C_d \underbrace{\int_{\mathbb{R}^d}}_{\text{作为积分主值存在}} K_{ij}(x-y)\, f(y) \,\mathrm{d}y + \frac{1}{d} \delta_{ij} f(x),</span> 其中 <span class="tex-math tex-display">K_{ij}(x) = \begin{cases}
    \dfrac{x_i x_j}{|x|^{d+2}}, &amp; i \neq j, \\[10pt]
    \dfrac{x_i^2 - d^{-1}|x|^2}{|x|^{d+2}}, &amp; i = j.
  \end{cases}</span> <span class="tex-math">d = 2</span> 时<a href="#fn18" class="footnote-ref" id="fnref18" role="doc-noteref"><sup>18</sup></a>， <span class="tex-math tex-display">K_{ij}(x) = \begin{cases}
    \dfrac{1}{|x|^2} - \dfrac{2x_i^2}{|x|^4}, &amp; i = j, \\[10pt]
    \dfrac{-2x_i x_j}{|x|^4}, &amp; i \neq j.
  \end{cases}</span> 可以看见 <span class="tex-math">K_{ij}(x)</span> 是 C-Z 积分核。 <span class="tex-math tex-display">K_i(x) = \partial_i \!\left(\frac{1}{|x|^{d-1}}\right) = c_d \cdot \frac{x_i}{|x|^{d+1}}</span> 也为 C-Z 积分核。</p>
<p>设 <span class="tex-math">K_i, K_{ij}</span> 对应的 C-Z 算子为 <span class="tex-math">R_i, R_{ij}</span>，则 <span class="tex-math">R_i</span> 被称为 Riesz 变换。 <span class="tex-math tex-display">R_{ij}(\Delta \varphi) = \frac{\partial^2 \varphi}{\partial x_i \partial x_j}, \qquad \forall \varphi \in \mathcal{S}(\mathbb{R}^d).</span> 从而我们有椭圆 <span class="tex-math">W^{2,p}</span> 估计：</p>
<p><strong>推论 3.4.1（Corollary 3.4.1）</strong><span class="tex-math">u \in \mathcal{S}(\mathbb{R}^d)</span>，则 <span class="tex-math tex-display">\begin{align*}
  \sup_{1 \le i,j \le d} \left\| \frac{\partial^2 u}{\partial x_i \partial x_j} \right\|_{L^p(\mathbb{R}^d)} &amp;\le C_{p,d} \|\Delta u\|_{L^p(\mathbb{R}^d)}, \qquad 1 &lt; p &lt; \infty, \\
  \sup_{1 \le i,j \le d} \left[ \frac{\partial^2 u}{\partial x_i \partial x_j} \right]_{\alpha} &amp;\le C_{\alpha,d} [\Delta u]_{\alpha}, \qquad 0 &lt; \alpha &lt; 1.
\end{align*}</span> 推论 3.4.1 第 2 个式子为 Schauder 估计的雏形。</p>
<p>下面我们证明 <span class="tex-math">p = 1, \infty</span> 都不对。</p>
<p>不妨 <span class="tex-math">d \ge 3</span>，设 <span class="tex-math">\Phi_d</span> 为牛顿位势，<span class="tex-math">\Delta \Phi_d = \delta_0 \in L^1(\mathbb{R}^d)</span>（注：【原件此处模糊】形式上正确）。但 <span class="tex-math tex-display">\frac{\partial^2 \Phi_d}{\partial x_i \partial x_j} = K_{ij} = \begin{cases}
    \dfrac{x_i x_j}{|x|^{d+2}}, &amp; i \neq j, \\[10pt]
    \dfrac{x_i^2 - \frac{1}{d}|x|^2}{|x|^{d+2}}, &amp; i = j
  \end{cases} \notin L^1\bigl(B(0,1)\bigr).</span> 下面推进一下细节：</p>
<p>设 <span class="tex-math">\varphi \ge 0</span>，<span class="tex-math">\{\varphi_{\varepsilon}\}_{\varepsilon&gt; 0}</span> 为一族逼近恒等，<span class="tex-math">\chi \in C_0^{\infty}(\mathbb{R}^d)</span>，<span class="tex-math">\chi(0) \neq 0</span> 是一个 bump function。令 <span class="tex-math tex-display">u_{\varepsilon}(x) := (\varphi_{\varepsilon} * \Phi_d)(x) \cdot \chi(x).</span> 则<a href="#fn19" class="footnote-ref" id="fnref19" role="doc-noteref"><sup>19</sup></a> <span class="tex-math tex-display">\Delta u_{\varepsilon} = (\Delta \varphi_{\varepsilon} * \Phi_d)(x)\, \chi(x) + \underbrace{\varphi_{\varepsilon}}_{1} * \underbrace{\Phi_d(x)}_{1}\,\underbrace{\Delta \chi(x)}_{\infty} + 2(\nabla \varphi_{\varepsilon} * \Phi_d)(x) \cdot \nabla \chi(x).</span> 从而<a href="#fn20" class="footnote-ref" id="fnref20" role="doc-noteref"><sup>20</sup></a> <span class="tex-math tex-display">\|\Delta u_{\varepsilon}\|_1 \lesssim \|\chi\|_{W^{2,\infty}} \underbrace{\|\varphi_{\varepsilon}\|_{L^1}}_{\text{Poincar\'e}} \|\Phi_d\|_{L^1(B(0,R))} \lesssim 1, \qquad \forall \varepsilon&gt; 0 \text{ 对。}</span> 但 <span class="tex-math tex-display">\limsup_{\varepsilon\to 0} \left\|\frac{\partial^2 u_{\varepsilon}}{\partial x_i \partial x_j}\right\|_{L^1} = \infty.</span> <span class="tex-math">\therefore L^1</span> 无有界性。<span class="tex-math">L^{\infty}</span> 也无（显然）。</p>
<p>最后，再看一种特殊的奇异积分。对 <span class="tex-math">0 &lt; \alpha &lt; d</span>，令 <span class="tex-math tex-display">(I_{\alpha} f)(x) = \int_{\mathbb{R}^d} |x-y|^{\alpha - d} f(y) \,\mathrm{d}y, \qquad f \in \mathcal{S}(\mathbb{R}^d).</span> <span class="tex-math">I_{\alpha}</span> 称作 Riesz 位势。</p>
<p><strong>定理 3.4.1（Thm 3.4.1）</strong><span class="tex-math">0 &lt; \alpha &lt; d</span>，<span class="tex-math">1 \le p &lt; q &lt; \infty</span>，<span class="tex-math">\dfrac{1}{q} = \dfrac{1}{p} - \dfrac{\alpha}{d}</span>，则：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">f \in L^p(\mathbb{R}^d)</span>，<span class="tex-math">I_{\alpha}(f)</span> 对 a.e. <span class="tex-math">x</span> 绝对收敛；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">p &gt; 1</span>，则 <span class="tex-math">\|I_{\alpha} f\|_q \le A_{p,q} \|f\|_p</span>。</p>
</dd>
</dl>
<p><strong>推论 3.4.2（H-L-S 不等式）</strong><span class="tex-math">0 \le s &lt; d/2</span>，<span class="tex-math">\dfrac{1}{2} - \dfrac{1}{q} = \dfrac{s}{d}</span>，则 <span class="tex-math tex-display">\|f\|_{L^q(\mathbb{R}^d)} \lesssim_{s,d} \|f\|_{\dot{H}^s(\mathbb{R}^d)}, \qquad \forall f \in \mathcal{S}(\mathbb{R}^d).</span></p>
<p><strong>证明：</strong> 令 <span class="tex-math">g = (-\Delta)^{s/2} f</span>，则 <span class="tex-math">f = I_s \cdot g</span>，套用定理 3.4.1 即可。</p>
<p><strong>定理 3.4.1 的证明：</strong> (1) 令 <span class="tex-math">K(x) = |x|^{-d+\alpha}</span>，对 <span class="tex-math">T \colon f \longmapsto K * f</span>，分解 <span class="tex-math">K = K_1 + K_{\infty}</span>，其中 <span class="tex-math tex-display">K_1 = K(x)\,\chi_{\{|x| \le \mu\}}, \qquad K_{\infty} = K(x)\,\chi_{\{|x| &gt; \mu\}}.</span> <span class="tex-math">K_1 * f</span> a.e. 绝对收敛，因为 <span class="tex-math">K_1 \in L^1(\mathbb{R}^d)</span>，<span class="tex-math">f \in L^p(\mathbb{R}^d) \implies K_1 * f \in L^p(\mathbb{R}^d)</span>。</p>
<p>而 <span class="tex-math tex-display">\int |K_{\infty}|^{p'} = \int_{|x| \ge \mu} |x|^{(-d+\alpha)p'} \,\mathrm{d}x &lt; \infty,</span> 这是因为 <span class="tex-math">(-d+\alpha)p' &lt; -d \iff q &lt; \infty</span>。<span class="tex-math">\therefore</span> a.e. 绝对收敛。</p>
<p>(2) <span class="tex-math tex-display">\begin{align*}
  \mathcal{L}^d\{x : |K * f| &gt; 2\lambda\} &amp;\le \mathcal{L}^d\{x : |K_1 * f| &gt; \lambda\} + \mathcal{L}^d\{x : |K_{\infty} * f| &gt; \lambda\} \\
  &amp;\le \frac{\|K_1 * f\|_p^p}{\lambda^p} + \mathcal{L}^d\{x : |K_{\infty} * f| &gt; \lambda\} \\
  &amp;\le C \cdot \frac{\mu^{\alpha p}}{\lambda^p} + \mathcal{L}^d\{x : |K_{\infty} * f| &gt; \lambda\}.
\end{align*}</span> 而 <span class="tex-math">\|K_{\infty} * f\|_{\infty} \le \|K_{\infty}\|_{p'} \|f\|_p \le \|K_{\infty}\|_{p'} = \widetilde{C} \cdot \mu^{-d/q}</span>（不妨设 <span class="tex-math">\|f\|_p = 1</span>）。</p>
<p><span class="tex-math">\therefore</span> 取 <span class="tex-math">\widetilde{C} \cdot \mu^{-d/q} = \lambda</span>，便有 <span class="tex-math">\mathcal{L}^d\{x : |K_{\infty} * f| &gt; \lambda\} = 0</span>。 <span class="tex-math tex-display">\implies m\{x : |K * f| &gt; 2\lambda\} \le \left(\frac{C \cdot \mu^{\alpha}}{\lambda}\right)^p = C' \lambda^{-q} = C' \left(\frac{\|f\|_p}{\lambda}\right)^q \qquad \bigl(\text{不妨 } \|f\|_p = 1\bigr).</span> <span class="tex-math">\therefore</span> <span class="tex-math">T</span> 为弱 <span class="tex-math">(p, q)</span> 型（<span class="tex-math">1 \le p &lt; q &lt; \infty</span>）。</p>
<p><span class="tex-math">\implies</span> 弱 <span class="tex-math">(1, q)</span>（<span class="tex-math">1 \le p &lt; q &lt; \infty</span>）；<span class="tex-math">\forall p &lt; q</span>，<span class="tex-math">\exists \varepsilon&gt; 0</span> s.t. <span class="tex-math">p + \varepsilon&lt; q</span>，<span class="tex-math">\therefore</span> 弱 <span class="tex-math">(p + \varepsilon, q)</span>。<a href="#fn21" class="footnote-ref" id="fnref21" role="doc-noteref"><sup>21</sup></a></p>
<p><span class="tex-math">\therefore \forall 1 &lt; p &lt; q &lt; \infty</span>，由 Marcinkiewicz 插值 <span class="tex-math">\implies</span> 强 <span class="tex-math">(p, q)</span>。</p>
</div>

## §3.5　 含权奇异积分

<div class="exam-body" v-pre>
<p>本节讨论：对权函数 <span class="tex-math">w</span>，是否仍有强 <span class="tex-math">L^p</span>（<span class="tex-math">1 &lt; p &lt; \infty</span>）、弱 <span class="tex-math">L^1</span> 有界性？</p>
<p>我们要证明的是：</p>
<p><strong>定理 3.5.1（Thm 3.5.1）</strong><span class="tex-math">w \in A_p</span> 时，<span class="tex-math">T</span> 为 Calderón–Zygmund 算子，则 <span class="tex-math">T</span> 为 <span class="tex-math">L^p(w) \to L^p(w)</span> 的有界算子。</p>
<p><strong>定理 3.5.2（Thm 3.5.2）</strong><span class="tex-math">w \in A_1</span> 时， <span class="tex-math tex-display">w\bigl\{x \in \mathbb{R}^d \mid |Tf(x)| &gt; \lambda\bigr\} \le \frac{C}{\lambda} \int_{\mathbb{R}^d} |f|\, w \,\mathrm{d}x.</span></p>
<p>证明之前，我们需要 2 个引理：</p>
<p><strong>引理 3.5.1（Lemma 3.5.1）</strong><span class="tex-math">T</span> 为 Calderón–Zygmund 算子，则 <span class="tex-math">\forall s &gt; 1</span>， <span class="tex-math tex-display">M^{\#}(Tf)(x) \le C_s \bigl(M(|f|^s)(x)\bigr)^{1/s},</span> 其中 <span class="tex-math">M^{\#} f(x) = \sup_{Q \ni x} \dfrac{1}{|Q|} \int_Q |f - f_Q|</span>。</p>
<p><strong>证明：</strong> <span class="tex-math">\forall s &gt; 1</span>，给定 <span class="tex-math">x</span> 及包含 <span class="tex-math">x</span> 的方体 <span class="tex-math">Q</span>，要证 <span class="tex-math">\exists a</span>，使得 <span class="tex-math tex-display">\frac{1}{|Q|} \int_Q |Tf(y) - a| \,\mathrm{d}y \le C \bigl(M(|f|^s)(x)\bigr)^{1/s}.</span> 下面我们模仿定理 1.4.1（<span class="tex-math">A_1</span> 刻画）。令 <span class="tex-math">f = f_1 + f_2</span>，<span class="tex-math">f_1 = f\chi_{2Q}</span>，<span class="tex-math">a = Tf_2(x)</span>。则 <span class="tex-math tex-display">\frac{1}{|Q|} \int_Q |Tf(y) - a| \,\mathrm{d}y \le \frac{1}{|Q|} \int_Q |Tf_1(y)| \,\mathrm{d}y + \frac{1}{|Q|} \int_Q |Tf_2(y) - Tf_2(x)| \,\mathrm{d}y.</span> 因为 <span class="tex-math">s &gt; 1</span>，<span class="tex-math">T \colon L^s \to L^s</span>， <span class="tex-math tex-display">\begin{align*}
  \implies \frac{1}{|Q|} \int_Q |Tf_1(y)| \,\mathrm{d}y &amp;\overset{\text{H\"older}}{\le} \left(\frac{1}{|Q|} \int_Q |Tf_1(y)|^s \,\mathrm{d}y\right)^{\frac{1}{s}} \\
  &amp;\le C \left(\frac{1}{|Q|} \int_{2Q} |f(y)|^s \,\mathrm{d}y\right)^{\frac{1}{s}} \\
  &amp;\le 2^{d/s} \cdot C \bigl(M(|f|^s)(x)\bigr)^{1/s}.
\end{align*}</span></p>
<p>另一方面<a href="#fn22" class="footnote-ref" id="fnref22" role="doc-noteref"><sup>22</sup></a>， <span class="tex-math tex-display">\begin{align*}
  \frac{1}{|Q|} \int_Q |Tf_2(y) - Tf_2(x)| \,\mathrm{d}y &amp;\le \frac{1}{|Q|} \int_Q \left|\int_{\mathbb{R}^d \setminus 2Q} \bigl(K(y-z) - K(x-z)\bigr) f(z) \,\mathrm{d}z\right| \,\mathrm{d}y \\
  &amp;\le \frac{C}{|Q|} \int_Q \int_{\mathbb{R}^d \setminus 2Q} \frac{|y-x|}{|x-z|^{d+1}} |f(z)| \,\mathrm{d}z \,\mathrm{d}y \\
  &amp;\le \frac{C}{|Q|} \int_Q \ell(Q) \sum_{k \ge -1} \int_{2^k \ell(Q) &lt; |x-z| &lt; 2^{k+1}\ell(Q)} \frac{|f(z)|}{|x-z|^{d+1}} \,\mathrm{d}z \,\mathrm{d}y \\
  &amp;\le C \ell(Q) \sum_{k \ge -1} \frac{1}{\bigl(2^{k+1}\ell(Q)\bigr)^{d+1}} \int_{|x-z| &lt; 2^{k+1}\ell(Q)} |f(z)| \,\mathrm{d}z \\
  &amp;\le C Mf(x) \\
  &amp;\le C \bigl(M(|f|^s)(x)\bigr)^{1/s}.
\end{align*}</span></p>
<p><strong>引理 3.5.2（Lem 3.5.2）</strong><span class="tex-math">w \in A_p</span>，<span class="tex-math">1 \le p_0 &lt; p &lt; \infty</span>，若 <span class="tex-math">M_d f \in L^{p_0}(w)</span>，则 <span class="tex-math tex-display">\|M_d f\|_{L^p(w)} \le C \|M^{\#} f\|_{L^p(w)}.</span></p>
<p><strong>证明：</strong> 引理 3.5.2 的证明将在证明 <span class="tex-math">L^{\infty} \to \mathrm{BMO}</span> 有界性时再给出。</p>
<p>下面可以开始证明定理 3.5.1：</p>
<p><strong>定理 3.5.1 的证明：</strong> Fix <span class="tex-math">w \in A_p</span>，不妨设 <span class="tex-math">f \in C_c^{\infty}(\mathbb{R}^d)</span>。由 <span class="tex-math">\cdots</span> 知，<span class="tex-math">\exists s &gt; 1</span>，<span class="tex-math">w \in A_{p/s}</span>。</p>
<p>由于 <span class="tex-math">|Tf(x)| \le M_d(Tf)(x)</span> a.e.， <span class="tex-math tex-display">\begin{align*}
  \implies \int |Tf|^p w \le \int \bigl(M_d(Tf)\bigr)^p w &amp;\le C \int_{\mathbb{R}^d} \bigl(M^{\#}(Tf)\bigr)^p w \\
  &amp;\le C \int_{\mathbb{R}^d} \bigl(M(|f|^s)\bigr)^{p/s} w \\
  &amp;\le C \int |f|^p w.
\end{align*}</span></p>
<p>只用证 <span class="tex-math">Tf(x) \in L^p(w)</span>。</p>
<p>设 <span class="tex-math">\operatorname{spt} f \subseteq B(0, R)</span>，则 <span class="tex-math">\forall \varepsilon&gt; 0</span>， <span class="tex-math tex-display">\int_{|x| &lt; 2R} |Tf(x)|^p w(x) \,\mathrm{d}x \le \left(\int_{|x| &lt; 2R} w(x)^{1+\varepsilon} \,\mathrm{d}x\right)^{\frac{1}{1+\varepsilon}} \cdot \left(\int_{|x| &lt; 2R} |Tf(x)|^{\frac{p(1+\varepsilon)}{\varepsilon}} \,\mathrm{d}x\right)^{\frac{\varepsilon}{1+\varepsilon}}.</span> 由倒向 Hölder 不等式，<span class="tex-math">\exists \varepsilon&gt; 0</span> s.t. <span class="tex-math tex-display">\int_{|x| &lt; 2R} w(x)^{1+\varepsilon} \,\mathrm{d}x &lt; \infty.</span> 而第 2 项也 <span class="tex-math">&lt; \infty</span>（因 <span class="tex-math">Tf \in L^q</span>，<span class="tex-math">1 &lt; q &lt; \infty</span>）。</p>
<p>对 <span class="tex-math">|x| &gt; 2R</span>，<a href="#fn23" class="footnote-ref" id="fnref23" role="doc-noteref"><sup>23</sup></a> <span class="tex-math tex-display">\implies |Tf(x)| = \left|\int_{\mathbb{R}^d} K(x-y) f(y) \,\mathrm{d}y\right| \le B \int_{|y| &lt; R} \frac{|f(y)|}{|x-y|^d} \,\mathrm{d}y \le \frac{B \|f\|_{\infty}}{|x|^d}.</span> 从而 <span class="tex-math tex-display">\begin{align*}
  \int_{|x| &gt; 2R} |Tf(x)|^p w(x) \,\mathrm{d}x &amp;\le C \sum_{k=1}^{\infty} \int_{2^k R &lt; |x| &lt; 2^{k+1} R} \frac{w(x)}{|x|^{dp}} \,\mathrm{d}x \\
  &amp;\le C \sum_{k=1}^{\infty} (2^k R)^{-dp} \cdot w\bigl(B(0, 2^{k+1} R)\bigr).
\end{align*}</span> 因为 <span class="tex-math">w \in A_p</span>，<span class="tex-math">\therefore \exists q &lt; p</span>，<span class="tex-math">w \in A_q</span>， <span class="tex-math tex-display">\implies w\bigl(B(0, 2^{k+1} R)\bigr) \le C \cdot 2^{kdq}.</span> 代入上式知，级数收敛。</p>
<p><span class="tex-math">\therefore Tf \in L^p(w)</span>，且 <span class="tex-math">T \colon L^p(w) \to L^p(w)</span> 有界。</p>
<p>下面再证定理 3.5.2。这与 C–Z 奇异积分算子 <span class="tex-math">L^p</span> 有界性的证明极为类似。</p>
<p><strong>证明：</strong> 对 <span class="tex-math">f</span> 作水平 <span class="tex-math">\lambda</span> 的 Calderón–Zygmund 分解，<span class="tex-math">f = g + b</span>。由 <span class="tex-math">w \in A_1</span> 知 <span class="tex-math">w \in A_2</span>。于是 <span class="tex-math tex-display">\begin{align*}
  w\bigl\{ x \in \mathbb{R}^d \;\big|\; |Tg(x)| &gt; \lambda \bigr\}
  &amp;\le \frac{1}{\lambda^2} \int_{\mathbb{R}^d} |Tg|^2\, w(\mathrm{d}x) \\
  &amp;\le \frac{C}{\lambda^2} \int_{\mathbb{R}^d} |g|^2\, w(\mathrm{d}x) \\
  &amp;\le \frac{2^d C}{\lambda} \int_{\mathbb{R}^d} |g|\, w(\mathrm{d}x).
\end{align*}</span> 因此只用证 <span class="tex-math">\int |g|\, w \le C \int |f|\, w</span>。</p>
<p>在 <span class="tex-math">\mathbb{R}^d \setminus \bigcup Q_j</span> 中，<span class="tex-math">g = f</span>。</p>
<p>在 <span class="tex-math">Q_j</span> 中，<span class="tex-math">w \in A_1</span> 表明<a href="#fn24" class="footnote-ref" id="fnref24" role="doc-noteref"><sup>24</sup></a> <span class="tex-math tex-display">\begin{align*}
  \int_{Q_j} |g|\, w(\mathrm{d}x)
  &amp;\le \int_{Q_j} \frac{1}{|Q_j|} \int_{Q_j} |f(y)|\,\mathrm{d}y \; w(x)\,\mathrm{d}x \\
  &amp;= \int_{Q_j} |f(y)| \cdot \frac{w(Q_j)}{|Q_j|} \,\mathrm{d}y \\
  &amp;\le C \int_{Q_j} |f(y)|\, w(y)\,\mathrm{d}y. \qquad\checkmark
\end{align*}</span></p>
<p>再估计 <span class="tex-math">b</span>： <span class="tex-math tex-display">w\!\left(\bigcup_j Q_j^*\right)
  \le \sum_j w(Q_j^*)
  \le C \sum_j w(Q_j)
  = C \sum_j \frac{w(Q_j)}{|Q_j|} |Q_j|.</span> 由 C–Z 分解，<span class="tex-math">\lambda &lt; \frac{1}{|Q_j|} \int_{Q_j} |f|</span>，因此<a href="#fn25" class="footnote-ref" id="fnref25" role="doc-noteref"><sup>25</sup></a> <span class="tex-math tex-display">\begin{align*}
  w\left\{ x \in \bigcup Q_j^* \;\middle|\; |Tb(x)| &gt; \lambda \right\}
  &amp;\le C \sum_j \frac{w(Q_j)}{|Q_j|} \cdot \frac{1}{\lambda} \int_{Q_j} |f| \\
  &amp;\le \frac{C}{\lambda} \int |f|\, w.
\end{align*}</span></p>
<p>设 <span class="tex-math">c_j</span> 为 <span class="tex-math">Q_j</span> 中心，<span class="tex-math">\fint_{Q_j} b_j = 0</span>，则 <span class="tex-math tex-display">\begin{align*}
  &amp;w\left\{ x \in \mathbb{R}^d \setminus \bigcup Q_j^* \;\middle|\; |Tb| &gt; \lambda \right\} \\
  &amp;\quad \le \frac{C}{\lambda} \sum_j \int_{\mathbb{R}^d \setminus Q_j^*} |Tb_j(x)|\, w(x)\,\mathrm{d}x \\
  &amp;\quad = \frac{C}{\lambda} \sum_j \int_{\mathbb{R}^d \setminus Q_j^*} \left| \int_{Q_j} \bigl(K(x - y) - K(x - c_j)\bigr) b_j(y)\,\mathrm{d}y \right| w(x)\,\mathrm{d}x \\
  &amp;\quad \le \frac{C}{\lambda} \sum_j \int_{Q_j} |b_j(y)| \left( \int_{\mathbb{R}^d \setminus Q_j^*} \frac{|y - c_j|}{|x - c_j|^{d+1}}\, w(x)\,\mathrm{d}x \right) \,\mathrm{d}y.
\end{align*}</span> 模仿引理 3.5.1 知， <span class="tex-math tex-display">\left( \int_{\mathbb{R}^d \setminus Q_j^*} \frac{|y - c_j|}{|x - c_j|^{d+1}}\, w(x)\,\mathrm{d}x \right)
  \le C (Mw)(y)
  \overset{w \in A_1}{\le} C w(y).</span> 因此， <span class="tex-math tex-display">\begin{align*}
  \text{上式}
  &amp;\le \frac{C}{\lambda} \int_{\mathbb{R}^d} |b|\, w
  \le \frac{C}{\lambda} \int_{\mathbb{R}^d} (|f| + |g|)\, w \\
  &amp;\le \frac{C}{\lambda} \int_{\mathbb{R}^d} |f|\, w.
\end{align*}</span></p>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原注此处写为 <span class="tex-math">\psi \le \Phi</span>（因 <span class="tex-math">\psi</span> 为奇函数，控制不等式实应加绝对值 <span class="tex-math">|\psi| \le \Phi</span>）；末行笔误写作 <span class="tex-math">f * \psi_\varepsilon\to f</span>，因 <span class="tex-math">\int \psi = 0</span>，极限实为 <span class="tex-math">\left(\int \psi\right) f = 0</span>。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn2"><p>原注此步第二行笔误写作等号，实由归纳假设 <span class="tex-math">\|H(fH(f))\|_{L^p} \le C_p \|fH(f)\|_{L^p}</span> 得不等号；一般复值函数分实部与虚部即得同样结论。<a href="#fnref2" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn3"><p>原注首步等号处略去了与向量 <span class="tex-math">y</span> 的内积（<span class="tex-math">\frac{\mathrm{d}}{\mathrm{d}t}K(x-ty) = -\nabla K(x-ty)\cdot y</span>）；随后将末行结果在 <span class="tex-math">|x| &gt; 2|y|</span> 上积分即得 <span class="tex-math">\int_{|x| &gt; 2|y|} |K(x) - K(x-y)|\,\mathrm{d}x \le C_d B</span>。<a href="#fnref3" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn4"><p>实际上直接对非负函数 <span class="tex-math">|T_{r,s} f|^2 \to |Tf|^2</span> 应用 Fatou 引理即可，无须额外假设 <span class="tex-math">f \ge 0</span>。<a href="#fnref4" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn5"><p>此处两环域对称差上的余项估计量级实为 <span class="tex-math">O(B)</span>（与下式 <span class="tex-math">+CB</span> 一致）；令 <span class="tex-math">y = \frac{\xi}{2|\xi|^2}</span>，则 <span class="tex-math">2|y| = |\xi|^{-1}</span>，故 <span class="tex-math">|x| &gt; |\xi|^{-1}</span> 恰好对应 Hörmander 条件 (2) 中的 <span class="tex-math">|x| &gt; 2|y|</span>。<a href="#fnref5" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn6"><p>下文记 <span class="tex-math">f_Q := \chi_Q \left(f - \frac{1}{|Q|} \int_Q f\right)</span>，从而 <span class="tex-math">f_2 = \sum_{Q \in \mathcal{B}} f_Q</span>。<a href="#fnref6" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn7"><p>严格而言 <span class="tex-math">x - y = (x - y_Q) - (y - y_Q)</span>，原注此处将减号写作加号，因 <span class="tex-math">|-(y-y_Q)| = |y-y_Q| \le \frac{1}{2}|x-y_Q|</span>，不影响 Hörmander 条件的应用。<a href="#fnref7" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn8"><p>原注此处将前文系数 <span class="tex-math">\frac{2}{\lambda}</span> 直接并入右端 <span class="tex-math">\frac{4B}{\lambda}</span>，左端略去 <span class="tex-math">\frac{2}{\lambda}</span>；完整写法应为 <span class="tex-math">\frac{2}{\lambda}\sum_{Q\in\mathcal{B}}\int_{\mathbb{R}^d\setminus Q^*}|Tf_Q(x)|\,\mathrm{d}x \le \frac{4B}{\lambda}\int |f(y)|\,\mathrm{d}y</span>。<a href="#fnref8" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn9"><p>下式末行将前两项合并时严格应带系数 <span class="tex-math">2</span>，即 <span class="tex-math">\le 2\int_{|y|&lt;3\delta} |y|^{-d+\alpha}\,\mathrm{d}y \le C(\alpha,d)\delta^\alpha</span>。<a href="#fnref9" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn10"><p>此处 <span class="tex-math">I_2</span> 实带外层绝对值，由变量替换、消去性质并将绝对值移入积分号内，第二个等号严格应为 <span class="tex-math">\le</span>。<a href="#fnref10" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn11"><p>严格而言，当 <span class="tex-math">|x-y|</span> 与 <span class="tex-math">|x'-y|</span> 恰有一个小于 <span class="tex-math">3\delta</span>、另一个不小于 <span class="tex-math">3\delta</span> 时，积分落在环域 <span class="tex-math">2\delta \le |x-y| \le 4\delta</span> 上，此时由 <span class="tex-math">|K_\delta| \lesssim \delta^{-d}</span> 与 <span class="tex-math">|f(y)-f(x)| \le |x-y|^\alpha \lesssim \delta^\alpha</span> 同样可得该部分积分 <span class="tex-math">\lesssim \delta^\alpha</span>。<a href="#fnref11" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn12"><p>下式第三步原注省略了常数因子 <span class="tex-math">2C</span>，完整应为 <span class="tex-math">\le 2C\|f - f_n\|_p</span>。<a href="#fnref12" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn13"><p>此处中间项原注漏写波浪号，应为 <span class="tex-math">\frac{1}{\varepsilon^d}\widetilde{K}\left(\frac{x}{\varepsilon}\right)</span>，由 <span class="tex-math">K</span> 的度 <span class="tex-math">-d</span> 齐次性即得右端。<a href="#fnref13" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn14"><p>下式左端原注略去波浪号，实指 <span class="tex-math">T_\varepsilon f = \widetilde{K}_\varepsilon* f</span>。下文“由 <span class="tex-math">\cdots</span> 可得”即指验证 <span class="tex-math">\varphi</span> 与 <span class="tex-math">\Phi</span> 均具有径向、递减、非负、可积的控制函数，从而由前页 Recall 的定理控制 <span class="tex-math">\sup_{\varepsilon&gt; 0} |\widetilde{K}_\varepsilon* f|</span>。<a href="#fnref14" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn15"><p>原件此处与下文“又因 <span class="tex-math">u_j</span> 度 <span class="tex-math">-d</span> 齐次”处笔误略去负号，由 <span class="tex-math">m</span> 为 <span class="tex-math">0</span> 次齐次知 <span class="tex-math">u_j = \partial_j^d m</span> 为 <span class="tex-math">-d</span> 次齐次（与本页后文“度 <span class="tex-math">-d</span> 齐次”一致）。<a href="#fnref15" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn16"><p>原件第二项的求和指标亦写作 <span class="tex-math">j</span>，此处记作哑指标 <span class="tex-math">k</span> 以与固定指标 <span class="tex-math">j</span> 区分。<a href="#fnref16" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn17"><p>极坐标变换严格含有雅可比因子 <span class="tex-math">\rho^{d-1}</span>，因其与 <span class="tex-math">\omega</span> 无关，不影响内层球面积分为 <span class="tex-math">0</span>。<a href="#fnref17" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn18"><p>原件 <span class="tex-math">i \neq j</span> 一行分母笔误写作 <span class="tex-math">|x|^2</span>，由 <span class="tex-math">\partial_j(x_i/|x|^2) = \delta_{ij}|x|^{-2} - 2x_i x_j |x|^{-4}</span> 应为 <span class="tex-math">|x|^4</span>。<a href="#fnref18" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn19"><p>原件最后一项略去乘积求导因子 <span class="tex-math">2</span>，此处补全。<a href="#fnref19" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn20"><p>利用 <span class="tex-math">\Delta\varphi_{\varepsilon} * \Phi_d = \varphi_{\varepsilon} * \Delta\Phi_d = \varphi_{\varepsilon}</span>、<span class="tex-math">\nabla\varphi_{\varepsilon} * \Phi_d = \varphi_{\varepsilon} * \nabla\Phi_d</span> 以及 <span class="tex-math">\Phi_d, \nabla\Phi_d \in L^1_{\mathrm{loc}}(\mathbb{R}^d)</span> 和 Young 卷积不等式可得一致 <span class="tex-math">L^1</span> 界；原件在 <span class="tex-math">\|\varphi_{\varepsilon}\|_{L^1}</span> 下方标注了 Poincaré。<a href="#fnref20" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn21"><p>此处原件沿用记号 <span class="tex-math">q</span>：严格言之，对固定 <span class="tex-math">1 &lt; p &lt; q &lt; \infty</span>，取 <span class="tex-math">p_0 = 1</span> 与 <span class="tex-math">p_1 = p + \varepsilon&lt; d/\alpha</span>，对应满足 <span class="tex-math">\frac{1}{q_i} = \frac{1}{p_i} - \frac{\alpha}{d}</span>（<span class="tex-math">i = 0, 1</span>）的指标 <span class="tex-math">q_0, q_1</span>，由弱 <span class="tex-math">(1, q_0)</span> 与弱 <span class="tex-math">(p+\varepsilon, q_1)</span> 经 Marcinkiewicz 插值即得强 <span class="tex-math">(p, q)</span>。<a href="#fnref21" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn22"><p>本推导中，原件第 1 行笔误将 <span class="tex-math">Tf_2(x)</span> 写作 <span class="tex-math">Tf_1(x)</span>，第 3 行分子笔误将 <span class="tex-math">|y-x|</span> 写作 <span class="tex-math">|y-z|</span>，第 5 行笔误将 <span class="tex-math">\ell(Q)</span> 写作 <span class="tex-math">\ell(Q)^{\delta}</span>，此处均予更正。<a href="#fnref22" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn23"><p>原件中间积分被积函数笔误作 <span class="tex-math">|f(x)|</span>，此处更正为 <span class="tex-math">|f(y)|</span>；右端常数 <span class="tex-math">B</span> 吸收了与 <span class="tex-math">R</span> 相关的因子。<a href="#fnref23" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn24"><p>原件下式末行将 <span class="tex-math">|f(y)|</span> 简记为 <span class="tex-math">f(y)</span>，此处已补全绝对值符号。<a href="#fnref24" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn25"><p>原件此处及下式第一行将 <span class="tex-math">|f|</span> 简记为 <span class="tex-math">f</span>，且下式末行漏写了因子 <span class="tex-math">\frac{1}{\lambda}</span>，此处已据上下文补全。<a href="#fnref25" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
