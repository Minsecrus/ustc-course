---
title: "2026 年春季学期现代偏微分方程期末试卷及参考解答"
---

# 2026 年春季学期现代偏微分方程期末试卷及参考解答

<div class="exam-links">

[试题](/math/modern-pde/2026-spring-final) / [答案](/math/modern-pde/2026-spring-final-answers) / **试题+答案** · [下载 PDF（205 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2026-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2026-spring-final/2026-spring-final.tex)

</div>

## 试题 1（25 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f \in L^2(U)</span>，<span class="tex-math">u_m = \sum_{k=1}^m d_m^k w_k</span> 满足下式 <span class="tex-math tex-display">\int_U \nabla u_m \cdot \nabla w_k \,\mathrm{d}\bm{x} = \int_U f w_k \,\mathrm{d}\bm{x}, \qquad \forall\, 1 \leqslant k \leqslant m,</span> 其中 <span class="tex-math">\{w_k\}</span> 是 <span class="tex-math">H_0^1(U)</span> 的一组标准正交基。证明：<span class="tex-math">\{u_m\}</span> 存在子列在 <span class="tex-math">H_0^1(U)</span> 中弱收敛到 <span class="tex-math">u</span>，其中 <span class="tex-math">u</span> 是方程 <span class="tex-math">-\Delta u = f</span> in <span class="tex-math">U</span>，<span class="tex-math">u|_{\partial U} = 0</span> 的弱解。</p>
<p><strong>【解答】</strong> <strong>解析.</strong>本题是作业原题（作业三的第 3 题，Evans 第 7 章习题），即为 Poisson 方程的 Galerkin 逼近解法。</p>
<p><strong>证明.</strong>在题给条件式两端同乘 <span class="tex-math">d_m^k</span> 并对 <span class="tex-math">k</span> 从 <span class="tex-math">1</span> 到 <span class="tex-math">m</span> 求和，利用 <span class="tex-math">u_m = \sum_{k=1}^m d_m^k w_k</span> 可得 <span class="tex-math">\int_U |\nabla u_m|^2 \,\mathrm{d}\bm{x} = \int_U f u_m \,\mathrm{d}\bm{x}</span>。由 Cauchy–Schwarz 不等式和 Poincaré 不等式得到 <span class="tex-math tex-display">\|\nabla u_m\|_{L^2}^2 \leqslant \|f\|_{L^2}\|u_m\|_{L^2} \leqslant C\|f\|_{L^2}\|\nabla u_m\|_{L^2} \Rightarrow \|\nabla u_m\|_{L^2} \leqslant C\|f\|_{L^2}.</span> 这表明 <span class="tex-math">\{u_m\}</span> 在 <span class="tex-math">H_0^1(U)</span> 中一致有界。由弱紧性得知必存在子列（仍记为 <span class="tex-math">\{u_m\}</span>）和 <span class="tex-math">u \in H_0^1(U)</span>，使得 <span class="tex-math">u_m \rightharpoonup u</span> 在 <span class="tex-math">H_0^1(U)</span> 中弱收敛。</p>
<p>接下来证明 <span class="tex-math">u</span> 是弱解。对任意固定的 <span class="tex-math">v \in H_0^1(U)</span>，由于 <span class="tex-math">\{w_k\}</span> 是标准正交基，存在由前 <span class="tex-math">m</span> 个基底构成的组合 <span class="tex-math">v_m = \sum_{k=1}^m c_k w_k</span>，使得当 <span class="tex-math">m \to \infty</span> 时 <span class="tex-math">v_m</span> 在 <span class="tex-math">H_0^1</span> 中强收敛到 <span class="tex-math">v</span>。对任意给定的 <span class="tex-math">m</span> 有 <span class="tex-math tex-display">\int_U \nabla u_m \cdot \nabla v_m \,\mathrm{d}\bm{x} = \int_U f v_m \,\mathrm{d}\bm{x}.</span> 令 <span class="tex-math">m \to \infty</span>，由于 <span class="tex-math">u_m \rightharpoonup u</span> 在 <span class="tex-math">H_0^1(U)</span> 中弱收敛，且 <span class="tex-math">v_m \to v</span> 在 <span class="tex-math">H_0^1(U)</span> 中强收敛，所以左右两端内积均收敛 <span class="tex-math tex-display">\int_U \nabla u \cdot \nabla v \,\mathrm{d}\bm{x} = \int_U f v \,\mathrm{d}\bm{x}.</span> <span class="tex-math">\square</span></p>
</div>

## 试题 2（25 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u</span> 是如下热方程的光滑解 <span class="tex-math tex-display">\partial_t u - \Delta u = 0 \text{ in } (0,\infty) \times U, \quad u = 0 \text{ on } [0,\infty) \times \partial U, \quad u = g \in C^1(\overline{U}) \text{ on } \{t=0\} \times \overline{U}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（15 分）证明：存在仅依赖区域 <span class="tex-math">U</span> 的常数 <span class="tex-math">C &gt; 0</span>，使得对任意 <span class="tex-math">t &gt; 0</span> 成立不等式 <span class="tex-math">\int_U |u(t,\bm{x})|^2 \,\mathrm{d}\bm{x} \leqslant \mathrm{e}^{-Ct}\int_U |g(\bm{x})|^2 \,\mathrm{d}\bm{x}</span>。常数 <span class="tex-math">C</span> 的最大值是多少？<span class="tex-math">g</span> 取成什么函数时能够使得 <span class="tex-math">C</span> 达到最大值？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（10 分）证明或否定：<span class="tex-math">\displaystyle\lim_{t\to+\infty}\sup_{\bm{x}\in\overline{U}} |u(t,\bm{x})| = 0</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>解析.</strong>本题是作业原题（作业三的第 4 题），即证明有界区域、零边值热方程的能量和逐点指数衰减。需注意的是本题考虑的是有界区域情况，如果要使用热半群的衰减估计，则需要给出证明。</p>
<p><strong>证明.</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>方程乘 <span class="tex-math">u</span> 然后分部积分可得 <span class="tex-math tex-display">\frac{1}{2}\frac{\mathrm{d}}{\mathrm{d}t}\int_U u^2 \,\mathrm{d}\bm{x} = \int_U u\Delta u \,\mathrm{d}\bm{x} = -\int_U |\nabla u|^2 \,\mathrm{d}\bm{x}.</span> 据主特征值 <span class="tex-math">\lambda_1</span> 的变分原理知 <span class="tex-math">\int_U |\nabla u|^2 \,\mathrm{d}\bm{x} \geqslant \lambda_1\int_U u^2 \,\mathrm{d}\bm{x}</span>。代入上式得 <span class="tex-math tex-display">\frac{\mathrm{d}}{\mathrm{d}t}\|u(t)\|_{L^2}^2 \leqslant -2\lambda_1\|u(t)\|_{L^2}^2.</span> 由 Grönwall 不等式解得 <span class="tex-math">\|u(t)\|_{L^2}^2 \leqslant \mathrm{e}^{-2\lambda_1 t}\|g\|_{L^2}^2 \Rightarrow \|u(t,\cdot)\|_{L^2(U)} \leqslant \mathrm{e}^{-\lambda_1 t}\|g\|_{L^2(U)}</span>。当 <span class="tex-math">g = w_1</span> 时（即 <span class="tex-math">(-\Delta)</span> 的第一特征函数）上式可以取等号，所以 <span class="tex-math">C</span> 的最大值是 <span class="tex-math">2\lambda_1</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设主特征值 <span class="tex-math">\lambda_1</span> 对应的正特征函数为 <span class="tex-math">w_1(\bm{x})</span>，即 <span class="tex-math">-\Delta w_1 = \lambda_1 w_1</span>，且在 <span class="tex-math">U</span> 内 <span class="tex-math">w_1 &gt; 0</span>。考察函数 <span class="tex-math">v(t,\bm{x}) = C\mathrm{e}^{-\lambda_1 t}w_1(\bm{x})</span>。直接计算可知 <span class="tex-math">\partial_t v - \Delta v = -C\lambda_1\mathrm{e}^{-\lambda_1 t}w_1 - \mathrm{e}^{-\lambda_1 t}(-C\lambda_1 w_1) = 0</span>，即 <span class="tex-math">v</span> 也是热方程的光滑解。由于 <span class="tex-math">g \in C^1(\overline{U})</span> 且 <span class="tex-math">g|_{\partial U} = 0</span>，由讲义的问题 2.6.2 得知：存在常数 <span class="tex-math">C &gt; 0</span>，使得在 <span class="tex-math">\overline{U}</span> 上恒有 <span class="tex-math">-Cw_1(\bm{x}) \leqslant g(\bm{x}) \leqslant Cw_1(\bm{x})</span>。这即是初始时刻 <span class="tex-math">t = 0</span> 时的比较条件。由于 <span class="tex-math">u</span> 和 <span class="tex-math">\pm v</span> 在边界上均为零，由抛物方程弱极值原理（比较原理），对任意 <span class="tex-math">t &gt; 0</span> 都有 <span class="tex-math">-v(t,\bm{x}) \leqslant u(t,\bm{x}) \leqslant v(t,\bm{x})</span>。因此 <span class="tex-math">|u(t,\bm{x})| \leqslant C\mathrm{e}^{-\lambda_1 t}w_1(\bm{x}) \leqslant C'\mathrm{e}^{-\lambda_1 t}</span>。 <span class="tex-math">\square</span></p>
</dd>
</dl>
</div>

## 试题 3（20 分）

