---
title: "2026 年春季学期高等泛函分析期末试卷"
---

# 2026 年春季学期高等泛函分析期末试卷

<div class="exam-links">

**试题** / [答案](/math/advanced-functional-analysis/2026-spring-final-answers) / [试题+答案](/math/advanced-functional-analysis/2026-spring-final-with-answers) · [下载 PDF（71 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/advanced-functional-analysis/pdf/2026-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/advanced-functional-analysis/latex/2026-spring-final/2026-spring-final.tex)

</div>

## 题 1（20 分）

<div class="exam-body" v-pre>
<p><em>(1) 叙述 Krein-Milman 定理，无需证明.</em></p>
<p><em>(2) 证明 <span class="tex-math">L^1[0,1]</span> 不能等距同构于某个赋范线性空间的对偶空间.</em></p>
</div>

## 题 2（15 分）

<div class="exam-body" v-pre>
<p>定义 <span class="tex-math">\mathrm{P.V.}(\frac{1}{x}) : \mathcal{S}(\mathbb{R}) \to \mathbb{C}</span> 如下： <span class="tex-math tex-display">\left\langle \varphi, \mathrm{P.V.}\left(\frac{1}{x}\right) \right\rangle := \lim_{\varepsilon\to 0} \int_{|x| &gt; \varepsilon} \frac{\varphi(x)}{x} \,\mathrm{d}x.</span> 证明 <span class="tex-math">\mathrm{P.V.}(\frac{1}{x})</span> 为一缓增分布 <em>(tempered distribution)</em>.</p>
</div>

## 题 3（15 分）

<div class="exam-body" v-pre>
<p>给定含单位元的 <span class="tex-math">C^*</span> 代数 <span class="tex-math">\mathcal{A}</span>. 若 <span class="tex-math">\varphi \in \mathcal{A}^*</span> 满足 <span class="tex-math">\varphi(e) = 1 = \|\varphi\|</span>，证明 <span class="tex-math">\varphi</span> 将自伴元映到实数，即对任意 <span class="tex-math">x \in \mathcal{A}</span>，<span class="tex-math">x = x^*</span>，有 <span class="tex-math">\varphi(x) \in \mathbb{R}</span>.</p>
<p>提示：取自伴元 <span class="tex-math">x</span>，考虑 <span class="tex-math">e + \mathrm{i}t x</span>，<span class="tex-math">t \in \mathbb{R}</span>. 注意到 <span class="tex-math">\|e + \mathrm{i}t x\|^2 = \|(e + \mathrm{i}t x)^*(e + \mathrm{i}t x)\|</span>.</p>
</div>

## 题 4（20 分）

<div class="exam-body" v-pre>
<p>给定 <span class="tex-math">\mathbb{C}</span> 上 Hilbert 空间 <span class="tex-math">H</span> 及其上稠定线性算子 <span class="tex-math">A, B</span> 满足 <span class="tex-math">A \subset B</span>.</p>
<p><em>(1) 证明 <span class="tex-math">B^* \subset A^*</span>.</em></p>
<p><em>(2) 证明如果 <span class="tex-math">A</span> 自伴且 <span class="tex-math">B</span> 对称，则 <span class="tex-math">B = A</span>.</em></p>
</div>

## 题 5（20 分）

<div class="exam-body" v-pre>
<p>给定 <span class="tex-math">\mathbb{C}</span> 上 Hilbert 空间 <span class="tex-math">H</span> 上的有界线性算子 <span class="tex-math">T</span>.</p>
<p><em>(1) 具体描述 <span class="tex-math">T</span> 的极分解 <span class="tex-math">T = U|T|</span> 中 <span class="tex-math">U</span> 和 <span class="tex-math">|T|</span> 分别满足的性质（无需证明）；</em></p>
<p><em>(2) 记 <span class="tex-math">|T|</span> 的谱测度为 <span class="tex-math">P</span>. 证明 <span class="tex-math">\operatorname{Ker}(|T|) = \operatorname{Ran}(P(\{0\}))</span>，即</em> <span class="tex-math tex-display">|T|x = 0 \Longleftrightarrow x = P(\{0\})x.</span></p>
<p><em>(3) 定义 <span class="tex-math">\mathbb{R}_+</span> 上函数列 <span class="tex-math">f_n(x) := \frac{1}{x} \wedge n = \min(\frac{1}{x}, n)</span>. 令 <span class="tex-math">U</span> 和 <span class="tex-math">|T|</span> 为 (1) 中算子，证明</em> <span class="tex-math tex-display">Ux = \lim_{n \to \infty} T f_n(|T|)x, \quad \forall x \in H.</span> 提示：定义 <span class="tex-math">g_n(x) := x f_n(x)</span>，注意到 <span class="tex-math">T f_n(|T|) = U|T|f_n(|T|) := Ug_n(|T|)</span>.</p>
</div>

