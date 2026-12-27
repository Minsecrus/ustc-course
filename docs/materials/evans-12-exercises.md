---
pageClass: material-page
title: "Evans 第 12 章习题解答　非线性波方程"
---

# Evans 第 12 章习题解答　非线性波方程

<div class="exam-links">

[全部资料](/materials/) · [微分方程 2（现代偏微分方程）](/math/modern-pde/) · [配套课程笔记](/materials/evans-12) · [下载 PDF（214 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/notes/pdf/evans-12-exercises.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/notes/evans-12-exercises.tex)

</div>

> **习题解答**　第 1–18 题，含非线性波方程和非线性 Schrödinger 方程。 据 zhangjy9610.me 收录的 USTC 学习资料排印。第 15 题原稿跳过，第 17、18 题合并讨论。

## 习题与解答

<div class="exam-body" v-pre>
<p>本节习题中，除特别声明，我们均假设函数是光滑的，记号 <span class="tex-math">\Box_d = \partial_t^2 - \Delta_d</span>。</p>
</div>

### 习题 12.1

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u</span> 紧支，且是拟线性方程 <span class="tex-math tex-display">u_{tt} - \sum_{i=1}^n \bigl(L_{p_i}(\nabla u)\bigr)_{x_i} = 0 \qquad \text{in } \mathbb{R}^d \times (0, \infty)</span> 的解，请构造合适的能量 <span class="tex-math">E(t)</span>，使得 <span class="tex-math">E'(t) = 0</span>。</p>
<p><strong>证明：</strong> 令 <span class="tex-math">E(t) = \dfrac{1}{2}\|u_t\|_{L^2(\mathbb{R}^d)}^2 + \displaystyle\int_{\mathbb{R}^d} L(\nabla u)\,\mathrm{d}x</span>。 <span class="tex-math tex-display">\begin{align*}
  \implies E'(t)
  &amp;= \int_{\mathbb{R}^d} u_t u_{tt}\,\mathrm{d}x + \int_{\mathbb{R}^d} \sum_{i=1}^n L_{p_i}(\nabla u)\cdot \partial_t u_{x_i}\,\mathrm{d}x \\
  \xRightarrow{\text{分部积分}}\quad E'(t)
  &amp;= \int_{\mathbb{R}^d} u_t u_{tt}\,\mathrm{d}x - \int_{\mathbb{R}^d} \sum_{i=1}^n \bigl(L_{p_i}(\nabla u)\bigr)_{x_i} u_t\,\mathrm{d}x \\
  &amp;= \int_{\mathbb{R}^d} u_t \underbrace{\left(u_{tt} - \sum_{i=1}^n \bigl(L_{p_i}(\nabla u)\bigr)_{x_i}\right)}_{=0}\,\mathrm{d}x = 0. \tag*{$\square$}
\end{align*}</span></p>
</div>

### 习题 12.2

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u</span> 为 Klein–Gordon 方程 <span class="tex-math tex-display">\begin{cases}
    u_{tt} - \Delta u + m^2 u = 0 &amp; \text{in } \mathbb{R}^d \times (0, \infty), \\
    u(0) = g,\quad u_t(0) = h
  \end{cases}</span> 的解，求证：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">E(t) = \dfrac{1}{2}\displaystyle\int_{\mathbb{R}^d} \bigl(u_t^2 + |\nabla u|^2 + m^2 u^2\bigr)\,\mathrm{d}x</span> 关于 <span class="tex-math">t</span> 不变；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{t\to\infty} \int_{\mathbb{R}^d} \bigl(|\nabla u|^2 + m^2 u^2\bigr)\,\mathrm{d}x = E(0)</span>。（Hint: 模仿 §4.3.1）</p>
</dd>
</dl>
<p><strong>证明：</strong> (1) <span class="tex-math tex-display">\begin{align*}
  E'(t)
  &amp;= \int_{\mathbb{R}^d} \bigl(u_t u_{tt} + \nabla u \cdot \nabla u_t + m^2 u \cdot u_t\bigr)\,\mathrm{d}x \\
  &amp;\overset{\text{第2项分部积分}}{=} \int_{\mathbb{R}^d} u_t \underbrace{(u_{tt} - \Delta u + m^2 u)}_{=0}\,\mathrm{d}x = 0.
\end{align*}</span></p>
<p>(2) 不妨设 <span class="tex-math">m = 1</span>，令 <span class="tex-math">\langle \xi \rangle = (1 + |\xi|^2)^{\frac{1}{2}}</span>。原方程作 Fourier 变换可得<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a>： <span class="tex-math tex-display">\begin{cases}
    \widehat{u_{tt}} + \langle \xi \rangle^2 \hat{u} + \hat{u} = 0 &amp; \text{in } \mathbb{R}^d \times (0, \infty), \\
    \hat{u}(0) = \hat{g},\quad \widehat{u_t}(0) = \hat{h}
  \end{cases}</span> <span class="tex-math tex-display">\implies \hat{u}(\xi, t) = \hat{g}(\xi)\cos(t\langle \xi \rangle) + \frac{\hat{h}}{\langle \xi \rangle}\sin(t\langle \xi \rangle).</span> 待估计的式子是 <span class="tex-math">I = \displaystyle\int_{\mathbb{R}^d} \bigl(|\nabla u|^2 + u^2\bigr)\,\mathrm{d}x</span>。</p>
<p>由 Plancherel 恒等式： <span class="tex-math tex-display">\begin{align*}
  I &amp;= \int_{\mathbb{R}^d} |\hat{u}(\xi)|^2 \langle \xi \rangle^2\,\mathrm{d}\xi
       \qquad \text{（$\leftarrow$ 不妨 $g, h$ 实值吧）} \\
    &amp;= \int_{\mathbb{R}^d} \langle \xi \rangle^2 |\hat{g}(\xi)|^2 \cos^2(t\langle \xi \rangle)\,\mathrm{d}\xi
       \qquad (\leftarrow I_1) \\
    &amp;\quad + \int_{\mathbb{R}^d} |\hat{h}(\xi)|^2 \sin^2(t\langle \xi \rangle)\,\mathrm{d}\xi
       \qquad (\leftarrow I_2) \\
    &amp;\quad + \underbrace{2\int_{\mathbb{R}^d} \cos(t\langle \xi \rangle)\sin(t\langle \xi \rangle)\langle \xi \rangle \hat{g}(\xi)\hat{h}(\xi)\,\mathrm{d}\xi}_{=:\, J}.
\end{align*}</span></p>
<p><strong>Claim</strong> <span class="tex-math">J \to 0</span> as <span class="tex-math">t \to +\infty</span>。 <span class="tex-math tex-display">\begin{align*}
  J &amp;= \int_{\mathbb{R}^d} \sin(2t\langle \xi \rangle) f(\xi)\,\mathrm{d}\xi,
       \qquad \text{其中 } f(\xi) = \langle \xi \rangle \hat{g}(\xi)\hat{h}(\xi) \in \mathcal{S}(\mathbb{R}^d) \\
    &amp;= \int_0^\infty \sin\bigl(2t\sqrt{\rho^2 + 1}\bigr)\left(\int_{\partial B(0,\rho)} f\,\mathrm{d}S\right)\,\mathrm{d}\rho.
\end{align*}</span> 令 <span class="tex-math">F(\rho) = \displaystyle\int_{\partial B(0,\rho)} f\,\mathrm{d}S \in C^\infty(\mathbb{R})</span>。而 <span class="tex-math">f \in \mathcal{S}(\mathbb{R}^d) \implies F(\rho) \in L^1(\mathbb{R})</span>。</p>
<p>于是，<span class="tex-math">\exists\, \{F_n\} \subseteq C_c^\infty(0, +\infty)</span> s.t. <span class="tex-math tex-display">\begin{cases}
    F_n \to F \quad \text{in } L^1(\mathbb{R}), \\
    0 \text{ 的一个小邻域} \cap \operatorname{spt} F_n = \varnothing
    \quad \text{（相当于 $F_n$ 的支集总离原点差一些）。}
  \end{cases}</span> 对 <span class="tex-math">F_n</span> 而言，令 <span class="tex-math tex-display">\begin{align*}
  J_n &amp;= \int_0^\infty \sin\bigl(2t\sqrt{\rho^2 + 1}\bigr) F_n(\rho)\,\mathrm{d}\rho \\
      &amp;\overset{u = \sqrt{\rho^2 + 1}}{=} \int_1^\infty \frac{u\, F_n(\sqrt{u^2 - 1})}{\sqrt{u^2 - 1}}\sin(2tu)\,\mathrm{d}u \\
      &amp;= \int_{\operatorname{spt} F_n} \left[\frac{u}{\sqrt{u^2 - 1}} F_n(\sqrt{u^2 - 1})\right]\sin(2tu)\,\mathrm{d}u
         \qquad \text{（远离 $u = 1$，因 $\rho = 0$ 远离 $\operatorname{spt} F_n$）} \\
      &amp;= \int_1^\infty \underbrace{\left(\chi_{\operatorname{spt} F_n}\frac{u}{\sqrt{u^2 - 1}} F_n(\sqrt{u^2 - 1})\right)}_{\in\, L^1(\mathbb{R}^+)} \sin(2tu)\,\mathrm{d}u.
\end{align*}</span></p>
<p>于是由 Riemann–Lebesgue 引理知，<span class="tex-math">J_n \to 0</span> as <span class="tex-math">t \to \infty</span>。而 <span class="tex-math tex-display">|J - J_n| \underset{\substack{\uparrow \\ \sin\text{ 有界}}}{\le} \|F_n - F\|_{L^1(\mathbb{R}^+)} \to 0
  \qquad \text{as } n \to \infty \quad (\forall\, t &gt; 0\text{ 一致成立}).</span> 故 <span class="tex-math">J = \displaystyle\int_{\mathbb{R}^d} \sin(2t\langle \xi \rangle) f(\xi)\,\mathrm{d}\xi \to 0</span> as <span class="tex-math">t \to \infty</span>。</p>