<div class="exam-body" v-pre>
<p>设空间维数 <span class="tex-math">d = 3</span>，函数 <span class="tex-math">u \in C([0,T]; H_0^1(U))</span>，<span class="tex-math">\partial_t u \in C([0,T]; L^2(U))</span> 是如下带阻尼的散焦波动方程的局部解： <span class="tex-math tex-display">\partial_t^2 u - \Delta u + \partial_t u + u^5 = 0 \;\; \bigl((t,\bm{x}) \in (0,T)\times U\bigr), \quad u|_{\partial U} = 0, \quad (u,\partial_t u)|_{t=0} = (\varphi,\psi) \in H_0^1(U)\times L^2(U).</span> 已知：若方程解的极大存在时间 <span class="tex-math">T_* &lt; \infty</span>，则 <span class="tex-math">\limsup_{t\nearrow T_*}\bigl[\|\nabla u(t,\cdot)\|_{L^2} + \|\partial_t u(t,\cdot)\|_{L^2}\bigr] = +\infty</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（8 分）证明：能量函数 <span class="tex-math">E_0(t) = \frac{1}{2}\int_U (\partial_t u)^2 + |\nabla u|^2 \,\mathrm{d}\bm{x} + \frac{1}{6}\int_U u^6 \,\mathrm{d}\bm{x}</span> 关于 <span class="tex-math">t</span> 单调递减，进而该局部解可以延拓为整体解。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（12 分）证明存在常数 <span class="tex-math">C, a &gt; 0</span> 使得 <span class="tex-math">E_0(t) \leqslant C E_0(0)\mathrm{e}^{-at}</span>。</p>
</dd>
</dl>
<p>提示：(2) 考虑先对 <span class="tex-math">E_\varepsilon(t) := E_0(t) + \varepsilon\int_U u\partial_t u \,\mathrm{d}\bm{x}</span> 做能量估计，然后思考如何做回 <span class="tex-math">E_0</span> 的估计。</p>
<p><strong>【解答】</strong> <strong>解析.</strong>本题 (2) 改编自作业五的第 1 题，讨论阻尼波方程的指数衰减估计，方程里面的非线性项 <span class="tex-math">u^5</span> 实际上并没有起本质作用，提示所述的方法是处理部分耗散双曲系统能量估计的经典方法之一。本题的 (1) 则是爆破准则与 <span class="tex-math">L^2</span> 能量估计的简单应用。</p>
<p><strong>证明.</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>将方程乘以 <span class="tex-math">\partial_t u</span> 并在 <span class="tex-math">U</span> 上积分。由于 <span class="tex-math">u|_{\partial U} = 0</span>，分部积分可得 <span class="tex-math tex-display">\frac{\mathrm{d}}{\mathrm{d}t}\left[\frac{1}{2}\int_U (\partial_t u)^2 + |\nabla u|^2 \,\mathrm{d}\bm{x} + \frac{1}{6}\int_U u^6 \,\mathrm{d}\bm{x}\right] + \int_U (\partial_t u)^2 \,\mathrm{d}\bm{x} = 0 \Rightarrow E_0'(t) = -\|\partial_t u(t)\|_{L^2(U)}^2 \leqslant 0.</span> 因此 <span class="tex-math">E_0(t)</span> 单调递减。而 <span class="tex-math">\|\nabla u(t)\|_{L^2}^2 + \|\partial_t u(t)\|_{L^2}^2 \leqslant 2E_0(t) \leqslant 2E_0(0)</span>，若极大存在时间 <span class="tex-math">T_* &lt; \infty</span>，则上述一致界与题设的爆破准则矛盾。因此解可以延拓为整体解。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>令 <span class="tex-math">E_\varepsilon(t) := E_0(t) + \varepsilon\int_U u\partial_t u \,\mathrm{d}\bm{x}</span>，其中 <span class="tex-math">0 &lt; \varepsilon \ll 1</span> 稍后选取。由 Poincaré 不等式和 Young 不等式，存在常数 <span class="tex-math">C_P &gt; 0</span> 使得下式成立 <span class="tex-math tex-display">\left|\int_U u\partial_t u \,\mathrm{d}\bm{x}\right| \leqslant \frac{\delta}{2}\|\partial_t u\|_{L^2}^2 + \frac{C_P}{2\delta}\|\nabla u\|_{L^2}^2,</span> 因此取 <span class="tex-math">\varepsilon &gt; 0</span> 足够小就可得 <span class="tex-math">E_\varepsilon</span> 与 <span class="tex-math">E_0</span> 等价，即存在 <span class="tex-math">c_0, C_0 &gt; 0</span> 使得 <span class="tex-math">c_0 E_0(t) \leqslant E_\varepsilon(t) \leqslant C_0 E_0(t)</span>。</p>
<p>下面计算交叉项的导数： <span class="tex-math tex-display">\begin{align*}
\frac{\mathrm{d}}{\mathrm{d}t}\int_U u\partial_t u \,\mathrm{d}\bm{x} &amp;= \int_U (\partial_t u)^2 \,\mathrm{d}\bm{x} + \int_U u\partial_t^2 u \,\mathrm{d}\bm{x} = \int_U (\partial_t u)^2 \,\mathrm{d}\bm{x} + \int_U u(\Delta u - \partial_t u - u^5)\,\mathrm{d}\bm{x} \\
&amp;= \|\partial_t u\|_{L^2}^2 - \|\nabla u\|_{L^2}^2 - \int_U u\partial_t u \,\mathrm{d}\bm{x} - \|u\|_{L^6}^6.
\end{align*}</span> 所以 <span class="tex-math">E_\varepsilon'(t) = -\|\partial_t u\|_{L^2}^2 + \varepsilon\|\partial_t u\|_{L^2}^2 - \varepsilon\|\nabla u\|_{L^2}^2 - \varepsilon\|u\|_{L^6}^6 - \varepsilon\int_U u\partial_t u \,\mathrm{d}\bm{x}</span>，再将 <span class="tex-math">\int_U u\partial_t u \,\mathrm{d}\bm{x}</span> 的估计代进来得到 <span class="tex-math tex-display">E_\varepsilon'(t) \leqslant -\left(1 - \varepsilon - \frac{\varepsilon\delta}{2}\right)\|\partial_t u\|_{L^2}^2 - \varepsilon\left(1 - \frac{C_P}{2\delta}\right)\|\nabla u\|_{L^2}^2 - \varepsilon\int_U u^6 \,\mathrm{d}\bm{x}.</span> 先固定 <span class="tex-math">\delta &gt; C_P/2</span>，再取 <span class="tex-math">\varepsilon &gt; 0</span> 足够小，则存在 <span class="tex-math">a_0 &gt; 0</span> 使得 <span class="tex-math tex-display">E_\varepsilon'(t) \leqslant -a_0\left(\|\partial_t u\|_{L^2}^2 + \|\nabla u\|_{L^2}^2 + \|u\|_{L^6}^6\right) \leqslant -a_1 E_0(t) \leqslant -a E_\varepsilon(t).</span> 由 Grönwall 不等式得到 <span class="tex-math">E_\varepsilon(t) \leqslant E_\varepsilon(0)\mathrm{e}^{-at}</span>，再利用 <span class="tex-math">E_\varepsilon</span> 与 <span class="tex-math">E_0</span> 的等价性就得到 <span class="tex-math">E_0(t) \leqslant C E_0(0)\mathrm{e}^{-at}</span>。 <span class="tex-math">\square</span></p>
</dd>
</dl>
<div class="center">
<p>请在试题 4A 和试题 4B 之中选取一题作答。</p>
</div>
</div>

