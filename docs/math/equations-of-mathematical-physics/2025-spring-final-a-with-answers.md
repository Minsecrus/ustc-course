---
title: "2025 年春季学期数学物理方程（A）期末试卷及参考解答"
---

# 2025 年春季学期数学物理方程（A）期末试卷及参考解答

<div class="exam-links">

[试题](/math/equations-of-mathematical-physics/2025-spring-final-a) / [答案](/math/equations-of-mathematical-physics/2025-spring-final-a-answers) / **试题+答案** · [下载 PDF（140 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2025-spring-final-a-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2025-spring-final-a/2025-spring-final-a.tex)

</div>

## 一、（10 分）

<div class="exam-body" v-pre>
<p>求解定解问题 <span class="tex-math tex-display">\begin{cases}
u_{xx} - 2u_{xy} - 15u_{yy} = 0,\\
u(x,0) = 50 + \cos 2x,\quad u_y(x,0) = 0.
\end{cases}</span></p>
<p><strong>【解答】</strong> 特征方程为： <span class="tex-math tex-display">(\,\mathrm{d}y)^2 + 2\,\mathrm{d}x\,\mathrm{d}y - 15(\,\mathrm{d}x)^2 = 0 \Longrightarrow (\,\mathrm{d}y + 5\,\mathrm{d}x)(\,\mathrm{d}y - 3\,\mathrm{d}x) = 0.</span> 得到两个独立首次积分：<span class="tex-math">c_1 = y + 5x</span>，<span class="tex-math">c_2 = y - 3x</span>。作变量替换 <span class="tex-math">\xi = y + 5x</span>，<span class="tex-math">\eta = y - 3x</span>，方程化为： <span class="tex-math tex-display">\frac{\partial^2 u}{\partial \xi\partial \eta} = 0 \Longrightarrow u = f(\xi) + g(\eta) = f(y + 5x) + g(y - 3x).</span> 由初始条件： <span class="tex-math tex-display">\begin{cases}
f(5x) + g(-3x) = 50 + \cos 2x,\\
f'(5x) - g'(-3x) = 0
\end{cases}</span> <span class="exam-errata">（勘误：第二式应为 <span class="tex-math">f'(5x) + g'(-3x) = 0</span>，下一步积分结果正确）</span></p>
<p>即 <span class="tex-math tex-display">\begin{cases}
f(5x) + g(-3x) = 50 + \cos 2x,\\
\dfrac{1}{5}f(5x) - \dfrac{1}{3}g(-3x) = c.
\end{cases}</span> 解得： <span class="tex-math tex-display">f(x) = \frac{125}{4} + \frac{5}{8}\cos\left(\frac{2x}{5}\right) + \frac{15}{8}c,\qquad
g(x) = \frac{75}{4} + \frac{3}{8}\cos\left(\frac{2x}{3}\right) - \frac{15}{8}c.</span> 最终解： <span class="tex-math tex-display">\begin{aligned}
u(x,y) &amp;= \frac{125}{4} + \frac{5}{8}\cos\frac{2}{5}(5x+y) + \frac{75}{4} + \frac{3}{8}\cos\frac{2}{3}(-3x+y)\\
&amp;= 50 + \frac{5}{8}\cos\frac{2}{5}(5x+y) + \frac{75}{4} + \frac{3}{8}\cos\frac{2}{3}(-3x+y).
\end{aligned}</span> <span class="exam-errata">（勘误：末式已将 <span class="tex-math">\frac{125}{4} + \frac{75}{4}</span> 合并为 <span class="tex-math">50</span>，此处多写 <span class="tex-math">\frac{75}{4}</span>；正确结果应为 <span class="tex-math">u(x,y) = 50 + \frac{5}{8}\cos\frac{2}{5}(5x+y) + \frac{3}{8}\cos\frac{2}{3}(-3x+y)</span>）</span></p>
</div>

## 二、（12 分）

<div class="exam-body" v-pre>
<p>求以下固有值问题的固有值和固有函数 <span class="tex-math tex-display">\begin{cases}
y'' + \lambda y = 0, &amp; (0 &lt; x &lt; 13)\\
y(0) = 0,\quad y'(13) = 0.
\end{cases}</span></p>
<p><strong>【解答】</strong> 方程是 S-L 标准型的，且端点是第一类边界条件<span class="exam-errata">（勘误：<span class="tex-math">y'(13) = 0</span> 为第二类边界条件，即左端第一类、右端第二类；仍可由 S-L 定理得 <span class="tex-math">\lambda &gt; 0</span>）</span>，由 S-L 定理，<span class="tex-math">\lambda &gt; 0</span>。设 <span class="tex-math">\lambda = \omega^2</span>，解方程得： <span class="tex-math tex-display">y = A\cos\omega x + B\sin\omega x.</span> 由边界条件： <span class="tex-math tex-display">y(0) = A = 0 \Longrightarrow A = 0,\qquad y'(13) = B\omega\cos(13\omega) = 0 \Longrightarrow \cos(13\omega) = 0.</span> 于是算得： <span class="tex-math tex-display">13\omega = n\pi + \frac{\pi}{2} \Longrightarrow \omega_n = \frac{(2n+1)\pi}{26},\qquad n = 0, 1, 2, \dots</span> 对应固有值和固有函数： <span class="tex-math tex-display">\lambda_n = \left(\frac{(2n+1)\pi}{26}\right)^2,\qquad y_n(x) = \sin\frac{(2n+1)\pi}{26}x.</span></p>
</div>

## 三、（12 分）