<p><strong>Warning:</strong> ① 这里不可使用 Riemann–Lebesgue 引理，因为 <span class="tex-math">\sin</span> 里面是 <span class="tex-math">2t\langle \xi \rangle</span>，不是 <span class="tex-math">2t\xi</span>；</p>
<p>② 这里不可直接变量替换 <span class="tex-math">u = \sqrt{\rho^2 + 1}</span>，因 <span class="tex-math">F</span> 并不紧支于 <span class="tex-math">(0, +\infty)</span>，故在端点 <span class="tex-math">0</span> 处有奇性。</p>
<p>Claim 证毕。又对 <span class="tex-math tex-display">\begin{align*}
  I_1 &amp;= \int_{\mathbb{R}^d} \langle \xi \rangle^2 |\hat{g}(\xi)|^2 \cos^2(t\langle \xi \rangle)\,\mathrm{d}\xi \\
      &amp;= \underbrace{\frac{1}{2}\int_{\mathbb{R}^d} \langle \xi \rangle^2 |\hat{g}(\xi)|^2 \cos(2t\langle \xi \rangle)\,\mathrm{d}\xi}_{\substack{\downarrow\ \text{同 } J \to 0 \text{ 的证明} \\ 0\ \text{as } t \to \infty}}
         + \frac{1}{2}\int_{\mathbb{R}^d} \langle \xi \rangle^2 |\hat{g}(\xi)|^2\,\mathrm{d}\xi \\
      &amp;\overset{t \to \infty}{=} \frac{1}{2}\int_{\mathbb{R}^d} \langle \xi \rangle^2 |\hat{g}(\xi)|^2\,\mathrm{d}\xi
       \overset{\text{Plancherel}}{=} \frac{1}{2}\|\nabla g\|_{L^2(\mathbb{R}^d)}^2,
\end{align*}</span> <span class="tex-math tex-display">I_2 \xrightarrow[t \to \infty]{\text{同 } I_1} \frac{1}{2}\|h\|_{L^2(\mathbb{R}^d)}^2.</span> <span class="tex-math tex-display">\therefore\ I \to \frac{1}{2}\int_{\mathbb{R}^d} \bigl(|\nabla g|^2 + |h|^2\bigr)\,\mathrm{d}x = E(0) \qquad \text{as } t \to \infty.{}^{\ast} \tag*{$\square$}</span> <a href="#fn2" class="footnote-ref" id="fnref2" role="doc-noteref"><sup>2</sup></a></p>
<p><strong>Rmk</strong>：此题也可直接用 Stein 的 “Harmonic Analysis” Chapter 8.1 Prop 3（震荡积分渐近展开）去证明 <span class="tex-math">J \sim O(t^{-\frac{1}{2}})</span> as <span class="tex-math">t \to \infty</span>。 <span class="tex-math">\square</span></p>
</div>

### 习题 12.3

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u</span> 满足 [12.2] 中的方程， <span class="tex-math tex-display">\bar{u}(\bar{x}, t) = u(x, t)\cos(m x_{d+1}).</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证：<span class="tex-math">\Box_{d+1} \bar{u} = 0</span> in <span class="tex-math">\mathbb{R}^{d+1} \times (0, \infty)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">d = 1</span> 时，求解 Klein–Gordon 方程。</p>
</dd>
</dl>
<p><strong>证明：</strong> (1) <span class="tex-math tex-display">\begin{align*}
  \Box_{d+1}\bar{u}
  &amp;= \partial_t^2\bigl(u(x, t)\bigr)\cos(m x_{d+1})
     - \sum_{i=1}^d \partial_{x_i}^2\bigl(u(x, t)\bigr)\cos(m x_{d+1})
     + m^2 u(x, t)\cos(m x_{d+1}) \\
  &amp;= \cos(m x_{d+1})\underbrace{(\Box_d u + m^2 u)}_{=0} = 0.
\end{align*}</span></p>
<p>(2) 实际上 (1) 是“<span class="tex-math">\Longleftrightarrow</span>”的。于是考虑： <span class="tex-math tex-display">\begin{cases}
    \Box_2 \bar{u} = 0, \\
    \bar{u}(0) = \bar{g}(\bar{x}) = g(x_1)\cos(m x_2), \\
    \bar{u}_t(0) = \bar{h}(\bar{x}) = h(x_1)\cos(m x_2).
  \end{cases}</span> 由 Poisson 公式<a href="#fn3" class="footnote-ref" id="fnref3" role="doc-noteref"><sup>3</sup></a>： <span class="tex-math tex-display">\begin{align*}
  \bar{u}(x_1, x_2, t)
  &amp;= \frac{1}{2}\partial_t\left(t^2 \fint_{B(\bar{x}, t)} \frac{\bar{g}(y)}{(t^2 + |y - x|^2)^{\frac{1}{2}}}\,\mathrm{d}y\right)
     + \frac{t^2}{2}\fint_{B(\bar{x}, t)} \frac{\bar{h}(y)}{(t^2 + |y - x|^2)^{\frac{1}{2}}}\,\mathrm{d}y, \\
  u(x_1, t) &amp;= \bar{u}(x_1, 0, t). \tag*{$\square$}
\end{align*}</span></p>
</div>

### 习题 12.4

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u</span> 为 <span class="tex-math">\Box u + \lambda u_t = 0</span> 在 <span class="tex-math">\mathbb{R}^d \times (0, \infty)</span> 中的解，<span class="tex-math">\lambda &gt; 0</span>。试求一个指数项，该项乘 <span class="tex-math">u</span> 之后给出了 <span class="tex-math">\Box v + cv = 0</span> 的解，这个操作将 Klein–Gordon 方程的系数反号。</p>
<p><strong>证明：</strong> 令 <span class="tex-math">v = e^{\frac{\lambda}{2}t} u(x, t)</span>，即 <span class="tex-math">u(x, t) = e^{-\frac{\lambda t}{2}} v(x, t)</span>。 <span class="tex-math tex-display">\Box u + \lambda u_t \underset{\substack{\uparrow \\ \text{直接计算}}}{=} e^{-\lambda t/2}\left(\Box v - \frac{\lambda^2}{4}v\right) = 0
  \implies \Box v - \frac{\lambda^2}{4}v = 0. \tag*{$\square$}</span></p>
</div>

### 习题 12.5

<div class="exam-body" v-pre>
<p>证明：对任一给定的 <span class="tex-math">y \in \mathbb{R}^d \setminus \{0\}</span>，<span class="tex-math">u = e^{i(x\cdot y - \sigma t)}</span> 为 Klein–Gordon 方程 <span class="tex-math">u_{tt} - \Delta u + m^2 u = 0</span> 的解，<span class="tex-math">\sigma = \sqrt{|y|^2 + m^2}</span>。</p>
<p><strong>证明：</strong> <span class="tex-math tex-display">\begin{align*}
  u_{tt} &amp;= (-i\sigma)^2 e^{i((x\cdot y) - \sigma t)} = -\bigl(|y|^2 + m^2\bigr)e^{i(x\cdot y - \sigma t)}, \\
  u_{x_j x_j} &amp;= (-i y_j)^2 e^{i(x\cdot y - \sigma t)} \implies -\Delta u = |y|^2 e^{i(x\cdot y - \sigma t)}, \\
  &amp;\implies (\Box + m^2)u = 0. \tag*{$\square$}
\end{align*}</span></p>
</div>

### 习题 12.6

<div class="exam-body" v-pre>
<p>设 <span class="tex-math tex-display">\begin{cases}
    \Box u = 0 &amp; \text{in } \mathbb{R}^3 \times (0, \infty), \\
    u(0) = g,\quad u_t(0) = h &amp; \text{on } \mathbb{R}^3 \times \{0\},
  \end{cases}
  \qquad g, h \in C_c^\infty(\mathbb{R}^3).</span> 求证：<span class="tex-math">\exists\, C &gt; 0</span> s.t. <span class="tex-math">|u(x, t)| \le \dfrac{C}{t}</span>（<span class="tex-math">\leftarrow</span> 这是 <span class="tex-math">t</span> 较大的时候；一般应是 <span class="tex-math">|u(x, t)| \lesssim \dfrac{C}{\langle t \rangle}</span>）。</p>
<p><strong>证明：</strong> 由 Ch 2.4 的 Kirchhoff 公式有 <span class="tex-math tex-display">u(x, t) = \frac{1}{4\pi t^2}\int_{\partial B(x, t)} \bigl(t h(y) + g(y) + \nabla g(y)\cdot(y - x)\bigr)\,\mathrm{d}S_y.</span></p>
<p>① <span class="tex-math">t &lt; 1</span> 时，<span class="tex-math">|h(y)| \lesssim 1</span>， <span class="tex-math tex-display">\therefore\ \left|\frac{1}{4\pi t^2}\int_{\partial B(x, t)} t h(y)\,\mathrm{d}S_y\right| \lesssim |t| \le 1.</span> 后面两项同理（注意 <span class="tex-math">|y - x| = t</span>）。</p>
<p>② <span class="tex-math">t \ge 1</span> 时，由 <span class="tex-math">\operatorname{spt} g, \operatorname{spt} h</span> 紧知，<span class="tex-math">\mathcal{H}^2\bigl(\partial B(x, t) \cap \operatorname{spt} h\bigr) \lesssim 1</span>（<span class="tex-math">\operatorname{spt} g</span> 同理），而被积函数 <span class="tex-math">L^\infty</span> norm <span class="tex-math">\lesssim t</span>， <span class="tex-math tex-display">\therefore\ |u(x, t)| \lesssim \frac{1}{t}. \tag*{$\square$}</span></p>
</div>

### 习题 12.7

<div class="exam-body" v-pre>
<p>设 <span class="tex-math tex-display">\begin{cases}
    \Box u = 0 &amp; \text{in } \mathbb{R}^2 \times (0, \infty), \\
    u(0) = g,\quad u_t(0) = h &amp; \text{on } \mathbb{R}^2 \times \{0\},
  \end{cases}
  \qquad g, h \in C_c^\infty.</span> 求证：<span class="tex-math">|u(x, t)| \lesssim \dfrac{1}{\langle t \rangle^{\frac{1}{2}}}</span>。</p>
<p><strong>证明：</strong> 由 Poisson 公式， <span class="tex-math tex-display">u(t, x) = \underbrace{\frac{1}{2\pi}\partial_t \int_{B(x, t)} \frac{g(y)}{\sqrt{t^2 - |y - x|^2}}\,\mathrm{d}y}_{I_1}
          + \underbrace{\frac{1}{2\pi}\int_{B(x, t)} \frac{h(y)}{\sqrt{t^2 - |y - x|^2}}\,\mathrm{d}y}_{I_2}.</span></p>
