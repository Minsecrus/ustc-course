---
title: "2021 年秋季学期代数学基础期中模拟试卷及参考解答"
---

# 2021 年秋季学期代数学基础期中模拟试卷及参考解答

<div class="exam-links">

[试题](/math/basic-algebra/2021-fall-mock) / [答案](/math/basic-algebra/2021-fall-mock-answers) / **试题+答案** · [下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/basic-algebra/pdf/2021-fall-mock-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/basic-algebra/latex/2021-fall-mock/2021-fall-mock.tex)

</div>

## 1多项式

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">f \in \mathbb{Q}[x]</span>，<span class="tex-math">a, b \in \mathbb{Q}</span>。已知 <span class="tex-math">f(a + b\sqrt{5}) = 0</span>，求证 <span class="tex-math">f(a - b\sqrt{5}) = 0</span>。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">p_n(x) = x^n</span>。若 <span class="tex-math">p_n(a + b\sqrt{5}) = \lambda + \mu\sqrt{5}</span>（<span class="tex-math">a, b, \lambda, \mu \in \mathbb{Q}</span>），则 <span class="tex-math tex-display">p_n(a - b\sqrt{5}) = \lambda - \mu\sqrt{5}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">f \in \mathbb{Q}[x]</span>，并且 <span class="tex-math">f \ge 0</span> 恒成立，求证：存在 <span class="tex-math">g \in \mathbb{C}[x]</span> 使得 <span class="tex-math">f(x) = g(x)\overline{g(x)}</span>。</p>
<p><strong>【解答】</strong> 虚根成对，若实根有奇次零点，则在两侧取值异号 <span class="tex-math">\implies</span> 实根成对。 <span class="tex-math tex-display">f(x) = \prod_{i=1}^{m} (x - \alpha_i)^2 \prod_{j=1}^{n} (x^2 - a_j x + b_j)
\qquad (a_i^2 - 4b_j &lt; 0,\ \alpha_i, a_j, b_j \in \mathbb{Q}).</span> <span class="exam-errata">（勘误：上式判别式中 <span class="tex-math">a_i^2</span> 应为 <span class="tex-math">a_j^2</span>）</span> 取 <span class="tex-math tex-display">p(x) = \prod_{i=1}^{m} (x - \alpha_i) \prod_{j=1}^{n} \left(x - \frac{a_j + \sqrt{4b_j - a_j^2}\,\mathrm{i}}{2}\right),</span> 则 <span class="tex-math">f(x) = p(x)\overline{p(x)}</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>在 <span class="tex-math">\mathbb{C}[x]</span> 中分解 <span class="tex-math">f(x) = (x+1)^n - (x-1)^n</span>（<span class="tex-math">n \ge 1</span>）。</p>
<p><strong>【解答】</strong> <span class="tex-math">f(x) = 0</span>，则 <span class="tex-math">(x+1)^n = (x-1)^n</span>。<span class="tex-math">\varepsilon= \mathrm{e}^{2\pi\mathrm{i}/n}</span>， <span class="tex-math tex-display">x + 1 = \varepsilon^k (x - 1) \quad (k = 1, 2, \cdots, n - 1)
\implies x = \frac{\varepsilon^k + 1}{\varepsilon^k - 1},</span> <span class="tex-math tex-display">f(x) = 2\pi \prod_{k=1}^{n-1} \left(x - \frac{\varepsilon^k + 1}{\varepsilon^k - 1}\right).</span> <span class="exam-errata">（勘误：上式首项系数 <span class="tex-math">2\pi</span> 应为 <span class="tex-math">2n</span>）</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>已知 <span class="tex-math">P(x)</span> 是 <span class="tex-math">n</span> 次实系数多项式，并且 <span class="tex-math">k = 0, 1, \cdots, n - 1</span> 时，<span class="tex-math">P(k) = k/(k + 1)</span><span class="exam-errata">（勘误：仅有 <span class="tex-math">n</span> 个条件，通常应为 <span class="tex-math">k = 0, 1, \cdots, n</span> 并求 <span class="tex-math">P(n+1)</span>）</span>。求 <span class="tex-math">P(n)</span>。</p>
<p><strong>【解答】</strong> （Lagrange）： <span class="tex-math tex-display">\begin{aligned}
f(x) &amp;\equiv f(a_1) \pmod{x - a_1}, \\
&amp;\;\;\vdots \\
f(x) &amp;\equiv f(a_n) \pmod{x - a_n},
\end{aligned}</span> 则 <span class="tex-math tex-display">f(x) = \sum_{j=1}^{n} \prod_{k \ne j} \frac{(x - a_k)}{(a_j - a_k)} \cdot f(a_j) + (x - a_1)\cdots(x - a_n)\cdot h(x).</span> 令 <span class="tex-math">Q(x) = (x + 1)P(x) - x</span>，则 <span class="tex-math">Q(x) = x(x - 1)\cdots(x - n + 1)(x - t)</span><span class="exam-errata">（勘误：少首项系数，条件不足以唯一确定 <span class="tex-math">Q(x)</span>）</span>。</p>
<p><span class="tex-math">x = -1</span> 代入 <span class="tex-math">\implies t = \dfrac{(-1)^{n+1}}{n!} - 1</span>， <span class="tex-math tex-display">P(n) = n! + \frac{n + (-1)^n}{(n + 1)}.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>求正整数 <span class="tex-math">m</span> 使得 <span class="tex-math">(x^2 + x + 1) \mid (x^{2m} + x^m + 1)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">3 \nmid m</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>求所有的实系数多项式 <span class="tex-math">P</span>，使得 <span class="tex-math">P(x^2 + 1) = P(x)P(x) + 1</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">P^2(x) = P^2(-x)</span>， <span class="tex-math tex-display">\bigl(P(x) - P(-x)\bigr)\bigl(P(x) + P(-x)\bigr) = 0,</span> 其中某个对无穷多 <span class="tex-math">x</span> 取 <span class="tex-math">0 \implies P</span> 为奇函数或偶函数。</p>
<dl class="exam-list">
<dt><span>i)</span></dt>
<dd>
<p><span class="tex-math">P</span> 为奇。<span class="tex-math">P(x) = x</span>（令 <span class="tex-math">a_n = a_{n-1}^2 + 1</span>，<span class="tex-math">a_1 = 0</span>，则 <span class="tex-math">P(a_n) = a_n</span>）。</p>
</dd>
<dt><span>ii)</span></dt>
<dd>
<p><span class="tex-math">P</span> 为偶，<span class="tex-math">\deg P \ge 2</span>。记 <span class="tex-math">S(x) = (x^2 + 1)</span>，则 <span class="tex-math">P(x) = Q(x^2) = R(x^2 + 1) = R(S(x))</span>。 <span class="tex-math tex-display">P(x^2 + 1) = P^2(x) + 1 \implies P(S(x)) = S(P(x)) \implies R(S(S(x))) = S(R(S(x))).</span> 考虑 <span class="tex-math">h(x) = R(S(x)) - S(R(x))</span>，则 <span class="tex-math">h(x) = 0</span> 对 <span class="tex-math">S(1), S(2), \cdots</span> 都成立。故 <span class="tex-math">h(x) = 0</span>，即 <span class="tex-math">R(S(x)) = S(R(x))</span>。对 <span class="tex-math">P</span> 次数归纳知 <span class="tex-math">P = S(S(\cdots(S(x))\cdots))</span>。</p>
</dd>
<dt><span>iii)</span></dt>
<dd>
<p><span class="tex-math">P = \mathrm{const}</span>。<span class="tex-math">P(x) = \dfrac{1 \pm \sqrt{3}\,\mathrm{i}}{2}</span><span class="exam-errata">（勘误：题设要求实系数多项式，此二常数解为非实复数）</span>。</p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>是否存在非负整系数多项式，使得其在每个正整数处取值都为质数？</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">P(1)</span> 为质数，设 <span class="tex-math">P(1) = p</span>。由 <span class="tex-math">a - b \mid P(a) - P(b)</span>， <span class="tex-math tex-display">\forall t \in \mathbb{N}^*,\quad p \mid P(1 + tp) - P(1) \implies p \mid P(1 + tp) \implies P(1 + tp) = p \implies P(x) \equiv p.</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>求所有的整系数多项式 <span class="tex-math">P(x)</span> 使得 <span class="tex-math">P(\sqrt{2} + \sqrt{5}) = 0</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">(x - \sqrt{2} - \sqrt{5})(x + \sqrt{2} + \sqrt{5})(x + \sqrt{2} - \sqrt{5})(x - \sqrt{2} + \sqrt{5}) = x^4 - 14x^2 + 9,</span> 且 <span class="tex-math">x^4 - 14x^2 + 9 = f(x)</span> 在 <span class="tex-math">\mathbb{Q}[x]</span> 上不可约 <span class="tex-math">\Rightarrow f(x)</span> 是满足 <span class="tex-math">f(\sqrt{2} + \sqrt{5}) = 0</span> 的次数最低多项式（<span class="tex-math">*</span>）。</p>
<p>若 <span class="tex-math">P(x) = P_1(x)f(x) + r(x)</span>，其中 <span class="tex-math">\deg r \le \deg f - 1</span>，且 <span class="tex-math">P(\sqrt{2} + \sqrt{5}) = 0</span>，则 <span class="tex-math">r(\sqrt{2} + \sqrt{5}) = 0</span>。由（<span class="tex-math">*</span>），知 <span class="tex-math">r(x) \equiv 0</span>。</p>
<p>综上，<span class="tex-math">P(x) = (x^4 - 14x^2 + 9)h(x)</span>。</p>
</dd>
</dl>
</div>

