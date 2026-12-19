---
title: "2021 年春季学期数学物理方程（A）期末试卷及参考解答"
---

# 2021 年春季学期数学物理方程（A）期末试卷及参考解答

<div class="exam-links">

[试题](/math/equations-of-mathematical-physics/2021-spring-final-a) / [答案](/math/equations-of-mathematical-physics/2021-spring-final-a-answers) / **试题+答案** · [下载 PDF（124 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2021-spring-final-a-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2021-spring-final-a/2021-spring-final-a.tex)

</div>

## 一、（12 分）

<div class="exam-body" v-pre>
<p>求以下固有值问题的固有值，固有函数。 <span class="tex-math tex-display">\begin{cases}
y'' + \lambda y = 0,\quad (0 &lt; x &lt; 21)\\
y(0) = 0,\quad y(21) = 0.
\end{cases}</span></p>
<p><strong>【解答】</strong> 由 S-L 定理，可设 <span class="tex-math">\lambda = \omega^2 &gt; 0</span>，这样解得 <span class="tex-math tex-display">y = A\cos\omega x + B\sin\omega x,\tag*{（6分）}</span> 由 <span class="tex-math">y(0) = 0 \Longrightarrow A = 0</span>，<span class="tex-math">y(21) = B\sin 21\omega = 0</span>，因此 <span class="tex-math">21\omega = n\pi \Longrightarrow \omega = \dfrac{n\pi}{21}</span>，<span class="tex-math">n = 1, 2, 3, \ldots</span> 得 <span class="tex-math tex-display">\text{固有值：}\lambda_n = \left(\frac{n\pi}{21}\right)^2,\qquad \text{固有函数：}y_n(x) = \sin\frac{n\pi x}{21}.\tag*{（12分）}</span></p>
</div>

## 二、（16 分）

<div class="exam-body" v-pre>
<p>考虑如下形式定解问题： <span class="tex-math tex-display">\begin{cases}
u_{tt} = 4u_{xx} + f(t,x),\quad (t &gt; 0,\ -\infty &lt; x &lt; +\infty)\\
u(0,x) = 2x^2,\quad u_t(0,x) = 3\cos x.
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>在 <span class="tex-math">f(t,x) = 0</span> 时，求此问题的解。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>在 <span class="tex-math">f(t,x) = t^2 x + 5\sin 2t \sin x</span> 时，求此问题的解。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>在 <span class="tex-math">f(t,x) = 0</span> 时，由达朗贝尔公式： <span class="tex-math tex-display">u = \frac{2}{2}\bigl[(x+2t)^2 + (x-2t)^2\bigr] + \frac{1}{2\times 2}\int_{x-2t}^{x+2t} 3\cos\xi\,\mathrm{d}\xi = 2x^2 + 8t^2 + \frac{3}{2}\sin 2t\cos x.\tag*{（8分）}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>在 <span class="tex-math">f(t,x) = t^2 x + 5\sin 2t \sin x</span> 时，由叠加原理：<span class="tex-math">u = u_1 + u_2 + u_3</span>，其中 <span class="tex-math tex-display">\begin{cases}
u_{1tt} = 4u_{1xx},\quad (t &gt; 0,\ -\infty &lt; x &lt; +\infty)\\
u_1(0,x) = 2x^2,\quad u_{1t}(0,x) = 3\cos x,
\end{cases}</span> <span class="tex-math tex-display">\begin{cases}
u_{2tt} = 4u_{2xx} + t^2 x,\quad (t &gt; 0,\ -\infty &lt; x &lt; +\infty)\\
u_2(0,x) = 0,\quad u_{2t}(0,x) = 0,
\end{cases}</span> 和 <span class="tex-math tex-display">\begin{cases}
u_{3tt} = 4u_{3xx} + 5\sin 2t \sin x,\quad (t &gt; 0,\ -\infty &lt; x &lt; +\infty)\\
u_3(0,x) = 0,\quad u_{3t}(0,x) = 0.
\end{cases}</span> 由第一问的结论：<span class="tex-math">u_1 = 2x^2 + 8t^2 + \dfrac{3}{2}\sin 2t\cos x</span>，直接观察可得：<span class="tex-math">u_2 = \dfrac{t^4}{12}x</span>，使用冲量原理，求得： <span class="tex-math tex-display">\begin{aligned}
u_3 &amp;= \frac{5}{2\times 2}\int_0^t \,\mathrm{d}\tau \int_{x-2(t-\tau)}^{x+2(t-\tau)} \sin 2\tau\sin\xi\,\mathrm{d}\xi = \frac{5}{2}\int_0^t \sin x\sin 2(t-\tau)\sin 2\tau\,\mathrm{d}\tau \\
&amp;= \frac{5}{4}\sin x \int_0^t \bigl(\cos(2t-4\tau) - \cos 2t\bigr)\,\mathrm{d}\tau = \frac{5}{8}\sin 2t\sin x - \frac{5}{4}t\cos 2t\sin x.
\end{aligned}</span> 综上，这时 <span class="tex-math tex-display">u = 2x^2 + 8t^2 + \frac{3}{2}\sin 2t\cos x + \frac{t^4}{12}x + \frac{5}{8}\sin 2t\sin x - \frac{5}{4}t\cos 2t\sin x.\tag*{（16分）}</span></p>
</dd>
</dl>
</div>

## 三、（10 分）