<p><span class="tex-math tex-display">I_2 = \frac{1}{2\pi}\int_{B(x, t)} \frac{h(y)}{\sqrt{t^2 - |y - x|^2}}\,\mathrm{d}y.</span> 设 <span class="tex-math">g, h</span> 支于 <span class="tex-math">B(0, R)</span> 中，则<a href="#fn4" class="footnote-ref" id="fnref4" role="doc-noteref"><sup>4</sup></a> <span class="tex-math tex-display">\begin{align*}
  |I_2|
  &amp;\underset{\substack{\uparrow \\ \rho = |y - x|}}{\le}
    \frac{\|h\|_{L^\infty}}{2\pi}\int_0^t \int_{\partial B(0, \rho)} \frac{\,\mathrm{d}S}{\sqrt{t^2 - \rho^2}}\,\mathrm{d}\rho \\
  &amp;\le \frac{\|h\|_{L^\infty}}{2\pi}\int_0^t \frac{\mathcal{H}^2\bigl(\partial B(x, \rho) \cap B(0, R)\bigr)}{\sqrt{t^2 - \rho^2}}\,\mathrm{d}\rho \\
  &amp;\lesssim \frac{1}{\sqrt{t}} \underbrace{\left(\int_{\max\{0,\, |x|-R\}}^{\min\{t,\, |x|+R\}} \frac{4\pi R^2}{\sqrt{t - \rho}}\,\mathrm{d}\rho\right)}_{\lesssim\, R^{5/2}}
   \lesssim \frac{1}{\sqrt{\langle t \rangle}}.
\end{align*}</span></p>
<p>对 <span class="tex-math">I_1</span>：变量替换知 <span class="tex-math tex-display">\int_{B(x, t)} \frac{g(y)}{\sqrt{t^2 - |y - x|^2}}\,\mathrm{d}y
  \overset{y = x + tz}{=} t\int_{B(0, 1)} \frac{g(x + tz)}{\sqrt{1 - |z|^2}}\,\mathrm{d}z,</span> <span class="tex-math tex-display">\begin{align*}
  \implies I_1
  &amp;= \frac{1}{2\pi}\partial_t \int_{B(x, t)} \frac{g(y)}{\sqrt{t^2 - |y - x|^2}}\,\mathrm{d}y \\
  &amp;= \frac{1}{2\pi}\int_{B(0, 1)} \frac{g(x + tz)}{\sqrt{1 - |z|^2}}\,\mathrm{d}z
     + \frac{t}{2\pi}\int_{B(0, 1)} \frac{\nabla g(x + tz)\cdot z}{\sqrt{1 - |z|^2}}\,\mathrm{d}z \\
  &amp;\overset{\text{换回 } y = x + tz}{=}
     \frac{1}{2\pi t}\int_{B(x, t)} \frac{g(y)}{\sqrt{t^2 - |y - x|^2}}\,\mathrm{d}y
     + \frac{1}{2\pi t}\int_{B(x, t)} \frac{\nabla g(y)\cdot(y - x)}{\sqrt{t^2 - |y - x|^2}}\,\mathrm{d}y \\
  &amp;\overset{\text{第一项同 } I_2}{\lesssim}
     \frac{1}{t^{3/2}} + \frac{\overbrace{\max |y - x|}^{\le\, t}}{t}\int_{B(x, t)} \frac{\|\nabla g\|_{L^\infty}}{\sqrt{t^2 - |y - x|^2}}\,\mathrm{d}y \\
  &amp;\lesssim \frac{1}{t^{3/2}} + \int_{B(x, t)} \frac{\,\mathrm{d}y}{\sqrt{t^2 - |y - x|^2}}
   \lesssim \frac{1}{\sqrt{\langle t \rangle}}.
\end{align*}</span> <span class="tex-math">\therefore\ I_1 + I_2 \lesssim \dfrac{1}{\sqrt{\langle t \rangle}}</span>。 <span class="tex-math">\square</span></p>
</div>

### 习题 12.8

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u^\varepsilon</span> 为波方程 <span class="tex-math tex-display">\begin{cases}
    \Box_2 u^\varepsilon = 0,\qquad u_t^\varepsilon(0) = 0, \\[4pt]
    u^\varepsilon(0) = g^\varepsilon(x) =
    \begin{cases}
      e^{-\frac{\varepsilon(r - 2)^2}{(r - 1)(3 - r)}}, &amp; 1 &lt; r &lt; 3,\ r = |x|, \\
      0, &amp; \text{otherwise}
    \end{cases}
  \end{cases}</span> 的解，求证： <span class="tex-math tex-display">\sup_{\mathbb{R}^2 \times [0, 4]} |u^\varepsilon(x, t)| \xrightarrow[\text{as } \varepsilon \to 0^+]{} \infty.</span></p>
<p><strong>证明：</strong> 由 Poisson 公式， <span class="tex-math tex-display">u(x, t) = \frac{1}{2\pi}\partial_t \int_{B(x, t)} \frac{g^\varepsilon(y)\,\mathrm{d}y}{\sqrt{t^2 - |y - x|^2}},</span> <span class="tex-math tex-display">\begin{align*}
  \implies u(0, t)
  &amp;= \frac{\partial_t}{2\pi}\int_{B(0, t)} \frac{g^\varepsilon(y)\,\mathrm{d}y}{\sqrt{t^2 - |y|^2}} \\
  &amp;= \frac{\partial_t}{2\pi}\int_1^3 \int_{\partial B(0, \rho)} \frac{e^{-\varepsilon\frac{(\rho - 2)^2}{(\rho - 1)(3 - \rho)}}}{\sqrt{t^2 - \rho^2}}\,\mathrm{d}S\,\mathrm{d}\rho \\
  &amp;= \frac{1}{2\pi}\int_1^3 \frac{t\rho}{(t^2 - \rho^2)^{\frac{3}{2}}}\, e^{-\frac{\varepsilon(\rho - 2)^2}{(\rho - 1)(3 - \rho)}}\,\mathrm{d}\rho {}^{\ast} \\
  &amp;\xrightarrow{\varepsilon \to 0^+} \frac{1}{2\pi}\int_1^3 \frac{t\rho}{(t^2 - \rho^2)^{\frac{3}{2}}}\,\mathrm{d}\rho
   = -t\left(\frac{1}{\sqrt{t^2 - 9}} - \frac{1}{\sqrt{t^2 - 1}}\right) \\
  &amp;\longrightarrow \infty \qquad \text{as } t \to 3. \tag*{$\square$}
\end{align*}</span> <a href="#fn5" class="footnote-ref" id="fnref5" role="doc-noteref"><sup>5</sup></a></p>
<h3 class="unnumbered" id="习题-12.9-波方程-kelvin-变换不变性">习题 12.9* 波方程 Kelvin 变换不变性</h3>
<p>设 <span class="tex-math">u : \mathbb{R}^d \times \mathbb{R}\to \mathbb{R}</span>，其双曲 Kelvin 变换为 <span class="tex-math tex-display">\bar{u}(x, t)
  = u(\bar{x}, \bar{t})\,\bigl|\bar{t}^2 - |\bar{x}|^2\bigr|^{\frac{d - 1}{2}}
  = u\!\left(\frac{x}{|x|^2 - t^2},\, \frac{t}{|x|^2 - t^2}\right)\frac{1}{\bigl||x|^2 - t^2\bigr|^{\frac{d - 1}{2}}},</span> <span class="tex-math">\forall\, |x|^2 \neq t^2</span>，<span class="tex-math">\bar{x} = \dfrac{x}{|x|^2 - t^2}</span>，<span class="tex-math">\bar{t} = \dfrac{t}{|x|^2 - t^2}</span>。求证：<span class="tex-math">\Box u = 0 \implies \Box \bar{u} = 0</span>。</p>
<p><strong>证明：</strong> 设 <span class="tex-math">r = |x|</span>，令 <span class="tex-math tex-display">X = \frac{x}{t^2 - r^2}, \qquad T = \frac{t}{t^2 - r^2}, \qquad 0 &lt; r &lt; t.</span> 则 <span class="tex-math">K : \bigl(\mathbb{R}^{1+d},\, g = -\,\mathrm{d}t^2 + \,\mathrm{d}x_1^2 + \cdots + \,\mathrm{d}x_d^2\bigr) \longrightarrow \bigl(\mathbb{R}^{1+d},\, \bar{g} = -\,\mathrm{d}T^2 + \,\mathrm{d}X_1^2 + \cdots + \,\mathrm{d}X_d^2\bigr)</span> 是共形变换（直接验证将 Minkowski space-time 映到 Minkowski space-time）。</p>
<p>记成极坐标，那么 <span class="tex-math">K : (t, r, \omega) \to (T, R, \omega)</span>：</p>
<p>① <span class="tex-math tex-display">\begin{aligned}
    T &amp;= \frac{t}{t^2 - r^2}, \qquad r &lt; t \quad \text{（$r &gt; t$ 同理可算，略）}, \\
    R &amp;= \frac{r}{t^2 - r^2}, \\
    \omega &amp;= \omega.
  \end{aligned}</span></p>
<p>① 我们先证 <span class="tex-math tex-display">dT^2 - dR^2 = \Omega^2 (dt^2 - dr^2), \qquad \Omega = \frac{1}{t^2 - r^2}.</span> 直接计算： <span class="tex-math tex-display">\begin{align*}
dT &amp;= \partial_t \left(\frac{t}{t^2 - r^2}\right) dt + \partial_r \left(\frac{t}{t^2 - r^2}\right) dr \\
   &amp;= -\frac{r^2 + t^2}{(t^2 - r^2)^2} \, dt + \frac{2rt}{(t^2 - r^2)^2} \, dr, \\
dT^2 &amp;= \left(-\frac{r^2 + t^2}{(t^2 - r^2)^2} \, dt + \frac{2rt}{(t^2 - r^2)^2} \, dr\right)^2, \\
dR &amp;= \partial_t \left(\frac{r}{t^2 - r^2}\right) dt + \partial_r \left(\frac{r}{t^2 - r^2}\right) dr \\
   &amp;= -\frac{2tr}{(t^2 - r^2)^2} \, dt + \frac{t^2 + r^2}{(t^2 - r^2)^2} \, dr, \\
dR^2 &amp;= \left(\frac{-2tr}{(t^2 - r^2)^2} \, dt + \frac{t^2 + r^2}{(t^2 - r^2)^2} \, dr\right)^2.
\end{align*}</span> 因此 <span class="tex-math tex-display">\begin{align*}
dT^2 - dR^2 &amp;\overset{\text{拆括号}}{=} \left(\frac{(r^2 + t^2)^2}{(t^2 - r^2)^4} - \frac{4r^2 t^2}{(t^2 - r^2)^4}\right)(dt^2 - dr^2) \\
            &amp;= \Omega^2 (dt^2 - dr^2), \qquad \Omega = \frac{1}{t^2 - r^2},