<div class="exam-body" v-pre>
<p>求解定解问题： <span class="tex-math tex-display">\begin{cases}
-xu_t + xu_y + 2yu_y + u = 3x + t, &amp; (\text{其中 } x &gt; 0,\ y &gt; 0)\\
u|_{t=0} = \sin(5x + y).
\end{cases}</span> <span class="exam-errata">（勘误：原卷方程第二项印作 <span class="tex-math">xu_y</span>，结合参考解答特征方程应为 <span class="tex-math">xu_x</span>，即 <span class="tex-math">-xu_t + xu_x + 2yu_y + u = 3x + t</span>）</span></p>
<p><strong>【解答】</strong> <span class="exam-note">（注：参考解答重述题干方程时印作 <span class="tex-math">-xu_x + xu_y + 2yu_y + u = 3x + t</span>，实际按 <span class="tex-math">-xu_t + xu_x + 2yu_y + u = 3x + t</span> 求解。）</span> 特征方程： <span class="tex-math tex-display">\frac{\,\mathrm{d}t}{-x} = \frac{\,\mathrm{d}x}{x} = \frac{\,\mathrm{d}y}{2y}.</span> 得到两个独立首次积分： <span class="tex-math tex-display">c_1 = x + t,\qquad c_2 = \frac{x^2}{y}.</span> 坐标变换 <span class="tex-math tex-display">\xi = x + t,\qquad \eta = \frac{x^2}{y},\qquad \tau = x.</span> 原方程变为： <span class="tex-math tex-display">\tau\frac{\partial u}{\partial \tau} + u = \xi + 2\tau \Longrightarrow u = \xi + \tau + \frac{1}{\tau}f(\xi,\eta),</span> 即 <span class="tex-math tex-display">u = 2x + t + \frac{1}{x}f\left(x + t,\, \frac{x^2}{y}\right).</span> 利用 <span class="tex-math">u|_{t=0} = 2x + \dfrac{1}{x}f\left(x, \dfrac{x^2}{y}\right) = \sin(5x + y)</span>，定出 <span class="tex-math">f(x,y) = x\sin\left(5x + \dfrac{x^2}{y}\right) - 2x^2</span>。因此 <span class="tex-math tex-display">\begin{aligned}
u &amp;= 2x + t + \frac{x+t}{x}\left[\sin\left(5(x+t) + \frac{(x+t)^2}{x^2}y\right) - 2(x+t)\right]\\
&amp;= -3t - \frac{2t^2}{x} + \frac{x+t}{x}\sin\left(5(x+t) + \frac{(x+t)^2}{x^2}y\right).
\end{aligned}</span></p>
</div>

## 四、（13 分）