<div class="exam-body" v-pre>
<p>求解定解问题： <span class="tex-math tex-display">\begin{cases}
x\dfrac{\partial u}{\partial x} - 3y\dfrac{\partial u}{\partial y} + u = 0,\\
u(1,y) = y + 3y^2.
\end{cases}</span></p>
<p><strong>【解答】</strong> 特征方程为： <span class="tex-math tex-display">\frac{\,\mathrm{d}x}{x} = \frac{\,\mathrm{d}y}{-3y}</span> 得到首次积分：<span class="tex-math">x^3 y = c</span>，因此作变换： <span class="tex-math tex-display">\xi = x^3 y,\qquad \eta = y,\tag*{（5分）}</span> 方程化为： <span class="tex-math tex-display">-3\eta\frac{\partial u}{\partial \eta} + u = 0 \Longrightarrow u = f(\xi)(\eta)^{\frac{1}{3}} = f(x^3 y)y^{\frac{1}{3}}.</span> 再利用定解条件 <span class="tex-math">u(1,y) = y + 3y^2</span>，得到 <span class="tex-math">f(\xi) = \xi^{\frac{5}{3}} + \xi^{\frac{2}{3}}</span><span class="exam-errata">（勘误：第一项漏系数 <span class="tex-math">3</span>，应为 <span class="tex-math">f(\xi) = 3\xi^{\frac{5}{3}} + \xi^{\frac{2}{3}}</span>）</span>，最后得到 <span class="tex-math tex-display">u(x,y) = 3x^5 y^2 + x^2 y.\tag*{（10分）}</span></p>
</div>

## 四、（14 分）

<div class="exam-body" v-pre>
<p>求解混合问题： <span class="tex-math tex-display">\begin{cases}
u_{tt} = 4u_{xx} + \delta(t-3, x-2),\quad (t &gt; 0,\ 0 &lt; x &lt; 5)\\
u(t,0) = u_x(t,5) = 0,\\
u(0,x) = \sin\dfrac{1}{2}\pi x + 3\sin\dfrac{3}{10}\pi x,\quad u_t(0,x) = 0.
\end{cases}</span></p>
<p><strong>【解答】</strong> 使用叠加原理：<span class="tex-math">u = u_1 + u_2</span>，其中 <span class="tex-math tex-display">\begin{cases}
u_{1tt} = 4u_{1xx},\quad (t &gt; 0,\ 0 &lt; x &lt; 5)\\
u_1(t,0) = u_{1x}(t,5) = 0,\\
u_1(0,x) = \sin\dfrac{1}{2}\pi x + 3\sin\dfrac{3}{10}\pi x,\quad u_{1t}(0,x) = 0,
\end{cases}</span> 以及 <span class="tex-math tex-display">\begin{cases}
u_{2tt} = 4u_{2xx} + \delta(t-3, x-2),\quad (t &gt; 0,\ 0 &lt; x &lt; 5)\\
u_2(t,0) = u_{2x}(t,5) = 0,\\
u_2(0,x) = 0,\quad u_{2t}(0,x) = 0.
\end{cases}</span> 为了求 <span class="tex-math">u_1</span>，作分离变量 <span class="tex-math">u_1 = T(t)X(x)</span>，得到固有值问题： <span class="tex-math tex-display">\begin{cases}
X'' + \lambda X = 0,\quad (0 &lt; x &lt; 21)\\
X(0) = 0,\quad X'(5) = 0,
\end{cases}</span> <span class="exam-errata">（勘误：区间右端点原文作 <span class="tex-math">21</span>，应为 <span class="tex-math">5</span>）</span> 和常微：<span class="tex-math">T'' + 4\lambda T = 0</span>。其中固有值问题的固有值和固有函数为： <span class="tex-math tex-display">\lambda_n = \left(\frac{2n\pi+\pi}{10}\right)^2,\qquad X_n(x) = \sin\frac{2n\pi+\pi}{10}x.</span> 相应地 <span class="tex-math">T_n(t) = C_n\cos\dfrac{2n\pi+\pi}{5}t + D_n\sin\dfrac{2n\pi+\pi}{5}t</span>，这样，由叠加原理可设： <span class="tex-math tex-display">u_1(t,x) = \sum_{n=0}^{+\infty}\left(C_n\cos\frac{2n\pi+\pi}{5}t + D_n\sin\frac{2n\pi+\pi}{5}t\right)\sin\frac{2n\pi+\pi}{10}x.</span> 再由 <span class="tex-math">u_1</span> 的初值条件，定出： <span class="tex-math tex-display">u_1 = 3\cos\frac{3\pi}{5}t\sin\frac{3}{10}\pi x + \cos\pi t\sin\frac{1}{2}\pi x.\tag*{（6分）}</span> 为了求 <span class="tex-math">u_2</span>，利用冲量原理 <span class="tex-math tex-display">u_2 = \int_0^t W(t,x,\tau)\,\mathrm{d}\tau,</span> <span class="tex-math">W(t,x,\tau)</span> 满足： <span class="tex-math tex-display">\begin{cases}
W_{tt} = 4W_{xx},\quad (t &gt; \tau,\ 0 &lt; x &lt; 5)\\
W(t,0) = W_x(t,5) = 0,\\
W|_{t=\tau} = 0,\quad W_t|_{t=\tau} = \delta(\tau - 3, x - 2).
\end{cases}</span> 利用变换 <span class="tex-math">t_1 = t - \tau</span>，并利用分离变量法，类似求得： <span class="tex-math tex-display">W(t,x,\tau) = \sum_{n=0}^{+\infty}\left(F_n\cos\frac{2n\pi+\pi}{5}(t-\tau) + G_n\sin\frac{2n\pi+\pi}{5}(t-\tau)\right)\sin\frac{2n\pi+\pi}{10}x.</span> 再利用 <span class="tex-math">W</span> 在 <span class="tex-math">t = \tau</span> 的条件，得到 <span class="tex-math">F_n = 0</span>，而 <span class="tex-math">G_n</span> 满足： <span class="tex-math tex-display">\sum_{n=0}^{+\infty} G_n\frac{2n\pi+\pi}{5}\sin\frac{2n\pi+\pi}{10}x = \delta(\tau - 3, x - 2) = \delta(\tau - 3)\delta(x - 2).</span> 得出： <span class="tex-math tex-display">G_n = \frac{2}{2n\pi+\pi}\sin\frac{2n\pi+\pi}{5}\delta(\tau - 3),</span> 即 <span class="tex-math tex-display">W(t,x,\tau) = \sum_{n=0}^{+\infty}\left(\frac{2}{2n\pi+\pi}\delta(\tau - 3)\sin\frac{2n\pi+\pi}{5}\sin\frac{2n\pi+\pi}{5}(t-\tau)\right)\sin\frac{2n\pi+\pi}{10}x.</span> 因此 <span class="tex-math tex-display">u_2(t,x) = \begin{cases}
\displaystyle\sum_{n=0}^{+\infty}\left(\frac{2}{2n\pi+\pi}\sin\frac{2n\pi+\pi}{5}\sin\frac{2n\pi+\pi}{5}(t-3)\right)\sin\frac{2n\pi+\pi}{10}x, &amp; t \ge 3,\\[1.4em]
0, &amp; t &lt; 3.
\end{cases}</span> 综上，此定解问题的解： <span class="tex-math tex-display">u(t,x) = \begin{cases}
\begin{aligned}
&amp;3\cos\frac{3\pi}{5}t\sin\frac{3}{10}\pi x + \cos\pi t\sin\frac{1}{2}\pi x \\
&amp;\quad + \sum_{n=0}^{+\infty}\left[\frac{2}{2n\pi+\pi}\sin\frac{2n\pi+\pi}{5}\sin\frac{2n\pi+\pi}{5}(t-3)\right]\sin\frac{2n\pi+\pi}{10}x,
\end{aligned} &amp; t \ge 3,\\[2.4em]
3\cos\dfrac{3\pi}{5}t\sin\dfrac{3}{10}\pi x + \cos\pi t\sin\dfrac{1}{2}\pi x, &amp; t &lt; 3.
\end{cases}</span> （原卷上式第一分支末 <span class="tex-math">t \ge 3</span><span style="color: red">[据上下文补]</span> 之数字 <span class="tex-math">3</span> 被页边裁切。）（14分）</p>
</div>