\end{align*}</span> <span class="tex-math">\Rightarrow \bar{g} = \Omega^2 g</span>。</p>
<p>② 设 <span class="tex-math">R</span> 为数量曲率（Scalar curvature），则 <span class="tex-math tex-display">\square_g u + \frac{d - 1}{4d} R u = 0</span> 在变换 <span class="tex-math tex-display">g \longmapsto \bar{g} := e^{2\Phi} g, \qquad p = -\frac{4}{d - 1}, \qquad u \longmapsto e^{\frac{2\Phi}{p}} u =: \bar{u}</span> 下不变。特别，由 <span class="tex-math">\Omega &gt; 0</span> 知，取 <span class="tex-math">e^{2\Phi} = \Omega^2</span> 即契合原题。</p>
<p>（直接 check，注意 <span class="tex-math">\square_g = g^{\mu\nu}\partial_\mu\partial_\nu</span>，证明见 Yvonne Choquet-Bruhat, Cécile DeWitt-Morette: <em>Analysis, Manifolds and Physics</em>, Vol. 1, Page 352.）</p>
<p>在 ② 的证明中，最后的结果为<a href="#fn6" class="footnote-ref" id="fnref6" role="doc-noteref"><sup>6</sup></a> <span class="tex-math tex-display">\square_g u - \frac{d - 1}{4d} R u = \left(\square_g \bar{u} - \frac{d - 1}{4d} R \bar{u}\right) \Omega^{-\frac{3 + d}{2}}.</span> 而 <span class="tex-math">\mathbb{R}^{1 + d}</span> 数量曲率为 <span class="tex-math">0</span>，故 <span class="tex-math tex-display">\square_g u = \square_g \bar{u} \cdot \Omega^{-\frac{3 + d}{2}}.</span> <span class="tex-math">\Rightarrow \square_g u = 0 \text{ implies } \square_g \bar{u} = 0</span>。 <span class="tex-math">\square</span></p>
<p><strong>Rmk：</strong>证明参考了 Yvonne Choquet-Bruhat, Cécile DeWitt-Morette: <em>Analysis, Manifolds and Physics</em>, Vol. 2, Page 260. <span class="tex-math">\square</span></p>
</div>

### 习题 12.10

<div class="exam-body" v-pre>
<p>假设 <span class="tex-math">u, v</span> 满足 <span class="tex-math tex-display">\begin{cases}
(u - v)_t = 2a \sin\left(\dfrac{u + v}{2}\right), \\[8pt]
(u + v)_x = \dfrac{2}{a} \sin\left(\dfrac{u - v}{2}\right),
\end{cases}
\qquad a \neq 0.</span> 求证：<span class="tex-math">w := u</span>，<span class="tex-math">w := v</span> 均是 sine-Gordon 方程 <span class="tex-math">w_{xt} = \sin w</span> 的解，并解释为何等价于 <span class="tex-math">\square w = \sin w</span>。</p>
<p><strong>证明：</strong>(1) 第一个方程对 <span class="tex-math">x</span> 求导，第二个方程对 <span class="tex-math">t</span> 求导，可得： <span class="tex-math tex-display">\begin{align*}
u_{xt} - v_{xt} &amp;= a \cos\left(\frac{u + v}{2}\right)(u_x + v_x) = a \cdot \frac{2}{a} \cos\left(\frac{u + v}{2}\right)\sin\left(\frac{u - v}{2}\right) \\
                &amp;= 2 \cos\left(\frac{u + v}{2}\right)\sin\left(\frac{u - v}{2}\right), \\
u_{xt} + v_{xt} &amp;= \frac{1}{a} \cos\left(\frac{u - v}{2}\right)(u_t - v_t) \\
                &amp;\overset{\text{代入第一个方程}}{=} \frac{1}{a} \cos\left(\frac{u - v}{2}\right) \cdot 2a \sin\left(\frac{u + v}{2}\right) \\
                &amp;= 2 \sin\left(\frac{u + v}{2}\right)\cos\left(\frac{u - v}{2}\right).
\end{align*}</span> 相加 <span class="tex-math">\Rightarrow u_{xt} = \sin\left(\dfrac{u + v}{2}\right)\cos\left(\dfrac{u - v}{2}\right) + \cos\left(\dfrac{u + v}{2}\right)\sin\left(\dfrac{u - v}{2}\right) = \sin u</span>。</p>
<p>相减 <span class="tex-math">\Rightarrow v_{xt} = \sin v</span>。</p>
<p><span class="tex-math">\therefore</span> 均为 <span class="tex-math">w_{xt} = \sin w</span> 的解。</p>
<p>(2) 为何等价于 <span class="tex-math">\square w = \sin w</span>？</p>
<p>现有 <span class="tex-math">w_{xt} = \sin w</span>。令 <span class="tex-math">x = \alpha + \beta</span>，<span class="tex-math">t = \alpha - \beta</span>，则 <span class="tex-math">\alpha = \dfrac{x + t}{2}</span>，<span class="tex-math">\beta = \dfrac{x - t}{2}</span>，<a href="#fn7" class="footnote-ref" id="fnref7" role="doc-noteref"><sup>7</sup></a> <span class="tex-math tex-display">\partial_x = \partial_\alpha + \partial_\beta, \qquad \partial_t = \partial_\alpha - \partial_\beta
\quad\Longrightarrow\quad
\partial_x \partial_t w = \sin w \;\text{变成}\; \square_{\alpha\beta} w = \sin w. \tag*{$\square$}</span></p>
</div>

### 习题 12.11

<div class="exam-body" v-pre>
<p>接着 T10，给定 sine-Gordon 方程的一个解 <span class="tex-math">v</span>，我们可以通过解 T10 中的方程组得到另一个解 <span class="tex-math">u</span>，此过程称作 Bäcklund 变换。从 <span class="tex-math">v = 0</span> 开始，用 Bäcklund 变换去计算，<span class="tex-math">a</span> 不同时，<span class="tex-math">u = \text{?}</span></p>
<p><strong>解：</strong><span class="tex-math">v = 0</span> 代入，便有 <span class="tex-math tex-display">\begin{cases}
u_t = 2a \sin \dfrac{u}{2}, \\[8pt]
u_x = \dfrac{2}{a} \sin \dfrac{u}{2}.
\end{cases}</span> 首先有：<span class="tex-math">u_t = a^2 u_x</span>，这是一个传输方程，所以 <span class="tex-math">u</span> 必有形式 <span class="tex-math">f\!\left(at + \dfrac{x}{a}\right)</span>（见课本 Ch 2.1）。</p>
<p>而又注意到 <span class="tex-math tex-display">\begin{align*}
u_t &amp;= 2a \sin \frac{u}{2} = 4a \sin \frac{u}{4} \cos \frac{u}{4} \\
&amp;\Longrightarrow \frac{u_t}{4 \cos^2 \frac{u}{4}} = a \tan \frac{u}{4} \\
&amp;\Longrightarrow \partial_t \left(\tan \frac{u}{4}\right) = a \tan \frac{u}{4}.
\end{align*}</span> 直接计算 <span class="tex-math">\Rightarrow \tan \dfrac{u}{4} = C e^{at + \frac{x}{a}}</span>，故 <span class="tex-math tex-display">u = 4 \arctan\!\left(C e^{at + \frac{x}{a}}\right) \quad \text{为所求。} \tag*{$\square$}</span></p>
</div>

### 习题 12.12

