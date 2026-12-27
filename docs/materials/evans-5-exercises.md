---
pageClass: material-page
title: "Evans 第 5 章习题解答　Sobolev 空间"
---

# Evans 第 5 章习题解答　Sobolev 空间

<div class="exam-links">

[全部资料](/materials/) · [微分方程 2（现代偏微分方程）](/math/modern-pde/) · [配套课程笔记](/materials/evans-5) · [下载 PDF（184 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/notes/pdf/evans-5-exercises.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/notes/evans-5-exercises.tex)

</div>

> **习题解答**　习题 5.1–5.21，围绕弱导数、逼近、迹与嵌入。 据 zhangjy9610.me 收录的 USTC 学习资料排印。

## 习题与解答

<div class="exam-body" v-pre>
<p>（约定：<span class="tex-math">U \subset \mathbb{R}^n</span> 为开集，<span class="tex-math">\partial U \in C^\infty</span>；<span class="tex-math">B(x,r)</span> 表示闭球。）</p>
</div>

### 习题 5.1

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">k \in \mathbb{Z}_+</span>，<span class="tex-math">0 &lt; \gamma \le 1</span>。证明：<span class="tex-math">C^{k,\gamma}(\bar{U})</span> 是 Banach 空间。</p>
<p><strong>证明：</strong> <strong>Step 1:</strong> 验证 <span class="tex-math">\|\cdot\|_{C^{k,\gamma}(\bar{U})}</span> 是范数，其中 <span class="tex-math tex-display">\|u\|_{C^{k,\gamma}(\bar{U})} = \sum_{|\alpha|\le k} \|D^\alpha u\|_{C(\bar{U})} + \sum_{|\alpha|=k} [D^\alpha u]_{C^{0,\gamma}(\bar{U})}.</span></p>
<p>① 正定性：<span class="tex-math">\|u\|_{C^{k,\gamma}(\bar{U})} \ge 0</span> 为显见。若 <span class="tex-math">\|u\|_{C^{k,\gamma}(\bar{U})} = 0</span>，则 <span class="tex-math tex-display">\|D^\alpha u\|_{C(\bar{U})} = 0 \quad (\forall |\alpha| \le k)
  \implies \|u\|_{C(\bar{U})} = 0
  \implies u = 0 \quad \text{in } \bar{U}.</span></p>
<p>② 齐次性：<span class="tex-math">\|\lambda u\|_{C^{k,\gamma}(\bar{U})} = |\lambda| \cdot \|u\|_{C^{k,\gamma}(\bar{U})}</span>，<span class="tex-math">\forall \lambda \in \mathbb{C}</span>，显见。</p>
<p>③ 三角不等式：设 <span class="tex-math">u, v \in C^{k,\gamma}(\bar{U})</span>，则 <span class="tex-math tex-display">\begin{align*}
  \|u+v\|_{C^{k,\gamma}(\bar{U})}
  &amp;= \sum_{|\alpha|\le k} \|D^\alpha(u+v)\|_{C(\bar{U})} + \sum_{|\alpha|=k} [D^\alpha(u+v)]_{C^{0,\gamma}(\bar{U})} \\
  &amp;\overset{\|\cdot\|_{C(\bar{U})}\text{是范数}}{\le} \sum_{|\alpha|\le k} \bigl(\|D^\alpha u\|_{C(\bar{U})} + \|D^\alpha v\|_{C(\bar{U})}\bigr) \\
  &amp;\qquad\qquad + \sum_{|\alpha|=k} \sup_{\substack{x \neq y \\ x,y \in \bar{U}}} \frac{|D^\alpha u(x) + D^\alpha v(x) - D^\alpha u(y) - D^\alpha v(y)|}{|x-y|^\gamma} \\
  &amp;\le \sum_{|\alpha|\le k} \|D^\alpha u\|_{C(\bar{U})} + \sum_{|\alpha|\le k} \|D^\alpha v\|_{C(\bar{U})} \\
  &amp;\qquad + \sum_{|\alpha|=k} \sup_{\substack{x \neq y \\ x,y \in \bar{U}}} \frac{|D^\alpha u(x) - D^\alpha u(y)|}{|x-y|^\gamma}
          + \sum_{|\alpha|=k} \sup_{\substack{x \neq y \\ x,y \in \bar{U}}} \frac{|D^\alpha v(x) - D^\alpha v(y)|}{|x-y|^\gamma} \\
  &amp;= \|u\|_{C^{k,\gamma}(\bar{U})} + \|v\|_{C^{k,\gamma}(\bar{U})}.
\end{align*}</span> Step 1 证毕！</p>
<p><strong>Step 2:</strong> 证明 <span class="tex-math">\bigl(C^{k,\gamma}(\bar{U}), \|\cdot\|_{C^{k,\gamma}(\bar{U})}\bigr)</span> 为 Banach 空间。</p>
<p>设 <span class="tex-math">\{u_n\}</span> 为 <span class="tex-math">C^{k,\gamma}(\bar{U})</span> 中的柯西列，则 <span class="tex-math tex-display">\sum_{|\alpha|\le k} \|D^\alpha u_n - D^\alpha u_m\|_{C(\bar{U})} \to 0, \qquad
  \sum_{|\alpha|=k} [D^\alpha u_n - D^\alpha u_m]_{C^{0,\gamma}(\bar{U})} \to 0
  \qquad \text{as } m,n \to \infty.</span> 特别地， <span class="tex-math tex-display">\underbrace{\sup_{|\alpha|\le k} \sup_{x \in U} \bigl|D^\alpha(u_n - u_m)(x)\bigr|}_{=\,\|u_n - u_m\|_{C^k(\bar{U})}} \to 0.</span> 由 <span class="tex-math">\bigl(C^k(\bar{U}), \|\cdot\|_{C^k(\bar{U})}\bigr)</span> 为 Banach 空间知，<span class="tex-math">\exists u \in C^k(\bar{U})</span>，使 <span class="tex-math">u_n \to u</span> in <span class="tex-math">C^k(\bar{U})</span>。</p>
<p><span><span style="color: red"><strong>原注：</strong>下面这两步应该调换一下顺序，先证明 <span class="tex-math">u</span> 在 <span class="tex-math">C^{k,\gamma}</span> 里面，再证明收敛性。</span></span></p>
<p>下面先证对 <span class="tex-math">|\alpha|=k</span>，有 <span class="tex-math">[D^\alpha u_n - D^\alpha u]_{C^{0,\gamma}(\bar{U})} \to 0</span> as <span class="tex-math">n \to \infty</span>。上式为 <span class="tex-math tex-display">\sup_{\substack{x \neq y \\ x,y \in \bar{U}}} \frac{\bigl|D^\alpha u_n(x) - D^\alpha u(x) - \bigl(D^\alpha u_n(y) - D^\alpha u(y)\bigr)\bigr|}{|x-y|^\gamma} \to 0 \qquad \text{as } n \to \infty
  \quad \text{（因 } D^\alpha u_n \text{ 一致收敛于 } D^\alpha u\text{）。}</span> 于是，只欠证 <span class="tex-math">u \in C^{k,\gamma}(\bar{U})</span>，这只需要 <span class="tex-math">\forall |\alpha|=k</span>，<span class="tex-math">[D^\alpha u]_{C^{0,\gamma}(\bar{U})} &lt; +\infty</span>。事实上，<span class="tex-math">\forall x, y \in \bar{U}</span>，<span class="tex-math">x \neq y</span>， <span class="tex-math tex-display">\frac{|D^\alpha u(x) - D^\alpha u(y)|}{|x-y|^\gamma}
  \le \limsup_{n\to\infty} \frac{|D^\alpha u_n(x) - D^\alpha u_n(y)|}{|x-y|^\gamma}
  \le \limsup_{n\to\infty} [D^\alpha u_n]_{C^{0,\gamma}(\bar{U})} &lt; +\infty
  \quad \text{（柯西列必有界）。}</span> <span class="tex-math">\square</span></p>
</div>

### 习题 5.2