## 五、（12 分）

<div class="exam-body" v-pre>
<p>利用分离变量求解以下边值问题： <span class="tex-math tex-display">\begin{cases}
\dfrac{1}{r}\dfrac{\partial}{\partial r}\left(r\dfrac{\partial u}{\partial r}\right) + \dfrac{\partial^2 u}{\partial z^2} = 0,\quad \left(r = \sqrt{x^2 + y^2} &lt; 2,\ 0 &lt; z &lt; 3\right)\\
u|_{r=2} = 0,\\
u|_{z=0} = 8 - 2r^2,\quad u|_{z=3} = 0.
\end{cases}</span></p>
<p><strong>【解答】</strong> 作分离变量，令 <span class="tex-math">u = R(r)Z(z)</span>，则有 <span class="tex-math tex-display">\frac{\dfrac{1}{r}\dfrac{\,\mathrm{d}}{\,\mathrm{d}r}\left(r\dfrac{\,\mathrm{d}R(r)}{\,\mathrm{d}r}\right)}{R} + \frac{\dfrac{\,\mathrm{d}^2 Z(z)}{\,\mathrm{d}z^2}}{Z} = 0.</span> 考虑到齐次边界条件并在 <span class="tex-math">r = 0</span> 附加自然边界条件，得到 Bessel 方程固有值问题： <span class="tex-math tex-display">\begin{cases}
r^2 R'' + r R' + \lambda r^2 R = 0,\\
|R(0)| &lt; +\infty,\quad R(2) = 0,
\end{cases}</span> 和微分方程 <span class="tex-math">Z'' - \lambda Z = 0</span>。进一步求得一系列分离变量形式的解： <span class="tex-math tex-display">u_n(r,z) = (A_n \operatorname{ch}\omega_n z + B_n \operatorname{sh}\omega_n z) J_0(\omega_n r),</span> 其中 <span class="tex-math">\omega_n</span> 是代数方程 <span class="tex-math">J_0(2\omega) = 0</span> 的第 <span class="tex-math">n</span> 个正根。由叠加原理， <span class="tex-math tex-display">u(r,z) = \sum_{n=1}^{+\infty} (A_n \operatorname{ch}\omega_n z + B_n \operatorname{sh}\omega_n z) J_0(\omega_n r).</span> 利用边界条件： <span class="tex-math tex-display">u(r,3) = \sum_{n=1}^{+\infty} (A_n \operatorname{ch} 3\omega_n + B_n \operatorname{sh} 3\omega_n) J_0(\omega_n r) = 0 \Longrightarrow B_n = -\frac{\operatorname{ch} 3\omega_n}{\operatorname{sh} 3\omega_n} A_n = -\operatorname{cth} 3\omega_n A_n,</span> <span class="tex-math tex-display">u(r,0) = \sum_{n=1}^{+\infty} A_n J_0(\omega_n r) = 8 - r^2.\tag*{（7分）}</span> <span class="exam-errata">（勘误：右端原文作 <span class="tex-math">8 - r^2</span>，应为 <span class="tex-math">8 - 2r^2</span>）</span> 结合递推公式，可算出广义 Fourier 系数： <span class="tex-math tex-display">\begin{aligned}
A_n &amp;= \frac{\displaystyle\int_0^2 r(8 - 2r^2) J_0(\omega_n r)\,\mathrm{d}r}{N_{0n}^2} = 2\frac{\displaystyle\int_0^2 r(4 - r^2) J_0(\omega_n r)\,\mathrm{d}r}{N_{0n}^2} = \frac{2}{N_{0n}^2}\frac{1}{\omega_n^2}\int_0^{2\omega_n} t\left(4 - \frac{t^2}{\omega_n^2}\right) J_0(t)\,\mathrm{d}t \\
&amp;= \frac{2}{N_{0n}^2 \omega_n^2}\left[\left.\left(4 - \frac{t^2}{\omega_n^2}\right) t J_1(t)\right|_0^{2\omega_n} + \frac{2}{\omega_n^2}\int_0^{2\omega_n} t^2 J_1(t)\,\mathrm{d}t\right] = \frac{8 J_2(2\omega_n)}{\omega_n^2 J_1^2(2\omega_n)} = \frac{16}{\omega_n^3 J_1(2\omega_n)}.
\end{aligned}</span> <span class="exam-errata">（勘误：末项系数原文作 <span class="tex-math">16</span>，由 <span class="tex-math">J_2(2\omega_n)=\frac{1}{\omega_n}J_1(2\omega_n)</span> 应为 <span class="tex-math">\frac{8}{\omega_n^3 J_1(2\omega_n)}</span>）</span> 进一步 <span class="tex-math tex-display">B_n = -\frac{16\operatorname{cth} 3\omega_n}{\omega_n^3 J_1(2\omega_n)},</span> 最后 <span class="tex-math tex-display">u(r,z) = \sum_{n=1}^{+\infty}\left(\frac{16}{\omega_n^3 J_1(2\omega_n)}\operatorname{ch}\omega_n z - \frac{16\operatorname{cth} 3\omega_n}{\omega_n^3 J_1(2\omega_n)}\operatorname{sh}\omega_n z\right) J_0(\omega_n r).\tag*{（12分）}</span></p>
</div>

