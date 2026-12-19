---
title: "2026 年春季学期实分析期末试卷及参考解答"
---

# 2026 年春季学期实分析期末试卷及参考解答

<div class="exam-links">

[试题](/math/real-analysis/2026-spring-final) / [答案](/math/real-analysis/2026-spring-final-answers) / **试题+答案** · [下载 PDF（138 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/real-analysis/pdf/2026-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/real-analysis/latex/2026-spring-final/2026-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>说明：</strong>1. 证明过程要求严密详细。除重要定理和性质外，不得直接使用例题或者作业题。2. 除非特别说明，可测均为欧氏空间中的 Lebesgue 可测，可积均为 Lebesgue 可积。</p>
</div>

## 一、（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1).</span></dt>
<dd>
<p>给出 <span class="tex-math">G_\delta, F_\sigma</span> 集的定义；</p>
<p><strong>【解答】</strong> 答：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><strong><span class="tex-math">G_\delta</span> 集</strong>：可数个开集的交集称为 <span class="tex-math">G_\delta</span> 集，即若存在开集序列 <span class="tex-math">\{O_n\}_{n=1}^\infty</span>，使得 <span class="tex-math">E = \bigcap_{n=1}^\infty O_n</span>，则 <span class="tex-math">E</span> 为 <span class="tex-math">G_\delta</span> 集。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong><span class="tex-math">F_\sigma</span> 集</strong>：可数个闭集的并集称为 <span class="tex-math">F_\sigma</span> 集，即若存在闭集序列 <span class="tex-math">\{F_n\}_{n=1}^\infty</span>，使得 <span class="tex-math">E = \bigcup_{n=1}^\infty F_n</span>，则 <span class="tex-math">E</span> 为 <span class="tex-math">F_\sigma</span> 集。</p>
</dd>
</dl>
</dd>
<dt><span>(2).</span></dt>
<dd>
<p>利用上述定义证明欧氏空间中的闭集是 <span class="tex-math">G_\delta</span> 集；</p>
<p><strong>【解答】</strong> 证明：设 <span class="tex-math">F \subset \mathbb{R}^d</span> 为任意闭集。对于任意正整数 <span class="tex-math">n</span>，定义集合： <span class="tex-math tex-display">O_n = \left\{x \in \mathbb{R}^d : d(x, F) &lt; \frac{1}{n}\right\}</span> 其中 <span class="tex-math">d(x, F) = \inf_{y \in F} d(x, y)</span>。由于距离函数 <span class="tex-math">x \mapsto d(x, F)</span> 是连续函数，所以作为开区间 <span class="tex-math">\bigl(-\infty, \frac{1}{n}\bigr)</span> 的原像，<span class="tex-math">O_n</span> 都是开集。显然，若 <span class="tex-math">x \in F</span>，则 <span class="tex-math">d(x, F) = 0 &lt; \frac{1}{n}</span>，故 <span class="tex-math">F \subset O_n</span>，进而 <span class="tex-math">F \subset \bigcap_{n=1}^\infty O_n</span>。反之，若 <span class="tex-math">x \in \bigcap_{n=1}^\infty O_n</span>，则对任意 <span class="tex-math">n \in \mathbb{N}^+</span>，有 <span class="tex-math">d(x, F) &lt; \frac{1}{n}</span>。令 <span class="tex-math">n \to \infty</span>，得到 <span class="tex-math">d(x, F) = 0</span>。因为 <span class="tex-math">F</span> 是闭集，点到闭集的距离为 <span class="tex-math">0</span> 意味着点在闭集内，故 <span class="tex-math">x \in F</span>。因此 <span class="tex-math">F = \bigcap_{n=1}^\infty O_n</span>。由定义可知，闭集 <span class="tex-math">F</span> 是一系列开集 <span class="tex-math">O_n</span> 的可数交，故 <span class="tex-math">F</span> 是 <span class="tex-math">G_\delta</span> 集。 <span class="tex-math">\square</span></p>
</dd>
<dt><span>(3).</span></dt>
<dd>
<p>求证：<span class="tex-math">E</span> 可测当且仅当存在 <span class="tex-math">F_\sigma</span> 集 <span class="tex-math">F \subset E</span> 使得 <span class="tex-math">m_*(E \setminus F) = 0</span>。</p>
<p><strong>【解答】</strong> 证明：充分性（<span class="tex-math">\Leftarrow</span>）：已知存在 <span class="tex-math">F_\sigma</span> 集 <span class="tex-math">F \subset E</span> 满足 <span class="tex-math">m_*(E \setminus F) = 0</span>。因为 <span class="tex-math">F_\sigma</span> 集是可数个闭集的并，而闭集是 Borel 集从而 Lebesgue 可测，故 <span class="tex-math">F</span> 是可测集。又因为外测度 <span class="tex-math">m_*(E \setminus F) = 0</span>，由 Lebesgue 测度的完备性知 <span class="tex-math">E \setminus F</span> 也是可测集。由于 <span class="tex-math">E = F \cup (E \setminus F)</span>，两个可测集的并依然可测，故 <span class="tex-math">E</span> 是可测集。</p>
<p>必要性（<span class="tex-math">\Rightarrow</span>）：已知 <span class="tex-math">E</span> 可测。分两种情况讨论：情况一：<span class="tex-math">m(E) &lt; \infty</span>。由 Lebesgue 测度的内正则性，对任意 <span class="tex-math">n \in \mathbb{N}^+</span>，存在闭集 <span class="tex-math">K_n \subset E</span>，使得 <span class="tex-math">m(E \setminus K_n) &lt; \frac{1}{n}</span>。令 <span class="tex-math">F = \bigcup_{n=1}^\infty K_n</span>。显然 <span class="tex-math">F</span> 是 <span class="tex-math">F_\sigma</span> 集，且 <span class="tex-math">F \subset E</span>。因为 <span class="tex-math">E \setminus F \subset E \setminus K_n</span>，所以对任意 <span class="tex-math">n</span>，有 <span class="tex-math">m_*(E \setminus F) \le m(E \setminus K_n) &lt; \frac{1}{n}</span>。令 <span class="tex-math">n \to \infty</span> 得 <span class="tex-math">m_*(E \setminus F) = 0</span>。情况二：<span class="tex-math">m(E) = \infty</span>。令 <span class="tex-math">E_k = E \cap \{x \in \mathbb{R}^d : |x| \le k\}</span>。则每个 <span class="tex-math">E_k</span> 都是有界可测集，且 <span class="tex-math">m(E_k) &lt; \infty</span>。由情况一，对每个 <span class="tex-math">E_k</span>，存在 <span class="tex-math">F_\sigma</span> 集 <span class="tex-math">F_k \subset E_k</span> 使得 <span class="tex-math">m(E_k \setminus F_k) = 0</span>。令 <span class="tex-math">F = \bigcup_{k=1}^\infty F_k</span>。因为可数个 <span class="tex-math">F_\sigma</span> 集的并仍是 <span class="tex-math">F_\sigma</span> 集，故 <span class="tex-math">F</span> 为 <span class="tex-math">F_\sigma</span> 集，且 <span class="tex-math">F \subset E</span>。又因为 <span class="tex-math">E \setminus F = \bigl(\bigcup_{k=1}^\infty E_k\bigr) \setminus \bigl(\bigcup_{k=1}^\infty F_k\bigr) \subset \bigcup_{k=1}^\infty (E_k \setminus F_k)</span>。从而根据次可加性：<span class="tex-math">m_*(E \setminus F) \le \sum_{k=1}^\infty m(E_k \setminus F_k) = 0</span>。证明完毕。 <span class="tex-math">\square</span></p>
</dd>
</dl>
</div>

## 二、（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1).</span></dt>
<dd>
<p>给出可测集 <span class="tex-math">E</span> 上一列可测函数几乎处处收敛和依测度收敛的定义；</p>
<p><strong>【解答】</strong> 答：设 <span class="tex-math">\{f_n\}</span> 是定义在可测集 <span class="tex-math">E</span> 上的可测函数列，<span class="tex-math">f</span> 是 <span class="tex-math">E</span> 上的可测函数。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><strong>几乎处处收敛 (converge a.e.)</strong>：若使得 <span class="tex-math">\lim_{n \to \infty} f_n(x) \ne f(x)</span> 不成立的点集是零测集<span class="exam-errata">（勘误：按定义与下式，“不成立”应为“成立”）</span>，即 <span class="tex-math tex-display">m\bigl(\{x \in E : \lim_{n \to \infty} f_n(x) \ne f(x)\}\bigr) = 0</span> 则称 <span class="tex-math">\{f_n\}</span> 在 <span class="tex-math">E</span> 上几乎处处收敛于 <span class="tex-math">f</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>依测度收敛 (converge in measure)</strong>：若对任意的 <span class="tex-math">\epsilon &gt; 0</span>，都有 <span class="tex-math tex-display">\lim_{n \to \infty} m\bigl(\{x \in E : |f_n(x) - f(x)| \ge \epsilon\}\bigr) = 0</span> 则称 <span class="tex-math">\{f_n\}</span> 在 <span class="tex-math">E</span> 上依测度收敛于 <span class="tex-math">f</span>。</p>
</dd>
</dl>
</dd>
<dt><span>(2).</span></dt>
<dd>
<p>举例并说明理由：存在可测函数列几乎处处收敛但不依测度收敛；</p>
<p><strong>【解答】</strong> 答：例子：设 <span class="tex-math">E = \mathbb{R}</span>，定义 <span class="tex-math">f_n(x) = \chi_{[n, n+1]}(x)</span>，即在区间 <span class="tex-math">[n, n+1]</span> 上为 <span class="tex-math">1</span>，其余地方为 <span class="tex-math">0</span> 的特征函数。理由：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><strong>几乎处处收敛</strong>：对于任意固定的实数 <span class="tex-math">x \in \mathbb{R}</span>，只要 <span class="tex-math">n &gt; x</span>，区间 <span class="tex-math">[n, n+1]</span> 就会移到 <span class="tex-math">x</span> 的右侧，此时 <span class="tex-math">f_n(x) = 0</span>。因此对每一个点，都有 <span class="tex-math">\lim_{n \to \infty} f_n(x) = 0</span>。所以 <span class="tex-math">\{f_n\}</span> 在 <span class="tex-math">\mathbb{R}</span> 上处处（从而几乎处处）收敛于恒零函数 <span class="tex-math">f(x) \equiv 0</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>不依测度收敛</strong>：取固定值 <span class="tex-math">\epsilon = \frac{1}{2}</span>，则满足条件的点集 <span class="tex-math">\{x \in \mathbb{R}: |f_n(x) - 0| \ge \frac{1}{2}\} = [n, n+1]</span>。该区间的测度为 <span class="tex-math">m([n, n+1]) = 1</span>。显然，当 <span class="tex-math">n \to \infty</span> 时，测度的极限为 <span class="tex-math">\lim_{n \to \infty} 1 = 1 \ne 0</span>。故 <span class="tex-math">\{f_n\}</span> 不依测度收敛于 <span class="tex-math">0</span>。</p>
</dd>
</dl>
</dd>
<dt><span>(3).</span></dt>
<dd>
<p>求证：若 <span class="tex-math">\{f_n\}_{n=1}^\infty</span> 在 <span class="tex-math">\mathbb{R}</span> 上依测度收敛于 <span class="tex-math">f</span>，且 <span class="tex-math">f_n \ge 0,\, a.e.</span>，则 <span class="tex-math">f \ge 0,\, a.e.</span></p>
<p><strong>【解答】</strong> 证明：因为 <span class="tex-math">\{f_n\}</span> 在 <span class="tex-math">\mathbb{R}</span> 上依测度收敛于 <span class="tex-math">f</span>，由里斯 (F. Riesz) 定理，存在一个子列 <span class="tex-math">\{f_{n_k}\}</span>，使得该子列几乎处处收敛于 <span class="tex-math">f</span>。即存在零测集 <span class="tex-math">Z_0</span>，当 <span class="tex-math">x \notin Z_0</span> 时，<span class="tex-math">\lim_{k \to \infty} f_{n_k}(x) = f(x)</span>。又已知对每个 <span class="tex-math">k</span>，<span class="tex-math">f_{n_k} \ge 0\ a.e.</span>，故存在零测集 <span class="tex-math">Z_k</span>，当 <span class="tex-math">x \notin Z_k</span> 时，<span class="tex-math">f_{n_k}(x) \ge 0</span>。令 <span class="tex-math">Z = Z_0 \cup \bigl(\bigcup_{k=1}^\infty Z_k\bigr)</span>，则 <span class="tex-math">Z</span> 是可数个零测集的并，仍是零测集（<span class="tex-math">m(Z) = 0</span>）。对任意 <span class="tex-math">x \in \mathbb{R}\setminus Z</span>，不仅有 <span class="tex-math">\lim_{k \to \infty} f_{n_k}(x) = f(x)</span>，且对所有 <span class="tex-math">k</span> 都有 <span class="tex-math">f_{n_k}(x) \ge 0</span>。由数列极限的保号性，非负数列的极限必非负，得 <span class="tex-math">f(x) = \lim_{k \to \infty} f_{n_k}(x) \ge 0</span>。由于 <span class="tex-math">m(Z) = 0</span>，故 <span class="tex-math">f \ge 0,\, a.e.</span> 证明完毕。 <span class="tex-math">\square</span></p>
</dd>
</dl>
</div>

## 三、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">E \subset \mathbb{R}</span> 可测，且 <span class="tex-math">m(E) &gt; 0</span>。求证：存在 <span class="tex-math">x_0 \in E</span> 使得 <span class="tex-math tex-display">\lim_{r \to 0^+} \frac{m\bigl(E \cap (x_0 - r, x_0 + r)\bigr)}{2r} = 1.</span></p>
<p><strong>【解答】</strong> 证明：考虑集合 <span class="tex-math">E</span> 的特征函数 <span class="tex-math">\chi_E(x)</span>。因为 <span class="tex-math">E</span> 是可测集，所以 <span class="tex-math">\chi_E(x)</span> 是可测函数。且对于任何有界区间 <span class="tex-math">[a, b]</span>，<span class="tex-math">\int_a^b |\chi_E(x)|\,\mathrm{d}x \le b - a &lt; \infty</span>，故 <span class="tex-math">\chi_E</span> 是局部可积的。根据 Lebesgue 微分定理（又称 Lebesgue 密度定理），对于几乎所有的 <span class="tex-math">x \in \mathbb{R}</span>，有： <span class="tex-math tex-display">\lim_{r \to 0^+} \frac{1}{2r} \int_{x-r}^{x+r} \chi_E(t)\,\mathrm{d}t = \chi_E(x)</span> 在上式中，积分项 <span class="tex-math">\int_{x-r}^{x+r} \chi_E(t)\,\mathrm{d}t</span> 的几何意义正是相交区域的测度 <span class="tex-math">m\bigl(E \cap (x - r, x + r)\bigr)</span>。因此： <span class="tex-math tex-display">\lim_{r \to 0^+} \frac{m\bigl(E \cap (x - r, x + r)\bigr)}{2r} = \chi_E(x) \qquad a.e.\ x \in \mathbb{R}</span> 令 <span class="tex-math">Z</span> 为上述等式不成立的点集，由定理知 <span class="tex-math">m(Z) = 0</span>。已知 <span class="tex-math">m(E) &gt; 0</span>，因此集合 <span class="tex-math">E \setminus Z</span> 绝不可能为空集（否则 <span class="tex-math">E \subset Z</span>，会导致 <span class="tex-math">m(E) \le m(Z) = 0</span>，产生矛盾）。所以，必然存在一个点 <span class="tex-math">x_0 \in E \setminus Z</span>。因为 <span class="tex-math">x_0 \in E</span>，所以 <span class="tex-math">\chi_E(x_0) = 1</span>。又因为 <span class="tex-math">x_0 \notin Z</span>，上述极限等式在 <span class="tex-math">x_0</span> 处成立，代入得： <span class="tex-math tex-display">\lim_{r \to 0^+} \frac{m\bigl(E \cap (x_0 - r, x_0 + r)\bigr)}{2r} = \chi_E(x_0) = 1</span> 证明完毕。 <span class="tex-math">\square</span></p>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f</span> 是可测集 <span class="tex-math">E \subset \mathbb{R}^d</span> 上的可测函数，且 <span class="tex-math">f \ge 0</span> 且 <span class="tex-math">\int_E f\,\mathrm{d}x &lt; \infty</span>。求证：对任意 <span class="tex-math">\epsilon &gt; 0</span>，存在可测集 <span class="tex-math">A \subset E</span>，满足 <span class="tex-math">m(A) &lt; \infty</span> 且 <span class="tex-math tex-display">\int_A f \ge \int_E f - \epsilon.</span></p>
<p><strong>【解答】</strong> 证明：对于每个正整数 <span class="tex-math">n \in \mathbb{N}^+</span>，构造集合序列： <span class="tex-math tex-display">A_n = \{x \in E : |x| \le n \text{ 且 } f(x) \le n\}</span> 显然 <span class="tex-math">A_n \subset E</span> 都是可测集。因为 <span class="tex-math">A_n</span> 被包含在半径为 <span class="tex-math">n</span> 的有界球 <span class="tex-math">B(0, n)</span> 内，所以其测度显然有限，即 <span class="tex-math">m(A_n) \le m\bigl(B(0, n)\bigr) &lt; \infty</span>。</p>
<p>相应地，定义可测函数序列 <span class="tex-math">g_n(x) = f(x)\chi_{A_n}(x)</span>。由于集合序列是递增的（<span class="tex-math">A_n \subset A_{n+1}</span>），且已知 <span class="tex-math">f \ge 0</span>，因此函数序列也具有单调递增性，即对任意 <span class="tex-math">x \in E</span>，有： <span class="tex-math tex-display">0 \le g_1(x) \le g_2(x) \le \cdots \le g_n(x) \le \cdots</span> 下面考虑 <span class="tex-math">g_n(x)</span> 的逐点极限：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">f(x) &lt; \infty</span>，当 <span class="tex-math">n</span> 充分大时（满足 <span class="tex-math">n \ge |x|</span> 且 <span class="tex-math">n \ge f(x)</span>），点 <span class="tex-math">x</span> 必属于 <span class="tex-math">A_n</span>，此时 <span class="tex-math">g_n(x) = f(x)</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">f(x) = \infty</span>，则对所有 <span class="tex-math">n</span> 都有 <span class="tex-math">g_n(x) = 0</span>。但由于已知 <span class="tex-math">\int_E f\,\mathrm{d}x &lt; \infty</span>，函数值等于无穷大的点集 <span class="tex-math">\{x \in E : f(x) = \infty\}</span> 必须是零测集。</p>
</dd>
</dl>
<p>因此，在 <span class="tex-math">E</span> 上几乎处处有 <span class="tex-math">\lim_{n \to \infty} g_n(x) = f(x)\ a.e.</span></p>
<p>由实分析中的<strong>单调收敛定理 (Monotone Convergence Theorem)</strong>，单调非负函数序列的积分与极限可以交换： <span class="tex-math tex-display">\lim_{n \to \infty} \int_{A_n} f(x)\,\mathrm{d}x = \lim_{n \to \infty} \int_E g_n(x)\,\mathrm{d}x = \int_E f(x)\,\mathrm{d}x</span> 因为已知 <span class="tex-math">\int_E f\,\mathrm{d}x &lt; \infty</span>（即为一个有限实数），根据数列极限的定义，对于任意给定的 <span class="tex-math">\epsilon &gt; 0</span>，必然存在一个足够大的正整数 <span class="tex-math">N</span>，使得： <span class="tex-math tex-display">\int_E f\,\mathrm{d}x - \int_{A_N} f\,\mathrm{d}x &lt; \epsilon \implies \int_{A_N} f\,\mathrm{d}x &gt; \int_E f\,\mathrm{d}x - \epsilon</span> 取可测集 <span class="tex-math">A = A_N</span>，则 <span class="tex-math">A \subset E</span> 且 <span class="tex-math">m(A) &lt; \infty</span>，且满足 <span class="tex-math">\int_A f \ge \int_E f - \epsilon</span>。证明完毕。 <span class="tex-math">\square</span></p>
</div>

## 五、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f \in L^1(\mathbb{R})</span> 满足 <span class="tex-math tex-display">\limsup_{h \to 0} \int_{\mathbb{R}} \left|\frac{f(x+h) - f(x)}{h}\right|\,\mathrm{d}x = 0.</span> 求证：<span class="tex-math">f</span> 在 <span class="tex-math">\mathbb{R}</span> 上几乎处处为零。</p>
<p><strong>【解答】</strong> 证明：任取两个实数 <span class="tex-math">a, b \in \mathbb{R}</span>（设 <span class="tex-math">a &lt; b</span>），构造如下积分： <span class="tex-math tex-display">I_h = \int_a^b \frac{f(x+h) - f(x)}{h}\,\mathrm{d}x</span> 由于 <span class="tex-math">f \in L^1(\mathbb{R})</span>，利用积分的线性性质及变量代换，可以将上述积分项进行平移拆分： <span class="tex-math tex-display">I_h = \frac{1}{h}\int_a^b f(x+h)\,\mathrm{d}x - \frac{1}{h}\int_a^b f(x)\,\mathrm{d}x = \frac{1}{h}\int_b^{b+h} f(x)\,\mathrm{d}x - \frac{1}{h}\int_a^{a+h} f(x)\,\mathrm{d}x</span> 根据 Lebesgue 微分定理，可积函数在几乎所有点的导数<span class="exam-errata">（勘误：表述有误，应指积分平均的极限（或不定积分的导数）几乎处处等于该函数本身）</span>等于其本身。因此，除去一个零测集 <span class="tex-math">Z</span> 之外，若选取 <span class="tex-math">a, b \notin Z</span>，当 <span class="tex-math">h \to 0</span> 时，上式右端的两个平均积分值分别收敛于函数在 <span class="tex-math">b</span> 和 <span class="tex-math">a</span> 处的取值： <span class="tex-math tex-display">\lim_{h \to 0} I_h = f(b) - f(a)</span> 另一方面，我们对 <span class="tex-math">I_h</span> 放大积分区域到整个实轴 <span class="tex-math">\mathbb{R}</span>，并套入绝对连续放大<span class="exam-errata">（勘误：原文用语如此，此处实为积分三角不等式与扩大积分区间）</span>： <span class="tex-math tex-display">|I_h| \le \int_a^b \left|\frac{f(x+h) - f(x)}{h}\right|\,\mathrm{d}x \le \int_{\mathbb{R}} \left|\frac{f(x+h) - f(x)}{h}\right|\,\mathrm{d}x</span> 根据题目给出的已知条件，当 <span class="tex-math">h \to 0</span> 时，最右边项的上极限为 <span class="tex-math">0</span>。由夹逼准则可知： <span class="tex-math tex-display">\lim_{h \to 0} I_h = 0</span> 两相触通<span class="exam-errata">（勘误：疑为“两相结合”）</span>，对于任意满足 <span class="tex-math">a, b \notin Z</span> 的点（几乎处处），都有： <span class="tex-math tex-display">f(b) - f(a) = 0 \implies f(b) = f(a) = C \quad \text{（$C$ 为常数）}</span> 这说明函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">\mathbb{R}</span> 上几乎处处等于一个常数 <span class="tex-math">C</span>。然而已知 <span class="tex-math">f \in L^1(\mathbb{R})</span> 保证了 <span class="tex-math">\int_{\mathbb{R}} |f(x)|\,\mathrm{d}x &lt; \infty</span>。若常数 <span class="tex-math">C \ne 0</span>，则 <span class="tex-math">\int_{\mathbb{R}} |C|\,\mathrm{d}x = \infty</span> 必发散矛盾。因此必然有 <span class="tex-math">C = 0</span>，即 <span class="tex-math">f(x) = 0,\, a.e.</span> 证明完毕。 <span class="tex-math">\square</span></p>
</div>

## 六、（15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1).</span></dt>
<dd>
<p>给出区间 <span class="tex-math">[a, b]</span> 上绝对连续函数的定义。</p>
<p><strong>【解答】</strong> 答：函数 <span class="tex-math">f</span> 定义在 <span class="tex-math">[a, b]</span> 上。如果对于任意给定的 <span class="tex-math">\epsilon &gt; 0</span>，都存在 <span class="tex-math">\delta &gt; 0</span>，使得对于 <span class="tex-math">[a, b]</span> 中任意有限个互不相交的开区间 <span class="tex-math">(a_1, b_1), (a_2, b_2), \dots, (a_n, b_n)</span>，只要它们的长度之和满足 <span class="tex-math">\sum_{i=1}^n (b_i - a_i) &lt; \delta</span>，就有 <span class="tex-math tex-display">\sum_{i=1}^n |f(b_i) - f(a_i)| &lt; \epsilon</span> 则称函数 <span class="tex-math">f</span> 在 <span class="tex-math">[a, b]</span> 上是绝对连续的。</p>
</dd>
<dt><span>(2).</span></dt>
<dd>
<p>若 <span class="tex-math">f</span> 是 <span class="tex-math">[a, b]</span> 上的连续实值有界变差函数，且 <span class="tex-math tex-display">\int_a^b f'(x)\,\mathrm{d}x = f(b) - f(a).</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">f</span> 在 <span class="tex-math">[a, b]</span> 上是否绝对连续？请给出证明或举出反例并说明理由。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>若另外假设 <span class="tex-math">f</span> 在 <span class="tex-math">[a, b]</span> 上单调递增，求证 <span class="tex-math">f</span> 绝对连续。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>(a)</strong>答：否，不一定绝对连续。反例：利用区间 <span class="tex-math">[0, 1]</span> 上的康托函数 (Cantor function) <span class="tex-math">C(x)</span>。已知 <span class="tex-math">C(x)</span> 在 <span class="tex-math">[0, 1]</span> 上连续且单调递增，具有有界变差，且满足 <span class="tex-math">C(0) = 0,\, C(1) = 1</span>。最关键的是，<span class="tex-math">C'(x) = 0,\, a.e.</span> 且 <span class="tex-math">C(x)</span> 并非绝对连续。我们在区间 <span class="tex-math">[0, 2]</span> 上拼接构造函数 <span class="tex-math">f(x)</span> 如下： <span class="tex-math tex-display">f(x) = \begin{cases}
    C(x), &amp; x \in [0, 1] \\
    C(2 - x), &amp; x \in (1, 2]
  \end{cases}</span> 理由：1) <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0, 2]</span> 上连续（因为在分界点 <span class="tex-math">x = 1</span> 处左极限和右极限皆为 <span class="tex-math">C(1) = 1</span>）。2) <span class="tex-math">f(x)</span> 是有界变差函数：在 <span class="tex-math">[0, 1]</span> 递增变差为 <span class="tex-math">1</span>，在 <span class="tex-math">[1, 2]</span> 递减变差为 <span class="tex-math">1</span>，总变差为 <span class="tex-math">2</span>。3) 几乎处处求导可得 <span class="tex-math">f'(x) = 0,\, a.e.\ x \in [0, 2]</span>。因此 <span class="tex-math">\int_0^2 f'(x)\,\mathrm{d}x = 0</span>。而端点增量 <span class="tex-math">f(2) - f(0) = C(0) - C(0) = 0</span>。完美满足条件 <span class="tex-math">\int_0^2 f'(x)\,\mathrm{d}x = f(2) - f(0)</span>。4) 然而 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0, 2]</span> 上不绝对连续，否则它在子区间 <span class="tex-math">[0, 1]</span> 上也应绝对连续，这与康托函数不绝对连续相矛盾。</p>