## 试题 4A（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">B \subset \mathbb{R}^3</span> 是单位球。问：方程 <span class="tex-math">-\Delta u = u^5 \; (\bm{x} \in B)</span>，<span class="tex-math">u|_{\partial B} = 0</span> 是否存在<u>不恒为零的非负解</u> <span class="tex-math">u \in C^2(\overline{B})</span>？证明你的结论。</p>
<p>提示：从该方程能得到关于 <span class="tex-math">\frac{\partial u}{\partial N}\big|_{\partial B}</span> 的什么信息？本题若使用 Pohozaev 恒等式则必须详细推导。</p>
<p><strong>【解答】</strong> <strong>解析.</strong>本题是 Pohozaev 恒等式的直接应用，虽然 <span class="tex-math">d = 3</span> 时 <span class="tex-math">p = 5</span> 是临界指标，但是 Pohozaev 恒等式表明 <span class="tex-math">\frac{\partial u}{\partial N}\big|_{\partial B} \equiv 0</span>，再由强极值原理就得到了与 Hopf 引理矛盾的地方。需注意，如果把这道题的区域换成 <span class="tex-math">\mathbb{R}^d</span>，那么结论是变成“存在”，这个解被称作 Talenti bubble。</p>
<p><strong>证明.</strong>如果存在这样的 <span class="tex-math">u</span>，那么方程两边乘以 <span class="tex-math">u</span> 并积分得到能量估计 <span class="tex-math">\int_B |\nabla u|^2 \,\mathrm{d}\bm{x} = \int_B u^6 \,\mathrm{d}\bm{x}</span>。下面推导 Pohozaev 恒等式，方程两边同时乘以 <span class="tex-math">\bm{x}\cdot\nabla u</span> 并在 <span class="tex-math">B</span> 上积分，得到 <span class="tex-math tex-display">\int_B (-\Delta u)(\bm{x}\cdot\nabla u)\,\mathrm{d}\bm{x} = \int_B u^5(\bm{x}\cdot\nabla u)\,\mathrm{d}\bm{x}.</span> 上式左边记为 <span class="tex-math">A</span>，右边记为 <span class="tex-math">B</span>。<span class="exam-note">（注：此处记号 <span class="tex-math">B</span> 与单位球 <span class="tex-math">B</span> 重名，依上下文区分。）</span>左边分部积分得到 <span class="tex-math tex-display">A = \int_B (\partial_i u)\partial_i(x_j\partial_j u)\,\mathrm{d}\bm{x} - \int_{\partial B} (\partial_i u)N_i x_j(\partial_j u)\,\mathrm{d}S_{\bm{x}} =: A_1 + A_2.</span> 然后计算 <span class="tex-math">A_1</span>，直接拆括号得到 <span class="tex-math tex-display">\begin{align*}
A_1 &amp;= \int_B (\partial_i u)\bigl[\delta^{ij}(\partial_j u) + x_j(\partial_i\partial_j u)\bigr]\,\mathrm{d}\bm{x} = \int_B |\nabla u|^2 \,\mathrm{d}\bm{x} + \int_B \partial_j\!\left(\frac{|\nabla u|^2}{2}\right) x_j \,\mathrm{d}\bm{x} \\
&amp;= \left(1 - \frac{3}{2}\right)\int_B |\nabla u|^2 \,\mathrm{d}\bm{x} + \int_{\partial B} \frac{|\nabla u|^2}{2}\bigl(N(\bm{x})\cdot\bm{x}\bigr)\,\mathrm{d}S_{\bm{x}}.
\end{align*}</span> 现在我们来处理边界项，因为 <span class="tex-math">u|_{\partial B} = 0</span>，所以 <span class="tex-math">\forall\,\bm{x} \in \partial B</span>，梯度向量 <span class="tex-math">\nabla u(\bm{x})</span> 必定平行于法向量 <span class="tex-math">N(\bm{x})</span>（因为 <span class="tex-math">u|_{\partial B} = 0</span> 蕴含 <span class="tex-math">u</span> 在边界上的切向导数为零），因此 <span class="tex-math">\nabla u(\bm{x}) = \pm|\nabla u(\bm{x})|N(\bm{x})</span>。另一方面因为 <span class="tex-math">B</span> 是单位球，所以 <span class="tex-math">\partial B</span> 上有 <span class="tex-math">N(\bm{x}) = \bm{x}</span>，从而 <span class="tex-math">A_2 = -\int_{\partial B} |\nabla u|^2|\bm{x}|^2 \,\mathrm{d}S_{\bm{x}}</span>。</p>
<p>上述各式相加，我们得到 <span class="tex-math tex-display">A = -\frac{1}{2}\int_B |\nabla u|^2 \,\mathrm{d}\bm{x} - \frac{1}{2}\int_{\partial B} |\nabla u|^2|\bm{x}|^2 \,\mathrm{d}S_{\bm{x}} = -\frac{1}{2}\int_B |\nabla u|^2 \,\mathrm{d}\bm{x} - \frac{1}{2}\int_{\partial B} \left|\frac{\partial u}{\partial N}\right|^2 |\bm{x}|^2 \,\mathrm{d}S_{\bm{x}}.</span> 接下来我们再计算 <span class="tex-math">B</span>，分部积分得到 <span class="tex-math tex-display">B := \int_B u^5 x_j(\partial_j u)\,\mathrm{d}\bm{x} = \int_B \partial_j\!\left(\frac{u^6}{6}\right) x_j \,\mathrm{d}\bm{x} = -\frac{1}{2}\int_B u^6 \,\mathrm{d}\bm{x}.</span> 而 <span class="tex-math">A = B</span>，所以现在得到如下 Pohozaev 恒等式 <span class="tex-math tex-display">\frac{1}{2}\int_B |\nabla u|^2 \,\mathrm{d}\bm{x} + \frac{1}{2}\int_{\partial B} \left|\frac{\partial u}{\partial N}\right|^2 |\bm{x}|^2 \,\mathrm{d}S_{\bm{x}} = \frac{1}{2}\int_B u^6 \,\mathrm{d}\bm{x}.</span> 再结合能量估计 <span class="tex-math">\int_B |\nabla u|^2 \,\mathrm{d}\bm{x} = \int_B u^6 \,\mathrm{d}\bm{x}</span> 我们得到 <span class="tex-math">\frac{\partial u}{\partial N}\big|_{\partial B} \equiv 0</span>。但现在 <span class="tex-math">u \geqslant 0</span> 且不恒为零，并满足 <span class="tex-math">-\Delta u = u^5 \geqslant 0</span> in <span class="tex-math">B</span>，据强极值原理得到 <span class="tex-math">u &gt; 0</span> in <span class="tex-math">B</span>（否则 <span class="tex-math">u</span> 在内部达到最小值，迫使 <span class="tex-math">u</span> 为常数）。现在再由 Hopf 引理，单位球边界上应有 <span class="tex-math">\frac{\partial u}{\partial N}\big|_{\partial B} &lt; 0</span>，矛盾。 <span class="tex-math">\square</span></p>
</div>

## 试题 4B（20 分）

