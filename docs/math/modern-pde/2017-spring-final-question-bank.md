---
title: "2017 年春季学期微分方程 II 期末试卷（供题题库）"
---

# 2017 年春季学期微分方程 II 期末试卷（供题题库）

<div class="exam-links">

[下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2017-spring-final-question-bank.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2017-spring-final-question-bank/2017-spring-final-question-bank.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">U \subseteq \mathbb{R}^n</span> 是边界光滑的有界开集。设 <span class="tex-math">\{w_k\} \subseteq H_0^1(U)</span> 是 <span class="tex-math">-\Delta</span>（零边值条件）的特征函数（构成 <span class="tex-math">H_0^1(U)</span> 的一组正交基），<span class="tex-math">f \in L^2(U)</span>，<span class="tex-math">u_m = \sum_{k=1}^m d_m^k w_k</span> 满足 <span class="tex-math tex-display">\int_U Du_m \cdot Dw_k \,\mathrm{d}x = \int_U f w_k \,\mathrm{d}x. \quad (k = 1, 2, \dots, m)</span> 证明：存在 <span class="tex-math">\{u_m\}</span> 的子列，在 <span class="tex-math">H_0^1(U)</span> 中弱收敛到如下方程的弱解 <span class="tex-math">u</span>： <span class="tex-math tex-display">\begin{cases}
-\Delta u = f &amp; \text{in } U, \\
u = 0 &amp; \text{on } \partial U.
\end{cases}</span> Galerkin Method for Poisson Equation, Ch7, Ex.4 EXAMNOTEE</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">U \subseteq \mathbb{R}^n</span> 是边界光滑的有界开集。设 <span class="tex-math">\{w_k\} \subseteq H_0^1(U)</span> 是 <span class="tex-math">-\Delta</span>（零边值条件）的特征函数（构成 <span class="tex-math">H_0^1(U)</span> 的一组正交基），<span class="tex-math">\mathbf{f} \in L^2(0,T;L^2(U))</span>，<span class="tex-math">g \in L^2(U)</span>。设 <span class="tex-math tex-display">\mathbf{u}_m(t) := \sum_{k=1}^m d_m^k(t) w_k</span> 满足 <span class="tex-math tex-display">d_m^k(0) = (g, w_k)_{L^2(U)}, \quad (\mathbf{u}_m', w_k) + B[\mathbf{u}_m, w_k; t] = (\mathbf{f}, w_k), \quad 0 \le t \le T,\ k = 1, 2, \dots, m.</span> 其中 <span class="tex-math tex-display">B[u, v; t] := \int_U \sum_{i,j=1}^n a^{ij}(\cdot, t) u_{x_i} v_{x_j} + \sum_{i=1}^n b^i(\cdot, t) u_{x_i} v + c(\cdot, t) uv \,\mathrm{d}x,</span> <span class="tex-math">\forall u, v \in H_0^1(U)</span>，<span class="tex-math">\text{a.e. } 0 \le t \le T</span>，<span class="tex-math">a^{ij}, b^i, c \in L^\infty(U_T)</span>。</p>
<p>证明：存在只与 <span class="tex-math">U, T, a^{ij}, b^i, c</span> 有关的正常数 <span class="tex-math">C</span>，使得 <span class="tex-math tex-display">\sup_{0 \le t \le T} \|\mathbf{u}_m(t)\|_{L^2(U)} + \|\mathbf{u}_m\|_{L^2(0,T;H_0^1(U))} \le C\bigl(\|\mathbf{f}\|_{L^2(0,T;L^2(U))} + \|g\|_{L^2(U)}\bigr).</span> <span class="exam-errata">（勘误：原文未明写矩阵 <span class="tex-math">(a^{ij})</span> 的一致椭圆性条件及 <span class="tex-math">\{w_k\}</span> 在 <span class="tex-math">L^2(U)</span> 中为标准正交基）</span> 抛物方程能量估计 EXAMNOTEE</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math tex-display">\begin{cases}
\partial_t^2 u = \partial_x^2 u &amp; \text{in } (t,x) \in (0,\infty) \times (0,1), \\
u = 0 &amp; \text{on } \{x=0\} \cup \{x=1\}, \\
u(0,x) = \sin(\pi x),\ \partial_t u(0,x) = x.
\end{cases}</span> 证明：<span class="tex-math">E(t) := \int_0^1 (\partial_t u)^2 + (\partial_x u)^2 \,\mathrm{d}x</span> 是常数，并计算这个常数。 1D 零边值波方程的能量守恒 EXAMNOTEE</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">u(t,x) \in C^{1,2}([0,+\infty) \times \mathbb{R}^d)</span>，<span class="tex-math">f(x) \in C^2(\mathbb{R}^d) \cap L^1(\mathbb{R}^d)</span> 满足微分方程 <span class="tex-math">\partial_t u - \Delta u = 0</span>，<span class="tex-math">u(0,x) = f(x)</span>。证明： <span class="tex-math tex-display">\|u\|_{L^p(\mathbb{R}^d)} \le C t^{-\frac{d}{2}\left(1 - \frac{1}{p}\right)} \|f\|_{L^1(\mathbb{R}^d)}, \quad 1 \le p &lt; +\infty.</span> 热方程的衰减估计 EXAMNOTEE</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">u(x,t)</span> 是如下热方程的光滑解： <span class="tex-math tex-display">\begin{cases}
\partial_t u - \Delta u = f &amp; \text{in } \mathbb{R}^n \times (0,T], \\
u = g &amp; \text{on } \mathbb{R}\times \{t=0\}.
\end{cases}</span> <span class="exam-errata">（勘误：原文此处写作 <span class="tex-math">\mathbb{R}\times \{t=0\}</span>，应为 <span class="tex-math">\mathbb{R}^n \times \{t=0\}</span>）</span></p>
<p>其中 <span class="tex-math">f \in L^2(0,T;L^2(\mathbb{R}^n))</span>，<span class="tex-math">g \in C^1(\mathbb{R}^n)</span>，<span class="tex-math">Dg \in L^2(\mathbb{R}^n)</span>。</p>
<p>证明： <span class="tex-math tex-display">\sup_{0 \le t \le T} \int_{\mathbb{R}^n} |Du|^2 \,\mathrm{d}x + \int_0^T \int_{\mathbb{R}^n} (\partial_t u)^2 + |D^2 u|^2 \,\mathrm{d}x \,\mathrm{d}t \le C \left(\int_0^T \int_{\mathbb{R}^n} f^2 \,\mathrm{d}x \,\mathrm{d}t + \int_{\mathbb{R}^n} |Dg|^2 \,\mathrm{d}x\right).</span> 课本 7.1.3 节，热方程解的正则性的先验估计 EXAMNOTEE</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">U = (0,1)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>方程 <span class="tex-math tex-display">\begin{cases}
u'' + \lambda u = 0 &amp; \text{in } U, \\
u = 0 &amp; \text{on } \partial U.
\end{cases}</span> 在 <span class="tex-math">\lambda</span> 取何值时有非零解？并计算此时的 <span class="tex-math">\lambda</span> 及对应的解 <span class="tex-math">u</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对于方程 <span class="tex-math tex-display">\begin{cases}
u'' + \dfrac{\pi^2}{2} u = x &amp; \text{in } U, \\
u = 0 &amp; \text{on } \partial U.
\end{cases}</span> 证明：该方程的解 <span class="tex-math">u</span> 存在且唯一，满足 <span class="tex-math tex-display">\int_0^1 u^2 \,\mathrm{d}x \le \frac{4}{3\pi^4}.</span></p>
</dd>
</dl>
<p>椭圆方程的特征值问题 EXAMNOTEE</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设 <span class="tex-math">U = (0,2\pi) \times (0,2\pi)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>方程 <span class="tex-math tex-display">\begin{cases}
\Delta u + \lambda u = 0 &amp; \text{in } U, \\
u = 0 &amp; \text{on } \partial U.
\end{cases}</span> 在 <span class="tex-math">\lambda</span> 取何值时有非零解？并计算此时的 <span class="tex-math">\lambda</span> 及对应的解 <span class="tex-math">u</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：方程 <span class="tex-math tex-display">\begin{cases}
\Delta u + \dfrac{5}{4} u = ax + by + c &amp; \text{in } U, \\
u = 0 &amp; \text{on } \partial U.
\end{cases}</span> 有 <span class="tex-math">H_0^1</span> 弱解的充分必要条件是 <span class="tex-math">a = b = 0</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>用 Lax-Milgram 定理证明 <span class="tex-math tex-display">\begin{cases}
\Delta u + \dfrac{1}{4} u = x^2 + y^2 &amp; \text{in } U, \\
u = 0 &amp; \text{on } \partial U.
\end{cases}</span> 存在唯一 <span class="tex-math">H_0^1</span> 弱解 <span class="tex-math">u</span>。并证明：<span class="tex-math">\int_U u^2 \le 128\pi^2/3</span>。<span class="exam-errata">（勘误：经检验，该上界与右端 <span class="tex-math">x^2+y^2</span> 在 <span class="tex-math">(0,2\pi)^2</span> 上不符（由主特征函数分量即可得 <span class="tex-math">\int_U u^2 &gt; 128\pi^2/3</span>））</span></p>
</dd>
</dl>
<p>椭圆方程的特征值问题、二择一，计算特征值用分离变量法。 EXAMNOTEE</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设 <span class="tex-math">U \subseteq \mathbb{R}^n</span> 是边界光滑的有界开集。<span class="tex-math">L</span> 是 <span class="tex-math">U</span> 上的一致椭圆算子，<span class="tex-math">\Sigma</span> 是 <span class="tex-math">L</span> 的全体特征值构成的集合。设 <span class="tex-math">f \in L^2(U)</span>，<span class="tex-math">\lambda \notin \Sigma</span>，<span class="tex-math">u \in H_0^1(U)</span> 是如下方程的唯一弱解： <span class="tex-math tex-display">\begin{cases}
Lu + \lambda u = f &amp; \text{in } U, \\
u = 0 &amp; \text{on } \partial U.
\end{cases}</span> <span class="exam-errata">（勘误：若按 <span class="tex-math">Lu = \lambda u</span> 定义特征值集合 <span class="tex-math">\Sigma</span>，则条件应为 <span class="tex-math">-\lambda \notin \Sigma</span>）</span></p>
<p>证明存在仅依赖于 <span class="tex-math">\lambda, U, L</span> 的正常数 <span class="tex-math">C</span>，使得 <span class="tex-math tex-display">\|u\|_{L^2(U)} \le C\|f\|_{L^2(U)}.</span> 课本定理，第三存在性定理的推论 EXAMNOTEE</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>设具有紧支集的函数 <span class="tex-math">u \in H^1(\mathbb{R}^n) \cap L^6(\mathbb{R}^n)</span> 是半线性方程 <span class="tex-math">-\Delta u + u^3 = f</span> in <span class="tex-math">\mathbb{R}^n</span> 的弱解，其中 <span class="tex-math">f \in L^2(\mathbb{R}^n)</span>，证明：<span class="tex-math">u \in H^2(\mathbb{R}^n)</span>。 课本第六章习题 7，令 <span class="tex-math">c(u)=u^3</span>。 EXAMNOTEE</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>设 <span class="tex-math">U \subseteq \mathbb{R}^n</span> 是边界光滑的有界开集。设 <span class="tex-math">f \in C(\bar{U})</span>，<span class="tex-math">g \in C(\partial U)</span>，<span class="tex-math">a(x) \ge 0</span>。证明：方程 <span class="tex-math tex-display">\begin{cases}
-\Delta u + u = f &amp; \text{in } U, \\
\dfrac{\partial u}{\partial \nu} + a(x)u = 0 &amp; \text{on } \partial U.
\end{cases}</span> <span class="exam-errata">（勘误：边界条件右端为 <span class="tex-math">0</span>，条件中的 <span class="tex-math">g \in C(\partial U)</span> 未使用（疑原边界条件为 <span class="tex-math">\frac{\partial u}{\partial \nu} + a(x)u = g</span>））</span></p>
<p>有唯一解 <span class="tex-math">u \in C^2(U) \cap C^1(\bar{U})</span>。 极大值原理 EXAMNOTEE</p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>设 <span class="tex-math">U \subseteq \mathbb{R}^n</span> 是边界光滑的有界开集，问方程 <span class="tex-math tex-display">\begin{cases}
-\Delta u + u = 1 &amp; \text{in } U, \\
\dfrac{\partial u}{\partial \nu} = 0 &amp; \text{on } \partial U.
\end{cases}</span> 是否有恒大于 <span class="tex-math">0</span> 的解 <span class="tex-math">u \in C^2(U) \cap C^1(\bar{U})</span>？ 极大值原理 EXAMNOTEE</p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>设 <span class="tex-math">d \ge 3</span>，有界、连通且边界光滑的开集 <span class="tex-math">U \subset \mathbb{R}^d</span> 是关于 <span class="tex-math">0</span> 的星形域，即对于任意 <span class="tex-math">x \in \bar{U}</span>，<span class="tex-math">\{ax \mid 0 \le a \le 1\} \subseteq \bar{U}</span>。且已知 <span class="tex-math">x \cdot \nu(x) \ge 0</span> on <span class="tex-math">\partial U</span>。设 <span class="tex-math">u \in C^2(\bar{U})</span> 满足方程： <span class="tex-math tex-display">\begin{cases}
-\Delta u = |u|^{p-1}u &amp; \text{in } U, \\
u = 0 &amp; \text{on } \partial U.
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明： <span class="tex-math tex-display">\int_U |Du|^2 \,\mathrm{d}x = \int_U |u|^{p+1} \,\mathrm{d}x.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用在方程两边同时乘以 <span class="tex-math">(x \cdot Du)</span> 并在 <span class="tex-math">U</span> 上积分，证明： <span class="tex-math tex-display">\left(\frac{d-2}{2}\right)\int_U |Du|^2 \,\mathrm{d}x + \frac{1}{2}\int_{\partial U} |Du|^2 (\nu \cdot x) \,\mathrm{d}S = \frac{d}{p+1}\int_U |u|^{p+1} \,\mathrm{d}x.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明当 <span class="tex-math">p &gt; \frac{d+2}{d-2}</span> 时，原方程只有零解。</p>
</dd>
</dl>
<p>Derrick-Pohozaev Identity, Chapter 9.4 EXAMNOTEE</p>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>设 <span class="tex-math">u \in C^2(\mathbb{R}^d \times (0,\infty))</span> 满足方程 <span class="tex-math">\partial_t^2 u - \Delta u = 0</span> in <span class="tex-math">\mathbb{R}^d \times (0,\infty)</span>。固定 <span class="tex-math">(x_0, t_0) \in \mathbb{R}^d \times (0,\infty)</span>，定义该点处的光锥为 <span class="tex-math tex-display">K(x_0, t_0) = \{(x,t) \mid 0 \le t \le t_0,\ |x - x_0| \le t_0 - t\}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明： <span class="tex-math tex-display">E(t) = \frac{1}{2}\int_{B(x_0, t_0 - t)} (\partial_t u(x,t))^2 + |Du(x,t)|^2 \,\mathrm{d}x, \quad 0 \le t \le t_0</span> 单调递减。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若在 <span class="tex-math">B(x_0, t_0) \times \{t=0\}</span> 上 <span class="tex-math">u = \partial_t u = 0</span>，证明：<span class="tex-math">u = 0</span>。<span class="exam-errata">（勘误：此处指在光锥 <span class="tex-math">K(x_0, t_0)</span> 上 <span class="tex-math">u = 0</span>）</span></p>
</dd>
</dl>
<p>波动方程有限传播速度，课本第二章最后一个定理 EXAMNOTEE</p>
</dd>
</dl>
</div>
