---
title: "2025 年秋季学期偏微分方程期末试卷及参考解答"
---

# 2025 年秋季学期偏微分方程期末试卷及参考解答

<div class="exam-links">

[试题](/math/ode-and-pde/2025-fall-final-pde) / [答案](/math/ode-and-pde/2025-fall-final-pde-answers) / **试题+答案** · [下载 PDF（243 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/ode-and-pde/pdf/2025-fall-final-pde-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/ode-and-pde/latex/2025-fall-final-pde/2025-fall-final-pde.tex)

</div>

## 试题 1（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\Omega = \mathbb{R}^2 \times (0, +\infty)</span>，<span class="tex-math">g \in C(\partial\Omega)</span> 是给定的有界函数，用格林函数方法求如下方程的<u>有界解</u>。 <span class="tex-math tex-display">\Delta u = 0\ (\bm{x} \in \Omega), \qquad u = g\ (\bm{x} \in \partial\Omega).</span></p>
<p><strong>【解答】</strong> <strong>解.</strong>给定 <span class="tex-math">\bm{x} = (x_1, x_2, x_3) \in \Omega</span>，记它关于平面 <span class="tex-math">\{x_3 = 0\}</span> 的对称点为 <span class="tex-math">\bar{\bm{x}} = (x_1, x_2, -x_3)</span>。因此我们取格林函数为 <span class="tex-math tex-display">G(\bm{x}, \bm{y}) := \Phi(\bm{y} - \bm{x}) - \Phi(\bm{y} - \bar{\bm{x}}) = \frac{1}{4\pi}\left(\frac{1}{|\bm{y} - \bm{x}|} - \frac{1}{|\bm{y} - \bar{\bm{x}}|}\right).</span> 现在可以用格林函数表示方程的解为 <span class="tex-math tex-display">u(\bm{x}) = -\int_{\partial\Omega} u(\bm{y})\frac{\partial G}{\partial N}(\bm{x}, \bm{y})\,\mathrm{d}S_{\bm{y}}, \qquad N = (0, 0, -1).</span> 代入格林函数表达式得到 <span class="tex-math tex-display">\left.\frac{\partial G}{\partial N}(\bm{x}, \bm{y})\right|_{y_3 = 0} = -\partial_{y_3} G(\bm{x}, \bm{y}) = -\frac{x_3}{2\pi}\frac{1}{|\bm{y} - \bm{x}|^3} = -\frac{x_3}{2\pi}\frac{1}{\bigl((x_1 - y_1)^2 + (x_2 - y_2)^2 + x_3^2\bigr)^{\frac{3}{2}}}.</span> 因此解的表达式为 <span class="tex-math tex-display">u(\bm{x}) = \frac{x_3}{2\pi}\int_{\mathbb{R}^2} \frac{g(y_1, y_2, 0)}{|\bm{x} - \bm{y}|^3}\,\mathrm{d}S_{\bm{y}} = \frac{x_3}{2\pi}\int_{\mathbb{R}^2} \frac{g(y_1, y_2, 0)}{\bigl((x_1 - y_1)^2 + (x_2 - y_2)^2 + x_3^2\bigr)^{\frac{3}{2}}}\,\mathrm{d}y_1\,\mathrm{d}y_2. \quad\square</span></p>
</div>

## 试题 2（20 分）

<div class="exam-body" v-pre>
<p>考虑热方程的初值问题 <span class="tex-math">\partial_t u - \Delta u = 0\ (t &gt; 0,\ \bm{x} \in \mathbb{R}^d)</span>，<span class="tex-math">u(0, \bm{x}) = \varphi(\bm{x}) \in \mathcal{S}(\mathbb{R}^d)\ (\bm{x} \in \mathbb{R}^d)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（15 分）用傅立叶变换方法求出<u>有界解</u> <span class="tex-math">u(t, \bm{x})</span> 的表达式。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（5 分）证明：存在常数 <span class="tex-math">C &gt; 0</span>，使得对任意 <span class="tex-math">t &gt; 0,\ \bm{x} \in \mathbb{R}^d</span> 成立 <span class="tex-math">|u(t, \bm{x}) - \varphi(\bm{x})| \leqslant C\sqrt{t}</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>解.</strong>(1) 对 <span class="tex-math">\bm{x}</span> 变量作傅立叶变换，并记 <span class="tex-math">u(t, \bm{x})</span> 的傅立叶变换为 <span class="tex-math">\hat{u}(t, \bm{\xi})</span>。据傅立叶变换性质得到常微分方程 <span class="tex-math tex-display">\hat{u}_t + |\bm{\xi}|^2 \hat{u} = 0, \qquad \hat{u}(0, \bm{\xi}) = \hat{\varphi}(\bm{\xi}).</span> 两边乘以 <span class="tex-math">\mathrm{e}^{t|\bm{\xi}|^2}</span>（积分因子法），左边变成 <span class="tex-math">\frac{\,\mathrm{d}}{\,\mathrm{d}t}\bigl(\mathrm{e}^{t|\bm{\xi}|^2}\hat{u}\bigr)</span>，这样就可算出热方程解的傅立叶变换为 <span class="tex-math tex-display">\hat{u}(t, \bm{\xi}) = \mathrm{e}^{-t|\bm{\xi}|^2}\hat{\varphi}(\bm{\xi}).</span> 下面计算上式的傅立叶逆变换，注意到对 <span class="tex-math">\Phi(\bm{x}) = \mathrm{e}^{-\frac{|\bm{x}|^2}{2}}</span>，有 <span class="tex-math">\hat{\Phi}(\bm{\xi}) = \Phi(\bm{\xi})</span> 成立。现在有 <span class="tex-math">\mathrm{e}^{-t|\bm{\xi}|^2} = \mathrm{e}^{-\frac{(\sqrt{2t}|\bm{\xi}|)^2}{2}} = \hat{\Phi}(\sqrt{2t}\bm{\xi})</span>，据傅立叶变换的伸缩性质知 <span class="tex-math">\bigl(\hat{\Phi}(\sqrt{2t}\bm{\xi})\bigr)^\vee = \frac{1}{(\sqrt{2t})^d}\Phi\!\left(\frac{\bm{x}}{\sqrt{2t}}\right) = \frac{1}{(\sqrt{2t})^d}\mathrm{e}^{-\frac{|\bm{x}|^2}{4t}}</span>。把它代回 <span class="tex-math">\hat{u}</span> 的表达式，并利用 <span class="tex-math">\widehat{f * g} = (\sqrt{2\pi})^d \hat{f}\hat{g}</span>，就得到解的表达式 <span class="tex-math tex-display">u(t, \bm{x}) = \bigl(\hat{\Phi}(2t\,\cdot)\hat{\varphi}\bigr)^\vee(\bm{x}) = \frac{1}{(2\pi)^{\frac{d}{2}}}\bigl((\hat{\Phi}(2t\,\cdot))^\vee * \varphi\bigr)(\bm{x}) = \frac{1}{(4\pi t)^{\frac{d}{2}}}\int_{\mathbb{R}^d} \mathrm{e}^{-\frac{|\bm{x} - \bm{y}|^2}{4t}}\varphi(\bm{y})\,\mathrm{d}\bm{y}.</span> <span class="exam-errata">（勘误：上式前两处 <span class="tex-math">2t\,\cdot</span> 应为 <span class="tex-math">\sqrt{2t}\,\cdot</span>。）</span></p>
<p>(2) 令 <span class="tex-math">K(t, \bm{x}) := \frac{1}{(4\pi t)^{\frac{d}{2}}}\mathrm{e}^{-\frac{|\bm{x}|^2}{4t}}</span> 为热核，则有 <span class="tex-math tex-display">u(t, \bm{x}) = \int_{\mathbb{R}^d} \varphi(\bm{y}) K(t, \bm{x} - \bm{y})\,\mathrm{d}\bm{y} = \int_{\mathbb{R}^d} \varphi(\bm{x} + \bm{y}) K(t, \bm{y})\,\mathrm{d}\bm{y} \xlongequal{\bm{y} = \sqrt{t}\bm{z}} (4\pi)^{-\frac{d}{2}}\int_{\mathbb{R}^d} \mathrm{e}^{-\frac{|\bm{z}|^2}{4}}\varphi(\bm{x} + \sqrt{t}\bm{z})\,\mathrm{d}\bm{z}.</span> 又因为热核在全空间上的积分为 <span class="tex-math">1</span>，所以作差得到 <span class="tex-math tex-display">u(t, \bm{x}) - \varphi(\bm{x}) = (4\pi)^{-\frac{d}{2}}\int_{\mathbb{R}^d} \mathrm{e}^{-\frac{|\bm{z}|^2}{4}}\bigl[\varphi(\bm{x} + \sqrt{t}\bm{z}) - \varphi(\bm{x})\bigr]\,\mathrm{d}\bm{z}.</span> 据有限增量定理得 <span class="tex-math tex-display">|u(t, \bm{x}) - \varphi(\bm{x})| \leqslant (4\pi)^{-\frac{d}{2}}\int_{\mathbb{R}^d} \mathrm{e}^{-\frac{|\bm{z}|^2}{4}} \cdot \sqrt{t}|\bm{z}| \cdot \sup_{\mathbb{R}^d}|\nabla\varphi|\,\mathrm{d}\bm{z} \leqslant C\sqrt{t}. \quad\square</span></p>
</div>

## 试题 3-1（20 分）