<div class="exam-body" v-pre>
<p>求证 Sobolev 不等式： <span class="tex-math tex-display">\|\partial^{\beta_1} u_1 \cdots \partial^{\beta_m} u_m\|_{L^2(\mathbb{R}^d)} \lesssim \prod_{j=1}^m \|u_j\|_{H^k(\mathbb{R}^d)}, \qquad k &gt; \frac{d}{2}.</span></p>
<p><strong>证明：</strong>我们先证：</p>
<p>① <span class="tex-math">\|\partial^\beta u\|_{L^\infty} \lesssim \|u\|_{H^k}</span>，若 <span class="tex-math">\dfrac{1}{2} - \dfrac{k}{d} + \dfrac{|\beta|}{d} &lt; 0</span>。</p>
<p>此为显见，因此时 <span class="tex-math">k - |\beta| &gt; \dfrac{d}{2}</span>，<span class="tex-math">H^{k - |\beta|} \hookrightarrow L^\infty</span> <span class="tex-math tex-display">\Longrightarrow \|\partial^\beta u\|_{L^\infty} \lesssim \|\partial^\beta u\|_{H^{k - |\beta|}} \lesssim \|u\|_{H^k(\mathbb{R}^d)}.</span></p>
<p>② 若 <span class="tex-math">\dfrac{1}{2} - \dfrac{k - |\beta|}{d} = \dfrac{1}{p} &gt; 0</span>，则 <span class="tex-math">\|\partial^\beta u\|_{L^p} \lesssim \|u\|_{H^k}</span>。</p>
<p>这由 Gagliardo–Nirenberg–Sobolev 不等式是显然的。</p>
<p>③ 若 <span class="tex-math">\dfrac{1}{2} = \dfrac{k - |\beta|}{d}</span>，则 <span class="tex-math">\|\partial^\beta u\|_{L^p} \lesssim \|u\|_{H^k}</span>，<span class="tex-math">\forall 2 \le p &lt; \infty</span>。</p>
<p>这仍是易见的，因为只用证 <span class="tex-math">\|\partial^\beta u\|_{L^p} \lesssim \|u\|_{H^{\frac{d}{2}}}</span>。<span class="tex-math">\forall \varepsilon &gt; 0</span>，<span class="tex-math">H^{\frac{d}{2}} \hookrightarrow H^{\frac{d}{2} - \varepsilon}</span>，再由 GNS 不等式知，<span class="tex-math">\forall p \in [2, \infty)</span>，<span class="tex-math">\exists \varepsilon</span>，s.t. <span class="tex-math">H^{\frac{d}{2} - \varepsilon}(\mathbb{R}^d) \hookrightarrow L^p(\mathbb{R}^d)</span>，故该式成立。</p>
<p>下面开始凑 Hölder 不等式。将 <span class="tex-math">\beta_1, \dots, \beta_m</span> 分成三组：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;">分组</th>
<th style="text-align: left;">满足条件※</th>
<th style="text-align: left;">Hölder 之后的可积指标为</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><span class="tex-math">\lambda_1, \dots, \lambda_r</span></td>
<td style="text-align: left;">满足 ①</td>
<td style="text-align: left;"><span class="tex-math">L^\infty</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">\mu_1, \dots, \mu_s</span></td>
<td style="text-align: left;">满足 ②</td>
<td style="text-align: left;"><span class="tex-math">L^{p_i} \quad (1 \le i \le s,\; 2 \le p_i &lt; \infty \text{ 待定})</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="tex-math">\nu_1, \dots, \nu_t</span></td>
<td style="text-align: left;">满足 ③</td>
<td style="text-align: left;"><span class="tex-math">L^{q_j} \quad \left(1 \le j \le t,\; \dfrac{1}{q_j} = \dfrac{1}{2} - \dfrac{k - |\nu_j|}{d}\right)</span></td>
</tr>
</tbody>
</table>
</div>
<p><a href="#fn8" class="footnote-ref" id="fnref8" role="doc-noteref"><sup>8</sup></a></p>
<p>若能做到 <span class="tex-math tex-display">\begin{align*}
&amp;\bigl\|(\partial^{\lambda_1} u_{\lambda_1} \cdots \partial^{\lambda_r} u_{\lambda_r}) \cdot (\partial^{\mu_1} u_{\mu_1} \cdots \partial^{\mu_s} u_{\mu_s}) \cdot (\partial^{\nu_1} u_{\nu_1} \cdots \partial^{\nu_t} u_{\nu_t})\bigr\|_{L^2} \\
&amp;\quad \le \|\partial^{\lambda_1} u_{\lambda_1}\|_{L^\infty} \cdots \|\partial^{\lambda_r} u_{\lambda_r}\|_{L^\infty} \cdot \|\partial^{\mu_1} u_{\mu_1}\|_{L^{p_1}} \cdots \|\partial^{\mu_s} u_{\mu_s}\|_{L^{p_s}} \\
&amp;\qquad \cdot \|\partial^{\nu_1} u_{\nu_1}\|_{L^{q_1}} \cdots \|\partial^{\nu_t} u_{\nu_t}\|_{L^{q_t}},
\end{align*}</span> 则再由 ①<span class="tex-math">\sim</span>③ 即有上式 <span class="tex-math">\lesssim \prod_{j=1}^m \|u_j\|_{H^k(\mathbb{R}^d)}</span>。</p>
<p>下面只用验证 Hölder 不等式的指标的确能做到。i.e. 可选取 <span class="tex-math">p_i \in [2, +\infty)</span>，s.t. <span class="tex-math tex-display">\frac{1}{2} = \sum_{i=1}^s \frac{1}{p_i} + \sum_{j=1}^t \frac{1}{q_j} + \frac{1}{\infty} + \cdots + \frac{1}{\infty}.</span> 这是因为 <span class="tex-math tex-display">\begin{align*}
\sum_{j=1}^t \frac{1}{q_j} &amp;= \frac{t}{2} - \frac{kt}{d} + \sum_{j=1}^t \frac{|\nu_j|}{d} \\
&amp;\le \frac{t}{2} - \frac{kt}{d} + \frac{k}{d},
\end{align*}</span> 而右边 <span class="tex-math">&lt; \dfrac{1}{2}</span> <span class="tex-math tex-display">\begin{align*}
\Longleftrightarrow \frac{t}{2} - \frac{(t - 1)k}{d} &lt; \frac{1}{2}
&amp;\Longleftrightarrow \frac{t - 1}{2} &lt; \frac{(t - 1)k}{d} \\
&amp;\Longleftrightarrow k &gt; \frac{d}{2} \quad \checkmark \quad \text{说明可以做到。}
\end{align*}</span> 于是，可选取恰当的 <span class="tex-math">p_1, \dots, p_s</span>，s.t. <span class="tex-math tex-display">\frac{1}{2} = \frac{1}{\infty} + \cdots + \frac{1}{\infty} + \frac{1}{p_1} + \cdots + \frac{1}{p_s} + \frac{1}{q_1} + \cdots + \frac{1}{q_t}.</span> 证毕！ <span class="tex-math">\square</span></p>
</div>

### 习题 12.13

<div class="exam-body" v-pre>
<p>光滑映射 <span class="tex-math">u \colon \mathbb{R}^n \times [0, \infty) \to \mathbb{R}^m</span>，<span class="tex-math">u = (u^1, \dots, u^m)</span> 被称作射到 <span class="tex-math">S^{m-1}</span> 的波映射（Wave map into <span class="tex-math">S^{m-1}</span>），是指 <span class="tex-math tex-display">\begin{cases}
|u| = 1 &amp; \text{in } \mathbb{R}^n \times [0, \infty), \\
u_{tt} - \Delta u \perp S^{m-1} &amp; \text{at } u.
\end{cases}</span> 求证：<span class="tex-math">u_{tt} - \Delta u = (|\nabla u|^2 - |u_t|^2) u</span>。</p>
<p><strong>证明：</strong>显见 <span class="tex-math">u_{tt} - \Delta u \parallel u</span>，因 <span class="tex-math">u_{tt} - \Delta u \perp S^{m-1}</span> at <span class="tex-math">u \in S^{m-1}</span>。而 <span class="tex-math">|u|^2 = 1 \Rightarrow \partial_t |u|^2 = 2 u \cdot u_t = 0 \Rightarrow u \cdot u_t = 0</span> <span class="tex-math tex-display">\Longrightarrow u_{tt} \cdot u = \partial_t(u_t \cdot u) - u_t \cdot u_t = -|u_t|^2.</span></p>
<p>同样， <span class="tex-math tex-display">\begin{align*}
\Delta u \cdot u &amp;= \sum_{j=1}^n u_{x_j x_j} \cdot u \\
&amp;= \underbrace{\sum_{j=1}^n (u \cdot u_{x_j})_{x_j}}_{\text{因 } u_{x_j} \cdot u = \frac{\partial_{x_j}|u|^2}{2} = 0} - \sum_{j=1}^n u_{x_j}^2 \\
&amp;= 0 - |\nabla u|^2.
\end{align*}</span> 故 <span class="tex-math tex-display">\begin{cases}
(\square u) \cdot u = |\nabla u|^2 - |u_t|^2, \\
\square u \parallel u
\end{cases}
\Longrightarrow \square u = (|\nabla u|^2 - |u_t|^2) u. \tag*{$\square$}</span></p>
</div>

### 习题 12.14

<div class="exam-body" v-pre>
<p>若 <span class="tex-math">u</span> 是射入 <span class="tex-math">S^{m-1}</span> 的波映射（如 13 所述），且具有紧支集（关于 <span class="tex-math">x</span>）。求证： <span class="tex-math tex-display">\frac{d}{dt} \int_{\mathbb{R}^n} \bigl(|u_t|^2 + |\nabla u|^2\bigr)\, dx = 0.</span></p>
<p><strong>证明：</strong><a href="#fn9" class="footnote-ref" id="fnref9" role="doc-noteref"><sup>9</sup></a> <span class="tex-math tex-display">\begin{align*}
\frac{d}{dt} \int_{\mathbb{R}^n} \bigl(|u_t|^2 + |\nabla u|^2\bigr)\, dx
&amp;= \sum_{i=1}^m \frac{d}{dt} \int_{\mathbb{R}^n} \bigl(|u_t^i|^2 + |\nabla u^i|^2\bigr)\, dx \\
&amp;= \sum_{i=1}^m \int_{\mathbb{R}^n} \bigl(u_t^i u_{tt}^i + \nabla u_t^i \cdot \nabla u^i\bigr)\, dx \\
&amp;\overset{\text{分部积分}}{=} \sum_{i=1}^m \int_{\mathbb{R}^n} u_t^i (u_{tt}^i - \Delta u^i)\, dx \\
&amp;= \int_{\mathbb{R}^n} u_t \cdot \square u \, dx \\
&amp;= \int_{\mathbb{R}^n} (|\nabla u|^2 - |u_t|^2) \underbrace{(u \cdot u_t)}_{=\,0}\, dx \\
&amp;= 0. \tag*{$\square$}
\end{align*}</span></p>
</div>

### 习题 12.15

<div class="exam-body" v-pre>
<p>跳过。（书上 §12.4 明明有更强的结论）。</p>
</div>

## 关于 NLS

### 习题 12.16

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u</span> 为复值函数，满足 NLS <span class="tex-math tex-display">i u_t + \Delta u = f(|u|^2) u \quad \text{in } \mathbb{R}^d \times (0, \infty), \tag{$*$}</span> <span class="tex-math">f \colon \mathbb{R} \to \mathbb{R}</span>。求证：若 <span class="tex-math">\xi \in \mathbb{R}^d</span>，则 <span class="tex-math tex-display">w(x, t) := e^{\frac{i}{4}(2\xi \cdot x - |\xi|^2 t)} u(x - \xi t, t)</span> 也满足 NLS。（称作 Galilean Invariance）。</p>
<p><strong>证明：</strong> <span class="tex-math tex-display">\begin{align*}
\partial_t w &amp;= e^{\frac{i}{4}(2\xi \cdot x - |\xi|^2 t)} \left( \frac{-i |\xi|^2}{4} u(x - \xi t, t) + u_t(x - \xi t, t) - \sum_{j=1}^d u_{x_j}(x - \xi t, t) \cdot \xi_j \right), \\
\partial_{x_j} w &amp;= e^{\frac{i}{4}(2\xi \cdot x - |\xi|^2 t)} \left( \frac{i}{2} \xi_j u(x - \xi t, t) + u_{x_j}(x - \xi t, t) \right), \\
\partial_{x_j}^2 w &amp;= e^{\frac{i}{4}(2\xi \cdot x - |\xi|^2 t)} \Biggl[ \frac{i}{2} \xi_j \left( \frac{i}{2} \xi_j u(x - \xi t, t) + u_{x_j}(x - \xi t, t) \right) \\*
&amp;\qquad\qquad\qquad\quad + \frac{i}{2} \xi_j u_{x_j}(x - \xi t, t) + u_{x_j x_j}(x - \xi t, t) \Biggr],
\end{align*}</span> 从而 <span class="tex-math tex-display">\Delta w = e^{\frac{i}{4}(2\xi \cdot x - |\xi|^2 t)} \cdot \left( -\frac{|\xi|^2}{4} u(x - \xi t, t) + \sum_{j=1}^d i \cdot u_{x_j}(x - \xi t, t) \cdot \xi_j + \Delta u(x - \xi t, t) \right),</span> 进而<a href="#fn10" class="footnote-ref" id="fnref10" role="doc-noteref"><sup>10</sup></a> <span class="tex-math tex-display">\begin{align*}
i w_t - \Delta w &amp;= e^{\frac{i}{4}(2\xi \cdot x - |\xi|^2 t)} \underbrace{(i u_t - \Delta u)}_{=\, f(|u|^2) u} \\
&amp;\overset{|w| = |u|}{=} f(|w|^2) \cdot w. \tag*{$\square$}
\end{align*}</span></p>
</div>