## 六、（16 分）

<div class="exam-body" v-pre>
<p>已知以下形式初值问题： <span class="tex-math tex-display">\begin{cases}
u_t = 4u_{xx} + a^2 u_{yy} + b u_x + c u,\quad (t &gt; 0,\ -\infty &lt; x,y &lt; +\infty)\\
u|_{t=0} = \varphi(x) + g(x,y).
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>当 <span class="tex-math">a = b = c = 0</span>，<span class="tex-math">g(x,y) = 0</span> 时，设 <span class="tex-math">u</span> 不依赖于 <span class="tex-math">y</span>，求这时 <span class="tex-math">u = u(t,x)</span> 的解的表达式。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>当 <span class="tex-math">a = 1</span>，<span class="tex-math">b = 3</span>，<span class="tex-math">c = 2</span>，<span class="tex-math">\varphi(x) = x</span>，<span class="tex-math">g(x,y) = 5\mathrm{e}^{-x^2 - y^2}</span> 时，求这时解 <span class="tex-math">u(t,x,y)</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>这时定解问题对应于： <span class="tex-math tex-display">\begin{cases}
u_t = 4u_{xx},\quad (t &gt; 0,\ -\infty &lt; x &lt; +\infty)\\
u|_{t=0} = \varphi(x).
\end{cases}</span> 作 Fourier 变换，令 <span class="tex-math">\bar{u}(t,\lambda) = \displaystyle\int_{-\infty}^{+\infty} u(t,x)\mathrm{e}^{-\mathrm{i}\lambda x}\,\mathrm{d}x</span>，则经过 Fourier 变换，像函数 <span class="tex-math">\bar{u}</span> 满足： <span class="tex-math tex-display">\begin{cases}
\dfrac{\,\mathrm{d}\bar{u}}{\,\mathrm{d}t} = -4\lambda^2 \bar{u},\\
\bar{u}|_{t=0} = \bar{\varphi}(\lambda).
\end{cases}</span> 于是解得： <span class="tex-math tex-display">\bar{u} = \bar{\varphi}(\lambda)\mathrm{e}^{-4\lambda^2 t}.</span> 作反变换： <span class="tex-math tex-display">u(t,x) = \frac{1}{4\sqrt{\pi t}}\exp\left(-\frac{x^2}{16t}\right) * \varphi(x) = \frac{1}{4\sqrt{\pi t}}\int_{-\infty}^{+\infty}\exp\left(-\frac{(x-\xi)^2}{16t}\right)\varphi(\xi)\,\mathrm{d}\xi.\tag*{（8分）}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>当 <span class="tex-math">a = 1</span>，<span class="tex-math">b = 3</span>，<span class="tex-math">c = 2</span>，<span class="tex-math">\varphi(x) = x</span>，<span class="tex-math">g(x,y) = 5\mathrm{e}^{-x^2 - y^2}</span> 时， <span class="tex-math tex-display">\begin{cases}
u_t = 4u_{xx} + u_{yy} + 3u_x + 2u,\quad (t &gt; 0,\ -\infty &lt; x,y &lt; +\infty)\\
u|_{t=0} = x + 5\mathrm{e}^{-x^2 - y^2}.
\end{cases}</span> 令 <span class="tex-math">\bar{u}(t,\lambda,\mu) = \displaystyle\iint_{-\infty}^{+\infty} u(t,x,y)\mathrm{e}^{-\mathrm{i}(\lambda x + \mu y)}\,\mathrm{d}x\,\mathrm{d}y</span>，则经过 Fourier 变换，像函数 <span class="tex-math">\bar{u}</span> 满足： <span class="tex-math tex-display">\begin{cases}
\dfrac{\,\mathrm{d}\bar{u}}{\,\mathrm{d}t} = (-4\lambda^2 - \mu^2 + 3\mathrm{i}\lambda + 2)\bar{u},\\
\bar{u}|_{t=0} = 2\pi h(\lambda)\delta(u) + G(\lambda,\mu),
\end{cases}</span> <span class="exam-errata">（勘误：原文将 <span class="tex-math">\delta(\mu)</span> 误作 <span class="tex-math">\delta(u)</span>，下文同理）</span></p>
<p>其中 <span class="tex-math">h(\lambda) = \displaystyle\int_{-\infty}^{+\infty} x\,\mathrm{e}^{-\mathrm{i}\lambda x}\,\mathrm{d}x</span>，<span class="tex-math">G(\lambda,\mu) = \displaystyle\iint_{-\infty}^{+\infty} 5\mathrm{e}^{-x^2 - y^2}\mathrm{e}^{-\mathrm{i}(\lambda x + \mu y)}\,\mathrm{d}x\,\mathrm{d}y</span>，于是解得： <span class="tex-math tex-display">\bar{u}(t,\lambda,\mu) = 2\pi h(\lambda)\delta(u)\mathrm{e}^{(-4\lambda^2 - \mu^2 + 3\mathrm{i}\lambda + 2)t} + G(\lambda,\mu)\mathrm{e}^{(-4\lambda^2 - \mu^2 + 3\mathrm{i}\lambda + 2)t}.</span> 作反变换： <span class="tex-math tex-display">\frac{1}{(2\pi)^2}\iint_{-\infty}^{+\infty} 2\pi h(\lambda)\delta(u)\mathrm{e}^{(-4\lambda^2 - \mu^2 + 3\mathrm{i}\lambda + 2)t}\mathrm{e}^{\mathrm{i}(\lambda x + \mu y)}\,\mathrm{d}\lambda\,\mathrm{d}\mu = \frac{\mathrm{e}^{2t}}{2\pi}\int_{-\infty}^{+\infty} h(\lambda)\mathrm{e}^{-4\lambda^2 t}\mathrm{e}^{\mathrm{i}\lambda(x+3t)}\,\mathrm{d}\lambda,</span> <span class="tex-math tex-display">\begin{aligned}
\frac{1}{2\pi}\int_{-\infty}^{+\infty} h(\lambda)\mathrm{e}^{-4\lambda^2 t}\mathrm{e}^{\mathrm{i}\lambda x}\,\mathrm{d}\lambda &amp;= x * \frac{1}{4\sqrt{\pi t}}\exp\left(-\frac{x^2}{16t}\right) = \frac{1}{4\sqrt{\pi t}}\int_{-\infty}^{+\infty}(x - \xi)\exp\left(-\frac{\xi^2}{16t}\right)\,\mathrm{d}\xi \\
&amp;= \frac{x}{4\sqrt{\pi t}}\int_{-\infty}^{+\infty}\exp\left(-\frac{\xi^2}{16t}\right)\,\mathrm{d}\xi = \frac{x}{\sqrt{\pi}}\int_{-\infty}^{+\infty}\mathrm{e}^{-\tau^2}\,\mathrm{d}\tau = x.
\end{aligned}</span> 这样 <span class="tex-math tex-display">F^{-1}\left[2\pi h(\lambda)\delta(u)\mathrm{e}^{(-4\lambda^2 - \mu^2 + 3\mathrm{i}\lambda + 2)t}\right] = \mathrm{e}^{2t}(x + 3t).</span> 同样 <span class="tex-math tex-display">F^{-1}\left[G(\lambda,\mu)\mathrm{e}^{(-4\lambda^2 - \mu^2)t}\right] = 5\mathrm{e}^{-x^2 - y^2} * \left(\frac{1}{2\sqrt{\pi t}}\right)\left(\frac{1}{4\sqrt{\pi t}}\right)\exp\left\{-\frac{x^2}{16t} - \frac{y^2}{4t}\right\},</span> <span class="tex-math tex-display">\mathrm{e}^{-x^2} * \frac{1}{4\sqrt{\pi t}}\exp\left\{-\frac{x^2}{16t}\right\} = \frac{1}{\sqrt{1+16t}}\mathrm{e}^{-\frac{1}{1+16t}x^2},\qquad \mathrm{e}^{-y^2} * \frac{1}{2\sqrt{\pi t}}\exp\left\{-\frac{y^2}{4t}\right\} = \frac{1}{\sqrt{1+4t}}\mathrm{e}^{-\frac{1}{1+4t}y^2}.</span> 这样 <span class="tex-math tex-display">F^{-1}\left[G(\lambda,\mu)\mathrm{e}^{(-4\lambda^2 - \mu^2)t}\right] = \frac{5}{8\pi t}\frac{1}{\sqrt{1+16t}}\frac{1}{\sqrt{1+4t}}\mathrm{e}^{-\frac{1}{1+16t}x^2 - \frac{1}{1+4t}y^2}.</span> <span class="exam-errata">（勘误：多乘因子 <span class="tex-math">\frac{1}{8\pi t}</span>（已含于上行卷积结果中），应为 <span class="tex-math">\frac{5}{\sqrt{1+16t}\sqrt{1+4t}}\mathrm{e}^{-\frac{x^2}{1+16t}-\frac{y^2}{1+4t}}</span>，下文同理）</span> 进一步 <span class="tex-math tex-display">F^{-1}\left[G(\lambda,\mu)\mathrm{e}^{(-4\lambda^2 - \mu^2 + 3\mathrm{i}\lambda + 2)t}\right] = \frac{5}{8\pi t}\frac{\mathrm{e}^{2t}}{\sqrt{1+16t}}\frac{1}{\sqrt{1+4t}}\mathrm{e}^{-\frac{1}{1+16t}(x+3t)^2 - \frac{1}{1+4t}y^2}.</span> 综上，求得 <span class="tex-math">u(t,x,y)</span> 为 <span class="tex-math tex-display">u(t,x,y) = \mathrm{e}^{2t}(x+3t) + \frac{5}{8\pi t}\frac{\mathrm{e}^{2t}}{\sqrt{1+16t}}\frac{1}{\sqrt{1+4t}}\mathrm{e}^{-\frac{1}{1+16t}(x+3t)^2 - \frac{1}{1+4t}y^2}.\tag*{（16分）}</span></p>
</dd>
</dl>
</div>