<div class="exam-body" v-pre>
<p><span class="tex-math">0 &lt; \beta &lt; \gamma \le 1</span> 时，证明： <span class="tex-math tex-display">\|u\|_{C^{0,\gamma}(\bar{U})} \le \|u\|_{C^{0,\beta}(\bar{U})}^{\frac{1-\gamma}{1-\beta}} \|u\|_{C^{0,1}(\bar{U})}^{\frac{\gamma-\beta}{1-\beta}}.</span></p>
<p><strong>证明：</strong> <span class="tex-math tex-display">\begin{align*}
  \|u\|_{C^{0,\gamma}(\bar{U})}
  &amp;= \|u\|_{C(\bar{U})} + \sup_{\substack{x \neq y \\ x,y \in \bar{U}}} \frac{|u(x) - u(y)|}{|x-y|^\gamma} \\
  &amp;\le \|u\|_{C(\bar{U})}^{\frac{1-\gamma}{1-\beta}} \|u\|_{C(\bar{U})}^{\frac{\gamma-\beta}{1-\beta}}
       + \sup_{\substack{x \neq y \\ x,y \in \bar{U}}} \frac{|u(x) - u(y)|^{\frac{1-\gamma}{1-\beta}}}{|x-y|^{\beta \cdot \frac{1-\gamma}{1-\beta}}}
         \cdot \sup_{\substack{x \neq y \\ x,y \in \bar{U}}} \frac{|u(x) - u(y)|^{\frac{\gamma-\beta}{1-\beta}}}{|x-y|^{1 \cdot \frac{\gamma-\beta}{1-\beta}}} \\
  &amp;\overset{\text{离散 H\"older}}{\le}
       \left(\|u\|_{C(\bar{U})} + \sup_{\substack{x \neq y \\ x,y \in \bar{U}}} \frac{|u(x) - u(y)|}{|x-y|^\beta}\right)^{\frac{1-\gamma}{1-\beta}} \\
  &amp;\qquad\quad \cdot \left(\|u\|_{C(\bar{U})} + \sup_{\substack{x \neq y \\ x,y \in \bar{U}}} \frac{|u(x) - u(y)|}{|x-y|}\right)^{\frac{\gamma-\beta}{1-\beta}} \\
  &amp;= \|u\|_{C^{0,\beta}(\bar{U})}^{\frac{1-\gamma}{1-\beta}} \|u\|_{C^{0,1}(\bar{U})}^{\frac{\gamma-\beta}{1-\beta}}.
\end{align*}</span> <span class="tex-math">\square</span></p>
</div>

### 习题 5.3

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">U = (-1,1) \times (-1,1) \subset \mathbb{R}^2</span>，令</p>
<div class="minipage">
<p><span class="tex-math tex-display">u(x) = \begin{cases}
    1 - x_1, &amp; x_1 &gt; 0,\ |x_2| &lt; x_1 \quad (\to D_1), \\
    1 + x_1, &amp; x_1 &lt; 0,\ |x_2| &lt; -x_1 \quad (\to D_2), \\
    1 - x_2, &amp; x_2 &gt; 0,\ |x_1| &lt; x_2 \quad (\to D_3), \\
    1 + x_2, &amp; x_2 &lt; 0,\ |x_1| &lt; -x_2 \quad (\to D_4).
  \end{cases}</span></p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/evans-5-exercises-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>问哪些 <span class="tex-math">p \in [1, +\infty]</span>，使 <span class="tex-math">u \in W^{1,p}(U)</span>？</p>
<p><strong>证明：</strong> <span class="tex-math">u \in L^p(U)</span> 为显见，<span class="tex-math">\forall 1 \le p \le +\infty</span>。下面先求 <span class="tex-math">u</span> 的弱导数。</p>
<p><strong>Claim:</strong> 向量值函数 <span class="tex-math tex-display">v = \begin{cases}
    (-1, 0), &amp; \text{in } D_1, \\
    (1, 0),  &amp; \text{in } D_2, \\
    (0, -1), &amp; \text{in } D_3, \\
    (0, 1),  &amp; \text{in } D_4,
  \end{cases}</span> 是 <span class="tex-math">u</span> 的一阶弱导数 <span class="tex-math">Du</span>。</p>
<p><strong>Check:</strong> <span class="tex-math">\forall \varphi \in C_c^\infty(U)</span>， <span class="tex-math tex-display">\begin{align*}
  \int_U v \cdot \varphi \,\mathrm{d}x
  &amp;= \sum_{i=1}^4 \int_{D_i} v \cdot \varphi \,\mathrm{d}x \\
  &amp;\xlongequal{\text{分解}} \int_{D_1} (-1,0)\varphi \,\mathrm{d}x + \int_{D_2} (1,0)\varphi \,\mathrm{d}x
                             + \int_{D_3} (0,-1)\varphi \,\mathrm{d}x + \int_{D_4} (0,1)\varphi \,\mathrm{d}x \\
  &amp;= \sum_{i=1}^4 \int_{D_i} \underbrace{\nabla u}_{\text{强导数}} \varphi \,\mathrm{d}x \\
  &amp;\xlongequal{\text{分部积分}} -\sum_{i=1}^4 \int_{D_i} u \nabla\varphi \,\mathrm{d}x
       + \underbrace{\sum_{i=1}^4 \int_{\partial D_i} u \varphi \bm{n}_i \,\mathrm{d}S}_{=\,0}
       \qquad \bigl(\partial D_i \text{ 在 } U \text{ 内部抵消，}\varphi|_{\partial U} = 0\bigr) \\
  &amp;= -\int_U u \cdot \nabla\varphi \,\mathrm{d}x.
\end{align*}</span> 从而 <span class="tex-math">v</span> 的确是 <span class="tex-math">u</span> 的一阶弱导数。由 <span class="tex-math">v \in L^p(U)</span>（<span class="tex-math">\forall 1 \le p \le +\infty</span>）知，<span class="tex-math">u \in W^{1,p}(U)</span>，<span class="tex-math">\forall 1 \le p \le +\infty</span>。 <span class="tex-math">\square</span></p>
</div>

### 习题 5.4

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n = 1</span>，<span class="tex-math">u \in W^{1,p}(0,1)</span>，<span class="tex-math">1 \le p &lt; +\infty</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">u</span> a.e. 等于一个绝对连续函数 <span class="tex-math">u^* \in L^p(0,1)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">1 &lt; p &lt; \infty</span> 时，证明 <span class="tex-math tex-display">|u(x) - u(y)| \le |x-y|^{1-\frac{1}{p}} \left(\int_0^1 |u'|^p \,\mathrm{d}t\right)^{\frac{1}{p}}.</span></p>
</dd>
</dl>
<p><span><span style="color: red"><strong>原注：</strong>注意：Cantor–Lebesgue 函数没有弱导数。事实上如果该函数存在弱导数，可以通过定义证明弱导数必须 a.e. <span class="tex-math">= 0</span>。之后用下面的引理得出 <span class="tex-math">f(x) = \text{const}</span> a.e.（这里是指 <span class="tex-math">f</span> a.e. 等于同一个常数）。因此 Cantor–Lebesgue 函数不能成为推翻结论的反例。</span></span></p>
<p><strong>证明：</strong>(1) 先证如下引理：</p>
<p><strong>Lemma</strong>（周民强解题指南 P256）：设 <span class="tex-math">f \in L^1[a,b]</span>，若 <span class="tex-math">\forall \varphi \in C_c^1(a,b)</span> 均有 <span class="tex-math">\int_a^b f(x)\varphi'(x)\,\mathrm{d}x = 0</span>，则 <span class="tex-math">f(x) = C</span> a.e.。</p>
<p><em>Proof:</em> 设 <span class="tex-math">g</span> 是任一紧支于 <span class="tex-math">(a,b)</span> 的连续函数，<span class="tex-math">h</span> 亦是紧支于 <span class="tex-math">(a,b)</span> 的连续函数且满足 <span class="tex-math">\int_a^b h(x)\,\mathrm{d}x = 1</span>。令 <span class="tex-math tex-display">\varphi(x) = \int_a^x g(t)\,\mathrm{d}t - \int_a^x h(t)\,\mathrm{d}t \cdot \int_a^b g(t)\,\mathrm{d}t, \qquad x \in [a,b].</span> 则 <span class="tex-math">\varphi \in C_c^1(a,b)</span>，且 <span class="tex-math tex-display">\varphi'(x) = g(x) - h(x) \int_a^b g(t)\,\mathrm{d}t, \qquad \forall x \in [a,b].</span> 从而 <span class="tex-math tex-display">\begin{align*}
  0 &amp;= \int_a^b f(x)\varphi'(x)\,\mathrm{d}x \\
    &amp;= \int_a^b f(x)\left(g(x) - \int_a^b g(t)\,\mathrm{d}t \cdot h(x)\right)\,\mathrm{d}x \\
    &amp;= \int_a^b f(x)g(x)\,\mathrm{d}x - \int_a^b f(x)h(x)\,\mathrm{d}x \cdot \int_a^b g(x)\,\mathrm{d}x \\
    &amp;= \int_a^b \left(f(x) - \int_a^b f(t)h(t)\,\mathrm{d}t\right) g(x)\,\mathrm{d}x.
\end{align*}</span> 于是 <span class="tex-math">f(x) - \int_a^b f(t)h(t)\,\mathrm{d}t = 0</span> a.e. <span class="tex-math">\implies f(x) = C</span> a.e.。</p>
<p><strong>注：</strong>这里用到了：设 <span class="tex-math">f \in L^1(\mathbb{R}^d)</span>，若 <span class="tex-math">\forall \varphi \in C_c(a,b)</span> 有 <span class="tex-math">\int f\varphi = 0</span>，则 <span class="tex-math">f = 0</span> a.e.。该命题可由反证法得出：否则设存在有界集 <span class="tex-math">E</span> 满足 <span class="tex-math">m(E) &gt; 0</span> 且 <span class="tex-math">f(x) &gt; 0</span> in <span class="tex-math">E</span>。则 <span class="tex-math">\exists</span> 紧支连续函数列 <span class="tex-math">\{\varphi_k\}</span>，满足 <span class="tex-math tex-display">\begin{cases}
    \|\varphi_k - \chi_E\|_{L^1} \to 0, \\
    |\varphi_k| \le 1, \quad \varphi_k \to \chi_E \text{ a.e. in } E.
  \end{cases}</span> 由 <span class="tex-math">|f\varphi_k| \le |f|</span>（<span class="tex-math">\forall x \in E</span>），得 <span class="tex-math tex-display">0 &lt; \int_E f(x)\,\mathrm{d}x = \int_{\mathbb{R}^d} f(x)\chi_E(x)\,\mathrm{d}x \xlongequal{\text{DCT}} \lim_{k\to\infty} \int_{\mathbb{R}^d} f(x)\varphi_k(x)\,\mathrm{d}x = 0,</span> 矛盾。引理证毕！#</p>
<p>回到原题。令 <span class="tex-math">u^*(x) = \int_0^x u'(t)\,\mathrm{d}t</span>，其中 <span class="tex-math">u'</span> 为 <span class="tex-math">u</span> 的弱导数，则 <span class="tex-math">u^*</span> 绝对连续。下证 <span class="tex-math">u = u^* + \text{const}</span> a.e.。</p>
<p><span class="tex-math">\forall \varphi \in C_c^\infty(0,1)</span>，则 <span class="tex-math">\varphi \in C_c^1(0,1)</span>，有 <span class="tex-math tex-display">\begin{align*}
  \int_0^1 (u^* - u)\varphi' \,\mathrm{d}x
  &amp;= \int_0^1 \int_0^x u'(t)\,\mathrm{d}t \cdot \varphi'(x)\,\mathrm{d}x - \int_0^1 u\varphi'\,\mathrm{d}x \\
  &amp;= \int_0^1 \int_0^t \varphi'(x)\,\mathrm{d}x \cdot u'(t)\,\mathrm{d}t + \int_0^1 u'(x)\varphi(x)\,\mathrm{d}x
  \text{\textcolor{#c00}{（原注：上式第一项重积分中，第二个积分的范围应是 $t$ 到 $1$。）}}
  &amp;= \int_0^1 \bigl(\underbrace{\varphi(1)}_{=\,0} - \varphi(t)\bigr) u'(t)\,\mathrm{d}t + \int_0^1 u'(x)\varphi(x)\,\mathrm{d}x \\
  &amp;= 0.
\end{align*}</span> 再由引理即得。</p>
<p>(2) 由 <span class="tex-math">u</span> a.e. <span class="tex-math">=</span> 绝对连续函数知，对 a.e. <span class="tex-math">x, y \in [0,1]</span>（不妨设 <span class="tex-math">x \le y</span>）， <span class="tex-math tex-display">|u(x) - u(y)| = \left|\int_0^1 \chi_{\{x\le t\le y\}}(t)\, u'(t)\,\mathrm{d}t\right|
  \overset{\text{H\"older}}{\le} |x-y|^{\frac{1}{p'}} \left(\int_x^y |u'|^p \,\mathrm{d}t\right)^{\frac{1}{p}},
  \qquad \frac{1}{p} + \frac{1}{p'} = 1.</span> <span><span style="color: red">（原注：上式右端这里应该是 <span class="tex-math">0</span> 到 <span class="tex-math">1</span> 的积分。）</span></span> <span class="tex-math">\square</span></p>
</div>

### 习题 5.5

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">U</span> 有界，<span class="tex-math">U, V</span> 开，<span class="tex-math">V \Subset U</span>。证明：<span class="tex-math">\exists \zeta \in C^\infty(U)</span>，s.t. <span class="tex-math tex-display">\zeta \begin{cases}
    \equiv 1 &amp; \text{on } V, \\
    = 0      &amp; \text{near } \partial U.
  \end{cases}</span></p>
<p><strong>证明：</strong> 取开集 <span class="tex-math">W</span>，使 <span class="tex-math">V \Subset W \Subset U</span>。令 <span class="tex-math tex-display">\zeta(x) = (\chi_W * \eta_\varepsilon)(x), \qquad 0 &lt; \varepsilon&lt; \frac{1}{2}\min\bigl\{\operatorname{dist}(\partial V, \partial W),\, \operatorname{dist}(\partial W, \partial U)\bigr\}.</span> 则在 <span class="tex-math">V</span> 上， <span class="tex-math tex-display">\zeta(x) = \int_{\mathbb{R}^n} \chi_W(y)\eta_\varepsilon(x-y)\,\mathrm{d}y = \int_{B(0,\varepsilon)} \eta_\varepsilon(y)\chi_W(x-y)\,\mathrm{d}y.</span> 当 <span class="tex-math">x \in V</span> 时，<span class="tex-math">\forall y \in B(0,\varepsilon)</span>， <span class="tex-math tex-display">|x-y| \le |x| + |y| \le |x| + \frac{1}{2}\operatorname{dist}(\partial V, \partial W)
  \implies x-y \in W
  \implies \chi_W(x-y) = 1
  \implies \zeta(x) = 1 \quad (\forall x \in V).</span> 同理，令 <span class="tex-math">U_\varepsilon= \bigl\{x \in U \mid \operatorname{dist}(x, \partial U) &lt; \frac{\varepsilon}{3}\bigr\}</span>，可证 <span class="tex-math">\zeta(x) = 0</span> in <span class="tex-math">U_\varepsilon</span> <span class="tex-math">\implies \zeta = 0</span> near <span class="tex-math">\partial U</span>。而 <span class="tex-math">\zeta \in C^\infty</span> 由 mollifier 性质易得。 <span class="tex-math">\square</span></p>
</div>

### 习题 5.6

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">U</span> 有界，<span class="tex-math">\{V_i\}_{i=1}^N</span> 是 <span class="tex-math">\mathbb{R}^n</span> 中的开集，<span class="tex-math">U \Subset \bigcup_{i=1}^N V_i</span>。证明：存在 <span class="tex-math">C^\infty</span> 函数 <span class="tex-math">\{\zeta_i\}_{i=1}^N</span>，s.t. <span class="tex-math tex-display">\begin{cases}
    0 \le \zeta_i \le 1, \\
    \operatorname{Spt} \zeta_i \subset V_i, &amp; 1 \le i \le N, \\
    \sum_{i=1}^N \zeta_i = 1 &amp; \text{in } U.
  \end{cases}</span></p>
<p><strong>证明：</strong> 对 <span class="tex-math">\bar{U} \subset \bigcup_{i=1}^N V_i</span>，由 <span class="tex-math">\forall x \in \bar{U}</span>，存在以 <span class="tex-math">x</span> 为中心的闭球 <span class="tex-math">B(x) \subseteq V_i</span>（for some <span class="tex-math">i</span>）。因 <span class="tex-math">\bar{U}</span> 紧，<span class="tex-math">\bar{U} \subseteq \bigcup_{x \in \bar{U}} B^\circ(x)</span>，故存在有限子覆盖 <span class="tex-math">\bigcup_{j=1}^M B^\circ(x_j)</span>。对任何 <span class="tex-math">i \in \{1,2,\dots,N\}</span>，令 <span class="tex-math tex-display">U_i = \bigcup_{\{j : B(x_j) \subseteq V_i\}} B^\circ(x_j),</span> 则 <span class="tex-math">\bar{U} \subset \bigcup_{i=1}^N U_i</span>（且 <span class="tex-math">U_i \Subset V_i</span>）。由上一题，<span class="tex-math">\exists \varphi_i \in C^\infty</span>，满足 <span class="tex-math">0 \le \varphi_i \le 1</span>，<span class="tex-math">\varphi_i = 1</span> in <span class="tex-math">U_i</span>，<span class="tex-math">\operatorname{Spt} \varphi_i \subseteq V_i</span>。</p>
<p>令 <span class="tex-math tex-display">\eta_1 = \varphi_1, \quad \eta_2 = \varphi_2(1 - \varphi_1), \quad \dots, \quad \eta_N = \varphi_N(1 - \varphi_1)\cdots(1 - \varphi_{N-1}).</span> 则 <span class="tex-math">\operatorname{Spt} \eta_i \subset V_i</span>，且 <span class="tex-math tex-display">\eta_1 + \dots + \eta_N = 1 - \prod_{i=1}^N (1 - \varphi_i).</span> 因 <span class="tex-math">\forall x \in \bar{U}</span>，总有一个 <span class="tex-math">\varphi_i</span> 是 <span class="tex-math">1</span>，故 <span class="tex-math">\eta_1 + \dots + \eta_N = 1</span>。 <span class="tex-math">\square</span></p>
</div>

### 习题 5.7

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">U</span> 有界，且存在 <span class="tex-math">C^\infty</span> 向量场 <span class="tex-math">\vec{\alpha}</span>，使 <span class="tex-math">\vec{\alpha} \cdot \vec{\nu} \ge 1</span> along <span class="tex-math">\partial U</span>（<span class="tex-math">\vec{\nu}</span> 为 <span class="tex-math">\partial U</span> 单位外法向）。设 <span class="tex-math">1 \le p &lt; +\infty</span>，请对 <span class="tex-math">\int_{\partial U} (\vec{\alpha} \cdot \vec{\nu}) |u|^p \,\mathrm{d}S</span> 用 Gauss–Green 公式证明：<span class="tex-math">\forall u \in C^1(\bar{U})</span>， <span class="tex-math tex-display">\int_{\partial U} |u|^p \,\mathrm{d}S \le C \int_U \bigl(|Du|^p + |u|^p\bigr)\,\mathrm{d}x.</span></p>
<p><strong>证明：</strong> <span class="tex-math tex-display">\begin{align*}
  \int_{\partial U} |u|^p \,\mathrm{d}S
  &amp;\le \int_{\partial U} (|u|^p \vec{\alpha}) \cdot \vec{\nu} \,\mathrm{d}S
   \xlongequal{\text{Gauss--Green}} \int_U \operatorname{div}(|u|^p \vec{\alpha})\,\mathrm{d}x \\
  &amp;= \sum_{i=1}^n \int_U \partial_i(|u|^p \alpha_i)\,\mathrm{d}x
   \qquad \bigl(\vec{\alpha} = (\alpha_1, \dots, \alpha_n)\bigr) \\
  &amp;= \sum_{i=1}^n \int_U \partial_i |u|^p \cdot \alpha_i \,\mathrm{d}x + \sum_{i=1}^n \int_U |u|^p \partial_i \alpha_i \,\mathrm{d}x \\
  &amp;\le C \sum_{i=1}^n \int_U \bigl|\partial_i |u|^p\bigr| \,\mathrm{d}x + C \int_U |u|^p \,\mathrm{d}x
   \qquad \bigl(\vec{\alpha} \in C^\infty,\ \bar{U} \text{ 紧，故 } \vec{\alpha},\, \partial_i \alpha_i \text{ 一致有界}\bigr) \\
  &amp;\le C \sum_{i=1}^n \int_U p |u|^{p-1} |\partial_i u|\,\mathrm{d}x + C \int_U |u|^p \,\mathrm{d}x \\
  &amp;\le C \left(\int_U |u|^p \,\mathrm{d}x + \int_U |u|^{p-1} |Du|\,\mathrm{d}x\right) \\
  &amp;\overset{\text{Young 不等式}}{\le} C \int_U \bigl(|u|^p + |Du|^p\bigr)\,\mathrm{d}x.
\end{align*}</span> <span class="tex-math">\square</span></p>
</div>

### 习题 5.8

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">U</span> 有界，<span class="tex-math">\partial U \in C^1</span>。证明：不存在有界线性算子 <span class="tex-math">T: L^p(U) \to L^p(\partial U)</span>，使 <span class="tex-math">Tu = u|_{\partial U}</span>，<span class="tex-math">\forall u \in C(\bar{U}) \cap L^p(U)</span>。</p>
<p><strong>证明：</strong> 反设存在这样的 <span class="tex-math">T</span>，则取 <span class="tex-math tex-display">u_m(x) = \max\bigl\{0,\, 1 - m\operatorname{dist}(x, \partial U)\bigr\}.</span> 则 <span class="tex-math">Tu_m \equiv 1</span> on <span class="tex-math">\partial U</span>，且 <span class="tex-math tex-display">\|Tu_m\|_{L^p(\partial U)}^p = \int_{\partial U} 1 \,\mathrm{d}\mathcal{H}^{n-1}
  = \underbrace{\mathcal{H}^{n-1}(\partial U)}_{\partial U \text{ 的 } n-1 \text{ 维 Hausdorff 测度（Lebesgue）}} &gt; 0.</span> 但 <span class="tex-math">\|u_m\|_{L^p(U)} \to 0</span> as <span class="tex-math">m \to \infty</span>。</p>
<p><strong>Check:</strong> <span class="tex-math tex-display">\int_U |u_m|^p \,\mathrm{d}x \xrightarrow[\text{DCT}]{u_m \to 0 \text{ as } m \to \infty \text{ in } U,\ |u_m| \le 1 \text{ in } L^p(U)} 0.</span> 故 <span class="tex-math tex-display">\|T\| \ge \limsup_{m\to\infty} \frac{\|Tu_m\|_{L^p(\partial U)}}{\|u_m\|_{L^p(U)}}
  = \limsup_{m\to\infty} \frac{\bigl(\mathcal{H}^{n-1}(\partial U)\bigr)^{\frac{1}{p}}}{\|u_m\|_{L^p(U)}} = +\infty,</span> 与 <span class="tex-math">T</span> 有界矛盾！ <span class="tex-math">\square</span></p>
</div>

### 习题 5.9

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>分部积分证明：<span class="tex-math">\|Du\|_{L^2} \le C \|u\|_{L^2}^{1/2} \|D^2 u\|_{L^2}^{1/2}</span>，<span class="tex-math">\forall u \in C_c^\infty(U)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">U</span> 有界，<span class="tex-math">\partial U \in C^\infty</span>，证明上述不等式对 <span class="tex-math">u \in H_0^1(U) \cap H^2(U)</span> 成立。</p>
</dd>
</dl>
<p><strong>证明：</strong> (1) <span class="tex-math">u \in C_c^\infty(U)</span>，则 <span class="tex-math tex-display">\begin{align*}
  \|Du\|_{L^2}^2 &amp;= \int_U |Du|^2 \,\mathrm{d}x = \sum_{i=1}^n \int_U (\partial_i u)^2 \,\mathrm{d}x \\
  &amp;\xlongequal[\substack{u|_{\partial U}=0}]{\text{分部积分}} -\sum_{i=1}^n \int_U u \cdot \partial_{ii} u \,\mathrm{d}x \\
  &amp;= -\int_U u \cdot \Delta u \,\mathrm{d}x \le \int_U |u| \cdot |\Delta u|\,\mathrm{d}x \\
  &amp;\le C \int_U |u| \cdot |D^2 u|\,\mathrm{d}x \\
  &amp;\le C \|u\|_{L^2} \|D^2 u\|_{L^2}.
\end{align*}</span> 两边开方即得。</p>
<p>(2) <span class="tex-math">\forall u \in H_0^1(U) \cap H^2(U)</span>，存在函数列 <span class="tex-math tex-display">\{v_k\} \subset C_c^\infty(U), \quad v_k \to u \text{ in } H_0^1(U); \qquad
  \{w_k\} \subset C^\infty(U), \quad w_k \to u \text{ in } H^2(U).</span> 则 <span class="tex-math tex-display">\begin{align*}
  \int_U Dv_k \cdot Dw_k \,\mathrm{d}x
  &amp;= \sum_{i=1}^n \int_U \partial_i v_k \cdot \partial_i w_k \,\mathrm{d}x \\
  &amp;\xlongequal{\text{分部积分}} -\sum_{i=1}^n \int_U v_k \partial_{ii} w_k \,\mathrm{d}x \\
  &amp;= -\int_U v_k \Delta w_k \,\mathrm{d}x \le C \int_U |v_k| |D^2 w_k|\,\mathrm{d}x \\
  &amp;\le C \|v_k\|_2 \|D^2 w_k\|_2. \tag{$*$}
\end{align*}</span></p>
<p>再由 <span class="tex-math">\|v_k\|_2 \to \|u\|_2</span>，<span class="tex-math">\|D^2 w_k\|_2 \to \|D^2 u\|_2</span>，故 <span class="tex-math">\|v_k\|_2 \cdot \|D^2 w_k\|_2 \to \|u\|_2 \|D^2 u\|_2</span>。而 <span class="tex-math tex-display">\begin{align*}
  &amp;\left|\int_U Du \cdot Du \,\mathrm{d}x - \int_U Dv_k \cdot Dw_k \,\mathrm{d}x\right| \\
  &amp;\qquad = \left|\int_U Du \cdot (Du - Dw_k)\,\mathrm{d}x + \int_U Dw_k \cdot (Du - Dv_k)\,\mathrm{d}x\right| \\
  &amp;\qquad \le \|Du\|_2 \|Du - Dw_k\|_2
       + \underbrace{\|Dw_k\|_2}_{\mathclap{\substack{\text{一致有界}\\\text{（因 } \{Dw_k\} \text{ 为 } L^2 \text{ 中柯西列）}}}} \|Du - Dv_k\|_2 \\
  &amp;\qquad \to 0 \qquad \text{as } k \to \infty.
\end{align*}</span> 于是，<span class="tex-math">(*)</span> 两边令 <span class="tex-math">k \to \infty</span> 即可。 <span class="tex-math">\square</span></p>
</div>

### 习题 5.10

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\forall u \in C_c^\infty(U)</span>，<span class="tex-math">2 \le p &lt; \infty</span>，证明 <span class="tex-math">\|Du\|_p \le C \|u\|_p^{1/2} \|D^2 u\|_p^{1/2}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\forall u \in C_c^\infty(U)</span>，<span class="tex-math">1 \le p &lt; \infty</span>，证明 <span class="tex-math">\|Du\|_{2p} \le C \|u\|_\infty^{1/2} \|D^2 u\|_p^{1/2}</span>。</p>
</dd>
</dl>
<p><strong>证明：</strong> (1) <span class="tex-math tex-display">\begin{align*}
  \|Du\|_p^p
  &amp;= \int_U |Du|^p \,\mathrm{d}x = \int_U |Du|^{p-2} \cdot |Du|^2 \,\mathrm{d}x
   = \sum_{i=1}^n \int_U \partial_i u \bigl(\partial_i u\, |Du|^{p-2}\bigr)\,\mathrm{d}x \\
  &amp;\overset{\text{分部积分}}{=} -\sum_{i=1}^n \int_U u\, \partial_i \bigl(\partial_i u \cdot |Du|^{p-2}\bigr)\,\mathrm{d}x
   \qquad \bigl(u \in C_c^\infty(U),\ u|_{\partial U} = 0\bigr) \\
  &amp;= \underbrace{-\int_U u \cdot \Delta u \cdot |Du|^{p-2}\,\mathrm{d}x}_{I_1}
     \underbrace{-\sum_{i=1}^n \int_U u\, \partial_i u \cdot \partial_i |Du|^{p-2}\,\mathrm{d}x}_{I_2}.
\end{align*}</span> 对 <span class="tex-math">I_1</span>，有 <span class="tex-math tex-display">\begin{align*}
  I_1 &amp;= -\int_U u \cdot \Delta u \cdot |Du|^{p-2}\,\mathrm{d}x \\
      &amp;\le C \int_U |u| \cdot |D^2 u| \cdot |Du|^{p-2}\,\mathrm{d}x \\
      &amp;\overset{\text{三元 H\"older}}{\le} C \|u\|_p \|D^2 u\|_p \left(\int_U |Du|^{(p-2)\cdot\frac{p}{p-2}}\,\mathrm{d}x\right)^{\frac{p-2}{p}}
       \qquad \left(\frac{1}{p} + \frac{1}{p} + \frac{p-2}{p} = 1\right) \\
      &amp;= C \|u\|_p \|D^2 u\|_p \cdot \|Du\|_p^{p-2}.
\end{align*}</span> 对 <span class="tex-math">I_2</span>，有 <span class="tex-math tex-display">\begin{align*}
  I_2 &amp;= -\sum_{i=1}^n \int_U u \cdot \partial_i u \cdot \partial_i |Du|^{p-2}\,\mathrm{d}x \\
      &amp;= -\sum_{i=1}^n \int_U u \cdot \partial_i u \cdot \partial_i \left(\sum_{j=1}^n (\partial_j u)^2\right)^{\frac{p-2}{2}}\,\mathrm{d}x \\
      &amp;= -\sum_{i=1}^n \int_U u \cdot \partial_i u \cdot (p-2) \sum_{j=1}^n \partial_i \partial_j u \cdot \partial_j u\, |Du|^{p-4}\,\mathrm{d}x \\
      &amp;= -(p-2) \int_U u \cdot |Du|^{p-4} \sum_{i,j=1}^n \partial_i u (\partial_i \partial_j u) \partial_j u \,\mathrm{d}x.
\end{align*}</span></p>
<p><span class="tex-math tex-display">\begin{align*}
  &amp;\le C \int_U |u| \cdot |Du|^{p-4}
       \left|(\partial_1 u, \dots, \partial_n u) \cdot
       \begin{pmatrix}
         \partial_{11} u &amp; \cdots &amp; \partial_{1n} u \\
         \vdots &amp; &amp; \vdots \\
         \partial_{n1} u &amp; \cdots &amp; \partial_{nn} u
       \end{pmatrix}
       \begin{pmatrix}
         \partial_1 u \\
         \vdots \\
         \partial_n u
       \end{pmatrix}\right| \,\mathrm{d}x \\
  &amp;\le C \int_U |u| \cdot |Du|^{p-4}\, |Du| \cdot |D^2 u| \cdot |Du| \,\mathrm{d}x \\
  &amp;= C \int_U |u| \cdot |Du|^{p-2} \cdot |D^2 u| \,\mathrm{d}x \\
  &amp;\overset{\text{三元 H\"older}}{\le} C \|u\|_p \|Du\|_p^{p-2} \|D^2 u\|_p
   \qquad \bigl(\text{同 } I_1\bigr).
\end{align*}</span> 因此， <span class="tex-math tex-display">\begin{align*}
  \int_U |Du|^p \,\mathrm{d}x
  &amp;\le C \int_U |u| \cdot |Du|^{p-2} |D^2 u| \,\mathrm{d}x \\
  &amp;\le C \|u\|_p \|Du\|_p^{p-2} \|D^2 u\|_p.
\end{align*}</span> 两边开 <span class="tex-math">2</span> 次方即可。</p>
<p>(2) 同 (1) 有 <span class="tex-math tex-display">\begin{align*}
  \|Du\|_{L^{2p}}^{2p}
  &amp;\le C \int_U |u| \cdot |Du|^{2p-2} |D^2 u| \,\mathrm{d}x \\
  &amp;\le C \|u\|_\infty \int_U |Du|^{2p-2} |D^2 u| \,\mathrm{d}x \\
  &amp;\overset{\text{H\"older}}{\le} C \|u\|_\infty \|Du\|_{2p}^{2p-2} \|D^2 u\|_{L^p}.
\end{align*}</span> 开平方即可。 <span class="tex-math">\square</span></p>
</div>

### 习题 5.11

<div class="exam-body" v-pre>
<p><span class="tex-math">U</span> 连通，<span class="tex-math">u \in W^{1,p}(U)</span>，<span class="tex-math">Du = 0</span> a.e. in <span class="tex-math">U</span>，则 <span class="tex-math">u = \text{const}</span> a.e. in <span class="tex-math">U</span>。</p>
<p><strong>证明：</strong> 此题不能用 Poincaré 不等式 <span class="tex-math">\|u - (u)_U\|_p \le C\|Du\|_p</span>，因为该题结论被用于证明 Poincaré 不等式。</p>
<p>令 <span class="tex-math">u^\varepsilon= \eta^\varepsilon* u</span>，<span class="tex-math">V \Subset U</span>。则 <span class="tex-math">\varepsilon</span> 充分小时， <span class="tex-math tex-display">Du^\varepsilon= \eta^\varepsilon* Du = (Du)^\varepsilon\qquad \text{in } V.</span> <span class="tex-math">u^\varepsilon\in C^\infty(V) \implies \exists</span> 常数 <span class="tex-math">C_\varepsilon</span>，s.t. <span class="tex-math">u^\varepsilon= C_\varepsilon</span> in <span class="tex-math">V</span>。而 <span class="tex-math tex-display">\|u^\varepsilon\|_{L^p} = \|\eta^\varepsilon* u\|_{L^p} \le \|\eta^\varepsilon\|_{L^1} \|u\|_{L^p} = \|u\|_{L^p} &lt; \infty
  \qquad \text{uniformly on } \varepsilon,</span> <span class="tex-math">\implies \{C_\varepsilon\}_{\varepsilon&gt;0}</span> 一致有界，故有收敛子列 <span class="tex-math">C_{\varepsilon_i} \to C \in \mathbb{R}</span>。</p>
<p>因 <span class="tex-math">C \in L^p</span>，由控制收敛定理易有 <span class="tex-math tex-display">\|u^{\varepsilon_i} - C\|_{L^p} \to 0 \qquad \text{as } i \to \infty.</span> 又 <span class="tex-math">\|u^{\varepsilon_i} - u\|_{L^p} \to 0</span> as <span class="tex-math">i \to \infty</span>，<span class="tex-math">\therefore u = C</span> a.e. in any <span class="tex-math">V \Subset U</span>。故 <span class="tex-math">u = C</span> a.e. in <span class="tex-math">U</span>。 <span class="tex-math">\square</span></p>
</div>

### 习题 5.12

<div class="exam-body" v-pre>
<p>举例说明，若 <span class="tex-math">\|D^h u\|_{L^1(V)} \le C</span>，<span class="tex-math">\forall 0 &lt; |h| &lt; \frac{1}{2}\operatorname{dist}(V, \partial U)</span>，则并不能推出 <span class="tex-math">u \in W^{1,1}(V)</span>。</p>
<p><strong>证明：</strong> 令 <span class="tex-math">U = (-0.001, 1.001)^n</span>，<span class="tex-math">V = (0, 1)^n</span>， <span class="tex-math tex-display">u(x) = \begin{cases}
    1, &amp; 0 &lt; x_1 &lt; \dfrac{1}{2}, \\[4pt]
    0, &amp; \text{否则}.
  \end{cases}</span> <span class="tex-math">u(x) \in L^\infty(V)</span>，且 <span class="tex-math tex-display">\begin{align*}
  \|D^h u\|_{L^1(V)}
  &amp;= \int_V \underbrace{|D^h u|}_{\le\,\frac{1}{h}} \,\mathrm{d}x
   \le \int_{\frac{1}{2}-h}^{\frac{1}{2}} \int_0^1 \cdots \int_0^1 \left|\frac{1}{h}\right| \,\mathrm{d}x_n \cdots \,\mathrm{d}x_1 \\
  &amp;= 1.
\end{align*}</span> 但 <span class="tex-math">u \notin W^{1,1}(V)</span>。否则，设 <span class="tex-math">\partial_{x_1} u</span> 为 <span class="tex-math">u</span> 的 <span class="tex-math">x_1</span> 方向弱偏导，且 <span class="tex-math">\partial_{x_1} u \in L^1(V)</span>。<span class="tex-math">\forall \varphi \in C_c^\infty(V)</span>， <span class="tex-math tex-display">\begin{align*}
  0 &amp;= \int_V \partial_{x_1} u\, \varphi \,\mathrm{d}x
     \qquad \bigl(\text{因 } \partial_{x_1} u = 0 \text{ a.e.（因 } u \text{ 只取 } 0,1 \text{ 值）}\bigr) \\
    &amp;= -\int_V u \cdot \partial_{x_1}\varphi \,\mathrm{d}x
     = -\int_{V \cap \{x_1 &gt; \frac{1}{2}\}} \partial_{x_1}\varphi \,\mathrm{d}x.
\end{align*}</span> 这不可能。 <span class="tex-math">\square</span></p>
</div>

### 习题 5.13

<div class="exam-body" v-pre>
<p>找一个 <span class="tex-math">U \subset \mathbb{R}^n</span> 开，<span class="tex-math">u \in W^{1,\infty}(U)</span> 但 <span class="tex-math">u</span> 不是 <span class="tex-math">U</span> 上的 Lipschitz 连续函数。</p>
<p><strong>证明：</strong> 令 <span class="tex-math">U = B^\circ(0,1) - \bigl\{(x,y) \in B^\circ(0,1) \mid x \ge 0,\ y = 0\bigr\}</span>，</p>
<div class="minipage">
<p><span class="tex-math tex-display">u(x) = (\max\{0, x\})^2 \cdot \max\{\operatorname{sgn}y, 0\}.</span> 则 <span class="tex-math">u(x)</span> 在 <span class="tex-math">U</span> 中可微， <span class="tex-math tex-display">\begin{align*}
  \partial_{x_1} u(x) &amp;= 2\max\{\operatorname{sgn}y, 0\} \max\{0, x\}, \\
  \partial_{x_2} u(x) &amp;= 0,
\end{align*}</span> <span class="tex-math">\implies u \in W^{1,\infty}(U)</span>。</p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/evans-5-exercises-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p>但 <span class="tex-math">u</span> 并不 Lip。因 <span class="tex-math">\forall \varepsilon&gt; 0</span>，<span class="tex-math">u\bigl(\frac{1}{2}, \varepsilon\bigr) - u\bigl(\frac{1}{2}, -\varepsilon\bigr) = \frac{1}{2}</span>， <span class="tex-math tex-display">\implies \operatorname{Lip}(u) \ge \frac{\frac{1}{2}}{2\varepsilon} = \frac{1}{4\varepsilon} \to \infty \qquad \text{as } \varepsilon\to 0^+.</span> <span class="tex-math">\square</span></p>
</div>

### 习题 5.14

<div class="exam-body" v-pre>
<p>证明：<span class="tex-math">U = B^\circ(0,1)</span>（<span class="tex-math">n &gt; 1</span>）时，<span class="tex-math">u = \log\log\bigl(1 + \frac{1}{|x|}\bigr) \in W^{1,n}(U)</span>。</p>
<p><strong>证明：</strong> <span class="tex-math tex-display">\begin{align*}
  \partial_i u(x)
  &amp;= \frac{1}{\log\left(1 + \frac{1}{|x|}\right)} \cdot \frac{1}{1 + \frac{1}{|x|}}
     \left(-\frac{1}{|x|^2} \cdot \operatorname{sgn}x_i\right) \\
  &amp;= -\frac{1}{\log\left(1 + \frac{1}{|x|}\right)} \cdot \frac{x_i}{|x|^3} \cdot \frac{1}{1 + \frac{1}{|x|}} \\
  &amp;= -\frac{1}{\log\left(1 + \frac{1}{|x|}\right)} \cdot \frac{x_i}{|x|^2} \cdot \frac{1}{|x| + 1}, \\
  \implies |Du|
  &amp;\le C \cdot \frac{1}{|x|} \cdot \frac{1}{\log\left(1 + \frac{1}{|x|}\right)}.
\end{align*}</span> 写成极坐标形式，有 <span class="tex-math tex-display">\begin{align*}
  \int_{B(0,1)} |Du|^n \,\mathrm{d}x
  &amp;\le C \int_0^1 \left(\frac{1}{\log\left(1 + \frac{1}{|\rho|}\right)}\right)^n
       \cdot \frac{1}{\rho^n} \cdot \rho^{n-1} \,\mathrm{d}\rho \\
  &amp;\overset{z = \log\left(1 + \frac{1}{\rho}\right)}{\le}
       C \int_{\log 2}^{\infty} \frac{1}{z^n} \,\mathrm{d}z &lt; +\infty.
\end{align*}</span> 又 <span class="tex-math tex-display">\begin{align*}
  \int_{B(0,1)} |u|^n \,\mathrm{d}x
  &amp;= \int_0^1 \left|\log\log\left(1 + \frac{1}{\rho}\right)\right|^n \rho^{n-1} \,\mathrm{d}\rho \\
  &amp;= \underbrace{\int_0^{\frac{1}{\mathrm{e}-1}} \left|\log\log\left(1 + \frac{1}{\rho}\right)\right|^n \rho^{n-1} \,\mathrm{d}\rho}_{I_1}
   + \underbrace{\int_{\frac{1}{\mathrm{e}-1}}^1 \left(\log\log\left(1 + \frac{1}{\rho}\right)\right)^n \rho^{n-1} \,\mathrm{d}\rho}_{I_2}.
\end{align*}</span> 对 <span class="tex-math">I_2</span>，有 <span class="tex-math tex-display">\begin{align*}
  I_2 &amp;\le \int_{\frac{1}{\mathrm{e}-1}}^1 \left(\log\left(1 + \frac{1}{\rho}\right)\right)^n \rho^{n-1} \,\mathrm{d}\rho \\
      &amp;\le \int_{\frac{1}{\mathrm{e}-1}}^1 (\log 2)^n \rho^{n-1} \,\mathrm{d}\rho &lt; \infty.
\end{align*}</span></p>
<p>对 <span class="tex-math">I_1</span>，有 <span class="tex-math tex-display">\begin{align*}
  I_1 &amp;\xlongequal{z = \frac{1}{\rho}}
       \int_{\mathrm{e}-1}^{\infty} \bigl(\log\log(1+z)\bigr)^n \cdot \frac{\,\mathrm{d}z}{z^{n+1}} \\
      &amp;\le C \int_{\mathrm{e}-1}^{\infty} \frac{\,\mathrm{d}z}{z^{n + \frac{1}{2}}} &lt; \infty.
\end{align*}</span> 故 <span class="tex-math">u \in W^{1,n}(U)</span>。 <span class="tex-math">\square</span></p>
</div>

### 习题 5.15

<div class="exam-body" v-pre>
<p>Fix <span class="tex-math">\alpha &gt; 0</span>，<span class="tex-math">U = B^\circ(0,1)</span>。证明：存在常数 <span class="tex-math">C(n,\alpha)</span>，使 <span class="tex-math tex-display">\int_U u^2 \,\mathrm{d}x \le C \int_U |Du|^2 \,\mathrm{d}x,</span> 其中已知 <span class="tex-math">\mathcal{L}^n\{x \in U \mid u(x) = 0\} \ge \alpha</span>，<span class="tex-math">u \in H^1(U)</span>。</p>
<p><strong>证明：</strong> <span class="tex-math tex-display">\begin{align*}
  \int_U u^2 \,\mathrm{d}x
  &amp;= \int_{U-A} \bigl(u - \langle u \rangle + \langle u \rangle\bigr)^2 \,\mathrm{d}x
   \qquad \Bigl(\text{令 }\langle u \rangle = \frac{1}{|U|}\int_U u \,\mathrm{d}x,\ A = \{x \mid u(x) = 0\}\Bigr) \\
  &amp;= \int_{U-A} (u - \langle u \rangle)^2 \,\mathrm{d}x
   + \underbrace{2 \int_{U-A} (u - \langle u \rangle)\,\mathrm{d}x \cdot \langle u \rangle}_{=\,0}
   + \int_{U-A} \langle u \rangle^2 \,\mathrm{d}x
  \text{\textcolor{#c00}{\textbf{原注：}这个等于 $0$ 是错的！可以直接从上一步用 $(X+Y)^2 \le 2X^2 + 2Y^2$ 进行放缩到下一步，之后 follow 原有答案。}}
  &amp;\le C\|Du\|_{L^2}^2 + \int_{U-A} \langle u \rangle^2 \,\mathrm{d}x
   \qquad \bigl(\text{Poincar\'e 不等式：} U \text{ 连通有界，}\|u - \langle u \rangle\|_p \le C\|Du\|_p\bigr) \\
  &amp;= C\|Du\|_{L^2}^2 + \bigl|\langle u \rangle^2\bigr| \cdot |U - A| \\
  &amp;= C\|Du\|_{L^2}^2 + \frac{1}{|U|^2} \left(\int_{U-A} |u|\,\mathrm{d}x\right)^2 \cdot |U - A| \\
  &amp;\overset{\text{H\"older}}{\le}
   C\|Du\|_{L^2}^2 + \frac{1}{|U|^2} \cdot \left(\int_{U-A} |u|^2 \,\mathrm{d}x\right) \cdot |U - A|^2 \\
  &amp;= C\|Du\|_{L^2}^2 + (1 - C_0)\|u\|_{L^2}^2
   \qquad \Bigl(\text{令 } 1 - C_0 = \frac{|U-A|^2}{|U|^2}\Bigr).
\end{align*}</span> <span class="tex-math tex-display">\implies \exists C' &gt; 0:\ \int_U u^2 \,\mathrm{d}x \le C' \int_U |Du|^2 \,\mathrm{d}x.</span> <span class="tex-math">\square</span></p>
</div>

### 习题 5.16

<div class="exam-body" v-pre>
<p>证明：<span class="tex-math">\forall n \ge 3</span>，<span class="tex-math">\exists \text{ const. } C</span>， <span class="tex-math tex-display">\int_{\mathbb{R}^n} \frac{u^2}{|x|^2} \,\mathrm{d}x \le C \int_{\mathbb{R}^n} |Du|^2 \,\mathrm{d}x,
  \qquad \forall u \in H^1(\mathbb{R}^n).</span></p>
<p><strong>证明：</strong> 先设 <span class="tex-math">u \in C_c^\infty(\mathbb{R}^n)</span>，设 <span class="tex-math">F(x) = \dfrac{x}{|x|^2}</span>。则 <span class="tex-math tex-display">\begin{align*}
  \int_{\mathbb{R}^n} u^2 \operatorname{div} F \,\mathrm{d}x
  &amp;= -\int_{\mathbb{R}^n} D(u^2) \cdot F(x) \,\mathrm{d}x \\
  &amp;= -2 \int_{\mathbb{R}^n} u D(u) \cdot F(x) \,\mathrm{d}x \\
  &amp;= -2 \int_{\mathbb{R}^n} Du \cdot (uF) \,\mathrm{d}x.
\end{align*}</span> 从而 <span class="tex-math tex-display">\begin{align*}
  \left|\int_{\mathbb{R}^n} u^2 \operatorname{div} F \,\mathrm{d}x\right|
  &amp;= 2 \left|\int_{\mathbb{R}^n} Du \cdot uF \,\mathrm{d}x\right| \\
  &amp;\le 2 \|Du\|_2 \|uF\|_{L^2}.
\end{align*}</span> 由 <span class="tex-math">\operatorname{div} F(x) = \dfrac{n-2}{|x|^2}</span>，<span class="tex-math">|F(x)|^2 = \dfrac{1}{|x|^2}</span> 代入，有： <span class="tex-math tex-display">\begin{align*}
  \frac{(n-2)^2}{4}\left(\int_{\mathbb{R}^n} \frac{u^2}{|x|^2} \,\mathrm{d}x\right)^2
  &amp;\le \int_{\mathbb{R}^n} |Du|^2 \,\mathrm{d}x \cdot \int_{\mathbb{R}^n} \frac{u^2}{|x|^2} \,\mathrm{d}x \\
  \implies \frac{(n-2)^2}{4} \int_{\mathbb{R}^n} \frac{u^2}{|x|^2} \,\mathrm{d}x
  &amp;\le \int_{\mathbb{R}^n} |Du|^2 \,\mathrm{d}x.
\end{align*}</span></p>
<p>对一般的 <span class="tex-math">u \in H^1(\mathbb{R}^n)</span>，由于 <span class="tex-math">H^1(\mathbb{R}^n) = H_0^1(\mathbb{R}^n)</span>（易证：<span class="tex-math">H^1(U) = H_0^1(U) \Longleftarrow U = \mathbb{R}^d</span>），故 <span class="tex-math">\exists u_k \in C_c^\infty(\mathbb{R}^n)</span>，<span class="tex-math">u_k \to u</span> in <span class="tex-math">H^1(\mathbb{R}^n)</span>。从而 <span class="tex-math tex-display">\frac{(n-2)^2}{4} \int_{\mathbb{R}^n} \frac{u_k^2}{|x|^2} \,\mathrm{d}x
  \le \int_{\mathbb{R}^n} |Du_k|^2 \,\mathrm{d}x \longrightarrow \int_{\mathbb{R}^n} |Du|^2 \,\mathrm{d}x,</span> <span class="tex-math">\implies \dfrac{u_k}{|x|} \in L^2(\mathbb{R}^n)</span>。由 <span class="tex-math">u_k \to u</span> in <span class="tex-math">L^2</span>，故存在子列 <span class="tex-math">u_{k_j} \to u</span> a.e. <span class="tex-math">\implies \left(\dfrac{u_{k_j}}{|x|}\right)^2 \to \left(\dfrac{u}{|x|}\right)^2</span> a.e.， <span class="tex-math tex-display">\begin{align*}
  \implies \frac{(n-2)^2}{4} \int_{\mathbb{R}^n} \frac{u^2}{|x|^2} \,\mathrm{d}x
  &amp;\overset{\text{Fatou 引理}}{\le} \liminf_{j\to\infty} \frac{(n-2)^2}{4} \int_{\mathbb{R}^n} \frac{u_{k_j}^2}{|x|^2} \,\mathrm{d}x \\
  &amp;\le \liminf_{j\to\infty} \int_{\mathbb{R}^n} |Du_{k_j}|^2 \,\mathrm{d}x
   = \int_{\mathbb{R}^n} |Du|^2 \,\mathrm{d}x.
\end{align*}</span> <span class="tex-math">\square</span></p>
</div>

### 习题 5.17

<div class="exam-body" v-pre>
<p>（链式法则）<span class="tex-math">F: \mathbb{R}\to \mathbb{R}</span> 是 <span class="tex-math">C^1</span> 的，且 <span class="tex-math">F'</span> 有界，<span class="tex-math">u \in W^{1,p}(U)</span>，<span class="tex-math">1 \le p \le \infty</span>。证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">\mathcal{L}^n(U) &lt; \infty</span>，则 <span class="tex-math">v := F(u) \in W^{1,p}(U)</span>，<span class="tex-math">\partial_i v = F'(u)\partial_i u</span>，<span class="tex-math">1 \le i \le n</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">\mathcal{L}^n(U) = +\infty</span>，但 <span class="tex-math">F(0) = 0</span>，则 (1) 结论也对。</p>
</dd>
</dl>
<p><strong>Rmk:</strong> 证明过程中会体现，(2) 中 <span class="tex-math">F(0) = 0</span> 是必须的。</p>
<p><strong>Proof:</strong> <span class="tex-math">|F(u) - F(0)| \le \|F'\|_{L^\infty} |u| \in L^p</span>（【原件此处模糊】中值定理）。故 <span class="tex-math">F(u) - F(0) \in L^p(U)</span>。</p>
<p>若 <span class="tex-math">\mathcal{L}^n(U) &lt; \infty</span>，则 <span class="tex-math">F(0) \in L^p(U) \implies F(u) \in L^p(U)</span>。</p>
<p>若 <span class="tex-math">\mathcal{L}^n(U) = +\infty</span>，则 <span class="tex-math tex-display">\left.\begin{aligned}
    &amp;F(0) = 0, \\
    &amp;F(u) - F(0) \in L^p(U)
  \end{aligned}\right\} \iff F(u) \in L^p(U).</span> 从而 <span class="tex-math">F'(u)\partial_i u \in L^p(U)</span> 显见，因 <span class="tex-math">F' \in L^\infty(U)</span>，<span class="tex-math">\partial_i u \in L^p(U)</span>。</p>
<p>下面证明 <span class="tex-math">\partial_i F(u) = F'(u)\partial_i u</span>，<span class="tex-math">i = 1, 2, \dots, n</span>。</p>
<p><span class="tex-math">\forall \varphi \in C_c^\infty(U)</span>，设 <span class="tex-math">\operatorname{Spt}\varphi \subset V \Subset U</span>，<span class="tex-math">u^\varepsilon= \eta_\varepsilon* u</span>。要证： <span class="tex-math tex-display">\int_U F(u)\partial_i \varphi \,\mathrm{d}x = -\int_U F'(u)\partial_i u \cdot \varphi \,\mathrm{d}x.</span> <span class="tex-math tex-display">\begin{align*}
  \text{左}
  &amp;= \int_V F(u)\partial_i \varphi \,\mathrm{d}x
   \overset{\text{\textcircled{\tiny 1}}}{=} \lim_{\varepsilon\to 0^+} \int_V F(u^\varepsilon)\partial_i \varphi \,\mathrm{d}x \\
  &amp;\xlongequal[\substack{\text{因 } u^\varepsilon\in C^\infty(U_\varepsilon)\\\text{链式法则可用}}]{\text{分部积分}}
   -\lim_{\varepsilon\to 0^+} \int_V F'(u^\varepsilon)\partial_i u^\varepsilon\cdot \varphi \,\mathrm{d}x
   \qquad \text{（设 $\varepsilon$ 充分小）} \\
  &amp;\overset{\text{\textcircled{\tiny 2}}}{=}
   -\int_V F'(u)\partial_i u \cdot \varphi \,\mathrm{d}x
   = -\int_U F'(u)\partial_i u \cdot \varphi \,\mathrm{d}x.
\end{align*}</span></p>
<p><strong>check ①:</strong> <span class="tex-math tex-display">\begin{align*}
  \int_V |F(u) - F(u^\varepsilon)| \cdot |\partial_i \varphi| \,\mathrm{d}x
  &amp;\le \int_V |u - u^\varepsilon| \cdot |\partial_i \varphi| \,\mathrm{d}x \cdot \|F'\|_{L^\infty} \\
  &amp;\le \|F'\|_{L^\infty(U)} \|u - u^\varepsilon\|_{L^p(V)} \|\partial_i \varphi\|_{L^{p'}(V)} \\
  &amp;\to 0 \qquad \text{as } \varepsilon\to 0^+ \quad \bigl(\text{因 } u^\varepsilon\to u \text{ in } L_{\mathrm{loc}}^p(U)\bigr).
\end{align*}</span></p>
<p><strong>②:</strong> <span class="tex-math tex-display">\begin{align*}
  &amp;\left|\int_V F'(u)\partial_i u \cdot \varphi \,\mathrm{d}x - \int_V F'(u^\varepsilon)\partial_i u^\varepsilon\cdot \varphi \,\mathrm{d}x\right| \\
  &amp;\qquad \le \underbrace{\int_V |F'(u) - F'(u^\varepsilon)|\, |\partial_i u| \cdot |\varphi| \,\mathrm{d}x}_{A}
            + \underbrace{\int_V |F'(u^\varepsilon)| \cdot |\partial_i u - \partial_i u^\varepsilon| \cdot |\varphi| \,\mathrm{d}x}_{B}.
\end{align*}</span></p>
<p>对 <span class="tex-math">B</span>， <span class="tex-math tex-display">\begin{align*}
  B &amp;= \int_V |F'(u^\varepsilon)| \cdot |\partial_i u - \partial_i u^\varepsilon| \cdot |\varphi| \,\mathrm{d}x \\
    &amp;\le \|F'\|_{L^\infty(U)} \|\partial_i u - \partial_i u^\varepsilon\|_{L^p(V)} \cdot \|\varphi\|_{L^{p'}(V)} \\
    &amp;\to 0 \qquad \text{as } \varepsilon\to 0^+ \quad \bigl(\text{因 } u^\varepsilon\to u \text{ in } W_{\mathrm{loc}}^{1,p}\bigr).
\end{align*}</span> 对 <span class="tex-math">A</span>， <span class="tex-math tex-display">A = \int_V |F'(u) - F'(u^\varepsilon)| \cdot |\partial_i u| \cdot |\varphi| \,\mathrm{d}x.</span> 由 <span class="tex-math">u^\varepsilon\to u</span> a.e. in <span class="tex-math">V</span>（光滑子性质），<span class="tex-math">F'</span> 连续 <span class="tex-math">\implies F'(u) \to F'(u^\varepsilon)</span> a.e. in <span class="tex-math">V</span>。又： <span class="tex-math tex-display">|F'(u) - F'(u^\varepsilon)| \cdot |\partial_i u| \cdot |\varphi|
  \le 2\|F'\|_{L^\infty} |\partial_i u| \cdot |\varphi| \in L^1
  \qquad \text{（由 H\"older 即得），}</span> 故由控制收敛定理，<span class="tex-math">A \to 0</span> as <span class="tex-math">\varepsilon\to 0^+</span>。证毕！ <span class="tex-math">\square</span></p>
</div>

### 习题 5.18

<div class="exam-body" v-pre>
<p><span class="tex-math">1 \le p \le \infty</span>，<span class="tex-math">U</span> 有界。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：若 <span class="tex-math">u \in W^{1,p}(U)</span>，则 <span class="tex-math">|u| \in W^{1,p}(U)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">u \in W^{1,p}(U)</span>，则 <span class="tex-math">u^+, u^- \in W^{1,p}(U)</span>， <span class="tex-math tex-display">Du^+ = \begin{cases}
      Du, &amp; \mathcal{L}^n\text{-a.e. on } \{u &gt; 0\}, \\
      0,  &amp; \mathcal{L}^n\text{-a.e. on } \{u \le 0\},
    \end{cases}
    \qquad
    Du^- = \begin{cases}
      0,   &amp; \mathcal{L}^n\text{-a.e. on } \{u \ge 0\}, \\
      -Du, &amp; \mathcal{L}^n\text{-a.e. on } \{u &lt; 0\}.
    \end{cases}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若 <span class="tex-math">u \in W^{1,p}(U)</span>，则 <span class="tex-math">Du = 0</span> a.e. on <span class="tex-math">\{u = 0\}</span>。</p>
</dd>
</dl>
<p><strong>Proof:</strong> 只用证 (2)。(2) <span class="tex-math">\implies</span> (1) 显见。若 (2) 对，则 <span class="tex-math">Du = Du^+ - Du^- = 0</span> on <span class="tex-math">\{u = 0\}</span> <span class="tex-math">\mathcal{L}^n</span>-a.e.。</p>
<p>下证 (2)。令 <span class="tex-math tex-display">F_\varepsilon(r) = \bigl(\sqrt{r^2 + \varepsilon^2} - \varepsilon\bigr)\chi_{\{r \ge 0\}} \in C^1(\mathbb{R}),</span> 且 <span class="tex-math">F'_\varepsilon(r) \in L^\infty(\mathbb{R})</span>（Fix <span class="tex-math">\varepsilon&gt; 0</span>）。</p>
<p>由 17 题， <span class="tex-math tex-display">\int_U F_\varepsilon(u)\,\partial_i \varphi \,\mathrm{d}x = -\int_U F'_\varepsilon(u)\,\partial_i u \cdot \varphi \,\mathrm{d}x. \tag{$*$}</span> 注意到，<span class="tex-math">u^+ = \lim_{\varepsilon\to 0^+} F_\varepsilon(u)</span>。</p>
<p><span class="tex-math">(*)</span> 左边令 <span class="tex-math">\varepsilon\to 0</span>，极限为 <span class="tex-math tex-display">\int_U \left(\lim_{\varepsilon\to 0^+} F_\varepsilon(u)\right)\partial_i \varphi \,\mathrm{d}x
  = \int_U u^+ \partial_i \varphi \,\mathrm{d}x,</span> 这由控制收敛即得。<span class="tex-math">(*)</span> 右边同理 <span class="tex-math">\to -\int_U \partial_i u\,\chi_{\{u &gt; 0\}}\varphi \,\mathrm{d}x</span>。</p>
<p>故 <span class="tex-math">\partial_i u^+ = \partial_i u\,\chi_{\{u&gt;0\}}</span> a.e.。同理 <span class="tex-math">u^-</span> 有类似结果，因 <span class="tex-math">u^- = (-u)^+</span>。 <span class="tex-math">\square</span></p>
</div>

### 习题 5.19

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u \in H^1(U)</span>，按书上 Hint 证明：<span class="tex-math">Du = 0</span> a.e. on <span class="tex-math">\{u = 0\}</span>。</p>
<p><strong>证：</strong> 取 <span class="tex-math">\phi</span> 是 <span class="tex-math">C^\infty</span>、有界、不减函数，<span class="tex-math">\phi'</span> 有界，<span class="tex-math">\phi(z) = z</span>，<span class="tex-math">\forall |z| \le 1</span>。令 <span class="tex-math">u^\varepsilon(x) = \varepsilon\phi\left(\frac{u}{\varepsilon}\right)</span>。</p>
<p>① <strong>Claim:</strong> <span class="tex-math">u^\varepsilon\rightharpoonup 0</span> in <span class="tex-math">L^2(U)</span>。</p>
<p><span class="tex-math">\forall \varphi \in C_c^\infty(U)</span>， <span class="tex-math tex-display">\int_U u^\varepsilon\varphi \,\mathrm{d}x
  = \varepsilon\int_U \phi\left(\frac{u}{\varepsilon}\right) \varphi \,\mathrm{d}x
  \le \varepsilon\cdot \|\phi\|_{L^\infty} \underbrace{\|\varphi\|_{L^1}}_{&lt;\,+\infty}
  \to 0 \qquad \text{as } \varepsilon\to 0^+.</span> <span class="tex-math">\therefore\ \forall \varphi \in C_c^\infty(U)</span>，<span class="tex-math">\langle \varphi, u^\varepsilon\rangle \to 0</span> as <span class="tex-math">\varepsilon\to 0^+</span>。</p>
<p>又 <span class="tex-math">\|u^\varepsilon\|_{L^2}^2 = \varepsilon^2 \int_U \left|\phi\left(\frac{u}{\varepsilon}\right)\right|^2 \,\mathrm{d}x</span>。 <span class="tex-math tex-display">\left.\begin{aligned}
    &amp;\text{因}\,\phi'\,\text{有界} \\
    &amp;\phi(0) = 0
  \end{aligned}\right\}
  \ \text{故}\,\forall x \in \mathbb{R},\ |\phi(x)| \le \|\phi'\|_{L^\infty}|x|.</span> <span class="tex-math tex-display">\therefore\ \|u^\varepsilon\|_2^2
  \le \varepsilon^2 \int_U \frac{u^2}{\varepsilon^2} \|\phi'\|_\infty^2 \,\mathrm{d}x
  = \|\phi'\|_\infty^2 \|u\|_{L^2}^2 &lt; \infty.</span> <span class="tex-math tex-display">\therefore\ \begin{cases}
    \|u^\varepsilon\|_{L^2} \text{ 一致有界}, \\
    \forall \varphi \in C_c^\infty(U) \underset{\text{dense}}{\subseteq} \bigl(L^2(U)\bigr)^* = L^2(U),\ \langle \varphi, u^\varepsilon\rangle \to 0
  \end{cases}
  \implies u^\varepsilon\rightharpoonup 0 \quad \text{in } L^2(U).</span></p>
<p>② <span class="tex-math">\partial_i u^\varepsilon\rightharpoonup 0</span> in <span class="tex-math">L^2(U)</span>。 <span class="tex-math tex-display">\|\partial_i u^\varepsilon\|_{L^2}^2
  = \int |\partial_i u^\varepsilon|^2 \,\mathrm{d}x
  = \int \left|\phi'\left(\frac{u}{\varepsilon}\right) \cdot \partial_i u\right|^2 \,\mathrm{d}x
  \le \|\phi'\|_{L^\infty}^2 \|\partial_i u\|_{L^2}^2 &lt; \infty \qquad (\text{一致}).</span> 又 <span class="tex-math">\forall \varphi \in C_c^\infty(U)</span>， <span class="tex-math tex-display">\langle \partial_i u^\varepsilon, \varphi \rangle
  = \int \partial_i u^\varepsilon\cdot \varphi \,\mathrm{d}x
  = -\int u^\varepsilon\cdot \underbrace{\partial_i \varphi}_{\in L^2 = (L^2)^*} \,\mathrm{d}x
  \to 0 \qquad \bigl(\text{因}\,u^\varepsilon\rightharpoonup 0 \text{ in } L^2\bigr).</span> <span class="tex-math">\therefore\ \partial_i u^\varepsilon\rightharpoonup 0</span> in <span class="tex-math">L^2(U)</span>。</p>
<p>如今 <span class="tex-math tex-display">\int Du^\varepsilon\cdot Du \,\mathrm{d}x
  = \sum_{i=1}^n \int \partial_i u^\varepsilon\partial_i u \,\mathrm{d}x
  \to 0 \qquad \bigl(\text{因}\,\partial_i u \in L^2,\ \partial_i u^\varepsilon\rightharpoonup 0 \text{ in } L^2\bigr).</span> 又： <span class="tex-math tex-display">\begin{align*}
  \int Du^\varepsilon\cdot Du \,\mathrm{d}x
  &amp;= \sum_{i=1}^n \int \partial_i u^\varepsilon\partial_i u \,\mathrm{d}x \\
  &amp;= \sum_{i=1}^n \int \partial_i u \cdot \phi'\left(\frac{u}{\varepsilon}\right) \partial_i u \,\mathrm{d}x \\
  &amp;= \int |Du|^2 \phi'\left(\frac{u}{\varepsilon}\right) \,\mathrm{d}x.
\end{align*}</span> 限制在 <span class="tex-math">\{u = 0\}</span> 上，令 <span class="tex-math">\varepsilon\to 0^+</span> 即有 <span class="tex-math">Du = 0</span> a.e. on <span class="tex-math">\{u = 0\}</span>。 <span class="tex-math">\square</span></p>
<p><u><strong>Rmk</strong></u>：19 不需 <span class="tex-math">U</span> 有界，因 <span class="tex-math">\phi(0) = 0</span>，17(2) 生效。</p>
</div>

### 习题 5.20

<div class="exam-body" v-pre>
<p>若 <span class="tex-math">u \in H^s(\mathbb{R}^d)</span>，<span class="tex-math">s &gt; \frac{d}{2}</span>，则 <span class="tex-math">u \in L^\infty(\mathbb{R}^d)</span>，且 <span class="tex-math">\|u\|_{L^\infty(\mathbb{R}^d)} \le C\|u\|_{H^s(\mathbb{R}^d)}</span>。</p>
<p><strong>证明：</strong> <strong>Claim:</strong> <span class="tex-math">\mathcal{S}(\mathbb{R}^d)</span> 在 <span class="tex-math">H^s(\mathbb{R}^d)</span> 中稠密。</p>
<p>若 Claim 对，则我们只用对 <span class="tex-math">u \in \mathcal{S}(\mathbb{R}^d)</span> 证明即可（再延拓）。</p>
<p>对 <span class="tex-math">u \in \mathcal{S}(\mathbb{R}^d)</span>， <span class="tex-math tex-display">\begin{align*}
  |u(x)| &amp;= \bigl|(\hat{u}(\xi))^\vee(x)\bigr| \\
         &amp;= \left|\int_{\mathbb{R}^d} \hat{u}(\xi) \mathrm{e}^{2\pi \mathrm{i}x \cdot \xi} \,\mathrm{d}\xi\right| \\
         &amp;\le \int_{\mathbb{R}^d} |\hat{u}(\xi)| \,\mathrm{d}\xi \\
         &amp;= \int_{\mathbb{R}^d} |\hat{u}(\xi)| \langle\xi\rangle^s \frac{1}{\langle\xi\rangle^s} \,\mathrm{d}\xi
            \qquad \Bigl(\langle\xi\rangle = (1 + |\xi|^2)^{\frac{1}{2}}\Bigr) \\
         &amp;\le \left\|\frac{1}{\langle\xi\rangle^s}\right\|_{L^2} \bigl\|\langle\xi\rangle^s \hat{u}\bigr\|_{L^2} \\
         &amp;= C_{s,d} \|u\|_{H^s(\mathbb{R}^d)}.
\end{align*}</span></p>
<p>再证 Claim：因 <span class="tex-math">\mathcal{S}(\mathbb{R}^d) \overset{\text{dense}}{\subseteq} L^2(\mathbb{R}^d)</span>，故 <span class="tex-math">\forall u \in H^s(\mathbb{R}^d)</span>，<span class="tex-math">\exists\, v_k \in \mathcal{S}(\mathbb{R}^d)</span>，使 <span class="tex-math tex-display">v_k \to \langle\xi\rangle^s \hat{u} \qquad \text{in } L^2(\mathbb{R}^d).</span> 令 <span class="tex-math">u_k = \bigl(\langle\xi\rangle^{-s} v_k\bigr)^\vee</span>。这里合理的，因 <span class="tex-math">v_k \langle\xi\rangle^{-s} \in \mathcal{S}(\mathbb{R}^d)</span>。故 <span class="tex-math tex-display">\begin{align*}
  \|u_k - u\|_{H^s}
  &amp;= \bigl\|(\hat{u}_k - \hat{u})\langle\xi\rangle^s\bigr\|_{L^2} \\
  &amp;= \bigl\|(\langle\xi\rangle^{-s} v_k - \hat{u})\langle\xi\rangle^s\bigr\|_{L^2} \\
  &amp;= \bigl\|v_k - \hat{u}\langle\xi\rangle^s\bigr\|_{L^2} \to 0 \qquad \text{as } k \to \infty.
\end{align*}</span> <span class="tex-math">\square</span></p>
<p><span><span style="color: red"><strong>原注：</strong>21 题表明 <span class="tex-math">s &gt; d/2</span> 时，<span class="tex-math">H^s</span> 是一个 Banach 代数，也就是对乘积封闭；一般地，对 <span class="tex-math">s \ge 0</span>，结论是 <span class="tex-math">\|uv\|_{H^s} \le C\bigl(\|u\|_{L^\infty}\|v\|_{H^s} + \|v\|_{L^\infty}\|u\|_{H^s}\bigr)</span>，证明需要用到调和分析里面的 Littlewood–Paley 分解，在此略去。借此（称作 Moser 不等式），再由 20 题便可得到 21 题结论。</span></span></p>
</div>

### 习题 5.21

<div class="exam-body" v-pre>
<p>若 <span class="tex-math">u, v \in H^s(\mathbb{R}^d)</span>，<span class="tex-math">s &gt; \frac{d}{2}</span>，则 <span class="tex-math">uv \in H^s(\mathbb{R}^d)</span>，且 <span class="tex-math">\|uv\|_{H^s(\mathbb{R}^d)} \le C_{s,d} \|u\|_{H^s} \|v\|_{H^s}</span>。故 <span class="tex-math">s &gt; \frac{d}{2}</span> 时，<span class="tex-math">H^s</span> 是代数。</p>
<p><strong>证明：</strong> <span><span style="color: red"><strong>原注：</strong>这个其实也应该先对 Schwartz 函数证明，我偷个懒。</span></span> <span class="tex-math tex-display">\begin{align*}
  \|uv\|_{H^s(\mathbb{R}^d)}
  &amp;= \bigl\|\widehat{uv}\langle\xi\rangle^s\bigr\|_{L^2} \\
  &amp;= \bigl\|(\hat{u} * \hat{v})\langle\xi\rangle^s\bigr\|_{L^2} \\
  &amp;= \left\|\int \hat{u}(\xi - \eta)\hat{v}(\eta)\langle\xi\rangle^s \,\mathrm{d}\eta\right\|_{L_\xi^2}.
\end{align*}</span> 这儿，<span class="tex-math">\langle\xi\rangle^s = 1 + |\xi|^s</span>（与 20 题那个其实等价）。</p>
<p>① <span class="tex-math">|\xi| &lt; \frac{|\eta|}{2}</span> or <span class="tex-math">|\xi| &gt; 2|\eta|</span> 时， <span class="tex-math tex-display">\langle\xi\rangle^s = 1 + |\xi|^s
  \begin{cases}
    \le 1 + \dfrac{|\eta|^s}{2^s} \le 1 + |\eta|^s \le (1 + |\xi - \eta|^s)(1 + |\eta|^s),
    &amp; \text{若}\,|\xi| &lt; \dfrac{|\eta|}{2}, \\[10pt]
    \begin{aligned}
      &amp;\text{若}\,|\xi| &gt; 2|\eta|,\ \text{则}\,\left|\frac{\xi}{\eta}\right| &gt; 2 \\
      &amp;\implies 3\xi^2 - 8\xi\eta + 4\eta^2 \ge 0 \\
      &amp;\implies |\xi| \le 2|\xi - \eta| \\
      &amp;\implies \langle\xi\rangle^s \le C\bigl(\langle\xi - \eta\rangle^s + \langle\eta\rangle^s\bigr).
    \end{aligned}
  \end{cases}</span></p>
<p>② <span class="tex-math">\frac{|\eta|}{2} \le |\xi| \le 2|\eta|</span> 时， <span class="tex-math tex-display">1 + |\xi|^s \le 2^s(1 + |\eta|^s)(1 + |\xi - \eta|^s).</span> 故 <span class="tex-math tex-display">\langle\xi\rangle^s \le C_s\bigl(\langle\xi - \eta\rangle^s + \langle\eta\rangle^s\bigr).</span></p>
<p>代入有： <span class="tex-math tex-display">\begin{align*}
  \|uv\|_{H^s}
  &amp;\lesssim_s \left\|\int \hat{u}(\xi - \eta)\hat{v}(\eta)\langle\xi - \eta\rangle^s \,\mathrm{d}\eta\right\|_{L_\xi^2} \\
  &amp;\qquad + \left\|\int \hat{u}(\xi - \eta)\hat{v}(\eta)\langle\eta\rangle^s \,\mathrm{d}\eta\right\|_{L_\xi^2} \\
  &amp;= \bigl\|(\hat{u}\langle\cdot\rangle^s) * \hat{v}\bigr\|_{L^2}
     + \bigl\|\hat{u} * (\langle\cdot\rangle^s \hat{v})\bigr\|_{L^2} \\
  &amp;\le \|\hat{u}\langle\xi\rangle^s\|_{L^2} \|\hat{v}\|_{L^1}
       + \|\hat{v}\langle\xi\rangle^s\|_{L^2} \|\hat{u}\|_{L^1}
       \qquad \bigl(\|f * g\|_{L^2} \le \|f\|_{L^1}\|g\|_{L^2}\bigr) \\
  &amp;= \|u\|_{H^s} \bigl\|\hat{v}\langle\xi\rangle^s \langle\xi\rangle^{-s}\bigr\|_{L^1}
     + \|v\|_{H^s} \bigl\|\hat{u}\langle\xi\rangle^s \langle\xi\rangle^{-s}\bigr\|_{L^1} \\
  &amp;\le \|u\|_{H^s} \|\hat{v}\langle\xi\rangle^s\|_{L^2} \|\langle\xi\rangle^{-s}\|_{L^2} \\
  &amp;\qquad + \|v\|_{H^s} \|\hat{u}\langle\xi\rangle^s\|_{L^2} \|\langle\xi\rangle^{-s}\|_{L^2} \\
  &amp;\lesssim_s \|u\|_{H^s} \|v\|_{H^s}.
\end{align*}</span> <span class="tex-math">\square</span></p>
</div>
