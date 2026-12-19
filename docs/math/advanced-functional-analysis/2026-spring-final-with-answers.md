---
title: "2026 年春季学期高等泛函分析期末试卷及参考解答"
---

# 2026 年春季学期高等泛函分析期末试卷及参考解答

<div class="exam-links">

[试题](/math/advanced-functional-analysis/2026-spring-final) / [答案](/math/advanced-functional-analysis/2026-spring-final-answers) / **试题+答案** · [下载 PDF（127 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/advanced-functional-analysis/pdf/2026-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/advanced-functional-analysis/latex/2026-spring-final/2026-spring-final.tex)

</div>

## 题 1（20 分）

<div class="exam-body" v-pre>
<p><em>(1) 叙述 Krein-Milman 定理，无需证明.</em></p>
<p><em>(2) 证明 <span class="tex-math">L^1[0,1]</span> 不能等距同构于某个赋范线性空间的对偶空间.</em></p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>给定局部凸拓扑向量空间 <span class="tex-math">X</span> 和其上非空凸紧集 <span class="tex-math">K</span>，令 <span class="tex-math">\operatorname{ext}(K)</span> 为 <span class="tex-math">K</span> 的 extreme points 的集合，则有 <span class="tex-math tex-display">K = \overline{\operatorname{conv}}(\operatorname{ext}(K))</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若 <span class="tex-math">L^1[0,1]</span> 等距同构于某个赋范空间 <span class="tex-math">X</span> 的对偶空间 <span class="tex-math">X^*</span>，则由 Banach-Alaoglu 定理知 <span class="tex-math">L^1[0,1] \cong X^*</span> 上的单位闭球 <span class="tex-math">B</span> 在 <span class="tex-math">\mathrm{weak}^*</span> 拓扑下是紧的，于是由 Krein-Milman 定理它包含 extreme points.</p>
<p>对任意 <span class="tex-math">f \in B</span>，若 <span class="tex-math">\|f\|_1 &lt; 1</span>，则 <span class="tex-math">f = (1 - \|f\|_1) \cdot 0 + \|f\|_1 \cdot \frac{f}{\|f\|_1}</span> 为 <span class="tex-math">B</span> 中两个不同于 <span class="tex-math">f</span> 的点的凸组合，故 <span class="tex-math">f</span> 不是 extreme point. 若 <span class="tex-math">\|f\|_1 = 1</span>，则存在 <span class="tex-math">T \in (0,1)</span> 使得 <span class="tex-math">\int_0^T |f(t)| \,\mathrm{d}t = \frac{1}{2}</span>. 令 <span class="tex-math tex-display">f_1(t) := 2f(t)\mathbf{1}_{[0,T]}(t), \quad f_2(t) := 2f(t)\mathbf{1}_{(T,1]}(t), \quad t \in [0,1].</span> 容易验证 <span class="tex-math">f_1, f_2 \neq f</span>，<span class="tex-math">f_1, f_2 \in B</span> 且 <span class="tex-math">f = \frac{1}{2}f_1 + \frac{1}{2}f_2</span>，于是 <span class="tex-math">f</span> 不是 extreme point. 综上 <span class="tex-math">B</span> 不包含任何 extreme point，这与前面的结论矛盾.</p>
</dd>
</dl>
</div>

## 题 2（15 分）