<p><strong>(b)</strong>证明：对于单调递增函数 <span class="tex-math">f</span>，由微积分基本定理的推广知：<span class="tex-math">f'(x)</span> 几乎处处存在、非负且勒贝格可积。并且，在任意子区间上，导数的积分总是被函数值的端点增量所控制。任取一个点 <span class="tex-math">x \in [a, b]</span>，我们在区间 <span class="tex-math">[a, x]</span> 和 <span class="tex-math">[x, b]</span> 上分别列出该不等式关系： <span class="tex-math tex-display">\int_a^x f'(t)\,\mathrm{d}t \le f(x) - f(a) \qquad \text{以及} \qquad \int_x^b f'(t)\,\mathrm{d}t \le f(b) - f(x)</span> 将上述两个非负不等式相加，可以得到： <span class="tex-math tex-display">\int_a^b f'(t)\,\mathrm{d}t = \int_a^x f'(t)\,\mathrm{d}t + \int_x^b f'(t)\,\mathrm{d}t \le \bigl(f(x) - f(a)\bigr) + \bigl(f(b) - f(x)\bigr) = f(b) - f(a)</span> 即总积分形式：<span class="tex-math">\int_a^b f'(t)\,\mathrm{d}t \le f(b) - f(a)</span>。但根据题目已知给定的条件，该式严格取等号，即 <span class="tex-math">\int_a^b f'(t)\,\mathrm{d}t = f(b) - f(a)</span>。基于非负各项的加和性，如果前面两个分支不等式中有任何一个是严格的“小于号”，两项相加后就必然导致总体严格小于 <span class="tex-math">f(b) - f(a)</span>，从而引发矛盾。因此，对于任意选取的 <span class="tex-math">x \in [a, b]</span>，分支不等式必须全部严格取等号，即： <span class="tex-math tex-display">\int_a^x f'(t)\,\mathrm{d}t = f(x) - f(a) \implies f(x) = f(a) + \int_a^x f'(t)\,\mathrm{d}t</span> 由于 <span class="tex-math">f'(t)</span> 是一个 <span class="tex-math">L^1</span> 可积函数，上式表明 <span class="tex-math">f(x)</span> 可以表示为一个可积函数的变上限积分加上一个常数。由变上限积分的经典性质，任何可积函数的变上限积分必为绝对连续函数。故 <span class="tex-math">f</span> 在 <span class="tex-math">[a, b]</span> 上绝对连续。证明完毕。 <span class="tex-math">\square</span></p>
</dd>
</dl>
</div>

