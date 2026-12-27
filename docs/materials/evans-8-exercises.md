---
pageClass: material-page
title: "Evans 第 8 章习题解答　变分法"
---

# Evans 第 8 章习题解答　变分法

<div class="exam-links">

[全部资料](/materials/) · [微分方程 2（现代偏微分方程）](/math/modern-pde/) · [配套课程笔记](/materials/evans-8) · [下载 PDF（170 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/notes/pdf/evans-8-exercises.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/notes/evans-8-exercises.tex)

</div>

> **习题解答**　习题 8.1–8.20，讨论极小化、变分方程与弱收敛。 据 zhangjy9610.me 收录的 USTC 学习资料排印。第 8.11 题第 2 问附有更正。

## 习题与解答

<div class="exam-body" v-pre>
<p><strong>说明：</strong>本节假设 <span class="tex-math">U \subseteq \mathbb{R}^n</span> 有界开集，<span class="tex-math">\partial U \in C^\infty</span>，任何函数均为 <span class="tex-math">C^\infty</span>（除特殊说明）。</p>
</div>

### 习题 8.1

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证：<span class="tex-math">u_k(x) = \sin(kx) \rightharpoonup 0 \quad \text{in } L^2(0,1)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>固定 <span class="tex-math">a, b \in \mathbb{R}</span>，<span class="tex-math">0 &lt; \lambda &lt; 1</span>，定义 <span class="tex-math tex-display">u_k(x) := \begin{cases}
      a, &amp; \text{若 } \dfrac{j}{k} \le x &lt; \dfrac{j+\lambda}{k}, \\[8pt]
      b, &amp; \text{若 } \dfrac{j+\lambda}{k} \le x &lt; \dfrac{j+1}{k},
    \end{cases}
    \qquad j = 0, 1, \dots, k-1.</span> 求证：<span class="tex-math">u_k \rightharpoonup \lambda a + (1-\lambda)b \quad \text{in } L^2(0,1)</span>。</p>
</dd>
</dl>
<p><strong>Proof：</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>任取 <span class="tex-math">\varphi \in L^2(0,1)</span>，则 <span class="tex-math">\varphi \in L^1(0,1)</span>。于是 <span class="tex-math tex-display">\langle u_k, \varphi \rangle = \int_0^1 \varphi(x)\sin kx \,\mathrm{d}x.</span> 由 Riemann–Lebesgue 引理知，<span class="tex-math">\langle u_k, \varphi \rangle \to 0 \text{ as } k \to \infty</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>回顾一个结果：设 <span class="tex-math">1 \le p \le \infty</span>，<span class="tex-math">f \in L_{\mathrm{loc}}^p(\mathbb{R})</span>，且周期为 <span class="tex-math">T</span>。令 <span class="tex-math tex-display">u_k(x) = f(kx)\chi_{[0,1]}(x),</span> 则 <span class="tex-math tex-display">u_k \rightharpoonup \frac{1}{T}\int_0^T f(x)\,\mathrm{d}x \qquad \text{as } k \to \infty \quad \text{in } L^p(0,1)</span> （见 Brezis Exercise 4.18）。</p>
<p>借此，令 <span class="tex-math tex-display">f(x) = \begin{cases}
      a, &amp; \text{in } [j, j+\lambda), \\
      b, &amp; \text{in } [j+\lambda, j+1),
    \end{cases}
    \qquad \forall j \in \mathbb{Z},</span> 则 <span class="tex-math tex-display">u_k(x) = \begin{cases}
      a, &amp; \text{in } \left[\dfrac{j}{k}, \dfrac{j+\lambda}{k}\right), \\[8pt]
      b, &amp; \text{in } \left[\dfrac{j+\lambda}{k}, \dfrac{j+1}{k}\right).
    \end{cases}</span> 则 <span class="tex-math">u_k</span> 在 <span class="tex-math">L^2</span> 中的弱极限为 <span class="tex-math tex-display">\int_0^1 f(x)\,\mathrm{d}x = \lambda a + (1-\lambda)b. </span></p>
</dd>
</dl>
</div>

### 习题 8.2

<div class="exam-body" v-pre>
<p>试找出 <span class="tex-math">L = L(p, z, x)</span>，使得 <span class="tex-math tex-display">-\Delta u + \nabla \phi \cdot \nabla u = f \qquad \text{in } U</span> 是对应于能量泛函 <span class="tex-math">I[w] := \int_U L(\nabla w, w, x)\,\mathrm{d}x</span> 的 Euler–Lagrange 方程（提示：含有指数项）。</p>
<p><strong>解：</strong> <span class="tex-math">-\Delta u</span> 项显然是由能量泛函中的 <span class="tex-math">|\nabla u|^2</span> 得来，<span class="tex-math">f</span> 项是来自于 <span class="tex-math">f(x)\cdot z</span> 对 <span class="tex-math">z</span> 求导。出现 <span class="tex-math">\nabla\phi \cdot \nabla u</span>，但 <span class="tex-math">\Delta u</span> 前无 <span class="tex-math">\phi</span>，且两项异号，可以判断是有类似于 <span class="tex-math">\mathrm{e}^{-\phi(x)}</span> 的因子乘在前面。</p>
<p>验证：取 <span class="tex-math tex-display">L(p, z, x) = \mathrm{e}^{-\phi(x)}\left(\frac{1}{2}|p|^2 - f(x)z\right).</span> 则 <span class="tex-math">I[w] = \int_U L(\nabla w, w, x)\,\mathrm{d}x</span> 对应的 Euler–Lagrange 方程为 <span class="tex-math tex-display">\begin{align*}
  -\sum_{i=1}^n \bigl(\partial_{p_i} L(\nabla u, u, x)\bigr)_{x_i} + \partial_z L(\nabla u, u, x) &amp;= 0 \\
  \implies \bigl(-\Delta u + \nabla\phi \cdot \nabla u - f(x)\bigr)\mathrm{e}^{-\phi(x)} &amp;= 0 \\
  \implies -\Delta u + \nabla\phi \cdot \nabla u &amp;= f \qquad \text{in } U.
\end{align*}</span></p>
</div>

### 习题 8.3

<div class="exam-body" v-pre>
<p>定义热方程的“椭圆正则化”为如下方程： <span class="tex-math tex-display">\begin{equation*}
  u_t - \Delta u - \varepsilon u_{tt} = 0 \qquad \text{in } U_T, \tag{$*$}
\end{equation*}</span> 其中 <span class="tex-math">\varepsilon &gt; 0</span>，<span class="tex-math">U_T = U \times (0, T]</span>。求证：<span class="tex-math">(*)</span> 是某个能量泛函 <span class="tex-math tex-display">I_\varepsilon[w] := \iint_{U_T} L_\varepsilon(\nabla w, w_t, w, x, t)\,\mathrm{d}x\,\mathrm{d}t</span> 对应的 Euler–Lagrange 方程。</p>
<p><strong>证明：</strong> 此处 <span class="tex-math">t</span> 应视作第 <span class="tex-math">n+1</span> 个变量，即与 <span class="tex-math">x</span> 地位相等。但 <span class="tex-math">L(p, z, x)</span> 中的 <span class="tex-math">p_{n+1}</span> 项应带有系数（与 <span class="tex-math">\varepsilon</span> 有关）。</p>
<p>若直接构造 <span class="tex-math tex-display">L(p, z, x) = \frac{1}{2}\bigl(p_1^2 + \dots + p_n^2 + \varepsilon p_{n+1}^2\bigr)\cdot \mathrm{e}^{-t},</span> 则在 <span class="tex-math">\partial_{p_{n+1}} L(\nabla u, u_t, u, x, t)</span> 中，<span class="tex-math">u_t</span> 与 <span class="tex-math">u_{tt}</span> 的系数均是 <span class="tex-math">\varepsilon</span>，与原方程不符。所以，在产生 <span class="tex-math">u_t</span> 项时，应同时产生一个 <span class="tex-math">\frac{1}{\varepsilon}</span> 的因子（因为是形如 <span class="tex-math">\mathrm{e}^{-t}\cdot u_t</span> 的项对 <span class="tex-math">t</span> 求导而来）。</p>
<p>考虑把指数项换成 <span class="tex-math">\mathrm{e}^{-\frac{t}{\varepsilon}}</span>，这样： <span class="tex-math tex-display">\begin{align*}
  \partial_t \bigl(L_{p_{n+1}}(\nabla u, u_t, u, x, t)\bigr)
  &amp;= \partial_t\bigl(\varepsilon \mathrm{e}^{-\frac{t}{\varepsilon}} u_t\bigr)
   = \varepsilon \mathrm{e}^{-\frac{t}{\varepsilon}}\left(u_{tt} - \frac{1}{\varepsilon} u_t\right) \\
  &amp;= \mathrm{e}^{-\frac{t}{\varepsilon}}(\varepsilon u_{tt} - u_t).
