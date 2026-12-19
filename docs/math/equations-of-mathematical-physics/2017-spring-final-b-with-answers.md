---
title: "2017 年春季学期数学物理方程（B）期末试卷及参考解答"
---

# 2017 年春季学期数学物理方程（B）期末试卷及参考解答

<div class="exam-links">

[试题](/math/equations-of-mathematical-physics/2017-spring-final-b) / [答案](/math/equations-of-mathematical-physics/2017-spring-final-b-answers) / **试题+答案** · [下载 PDF（111 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2017-spring-final-b-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2017-spring-final-b/2017-spring-final-b.tex)

</div>

## 一、（10 分）

<div class="exam-body" v-pre>
<p>求方程 <span class="tex-math">u_x + y u_{xy} = 0</span> 的一般解。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">v(x,y) = u_x</span>，则 <span class="tex-math">v + y v_y = 0</span>，解之得 <span class="tex-math">v = \dfrac{c_1(x)}{y}</span>。（5分）</p>
<p>故 <span class="tex-math tex-display">u = \int v\,dx = \frac{f(x)}{y} + g(y),</span> 其中 <span class="tex-math">f, g</span> 为任意可微函数。原方程的通解为 <span class="tex-math">u(x,y) = \dfrac{f(x)}{y} + g(y)</span>。（10分）</p>
</div>

## 二、（10 分）

<div class="exam-body" v-pre>
<p>求解一维半无界弦的自由振动问题： <span class="tex-math tex-display">\begin{cases}
u_{tt} = 9u_{xx},\ (t &gt; 0,\ 0 &lt; x &lt; +\infty),\\[4pt]
u|_{x=0} = 0,\\[4pt]
u|_{t=0} = x,\ u_t|_{t=0} = 2\sin x.
\end{cases}</span></p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">u|_{t=0} = x</span>，<span class="tex-math">u_t|_{t=0} = 2\sin x</span> 在 <span class="tex-math">(-\infty,\infty)</span> 上为奇函数，故定解问题 <span class="tex-math tex-display">\begin{cases}
v_{tt} = 9v_{xx}\ (t &gt; 0,\ -\infty &lt; x &lt; \infty),\\
v|_{t=0} = x,\ v_t|_{t=0} = 2\sin x
\end{cases}</span> 的解在 <span class="tex-math">x &gt; 0</span> 上的限制即为原定解问题的解。（5分）</p>
<p>由 d’Alembert 公式知 <span class="tex-math tex-display">v(t,x) = \frac{1}{2}\big((x+3t) + (x-3t)\big) + \frac{1}{2\cdot 3}\int_{x-3t}^{x+3t} 2\sin\xi\,d\xi = x + \frac{2}{3}\sin x\,\sin 3t. \tag*{（8分）}</span> 故原问题的解为 <span class="tex-math">u(t,x) = x + \frac{2}{3}\sin x\cdot\sin 3t\ (t &gt; 0,\ x &gt; 0)</span>。（10分）</p>
</div>

## 三、（20 分）

