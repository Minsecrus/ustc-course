---
pageClass: material-page
title: "Evans 第 7 章习题解答　线性演化方程"
---

# Evans 第 7 章习题解答　线性演化方程

<div class="exam-links">

[全部资料](/materials/) · [微分方程 2（现代偏微分方程）](/math/modern-pde/) · [配套课程笔记](/materials/evans-7) · [下载 PDF（213 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/notes/pdf/evans-7-exercises.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/notes/evans-7-exercises.tex)

</div>

> **习题解答**　第 1–16 题，含抛物型方程与双曲型方程的估计。 据 zhangjy9610.me 收录的 USTC 学习资料排印。第 6 题保留了错误尝试与修正，第 10 题附有更正。

<div class="exam-body" v-pre>
<p><span><em>原作者注：这个文档比较模糊，清晰版可以在我的知乎主页上找到（知乎搜索用户名 yx3x）。我的原稿放在家里没带在身边。</em></span></p>
</div>

## 习题与解答

### 习题 7.1

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{equation*}
\begin{cases}
u_t - \Delta u = f &amp; \text{in } U_T, \\[2pt]
\dfrac{\partial u}{\partial \nu} = 0 &amp; \text{on } \partial U \times [0, T], \\[6pt]
u = g &amp; \text{on } U \times \{t = 0\}.
\end{cases}
\qquad \text{至多一个光滑解。}
\end{equation*}</span></p>
<p><strong>证明：</strong> 设 <span class="tex-math">u_1, u_2</span> 为原方程 <span class="tex-math">2</span> 个光滑解，<span class="tex-math">v = u_1 - u_2</span>，要证 <span class="tex-math">v = 0</span>。</p>
<p><span class="tex-math">v</span> 满足 <span class="tex-math tex-display">\begin{equation*}
\begin{cases}
v_t - \Delta v = 0 &amp; \text{in } U_T, \\[2pt]
\dfrac{\partial v}{\partial \nu} = 0 &amp; \text{on } \partial U \times [0, T], \\[6pt]
v = 0 &amp; \text{on } U \times \{t = 0\}.
\end{cases}
\end{equation*}</span> 两边乘以 <span class="tex-math">v</span>，积分得 <span class="tex-math tex-display">\begin{equation*}
\frac{1}{2}\frac{\mathrm{d}}{\mathrm{d}t}\|v(t)\|_{L^2}^2 - \int_U v \Delta v = 0.
\end{equation*}</span> <span class="tex-math tex-display">\begin{equation*}
\xRightarrow{\text{分部积分}} \frac{1}{2}\frac{\mathrm{d}}{\mathrm{d}t}\|v(t)\|_{L^2}^2 = -\int_U |\nabla v|^2\,\mathrm{d}x \le 0.
\end{equation*}</span> 又 <span class="tex-math">\|v(0)\|_{L^2}^2 = 0</span>，故 <span class="tex-math">\forall\, t \in (0, T]</span>，<span class="tex-math">\|v(t)\|_{L^2}^2 \le 0</span>， <span class="tex-math tex-display">\begin{equation*}
\implies \|v(t)\|_{L^2} = 0 \xRightarrow[\,v \in C^\infty\,]{} v = 0 \quad \text{in } [0, T].
\end{equation*}</span></p>
</div>

### 习题 7.2

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u</span> 是如下方程的光滑解： <span class="tex-math tex-display">\begin{equation*}
\begin{cases}
u_t - \Delta u = 0 &amp; \text{in } U \times (0, \infty), \\
u = 0 &amp; \text{on } \partial U \times [0, \infty), \\
u = g &amp; \text{on } U \times \{t = 0\}.
\end{cases}
\end{equation*}</span> 证明：<span class="tex-math">\|u(\cdot, t)\|_{L^2(U)} \le e^{-\lambda_1 t}\|g\|_{L^2(U)}</span>，其中 <span class="tex-math">\lambda_1 &gt; 0</span> 是 <span class="tex-math">-\Delta</span> 的主特征值。</p>
<p><strong>证明：</strong> 方程两边乘以 <span class="tex-math">u</span>，积分得 <span class="tex-math tex-display">\begin{equation*}
\frac{1}{2}\frac{\mathrm{d}}{\mathrm{d}t}\|u(t)\|_{L^2}^2 = -\int_U |\nabla u|^2\,\mathrm{d}x.
\end{equation*}</span> 又 <span class="tex-math tex-display">\begin{equation*}
\lambda_1 = \inf_{\substack{u \in H_0^1(U) \\ u \neq 0}} \frac{\|\nabla u\|_{L^2}^2}{\|u\|_{L^2}^2},
\end{equation*}</span> 故 <span class="tex-math tex-display">\begin{equation*}
\frac{1}{2}\frac{\mathrm{d}}{\mathrm{d}t}\|u(t)\|_{L^2}^2 \le -\lambda_1 \|u(t)\|_{L^2}^2.
\end{equation*}</span> 由 Gronwall 不等式， <span class="tex-math tex-display">\begin{align*}
\|u(t)\|_{L^2}^2 &amp;\le e^{-2\lambda_1 t}\|u(0)\|_{L^2}^2 \\
&amp;= e^{-2\lambda_1 t}\|g\|_2^2.
\end{align*}</span></p>
</div>

### 习题 7.3

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u</span> 为 <span class="tex-math tex-display">\begin{equation*}
\begin{cases}
\partial_t u + L u = 0 &amp; \text{in } U_T, \\
u = 0 &amp; \text{on } \partial U \times [0, T], \\
u = g &amp; \text{on } U \times \{t = 0\}
\end{cases}
\end{equation*}</span> 的光滑解，其中 <span class="tex-math">L</span> 为二阶椭圆算子；<span class="tex-math">v</span> 为 <span class="tex-math tex-display">\begin{equation*}
\begin{cases}
\partial_t v - L^* v = 0 &amp; \text{in } U_T, \\
v = 0 &amp; \text{on } \partial U \times [0, T], \\
v = h &amp; \text{on } U \times \{t = T\}
\end{cases}
\end{equation*}</span> 的光滑解。</p>
<p>求证：<span class="tex-math">\displaystyle\int_U g(x) v(x, 0)\,\mathrm{d}x = \int_U u(x, T) h(x)\,\mathrm{d}x</span>.</p>
<p><strong>证明：</strong> <span class="tex-math tex-display">\begin{equation*}
\int_U \bigl(u(x, T) h(x) - g(x) v(x, 0)\bigr)\,\mathrm{d}x = \int_U \bigl(u(x, T) v(x, T) - u(x, 0) v(x, 0)\bigr)\,\mathrm{d}x.
\end{equation*}</span> 显然，这是关于 <span class="tex-math">t</span> 分部积分出来的边界项。 <span class="tex-math tex-display">\begin{align*}
\text{上式} &amp;= \int_0^T \int_U \bigl((\partial_t u)\cdot v + (\partial_t v)\cdot u\bigr)\,\mathrm{d}x\,\mathrm{d}t \\
&amp;\stackrel{\langle Lu, v \rangle = \langle u, L^* v \rangle}{=} \int_0^T \int_U \bigl((\partial_t u)\cdot v + Lu\cdot v - u L^* v + \partial_t v\cdot u\bigr)\,\mathrm{d}x\,\mathrm{d}t \\
&amp;= \int_0^T \int_U \Bigl(\underbrace{(\partial_t u + Lu)}_{=0} v + u\cdot \underbrace{(\partial_t v - L^* v)}_{=0}\Bigr)\,\mathrm{d}x\,\mathrm{d}t = 0.
\end{align*}</span></p>
</div>