<div class="exam-body" v-pre>
<p>定义 <span class="tex-math">\mathrm{P.V.}(\frac{1}{x}) : \mathcal{S}(\mathbb{R}) \to \mathbb{C}</span> 如下： <span class="tex-math tex-display">\left\langle \varphi, \mathrm{P.V.}\left(\frac{1}{x}\right) \right\rangle := \lim_{\varepsilon\to 0} \int_{|x| &gt; \varepsilon} \frac{\varphi(x)}{x} \,\mathrm{d}x.</span> 证明 <span class="tex-math">\mathrm{P.V.}(\frac{1}{x})</span> 为一缓增分布 <em>(tempered distribution)</em>.</p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对任意 <span class="tex-math">\varphi \in \mathcal{S}(\mathbb{R})</span>，注意到 <span class="tex-math">\int_{\varepsilon&lt; |x| &lt; 1} \frac{1}{x} \,\mathrm{d}x = 0</span>，我们有 <span class="tex-math tex-display">\begin{align*}
\int_{|x| &gt; \varepsilon} \frac{\varphi(x)}{x} \,\mathrm{d}x
&amp;= \int_{1 &gt; |x| &gt; \varepsilon} \frac{\varphi(x)}{x} \,\mathrm{d}x + \int_{|x| \geq 1} \frac{\varphi(x)}{x} \,\mathrm{d}x \\
&amp;= \int_{1 &gt; |x| &gt; \varepsilon} \frac{\varphi(x) - \varphi(0)}{x} \,\mathrm{d}x + \int_{|x| \geq 1} \frac{\varphi(x)}{x} \,\mathrm{d}x
\end{align*}</span> 由中值定理知 <span class="tex-math">\sup_{|x| \leq 1} |\varphi(x) - \varphi(0)| \leq |x| \sup_{|x| \leq 1} |\varphi'(x)|</span><span class="exam-errata">（勘误：左端不应取 <span class="tex-math">\sup_{|x|\le 1}</span>，应为 <span class="tex-math">|\varphi(x)-\varphi(0)|\le |x|\sup_{|t|\le 1}|\varphi'(t)|</span>（<span class="tex-math">|x|\le 1</span>））</span>，于是 <span class="tex-math tex-display">\left|\int_{1 &gt; |x| &gt; \varepsilon} \frac{\varphi(x) - \varphi(0)}{x} \,\mathrm{d}x\right| \leq 2 \sup_{|x| \leq 1} |\varphi'(x)|.</span> 对第二项我们有 <span class="tex-math tex-display">\left|\int_{|x| \geq 1} \frac{\varphi(x)}{x} \,\mathrm{d}x\right| \leq \sup_{x \in \mathbb{R}} |x\varphi(x)| \cdot \int_{|x| \geq 1} \frac{1}{x^2} \,\mathrm{d}x = 2 \sup_{x \in \mathbb{R}} |x\varphi(x)|.</span> Combine these two we get <span class="tex-math tex-display">\left|\left\langle \varphi, \mathrm{P.V.}\left(\frac{1}{x}\right) \right\rangle\right| \leq 2 \sup_{x \in \mathbb{R}} |x\varphi(x)| + 2 \sup_{|x| \leq 1} |\varphi'(x)|, \quad \forall \varphi \in \mathcal{S}(\mathbb{R}),</span> so <span class="tex-math">\mathrm{P.V.}(\frac{1}{x}) \in \mathcal{S}'(\mathbb{R})</span>.</p>
</dd>
</dl>
</div>

## 题 3（15 分）