<div class="exam-body" v-pre>
<p>考察一维有界限振动问题： <span class="tex-math tex-display">\begin{cases}
u_{tt} = u_{xx} + f(t,x),\ (t &gt; 0,\ 0 &lt; x &lt; \pi),\\[4pt]
u|_{x=0} = 0,\ u_x|_{x=\pi} = 0,\\[4pt]
u|_{t=0} = \sin\frac{3}{2}x,\ u_t|_{t=0} = \sin\frac{x}{2}.
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>当 <span class="tex-math">f(t,x) = 0</span> 时，求出上述定解问题的解 <span class="tex-math">u_1(x)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>当 <span class="tex-math">f(t,x) = \sin\frac{x}{2}\sin\omega t</span>，<span class="tex-math">(\omega \neq k + \frac{1}{2},\ k \in \mathbb{N})</span> 时，求出上述定解问题的解 <span class="tex-math">u_2(t,x)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>指出定解问题中方程非齐次项 <span class="tex-math">f(t,x)</span>，边界条件和初始条件的物理意义。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. 用分离变量法，设 <span class="tex-math">u(t,x) = T(t)X(x)</span>，可得 <span class="tex-math tex-display">\frac{T''(t)}{T} = \frac{X''(x)}{X} = -\lambda.</span> 代入齐次边界条件得固有值问题 <span class="tex-math tex-display">\begin{cases}
X'' + \lambda X = 0\quad (0 &lt; x &lt; \pi),\\
X(0) = 0,\ X'(\pi) = 0
\end{cases}
\qquad\text{和}\ T'' + \lambda T = 0. \tag*{（4分）}</span> 由 Sturm-Liouville 定理知有可数个非负固有值 <span class="tex-math">\lambda_n = \omega_n^2</span>。代入解得 <span class="tex-math">\omega_n = n - \frac{1}{2}</span>。相应的固有值和固有函数为 <span class="tex-math">\lambda_n = (n - \frac{1}{2})^2</span>，<span class="tex-math">X_n = \sin(n - \frac{1}{2})x</span>。（6分）</p>
<p>同时 <span class="tex-math">T_n(t) = A_n\cos(n - \frac{1}{2})t + B_n\sin(n - \frac{1}{2})t</span>。故 <span class="tex-math tex-display">u(t,x) = \sum_{n=1}^{\infty}\Big(A_n\cos(n - \tfrac{1}{2})t + B_n\sin(n - \tfrac{1}{2})t\Big)\sin(n - \tfrac{1}{2})x. \tag*{（8分）}</span> 代入初始条件得 <span class="tex-math tex-display">\begin{cases}
\displaystyle\sum_{n=1}^{\infty} A_n\sin(n - \tfrac{1}{2})x = \sin\tfrac{3}{2}x,\\
\displaystyle\sum_{n=1}^{\infty} B_n(n - \tfrac{1}{2})\sin(n - \tfrac{1}{2})x = \sin\tfrac{1}{2}x.
\end{cases}</span> 观察易知 <span class="tex-math tex-display">A_n = \begin{cases} 1, &amp; n = 2,\\ 0, &amp; \text{else},\end{cases}\qquad
B_n = \begin{cases} 2, &amp; n = 1,\\ 0, &amp; \text{else}.\end{cases} \tag*{（10分）}</span> 代入系数知齐次定解问题的解为 <span class="tex-math tex-display">u(t,x) = 2\sin\frac{t}{2}\cdot\sin\frac{x}{2} + \cos\frac{3}{2}t\cdot\sin\frac{3}{2}x. \tag*{（12分）}</span></p>
<p>2. 当 <span class="tex-math">f(t,x) = \sin\omega t\cdot\sin\frac{x}{2}</span> 时，由叠加原理，定解问题的解 <span class="tex-math">u(t,x)</span> 可以拆成 <span class="tex-math">u = v + w</span>。其中 <span class="tex-math">v(t,x)</span>，<span class="tex-math">w(t,x)</span> 分别是下述定解问题的解： <span class="tex-math tex-display">\text{(1).}\ \begin{cases}
v_{tt} = v_{xx}\quad (t &gt; 0,\ 0 &lt; x &lt; \pi),\\
v|_{x=0},\quad v_x|_{x=\pi} = 0,\\
v|_{t=0} = \sin\frac{3}{2}x,\quad v_t|_{t=0} = \sin\frac{x}{2},
\end{cases}</span> <span class="exam-errata">（勘误：边界条件原文漏写 <span class="tex-math">v|_{x=0}=0</span> 中的 <span class="tex-math">=0</span>）</span> <span class="tex-math tex-display">\text{(2).}\ \begin{cases}
w_{tt} = w_{xx} + \sin\omega t\cdot\sin\frac{x}{2}\quad (t &gt; 0,\ 0 &lt; x &lt; \pi),\\
w|_{x=0},\quad w_x|_{x=\pi} = 0,\\
w|_{t=0} = 0,\quad w_t|_{t=0} = 0.
\end{cases}</span> <span class="exam-errata">（勘误：边界条件原文漏写 <span class="tex-math">w|_{x=0}=0</span> 中的 <span class="tex-math">=0</span>）</span>（15分）</p>
<p><span class="tex-math">v</span> 的解已由第 1 题给出。设 <span class="tex-math">w(t,x) = \sum\limits_{n=1}^{\infty} S_n(t)\sin(n - \frac{1}{2})x</span>，代入 (2) 得 <span class="tex-math tex-display">\begin{cases}
S_n'' = -(n - \frac{1}{2})^2 S_n + F_n(t),\\
S_n(0) = 0,\ S_n'(0) = 0
\end{cases},\quad\text{其中 } F_n(t) = \begin{cases}\sin wt, &amp; n = 1,\\ 0, &amp; \text{else}.\end{cases}</span> <span class="exam-errata">（勘误：上式中的 <span class="tex-math">w</span> 应为 <span class="tex-math">\omega</span>）</span> 解之得 <span class="tex-math">S_1 = \dfrac{2\omega\sin\frac{t}{2} - \sin\omega t}{\omega^2 - \frac{1}{4}}</span>，<span class="tex-math">S_n = 0\ (n &gt; 1)</span>。故 <span class="tex-math tex-display">w(t,x) = \frac{2\omega\sin\frac{t}{2} - \sin\omega t}{\omega^2 - \frac{1}{4}}\cdot\sin\frac{x}{2}.</span> 进而，当 <span class="tex-math">f(t,x) = \sin\omega t\cdot\sin\frac{x}{2}</span> 时，原定解问题的解为： <span class="tex-math tex-display">u(t,x) = 2\sin\frac{t}{2}\cdot\sin\frac{x}{2} + \cos\frac{3}{2}t\cdot\sin\frac{3}{2}x + \frac{2\omega\sin\dfrac{t}{2} - \sin\omega t}{\omega^2 - \dfrac{1}{4}}\cdot\sin\frac{x}{2}. \tag*{（18分）}</span></p>
<p>3. 方程非齐次项 <span class="tex-math">f(t,x)</span> 为弦受迫振动中的外力密度函数（的 <span class="tex-math">\rho</span> 倍）；齐次边界条件的物理意义是弦振动过程中弦的左端点固定、右端点在竖直方向自由滑动；初始条件的物理意义是弦的初始位移和初始速度。（20分）</p>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<p>求解定解问题： <span class="tex-math tex-display">\begin{cases}
\dfrac{\partial u}{\partial t} = \dfrac{1}{x}\dfrac{\partial}{\partial x}\Big(x\dfrac{\partial u}{\partial x}\Big) + u,\ (t &gt; 0,\ 0 &lt; x &lt; 1),\\[8pt]
u|_{x=0}\ \text{有界},\ u_x|_{x=1} = 0,\\[4pt]
u|_{t=0} = \varphi(x).
\end{cases}</span></p>
<p><strong>【解答】</strong> 设 <span class="tex-math">u = X(x)T(t)</span>，代入得 <span class="tex-math">\dfrac{T'}{T} - 1 = \dfrac{X'' + \frac{1}{x}X'}{X} = -\lambda</span>。代入齐次边界条件得固有值问题 <span class="tex-math tex-display">\begin{cases}
x^2X'' + xX' + \lambda x^2X = 0\quad (0 &lt; x &lt; \pi),\\
X(0)\ \text{有界},\ X'(1) = 0,
\end{cases}</span> 和 <span class="tex-math">T' = (1 - \lambda)T</span>。<span class="exam-errata">（勘误：固有值问题中区间原文作 <span class="tex-math">0&lt;x&lt;\pi</span>，据 <span class="tex-math">X'(1)=0</span> 应为 <span class="tex-math">0&lt;x&lt;1</span>）</span>（5分）</p>
<p><span class="tex-math">X(x)</span> 的有界解为 <span class="tex-math">X(x) = J_0(\omega x)</span>。固有值为 <span class="tex-math">0,\ \omega_1^2,\ \omega_2^2,\ \cdots,\ \omega_n^2,\ \cdots</span>，（<span class="tex-math">\omega_n</span> 为 <span class="tex-math">J_1(x) = 0</span> 正根），固有函数为 <span class="tex-math">1,\ J_0(\omega_1x),\ J_0(\omega_2x),\ \cdots,\ J_0(\omega_nx)\ \cdots</span>。代入解得 <span class="tex-math">T(t) = \mathrm{e}^{(1 - \omega_n^2)t}</span>，因此，级数解 <span class="tex-math tex-display">u(t,x) = c_0\mathrm{e}^t + \sum_{n=1}^{+\infty} C_nJ_0(\omega_nx)\mathrm{e}^{(1 - \omega_n^2)t} \qquad (*) \tag*{（10分）}</span> 当 <span class="tex-math">t = 0</span> 时，<span class="tex-math">\varphi(x) = c_0 + \sum\limits_{n=1}^{+\infty} C_nJ_0(\omega_nx)</span>，其中 <span class="tex-math tex-display">c_0 = 2\int_0^1 \varphi(x)x\,dx,\quad c_n = \frac{2}{J_0^2(\omega_n)}\int_0^1 \varphi(x)xJ_0(\omega_nx)\,dx,\quad n = 1, 2, \cdots,</span> 代入 <span class="tex-math">(*)</span> 即得解。（15分）</p>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>求解如下泊松方程的边值问题： <span class="tex-math tex-display">\begin{cases}
u_{xx} + u_{yy} + u_{zz} = z,\ (x^2 + y^2 + z^2 &lt; 1),\\[4pt]
u|_{x^2 + y^2 + z^2 = 1} = 0.
\end{cases}</span></p>
<p><strong>【解答】</strong> 观察得方程特解为 <span class="tex-math">\dfrac{1}{6}z^3</span>。（3分）</p>
<p>设 <span class="tex-math">w = u - \dfrac{1}{6}z^3</span>，在球坐标系下定解问题变为 <span class="tex-math tex-display">\begin{cases}
\Delta_3 w = 0,\quad (r &lt; 1)\\
w|_{r=1} = -\dfrac{1}{6}\cos^3\theta.
\end{cases} \tag*{（5分）}</span> 球内轴对称问题的级数解为 <span class="tex-math">w = \sum\limits_{n=0}^{+\infty} C_nr^nP_n(\cos\theta)</span>。（8分）</p>
<p>当 <span class="tex-math">r = 1</span> 时，<span class="tex-math">-\dfrac{1}{6}\cos^3\theta = \sum\limits_{n=0}^{+\infty} C_nP_n(\cos\theta)</span>。（10分）</p>
<p>可得 <span class="tex-math">C_1 = -\dfrac{1}{10}</span>，<span class="tex-math">C_3 = -\dfrac{1}{15}</span>，其它皆为 <span class="tex-math">0</span>。（13分） <span class="tex-math tex-display">u = w - \frac{1}{6}z^3 = -\frac{1}{10}z + \frac{1}{10}z(x^2 + y^2 + z^2). \tag*{（15分）}</span> <span class="exam-errata">（勘误：原文作 <span class="tex-math">w-\frac{1}{6}z^3</span>，核对后应为 <span class="tex-math">w+\frac{1}{6}z^3</span>）</span></p>
</div>