### 习题 7.4 (Galerkin Method for Poisson)

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f \in L^2(U)</span>，<span class="tex-math">u_m = \sum_{k=1}^m d_m^k w_k</span> solves <span class="tex-math tex-display">\begin{equation*}
\int_U D u_m \cdot D w_k\,\mathrm{d}x = \int_U f\cdot w_k\,\mathrm{d}x, \qquad 1 \le k \le m.
\end{equation*}</span> 证明：<span class="tex-math">\{u_m\}</span> 存在子列，在 <span class="tex-math">H_0^1(U)</span> 中弱收敛于 <span class="tex-math tex-display">\begin{equation*}
\begin{cases}
-\Delta u = f &amp; \text{in } U, \\
u = 0 &amp; \text{on } \partial U
\end{cases}
\end{equation*}</span> 的弱解。</p>
<p><strong>证明：</strong> <strong>Step 1：</strong><span class="tex-math">\{u_m\}</span> 在 <span class="tex-math">H_0^1</span> 中一致有界。</p>
<p>将 <span class="tex-math">\displaystyle\int_U D u_m \cdot D w_k\,\mathrm{d}x = \int_U f\cdot w_k\,\mathrm{d}x</span> 两边乘以 <span class="tex-math">d_m^k</span>，对 <span class="tex-math">k</span> 求和有 <span class="tex-math tex-display">\begin{equation*}
C\|u_m\|_{H_0^1}^2 \le \|D u_m\|_{L^2}^2 = \int_U f u_m\,\mathrm{d}x \le \|f\|_2 \|u_m\|_{H_0^1} \le \varepsilon \|u_m\|_{H_0^1}^2 + C(\varepsilon)\|f\|_{L^2}^2.
\end{equation*}</span> 取 <span class="tex-math">\varepsilon</span> 充分小 <span class="tex-math">\implies \|u_m\|_{H_0^1} \le C\|f\|_{L^2}</span>。</p>
<p><strong>Step 2：</strong>存在子列 <span class="tex-math">u_{m_k} \rightharpoonup u</span> in <span class="tex-math">H_0^1(U)</span>，<span class="tex-math">D u_{m_k} \rightharpoonup v</span> in <span class="tex-math">L^2(U)</span>。</p>
<p>问：<span class="tex-math">v \stackrel{\text{a.e.}}{=} D u</span>？对 <span class="tex-math">\forall\, \varphi \in C_c^\infty</span>：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/evans-7-exercises-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>由此可得 <span class="tex-math">v = D u</span> a.e.，且 <span class="tex-math">u</span> 为原方程的弱解。</p>
</div>

### 习题 7.5