## 七、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{f_n\}_{n=1}^\infty,\, f</span> 为 <span class="tex-math">\mathbb{R}</span> 上可测函数，若 <span class="tex-math">f_n \to f,\, a.e.</span>，且 <span class="tex-math tex-display">\int_{\mathbb{R}} |x||f_n(x)|\,\mathrm{d}x \le 100, \qquad \int_{\mathbb{R}} |f_n(x)|^2\,\mathrm{d}x \le 100, \qquad \forall n \in \mathbb{N}.</span> 求证：</p>
<dl class="exam-list">
<dt><span>(1).</span></dt>
<dd>
<p>对任意 <span class="tex-math">n \in \mathbb{N}</span>，<span class="tex-math">f_n</span> 在 <span class="tex-math">\mathbb{R}</span> 上可积；</p>
</dd>
<dt><span>(2).</span></dt>
<dd>
<p><span class="tex-math">f</span> 在 <span class="tex-math">\mathbb{R}</span> 上可积；</p>
</dd>
<dt><span>(3).</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n \to +\infty} \int_{\mathbb{R}} |f_n - f|\,\mathrm{d}x = 0</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>(1).</strong>证明：将全实轴积分域划分为内部有界区间 <span class="tex-math">A = [-1, 1]</span> 和外部区域 <span class="tex-math">B = \mathbb{R}\setminus [-1, 1]</span> 两部分。对于内部区域 <span class="tex-math">A</span>，利用柯西-施瓦茨 (Cauchy-Schwarz) 不等式： <span class="tex-math tex-display">\int_A |f_n(x)|\,\mathrm{d}x = \int_A |f_n(x)| \cdot 1\,\mathrm{d}x \le \left(\int_A |f_n(x)|^2\,\mathrm{d}x\right)^{\frac{1}{2}} \left(\int_A 1^2\,\mathrm{d}x\right)^{\frac{1}{2}}</span> 由题意，<span class="tex-math">\int_A |f_n(x)|^2\,\mathrm{d}x \le \int_{\mathbb{R}} |f_n(x)|^2\,\mathrm{d}x \le 100</span>，且区间长度 <span class="tex-math">m(A) = 2</span>，故： <span class="tex-math tex-display">\int_A |f_n(x)|\,\mathrm{d}x \le \sqrt{100} \cdot \sqrt{2} = 10\sqrt{2}</span> 对于外部区域 <span class="tex-math">B</span>，由于对所有点均满足 <span class="tex-math">|x| &gt; 1</span>，从而有 <span class="tex-math">1 &lt; |x|</span>，可直接放大： <span class="tex-math tex-display">\int_B |f_n(x)|\,\mathrm{d}x \le \int_B |x||f_n(x)|\,\mathrm{d}x \le \int_{\mathbb{R}} |x||f_n(x)|\,\mathrm{d}x \le 100</span> 将两部分合并相加，得到总体积分控制： <span class="tex-math tex-display">\int_{\mathbb{R}} |f_n(x)|\,\mathrm{d}x = \int_A |f_n(x)|\,\mathrm{d}x + \int_B |f_n(x)|\,\mathrm{d}x \le 10\sqrt{2} + 100 &lt; \infty</span> 故对任意 <span class="tex-math">n \in \mathbb{N}</span>，<span class="tex-math">f_n \in L^1(\mathbb{R})</span>，即 <span class="tex-math">f_n</span> 在 <span class="tex-math">\mathbb{R}</span> 上可积。 <span class="tex-math">\square</span></p>
<p><strong>(2).</strong>证明：已知 <span class="tex-math">f_n \to f,\, a.e.</span>，由法图 (Fatou) 引理，函数极限的积分受限于积分的下极限： <span class="tex-math tex-display">\begin{align*}
  \int_{\mathbb{R}} |f(x)|^2\,\mathrm{d}x &amp;= \int_{\mathbb{R}} \liminf_{n \to \infty} |f_n(x)|^2\,\mathrm{d}x \le \liminf_{n \to \infty} \int_{\mathbb{R}} |f_n(x)|^2\,\mathrm{d}x \le 100 \\
  \int_{\mathbb{R}} |x||f(x)|\,\mathrm{d}x &amp;= \int_{\mathbb{R}} \liminf_{n \to \infty} |x||f_n(x)|\,\mathrm{d}x \le \liminf_{n \to \infty} \int_{\mathbb{R}} |x||f_n(x)|\,\mathrm{d}x \le 100