## 六、（15 分）

<div class="exam-body" v-pre>
<p>设区域 <span class="tex-math">\Omega = \{(x,y)\,|\,y \geq x\}</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求区域 <span class="tex-math">\Omega</span> 上的 Poisson 方程 Dirichlet 边值问题的 Green 函数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求解如下 Poisson 方程的 Dirichlet 边值问题： <span class="tex-math tex-display">\begin{cases}
\Delta_2 u = 0,\ \big((x,y) \in \Omega\big),\\[4pt]
u(x,x) = \phi(x).
\end{cases}</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. <span class="tex-math tex-display">\begin{cases}
\Delta_2 G = -\delta(M - M_0)\ (M, M_0 \in \Omega)\\
G\,|_{\partial\Omega} = 0
\end{cases} \tag*{（3分）}</span> <span class="tex-math">M = (x,y)</span>，<span class="tex-math">M_0 = (\xi,\eta)</span>，<span class="tex-math">M_1 = (\eta,\xi)</span>， <span class="tex-math tex-display">G = \frac{1}{2\pi}\Big(\ln\frac{1}{r(M,M_0)} - \ln\frac{1}{r(M,M_1)}\Big) = \frac{1}{4\pi}\ln\frac{(x-\eta)^2 + (y-\xi)^2}{(x-\xi)^2 + (y-\eta)^2}. \tag*{（8分）}</span></p>
<p>2. 区域 <span class="tex-math">\Omega</span> 的外法向量为 <span class="tex-math">n = \big(\frac{\sqrt{2}}{2}, -\frac{\sqrt{2}}{2}\big)</span>。（10分） <span class="tex-math tex-display">\begin{aligned}
u(\xi,\eta) &amp;= -\int_{\partial\Omega} \varphi(x)\cdot\frac{\partial G}{\partial n}\Big|_{\partial\Omega} dl
= -\int_{-\infty}^{+\infty} \varphi(x)\cdot\Big(\frac{\partial G}{\partial x}\frac{\sqrt{2}}{2} - \frac{\partial G}{\partial y}\frac{\sqrt{2}}{2}\Big)\Big|_{\partial\Omega}\sqrt{2}\,dx\\
&amp;= \int_{-\infty}^{+\infty} \varphi(x)\cdot\Big(\frac{\partial G}{\partial y} - \frac{\partial G}{\partial x}\Big)\Big|_{\partial\Omega} dx,
\end{aligned}</span> <span class="tex-math tex-display">u(\xi,\eta) = \frac{1}{\pi}\int_{-\infty}^{+\infty} \varphi(x)\cdot\frac{\eta - \xi}{(x-\eta)^2 + (x-\xi)^2}\,dx. \tag*{（15分）}</span></p>
</div>