## 题 6（20 分）

<div class="exam-body" v-pre>
<p>考虑 Hilbert 空间 <span class="tex-math">H = \ell^2(\mathbb{Z}) = \{x = (x_n)_{n \in \mathbb{Z}} : x_n \in \mathbb{C}, \sum_{n \in \mathbb{Z}} |x_n|^2 &lt; \infty\}</span>. 定义 <span class="tex-math">T : H \to H</span> <span class="tex-math tex-display">(Tx)_n := x_{n-1} + x_{n+1}, \quad n \in \mathbb{Z}.</span></p>
<p><em>(1) 对 <span class="tex-math">i \in \mathbb{Z}</span>，定义 <span class="tex-math">e_i := (\delta_{in})_{n \in \mathbb{Z}} \in H</span>. 记 <span class="tex-math">x^{\mathrm{ev}} := e_0</span>，<span class="tex-math">x^{\mathrm{odd}} := e_1 - e_{-1}</span>. 定义</em> <span class="tex-math tex-display">H^{\mathrm{ev}} = \overline{\operatorname{span}\{T^k x^{\mathrm{ev}} : k = 0, 1, 2, \dots\}}, \quad H^{\mathrm{odd}} = \overline{\operatorname{span}\{T^k x^{\mathrm{odd}} : k = 0, 1, 2, \dots\}}.</span> <em>证明 <span class="tex-math">H = H^{\mathrm{ev}} \oplus H^{\mathrm{odd}}</span>.</em></p>
<p><em>(2) 定义 <span class="tex-math">\Phi : H \to L^2[0,1]</span>，<span class="tex-math">(\Phi(x))(t) := \sum_{n \in \mathbb{Z}} \mathrm{e}^{2\pi \mathrm{i}n t} x_n</span>，<span class="tex-math">t \in [0,1]</span>，<span class="tex-math">x = (x_n)_{n \in \mathbb{Z}}</span>. 证明 <span class="tex-math">\Phi</span> 为一等距同构，计算 <span class="tex-math">\Phi T \Phi^{-1}</span>.</em></p>
<p><em>(3) 证明 <span class="tex-math">\sigma(T) = [-2,2]</span>. 对 <span class="tex-math">g : [-2,2] \to \mathbb{C}</span> 连续，计算 <span class="tex-math">\Phi g(T) \Phi^{-1}</span>.</em></p>
<p><em>(4) 计算谱测度 <span class="tex-math">\mu^{\mathrm{ev}} := \mu_{x^{\mathrm{ev}}}</span> 和 <span class="tex-math">\mu^{\mathrm{odd}} := \mu_{x^{\mathrm{odd}}}</span>，这里对 <span class="tex-math">x \in H</span>，<span class="tex-math">\mu_x</span> 由如下关系唯一确定：</em> <span class="tex-math tex-display">\langle x, g(T)x \rangle = \int_{\sigma(T)} g(\lambda) \,\mathrm{d}\mu_x(\lambda),</span> <em>对任意 <span class="tex-math">g : \sigma(T) \to \mathbb{C}</span> 连续. 提示：先计算 <span class="tex-math">\Phi(x^{\mathrm{ev}})</span> 和 <span class="tex-math">\Phi(x^{\mathrm{odd}})</span>，再利用 (3).</em></p>
</div>