## 七、（10 分）

<div class="exam-body" v-pre>
<p>求解以下定解问题，其中 <span class="tex-math">(r,\theta,\varphi)</span> 为球坐标。 <span class="tex-math tex-display">\begin{cases}
\Delta_3 u = 0,\quad 1 &lt; r &lt; 3\\
u|_{r=1} = \cos 2\theta - 1,\\
u|_{r=3} = 21 + \cos\theta.
\end{cases}</span></p>
<p><strong>【解答】</strong> 使用球坐标下 Laplace 方程轴对称情形下的求解公式： <span class="tex-math tex-display">u = \sum_{n=0}^{+\infty}\left(A_n r^n + B_n r^{-(n+1)}\right) P_n(\cos\theta).\tag*{（4分）}</span> 利用边界条件得到： <span class="tex-math tex-display">u|_{r=1} = \sum_{n=0}^{+\infty} (A_n + B_n) P_n(\cos\theta) = 2\cos^2\theta - 2,</span> <span class="tex-math tex-display">u|_{r=2} = \sum_{n=0}^{+\infty}\left(A_n 3^n + B_n 3^{-(n+1)}\right) P_n(\cos\theta) = 2021 + \cos\theta.</span> <span class="exam-errata">（勘误：原文作 <span class="tex-math">u|_{r=2}</span> 与 <span class="tex-math">2021+\cos\theta</span>，据题干应为 <span class="tex-math">u|_{r=3}</span> 与 <span class="tex-math">21+\cos\theta</span>）</span> 利用变换 <span class="tex-math">x = \cos\theta</span>，并在以上两式比较系数得到： <span class="tex-math tex-display">(A_0 + B_0)P_0(x) + (A_1 + B_1)P_1(x) + (A_2 + B_2)P_2(x) = 2x^2 - 2,</span> <span class="tex-math tex-display">\left(A_0 + \frac{B_0}{3}\right)P_0(x) + \left(3A_1 + \frac{B_1}{9}\right)P_1(x) + \left(9A_2 + \frac{B_2}{27}\right)P_2(x) = 21 + x.</span> 又根据 <span class="tex-math">P_n(x)</span> 的表示，算得 <span class="tex-math tex-display">P_0(x) = 1,\qquad P_1(x) = x,\qquad P_2(x) = \frac{1}{2}(3x^2 - 1).</span> 因此 <span class="tex-math tex-display">(A_0 + B_0)P_0(x) + (A_1 + B_1)P_1(x) + (A_2 + B_2)P_2(x) = -\frac{4}{3}P_0(x) + \frac{4}{3}P_2(x),</span> <span class="tex-math tex-display">\left(A_0 + \frac{B_0}{3}\right)P_0(x) + \left(3A_1 + \frac{B_1}{9}\right)P_1(x) + \left(9A_2 + \frac{B_2}{27}\right)P_2(x) = 21P_0(x) + P_1(x).</span> 于是得到： <span class="tex-math tex-display">A_0 + B_0 = -\frac{4}{3},\quad A_0 + \frac{B_0}{3} = 21,\quad A_1 + B_1 = 0,\quad 3A_1 + \frac{B_1}{9} = 1,\quad A_2 + B_2 = \frac{4}{3},\quad 9A_2 + \frac{B_2}{27} = 0.</span> 解得： <span class="tex-math tex-display">A_0 = \frac{193}{6},\quad B_0 = -\frac{67}{2},\quad A_1 = \frac{9}{26},\quad B_1 = -\frac{9}{26},\quad A_2 = -\frac{2}{363},\quad B_2 = \frac{162}{121}.</span> 所以 <span class="tex-math tex-display">u(r,\theta) = \frac{193}{6} - \frac{67}{2}r^{-1} + \left(\frac{9}{26}r - \frac{9}{26}r^{-2}\right)P_1(\cos\theta) + \left(-\frac{2}{363}r^2 + \frac{162}{121}r^{-3}\right)P_2(\cos\theta).\tag*{（10分）}</span></p>
</div>