<div class="exam-body" v-pre>
<p>求解定解问题： <span class="tex-math tex-display">\begin{cases}
u_{tt} = u_{xx} + u + \delta(t-2)\delta(x-1), &amp; (t &gt; 0,\ 0 &lt; x &lt; 5)\\
u(t,0) = u(t,5) = 0,\\
u(0,x) = 2\sin\dfrac{\pi}{5}x + 3\sin 5\pi x,\quad u_t(0,x) = 0.
\end{cases}</span></p>
<p><strong>【解答】</strong> 由叠加原理 <span class="tex-math">u = u_1 + u_2</span>，其中 <span class="tex-math tex-display">\begin{cases}
u_{1tt} = u_{1xx} + u_1, &amp; (t &gt; 0,\ 0 &lt; x &lt; 5)\\
u_1(t,0) = u_1(t,5) = 0,\\
u_1(0,x) = 2\sin\dfrac{\pi}{5}x + 3\sin 5\pi x,\quad u_{1t}(0,x) = 0,
\end{cases}</span> 且 <span class="tex-math tex-display">\begin{cases}
u_{2tt} = u_{2xx} + u_2 + \delta(t-2)\delta(x-1), &amp; (t &gt; 0,\ 0 &lt; x &lt; 5)\\
u_2(t,0) = u_2(t,5) = 0,\\
u_2(0,x) = 0,\quad u_{2t}(0,x) = 0.
\end{cases}</span> 为了求解 <span class="tex-math">u_1</span>，利用分离变量，令 <span class="tex-math">u_1 = T(t)X(x)</span>，代入方程得到 <span class="tex-math tex-display">\frac{X''(x)}{X(x)} + 1 = \frac{T''(t)}{T(t)} = -\lambda,</span> 并利用边界条件，得到固有值问题： <span class="tex-math tex-display">\begin{cases}
X'' + (\lambda + 1)X = 0, &amp; (0 &lt; x &lt; 5)\\
X(0) = 0,\quad X(5) = 0,
\end{cases}</span> 并相应有 <span class="tex-math">T(t)</span> 的方程：<span class="tex-math">T''(t) + \lambda T = 0</span>。解固有值问题得到： <span class="tex-math tex-display">\lambda_n = \left(\frac{n\pi}{5}\right)^2 - 1,\qquad X_n(x) = \sin\frac{n\pi}{5}x,\qquad (n = 1, 2, \dots)</span> 相应地，<span class="tex-math">n = 1</span> 时， <span class="tex-math tex-display">T_1(t) = C_1\mathrm{e}^{\sqrt{1 - (\frac{\pi}{5})^2}\,t} + D_1\mathrm{e}^{-\sqrt{1 - (\frac{\pi}{5})^2}\,t},</span> <span class="tex-math">n &gt; 1</span> 时， <span class="tex-math tex-display">T_n(t) = C_n\cos\sqrt{\left(\frac{n\pi}{5}\right)^2 - 1}\,t + D_n\sin\sqrt{\left(\frac{n\pi}{5}\right)^2 - 1}\,t.</span> 组合得 <span class="tex-math tex-display">\begin{aligned}
u_1 &amp;= \left(C_1\mathrm{e}^{\sqrt{1 - (\frac{\pi}{5})^2}\,t} + D_1\mathrm{e}^{-\sqrt{1 - (\frac{\pi}{5})^2}\,t}\right)\sin\frac{\pi}{5}x\\
&amp;\quad + \sum_{n=2}^{+\infty}\left(C_n\cos\sqrt{\left(\frac{n\pi}{5}\right)^2 - 1}\,t + D_n\sin\sqrt{\left(\frac{n\pi}{5}\right)^2 - 1}\,t\right)\sin\frac{n\pi}{5}x.
\end{aligned}</span> 由 <span class="tex-math">u_1(0,x) = 2\sin\dfrac{\pi}{5}x + 3\sin 5\pi x</span>，<span class="tex-math">u_{1t}(0,x) = 0</span> 定出 <span class="tex-math tex-display">C_1 + D_1 = 2,\qquad \sqrt{\left(\frac{\pi}{5}\right)^2 - 1}\,C_1 - \sqrt{\left(\frac{\pi}{5}\right)^2 - 1}\,D_1 = 0,</span> <span class="exam-errata">（勘误：第二式根号内应为 <span class="tex-math">1 - (\frac{\pi}{5})^2</span>（因 <span class="tex-math">\frac{\pi}{5} &lt; 1</span>），解仍为 <span class="tex-math">C_1 = D_1 = 1</span>）</span> <span class="tex-math tex-display">C_{25} = 3,\qquad D_{25} = 0,</span> 其余 <span class="tex-math">C_n, D_n</span> 均为 <span class="tex-math">0</span>。故 <span class="tex-math tex-display">u_1 = \left(\mathrm{e}^{\sqrt{1 - (\frac{\pi}{5})^2}\,t} + \mathrm{e}^{-\sqrt{1 - (\frac{\pi}{5})^2}\,t}\right)\sin\frac{\pi}{5}x + 3\cos\sqrt{25\pi^2 - 1}\,t\sin 5\pi x.</span> 非齐次部分使用冲量原理，仅需求解以下方程： <span class="tex-math tex-display">\begin{cases}
W_{tt} = W_{xx} + W, &amp; (t &gt; \tau,\ 0 &lt; x &lt; 5)\\
W(t,0) = W(t,5) = 0,\\
W(\tau,x) = 0,\quad W_t(0,x) = \delta(\tau-2)\delta(x-1).
\end{cases}</span> <span class="exam-errata">（勘误：初值条件中 <span class="tex-math">W_t(0,x)</span> 应为 <span class="tex-math">W_t(\tau,x)</span>）</span></p>
<p>设 <span class="tex-math tex-display">\begin{aligned}
W(t,x;\tau) &amp;= \left(E_1\mathrm{e}^{\sqrt{1 - (\frac{\pi}{5})^2}\,(t-\tau)} + F_1\mathrm{e}^{-\sqrt{1 - (\frac{\pi}{5})^2}\,(t-\tau)}\right)\sin\frac{\pi}{5}x\\
&amp;\quad + \sum_{n=2}^{+\infty}\left(E_n\cos\sqrt{\left(\frac{n\pi}{5}\right)^2 - 1}\,(t-\tau) + F_n\sin\sqrt{\left(\frac{n\pi}{5}\right)^2 - 1}\,(t-\tau)\right)\sin\frac{n\pi}{5}x.
\end{aligned}</span> 而 <span class="tex-math tex-display">\left\langle \sin\frac{n\pi}{5}x,\, \delta(\tau-2)\delta(x-1)\right\rangle = \sin\frac{n\pi}{5}\,\delta(\tau-2),</span> <span class="tex-math tex-display">\left\langle \sin\frac{n\pi}{5}x,\, \sin\frac{n\pi}{5}x\right\rangle = \frac{5}{2},</span> 故 <span class="tex-math tex-display">\delta(\tau-2)\delta(x-1) = \frac{2}{5}\delta(\tau-2)\sum_{n=1}^{+\infty}\sin\frac{n\pi}{5}\sin\frac{n\pi}{5}x.</span> 由 <span class="tex-math">W(0,x) = 0</span>，<span class="tex-math">W_t(0,x) = \delta(\tau-2)\delta(x-1)</span> <span class="exam-errata">（勘误：此处应为 <span class="tex-math">W(\tau,x) = 0</span>，<span class="tex-math">W_t(\tau,x) = \delta(\tau-2)\delta(x-1)</span>）</span> 定出 <span class="tex-math tex-display">E_1 + F_1 = 0,\qquad E_n = 0 \quad (n \ge 2),</span> <span class="tex-math tex-display">\begin{aligned}
&amp;\sqrt{1 - \left(\frac{\pi}{5}\right)^2}(E_1 - F_1)\sin\frac{\pi}{5}x + \sum_{n=2}^{+\infty} F_n\sqrt{\left(\frac{n\pi}{5}\right)^2 - 1}\sin\frac{n\pi}{5}x\\
&amp;\quad = \delta(\tau-2)\delta(x-1) = \frac{2}{5}\delta(\tau-2)\sum_{n=1}^{+\infty}\sin\frac{n\pi}{5}\sin\frac{n\pi}{5}x.
\end{aligned}</span> 解得 <span class="tex-math tex-display">E_1 = -F_1 = \frac{\delta(\tau-2)\sin\frac{\pi}{5}}{5\sqrt{1 - (\frac{\pi}{5})^2}},\qquad
E_n = 0 \ (n \ge 2),\qquad
F_n = \frac{2\delta(\tau-2)\sin\frac{n\pi}{5}}{5\sqrt{(\frac{n\pi}{5})^2 - 1}} \ (n \ge 2).</span> 这样 <span class="tex-math tex-display">\begin{aligned}
W(t,x;\tau) &amp;= \frac{\sin\frac{\pi}{5}}{5\sqrt{1 - (\frac{\pi}{5})^2}}\left(\mathrm{e}^{\sqrt{1 - (\frac{\pi}{5})^2}\,(t-\tau)} - \mathrm{e}^{-\sqrt{1 - (\frac{\pi}{5})^2}\,(t-\tau)}\right)\sin\frac{\pi}{5}x\\
&amp;\quad + \sum_{n=2}^{+\infty}\frac{2\sin\frac{n\pi}{5}}{5\sqrt{(\frac{n\pi}{5})^2 - 1}}\sin\left(\sqrt{\left(\frac{n\pi}{5}\right)^2 - 1}\,(t-\tau)\right)\sin\frac{n\pi}{5}x.
\end{aligned}</span> <span class="exam-errata">（勘误：上式漏写整体因子 <span class="tex-math">\delta(\tau-2)</span>，后续积分 <span class="tex-math">u_2</span> 时已使用该因子）</span></p>
<p><span class="tex-math tex-display">u_2 = \int_0^t W(t,x,\tau)\,\mathrm{d}\tau =
\begin{cases}
0, &amp; (t &lt; 2)\\[4pt]
\begin{aligned}
&amp;\frac{\sin\frac{\pi}{5}}{5\sqrt{1 - (\frac{\pi}{5})^2}}\left(\mathrm{e}^{\sqrt{1 - (\frac{\pi}{5})^2}\,(t-2)} - \mathrm{e}^{-\sqrt{1 - (\frac{\pi}{5})^2}\,(t-2)}\right)\sin\frac{\pi}{5}x\\
&amp;\quad + \sum_{n=2}^{+\infty}\frac{2\sin\frac{n\pi}{5}}{5\sqrt{(\frac{n\pi}{5})^2 - 1}}\sin\left(\sqrt{\left(\frac{n\pi}{5}\right)^2 - 1}\,(t-2)\right)\sin\frac{n\pi}{5}x,
\end{aligned} &amp; (t &gt; 2).
\end{cases}</span> 由于 <span class="tex-math">u = u_1 + u_2</span>，最终求得定解问题的解： <span class="tex-math tex-display">u =
\begin{cases}
\left(\mathrm{e}^{\sqrt{1 - (\frac{\pi}{5})^2}\,t} + \mathrm{e}^{-\sqrt{1 - (\frac{\pi}{5})^2}\,t}\right)\sin\dfrac{\pi}{5}x + 3\cos\sqrt{25\pi^2 - 1}\,t\sin 5\pi x, &amp; (t &lt; 2)\\[8pt]
\begin{aligned}
&amp;\left(\mathrm{e}^{\sqrt{1 - (\frac{\pi}{5})^2}\,t} + \mathrm{e}^{-\sqrt{1 - (\frac{\pi}{5})^2}\,t}\right)\sin\frac{\pi}{5}x + 3\cos\sqrt{25\pi^2 - 1}\,t\sin 5\pi x\\
&amp;\quad + \frac{\sin\frac{\pi}{5}}{5\sqrt{1 - (\frac{\pi}{5})^2}}\left(\mathrm{e}^{\sqrt{1 - (\frac{\pi}{5})^2}\,(t-2)} - \mathrm{e}^{-\sqrt{1 - (\frac{\pi}{5})^2}\,(t-2)}\right)\sin\frac{\pi}{5}x\\
&amp;\quad + \sum_{n=2}^{+\infty}\frac{2(t-2)\sin\frac{n\pi}{5}}{5\sqrt{(\frac{n\pi}{5})^2 - 1}}\sin\sqrt{\left(\frac{n\pi}{5}\right)^2 - 1}\sin\frac{n\pi}{5}x,
\end{aligned} &amp; (t &gt; 2).
\end{cases}</span> <span class="exam-errata">（勘误：<span class="tex-math">t &gt; 2</span> 分支末项的 <span class="tex-math">(t-2)</span> 误置于分子中，应位于 <span class="tex-math">\sin\Bigl(\sqrt{(\frac{n\pi}{5})^2 - 1}\,(t-2)\Bigr)</span> 的自变量内，与上式 <span class="tex-math">u_2</span> 一致）</span></p>
</div>