\end{align*}</span> 故 <span class="tex-math tex-display">L(p, z, x) = \frac{1}{2}\mathrm{e}^{-\frac{t}{\varepsilon}}\bigl(p_1^2 + \dots + p_n^2 + \varepsilon p_{n+1}^2\bigr)</span> 符合要求，即 <span class="tex-math tex-display">I_\varepsilon[w] := \frac{1}{2}\iint_{U_T} \mathrm{e}^{-\frac{t}{\varepsilon}}\bigl(|\nabla_x w|^2 + \varepsilon |w_t|^2\bigr)\,\mathrm{d}x\,\mathrm{d}t. </span></p>
</div>

### 习题 8.4

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\eta : \mathbb{R}^n \to \mathbb{R}</span> 是 <span class="tex-math">C^1</span> 函数。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证：<span class="tex-math">L(P, z, x) = \eta(z)\det P</span>（<span class="tex-math">P \in \mathbb{M}^{n\times n}</span>，<span class="tex-math">z \in \mathbb{R}^n</span>）是 null Lagrangian。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求证：若 <span class="tex-math">u : \mathbb{R}^n \to \mathbb{R}^n</span> 是 <span class="tex-math">C^2</span> 的，则 <span class="tex-math">\int_U \eta(u)\det \nabla u \,\mathrm{d}x</span> 仅依赖于 <span class="tex-math">u|_{\partial U}</span> 的取值。</p>
</dd>
</dl>
<p><strong>证明：</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>直接验证定义：对 <span class="tex-math">1 \le k \le n</span>，有（记 <span class="tex-math">P^*</span> 为 <span class="tex-math">P</span> 的伴随方阵） <span class="tex-math tex-display">\begin{align*}
    &amp;-\sum_{j=1}^n \bigl(L_{p_j^k}(P, z, x)\bigr)_{x_j} + L_{z^k}(P, z, x) \\
    &amp;= -\sum_{j=1}^n \bigl(\eta \cdot (P^*)_j^k\bigr)_{x_j} + \frac{\partial \eta}{\partial z^k}\cdot \det P \\
    &amp;= -\sum_{j=1}^n \left[\sum_{l=1}^n \frac{\partial \eta}{\partial z^l}\cdot \frac{\partial z^l}{\partial x^j}(P^*)_j^k + \eta \cdot \partial_{x_j}(P^*)_j^k\right] + \frac{\partial \eta}{\partial z^k}\det P.
\end{align*}</span> <span class="tex-math">\forall u \in C^\infty(U \to \mathbb{R}^n)</span>，取 <span class="tex-math">z = u</span>，<span class="tex-math">P = [\nabla u] = \left[\dfrac{\partial u^i}{\partial x_j}\right]_{i,j}</span>，则上式化为 <span class="tex-math tex-display">\begin{align*}
    &amp;-\sum_{j=1}^n \sum_{l=1}^n \frac{\partial \eta}{\partial u^l}\frac{\partial u^l}{\partial x^j}[\nabla u^*]_j^k
    - \eta \sum_{j=1}^n \partial_{x_j}\bigl([\nabla u^*]_j^k\bigr)
    + \frac{\partial \eta}{\partial u^k}\det[\nabla u] \\
    &amp;= -\sum_{l=1}^n \frac{\partial \eta}{\partial u^l} \underbrace{\sum_{j=1}^n \frac{\partial u^l}{\partial x_j}[\nabla u^*]_j^k}_{\text{利用 } AA^* = |A|I}
    + 0 + \frac{\partial \eta}{\partial u^k}\det[\nabla u] \\
    &amp;= -\underbrace{\sum_{l=1}^n \frac{\partial \eta}{\partial u^l}\delta_k^l}_{= \frac{\partial \eta}{\partial u^k}} \det[\nabla u]
    + \frac{\partial \eta}{\partial u^k}\det[\nabla u] \\
    &amp;= 0.
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>是 Thm 8.1.1 的直接推论。</p>
</dd>
</dl>
</div>

### 习题 8.5

<div class="exam-body" v-pre>
<p>固定 <span class="tex-math">x_0 \notin \vec{u}(\partial U)</span>，并选取一个函数 <span class="tex-math">\eta</span> 满足： <span class="tex-math tex-display">\begin{cases}
    \displaystyle \int_{\mathbb{R}^n} \eta \,\mathrm{d}z = 1, \\[8pt]
    \operatorname{spt} \eta \subseteq B(x_0, r),
  \end{cases}
  \qquad \text{（$r$ 充分小：$B(x_0, r) \cap \vec{u}(\partial U) = \varnothing$）}.</span> 令 <span class="tex-math tex-display">\deg(\vec{u}, x_0) = \int_U \eta(\vec{u})\det[\nabla \vec{u}]\,\mathrm{d}x</span> 为 <span class="tex-math">u</span> 关于 <span class="tex-math">x_0</span> 的度。求证：<span class="tex-math">\deg(\vec{u}, x_0)</span> 是整数。</p>