<div class="exam-body" v-pre>
<p>给定含单位元的 <span class="tex-math">C^*</span> 代数 <span class="tex-math">\mathcal{A}</span>. 若 <span class="tex-math">\varphi \in \mathcal{A}^*</span> 满足 <span class="tex-math">\varphi(e) = 1 = \|\varphi\|</span>，证明 <span class="tex-math">\varphi</span> 将自伴元映到实数，即对任意 <span class="tex-math">x \in \mathcal{A}</span>，<span class="tex-math">x = x^*</span>，有 <span class="tex-math">\varphi(x) \in \mathbb{R}</span>.</p>
<p>提示：取自伴元 <span class="tex-math">x</span>，考虑 <span class="tex-math">e + \mathrm{i}t x</span>，<span class="tex-math">t \in \mathbb{R}</span>. 注意到 <span class="tex-math">\|e + \mathrm{i}t x\|^2 = \|(e + \mathrm{i}t x)^*(e + \mathrm{i}t x)\|</span>.</p>
<p><strong>【解答】</strong> 任取自伴元 <span class="tex-math">x</span>，令 <span class="tex-math">\varphi(x) = \alpha + \beta \mathrm{i}</span>，其中 <span class="tex-math">\alpha, \beta \in \mathbb{R}</span>. 断言 <span class="tex-math">\beta = 0</span>. 对 <span class="tex-math">t \in \mathbb{R}</span> 有 <span class="tex-math tex-display">|\varphi(e + \mathrm{i}t x)|^2 = |1 + \mathrm{i}t(\alpha + \beta \mathrm{i})|^2 = (1 - t\beta)^2 + t^2\alpha^2 = t^2(\alpha^2 + \beta^2) - 2t\beta + 1 \leq \|e + \mathrm{i}t x\|^2.</span> 另一方面我们有 <span class="tex-math tex-display">\|e + \mathrm{i}t x\|^2 = \|(e + \mathrm{i}t x)^*(e + \mathrm{i}t x)\| = \|e + t^2 x^2\| \leq 1 + t^2 \|x\|^2.</span> 于是 <span class="tex-math">t^2(\alpha^2 + \beta^2) - 2t\beta + 1 \leq 1 + t^2 \|x\|^2</span> 对任意 <span class="tex-math">t \in \mathbb{R}</span> 成立. 令 <span class="tex-math">t \to 0+</span> 知 <span class="tex-math">\beta \geq 0</span>，令 <span class="tex-math">t \to 0-</span> 知 <span class="tex-math">\beta \leq 0</span>，故 <span class="tex-math">\beta = 0</span>.</p>
</div>

## 题 4（20 分）

<div class="exam-body" v-pre>
<p>给定 <span class="tex-math">\mathbb{C}</span> 上 Hilbert 空间 <span class="tex-math">H</span> 及其上稠定线性算子 <span class="tex-math">A, B</span> 满足 <span class="tex-math">A \subset B</span>.</p>
<p><em>(1) 证明 <span class="tex-math">B^* \subset A^*</span>.</em></p>
<p><em>(2) 证明如果 <span class="tex-math">A</span> 自伴且 <span class="tex-math">B</span> 对称，则 <span class="tex-math">B = A</span>.</em></p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>任取 <span class="tex-math">y \in D(B^*)</span>，则对任意 <span class="tex-math">x \in D(B)</span>，由定义有 <span class="tex-math">\langle Bx, y \rangle = \langle x, B^*y \rangle</span>. 由 <span class="tex-math">A \subset B</span> 知对任意 <span class="tex-math">x \in D(A)</span> <span class="tex-math tex-display">\langle Ax, y \rangle = \langle Bx, y \rangle = \langle x, B^*y \rangle</span> 注意到 <span class="tex-math">|\langle x, B^*y \rangle| \leq C\|x\|</span> 对任意 <span class="tex-math">x \in D(A)</span> 成立，由定义知 <span class="tex-math">y \in D(A^*)</span> 且 <span class="tex-math">A^*y = B^*y</span>，于是 <span class="tex-math">B^* \subset A^*</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由 <span class="tex-math">A</span> 自伴知 <span class="tex-math">A = A^*</span>. 由 <span class="tex-math">B</span> 对称且稠定知 <span class="tex-math">B \subset B^*</span>. 结合 (1) 我们有 <span class="tex-math tex-display">B \subset B^* \subset A^* = A \subset B,</span> 于是上述包含都是等号，特别地 <span class="tex-math">B = A</span>.</p>
</dd>
</dl>
</div>

## 题 5（20 分）

