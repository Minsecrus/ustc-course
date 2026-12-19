---
title: "2003 年秋季学期数学物理方程（B）期末试卷及参考解答"
---

# 2003 年秋季学期数学物理方程（B）期末试卷及参考解答

<div class="exam-links">

[试题](/math/equations-of-mathematical-physics/2003-fall-final-b) / [答案](/math/equations-of-mathematical-physics/2003-fall-final-b-answers) / **试题+答案** · [下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2003-fall-final-b-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2003-fall-final-b/2003-fall-final-b.tex)

</div>

## 一、（20 分）

<div class="exam-body" v-pre>
<p>解定解问题 <span class="tex-math tex-display">\begin{cases}
u_{tt} - u_{xx} = \sin 2x,\quad (t &gt; 0,\ -\infty &lt; x &lt; +\infty), \\
u\big|_{t=0} = 0,\ u_t\big|_{t=0} = 6x^2.
\end{cases}</span></p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{1}{4}(1 - \cos 2t)\sin 2x + 6x^2 t + 2t^3</span>.</p>
</div>

## 二、（20 分）

<div class="exam-body" v-pre>
<p>解定解问题 <span class="tex-math tex-display">\begin{cases}
\Delta_3 u = 0,\quad (1 &lt; r &lt; 2,\ 0 \le \theta \le \pi,\ 0 \le \varphi \le 2\pi), \\
u\big|_{r=1} = 1 + \cos^2\theta, \\
u_r\big|_{r=2} = 0.
\end{cases}</span></p>
<p><strong>【解答】</strong> <span class="tex-math">u(r,\theta) = \dfrac{4}{3}P_0(\cos\theta) + \left(\dfrac{2}{67}r^2 + \dfrac{128}{201}r^{-3}\right)P_2(\cos\theta)</span>.</p>
</div>

## 三、（20 分）

<div class="exam-body" v-pre>
<p>解定解问题 <span class="tex-math tex-display">\begin{cases}
\dfrac{\partial u}{\partial t} = \dfrac{1}{x}\dfrac{\partial}{\partial x}\!\left(x\dfrac{\partial u}{\partial x}\right) + u,\quad (t &gt; 0,\ 0 &lt; x &lt; 1), \\[6pt]
u\big|_{x=0}\text{ 有界},\ u\big|_{x=1} = 0, \\
u\big|_{t=0} = \varphi(x).
\end{cases}</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">u(t,x) = \sum_{n=1}^{+\infty} C_n \mathrm{e}^{-(\omega_0 - 1)t} J_1(\omega_n x),</span> 其中 <span class="tex-math">C_n = \dfrac{2}{J_1^2(\omega_0)}\displaystyle\int_0^1 x\varphi(x) J_0(\omega_n x)\,\mathrm{d}x</span>，而 <span class="tex-math">\omega_n</span> 为方程 <span class="tex-math">J_0(\omega) = 0</span> 的第 <span class="tex-math">n</span> 个正根。 <span class="exam-errata">（勘误：原文有三处错误：指数应为 <span class="tex-math">-(\omega_n^2 - 1)t</span>，<span class="tex-math">J_1(\omega_n x)</span> 应为 <span class="tex-math">J_0(\omega_n x)</span>，<span class="tex-math">C_n</span> 分母中 <span class="tex-math">J_1^2(\omega_0)</span> 应为 <span class="tex-math">J_1^2(\omega_n)</span>）</span></p>
</div>

## 四、（20 分）

<div class="exam-body" v-pre>
<p>解定解问题 <span class="tex-math tex-display">\begin{cases}
u_t = a^2 u_{xx} + b u_x + c u + f(t,x),\quad (t &gt; 0,\ -\infty &lt; x &lt; +\infty), \\
u\big|_{t=0} = \varphi(x).
\end{cases}</span> 其中 <span class="tex-math">a, b, c</span> 为常数。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">u(t,x) = U(t,x) * \varphi(x) + \int_0^t U(t-\tau,x) * f(\tau,x)\,\mathrm{d}\tau,</span> <span class="tex-math tex-display">U(t,x) = \mathcal{F}^{-1}\bigl[\bar{U}(t,\lambda)\bigr],\qquad \bar{U}(t,\lambda) = \mathrm{e}^{-(a^2\lambda^2 + b\lambda\mathrm{i}- c)t}.</span></p>
</div>

## 五、（20 分）

<div class="exam-body" v-pre>
<p>求平面区域 <span class="tex-math">D: x &gt; 0,\ y &gt; 0</span> 的格林函数 <span class="tex-math">G(x,y;\xi,\eta)</span>，并求下列定解问题的解： <span class="tex-math tex-display">\begin{cases}
\Delta_2 u = -f(M),\quad M(x,y) \in D: x &gt; 0,\ y &gt; 0, \\
u\big|_l = \varphi(M),\quad M(x,y) \in l:\ l\text{ 为 }D\text{ 的边界}.
\end{cases}</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">G(x,y;\xi,\eta) = \frac{1}{4\pi}\ln\frac{[(x+\xi)^2 + (y-\eta)^2][(x-\xi)^2 + (y+\eta)^2]}{[(x-\xi)^2 + (y-\eta)^2][(x+\xi)^2 + (y+\eta)^2]}.</span> <span class="tex-math tex-display">u(x,y) = -\int_L \varphi(x_0,y_0)\frac{\partial G(x,y;\xi,\eta)}{\partial n}\,\mathrm{d}l + \iint_D f(\xi,\eta) G(x,y;\xi,\eta)\,\mathrm{d}A.</span> <span class="exam-errata">（勘误：积分变量不统一，<span class="tex-math">\varphi(x_0,y_0)</span> 应为 <span class="tex-math">\varphi(\xi,\eta)</span>（外法向导数对边界点 <span class="tex-math">(\xi,\eta) \in l</span> 取），积分域 <span class="tex-math">L</span> 即题干中的边界 <span class="tex-math">l</span>）</span></p>
<p>注：<span class="tex-math">\Delta_3 u = \dfrac{1}{r^2}\dfrac{\partial}{\partial r}\!\left(r^2\dfrac{\partial u}{\partial r}\right) + \dfrac{1}{r^2\sin\theta}\dfrac{\partial}{\partial\theta}\!\left(\sin\theta\dfrac{\partial u}{\partial\theta}\right) + \dfrac{1}{r^2\sin^2\theta}\dfrac{\partial^2 u}{\partial\varphi^2}</span>.</p>
</div>