<div class="exam-body" v-pre>
<p>用分离变量法求解方程，其中 <span class="tex-math">\omega &gt; 0</span> 是常数。 <span class="tex-math tex-display">\begin{cases}
u_{tt} - u_{xx} = 2\sin 2x\cos x\cos(\omega t) &amp; t &gt; 0,\ x \in (0, \pi), \\
u(t, 0) = u(t, \pi) = 0 &amp; t \geqslant 0, \\
u(0, x) = u_t(0, x) = 0 &amp; x \in [0, \pi].
\end{cases}</span></p>
<p><strong>【解答】</strong> <strong>解析.</strong>本题选自章老师班上的作业题（讲义习题 3.1.6），更换了数字。</p>
<p><strong>解.</strong>分离变量法。齐次 Dirichlet 边界条件对应特征函数 <span class="tex-math">\sin(nx)\ (n \in \mathbb{N}^*)</span>，故将解展开为 <span class="tex-math">u(t, x) = \sum_{n=1}^{\infty} T_n(t)\sin(nx)</span>。</p>
<p>据积化和差公式，方程右端项可写为 <span class="tex-math">f(t, x) = (\sin x + \sin 3x)\cos(\omega t)</span>。若将其展开为正弦级数 <span class="tex-math">\sum_{n=1}^{\infty} f_n\sin(nx)</span>，则据三角函数的正交性知只有 <span class="tex-math">n = 1</span> 和 <span class="tex-math">n = 3</span> 时，<span class="tex-math">f_n(t) = 1 \cdot \cos(\omega t) = \cos(\omega t)</span>，其余 <span class="tex-math">f_n\ (n \neq 1, 3)</span> 皆为零。此时方程可写为 <span class="tex-math tex-display">\sum_{n=1}^{\infty} \bigl[T_n''(t) + n^2 T_n(t)\bigr]\sin(nx) = \cos(\omega t)(\sin x + \sin 3x).</span> 比较系数得 <span class="tex-math">T_n''(t) + n^2 T_n(t) = 0\ (n \neq 1, 3)</span>，<span class="tex-math">T_1''(t) + T_1(t) = \cos(\omega t)</span>，<span class="tex-math">T_3''(t) + 9T_3(t) = \cos(\omega t)</span>。初始条件为 <span class="tex-math">u(0, x) = 0,\ u_t(0, x) = 0</span>，故 <span class="tex-math">T_n(t) \equiv 0\ (n \neq 1, 3)</span>。下面分别求解 <span class="tex-math">n = 1</span> 和 <span class="tex-math">n = 3</span> 的情形。</p>
<p><strong>解法一：常数变易法</strong>对常微分方程 <span class="tex-math">T_n''(t) + n^2 T_n(t) = f_n(t)</span>，<span class="tex-math">T_n(0) = T_n'(0) = 0</span>，通过常数变易法可解得 <span class="tex-math tex-display">T_n(t) = \frac{1}{n}\int_0^t f_n(\tau)\sin\bigl(n(t - \tau)\bigr)\,\mathrm{d}\tau.</span> 这步的具体过程是令 <span class="tex-math">T_n(t) = C_n(t)y_n(t) + D_n(t)z_n(t)</span>，这里 <span class="tex-math">y_n(t) = \cos(nt)</span>，<span class="tex-math">z_n(t) = \sin(nt)</span>。代入方程后求解 <span class="tex-math">C_n'(t)y_n(t) + D_n'(t)z_n(t) = 0</span> 和 <span class="tex-math">C_n'(t)y_n'(t) + D_n'(t)z_n'(t) = f_n(t)</span> 得到 <span class="tex-math">C_n(t), D_n(t)</span> 的表达式，此处略去。</p>
<p>将 <span class="tex-math">f_1(t) = f_3(t) = \cos(\omega t)</span> 代入，得到 <span class="tex-math">n = 1, 3</span> 时有 <span class="tex-math tex-display">T_n(t) = \frac{1}{n}\int_0^t \cos(\omega\tau)\sin\bigl(n(t - \tau)\bigr)\,\mathrm{d}\tau = \frac{1}{2n}\int_0^t \bigl[\sin((\omega - n)\tau + nt) + \sin(nt - (\omega + n)\tau)\bigr]\,\mathrm{d}\tau.</span></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\omega \neq 1, 3</span> 时，直接计算积分得到 <span class="tex-math">T_n(t) = \frac{1}{\omega^2 - n^2}\bigl(\cos(nt) - \cos(\omega t)\bigr)\ (n = 1, 3)</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\omega = 3</span> 时：若 <span class="tex-math">n = 1</span>，则仍可以直接计算；若 <span class="tex-math">n = 3</span>，则积分式中第一项与 <span class="tex-math">\tau</span> 无关，计算可得 <span class="tex-math tex-display">T_3(t) = \frac{1}{6}t\sin 3t, \qquad T_1(t) = \frac{1}{8}(\cos t - \cos 3t).</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\omega = 1</span> 时：若 <span class="tex-math">n = 3</span>，则仍可以直接计算；若 <span class="tex-math">n = 1</span>，则积分式中第一项与 <span class="tex-math">\tau</span> 无关，计算可得 <span class="tex-math tex-display">T_1(t) = \frac{1}{2}t\sin t, \qquad T_3(t) = \frac{1}{8}(\cos t - \cos 3t).</span></p>
</dd>
</dl>
<p><strong>解法二：待定系数法</strong>我们待定 <span class="tex-math">T_n''(t) + n^2 T_n(t) = f_n(t)</span>，<span class="tex-math">T_n(0) = T_n'(0) = 0</span> 的解为 <span class="tex-math tex-display">T_n(t) = A_n\cos(nt) + B_n\sin(nt) + C_n\cos(\omega t).</span></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\omega \neq 1, 3</span> 时可解得 <span class="tex-math">C_n = -\frac{1}{\omega^2 - n^2}</span>，<span class="tex-math">A_n = -C_n</span>，<span class="tex-math">B_n = 0</span>，从而 <span class="tex-math">T_n(t) = \frac{1}{\omega^2 - n^2}\bigl(\cos(nt) - \cos(\omega t)\bigr)\ (n = 1, 3)</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\omega = 3</span> 时：若 <span class="tex-math">n = 1</span>，则仍可以按照非共振的情况计算；若 <span class="tex-math">n = 3</span> 则重新待定 <span class="tex-math">T_3 = A_3\cos(3t) + B_n\sin(3t) + t(C_3\cos 3t + D_3\sin 3t)</span> <span class="exam-errata">（勘误：原文写作 <span class="tex-math">B_n</span>，应为 <span class="tex-math">B_3</span>）</span>。此时可解得 <span class="tex-math">A_3 = B_3 = C_3 = 0</span>，<span class="tex-math">D_3 = \frac{1}{6}</span>。所以 <span class="tex-math tex-display">T_3(t) = \frac{1}{6}t\sin 3t, \qquad T_1(t) = \frac{1}{8}(\cos t - \cos 3t).</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\omega = 1</span> 时：若 <span class="tex-math">n = 3</span>，则仍可以按照非共振的情况计算；若 <span class="tex-math">n = 1</span> 则重新待定 <span class="tex-math">T_1 = A_1\cos t + B_1\sin t + t(C_1\cos t + D_1\sin t)</span>。此时可解得 <span class="tex-math">A_1 = B_1 = C_1 = 0</span>，<span class="tex-math">D_1 = \frac{1}{2}</span>。所以 <span class="tex-math tex-display">T_1(t) = \frac{1}{2}t\sin t, \qquad T_3(t) = \frac{1}{8}\bigl(\cos(t) - \cos(3t)\bigr).</span></p>
</dd>
</dl>
<p>因此，方程的解为 <span class="tex-math tex-display">u(t, x) = \begin{cases}
\dfrac{\cos(\omega t) - \cos t}{1 - \omega^2}\sin x + \dfrac{\cos(\omega t) - \cos 3t}{9 - \omega^2}\sin 3x, &amp; \omega \neq 1, 3; \\[8pt]
\dfrac{t}{6}\sin 3t\sin 3x + \dfrac{\cos t - \cos 3t}{8}\sin x, &amp; \omega = 3; \\[8pt]
\dfrac{\cos t - \cos 3t}{8}\sin 3x + \dfrac{t}{2}\sin t\sin x, &amp; \omega = 1.
\end{cases} \quad\square</span></p>
</div>

## 试题 3-2（20 分）

<div class="exam-body" v-pre>
<p>用分离变量法求解方程 <span class="tex-math tex-display">\begin{cases}
u_{tt} - u_{xx} = 0 &amp; t &gt; 0,\ x \in (0, \pi), \\
u(t, 0) = 2t,\ u(t, \pi) = 0 &amp; t \geqslant 0, \\
u(0, x) = 0,\ u_t(0, x) = 1 + \cos x &amp; x \in [0, \pi].
\end{cases}</span></p>
<p><strong>【解答】</strong> <strong>解析.</strong>本题选自赵老师班上的作业题（周蜀林教材习题 4.41(5)），凑了一组满足相容性条件的初边值条件。</p>
<p><strong>解.</strong>第一步：齐次化边界条件。令 <span class="tex-math">v(t, x) = u(t, x) - \left(1 - \frac{x}{\pi}\right)\cdot 2t</span>，计算可得 <span class="tex-math">v</span> 满足如下具有齐次 Dirichlet 边界条件的齐次波动方程 <span class="tex-math tex-display">\begin{cases}
v_{tt} - v_{xx} = 0 &amp; t &gt; 0,\ x \in (0, \pi), \\
v(t, 0) = 0,\ u(t, \pi) = 0 &amp; t \geqslant 0, \\
v(0, x) = 0,\ v_t(0, x) = \cos x + \dfrac{2x}{\pi} - 1 &amp; x \in [0, \pi].
\end{cases}</span> <span class="exam-errata">（勘误：第二行 <span class="tex-math">u(t, \pi) = 0</span> 应为 <span class="tex-math">v(t, \pi) = 0</span>。）</span></p>
<p>第二步：分离变量求解 <span class="tex-math">v</span>。考虑具有变量分离形式的解 <span class="tex-math">X(x)T(t)</span>，代入 <span class="tex-math">v</span> 的方程得到 <span class="tex-math">T''X - X''T = 0</span>，进而得到存在常数 <span class="tex-math">\lambda \in \mathbb{R}</span> 使得 <span class="tex-math tex-display">-X''(x) = \lambda X(x),\quad X(0) = X(\pi) = 0, \qquad T''(t) + \lambda T(t) = 0.</span> 解得 <span class="tex-math">\lambda = n^2\ (n \in \mathbb{N}^*)</span>，<span class="tex-math">X_n = \sin nx</span>。于是系数 <span class="tex-math">T_n</span> 满足常微分方程 <span class="tex-math">T_n''(t) + n^2 T_n(t) = 0</span>，解得 <span class="tex-math">T_n(t) = A_n\cos nt + B_n\sin nt</span>。至此我们得到 <span class="tex-math tex-display">v(t, x) = \sum_{n=1}^{\infty} (A_n\cos nt + B_n\sin nt)\sin(nx).</span></p>
<p>第三步：通过 <span class="tex-math">v</span> 的初值确定 <span class="tex-math">A_n, B_n</span>。令 <span class="tex-math">t = 0</span>，据 <span class="tex-math">v(0, x) = 0</span> 和傅立叶系数唯一性得知全体 <span class="tex-math">A_n</span> 皆为零。再通过 <span class="tex-math">v_t</span> 的傅立叶级数计算可得 <span class="tex-math tex-display">v_t(0, x) = \cos x + \frac{2x}{\pi} - 1 = \sum_{n=1}^{\infty} n B_n\sin nx.</span> 所以只要计算 <span class="tex-math">\psi(x) := \cos x + \frac{2x}{\pi} - 1</span> 的傅立叶级数展开即可，即 <span class="tex-math tex-display">B_n = \frac{1}{n}\psi_n = \frac{2}{n\pi}\int_0^{\pi} \left(\cos x + \frac{2x}{\pi} - 1\right)\sin nx\,\mathrm{d}x.</span> 直接计算如下 <span class="tex-math tex-display">\begin{align*}
\int_0^{\pi} \cos x\sin nx\,\mathrm{d}x &amp;= \frac{1}{2}\int_0^{\pi} \bigl(\sin(n + 1)x + \sin(n - 1)x\bigr)\,\mathrm{d}x = \begin{cases} 0 &amp; n\text{ 为奇数} \\ \dfrac{2n}{n^2 - 1} &amp; n\text{ 为偶数} \end{cases}. \\
\int_0^{\pi} \frac{2x}{\pi}\sin nx\,\mathrm{d}x &amp;= \frac{2}{\pi}\int_0^{\pi} x\left(-\frac{\cos nx}{n}\right)'\,\mathrm{d}x = \frac{2}{\pi}\int_0^{\pi} \frac{\cos nx}{n}\,\mathrm{d}x - \left.\frac{2x\cos nx}{\pi n}\right|_0^{\pi} = (-1)^{n+1}\frac{2}{n}. \\
\int_0^{\pi} \sin nx\,\mathrm{d}x &amp;= \frac{1 - (-1)^n}{2} = \begin{cases} -\dfrac{2}{n} &amp; n\text{ 为奇数} \\ 0 &amp; n\text{ 为偶数} \end{cases}.
\end{align*}</span> <span class="exam-errata">（勘误：第三式应为 <span class="tex-math">\frac{1 - (-1)^n}{n}</span>，奇数时为 <span class="tex-math">\frac{2}{n}</span>；下文代入 <span class="tex-math">B_n</span> 时已按 <span class="tex-math">-\int_0^\pi \sin nx\,\mathrm{d}x</span> 正确取负号，结果无误。）</span></p>
<p>代入 <span class="tex-math">B_n</span> 表达式可得 <span class="tex-math tex-display">B_n = \begin{cases}
0 &amp; n\text{ 为奇数} \\
\dfrac{4}{\pi n^2(n^2 - 1)} &amp; n\text{ 为偶数}
\end{cases}.</span> 进而方程的解为 <span class="tex-math tex-display">u(t, x) = \left(1 - \frac{x}{\pi}\right)\cdot 2t + \sum_{k=1}^{\infty} \frac{1}{\pi k^2(4k^2 - 1)}\sin(2kt)\sin(2kx). \quad\square</span></p>
</div>

