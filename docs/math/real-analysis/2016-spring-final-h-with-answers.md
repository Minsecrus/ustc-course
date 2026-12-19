---
title: "2016 年春季学期实分析（H）期末试卷及参考解答"
---

# 2016 年春季学期实分析（H）期末试卷及参考解答

<div class="exam-links">

[试题](/math/real-analysis/2016-spring-final-h) / [答案](/math/real-analysis/2016-spring-final-h-answers) / **试题+答案** · [下载 PDF（117 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/real-analysis/pdf/2016-spring-final-h-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/real-analysis/latex/2016-spring-final-h/2016-spring-final-h.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">f:\mathbb{R}\to \mathbb{R}</span> 是绝对连续函数，证明：<span class="tex-math">f</span> 将零测集映成零测集，将（Lebesgue）可测集映成可测集。</p>
<p><strong>【解答】</strong> <strong>证明：</strong>先假设 <span class="tex-math">f</span> 的确能将零测集映成零测集。那么对任一可测集 <span class="tex-math">E</span>，它可以写作一个 <span class="tex-math">F_\sigma</span>-集 <span class="tex-math">F</span> 和一个零测集 <span class="tex-math">Z</span> 的并，则 <span class="tex-math">f(E) = f(F) \cup f(Z)</span>。由 <span class="tex-math">Z</span> 零测及我们的假设知 <span class="tex-math">f(Z)</span> 零测。对 <span class="tex-math">F</span> 而言，将 <span class="tex-math">F</span> 写作闭集可列并 <span class="tex-math">F = \bigcup_{n=1}^{\infty} F_n = \bigcup_{m=1}^{\infty}\bigcup_{n=1}^{\infty}(F_n \cap B(0,m))</span>，而 <span class="tex-math">F_n \cap B(0,m)</span> 是紧集，紧集在连续映射下的像为紧集，所以 <span class="tex-math">f(F)</span> 是紧集的可列并，从而是 <span class="tex-math">F_\sigma</span>-集。这也说明 <span class="tex-math">f(E)</span> 可以写成一个 <span class="tex-math">F_\sigma</span> 集和一个零测集的并，从而 <span class="tex-math">f(E)</span> 是可测集。</p>
<p>余下只欠证：<span class="tex-math">f</span> 将零测集映成零测集。</p>
<p>设 <span class="tex-math">Z</span> 是一个零测集，那么对任意 <span class="tex-math">\delta &gt; 0</span>，存在开集 <span class="tex-math">O \supseteq Z</span>，使得 <span class="tex-math">m(O) &lt; \delta</span>。由一维开集结构定理知道，<span class="tex-math">O</span> 可以唯一地写作可列个开区间的不交并，记作 <span class="tex-math tex-display">O = \bigcup_{n=1}^{\infty} (a_n, b_n).</span> 令 <span class="tex-math tex-display">m_j = \inf_{x\in[a_j,b_j]} f(x), \quad M_j = \sup_{x\in[a_j,b_j]} f(x).</span> 从而 <span class="tex-math tex-display">m(f(O)) = \sum_{j=1}^{\infty} |f(M_j) - f(m_j)| = \sum_{j=1}^{\infty} \left|\int_{m_j}^{M_j} f'(x)\,\mathrm{d}x\right| \le \sum_{j=1}^{\infty} \int_{a_j}^{b_j} |f'(x)|\,\mathrm{d}x = \int_O |f'(t)|\,\mathrm{d}t.</span> <span class="exam-errata">（勘误：<span class="tex-math">m_j, M_j</span> 为最值而非取最值点，此处应取达到最值的点 <span class="tex-math">x_j^-, x_j^+ \in [a_j, b_j]</span>）</span></p>
<p>注意，这里我们直接钦定了 <span class="tex-math">f(O)</span> 是可测的，因为开区间在连续映射下的像是区间，那么 <span class="tex-math">f(O)</span> 自然是可列个区间的并，从而一定可测。</p>
<p>据 <span class="tex-math">f</span> 绝对连续知，<span class="tex-math">f' \in L^1[a,b]</span><span class="exam-errata">（勘误：题干定义域为 <span class="tex-math">\mathbb{R}</span>，未指定区间 <span class="tex-math">[a,b]</span>）</span>。又由积分的绝对连续性得知，<span class="tex-math">\forall \epsilon &gt; 0</span>，<span class="tex-math">\exists \delta &gt; 0</span>，只要可测集 <span class="tex-math">E</span> 的测度小于 <span class="tex-math">\delta</span>，就有 <span class="tex-math">\int_E |f'(x)|\,\mathrm{d}x &lt; \epsilon</span>。现在取定 <span class="tex-math">\epsilon</span>，将覆盖零测集 <span class="tex-math">Z</span> 的开集 <span class="tex-math">O</span> 的测度取成小于 <span class="tex-math">\delta</span>，那么根据上面的讨论就有 <span class="tex-math">m^*(Z) \le m(f(O)) &lt; \epsilon</span><span class="exam-errata">（勘误：左端应为 <span class="tex-math">m^*(f(Z))</span>）</span>，令 <span class="tex-math">\epsilon \to 0^+</span> 即得 <span class="tex-math">m^*(f(Z)) = 0</span>，从而 <span class="tex-math">f(Z)</span> 零测。 <span class="tex-math">\square</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">p, q, r \ge 1</span>，<span class="tex-math">f \in L^p(\mathbb{R}^d)</span>，<span class="tex-math">g \in L^q(\mathbb{R}^d)</span>，且 <span class="tex-math">1/p + 1/q = 1/r</span>。证明： <span class="tex-math tex-display">\|fg\|_r \le \|f\|_p \|g\|_q.</span></p>
<p><strong>【解答】</strong> <strong>证明：</strong>由条件知道：<span class="tex-math">p/r, q/r \ge 1</span>，<span class="tex-math">(p/r)^{-1} + (q/r)^{-1} = 1</span>。对 <span class="tex-math">(fg)^r</span>，以及共轭指标 <span class="tex-math">p/r, q/r</span> 使用 Hölder 不等式，就有： <span class="tex-math tex-display">\int |fg|^r \,\mathrm{d}x \le \left(|f^r|^{p/r}\right)^{r/p} \left(|g^r|^{q/r}\right)^{r/q}.</span> <span class="exam-errata">（勘误：右端两括号内漏写积分号 <span class="tex-math">\int</span>（且宜写 <span class="tex-math">|f|^r, |g|^r</span>））</span></p>
<p>两边开 <span class="tex-math">r</span> 次方即有 <span class="tex-math tex-display">\|fg\|_r \le \|f\|_p \|g\|_q.\tag*{$\square$}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>定义卷积如下： <span class="tex-math tex-display">(f * g)(x) = \int_{\mathbb{R}^d} f(x - y) g(y)\,\mathrm{d}y.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">f</span> 可积，<span class="tex-math">g</span> 有界，证明：<span class="tex-math">f * g</span> 是一致连续的；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>在 (1) 的条件下，若 <span class="tex-math">g</span> 也可积，证明： <span class="tex-math tex-display">\lim_{|x|\to\infty} (f * g)(x) = 0.</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>证明：</strong>(1) 直接计算如下： <span class="tex-math tex-display">\begin{align*}
  |(f * g)(x + h) - (f * g)(x)|
  &amp;= \left|\int (f(x + h - y) - f(x - y)) g(y)\,\mathrm{d}y\right| \\
  &amp;\le \int |f(x + h - y) - f(x - y)| \cdot |g(y)|\,\mathrm{d}y \\
  &amp;\le M \|f(\cdot + h) - f(\cdot)\|_{L^1} \to 0, \quad \text{as } |h| \to 0
\end{align*}</span> 这对任何 <span class="tex-math">x \in \mathbb{R}^d</span> 一致地成立。上述最后一步是用到了 Lebesgue 积分平移连续性。</p>
<p>(2) 我们先证明一个引理如下：</p>
<p><strong>引理</strong>若 <span class="tex-math">f(x)</span> 为 <span class="tex-math">\mathbb{R}^d</span> 上可积的一致连续函数，那么则 <span class="tex-math">f(x) \to 0</span> as <span class="tex-math">|x| \to \infty</span>。</p>
<p><strong>引理的证明：</strong>若不然，固定 <span class="tex-math">\epsilon &gt; 0</span>，存在 <span class="tex-math">\delta &gt; 0</span>，使得 <span class="tex-math">\forall x, y \in B(x, \delta)</span>，<span class="tex-math">|f(x) - f(y)| &lt; \epsilon/2</span>，不妨要求 <span class="tex-math">\delta &lt; 1/2</span>。由假设，<span class="tex-math">f</span> 在无穷远不趋于 <span class="tex-math">0</span>，则存在 <span class="tex-math">x_1</span>，<span class="tex-math">|f(x_1)| \ge \epsilon</span>。从而 <span class="tex-math">\forall y \in B(x_1, \delta)</span>，<span class="tex-math">|f(y)| \ge \epsilon/2</span>。同理，存在 <span class="tex-math">x_2 \in B(0, |x_1| + 1)^c</span>，使得 <span class="tex-math">|f(x_2)| \ge \epsilon</span>，从而 <span class="tex-math">\forall y \in B(x_2, \delta)</span>，<span class="tex-math">|f(y)| \ge \epsilon/2</span>。</p>
<p>不断重复上面的过程，得到一列 <span class="tex-math">\{x_n\}_1^{\infty}</span>，在 <span class="tex-math">B(x_n, \delta)</span> 上，<span class="tex-math">|f(x)| \ge \epsilon/2</span>，其中 <span class="tex-math">|x_{n+1} - x_n| \ge 1</span>。</p>
<p>那么则 <span class="tex-math tex-display">\int |f(x)|\,\mathrm{d}x \ge \frac{\epsilon}{2} m\{x : |f(x)| \ge \epsilon/2\} = +\infty,</span> 矛盾。引理得证。</p>
<p>回到原题，根据引理，我们仅欠证明 <span class="tex-math">f * g</span> 可积。事实上我们可以直接计算如下： <span class="tex-math tex-display">\begin{align*}
  \int |(f * g)(x)|\,\mathrm{d}x
  &amp;= \int \left|\int f(x - y) g(y)\,\mathrm{d}y\right|\,\mathrm{d}x \\
  &amp;\le \int \int |f(x - y) g(y)|\,\mathrm{d}y\,\mathrm{d}x \\
  &amp;= \int |g(y)| \left(\int |f(x - y)|\,\mathrm{d}x\right)\,\mathrm{d}y = \|f\|_1 \|g\|_1 &lt; \infty
\end{align*}</span> 从而 <span class="tex-math">f * g \in L^1</span>。证毕。 <span class="tex-math">\square</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">F \in BV[a, b]</span>，<span class="tex-math">T_F</span> 是其全变差。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\int_a^b |F'(x)|\,\mathrm{d}x \le T_F(a, b)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：上式取等号当且仅当 <span class="tex-math">f</span><span class="exam-errata">（勘误：应为 <span class="tex-math">F</span>）</span> 绝对连续。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>证明：</strong>(1) 注意到对任意 <span class="tex-math">x, y \in [a, b]</span>， <span class="tex-math tex-display">\left|\frac{F(y) - F(x)}{y - x}\right| \le \frac{T_F(x, y)}{y - x} = \frac{T_F(a, y) - T_F(a, x)}{y - x}.</span> 从而 <span class="tex-math">|F'(x)| \le T_F'(x)</span> a.e.</p>
<p>于是 <span class="tex-math tex-display">\int_a^b |F'(x)|\,\mathrm{d}x \le \int_a^b T_F'(x) \le T_F(a, b) - T_F(a, a) = T_F(a, b).</span> 注意，上面最后一个不等号利用了 <span class="tex-math">T_F(a, x)</span> 是单增的。</p>
<p>(2) “<span class="tex-math">\Rightarrow</span>”：若 <span class="tex-math">F \in AC[a, b]</span>，则由 (1) 的结论知，只要证明 <span class="tex-math">T_F(a, b) \le \int_a^b |F'(x)|\,\mathrm{d}x</span>。</p>
<p>设 <span class="tex-math">\pi : a = x_0 &lt; x_1 &lt; \cdots &lt; x_n = b</span> 为区间 <span class="tex-math">[a, b]</span> 的任一划分，则有 <span class="tex-math tex-display">\sum_{k=1}^{n} |F(x_k) - F(x_{k-1})| = \sum_{k=1}^{n} \left|\int_{x_{k-1}}^{x_k} F'(x)\,\mathrm{d}x\right| \le \sum_{k=1}^{n} \int_{x_{k-1}}^{x_k} |F'(x)|\,\mathrm{d}x = \int_a^b |F'(x)|\,\mathrm{d}x.</span> 对全体划分 <span class="tex-math">\pi</span> 取上确界，就有 <span class="tex-math tex-display">T_F(a, b) \le \int_a^b |F'(x)|\,\mathrm{d}x.</span></p>
<p>“<span class="tex-math">\Leftarrow</span>”：若成立 <span class="tex-math">\int_a^b |F'(x)|\,\mathrm{d}x = T_F(a, b)</span>，构造函数 <span class="tex-math tex-display">G(x) = \int_a^x |F'(t)|\,\mathrm{d}t - T_F(a, x).</span> 那么 <span class="tex-math">G(a) = G(b) = 0</span>。又对任意 <span class="tex-math">x, y \in [a, b]</span>，<span class="tex-math">x &lt; y</span>，有 <span class="tex-math">G(y) - G(x) = \int_x^y |F'(t)|\,\mathrm{d}t - T_F(x, y) \le 0</span>（由 (1)），从而 <span class="tex-math">G(x)</span> 在 <span class="tex-math">[a, b]</span> 上单调递减。于是 <span class="tex-math">G(x) = 0\ \forall x \in [a, b]</span>。所以 <span class="tex-math tex-display">T_F(a, x) = \int_a^x |F'(t)|\,\mathrm{d}t \text{ 绝对连续.}</span> 根据绝对连续的定义，<span class="tex-math">\forall \epsilon &gt; 0</span>，<span class="tex-math">\exists \delta &gt; 0</span>，只要任意有限个不交的开区间 <span class="tex-math">(a_1, b_1), \cdots, (a_n, b_n)</span> 满足 <span class="tex-math">\sum_1^n (b_i - a_i) &lt; \delta</span>，就有 <span class="tex-math">\sum_1^n |T_F(a, b_i) - T_F(a, a_i)| &lt; \epsilon</span>。</p>
<p>而 <span class="tex-math">|F(b_i) - F(a_i)| \le |T_F(a, b_i) - T_F(a, a_i)|</span>，所以在取定上述 <span class="tex-math">\epsilon, \delta</span> 的情况下，我们有 <span class="tex-math tex-display">\sum_1^n |F(b_i) - F(a_i)| &lt; \epsilon,</span> 这也就证明了 <span class="tex-math">F \in AC[a, b]</span>。 <span class="tex-math">\square</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设点点连续可微函数 <span class="tex-math">f(x, t) : (0, 1) \times [0, 1] \to \mathbb{R}</span> 满足以下条件：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math tex-display">\int_{(0,1)\times[0,1]} |\partial_t f|\,\mathrm{d}x\,\mathrm{d}t &lt; \infty;</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\int_{(0,1)} f(x, 0)\,\mathrm{d}x = 0</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\forall t \in [0, 1]</span>，<span class="tex-math">\int_{(0,1)} \partial_t f(x, t)\,\mathrm{d}x \le 0</span>。</p>
</dd>
</dl>
<p>请严格证明：<span class="tex-math">\forall t \in (0, 1]</span>，<span class="tex-math">\int_{(0,1]} f(x, t)\,\mathrm{d}x \le 0</span><span class="exam-errata">（勘误：积分域应为 <span class="tex-math">(0,1)</span>）</span>。</p>
<p><strong>【解答】</strong> <strong>证明：</strong>令 <span class="tex-math">F(t) = \int_0^1 f(x, t)\,\mathrm{d}x</span>，若能证明 <span class="tex-math">F'(t) = \int_0^1 \partial_t f(x, t)\,\mathrm{d}x</span>，那么由条件 (3) 知道，<span class="tex-math">F(t)</span> 在 <span class="tex-math">t \in [0, 1]</span> 上单调递减，再据条件 (2) 的 <span class="tex-math">F(0) = 0</span> 知，<span class="tex-math">F(t) \le 0</span>，<span class="tex-math">\forall t \in [0, 1]</span>。</p>
<p>于是我们只欠证明： <span class="tex-math tex-display">F(t) = \int_0^1 \partial_t f(t, x)\,\mathrm{d}x.</span> <span class="exam-errata">（勘误：左端应为 <span class="tex-math">F'(t)</span>，被积函数自变量次序应为 <span class="tex-math">f(x,t)</span>）</span></p>
<p>下面设 <span class="tex-math">|h|</span> 充分小，使得 <span class="tex-math">t, t+h \in [0, 1]</span>。我们有 <span class="tex-math tex-display">F(t + h) - F(t) = \int_0^1 f(x, t + h) - f(x, t)\,\mathrm{d}x = \int_0^1 \int_0^h \partial_t f(x, t + s)\,\mathrm{d}s\,\mathrm{d}x. \quad \cdots (*)</span> 注意到 <span class="tex-math tex-display">\int_0^h \int_0^1 |\partial_t f(x, t + s)|\,\mathrm{d}x\,\mathrm{d}s \le \int_0^1 \int_0^1 |\partial_t f(x, t)|\,\mathrm{d}x\,\mathrm{d}t &lt; \infty.</span> <span class="tex-math">(*)</span> 两边除以 <span class="tex-math">h</span>，根据 Fubini 定理，我们有： <span class="tex-math tex-display">\frac{F(t + h) - F(t)}{h} = \frac{1}{h} \int_0^h \left(\int_0^1 \partial_t f(x, t + s)\,\mathrm{d}x\right)\,\mathrm{d}s.</span> 令 <span class="tex-math">h \to 0</span>，据 <span class="tex-math">f \in C^1((0, 1) \times [0, 1])</span>，就有 <span class="tex-math tex-display">F'(t) = \int_0^1 \partial_t f(x, t)\,\mathrm{d}x.</span> 证毕。 <span class="tex-math">\square</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设函数 <span class="tex-math">f</span> 定义在 <span class="tex-math">[a, b]</span> 上，满足：<span class="tex-math">\forall \epsilon &gt; 0</span>，<span class="tex-math">\exists \delta &gt; 0</span>，使得当有限个区间 <span class="tex-math">\{(a_k, b_k)\}_1^n</span>（可以相交）的总长度 <span class="tex-math">\sum_1^n (b_k - a_k) &lt; \delta</span> 时，就有 <span class="tex-math tex-display">\left|\sum_{k=1}^{n} (f(b_k) - f(a_k))\right| &lt; \epsilon.</span> 证明：存在常数 <span class="tex-math">M &gt; 0</span>，使得 <span class="tex-math">\forall x, y \in [a, b]</span>，<span class="tex-math">|f(x) - f(y)| \le M|x - y|</span>。</p>
<p><strong>【解答】</strong> <strong>证明：</strong>首先我们证明 <span class="tex-math">f \in AC[a, b]</span>。由条件，<span class="tex-math">\forall \epsilon &gt; 0</span>，<span class="tex-math">\exists \delta &gt; 0</span>，使得当有限个区间 <span class="tex-math">\{(a_k, b_k)\}_1^n</span>（可以相交）的总长度 <span class="tex-math">\sum_1^n (b_k - a_k) &lt; \delta</span> 时，就有 <span class="tex-math tex-display">\left|\sum_{k=1}^{n} (f(b_k) - f(a_k))\right| &lt; \epsilon.</span> 我们将上述和式拆成两部分，记满足 <span class="tex-math">f(b_k) - f(a_k) \ge 0</span> 的那部分为 <span class="tex-math">\Sigma^+</span>，满足 <span class="tex-math">f(b_i) - f(a_i) &lt; 0</span><span class="exam-errata">（勘误：下标 <span class="tex-math">i</span> 应为 <span class="tex-math">k</span>）</span> 的那部分为 <span class="tex-math">\Sigma^-</span>，从而 <span class="tex-math tex-display">|\Sigma^+(f(b_k) - f(a_k))| &lt; \epsilon, \quad |\Sigma^-(f(b_k) - f(a_k))| &lt; \epsilon.</span> 于是 <span class="tex-math tex-display">\sum_{k=1}^{n} |f(b_k) - f(a_k)| \le |\Sigma^+(f(b_k) - f(a_k))| + |\Sigma^-(f(b_k) - f(a_k))| \le 2\epsilon.</span> 从而 <span class="tex-math">f \in AC[a, b]</span>。</p>
<p>下面我们断言：</p>
<p><strong>Claim:</strong>若 <span class="tex-math">f \in AC[a, b]</span>，<span class="tex-math">|f'| \le M</span> a.e.，则 <span class="tex-math">|f(x) - f(y)| \le M|x - y|</span>，<span class="tex-math">\forall x, y \in [a, b]</span>。</p>
<p><strong>Proof of Claim:</strong>由 <span class="tex-math">f</span> 绝对连续知 <span class="tex-math">f(x) = f(a) + \int_a^x f'(t)\,\mathrm{d}t</span>。今对任意 <span class="tex-math">x, y \in [a, b]</span>，不妨 <span class="tex-math">x &lt; y</span>，则有 <span class="tex-math">|f(x) - f(y)| = \left|\int_x^y f'(t)\,\mathrm{d}t\right| \le \int_x^y |f'(t)|\,\mathrm{d}t \le M|x - y|</span>。断言获证。</p>
<p>根据断言，我们只用证明 <span class="tex-math">\exists M &gt; 0</span>，<span class="tex-math">|f'| \le M</span> a.e. 为此，我们将条件中的 <span class="tex-math">(a_i, b_i)</span> 取成同一个区间。具体如下：</p>
<p><span class="tex-math">\forall x_0 \in (a, b)</span>，<span class="tex-math">\exists n_0 \in \mathbb{Z}_+</span>，s.t. <span class="tex-math">x_0 + \frac{\delta_0}{n_0} &lt; b</span>，<span class="tex-math">\delta_0 \in (0, \delta)</span>。从而对任何 <span class="tex-math">n &gt; n_0</span>，<span class="tex-math">x_0 + \frac{\delta_0}{n} &lt; b</span>。我们取全体 <span class="tex-math">(a_i, b_i)</span> 为 <span class="tex-math">(x_0, x_0 + \frac{\delta_0}{n})</span>。则 <span class="tex-math">\sum_1^n (b_i - a_i) = \delta_0 &lt; \delta</span>。于是根据条件可得，<span class="tex-math">n\left|f\left(x_0 + \frac{\delta_0}{n}\right) - f(x_0)\right| &lt; \epsilon</span>。那么则 <span class="tex-math tex-display">\left|\frac{f(x_0 + n^{-1}\delta_0) - f(x_0)}{n^{-1}\delta_0}\right| &lt; \frac{\epsilon}{\delta_0}, \quad \forall n &gt; n_0.</span> 于是存在一列 <span class="tex-math">n_k \to \infty</span>，使得 <span class="tex-math tex-display">\left|\lim_{k\to\infty} \frac{f(x_0 + n_k^{-1}\delta_0) - f(x_0)}{n_k^{-1}\delta_0}\right| &lt; \frac{\epsilon}{\delta_0}.</span> 这说明 <span class="tex-math">f</span> 在 <span class="tex-math">x_0</span> 处至少一个 Dini 导数有（一致的）上界 <span class="tex-math">\frac{\epsilon}{\delta_0} =: M</span>。因为 <span class="tex-math">f</span> 绝对连续，所以 <span class="tex-math">f</span> a.e. 可微，在这些点上，<span class="tex-math">f</span> 的各个 Dini 导数都相等，从而就有 <span class="tex-math">|f'| \le M</span> a.e. 证毕。 <span class="tex-math">\square</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设 <span class="tex-math">(X, \Sigma, \mu)</span> 是测度空间，<span class="tex-math">\mu(X) = 1</span>，对任何 <span class="tex-math">X</span> 的子集 <span class="tex-math">E</span>，定义： <span class="tex-math tex-display">\begin{align*}
  \mu^*(E) &amp;= \inf\{\mu(A) \mid A \in \Sigma,\ A \supseteq E\}; \\
  \mu_*(E) &amp;= \sup\{\mu(B) \mid B \in \Sigma,\ B \subseteq E\}
\end{align*}</span> 证明：集合 <span class="tex-math">\{E \subseteq X \mid \mu^*(E) = \mu_*(E)\}</span> 是一个 <span class="tex-math">\sigma</span>-代数。</p>
<p><strong>【解答】</strong> <strong>证明：</strong>设 <span class="tex-math">\mathcal{A} = \{E \subseteq X \mid \mu^*(E) = \mu_*(E)\}</span>。首先 <span class="tex-math">\forall E \in \Sigma</span>，<span class="tex-math">\mu^*(E) = \mu_*(E)</span> 为显见，从而 <span class="tex-math">E \in \mathcal{A}</span>。下面证明 <span class="tex-math">\mathcal{A}</span> 是 <span class="tex-math">\sigma</span>-代数。</p>
<p><strong>Step 1:</strong>对补集运算封闭。</p>
<p>设 <span class="tex-math">E \in \mathcal{A}</span>，则 <span class="tex-math tex-display">\begin{align*}
  &amp;\inf\{\mu(A) \mid A \in \Sigma,\ A \supseteq E\} = \sup\{\mu(B) \mid B \in \Sigma,\ B \subseteq E\} \\
  \Rightarrow\ &amp;1 - \inf\{\mu(A) \mid A \in \Sigma,\ A \supseteq E\} = 1 - \sup\{\mu(B) \mid B \in \Sigma,\ B \subseteq E\} \\
  \Rightarrow\ &amp;\sup\{\mu(A^c) \mid A \in \Sigma,\ A \supseteq E\} = \inf\{\mu(B^c) \mid B \in \Sigma,\ B \subseteq E\} \\
  \Rightarrow\ &amp;\sup\{\mu(A') \mid A' \in \Sigma,\ A' \subseteq E^c\} = \inf\{\mu(B') \mid B' \in \Sigma,\ B \supseteq E^c\}, \quad \text{since } A \in \Sigma \Leftrightarrow A^c \in \Sigma \\
  \Rightarrow\ &amp;\mu^*(E^c) = \mu_*(E^c) \\
  \Rightarrow\ &amp;E^c \in \mathcal{A}.
\end{align*}</span> <span class="exam-note">（注：原稿上式第四行印作 <span class="tex-math">B \supseteq E^c</span>）</span></p>
<p><strong>Step 2:</strong>对有限并封闭，这只要证明 <span class="tex-math">\forall E, F \in \mathcal{A}</span>，<span class="tex-math">E \cup F \in \mathcal{A}</span>。</p>
<p><strong>注意：</strong>不能“不妨设” <span class="tex-math">E, F</span> 不交，这需要事先证明对差集运算封闭！</p>
<p>为此我们给出一个引理如下：</p>
<p><strong>引理</strong><span class="tex-math">\forall E, F \subseteq X</span>，有：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\mu^*(E \cup F) + \mu^*(E \cap F) \le \mu^*(E) + \mu^*(F)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\mu_*(E \cup F) + \mu_*(E \cap F) \ge \mu_*(E) + \mu_*(F)</span>。</p>
</dd>
</dl>
<p>我们暂且假设引理是正确的，在这个情况下，<span class="tex-math">\forall E, F \in \mathcal{A}</span>，我们有： <span class="tex-math tex-display">\begin{align*}
  \mu_*(E \cup F) + \mu_*(E \cap F)
  &amp;\ge \mu_*(E) + \mu_*(F) = \mu^*(E) + \mu^*(F) \\
  &amp;\ge \mu^*(E \cup F) + \mu^*(E \cap F) \ge \mu_*(E \cup F) + \mu_*(E \cap F).
\end{align*}</span></p>
<p>注意，第一个、第二个不等号是根据引理，第三个不等号是因为 <span class="tex-math">\mu^*(E) \ge \mu_*(E)</span>，<span class="tex-math">\forall E \subseteq X</span> 显然成立。中间的等号是因为 <span class="tex-math">E, F \in \mathcal{A}</span>。</p>
<p>那么由于上面不等式的最左边和最右边是相等的，我们知道中间所有的不等号全部都要变成等号。那么就有 <span class="tex-math tex-display">\mu^*(E \cup F) + \mu^*(E \cap F) = \mu_*(E \cup F) + \mu_*(E \cap F).</span></p>
<p>若 <span class="tex-math">\mu^*(E \cup F) &gt; \mu_*(E \cup F)</span>，那么则 <span class="tex-math">\mu^*(E \cap F) &lt; \mu_*(E \cap F)</span>，这不可能，所以只能有 <span class="tex-math">\mu^*(E \cup F) = \mu_*(E \cup F)</span>，这就证明了 <span class="tex-math">E, F \in \mathcal{A} \Rightarrow E \cup F \in \mathcal{A}</span>。</p>
<p>余下欠证引理。</p>
<p><strong>引理的证明：</strong>我们只证明 (1)，(2) 事实上是同理的。</p>
<p><span class="tex-math">\forall \epsilon &gt; 0</span>，存在 <span class="tex-math">A_1, A_2 \in \Sigma</span>，<span class="tex-math">E \subseteq A_1</span>，<span class="tex-math">F \subseteq A_2</span>，使得 <span class="tex-math tex-display">\mu(A_1) &lt; \mu^*(E) + \epsilon/2, \quad \mu(A_2) &lt; \mu^*(F) + \epsilon/2.</span> 因为 <span class="tex-math">A_1, A_2 \in \Sigma</span>，所以 <span class="tex-math">\mu(A_1) + \mu(A_2) = \mu(A_1 \cup A_2) + \mu(A_1 \cap A_2)</span>。于是 <span class="tex-math tex-display">\mu(A_1 \cup A_2) + \mu(A_1 \cap A_2) \le \mu^*(E) + \mu^*(F) + \epsilon.</span> 而 <span class="tex-math">E \cap F \subseteq A_1 \cap A_2</span>，<span class="tex-math">E \cup F \subseteq A_1 \cup A_2</span>，所以 <span class="tex-math tex-display">\mu(A_1 \cup A_2) + \mu(A_1 \cap A_2) \ge \mu^*(E \cup F) + \mu^*(E \cap F).</span> 结合上面两个不等式，令 <span class="tex-math">\epsilon \to 0</span> 知，(1) 式成立。引理获证。</p>
<p><strong>Step 3:</strong>对可列并封闭。设有一列 <span class="tex-math">\{E_n\} \in \mathcal{A}</span>，对每个 <span class="tex-math">E_n</span>，存在 <span class="tex-math">A_n, B_n \in \Sigma</span>，<span class="tex-math">B_n \subseteq E_n \subseteq A_n</span>，使得 <span class="tex-math tex-display">\mu(A_n) - \frac{\epsilon}{2^n} &lt; \mu^*(E_n) = \mu_*(E_n) &lt; \mu(B_n) + \frac{\epsilon}{2^n}.</span> 下面我们直接计算，过程如下： <span class="tex-math tex-display">\begin{align*}
  \mu^*\Bigl(\bigcup_{n=1}^{\infty} E_n\Bigr)
  &amp;\le \mu\Bigl(\bigcup_{n=1}^{\infty} A_n\Bigr)
  \le \mu\Bigl(\bigcup_{n=1}^{N} A_n\Bigr) + \mu\Bigl(\bigcup_{n=N+1}^{\infty} A_n\Bigr) \\
  &amp;\le \mu\Bigl(\bigcup_{n=1}^{N} A_n\Bigr) + \epsilon
  \le \mu^*\Bigl(\bigcup_{n=1}^{N} E_n\Bigr) + 2\epsilon \\
  &amp;= \mu_*\Bigl(\bigcup_{n=1}^{N} E_n\Bigr) + 2\epsilon
  \le \mu\Bigl(\bigcup_{n=1}^{N} B_n\Bigr) + 3\epsilon \\
  &amp;\le \mu^*\Bigl(\bigcup_{n=1}^{N} E_n\Bigr) + 3\epsilon
  \le \mu^*\Bigl(\bigcup_{n=1}^{\infty} E_n\Bigr) + 3\epsilon
\end{align*}</span> <span class="exam-errata">（勘误：上式第四行两处 <span class="tex-math">\mu^*</span> 应为 <span class="tex-math">\mu_*</span>）</span></p>
<p>注意，上面计算中，第二行第二个不等号、第三行第二个不等号是在 Step 2 里面证明了的，而第三行的等号是 Step 2 的结果（<span class="tex-math">\mathcal{A}</span> 对有限并封闭）。</p>
<p>现在我们令 <span class="tex-math">\epsilon \to 0</span>，就有 <span class="tex-math tex-display">\mu^*\Bigl(\bigcup_{n=1}^{\infty} E_n\Bigr) \le \mu_*\Bigl(\bigcup_{n=1}^{\infty} E_n\Bigr).</span> 而不等式 <span class="tex-math tex-display">\mu^*\Bigl(\bigcup_{n=1}^{\infty} E_n\Bigr) \ge \mu_*\Bigl(\bigcup_{n=1}^{\infty} E_n\Bigr).</span> 是显见的，所以 <span class="tex-math tex-display">\mu^*\Bigl(\bigcup_{n=1}^{\infty} E_n\Bigr) = \mu_*\Bigl(\bigcup_{n=1}^{\infty} E_n\Bigr).</span> 这就说明了 <span class="tex-math tex-display">\{E_n\}_1^{\infty} \in \mathcal{A} \Rightarrow \bigcup_{n=1}^{\infty} E_n \in \mathcal{A}.</span> 综上所述，我们证明了 <span class="tex-math">\mathcal{A}</span> 是一个 <span class="tex-math">\sigma</span>-代数。 <span class="tex-math">\square</span></p>
</dd>
</dl>
</div>