### 习题 12.17–12.18

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u</span> 为 <span class="tex-math">(*)</span> 的速降解。求证：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{d}{dt} \displaystyle\int_{\mathbb{R}^d} |u|^2 \, dx = 0</span>（质量守恒）。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{d}{dt} \displaystyle\int_{\mathbb{R}^d} \bigl(|\nabla u|^2 + F(|u|^2)\bigr)\, dx = 0</span>，<span class="tex-math">F' = f</span>（能量守恒）。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{d}{dt} \displaystyle\int_{\mathbb{R}^d} \dfrac{\bar{u} \nabla u - u \nabla \bar{u}}{2i} \, dx = 0</span>（动量守恒）。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{d^2}{dt^2} \displaystyle\int_{\mathbb{R}^d} |u|^2 |x|^2 \, dx = 8 \displaystyle\int_{\mathbb{R}^d} |\nabla u|^2 \, dx + 4d \displaystyle\int_{\mathbb{R}^d} \bigl(f(|u|^2) u^2 - F(|u|^2)\bigr)\, dx</span>。<a href="#fn11" class="footnote-ref" id="fnref11" role="doc-noteref"><sup>11</sup></a></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>用 (4) 去证，(NLS) <span class="tex-math">i u_t + \Delta u = -|u|^2 u</span> in <span class="tex-math">\mathbb{R}^d \times (0, \infty)</span> 在 <span class="tex-math tex-display">E(0) = \int_{\mathbb{R}^d} \left(|\nabla u(\cdot, 0)|^2 - \frac{|u(\cdot, 0)|^4}{2}\right) dx &lt; 0</span> 时无整体解，其中 <span class="tex-math">d \ge 2</span>。</p>
</dd>
</dl>
<p><strong>证明：</strong>(1) <span class="tex-math tex-display">\frac{d}{dt} \int_{\mathbb{R}^d} |u|^2 \, dx = 2 \operatorname{Re} \int_{\mathbb{R}^d} \bar{u} u_t \, dx.</span> <span class="tex-math">(*)</span> 两边乘以 <span class="tex-math">2\bar{u}</span> 得，<span class="tex-math">2\bar{u} u_t - i \Delta u \cdot \bar{u} = -i \bar{u} u f(|u|^2) = -i |u|^2 f(|u|^2)</span>。<a href="#fn12" class="footnote-ref" id="fnref12" role="doc-noteref"><sup>12</sup></a></p>
<p><span class="tex-math tex-display">\begin{align*}
\therefore \frac{d}{dt} \int_{\mathbb{R}^d} |u|^2 \, dx
&amp;= 2 \operatorname{Re} \int_{\mathbb{R}^d} \Bigl( i \bar{u} \Delta u \underbrace{- i |u|^2 f(|u|^2)}_{\text{实}} \Bigr)\, dx \\
&amp;= 2 \operatorname{Re} \int_{\mathbb{R}^d} i \bar{u} \Delta u \, dx \\
&amp;= -2 \operatorname{Im} \int_{\mathbb{R}^d} \bar{u} \Delta u \, dx \\
&amp;= 2 \operatorname{Im} \int_{\mathbb{R}^d} |\nabla u|^2 \, dx = 0.
\end{align*}</span></p>
<p>(2) <span class="tex-math tex-display">\frac{d}{dt} \int_{\mathbb{R}^d} \bigl(|\nabla u|^2 + F(|u|^2)\bigr)\, dx
= \underbrace{\operatorname{Re} \int_{\mathbb{R}^d} 2 \nabla u_t \cdot \nabla \bar{u} \, dx}_{I_1}
+ \underbrace{\frac{d}{dt} \int_{\mathbb{R}^d} F(|u|^2) \, dx}_{I_2}.</span> 分别计算 <span class="tex-math">I_1</span> 与 <span class="tex-math">I_2</span>： <span class="tex-math tex-display">\begin{align*}
I_1 &amp;= 2 \operatorname{Re} \int_{\mathbb{R}^d} \nabla \bar{u} \cdot \nabla u_t \, dx \\
    &amp;\overset{\text{分部积分}}{=} -2 \operatorname{Re} \int_{\mathbb{R}^d} u_t \cdot \Delta \bar{u} \, dx \\
    &amp;= -2 \operatorname{Re} \int_{\mathbb{R}^d} \Delta \bar{u} \cdot (-i) \bigl(-\Delta u + f(|u|^2) u\bigr)\, dx \\
    &amp;= -2 \operatorname{Im} \int_{\mathbb{R}^d} \Bigl( \underbrace{|\Delta u|^2}_{\operatorname{Im} = 0} + \Delta \bar{u} \cdot u \cdot f(|u|^2) \Bigr)\, dx \\
    &amp;= 2 \operatorname{Im} \int_{\mathbb{R}^d} \bar{u} \cdot \Delta u \, f(|u|^2) \, dx.
\end{align*}</span> 而 <span class="tex-math tex-display">\begin{align*}
I_2 &amp;= \int_{\mathbb{R}^d} f(|u|^2) \partial_t (|u|^2) \, dx \\
    &amp;\overset{|u|^2 = u\bar{u}}{=} 2 \operatorname{Re} \int_{\mathbb{R}^d} f(|u|^2) \bar{u} u_t \, dx \\
    &amp;\overset{\text{代入 } i u_t + \Delta u = f(|u|^2) u}{=} 2 \operatorname{Re} \int_{\mathbb{R}^d} f(|u|^2) \bar{u} \bigl(f(|u|^2) u - \Delta u\bigr) \cdot (-i)\, dx \\
    &amp;= 2 \operatorname{Im} \int_{\mathbb{R}^d} f(|u|^2) \bar{u} \bigl(f(|u|^2) u - \Delta u\bigr)\, dx \\
    &amp;= 2 \operatorname{Im} \int_{\mathbb{R}^d} \Bigl( \underbrace{|u|^2 f^2(|u|^2)}_{\operatorname{Im} = 0} - f(|u|^2) \bar{u} \Delta u \Bigr)\, dx \\
    &amp;= -2 \operatorname{Im} \int_{\mathbb{R}^d} \bar{u} \Delta u \, f(|u|^2) \, dx = -I_1.
\end{align*}</span> <span class="tex-math tex-display">\therefore I_1 + I_2 = 0 = \frac{d}{dt} \int_{\mathbb{R}^d} \bigl(|\nabla u|^2 + F(|u|^2)\bigr)\, dx.</span></p>
<p><strong>(3)</strong> <span class="tex-math tex-display">\begin{align*}
\frac{\mathrm{d}}{\mathrm{d}t}\int_{\mathbb{R}^d}\frac{\bar{u}\nabla u - u\nabla\bar{u}}{2\mathrm{i}}\,\mathrm{d}x
&amp;= \frac{\mathrm{d}}{\mathrm{d}t}\int_{\mathbb{R}^d}\operatorname{Im}(\bar{u}\nabla u)\,\mathrm{d}x
 = \operatorname{Im}\int_{\mathbb{R}^d}\frac{\mathrm{d}}{\mathrm{d}t}(\bar{u}\nabla u)\,\mathrm{d}x \\
&amp;= \operatorname{Im}\int_{\mathbb{R}^d}\bigl(\bar{u}_t\nabla u + u\nabla\bar{u}_t\bigr)\,\mathrm{d}x \\
&amp;\xlongequal{\text{第 2 项分部积分}} \operatorname{Im}\int_{\mathbb{R}^d}\bigl(\bar{u}_t\nabla u - \nabla u\cdot\bar{u}_t\bigr)\,\mathrm{d}x = 0.
\end{align*}</span></p>
<p><strong>(4)</strong> 先求 <span class="tex-math tex-display">\begin{align*}
\frac{\mathrm{d}}{\mathrm{d}t}\int_{\mathbb{R}^d}|x|^2|u|^2\,\mathrm{d}x
&amp;= \int_{\mathbb{R}^d}|x|^2\partial_t(u\bar{u})\,\mathrm{d}x
 = 2\int_{\mathbb{R}^d}|x|^2\operatorname{Re}(\bar{u}u_t)\,\mathrm{d}x \\
&amp;= 2\int_{\mathbb{R}^d}|x|^2\operatorname{Re}\bigl(\bar{u}\cdot(-\mathrm{i})(f(|u|^2)u - \Delta u)\bigr)\,\mathrm{d}x \\
&amp;= 2\int_{\mathbb{R}^d}\Biggl(\underbrace{\operatorname{Re}\bigl(|x|^2|u|^2 f(|u|^2)\cdot(-\mathrm{i})\bigr)}_{=\,0\text{（因}\,f\,\text{实值）}} - |x|^2\operatorname{Re}\bigl((-\mathrm{i})\bar{u}\Delta u\bigr)\Biggr)\,\mathrm{d}x \\
&amp;= -2\int_{\mathbb{R}^d}|x|^2\operatorname{Im}(\bar{u}\Delta u)\,\mathrm{d}x \\
&amp;= -2\int_{\mathbb{R}^d}|x|^2\operatorname{Im}\Bigl(\bar{u}\Delta u + \underbrace{|\nabla u|^2}_{\substack{\text{实值，}\\\text{故 }\operatorname{Im}=0}}\Bigr)\,\mathrm{d}x \\
&amp;= -2\int_{\mathbb{R}^d}|x|^2\cdot\operatorname{Im}\left(\sum_{i=1}^d\bigl(\bar{u}\partial_i^2 u + \partial_i u\,\partial_i\bar{u}\bigr)\right)\,\mathrm{d}x \\
&amp;= -2\int_{\mathbb{R}^d}|x|^2\operatorname{Im}\sum_{i=1}^d\partial_i(\bar{u}\partial_i u)\,\mathrm{d}x \\
&amp;= -2\int |x|^2\cdot\nabla\cdot(\operatorname{Im}\bar{u}\nabla u)\,\mathrm{d}x \\
&amp;\xlongequal{\text{分部积分}} +2\int(\nabla|x|^2)\cdot\operatorname{Im}(\bar{u}\nabla u)\,\mathrm{d}x
 \qquad \bigl(\nabla|x|^2 = (2x_1,\dots,2x_d) = 2x\bigr) \\