## 五、（12 分）

<div class="exam-body" v-pre>
<p>求解定解问题： <span class="tex-math tex-display">\begin{cases}
u_t = \Delta_2 u, &amp; (t &gt; 0,\ r &lt; 1),\\
\left.\dfrac{\partial u}{\partial r}\right|_{r=1} = 0,\\
u|_{t=0} = (1 - r^2)(5 + 2\cos^2\theta).
\end{cases}</span> 其中 <span class="tex-math">(r,\theta)</span> 为极坐标。</p>
<p><strong>【解答】</strong> 在极坐标下原方程变为： <span class="tex-math tex-display">u_t = \frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial u}{\partial r}\right) + \frac{1}{r^2}\frac{\partial^2 u}{\partial \theta^2}.</span> 用分离变量，令 <span class="tex-math">u = T(t)R(r)H(\theta)</span>，得到： <span class="tex-math tex-display">\frac{T'(t)}{T} = \frac{R''(r) + \frac{1}{r}R'(r)}{R} + \frac{1}{r^2}\frac{H''(\theta)}{H}.</span> 由已知的边界条件，并结合周期性条件 <span class="tex-math">u(r,\theta) = u(r,\theta+2\pi)</span> 和有界性条件 <span class="tex-math">|u(0,\theta)| &lt; +\infty</span>，得到固有值问题： <span class="tex-math tex-display">\begin{cases}
H'' + \mu H = 0, &amp; (-\infty &lt; \theta &lt; +\infty)\\
H(\theta) = H(\theta + 2\pi),
\end{cases}</span> 和 <span class="tex-math tex-display">\begin{cases}
r^2 R'' + rR' + (\lambda r^2 - \mu)R = 0, &amp; (0 &lt; r &lt; 1)\\
|R(0)| &lt; +\infty,\quad R'(1) = 0,
\end{cases}</span> 以及方程： <span class="tex-math tex-display">T'(t) + \lambda T(t) = 0.</span> 对于 <span class="tex-math">H</span> 的固有值问题，解为 <span class="tex-math tex-display">\mu_0 = 0,\quad H_0 = 1;\qquad \mu_m = m^2,\quad H_m = \sin m\theta,\ \cos m\theta \quad (m \ge 1).</span> <span class="tex-math">R</span> 满足 <span class="tex-math">m</span> 阶 Bessel 固有值问题： <span class="tex-math tex-display">\begin{cases}
r^2 R'' + rR' + (\lambda r^2 - m^2)R = 0, &amp; (0 &lt; r &lt; 1)\\
|R(0)| &lt; +\infty,\quad R'(1) = 0.
\end{cases}</span> 设 <span class="tex-math">J_m'(\omega) = 0</span> 的根为 <span class="tex-math">\omega_{m1} &lt; \omega_{m2} &lt; \cdots</span><span class="exam-note">（注：指正根；对 <span class="tex-math">m = 0</span>，零根 <span class="tex-math">\omega_{00} = 0</span> 已单独记为 <span class="tex-math">\lambda_{00} = 0,\ R_{00} = 1</span>）</span>，则 <span class="tex-math tex-display">\lambda_{00} = 0,\quad R_{00} = 1;\qquad \lambda_{mn} = \omega_{mn}^2,\quad R_{mn} = J_m(\omega_{mn}r) \quad (m, n \ge 1).</span> <span class="exam-errata">（勘误：此处应为 <span class="tex-math">m \ge 0,\ n \ge 1</span>，且下面 <span class="tex-math">u</span> 的级数及初值展开式中漏写了 <span class="tex-math">m = 0,\ n \ge 1</span> 的项 <span class="tex-math">\sum_{n=1}^{+\infty} C_{0n}J_0(\omega_{0n}r)\mathrm{e}^{-\omega_{0n}^2 t}</span>）</span></p>
<p><span class="tex-math">T</span> 满足方程 <span class="tex-math tex-display">T_{00}'(t) = 0,\qquad T_{mn}'(t) + \omega_{mn}^2 T_{mn}(t) = 0,</span> 解得 <span class="tex-math tex-display">T_{00}(t) = C,\qquad T_{mn}(t) = C\mathrm{e}^{-\omega_{mn}^2 t}.</span> 组合得 <span class="tex-math tex-display">u = C_{00} + \sum_{m=1}^{+\infty}\sum_{n=1}^{+\infty}\left[C_{mn}\cos m\theta\, J_m(\omega_{mn}r)\mathrm{e}^{-\omega_{mn}^2 t} + D_{mn}\sin m\theta\, J_m(\omega_{mn}r)\mathrm{e}^{-\omega_{mn}^2 t}\right].</span> 由初始条件： <span class="tex-math tex-display">\begin{aligned}
u|_{t=0} &amp;= C_{00} + \sum_{m=1}^{+\infty}\sum_{n=1}^{+\infty}\left[C_{mn}\cos m\theta\, J_m(\omega_{mn}r) + D_{mn}\sin m\theta\, J_m(\omega_{mn}r)\right]\\
&amp;= (1 - r^2)(5 + 2\cos^2\theta) = 6(1 - r^2) + (1 - r^2)\cos 2\theta.
\end{aligned}</span> 一方面， <span class="tex-math tex-display">C_{00} = \frac{\langle u(0,r,\theta),\, 1\rangle}{\langle 1,\, 1\rangle} = \frac{1}{\pi}\int_0^{2\pi}\int_0^1 (1 - r^2)(5 + 2\cos^2\theta)\,r\,\mathrm{d}r\,\mathrm{d}\theta = 3,</span> <span class="tex-math tex-display">C_{0n} = \frac{\langle u(0,r,\theta),\, J_0(\omega_{0n})\rangle}{\langle J_0(\omega_{0n}),\, J_0(\omega_{0n})\rangle} = \frac{6}{\|J_0\|^2}\int_0^1 r(1 - r^2)J_0(\omega_{0n}r)\,\mathrm{d}r.</span> <span class="exam-errata">（勘误：内积中的 <span class="tex-math">J_0(\omega_{0n})</span> 应为 <span class="tex-math">J_0(\omega_{0n}r)</span>）</span></p>
<p>其中 <span class="tex-math tex-display">\begin{aligned}
\int_0^1 r(1 - r^2)J_0(\omega_{0n}r)\,\mathrm{d}r
&amp;= \int_0^{\omega_{0n}}\frac{t}{\omega_{0n}^2}\left(1 - \frac{t^2}{\omega_{0n}^2}\right)J_0(t)\,\mathrm{d}t\\
&amp;= \left.\frac{t}{\omega_{0n}^2}J_1(t)\right|_0^{\omega_{0n}} - \left.\frac{t^3}{\omega_{0n}^4}J_1(t)\right|_0^{\omega_{0n}} + \int_0^{\omega_{0n}}\frac{2t^2}{\omega_{0n}^4}J_1(t)\,\mathrm{d}t\\
&amp;= \left.\frac{2}{\omega_{0n}^4}t^2 J_2(t)\right|_0^{\omega_{0n}} = \frac{2}{\omega_{0n}^2}J_2(\omega_{0n}).
\end{aligned}</span> 算得 <span class="tex-math tex-display">C_{0n} = \frac{\frac{2}{\omega_{0n}^2}J_2(\omega_{0n})}{\frac{1}{2}J_0^2(\omega_{0n})} = \frac{24}{\omega_{0n}^2 J_0(\omega_{0n})}.</span> <span class="exam-errata">（勘误：中间分式分子漏写系数 <span class="tex-math">6</span>；又因 <span class="tex-math">J_1(\omega_{0n}) = -J_0'(\omega_{0n}) = 0</span>，由递推式 <span class="tex-math">2x^{-1}J_1 = J_0 + J_2</span> 得 <span class="tex-math">J_2(\omega_{0n}) = -J_0(\omega_{0n})</span>，故正确结果应为 <span class="tex-math">C_{0n} = -\frac{24}{\omega_{0n}^2 J_0(\omega_{0n})}</span>）</span></p>
<p>另一方面， <span class="tex-math tex-display">\begin{aligned}
C_{2n} &amp;= \frac{\langle u(0,r,\theta),\, J_2(\omega_{2n})\rangle}{\langle J_2(\omega_{2n}),\, J_2(\omega_{2n})\rangle}
= \frac{1}{\|J_2(\omega_{2n}r)\|^2}\int_0^1 r(1 - r^2)J_2(\omega_{2n}r)\,\mathrm{d}r\\
&amp;= \frac{1}{\|J_2(\omega_{2n}r)\|^2}\left[\int_0^1 r J_2(\omega_{2n}r)\,\mathrm{d}r - \int_0^1 r^3 J_2(\omega_{2n}r)\,\mathrm{d}r\right].
\end{aligned}</span> <span class="exam-errata">（勘误：内积中的 <span class="tex-math">J_2(\omega_{2n})</span> 应为 <span class="tex-math">J_2(\omega_{2n}r)\cos 2\theta</span>）</span></p>
<p>其中 <span class="tex-math tex-display">\int_0^1 r^3 J_2(\omega_{2n}r)\,\mathrm{d}r = \frac{1}{\omega_n^4}\int_0^{\omega_{2n}}\,\mathrm{d}\bigl(t^3 J_3(t)\bigr) = \frac{1}{\omega_{2n}}J_3(\omega_{2n}),</span> <span class="exam-errata">（勘误：<span class="tex-math">\omega_n^4</span> 下标漏写 <span class="tex-math">2</span>，应为 <span class="tex-math">\omega_{2n}^4</span>）</span> <span class="tex-math tex-display">\begin{aligned}
\int_0^1 r J_2(\omega_{2n}r)\,\mathrm{d}r
&amp;= \int_0^1 r^2 r^{-1} J_2(\omega_{2n}r)\,\mathrm{d}r
= -\frac{1}{\omega_{2n}^2}\int_0^{\omega_{2n}} t^2 \,\mathrm{d}\bigl(t^{-1} J_1(t)\bigr)\,\mathrm{d}t\\
&amp;= -\frac{1}{\omega_{2n}}J_1(\omega_{2n}) + \frac{2}{\omega_{2n}^2}\int_0^{\omega_{2n}} J_1(t)\,\mathrm{d}t
= -\frac{1}{\omega_{2n}}J_1(\omega_{2n}) - \frac{2}{\omega_{2n}^2}\bigl(J_0(\omega_{2n}) - 1\bigr).
\end{aligned}</span> <span class="exam-errata">（勘误：第一行末尾 <span class="tex-math">\,\mathrm{d}\bigl(t^{-1}J_1(t)\bigr)\,\mathrm{d}t</span> 多写一个 <span class="tex-math">\,\mathrm{d}t</span>）</span></p>
<p>利用递推公式 <span class="tex-math">2J_\nu' = J_{\nu-1} - J_{\nu+1}</span>，<span class="tex-math">2\nu x^{-1}J_\nu = J_{\nu-1} + J_{\nu+1}</span>，结合 <span class="tex-math">J_2'(\omega_{2n}) = 0</span>，有 <span class="tex-math tex-display">J_2(\omega_{2n}) = \frac{\omega_{2n}}{2}J_1(\omega_{2n}),\qquad
J_3(\omega_{2n}) = J_1(\omega_{2n}),\qquad
\|J_2(\omega_{2n}r)\|^2 = \frac{\omega_{2n}^2 - 4}{2\omega_{2n}^2}J_2^2(\omega_{2n}) = \frac{\omega_{2n}^2 - 4}{8}J_1^2(\omega_{2n}).</span> 算得： <span class="tex-math tex-display">C_{2n} = \frac{-\dfrac{2}{\omega_{2n}}J_1(\omega_{2n}) - \dfrac{2}{\omega_{2n}^2}\bigl(J_0(\omega_{2n}) - 1\bigr)}{\dfrac{\omega_{2n}^2 - 4}{8}J_1^2(\omega_{2n})}
= \frac{16\omega_{2n}J_1(\omega_{2n}) + 16\bigl(J_0(\omega_{2n}) - 1\bigr)}{(4\omega_{2n}^2 - \omega_{2n}^4)J_1^2(\omega_{2n})}.</span> 因此，最后求得： <span class="tex-math tex-display">\begin{aligned}
u(t,r,\theta) &amp;= 3 + \sum_{n=1}^{+\infty}\frac{24}{\omega_{0n}^2 J_0(\omega_{0n})}J_0(\omega_{0n}r)\mathrm{e}^{-\omega_{0n}^2 t}\\
&amp;\quad + \sum_{n=1}^{+\infty}\frac{16\omega_{2n}J_1(\omega_{2n}) + 16\bigl(J_0(\omega_{2n}) - 1\bigr)}{(4\omega_{2n}^2 - \omega_{2n}^4)J_1^2(\omega_{2n})}J_2(\omega_{2n}r)\mathrm{e}^{-\omega_{2n}^2 t}\cos 2\theta.
\end{aligned}</span> <span class="exam-errata">（勘误：第一个级数前的符号应为负号，即 <span class="tex-math">-\sum_{n=1}^{+\infty}\frac{24}{\omega_{0n}^2 J_0(\omega_{0n})}J_0(\omega_{0n}r)\mathrm{e}^{-\omega_{0n}^2 t}</span>）</span></p>
</div>