## 试题 4-1（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u(t, x)</span> 满足如下热方程，初值 <span class="tex-math">\varphi \in C([0, \pi])</span> 分段可微且满足相容性条件 <span class="tex-math">\varphi(0) = \varphi(\pi) = 0</span>。 <span class="tex-math tex-display">u_t - u_{xx} = 0\ (t &gt; 0,\ x \in (0, \pi)), \qquad u(t, 0) = u(t, \pi) = 0\ (t \geqslant 0), \qquad u(0, x) = \varphi(x)\ (x \in [0, \pi]).</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（15 分）若 <span class="tex-math">\varphi(x) = \begin{cases} x &amp; x \in [0, \frac{\pi}{2}] \\ \pi - x &amp; x \in [\frac{\pi}{2}, \pi] \end{cases}</span>，证明：对任意 <span class="tex-math">t \geqslant 0</span> 有 <span class="tex-math">\mathrm{e}^{-t} \leqslant \max\limits_{x \in [0, \pi]} u(t, x) \leqslant \frac{\pi}{2}\mathrm{e}^{-t}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（5 分）若已知存在常数 <span class="tex-math">C &gt; 0,\ a &gt; 1</span> 使得 <span class="tex-math">\max\limits_{x \in [0, \pi]} |u(t, x)| \leqslant C\mathrm{e}^{-at}</span> 对任意 <span class="tex-math">t \geqslant 0</span> 成立，则初值 <span class="tex-math">\varphi(x)</span> 在开区间 <span class="tex-math">(0, \pi)</span> 内是否一定有零点？证明你的结论。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>解析.</strong>本题选自章老师班上作业题（讲义习题 4.1.4），并增加第二问。第一问的做法即为比较原理：我们注意到最小特征值 <span class="tex-math">\lambda = 1</span> 的特征函数 <span class="tex-math">A\sin x</span> 对应的解为 <span class="tex-math">A\mathrm{e}^{-t}\sin x</span>，而给定的初值可以被 <span class="tex-math">\sin x</span> 和 <span class="tex-math">\frac{\pi}{2}\sin x</span> 从下方、上方分别界住，因此直接使用比较原理就完事了。第二问则是从分离变量所得的正弦级数展开直接看出：因为 <span class="tex-math">\sin nx</span> 模态对应的衰减是 <span class="tex-math">\mathrm{e}^{-n^2 t}</span>，因此若给定的衰减率为 <span class="tex-math">\mathrm{e}^{-at}\ (a &gt; 1)</span> 时，我们就必须让 <span class="tex-math">n = 1</span> 的傅立叶系数为零，这说明 <span class="tex-math">\int_0^{\pi} \varphi(x)\sin x\,\mathrm{d}x = 0</span>，而 <span class="tex-math">\sin x</span> 在 <span class="tex-math">(0, \pi)</span> 恒为正，所以 <span class="tex-math">\varphi</span> 必须在 <span class="tex-math">(0, \pi)</span> 内变号，进而必有零点。</p>
<p><strong>证明.</strong>(1) 注意到 <span class="tex-math">\sin x \leqslant \varphi(x) \leqslant \frac{\pi}{2}\sin x</span>。而初值为 <span class="tex-math">A\sin x</span> 时，方程的解为 <span class="tex-math">A\mathrm{e}^{-t}\sin x</span>。据热方程的比较原理，我们得到 <span class="tex-math">\mathrm{e}^{-t}\sin x \leqslant u(t, x) \leqslant \frac{\pi}{2}\mathrm{e}^{-t}\sin x</span> 对任意 <span class="tex-math">t \geqslant 0,\ x \in [0, \pi]</span> 恒成立。从而得到对任意 <span class="tex-math">t \geqslant 0</span> 有 <span class="tex-math">\mathrm{e}^{-t} \leqslant \max\limits_{x \in [0, \pi]} u(t, x) \leqslant \frac{\pi}{2}\mathrm{e}^{-t}</span>。</p>
<p>(2) 据分离变量法，可得 <span class="tex-math tex-display">\mathrm{e}^{at} u(t, x) = a_1 \mathrm{e}^{(a-1)t}\sin x + \mathrm{e}^{(4-a)t}\sum_{n=2}^{\infty} a_n \mathrm{e}^{(4-n^2)t}\sin nx.</span> <span class="exam-errata">（勘误：右端级数前的因子 <span class="tex-math">\mathrm{e}^{(4-a)t}</span> 应为 <span class="tex-math">\mathrm{e}^{(a-4)t}</span>；且当 <span class="tex-math">a &gt; 4</span> 时，级数前因子亦无界，宜改用 <span class="tex-math">\mathrm{e}^{t}u(t,x)</span> 或直接对 <span class="tex-math">\sin x</span> 取内积得 <span class="tex-math">|a_1|\mathrm{e}^{-t} \leqslant 2C\mathrm{e}^{-at}</span> 以推出 <span class="tex-math">a_1 = 0</span>。）</span></p>
<p>对固定的 <span class="tex-math">t &gt; 0</span>，上式右端的级数是一致收敛的。若要想一致有界，则必须 <span class="tex-math">a_1 = 0</span>。这就说明 <span class="tex-math tex-display">a_1 = \frac{2}{\pi}\int_0^{\pi} \varphi(x)\sin x\,\mathrm{d}x = 0.</span> 而 <span class="tex-math">\sin x</span> 在开区间 <span class="tex-math">(0, \pi)</span> 内恒为正，所以 <span class="tex-math">\varphi(x)</span> 必须在 <span class="tex-math">(0, \pi)</span> 内有零点，否则 <span class="tex-math">a_1</span> 非零。 0◻</p>
</div>

## 试题 4-2（20 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">B_1 \subset \mathbb{R}^3</span> 是单位开球，记 <span class="tex-math">\Omega := \mathbb{R}^3 \setminus \overline{B_1}</span>。已知 <span class="tex-math">u \in C^2(\Omega) \cap C(\overline{\Omega})</span> 是如下定解问题的解 <span class="tex-math tex-display">-\Delta u + c(\bm{x})u = 0\ (\bm{x} \in \Omega), \qquad u = g(\bm{x})\ (\bm{x} \in \partial\Omega), \qquad \lim_{|\bm{x}| \to \infty} u(\bm{x}) = 1.</span> 其中 <span class="tex-math">c(\bm{x}) \geqslant 0</span> 且在 <span class="tex-math">\overline{\Omega}</span> 上局部有界（即在 <span class="tex-math">\overline{\Omega}</span> 的任一紧子集上都有界）。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（15 分）证明：<span class="tex-math">\sup\limits_{\bm{x} \in \Omega} |u(\bm{x})| \leqslant \max\bigl\{1,\, \max\limits_{\bm{x} \in \partial\Omega} |g(\bm{x})|\bigr\}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（5 分）若 <span class="tex-math">c = 0,\ g = 0</span>，如上方程是否<u>必有解</u>？若有，请构造一个例子；否则请证明不存在。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>解析.</strong>本题选自赵老师班上的作业题（周蜀林教材习题 2.27），并增加第二问。本题是极大值原理的直接应用，第二问只要想到基本解的性质就很简单了。</p>
<p><strong>证明.</strong>(1) <strong>证法一：</strong>令 <span class="tex-math">M = \max\Bigl\{1,\, \max\limits_{x \in \partial\Omega} |g(x)|\Bigr\}</span>。我们证明在 <span class="tex-math">\Omega</span> 上 <span class="tex-math">u(x) \le M</span> 和 <span class="tex-math">u(x) \ge -M</span>。</p>
<p>首先证明 <span class="tex-math">u(x) \le M</span>。用反证法，假设存在 <span class="tex-math">\bm{x}_0 \in \Omega</span> 使得 <span class="tex-math">u(\bm{x}_0) &gt; M</span>。对 <span class="tex-math">R &gt; 1</span>，记 <span class="tex-math">\Omega_R := B(\bm{0}, R) \setminus \overline{B_1}</span>。因为 <span class="tex-math">\lim\limits_{|\bm{x}| \to \infty} u(\bm{x}) = 1 \leqslant M</span>，所以存在 <span class="tex-math">R_0 &gt; 0</span>，当 <span class="tex-math">|\bm{x}| \geqslant R_0</span> 时，<span class="tex-math">u(\bm{x}) \leqslant \frac{u(\bm{x}_0) + M}{2} &lt; u(\bm{x}_0)</span>。</p>
<p>今取 <span class="tex-math">R &gt; \max\{R_0, |\bm{x}_0|\}</span>，函数 <span class="tex-math">u</span> 在 <span class="tex-math">\overline{\Omega_R}</span> 上连续，故在某点 <span class="tex-math">\bm{p} \in \overline{\Omega_R}</span> 取到最大值。由于在 <span class="tex-math">|\bm{x}| = R</span> 上 <span class="tex-math">u(\bm{x}) &lt; u(\bm{x}_0)</span>，且在边界 <span class="tex-math">|\bm{x}| = 1</span> 上 <span class="tex-math">u = g \leqslant M &lt; u(\bm{x}_0)</span>，所以 <span class="tex-math">\bm{p}</span> 必满足 <span class="tex-math">\bm{p} \in \Omega_R</span>。并且 <span class="tex-math">u(\bm{p}) \ge u(\bm{x}_0) &gt; M &gt; 0</span>，也就是说我们实际证明了 <span class="tex-math">u</span> 在 <span class="tex-math">\Omega_R</span> 的内点取到非负最大值。</p>
<p>由于 <span class="tex-math">\Omega_R</span> 是有界连通开集，据 <span class="tex-math">c \geqslant 0</span> 的强极大值原理可得 <span class="tex-math">u</span> 在 <span class="tex-math">\Omega_R</span> 中是常数，由边界条件 <span class="tex-math">u|_{\partial\Omega} = g</span> 及无穷远条件 <span class="tex-math">u \to 1</span> 可知 <span class="tex-math">u \equiv 1</span>，显然满足 <span class="tex-math">u \leqslant M</span>，这与假设 <span class="tex-math">u(\bm{x}_0) &gt; M</span> 矛盾。所以 <span class="tex-math">u(\bm{x}) \leqslant M</span> 在 <span class="tex-math">\Omega</span> 上成立。</p>
<p>同理，可以证明 <span class="tex-math">u(\bm{x}) \geqslant -M</span> 在 <span class="tex-math">\Omega</span> 上成立。</p>
<p>(1) <strong>证法二：</strong>同样作截断计算 <span class="tex-math">\Delta(u^2) = 2u\Delta u + 2|\nabla u|^2 = 2cu^2 + 2|\nabla u|^2 \geqslant 0</span>。因为 <span class="tex-math">u^2</span> 非负且在无穷远是有界的，所以由下调和函数的弱极大值原理可得 <span class="tex-math">u^2</span> 在 <span class="tex-math">\Omega_R</span> 的边界上取到非负最大值，即对任意 <span class="tex-math">\bm{x} \in \Omega_R</span> 成立 <span class="tex-math tex-display">\sup_{\overline{\Omega_R}} u(\bm{x}) \leqslant \max\Bigl\{\max_{\partial B_1} g^+,\ \max_{\partial B_R} u^+\Bigr\}.</span> 又因为 <span class="tex-math">u</span> 在无穷远处的极限是 <span class="tex-math">1</span>，所以对任意 <span class="tex-math">\varepsilon &gt; 0</span> 存在充分大的半径 <span class="tex-math">R_{\varepsilon} \gg 1</span> 使得 <span class="tex-math">|u - 1| &lt; \varepsilon</span> 在 <span class="tex-math">|\bm{x}| \geqslant R_{\varepsilon}</span> 时恒成立。所以，对给定的 <span class="tex-math">\varepsilon &gt; 0,\ \bm{x} \in \mathbb{R}^d</span>，我们取 <span class="tex-math">R &gt; \max\{|\bm{x}|, R_{\varepsilon}\}</span> 便有 <span class="tex-math">\sup\limits_{\overline{\Omega_R}} u(\bm{x}) \leqslant \max\Bigl\{\max\limits_{\partial B_1} |g|,\ 1 + \varepsilon\Bigr\}</span>。因为点 <span class="tex-math">\bm{x}</span> 是任意的，且 <span class="tex-math">\varepsilon</span> 可以任意小，所以令 <span class="tex-math">\varepsilon \to 0</span> 即得结论，同理可以证明 <span class="tex-math">-u</span> 的下界。 <span class="exam-errata">（勘误：此处 <span class="tex-math">\bm{x} \in \mathbb{R}^d</span> 应为 <span class="tex-math">\bm{x} \in \Omega</span>；另两处由 <span class="tex-math">u^2</span> 的弱极大值原理应得 <span class="tex-math">\sup_{\overline{\Omega_R}} u^2 \leqslant \max\{\max_{\partial B_1} |g|^2, \max_{\partial B_R} u^2\}</span>（进而直接给出 <span class="tex-math">|u|</span> 的上界），原文左端写作 <span class="tex-math">u(\bm{x})</span>（右端写作 <span class="tex-math">g^+, u^+</span>）。）</span></p>
<p>(2) 必有解，例如 <span class="tex-math">u(\bm{x}) = 1 - \frac{1}{|\bm{x}|}</span>，即利用位势方程基本解来构造。（这个应该是唯一满足要求的解） 0◻</p>
</div>

