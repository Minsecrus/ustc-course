---
title: "2020 年春季学期微分方程 II 期末试卷"
---

# 2020 年春季学期微分方程 II 期末试卷

<div class="exam-links">

[下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2020-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2020-spring-final/2020-spring-final.tex)

</div>

## 一、（30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">U \subseteq \mathbb{R}^n</span> 为边界 <span class="tex-math">C^1</span> 的有界连通开集，<span class="tex-math">1 \le p \le \infty</span>。证明：存在仅依赖于 <span class="tex-math">n, p, U</span> 的常数 <span class="tex-math">C &gt; 0</span> 使得 <span class="tex-math">\forall u \in W^{1,p}(U)</span> 有 <span class="tex-math tex-display">\|u - (u)_U\|_{L^p(U)} \le C \|\nabla u\|_{L^p(U)}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">U \subseteq \mathbb{R}^n</span> 为边界 <span class="tex-math">C^\infty</span> 的有界连通开集，<span class="tex-math">u \in C^2(\bar{U})</span> 且 <span class="tex-math">\left.\frac{\partial u}{\partial N}\right|_{\partial U} = 0</span>。证明： <span class="tex-math tex-display">\|\nabla u\|_{L^2(U)} \le C \|\Delta u\|_{L^2(U)},</span> 这里 <span class="tex-math">C</span> 是第一问中的常数。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">u(x) = |x|^a \in H^1(B(0,1))</span>，<span class="tex-math">x \in \mathbb{R}^3</span>，求 <span class="tex-math">a</span> 的取值范围。</p>
</dd>
</dl>
</div>

## 二、（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u(x,y)</span> 是如下微分方程的解 <span class="tex-math tex-display">\begin{cases}
\Delta u = 1 &amp; \text{in } B(0,1) \in \mathbb{R}^2 \\
u = \sin y &amp; \text{on } \partial B(0,1).
\end{cases}</span> <span class="exam-errata">（勘误：原文写作 <span class="tex-math">B(0,1) \in \mathbb{R}^2</span>，疑为 <span class="tex-math">B(0,1) \subset \mathbb{R}^2</span>）</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求 <span class="tex-math">u(0,0)</span> 的取值。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求 <span class="tex-math">\inf_{u - (1+|x|) \in H_0^1(B(0,1))} \int_{B(0,1)} (u + |\nabla u|) \,\mathrm{d}x</span>。</p>
</dd>
</dl>
</div>

## 三、（20 分）

<div class="exam-body" v-pre>
<p>设区域 <span class="tex-math">U = (0,\pi) \times (0,\pi)</span>，<span class="tex-math">u(x,y)</span> 是如下方程的解 <span class="tex-math tex-display">\begin{cases}
-\Delta u = \lambda u &amp; \text{in } U \\
u = 0 &amp; \text{on } \partial U.
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求该问题的第一、第二特征值及其对应的特征函数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对哪些 <span class="tex-math">a</span>，如下方程至少存在一个解？为什么？ <span class="tex-math tex-display">\begin{cases}
\Delta u + 2u = 4x - a &amp; \text{in } U \\
u = 0 &amp; \text{on } \partial U.
\end{cases}</span></p>
</dd>
</dl>
</div>

## 四、（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">U \subseteq \mathbb{R}^n</span> 为边界 <span class="tex-math">C^1</span> 的有界连通开集，<span class="tex-math">c \in L^\infty(U)</span>，<span class="tex-math">f \in L^2(U)</span>，<span class="tex-math">u \in H_0^1(U)</span> 是 <span class="tex-math tex-display">\begin{cases}
\Delta u + c u = f &amp; \text{in } U \\
u = 0 &amp; \text{on } \partial U
\end{cases}</span> 的弱解。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明对任意开集 <span class="tex-math">W \subset\subset U</span> 有 <span class="tex-math tex-display">\|u\|_{H^1(W)} \le C(W, U, \|c\|_{L^\infty})(\|f\|_{L^2(U)} + \|u\|_{L^2(U)}).</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>进一步假设 <span class="tex-math">U = B(0,1) \cap \mathbb{R}_+^n</span>，<span class="tex-math">V = B(0,1/2) \cap \mathbb{R}_+^n</span>。证明：内部正则性估计成立 <span class="tex-math tex-display">\|u\|_{H^2(V)} \le C(\|c\|_{L^\infty})(\|f\|_{L^2(U)} + \|u\|_{L^2(U)}).</span> <span class="exam-errata">（勘误：此处 <span class="tex-math">V</span> 含平坦边界，实为边界正则性估计；常数 <span class="tex-math">C</span> 亦依赖维数 <span class="tex-math">n</span>）</span></p>
</dd>
</dl>
</div>

## 五、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u \in C^2(B(0,1))</span> 是 <span class="tex-math">\Delta u + c(x) u = 0</span> 的一个正解（即 <span class="tex-math">u &gt; 0</span>），其中 <span class="tex-math">c \in C^\infty(\overline{B(0,1)})</span>。证明：存在常数 <span class="tex-math">C(n, \|c\|_{C^1}) &gt; 0</span>，使得如下估计成立 <span class="tex-math tex-display">\sup_{B(0,1/2)} |\nabla \log u| \le C.</span></p>
</div>