<div class="exam-body" v-pre>
<p>给定 <span class="tex-math">\mathbb{C}</span> 上 Hilbert 空间 <span class="tex-math">H</span> 上的有界线性算子 <span class="tex-math">T</span>.</p>
<p><em>(1) 具体描述 <span class="tex-math">T</span> 的极分解 <span class="tex-math">T = U|T|</span> 中 <span class="tex-math">U</span> 和 <span class="tex-math">|T|</span> 分别满足的性质（无需证明）；</em></p>
<p><em>(2) 记 <span class="tex-math">|T|</span> 的谱测度为 <span class="tex-math">P</span>. 证明 <span class="tex-math">\operatorname{Ker}(|T|) = \operatorname{Ran}(P(\{0\}))</span>，即</em> <span class="tex-math tex-display">|T|x = 0 \Longleftrightarrow x = P(\{0\})x.</span></p>
<p><em>(3) 定义 <span class="tex-math">\mathbb{R}_+</span> 上函数列 <span class="tex-math">f_n(x) := \frac{1}{x} \wedge n = \min(\frac{1}{x}, n)</span>. 令 <span class="tex-math">U</span> 和 <span class="tex-math">|T|</span> 为 (1) 中算子，证明</em> <span class="tex-math tex-display">Ux = \lim_{n \to \infty} T f_n(|T|)x, \quad \forall x \in H.</span> 提示：定义 <span class="tex-math">g_n(x) := x f_n(x)</span>，注意到 <span class="tex-math">T f_n(|T|) = U|T|f_n(|T|) := Ug_n(|T|)</span>.</p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">|T|</span> 为正算子，<span class="tex-math">U</span> 为一部分等距算子. <span class="tex-math">U|_{\overline{\operatorname{Ran}(|T|)}}</span> 为 <span class="tex-math">\operatorname{Ran}(|T|)</span><span class="exam-errata">（勘误：原文作 <span class="tex-math">\operatorname{Ran}(|T|)</span>，应为 <span class="tex-math">\overline{\operatorname{Ran}(|T|)}</span>）</span>到 <span class="tex-math">\overline{\operatorname{Ran}(T)}</span> 上的等距，<span class="tex-math">U</span> 限制在 <span class="tex-math">\overline{\operatorname{Ran}(|T|)}^\perp = \operatorname{Ker}(|T|)</span> 上为 <span class="tex-math">0</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">|T|</span> 为正算子，故自伴. 由谱定理知 <span class="tex-math tex-display">\||T|x\|^2 = \langle x, |T|^2 x \rangle = \int_{\sigma(|T|)} \lambda^2 \,\mathrm{d}P_x(\lambda),</span> 这里正测度 <span class="tex-math">P_x</span> 由 <span class="tex-math">P_x(E) = \langle x, P(E)x \rangle</span> 决定. 于是 <span class="tex-math">|T|x = 0</span> 当且仅当 <span class="tex-math">\int_{\sigma(T)} \lambda^2 \,\mathrm{d}P_x(\lambda) = 0</span><span class="exam-errata">（勘误：积分域原文作 <span class="tex-math">\sigma(T)</span>，应为 <span class="tex-math">\sigma(|T|)</span>）</span>. 注意到 <span class="tex-math">\lambda^2 \geq 0</span> 且其等于 <span class="tex-math">0</span> 当且仅当 <span class="tex-math">\lambda = 0</span>，于是 <span class="tex-math">|T|x = 0</span> 当且仅当 <span class="tex-math">P_x(\sigma(|T|) \setminus \{0\}) = 0</span>. 于是 <span class="tex-math">|T|x = 0</span> 当且仅当 <span class="tex-math tex-display">\|x - P(\{0\})x\|^2 = \|P(\sigma(|T|) \setminus \{0\})x\|^2 = P_x(\sigma(|T|) \setminus \{0\}) = 0,</span> 即 <span class="tex-math">x = P(\{0\})x</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>定义 <span class="tex-math">g_n(x) = x f_n(x)</span>，由有界函数演算知 <span class="tex-math">T f_n(|T|) = U g_n(|T|)</span>. 故只需证对任意 <span class="tex-math">x \in H</span>，有 <span class="tex-math">\lim_{n \to \infty} U g_n(|T|)x = Ux</span>. 注意到 <span class="tex-math">\lim_{n \to \infty} g_n(x) = \mathbf{1}_{(0,\infty)}(x)</span> 逐点成立，且 <span class="tex-math">\sup_n \|g_n\|_{\sup} \leq 1 &lt; \infty</span>，由有界函数演算知 <span class="tex-math tex-display">\lim_{n \to \infty} g_n(|T|)x = \mathbf{1}_{(0,\infty)}(|T|)x = P((0,\infty))x, \quad \forall x \in H</span> 这里 <span class="tex-math">P</span> 是 <span class="tex-math">|T|</span> 的谱测度. 注意到 <span class="tex-math">P([0,\infty)) = I</span>，由 <span class="tex-math">U</span> 的连续性我们有 <span class="tex-math tex-display">\lim_{n \to \infty} U g_n(|T|)x = U P((0,\infty))x = Ux - U P(\{0\})x.</span> 但由 (2) 知 <span class="tex-math">P(\{0\})x \in \operatorname{Ker}(|T|)</span> 而 <span class="tex-math">U|_{\operatorname{Ker}(|T|)} = 0</span>，故 <span class="tex-math">U P(\{0\})x = 0</span>，于是 <span class="tex-math">\lim_{n \to \infty} U g_n(|T|)x = Ux</span>.</p>
</dd>
</dl>
</div>

