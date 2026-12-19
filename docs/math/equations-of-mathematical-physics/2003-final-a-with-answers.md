---
title: "2003–2004 学年数学物理方程（A）期末试卷及参考解答"
---

# 2003–2004 学年数学物理方程（A）期末试卷及参考解答

<div class="exam-links">

[试题](/math/equations-of-mathematical-physics/2003-final-a) / [答案](/math/equations-of-mathematical-physics/2003-final-a-answers) / **试题+答案** · [下载 PDF（69 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2003-final-a-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2003-final-a/2003-final-a.tex)

</div>

## 一、（20 分）

<div class="exam-body" v-pre>
<p>解定解问题： <span class="tex-math tex-display">\begin{cases}
\Delta_2 u = 0, \\
u(r,\theta)\big|_{r=1} = 1 + \cos\theta + \cos 2\theta.
\end{cases}</span></p>
<p><strong>【解答】</strong> <span class="tex-math">u(r,\theta) = 1 + r\cos\theta + r^2\cos 2\theta</span>.</p>
</div>

## 二、（20 分）

<div class="exam-body" v-pre>
<p>解定解问题： <span class="tex-math tex-display">\begin{cases}
u_{tt} = u_{xx} + 2xt, \\
u\big|_{x=0} = 0,\ u\big|_{x=1} = -\dfrac{1}{3}t^3, \\
u\big|_{t=0} = u_t\big|_{t=0} = 0.
\end{cases}</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">u(t,x) = -\frac{1}{3}xt^3 + \frac{4}{\pi^4}\sum_{n=1}^{+\infty} \frac{(-1)^{n+1}}{n^4}(n\pi t - \sin n\pi t)\sin n\pi x.</span> <span class="exam-errata">（勘误：令 <span class="tex-math">v = u + \frac{1}{3}xt^3</span> 后方程为 <span class="tex-math">v_{tt} - v_{xx} = 4xt</span>，级数前系数应为 <span class="tex-math">\frac{8}{\pi^4}</span>）</span></p>
</div>

## 三、（20 分）

<div class="exam-body" v-pre>
<p>将 <span class="tex-math">y(x) = x^2 - 1\ (|x| \le 1)</span> 按零阶贝塞尔函数展开。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">y(x) = x^2 - 1 = \sum_{n=1}^{+\infty} \frac{-8}{\omega_0^3 J_1(\omega_n)} J_0(\omega_n x).</span> <span class="exam-errata">（勘误：分母中 <span class="tex-math">\omega_0^3</span> 应为 <span class="tex-math">\omega_n^3</span>，其中 <span class="tex-math">\omega_n</span> 为方程 <span class="tex-math">J_0(\omega) = 0</span> 的第 <span class="tex-math">n</span> 个正根）</span></p>
</div>

## 四、（20 分）

<div class="exam-body" v-pre>
<p>解初值问题： <span class="tex-math tex-display">\begin{cases}
u_t = u_{xx} - 2u_x + u + f(t,x), \\
u\big|_{t=0} = \varphi(x).
\end{cases}</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">u(t,x) = U(t,x) * \varphi(x) + \int_0^t U(t-\tau,x) * f(\tau,x)\,\mathrm{d}\tau,</span> <span class="tex-math tex-display">U(t,x) = \mathcal{F}^{-1}\bigl[\mathrm{e}^{-\lambda^2 + 2\lambda\mathrm{i}+ 1t}\bigr] = \frac{\mathrm{e}^{-\frac{(x-2t)^2}{4t}}}{2\sqrt{\pi t}}.</span> <span class="exam-errata">（勘误：指数中应补括号写为 <span class="tex-math">(-\lambda^2 + 2\lambda\mathrm{i}+ 1)t</span>；最终结果漏乘因子 <span class="tex-math">\mathrm{e}^t</span>，应为 <span class="tex-math">U(t,x) = \dfrac{\mathrm{e}^{t - \frac{(x-2t)^2}{4t}}}{2\sqrt{\pi t}}</span>）</span></p>
</div>

## 五、（10 分）

<div class="exam-body" v-pre>
<p>用 <span class="tex-math">V</span> 表示区域：<span class="tex-math">\{x^2 + y^2 + z^2 &lt; 1,\ z &gt; 0\}</span>，<span class="tex-math">S</span> 表示 <span class="tex-math">V</span> 的边界，求 <span class="tex-math tex-display">\begin{cases}
\Delta_3 u = 0, \\
u\big|_S = 0
\end{cases}</span> 的基本解。</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">V</span> 内任取一点 <span class="tex-math">M_0(\rho,\theta,\phi)</span> 放置单位点电荷 <span class="tex-math">q</span>，其镜像点电荷分别为 <span class="tex-math tex-display">M_1\!\left(\frac{1}{\rho},\theta,\phi\right)\ \ -\frac{1}{\rho}q,\qquad
M_2(\rho,\theta,\pi-\phi)\ \ -q,\qquad
M_3\!\left(\frac{1}{\rho},\theta,\pi-\phi\right)\ \ +\frac{1}{\rho}q,</span> 基本解为 <span class="tex-math tex-display">U(M;M_0) = \frac{1}{4\pi}\left[\frac{1}{r(M,M_0)} - \frac{1}{\rho r(M,M_1)} - \frac{1}{r(M,M_2)} + \frac{1}{\rho r(M,M_3)}\right].</span> <span class="exam-errata">（勘误：若按常规球坐标 <span class="tex-math">(\rho,\theta,\phi)</span>（<span class="tex-math">\theta</span> 为极角、<span class="tex-math">\phi</span> 为方位角），关于平面 <span class="tex-math">z=0</span> 的镜像点应为 <span class="tex-math">M_2(\rho,\pi-\theta,\phi)</span>、<span class="tex-math">M_3\bigl(\frac{1}{\rho},\pi-\theta,\phi\bigr)</span>；若约定 <span class="tex-math">\phi</span> 为极角则原式成立）</span></p>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p>验证： <span class="tex-math tex-display">u(t,x) = \int_0^l \phi(\xi) G(t,x;0,\xi)\,\mathrm{d}\xi + \int_0^t \,\mathrm{d}\tau \int_0^l f(\tau,\xi) G(t,x;\tau,\xi)\,\mathrm{d}\xi</span> 是定解问题 <span class="tex-math tex-display">\begin{cases}
u_t = Lu + f(t,x), \\
u\big|_{x=0} = u\big|_{x=l} = 0, \\
u\big|_{t=0} = \phi(x)
\end{cases}</span> 的解。其中 <span class="tex-math">G(t,x;\tau,\xi) = G(t-\tau,x;\xi)</span>，<span class="tex-math">G(0,x;\xi) = \delta(x;\xi)</span> 是该定解问题的基本解。</p>
<p><strong>【解答】</strong> 略。</p>
</div>