## 六、（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">U \subseteq \mathbb{R}^n</span> 为边界 <span class="tex-math">C^\infty</span> 的有界连通开集，<span class="tex-math">U_T := U \times (0,T)</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">f \in C^\infty(\overline{U_T})</span>，<span class="tex-math">g \in H_0^1(U)</span>。若 <span class="tex-math">u \in C^\infty(\overline{U_T})</span> 满足方程 <span class="tex-math tex-display">\begin{cases}
\partial_t u - \Delta u = f(x,t) &amp; \text{in } U_T \\
u = 0 &amp; \text{on } \partial U \\
u(x,0) = g(x) &amp; \text{on } \{t = 0\}.
\end{cases}</span> 证明：对 <span class="tex-math">t \in [0,T]</span> 存在常数 <span class="tex-math">C = C(n) &gt; 0</span> 使得 <span class="tex-math tex-display">\sup_{0 \le t \le T} \|u(\cdot, t)\|_{L^2(U)} + \|u\|_{L^2(0,T; H_0^1(U))} \le C(\|f\|_{L^2(0,T; L^2(\Omega))} + \|g\|_{L^2(\Omega)}).</span> <span class="exam-errata">（勘误：原文右端区域写作 <span class="tex-math">\Omega</span>，应为 <span class="tex-math">U</span>；且常数 <span class="tex-math">C</span> 亦依赖 <span class="tex-math">T</span>（及 <span class="tex-math">U</span>））</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">f \in C^\infty(\overline{U_T})</span>，<span class="tex-math">g, h \in C^\infty(\bar{U})</span>，<span class="tex-math">u</span> 满足如下方程 <span class="tex-math tex-display">\begin{cases}
\partial_t^2 u - \Delta u = f(x,t) &amp; \text{in } U_T \\
\frac{\partial u}{\partial N} = 0 &amp; \text{on } \partial U \\
u(x,0) = g(x),\ \partial_t u(x,0) = h(x) &amp; \text{on } \{t = 0\}.
\end{cases}</span> 其能量泛函为 <span class="tex-math">E(t) := \frac{1}{2} \int_U (\partial_t u)^2 + |\nabla u|^2 \,\mathrm{d}x</span>。证明：<span class="tex-math">\forall t \in [0,T]</span> 存在常数 <span class="tex-math">C = C(T) &gt; 0</span> 使得 <span class="tex-math tex-display">E(t) \le C \left( E(0) + \int_0^T \int_U f^2 \,\mathrm{d}x \,\mathrm{d}t \right).</span></p>
</dd>
</dl>
</div>

## 七、（30 分）

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：整理者注：这道题曾经是 2017 年微分方程 2 期末考试备选题，后被梁兴老师否决。此题前 3 问可以在 Evans 的第 9 章第 4 节找到）</span></p>
<p>设 <span class="tex-math">d \ge 3</span>，有界、连通且边界光滑的开集 <span class="tex-math">U \subset \mathbb{R}^d</span> 是关于 <span class="tex-math">0</span> 的星形域，即对于任意 <span class="tex-math">x \in \bar{U}</span>，<span class="tex-math">\{ax \mid 0 \le a \le 1\} \subseteq \bar{U}</span>。且已知 <span class="tex-math">x \cdot N(x) \ge 0</span> on <span class="tex-math">\partial U</span>。设 <span class="tex-math">u \in C^2(\bar{U})</span> 满足方程： <span class="tex-math tex-display">\begin{cases}
-\Delta u = |u|^{p-1} u &amp; \text{in } U \\
u = 0 &amp; \text{on } \partial U.
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="exam-note">（注：原试卷没有第一问）</span>证明： <span class="tex-math tex-display">\int_U |Du|^2 \,\mathrm{d}x = \int_U |u|^{p+1} \,\mathrm{d}x.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（Derrick-Pohozaev 恒等式）利用在方程两边同时乘以 <span class="tex-math">(x \cdot Du)</span> 并在 <span class="tex-math">U</span> 上积分，证明： <span class="tex-math tex-display">\left(\frac{d-2}{2}\right) \int_U |Du|^2 \,\mathrm{d}x + \frac{1}{2} \int_{\partial U} |Du|^2 (N \cdot x) \,\mathrm{d}S = \frac{d}{p+1} \int_U |u|^{p+1} \,\mathrm{d}x.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>证明当 <span class="tex-math">p &gt; \frac{d+2}{d-2}</span> 时，原方程只有零解。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设在三维空间中 <span class="tex-math">v \in C^\infty(\overline{B(0,1)})</span> 是方程 <span class="tex-math">v \Delta v = \frac{3}{2} |\nabla v|^2</span> 的正解。利用方程两边同时乘以 <span class="tex-math">v^{-b}(x \cdot \nabla v)</span> 后分部积分（<span class="tex-math">b</span> 为待定系数）去证明如下恒等式： <span class="tex-math tex-display">-\frac{1}{2} \int_{B(0,1)} v^{-3} |\nabla v|^2 \,\mathrm{d}x = \int_{\partial B(0,1)} \left( v^{-3} (v \cdot N)^2 - \frac{1}{2} v^{-3} |\nabla v|^2 \right) \,\mathrm{d}S.</span> <span class="exam-errata">（勘误：原文写作 <span class="tex-math">(v \cdot N)^2</span>，疑为 <span class="tex-math">(\nabla v \cdot N)^2</span>）</span></p>
</dd>
</dl>
</div>