## 试题 5（15 分）

<div class="exam-body" v-pre>
<p>设常数 <span class="tex-math">a &gt; 0</span>，函数 <span class="tex-math">u(t, x)</span> 是如下有限区间 <span class="tex-math">(0, 1)</span> 上的粘性 Burgers 方程的古典解。 <span class="tex-math tex-display">u_t - a u_{xx} + u u_x = 0\ (t &gt; 0,\ x \in (0, 1)), \qquad u(t, 0) = u(t, 1) = 0\ (t \geqslant 0), \qquad u(0, x) = \varphi(x)\ (x \in [0, 1]).</span> 其中初值 <span class="tex-math">\varphi(x) \in C^2([0, 1])</span> 满足相容性条件 <span class="tex-math">\varphi(0) = \varphi(1) = \varphi''(0) = \varphi''(1) = 0</span>。<u>用能量法</u>证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（6 分）若 <span class="tex-math">\varphi(x) = 0</span>，则方程的解 <span class="tex-math">u(t, x) = 0</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（9 分）该方程满足 <span class="tex-math">\max\limits_{t \geqslant 0,\, x \in [0, 1]} |u_x(t, x)| \leqslant 2026</span> 的解 <span class="tex-math">u(t, x)</span> 是唯一的。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>解析.</strong>本题需要注意粘性 Burgers 方程不是线性方程，所以第一问并不蕴含第二问。第二问中的 <span class="tex-math">|u_x|</span> 一致有界实际上是可以证明的，但这门课所学内容不足以证明它成立。实际上本题还可以用 Cole-Hopf 变换 <span class="tex-math">+</span> 极值原理证明，但是这个内容并不在课程要求内；另一方面，我们希望考察同学们使用能量法解题。（当然我确实改到有同学用 Cole-Hopf 变换硬解第一题，算对了也给了 6 分。）</p>
<p><strong>证明.</strong>(1) 方程两边乘以 <span class="tex-math">u</span> 然后积分，分部积分并利用 <span class="tex-math">u</span> 的零边值可得到 <span class="tex-math tex-display">\begin{align*}
&amp;\frac{1}{2}\frac{\,\mathrm{d}}{\,\mathrm{d}t}\int_0^1 u(t, x)^2\,\mathrm{d}x + a\int_0^1 \bigl(u_x(t, x)\bigr)^2\,\mathrm{d}x + \int_0^1 \frac{1}{3}\partial_x(u^3)\,\mathrm{d}x = 0 \\
&amp;\implies \frac{1}{2}\frac{\,\mathrm{d}}{\,\mathrm{d}t}\int_0^1 u(t, x)^2\,\mathrm{d}x = -a\int_0^1 \bigl(u_x(t, x)\bigr)^2\,\mathrm{d}x \leqslant 0.
\end{align*}</span> 所以 <span class="tex-math">\int_0^1 u(t, x)^2\,\mathrm{d}x</span> 关于 <span class="tex-math">t</span> 单调递减，进而 <span class="tex-math">\int_0^1 u(t, x)^2\,\mathrm{d}x \leqslant \int_0^1 \varphi(x)^2\,\mathrm{d}x = 0</span>。</p>
<p>(2) 根据提示可算出 <span class="tex-math">w</span> 的方程为 <span class="tex-math">w_t - a w_{xx} + \frac{1}{2}\bigl[(u + v)w_x + (u_x + v_x)w\bigr] = 0</span>，<span class="tex-math">w</span> 的边值和初值都为零 <span class="exam-note">（注：原解答中 <span class="tex-math">w = u - v</span>，<span class="tex-math">u, v</span> 为两个满足条件的解）</span>。<span class="tex-math">w</span> 满足的方程两边乘以 <span class="tex-math">w</span> 然后积分得 <span class="tex-math tex-display">\frac{1}{2}\frac{\,\mathrm{d}}{\,\mathrm{d}t}\int_0^1 w(t, x)^2\,\mathrm{d}x + a\int_0^1 \bigl(w_x(t, x)\bigr)^2\,\mathrm{d}x + \frac{1}{2}\int_0^1 \bigl[(u + v)w_x w + (u_x + v_x)w^2\bigr]\,\mathrm{d}x = 0.</span> 上式前两项不动，对第三个积分中的第一项分部积分且利用零边值可得 <span class="tex-math tex-display">\begin{align*}
\int_0^1 (u + v)w_x w\,\mathrm{d}x &amp;= -\int_0^1 (u + v)w_x w\,\mathrm{d}x - \int_0^1 (u_x + v_x)w^2\,\mathrm{d}x \\
&amp;\implies \int_0^1 (u + v)w_x w\,\mathrm{d}x = -\frac{1}{2}\int_0^1 (u_x + v_x)w^2\,\mathrm{d}x.
\end{align*}</span> 所以 <span class="tex-math tex-display">\frac{1}{2}\frac{\,\mathrm{d}}{\,\mathrm{d}t}\int_0^1 w(t, x)^2\,\mathrm{d}x = -a\int_0^1 \bigl(w_x(t, x)\bigr)^2\,\mathrm{d}x - \frac{1}{4}\int_0^1 (u_x + v_x)w^2\,\mathrm{d}x \leqslant 0 + \frac{1}{4}\int_0^1 (2 \times 2026)w^2\,\mathrm{d}x.</span> 令 <span class="tex-math">E(t) = \frac{1}{2}\int_0^1 w(t, x)^2\,\mathrm{d}x</span>，则 <span class="tex-math">E'(t) \leqslant 2026 E(t)</span>。由 Grönwall 不等式得 <span class="tex-math">E(t) \leqslant E(0)\mathrm{e}^{2026t}</span>，而 <span class="tex-math">E(0) = 0</span> 迫使 <span class="tex-math">E(t) \equiv 0</span>。 0◻</p>
</div>