## 七、（15 分）

<div class="exam-body" v-pre>
<p>考察定解问题： <span class="tex-math tex-display">\begin{cases}
u_t = 4u_{xx} + 3u,\ (-\infty &lt; x &lt; +\infty,\ t &gt; 0),\\[4pt]
u(0,x) = \varphi(x).
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求出上述定解问题相应的基本解。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>当 <span class="tex-math">\varphi(x) = x</span> 时，求解上述定解问题。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. 所求基本解即为定解问题 <span class="tex-math tex-display">\begin{cases}
U_t = 4U_{xx} + 3U,\quad (-\infty &lt; x &lt; \infty,\ t &gt; 0),\\
U(0,x) = \delta(x)
\end{cases}</span> 的解。（3分）</p>
<p>令 <span class="tex-math">\bar{U} = F[U] = \int_{-\infty}^{\infty} U(t,x)\mathrm{e}^{i\lambda x}\,dx</span> 为 <span class="tex-math">U(t,x)</span> 关于变元 <span class="tex-math">x</span> 的 Fourier 变换。则 <span class="tex-math tex-display">\begin{cases}
\frac{d\bar{U}}{dt} = -4\lambda^2\bar{U} + 3\bar{U}\\
\bar{U}(0,x) = 1
\end{cases}</span> 可得 <span class="tex-math">\bar{U} = \mathrm{e}^{(-4\lambda^2 + 3)t}</span>。（8分）</p>
<p>故 <span class="tex-math tex-display">\begin{aligned}
U &amp;= F^{-1}[\bar{U}] = \frac{1}{2\pi}\int_{-\infty}^{\infty} \mathrm{e}^{(-4\lambda^2 + 3)t}\mathrm{e}^{-i\lambda x}\,d\lambda = \frac{1}{4\pi}\mathrm{e}^{-\frac{1}{16t}x^2 + 3t}\int_{-\infty}^{\infty} \mathrm{e}^{-\lambda^2}\,d\lambda\\
&amp;= \frac{1}{4\sqrt{\pi}}\mathrm{e}^{-\frac{1}{16t}x^2 + 3t}
\end{aligned}</span> <span class="exam-errata">（勘误：分母漏写 <span class="tex-math">\sqrt{t}</span>，应为 <span class="tex-math">\frac{1}{4\sqrt{\pi t}}\mathrm{e}^{-\frac{x^2}{16t}+3t}</span>）</span>（12分）</p>
<p>2. 原定解问题的解为 <span class="tex-math tex-display">\begin{aligned}
u(t,x) &amp;= U(t,x) * \phi(x) = \int_{-\infty}^{\infty} \xi\cdot\frac{1}{4\sqrt{\pi}}\mathrm{e}^{3t}\cdot\mathrm{e}^{-\frac{1}{16}(x-\xi)^2}\,d\xi\\
&amp;= \frac{1}{4\sqrt{\pi}}\cdot\mathrm{e}^{3t}\cdot\int_{-\infty}^{\infty} (\xi - x)\cdot\mathrm{e}^{-\frac{1}{16}\xi^2}\,d\xi\\
&amp;= \frac{x}{\sqrt{\pi}}\cdot\mathrm{e}^{3t}\cdot\int_{-\infty}^{\infty} \mathrm{e}^{\xi^2}\,d\xi\\
&amp;= x\cdot\mathrm{e}^{3t}
\end{aligned}</span> <span class="exam-errata">（勘误：第三行指数原文作 <span class="tex-math">\mathrm{e}^{\xi^2}</span>，应为 <span class="tex-math">\mathrm{e}^{-\xi^2}</span>，且漏负号；前两行亦漏写 <span class="tex-math">t</span>）</span>（15分）</p>
</div>