<div class="exam-body" v-pre>
<p>设正整数 <span class="tex-math">m \geqslant 1</span>，<span class="tex-math">d \geqslant 2</span>，定义各向异性 Sobolev 空间 <span class="tex-math">H_*^m(\mathbb{R}_+^d)</span>，<span class="tex-math">H_{**}^m(\mathbb{R}_+^d)</span> 如下 <span class="tex-math tex-display">\begin{align*}
H_*^m(\mathbb{R}_+^d) &amp;:= \left\{f \in L^2(\mathbb{R}_+^d) : \|f\|_{m,*} := \sum_{|\alpha|+2k\leqslant m} \|\bar{\partial}^\alpha\partial_d^k f\|_{L^2(\mathbb{R}_+^d)} &lt; \infty\right\}, \quad H_*^0(\mathbb{R}_+^d) = L^2(\mathbb{R}_+^d), \\
H_{**}^m(\mathbb{R}_+^d) &amp;:= \left\{f \in H_*^m(\mathbb{R}_+^d) : \partial_d f \in H_*^{m-1}(\mathbb{R}_+^d), \text{ 即 } \|f\|_{m,**} := \sum_{\substack{|\alpha|+2k\leqslant m+1 \\ |\alpha|\leqslant m}} \|\bar{\partial}^\alpha\partial_d^k f\|_{L^2(\mathbb{R}_+^d)} &lt; \infty\right\}.
\end{align*}</span> 其中 <span class="tex-math">\bar{\partial}^\alpha := \partial_1^{\alpha_1}\cdots\partial_{d-1}^{\alpha_{d-1}}</span> 表示切向导数，<span class="tex-math">|\alpha| := \alpha_1 + \cdots + \alpha_{d-1}</span>。记 <span class="tex-math">\operatorname{Tr}</span> 是迹算子，且当 <span class="tex-math">f \in C(\overline{\mathbb{R}_+^d}) \cap H_*^m(\mathbb{R}_+^d)</span> 时 <span class="tex-math">\operatorname{Tr}f = f|_{\partial\mathbb{R}_+^d}</span>。证明如下结论：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（12 分）当 <span class="tex-math">m \geqslant 2</span> 时，<span class="tex-math">\operatorname{Tr}\colon H_*^m(\mathbb{R}_+^d) \to H^{m-1}(\partial\mathbb{R}_+^d)</span> 是有界线性算子；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（8 分）对任意正整数 <span class="tex-math">m</span>，<span class="tex-math">\operatorname{Tr}\colon H_{**}^m(\mathbb{R}_+^d) \to H^{m-\frac{1}{2}}(\partial\mathbb{R}_+^d)</span> 是有界线性算子。</p>
</dd>
</dl>
<p>提示：思考为什么说迹定理的本质是 Gauss–Green 公式？本题可直接对光滑到边、且在无穷远处速降的函数证明，不需写逼近过程。</p>
<p><strong>【解答】</strong> <strong>解析.</strong>本题是各向异性 Sobolev 空间的迹定理，证明方法是照葫芦画瓢模仿 <span class="tex-math">H^s</span> 迹定理的证明。我们在课堂上已经多次强调，迹定理本质就是反过来用 Gauss–Green 公式（从边界返回内部）。这类各向异性空间在处理高维双曲守恒律边值问题的能量估计时起到了关键作用，尤其是对具有特征边界条件的情况，例如可压缩理想气体方程的固壁问题等等，使用标准 Sobolev 空间 <span class="tex-math">H^m</span> 有可能无法封闭能量估计（例如理想磁流体方程组带完美电导体边界条件，这也是原始物理模型之一要求的边界条件）。该类函数空间最早是在 1982 年由陈恕行院士提出使用，后来得到了广泛应用。</p>
<p><strong>证明.</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\beta \in \mathbb{N}^d</span> 是多重指标，满足 <span class="tex-math">|\beta| \leqslant m - 1</span> 和 <span class="tex-math">\beta_d = 0</span>，并不妨设 <span class="tex-math">\beta_1 &gt; 0</span>。<span class="exam-errata">（勘误：求和含 <span class="tex-math">\beta=0</span> 的项，该项无需分部积分，直接用 Cauchy–Schwarz 不等式及 <span class="tex-math">m\geqslant 2</span> 时 <span class="tex-math">\|\partial_d f\|_{L^2},\|f\|_{L^2}\leqslant \|f\|_{m,*}</span> 估计即可；对一般 <span class="tex-math">|\beta|\geqslant 1</span> 需按分量选取满足 <span class="tex-math">\beta_j&gt;0</span> 的 <span class="tex-math">\mathbf{e}_j</span> 替代 <span class="tex-math">\mathbf{e}_1</span>。）</span>注意到 <span class="tex-math">\partial\mathbb{R}_+^d</span> 的单位外法向量是 <span class="tex-math">N = (0,\cdots,0,-1)</span>。所以由 Gauss–Green 公式得到（注：<span class="tex-math">\mathbf{e}_1 = (1,0,\cdots,0) \in \mathbb{N}^d</span>） <span class="tex-math tex-display">\begin{align*}
\|\operatorname{Tr}f\|_{H^{m-1}(\partial\mathbb{R}_+^d)}^2 &amp;= \sum_{|\beta|\leqslant m-1} \int_{\partial\mathbb{R}_+^d} |\partial^\beta f(\bm{x}',0)|^2 \,\mathrm{d}\bm{x}' = -2\sum_{|\beta|\leqslant m-1} \int_0^\infty\int_{\mathbb{R}^{d-1}} (\partial_d\partial^\beta f)(\partial^\beta f)\,\mathrm{d}\bm{x}'\,\mathrm{d}x_d \\
&amp;= 2\sum_{|\beta|\leqslant m-1} \int_0^\infty\int_{\mathbb{R}^{d-1}} (\partial_d\partial^{\beta-\mathbf{e}_1} f)(\partial^{\beta+\mathbf{e}_1} f)\,\mathrm{d}\bm{x}'\,\mathrm{d}x_d \leqslant 2\|f\|_{m,*}^2.
\end{align*}</span> <span class="exam-errata">（勘误：若 <span class="tex-math">f</span> 为复值函数，等号右端积分应取实部 <span class="tex-math">\operatorname{Re}</span> 并对其中一个因子取复共轭。）</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由 Plancherel 恒等式再分部积分直接可以算得答案 <span class="tex-math tex-display">\begin{align*}
\|\operatorname{Tr}f\|_{H^{m-\frac{1}{2}}(\partial\mathbb{R}_+^d)}^2 &amp;= \int_{\partial\mathbb{R}_+^d} \langle\bm{\xi}'\rangle^{2m-1}|\hat{f}(\bm{\xi}',0)|^2 \,\mathrm{d}\bm{\xi}' \\
&amp;= -2\operatorname{Re}\int_0^\infty\int_{\mathbb{R}^{d-1}} \bigl(\langle\bm{\xi}'\rangle^m \overline{\hat{f}(\bm{\xi}',x_d)}\bigr)\bigl(\langle\bm{\xi}'\rangle^{m-1}\partial_{x_d}\hat{f}(\bm{\xi}',x_d)\bigr)\,\mathrm{d}\bm{\xi}'\,\mathrm{d}x_d \\
&amp;= -2\int_0^\infty\int_{\mathbb{R}^{d-1}} \langle\nabla'\rangle^m f\,\partial_{x_d}\langle\nabla'\rangle^{m-1} f \,\mathrm{d}\bm{x}'\,\mathrm{d}x_d \leqslant 2\|f\|_{m,*}\|\partial_d f\|_{m-1,*}.
\end{align*}</span> <span class="exam-errata">（勘误：若 <span class="tex-math">f</span> 为复值函数，第三行应保留 <span class="tex-math">\operatorname{Re}</span> 并对第一个因子取复共轭；另外由 <span class="tex-math">(1+|\bm{\xi}'|^2)^m = \sum_{|\alpha|\leqslant m}\frac{m!}{(m-|\alpha|)!\alpha!}|\bm{\xi}'^\alpha|^2</span>，最末不等式一般需乘仅依赖 <span class="tex-math">m,d</span> 的常数 <span class="tex-math">C</span>（再结合 <span class="tex-math">\|f\|_{m,*}\|\partial_d f\|_{m-1,*}\leqslant \|f\|_{m,**}^2</span> 得有界性）。）</span> <span class="tex-math">\square</span></p>
</dd>
</dl>
<div class="center">
<p>请在试题 5A 和试题 5B 之中选取一题作答。</p>
</div>
</div>

## 试题 5A（50 分）

<div class="exam-body" v-pre>
<p>记半空间 <span class="tex-math">\Omega = \{\bm{x} = (x_1, x_2) \in \mathbb{R}^2 : x_1 &gt; 0\}</span>。设 <span class="tex-math">\mathbf{b}</span> 为常值向量，<span class="tex-math">g \in C_c^\infty(\Omega)</span>，对参数 <span class="tex-math">\varepsilon \in (0,1]</span>，考虑 <span class="tex-math">\mathbb{R}_+^2</span> 上的黏性对流–扩散方程初边值问题： <span class="tex-math tex-display">\begin{equation*}
\partial_t u^\varepsilon + \mathbf{b}\cdot\nabla u^\varepsilon - \varepsilon\Delta u^\varepsilon = 0\,(t\in(0,T),\bm{x}\in\Omega),\; u^\varepsilon = 0\,(t\in[0,T],\bm{x}\in\partial\Omega),\; u^\varepsilon(0,\bm{x}) = g(\bm{x})\,(\bm{x}\in\overline{\Omega}). \tag{$P_\varepsilon$}
\end{equation*}</span> 已知对任意 <span class="tex-math">\varepsilon &gt; 0</span>，<span class="tex-math">(P_\varepsilon)</span> 存在充分光滑的解 <span class="tex-math">u^\varepsilon</span>。再设 <span class="tex-math">u(t,\bm{x}) = \tilde{g}(\bm{x} - t\mathbf{b})</span> 为如下传输方程的一个光滑解 <span class="tex-math tex-display">\begin{equation*}
\partial_t u + \mathbf{b}\cdot\nabla u = 0 \quad (t\in(0,T),\, \bm{x}\in\Omega), \qquad u(0,\bm{x}) = g(\bm{x}) \quad (\bm{x}\in\overline{\Omega}), \tag{$P_0$}
\end{equation*}</span> 其中 <span class="tex-math">\tilde{g} := g\mathbf{1}_\Omega \in C_c^\infty(\mathbb{R}^2)</span> 是 <span class="tex-math">g</span> 在 <span class="tex-math">\mathbb{R}^2</span> 上的零延拓。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">\mathbf{b} = (1,0)</span>，证明如下结论：</p>
<dl class="exam-list">
<dt><span>(1a)</span></dt>
<dd>
<p>（9 分）存在不依赖 <span class="tex-math">\varepsilon</span> 的常数 <span class="tex-math">C &gt; 0</span> 使得 <span class="tex-math">\displaystyle\sup_{t\in[0,T]} \|u^\varepsilon(t,\cdot)\|_{H^1(\Omega)} \leqslant C</span>。</p>
</dd>
<dt><span>(1b)</span></dt>
<dd>
<p>（6 分）<span class="tex-math">(P_0)</span> 的解满足 <span class="tex-math">u|_{\partial\Omega} = 0</span>，且存在不依赖 <span class="tex-math">\varepsilon</span> 的常数 <span class="tex-math">C &gt; 0</span> 使得 <span class="tex-math">\displaystyle\sup_{t\in[0,T]} \|u^\varepsilon(t,\cdot) - u(t,\cdot)\|_{L^2(\Omega)} \leqslant C\varepsilon</span>。</p>
</dd>
</dl>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（35 分，附加题）设 <span class="tex-math">\mathbf{b} = (-1,0)</span> 并记 <span class="tex-math">a(t,x_2) = u(t,0,x_2)</span>。已知存在 <span class="tex-math">t_0 \in (0,T)</span> 使得 <span class="tex-math">a(t_0,\cdot)</span> 不恒为零。</p>
<dl class="exam-list">
<dt><span>(2a)</span></dt>
<dd>
<p>（7 分）证明：<span class="tex-math">\displaystyle\sup_{t\in[0,T]} \|u^\varepsilon(t,\cdot)\|_{H^1(\Omega)}</span> 不再关于 <span class="tex-math">\varepsilon</span> 一致有界。</p>
</dd>
<dt><span>(2b)</span></dt>
<dd>
<p>（14 分）证明：存在零阶校正 <span class="tex-math">\theta_0</span> 使得逼近解 <span class="tex-math">u_{\mathrm{app},0}^\varepsilon(t,x_1,x_2) := u(t,x_1,x_2) + \theta_0(t,x_1/\varepsilon,x_2)</span> 满足 <span class="tex-math tex-display">u_{\mathrm{app},0}^\varepsilon(t,0,x_2) \equiv 0, \qquad \sup_{t\in[0,T]} \|u^\varepsilon(t,\cdot) - u_{\mathrm{app},0}^\varepsilon(t,\cdot)\|_{L^2(\Omega)} \leqslant C\sqrt{\varepsilon},</span> 其中这个 <span class="tex-math">C &gt; 0</span> 不依赖 <span class="tex-math">\varepsilon</span>。</p>
</dd>
<dt><span>(2c)</span></dt>
<dd>
<p>（14 分）是否存在一阶逼近解 <span class="tex-math">u_{\mathrm{app},1}^\varepsilon(t,x_1,x_2)</span>，它仅依赖 <span class="tex-math">u</span> 和 (2b) 中的零阶校正函数 <span class="tex-math">\theta_0</span>（及其导数）而不依赖 <span class="tex-math">u^\varepsilon</span>，并满足 <span class="tex-math tex-display">u_{\mathrm{app},1}^\varepsilon(t,0,x_2) \equiv 0, \qquad \sup_{t\in[0,T]} \|u^\varepsilon(t,\cdot) - u_{\mathrm{app},1}^\varepsilon(t,\cdot)\|_{L^2(\Omega)} \leqslant C\varepsilon?</span> 其中这个 <span class="tex-math">C &gt; 0</span> 不依赖 <span class="tex-math">\varepsilon</span>。证明你的结论。</p>
</dd>
</dl>
</dd>
</dl>
<p>提示：(2c) 仍然需要加入含有“快变量” <span class="tex-math">z := x_1/\varepsilon</span> 的一阶校正函数，思考该校正项的尺度关于 <span class="tex-math">\varepsilon</span> 应该有怎样的阶？</p>
<p><strong>【解答】</strong> <strong>解析.</strong>本题改编自作业三的第 5 题，原题是 Neumann 边界条件，对应弱边界层，即 <span class="tex-math">u^\varepsilon</span> 收敛但是 <span class="tex-math">\partial_1 u^\varepsilon</span> 的边值在取无黏极限时出现不匹配。本题则换成了 Dirichlet 边界条件，第 (1) 问的情况不出现边界层，标准的能量估计即可完成证明；而第 (2) 问改变入流方向后则会出现 <span class="tex-math">u^\varepsilon</span> 自身的边值取无黏极限后不匹配的情况，也就是强边界层。本题的附加部分就是通过边界层渐近展开找出校正函数，以求得完整的无黏极限。</p>
<p><strong>证明.</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>记 <span class="tex-math">\mathcal{L}_\varepsilon := \partial_t + \mathbf{b}\cdot\nabla - \varepsilon\Delta</span>。</p>
<dl class="exam-list">
<dt><span>(1a)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbf{b} = (1,0)</span>。先乘以 <span class="tex-math">u^\varepsilon</span> 积分，由 <span class="tex-math">u^\varepsilon|_{\partial\Omega} = 0</span> 得 <span class="tex-math tex-display">\frac{1}{2}\frac{\mathrm{d}}{\mathrm{d}t}\|u^\varepsilon\|_{L^2(\Omega)}^2 + \varepsilon\|\nabla u^\varepsilon\|_{L^2(\Omega)}^2 = 0 \Rightarrow \sup_{t\in[0,T]} \|u^\varepsilon(t)\|_{L^2} \leqslant \|g\|_{L^2}.</span> 再将方程两边乘以 <span class="tex-math">-\Delta u^\varepsilon</span> 并积分。因为切向导数 <span class="tex-math">\partial_t u^\varepsilon = \partial_2 u^\varepsilon = 0</span> on <span class="tex-math">\partial\Omega</span>，所以 <span class="tex-math tex-display">\frac{1}{2}\frac{\mathrm{d}}{\mathrm{d}t}\|\nabla u^\varepsilon\|_{L^2}^2 + \frac{1}{2}\int_{\partial\Omega} |\partial_1 u^\varepsilon|^2 \,\mathrm{d}S + \varepsilon\|\Delta u^\varepsilon\|_{L^2}^2 = 0, \Rightarrow \sup_{t\in[0,T]} \|\nabla u^\varepsilon(t)\|_{L^2} \leqslant \|\nabla g\|_{L^2}.</span> 如上两式相加即得：存在不依赖 <span class="tex-math">\varepsilon</span> 的常数 <span class="tex-math">C &gt; 0</span>，使得 <span class="tex-math tex-display">\sup_{t\in[0,T]} \|u^\varepsilon(t)\|_{H^1(\Omega)} \leqslant C.</span></p>
</dd>
<dt><span>(1b)</span></dt>
<dd>
<p>由于 <span class="tex-math">\tilde{g}</span> 在 <span class="tex-math">x_1 \leqslant 0</span> 附近为零，故 <span class="tex-math">u(t,0,x_2) = \tilde{g}(-t,x_2) = 0</span>。令 <span class="tex-math">w^\varepsilon = u^\varepsilon - u</span>，则由 <span class="tex-math">u</span> 的方程可得 <span class="tex-math tex-display">\partial_t w^\varepsilon + \partial_1 w^\varepsilon - \varepsilon\Delta w^\varepsilon = \varepsilon\Delta u, \qquad w^\varepsilon|_{\partial\Omega} = 0, \qquad w^\varepsilon(0) = 0.</span> 乘以 <span class="tex-math">w^\varepsilon</span> 并积分，得 <span class="tex-math tex-display">\frac{1}{2}\frac{\mathrm{d}}{\mathrm{d}t}\|w^\varepsilon\|_{L^2}^2 + \varepsilon\|\nabla w^\varepsilon\|_{L^2}^2 = \varepsilon\int_\Omega \Delta u\, w^\varepsilon \,\mathrm{d}\bm{x} \leqslant \varepsilon\|\Delta u\|_{L^2}\|w^\varepsilon\|_{L^2} \Rightarrow \frac{\mathrm{d}}{\mathrm{d}t}\|w^\varepsilon(t)\|_{L^2} \leqslant \varepsilon\|\Delta u(t)\|_{L^2}.</span> 由 <span class="tex-math">w^\varepsilon(0) = 0</span>，代入 <span class="tex-math">u</span> 的表达式得 <span class="tex-math">\|w^\varepsilon(t)\|_{L^2} \leqslant \varepsilon\int_0^t \|\Delta u(s)\|_{L^2}\,\mathrm{d}s \leqslant C\varepsilon</span>，其中 <span class="tex-math">C &gt; 0</span> 依赖 <span class="tex-math">g, T</span> 但不依赖 <span class="tex-math">\varepsilon</span>。故 <span class="tex-math tex-display">\sup_{t\in[0,T]} \|u^\varepsilon(t) - u(t)\|_{L^2(\Omega)} \leqslant C\varepsilon.</span></p>
</dd>
</dl>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>本题实际上可以用 (2b) 反过来证明 (2a)，但是这么做的前提是你得先证明 (2b)，否则不得分。此时 <span class="tex-math">\mathbf{b} = (-1,0)</span>。则黏性问题写作 <span class="tex-math tex-display">\partial_t u^\varepsilon - \partial_1 u^\varepsilon - \varepsilon\Delta u^\varepsilon = 0 \quad \text{in } (0,T)\times\Omega, \qquad u^\varepsilon|_{\partial\Omega} = 0, \qquad u^\varepsilon|_{t=0} = g.</span> 由题中无黏解的定义可知 <span class="tex-math">u(t,x_1,x_2) = \tilde{g}(x_1+t,x_2)</span>，因此 <span class="tex-math">a(t,x_2) = u(t,0,x_2) = \tilde{g}(t,x_2)</span>。今已知 <span class="tex-math">t_0 \in (0,T)</span> 使得 <span class="tex-math">a(t_0,\cdot)</span> 不恒为零，于是存在开区间 <span class="tex-math">I \subset (0,T)</span> 使得 <span class="tex-math">\|a(t,\cdot)\|_{L^2(\mathbb{R}_{x_2})} &gt; 0</span> 对任意 <span class="tex-math">t \in I</span> 成立。</p>
<dl class="exam-list">
<dt><span>(2a)</span></dt>
<dd>
<p>反证法，假设 <span class="tex-math">\sup_{t\in[0,T]} \|u^\varepsilon(t,\cdot)\|_{H^1(\Omega)}</span> 关于 <span class="tex-math">\varepsilon</span> 一致有界，则存在常数 <span class="tex-math">C &gt; 0</span> 使得对任何子列 <span class="tex-math">\varepsilon_j \to 0</span> 有 <span class="tex-math">\sup_{t\in[0,T]} \|u^{\varepsilon_j}(t,\cdot)\|_{H^1(\Omega)} \leqslant C</span>。又因为 <span class="tex-math">u^{\varepsilon_j}|_{\partial\Omega} = 0</span>，所以 <span class="tex-math">u^{\varepsilon_j} \in L^\infty(0,T; H_0^1(\Omega))</span> 且在该空间中一致有界。于是存在子列（仍记为 <span class="tex-math">u^{\varepsilon_j}</span>）以及极限函数 <span class="tex-math">v \in L^\infty(0,T; H_0^1(\Omega))</span> 使得 <span class="tex-math">u^{\varepsilon_j} \overset{*}{\rightharpoonup} v</span> in <span class="tex-math">L^\infty(0,T; H_0^1(\Omega))</span>，由迹定理知 <span class="tex-math">\operatorname{Tr}v(t,\cdot) = 0</span> 对 a.e. <span class="tex-math">t \in (0,T)</span> 成立。</p>
<p>接下来证明 <span class="tex-math">v</span> 必须等于无黏解 <span class="tex-math">u</span>。任取 <span class="tex-math">\varphi \in C_c^\infty([0,T)\times\Omega)</span>，注意 <span class="tex-math">\operatorname{Spt}\varphi(t,\cdot) \Subset \Omega</span>，故分部积分时没有空间边界项。由黏性方程可得 <span class="tex-math tex-display">\int_0^T\int_\Omega u^{\varepsilon_j}(-\partial_t\varphi + \partial_1\varphi)\,\mathrm{d}\bm{x}\,\mathrm{d}t - \int_\Omega g(\bm{x})\varphi(0,\bm{x})\,\mathrm{d}\bm{x} + \varepsilon_j\int_0^T\int_\Omega \nabla u^{\varepsilon_j}\cdot\nabla\varphi\,\mathrm{d}\bm{x}\,\mathrm{d}t = 0.</span> 令 <span class="tex-math">j \to \infty</span>，由 <span class="tex-math">H^1</span> 一致有界性知上式第三项趋于零，从而 <span class="tex-math tex-display">\int_0^T\int_\Omega v(-\partial_t\varphi + \partial_1\varphi)\,\mathrm{d}\bm{x}\,\mathrm{d}t - \int_\Omega g(\bm{x})\varphi(0,\bm{x})\,\mathrm{d}\bm{x} = 0.</span> 这说明 <span class="tex-math">v</span> 是传输方程 <span class="tex-math">\partial_t v - \partial_1 v = 0</span>，<span class="tex-math">v(0,\bm{x}) = g</span> 在 <span class="tex-math">(0,T)\times\Omega</span> 中的弱解。由于此时边界 <span class="tex-math">x_1 = 0</span> 为出流边界，该传输方程初值可以唯一确定解，且显式解为 <span class="tex-math">v(t,x_1,x_2) = \tilde{g}(x_1+t,x_2) = u(t,x_1,x_2)</span>。因此 <span class="tex-math tex-display">\operatorname{Tr}v(t,x_2) = v(t,0,x_2) = u(t,0,x_2) = a(t,x_2) = 0, \quad \text{for a.e. } t \in (0,T).</span> 这与 <span class="tex-math">\|a(t,\cdot)\|_{L^2(\mathbb{R}_{x_2})} &gt; 0</span>（<span class="tex-math">t \in I</span>）矛盾。</p>
</dd>
<dt><span>(2b)</span></dt>
<dd>
<p>这一问是零阶边界层校正，记 <span class="tex-math">\mathcal{L}_\varepsilon = \partial_t - \partial_1 - \varepsilon\Delta</span>，传输方程解为 <span class="tex-math tex-display">u(t,x_1,x_2) = g(x_1+t,x_2), \qquad a(t,x_2) = u(t,0,x_2) = g(t,x_2).</span> 引入快变量 <span class="tex-math">z = \frac{x_1}{\varepsilon}</span>，若 <span class="tex-math">\theta = \theta(t,z,x_2)</span>，则 <span class="tex-math tex-display">\mathcal{L}_\varepsilon\theta = \partial_t\theta - \varepsilon\partial_2^2\theta - \frac{1}{\varepsilon}(\partial_z\theta + \partial_z^2\theta).</span> 为消去最高阶 <span class="tex-math">\varepsilon^{-1}</span> 项，我们需要 <span class="tex-math">\theta_0</span> 满足 <span class="tex-math tex-display">\partial_z^2\theta_0 + \partial_z\theta_0 = 0, \qquad \theta_0(t,0,x_2) = -a(t,x_2), \qquad \theta_0(t,z,x_2) \to 0 \quad (z\to+\infty).</span> 求解该常微分方程，算出零阶校正函数为 <span class="tex-math">\theta_0(t,z,x_2) = -a(t,x_2)\mathrm{e}^{-z}</span>。</p>
<p>现在我们定义零阶逼近解 <span class="tex-math">u_{\mathrm{app},0}^\varepsilon(t,x_1,x_2) := u(t,x_1,x_2) + \theta_0\bigl(t,\frac{x_1}{\varepsilon},x_2\bigr)</span>，则据定义即可算出该函数边值是零、初值是 <span class="tex-math">g</span>。接下来估计收敛速率，由于 <span class="tex-math">u</span> 满足 <span class="tex-math">\partial_t u - \partial_1 u = 0</span>，所以 <span class="tex-math">\mathcal{L}_\varepsilon u = -\varepsilon\Delta u</span>。又由 <span class="tex-math">\partial_z^2\theta_0 + \partial_z\theta_0 = 0</span> 得 <span class="tex-math">\mathcal{L}_\varepsilon\theta_0 = \partial_t\theta_0 - \varepsilon\partial_2^2\theta_0</span>。因此 <span class="tex-math tex-display">R_0^\varepsilon := \mathcal{L}_\varepsilon u_{\mathrm{app},0}^\varepsilon = -\varepsilon\Delta u + \partial_t\theta_0\!\left(t,\frac{x_1}{\varepsilon},x_2\right) - \varepsilon\partial_2^2\theta_0\!\left(t,\frac{x_1}{\varepsilon},x_2\right).</span> 其中 <span class="tex-math tex-display">\left\|\partial_t\theta_0\!\left(t,\frac{x_1}{\varepsilon},x_2\right)\right\|_{L^2(\Omega)} = \varepsilon^{1/2}\|\partial_t\theta_0(t,z,x_2)\|_{L^2(\mathbb{R}_+\times\mathbb{R})} \leqslant C\sqrt{\varepsilon},</span> 而其余项为 <span class="tex-math">O(\varepsilon)</span> 或 <span class="tex-math">O(\varepsilon^{3/2})</span>，故 <span class="tex-math">\|R_0^\varepsilon(t)\|_{L^2(\Omega)} \leqslant C\sqrt{\varepsilon}</span>。</p>
<p>现在令 <span class="tex-math">w_0^\varepsilon = u^\varepsilon - u_{\mathrm{app},0}^\varepsilon</span>，则 <span class="tex-math tex-display">\mathcal{L}_\varepsilon w_0^\varepsilon = -R_0^\varepsilon, \qquad w_0^\varepsilon|_{\partial\Omega} = 0, \qquad w_0^\varepsilon(0) = 0.</span> 直接作能量估计得到 <span class="tex-math tex-display">\frac{1}{2}\frac{\mathrm{d}}{\mathrm{d}t}\|w_0^\varepsilon\|_{L^2}^2 + \varepsilon\|\nabla w_0^\varepsilon\|_{L^2}^2 \leqslant \|R_0^\varepsilon\|_{L^2}\|w_0^\varepsilon\|_{L^2} \Rightarrow \frac{\mathrm{d}}{\mathrm{d}t}\|w_0^\varepsilon(t)\|_{L^2} \leqslant \|R_0^\varepsilon(t)\|_{L^2} \leqslant C\sqrt{\varepsilon}.</span> 由 <span class="tex-math">w_0^\varepsilon(0) = 0</span>，得到 <span class="tex-math">\sup_{t\in[0,T]} \|u^\varepsilon(t) - u_{\mathrm{app},0}^\varepsilon(t)\|_{L^2(\Omega)} \leqslant C\sqrt{\varepsilon}</span>。</p>
</dd>
<dt><span>(2c)</span></dt>
<dd>
<p>我们先假设存在这样的一阶逼近，然后看一阶校正函数满足的方程是否有解。由 (2b) 零阶残差中的主项是 <span class="tex-math">\partial_t\theta_0</span>，其 <span class="tex-math">L^2</span> 尺度是 <span class="tex-math">\sqrt{\varepsilon}</span>；要改善到 <span class="tex-math">O(\varepsilon)</span>，需要加入尺度为 <span class="tex-math">\varepsilon</span> 的一阶边界层校正。令 <span class="tex-math tex-display">u_{\mathrm{app},1}^\varepsilon := u + \theta_0\!\left(t,\frac{x_1}{\varepsilon},x_2\right) + \varepsilon\theta_1\!\left(t,\frac{x_1}{\varepsilon},x_2\right),</span> 首先计算 <span class="tex-math">\mathcal{L}_\varepsilon(\varepsilon\theta_1) = \varepsilon\partial_t\theta_1 - \partial_z\theta_1 - \partial_z^2\theta_1 - \varepsilon^2\partial_2^2\theta_1</span>，因此一阶逼近解 <span class="tex-math">u_{\mathrm{app},1}^\varepsilon</span> 满足 <span class="tex-math tex-display">\mathcal{L}_\varepsilon u_{\mathrm{app},1}^\varepsilon = \partial_t\theta_0 - (\partial_z^2\theta_1 + \partial_z\theta_1) - \varepsilon\Delta u - \varepsilon\partial_2^2\theta_0 + \varepsilon\partial_t\theta_1 - \varepsilon^2\partial_2^2\theta_1,</span> 为了消去 <span class="tex-math">O(1)</span> 主项（也就是 (2b) 中导致收敛速率只有 <span class="tex-math">O(\sqrt{\varepsilon})</span> 的 <span class="tex-math">\partial_t\theta_0</span> 项），我们要求一阶校正函数 <span class="tex-math">\theta_1</span> 满足 <span class="tex-math tex-display">\partial_z^2\theta_1 + \partial_z\theta_1 = \partial_t\theta_0, \qquad \theta_1(t,0,x_2) = 0, \qquad \theta_1(t,z,x_2) \to 0 \quad (z\to+\infty).</span> 由于 <span class="tex-math">\theta_0 = -a\mathrm{e}^{-z}</span>，所以 <span class="tex-math">\partial_t\theta_0 = -\partial_t a\mathrm{e}^{-z}</span>，求解如上常微分方程得到如下满足条件的显式解 <span class="tex-math">\theta_1(t,z,x_2) = \partial_t a(t,x_2)z\mathrm{e}^{-z}</span>，于是 <span class="tex-math">u_{\mathrm{app},1}^\varepsilon(t,0,x_2) = a(t,x_2) - a(t,x_2) + \varepsilon\theta_1(t,0,x_2) = 0</span>。又由于 <span class="tex-math">g \in C_c^\infty(\Omega)</span> 在边界附近为零，<span class="tex-math">a(0) = a_t(0) = 0</span>，故 <span class="tex-math">u_{\mathrm{app},1}^\varepsilon(0) = g</span>。</p>
<p>现在估计 <span class="tex-math">O(\varepsilon)</span> 收敛速率，计算可得 <span class="tex-math tex-display">\begin{align*}
  \mathcal{L}_\varepsilon u_{\mathrm{app},1}^\varepsilon &amp;= -\varepsilon\Delta u + \partial_t\theta_0 - \varepsilon\partial_2^2\theta_0 + \varepsilon\partial_t\theta_1 - (\partial_z\theta_1 + \partial_z^2\theta_1) - \varepsilon^2\partial_2^2\theta_1 \\
  &amp;= -\varepsilon\Delta u - \varepsilon\partial_2^2\theta_0 + \varepsilon\partial_t\theta_1 - \varepsilon^2\partial_2^2\theta_1.
\end{align*}</span> 这里所有 <span class="tex-math">\theta_j</span> 均取值于 <span class="tex-math">(t,x_1/\varepsilon,x_2)</span>。由 <span class="tex-math">z\mathrm{e}^{-z}</span> 及其导数的平方可积性可得 <span class="tex-math">\|\mathcal{L}_\varepsilon u_{\mathrm{app},1}^\varepsilon(t)\|_{L^2(\Omega)} \leqslant C\varepsilon</span>。令 <span class="tex-math">w_1^\varepsilon = u^\varepsilon - u_{\mathrm{app},1}^\varepsilon</span>，则 <span class="tex-math">w_1^\varepsilon</span> 满足零边值条件和零初值，并且 <span class="tex-math">\mathcal{L}_\varepsilon w_1^\varepsilon = -\mathcal{L}_\varepsilon u_{\mathrm{app},1}^\varepsilon</span>。作 <span class="tex-math">L^2</span> 能量估计即得 <span class="tex-math tex-display">\frac{\mathrm{d}}{\mathrm{d}t}\|w_1^\varepsilon(t)\|_{L^2} \leqslant C\varepsilon \Rightarrow \sup_{t\in[0,T]} \|u^\varepsilon(t) - u_{\mathrm{app},1}^\varepsilon(t)\|_{L^2(\Omega)} \leqslant C\varepsilon.</span> <span class="tex-math">\square</span></p>
</dd>
</dl>
</dd>
</dl>
</div>

## 试题 5B（50 分）

<div class="exam-body" v-pre>
<p>考虑一维散焦 cubic NLS，其中 <span class="tex-math">u\colon [0,T)\times\mathbb{R}\to \mathbb{C}</span> 是未知函数，<span class="tex-math">\mathbf{i} = \sqrt{-1}</span> 是虚数单位。 <span class="tex-math tex-display">\begin{equation*}
\mathbf{i}\partial_t u + \partial_x^2 u = |u|^2 u \;\; (t\in(0,T),\, x\in\mathbb{R}), \qquad u(0,x) = u_0(x) \;\; (x\in\mathbb{R}). \tag{NLS}
\end{equation*}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（15 分）设初值 <span class="tex-math">u_0 \in H^1(\mathbb{R}) \cap H^{0,1}(\mathbb{R}) := \{f \in H^1(\mathbb{R}) : xf \in L^2(\mathbb{R})\}</span>。已知存在仅依赖 <span class="tex-math">\|u_0\|_{H^1}</span> 的时间 <span class="tex-math">T &gt; 0</span> 使得 (NLS) 存在唯一解 <span class="tex-math">u \in C([0,T]; H^1(\mathbb{R}))</span>。</p>
<dl class="exam-list">
<dt><span>(1a)</span></dt>
<dd>
<p>（10 分）证明：该局部解满足 <span class="tex-math">u \in C([0,T]; H^1 \cap H^{0,1})</span>。</p>
</dd>
<dt><span>(1b)</span></dt>
<dd>
<p>（5 分）设 <span class="tex-math">T_* &gt; 0</span> 为极大存在时间，证明：若 <span class="tex-math">T_* &lt; \infty</span>，则 <span class="tex-math">\limsup_{t\nearrow T_*}\bigl[\|u(t,\cdot)\|_{H^1} + \|xu(t,\cdot)\|_{L^2}\bigr] = +\infty</span>。</p>
</dd>
</dl>
<p>提示：推导 <span class="tex-math">v(t,x) := xu(t,x)</span> 满足的非线性 Schrödinger 方程，然后对 <span class="tex-math">v</span> 作 <span class="tex-math">L^2</span> 能量估计。本题不需要使用 Strichartz 估计。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（35 分，附加题）设存在 <span class="tex-math">0 &lt; \varepsilon \ll 1</span> 使得 <span class="tex-math">0 &lt; \|u_0\|_{H^1} + \|xu_0\|_{L^2} &lt; \varepsilon</span>，且已知此时 (NLS) 在 <span class="tex-math">H^1(\mathbb{R}) \cap H^{0,1}(\mathbb{R})</span> 中有整体解。再定义 <span class="tex-math">f(t,x) := \mathrm{e}^{-\mathbf{i}t\partial_x^2} u(t,x)</span>（即 <span class="tex-math">\hat{f}(t,\xi) = \mathrm{e}^{\mathbf{i}t\xi^2}\hat{u}(t,\xi)</span>），且<u>已知</u>存在常数 <span class="tex-math">c \neq 0</span>，<span class="tex-math">\delta &gt; 0</span>，<span class="tex-math">C &gt; 0</span> 使得对任意 <span class="tex-math">t \geqslant 1</span> 成立 <span class="tex-math tex-display">\partial_t\hat{f}(t,\xi) = -\mathbf{i}ct^{-1}|\hat{f}(t,\xi)|^2\hat{f}(t,\xi) + R(t,\xi), \qquad \|R(t,\cdot)\|_{L^2} \leqslant C\varepsilon^3 t^{-1-\delta}, \qquad |\hat{f}(t,\xi)| \leqslant C\varepsilon.</span></p>
<dl class="exam-list">
<dt><span>(2a)</span></dt>
<dd>
<p>（7 分）定义非线性相位 <span class="tex-math">\Phi(t,\xi) := -c\int_1^t s^{-1}|\hat{f}(s,\xi)|^2\,\mathrm{d}s</span> 以及 <span class="tex-math">g(t,\xi) := \hat{f}(t,\xi)\mathrm{e}^{-\mathbf{i}\Phi(t,\xi)}</span>。证明：存在 <span class="tex-math">g_+ \in L^2(\mathbb{R})</span> 使得 <span class="tex-math">\displaystyle\lim_{t\to+\infty} \|g(t,\cdot) - g_+\|_{L_\xi^2(\mathbb{R})} = 0</span>。</p>
</dd>
<dt><span>(2b)</span></dt>
<dd>
<p>（21 分）证明：存在不恒为零的 <span class="tex-math">W_+ \in L^2(\mathbb{R})</span> 使得 <span class="tex-math tex-display">\lim_{t\to+\infty} \bigl\|\hat{f}(t,\xi) - W_+(\xi)\exp\bigl(-\mathbf{i}c|W_+(\xi)|^2\log t\bigr)\bigr\|_{L_\xi^2} = 0.</span> 进而存在逼近解 <span class="tex-math">u_{\mathrm{app}}(t,x)</span> 使得 <span class="tex-math">\displaystyle\lim_{t\to+\infty} \|u(t,\cdot) - u_{\mathrm{app}}(t,\cdot)\|_{L_x^2(\mathbb{R})} = 0</span>。</p>
</dd>
<dt><span>(2c)</span></dt>
<dd>
<p>（7 分）用 (2b) 证明：<u>不存在</u> <span class="tex-math">u_+ \in L^2(\mathbb{R})</span> 使得 <span class="tex-math">\displaystyle\lim_{t\to+\infty} \|u(t,\cdot) - \mathrm{e}^{\mathbf{i}t\partial_x^2} u_+\|_{L_x^2(\mathbb{R})} = 0</span>。</p>
</dd>
</dl>
<p>注：<span class="tex-math">\|u_0\|_{H^1} + \|xu_0\|_{L^2} \ll 1</span> 主要是为了保证 (2) 中给出的那些已知的估计是成立的。</p>
<p>提示：(2b) 可以先证明 <span class="tex-math">\int_1^t s^{-1}(|\hat{f}(s,\xi)|^2 - |g_+(\xi)|^2)\,\mathrm{d}s</span> 在适当意义下收敛，然后把收敛的相位修正吸收到 <span class="tex-math">W_+</span> 中。(2c) 也可以直接证明，而不依赖 (2b)。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>解析.</strong>本题是色散方程中的著名实例：一维 cubic NLS 具有小初值整体解，但没有线性散射，只有长程散射 (modified scattering)。关于 cubic NLS，我们上课讲了二维情况（质量临界），作业四的第 8 题是三维情况（能量次临界），这二者都需要借助 Strichartz 估计来求解；而一维情况因为 <span class="tex-math">H^1 \hookrightarrow L^\infty</span>，所以求解方程直接在 <span class="tex-math">H^1</span> 中完成即可。而线性散射在一维情况不成立的原因，是线性 Schrödinger 的 <span class="tex-math">L^\infty</span> 衰减率为 <span class="tex-math">O(1/t^{d/2})</span>，所以 cubic 项的 <span class="tex-math">L^2</span> 至多只有 <span class="tex-math">O(1/t^d)</span> 衰减，在 <span class="tex-math">d = 1</span> 时它关于 <span class="tex-math">t</span> 不可积且会产生 <span class="tex-math">O(\log t)</span> 的增长，这也是附加题 (2b) 里面 <span class="tex-math">\log t</span> 相位的由来。证明长程散射所需的调和分析结论已经全部打包为已知的不等式，因此本题是一个纯粹考 PDE 的题目。</p>
<p>本题考虑的 cubic NLS 长程散射可以视作一个 model problem，它的思想被用于多个著名工作，代表之一就是 Ionescu–Pusateri 证明二维不可压缩重力水波方程小初值整体解的著名结果（Invent. Math. 2015），他们正是借用 modified scattering 的想法，把邬似珏教授证明的首个长时间适定性结果（almost global well-posedness, Invent. Math. 2009）做到整体解。</p>
<p><strong>证明.</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1a)</span></dt>
<dd>
<p>令 <span class="tex-math">v(t,x) := xu(t,x)</span> 代入 NLS 方程得到 <span class="tex-math">v</span> 满足的方程为 <span class="tex-math">\mathbf{i}\partial_t v + \partial_x^2 v = |u|^2 v + 2\partial_x u</span>。对 <span class="tex-math">v</span> 作 <span class="tex-math">L^2</span> 能量估计。因为 <span class="tex-math">|u|^2</span> 是实值函数，线性 Schrödinger 主部和势能项均不贡献 <span class="tex-math">L^2</span> 实部，故 <span class="tex-math tex-display">\frac{\mathrm{d}}{\mathrm{d}t}\|v(t)\|_{L^2}^2 \leqslant C\|\partial_x u(t)\|_{L^2}\|v(t)\|_{L^2}.</span> 由于已知 <span class="tex-math">u \in C([0,T]; H^1)</span>，右端在 <span class="tex-math">[0,T]</span> 上有界，于是 <span class="tex-math tex-display">\sup_{t\in[0,T]} \|xu(t)\|_{L^2} \leqslant \|xu_0\|_{L^2} + CT\sup_{t\in[0,T]} \|u(t)\|_{H^1} &lt; \infty.</span> 据 Duhamel 原理 <span class="tex-math">v(t) = \mathrm{e}^{\mathbf{i}t\partial_x^2}v(0) - \mathbf{i}\int_0^t \mathrm{e}^{\mathbf{i}(t-s)\partial_x^2}(|u|^2 v + 2\partial_x u)(s)\,\mathrm{d}s</span> 以及 <span class="tex-math">H^1(\mathbb{R}) \hookrightarrow L^\infty(\mathbb{R})</span> 可得 <span class="tex-math">v \in C([0,T]; L^2)</span>。因此 <span class="tex-math">u \in C([0,T]; H^1 \cap H^{0,1})</span>。</p>
</dd>
<dt><span>(1b)</span></dt>
<dd>
<p>若 <span class="tex-math">T_* &lt; \infty</span> 而 <span class="tex-math">\limsup_{t\nearrow T_*}(\|u(t)\|_{H^1} + \|xu(t)\|_{L^2}) &lt; \infty</span>，则 <span class="tex-math">\|u(t)\|_{H^1}</span> 在 <span class="tex-math">t \nearrow T_*</span> 时有界。由题设，局部存在时间只依赖 <span class="tex-math">\|u(t_0)\|_{H^1}</span>，因此可从充分接近 <span class="tex-math">T_*</span> 的 <span class="tex-math">t_0</span> 重新以 <span class="tex-math">u(t_0)</span> 为初值求解，并把解延拓到 <span class="tex-math">T_*</span> 之后。又由 (1a)，加权范数也在新的局部时间内保持有限。这与 <span class="tex-math">T_*</span> 的极大性矛盾。因此 <span class="tex-math">\limsup_{t\nearrow T_*}\bigl[\|u(t)\|_{H^1} + \|xu(t)\|_{L^2}\bigr] = +\infty</span>。</p>
</dd>
</dl>
</dd>
<dt><span>(2)</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(2a)</span></dt>
<dd>
<p>由定义 <span class="tex-math tex-display">\Phi(t,\xi) = -c\int_1^t s^{-1}|\hat{f}(s,\xi)|^2\,\mathrm{d}s, \qquad g(t,\xi) := \hat{f}(t,\xi)\mathrm{e}^{-\mathbf{i}\Phi(t,\xi)}.</span> 注意 <span class="tex-math">\partial_t\Phi = -ct^{-1}|\hat{f}|^2</span>，所以直接计算得到 <span class="tex-math tex-display">\partial_t g = \bigl(\partial_t\hat{f} - \mathbf{i}(\partial_t\Phi)\hat{f}\bigr)\mathrm{e}^{-\mathbf{i}\Phi} = \bigl(-\mathbf{i}ct^{-1}|\hat{f}|^2\hat{f} + R + \mathbf{i}ct^{-1}|\hat{f}|^2\hat{f}\bigr)\mathrm{e}^{-\mathbf{i}\Phi} = R(t,\xi)\mathrm{e}^{-\mathbf{i}\Phi(t,\xi)}.</span> 于是 <span class="tex-math">\|\partial_t g(t)\|_{L_\xi^2} = \|R(t)\|_{L_\xi^2} \leqslant C\varepsilon^3 t^{-1-\delta}</span>，右端在 <span class="tex-math">[1,\infty)</span> 上可积，所以 <span class="tex-math">g(t)</span> 在 <span class="tex-math">L_\xi^2</span> 中是 Cauchy 的。故存在 <span class="tex-math">g_+ \in L^2(\mathbb{R})</span>，使得 <span class="tex-math">\lim_{t\to\infty}\|g(t) - g_+\|_{L_\xi^2} = 0</span>，并且由积分估计还得到收敛速度 <span class="tex-math">\|g(t) - g_+\|_{L^2} \leqslant C\varepsilon^3 t^{-\delta}</span>，此外由 <span class="tex-math">|g(t,\xi)| = |\hat{f}(t,\xi)| \leqslant C\varepsilon</span>，可取子列得到 <span class="tex-math">|g_+(\xi)| \leqslant C\varepsilon</span> 对 a.e. <span class="tex-math">\xi \in \mathbb{R}</span> 成立。</p>
</dd>
<dt><span>(2b)</span></dt>
<dd>
<p>因为 <span class="tex-math">|g| = |\hat{f}|</span>，由上面的收敛速度和 <span class="tex-math">L^\infty</span> 界可得 <span class="tex-math tex-display">\bigl\||g(t)|^2 - |g_+|^2\bigr\|_{L^2} \leqslant \bigl(\|g(t)\|_{L^\infty} + \|g_+\|_{L^\infty}\bigr)\|g(t) - g_+\|_{L^2} \leqslant C\varepsilon^4 t^{-\delta}.</span> 因此存在 <span class="tex-math">\Psi_+(t,\cdot) \in L_\xi^2</span> 使得 <span class="tex-math">\Psi(t,\xi) := -c\int_1^t s^{-1}\bigl(|g(s,\xi)|^2 - |g_+(\xi)|^2\bigr)\,\mathrm{d}s \xrightarrow{L_\xi^2(\mathbb{R})} \Psi_+(t,\xi)</span>。<span class="exam-errata">（勘误：此处 <span class="tex-math">\Psi_+</span> 不依赖 <span class="tex-math">t</span>，应写作 <span class="tex-math">\Psi_+ \in L_\xi^2</span> 及 <span class="tex-math">\Psi_+(\xi)</span>。）</span>另一方面，我们有 <span class="tex-math">\Phi(t,\xi) = -c|g_+(\xi)|^2\log t + \Psi(t,\xi)</span>，而由 <span class="tex-math">g = \hat{f}\mathrm{e}^{-\mathbf{i}\Phi}</span> 得 <span class="tex-math">\hat{f} = g\mathrm{e}^{\mathbf{i}\Phi}</span>，于是 <span class="tex-math tex-display">\hat{f}(t,\xi) = g(t,\xi)\mathrm{e}^{\mathbf{i}\Psi(t,\xi)}\exp\bigl(-\mathbf{i}c|g_+(\xi)|^2\log t\bigr).</span> 定义 <span class="tex-math">W_+(\xi) := g_+(\xi)\mathrm{e}^{\mathbf{i}\Psi_+(\xi)}</span>，则 <span class="tex-math">|W_+| = |g_+|</span>，并且 <span class="tex-math tex-display">\begin{align*}
  \bigl\|\hat{f}(t) - W_+\exp\bigl(-\mathbf{i}c|W_+|^2\log t\bigr)\bigr\|_{L^2} &amp;= \bigl\|g(t)\mathrm{e}^{\mathbf{i}\Psi(t)} - g_+\mathrm{e}^{\mathbf{i}\Psi_+}\bigr\|_{L^2} \\
  &amp;\leqslant \|g(t) - g_+\|_{L^2} + \|g_+\|_{L^\infty}\bigl\|\mathrm{e}^{\mathbf{i}\Psi(t)} - \mathrm{e}^{\mathbf{i}\Psi_+}\bigr\|_{L^2} \\
  &amp;\leqslant \|g(t) - g_+\|_{L^2} + C\varepsilon\|\Psi(t) - \Psi_+\|_{L^2} \to 0.
