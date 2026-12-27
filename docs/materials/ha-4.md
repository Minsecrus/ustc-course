---
pageClass: material-page
title: "调和分析第 4 讲　Hardy 空间 H¹ 与 BMO"
---

# 调和分析第 4 讲　Hardy 空间 H¹ 与 BMO

<div class="exam-links">

[全部资料](/materials/) · [调和分析](/math/harmonic-analysis/) · [下载 PDF（175 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/notes/pdf/ha-4.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/notes/ha-4.tex)

</div>

> **课程笔记**　实 Hardy 空间、平均振荡有界函数及交换子刻画。 据 zhangjy9610.me 收录的 USTC 学习资料排印。

<div class="exam-body" v-pre>
<h2 class="unnumbered" id="h1-与-mathrmbmo-空间">§4　<span class="tex-math">H^1</span> 与 <span class="tex-math">\mathrm{BMO}</span> 空间</h2>
<p>§3 中，我们证明了奇异积分是 <span class="tex-math">L^p \to L^p</span> 有界（<span class="tex-math">1 &lt; p &lt; \infty</span>）的，但在 <span class="tex-math">p = 1, \infty</span> 端点处，我们能找到许多反例。那么，我们是否可以找到 <span class="tex-math">L^1, L^\infty</span> 的替代品，使奇异积分算子在 <span class="tex-math">L^1</span> 或 <span class="tex-math">L^\infty</span> 与这些空间之间成为有界算子呢？差不多。</p>
<p>本章引入 Hardy 空间 <span class="tex-math">H^1</span>，以及 <span class="tex-math">\mathrm{BMO}</span> 空间，分别替代 <span class="tex-math">L^1, L^\infty</span>，并证明 C–Z 奇异积分算子 <span class="tex-math">H^1 \to L^1</span>、<span class="tex-math">L^\infty \to \mathrm{BMO}</span> 有界。</p>
<h3 class="unnumbered" id="h1-与-mathrmbmo-空间的定义">§4.1　<span class="tex-math">H^1</span> 与 <span class="tex-math">\mathrm{BMO}</span> 空间的定义</h3>
<p>首先要定义什么是“原子”（atom）。</p>
<p><strong>定义</strong>函数 <span class="tex-math">a: \mathbb{R}^d \to \mathbb{C}</span> 称作<strong>原子</strong>，若满足：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">a</span> 支于一个方体 <span class="tex-math">Q</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_Q a(x)\,\mathrm{d}x = 0</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\|a\|_{L^\infty} \le \dfrac{1}{|Q|}</span>。</p>
</dd>
</dl>
<p><strong>定理 4.1.1</strong>设 <span class="tex-math">T</span> 为 Calderón–Zygmund 算子，则 <span class="tex-math">\exists\, C &gt; 0</span>，使得 <span class="tex-math">\forall</span> 原子 <span class="tex-math">a</span>， <span class="tex-math tex-display">\|Ta\|_{L^1} \le C.</span></p>
<p><strong>证明：</strong> 显见 <span class="tex-math">a \in L^2</span>，从而 <span class="tex-math">Ta</span> 良定。设 <span class="tex-math">Q^* = 2\sqrt{d}\, Q</span>，中心为 <span class="tex-math">c_Q</span>。由于 <span class="tex-math">T</span> 是 <span class="tex-math">L^2</span> 有界的，故 <span class="tex-math tex-display">\begin{align*}
  \int_{Q^*} |Ta(x)|\,\mathrm{d}x
  &amp;\le |Q^*|^{1/2} \left( \int_{Q^*} |Ta(x)|^2 \,\mathrm{d}x \right)^{1/2} \\
  &amp;\overset{T\,L^2\text{有界}}{\le} C |Q|^{1/2} \left( \int_Q |a(x)|^2 \,\mathrm{d}x \right)^{1/2} \\
  &amp;\le C.
\end{align*}</span> 又因 <span class="tex-math">\int a = 0</span>，则 <span class="tex-math tex-display">\begin{align*}
  \int_{\mathbb{R}^d \setminus Q^*} |Ta(x)|\,\mathrm{d}x
  &amp;= \int_{\mathbb{R}^d \setminus Q^*} \left| \int_Q K(x - y) a(y)\,\mathrm{d}y \right| \,\mathrm{d}x \\
  &amp;= \int_{\mathbb{R}^d \setminus Q^*} \left| \int_Q \bigl(K(x - y) - K(x - c_Q)\bigr) a(y)\,\mathrm{d}y \right| \,\mathrm{d}x \\
  &amp;\le \int_Q \int_{\mathbb{R}^d \setminus Q^*} |K(x - y) - K(x - c_Q)|\,\mathrm{d}x \, |a(y)|\,\mathrm{d}y \le C.
\end{align*}</span></p>
<p>下面我们用两种方式定义 Hardy 空间 <span class="tex-math">H^1(\mathbb{R}^d)</span>：</p>
<p><strong>定义</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><strong>原子 <span class="tex-math">H^1</span> 空间</strong>： <span class="tex-math tex-display">H_{\mathrm{at}}^1(\mathbb{R}^d) = \left\{ \sum_j \lambda_j a_j \;\middle|\; a_j \text{ 为原子},\; \lambda_j \in \mathbb{C}\text{ 且 } \sum_j |\lambda_j| &lt; \infty \right\},</span> <span class="tex-math tex-display">\|f\|_{H_{\mathrm{at}}^1} := \inf \left\{ \sum_j |\lambda_j| : f = \sum_j \lambda_j a_j \right\}.</span> <span class="tex-math">\bigl(H_{\mathrm{at}}^1(\mathbb{R}^d), \|\cdot\|_{H_{\mathrm{at}}^1}\bigr)</span> 为 Banach 空间，<span class="tex-math">H_{\mathrm{at}}^1 \subseteq L^1</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><strong>用 Riesz 变换定义</strong>： <span class="tex-math tex-display">H^1(\mathbb{R}^d) = \bigl\{ f \in L^1(\mathbb{R}^d) \;\big|\; R_j f \in L^1(\mathbb{R}^d),\; 1 \le j \le d \bigr\},</span> <span class="tex-math tex-display">\|f\|_{H^1} = \|f\|_{L^1} + \sum_{j=1}^d \|R_j f\|_{L^1}.</span></p>
</dd>
</dl>
<p>则有：</p>
<p><strong>推论 4.1.1</strong>Calderón–Zygmund 算子 <span class="tex-math">T: H_{\mathrm{at}}^1(\mathbb{R}^d) \to L^1(\mathbb{R}^d)</span> 有界。 <span class="tex-math">\square</span></p>
<p><strong>定理 4.1.2</strong><span class="tex-math">H^1(\mathbb{R}^d) = H_{\mathrm{at}}^1(\mathbb{R}^d)</span>。</p>
<p>此定理的证明参见 Stein《调和分析》前 3 章。 <span class="tex-math">\square</span></p>
<p>下面再定义 <span class="tex-math">\mathrm{BMO}</span> 空间：</p>
<p><strong>回顾（Recall）</strong>对给定 <span class="tex-math">f \in L_{\mathrm{loc}}^1(\mathbb{R}^d)</span> 和方体 <span class="tex-math">Q</span>，令 <span class="tex-math tex-display">f_Q = \frac{1}{|Q|} \int_Q f,</span> sharp 极大函数定义为： <span class="tex-math tex-display">M^\# f(x) = \sup_{Q \ni x} \frac{1}{|Q|} \int_Q |f - f_Q|.</span> <span class="tex-math">\dfrac{1}{|Q|} \int_Q |f - f_Q|</span> 表示的是 <span class="tex-math">f</span> 在方体 <span class="tex-math">Q</span> 上的“平均振荡”。若 <span class="tex-math">M^\# f</span> 有界，则我们称 <span class="tex-math">f</span> 是<strong>有界平均振荡</strong>的。记 <span class="tex-math tex-display">\mathrm{BMO} = \bigl\{ f \in L_{\mathrm{loc}}^1 : M^\# f \in L^\infty(\mathbb{R}^d) \bigr\},
  \qquad \|f\|_* = \|M^\# f\|_{L^\infty}.</span></p>