## 2整除与同余

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明：任意两个相邻质数一定不是某个质数的二倍。<span class="exam-errata">（勘误：题意应为“任意两个相邻质数之和一定不是某个质数的二倍”）</span></p>
<p><strong>【解答】</strong> <span class="tex-math">p_1 &lt; \dfrac{p_1 + p_2}{2} &lt; p_2</span>。<span class="tex-math">\dfrac{p_1 + p_2}{2}</span> 是质数与 <span class="tex-math">p_1, p_2</span> 是相邻质数矛盾。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>证明：有无穷多 <span class="tex-math">(4n + 3)</span> 型质数。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\{p \text{ 为素数} : p = 4m + 3\} = \{p_1, \cdots, p_n\}</span>。考虑 <span class="tex-math tex-display">\prod_{i=1}^{n} p_i^2 + 2 \equiv 3 \pmod{4}.</span> <span class="tex-math">\displaystyle\prod_{i=1}^{n} p_i^2 + 2</span> 有 <span class="tex-math">4m + 3</span> 形素因子，但不为 <span class="tex-math">p_1, \cdots, p_n</span>，矛盾。</p>
<p>（类似地 <span class="tex-math">6n + 5\ \cdots</span>）</p>
<p>（Dirichlet）<span class="tex-math">(a, b) = 1 \implies \{an + b\}_{n=1}^{\infty}</span> 中有无穷素数。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>证明：存在连续的 <span class="tex-math">2021</span> 个正整数 <span class="tex-math">a_1, \cdots, a_{2021}</span>，使得存在 <span class="tex-math">n_i &gt; 1</span>，并且 <span class="tex-math">n_i^i \mid a_i</span>。</p>
<p><strong>【解答】</strong> 考虑同余方程组 <span class="tex-math tex-display">\begin{cases}
a \equiv 0 \pmod{p_1}, \\
a \equiv -1 \pmod{p_2^2}, \\
\quad\;\;\vdots \\
a \equiv -2020 \pmod{p_{2021}^{2021}},
\end{cases}</span> 其中 <span class="tex-math">p_1, p_2, \cdots, p_{2021}</span> 是不同质数。由 CRT，有整数解，即为所求 <span class="tex-math">a_1</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>在整数范围内解方程 <span class="tex-math tex-display">n_1^4 + n_2^4 + \cdots + n_{14}^4 = 1599.</span></p>
<p><strong>【解答】</strong> <span class="tex-math">n_1^4 + \cdots + n_{14}^4 = 1599</span>。<span class="tex-math">n_i^4 \equiv 0, 1 \pmod{16}</span>。 <span class="tex-math tex-display">\left.\begin{aligned}
&amp;\mathrm{LHS} \equiv 0, 1, \cdots, 14 \pmod{16}, \\
&amp;\text{但}\ 1599 \equiv 15 \pmod{16},
\end{aligned}\right\} \implies \text{无解。}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>求所有正整数 <span class="tex-math">a, b, c</span> 使得 <span class="tex-math tex-display">\left(1 + \frac{1}{a}\right)\left(1 + \frac{1}{b}\right)\left(1 + \frac{1}{c}\right) = 2.</span></p>
<p><strong>【解答】</strong> 不妨设 <span class="tex-math">a \le b \le c</span>。若 <span class="tex-math">a \ge 4</span>，则 <span class="tex-math">\mathrm{LHS} \le \left(\dfrac{5}{4}\right)^3 &lt; 2</span>。故 <span class="tex-math">a = 2, 3</span>。</p>
<dl class="exam-list">
<dt><span>i)</span></dt>
<dd>
<p><span class="tex-math">a = 3</span>。若 <span class="tex-math">b \ge 5</span>，则 <span class="tex-math">\mathrm{LHS} \le \dfrac{4}{3} \cdot \left(\dfrac{6}{5}\right)^2 &lt; 2</span>。故 <span class="tex-math">b = 3, 4</span>，对应 <span class="tex-math">(a, b, c) = (3, 3, 8)</span> 或 <span class="tex-math">(3, 4, 5)</span>。</p>
</dd>
<dt><span>ii)</span></dt>
<dd>
<p><span class="tex-math">a = 2</span>。若 <span class="tex-math">b \ge 7</span>，则 <span class="tex-math">\mathrm{LHS} \le \dfrac{3}{2} \cdot \dfrac{64}{49} &lt; 2</span>。故 <span class="tex-math">b = 4, 5, 6</span>，对应 <span class="tex-math">(a, b, c) = (2, 6, 7), (2, 5, 9), (2, 4, 15)</span>。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>记 <span class="tex-math">f(N)</span> 为 <span class="tex-math">N</span> 各位数字之和，如 <span class="tex-math">f(12) = 1 + 2 = 3</span>。求 <span class="tex-math">f(f(f(3333^{3333})))</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">1 \le f(x) \le 9 \cdot \lceil \log_{10} x \rceil</span>（每一位估成 <span class="tex-math">9</span>，<span class="tex-math">\lceil \log_{10} x \rceil = \text{位数}</span>）。 <span class="tex-math tex-display">f(3333^{3333}) \le 9 \cdot \lceil \log_{10} 3333^{3333} \rceil &lt; 9 \cdot \log_{10} 10000^{1000} = 36000.</span> <span class="exam-errata">（勘误：上式 <span class="tex-math">10000^{1000}</span> 应为 <span class="tex-math">10000^{3333}</span>，右端应为 <span class="tex-math">119988</span>）</span> 故 <span class="tex-math">f(3333^{3333})</span> 至多为 <span class="tex-math">5</span> 位数。 <span class="tex-math tex-display">f(f(3333^{3333})) \le 5 \cdot 9 = 45.</span> 注意到 <span class="tex-math">x \equiv f(x) \pmod{9}</span>，且 <span class="tex-math">9 \mid 3333^{3333}</span>。只能 <span class="tex-math">f(f(f(3333^{3333}))) = 9</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>已知 <span class="tex-math">\dbinom{100}{k}</span> 为奇数，求 <span class="tex-math">k</span>。</p>
<p><strong>【解答】</strong> <strong>Kummer 定理</strong>：<span class="tex-math">\dbinom{m+n}{n}</span> 中 <span class="tex-math">p</span> 的幂次为 <span class="tex-math">p</span> 进制下 <span class="tex-math">m + n</span> 的进位次数。</p>
<p>（简证）： <span class="tex-math tex-display">\begin{aligned}
V_p\!\left(\binom{m+n}{n}\right) &amp;= V_p((m+n)!) - V_p(m!) - V_p(n!) \\
&amp;= \sum_{i=1} \left(\left[\frac{m+n}{p^i}\right] - \left[\frac{m}{p^i}\right] - \left[\frac{n}{p^i}\right]\right).
\end{aligned}</span> <span class="tex-math">m + n</span> 在第 <span class="tex-math">i</span> 位进位，则 <span class="tex-math">\left[\dfrac{m+n}{p^i}\right] - \left[\dfrac{m}{p^i}\right] - \left[\dfrac{n}{p^i}\right] = 1</span>，否则为 <span class="tex-math">0</span>。</p>
<p><span class="tex-math">(100)_{10} = (1100100)_2</span>，无进位，则 <span class="tex-math tex-display">\begin{array}{ccccccccc}
k = &amp; 1000000, &amp; 100000, &amp; 1100000, &amp; 100, &amp; 1000100, &amp; 100100, &amp; 0, &amp; 1100100 \\
    &amp; 64,      &amp; 32,     &amp; 96,      &amp; 4,   &amp; 68,      &amp; 36,     &amp; 0, &amp; 100.