<div class="exam-body" v-pre>
<p>设 <span class="tex-math tex-display">\begin{equation*}
\begin{cases}
\mathbf{u}_k \rightharpoonup \mathbf{u} &amp; \text{in } L^2(0, T; H_0^1(U)), \\
\mathbf{u}_k' \rightharpoonup \mathbf{v} &amp; \text{in } L^2(0, T; H^{-1}(U)).
\end{cases}
\end{equation*}</span> 证明：<span class="tex-math">\mathbf{u}' = \mathbf{v}</span> in <span class="tex-math">L^2(0, T; H^{-1}(U))</span>.</p>
<p><strong>证明：</strong> 我们断言：</p>
<p><strong>Claim：</strong>对任意 <span class="tex-math">\phi \in C_c^\infty(0, T)</span>，<span class="tex-math">w \in H_0^1(U)</span>，成立： <span class="tex-math tex-display">\begin{equation*}
\left\langle \int_0^T \phi'(t)\mathbf{u}(t)\,\mathrm{d}t, w \right\rangle = \left\langle -\int_0^T \mathbf{v}(t)\phi(t)\,\mathrm{d}t, w \right\rangle,
\end{equation*}</span> 其中 <span class="tex-math">\langle \cdot, \cdot \rangle</span> 代表 <span class="tex-math">H^{-1}(U), H_0^1(U)</span> 中元素之间的作用（pairing）。</p>
<p>若 Claim 获证，那么在 <span class="tex-math">H^{-1}(U)</span> 中（即作为 <span class="tex-math">H_0^1(U)</span> 上的连续线性泛函）成立： <span class="tex-math tex-display">\begin{equation*}
\int_0^T \phi'(t)\mathbf{u}(t)\,\mathrm{d}t = -\int_0^T \mathbf{v}(t)\phi(t)\,\mathrm{d}t.
\end{equation*}</span> 再由时间弱导数定义知 <span class="tex-math tex-display">\begin{equation*}
\int_0^T \phi'(t)\mathbf{u}(t)\,\mathrm{d}t = -\int_0^T \mathbf{u}'(t)\phi(t)\,\mathrm{d}t.
\end{equation*}</span> 这样就有 <span class="tex-math">\mathbf{u}' = \mathbf{v}</span> in <span class="tex-math">L^2(0, T; H^{-1}(U))</span>.</p>
<p>Claim 的证明仍然由直接计算可得：注意到 <span class="tex-math">t \mapsto \pi(t)w \in L^2(0, T; H_0^1)</span>（注：原稿印作 <span class="tex-math">\pi(t)</span>，意为 <span class="tex-math">\phi(t)</span> 或 <span class="tex-math">\phi'(t)</span>），那么： <span class="tex-math tex-display">\begin{align*}
\left\langle \int_0^T \phi'(t)\mathbf{u}(t)\,\mathrm{d}t, w \right\rangle
&amp;= \int_0^T \langle \phi'(t)\mathbf{u}(t), w \rangle\,\mathrm{d}t \\
&amp;= \int_0^T \langle \mathbf{u}(t), \phi'(t)w \rangle\,\mathrm{d}t \\
\bigl(\mathbf{u}_k \rightharpoonup \mathbf{u} \text{ in } L^2(0, T; H_0^1(U))\bigr) \quad
&amp;= \lim_{k\to\infty} \int_0^T \langle \mathbf{u}_k(t), \phi'(t)w \rangle\,\mathrm{d}t \\
&amp;= \lim_{k\to\infty} \int_0^T \langle \mathbf{u}_k(t)\phi'(t), w \rangle\,\mathrm{d}t \\
&amp;= \lim_{k\to\infty} \left\langle \int_0^T \mathbf{u}_k(t)\phi'(t)\,\mathrm{d}t, w \right\rangle \\
&amp;= -\lim_{k\to\infty} \left\langle \int_0^T \mathbf{u}_k'(t)\phi(t)\,\mathrm{d}t, w \right\rangle \\
&amp;= -\lim_{k\to\infty} \int_0^T \langle \mathbf{u}_k'(t)\phi(t), w \rangle\,\mathrm{d}t \\
\bigl(\mathbf{u}_k' \rightharpoonup \mathbf{v} \text{ in } L^2(0, T; H^{-1}(U))\bigr) \quad
&amp;= -\int_0^T \langle \mathbf{v}(t), \phi(t)w \rangle\,\mathrm{d}t \\
&amp;= \left\langle -\int_0^T \mathbf{v}(t)\phi(t)\,\mathrm{d}t, w \right\rangle.
\end{align*}</span></p>
</div>

### 习题 7.6

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">H</span> 是 Hilbert 空间，<span class="tex-math">u_k \rightharpoonup u</span> in <span class="tex-math">L^2(0, T; H)</span>，<span class="tex-math">\operatorname*{ess\,sup}_{0\le t\le T} \|u_k(t)\| \le C</span>，<span class="tex-math">\forall\, k \in \mathbb{Z}_+</span>。</p>
<p>证明：<span class="tex-math">\displaystyle\operatorname*{ess\,sup}_{0\le t\le T} \|u(t)\| \le C</span>。</p>
<p><strong>【原稿前半部分：错误尝试与作者红笔批注】</strong></p>
<p>先证：<span class="tex-math">\forall\, 0 \le a \le b \le T</span>，<span class="tex-math">v \in H</span>，有 <span class="tex-math tex-display">\begin{equation*}
\text{(hint)} \qquad \int_a^b (v, u_k(t))\,\mathrm{d}t \le C\|v\|\cdot |b - a|. \quad \text{（显然）}
\end{equation*}</span> 若 hint 成立，则 <span class="tex-math tex-display">\begin{equation*}
\frac{1}{b - a}\int_a^b (v, u_k(t))\,\mathrm{d}t \le C\|v\|.
\end{equation*}</span> 这样，由 Lebesgue 微分定理，对 a.e. <span class="tex-math">t \in [0, T]</span>（<span class="tex-math">t</span> 是 <span class="tex-math">[a, b]</span> 中点）成立： <span class="tex-math tex-display">\begin{equation*}
|\langle u_k(t), v \rangle| \le C\|v\|.
\end{equation*}</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/evans-7-exercises-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p><span class="blank"></span></p>
<p><strong>【原稿后半部分：正确证明】</strong></p>
<p><span class="tex-math">H</span> 为 Hilbert 空间，<span class="tex-math">u_k \rightharpoonup u</span> in <span class="tex-math">L^2(0, T; H)</span>，且 <span class="tex-math">\operatorname*{ess\,sup}_{0\le t\le T}\|u_k(t)\| \le C</span>，<span class="tex-math">\forall\, k \in \mathbb{Z}_+</span>。</p>
<p>求证：<span class="tex-math">\displaystyle\operatorname*{ess\,sup}_{0\le t\le T}\|u(t)\| \le C</span>。</p>
<p><strong>证明：</strong> 设 <span class="tex-math">f_{a,b}(v) = \displaystyle\int_a^b (v, u(t))\,\mathrm{d}t</span>。显然，<span class="tex-math">f_{a,b} \in L^2(0, T; H)</span>。</p>
<p>故 <span class="tex-math tex-display">\begin{equation*}
\lim_{k\to\infty} f_{a,b}(u_k) = f_{a,b}(u) = \int_a^b (u(t), u(t))\,\mathrm{d}t.
\end{equation*}</span> 而 <span class="tex-math tex-display">\begin{align*}
f_{a,b}(u_k) &amp;= \int_a^b (u_k(t), u(t))\,\mathrm{d}t \\
&amp;\le C\int_a^b \|u(t)\|_H\,\mathrm{d}t \\
&amp;\le C\sqrt{b - a}\,\bigl\|\|u(t)\|_H\bigr\|_{L^2_t(a, b)}.
\end{align*}</span> 于是 <span class="tex-math tex-display">\begin{align*}
\xRightarrow{k\to\infty} \quad &amp; \int_a^b \|u(t)\|_H^2\,\mathrm{d}t \le C^2(b - a), \qquad \forall\, a, b \in [0, T] \\
\xRightarrow[\substack{\text{除以 } b-a\text{，令 } b\to a\\ \text{用 Lebesgue 微分定理即可}}]{} \quad &amp; \|u(t)\|_H \le C \qquad \text{a.e. } t \in [0, T].
\end{align*}</span></p>
</div>

### 习题 7.7

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u</span> 是光滑解： <span class="tex-math tex-display">\begin{equation*}
\begin{cases}
u_t - \Delta u + c u = 0 &amp; \text{in } U \times (0, \infty), \\
u = 0 &amp; \text{on } \partial U \times [0, \infty), \\
u = g &amp; \text{on } U \times \{t = 0\},
\end{cases}
\end{equation*}</span> 且函数 <span class="tex-math">c</span> 满足 <span class="tex-math">c \ge \gamma &gt; 0</span>。证明：<span class="tex-math">|u(x, t)| \le C e^{-\gamma t}</span>。</p>
<p><strong>证明：</strong> 设 <span class="tex-math">v = e^{\gamma t} u</span>，则 <span class="tex-math tex-display">\begin{align*}
\partial_t v - \Delta v + c v &amp;= \gamma e^{\gamma t} u + e^{\gamma t} u_t - e^{\gamma t}\Delta u + c e^{\gamma t} u \\
&amp;= \gamma v + \bigl(\underbrace{(\partial_t - \Delta + c)u}_{=0}\bigr) e^{\gamma t} \\
&amp;= \gamma v.
\end{align*}</span> 故 <span class="tex-math tex-display">\begin{equation*}
\begin{cases}
\partial_t v - \Delta v + \underbrace{(c - \gamma)}_{\ge 0} v = 0 &amp; \text{in } U \times (0, \infty), \\
v = 0 &amp; \text{on } \partial U \times [0, \infty), \\
v = g &amp; \text{on } U \times \{t = 0\}.
\end{cases}
\end{equation*}</span> 由弱极大值原理，对 <span class="tex-math">\forall\, (x, t) \in U_T</span>， <span class="tex-math tex-display">\begin{align*}
|v(x, t)| = e^{\gamma t}|u(x, t)| &amp;\le \sup_{\Gamma_T} |v(x, t)| \\
&amp;= \sup_{x \in U} |g(x)|.
\end{align*}</span> 从而 <span class="tex-math">|u(x, t)| \le e^{-\gamma t}\|g\|_{L^\infty}</span>。</p>
</div>

### 习题 7.8

<div class="exam-body" v-pre>
<p>若 <span class="tex-math">u</span> 是 7 中方程的光滑解，<span class="tex-math">g \ge 0</span>，<span class="tex-math">c</span> 有界但不一定非负，证明 <span class="tex-math">u \ge 0</span>。</p>
<p><strong>证明：</strong> 令 <span class="tex-math">v = e^{-(\|c\|_{L^\infty} + 1)t} u</span>。同 7 可得 <span class="tex-math tex-display">\begin{equation*}
\begin{cases}
\partial_t v - \Delta v + \bigl(c + \|c\|_{L^\infty} + 1\bigr) v = 0 &amp; \text{in } U \times (0, \infty), \\
v = 0 &amp; \text{on } \partial U \times [0, \infty), \\
v = g &amp; \text{on } U \times \{t = 0\}.
\end{cases}
\end{equation*}</span> 由弱极大值原理， <span class="tex-math tex-display">\begin{equation*}
\min_{\overline{U}_T} v \ge -\max_{\Gamma_T} u^- = -\max_U g^-.
\end{equation*}</span> 由 <span class="tex-math">g \ge 0 \implies g^- \equiv 0 \implies \displaystyle\min_{\overline{U}_T} v \ge 0 \implies \min_{\overline{U}_T} u \ge 0</span>。</p>
</div>

### 习题 7.9

<div class="exam-body" v-pre>
<p>证明 7.1.3 中的 (54)，7.2.3 中的 (59)。</p>
<p><strong>Proof：</strong></p>
<p>(54) 是什么？<span class="tex-math">\forall\, u \in H^2(U) \cap H_0^1(U)</span>，成立： <span class="tex-math tex-display">\begin{equation*}
\beta \|u\|_{H^2}^2 \le (L u, -\Delta u) + \gamma \|u\|_{L^2(U)}^2 \qquad (\exists\, \beta &gt; 0,\, \gamma &gt; 0).
\end{equation*}</span> 实际用上的只是对 Galerkin 逼近序列用此不等式。</p>
<p>在此，为了方便，我们设 <span class="tex-math">L u = -\sum_{i,j=1}^n \partial_j(a^{ij}\partial_i u)</span>，且 <span class="tex-math tex-display">\begin{equation*}
u \in C^\infty, \qquad u|_{\partial U} = 0, \qquad \underline{\Delta u|_{\partial U} = 0}\quad \text{（在实际构造中 $\Delta u_m = 0$ on $\partial U$）}.
\end{equation*}</span> 要证： <span class="tex-math tex-display">\begin{equation*}
-\int_U \sum_{i,j} a^{ij}\partial_i u\,\partial_j(\Delta u)\,\mathrm{d}x \ge \frac{\theta}{2}\int_U |D^2 u|^2\,\mathrm{d}x - C\int_U |u|^2\,\mathrm{d}x.
\end{equation*}</span></p>
<p><strong>① <u>出现三阶导</u>，希望分部积分。</strong></p>
<p>分部积分可得： <span class="tex-math tex-display">\begin{align*}
-\sum_{i,j}\int_U a^{ij}\partial_i u\,\partial_j(\Delta u)
&amp;= -\sum_{i,j}\int_U a^{ij}\partial_i u\,\nabla\cdot(\nabla \partial_j u)\,\mathrm{d}x \\
&amp;= \sum_{i,j}\int_U \nabla(a^{ij}\partial_i u)\cdot (\partial_j \nabla u)\,\mathrm{d}x - \sum_{i,j}\int_{\partial U} a^{ij}\partial_i u\cdot (\partial_j \nabla u)\cdot \vec{n}\,\mathrm{d}S \\
&amp;= \sum_{i,j,k}\left(\int_U a^{ij}\partial_{ik}u\,\partial_{jk}u\,\mathrm{d}x + \int_U \partial_k a^{ij}\,\partial_i u\,\partial_{jk}u\,\mathrm{d}x\right) - I,
\end{align*}</span> 其中 <span class="tex-math tex-display">\begin{equation*}
I := \sum_{i,j,k}\int_{\partial U} a^{ij}\partial_i u\,\underbrace{\partial_{jk}u\cdot \cos(\vec{n}, e_k)}_{=\,\dfrac{\partial(\partial_j u)}{\partial \vec{n}}}\,\mathrm{d}S.
\end{equation*}</span></p>
<p><strong>希望对 <span class="tex-math">I</span> 有何控制？</strong></p>
<p>问题：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>计算出 <span class="tex-math">u</span> 的所有二阶导数（along <span class="tex-math">\partial U</span>）。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>如何处理 <span class="tex-math">\dfrac{\partial u}{\partial x_n}</span>（边界上的法向导数）？</p>
</dd>
</dl>
<p>手段：边界拉直（or 带边流形定义），写成局部坐标。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>直接计算，先求 <span class="tex-math">\partial_{nn} u</span>，再求 <span class="tex-math">\partial_\alpha \partial_n u</span>，再求 <span class="tex-math">\partial_\alpha \partial_\beta u</span>。</p>
</dd>
</dl>
<p>希望的结果： <span class="tex-math tex-display">\begin{align*}
|I| &amp;\lesssim \varepsilon \int_U |D^2 u|^2 + C_\varepsilon \int_U |u|^2\,\mathrm{d}x \\
&amp;\xLeftarrow[\text{Young}]{\text{分部}} |I| \lesssim \int_U |\nabla u|^2\,\mathrm{d}x \\
&amp;\xLeftarrow{\text{迹定理}} |I| \lesssim \int_{\partial U} \left|\frac{\partial u}{\partial n}\right|^2\,\mathrm{d}S \qquad \text{（因 $I$ 本身是 $\partial U$ 的积分，转化为 $U$ 中的积分只有靠“迹定理”）} \\
&amp;\xLeftarrow{\text{局部坐标下，法向为 } e_n} |I| \lesssim \int_{\Sigma} (\partial_{x_n} u)^2\,\mathrm{d}\mathcal{H}^{n-1} \qquad \leftarrow \text{于是这成为了我们的目标。}
\end{align*}</span> 即：设法用 <span class="tex-math">\partial_{x_n} u</span>、<span class="tex-math">\partial_{x_\alpha}\partial_{x_n} u</span> 等，来给出 <span class="tex-math">I</span> 中各个导数（尤其是二阶导）的估计。</p>
<p>于是，我们现在要做的是，将 <span class="tex-math">\partial U</span> 上的各阶导数全用 <span class="tex-math">\partial_{x_n} u</span>、<span class="tex-math">\partial_\alpha \partial_{x_n} u</span> 表示出来。</p>
<p><strong>Step 1：</strong>由单位分解（因 <span class="tex-math">\partial U</span> 紧），可以假设 <span class="tex-math">a^{ij}</span> 的支集包含于某一点 <span class="tex-math">x_0 \in \partial U</span> 的邻域 <span class="tex-math">V</span> 内。</p>
<div class="minipage">
<p>不妨设：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">x^0</span> 是原点，<span class="tex-math">\partial U</span> 在 <span class="tex-math">x^0</span> 处的法向是 <span class="tex-math">x_n</span> 轴（<span class="tex-math">\vec{e}_n</span>）；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\Sigma = V \cap \partial U</span> 在 <span class="tex-math">x_n</span> 轴【原件此处模糊】的投影；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>记 <span class="tex-math">x_n = w(x')</span>，<span class="tex-math">x' = (x_1, \dots, x_{n-1}) \in \Sigma</span>，<span class="tex-math">w \in C^2(\Sigma)</span>。</p>
</dd>
</dl>
<p>这一段文字其实可以用<u>带边流形的定义</u>（局部微分同胚于上半平面）来理解。</p>
<p>如图，即存在微分同胚 <span class="tex-math">f</span>，<u><span class="tex-math">w</span> 即是“该微分同胚之逆”</u>（坐标映射之逆）。</p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/evans-7-exercises-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p><strong>Step 2：</strong>计算 <span class="tex-math">\partial_\alpha \partial_\beta u</span>（<span class="tex-math">\partial_\alpha = \dfrac{\partial}{\partial x_\alpha}</span>）。</p>
<p><span class="tex-math">(1^\circ)</span> 令 <span class="tex-math">v(x') = \partial_n u\bigl(x', w(x')\bigr)</span>（即 <span class="tex-math">V \cap \partial U</span> 上任一点用局部坐标可写成 <span class="tex-math">(x', w(x'))</span>）。</p>
<p>对上式求导（<span class="tex-math">\alpha = 1, 2, \dots, n-1</span>），有： <span class="tex-math tex-display">\begin{equation*}
\partial_\alpha v = \partial_\alpha \partial_n u + \partial_n^2 u \cdot \partial_\alpha w. \tag*{\textcircled{1}}
\end{equation*}</span></p>
<p>又 <span class="tex-math">u|_{\partial U} = 0</span>，故 <span class="tex-math">u\bigl(x', w(x')\bigr) = 0</span>，<span class="tex-math">\forall\, x' \in \Sigma</span>。</p>
<p>对 <span class="tex-math">x_\alpha</span> 求导： <span class="tex-math tex-display">\begin{equation*}
\partial_\alpha u + \partial_n u\,\partial_\alpha w = \underline{\partial_\alpha u + v\cdot \partial_\alpha w} = 0 \qquad \text{on } V \cap \partial U.
\end{equation*}</span></p>
<p>对 <span class="tex-math">x_\beta</span> 求导（<span class="tex-math">1 \le \alpha, \beta \le n-1</span>）： <span class="tex-math tex-display">\begin{equation*}
\partial_\alpha \partial_\beta u + \partial_\alpha \partial_n u\,\partial_\beta w + \partial_\beta v\,\partial_\alpha w + v\cdot \partial_\alpha \partial_\beta w = 0. \tag*{\textcircled{2}}
\end{equation*}</span></p>
<p>取 <span class="tex-math">\alpha = \beta</span> 有： <span class="tex-math tex-display">\begin{equation*}
\partial_\alpha^2 u + \partial_\alpha \partial_n u\,\partial_\alpha w + \partial_\alpha v\,\partial_\alpha w + v\cdot \partial_\alpha^2 w = 0. \tag*{\textcircled{3}}
\end{equation*}</span></p>
<p>对 <span class="tex-math">\alpha</span> 从 <span class="tex-math">1 \sim n-1</span> 求和：</p>
<p>注意到 <span class="tex-math">\Delta u\big|_{\partial U} = 0 \implies -\partial_n^2 u = \sum_{1 \le \alpha \le n-1} \partial_\alpha^2 u</span>，有： <span class="tex-math tex-display">\begin{equation*}
-\partial_n^2 u + \partial_\alpha \partial_n u \cdot \partial_\alpha w + \partial_\alpha v \, \partial_\alpha w + v \partial_\alpha^2 w = 0. \tag*{\textcircled{4}}
\end{equation*}</span></p>
<p>① 代入 ④，有：（希腊字母指标代表求和） <span class="tex-math tex-display">\begin{align*}
&amp;-\partial_n^2 u + \left(\partial_\alpha v - \partial_n^2 u \, \partial_\alpha w\right)\partial_\alpha w + \partial_\alpha v \, \partial_\alpha w + v \partial_\alpha^2 w = 0 \\
&amp;\implies \partial_n^2 u \left(1 + \sum_\alpha (\partial_\alpha w)^2\right) = v \Delta_{n-1} w + 2 \partial_\alpha v \, \partial_\alpha w \\
&amp;\implies \partial_n^2 u = \frac{2 \partial_\alpha w}{\sqrt{1 + |\nabla_{n-1} w|^2}} \, \partial_\alpha v + \frac{\Delta w}{\sqrt{1 + |\nabla_{n-1} w|^2}} \, v.{}^{\ast}
\end{align*}</span> <a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a></p>
<p>这样，对 <span class="tex-math">\partial_n^2 u</span>，我们达到了目的，即用 <span class="tex-math">\partial_\alpha v</span>、<span class="tex-math">v</span>（i.e. <span class="tex-math">\partial_\alpha \partial_n u</span>、<span class="tex-math">\partial_n u</span>）表示。</p>
<p>方便起见，令 <span class="tex-math tex-display">\sigma_{nn}^\alpha = \frac{2 \partial_\alpha w}{\sqrt{1 + |\nabla_{n-1} w|^2}} \in C^1(\Sigma), \qquad
\tau_{nn} = \frac{\Delta w}{\sqrt{1 + |\nabla_{n-1} w|^2}} \in C(\Sigma),</span> <span class="tex-math tex-display">\begin{equation*}
\implies \partial_n^2 u = \sigma_{nn}^\alpha \partial_\alpha v + \tau_{nn} v. \qquad \text{\fbox{上下指标表示求和}} \tag*{\textcircled{5}}
\end{equation*}</span></p>
<p><span class="tex-math">(2^\circ)</span> 求 <span class="tex-math">\partial_\alpha \partial_n u</span>。</p>
<p>⑤ 代入 ①，即有： <span class="tex-math tex-display">\partial_\alpha v = \partial_\alpha \partial_n u + \partial_\alpha w \left(\sigma_{nn}^\beta \partial_\beta v + \tau_{nn} v\right) \qquad \text{（$\alpha$ 换成 $\beta$，回避与 \textcircled{1} 中 $\alpha$ 重复）}.</span> <span class="tex-math tex-display">\begin{align*}
\implies \partial_\alpha \partial_n u &amp;= \partial_\alpha v - \partial_\alpha w \left(\sigma_{nn}^\beta \partial_\beta v + \tau_{nn} v\right) \\
&amp;= \partial_\beta v \left(\delta_\alpha^\beta - \sigma_{nn}^\beta \partial_\alpha w\right) - \tau_{nn} \partial_\alpha w \cdot v.
\end{align*}</span> 令 <span class="tex-math">\tau_{\alpha n} = \tau_{nn} \partial_\alpha w \in C(\Sigma)</span>，<span class="tex-math">\sigma_{\alpha n}^\beta = \delta_\alpha^\beta - \sigma_{nn}^\beta \partial_\alpha w \in C^1(\Sigma)</span>，有： <span class="tex-math tex-display">\begin{equation*}
\partial_\alpha \partial_n u = \sigma_{\alpha n}^\beta \partial_\beta v - \tau_{\alpha n} v. \tag*{\textcircled{6}}
\end{equation*}</span></p>
<p><span class="tex-math">(3^\circ)</span> 求 <span class="tex-math">\partial_\beta \partial_\alpha u</span>。</p>
<p>⑥ 代入 ②，有：<a href="#fn2" class="footnote-ref" id="fnref2" role="doc-noteref"><sup>2</sup></a> <span class="tex-math tex-display">\begin{align*}
&amp;\partial_{\alpha\beta} u + \left(\sigma_{\alpha n}^\gamma \partial_\gamma v + \tau_{\alpha n} v\right)\partial_\beta w + \partial_\beta v \, \partial_\alpha w + v \partial_\alpha \partial_\beta w = 0 \\
&amp;\implies \partial_{\alpha\beta} u = -\left(\sigma_{\alpha n}^\gamma \partial_\gamma v + \tau_{\alpha n} v\right)\partial_\beta w - \partial_\beta v \, \partial_\alpha w - \partial_{\alpha\beta} w \cdot v \\
&amp;\phantom{\implies \partial_{\alpha\beta} u} = \partial_\gamma v \left(-\sigma_{\alpha n}^\gamma \partial_\beta w - \delta_\beta^\gamma \partial_\alpha w\right) + v \left(-\partial_{\alpha\beta} w - \tau_{\alpha n} \partial_\beta w\right).
\end{align*}</span> 令 <span class="tex-math tex-display">\sigma_{\alpha\beta}^\gamma = -\sigma_{\alpha n}^\gamma \partial_\beta w - \delta_\beta^\gamma \partial_\alpha w \in C^1(\Sigma), \qquad
\tau_{\alpha\beta} = -\partial_{\alpha\beta} w - \tau_{\alpha n} \partial_\beta w \in C(\Sigma),</span> 则 <span class="tex-math tex-display">\implies \partial_{\alpha\beta} u = \sigma_{\alpha\beta}^\gamma \partial_\gamma v + \tau_{\alpha\beta} v.</span></p>
<p><strong>Step 3：完成估计：</strong></p>
<p>如今，可以用一些 <span class="tex-math">C^1(\Sigma)</span> 函数 <span class="tex-math">g^\alpha</span> 与 <span class="tex-math">C^0(\Sigma)</span> 函数 <span class="tex-math">h</span>，表示 <span class="tex-math">I</span> 如下： <span class="tex-math tex-display">I = \int_\Sigma v \left(g^\alpha \partial_\alpha v + h v\right) \,\mathrm{d}\mathcal{H}^{n-1} \cdot \underbrace{|\det w|}_{= 1}.</span> <span class="tex-math tex-display">\begin{align*}
|I| &amp;= \left| \int_\Sigma \left(\frac{1}{2} g^\alpha \partial_\alpha (v^2) + h v^2\right) \,\mathrm{d}\mathcal{H}^{n-1} \right| \\
&amp;\xlongequal{\text{分部积分}} \left| \int_\Sigma \left(h - \frac{1}{2} \partial_\alpha g^\alpha\right) v^2 \,\mathrm{d}\mathcal{H}^{n-1} \right| \\
&amp;\lesssim \int_\Sigma v^2 \,\mathrm{d}\mathcal{H}^{n-1} \lesssim \int_{\partial U} \left|\frac{\partial u}{\partial n}\right|^2 \,\mathrm{d}S \overset{\text{迹定理}}{\lesssim} \int_U |\nabla u|^2 \,\mathrm{d}x.{}^{\ast}
\end{align*}</span> <a href="#fn3" class="footnote-ref" id="fnref3" role="doc-noteref"><sup>3</sup></a> 再由 Ch5. T9 有： <span class="tex-math tex-display">\int_U |\nabla u|^2 \,\mathrm{d}x \lesssim \|u\|_{L^2} \|D^2 u\|_{L^2} \lesssim \varepsilon\|D^2 u\|_{L^2}^2 + C(\varepsilon) \|u\|_{L^2}^2. \tag*{$\square$}</span></p>
</div>

### 习题 7.10

<div class="exam-body" v-pre>
<p>求证：如下方程至多一个光滑解： <span class="tex-math tex-display">\begin{cases}
u_{tt} + d u_t - u_{xx} = f &amp; \text{in } (0,1) \times (0,T), \\
u = 0 &amp; \text{on } (\{0\} \times [0,T]) \cup (\{1\} \times [0,T]), \\
u(0) = g,\quad u_t(0) = h. &amp;
\end{cases}</span></p>
<p><strong>证明：</strong> 若有 <span class="tex-math">2</span> 个光滑解 <span class="tex-math">u_1, u_2</span>，令 <span class="tex-math">v = u_1 - u_2</span>，则 <span class="tex-math">v</span> 满足 <span class="tex-math tex-display">\begin{cases}
v_{tt} + d v_t - v_{xx} = 0 &amp; \text{in } (0,1) \times (0,T), \\
v = 0 &amp; \text{on } (\{0\} \times [0,T]) \cup (\{1\} \times [0,T]), \\
v(0) = g,\quad v_t(0) = h.{}^{\ast} &amp;
\end{cases}</span> <a href="#fn4" class="footnote-ref" id="fnref4" role="doc-noteref"><sup>4</sup></a> 令 <span class="tex-math">E(t) = \dfrac{1}{2} \|v_t\|_{L^2}^2 + \dfrac{1}{2} \|v_x\|_2^2</span>，则 <span class="tex-math tex-display">\begin{align*}
E'(t) &amp;= \int_0^1 \left(v_t v_{tt} + v_x v_{xt}\right) \,\mathrm{d}x \\
&amp;\xlongequal{\text{第2项分部积分}} \int_0^1 \left(v_t v_{tt} - v_{xx} v_t\right) \,\mathrm{d}x \\
&amp;= \int_0^1 (-d v_t) v_t \,\mathrm{d}x \\
&amp;= -d \int_0^1 v_t^2 \,\mathrm{d}x \le 0 \qquad \textcolor{#c00}{\leftarrow d \ge 0}.
\end{align*}</span> 又 <span class="tex-math">E(0) = 0</span>，<span class="tex-math">\therefore E(t) \equiv 0 \implies v(t) = \mathrm{const.}</span> 又 <span class="tex-math">v(0) = 0</span>，<span class="tex-math">\therefore v \equiv 0</span>.</p>
<p><strong>注（原件补充注记）</strong> <span class="tex-math">d &lt; 0</span> 也是可以做的。（原稿题旁曾注“<span class="tex-math">d &gt; 0 \leftarrow</span> 书上应该漏条件了”，后以红笔划去并作本补充。）当 <span class="tex-math">d &lt; 0</span> 时，上面不等式最后一步可以被 <span class="tex-math">-d \int_0^1 \big((v_t)^2 + (v_x)^2\big) \,\mathrm{d}x</span> 控制。也就是说我们有 <span class="tex-math">E'(t) \le -2d E(t)</span>，也就是 <span class="tex-math">\dfrac{\,\mathrm{d}}{\,\mathrm{d}t}\big(\mathrm{e}^{2dt} E(t)\big) \le 0</span>。而 <span class="tex-math">E(0) = 0</span>，那么必有 <span class="tex-math">E(t) = 0</span>。</p>
</div>

### 习题 7.11

<div class="exam-body" v-pre>
<p>证明如下方程存在至多一个光滑解： <span class="tex-math tex-display">\begin{cases}
\partial_t^2 u + \partial_x^4 u = 0 &amp; \text{in } (0,1) \times (0,T), \\
u = \partial_x u = 0 &amp; \text{on } (\{0\} \times [0,T]) \cup (\{1\} \times [0,T]), \\
u = g,\quad u_t = h &amp; \text{on } [0,1] \times \{t = 0\}.
\end{cases}</span></p>
<p><strong>Proof：</strong> 设 <span class="tex-math">v = u_1 - u_2</span>，则 <span class="tex-math tex-display">\partial_t^2 v + \partial_x^4 v = 0.</span> 乘以 <span class="tex-math">v_t</span>，得 <span class="tex-math tex-display">\partial_t v \, \partial_t^2 v + \partial_t v \, \partial_x^4 v = 0.</span> 而 <span class="tex-math tex-display">\begin{align*}
\partial_t (\partial_t v)^2 &amp;= 2 \partial_t^2 v \, \partial_t v, \\
\partial_t (\partial_x^2 v)^2 &amp;= 2 \left(\partial_x^2 v \cdot \partial_t \partial_x^2 v\right).{}^{\ast}
\end{align*}</span> <a href="#fn5" class="footnote-ref" id="fnref5" role="doc-noteref"><sup>5</sup></a> 所以上式积分（分部 <span class="tex-math">2</span> 次，对 <span class="tex-math">x</span>）得： <span class="tex-math tex-display">\frac{1}{2} \partial_t \left(\|v_t\|_{L^2}^2 + \|v_{xx}\|_{L^2}^2\right) = 0
\implies \|v_t\|^2 + \|v_{xx}\|^2 = \mathrm{const.} = (t = 0 \text{ 时的值}) = 0
\implies v = 0. </span></p>
</div>

### 习题 7.12

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A</span> 为实 Banach 空间 <span class="tex-math">X</span> 上的闭算子，定义域为 <span class="tex-math">D(A)</span>，若 <span class="tex-math">\lambda, \nu \in \rho(A)</span>，求证：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">R_\lambda - R_\nu = (\nu - \lambda) R_\lambda R_\nu</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">R_\lambda R_\nu = R_\nu R_\lambda</span>。</p>
</dd>
</dl>
<p><strong>证明：</strong> (1) 不妨设 <span class="tex-math">\lambda \neq \nu</span>： <span class="tex-math tex-display">\begin{align*}
R_\lambda - R_\nu &amp;= R_\lambda \cdot \underbrace{(\nu I - A) R_\nu}_{\mathrm{Id}} - \underbrace{(\lambda I - A) R_\lambda}_{\mathrm{Id}} R_\nu \\
&amp;= (\nu - \lambda) R_\lambda R_\nu.
\end{align*}</span></p>
<p>(2) 调换 <span class="tex-math">\lambda, \nu</span>，有 <span class="tex-math tex-display">\begin{align*}
R_\nu R_\lambda (\lambda - \nu) &amp;= R_\nu - R_\lambda \\
&amp;= -(R_\lambda - R_\nu) \\
&amp;= -(\nu - \lambda) R_\lambda R_\nu.
\end{align*}</span> 约掉 <span class="tex-math">\lambda - \nu</span>，得 <span class="tex-math tex-display">R_\lambda R_\nu = R_\nu R_\lambda. </span></p>
</div>

### 习题 7.13

<div class="exam-body" v-pre>
<p>Justify the equality <span class="tex-math tex-display">A \int_0^\infty \mathrm{e}^{-\lambda t} S(t) u \,\mathrm{d}t = \int_0^\infty \mathrm{e}^{-\lambda t} A S(t) u \,\mathrm{d}t</span> used in (16) of §7.4.1. (Hint: Approximate the integral by a Riemann sum and recall <span class="tex-math">A</span> is a closed operator.)</p>
<p><strong>证明：</strong> 先证明：对 <span class="tex-math">\int_0^M</span>，<span class="tex-math">A</span> 可与之换序。</p>
<p><span class="tex-math">\forall M \in \mathbb{R}_+</span>，将 <span class="tex-math">[0,M]</span> 作分割： <span class="tex-math tex-display">[0, M] = \bigcup_{j=0}^{2^k - 1} \left[\frac{j}{2^k} M,\; \frac{j+1}{2^k} M\right].</span> 由 <span class="tex-math tex-display">I_k(t) := \underbrace{\sum_{j=1}^{k} \mathrm{e}^{-\lambda t_j} S(t_j) u \cdot \chi_{t \in [t_{j-1}, t_j)}}_{\text{simple functions}} \rightrightarrows \mathrm{e}^{-\lambda t} S(t) u \qquad \text{as } k \to \infty,{}^{\ast}</span> <a href="#fn6" class="footnote-ref" id="fnref6" role="doc-noteref"><sup>6</sup></a> 及 <span class="tex-math">A</span> 闭，知： <span class="tex-math tex-display">\begin{align*}
A \int_0^M \mathrm{e}^{-\lambda t} S(t) u \,\mathrm{d}t &amp;= A \left(\lim_{k \to \infty} \int_0^M I_k(t) \,\mathrm{d}t\right) \\
&amp;\xlongequal{A \text{ 闭}} \lim_{k \to \infty} A \int_0^M I_k(t) \,\mathrm{d}t \\
&amp;\xlongequal{I_k \text{ simple}} \lim_{k \to \infty} \int_0^M A I_k(t) \,\mathrm{d}t \\
&amp;\xlongequal[\text{MCT}]{A \text{ 闭}} \int_0^M \lim_{k \to \infty} A I_k(t) \,\mathrm{d}t {}^{\ast} \\
&amp;= \int_0^M A \mathrm{e}^{-\lambda t} S(t) u \,\mathrm{d}t \xlongequal{A \text{ linear}} \int_0^M \mathrm{e}^{-\lambda t} A S(t) u \,\mathrm{d}t.
\end{align*}</span> <a href="#fn7" class="footnote-ref" id="fnref7" role="doc-noteref"><sup>7</sup></a></p>
<p>又： <span class="tex-math tex-display">\left.\begin{array}{l}
\mathrm{e}^{-\lambda t} \text{ rapidly decays}, \\
\|S(t)\| \le 1, \\
A \text{ 闭},
\end{array}\right\}
\implies \int_0^M \mathrm{e}^{-\lambda t} S(t) u \,\mathrm{d}t \xrightarrow[\exists]{M \to \infty} \int_0^{+\infty} \mathrm{e}^{-\lambda t} S(t) u \,\mathrm{d}t.</span> 于是可得如下关系图：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/evans-7-exercises-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
<p>由 <span class="tex-math">A</span> 闭性即证得等式成立。</p>
</div>

### 习题 7.14

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\Phi</span> 是热方程的基本解，即 <span class="tex-math">\Phi(x,t) = \dfrac{1}{(4\pi t)^{n/2}} \mathrm{e}^{-\frac{|x|^2}{4t}}</span>。<span class="tex-math">\forall t &gt; 0</span>，令 <span class="tex-math tex-display">[S(t) g](x) = \int_{\mathbb{R}^n} \Phi(x - y, t) g(y) \,\mathrm{d}y, \qquad x \in \mathbb{R}^n,</span> 其中 <span class="tex-math">g : \mathbb{R}^n \to \mathbb{R}</span>，<span class="tex-math">S(0) g = g</span>。证明：<span class="tex-math">\{S(t)\}_{t \ge 0}</span> 是 <span class="tex-math">L^2(\mathbb{R}^n)</span> 上的压缩半群，但不是 <span class="tex-math">L^\infty(\mathbb{R}^n)</span> 上的压缩半群。</p>
<p><strong>证明：</strong> <strong>一、<span class="tex-math">S(t)</span> 是 <span class="tex-math">L^2</span> 上的压缩半群。</strong></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>压缩性： <span class="tex-math tex-display">\|S(t) g\|_{L^2} = \|\Phi * g\|_{L^2} \le \|\Phi\|_{L^1} \|g\|_{L^2} = \|g\|_{L^2} \implies \|S(t)\| \le 1.</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>半群性： <span class="tex-math tex-display">\begin{align*}
\widehat{S(t+s) g} &amp;= \widehat{\Phi}(\xi, t+s) \widehat{g}(\xi) \\
&amp;= \widehat{\Phi}(\xi, t) \widehat{\Phi}(\xi, s) \widehat{g}(\xi) = \widehat{S(t) S(s) g}.
\end{align*}</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">t \mapsto S(t) g</span> 连续性： <span class="tex-math tex-display">\begin{align*}
\|S(t+h) g - S(t) g\|_{L^2} &amp;\le \|S(h) g - g\|_{L^2} \\
&amp;= \left\| \int_{\mathbb{R}^n} \Phi(x - y, h) g(y) \,\mathrm{d}y - g(x) \right\|_{L_x^2} \\
&amp;= \left\| \int_{\mathbb{R}^n} \Phi(x - y, h) \big(g(y) - g(x)\big) \,\mathrm{d}y \right\|_{L_x^2} \\
&amp;= \left\| \int_{\mathbb{R}^n} \Phi(y, h) \big(g(x - y) - g(x)\big) \,\mathrm{d}y \right\|_{L_x^2} \\
&amp;\le \int_{\mathbb{R}^n} \Phi(y, h) \cdot \underbrace{\|g(x - y) - g(x)\|_{L_x^2}}_{\to\, 0\;\text{（平移连续性）}} \,\mathrm{d}y \\
&amp;\xrightarrow{\text{DCT}} 0.
\end{align*}</span></p>
</dd>
</dl>
<p><strong>二、<span class="tex-math">S(t)</span> 不是 <span class="tex-math">L^\infty</span> 上的压缩半群，因在 <span class="tex-math">t = 0</span> 处不连续。</strong></p>
<p>取 <span class="tex-math">n = 1</span>，令 <span class="tex-math">g(x) = \chi_{\{x &gt; 0\}}</span>，<span class="tex-math">g(0) = 0</span>，则 <span class="tex-math tex-display">(S(t) g)(x) = \int_{-\infty}^x \frac{\mathrm{e}^{-\frac{y^2}{4t}}}{\sqrt{4\pi t}} \,\mathrm{d}y, \qquad (S(t) g)(0) = \frac{1}{2}, \quad \forall t &gt; 0,</span> <span class="tex-math tex-display">\implies \|S(t) g - g\|_{L^\infty} \ge \frac{1}{2}. </span></p>
</div>

### 习题 7.15

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">X</span> 上有以 <span class="tex-math">A</span> 为无穷小生成元的压缩半群 <span class="tex-math">\{S(t)\}_{t \ge 0}</span>，归纳定义 <span class="tex-math tex-display">D(A^k) := \left\{u \in D(A^{k-1}) \;\middle|\; A^{k-1} u \in D(A)\right\} \qquad (k \ge 2).</span> 证明：若 <span class="tex-math">\exists k</span>，<span class="tex-math">u \in D(A^k)</span>，则 <span class="tex-math">\forall t \ge 0</span>，<span class="tex-math">S(t) u \in D(A^k)</span>。</p>
<p><strong>Pf：</strong> <span class="tex-math">\forall j \in \{1, 2, \dots, k-1\}</span>，要证：<span class="tex-math">A^j S(t) u \in D(A)</span>，i.e. <span class="tex-math">\displaystyle \lim_{s \to 0^+} \frac{S(s) A^j S(t) u - A^j S(t) u}{s}</span> 存在。</p>
<p>计算差商： <span class="tex-math tex-display">\begin{align*}
\frac{S(s) A^j S(t) u - A^j S(t) u}{s}
&amp;= \frac{S(s) S(t) A^j u - S(t) A^j u}{s} \\
&amp;= \frac{S(t+s)(A^j u) - S(t)(A^j u)}{s} \\
&amp;\xlongequal{\substack{\text{归纳假设} \\ A^j u \in D(A)}} \text{exists} \qquad (\text{以及 } S(0) = \mathrm{Id}).
\end{align*}</span></p>
</div>

### 习题 7.16

<div class="exam-body" v-pre>
<p>用 T15 证明：若 <span class="tex-math">u</span> 是 <span class="tex-math tex-display">\begin{cases}
u_t - \Delta u = 0 &amp; \text{in } U_T, \\
u = 0 &amp; \text{on } \partial U \times [0,T], \\
u = g &amp; \text{on } U \times \{t = 0\}
\end{cases}</span> 在 <span class="tex-math">X = L^2(U)</span> 中的半群解，且 <span class="tex-math">g \in C_c^\infty(U)</span>，则 <span class="tex-math">u(\cdot, t) \in C^\infty(U)</span>，<span class="tex-math">0 \le t \le T</span>。</p>
<p><strong>Pf：</strong> 先证 <span class="tex-math">\{S(t)\}_{t \ge 0}</span> 压缩，此为显然：因在方程两边同乘 <span class="tex-math">u</span>，分部积分有 <span class="tex-math tex-display">\begin{align*}
\frac{1}{2} \frac{\,\mathrm{d}}{\,\mathrm{d}t} \left(\|u\|_{L^2}^2\right) + \|\nabla u\|^2 = 0
&amp;\implies \frac{\,\mathrm{d}}{\,\mathrm{d}t} \|u\|_{L^2}^2 \le 0 \\
&amp;\implies \|u(t)\|_{L^2}^2 \le \|u(0)\|_{L^2}^2
\implies \|S(t) g\|_{L^2} \le \|g\|_{L^2}, \quad \forall g \in L^2.
\end{align*}</span> <span class="tex-math">\therefore \{S(t)\}</span> 压缩。</p>
<p>而 <span class="tex-math">g \in C_c^\infty(U) \subset H^{2k}(U) \cap H_0^{2k-1}(U) = D(\Delta^k)</span>（<span class="tex-math">k = 1</span> 是显然的，下用归纳即可）。<a href="#fn8" class="footnote-ref" id="fnref8" role="doc-noteref"><sup>8</sup></a></p>
<p>由 T15 知，<span class="tex-math">\forall t \ge 0</span>， <span class="tex-math tex-display">u(\cdot, t) = S(t) g \in H^{2k}(U) \cap H_0^{2k-1}(U), \qquad \forall k \in \mathbb{Z}_+.</span> 由 Sobolev 嵌入知 <span class="tex-math">u(\cdot, t) \in C^\infty(U)</span>。</p>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>按：由上式移项相除，分母应为 <span class="tex-math">1 + |\nabla_{n-1} w|^2</span>（原稿此处及下文 <span class="tex-math">\sigma_{nn}^\alpha, \tau_{nn}</span> 误加了根号），且 <span class="tex-math">\Delta w</span> 指 <span class="tex-math">\Delta_{n-1} w</span>；该笔误不影响后续 <span class="tex-math">\sigma_{nn}^\alpha \in C^1(\Sigma)</span>、<span class="tex-math">\tau_{nn} \in C(\Sigma)</span> 及估计结论。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn2"><p>按：由上页式 ⑥，<span class="tex-math">\partial_\alpha \partial_n u</span> 中 <span class="tex-math">\tau_{\alpha n} v</span> 项前为负号，原稿此处代换写作 <span class="tex-math">+\tau_{\alpha n} v</span>（若取 <span class="tex-math">\tau_{\alpha n} = -\tau_{nn} \partial_\alpha w</span> 则两式完全一致），不影响后续 <span class="tex-math">\tau_{\alpha\beta} \in C(\Sigma)</span> 及估计结论。<a href="#fnref2" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn3"><p>按：由迹定理的插值形式应有 <span class="tex-math">\int_{\partial U} \left|\frac{\partial u}{\partial n}\right|^2 \,\mathrm{d}S \lesssim \varepsilon\|D^2 u\|_{L^2}^2 + C(\varepsilon)\|\nabla u\|_{L^2}^2</span>，结合 Ch5. T9 仍可得相同的最终界 <span class="tex-math">\varepsilon\|D^2 u\|_{L^2}^2 + C(\varepsilon)\|u\|_{L^2}^2</span>。<a href="#fnref3" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn4"><p>按：因 <span class="tex-math">v = u_1 - u_2</span>，齐次初值应为 <span class="tex-math">v(0) = 0</span>、<span class="tex-math">v_t(0) = 0</span>，原稿此处笔误抄作 <span class="tex-math">g, h</span>，下文已按 <span class="tex-math">E(0) = 0</span> 与 <span class="tex-math">v(0) = 0</span> 使用。<a href="#fnref4" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn5"><p>按：原稿第二式左端漏写平方，写作 <span class="tex-math">\partial_t (\partial_x^2 v)</span>，据右端及下文能量式补全为 <span class="tex-math">\partial_t (\partial_x^2 v)^2</span>。<a href="#fnref5" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn6"><p>按：依上行 <span class="tex-math">[0,M]</span> 的 <span class="tex-math">2^k</span> 等分，此处求和上限应为 <span class="tex-math">2^k</span>（原稿简记作 <span class="tex-math">k</span>），分点为 <span class="tex-math">t_j = \frac{j}{2^k} M</span>。<a href="#fnref6" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn7"><p>按：此处交换极限与积分严格而言由一致收敛或控制收敛定理（DCT）保证（原稿记作 MCT）。<a href="#fnref7" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn8"><p>按：严格而言，当 <span class="tex-math">k \ge 2</span> 时 <span class="tex-math">D(\Delta^k) = \{v \in H^{2k}(U) \mid \Delta^j v \in H_0^1(U),\; j = 0, \dots, k-1\}</span>，满足 <span class="tex-math">C_c^\infty(U) \subset H^{2k}(U) \cap H_0^{2k-1}(U) \subset D(\Delta^k) \subset H^{2k}(U)</span>，从而由 T15 仍有 <span class="tex-math">u(\cdot, t) = S(t) g \in D(\Delta^k) \subset H^{2k}(U)</span>（<span class="tex-math">\forall k \in \mathbb{Z}_+</span>），由 Sobolev 嵌入即得 <span class="tex-math">u(\cdot, t) \in C^\infty(U)</span>。<a href="#fnref8" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