## 试题 6（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u \in C^2(\mathbb{R}^3)</span> 是方程 <span class="tex-math">-\Delta u + u = 0\ (\bm{x} \in \mathbb{R}^3)</span> 的<u>有界解</u>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（6 分）若 <span class="tex-math">u</span> 是径向函数，即 <span class="tex-math">u(\bm{x})</span> 的取值仅依赖 <span class="tex-math">r := |\bm{x}|</span>。证明：<span class="tex-math">u</span> 必为零。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（9 分）若去掉 (1) 中“<span class="tex-math">u</span> 是径向函数”的假设，证明：<span class="tex-math">u</span> 仍然必为零。</p>
</dd>
</dl>
<p>提示：证明 (2) 可考虑用 <span class="tex-math">u</span> 在点 <span class="tex-math">\bm{x}</span> 处的球面平均替代 <span class="tex-math">u(\bm{x})</span> 本身。本题亦有多种其它解法不依赖该提示，若用其它方法直接给出 (2) 的正确证明，则仍然可得 15 分。请注意，题设条件不足以使得定义 Fourier 变换的积分式收敛，本题<u>不允许</u>使用缓增分布的 Fourier 变换及其性质证明结论。</p>
<p><strong>【解答】</strong> <strong>解析.</strong>本题的本质是 <span class="tex-math">(-\Delta)</span> 的特征值必须非负，而题给方程若有非零有界解则表明 <span class="tex-math">-1</span> 也是特征值，矛盾。这一点也可以从傅立叶变换考虑，但是题给条件没有给出任何可积性的信息，因此需要在缓增分布意义下作傅立叶变换才能得到 <span class="tex-math">(1 + |\bm{\xi}|^2)\hat{u}(\bm{\xi}) = 0</span> 在缓增分布意义下成立，进而 <span class="tex-math">\hat{u}(\bm{\xi}) = 0</span> 在缓增分布意义下成立。</p>
<p>考虑径向解（解法一）是直接将方程化为常微分方程 <span class="tex-math">(ru)'' = ru</span>，这个过程与推导 <span class="tex-math">\mathbb{R}^3</span> 中波动方程的 Kirchhoff 公式的想法类似；对非径向解，我们就固定一点并考虑该点处的球面平均即可化为一样的方程。</p>
<p>此题也可用能量法做（解法二），但题目条件没给任何可积性，因此需要取合适的截断函数。此题还可通过构造辅助函数然后用极大值原理做（解法三），当然这可能需要你有“比较集中的注意力”（实际上用 <span class="tex-math">|\bm{x}|</span> 的偶数幂次加基本解来构造辅助函数是并不罕见的技巧）。需注意，这两个解法的证明和计算过程都是不依赖维数的；解法一理论上也不依赖维数，但是对 <span class="tex-math">d \neq 3</span> 去解 <span class="tex-math">\varphi</span> 的常微分方程就比较复杂。</p>
<p><strong>证法一：球面平均法（对应原题），该方法只有三维容易计算.</strong>(1) 若 <span class="tex-math">u</span> 是径向解，设 <span class="tex-math">v(r) = u(\bm{x}),\ |\bm{x}| = r</span>。则由 Laplace 算子的径向部分表达式 <span class="tex-math">\Delta u(\bm{x}) = v''(r) + \frac{2}{r}v'(r)</span> 知，原方程化作关于 <span class="tex-math">r</span> 变量的常微分方程 <span class="tex-math tex-display">v''(r) + \frac{2}{r}v'(r) = v(r). \qquad \fbox{本班同学再写不出来真要打屁股了！}</span> 接下来令 <span class="tex-math">V(r) := r v(r)</span>，则可得到 <span class="tex-math">V'(r) = v(r) + r v'(r),\ V''(r) = 2v'(r) + r v''(r)</span>，进而上述常微分方程在两边同时乘以 <span class="tex-math">r^2</span> <span class="exam-errata">（勘误：应为两边同时乘以 <span class="tex-math">r</span>）</span> 之后化为 <span class="tex-math tex-display">V''(r) = V(r) \implies V(r) = A\mathrm{e}^r + B\mathrm{e}^{-r}.</span> 因为 <span class="tex-math">u</span> 有界，所以 <span class="tex-math">|V(r)|</span> 在 <span class="tex-math">r \to +\infty</span> 时关于 <span class="tex-math">r</span> 只有线性增长，这表明 <span class="tex-math">A = 0</span>。另一方面仍由 <span class="tex-math">u</span> 的有界性知 <span class="tex-math">V(0) = 0</span>，这迫使 <span class="tex-math">B = 0</span>，从而方程只有零解。</p>
<p>(2) 固定 <span class="tex-math">\bm{x} \in \mathbb{R}^3</span>，定义 <span class="tex-math">u</span> 在 <span class="tex-math">\partial B(\bm{x}, r)</span> 上的积分平均 <span class="tex-math">\varphi(r) := \frac{1}{4\pi r^2}\int_{\partial B(\bm{x}, r)} u(\bm{y})\,\mathrm{d}S_{\bm{y}}</span>，并令 <span class="tex-math">\varphi(0) = u(\bm{x})</span>。下面证明</p>
<p><strong>断言.</strong>对 <span class="tex-math">r &gt; 0</span> 有 <span class="tex-math">\varphi''(r) + \frac{2}{r}\varphi'(r) = \varphi(r)</span>。</p>
<p>断言的证明并不困难。首先我们计算 <span class="tex-math">\varphi'(r)</span>。令 <span class="tex-math">\bm{y} = \bm{x} + r\bm{z},\ \bm{z} \in \mathbb{S}^2</span>，则 <span class="tex-math">\varphi(r) = \frac{1}{4\pi}\int_{\mathbb{S}^2} u(\bm{x} + r\bm{z})\,\mathrm{d}S_{\bm{z}}</span>，所以 <span class="tex-math tex-display">\varphi'(r) = \frac{1}{4\pi}\int_{\mathbb{S}^2} \bm{z} \cdot \nabla u(\bm{x} + r\bm{z})\,\mathrm{d}S_{\bm{z}} = \frac{1}{4\pi r^2}\int_{\partial B(\bm{x}, r)} \nabla u(\bm{y}) \cdot \frac{\bm{y} - \bm{x}}{r}\,\mathrm{d}S_{\bm{y}} = \frac{1}{4\pi r^2}\int_{B(\bm{x}, r)} \Delta u(\bm{y})\,\mathrm{d}\bm{y}.</span> 利用积分的极坐标表示，得到 <span class="tex-math tex-display">r^2 \varphi'(r) = \frac{1}{4\pi}\int_0^r \int_{\partial B(\bm{x}, \rho)} \Delta u(\bm{y})\,\mathrm{d}S_{\bm{y}}\,\mathrm{d}\rho.</span> 对 <span class="tex-math">r</span> 求导并代入方程，得到 <span class="tex-math tex-display">\frac{\,\mathrm{d}}{\,\mathrm{d}r}\bigl(r^2\varphi'(r)\bigr) = \frac{1}{4\pi}\int_{\partial B(\bm{x}, r)} \Delta u(\bm{y})\,\mathrm{d}S_{\bm{y}} = r^2 \fint_{\partial B(\bm{x}, r)} \Delta u(\bm{y})\,\mathrm{d}S_{\bm{y}} = r^2 \fint_{\partial B(\bm{x}, r)} u(\bm{y})\,\mathrm{d}S_{\bm{y}} = r^2\varphi(r).</span> 直接计算得 <span class="tex-math">2r\varphi' + r^2\varphi'' = r^2\varphi</span>，两边除以 <span class="tex-math">r^2</span> 即得断言成立。</p>
<p>接下来令 <span class="tex-math">\Phi(r) := r\varphi(r)</span>，求二阶导并代入断言后有 <span class="tex-math">\Phi''(r) = r\varphi''(r) + 2\varphi'(r) = r\varphi(r) = \Phi(r)</span>。而 <span class="tex-math">\Phi(0) = 0 \cdot u(\bm{x}) = 0</span>，解常微分方程得到 <span class="tex-math">\Phi(r) = A(\mathrm{e}^r - \mathrm{e}^{-r})</span>。但是 <span class="tex-math">u</span> 有界，从而 <span class="tex-math">\varphi</span> 有界，所以 <span class="tex-math">\Phi</span> 至多关于 <span class="tex-math">r</span> 是线性增长的，因此 <span class="tex-math">A = 0</span> 是唯一可能的选择，这就得出球面平均 <span class="tex-math">\varphi \equiv 0</span>，进而也得到 <span class="tex-math">u(\bm{x}) = \lim\limits_{r \to 0_+} \varphi(r) = 0</span>。 <span class="tex-math">\square</span></p>
<p><strong>证法二：能量法，该方法不依赖维数.</strong>由于没有假设 <span class="tex-math">u</span> 及其各阶导数的 <span class="tex-math">L^2</span> 可积性，故不能直接乘以 <span class="tex-math">u</span> 然后直接在 <span class="tex-math">\mathbb{R}^3</span> 上积分。先考虑作截断，令 <span class="tex-math">E(R) := \int_{B(\bm{0}, R)} \bigl(|\nabla u|^2 + u^2\bigr)\,\mathrm{d}\bm{x}</span>。一方面，据移动区域求导公式，可得 <span class="tex-math tex-display">E'(R) = \int_{\partial B(\bm{0}, R)} \bigl(|\nabla u|^2 + u^2\bigr)\,\mathrm{d}S_{\bm{x}}.</span> 另一方面，在 <span class="tex-math">E(R)</span> 的第一项中分部积分并利用方程，可得 <span class="tex-math tex-display">E(R) = \int_{\partial B(\bm{0}, R)} u\frac{\partial u}{\partial N}\,\mathrm{d}S_{\bm{x}}.</span> 在这个表达式右边用均值不等式，可得 <span class="tex-math">E'(R) \geqslant 2E(R)</span>。若 <span class="tex-math">u</span> 不恒为零，则存在 <span class="tex-math">R_0 &gt; 0</span> 使得 <span class="tex-math">E(R_0) &gt; 0</span>，于是求解上述微分不等式得到 <span class="tex-math">E(R) \geqslant E(R_0)\mathrm{e}^{2(R - R_0)}</span>，它关于半径具有指数增长。</p>
<p>接下来我们证明 <span class="tex-math">E(R)</span> 关于 <span class="tex-math">R</span> 至多只有线性增长，从而导出矛盾。这需要不出现边界积分项，为此我们令 <span class="tex-math">\zeta \in C_c^{\infty}(\mathbb{R}^3)</span> 是非负、径向的光滑截断函数，满足 <span class="tex-math">\zeta|_{|\bm{x}| \leqslant 1} = 1,\ \zeta|_{|\bm{x}| \geqslant 2} = 0</span>，且关于 <span class="tex-math">|\bm{x}|</span> 单调不增，<span class="tex-math">|\nabla\zeta| \leqslant C</span> 对某个常数 <span class="tex-math">C &gt; 0</span> 成立。再令 <span class="tex-math">\zeta_R(\bm{x}) := \zeta(\bm{x}/R)</span>，今在方程两边乘以 <span class="tex-math">\zeta_R^2 u</span> 积分可得 <span class="tex-math tex-display">\int_{\mathbb{R}^d} (\zeta_R^2 u)\Delta u\,\mathrm{d}\bm{x} = \int_{\mathbb{R}^3} (\zeta_R u)^2\,\mathrm{d}\bm{x}.</span> <span class="exam-errata">（勘误：此处混用了 <span class="tex-math">\mathbb{R}^3</span> 与 <span class="tex-math">\mathbb{R}^d</span>：一般 <span class="tex-math">d</span> 维时均应写 <span class="tex-math">\mathbb{R}^d</span>，且上文“线性增长”相应为多项式增长 <span class="tex-math">O(R^{d-2})</span>（<span class="tex-math">d = 3</span> 时为线性增长）。）</span></p>
<p>左边分部积分，并利用 <span class="tex-math">\nabla(\zeta_R(\bm{x})) = \frac{1}{R}\nabla\zeta(\bm{x}/R)</span>，整理后得到 <span class="tex-math tex-display">-\frac{2}{R}\int_{\mathbb{R}^d} \zeta_R u(\bm{x})\,\nabla\zeta\!\left(\frac{\bm{x}}{R}\right)\cdot\nabla u(\bm{x})\,\mathrm{d}\bm{x} = \int_{\mathbb{R}^d} \bigl((\zeta_R u)^2 + |\zeta_R \nabla u|^2\bigr)\,\mathrm{d}\bm{x}.</span> 对左边用 Cauchy-Schwarz 不等式得到 <span class="tex-math tex-display">\begin{align*}
-\frac{2}{R}\int_{\mathbb{R}^d} \zeta_R u(\bm{x})\,\nabla\zeta\!\left(\frac{\bm{x}}{R}\right)\cdot\nabla u(\bm{x})\,\mathrm{d}\bm{x}
&amp;\leqslant \frac{2C}{R}\int_{\mathbb{R}^d} \left|\nabla\zeta\!\left(\frac{\bm{x}}{R}\right)u\right| |\zeta_R \nabla u(\bm{x})|\,\mathrm{d}\bm{x} \\
&amp;\leqslant \frac{2}{R}\left(\int_{\mathbb{R}^d} \left|\nabla\zeta\!\left(\frac{\bm{x}}{R}\right)u\right|^2\,\mathrm{d}\bm{x}\right)^{\frac{1}{2}}\left(\int_{\mathbb{R}^d} |\zeta_R \nabla u(\bm{x})|^2\,\mathrm{d}\bm{x}\right)^{\frac{1}{2}} \\
&amp;\leqslant \frac{2}{R}\left(\int_{\mathbb{R}^d} \left|\nabla\zeta\!\left(\frac{\bm{x}}{R}\right)u\right|^2\,\mathrm{d}\bm{x}\right)^{\frac{1}{2}}\left(\int_{\mathbb{R}^d} \bigl(|\zeta_R \nabla u(\bm{x})|^2 + |\zeta_R u(\bm{x})|^2\bigr)\,\mathrm{d}\bm{x}\right)^{\frac{1}{2}}.
\end{align*}</span> <span class="exam-errata">（勘误：第一个不等号右端多写了常数 <span class="tex-math">C</span>，应为 <span class="tex-math">\frac{2}{R}</span>。）</span></p>
<p>若令 <span class="tex-math">I(R) := \int_{\mathbb{R}^d} \bigl((\zeta_R u)^2 + |\zeta_R \nabla u|^2\bigr)\,\mathrm{d}\bm{x}</span>，则由 <span class="tex-math">|\nabla\zeta| \leqslant C</span> 就有 <span class="tex-math tex-display">\begin{align*}
I(R) &amp;\leqslant \frac{4}{R^2}\int_{\mathbb{R}^d} \left|\nabla\zeta\!\left(\frac{\bm{x}}{R}\right)u\right|^2\,\mathrm{d}\bm{x} \leqslant \frac{4C^2}{R^2}\int_{R &lt; |\bm{x}| &lt; 2R} u^2\,\mathrm{d}\bm{x} \\
&amp;\leqslant \frac{4C^2}{R^2} \cdot \alpha(d)(2^d - 1)R^d \cdot M^2 \leqslant C' R^{d-2}\quad \Bigl(M := \max_{\mathbb{R}^d}|u|\Bigr).
\end{align*}</span> 又因为 <span class="tex-math">E(R) \leqslant I(R)</span>，所以 <span class="tex-math">E(R) \leqslant C' R^{d-2}</span>，这与 <span class="tex-math">E(R) \geqslant E(R_0)\mathrm{e}^{2(R - R_0)}</span> 矛盾，因此 <span class="tex-math">E(R) = I(R) \equiv 0</span>，进而 <span class="tex-math">u \equiv 0</span>。 <span class="tex-math">\square</span></p>
<p><strong>证法三：构造辅助函数用极大值原理，该方法不依赖维数.</strong>这里我们写 <span class="tex-math">d \geqslant 3</span> 的证明。设 <span class="tex-math">|u| \leqslant M</span>，令 <span class="tex-math">v = |\bm{x}|^2 + A|\bm{x}|^{2-d}\ (\bm{x} \neq \bm{0})</span>，其中 <span class="tex-math">A &gt; 0</span> 充分大（实际上 <span class="tex-math">A &gt; d\sqrt{d}</span> 即可）。计算得 <span class="tex-math">\Delta v = 2d</span>，进而对任意 <span class="tex-math">\varepsilon &gt; 0</span> 有 <span class="tex-math">Lu := -\Delta u + u = 0 \leqslant L(\varepsilon v) = \varepsilon(|\bm{x}|^2 - 2d + A|\bm{x}|^{-1}),\ (\forall\,\bm{x} \neq \bm{0})</span>。</p>
<p>再考虑区域 <span class="tex-math">\Omega_{\varepsilon} := \{\bm{x} \in \mathbb{R}^3 : \varepsilon^2 &lt; |\bm{x}| &lt; \varepsilon^{-2}\}</span>。则只要 <span class="tex-math">\varepsilon &gt; 0</span> 充分小，便有 <span class="tex-math">\varepsilon v \geqslant u</span> 在 <span class="tex-math">\partial\Omega_{\varepsilon}</span> 上成立：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">|\bm{x}| = \varepsilon^{-2}</span> 时，<span class="tex-math">\varepsilon v(\bm{x}) = \varepsilon^{1 - 4d} + A\varepsilon^{2d - 3} \geqslant M</span>；<span class="tex-math">|\bm{x}| = \varepsilon^2</span> 时，<span class="tex-math">\varepsilon v(\bm{x}) = \varepsilon^5 + A\varepsilon^{5 - 2d} \geqslant M</span>。</p>
</dd>
</dl>
<p><span class="exam-errata">（勘误：此处混用了 <span class="tex-math">d</span> 维与 <span class="tex-math">3</span> 维：<span class="tex-math">L(\varepsilon v)</span> 中应为 <span class="tex-math">A|\bm{x}|^{2-d}</span>，<span class="tex-math">\Omega_{\varepsilon}</span> 中应为 <span class="tex-math">\bm{x} \in \mathbb{R}^d</span>；<span class="tex-math">d = 3</span> 时使 <span class="tex-math">\min_{r&gt;0}(r^2 + Ar^{-1}) \geqslant 6</span> 需 <span class="tex-math">A \geqslant 4\sqrt{2}</span>（<span class="tex-math">3\sqrt{3}</span> 略小）；另 <span class="tex-math">|\bm{x}| = \varepsilon^{-2}</span> 时 <span class="tex-math">\varepsilon|\bm{x}|^2 = \varepsilon^{-3}</span>，而非 <span class="tex-math">\varepsilon^{1-4d}</span>（仍满足 <span class="tex-math">\varepsilon \to 0^+</span> 时趋于 <span class="tex-math">+\infty</span>）。）</span></p>
<p>由于算子 <span class="tex-math">L</span> 中的零阶项系数为正，因此由椭圆算子的极大值原理得知 <span class="tex-math">u(\bm{x}) \leqslant \varepsilon(|\bm{x}|^2 + A|\bm{x}|^{2-d})</span> 在 <span class="tex-math">\Omega_{\varepsilon}</span> 中恒成立。令 <span class="tex-math">\varepsilon \to 0_+</span> 得到 <span class="tex-math">u \leqslant 0</span> 对任意 <span class="tex-math">\bm{x} \neq \bm{0}</span> 成立。请注意，到这里不足以推出 <span class="tex-math">u</span> 是常值函数！</p>
<p>同理我们可以证明 <span class="tex-math">-u</span> 和 <span class="tex-math">u</span> 满足同样的结论：<span class="tex-math">-u \leqslant 0</span> 对任意 <span class="tex-math">\bm{x} \neq \bm{0}</span> 成立。因此 <span class="tex-math">u</span> 在 <span class="tex-math">\mathbb{R}^d \setminus \{\bm{0}\}</span> 恒成立 <span class="exam-errata">（勘误：原文漏写“<span class="tex-math">= 0</span>”，即 <span class="tex-math">u = 0</span>）</span>，又因为 <span class="tex-math">u</span> 连续，所以 <span class="tex-math">u</span> 必为零。</p>
<p><strong>注记 1.</strong><span class="tex-math">d = 2</span> 的情况实际上更简单，此时令 <span class="tex-math">v(\bm{x}) = |\bm{x}|^2 + 5</span>，则 <span class="tex-math">L(\varepsilon v) = \varepsilon(1 + |\bm{x}|^2) \geqslant 0 = Lu</span>。现在考虑半径为 <span class="tex-math">R</span> 的球 <span class="tex-math">B(\bm{0}, R)</span>，在 <span class="tex-math">|\bm{x}| = R</span> 上我们有 <span class="tex-math">\varepsilon v = R^2 + 5 \geqslant |u|</span>（只需 <span class="tex-math">R = R_{\varepsilon} &gt; \sqrt{M/\varepsilon}</span> 即可）<span class="exam-errata">（勘误：右端漏写因子 <span class="tex-math">\varepsilon</span>，应为 <span class="tex-math">\varepsilon(R^2 + 5)</span>）</span>。这样用极大值原理就得到 <span class="tex-math">u(\bm{x}) \leqslant \varepsilon(|\bm{x}|^2 + 5)</span> 对任意 <span class="tex-math">\bm{x} \in B(\bm{0}, R_{\varepsilon})</span> 恒成立。再令 <span class="tex-math">\varepsilon \to 0</span>，以及对 <span class="tex-math">-u</span> 考虑同样的计算即可。 <span class="tex-math">\square</span></p>
</div>