## 六、（13 分）

<div class="exam-body" v-pre>
<p>求解以下定解问题，其中 <span class="tex-math">(r,\theta,\varphi)</span> 为球坐标： <span class="tex-math tex-display">\begin{cases}
\Delta_3 u = 0, &amp; (r &gt; 2)\\
u|_{r=2} = \cos^2\theta - 1,\\
u|_{r=+\infty} = 25.
\end{cases}</span></p>
<p><strong>【解答】</strong> 球外轴对称情形时， <span class="tex-math tex-display">u(r,\theta) = A_0 + \sum_{n=0}^{+\infty} B_n r^{-(n+1)} P_n(\cos\theta).</span> 由条件 <span class="tex-math">u|_{r=+\infty} = 25</span>，定出 <span class="tex-math">A_0 = 25</span>。再由 <span class="tex-math tex-display">u(2,\theta) = A_0 + \sum_{n=0}^{+\infty} B_n 2^{-(n+1)} P_n(\cos\theta) = \cos^2\theta - 1,</span> 即（令 <span class="tex-math">x = \cos\theta</span>） <span class="tex-math tex-display">25 + \sum_{n=0}^{+\infty} B_n 2^{-(n+1)} P_n(x) = x^2 - 1.</span> 比较得：<span class="tex-math">6 + \dfrac{1}{2}B_0 P_0(x) + \dfrac{1}{8}B_2 P_2(x) = x^2 - 1</span><span class="exam-errata">（勘误：常数 <span class="tex-math">6</span> 应为 <span class="tex-math">25</span>，下一行已用 <span class="tex-math">25</span>）</span>。再代入 <span class="tex-math">P_0(x) = 1</span>，<span class="tex-math">P_2(x) = \dfrac{1}{2}(3x^2 - 1)</span>，得 <span class="tex-math tex-display">25 + \frac{1}{2}B_0 + \frac{1}{16}B_2(3x^2 - 1) = x^2 - 1.</span> 得到 <span class="tex-math">B_0 = -\dfrac{154}{3}</span>，<span class="tex-math">B_2 = \dfrac{16}{3}</span>（其余 <span class="tex-math">B_n = 0</span>），因此 <span class="tex-math tex-display">u(r,\theta) = 25 - \frac{154}{3}r^{-1} + \frac{16}{3}r^{-3} P_2(\cos\theta).</span></p>
</div>