\end{align*}</span> 由此可见，极限函数 <span class="tex-math">f</span> 完美继承了与 <span class="tex-math">f_n</span> 完全相同的两个积分控制上界。接下来，直接套用与第 (1) 问完全一致的区间拆分放缩法（即分别在 <span class="tex-math">[-1, 1]</span> 和外部放大），即可得出： <span class="tex-math tex-display">\int_{\mathbb{R}} |f(x)|\,\mathrm{d}x \le 10\sqrt{2} + 100 &lt; \infty</span> 故 <span class="tex-math">f</span> 在 <span class="tex-math">\mathbb{R}</span> 上同样是勒贝格可积的。 <span class="tex-math">\square</span></p>
<p><strong>(3).</strong>证明：对任意给定的 <span class="tex-math">\epsilon &gt; 0</span>，我们通过将积分域作“三段式”拆分，利用基础的叶戈罗夫 (Egorov) 定理来严谨证明。</p>
<p><strong>第一步：控制无穷远处的尾部区域积分</strong>当 <span class="tex-math">|x| &gt; M</span> 时，显然有 <span class="tex-math">\frac{|x|}{M} &gt; 1</span>。我们可以把尾部积分扣住： <span class="tex-math tex-display">\int_{|x|&gt;M} |f_n(x)|\,\mathrm{d}x \le \int_{|x|&gt;M} \frac{|x|}{M}|f_n(x)|\,\mathrm{d}x \le \frac{1}{M}\int_{\mathbb{R}} |x||f_n(x)|\,\mathrm{d}x \le \frac{100}{M}</span> 同理，对极限函数 <span class="tex-math">f</span> 也有 <span class="tex-math">\int_{|x|&gt;M} |f(x)|\,\mathrm{d}x \le \frac{100}{M}</span>。为此，我们只需挑选一个足够大的截断常数 <span class="tex-math">M</span>，使得 <span class="tex-math">\frac{200}{M} &lt; \frac{\epsilon}{3}</span>。此时，令无穷远区域为 <span class="tex-math">I^c = \mathbb{R}\setminus [-M, M]</span>，则对所有 <span class="tex-math">n</span> 恒有： <span class="tex-math tex-display">\int_{I^c} |f_n - f|\,\mathrm{d}x \le \int_{I^c} |f_n|\,\mathrm{d}x + \int_{I^c} |f|\,\mathrm{d}x \le \frac{200}{M} &lt; \frac{\epsilon}{3}</span></p>
<p><strong>第二步：在有限区间上利用 Egorov 定理剥离“坏集”</strong>考虑核心有限区间 <span class="tex-math">I = [-M, M]</span>，其测度 <span class="tex-math">m(I) = 2M &lt; \infty</span>。在此区间上已知 <span class="tex-math">f_n \to f,\, a.e.</span> 由 Egorov 定理，对任意小的正数 <span class="tex-math">\delta &gt; 0</span>，存在一个“坏子集” <span class="tex-math">E_\delta \subset I</span>，其测度满足 <span class="tex-math">m(E_\delta) &lt; \delta</span>，且在剩余的“好集” <span class="tex-math">I \setminus E_\delta</span> 上 <span class="tex-math">f_n</span> 一致收敛于 <span class="tex-math">f</span>。我们先来估计坏集 <span class="tex-math">E_\delta</span> 上的积分。利用 Cauchy-Schwarz 不等式： <span class="tex-math tex-display">\int_{E_\delta} |f_n|\,\mathrm{d}x \le \left(\int_{E_\delta} |f_n|^2\,\mathrm{d}x\right)^{\frac{1}{2}}\bigl(m(E_\delta)\bigr)^{\frac{1}{2}} \le \sqrt{100} \cdot \sqrt{\delta} = 10\sqrt{\delta}</span> 同理可得 <span class="tex-math">\int_{E_\delta} |f|\,\mathrm{d}x \le 10\sqrt{\delta}</span>。因此坏集上的积分为 <span class="tex-math">\int_{E_\delta} |f_n - f|\,\mathrm{d}x \le 20\sqrt{\delta}</span>。现在我们只需让 <span class="tex-math">\delta</span> 足够小，使其满足 <span class="tex-math">20\sqrt{\delta} &lt; \frac{\epsilon}{3}</span> 即可。</p>
<p><strong>第三步：控制好集上的一致收敛积分</strong>在固定好的区域 <span class="tex-math">I \setminus E_\delta</span> 上，由于 <span class="tex-math">f_n \to f</span> 是一致收敛的，根据定义，必然存在一个正整数 <span class="tex-math">N</span>，当 <span class="tex-math">n &gt; N</span> 时，对该区域内的所有 <span class="tex-math">x</span>，都有： <span class="tex-math tex-display">|f_n(x) - f(x)| &lt; \frac{\epsilon}{3 \cdot 2M}</span> 因此，在这部分面积上的积分为： <span class="tex-math tex-display">\int_{I \setminus E_\delta} |f_n - f|\,\mathrm{d}x \le \frac{\epsilon}{6M} \cdot m(I \setminus E_\delta) \le \frac{\epsilon}{6M} \cdot 2M = \frac{\epsilon}{3}</span></p>
<p><strong>总结：</strong>综上所述，对于任意指定的 <span class="tex-math">\epsilon &gt; 0</span>，只要 <span class="tex-math">n &gt; N</span>，将整体积分拆成三块： <span class="tex-math tex-display">\int_{\mathbb{R}} |f_n - f|\,\mathrm{d}x = \int_{I^c} |f_n - f|\,\mathrm{d}x + \int_{E_\delta} |f_n - f|\,\mathrm{d}x + \int_{I \setminus E_\delta} |f_n - f|\,\mathrm{d}x</span> <span class="tex-math tex-display">\int_{\mathbb{R}} |f_n - f|\,\mathrm{d}x &lt; \frac{\epsilon}{3} + \frac{\epsilon}{3} + \frac{\epsilon}{3} = \epsilon</span> 根据极限的定义，结论得证：<span class="tex-math">\lim_{n \to \infty} \int_{\mathbb{R}} |f_n - f|\,\mathrm{d}x = 0</span>。 <span class="tex-math">\square</span></p>
</div>