<p><strong>证明：</strong></p>
<dl class="exam-list">
<dt><span>①</span></dt>
<dd>
<p>先考虑 <span class="tex-math">[\nabla u(x)]</span> 对所有 <span class="tex-math">x \in u^{-1}\{x_0\}</span> 都非奇异的情况。此时，只要 <span class="tex-math">r</span> 充分小，<span class="tex-math">u^{-1}(B(x_0, r))</span> 彼此不交。从而作变量替换 <span class="tex-math">y = u(x)</span>，得 <span class="tex-math tex-display">\int_U \eta(\vec{u})\det[\nabla \vec{u}]\,\mathrm{d}x
    = \underbrace{\#\bigl(u^{-1}\{x_0\}\bigr)}_{\text{可以为 } 0} \underbrace{\left(\int_{\mathbb{R}^n} \eta(y)\,\mathrm{d}y\right)}_{= 1}
    \in \mathbb{Z}.</span></p>
</dd>
<dt><span>②</span></dt>
<dd>
<p>Locality：由 <span class="tex-math">\det[\nabla \vec{u}]</span> 连续，所以要么 <span class="tex-math">\det[\nabla \vec{u}] \equiv 0</span>，要么 <span class="tex-math">\det[\nabla \vec{u}]</span> 的零点不稠密。从而：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">x_0</span> 是 <span class="tex-math">u</span> 的 regular value，则 <span class="tex-math">\exists r</span> 充分小，使在 <span class="tex-math">B(x_0, r)</span> 中没有 <span class="tex-math">u</span> 的 critical value，情况变回 ①。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">x_0</span> 是 <span class="tex-math">u</span> 的 critical value，则 <span class="tex-math">\forall \varepsilon &gt; 0</span>，<span class="tex-math">\exists</span> 充分小的 <span class="tex-math">r</span>，使 <span class="tex-math tex-display">\bigl|\det[\nabla u]\bigr| &lt; \varepsilon \qquad \text{in } u^{-1}(B(x_0, r)),</span> 从而 <span class="tex-math">\deg(\vec{u}, x_0) = 0</span>。</p>
</dd>
</dl>
</dd>
</dl>
<p>所以，<span class="tex-math">\deg</span> 必是整数。</p>
</div>

### 习题 8.6

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\Sigma \subset \mathbb{R}^3</span> 是 <span class="tex-math">u : U \to \mathbb{R}</span> 的图像，其中 <span class="tex-math">U \subseteq \mathbb{R}^2</span>，<span class="tex-math">u \in C^\infty</span>。则 <span class="tex-math tex-display">\int_U \frac{\det D^2 u}{\bigl(\sqrt{1+|\nabla u|^2}\bigr)^3}\,\mathrm{d}x</span> 是 <span class="tex-math">\Sigma</span> 的 Gauss 曲率的积分。求证：该表达式仅与 <span class="tex-math">Du|_{\partial U}</span> 有关。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/evans-8-exercises-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>证明：</strong> 令 <span class="tex-math">\vec{v} = Du</span>，则如上积分化为 <span class="tex-math tex-display">\int_U \frac{\det D\vec{v}}{(1 + |\vec{v}|^2)^{3/2}}\,\mathrm{d}x.</span> 令 <span class="tex-math">\eta(z) = \dfrac{1}{(1 + |z|^2)^{3/2}}</span>（<span class="tex-math">z \in \mathbb{R}^2</span>），则上式为 <span class="tex-math tex-display">\int_U \eta(\vec{v})\det D\vec{v}\,\mathrm{d}x.</span> 只需验证 <span class="tex-math">L(P, z, x) = \eta(z)\det P</span> 是 null-Lagrangian，便由 [8.4](2) 可得结论。而这只要求 <span class="tex-math">\eta(z)</span> 是 <span class="tex-math">C^1</span> 的即可（see [8.4](1)），但这是显然的。</p>
</div>

### 习题 8.7

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">P \in \mathbb{M}^{n\times n}</span>，求证：<span class="tex-math">L(P) = \operatorname{Tr}(P^2) - (\operatorname{Tr}P)^2</span> 是 null-Lagrangian。</p>
<p><strong>证明：</strong> 写成分量： <span class="tex-math tex-display">L(P) = \sum_{i=1}^n \sum_{k=1}^n \bigl(P_{ik} P_{ki} - P_{ii} P_{kk}\bigr).</span> 因此，<span class="tex-math">\forall 1 \le l \le n</span>， <span class="tex-math tex-display">\sum_{j=1}^n \bigl(L_{p_j^l}(P)\bigr)_{x_j}
  = 2\sum_{j=1}^n \partial_{x_j}(P_{jl}) - 2\sum_{i=1}^n \partial_{x_l}(P_{ii}).</span> <span class="tex-math">\forall u \in C^\infty(U \to \mathbb{R}^n)</span>，令 <span class="tex-math">P_{jl} = \partial_{x_l}(u^j)</span>，i.e. <span class="tex-math">P</span> 为 <span class="tex-math">u</span> 的 Jacobi 矩阵，则上式为 <span class="tex-math tex-display">2\sum_{j=1}^n \partial_{x_j}\bigl(\partial_{x_l}(u^j)\bigr)
  - 2\sum_{i=1}^n \partial_{x_l}\bigl(\partial_{x_i}(u^i)\bigr)
  = 0,</span> 符合 null-Lagrangian 的定义。</p>
</div>

### 习题 8.8

<div class="exam-body" v-pre>
<p>解释：为何 §8.2 中的方法不适用于证明能量泛函 <span class="tex-math tex-display">I[w] := \int_U \sqrt{1 + |\nabla w|^2}\,\mathrm{d}x</span> 在 <span class="tex-math">\mathcal{A} = \{w \in W^{1,q}(U) \mid w = g \text{ on } \partial U\}</span>（<span class="tex-math">\forall 1 \le q &lt; \infty</span>）上极小化子的存在性。</p>
<p><strong>证明：</strong> 注意到 §8.2 中的证明需要“强制性估计”（coercive estimate） <span class="tex-math tex-display">I[w] \ge \delta \|Dw\|_{L^q}^q - \gamma.</span> 而此处，我们能得到的只有 <span class="tex-math tex-display">I[w] \ge \|Dw\|_{L^1} + C.</span> 但 <span class="tex-math">L^1</span>（or <span class="tex-math">W^{1,1}</span>）不自反，极小化子序列的 <span class="tex-math">W^{1,1}</span> 有界性 <span class="tex-math">\nRightarrow</span> 有弱极限（子列）。</p>
</div>

### 习题 8.9（方程组的第 2 变分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\vec{u} : U \to \mathbb{R}^m</span> 是 <span class="tex-math">I[w] = \int_U L(\nabla w, w, x)\,\mathrm{d}x</span> 的一个 <span class="tex-math">C^\infty</span> 极小化子。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证： <span class="tex-math tex-display">\sum_{i,j=1}^n \sum_{k,l=1}^m \frac{\partial^2 L}{\partial p_i^k \partial p_j^l}(\nabla u, u, x)\, \eta_k \eta_l \xi_i \xi_j \ge 0,
    \qquad \forall x \in U,\ \eta \in \mathbb{R}^m,\ \xi \in \mathbb{R}^n.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>举例：<span class="tex-math">L : \mathbb{M}^{m\times n} \to \mathbb{R}</span> <em>非凸</em>，且 <span class="tex-math tex-display">\sum_{i,j} \sum_{k,l} \frac{\partial^2 L(P)}{\partial p_i^k \partial p_j^l}\, \eta_k \eta_l \xi_i \xi_j \ge 0,
    \qquad \forall P \in \mathbb{M}^{m\times n},\ \eta \in \mathbb{R}^m,\ \xi \in \mathbb{R}^n.</span></p>
</dd>
</dl>
<p><strong>证明：</strong>(1) 由 <span class="tex-math">u</span> 是极小化子知，<span class="tex-math">\forall v \in C_c^\infty(U \to \mathbb{R}^m)</span>， <span class="tex-math tex-display">\left.\frac{\mathrm{d}^2}{\mathrm{d}t^2}\right|_{t=0} I[u + tv] \ge 0
  \implies \int_U \bigl(L_{p_i^k p_j^l} D_i v^k D_j v^l + 2 L_{p_i^k u^l} v^l D_i v^k + L_{z^k z^l} v^k v^l\bigr)\,\mathrm{d}x \ge 0.</span> 特别地（仿照课本），令 <span class="tex-math tex-display">v(x) = \varepsilon \rho\!\left(\frac{x \cdot \xi}{\varepsilon}\right) \eta \cdot \zeta(x),
  \qquad \xi \in \mathbb{R}^n,\ \eta \in \mathbb{R}^m,\ \zeta \in C_c^\infty(U; \mathbb{R}),</span> 其中 <span class="tex-math">\zeta \in C_c^\infty(U)</span>，<span class="tex-math">\rho</span> 为 §8.1.3 中的 zig-zag 函数，<span class="tex-math">|\rho'| = 1</span> a.e.。于是 <span class="tex-math tex-display">D_i v^k = \rho'\!\left(\frac{x \cdot \xi}{\varepsilon}\right) \xi_i \cdot \eta^k \zeta + O(\varepsilon)
  \qquad \text{as } \varepsilon \to 0^+.</span></p>
<p>代入便有： <span class="tex-math tex-display">0 \le \int_U L_{p_i^k p_j^l} \xi_i \eta^k \xi_j \eta^l \zeta^2 \,\mathrm{d}x, \qquad \forall \zeta \in C_c^\infty(U).</span> <span class="tex-math tex-display">\therefore L_{p_i^k p_j^l} \xi_i \xi_j \eta^k \eta^l \ge 0.</span></p>
<p>(2) <span class="tex-math">L(P) = \det P = P_{11} P_{22} - P_{12} P_{21}</span>（<span class="tex-math">n = 2</span> 时）即可，验证略。</p>
<p>实际上只需凸性条件对 <span class="tex-math">2</span> 个秩相差 <span class="tex-math">\le 1</span> 的方阵成立即可，这称作 Legendre–Hadamard 条件。 <span class="tex-math">\square</span></p>
</div>

### 习题 8.10

<div class="exam-body" v-pre>
<p>用 §8.4.1 中的方法去证明 <span class="tex-math tex-display">\begin{cases}
    -\Delta u = |u|^{q-1} u &amp; \text{in } U, \\
    u = 0 &amp; \text{on } \partial U
  \end{cases}</span> 在 <span class="tex-math">1 &lt; q &lt; \dfrac{n+2}{n-2}</span>，<span class="tex-math">n &gt; 2</span> 时，非零弱解 <span class="tex-math">u \in H_0^1(U)</span> 的存在性。</p>
<p><strong>证明：</strong> 考虑能量泛函 <span class="tex-math tex-display">I[w] = \frac{1}{2}\int_U |\nabla w|^2 \,\mathrm{d}x - \frac{1}{q+1}\int_U |w|^{q+1} \,\mathrm{d}x</span> 在 <span class="tex-math">\mathscr{A} = \{ w \in H_0^1(U) \mid \|w\|_{L^{q+1}} = 1 \}</span> 上的极小化子。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>Coercivity： <span class="tex-math tex-display">\left. I[w] \right|_{\mathscr{A}} = \frac{1}{2}\int_U |\nabla w|^2 \,\mathrm{d}x - \frac{1}{q+1} \cdot 1,</span> 直接满足强制性条件。</p>
</dd>
</dl>
<p>假设 <span class="tex-math">\{u_m\}</span> 是一个极小化序列，则 <span class="tex-math">\|u_m\|_{H_0^1(\Omega)}</span> 一致有界。由 Rellich–Kondrachov 定理，取子序列（不妨子列即是）： <span class="tex-math tex-display">\begin{gather*}
  u_m \rightharpoonup u \quad \text{in } H_0^1(\Omega) \\
  \Big\Downarrow\rlap{$\scriptstyle\; H_0^1 \hookrightarrow\hookrightarrow L^{q+1}$} \\
  u_m \to u \quad \text{in } L^{q+1}(\Omega).
\end{gather*}</span> <span class="tex-math">\therefore \|u\|_{L^{q+1}} = 1 \implies u \in \mathscr{A}</span>。从而 <span class="tex-math tex-display">\inf_{w \in \mathscr{A}} I[w] = \lim_{m \to \infty} I[u_m] = \liminf_{m \to \infty} I[u_m] \ge I[u] \ge \inf_{w \in \mathscr{A}} I[w],</span> <span class="tex-math">\therefore u</span> 也是极小化子。</p>
<p>显见（自己证明），该极小化子即为 <span class="tex-math tex-display">\begin{cases}
    -\Delta u = \lambda |u|^{q-1} u &amp; \text{in } U, \\
    u = 0 &amp; \text{on } \partial U
  \end{cases}
  \qquad (\text{for some } \lambda \in \mathbb{R})</span> 的弱解。</p>
<p><span class="tex-math">\lambda \neq 0</span>：否则由极大值原理知 <span class="tex-math">u \equiv 0</span>，但这与 <span class="tex-math">\|u\|_{L^{q+1}} = 1</span> 矛盾。</p>
<p><span class="tex-math">\therefore \tilde{u} = \lambda^{\frac{1}{q-1}} u</span> 即为原方程的 <span class="tex-math">H_0^1</span> 弱解。</p>
</div>

### 习题 8.11

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\beta : \mathbb{R}\to \mathbb{R}</span> 光滑，且 <span class="tex-math">0 &lt; a \le \beta'(z) \le b</span>（<span class="tex-math">z \in \mathbb{R}</span>），<span class="tex-math">f \in L^2(U)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>请定义 <span class="tex-math tex-display">\begin{cases}
      -\Delta u = f &amp; \text{in } U, \\
      \dfrac{\partial u}{\partial \vec{n}} + \beta(u) = 0 &amp; \text{on } \partial U
    \end{cases}</span> 的 <span class="tex-math">H^1</span> 弱解。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求证弱解存在唯一性。</p>
</dd>
</dl>
<p><strong>证明：</strong> (1) <span class="tex-math">\forall v \in H^1(U)</span>， <span class="tex-math tex-display">\int_U \nabla u \cdot \nabla v \,\mathrm{d}x + \int_{\partial U} Tv \cdot \beta(Tu) \,\mathrm{d}S = \int_U f v \,\mathrm{d}x,</span> <span class="tex-math">T : H^1(U) \to L^2(\partial U)</span> 是 Sobolev 迹算子。</p>
<p>为何？取 <span class="tex-math">v \in C^\infty(\overline{U})</span>，方程两边乘以 <span class="tex-math">v</span>： <span class="tex-math tex-display">\int_U (-\Delta u) \cdot v \,\mathrm{d}x = \int_U f v \,\mathrm{d}x.</span> 左边分部积分 <span class="tex-math tex-display">= \int_U \nabla u \cdot \nabla v \,\mathrm{d}x - \int_{\partial U} \frac{\partial u}{\partial n} v \,\mathrm{d}S
  = \int_U \nabla u \cdot \nabla v \,\mathrm{d}x + \int_{\partial U} \beta(u) v \,\mathrm{d}S.</span> <span class="tex-math">\beta</span>：Lipschitz，所以按如上定义 <span class="tex-math">H^1</span> 弱解合理。</p>
<p><strong>[8.11] (2) 更正：</strong>存在性可由能量泛函 <span class="tex-math">I[w] = \frac{1}{2}\int_U |\nabla w|^2 - \int_U fw + \int_{\partial U} \beta(w) w^2</span> 的临界点给出。</p>
<p>唯一性：设 <span class="tex-math">u_1, u_2</span> 均为方程的解，<span class="tex-math">u = u_1 - u_2</span>，则 <span class="tex-math">\Delta u = 0</span> in <span class="tex-math">U</span>，<span class="tex-math">\partial_n u + \beta(u_1) - \beta(u_2) = 0</span> on <span class="tex-math">\partial U</span>。</p>
<p>考虑 <span class="tex-math">\int_U |\nabla u|^2 = -\int_U u\Delta u + \int_{\partial U} u \partial_n u \,\mathrm{d}S = -\int_{\partial U} (u_1 - u_2)(\beta(u_1) - \beta(u_2)) \,\mathrm{d}S</span>。注意到 <span class="tex-math">\beta</span> 单调递增，则利用拉格朗日中值定理得出上式必 <span class="tex-math">\lesssim -\int_{\partial U} |u_1 - u_2|^2 \le 0</span>，这迫使等号成立，因此 <span class="tex-math">u_1 = u_2</span>。</p>
</div>

### 习题 8.12

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u</span> 是面积积分 <span class="tex-math">I[w] := \int_U \sqrt{1 + |\nabla w|^2} \,\mathrm{d}x</span> 在 <span class="tex-math tex-display">\mathscr{A} = \left\{ w \,\middle|\, w = g \text{ on } \partial U,\; J[w] = \int_U w \,\mathrm{d}x = 1 \right\}</span> 上的极小化子。求证：<span class="tex-math">u</span> 的图像具有常平均曲率。</p>
<p><strong>证明：</strong> 不妨 <span class="tex-math">g = 0</span>，否则考虑 <span class="tex-math">v = w - g</span>。令 <span class="tex-math tex-display">\begin{align*}
  L[w] &amp;= I[w] + \lambda J[w] \\
       &amp;= \int_U \sqrt{1 + |\nabla w|^2} + \lambda w \,\mathrm{d}x.
\end{align*}</span> 对应的 Euler–Lagrange 方程为： <span class="tex-math tex-display">-\operatorname{div}\!\left(\frac{\nabla w}{\sqrt{1 + |\nabla w|^2}}\right) + \lambda = 0
  \implies \operatorname{div}\!\left(\frac{\nabla w}{\sqrt{1 + |\nabla w|^2}}\right) = \text{const},</span> <span class="tex-math">\therefore</span> 具有常平均曲率。</p>
</div>

### 习题 8.13（对偶变分原理）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f \in L^2(U)</span>，求证： <span class="tex-math tex-display">\min_{w \in H_0^1(U)} \int_U \frac{1}{2}|\nabla w|^2 - f w \,\mathrm{d}x
  = \max_{\substack{\xi \in L^2(U \to \mathbb{R}^n) \\ \operatorname{div}\xi = f}} \left(-\frac{1}{2}\int_U |\xi|^2 \,\mathrm{d}x\right).</span></p>
<p><strong>证明：</strong> <span class="tex-math">\forall \xi \in L^2(U \to \mathbb{R}^n)</span> with <span class="tex-math">\operatorname{div}\xi = f</span>，<span class="tex-math">\forall w \in H_0^1(U)</span>，有 <span class="tex-math tex-display">\begin{align*}
  \int_U f w \,\mathrm{d}x &amp;= \int_U (\operatorname{div}\xi) \cdot w \,\mathrm{d}x
    \xlongequal{\text{分部积分}} -\int_U \xi \cdot \nabla w \,\mathrm{d}x \\
  &amp;\le \int_U \frac{1}{2}\left(|\nabla w|^2 + |\xi|^2\right) \,\mathrm{d}x,
\end{align*}</span> <span class="tex-math">\therefore \text{左} \ge \text{右}</span>。</p>
<p><span class="tex-math">\int_U \frac{1}{2}|\nabla w|^2 - fw \,\mathrm{d}x</span> 的极小值在某个 <span class="tex-math">w \in H_0^1(U)</span> 处达到，这是因为该泛函显见是 <span class="tex-math tex-display">\begin{cases}
    \text{convex}, \\
    \text{coercive}.
  \end{cases}</span> 而其对应的 Euler–Lagrange 方程即为 <span class="tex-math">-\Delta w = f</span>。<span class="tex-math">\therefore</span> 令 <span class="tex-math">\xi = -\nabla w</span>，便有 <span class="tex-math">\operatorname{div}\xi = f</span>，且上面的不等号取等。</p>
</div>

### 习题 8.14（多值 PDE）

<div class="exam-body" v-pre>
<p>§8.4.2 的 <span class="tex-math">(26)</span> 式：<span class="tex-math">\mathscr{A} = \{ w \in H_0^1(U) \mid w \ge h \text{ a.e. in } U \}</span>，<span class="tex-math">u \in \mathscr{A}</span> 是 <span class="tex-math">I[u] = \min_{w \in \mathscr{A}} I[w]</span> 的唯一解，则有 <span class="tex-math">(26)</span>： <span class="tex-math tex-display">\int_U Du \cdot D(w - u) \,\mathrm{d}x \ge \int_U f(w - u) \,\mathrm{d}x, \qquad \forall w \in \mathscr{A}.</span> 求证：<span class="tex-math">(26)</span> 式可以改写作 <span class="tex-math">f \in -\Delta u + \beta(u - h)</span>，其中 <span class="tex-math tex-display">\beta(z) =
  \begin{cases}
    0, &amp; \text{若 } z &gt; 0, \\
    (-\infty, 0], &amp; \text{若 } z = 0, \\
    \varnothing, &amp; \text{若 } z &lt; 0.
  \end{cases}</span></p>
<p><strong>证明：</strong> <span class="tex-math">(26)</span> 左边分部积分，得 <span class="tex-math tex-display">\int_U (-\Delta u) \cdot (w - u) \,\mathrm{d}x \ge \int_U f(w - u) \,\mathrm{d}x.</span> 若 <span class="tex-math">u = h</span>，则上式化为：<span class="tex-math">\forall \tilde{w} \in H_0^1(U)</span>，<span class="tex-math">\tilde{w} \ge 0</span> a.e.， <span class="tex-math tex-display">\int_U (-\Delta u) \cdot \underbrace{\tilde{w}}_{\text{正}} \,\mathrm{d}x \ge \int_U f \tilde{w} \,\mathrm{d}x,</span> <span class="tex-math tex-display">\implies -\Delta u = f + \text{一项正的} \quad \text{a.e.}
  \implies -\Delta u + \beta(u - h) \ni f.</span></p>
<p>若 <span class="tex-math">u &gt; h</span> a.e.，则取 <span class="tex-math">w = h</span> 有 <span class="tex-math tex-display">\int_U (-\Delta u) \cdot (h - u) \,\mathrm{d}x \ge \int_U f(h - u) \,\mathrm{d}x.</span> 取 <span class="tex-math">w = 2u - h</span>，则 <span class="tex-math tex-display">\int_U (-\Delta u)(u - h) \,\mathrm{d}x \ge \int_U f(u - h) \,\mathrm{d}x.</span> <span class="tex-math">\implies</span> 等号成立，于是 <span class="tex-math">-\Delta u = f</span> a.e.，对应 <span class="tex-math">\beta = 0</span>。</p>
<p>若 <span class="tex-math">u &lt; h</span> a.e.，这不可能（与 <span class="tex-math">\mathscr{A}</span> 定义矛盾！）。</p>
</div>

### 习题 8.15 (Pointwise Gradient Constraint)

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathscr{A} = \{ w \in H_0^1(U) \mid |\nabla w| \le 1 \text{ a.e.} \}</span>，<span class="tex-math">f \in L^2(U)</span>。求证：<span class="tex-math">I[w] = \int_U \frac{1}{2}|\nabla w|^2 - f w \,\mathrm{d}x</span> 的极小化子存在且唯一，记作 <span class="tex-math">u</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求证： <span class="tex-math tex-display">\int_U \nabla u \cdot \nabla(w - u) \,\mathrm{d}x \ge \int_U f(w - u) \,\mathrm{d}x, \qquad \forall w \in \mathscr{A}.</span></p>
</dd>
</dl>
<p><strong>证明：</strong> 由课本 P492–493 对 Thm 8.4.3, 8.4.4 的证明知，我们只用证明 <span class="tex-math">\mathscr{A} = \{ w \in H_0^1(U) \mid |\nabla w| \le 1 \text{ a.e.} \}</span> 是 <span class="tex-math">H_0^1(U)</span> 中的弱闭集，其它步骤<u>完全一致</u>。</p>
<p>首先，<span class="tex-math">\mathscr{A}</span> 凸显见：<span class="tex-math">\forall w_1, w_2 \in \mathscr{A}</span>，<span class="tex-math">0 \le \lambda \le 1</span>， <span class="tex-math tex-display">|\nabla(\lambda w_1 + (1 - \lambda)w_2)| \le \lambda |\nabla w_1| + (1 - \lambda)|\nabla w_2| \le 1 \quad \text{a.e.},</span> 且 <span class="tex-math">\lambda w_1 + (1 - \lambda)w_2 \in H_0^1(U)</span>。</p>
<p>由 Mazur 引理，只用证 <span class="tex-math">\mathscr{A}</span> 闭，即等价于 <span class="tex-math">\mathscr{A}</span> 弱闭。这是显见的。设 <span class="tex-math">\{u_n\}</span> 是 <span class="tex-math">\mathscr{A}</span> 中的一个序列，且 <span class="tex-math">u_n \to u</span> in <span class="tex-math">H_0^1(U)</span>，则 <span class="tex-math">u_n \to u</span> in <span class="tex-math">L^2(U)</span>。<span class="tex-math">\therefore</span> 存在子列 <span class="tex-math">u_{n_k} \to u</span> a.e.，差商 <span class="tex-math tex-display">D^h u_{n_k} \to D^h u \quad \text{a.e. \&amp; in } L^2(U)
  \implies \nabla u \text{ 存在且 } \nabla u_n \to \nabla u \text{ in } L^2.</span> 这说明 <span class="tex-math">u \in H_0^1(U) \implies \mathscr{A}</span> 闭，从而弱闭。</p>
</div>

### 习题 8.16

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n \ge 3</span>，<span class="tex-math">U</span> 是有界开集且包含原点。证明：<span class="tex-math">u := \dfrac{x}{|x|} \in H^1(U \to \mathbb{R}^n)</span>，且是到 <span class="tex-math">S^{n-1}</span> 的调和映射，i.e. <span class="tex-math">u</span> 为 <span class="tex-math tex-display">\begin{cases}
    -\Delta u = |\nabla u|^2 u, \\
    |u| = 1
  \end{cases}
  \qquad \text{in } U</span> 的弱解。</p>
<p><strong>证明：</strong> 先证 <span class="tex-math">u \in H^1(U \to \mathbb{R}^n)</span>。对任何 <span class="tex-math">x \neq 0</span> 有： <span class="tex-math tex-display">\begin{align*}
  u_j = \frac{x_j}{|x|}
  &amp;\implies \partial_i u_j = \frac{\delta_{ij}|x| - x_j \dfrac{x_i}{|x|}}{|x|^2} = \frac{\delta_{ij}}{|x|} - \frac{x_i x_j}{|x|^3}, \\
  |\partial_i u_j|^2 &amp;= \frac{\delta_{ij}}{|x|^2} - \frac{2\delta_{ij} x_i x_j}{|x|^4} + \frac{x_i^2 x_j^2}{|x|^6} \\
  &amp;\implies |\nabla u|^2 = \sum_{i,j=1}^n |\partial_i u_j|^2 = \frac{n}{|x|^2} - \frac{2|x|^2}{|x|^4} + \frac{|x|^4}{|x|^6} = \frac{n-1}{|x|^2}.
\end{align*}</span> 因 <span class="tex-math">U</span> 包含 <span class="tex-math">0</span> 点且有界开，故 <span class="tex-math tex-display">\int_U |\nabla u|^2 \,\mathrm{d}x = \int_U \frac{n-1}{|x|^2} \,\mathrm{d}x &lt; \infty \qquad (\text{因 } n \ge 3).</span> 故 <span class="tex-math">\nabla u \in L^2</span>，而 <span class="tex-math">u \in L^2</span> 显见，<span class="tex-math">\therefore u \in H^1(U \to \mathbb{R}^n)</span>。</p>
<p>再证明 <span class="tex-math">u</span> 是弱解，即验证 <span class="tex-math tex-display">\int_U \nabla u : \nabla \varphi \,\mathrm{d}x = \int_U |\nabla u|^2 u \cdot \varphi \,\mathrm{d}x,
  \qquad \forall \varphi \in H_0^1(U \to \mathbb{R}^n) \cap L^\infty(U \to \mathbb{R}^n).</span> <span class="tex-math tex-display">\begin{align*}
  \text{右边} &amp;= \int_U \frac{n-1}{|x|^2} \cdot \sum_{i=1}^n u_i \cdot \varphi_i \,\mathrm{d}x
    = (n-1)\int_U \sum_{i=1}^n \frac{u_i \varphi_i}{|x|^2} \,\mathrm{d}x \\
  &amp;= (n-1)\int_U \sum_{i=1}^n \frac{x_i \varphi_i}{|x|^3} \,\mathrm{d}x.
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
  \text{左边} &amp;= \int_U \sum_i \sum_j \partial_j u_i \cdot \partial_j \varphi_i \,\mathrm{d}x \\
  &amp;= \sum_i \sum_j \int_U \left(\frac{\delta_{ij}}{|x|} - \frac{x_i x_j}{|x|^3}\right) \cdot \partial_j \varphi_i \,\mathrm{d}x \\
  &amp;= \underbrace{\sum_i \sum_j \int_U \frac{\delta_{ij}}{|x|} \partial_j \varphi_i \,\mathrm{d}x}_{\text{\textcircled{1}}}
    \underbrace{- \sum_i \sum_j \int_U \frac{x_i x_j}{|x|^3} \partial_j \varphi_i \,\mathrm{d}x}_{\text{\textcircled{2}}}.
\end{align*}</span></p>
<p><span class="tex-math tex-display">\begin{align*}
  \text{\textcircled{1}} &amp;= \sum_i \int_U \frac{\partial_i \varphi_i}{|x|} \,\mathrm{d}x \\
  &amp;\xlongequal{\text{分部积分}} -\sum_i \int_U \varphi_i \left(-\frac{x_i}{|x|^3}\right) \,\mathrm{d}x
    = \sum_i \int_U \varphi_i \frac{x_i}{|x|^3} \,\mathrm{d}x.
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
  \text{\textcircled{2}} &amp;= -\sum_i \sum_j \int_U \frac{x_i x_j}{|x|^3} \partial_j \varphi_i \,\mathrm{d}x \\
  &amp;\xlongequal{\text{分部积分}} \sum_i \sum_j \int_U \partial_j\!\left(\frac{x_i x_j}{|x|^3}\right) \cdot \varphi_i \,\mathrm{d}x \\
  &amp;= \sum_i \sum_j \int_U \varphi_i \cdot \frac{(x_i + \delta_{ij} x_j)|x|^3 - x_i x_j \cdot 3|x|^2 \dfrac{x_j}{|x|}}{|x|^6} \,\mathrm{d}x \\
  &amp;= \sum_i \sum_j \int_U \frac{x_i \varphi_i}{|x|^3} \,\mathrm{d}x
    + \sum_i \sum_j \int_U \frac{\delta_{ij} x_j \varphi_i}{|x|^3} \,\mathrm{d}x
    - \sum_i \sum_j \int_U \frac{3 x_i x_j^2 \varphi_i}{|x|^5} \,\mathrm{d}x \\
  &amp;= n \cdot \sum_i \int_U \frac{x_i \varphi_i}{|x|^3} \,\mathrm{d}x
    + \sum_i \int_U \frac{x_i \varphi_i}{|x|^3} \,\mathrm{d}x
    - 3 \sum_i \int_U \frac{x_i}{|x|^3} \varphi_i \,\mathrm{d}x \\
  &amp;= (n - 2)\int_U \sum_{i=1}^n \frac{x_i \varphi_i}{|x|^3} \,\mathrm{d}x.
\end{align*}</span> <span class="tex-math tex-display">\implies \text{\textcircled{1}} + \text{\textcircled{2}}
  = (n - 1)\int_U \sum_{i=1}^n \frac{x_i \varphi_i}{|x|^3} \,\mathrm{d}x.</span> 故 <span class="tex-math">\vec{u}(\vec{x}) = \dfrac{\vec{x}}{|x|}</span> 是弱调和映射。</p>
</div>

### 习题 8.17

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u, \hat{u}</span> 是如下能量泛函的 <span class="tex-math">2</span> 个正的极小化子： <span class="tex-math tex-display">I[w] = \int_U |\nabla w|^2\,\mathrm{d}x,</span> <span class="tex-math">u, \hat{u} &gt; 0</span> in <span class="tex-math">U</span>，求证：<span class="tex-math">u \equiv \hat{u}</span> in <span class="tex-math">U</span>。</p>
<p><strong>证明：</strong> 令 <span class="tex-math tex-display">w = \left(\frac{u^2 + \hat{u}^2}{2}\right)^{\frac{1}{2}}, \qquad
s = \frac{u^2}{u^2 + \hat{u}^2}, \qquad
\eta = \frac{u^2 + \hat{u}^2}{2}.</span> 则 <span class="tex-math tex-display">\partial_i w = \frac{1}{2}\left(\frac{u^2 + \hat{u}^2}{2}\right)^{-\frac{1}{2}} \cdot (u \cdot \partial_i u + \hat{u}\,\partial_i \hat{u}),</span> 于是 <span class="tex-math tex-display">\begin{align*}
(\partial_i w)^2
&amp;= \frac{1}{4}\cdot\frac{2}{u^2 + \hat{u}^2}\Bigl(u^2 (\partial_i u)^2 + \hat{u}^2 (\partial_i \hat{u})^2 + 2 u \hat{u}\,\partial_i u\,\partial_i \hat{u}\Bigr) \\
&amp;= \frac{u^2 + \hat{u}^2}{2}\cdot\left(\frac{u^2 (\partial_i u)^2}{(u^2 + \hat{u}^2)^2} + \frac{2 u \hat{u}\,\partial_i u\,\partial_i \hat{u}}{(u^2 + \hat{u}^2)^2} + \frac{\hat{u}^2 (\partial_i \hat{u})^2}{(u^2 + \hat{u}^2)^2}\right) \\
&amp;= \eta \left|s \cdot \frac{\partial_i u}{u} + (1 - s)\frac{\partial_i \hat{u}}{\hat{u}}\right|^2.
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
\therefore\; |\nabla w|^2
&amp;= \eta \left|s \frac{\nabla u}{u} + (1 - s)\frac{\nabla \hat{u}}{\hat{u}}\right|^2 \\
&amp;\le \eta \left(s \left|\frac{\nabla u}{u}\right|^2 + (1 - s)\left|\frac{\nabla \hat{u}}{\hat{u}}\right|^2\right)
&amp;&amp; \text{（Jensen 不等式，$x^2$ 凸）} \\
&amp;= \frac{1}{2}|\nabla u|^2 + \frac{1}{2}|\nabla \hat{u}|^2.
\end{align*}</span> 积分： <span class="tex-math tex-display">\int_U |\nabla w|^2 \le \frac{1}{2}\int_U |\nabla u|^2 + \frac{1}{2}\int_U |\nabla \hat{u}|^2 \;\overset{u,\,\hat{u}\text{ 是极小化子}}{\le}\; \int_U |\nabla w|^2.</span> <span class="tex-math">\therefore</span> 这表明等号成立。由 Jensen 不等式取等条件有 <span class="tex-math tex-display">\frac{\nabla u}{u} = \frac{\nabla \hat{u}}{\hat{u}} \quad \text{a.e.}</span> 那么 <span class="tex-math tex-display">\begin{align*}
\partial_i\left(\frac{u}{\hat{u}}\right)
&amp;= \frac{\partial_i u \cdot \hat{u} - \partial_i \hat{u} \cdot u}{\hat{u}^2}
= \frac{\partial_i u}{u}\cdot\frac{u}{\hat{u}} - \frac{\partial_i \hat{u}}{\hat{u}}\cdot\frac{u}{\hat{u}} \\
&amp;= 0 \quad \text{a.e.}
\end{align*}</span> <span class="tex-math">\implies \dfrac{u}{\hat{u}} = \mathrm{const}</span>。</p>
<p>而 <span class="tex-math">\displaystyle\int |\nabla \hat{u}|^2 = \int |\nabla u|^2</span>，<span class="tex-math">\therefore\; \dfrac{\hat{u}}{u} = 1</span> a.e.，即 <span class="tex-math">\hat{u} = u</span> a.e.</p>
</div>

### 习题 8.18

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">a_1, a_2</span> 是 <span class="tex-math">\overline{U}</span> 上的正值光滑函数，且 <span class="tex-math">a_1 \le a_2</span>。设 <span class="tex-math">u_1, u_2</span> 分别为如下方程的光滑解： <span class="tex-math tex-display">\begin{aligned}
\operatorname{div}(a_1 \nabla u_1) &amp;= 0, \\
\operatorname{div}(a_2 \nabla u_2) &amp;= 0
\end{aligned}
\quad \text{in } U,</span> 且 <span class="tex-math">\nabla u_2 \ne 0</span> a.e. 再假设： <span class="tex-math tex-display">\begin{cases}
u_1 = u_2, \\[2pt]
\dfrac{\partial u_1}{\partial n} = \dfrac{\partial u_2}{\partial n}, \\[6pt]
a_1 = a_2
\end{cases}
\quad \text{on } \partial U.</span> 求证：<span class="tex-math">a_1 \equiv a_2</span>，<span class="tex-math">u_1 \equiv u_2</span> in <span class="tex-math">U</span>。</p>
<p><strong>证明：</strong> <span class="tex-math">u_1, u_2</span> 分别是能量泛函 <span class="tex-math tex-display">I_1[w] = \int_U a_1 |\nabla w|^2\,\mathrm{d}x, \qquad
I_2[w] = \int_U a_2 |\nabla w|^2\,\mathrm{d}x</span> 的<strong>唯一</strong>的极小化子。而 <span class="tex-math tex-display">\begin{align*}
\int_U a_1 |\nabla u_1|^2\,\mathrm{d}x
&amp;= \int_U a_1 \nabla u_1 \cdot \nabla u_1\,\mathrm{d}x \\
&amp;= \int_{\partial U} a_1 \cdot u_1 \cdot \frac{\partial u_1}{\partial n}\,\mathrm{d}S - \int_U \underbrace{\operatorname{div}(a_1 \nabla u_1)}_{=\,0} \cdot u_1\,\mathrm{d}x
&amp;&amp; \text{（分部积分）} \\
&amp;= \int_{\partial U} a_2 \cdot u_2 \cdot \frac{\partial u_2}{\partial n}\,\mathrm{d}S - \int_U \underbrace{\operatorname{div}(a_2 \nabla u_2)}_{=\,0} u_2\,\mathrm{d}x
&amp;&amp; \text{（条件）} \\
&amp;= \int_U a_2 |\nabla u_2|^2\,\mathrm{d}x
&amp;&amp; \text{（仿照以上）} \\
&amp;\ge \int_U a_1 |\nabla u_2|^2\,\mathrm{d}x.
&amp;&amp; \text{（$a_2 \ge a_1$）}
\end{align*}</span> 但由极小化子的唯一性知 <span class="tex-math">u_1 \equiv u_2</span> in <span class="tex-math">U</span>，从而 <span class="tex-math">a_1 \equiv a_2</span> in <span class="tex-math">U</span>。</p>
</div>

### 习题 8.19（波方程的动量守恒）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u</span> 为非线性波方程 <span class="tex-math">\partial_{tt} u - \Delta u + f(u) = 0</span> 的解。考虑 <span class="tex-math tex-display">\vec{x}(x, t, \tau) = (x + \tau e_k, t), \qquad w(x, t, \tau) = u(x + \tau e_k, t),</span> 试用诺特定理找出动量密度 <span class="tex-math">P_k</span>、动量流 <span class="tex-math">j_k</span>，s.t. <span class="tex-math">\partial_t P_k - \operatorname{div} j_k = 0</span>，<span class="tex-math">1 \le k \le n</span>。</p>
<p><strong>证明：</strong> 设 <span class="tex-math">F</span> 是 <span class="tex-math">f</span> 的原函数，则波方程的 Lagrangian 为 <span class="tex-math tex-display">L(\nabla w, w_t; w; x, t) = \frac{1}{2} w_t^2 - \left(\frac{1}{2}|\nabla w|^2 + F(w)\right),</span> 即 <span class="tex-math tex-display">L(p, z, x) = \frac{1}{2} p_{n+1}^2 - \frac{1}{2}(p_1^2 + \dots + p_n^2) - F(z).</span> <span class="tex-math tex-display">\begin{align*}
\vec{x}(x, t, \tau) &amp;= (x + \tau e_k, t), &amp; \therefore\;&amp; \vec{v} = e_k, \\
w(x, t, \tau) &amp;= u(x + \tau e_k, t), &amp; \therefore\;&amp; m = \partial_{x_k} u.
\end{align*}</span> 那么，由诺特定理： <span class="tex-math tex-display">\begin{align*}
&amp;\sum_{i=1}^n \Bigl(m \underbrace{\partial_{p_i} L(\nabla u, u_t; u; x, t)}_{=\,-p_i} - L(\nabla u, u_t; u; x, t)\overbrace{v^i}^{\delta_{ik}}\Bigr)_{x_i} \\
&amp;\qquad + \partial_t \Bigl(m \underbrace{\partial_{p_{n+1}} L(\nabla u, u_t; u; x, t)}_{=\,p_{n+1}} - L(\nabla u, u_t; u; x, t)\underbrace{v^{n+1}}_{=\,0}\Bigr) = 0 \\
&amp;\implies \sum_{i=1}^n \Bigl(\partial_k u \cdot (-\partial_i u) - \delta_{ik}\Bigl(\frac{1}{2} u_t^2 - \frac{1}{2}|\nabla u|^2 - F(u)\Bigr)\Bigr)_{x_i} \\
&amp;\qquad\quad + \partial_t(\partial_k u \cdot u_t) = 0.
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
\therefore\; P_k &amp;= \partial_k u \cdot u_t, \\
j_k &amp;= \partial_k u \cdot \nabla u + e_k\left(\frac{1}{2} u_t^2 - \frac{1}{2}|\nabla u|^2 - F(u)\right)
\end{align*}</span> 满足 <span class="tex-math">\partial_t P_k - \operatorname{div} j_k = 0</span>，<span class="tex-math">1 \le k \le n</span>。</p>
</div>

### 习题 8.20

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">U \subseteq \mathbb{R}^n</span> 是区域，<span class="tex-math">B(0, R) \subseteq U</span>，<span class="tex-math">u</span> 在 <span class="tex-math">U</span> 中是调和函数，<span class="tex-math">u(0) = 0</span> 但 <span class="tex-math">u</span> 不恒为 <span class="tex-math">0</span>。对 <span class="tex-math">0 &lt; r &lt; R</span>，定义： <span class="tex-math tex-display">a(r) = \frac{1}{r^{n-1}} \int_{\partial B(0, r)} u^2\,\mathrm{d}S, \qquad
b(r) = \frac{1}{r^{n-2}} \int_{B(0, r)} |\nabla u|^2\,\mathrm{d}x.</span> 在 §8.6.2 中，我们已有单调性公式 <span class="tex-math tex-display">\dot{b} = \frac{2}{r^{n-2}} \int_{\partial B(0, r)} u_r^2\,\mathrm{d}S.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证：<span class="tex-math">\dot{a} = \dfrac{2}{r^{n-1}} \displaystyle\int_{\partial B(0, r)} u \cdot u_r\,\mathrm{d}S = \dfrac{2}{r} b</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求证：<span class="tex-math">b^2 \le \dfrac{r}{2} a \dot{b}</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>令 <span class="tex-math">f = \dfrac{b}{a}</span>，求证：<span class="tex-math">\dot{f} \ge 0</span>，这称作 Almgren 单调性。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>若令 <span class="tex-math">\beta = \dfrac{2 b(R)}{a(R)}</span>，<span class="tex-math">\gamma = \dfrac{a(R)}{R^\beta}</span>，求证：<span class="tex-math">\dfrac{\dot{a}}{a} \le \dfrac{\beta}{r}</span>（<span class="tex-math">0 &lt; r &lt; R</span>），从而 <span class="tex-math">a(r) \ge \gamma r^\beta</span>。</p>
</dd>
</dl>
<p><strong>证明：</strong> (1) 令 <span class="tex-math">x = r\omega</span>，则 <span class="tex-math">\omega \in \partial B(0, 1)</span>，<span class="tex-math">\mathrm{d}S(x) = r^{n-1}\,\mathrm{d}S_\omega</span>，有 <span class="tex-math tex-display">\begin{align*}
a(r) &amp;= \frac{1}{r^{n-1}} \int_{\partial B(0, r)} u^2(x)\,\mathrm{d}S(x)
= \int_{\partial B(0, 1)} u^2(r\omega)\,\mathrm{d}S_\omega \\
\implies a'(r) &amp;= \int_{\partial B(0, 1)} 2 u(r\omega) \cdot \partial_r u(r\omega)\,\mathrm{d}S_\omega \\
&amp;= \frac{2}{r^{n-1}} \int_{\partial B(0, r)} u \cdot \partial_r u\,\mathrm{d}S
&amp;&amp; \text{（$x = r\omega$）} \\
&amp;= \frac{2}{r^{n-1}} \int_{\partial B(0, r)} u \cdot \frac{\partial u}{\partial n}\,\mathrm{d}S
&amp;&amp; \text{（$\partial_r$ 在边界即为法向导数）} \\
&amp;= \frac{2}{r^{n-1}} \int_{B(0, r)} |\nabla u|^2\,\mathrm{d}x
&amp;&amp; \text{（散度定理）} \\
&amp;= \frac{2}{r}\cdot b.
\end{align*}</span></p>
<p>(2) 由上一问的计算过程， <span class="tex-math tex-display">b = \frac{1}{r^{n-2}} \int_{\partial B(0, r)} u \cdot \partial_r u\,\mathrm{d}S.</span> 由 Cauchy–Schwarz 不等式即得结论。</p>
<p>(3) 由 (1) 知 <span class="tex-math">b = \dfrac{r}{2}\dot{a}</span>，从而 <span class="tex-math tex-display">b^2 \le \frac{r}{2} a \dot{b}
\implies \frac{r}{2}\dot{a} b \le \frac{r}{2} a \dot{b}
\implies \dot{b} a - \dot{a} b \ge 0
\implies \dot{f} = \frac{\dot{b} a - \dot{a} b}{a^2} \ge 0.</span></p>
<p>(4) 由 (3) 知 <span class="tex-math">f(r)</span> 关于 <span class="tex-math">r</span> 递增， <span class="tex-math tex-display">\begin{align*}
\therefore\; f(r) \le f(R)
&amp;\implies \frac{b(r)}{a(r)} \le \frac{b(R)}{a(R)} \\
&amp;\implies \frac{r}{2}\frac{\dot{a}(r)}{a(r)} \le \frac{b(R)}{a(R)}
&amp;&amp; \text{（$\dot{a} = \frac{2}{r} b$）} \\
&amp;\implies \frac{\dot{a}(r)}{a(r)} \le \frac{\beta}{r},
&amp;&amp; \text{（代入 $\beta$ 的定义）}
\end{align*}</span> 即 <span class="tex-math tex-display">\frac{\mathrm{d}}{\mathrm{d}r}\bigl(\ln a(r)\bigr) \le \frac{\beta}{r}.</span> 而 <span class="tex-math tex-display">\begin{align*}
\ln a(r) &amp;= \ln a(R) - \int_r^R \frac{\mathrm{d}}{\mathrm{d}\rho}\bigl(\ln a(\rho)\bigr)\,\mathrm{d}\rho \\
&amp;\ge \ln a(R) - \int_r^R \frac{\beta}{\rho}\,\mathrm{d}\rho \\
&amp;= \ln a(R) - \beta \ln R + \beta \ln r,
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
\implies a(r) &amp;\ge a(R)\cdot R^{-\beta}\cdot r^\beta \\
&amp;= \gamma \cdot r^\beta, \qquad \forall\, 0 &lt; r &lt; R.
\end{align*}</span></p>
</div>