## 七、（13 分）

<div class="exam-body" v-pre>
<p>求解初值问题： <span class="tex-math tex-display">\begin{cases}
u_t = u_{xx} + u_{yy} + 4u_y + 2u - 2y, &amp; (t &gt; 0,\ -\infty &lt; x, y &lt; +\infty)\\
u|_{t=0} = x + \mathrm{e}^{-3y}.
\end{cases}</span></p>
<p><strong>【解答】</strong> 作变换 <span class="tex-math">u = v + y - 2</span>，则： <span class="tex-math tex-display">\begin{cases}
v_t = v_{xx} + v_{yy} + 4v_y + 2v, &amp; (t &gt; 0,\ -\infty &lt; x, y &lt; +\infty)\\
v|_{t=0} = 2 + x - y + \mathrm{e}^{-3y}.
\end{cases}</span> 为了求解 <span class="tex-math">v</span>，设立基本解问题： <span class="tex-math tex-display">\begin{cases}
U_t = U_{xx} + U_{yy} + 4U_y + 2U, &amp; (t &gt; 0,\ -\infty &lt; x, y &lt; +\infty)\\
U|_{t=0} = \delta(x,y).
\end{cases}</span> 作 Fourier 变换得到： <span class="tex-math tex-display">\begin{cases}
\overline{U}_t = -(\lambda^2 + \mu^2)\overline{U} + 4\mathrm{i}\mu\overline{U} + 2\overline{U},\\
\overline{U}|_{t=0} = 1.
\end{cases}</span> 解得 <span class="tex-math tex-display">\overline{U} = \exp\bigl\{-(\lambda^2 + \mu^2)t + 4\mathrm{i}\mu t + 2t\bigr\}.</span> 作反变换： <span class="tex-math tex-display">U = \mathcal{F}^{-1}[\overline{U}] = \frac{\mathrm{e}^{2t}}{4\pi t}\mathrm{e}^{-\frac{x^2 - (y+4t)^2}{4t}}.</span> <span class="exam-errata">（勘误：指数中应为 <span class="tex-math">-\frac{x^2 + (y+4t)^2}{4t}</span>；以下卷积积分中被积函数指数同理）</span></p>
<p>因此 <span class="tex-math tex-display">v = U(x,y) * (2 + x - y + \mathrm{e}^{-3y}).</span> 其中 <span class="tex-math tex-display">\begin{aligned}
2 * U(t,x,y) &amp;= 2\iint_{-\infty}^{+\infty}\frac{\mathrm{e}^{2t}}{4\pi t}\mathrm{e}^{-\frac{\xi^2 - (y+4t)^2}{4t}}\,\mathrm{d}\xi\,\mathrm{d}\eta\\
&amp;= \frac{2}{\pi}\mathrm{e}^{2t}\iint_{-\infty}^{+\infty}\mathrm{e}^{-\frac{\xi^2 - (y+4t)^2}{4t}}\,\mathrm{d}\!\left(\frac{\xi}{\sqrt{4t}}\right)\,\mathrm{d}\!\left(\frac{\eta}{\sqrt{4t}}\right) = 2\mathrm{e}^{2t}.
\end{aligned}</span> <span class="exam-errata">（勘误：被积函数指数应为 <span class="tex-math">-\frac{\xi^2 + (\eta+4t)^2}{4t}</span>）</span></p>
<p>同理 <span class="tex-math tex-display">x * U(t,x,y) = x\mathrm{e}^{2t},\qquad y * U(t,x,y) = (y + 4t)\mathrm{e}^{2t},</span> <span class="tex-math tex-display">\mathrm{e}^{-3y} * U(t,x,y) = \frac{\mathrm{e}^{2t}}{4\pi t}\iint_{-\infty}^{+\infty}\mathrm{e}^{-3(y-\eta)}\mathrm{e}^{-\frac{\xi^2 - (y+4t)^2}{4t}}\,\mathrm{d}\xi\,\mathrm{d}\eta = \mathrm{e}^{-t - 3y}.</span> <span class="exam-errata">（勘误：被积函数指数应为 <span class="tex-math">-\frac{\xi^2 + (\eta+4t)^2}{4t}</span>）</span></p>
<p>综上， <span class="tex-math tex-display">u = 2\mathrm{e}^{2t} + x\mathrm{e}^{2t} - (y + 4t)\mathrm{e}^{2t} + \mathrm{e}^{-t - 3y} + y - 2.</span></p>
</div>