<p>则 <span class="tex-math">(\mathrm{BMO} / \mathbb{R},\; \|\cdot\|_*)</span> 为 Banach 空间（因 <span class="tex-math">\|\mathrm{const}\|_* = 0</span>）。</p>
<p>可以看见，<span class="tex-math">\dfrac{1}{|Q|} \int_Q |f - f_Q|</span> 很像 C–Z 分解中的坏函数 <span class="tex-math">b</span>，或者说这就是 <span class="tex-math">\dfrac{1}{|Q_j|} \int_{Q_j} |b|</span>（<span class="tex-math">\forall j</span>）。实际上，C–Z 分解中的思想就是“局部常值化”：<span class="tex-math">f = g + b</span>，<span class="tex-math">g</span> 定义为 <span class="tex-math">f</span> 在 <span class="tex-math">Q_j</span> 上的积分平均，<span class="tex-math">b</span> 是“误差部分”，而 <span class="tex-math">\lambda &lt; \dfrac{1}{|Q_j|} \int_{Q_j} |f| \le 2^d \lambda</span> 是为了限制其与 <span class="tex-math">\lambda</span>（目标值）的大小。如果太大，那么就不断地分割方体，直到 <span class="tex-math">\dfrac{1}{|Q_j|} \int_{Q_j} |f| \approx \lambda</span> 为止。</p>
<p>下面我们来看几条 <span class="tex-math">\mathrm{BMO}</span> 空间的简单性质：</p>
<p><strong>命题 4.1.1</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">M^\# f(x) \le C_d M f(x)</span>，此为显见。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\frac{1}{2} \|f\|_* \le \sup_Q \inf_{a \in \mathbb{C}} \frac{1}{|Q|} \int_Q |f(x) - a|\,\mathrm{d}x \le \|f\|_*</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">M^\#(|f|)(x) \le 2 M^\# f(x)</span>。</p>
</dd>
</dl>
<p>证明是显见的，留作习题。 <span class="tex-math">\square</span></p>
<p><strong>注</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>命题 4.1.1 中不等式 (2) 表明中间定义了一个与 <span class="tex-math">\|\cdot\|_*</span> 等价的范数。这为我们证明某个函数 <span class="tex-math">\in \mathrm{BMO}</span> 提供了一个想法：即只用寻找一个 <span class="tex-math">a \in \mathbb{C}</span>（<span class="tex-math">a</span> 依赖于 <span class="tex-math">Q</span>），使 <span class="tex-math">\dfrac{1}{|Q|} \int_Q |f(x) - a|\,\mathrm{d}x \le C</span>，便有 <span class="tex-math">f \in \mathrm{BMO}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>不等式 (3) 表明，<span class="tex-math">f \in \mathrm{BMO} \Rightarrow |f| \in \mathrm{BMO}</span>，但反之是不对的。</p>
</dd>
</dl>
<p><strong>例</strong><span class="tex-math">f(x) = \operatorname{sgn}(x) \cdot \log\!\left(\dfrac{1}{|x|}\right) \chi_{\{|x| &lt; 1\}}</span>。可以证明 <span class="tex-math">|f(x)| \in \mathrm{BMO}</span>，但 <span class="tex-math">f \notin \mathrm{BMO}</span>。 <span class="tex-math">\square</span></p>
<p>下面证明奇异积分的 <span class="tex-math">L^\infty \to \mathrm{BMO}</span> 有界性。</p>
<p><strong>定理 4.1.3</strong><span class="tex-math">T</span> 为 Calderón–Zygmund 奇异积分算子，则 <span class="tex-math">\forall</span> 有界、紧支函数 <span class="tex-math">f</span>，<span class="tex-math">Tf \in \mathrm{BMO}</span>，且 <span class="tex-math tex-display">\|Tf\|_* \le C \|f\|_{L^\infty}.</span></p>
<p><strong>证明：</strong> 固定一个方体 <span class="tex-math">Q</span>，设中心为 <span class="tex-math">c_Q</span>，<span class="tex-math">Q^* := 2\sqrt{d}\, Q</span>。令 <span class="tex-math">f_1 = f \chi_{Q^*}</span>，<span class="tex-math">f_2 = f - f_1</span>，<span class="tex-math">a = Tf_2(c_Q)</span>。要估计的是： <span class="tex-math tex-display">\begin{align*}
  \frac{1}{|Q|} \int_Q |Tf(x) - a|\,\mathrm{d}x
  &amp;\le \frac{1}{|Q|} \int_Q |Tf_1(x)|\,\mathrm{d}x + \frac{1}{|Q|} \int_Q |Tf_2(x) - Tf_2(c_Q)|\,\mathrm{d}x \\
  &amp;\le \left( \frac{1}{|Q|} \int_Q |Tf_1(x)|^2 \,\mathrm{d}x \right)^{1/2} \\
  &amp;\quad + \frac{1}{|Q|} \int_Q \left| \int_{\mathbb{R}^d \setminus Q^*} \bigl(K(x - y) - K(c_Q - y)\bigr) f(y)\,\mathrm{d}y \right| \,\mathrm{d}x \\
  &amp;\overset{T:\, L^2 \to L^2\text{有界}}{\le}
     C \left( \frac{1}{|Q|} \int_{Q^*} |f(x)|^2 \,\mathrm{d}x \right)^{1/2} \\
  &amp;\quad + \frac{1}{|Q|} \int_Q \int_{\mathbb{R}^d \setminus Q^*} |K(x - y) - K(c_Q - y)|\,\mathrm{d}y\,\mathrm{d}x \cdot \|f\|_\infty \\
  &amp;\le C \|f\|_{L^\infty}.
