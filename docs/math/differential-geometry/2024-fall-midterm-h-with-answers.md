---
title: "2024 年秋季学期微分几何（H）期中试卷及参考解答"
---

# 2024 年秋季学期微分几何（H）期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/differential-geometry/2024-fall-midterm-h) / [答案](/math/differential-geometry/2024-fall-midterm-h-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/pdf/2024-fall-midterm-h-with-answers.pdf) · [⬇️ 下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differential-geometry/pdf/2024-fall-midterm-h-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/latex/2024-fall-midterm-h/2024-fall-midterm-h.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2024-fall-midterm-h.pdf)

</div>

<div class="exam-body" v-pre>
<p><span> </span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（8 分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（4 分）设 <span class="tex-math">f : \mathbb{R}^3 \to \mathbb{R}</span>，<span class="tex-math">f(x, y, z) = \mathrm{e}^x \cos y</span>。设 <span class="tex-math">v_p</span> 为 <span class="tex-math">\mathbb{R}^3</span> 的一个切向量，其中 <span class="tex-math">v = (2, -1, 3)</span>，<span class="tex-math">p = (2, 0, -1)</span>。计算 <span class="tex-math">\mathrm{d}f(v_p)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\begin{aligned}[t]
  \mathrm{d}f(v_p)
  &amp;= \left.\frac{\mathrm{d}}{\mathrm{d}t}\right|_{t=0} f\bigl((2, 0, -1) + t(2, -1, 3)\bigr) \\
  &amp;= \left.\frac{\mathrm{d}}{\mathrm{d}t}\right|_{t=0} f(2 + 2t,\, -t,\, -1 + 3t) \\
  &amp;= \left.\frac{\mathrm{d}}{\mathrm{d}t}\right|_{t=0} \mathrm{e}^{2+2t}\cos(-t) \\
  &amp;= \left.\bigl(\mathrm{e}^{2+2t}\cdot 2\cos(-t) + \mathrm{e}^{2+2t}\sin t\bigr)\right|_{t=0} \\
  &amp;= 2\mathrm{e}^2.
\end{aligned}</span></p>
<p>（倒数第二行中 <span class="tex-math">+\mathrm{e}^{2+2t}\sin t</span> 原文如此，按求导应为 <span class="tex-math">-\mathrm{e}^{2+2t}\sin t</span>，在 <span class="tex-math">t=0</span> 处均取 <span class="tex-math">0</span>。）</p>
<p>（也可以用 <span class="tex-math">\mathrm{d}f(v_p) = \left(\dfrac{\partial f}{\partial x}\,\mathrm{d}x + \dfrac{\partial f}{\partial y}\,\mathrm{d}y + \dfrac{\partial f}{\partial z}\,\mathrm{d}z\right)(v_p)</span>。）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（4 分）设 <span class="tex-math">r, \theta, z</span> 为 <span class="tex-math">\mathbb{R}^3</span> 的圆柱坐标函数，也即：<span class="tex-math">z = r\cos\theta</span>（原文如此，应为 <span class="tex-math">x = r\cos\theta</span>），<span class="tex-math">y = r\sin\theta</span>，<span class="tex-math">z = z</span>。计算体积元 <span class="tex-math">\mathrm{d}x \wedge \mathrm{d}y \wedge \mathrm{d}z</span> 用 <span class="tex-math">r, \theta, z</span> 以及 <span class="tex-math">\mathrm{d}r, \mathrm{d}\theta, \mathrm{d}z</span> 的表达式。</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\begin{aligned}[t]
  \mathrm{d}x &amp;= \cos\theta\,\mathrm{d}r + (-r\sin\theta)\,\mathrm{d}\theta, \\
  \mathrm{d}y &amp;= \sin\theta\,\mathrm{d}r + r\cos\theta\,\mathrm{d}\theta, \\
  \mathrm{d}z &amp;= \mathrm{d}z.