## 参考公式

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>拉普拉斯算子 <span class="tex-math">\Delta_3</span> 在各个坐标系下的表达形式 <span class="tex-math tex-display">\begin{aligned}
\Delta_3 &amp;= \frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2} + \frac{\partial^2}{\partial z^2}
= \frac{1}{r}\frac{\partial}{\partial r}\Big(r\frac{\partial}{\partial r}\Big) + \frac{1}{r^2}\frac{\partial^2}{\partial\theta^2} + \frac{\partial^2}{\partial z^2}\\
&amp;= \frac{1}{r^2}\frac{\partial}{\partial r}\Big(r^2\frac{\partial}{\partial r}\Big) + \frac{1}{r^2\sin\theta}\frac{\partial}{\partial\theta}\Big(\sin\theta\frac{\partial}{\partial\theta}\Big) + \frac{1}{r^2\sin^2\theta}\frac{\partial^2}{\partial\varphi^2}.
\end{aligned}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>二阶欧拉方程：<span class="tex-math">x^2y'' + pxy' + qy = f(x)</span>，在作变量代换 <span class="tex-math">x = \mathrm{e}^t</span> 下，可以约化为常系数线性微分方程： <span class="tex-math">\dfrac{d^2y}{dt^2} + (p - 1)\dfrac{dy}{dt} + qy = f\left(\mathrm{e}^t\right)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>Legendre 方程：<span class="tex-math">\big[(1 - x^2)y'\big]' + \lambda y = 0</span>；<span class="tex-math">n</span> 阶 Legendre 多项式： <span class="tex-math tex-display">P_n(x) = \sum_{k=0}^{[\frac{n}{2}]} \frac{(-1)^k(2n - 2k)!}{2^nk!(n-k)!(n-2k)!}x^{n-2k} = \frac{1}{2^nn!}\frac{d^n}{dx^n}(x^2 - 1)^n;</span> Legendre 多项式的母函数：<span class="tex-math">(1 - 2xt + t^2)^{-\frac{1}{2}} = \sum\limits_{n=0}^{+\infty} P_n(x)t^n</span>，<span class="tex-math">(|t| &lt; 1)</span>； Legendre 多项式的模平方：<span class="tex-math">\|P_n(x)\|^2 = \dfrac{2}{2n+1}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\nu</span> 阶 Bessel 方程：<span class="tex-math">x^2y'' + xy' + (x^2 - \nu^2)y = 0</span>；<span class="tex-math">\nu</span> 阶 Bessel 函数： <span class="tex-math tex-display">J_\nu(x) = \sum_{l=0}^{+\infty}(-1)^k\frac{1}{k!\,\Gamma(k + \nu + 1)}\Big(\frac{x}{2}\Big)^{2k+\nu};</span> <span class="exam-errata">（勘误：求和下标原文作 <span class="tex-math">l=0</span>，应为 <span class="tex-math">k=0</span>）</span> Bessel 函数的母函数：<span class="tex-math">\mathrm{e}^{\frac{x}{2}}(\zeta - \zeta^{-1}) = \sum\limits_{n=-\infty}^{+\infty} J_n(x)\zeta^n</span><span class="exam-errata">（勘误：指数应为 <span class="tex-math">\frac{x}{2}(\zeta - \zeta^{-1})</span>）</span>；Bessel 函数在三类边界条件下的模平方： <span class="tex-math tex-display">N_{\nu1n}^2 = \frac{a^2}{2}J_{\nu+1}^2(\omega_{1n}a),\quad
N_{\nu2n}^2 = \frac{1}{2}\Big[a^2 - \frac{\nu^2}{\omega_{2n}^2}\Big]J_\nu^2(\omega_{2n}a),</span> <span class="tex-math tex-display">N_{\nu3n}^2 = \frac{1}{2}\Big[a^2 - \frac{\nu^2}{\omega_{2n}^2} + \frac{a^2\alpha^2}{\beta^2\omega_{3n}^2}\Big]J_\nu^2(\omega_{3n}a).</span> <span class="exam-errata">（勘误：分母原文作 <span class="tex-math">\omega_{2n}^2</span>，应为 <span class="tex-math">\omega_{3n}^2</span>）</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>傅里叶变换和逆变换： <span class="tex-math tex-display">\mathcal{F}[f](\lambda) = \int_{-\infty}^{+\infty} f(x)\mathrm{e}^{i\lambda x}\,dx;\quad \mathcal{F}^{-1}[F](x) = \frac{1}{2\pi}\int_{-\infty}^{+\infty} F(\lambda)\mathrm{e}^{-i\lambda x}\,d\lambda;\quad \mathcal{F}^{-1}[\mathrm{e}^{-\lambda^2}] = \frac{1}{2\sqrt{\pi}}\mathrm{e}^{-\frac{x^2}{4}}.</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>拉普拉斯变换：<span class="tex-math">L[f(t)] = \displaystyle\int_0^{+\infty} f(t)\mathrm{e}^{-pt}</span>，<span class="tex-math">p = \sigma + is</span>；<span class="tex-math">L[\mathrm{e}^{\alpha t}] = \dfrac{1}{p - \alpha}</span>，<span class="tex-math">L[t^\alpha] = \dfrac{\Gamma(\alpha + 1)}{p^{\alpha+1}}</span>，<span class="tex-math">L[\sin t] = \dfrac{1}{p^2 + 1}</span>，<span class="tex-math">L[\cos t] = \dfrac{p}{p^2 + 1}</span>，<span class="tex-math">L\Big[\dfrac{1}{\sqrt{\pi t}}\mathrm{e}^{\frac{a^2}{4t}}\Big] = \dfrac{\mathrm{e}^{-a\sqrt{p}}}{\sqrt{p}}</span><span class="exam-errata">（勘误：指数原文作 <span class="tex-math">\frac{a^2}{4t}</span>，应为 <span class="tex-math">-\frac{a^2}{4t}</span>；前文拉普拉斯变换定义亦漏写 <span class="tex-math">\mathrm{d}t</span>）</span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>拉普拉斯方程 <span class="tex-math">\Delta_3 u = \delta(M)</span> 的基本解：<br />
二维，<span class="tex-math">U(x,y) = -\dfrac{1}{2\pi}\ln\dfrac{1}{r}</span>，<span class="tex-math">r = \sqrt{x^2 + y^2}</span>；<br />
三维，<span class="tex-math">U(x,y,z) = -\dfrac{1}{4\pi r}</span>，<span class="tex-math">r = \sqrt{x^2 + y^2 + z^2}</span>。</p>
</dd>
</dl>
</div>