\end{align*}</span> 这就证明了 <span class="tex-math tex-display">\lim_{t\to\infty}\bigl\|\hat{f}(t,\xi) - W_+(\xi)\exp\bigl(-\mathbf{i}c|W_+(\xi)|^2\log t\bigr)\bigr\|_{L_\xi^2} = 0.</span> 下面说明 <span class="tex-math">W_+</span> 不恒为零。这样的 NLS 具有质量守恒 <span class="tex-math">\|u(t)\|_{L^2} = \|u_0\|_{L^2}</span>。因为 <span class="tex-math">\|u_0\|_{L^2} &gt; 0</span>，所以 <span class="tex-math tex-display">\|g(t)\|_{L_\xi^2} = \|\hat{f}(t)\|_{L_\xi^2} = \|u(t)\|_{L_x^2} = \|u_0\|_{L_x^2} &gt; 0.</span> 令 <span class="tex-math">t \to \infty</span> 得 <span class="tex-math">\|g_+\|_{L^2} = \|u_0\|_{L^2} &gt; 0</span>，因此 <span class="tex-math">W_+</span> 不恒为零。</p>
<p>今通过 Fourier 变换来定义逼近解 <span class="tex-math">u_{\mathrm{app}}</span> 如下 <span class="tex-math tex-display">\widehat{u_{\mathrm{app}}}(t,\xi) := \mathrm{e}^{-\mathbf{i}t\xi^2}W_+(\xi)\exp\bigl(-\mathbf{i}c|W_+(\xi)|^2\log t\bigr).</span> 由于 <span class="tex-math">\hat{u}(t,\xi) = \mathrm{e}^{-\mathbf{i}t\xi^2}\hat{f}(t,\xi)</span>，据 Plancherel 定理立刻得到 <span class="tex-math">\lim_{t\to\infty}\|u(t) - u_{\mathrm{app}}(t)\|_{L_x^2} = 0</span>。</p>
</dd>
<dt><span>(2c)</span></dt>
<dd>
<p>反证法，假设存在 <span class="tex-math">u_+ \in L^2(\mathbb{R})</span> 使得 <span class="tex-math">\|u(t) - \mathrm{e}^{\mathbf{i}t\partial_x^2}u_+\|_{L_x^2} \to 0</span>，则对两边作用 <span class="tex-math">\mathrm{e}^{-\mathbf{i}t\partial_x^2}</span>，由酉算子的性质得 <span class="tex-math">\|f(t) - u_+\|_{L_x^2} \to 0</span>，进而 <span class="tex-math">\|\hat{f}(t) - \hat{u}_+\|_{L_\xi^2} \to 0</span>。由 (2b) 知函数族 <span class="tex-math">H(t,\xi) := W_+(\xi)\exp\bigl(-\mathbf{i}c|W_+(\xi)|^2\log t\bigr)</span> 也必须在 <span class="tex-math">L_\xi^2</span> 中收敛。</p>
<p>下面说明这不可能发生，事实上由于 <span class="tex-math">|W_+(\xi)| \leqslant C\varepsilon</span> a.e. 成立，所以我们可以取 <span class="tex-math">\lambda \neq 1</span> 但足够接近 <span class="tex-math">1</span> 使得 <span class="tex-math">0 &lt; |c|\|W_+\|_{L^\infty}^2|\log\lambda| &lt; 2\pi</span>。若 <span class="tex-math">H(t)</span> 在 <span class="tex-math">L^2</span> 中收敛，则应有 <span class="tex-math">\|H(\lambda t) - H(t)\|_{L^2} \to 0</span>。然而直接计算得 <span class="tex-math tex-display">\|H(\lambda t) - H(t)\|_{L^2}^2 = \int_\mathbb{R}|W_+(\xi)|^2\bigl|\mathrm{e}^{-\mathbf{i}c|W_+(\xi)|^2\log\lambda} - 1\bigr|^2\,\mathrm{d}\xi.</span> 右端与 <span class="tex-math">t</span> 无关。今选取 <span class="tex-math">\lambda</span> 使得 <span class="tex-math">W_+(\xi) \neq 0</span>，<span class="exam-errata">（勘误：此处意指对满足 <span class="tex-math">W_+(\xi)\neq 0</span> 的 a.e. <span class="tex-math">\xi</span>，结合 <span class="tex-math">0 &lt; |c||W_+(\xi)|^2|\log\lambda| &lt; 2\pi</span> 可得 <span class="tex-math">|\mathrm{e}^{-\mathbf{i}c|W_+(\xi)|^2\log\lambda}-1| &gt; 0</span>。）</span>这样的话 <span class="tex-math">\bigl|\mathrm{e}^{-\mathbf{i}c|W_+(\xi)|^2\log\lambda} - 1\bigr| &gt; 0</span>，但是 <span class="tex-math">W_+</span> 不恒为零，所以该积分严格大于零，这与 <span class="tex-math">\|H(\lambda t) - H(t)\|_{L^2} \to 0</span> 矛盾。 <span class="tex-math">\square</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