\end{aligned}</span></p>
<p>因此 <span class="tex-math tex-display">\begin{align*}
  \mathrm{d}x \wedge \mathrm{d}y \wedge \mathrm{d}z
  &amp;= (\cos\theta\,\mathrm{d}r - r\sin\theta\,\mathrm{d}\theta) \wedge (\sin\theta\,\mathrm{d}r + r\cos\theta\,\mathrm{d}\theta) \wedge \mathrm{d}z \\
  &amp;= r\,\mathrm{d}r \wedge \mathrm{d}\theta \wedge \mathrm{d}z.
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（13 分） 考察空间正则曲线 <span class="tex-math">r : \mathbb{R}\to \mathbb{R}^3</span>，<span class="tex-math">r(s) = \left(\frac{4}{5}\cos s,\, 1 - \sin s,\, -\frac{3}{5}\cos s\right)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（4 分）证明 <span class="tex-math">s</span> 为弧长参数。</p>
<p><strong>【解答】</strong> <span class="tex-math">r'(s) = \left(-\dfrac{4}{5}\sin s,\, -\cos s,\, \dfrac{3}{5}\sin s\right)</span>，因此有 <span class="tex-math">|r'(s)| = 1</span>，故而 <span class="tex-math">s</span> 为弧长参数。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（4 分）求该曲线的主法向量 <span class="tex-math">n</span> 和副法向量 <span class="tex-math">b</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">r''(s) = \left(-\dfrac{4}{5}\cos s,\, \sin s,\, \dfrac{3}{5}\cos s\right)</span>。因为 <span class="tex-math">|r''(s)| = 1</span>，知主法向量 <span class="tex-math tex-display">n(s) = \left(-\frac{4}{5}\cos s,\, \sin s,\, \frac{3}{5}\cos s\right),</span> 从而副法向量 <span class="tex-math tex-display">b(s) = r'(s) \wedge n(s) = \left(-\frac{3}{5},\, 0,\, -\frac{4}{5}\right).</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（5 分）求该曲线的曲率和挠率，判断该曲线是何种曲线，并说明理由。</p>
<p><strong>【解答】</strong> 曲率 <span class="tex-math">\kappa(s) = |r''(s)| = 1</span>。因为 <span class="tex-math">\dfrac{\mathrm{d}}{\mathrm{d}s}b(s) = -\tau(s)n(s)</span>，而 <span class="tex-math">\dfrac{\mathrm{d}}{\mathrm{d}s}b(s) \equiv 0</span>，知 <span class="tex-math">\tau(s) \equiv 0</span>。</p>
<p>由空间曲线基本定理，知该曲线为单位圆曲线。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（23 分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（7 分）设 <span class="tex-math">\beta : \mathbb{R}\to \mathbb{R}^3</span> 为 <span class="tex-math">xy</span> 平面上单位圆周曲线的弧长参数化曲线。在每点 <span class="tex-math">\beta(s)</span> 处放一条与单位圆径向方向垂直，其切向与单位圆切向 <span class="tex-math">\beta'(s)</span> 成 <span class="tex-math">45^\circ</span> 夹角的直线 <span class="tex-math">\ell(s)</span> 所形成的直纹面记作 <span class="tex-math">M_1</span>。将每点 <span class="tex-math">\beta(s)</span> 处的直线 <span class="tex-math">\ell(s)</span> 替换成与其垂直并且与单位圆径向方向垂直的直线 <span class="tex-math">\widetilde{\ell}(x)</span> 所测直线族（原文如此，应为“直线 <span class="tex-math">\widetilde{\ell}(s)</span> 所成直线族”）形成的直纹面记作 <span class="tex-math">M_2</span>。试证明 <span class="tex-math">M_1</span> 和 <span class="tex-math">M_2</span> 作为 <span class="tex-math">\mathbb{R}^3</span> 的点集相等。</p>
<p><strong>【解答】</strong> 由题意，<span class="tex-math">M_1</span> 可表为 <span class="tex-math tex-display">\begin{align*}
  r(s, v)
  &amp;= \beta(s) + v\bigl(\beta'(s) + (0, 0, 1)\bigr) \\
  &amp;= (\cos s, \sin s, 0) + v(-\sin s, \cos s, 1) \\
  &amp;= (\cos s - v\sin s,\, \sin s + v\cos s,\, v).
\end{align*}</span> 此曲面作为点集为 <span class="tex-math">\{(x, y, z) \in \mathbb{R}^3 \mid x^2 + y^2 - z^2 = 1\}</span>。</p>
<p>同样地，<span class="tex-math">M_2</span> 可表为 <span class="tex-math tex-display">\begin{align*}
  \bar{r}(s, v)
  &amp;= \beta(s) + v\bigl(-\beta'(s) + (0, 0, 1)\bigr) \\
  &amp;= (\cos s + v\sin s,\, \sin s - v\cos s,\, v).
\end{align*}</span> 其点集仍为 <span class="tex-math">\{(x, y, z) \in \mathbb{R}^3 \mid x^2 + y^2 - z^2 = 1\}</span>。</p>
<p>因此，<span class="tex-math">M_1</span> 和 <span class="tex-math">M_2</span> 作为 <span class="tex-math">\mathbb{R}^3</span> 的点集相等。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（7 分）设 <span class="tex-math">M</span> 为曲线 <span class="tex-math">r : \mathbb{R}\to \mathbb{R}^3</span>，<span class="tex-math">r(t) = (g(t), h(t), 0)</span>，<span class="tex-math">h &gt; 0</span> 绕着 <span class="tex-math">x</span> 轴旋转所得的旋转面。设 <span class="tex-math">h'</span> 恒不为零，证明该曲线 <span class="tex-math">M</span>（原文如此，应为“该曲面 <span class="tex-math">M</span>”）总是可以正则参数化为如下形式： <span class="tex-math tex-display">r(u, v) = (f(u),\, u\cos v,\, u\sin v).</span></p>
<p><strong>【解答】</strong> 由题意，旋转面 <span class="tex-math">M</span> 可参数化为 <span class="tex-math tex-display">r(t, \theta) = \bigl(g(t),\, h(t)\cos\theta,\, h(t)\sin\theta\bigr).</span> 作参数变换 <span class="tex-math tex-display">\begin{cases}
    u = h(t), \\
    v = \theta.
  \end{cases}</span> 因为 <span class="tex-math tex-display">\begin{vmatrix}
    \dfrac{\partial u}{\partial t} &amp; \dfrac{\partial u}{\partial \theta} \\[10pt]
    \dfrac{\partial v}{\partial t} &amp; \dfrac{\partial v}{\partial \theta}
  \end{vmatrix}
  =
  \begin{vmatrix}
    h'(t) &amp; 0 \\
    0 &amp; 1
  \end{vmatrix}
  \ne 0,</span> 故为可容许参数变换。</p>
<p>又因 <span class="tex-math">h'(t)</span> 恒不为 <span class="tex-math">0</span>，可设 <span class="tex-math">h'(t) &gt; 0</span>，<span class="tex-math">\forall t</span>，即 <span class="tex-math">h</span> 单调，因此反函数 <span class="tex-math">h^{-1}</span> 存在，即 <span class="tex-math">t = h^{-1}(u)</span>。</p>
<p>定义函数 <span class="tex-math">f(u) := g(h^{-1}(u))</span>，则曲面被重新参数化为 <span class="tex-math tex-display">r(u, v) = (f(u),\, u\cos v,\, u\sin v).</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（9 分）求 (b) 中正则参数曲面 <span class="tex-math">r(u, v)</span> 的主曲率、Gauss 曲率和平均曲率。</p>
<p><strong>【解答】</strong> 计算其切向量如下 <span class="tex-math tex-display">\begin{align*}
  r_u &amp;= (f_u,\, \cos v,\, \sin v), \\
  r_v &amp;= (0,\, -u\sin v,\, u\cos v).
\end{align*}</span> 故而 <span class="tex-math">r_u \wedge r_v = (u,\, -u f_u\cos v,\, -u f_u\sin v)</span>。则其单位法向量 <span class="tex-math tex-display">n = \frac{r_u \wedge r_v}{|r_u \wedge r_v|}
    = \frac{u(1,\, -f_u\cos v,\, -f_u\sin v)}{\sqrt{u^2 f_u^2 + u^2}}
    = \frac{(1,\, -f_u\cos v,\, -f_u\sin v)}{\sqrt{f_u^2 + 1}}.</span> 由此可计算第一、第二基本形式如下 <span class="tex-math tex-display">\begin{align*}
  E &amp;= 1 + f_u^2, \quad F = 0, \quad G = u^2, \\
  L &amp;= \langle r_{uu}, n \rangle = \langle (f_{uu}, 0, 0), n \rangle = \frac{f_{uu}}{\sqrt{f_u^2 + 1}}, \\
  M &amp;= \langle r_{uv}, n \rangle = \langle (0, -\sin v, \cos v), n \rangle = 0, \\
  N &amp;= \langle r_{vv}, n \rangle = \langle (0, -u\cos v, -u\sin v), n \rangle = \frac{u f_u}{\sqrt{f_u^2 + 1}}.
\end{align*}</span> 则 Weingarten 变换 <span class="tex-math">\mathcal{W}</span> 满足 <span class="tex-math tex-display">\mathcal{W}\begin{pmatrix} r_u \\ r_v \end{pmatrix}
  = \begin{pmatrix} L &amp; M \\ M &amp; N \end{pmatrix}
    \begin{pmatrix} E &amp; F \\ F &amp; G \end{pmatrix}^{-1}
    \begin{pmatrix} r_u \\ r_v \end{pmatrix}
  = \begin{pmatrix} \dfrac{L}{E} &amp; 0 \\[8pt] 0 &amp; \dfrac{N}{G} \end{pmatrix}
    \begin{pmatrix} r_u \\ r_v \end{pmatrix}.</span> 故主曲率 <span class="tex-math tex-display">k_1 = \frac{L}{E} = \frac{f_{uu}}{(1 + f_u^2)^{3/2}}, \qquad
  k_2 = \frac{N}{G} = \frac{f_u}{u\sqrt{f_u^2 + 1}}.</span> 高斯曲率 <span class="tex-math tex-display">K = \frac{f_u f_{uu}}{u(1 + f_u^2)^2}, \qquad
  H = \frac{1}{2}\left[\frac{f_{uu}}{(1 + f_u^2)^{3/2}} + \frac{f_u}{u\sqrt{f_u^2 + 1}}\right].</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15 分） 设 <span class="tex-math">r = r(s)</span> 是一条弧长参数空间曲线，其曲率 <span class="tex-math">\kappa &gt; 0</span>，挠率 <span class="tex-math">\tau \ne 0</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（7 分）设曲线 <span class="tex-math">r</span> 落在以 <span class="tex-math">c \in \mathbb{R}^3</span> 为心，<span class="tex-math">R</span> 为半径的球面上，证明： <span class="tex-math tex-display">r - c = -\rho\vec{n} - \rho'\sigma\vec{b},</span> 其中 <span class="tex-math">\vec{n}</span> 和 <span class="tex-math">\vec{b}</span> 分别为其主法向量和副法向量，<span class="tex-math">\rho = \frac{1}{n}</span>，<span class="tex-math">\sigma = \frac{1}{r}</span>（原文如此，应为 <span class="tex-math">\rho = \frac{1}{\kappa}</span>，<span class="tex-math">\sigma = \frac{1}{\tau}</span>）。</p>
<p><strong>【解答】</strong> 证明：<span class="tex-math">r - c</span> 为 <span class="tex-math">\mathbb{R}^3</span> 中向量，必存在函数 <span class="tex-math">x(s), y(s), z(s)</span> 使 <span class="tex-math tex-display">r(s) - c = x(s)t(s) + y(s)n(s) + z(s)b(s),</span> 其中 <span class="tex-math">\{r;\, t, n, b\}</span> 为曲线的 Frenet 标架。</p>
<p>首先 <span class="tex-math">r(s) - c</span> 为球面的径向，与 <span class="tex-math">t(s)</span> 垂直（即 <span class="tex-math">\langle r(s) - c, r(s) - c \rangle \equiv \text{Const} \Rightarrow \langle r(s) - c, t(s) \rangle = 0</span>），故 <span class="tex-math">x(s) \equiv 0</span>，即 <span class="tex-math tex-display">\begin{equation*}
  r(s) - c = y(s)n(s) + z(s)b(s). \tag*{$\langle 1\rangle$}
\end{equation*}</span> <span class="tex-math">\langle 1\rangle</span> 式两边求导得 <span class="tex-math tex-display">t(s) = y'(s)n(s) + y(s)n'(s) + z'(s)b(s) + z(s)b'(s).</span> 由 Frenet 标架运动方程知 <span class="tex-math tex-display">t(s) = y'(s)n(s) + y(s)\bigl(-\kappa(s)t(s) + \tau(s)b(s)\bigr) + z'(s)b(s) + z(s)\bigl(-\tau(s)n(s)\bigr).</span> 故有 <span class="tex-math tex-display">-y(s)\kappa(s) \equiv 1, \qquad y'(s) - \tau(s)z(s) \equiv 0, \qquad y(s)\tau(s) + z'(s) \equiv 0.</span> 这意味着 <span class="tex-math tex-display">\begin{align*}
  y(s) &amp;= -\frac{1}{\kappa(s)} = -\rho(s), \\
  z(s) &amp;= \frac{y'(s)}{\tau(s)} = -\rho'(s)\sigma(s).
\end{align*}</span> 即 <span class="tex-math">r - c = -\rho n - \rho'\sigma b</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">\rho^2 + (\rho'\sigma)^2</span> 为常值函数，<span class="tex-math">\rho' \ne 0</span>。证明：<span class="tex-math">r</span> 必落在某一个球面上。</p>
<p><strong>【解答】</strong> 由 (a) 提示，我们只需证 <span class="tex-math">r + \rho n + \rho'\sigma b</span> 为常向量。 <span class="tex-math tex-display">\begin{align*}
  \frac{\mathrm{d}}{\mathrm{d}s}(r + \rho n + \rho'\sigma b)
  &amp;= t(s) + \rho' n + \rho n' + (\rho'\sigma)' b + \rho'\sigma b' \\
  &amp;= t(s) + \rho' n + \rho(-\kappa t + \tau b) + (\rho'\sigma)' b + \rho'\sigma(-\tau n) \\
  &amp;= (1 - \rho\kappa)t + (\rho' - \rho'\sigma\tau)n + \bigl(\rho\tau + (\rho'\sigma)'\bigr)b. \tag*{$\langle 2\rangle$}
\end{align*}</span> 易见 <span class="tex-math">1 - \rho\kappa \equiv 0</span>，<span class="tex-math">1 - \sigma\tau \equiv 0</span>。</p>
<p>注意到 <span class="tex-math">\rho^2 + (\rho'\sigma)^2 \equiv \text{常数}</span>，求导得 <span class="tex-math">2\rho\rho' + 2(\rho'\sigma)(\rho'\sigma)' \equiv 0</span>。回忆 <span class="tex-math">\rho' \ne 0</span>，则 <span class="tex-math tex-display">(\rho'\sigma)' = -\frac{2\rho\rho'}{2\rho'\sigma} = -\frac{\rho}{\sigma} = -\rho\tau.</span> 故而 <span class="tex-math">\rho\tau + (\rho'\sigma)' \equiv 0</span>。</p>
<p>代入 <span class="tex-math">\langle 2\rangle</span> 式得 <span class="tex-math">\dfrac{\mathrm{d}}{\mathrm{d}s}(r + \rho n + \rho'\sigma b) \equiv 0</span>，即 <span class="tex-math">r + \rho n + \rho'\sigma b \equiv c</span> 为常向量。故而 <span class="tex-math">r - c = -\rho n - \rho'\sigma b</span> 模长 <span class="tex-math">\rho^2 + (\rho'\sigma)^2</span> 为常数（原文如此，严格而言为模长的平方）。即 <span class="tex-math">r</span> 落在一个球面上。 <span class="tex-math">\square</span></p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（16 分） 设 <span class="tex-math">M : r = r(u, v)</span>，<span class="tex-math">(u, v) \in D \subseteq \mathbb{R}^2</span> 为 <span class="tex-math">\mathbb{R}^3</span> 中的正则曲面片。设其第一、第二基本形式为 <span class="tex-math tex-display">\begin{align*}
  \mathrm{I} &amp;= E\,\mathrm{d}u \otimes \,\mathrm{d}u + F(\mathrm{d}u \otimes \,\mathrm{d}v + \mathrm{d}v \otimes \,\mathrm{d}u) + G\,\mathrm{d}v \otimes \,\mathrm{d}v, \\
  \mathrm{II} &amp;= L\,\mathrm{d}u \otimes \,\mathrm{d}u + M(\mathrm{d}u \otimes \,\mathrm{d}v + \mathrm{d}v \otimes \,\mathrm{d}u) + N\,\mathrm{d}v \otimes \,\mathrm{d}v,
\end{align*}</span> 其 Gauss 曲率为 <span class="tex-math">H</span>，平均曲率为 <span class="tex-math">K</span>（原文如此，按通常记号及下式应为“Gauss 曲率为 <span class="tex-math">K</span>，平均曲率为 <span class="tex-math">H</span>”）。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（7 分）记 <span class="tex-math">\mathcal{W}</span> 为其 Weingarten 变换。证明下式对任意 <span class="tex-math">v, w \in T_pM</span>，<span class="tex-math">\forall p \in M</span> 成立： <span class="tex-math tex-display">\langle \mathcal{W}^2(v), w \rangle - 2H\mathrm{II}(v, w) + K\mathrm{I}(v, w) = 0.</span></p>
<p><strong>【解答】</strong> 因 Weingarten 变换的特征值为两个主曲率 <span class="tex-math">k_1, k_2</span>，故其特征多项式为 <span class="tex-math tex-display">\begin{align*}
  (x - k_1)(x - k_2)
  &amp;= x^2 - (k_1 + k_2)x + k_1 k_2 \\
  &amp;= x^2 - 2Hx + K.
\end{align*}</span> 因此有 <span class="tex-math">\mathcal{W}^2 - 2H\mathcal{W} + K\,\mathrm{Id} = 0</span>。</p>
<p>对 <span class="tex-math">v, w \in T_pM</span>，则有 <span class="tex-math">\langle \mathcal{W}^2(v) - 2H\mathcal{W}(v) + Kv,\, w \rangle = 0</span>，此即 <span class="tex-math tex-display">\langle \mathcal{W}^2(v), w \rangle - 2H\mathrm{II}(v, w) + K\mathrm{I}(v, w) = 0.</span> （亦可通过表 <span class="tex-math">v, w</span> 为主方向组合直接验证。）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（9 分）记 <span class="tex-math">v = v_1 r_u + v_2 r_v</span> 为曲面的一个非零切向量。证明 <span class="tex-math">v</span> 为主方向，当且仅当 <span class="tex-math tex-display">\det\begin{pmatrix}
    v_2^2 &amp; -v_1 v_2 &amp; v_1^2 \\
    E &amp; F &amp; G \\
    L &amp; M &amp; N
  \end{pmatrix} = 0.</span></p>
<p><strong>【解答】</strong> <span class="tex-math">v = v_1 r_u + v_2 r_v</span> 为主方向，当且仅当 <span class="tex-math">\mathcal{W}(v) \parallel v</span>。而 <span class="tex-math tex-display">\begin{align*}
  \mathcal{W}(v)
  &amp;= (v_1\;\; v_2)\,\mathcal{W}\begin{pmatrix} r_u \\ r_v \end{pmatrix} \\
  &amp;= (v_1\;\; v_2)\begin{pmatrix} L &amp; M \\ M &amp; N \end{pmatrix}\begin{pmatrix} E &amp; F \\ F &amp; G \end{pmatrix}^{-1}\begin{pmatrix} r_u \\ r_v \end{pmatrix} \\
  &amp;= (v_1\;\; v_2)\frac{1}{EG - F^2}\begin{pmatrix} LG - MF &amp; -LF + ME \\ MG - NF &amp; -MF + NE \end{pmatrix}\begin{pmatrix} r_u \\ r_v \end{pmatrix} \\
  &amp;= \frac{1}{EG - F^2}\Bigl(v_1(LG - MF) + v_2(MG - NF), \\
  &amp;\qquad\qquad\qquad v_1(-LF + ME) + v_2(-MF + NE)\Bigr)\begin{pmatrix} r_u \\ r_v \end{pmatrix}.
\end{align*}</span> <span class="tex-math tex-display">\mathcal{W}(v) \parallel v \;\Rightarrow\; \bigl[v_1(LG - MF) + v_2(MG - NF)\bigr]v_2 = v_1\bigl[v_1(-LF + ME) + v_2(-MF + NE)\bigr],</span> 即： <span class="tex-math tex-display">v_1^2(ME - LF) + v_1 v_2(EN - LG) + v_2^2(NF - MG) = 0,</span> 即 <span class="tex-math tex-display">\begin{vmatrix}
    v_2^2 &amp; -v_1 v_2 &amp; v_1^2 \\
    E &amp; F &amp; G \\
    L &amp; M &amp; N
  \end{vmatrix} = 0.</span></p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（25 分） 设 <span class="tex-math">M : r = r(u, v)</span>，<span class="tex-math">(r, v) \in D \subseteq \mathbb{R}^2</span>（原文如此，应为 <span class="tex-math">(u, v) \in D</span>）为 <span class="tex-math">\mathbb{R}^3</span> 中没有脐点的正则曲面片。其第一、第二基本形式如上题所记。设其参数化为正交曲率线网，且 <span class="tex-math">v</span>-线的主曲率恒为 <span class="tex-math">0</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（5 分）证明：光滑向量值函数 <span class="tex-math">t \mapsto v(t) \in \mathbb{R}^2</span> 方向不变，当且仅当 <span class="tex-math">v(t) \wedge v'(t) = 0</span>。</p>
<p><strong>【解答】</strong> 作业题。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（5 分）计算 Christoffel 符号 <span class="tex-math">\Gamma_{22}^1</span> 用函数 <span class="tex-math">E, F, G</span> 及其偏导数的表达式。（注意指标定义方式为 <span class="tex-math">u^1 = u,\, u^2 = v</span>。）</p>
<p><strong>【解答】</strong> 因参数化为正交曲率线网，则 <span class="tex-math">F = M = 0</span>。由定义 <span class="tex-math tex-display">\begin{align*}
  \Gamma_{22}^1
  &amp;= \frac{1}{2}g^{1\alpha}(g_{\alpha 2, 2} + g_{2\alpha, 2} - g_{22, \alpha}) \\
  &amp;= \frac{1}{2}g^{11}(2g_{12, 2} - g_{22, 1}) + \frac{1}{2}g^{12}(g_{22, 2}).
\end{align*}</span> 因 <span class="tex-math">\begin{pmatrix} E &amp; 0 \\ 0 &amp; G \end{pmatrix}^{-1} = \begin{pmatrix} \frac{1}{E} &amp; 0 \\ 0 &amp; \frac{1}{G} \end{pmatrix}</span>，知 <span class="tex-math">g^{11} = \dfrac{1}{E}</span>，<span class="tex-math">g^{12} = 0</span>，故 <span class="tex-math tex-display">\Gamma_{22}^1 = \frac{1}{2}\frac{1}{E}(0 - G_u) = -\frac{G_u}{2E}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（5 分）证明：<span class="tex-math">r_{vv} \wedge r_v = \Gamma_{22}^1 r_u \wedge r_v</span>。</p>
<p><strong>【解答】</strong> 由自然标架运动方程知 <span class="tex-math tex-display">r_{vv} = \Gamma_{22}^\alpha r_\alpha + b_{22} n = \Gamma_{22}^1 r_1 + \Gamma_{22}^2 r_2 + b_{22} n,</span> 故 <span class="tex-math">r_{vv} \wedge r_v = \Gamma_{22}^1 r_u \wedge r_v</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>（10 分）证明：<span class="tex-math">M</span> 是直纹面。</p>
<p><strong>【解答】</strong> 我们证明 <span class="tex-math">\Gamma_{22}^1 = 0</span>，只需 <span class="tex-math">G_u = 0</span>。</p>
<p>由 Codazzi 方程 <span class="tex-math tex-display">\begin{equation*}
  N_u = H G_u. \tag*{$\langle 3\rangle$}
\end{equation*}</span> 由于 <span class="tex-math">F = M = 0</span>，知 <span class="tex-math">r_u, r_v</span> 均为主方向，其相应主曲率为 <span class="tex-math">k_1 = \dfrac{L}{E}</span>，<span class="tex-math">k_2 = \dfrac{N}{G}</span>。由题设 <span class="tex-math">\dfrac{N}{G} \equiv 0</span>，因 <span class="tex-math">G \ne 0</span> 知 <span class="tex-math">N \equiv 0</span>。</p>
<p>代入 Codazzi 方程 <span class="tex-math">\langle 3\rangle</span> 有 <span class="tex-math">H G_u \equiv 0</span>。</p>
<p>又因 <span class="tex-math">H = \dfrac{1}{2}\left(\dfrac{L}{E} + \dfrac{N}{G}\right) = \dfrac{1}{2}\dfrac{L}{E}</span>，及曲面无脐点之假设有 <span class="tex-math">H \ne 0</span>。这说明 <span class="tex-math">G_u \equiv 0</span>。故而 <span class="tex-math">\Gamma_{22}^1 = 0</span>，即 <span class="tex-math">r_{vv} \wedge r_v = 0</span>。</p>
<p>由 (a) 知 <span class="tex-math">r_v</span> 方向不变，故 <span class="tex-math">v</span>-线为直线，<span class="tex-math">M</span> 为直纹面。</p>
</dd>
</dl>
</dd>
</dl>
</div>