## 八、（10 分）

<div class="exam-body" v-pre>
<p>求解边值问题： <span class="tex-math tex-display">\begin{cases}
u_{xx} + 4u_{yy} = 0,\quad (x &gt; 3,\ y &gt; 0)\\
u = \begin{cases}
g(y), &amp; \text{当 } x = 3,\ y &gt; 0,\\
f(x), &amp; \text{当 } x \ge 3,\ y = 0.
\end{cases}
\end{cases}</span></p>
<p><strong>【解答】</strong> 作坐标变换 <span class="tex-math">\bar{x} = x - 3</span>，<span class="tex-math">\bar{y} = \dfrac{y}{2}</span>，这样原问题变为 <span class="tex-math tex-display">\begin{cases}
u_{\bar{x}\bar{x}} + 4u_{\bar{y}\bar{y}} = 0,\quad \bar{x} &gt; 0,\ \bar{y} &gt; 0,\\
u = \begin{cases}
g(2\bar{y}), &amp; \text{当 } \bar{x} = 0,\ \bar{y} &gt; 0,\\
f(\bar{x}+3), &amp; \text{当 } \bar{x} &gt; 0,\ \bar{y} = 0.
\end{cases}
\end{cases}</span> <span class="exam-errata">（勘误：变换后方程应为 <span class="tex-math">u_{\bar{x}\bar{x}} + u_{\bar{y}\bar{y}} = 0</span>）</span> 利用镜像法，在 <span class="tex-math">M_0 = (\bar{\xi}, \bar{\eta})</span>，<span class="tex-math">M_1 = (\bar{\xi}, -\bar{\eta})</span>，<span class="tex-math">M_2 = (-\bar{\xi}, \bar{\eta})</span>，<span class="tex-math">M_3 = (-\bar{\xi}, -\bar{\eta})</span> 依次放 <span class="tex-math">+\epsilon</span>，<span class="tex-math">-\epsilon</span>，<span class="tex-math">-\epsilon</span>，<span class="tex-math">+\epsilon</span> 的线电荷，产生电场电势叠加就是区域 <span class="tex-math">(\bar{x} &gt; 0, \bar{y} &gt; 0)</span> 的格林函数： <span class="tex-math tex-display">\begin{aligned}
\bar{G} &amp;= \frac{1}{2\pi}\ln\sqrt{(\bar{x}+\bar{\xi})^2 + (\bar{y}-\bar{\eta})^2} + \frac{1}{2\pi}\ln\sqrt{(\bar{x}-\bar{\xi})^2 + (\bar{y}+\bar{\eta})^2} \\
&amp;\quad - \frac{1}{2\pi}\ln\sqrt{(\bar{x}-\bar{\xi})^2 + (\bar{y}-\bar{\eta})^2} - \frac{1}{2\pi}\ln\sqrt{(\bar{x}+\bar{\xi})^2 + (\bar{y}+\bar{\eta})^2}.
\end{aligned}
\tag*{（4分）}</span> 对于区域在 <span class="tex-math">\bar{y} = 0</span> 的边界，其外法方向 <span class="tex-math">\vec{n}_0 = (0,-1)</span>，则 <span class="tex-math">\left.\dfrac{\partial G}{\partial \vec{n}_0}\right|_{\bar{\eta}=0} = -\left.\dfrac{\partial G}{\partial \bar{\eta}}\right|_{\bar{\eta}=0}</span>， <span class="tex-math tex-display">\begin{aligned}
\left.\frac{\partial G}{\partial \bar{\eta}}\right|_{\bar{\eta}=0} &amp;= \left.\frac{1}{4\pi}\left(\frac{(\bar{\eta}-\bar{y})}{(\bar{x}+\bar{\xi})^2 + (\bar{y}-\bar{\eta})^2} + \frac{(\bar{\eta}+\bar{y})}{(\bar{x}-\bar{\xi})^2 + (\bar{y}+\bar{\eta})^2}\right)\right|_{\bar{\eta}=0} \\
&amp;\quad - \left.\frac{1}{4\pi}\left(\frac{(\bar{\eta}-\bar{y})}{(\bar{x}-\bar{\xi})^2 + (\bar{y}-\bar{\eta})^2} + \frac{(\bar{\eta}+\bar{y})}{(\bar{x}+\bar{\xi})^2 + (\bar{y}+\bar{\eta})^2}\right)\right|_{\bar{\eta}=0} \\
&amp;= \frac{1}{2\pi}\left(\frac{\bar{y}}{(\bar{x}-\bar{\xi})^2 + \bar{y}^2} - \frac{\bar{y}}{(\bar{x}+\bar{\xi})^2 + \bar{y}^2}\right).
\end{aligned}</span> <span class="exam-errata">（勘误：前两行系数漏乘 <span class="tex-math">2</span>（应为 <span class="tex-math">\frac{1}{2\pi}</span>），故本式系数应为 <span class="tex-math">\frac{1}{\pi}</span>（下文同差因子 <span class="tex-math">2</span>））</span> <span class="tex-math tex-display">\left.\frac{\partial G}{\partial \bar{\xi}}\right|_{\bar{\xi}=0} = \frac{1}{2\pi}\left(\frac{\bar{x}}{\bar{x}^2 + (\bar{y}-\bar{\eta})^2} - \frac{\bar{x}}{\bar{x}^2 + (\bar{y}+\bar{\eta})^2}\right).</span> 因此 <span class="tex-math tex-display">\begin{aligned}
u(\bar{x},\bar{y}) &amp;= \int_{\substack{\bar{\eta}=0\\(\bar{\xi}&gt;0)}} f(\bar{\xi}+3)\frac{\partial G}{\partial \bar{\eta}}\,\mathrm{d}\bar{\xi} + \int_{\substack{\bar{\xi}=0\\(\bar{\eta}&gt;0)}} g(2\bar{\eta})\frac{\partial G}{\partial \bar{\xi}}\,\mathrm{d}\bar{\eta} \\
&amp;= \frac{1}{2\pi}\int_0^{+\infty} f(\bar{\xi}+3)\left(\frac{\bar{y}}{(\bar{x}-\bar{\xi})^2 + \bar{y}^2} - \frac{\bar{y}}{(\bar{x}+\bar{\xi})^2 + \bar{y}^2}\right)\,\mathrm{d}\bar{\xi} \\
&amp;\quad + \frac{1}{2\pi}\int_0^{+\infty} g(2\bar{\eta})\left(\frac{\bar{x}}{\bar{x}^2 + (\bar{y}-\bar{\eta})^2} - \frac{\bar{x}}{\bar{x}^2 + (\bar{y}+\bar{\eta})^2}\right)\,\mathrm{d}\bar{\eta}.
\end{aligned}</span> 最后，利用 <span class="tex-math">\bar{x} = x - 3</span>，<span class="tex-math">\bar{y} = \dfrac{y}{2}</span>，得到： <span class="tex-math tex-display">\begin{aligned}
u(x,y) &amp;= \frac{1}{\pi}\int_0^{+\infty} f(\xi+3)\left(\frac{y}{4(x-3-\xi)^2 + y^2} - \frac{y}{4(x-3+\xi)^2 + y^2}\right)\,\mathrm{d}\xi \\
&amp;\quad + \frac{2}{\pi}\int_0^{+\infty} g(2\eta)\left(\frac{x-3}{4(x-3)^2 + (y-2\eta)^2} - \frac{x-3}{4(x-3)^2 + (y+2\eta)^2}\right)\,\mathrm{d}\eta.
\end{aligned}
\tag*{（10分）}</span></p>
</div>