\end{align*}</span></p>
<p><strong>注</strong>定理 4.1.3 对“有界函数在 C–Z 算子下的像”这一问题给出了一部分结果。然而，紧支、有界函数在 <span class="tex-math">L^\infty</span> 中并不稠密，我们不能使用连续性方法将其延拓到 <span class="tex-math">L^\infty</span> 上，所以需要另辟蹊径。</p>
<p>设 <span class="tex-math">f</span> 有界，<span class="tex-math">Q</span> 为 <span class="tex-math">\mathbb{R}^d</span> 中以 <span class="tex-math">0</span> 为中心的一个方体，<span class="tex-math">Q^* = 2\sqrt{d}\, Q</span>。<span class="tex-math">f = f_1 + f_2</span> 如上，则 <span class="tex-math">f_1 \in L^\infty</span> 且紧支，<span class="tex-math">Tf_1</span> 良定且属于 <span class="tex-math">L^2</span>，<span class="tex-math">\therefore</span> a.e. 有限。<span class="tex-math">\forall x \in Q</span>，令 <span class="tex-math tex-display">Tf(x) = Tf_1(x) + \int_{\mathbb{R}^d} \bigl(K(x - y) - K(-y)\bigr) f_2(y)\,\mathrm{d}y.</span> <span class="tex-math">Tf(x)</span> 收敛是因为上式 <span class="tex-math">\lesssim \|f\|_\infty \displaystyle\int_{\mathbb{R}^d \setminus Q^*} |K(x - y) - K(-y)|\,\mathrm{d}y</span>。</p>
<p>现设 <span class="tex-math">\bar{Q}</span> 为另一中心在 <span class="tex-math">0</span> 且包含 <span class="tex-math">Q</span> 的方体，则 <span class="tex-math">\forall x \in Q</span>，<span class="tex-math">Tf(x)</span> 有两个定义，一是直接定义，二是按上面的方法。令 <span class="tex-math">\bar{f}_1 = f \chi_{\bar{Q}^*}</span>，<span class="tex-math">\bar{f}_2 = f - \bar{f}_1</span>，则用 <span class="tex-math">Q, \bar{Q}</span> 定义出的 <span class="tex-math">Tf</span> 之差为 <span class="tex-math tex-display">\begin{align*}
  &amp;T(f_1 - \bar{f}_1)(x)
   + \int_{\mathbb{R}^d \setminus Q^*} \bigl(K(x - y) - K(0 - y)\bigr) f(y)\,\mathrm{d}y \\
  &amp;\quad - \int_{\mathbb{R}^d \setminus \bar{Q}^*} \bigl(K(x - y) - K(0 - y)\bigr) f(y)\,\mathrm{d}y \\
  &amp;= -\int_{\bar{Q}^* \setminus Q^*} K(0 - y) f(y)\,\mathrm{d}y,
\end{align*}</span> 它与 <span class="tex-math">x</span> 无关。<span class="tex-math">\therefore</span> 二者只差一个 <span class="tex-math">\mathrm{const}</span>，进而可以视作 <span class="tex-math">\mathrm{BMO}</span> 空间中同一个元素。<span class="tex-math">\therefore</span> 对 <span class="tex-math">f \in L^\infty</span>， <span class="tex-math tex-display">Tf(x) = Tf_1(x) + \int_{\mathbb{R}^d} \bigl(K(x - y) - K(0 - y)\bigr) f_2(y)\,\mathrm{d}y</span> 可以作为 <span class="tex-math">Tf</span> 的定义，且 <span class="tex-math">Tf \in \mathrm{BMO}</span>。</p>
<p>借此，我们可以证明 <span class="tex-math">\log|x| \in \mathrm{BMO}(\mathbb{R})</span>。令 <span class="tex-math">K(x) = \dfrac{1}{\pi x}</span>，对 <span class="tex-math">|x| &lt; a/2</span>， <span class="tex-math tex-display">\begin{align*}
  \pi H f(x)
  &amp;= \mathrm{P.V.}\int_{-a}^{a} \frac{\operatorname{sgn}(y)}{x - y}\,\mathrm{d}y
   + \lim_{A \to \infty} \left( \int_{-A}^{-a} + \int_{a}^{A} \right) \left( \frac{1}{x - y} + \frac{1}{y} \right) \operatorname{sgn}(y)\,\mathrm{d}y \\
  &amp;= 2\log|x| - 2\log(a)