## 八、（15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（6 分）已知平面区域 <span class="tex-math">D_1 = \{(x,y) \mid y &lt; 0\}</span>，求 <span class="tex-math">D_1</span> 内 Poisson 方程第一边值问题的格林函数。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（9 分）已知平面区域 <span class="tex-math">D_2 = \{(x,y) \mid y &lt; 4x + 2\}</span>，求解边值问题： <span class="tex-math tex-display">\begin{cases}
u_{xx} + 4u_{yy} = 0, &amp; (x,y) \in D_2\\
u = f(x), &amp; \text{当 } y = 4x + 2.
\end{cases}</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>在 <span class="tex-math">M_0 = (\xi,\eta)</span> 放置电量为 <span class="tex-math">+\epsilon_0</span> 的线电荷，在关于 <span class="tex-math">x</span> 轴对称点的位置 <span class="tex-math">M_0 = (\xi,-\eta)</span><span class="exam-errata">（勘误：此处应为 <span class="tex-math">M_1 = (\xi,-\eta)</span>）</span> 放 <span class="tex-math">-\epsilon_0</span> 的线电荷。产生电场的势函数叠加就是格林函数： <span class="tex-math tex-display">G = \frac{1}{2\pi}\ln\frac{1}{r(M, M_0)} - \frac{1}{2\pi}\ln\frac{1}{r(M, M_1)}
= \frac{1}{4\pi}\ln\left(\frac{(x-\xi)^2 + (y+\eta)^2}{(x-\xi)^2 + (y-\eta)^2}\right)\qquad (\xi, \eta &lt; 0).</span> <span class="exam-errata">（勘误：条件 <span class="tex-math">(\xi,\eta &lt; 0)</span> 应指 <span class="tex-math">y &lt; 0,\ \eta &lt; 0</span>（而 <span class="tex-math">x,\xi \in \mathbb{R}</span>））</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>令 <span class="tex-math">\bar{x} = x</span>，<span class="tex-math">\bar{y} = \dfrac{y}{2}</span>，则 <span class="tex-math tex-display">\begin{cases}
u_{\bar{x}\bar{x}} + u_{\bar{y}\bar{y}} = 0, &amp; \bigl((\bar{x},\bar{y}) \in D_2 = \{(x,y) \mid \bar{y} &lt; 2\bar{x} + 1\}\bigr)\\
u = f(\bar{x}), &amp; \text{当 } \bar{y} = 2\bar{x} + 1.
\end{cases}</span> <span class="exam-errata">（勘误：此处区域记号应为 <span class="tex-math">\overline{D_2} = \{(\bar{x},\bar{y}) \mid \bar{y} &lt; 2\bar{x} + 1\}</span>）</span></p>
<p>为了求 <span class="tex-math">\overline{D_2}</span> 内的格林函数，在 <span class="tex-math">M_0 = (\xi,\eta)</span> 放 <span class="tex-math">+\epsilon_0</span> 的线电荷，在 <span class="tex-math">M_0</span> 关于边界 <span class="tex-math">\bar{y} = 2\bar{x} + 1</span> 的对称点 <span class="tex-math tex-display">M_1 = \left(-\frac{3}{5}\xi + \frac{4}{5}\eta - \frac{4}{5},\; \frac{4}{5}\xi + \frac{3}{5}\eta + \frac{2}{5}\right)</span> 放 <span class="tex-math">-\epsilon_0</span> 的线电荷，产生电场的势函数叠加就是格林函数： <span class="tex-math tex-display">G = \frac{1}{2\pi}\ln\frac{1}{r(\overline{M}, M_0)} - \frac{1}{2\pi}\ln\frac{1}{r(\overline{M}, M_1)},</span> 即 <span class="tex-math tex-display">G = \frac{1}{4\pi}\left\{\ln\left[\left(\bar{x} + \frac{3}{5}\xi - \frac{4}{5}\eta + \frac{4}{5}\right)^2 + \left(\bar{y} - \frac{4}{5}\xi - \frac{3}{5}\eta - \frac{2}{5}\right)^2\right] - \ln\left[(\bar{x} - \xi)^2 + (\bar{y} - \eta)^2\right]\right\}.</span> 求偏导数得 <span class="tex-math tex-display">\frac{\partial G}{\partial \bar{x}} = \frac{1}{2\pi}\left[\frac{\bar{x} + \frac{3}{5}\xi - \frac{4}{5}\eta + \frac{4}{5}}{\left(\bar{x} + \frac{3}{5}\xi - \frac{4}{5}\eta + \frac{4}{5}\right)^2 + \left(\bar{y} - \frac{4}{5}\xi - \frac{3}{5}\eta - \frac{2}{5}\right)^2} - \frac{\bar{x} - \xi}{(\bar{x} - \xi)^2 + (\bar{y} - \eta)^2}\right],</span> <span class="tex-math tex-display">\frac{\partial G}{\partial \bar{y}} = \frac{1}{2\pi}\left[\frac{\bar{y} - \frac{4}{5}\xi - \frac{3}{5}\eta - \frac{2}{5}}{\left(\bar{x} + \frac{3}{5}\xi - \frac{4}{5}\eta + \frac{4}{5}\right)^2 + \left(\bar{y} - \frac{4}{5}\xi - \frac{3}{5}\eta - \frac{2}{5}\right)^2} - \frac{\bar{y} - \eta}{(\bar{x} - \xi)^2 + (\bar{y} - \eta)^2}\right].</span> 在边界 <span class="tex-math">\bar{y} = 2\bar{x} + 1</span> 上，区域外法向 <span class="tex-math">\bar{n} = \dfrac{1}{\sqrt{5}}(-2, 1)</span>，所以 <span class="tex-math tex-display">\left.\frac{\partial G}{\partial \bar{n}}\right|_{\bar{y}=2\bar{x}+1}
= \left.\frac{-1}{\sqrt{5}}\left(2\frac{\partial G}{\partial \bar{x}} - \frac{\partial G}{\partial \bar{y}}\right)\right|_{\bar{y}=2\bar{x}+1}
= \frac{1}{\sqrt{5}\,\pi}\left[\frac{\eta - 2\xi - 1}{(\bar{x} - \xi)^2 + (2\bar{x} + 1 - \eta)^2}\right].</span> 而 <span class="tex-math">\,\mathrm{d}l = \sqrt{5}\,\mathrm{d}\bar{x}</span>，因此 <span class="tex-math tex-display">u(\xi,\eta) = -\int_{\bar{y}=2\bar{x}+1}\frac{\partial G}{\partial \vec{n}}\varphi(\bar{x})\,\mathrm{d}l
= -\frac{1}{\pi}\int_{-\infty}^{+\infty}\left[\frac{\eta - 2\xi - 1}{(\bar{x} - \xi)^2 + (2\bar{x} + 1 - \eta)^2}\right]\varphi(\bar{x})\,\mathrm{d}\bar{x},</span> 也就是 <span class="tex-math tex-display">u(\bar{x},\bar{y}) = -\frac{1}{\pi}\int_{-\infty}^{+\infty}\left[\frac{\bar{y} - 2\bar{x} - 1}{(\xi - \bar{x})^2 + (2\xi + 1 - \bar{y})^2}\right]\varphi(\xi)\,\mathrm{d}\xi.</span> 利用 <span class="tex-math">\bar{x} = x</span>，<span class="tex-math">\bar{y} = \dfrac{y}{2}</span>，得到原边值问题的解： <span class="tex-math tex-display">u(x,y) = \frac{1}{\pi}\int_{-\infty}^{+\infty}\left[\frac{2x + 1 - \frac{y}{2}}{(\xi - x)^2 + \left(2\xi + 1 - \frac{y}{2}\right)^2}\right]\varphi(\xi)\,\mathrm{d}\xi.</span> <span class="exam-note">（注：此处 <span class="tex-math">\varphi</span> 即题干中的边界函数 <span class="tex-math">f</span>）</span></p>
</dd>
</dl>
</div>