## 试题 7（15 分，附加题）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">d \geqslant 2</span>，函数 <span class="tex-math">u \in C^{\infty}(\mathbb{R}^d)</span> 是方程 <span class="tex-math">\Delta^2 u = 0\ (\bm{x} \in \mathbb{R}^d)</span> 的<u>非负解</u>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（6 分）证明：<span class="tex-math">\Delta u \geqslant 0</span> 在 <span class="tex-math">\mathbb{R}^d</span> 恒成立。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（9 分）证明：<span class="tex-math">u</span> 是次数不超过 <span class="tex-math">2</span> 的多项式。</p>
</dd>
</dl>
<p>提示：回忆平均值原理和梯度估计是怎么证明的，对后者如何利用某些量的非负性？</p>
<p><strong>【解答】</strong> <strong>解析.</strong>本题第二问是 2025 年丘成桐大学生数学竞赛分析与微分方程个人赛决赛试题（丘赛决赛是口试），据说考场上给的提示是本题第一问。在出考题时我是想改编下面这道讲义上未布置的题，然后又想到丘赛决赛题恰好可以这么做，因此就有了这道考题。</p>
<p><strong>习题 4.2.9.</strong>设 <span class="tex-math">v</span> 是 <span class="tex-math">\mathbb{R}^d</span> 内的调和函数，且存在常数 <span class="tex-math">C &gt; 0,\ p &gt; 0</span> 使得 <span class="tex-math">v(\bm{x}) \geqslant -C|\bm{x}|^p</span> 对任意 <span class="tex-math">\bm{x} \in \mathbb{R}^d</span> 成立，则 <span class="tex-math">v</span> 是次数不超过 <span class="tex-math">p</span> 的多项式。</p>
<p>我们知道如果 <span class="tex-math">\mathbb{R}^d</span> 上的调和函数 <span class="tex-math">v</span> 满足 <span class="tex-math">|v(\bm{x})| \leqslant C|\bm{x}|^p</span>，则由梯度估计很容易得到结论；现在改成单侧的界，结论也是正确的。应用到此题上只需令 <span class="tex-math">v = \Delta u</span>，则 <span class="tex-math">v</span> 是调和函数；在第一问的基础上，由 Liouville 定理立刻得到 <span class="tex-math">v = C</span>，进而借助技巧 <span class="tex-math">\Delta(|\bm{x}|^2) = 2d</span> 构造出 <span class="tex-math">v - \frac{C}{2d}|\bm{x}|^2</span> <span class="exam-errata">（勘误：此处应为 <span class="tex-math">u - \frac{C}{2d}|\bm{x}|^2</span>）</span> 满足习题 4.2.9 在 <span class="tex-math">p = 2</span> 时的条件。而习题 4.2.9 的证明与 Evans 或周蜀林书上的梯度估计没有太大差别，也就是我们上课说的“要证明一个函数是次数不超过 <span class="tex-math">p</span> 的多项式，只需证明其 <span class="tex-math">[p] + 1</span> 阶及以上的导数皆为零”。在下面给出的几个证明中都可以看出：本题第一问是关键步骤（据说是决赛现场给的提示），而它的证明基本是如法炮制平均值原理的推导过程。</p>
<p>网上有人（在评价这届丘赛试题时）说：“压轴题比较钓鱼，读者首先要证明多调和函数的 Nicolesco 分解，考试只有 40 分钟根本来不及完成，也正如颁奖典礼的‘遗憾的是分析没有满分’，作者表示这要是能满分就无敌了。”然而解决此题只需要修改平均值原理和梯度估计的证明，所以这题也根本不是网上所说的“钓鱼题”。事实上丘赛决赛口试是难在“40 分钟要大致解决三道难题”，对知识面的“广度”和“对重要定理证明方法/重要工具从思想层面上的把握”要求非常高，而并非从犄角旮旯翻出一些罕为人知的内容。该年口试难在同期题目还有泛函分析（H）考过两次（2016、2024）的知名结论（是 Grothendieck 证明的）</p>
<div class="center">
<p>“<span class="tex-math">L^2([0, 1])</span> 的闭子空间如果落在 <span class="tex-math">C([0, 1])</span> 里，则必是有限维的。”</p>
</div>
<p>当然这道题也有很多证法，大部分泛函书上给出的是利用闭图像定理证明，但实际上也有纯实变方法（几乎不依赖任何泛函分析）的证明。</p>
<p>在阅卷过程中，我改到本班有一位同学几乎做对了这道题，最终给了他 12 分（扣分扣在第一问），他也是今年两个班 245 位同学中唯一一位获得总评 100 分的。值得一提的是，他证明第二问的方法比下述证法一（我出考题时写的证法）要简单，因此在这里记录为证法二。本班除了一位同学附加题获得 12 分之外，另有 7 位同学获得 5–8 分不等，至少证得了一部分“本质进展”。另外，从赵老师班的梁儒彬助教那里我得知了 23 级李恩涵同学在决赛现场给出的用 Harnack 不等式的做法，在征求到他的同意后我把他的证明放到证法三予以展示，该方法也是非常巧妙。［总之科大同学应该相信自己的能力，不要轻易受他人言论影响，更不要畏难。］对能力较强的同学来说，在适度超前学习的过程中逐步拓宽知识面也是提升数学素养的一种途径，而参照丘赛大纲和往年题确实也是一种可取的方法（这也是当年我们在信息、资源相对缺乏情况下的学习方法之一），当然如果能在竞赛中获得奖项就更好了。</p>
<p><strong>证法一.</strong>(1) 先证明：<span class="tex-math">\Delta u \geqslant 0</span> 恒成立。固定 <span class="tex-math">\bm{x} \in \mathbb{R}^d</span>，定义 <span class="tex-math">u</span> 在点 <span class="tex-math">\bm{x}</span> 处的球面平均 <span class="tex-math">\varphi(r) := \fint_{\partial B(\bm{x}, r)} u(\bm{y})\,\mathrm{d}S_{\bm{y}}</span>。</p>
<p><strong>解法一：</strong>模仿调和函数平均值原理的证明可得 <span class="tex-math tex-display">\varphi'(r) = \fint_{\partial B(\bm{x}, r)} \frac{\partial u}{\partial N}(\bm{y})\,\mathrm{d}S_{\bm{y}} \xlongequal{\text{散度定理}} \frac{1}{d\alpha(d)r^{d-1}}\int_{B(\bm{x}, r)} \Delta u(\bm{y})\,\mathrm{d}\bm{y} = \frac{r}{d}\fint_{B(\bm{x}, r)} \Delta u(\bm{y})\,\mathrm{d}\bm{y}.</span> 又因为 <span class="tex-math">\Delta u</span> 是调和函数，所以据平均值原理得 <span class="tex-math">\varphi'(r) = \frac{r}{d}\fint_{B(\bm{x}, r)} \Delta u(\bm{y})\,\mathrm{d}\bm{y} = \frac{r}{d}\Delta u(\bm{x})</span>。</p>
<p>下面用反证法：假设存在点 <span class="tex-math">\bm{x}</span> 使得 <span class="tex-math">\Delta u(\bm{x}) &lt; 0</span>。此时在 <span class="tex-math">\varphi'(r) = \frac{r}{d}\Delta u(\bm{x})</span> 的两边对 <span class="tex-math">r</span> 积分可得 <span class="tex-math">\varphi(r) = \varphi(0) + \frac{r^2}{2d}\Delta u(\bm{x})</span>。注意到等式右边是二次项系数为负的二次函数，所以当 <span class="tex-math">r</span> 充分大时右边必定为负值。但左边 <span class="tex-math">\varphi(r)</span> 是 <span class="tex-math">u</span> 的球面平均，据条件 <span class="tex-math">u \geqslant 0</span> 知道 <span class="tex-math">\varphi \geqslant 0</span> 必定成立，矛盾。所以必有 <span class="tex-math">\Delta u \geqslant 0</span> 恒成立。</p>
<p><strong>解法二：</strong>模仿第六题第二问证明可得 <span class="tex-math">\varphi''(r) + \frac{d-1}{r}\varphi'(r) = \fint_{\partial B(\bm{x}, r)} \Delta u\,\mathrm{d}S = \Delta u(\bm{x})</span>。解该常微分方程同样可得 <span class="tex-math">\varphi(r) = \varphi(0) + \frac{r^2}{2d}\Delta u(\bm{x})</span>。后面同解法一。</p>
<p>(2) 欲证明 <span class="tex-math">u</span> 是次数不超过 <span class="tex-math">2</span> 的多项式，只要证明 <span class="tex-math">u</span> 的 <span class="tex-math">\geqslant 3</span> 阶偏导数皆为零即可。由 (1) 得知，<span class="tex-math">\Delta u</span> 是 <span class="tex-math">\mathbb{R}^d</span> 上的非负调和函数，所以必为常值（习题 4.2.8(2)），即存在常数 <span class="tex-math">C \in \mathbb{R}</span> 使得 <span class="tex-math">\Delta u = C</span> 在 <span class="tex-math">\mathbb{R}^d</span> 上恒成立。接下来令 <span class="tex-math">v = u - \frac{C}{2d}|\bm{x}|^2</span>，则 <span class="tex-math tex-display">v(\bm{x}) \geqslant -\frac{C}{2d}|\bm{x}|^2, \qquad \Delta v = 0.</span> 据梯度估计，任给一点 <span class="tex-math">\bm{x}_0 \in \mathbb{R}^d</span>，对正整数 <span class="tex-math">k \geqslant 3</span> 和阶数为 <span class="tex-math">k</span> 的多重指标 <span class="tex-math">\alpha</span>，我们有 <span class="tex-math tex-display">\begin{align*}
|\partial^{\alpha} v(\bm{x}_0)|
&amp;\leqslant \frac{C_k}{r^{d+k}}\int_{B(\bm{x}_0, r)} |v(\bm{x})|\,\mathrm{d}\bm{x} \leqslant \frac{C_k}{r^{d+k}}\left[\int_{B(\bm{x}_0, r)} |u(\bm{x})|\,\mathrm{d}\bm{x} + \frac{C}{2d}\int_{B(\bm{x}_0, r)} |\bm{x}|^2\,\mathrm{d}\bm{x}\right] \\
&amp;= \frac{C_k}{r^{d+k}}\left[\int_{B(\bm{x}_0, r)} u(\bm{x})\,\mathrm{d}\bm{x} + \frac{C}{2d}\int_{B(\bm{x}_0, r)} |\bm{x}|^2\,\mathrm{d}\bm{x}\right] \qquad\text{（这里用到 $u \geqslant 0$）} \\
&amp;= \frac{C_k}{r^{d+k}}\left[\int_{B(\bm{x}_0, r)} v(\bm{x})\,\mathrm{d}\bm{x} + \frac{C}{d}\int_{B(\bm{x}_0, r)} |\bm{x}|^2\,\mathrm{d}\bm{x}\right] \qquad\text{（这里用到 $u = v + \frac{C}{2d}|\bm{x}|^2$）}.
\end{align*}</span> 由于 <span class="tex-math">v</span> 是调和函数，据平均值原理得 <span class="tex-math">\int_{B(\bm{x}_0, r)} v(\bm{x})\,\mathrm{d}\bm{x} = \alpha(d)r^d v(\bm{x}_0)</span>。而上式最后一个积分可以直接估计：注意到 <span class="tex-math">B(\bm{x}_0, r) \subset B(\bm{0}, |\bm{x}_0| + r)</span>，因此有 <span class="tex-math tex-display">\int_{B(\bm{x}_0, r)} |\bm{x}|^2\,\mathrm{d}\bm{x} \leqslant \int_{B(\bm{0}, |\bm{x}_0| + r)} |\bm{x}|^2\,\mathrm{d}\bm{x} = \frac{d\alpha(d)}{d + 2}(|\bm{x}_0| + r)^{d+2}.</span> 将以上估计代入梯度估计就得到：对正整数 <span class="tex-math">k \geqslant 3</span> 和阶数为 <span class="tex-math">k</span> 的多重指标 <span class="tex-math">\alpha</span> 成立不等式 <span class="tex-math tex-display">|\partial^{\alpha} v(\bm{x}_0)| \leqslant C_k\left[r^{-k}\alpha(d)v(\bm{x}_0) + \frac{2d\alpha(d)}{d + 2}\cdot\frac{(|\bm{x}_0| + r)^{d+2}}{r^{d+k}}\right].</span> <span class="exam-errata">（勘误：第二项系数应为 <span class="tex-math">\frac{C}{d}\cdot\frac{d\alpha(d)}{d+2} = \frac{C\alpha(d)}{d+2}</span>，而非 <span class="tex-math">\frac{2d\alpha(d)}{d+2}</span>。）</span></p>
<p>令 <span class="tex-math">r \to \infty</span>，因为 <span class="tex-math">\bm{x}_0</span> 是已经固定的点，所以可以看出上式在 <span class="tex-math">k \geqslant 3</span> 时必将趋向于 <span class="tex-math">0</span>，这就证明了 <span class="tex-math">u</span> 的 <span class="tex-math">3</span> 阶及以上各阶偏导数皆为零。 <span class="tex-math">\square</span></p>
<p><strong>证法二（该方法 (2) 来自本班最高分同学的答卷）.</strong>(1) 同解法一。</p>
<p>(2) 由 (1) 得知，<span class="tex-math">\Delta u</span> 是 <span class="tex-math">\mathbb{R}^d</span> 上的非负调和函数，所以必为常值（习题 4.2.8(2)），即存在常数 <span class="tex-math">C \in \mathbb{R}</span> 使得 <span class="tex-math">\Delta u = C</span> 在 <span class="tex-math">\mathbb{R}^d</span> 上恒成立。又因为 <span class="tex-math">u</span> 是光滑函数，所以对该方程求导知 <span class="tex-math">u</span> 的任意阶偏导数皆为 <span class="tex-math">\mathbb{R}^d</span> 上的调和函数。接下来证明 <span class="tex-math">u</span> 的 <span class="tex-math">\geqslant 3</span> 阶偏导数皆为零即可。设 <span class="tex-math">1 \leqslant i, j, k \leqslant d,\ \bm{x}_0 \in \mathbb{R}^d,\ R &gt; 0</span>，对 <span class="tex-math">\partial_j\partial_k u</span> 用梯度估计得 <span class="tex-math tex-display">|\partial_{ijk}^3 u(\bm{x}_0)| \leqslant \frac{d}{R}\max_{\partial B(\bm{x}_0, R)} |\partial_{jk}^2 u(\bm{x}_0)| = \frac{d}{R}|\partial_{jk}^2 u(\bm{y}_0)|, \qquad \text{for some }\bm{y}_0 \in \partial B(\bm{x}_0, R).</span> <span class="exam-errata">（勘误：<span class="tex-math">\max</span> 内自变量应为边界点 <span class="tex-math">\bm{y} \in \partial B(\bm{x}_0, R)</span>，而非 <span class="tex-math">\bm{x}_0</span>。）</span></p>
<p>接下来继续对 <span class="tex-math">\partial_k u</span> 在 <span class="tex-math">\bm{y}_0</span> 处用梯度估计，再用平均值原理得：存在 <span class="tex-math">\bm{z}_0 \in \partial B(\bm{y}_0, R)</span> 使得 <span class="tex-math tex-display">|\partial_{ijk}^3 u(\bm{x}_0)| \leqslant \frac{d^2}{R^2}|\partial_k u(\bm{z}_0)| = \frac{d^2}{R^2}\left|\fint_{B(\bm{z}_0, R)} \partial_k u(\bm{z})\,\mathrm{d}\bm{z}\right|.</span> 分部积分可得 <span class="tex-math tex-display">\fint_{B(\bm{z}_0, R)} \partial_k u(\bm{z})\,\mathrm{d}\bm{z} = \frac{1}{\alpha(d)R^d}\int_{\partial B(\bm{z}_0, R)} u(\bm{z}) N_k(\bm{z})\,\mathrm{d}S_{\bm{z}} = \frac{d}{R}\fint_{\partial B(\bm{z}_0, R)} u(\bm{z}) N_k(\bm{z})\,\mathrm{d}S_{\bm{z}},</span> 进而 <span class="tex-math tex-display">|\partial_{ijk}^3 u(\bm{x}_0)| \leqslant \frac{d^3}{R^3}\left|\fint_{\partial B(\bm{z}_0, R)} u(\bm{z}) N_k(\bm{z})\,\mathrm{d}S_{\bm{z}}\right| \leqslant \frac{d^3}{R^3}\fint_{\partial B(\bm{z}_0, R)} |u(\bm{z})|\,\mathrm{d}S_{\bm{z}} \xlongequal{u \geqslant 0} \frac{d^3}{R^3}\fint_{\partial B(\bm{z}_0, R)} u(\bm{z})\,\mathrm{d}S_{\bm{z}}.</span> 而据 (1) 的证明过程知 <span class="tex-math">\fint_{\partial B(\bm{z}_0, R)} u(\bm{z})\,\mathrm{d}S_{\bm{z}} = u(\bm{z}_0) + \frac{C}{2d}R^2</span>，代入上式并令 <span class="tex-math">R \to \infty</span> 知，对任意的 <span class="tex-math">1 \leqslant i, j, k \leqslant d,\ \bm{x}_0 \in \mathbb{R}^d</span> 有 <span class="tex-math">\partial_{ijk}^3 u(\bm{x}_0) = 0</span>，这说明 <span class="tex-math">u</span> 的 <span class="tex-math">\geqslant 3</span> 阶偏导数皆为零，所以 <span class="tex-math">u</span> 是次数不超过 <span class="tex-math">2</span> 的多项式。 <span class="tex-math">\square</span> <span class="exam-errata">（勘误：此处 <span class="tex-math">\bm{z}_0</span> 依赖于 <span class="tex-math">R</span>，不能直接由 <span class="tex-math">R \to \infty</span> 推出 <span class="tex-math">R^{-3}u(\bm{z}_0) \to 0</span>；但因 <span class="tex-math">u \geqslant 0</span>，可在球面平均之前改用体平均并利用 <span class="tex-math">B(\bm{z}_0, R) \subset B(\bm{x}_0, 3R)</span> 放大积分域，从而得到仅依赖 <span class="tex-math">u(\bm{x}_0)</span> 与 <span class="tex-math">R</span> 的 <span class="tex-math">O(R^2)</span> 上界，再令 <span class="tex-math">R \to \infty</span> 即得严格结论。）</span></p>
<p><strong>证法三：用 Harnack 不等式（该解法来自去年的参赛选手李恩涵同学）.</strong>(1) 同解法一。</p>
<p>(2) 令 <span class="tex-math">v(\bm{x}) = u(\bm{x}) - \frac{C}{2d}|\bm{x}|^2</span>，则有 <span class="tex-math">\Delta v = 0</span> 恒成立，且 <span class="tex-math">v</span> 具有单侧二次函数下界 <span class="tex-math">v(\bm{x}) \geqslant -\frac{C}{2d}|\bm{x}|^2</span>。现在只需证明存在（充分大的）常数 <span class="tex-math">A &gt; 0</span> 使得 <span class="tex-math">v(\bm{x}) \leqslant A(1 + |\bm{x}|^2)</span>，就可结合单侧下界即可推出 <span class="tex-math">|v(\bm{x})| \leqslant A(1 + |\bm{x}|^2)</span>，进而据 Liouville 定理知 <span class="tex-math">v</span> 是次数不超过 <span class="tex-math">2</span> 的多项式。</p>
<p>构造函数 <span class="tex-math">f_r(\bm{x}) = v(r\bm{x}) + \frac{C}{d}r^2</span>，则<u>调和函数</u> <span class="tex-math">f_r(\bm{x}) &gt; 0</span> 对 <span class="tex-math">\bm{x} \in B(\bm{0}, 1),\ r &gt; 0</span> 恒成立。据 Harnack 不等式有 <span class="tex-math tex-display">\sup_{\bm{x} \in B(\bm{0}, \frac{1}{2})} f_r(\bm{x}) \leqslant C' f_r(\bm{0}) \leqslant C'\!\left(v(\bm{0}) + \frac{C}{d}r^2\right) \implies v(r\bm{x}) \leqslant C' v(\bm{0}) + \frac{C}{d}(C' - 1)r^2.</span> 今对任意给定的 <span class="tex-math">\bm{y} \in \mathbb{R}^d</span>，我们选取 <span class="tex-math">r = 2|\bm{y}|,\ \bm{x} = \frac{\bm{y}}{r}</span>，进而 <span class="tex-math">|\bm{x}| = \frac{1}{2}</span>。于是就有 <span class="tex-math tex-display">v(\bm{y}) \leqslant C' v(\bm{0}) + \frac{4C}{d}(C' - 1)|\bm{y}|^2 \leqslant C' v(\bm{0}) + \frac{4CC'}{d}|\bm{y}|^2,</span> 即为所求。 <span class="tex-math">\square</span></p>
<p><strong>失败的尝试：从径向解到球面平均.</strong>这个证法是我在印完试卷回办公室的路上想到的（因为想到第六题用了这个方法所以试了一下），后来算了一下，感觉这是一种失败的想法，因为球面平均关于半径的增长率并非函数本身的增长率，用球面平均代替径向解的方法是在 <span class="tex-math">r \to 0</span> 时好用，而非 <span class="tex-math">r \to \infty</span>。</p>
<p>我们采用第六题的思想，先计算径向有界解，然后再用球面平均替代径向解。设 <span class="tex-math">v = \Delta u</span>，则 <span class="tex-math">\Delta v = 0</span>。利用 Laplace 算子的径向部分表达式，我们可得两个常微分方程 <span class="tex-math tex-display">v''(r) + \frac{d - 1}{r}v'(r) = 0, \qquad u''(r) + \frac{d - 1}{r}u'(r) = v(r).</span> 首先可以直接算出 <span class="tex-math">v</span> 的表达式 <span class="tex-math">v(r) = \begin{cases} A\ln r + B &amp; d = 2 \\ Ar^{2-d} + B &amp; d \geqslant 3 \end{cases}</span>。然后将其代入 <span class="tex-math">u</span> 的方程，讨论如下情况</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">d = 2</span>。此时 <span class="tex-math">u</span> 满足的方程可化简为 <span class="tex-math">\frac{1}{r}(ru')' = A\ln r + B</span>，把 <span class="tex-math">r</span> 乘过去并积分得到 <span class="tex-math tex-display">u'(r) = \frac{A}{2}r\ln r + \left(\frac{B}{2} - \frac{A}{4}\right)r + \frac{C}{r} \implies u(r) = C_1 + C_2 r^2 + C_3\ln r + C_4 r^2\ln r.</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">d \geqslant 3</span>。此时 <span class="tex-math">u</span> 满足的方程可以化简为 <span class="tex-math">\frac{1}{r^{d-1}}(r^{d-1}u')' = \frac{A}{r^{d-2}} + B</span>，也即 <span class="tex-math">\frac{\,\mathrm{d}}{\,\mathrm{d}r}\bigl(r^{d-1}u'(r)\bigr) = Ar + Br^{d-1}</span>，积分得到 <span class="tex-math">r^{d-1}u'(r) = \frac{A}{2}r^2 + \frac{B}{d}r^d + C</span>，进而 <span class="tex-math tex-display">u'(r) = \frac{A}{2}r^{3-d} + \frac{B}{d}r + C r^{1-d}.</span> 所以此时需要进一步讨论 <span class="tex-math">3 - d = 0, -1, \leqslant -2</span> 三种情况，也就是 <span class="tex-math">d = 3, 4, \geqslant 5</span> 的情况：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">d = 3</span>，此时 <span class="tex-math">u(r) = C_1 + C_2 r^2 + \dfrac{C_3}{r} + C_4 r</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">d = 4</span>，此时 <span class="tex-math">u(r) = C_1 + C_2 r^2 + C_3\ln r + \dfrac{C_4}{r^2}</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">d \geqslant 5</span>，此时 <span class="tex-math">u(r) = C_1 + C_2 r^2 + C_3 r^{2-d} + C_4 r^{4-d}</span>。</p>
</dd>
</dl>
</dd>
</dl>
<p>由于我们考虑的是方程的古典径向解，因此我们不允许方程的解在原点（<span class="tex-math">r = 0</span>）爆破，因此我们必须删去 <span class="tex-math">r</span> 的负幂次和 <span class="tex-math">\ln r</span> 这样的项；又因为 <span class="tex-math">u</span> 非负，所以 <span class="tex-math">r</span> 的正奇数幂次也要删去。综上所述，无论维数 <span class="tex-math">d \geqslant 2</span> 到底是多少，满足条件的径向解只可能是 <span class="tex-math">u(r) = C_1 + C_2 r^2</span> 的形式。</p>
<p>对非径向的情况，我们固定 <span class="tex-math">\bm{x} \in \mathbb{R}^d</span>，定义 <span class="tex-math">u</span> 在点 <span class="tex-math">\bm{x}</span> 处的球面平均 <span class="tex-math">\varphi(r) := \fint_{\partial B(\bm{x}, r)} u(\bm{y})\,\mathrm{d}S_{\bm{y}}</span>。则 <span class="tex-math">\varphi(r) = C_1 + C_2 r^2</span>。（所以我们绕了这么大的弯子才得到一些初步结论）。请注意这并不足以推出 <span class="tex-math">u</span> 具有相同的阶（考虑反例 <span class="tex-math">u(x, y) = x^3 - 3xy^2</span>），我们仍然需要证明 <span class="tex-math">\int_{B(0, R)} u\,\mathrm{d}\bm{x} = \int_{B(0, R)} |u|\,\mathrm{d}\bm{x} \leqslant C R^{d+2}</span>，之后再用证法二中 (2) 的梯度估计。 <span class="tex-math">\square</span></p>
</div>
