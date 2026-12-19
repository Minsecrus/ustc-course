---
title: "2026 年春季学期现代偏微分方程期末试卷"
---

# 2026 年春季学期现代偏微分方程期末试卷

<div class="exam-links">

**试题** / [答案](/math/modern-pde/2026-spring-final-answers) / [试题+答案](/math/modern-pde/2026-spring-final-with-answers) · [下载 PDF（102 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2026-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2026-spring-final/2026-spring-final.tex)

</div>

## 试题 1（25 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f \in L^2(U)</span>，<span class="tex-math">u_m = \sum_{k=1}^m d_m^k w_k</span> 满足下式 <span class="tex-math tex-display">\int_U \nabla u_m \cdot \nabla w_k \,\mathrm{d}\bm{x} = \int_U f w_k \,\mathrm{d}\bm{x}, \qquad \forall\, 1 \leqslant k \leqslant m,</span> 其中 <span class="tex-math">\{w_k\}</span> 是 <span class="tex-math">H_0^1(U)</span> 的一组标准正交基。证明：<span class="tex-math">\{u_m\}</span> 存在子列在 <span class="tex-math">H_0^1(U)</span> 中弱收敛到 <span class="tex-math">u</span>，其中 <span class="tex-math">u</span> 是方程 <span class="tex-math">-\Delta u = f</span> in <span class="tex-math">U</span>，<span class="tex-math">u|_{\partial U} = 0</span> 的弱解。</p>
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
<div class="center">
<p>请在试题 4A 和试题 4B 之中选取一题作答。</p>
</div>
</div>

## 试题 4A（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">B \subset \mathbb{R}^3</span> 是单位球。问：方程 <span class="tex-math">-\Delta u = u^5 \; (\bm{x} \in B)</span>，<span class="tex-math">u|_{\partial B} = 0</span> 是否存在<u>不恒为零的非负解</u> <span class="tex-math">u \in C^2(\overline{B})</span>？证明你的结论。</p>
<p>提示：从该方程能得到关于 <span class="tex-math">\frac{\partial u}{\partial N}\big|_{\partial B}</span> 的什么信息？本题若使用 Pohozaev 恒等式则必须详细推导。</p>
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
</div>