## 参考公式

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>直角坐标系 <span class="tex-math">\Delta_3 u = \dfrac{\partial^2 u}{\partial x^2} + \dfrac{\partial^2 u}{\partial y^2} + \dfrac{\partial^2 u}{\partial z^2}</span>，柱坐标系 <span class="tex-math">\Delta_3 u = \dfrac{1}{r}\dfrac{\partial}{\partial r}\left(r\dfrac{\partial u}{\partial r}\right) + \dfrac{1}{r^2}\dfrac{\partial^2 u}{\partial \theta^2} + \dfrac{\partial^2 u}{\partial z^2}</span>。球坐标系 <span class="tex-math tex-display">\Delta_3 u = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial u}{\partial r}\right) + \frac{1}{r^2\sin\theta}\frac{\partial}{\partial\theta}\left(\sin\theta\frac{\partial u}{\partial\theta}\right) + \frac{1}{r^2\sin^2\theta}\frac{\partial^2 u}{\partial\varphi^2}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>Bessel 函数在三类边界条件下的模平方分别为：<span class="tex-math">N_{\nu 1n}^2 = \dfrac{a^2}{2} J_{\nu+1}^2(\omega_{1n} a)</span>， <span class="tex-math tex-display">N_{\nu 2n}^2 = \frac{1}{2}\left[a^2 - \frac{\nu^2}{\omega_{2n}^2}\right] J_\nu^2(\omega_{2n} a),\qquad
N_{\nu 3n}^2 = \frac{1}{2}\left[a^2 - \frac{\nu^2}{\omega_{3n}^2} + \frac{a^2\alpha^2}{\beta^2\omega_{3n}^2}\right] J_\nu^2(\omega_{3n} a).</span> Bessel 函数有递推公式： <span class="tex-math tex-display">\begin{aligned}
(x^\nu J_\nu)' &amp;= x^\nu J_{\nu-1}, &amp; (x^{-\nu} J_\nu)' &amp;= -x^{-\nu} J_{\nu+1},\\
2J_\nu' &amp;= J_{\nu-1} - J_{\nu+1}, &amp; 2\nu x^{-1} J_\nu &amp;= J_{\nu-1} + J_{\nu+1}.
\end{aligned}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">n</span> 阶 Legendre 多项式：<span class="tex-math">P_n(x) = \dfrac{1}{2^n n!}\dfrac{\,\mathrm{d}^n}{\,\mathrm{d}x^n}(x^2 - 1)^n</span>，<span class="tex-math">n = 0, 1, 2, 3, \dots</span>；递推公式： <span class="tex-math tex-display">\begin{aligned}
(1)\ &amp;(n+1)P_{n+1}(x) - (2n+1)x P_n(x) + n P_{n-1}(x) = 0, &amp; (2)\ &amp;n P_n(x) - x P_n'(x) + P_{n-1}'(x) = 0,\\
(3)\ &amp;n P_{n-1}(x) - P_n'(x) + x P_{n-1}'(x) = 0, &amp; (4)\ &amp;P_{n+1}'(x) - P_{n-1}'(x) = (2n+1)P_n(x).
\end{aligned}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{1}{\pi}\displaystyle\int_0^{+\infty} \mathrm{e}^{-a^2\lambda^2 t}\cos\lambda x\,\mathrm{d}\lambda = \dfrac{1}{2a\sqrt{\pi t}}\exp\left(-\dfrac{x^2}{4a^2 t}\right)</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>由 Poisson 方程第一边值问题的格林函数 <span class="tex-math">G(M; M_0)</span>，求相应问题的解 <span class="tex-math">u(M)</span> 的公式： <span class="tex-math tex-display">\text{空间区域：}\quad u(M) = \iiint\limits_V f(M_0) G(M; M_0)\,\mathrm{d}M_0 - \iint\limits_S \varphi(M_0)\frac{\partial G}{\partial \vec{n}_0}(M; M_0)\,\mathrm{d}S_0,</span> <span class="tex-math tex-display">\text{平面区域：}\quad u(M) = \iint\limits_D f(M_0) G(M; M_0)\,\mathrm{d}M_0 - \int\limits_l \varphi(M_0)\frac{\partial G}{\partial \vec{n}_0}(M; M_0)\,\mathrm{d}l_0.</span></p>
</dd>
</dl>
</div>