\end{align*}</span> <span class="tex-math tex-display">\Rightarrow H\bigl(\operatorname{sgn}(x)\bigr) = \frac{2}{\pi} \log|x| + C.</span> 而 <span class="tex-math">\operatorname{sgn}(x) \in L^\infty(\mathbb{R})</span>，所以 <span class="tex-math">\log|x| \in \mathrm{BMO}(\mathbb{R})</span>。</p>
<p>这个结果与我们定义 Hilbert 变换的动机一致：因为，的确存在上半平面的全纯函数，其实部在趋于实轴的极限为 <span class="tex-math">\operatorname{sgn}(x)</span>，虚部在趋于实轴的极限为 <span class="tex-math">-\dfrac{2}{\pi}\log|x|</span>。例如： <span class="tex-math tex-display">F(z) = \mathrm{i}\log(\mathrm{i}z) = \mathrm{i}\log(x^2 + y^2)^{1/2} + \operatorname{arctg}(x/y),</span> 令 <span class="tex-math">y \to 0</span>，上式 <span class="tex-math">\to \dfrac{\pi}{2}\operatorname{sgn}(x) + \mathrm{i}\log|x|</span>。</p>
<h3 class="unnumbered" id="mathrmbmo-插值与-johnnirenberg-不等式">§4.2　<span class="tex-math">\mathrm{BMO}</span> 插值与 John–Nirenberg 不等式</h3>
<p>在使用插值定理时，我们往往会先证 <span class="tex-math">L^\infty \to L^\infty</span> 有界性。下面的插值定理表明，<span class="tex-math">L^\infty \to L^\infty</span> 有界可以削弱为 <span class="tex-math">L^\infty \to \mathrm{BMO}</span> 有界。</p>
<p><strong>定理 4.2.1</strong>设 <span class="tex-math">T</span> 为线性算子，<span class="tex-math">L^{p_0}(\mathbb{R}^d) \to L^{p_0}(\mathbb{R}^d)</span> 有界，<span class="tex-math">L^\infty(\mathbb{R}^d) \to \mathrm{BMO}(\mathbb{R}^d)</span> 有界，则 <span class="tex-math">\forall p \in (p_0, \infty)</span>，<span class="tex-math">T</span> 为 <span class="tex-math">L^p \to L^p</span> 有界。</p>
<p>证明该插值定理需要先证如下引理：</p>
<p><strong>引理 4.2.1</strong><span class="tex-math">1 \le p_0 &lt; p &lt; \infty</span> 时，<span class="tex-math">f \in L^{p_0}</span>，则 <span class="tex-math tex-display">\int_{\mathbb{R}^d} M_d f(x)^p \,\mathrm{d}x \le C \int_{\mathbb{R}^d} M^\# f(x)^p \,\mathrm{d}x.</span></p>
<p><strong>定理 4.2.1 的证明：</strong> 如果引理 4.2.1 成立，我们便可用 <span class="tex-math">M_d(Tf)^p</span> 来控制 <span class="tex-math">(Tf)^p</span>，用 <span class="tex-math">(M^\# Tf)^p</span> 来控制 <span class="tex-math">M_d(Tf)^p</span>，再用 <span class="tex-math">M^\#</span> 的 <span class="tex-math">L^p</span> 有界性即可。</p>
<p>具体地，<span class="tex-math">M^\# \circ T</span> 次线性，<span class="tex-math">M^\# \circ T : L^{p_0} \to L^{p_0}</span> 有界。又 <span class="tex-math tex-display">\|M^\#(Tf)\|_{L^\infty} = \|Tf\|_* \le C \|f\|_{L^\infty},</span> <span class="tex-math">\therefore M^\# \circ T : L^\infty \to L^\infty</span> 有界。利用 Marcinkiewicz 插值知道 <span class="tex-math tex-display">M^\# \circ T : L^p \to L^p \text{ 有界},\qquad p_0 &lt; p &lt; \infty.</span> 设 <span class="tex-math">f \in L^p</span> 紧支，则 <span class="tex-math">f \in L^{p_0} \Rightarrow Tf \in L^{p_0}</span>。对 <span class="tex-math">Tf</span> 用引理 4.2.1，再结合 <span class="tex-math">|Tf(x)| \le M_d(Tf)(x)</span> a.e. 即可。</p>
<p>以下只欠证引理 4.2.1。</p>
<p>证明引理 4.2.1 需要一个小技巧，称作“好-<span class="tex-math">\lambda</span> 不等式”，这在我们讲二进极大函数时用过。</p>
<p><strong>断言（Claim）</strong>设 <span class="tex-math">f \in L^{p_0}(\mathbb{R}^d)</span>（对某个 <span class="tex-math">p_0 \in [1, \infty)</span>），则 <span class="tex-math">\forall \gamma &gt; 0,\; \lambda &gt; 0</span>， <span class="tex-math tex-display">\mathcal{L}^d\bigl\{ x \in \mathbb{R}^d \;\big|\; M_d f(x) &gt; 2\lambda,\; M^\# f(x) \le \gamma\lambda \bigr\}
  \le 2^d \gamma\, \mathcal{L}^d\bigl\{ x \in \mathbb{R}^d \;\big|\; M_d f(x) &gt; \lambda \bigr\}.</span></p>
<p>若 Claim 成立，我们用 <span class="tex-math">L^p</span> 范数的分布函数表示：<span class="tex-math">\forall N &gt; 0</span>，令 <span class="tex-math tex-display">I_N = \int_0^N p \lambda^{p-1} \mathcal{L}^d\bigl\{ x \in \mathbb{R}^d \;\big|\; M_d f(x) &gt; \lambda \bigr\} \,\mathrm{d}\lambda,</span> 则 <span class="tex-math tex-display">\begin{align*}
  I_N &amp;\le \frac{p}{p_0} N^{p - p_0} \int_0^N p_0 \lambda^{p_0 - 1} \mathcal{L}^d\bigl\{ x \in \mathbb{R}^d \;\big|\; M_d f(x) &gt; \lambda \bigr\} \,\mathrm{d}\lambda \\
      &amp;\le \frac{p}{p_0} N^{p - p_0} \|M_d f(x)\|_{p_0}^{p_0} \lesssim \|f\|_{p_0}^{p_0} &lt; \infty.
\end{align*}</span> <span class="tex-math">\therefore I_N &lt; \infty</span>。</p>
<p>现： <span class="tex-math tex-display">\begin{align*}
  I_N &amp;= 2^p \int_0^{N/2} p \lambda^{p-1} \mathcal{L}^d\bigl\{ x \in \mathbb{R}^d \;\big|\; M_d f(x) &gt; 2\lambda \bigr\} \,\mathrm{d}\lambda \\
      &amp;\le 2^p \int_0^{N/2} p \lambda^{p-1} \Bigl(
             \mathcal{L}^d\bigl\{ x \in \mathbb{R}^d \;\big|\; M_d f(x) &gt; 2\lambda,\; M^\# f(x) \le \gamma\lambda \bigr\} \\
      &amp;\qquad\qquad\qquad\qquad
           + \mathcal{L}^d\bigl\{ x \in \mathbb{R}^d \;\big|\; M^\# f(x) &gt; \gamma\lambda \bigr\}
           \Bigr)\,\mathrm{d}\lambda \\
      &amp;\overset{\text{Claim}}{\le}
         2^{p+d} \gamma I_N
       + \frac{2^p}{\gamma^p} \int_0^{\gamma N/2} p \lambda^{p-1} \mathcal{L}^d\bigl\{ x \in \mathbb{R}^d \;\big|\; M^\# f(x) &gt; \lambda \bigr\} \,\mathrm{d}\lambda.
\end{align*}</span> 取 <span class="tex-math">\gamma = 2^{-p-d-1}</span>，便有 <span class="tex-math tex-display">I_N \le \frac{2^{p+1}}{\gamma^p} \int_0^{\gamma N/2} p \lambda^{p-1} \mathcal{L}^d\bigl\{ x \in \mathbb{R}^d \;\big|\; M^\# f(x) &gt; \lambda \bigr\} \,\mathrm{d}\lambda.</span> <span class="tex-math">N \to \infty</span> 便得原式。</p>
<p>现在还差 Claim 的证明。</p>
<p><strong>Claim 的证明：</strong> 不妨设 <span class="tex-math">f \ge 0</span>。固定 <span class="tex-math">\lambda, \gamma &gt; 0</span>。对 <span class="tex-math">f</span> 作水平为 <span class="tex-math">\lambda</span> 的 C–Z 分解，则 <span class="tex-math">\{x \in \mathbb{R}^d \mid M_d f(x) &gt; \lambda\}</span> 可以写成一族极大的二进方体的并。设 <span class="tex-math">Q</span> 为其中一个，则只用证： <span class="tex-math tex-display">\mathcal{L}^d\{x \in Q \mid M_d f(x) &gt; 2\lambda,\ M^\# f(x) \le \gamma \lambda\} \le 2^d \gamma |Q|.</span> 设 <span class="tex-math">\widetilde{Q}</span> 为包含 <span class="tex-math">Q</span> 且边长为 <span class="tex-math">Q</span> 的两倍的二进方体。由极大性，有 <span class="tex-math tex-display">f_{\widetilde{Q}} \le \lambda.</span> 进一步，若 <span class="tex-math">x \in Q</span> 且 <span class="tex-math">M_d f(x) &gt; 2\lambda</span>，则 <span class="tex-math">M_d(f \chi_Q)(x) &gt; 2\lambda</span>。对如上 <span class="tex-math">x</span>，由 <span class="tex-math">M_d</span> 的次线性，有 <span class="tex-math tex-display">M_d\big((f - f_{\widetilde{Q}})\chi_Q\big)(x) \overset{M_d\text{ 次线性}}{\ge} M_d(f\chi_Q)(x) - f_{\widetilde{Q}} &gt; \lambda.</span> 由 <span class="tex-math">M_d</span> 弱型 <span class="tex-math">(1,1)</span> 知： <span class="tex-math tex-display">\begin{align*}
  \mathcal{L}^d\big\{x \in Q \mid M_d\big((f - f_{\widetilde{Q}})\chi_Q\big)(x) &gt; \lambda\big\}
  &amp;\le \frac{1}{\lambda} \int_Q |f(x) - f_{\widetilde{Q}}| \,\mathrm{d}x \\
  &amp;\le \frac{2^d |Q|}{\lambda} \frac{1}{|\widetilde{Q}|} \int_{\widetilde{Q}} |f(x) - f_{\widetilde{Q}}| \,\mathrm{d}x \\
  &amp;\le \frac{2^d |Q|}{\lambda} \inf_{x \in Q} M^\# f(x).
\end{align*}</span> 若 <span class="tex-math">\{x \in Q \mid M_d f(x) &gt; 2\lambda,\ M^\# f(x) \le \gamma \lambda\} = \emptyset</span>，结论显然成立；若非空，则 <span class="tex-math">\exists\, x \in Q</span> 使得 <span class="tex-math">M^\# f(x) \le \gamma \lambda</span>，从而 <span class="tex-math">\inf_{x \in Q} M^\# f(x) \le \gamma \lambda</span>，结论亦成立。</p>
<p><strong>注（Rmk）：</strong>实际上，我们还有另一插值定理。</p>
<p><strong>定理 4.2.2</strong>设 <span class="tex-math">T</span> 为次线性算子，<span class="tex-math">T: H^1 \to L^1</span> 有界，且 <span class="tex-math">\exists\, 1 &lt; p_1 \le \infty</span> 使 <span class="tex-math">T</span> 弱 <span class="tex-math">(p_1, p_1)</span> 有界，则 <span class="tex-math">\forall\, p \in (1, p_1)</span>，<span class="tex-math">T: L^p \to L^p</span> 有界。</p>
<p><em>证明略。</em> <span class="tex-math">\square</span></p>
<p>某种程度上来看，定理 4.2.2 充当了定理 4.2.1 的对偶。而 <span class="tex-math">H^1</span>、<span class="tex-math">\mathrm{BMO}</span> 之间的确存在对偶关系。1971 年，Fefferman 和 Stein 证明了：</p>
<p><strong>定理 4.2.3</strong><span class="tex-math">H^1(\mathbb{R}^d)</span> 的对偶是 <span class="tex-math">\mathrm{BMO}(\mathbb{R}^d)</span>。</p>
<p><em>证明见 Stein《调和分析》ch 3。</em> <span class="tex-math">\square</span></p>
<p>下面我们讨论 <span class="tex-math">\mathrm{BMO}</span> 函数的增长速度。</p>
<p><span class="tex-math">L^\infty \subseteq \mathrm{BMO}</span>，但 <span class="tex-math">\mathrm{BMO}</span> 不一定有界，比如 <span class="tex-math">\log\left(\frac{1}{|x|}\right)</span>。在 <span class="tex-math">I = (-a, a)</span> 上，其积分平均为 <span class="tex-math">1 - \log a</span>。对 <span class="tex-math">\forall\, \lambda &gt; 1</span>，有<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a> <span class="tex-math tex-display">\mathcal{L}^1\left\{x \in I \;\middle|\; \left|\log\left(\frac{1}{|x|}\right) - (1 - \log a)\right| &gt; \lambda\right\} = 2a \mathrm{e}^{-\lambda - 1}.</span> 下面证明，某种程度上 <span class="tex-math">\log</span> 阶的增长已是 <span class="tex-math">\mathrm{BMO}</span> 函数可能拥有的最快增长阶数。</p>
<p><strong>定理 4.2.4（John–Nirenberg 不等式）</strong>设 <span class="tex-math">f \in \mathrm{BMO}</span>，则 <span class="tex-math">\exists\, C_1, C_2 &gt; 0</span>（仅与 <span class="tex-math">d</span> 有关），使得对 <span class="tex-math">\mathbb{R}^d</span> 中任给定的方体 <span class="tex-math">Q</span> 及 <span class="tex-math">\forall\, \lambda &gt; 0</span>，有 <span class="tex-math tex-display">\mathcal{L}^d\{x \in Q \mid |f(x) - f_Q| &gt; \lambda\} \le C_1 \mathrm{e}^{-C_2 \lambda / \|f\|_*} \mathcal{L}^d(Q).</span></p>
<p>借助 John–Nirenberg 不等式，我们可以证得：</p>
<p><strong>推论 4.2.2</strong>（原件此处编号误记为 4.1.2）<span class="tex-math">\forall\, p</span>（<span class="tex-math">1 &lt; p &lt; \infty</span>）， <span class="tex-math tex-display">\|f\|_{*,p} := \sup_Q \left( \frac{1}{|Q|} \int_Q |f(x) - f_Q|^p \,\mathrm{d}x \right)^{\frac{1}{p}}</span> 是 <span class="tex-math">\mathrm{BMO}</span> 空间上与 <span class="tex-math">\|\cdot\|_*</span> 等价的范数。</p>
<p><strong>证明：</strong> 只用证 <span class="tex-math">\|f\|_{*,p} \le C_p \|f\|_*</span>，反向是显然的。利用 John–Nirenberg 不等式，有<a href="#fn2" class="footnote-ref" id="fnref2" role="doc-noteref"><sup>2</sup></a> <span class="tex-math tex-display">\int_Q |f(x) - f_Q|^p \,\mathrm{d}x
  = \int_0^\infty p \lambda^{p-1} \mathcal{L}^d\{x \in Q \mid |f(x) - f_Q| &gt; \lambda\} \,\mathrm{d}\lambda
  \le C_1 |Q| \int_0^\infty p \lambda^{p-1} \mathrm{e}^{-C_2 \lambda / \|f\|_*} \,\mathrm{d}\lambda.</span> 令 <span class="tex-math">s = C_2 \lambda / \|f\|_*</span>，则 <span class="tex-math tex-display">\begin{align*}
  \frac{1}{|Q|} \int_Q |f(x) - f_Q|^p \,\mathrm{d}x
  &amp;\le C_1 p \left(\frac{\|f\|_*}{C_2}\right)^p \int_0^\infty s^{p-1} \mathrm{e}^{-s} \,\mathrm{d}s \\
  &amp;= C_1 p \cdot C_2^{-p} \cdot \Gamma(p) \|f\|_*^p.
\end{align*}</span></p>
<p>于是，利用 <span class="tex-math">\mathrm{e}^x</span> 的 Taylor 展开，有：</p>
<p><strong>推论 4.2.3</strong>给定 <span class="tex-math">f \in \mathrm{BMO}</span>，则 <span class="tex-math">\exists\, \lambda &gt; 0</span>，使得 <span class="tex-math">\forall</span> 方体 <span class="tex-math">Q</span>， <span class="tex-math tex-display">\frac{1}{|Q|} \int_Q \mathrm{e}^{\lambda |f(x) - f_Q|} \,\mathrm{d}x &lt; \infty.</span></p>
<p>推论 4.2.2 还能给出一个判别准则。</p>
<p><strong>推论 4.2.4</strong>给定函数 <span class="tex-math">f</span>，设 <span class="tex-math">\exists\, C_1, C_2, K</span>，使得 <span class="tex-math">\forall</span> 方体 <span class="tex-math">Q</span>，<span class="tex-math">\forall\, \lambda &gt; 0</span>， <span class="tex-math tex-display">\mathcal{L}^d\{x \in Q \mid |f(x) - f_Q| &gt; \lambda\} \le C_1 \mathrm{e}^{-C_2 \lambda / K} \mathcal{L}^d(Q),</span> 则 <span class="tex-math">f \in \mathrm{BMO}</span>。</p>
<p><strong>证明：</strong> 只用证 <span class="tex-math">\forall</span> 方体 <span class="tex-math">Q</span>， <span class="tex-math tex-display">\frac{1}{|Q|} \int_Q |f - f_Q| \,\mathrm{d}x &lt; \infty</span> （且上界与 <span class="tex-math">Q</span> 无关）。而 <span class="tex-math">\|\cdot\|_*</span> 与 <span class="tex-math">\|\cdot\|_{*,p}</span> 等价，所以只用证 <span class="tex-math">\forall</span> 方体 <span class="tex-math">Q</span>， <span class="tex-math tex-display">\frac{1}{|Q|} \int_Q |f(x) - f_Q|^p \,\mathrm{d}x &lt; \infty,</span> 即<a href="#fn3" class="footnote-ref" id="fnref3" role="doc-noteref"><sup>3</sup></a> <span class="tex-math tex-display">\begin{align*}
  &amp;\frac{1}{|Q|} \int_0^\infty p \lambda^{p-1} \mathcal{L}^d\{x \in Q \mid |f(x) - f_Q| &gt; \lambda\} \,\mathrm{d}\lambda \\*
  &amp;\qquad \le \frac{1}{\cancel{|Q|}} \int_0^\infty C_1 p \lambda^{p-1} \mathrm{e}^{-C_2 \lambda / K} \cancel{\mathcal{L}^d(Q)} \,\mathrm{d}\lambda &lt; \infty.
\end{align*}</span></p>
<p>下面来证明 John–Nirenberg 不等式，其方法是不断地对“坏区域”作 Calderón–Zygmund 分解，不断地“局部常值化”，来估计 <span class="tex-math">|f(x) - f_Q|</span> 的大小。</p>
<p><strong>定理 4.2.4 的证明：</strong> 不妨设 <span class="tex-math">\|f\|_* = 1</span>，则 <span class="tex-math tex-display">\frac{1}{|Q|} \int_Q |f(x) - f_Q| \,\mathrm{d}x \le 1</span> 对 <span class="tex-math">\forall</span> 方体 <span class="tex-math">Q</span> 成立。</p>
<p>对 <span class="tex-math">f - f_Q</span> 作水平为 <span class="tex-math">2</span> 的 C–Z 分解。注意，与 <span class="tex-math">L^1</span> 函数的 C–Z 分解略有不同的是：分割区域仅是对方体 <span class="tex-math">Q</span> 进行二进分割，以 <span class="tex-math">\frac{1}{|Q|} \int_Q |f - f_Q| \,\mathrm{d}x \le 1</span> 替代了 <span class="tex-math">f \in L^1</span>。</p>
<p>此时，我们可以得到一列二进方体 <span class="tex-math">\{Q_{1,j}\}</span>，使得 <span class="tex-math tex-display">\begin{cases}
    2 &lt; \dfrac{1}{|Q_{1,j}|} \displaystyle\int_{Q_{1,j}} |f(x) - f_Q| \,\mathrm{d}x \le 2^{d+1}, \\[10pt]
    |f(x) - f_Q| \le 2, \qquad x \notin \bigcup\limits_j Q_{1,j}.
  \end{cases}</span> 特别地， <span class="tex-math tex-display">\begin{cases}
    \displaystyle\sum_j |Q_{1,j}| \le \frac{1}{2} \int_Q |f(x) - f_Q| \,\mathrm{d}x \le \frac{1}{2} \mathcal{L}^d(Q), \\[10pt]
    |f_{Q_{1,j}} - f_Q| = \left|\dfrac{1}{|Q_{1,j}|} \displaystyle\int_{Q_{1,j}} \big(f(x) - f_Q\big) \,\mathrm{d}x\right| \le 2^{d+1}.
  \end{cases}</span> 在每个 <span class="tex-math">Q_{1,j}</span> 上，再对 <span class="tex-math">f - f_{Q_{1,j}}</span> 作水平为 <span class="tex-math">2</span> 的 C–Z 分解，<span class="tex-math">\Rightarrow</span> 得到一列方体 <span class="tex-math">\{Q_{1;j,k}\}</span> 满足： <span class="tex-math tex-display">\begin{cases}
    |f_{Q_{1;j,k}} - f_{Q_{1,j}}| \le 2^{d+1}, \\[4pt]
    |f(x) - f_{Q_{1,j}}| \le 2, \qquad \text{若 } x \in Q_{1,j} \setminus \bigcup\limits_k Q_{1;j,k}, \\[6pt]
    \displaystyle\sum_k |Q_{1;j,k}| \le \frac{1}{2} |Q_{1,j}|.
  \end{cases}</span></p>
<p>把对应于 <span class="tex-math">Q_{1,j}</span> 的方体 <span class="tex-math">Q_{1;j,k}</span> 重新编号为 <span class="tex-math">Q_{2,j}</span>，则有 <span class="tex-math tex-display">\sum_j |Q_{2,j}| \le \frac{1}{4} |Q|.</span> 对 <span class="tex-math">\forall\, x \notin \bigcup_j Q_{2,j}</span>（若 <span class="tex-math">x \in Q_{1,j} \setminus \bigcup_k Q_{1;j,k}</span>），有 <span class="tex-math tex-display">\begin{align*}
  |f(x) - f_Q|
  &amp;\le |f(x) - f_{Q_{1,j}}| + |f_{Q_{1,j}} - f_Q| \\
  &amp;\le 2 + 2^{d+1} \le 2^{d+2}.
\end{align*}</span> 不断地重复以上过程，对 <span class="tex-math">\forall\, N</span>，可得一列不交方体 <span class="tex-math">\{Q_{N,j}\}</span>，使得 <span class="tex-math tex-display">\begin{cases}
    |f(x) - f_Q| \le N \cdot 2^{d+1}, \qquad \text{若 } x \notin \bigcup\limits_j Q_{N,j}, \\[6pt]
    \displaystyle\sum_j |Q_{N,j}| \le \frac{|Q|}{2^N}.
  \end{cases}</span> 下面固定 <span class="tex-math">\lambda &gt; 0</span>。设 <span class="tex-math">\lambda \ge 2^{d+1}</span>，取正整数 <span class="tex-math">N</span> 满足 <span class="tex-math">N \cdot 2^{d+1} \le \lambda &lt; (N+1) \cdot 2^{d+1}</span>，则 <span class="tex-math tex-display">\begin{align*}
  \mathcal{L}^d\{x \in Q \mid |f(x) - f_Q| &gt; \lambda\}
  &amp;\le \sum_j |Q_{N,j}| \\*
  &amp;\le \frac{|Q|}{2^N} = \mathrm{e}^{-N \log 2} |Q| \\*
  &amp;\le \mathrm{e}^{-C_2 \lambda} |Q|,
\end{align*}</span> 其中 <span class="tex-math">C_2 = \dfrac{\log 2}{2^{d+2}}</span>。</p>
<p>若 <span class="tex-math">\lambda &lt; 2^{d+1}</span>，则 <span class="tex-math">C_2 \lambda &lt; \log \sqrt{2}</span>，从而 <span class="tex-math tex-display">\begin{align*}
  \mathcal{L}^d\{x \in Q \mid |f(x) - f_Q| &gt; \lambda\}
  &amp;\le |Q| \\
  &amp;\le \mathrm{e}^{\log\sqrt{2} - C_2 \lambda} |Q| \\
  &amp;= \sqrt{2}\, \mathrm{e}^{-C_2 \lambda} |Q|.
\end{align*}</span> <span class="tex-math">\therefore</span> 取 <span class="tex-math">C_1 = \sqrt{2}</span> 即可。</p>
</div>

## §4.3　BMO 空间的交换子刻画

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">T</span> 为 C–Z 奇异积分算子，对一个 <span class="tex-math">b \in L^1_{\mathrm{loc}}(\mathbb{R}^d)</span>，设 <span class="tex-math">M_b f(x) = b(x) f(x)</span>，令 <span class="tex-math">[b, T] = M_b T - T M_b</span>。若 <span class="tex-math">Tf = K * f</span>，则 <span class="tex-math">\forall\, f \in C_c^\infty</span>， <span class="tex-math tex-display">[b, T]f(x) = \int_{\mathbb{R}^d} \big(b(x) - b(y)\big) K(x - y) f(y) \,\mathrm{d}y, \qquad \forall\, x \notin \operatorname{Spt}(f).</span> 显见，若 <span class="tex-math">b \in L^\infty</span>，则 <span class="tex-math">[b, T]: L^p \to L^p</span> 有界（<span class="tex-math">1 &lt; p &lt; \infty</span>）。此时，<span class="tex-math">M_b T</span>、<span class="tex-math">T M_b</span> 也有界，所以我们可以猜测 <span class="tex-math">[b, T]</span> 也 <span class="tex-math">L^p \to L^p</span> 有界。但由于 <span class="tex-math">T</span> 有 cancellation 条件，我们对 <span class="tex-math">b</span> 的要求可以放宽。</p>
<p>1976 年 Coifman、Rochberg、Weiss 证明了如下结果，并于 1978 年由 S. Janson 完善：</p>
<p><strong>定理 4.3.1</strong><span class="tex-math">[b, T]: L^p \to L^p</span> 有界（<span class="tex-math">1 &lt; p &lt; \infty</span>）<span class="tex-math">\Longleftrightarrow b \in \mathrm{BMO}</span>。</p>
<p>我们只证 <span class="tex-math">\Longleftarrow</span>。</p>
<p><strong>证明：</strong> 不妨设 <span class="tex-math">\|b\|_* \le 1</span>，<span class="tex-math">A = 1</span>。固定 <span class="tex-math">f \in \mathcal{S}(\mathbb{R}^d)</span>。要证：<span class="tex-math">\forall\, 1 &lt; r &lt; \infty</span>， <span class="tex-math tex-display">\begin{equation*}
  M^\#\big([T, b]f\big) \le C_{r,d}\big(M_r(Tf) + M_r(f)\big), \tag{$*$}
\end{equation*}</span> 其中 <span class="tex-math tex-display">M_r(f)(x) = \sup_{Q \ni x} \left(\fint_Q |f|^r \,\mathrm{d}y\right)^{\frac{1}{r}},</span> 且 <span class="tex-math">M_r: L^p \to L^p</span> 有界（<span class="tex-math">1 &lt; r &lt; p &lt; \infty</span>）。</p>
<p><span class="tex-math">\therefore</span> 若 <span class="tex-math">(*)</span> 成立，则 <span class="tex-math">\|M^\#([T, b]f)\|_p \lesssim_{d,p} \|f\|_p</span>。再由 <span class="tex-math">\|M_d f\|_p \lesssim_{p,d} \|M^\# f\|_p</span>，便有 <span class="tex-math">\forall\, f \in \mathcal{S}(\mathbb{R}^d)</span>， <span class="tex-math tex-display">\|[T, b]f\|_p \lesssim \|f\|_p.</span></p>
<p>为证 <span class="tex-math">(*)</span>，我们任固定一个方体 <span class="tex-math">Q</span>，并不妨设 <span class="tex-math">Q</span> 的中心为 <span class="tex-math">0</span>。记 <span class="tex-math tex-display">Q^* := 2\sqrt{d}\,Q,</span> 则 <span class="tex-math tex-display">\begin{align*}
  [T, b]f &amp;= T\big((b - b_{Q^*}) f_1\big) + T\big((b - b_{Q^*}) f_2\big) - (b - b_{Q^*}) Tf \\*
          &amp;=: g_1 + g_2 + g_3,
\end{align*}</span> 其中 <span class="tex-math">f_1 = \chi_{Q^*} f</span>，<span class="tex-math">f_2 = f - f_1</span>。</p>
<p>那么<a href="#fn4" class="footnote-ref" id="fnref4" role="doc-noteref"><sup>4</sup></a>：</p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p><span class="tex-math">\begin{aligned}[t]
    \fint_Q |g_3(x)| \,\mathrm{d}x
    &amp;\le \left(\fint_Q |b - b_{Q^*}|^{r'} \,\mathrm{d}x\right)^{\frac{1}{r'}} \left(\fint_Q |Tf|^r \,\mathrm{d}x\right)^{\frac{1}{r}} \\
    &amp;\le C \inf_Q M_r(Tf).
  \end{aligned}</span></p>
</dd>
<dt><span>②</span></dt>
<dd>
<p><span class="tex-math">\forall\, 1 &lt; s &lt; r</span>，由 <span class="tex-math">T: L^s \to L^s</span> 有界， <span class="tex-math tex-display">\begin{align*}
    \fint_Q |g_1(x)| \,\mathrm{d}x
    &amp;\le \left(\fint_Q |g_1(x)|^s \,\mathrm{d}x\right)^{\frac{1}{s}} \\
    &amp;\le C \left(\fint_{Q^*} |b - b_{Q^*}|^s |f(x)|^s \,\mathrm{d}x\right)^{\frac{1}{s}} \\
    &amp;\le C \inf_Q M_r f.
\end{align*}</span></p>
</dd>
<dt><span>③</span></dt>
<dd>
<p>令 <span class="tex-math">a_Q = T\big((b - b_{Q^*}) f_2\big)(0)</span>，则 <span class="tex-math tex-display">\begin{align*}
    \fint_Q |g_2(x) - a_Q| \,\mathrm{d}x
    &amp;\le C \fint_Q \int_{(Q^*)^c} |K(x - y) - K(0 - y)|\, |b(y) - b_{Q^*}|\, |f(y)| \,\mathrm{d}y \,\mathrm{d}x \\
    &amp;\le C \sum_{\ell \ge 0} \int_{2^{\ell+1} Q^* \setminus 2^\ell Q^*} 2^{-\ell(d+\delta)} |b(y) - b_{Q^*}|\, |f(y)| \,\mathrm{d}y \\
    &amp;\le C \sum_{\ell \ge 0} 2^{-\ell \delta} \left(\fint_{2^{\ell+1} Q^*} |b(y) - b_{Q^*}|^{r'} \,\mathrm{d}y\right)^{\frac{1}{r'}} \left(\fint_{2^{\ell+1} Q^*} |f(y)|^r \,\mathrm{d}y\right)^{\frac{1}{r}} \\
    &amp;\le C \sum_{\ell \ge 0} (\ell + 1) \cdot 2^{-\ell \delta} \inf_Q M_r f \le C \inf_Q M_r f.
\end{align*}</span></p>
</dd>
</dl>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原件此处集合写作 <span class="tex-math">\{x \in \mathbb{R}\mid \cdots\}</span>，按前句上下文应限于 <span class="tex-math">I = (-a, a)</span> 上。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn2"><p>原件此行简记为 <span class="tex-math">\int_Q |f(x) - f_Q|^p \,\mathrm{d}x = \int_0^\infty p \lambda^{p-1} \mathrm{e}^{-C_2 \lambda / \|f\|_*} \,\mathrm{d}\lambda</span>，略去分布函数表示与常数 <span class="tex-math">C_1 |Q|</span>。<a href="#fnref2" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn3"><p>原件此处集合笔误写作 <span class="tex-math">\{x \in \mathbb{R}^d \mid |f(x) - f_Q| &gt; \lambda\}</span>。<a href="#fnref3" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn4"><p>原件在下列三项的局部推导中将 <span class="tex-math">b_{Q^*}</span> 简记为 <span class="tex-math">b_Q</span>，并隐含按伸缩不变性归一化 <span class="tex-math">|Q| = 1</span>（从而第 3 项由核的光滑性直接得到 <span class="tex-math">2^{-\ell(d+\delta)}</span>）；第 3 项末行 <span class="tex-math">(\ell + 1)</span> 在原件中简记为 <span class="tex-math">\ell</span>。<a href="#fnref4" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