## 参考公式

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>直角坐标系：<span class="tex-math">\Delta_3 u = \dfrac{\partial^2 u}{\partial x^2} + \dfrac{\partial^2 u}{\partial y^2} + \dfrac{\partial^2 u}{\partial z^2}</span>，柱坐标系：<span class="tex-math">\Delta_3 u = \dfrac{1}{r}\dfrac{\partial}{\partial r}\left(r\dfrac{\partial u}{\partial r}\right) + \dfrac{1}{r^2}\dfrac{\partial^2 u}{\partial \theta^2} + \dfrac{\partial^2 u}{\partial z^2}</span>，<br />
球坐标系：<span class="tex-math">\Delta_3 u = \dfrac{1}{r^2}\dfrac{\partial}{\partial r}\left(r^2\dfrac{\partial u}{\partial r}\right) + \dfrac{1}{r^2\sin\theta}\dfrac{\partial}{\partial\theta}\left(\sin\theta\dfrac{\partial u}{\partial\theta}\right) + \dfrac{1}{r^2\sin^2\theta}\dfrac{\partial^2 u}{\partial\varphi^2}</span>。</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>Bessel 函数在三类边界条件下的模平方分别为：<span class="tex-math">N_{\nu 1n}^2 = \dfrac{a^2}{2} J_{\nu+1}^2(\omega_{1n} a)</span>， <span class="tex-math tex-display">N_{\nu 2n}^2 = \frac{1}{2}\left[a^2 - \frac{\nu^2}{\omega_{2n}^2}\right] J_\nu^2(\omega_{2n} a),\qquad N_{\nu 3n}^2 = \frac{1}{2}\left[a^2 - \frac{\nu^2}{\omega_{3n}^2} + \frac{a^2\alpha^2}{\beta^2\omega_{3n}^2}\right] J_\nu^2(\omega_{3n} a).</span> Bessel 函数有递推公式： <span class="tex-math tex-display">\begin{aligned}
(x^\nu J_\nu)' &amp;= x^\nu J_{\nu-1}, &amp; (x^{-\nu} J_\nu)' &amp;= -x^{-\nu} J_{\nu+1},\\
2J_\nu' &amp;= J_{\nu-1} - J_{\nu+1}, &amp; 2\nu x^{-1} J_\nu &amp;= J_{\nu-1} + J_{\nu+1}.
\end{aligned}</span></p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p><span class="tex-math">n</span> 阶 Legendre 多项式：<span class="tex-math">P_n(x) = \dfrac{1}{2^n n!}\dfrac{\,\mathrm{d}^n}{\,\mathrm{d}x^n}(x^2 - 1)^n</span>，<span class="tex-math">n = 0, 1, 2, 3, \ldots</span>；递推公式： <span class="tex-math tex-display">\begin{aligned}
1.\ &amp;(n+1)P_{n+1}(x) - (2n+1)x P_n(x) + n P_{n-1}(x) = 0, &amp; 2.\ &amp;n P_n(x) - x P_n'(x) + P_{n-1}'(x) = 0,\\
3.\ &amp;n P_{n-1}(x) - P_n'(x) + x P_{n-1}'(x) = 0, &amp; 4.\ &amp;P_{n+1}'(x) - P_{n-1}'(x) = (2n+1)P_n(x).
\end{aligned}</span></p>
</dd>
<dt><span>4)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1}{\pi}\displaystyle\int_0^{+\infty} \mathrm{e}^{-a^2\lambda^2 t}\cos\lambda x\,\mathrm{d}\lambda = \dfrac{1}{2a\sqrt{\pi t}}\exp\left(-\dfrac{x^2}{4a^2 t}\right)</span>。</p>
</dd>
<dt><span>5)</span></dt>
<dd>
<p>由 Poisson 方程第一边值问题的格林函数 <span class="tex-math">G(M; M_0)</span>，求相应问题的解 <span class="tex-math">u(M)</span> 的公式： <span class="tex-math tex-display">\text{空间区域：}\quad u(M) = \iiint\limits_V f(M_0) G(M; M_0)\,\mathrm{d}M_0 - \iint\limits_S \varphi(M_0)\frac{\partial G}{\partial \vec{n}_0}(M; M_0)\,\mathrm{d}S_0,</span> <span class="tex-math tex-display">\text{平面区域：}\quad u(M) = \iint\limits_D f(M_0) G(M; M_0)\,\mathrm{d}M_0 - \int\limits_l \varphi(M_0)\frac{\partial G}{\partial \vec{n}_0}(M; M_0)\,\mathrm{d}l_0.</span></p>
</dd>
</dl>
</div>