&amp;= 4\int x\cdot\operatorname{Im}(\bar{u}\nabla u)\,\mathrm{d}x
 = 4\operatorname{Im}\int \bar{u}(x\cdot\nabla u)\,\mathrm{d}x.
\end{align*}</span> <span class="tex-math tex-display">\left[\begin{aligned}
&amp;= 4\operatorname{Im}\int \bar{u}\cdot|x|\left(\nabla u\cdot\frac{x}{|x|}\right)\,\mathrm{d}x
&amp;&amp; \text{（令 } u_r = \frac{\nabla u\cdot x}{|x|},\ r = |x|\text{）} \\
&amp;= 4\operatorname{Im}\int r\bar{u}u_r\,\mathrm{d}x.
\end{aligned}\right.</span></p>
<p><strong>【原稿批注】</strong>这里面好像有一个地方正负号反了，但是最后结论是对的。懒得找了。</p>
<p>再求一导： <span class="tex-math tex-display">\begin{align*}
\frac{\mathrm{d}^2}{\mathrm{d}t^2}\int_{\mathbb{R}^d}|x|^2|u|^2\,\mathrm{d}x
&amp;= \frac{\mathrm{d}}{\mathrm{d}t}\left(4\operatorname{Im}\int_{\mathbb{R}^d}\bar{u}(x\cdot\nabla u)\,\mathrm{d}x\right) \\
&amp;= 4\operatorname{Im}\int_{\mathbb{R}^d}\bigl(\bar{u}_t(x\cdot\nabla u) + \bar{u}(x\cdot\nabla u_t)\bigr)\,\mathrm{d}x \\
&amp;= 4\operatorname{Im}\int_{\mathbb{R}^d}\sum_{j=1}^d\bigl(\bar{u}_t x_j\cdot u_{x_j} + \bar{u} x_j\cdot\partial_{x_j}u_t\bigr)\,\mathrm{d}x \\
&amp;\xlongequal{\text{第 2 项分部积分}} 4\operatorname{Im}\int_{\mathbb{R}^d}\sum_{j=1}^d\bigl(\bar{u}_t x_j u_{x_j} - (\bar{u}x_j)_{x_j}u_t\bigr)\,\mathrm{d}x \\
&amp;= 4\operatorname{Im}\int_{\mathbb{R}^d}\sum_{j=1}^d\bigl(\bar{u}_t x_j u_{x_j} - \bar{u}_{x_j}x_j u_t - \bar{u}u_t\bigr)\,\mathrm{d}x \\
&amp;= -8\,{\underbrace{\operatorname{Im}\int_{\mathbb{R}^d}\sum_{j=1}^d u_t\bar{u}_{x_j}x_j\,\mathrm{d}x}_{J_1}}
   - 4d\,{\underbrace{\operatorname{Im}\int_{\mathbb{R}^d}\bar{u}u_t\,\mathrm{d}x}_{J_2}}.
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
J_2 &amp;= \operatorname{Im}\int_{\mathbb{R}^d}\bar{u}u_t\,\mathrm{d}x
 = \operatorname{Re}\int_{\mathbb{R}^d}\bar{u}(-\mathrm{i}u_t)\,\mathrm{d}x \\
&amp;= \operatorname{Re}\int_{\mathbb{R}^d}\bar{u}\bigl(\Delta u - f(|u|^2)u\bigr)\,\mathrm{d}x \\
&amp;= \operatorname{Re}\int_{\mathbb{R}^d}\bigl(\bar{u}\Delta u - f(|u|^2)|u|^2\bigr)\,\mathrm{d}x \\
&amp;\xlongequal{\text{分部积分}} \operatorname{Re}\int_{\mathbb{R}^d}\bigl(-|\nabla u|^2 - f(|u|^2)|u|^2\bigr)\,\mathrm{d}x \\
&amp;\implies -4d J_2 = 4d\int_{\mathbb{R}^d}|\nabla u|^2\,\mathrm{d}x + 4d\int_{\mathbb{R}^d}f(|u|^2)|u|^2\,\mathrm{d}x.
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
J_1 &amp;= \operatorname{Im}\int_{\mathbb{R}^d}\sum_{j=1}^d u_t\bar{u}_{x_j}x_j\,\mathrm{d}x \\
&amp;= \operatorname{Im}\sum_{j=1}^d\int_{\mathbb{R}^d}\bigl(\mathrm{i}\Delta u - \mathrm{i}u f(|u|^2)\bigr)\bar{u}_{x_j}x_j\,\mathrm{d}x \\
&amp;= {\underbrace{-\operatorname{Re}\int_{\mathbb{R}^d}\Delta u\cdot(\nabla\bar{u}\cdot x)\,\mathrm{d}x}_{K_1}}
   + {\underbrace{\operatorname{Re}\sum_{j=1}^d\int_{\mathbb{R}^d}u\bar{u}_{x_j}x_j f(|u|^2)\,\mathrm{d}x}_{K_2}}.
\end{align*}</span></p>
<p><span class="tex-math tex-display">\begin{align*}
K_2 &amp;= \operatorname{Re}\sum_{j=1}^d\int_{\mathbb{R}^d}u\bar{u}_{x_j}x_j f(|u|^2)\,\mathrm{d}x \\
&amp;= \frac{1}{2}\operatorname{Re}\sum_{j=1}^d\int_{\mathbb{R}^d}\underbrace{\partial_j(|u|^2)}_{=\,2\operatorname{Re}(\bar{u}_{x_j}u)}\cdot x_j f(|u|^2)\,\mathrm{d}x \\
&amp;\xlongequal{F' = f} \frac{1}{2}\operatorname{Re}\sum_{j=1}^d\int_{\mathbb{R}^d}\partial_j(|u|^2)F'(|u|^2)\cdot x_j\,\mathrm{d}x \\
&amp;= \frac{1}{2}\operatorname{Re}\sum_{j=1}^d\int_{\mathbb{R}^d}\partial_j\bigl(F(|u|^2)\bigr)\cdot x_j\,\mathrm{d}x \\
&amp;\xlongequal{\text{分部积分}} -\frac{1}{2}\operatorname{Re}\sum_{j=1}^d\int_{\mathbb{R}^d}F(|u|^2)\underbrace{\partial_j x_j}_{=\,1}\,\mathrm{d}x
 = -\frac{d}{2}\int_{\mathbb{R}^d}F(|u|^2)\,\mathrm{d}x.
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
K_1 &amp;= -\operatorname{Re}\int_{\mathbb{R}^d}\Delta u(\nabla\bar{u}\cdot x)\,\mathrm{d}x \\*
&amp;\xlongequal{\text{分部积分}} \operatorname{Re}\int_{\mathbb{R}^d}\nabla u\cdot\nabla(\nabla\bar{u}\cdot x)\,\mathrm{d}x \\
&amp;= \operatorname{Re}\int_{\mathbb{R}^d}\sum_j\sum_k\bigl(u_{x_k}\overline{u_{x_j}}\delta_{jk} + u_{x_k}\overline{u_{x_j x_k}}x_j\bigr)\,\mathrm{d}x \\
&amp;= \operatorname{Re}\sum_k\int_{\mathbb{R}^d}u_{x_k}\overline{u_{x_k}}\,\mathrm{d}x + \sum_j\sum_k\operatorname{Re}\int_{\mathbb{R}^d}u_{x_k}\overline{u_{x_j x_k}}x_j\,\mathrm{d}x \\
&amp;= \int_{\mathbb{R}^d}|\nabla u|^2\,\mathrm{d}x + \frac{1}{2}\sum_j\sum_k\operatorname{Re}\int_{\mathbb{R}^d}\bigl(u_{x_k}\overline{u_{x_j x_k}} + u_{x_j x_k}\overline{u_{x_k}}\bigr)x_j\,\mathrm{d}x \\
&amp;= \int_{\mathbb{R}^d}|\nabla u|^2\,\mathrm{d}x + \frac{1}{2}\sum_j\operatorname{Re}\int_{\mathbb{R}^d}x_j\,\partial_j(|\nabla u|^2)\,\mathrm{d}x \\
&amp;\xlongequal{\text{分部积分}} \int_{\mathbb{R}^d}|\nabla u|^2\,\mathrm{d}x - \frac{1}{2}\operatorname{Re}\sum_{j=1}^d\int_{\mathbb{R}^d}|\nabla u|^2\,\mathrm{d}x \\
&amp;= \left(1 - \frac{d}{2}\right)\int_{\mathbb{R}^d}|\nabla u|^2\,\mathrm{d}x.
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
\therefore\ \frac{\mathrm{d}^2}{\mathrm{d}t^2}\int_{\mathbb{R}^d}|x|^2|u|^2\,\mathrm{d}x
&amp;= 8\left(1 - \frac{d}{2}\right)\int_{\mathbb{R}^d}|\nabla u|^2\,\mathrm{d}x - 4d\int_{\mathbb{R}^d}F(|u|^2)\,\mathrm{d}x \\
&amp;\quad + 4d\int_{\mathbb{R}^d}|\nabla u|^2\,\mathrm{d}x + 4d\int_{\mathbb{R}^d}f(|u|^2)|u|^2\,\mathrm{d}x \\
&amp;= 8\int_{\mathbb{R}^d}|\nabla u|^2\,\mathrm{d}x + 4d\int_{\mathbb{R}^d}\bigl(f(|u|^2)|u|^2 - F(|u|^2)\bigr)\,\mathrm{d}x.
\end{align*}</span> (4) 得证。</p>
<p><strong>【原稿批注】</strong>(5) 此处不需要加条件，下面的证明不对。实际上：当 <span class="tex-math">E(0)&lt;0</span> 时，已经可以得到 <span class="tex-math">I(t)=4E(0)t^2+I(0)t+I(0)</span> 是开口向下的抛物线，当 <span class="tex-math">t</span> 很大时该项必为负，与 <span class="tex-math">I</span> 非负矛盾。</p>
<p><strong>(5)</strong> <span style="color: red!75!black">暂时加条件 <span class="tex-math">\operatorname{Im}\int r\bar{\varphi}\varphi_r\,\mathrm{d}x &lt; 0</span>（<span class="tex-math">\varphi = u(0,\cdot)</span> 为初值）。</span></p>
<p>令 <span class="tex-math">I(t) = \displaystyle\int_{\mathbb{R}^d}|x|^2|u|^2\,\mathrm{d}x</span>。由 (4) 证明， <span class="tex-math tex-display">I'(t) = 4\operatorname{Im}\int r\bar{u}u_r\,\mathrm{d}x &lt; 0,</span> 知 <span class="tex-math">I(t) \le I(0) =: A_0</span>，<span class="tex-math">I(0) &gt; 0</span>。 <span class="tex-math tex-display">\begin{align*}
I''(t) &amp;\xlongequal{(4)} 8\int_{\mathbb{R}^d}|\nabla u|^2\,\mathrm{d}x - 4d\int_{\mathbb{R}^d}\frac{|u|^4}{2}\,\mathrm{d}x \\
&amp;= (8 - 4d)\|\nabla u\|_{L^2}^2 + 4d\underbrace{E(0)}_{&lt;\,0} \\
&amp;\implies I''(t) \le (8 - 4d)\|\nabla u\|_{L^2}^2 \le 0 \\
&amp;\implies -I''(t) \ge (4d - 8)\|\nabla u\|_{L^2}^2.
\end{align*}</span> 而先设 <span class="tex-math">d \ge 3</span>： <span class="tex-math tex-display">\begin{align*}
(I'(t))^2 &amp;= 4^2\left(\operatorname{Im}\int r\bar{u}u_r\,\mathrm{d}x\right)^2 \\
&amp;\le 16\left(\int |x|^2|u|^2\,\mathrm{d}x\right)\cdot\|\nabla u\|_{L^2}^2.
\end{align*}</span> 由 <span class="tex-math">I'' \le 0</span>，<span class="tex-math">I'(0) &lt; 0 \implies I'(t) &lt; 0 \implies I(t) &lt; I(0) = A_0</span>，故 <span class="tex-math tex-display">\begin{align*}
(I'(t))^2 &amp;\le 16 A_0\|\nabla u\|_{L^2}^2 \le \frac{-4A_0}{d - 2}\cdot I''(t) \\
&amp;\implies I''(t) \le -\frac{d - 2}{4A_0}(I'(t))^2 \\
&amp;\implies \frac{\mathrm{d}}{\mathrm{d}t}\left(\frac{1}{I'(t)}\right) \ge \frac{d - 2}{4A_0} \\
&amp;\implies \frac{1}{I'(t)} \ge \frac{1}{I'(0)} + \frac{d - 2}{4A_0}t = \frac{4A_0 + (d - 2)t I'(0)}{4A_0 I'(0)} \\
&amp;\implies -4\sqrt{A_0}\|\nabla u\|_{L^2} \le I'(t) \le \frac{4A_0 I'(0)}{4A_0 + (d - 2)I'(0)t} \\
&amp;\implies \|\nabla u\|_{L^2} \ge \frac{-\sqrt{A_0}I'(0)}{4A_0 + (d - 2)I'(0)t}.
\end{align*}</span> 故当 <span class="tex-math">t \to -\dfrac{4A_0}{(d - 2)I'(0)} + 0</span> 时，<span class="tex-math">\|\nabla u\|_{L^2} \ge +\infty \implies</span> 无整体解。</p>
<p>当 <span class="tex-math">d = 2</span> 时： <span class="tex-math tex-display">\begin{align*}
I''(t) &amp;= 8E(0), \\
\text{故}\quad I'(t) &amp;= 8E(0)t + I'(0), \\
I(t) &amp;= 4E(0)t^2 + I'(0)t + I(0).
\end{align*}</span> 由 <span class="tex-math">E(0) &lt; 0</span> 知，<span class="tex-math">t</span> 充分大时 <span class="tex-math">I(t) &lt; 0</span>。这与 <span class="tex-math">I(t) = \displaystyle\int_{\mathbb{R}^d}|x|^2|u|^2\,\mathrm{d}x \ge 0</span> 矛盾！ <span class="tex-math">\square</span></p>
<p><strong>Rmk:</strong> 此题（根据书上 Hint）参考了 R. T. Glassey: <em>On the blowing up of solutions to the Cauchy problem for NLS</em>, Journal of Mathematical Physics 18, 1794 (1977)，但原文方程为 <span class="tex-math">\mathrm{i}u_t - \Delta u = F(|u|^2)u</span>，记号与此题有出入。同时，原文是假设 (5) 中添加的条件成立，但 Evans 书上没有。实际上，若 <span class="tex-math">\varphi(x) = u(x,0)</span> 有形式 <span class="tex-math tex-display">\varphi(x) = \mathrm{e}^{-\mathrm{i}|x|^2}\underbrace{\psi(x)}_{\mathclap{\text{实值，非零}}},</span> 则所加条件满足。 <span class="tex-math">\square</span></p>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>按：原稿此处将 <span class="tex-math">|\xi|^2\hat{u} + \hat{u} = \langle\xi\rangle^2\hat{u}</span> 笔误写作 <span class="tex-math">\langle\xi\rangle^2\hat{u} + \hat{u}</span>（且 <span class="tex-math">\widehat{u_{tt}}</span> 简写作 <span class="tex-math">\widehat{u_t}</span>），下行求解已按 <span class="tex-math">\widehat{u_{tt}} + \langle\xi\rangle^2\hat{u} = 0</span> 进行。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn2"><p>按：因 <span class="tex-math">\langle\xi\rangle^2 = 1 + |\xi|^2</span>，由 Plancherel 恒等式上文 <span class="tex-math">I_1</span> 极限严格应为 <span class="tex-math">\frac{1}{2}\bigl(\|\nabla g\|_{L^2(\mathbb{R}^d)}^2 + \|g\|_{L^2(\mathbb{R}^d)}^2\bigr)</span>，相应地此处应为 <span class="tex-math">I \to \frac{1}{2}\int_{\mathbb{R}^d} \bigl(|\nabla g|^2 + |g|^2 + |h|^2\bigr)\,\mathrm{d}x = E(0)</span>。<a href="#fnref2" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn3"><p>按：原稿 Poisson 公式分母笔误写作 <span class="tex-math">(t^2 + |y - x|^2)^{\frac{1}{2}}</span>，正确应为 <span class="tex-math">(t^2 - |y - \bar{x}|^2)^{\frac{1}{2}}</span>。<a href="#fnref3" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn4"><p>按：此处位于 <span class="tex-math">\mathbb{R}^2</span> 中，第一行内层积分域应为 <span class="tex-math">\partial B(x, \rho) \cap B(0, R)</span>，第二、三行应为 1 维测度 <span class="tex-math">\mathcal{H}^1(\partial B(x, \rho) \cap B(0, R)) \le 2\pi R</span>（从而括号内积分 <span class="tex-math">\lesssim R^{3/2}</span>），原稿误沿用 <span class="tex-math">\mathbb{R}^3</span> 球面面积 <span class="tex-math">\mathcal{H}^2</span> 与 <span class="tex-math">4\pi R^2</span>，不影响关于 <span class="tex-math">t</span> 的衰减阶 <span class="tex-math">\langle t \rangle^{-1/2}</span>。<a href="#fnref4" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn5"><p>按：取 <span class="tex-math">t \in (3, 4]</span>。由 <span class="tex-math">\int_{\partial B(0,\rho)}\,\mathrm{d}S = 2\pi\rho</span> 与 <span class="tex-math">\partial_t(t^2 - \rho^2)^{-1/2} = -t(t^2 - \rho^2)^{-3/2}</span>，第三行及第四行左端系数应为 <span class="tex-math">-1</span>（<span class="tex-math">2\pi</span> 消去并带负号），原稿中间步骤漏写 <span class="tex-math">-2\pi</span>，而等号右端 <span class="tex-math">-t\bigl((t^2 - 9)^{-1/2} - (t^2 - 1)^{-1/2}\bigr)</span>（当 <span class="tex-math">t \to 3^+</span> 时趋于 <span class="tex-math">-\infty</span>，故 <span class="tex-math">|u^\varepsilon(0, t)| \to \infty</span>）与结论均正确。<a href="#fnref5" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn6"><p>注：此处原文沿用了 <span class="tex-math">\square_g, R</span> 记号，在一般共形变换 <span class="tex-math">\bar{g} = \Omega^2 g</span>、<span class="tex-math">\bar{u} = \Omega^{-\frac{d-1}{2}} u</span> 下右端对应 <span class="tex-math">\bar{g}</span> 的波算子 <span class="tex-math">\square_{\bar{g}}</span> 与数量曲率 <span class="tex-math">\bar{R}</span>，且前页此处系数符号写作 <span class="tex-math">+\frac{d-1}{4d}</span>。在平直空间 <span class="tex-math">\mathbb{R}^{1+d}</span> 中数量曲率为 <span class="tex-math">0</span>，结论不变。<a href="#fnref6" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn7"><p>注：原文此处变量代换系数有笔误；若取 <span class="tex-math">x = \frac{\alpha + \beta}{2}</span>、<span class="tex-math">t = \frac{\alpha - \beta}{2}</span>，即 <span class="tex-math">\alpha = x + t</span>、<span class="tex-math">\beta = x - t</span>，则严格有 <span class="tex-math">\partial_x = \partial_\alpha + \partial_\beta</span>、<span class="tex-math">\partial_t = \partial_\alpha - \partial_\beta</span> 及 <span class="tex-math">\partial_x \partial_t = \partial_\alpha^2 - \partial_\beta^2 = \square_{\alpha\beta}</span>。<a href="#fnref7" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn8"><p>注：原文此处将 ② 与 ③ 的编号与前页互换，<span class="tex-math">\mu_i</span> 实际对应前页 ③，<span class="tex-math">\nu_j</span> 实际对应前页 ②。<a href="#fnref8" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn9"><p>注：原文第二步求导后漏写了常数因子 <span class="tex-math">2</span>，不影响最终结果为 <span class="tex-math">0</span>。<a href="#fnref9" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn10"><p>注：原文末行笔误将加号写作减号；由上式及 <span class="tex-math">(*)</span> 应为 <span class="tex-math">i w_t + \Delta w = e^{\frac{i}{4}(2\xi\cdot x - |\xi|^2 t)}(i u_t + \Delta u) = f(|w|^2) w</span>。<a href="#fnref10" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn11"><p>注：原文此处写作 <span class="tex-math">f(|u|^2)u^2</span>，实际应为 <span class="tex-math">f(|u|^2)|u|^2</span>。<a href="#fnref11" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn12"><p>注：将 <span class="tex-math">(*)</span> 两边乘以 <span class="tex-math">-i\bar{u}</span> 即得 <span class="tex-math">\bar{u} u_t - i \bar{u} \Delta u = -i |u|^2 f(|u|^2)</span>，其中 <span class="tex-math">-i |u|^2 f(|u|^2)</span> 为纯虚数（原文下方误标作“实”），故其实部为 <span class="tex-math">0</span>。<a href="#fnref12" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