\end{array}</span></p>
<p><strong>Lucas 定理</strong>：<span class="tex-math">m = m'p + r_m</span>，<span class="tex-math">n = n'p + r_n</span>（<span class="tex-math">0 \le r_m, r_n \le p - 1</span>），则 <span class="tex-math tex-display">\binom{m}{n} \equiv \binom{m'}{n'}\binom{r_m}{r_n} \pmod{p}</span> （约定 <span class="tex-math">a &lt; b</span> 时 <span class="tex-math">\dbinom{a}{b} = 0</span>，<span class="tex-math">\dbinom{0}{0} = 1</span>）。</p>
<p>设 <span class="tex-math">k = (k_1 k_2 k_3 k_4 k_5 k_6 k_7)_2</span>，则 <span class="tex-math tex-display">\binom{100}{k} \equiv \binom{1}{k_1}\binom{1}{k_2}\binom{0}{k_3}\binom{0}{k_4}\binom{1}{k_5}\binom{0}{k_6}\binom{0}{k_7} \pmod{2},</span> <span class="tex-math tex-display">\implies k_3 = k_4 = k_6 = k_7 = 0,\qquad k_1, k_2, k_5 \in \{0, 1\} \implies k = 0, 4, 32, 36, 64, 68, 96, 100.</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>已知 <span class="tex-math">a^2 + b^2 = c^2</span>，求证 <span class="tex-math">3 \mid ab</span>。</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">3 \nmid ab</span>，则 <span class="tex-math">c^2 \equiv a^2 + b^2 \equiv 2 \pmod{3}</span>，矛盾。</p>
<p><strong>补充</strong>：<span class="tex-math">y^2 = (x + 1)(x^2 + 3x + 1)</span>（解方程）。 <span class="tex-math tex-display">(x + 1,\, x^2 + 3x + 1) = 1 \implies
\begin{cases}
x + 1 = y_1^2, \\
x^2 + 3x + 1 = y_2^2.
\end{cases}</span> 同时 <span class="tex-math tex-display">(x + 1)^2 = x^2 + 2x + 1 \le x^2 + 3x + 1 &lt; x^2 + 4x + 4 = (x + 2)^2,</span> <span class="tex-math">\implies x = 0</span>，<span class="tex-math">y = \pm 1</span>。</p>
</dd>
</dl>
</div>