## 题 6（20 分）

<div class="exam-body" v-pre>
<p>考虑 Hilbert 空间 <span class="tex-math">H = \ell^2(\mathbb{Z}) = \{x = (x_n)_{n \in \mathbb{Z}} : x_n \in \mathbb{C}, \sum_{n \in \mathbb{Z}} |x_n|^2 &lt; \infty\}</span>. 定义 <span class="tex-math">T : H \to H</span> <span class="tex-math tex-display">(Tx)_n := x_{n-1} + x_{n+1}, \quad n \in \mathbb{Z}.</span></p>
<p><em>(1) 对 <span class="tex-math">i \in \mathbb{Z}</span>，定义 <span class="tex-math">e_i := (\delta_{in})_{n \in \mathbb{Z}} \in H</span>. 记 <span class="tex-math">x^{\mathrm{ev}} := e_0</span>，<span class="tex-math">x^{\mathrm{odd}} := e_1 - e_{-1}</span>. 定义</em> <span class="tex-math tex-display">H^{\mathrm{ev}} = \overline{\operatorname{span}\{T^k x^{\mathrm{ev}} : k = 0, 1, 2, \dots\}}, \quad H^{\mathrm{odd}} = \overline{\operatorname{span}\{T^k x^{\mathrm{odd}} : k = 0, 1, 2, \dots\}}.</span> <em>证明 <span class="tex-math">H = H^{\mathrm{ev}} \oplus H^{\mathrm{odd}}</span>.</em></p>
<p><em>(2) 定义 <span class="tex-math">\Phi : H \to L^2[0,1]</span>，<span class="tex-math">(\Phi(x))(t) := \sum_{n \in \mathbb{Z}} \mathrm{e}^{2\pi \mathrm{i}n t} x_n</span>，<span class="tex-math">t \in [0,1]</span>，<span class="tex-math">x = (x_n)_{n \in \mathbb{Z}}</span>. 证明 <span class="tex-math">\Phi</span> 为一等距同构，计算 <span class="tex-math">\Phi T \Phi^{-1}</span>.</em></p>
<p><em>(3) 证明 <span class="tex-math">\sigma(T) = [-2,2]</span>. 对 <span class="tex-math">g : [-2,2] \to \mathbb{C}</span> 连续，计算 <span class="tex-math">\Phi g(T) \Phi^{-1}</span>.</em></p>
<p><em>(4) 计算谱测度 <span class="tex-math">\mu^{\mathrm{ev}} := \mu_{x^{\mathrm{ev}}}</span> 和 <span class="tex-math">\mu^{\mathrm{odd}} := \mu_{x^{\mathrm{odd}}}</span>，这里对 <span class="tex-math">x \in H</span>，<span class="tex-math">\mu_x</span> 由如下关系唯一确定：</em> <span class="tex-math tex-display">\langle x, g(T)x \rangle = \int_{\sigma(T)} g(\lambda) \,\mathrm{d}\mu_x(\lambda),</span> <em>对任意 <span class="tex-math">g : \sigma(T) \to \mathbb{C}</span> 连续. 提示：先计算 <span class="tex-math">\Phi(x^{\mathrm{ev}})</span> 和 <span class="tex-math">\Phi(x^{\mathrm{odd}})</span>，再利用 (3).</em></p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>我们断言 <span class="tex-math tex-display">H^{\mathrm{ev}} = \overline{\operatorname{span}\{e_k + e_{-k} : k \geq 0\}}, \quad H^{\mathrm{odd}} = \overline{\operatorname{span}\{e_k - e_{-k} : k \geq 0\}}</span> 只证前者，后者完全类似. 首先验证 <span class="tex-math">e_k + e_{-k} \in H^{\mathrm{ev}}</span>，<span class="tex-math">\forall k \geq 0</span>. 对 <span class="tex-math">k</span> 作归纳，当 <span class="tex-math">k = 0</span> 显然成立. 若 <span class="tex-math">e_i + e_{-i} \in H^{\mathrm{ev}}</span> 对任意 <span class="tex-math">i \leq k</span> 成立，由 <span class="tex-math tex-display">e_{k+1} + e_{-k-1} = T(e_k + e_{-k}) - (e_{k-1} + e_{-k+1})</span> 知 <span class="tex-math">e_{k+1} + e_{-k-1} \in H^{\mathrm{ev}}</span>. 反过来归纳易验证 <span class="tex-math">T^j x^{\mathrm{ev}} \in \operatorname{span}\{e_k + e_{-k} : k \geq 0\}</span> 对任意 <span class="tex-math">j \geq 0</span> 成立. 最后注意到 <span class="tex-math">\langle e_k + e_{-k}, e_j - e_{-j} \rangle = 0</span> 对任意 <span class="tex-math">j, k \geq 0</span> 成立，故 <span class="tex-math">H^{\mathrm{ev}} \perp H^{\mathrm{odd}}</span>. 显然 <span class="tex-math">e_j \in H^{\mathrm{ev}} \oplus H^{\mathrm{odd}}</span>，<span class="tex-math">\forall j \in \mathbb{Z}</span>，于是 <span class="tex-math">H = H^{\mathrm{ev}} \oplus H^{\mathrm{odd}}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>注意到 <span class="tex-math">\{\mathrm{e}^{2\pi \mathrm{i}n t}\}_{n \in \mathbb{Z}}</span> 为 <span class="tex-math">L^2[0,1]</span> 的规范正交基，由 Parseval 等式知 <span class="tex-math tex-display">\|\Phi(x)\|_{L^2[0,1]}^2 = \sum_{n \in \mathbb{Z}} |x_n|^2 = \|x\|_{\ell^2(\mathbb{Z})},</span> <span class="exam-errata">（勘误：右端漏写平方，应为 <span class="tex-math">\|x\|_{\ell^2(\mathbb{Z})}^2</span>）</span> 即 <span class="tex-math">\Phi</span> 为一等距，特别地它是单射. 对任意 <span class="tex-math">f \in L^2[0,1]</span>，令 <span class="tex-math">x_f = (x_n)_{n \in \mathbb{Z}}</span>，其中 <span class="tex-math">x_n := \int_0^1 f(t)\mathrm{e}^{-2\pi \mathrm{i}n t} \,\mathrm{d}t</span>，易验证 <span class="tex-math">f = \Phi(x)</span><span class="exam-errata">（勘误：应为 <span class="tex-math">f = \Phi(x_f)</span>）</span>，故 <span class="tex-math">\Phi</span> 是满射，从而是等距同构. 对任意 <span class="tex-math">f = \sum_{n \in \mathbb{Z}} \mathrm{e}^{2\pi \mathrm{i}n t} x_n \in L^2[0,1]</span>，由定义知 <span class="tex-math tex-display">\Phi T \Phi^{-1} f(t) = \sum_{n \in \mathbb{Z}} \mathrm{e}^{2\pi \mathrm{i}n t}(x_{n+1} + x_{n-1}) = (\mathrm{e}^{2\pi \mathrm{i}t} + \mathrm{e}^{-2\pi \mathrm{i}t})f(t) = 2\cos(2\pi t)f(t).</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>由于 <span class="tex-math">\Phi</span> 是等距同构，<span class="tex-math">\sigma(T) = \sigma(\Phi T \Phi^{-1})</span>. 但 <span class="tex-math">\Phi T \Phi^{-1}</span> 为乘法算子 <span class="tex-math">M_{2\cos(2\pi t)}</span>，故其谱为其本性值域 <span class="tex-math">\{2\cos(2\pi t) : t \in [0,1]\} = [-2,2]</span>. 由等距同构性质知 <span class="tex-math tex-display">\Phi g(T) \Phi^{-1} f(t) = g(2\cos(2\pi t))f(t), \quad t \in [0,1].</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>由定义知 <span class="tex-math">f^{\mathrm{ev}} := \Phi(x^{\mathrm{ev}}) = 1</span>，<span class="tex-math">f^{\mathrm{odd}} := \Phi(x^{\mathrm{odd}}) = 2\mathrm{i}\sin(2\pi t)</span>. 由于 <span class="tex-math">\Phi</span> 保持内积，我们有 <span class="tex-math tex-display">\begin{align*}
\langle x^{\mathrm{ev}}, g(T)x^{\mathrm{ev}} \rangle_{\ell^2(\mathbb{Z})}
&amp;= \langle \Phi x^{\mathrm{ev}}, \Phi g(T)x^{\mathrm{ev}} \rangle_{L^2[0,1]} = \langle f^{\mathrm{ev}}, \Phi g(T)\Phi^{-1} f^{\mathrm{ev}} \rangle_{L^2[0,1]} \\
&amp;= \int_0^1 g(2\cos(2\pi t)) \,\mathrm{d}t = \int_{-2}^2 g(\lambda) \cdot \frac{1}{\pi\sqrt{4 - \lambda^2}} \,\mathrm{d}\lambda.
\end{align*}</span> 这里作了变量替换 <span class="tex-math">\lambda = 2\cos(2\pi t)</span>. 由定义知 <span class="tex-math">\mathrm{d}\mu^{\mathrm{ev}}(\lambda) = \frac{1}{\pi\sqrt{4 - \lambda^2}}\mathbf{1}_{(-2,2)}(\lambda)\,\mathrm{d}\lambda</span>. 类似地， <span class="tex-math tex-display">\begin{align*}
\langle x^{\mathrm{odd}}, g(T)x^{\mathrm{odd}} \rangle_{\ell^2(\mathbb{Z})}
&amp;= \langle f^{\mathrm{odd}}, \Phi g(T)\Phi^{-1} f^{\mathrm{odd}} \rangle_{L^2[0,1]} \\
&amp;= \int_0^1 g(2\cos(2\pi t)) 4\sin^2(2\pi t) \,\mathrm{d}t = \int_{-2}^2 g(\lambda) \cdot \frac{\sqrt{4 - \lambda^2}}{\pi} \,\mathrm{d}\lambda.
\end{align*}</span> 于是 <span class="tex-math">\mathrm{d}\mu^{\mathrm{odd}}(\lambda) = \frac{\sqrt{4 - \lambda^2}}{\pi}\mathbf{1}_{[-2,2]}(\lambda)\,\mathrm{d}\lambda</span>.</p>
</dd>
</dl>
</div>
