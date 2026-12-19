---
title: "2014 年春季学期数学物理方程（B）期末试卷（回忆版）及参考解答"
---

# 2014 年春季学期数学物理方程（B）期末试卷（回忆版）及参考解答

<div class="exam-links">

[试题](/math/equations-of-mathematical-physics/2014-spring-final-b) / [答案](/math/equations-of-mathematical-physics/2014-spring-final-b-answers) / **试题+答案** · [下载 PDF（98 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2014-spring-final-b-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2014-spring-final-b/2014-spring-final-b.tex)

</div>

## 一（16 分）

<div class="exam-body" v-pre>
<p>求下列偏微分方程的通解 <span class="tex-math">u = u(x, y)</span>：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\dfrac{\partial^2 u}{\partial x \partial y} = x^2 y</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">y\dfrac{\partial^2 u}{\partial x \partial y} + \dfrac{\partial u}{\partial x} = xy</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. 先对 <span class="tex-math">x</span> 进行积分得 <span class="tex-math tex-display">\frac{\partial u}{\partial y} = \frac{1}{3}x^3 y + f(y),</span> 再对 <span class="tex-math">y</span> 进行积分得 <span class="tex-math tex-display">u = \frac{1}{6}x^3 y^2 + \int f(y)\,\mathrm{d}y + G(x),</span> 整理得 <span class="tex-math tex-display">u = \frac{1}{6}x^3 y^2 + F(y) + G(x),</span> 其中 <span class="tex-math">G(x)</span>，<span class="tex-math">F(y)</span> 分别为关于 <span class="tex-math">x</span>，<span class="tex-math">y</span> 的任意函数。</p>
<p>2. 先令 <span class="tex-math">v(x, y) = \dfrac{\partial u}{\partial x}</span>，则原式化为 <span class="tex-math tex-display">y\frac{\partial v}{\partial y} + v = xy.</span> 这是一个非齐次方程，可以先解出齐次方程的通解，再找出非齐次方程的特解，最后叠加得到最终解。其中齐次方程为 <span class="tex-math tex-display">y\frac{\partial v}{\partial y} + v = 0,</span> 解得 <span class="tex-math tex-display">v(x, y) = \frac{f(x)}{y},</span> 其中 <span class="tex-math">f(x)</span> 为关于 <span class="tex-math">x</span> 的任意函数。非齐次方程 <span class="tex-math">y\frac{\partial v}{\partial y} + v = xy</span> 的一个特解为 <span class="tex-math tex-display">g = \frac{1}{2}xy.</span> 叠加得到 <span class="tex-math tex-display">v(x, y) = \frac{f(x)}{y} + \frac{1}{2}xy.</span> 再解出 <span class="tex-math">u(x, y)</span>： <span class="tex-math tex-display">u(x, y) = \frac{F(x)}{y} + \frac{1}{4}x^2 y + G(x),</span> <span class="exam-errata">（勘误：此处及下句的 <span class="tex-math">G(x)</span> 应为 <span class="tex-math">G(y)</span>）</span> 其中 <span class="tex-math">F(x)</span>，<span class="tex-math">G(x)</span> 为任意函数。</p>
</div>

## 二（10 分）

<div class="exam-body" v-pre>
<p>求下列固有值问题的解，要求明确指出固有值及其所对应的固有函数： <span class="tex-math tex-display">\begin{cases}
x^2 y'' + x y' + \lambda x^2 y = 0, \quad (0 &lt; x &lt; 2),\\
|y(0)| &lt; +\infty,\ y'(2) = 0.
\end{cases}</span></p>
<p><strong>【解答】</strong> 由 S-L 定理：<span class="tex-math">q(x) = 0</span> 且无第一、三类边界条件，固有值可以取 <span class="tex-math">0</span>，则有 <span class="tex-math tex-display">x^2 y'' + x y' = 0,</span> 解得 <span class="tex-math tex-display">y_0 = C_1 \ln x + C_2.</span> 由于 <span class="tex-math">|y(0)| &lt; +\infty</span>，故 <span class="tex-math">C_1 = 0</span>，固有值和固有函数可以写成 <span class="tex-math tex-display">\lambda_0 = 0,\quad y_0 = 1.</span> 当 <span class="tex-math">\lambda &gt; 0</span> 时，分析可得：泛定方程为 <span class="tex-math">0</span> 阶 Bessel 方程，其通解为 <span class="tex-math tex-display">y(x) = A J_0(\omega x) + B N_0(\omega x).</span> 由于 <span class="tex-math">|y(0)| &lt; +\infty</span>，故 <span class="tex-math">B = 0</span>。再代入边界条件 <span class="tex-math">y'(2) = 0</span> 得 <span class="tex-math tex-display">J_0'(2\omega) = 0,</span> 此方程有无穷多个正实根，按从小到大依次记为 <span class="tex-math">\omega_1, \omega_2, \dots</span></p>
<p>综上，所有的固有值和固有函数分别为 <span class="tex-math tex-display">\begin{cases}
\lambda_0 = 0,\ \lambda_n = \omega_n^2,\ n = 1, 2, \dots\\
y_0 = 1,\ y_n(x) = J_0(\omega_n x),\ n = 1, 2, \dots
\end{cases}</span></p>
</div>

## 三（12 分）

<div class="exam-body" v-pre>
<p>求第一象限 <span class="tex-math">D = \{(x, y) \in \mathbb{R}^2 \mid x &gt; 0, y &gt; 0\}</span> 的第一边值问题的 Green 函数.</p>
<p><strong>【解答】</strong> 由镜像法可得： <span class="tex-math tex-display">M_1 = (\xi, \eta),\ M_2 = (-\xi, \eta),\ M_3 = (-\xi, -\eta),\ M_4 = (\xi, -\eta).</span> 记 <span class="tex-math">M = (x, y)</span>，可得 Green 函数 <span class="tex-math tex-display">G = \frac{1}{2\pi}\ln\frac{1}{r(M, M_1)} - \frac{1}{2\pi}\ln\frac{1}{r(M, M_2)} + \frac{1}{2\pi}\ln\frac{1}{r(M, M_3)} - \frac{1}{2\pi}\ln\frac{1}{r(M, M_4)},</span> 即 <span class="tex-math tex-display">G = \frac{1}{4\pi}\ln\frac{[(x + \xi)^2 + (y - \eta)^2][(x - \xi)^2 + (y + \eta)^2]}{[(x - \xi)^2 + (y - \eta)^2][(x + \xi)^2 + (y + \eta)^2]}.</span></p>
</div>

## 四（12 分）

<div class="exam-body" v-pre>
<p>用积分变换法求解下列方程： <span class="tex-math tex-display">\begin{cases}
u_t = a^2 u_{xx} + u, \quad (-\infty &lt; x &lt; +\infty, t &gt; 0),\\
u(0, x) = \varphi(x).
\end{cases}</span></p>
<p><strong>【解答】</strong> 显然，此题应使用 Fourier 变换法求解，变换如下： <span class="tex-math tex-display">\frac{\partial \bar{u}}{\partial t} = -\lambda^2 a^2 \bar{u} + \bar{u},\qquad
\bar{u}|_{t=0} = \bar{\varphi}(\lambda).</span> 解得 <span class="tex-math tex-display">\bar{u} = \bar{\varphi}(\lambda)\,\mathrm{e}^{(1 - \lambda^2 a^2)t}.</span> 逆变换过程如下： <span class="tex-math tex-display">\begin{aligned}
u &amp;= \varphi(x) * F^{-1}\bigl[\mathrm{e}^{(1 - \lambda^2 a^2)t}\bigr]
 = \mathrm{e}^t \varphi(x) * F^{-1}\bigl[\mathrm{e}^{-\lambda^2 a^2 t}\bigr]\\
&amp;= \mathrm{e}^t [\varphi(x)] * \Bigl[\frac{1}{2a\sqrt{\pi t}}\mathrm{e}^{-\frac{x^2}{4a^2 t}}\Bigr]
 = \frac{\mathrm{e}^t}{2a\sqrt{\pi t}}\int_{-\infty}^{+\infty} \mathrm{e}^{-\frac{(x - \xi)^2}{4a^2 t}}\varphi(\xi)\,\mathrm{d}\xi.
\end{aligned}</span> 注：Fourier 逆变换 <span class="tex-math tex-display">F^{-1}\bigl[\mathrm{e}^{-\lambda^2 a^2 t}\bigr] = \frac{1}{2a\sqrt{\pi t}}\mathrm{e}^{-\frac{x^2}{4a^2 t}}</span> 十分常见，应该会计算或者直接记住。</p>
</div>

## 五（15 分）

<div class="exam-body" v-pre>
<p>用分离变量法求解下列方程： <span class="tex-math tex-display">\begin{cases}
\Delta_2 u = 0, \quad (r &lt; 2),\\
u|_{r=2} = \sin\theta + 2\sin 5\theta - 7\cos 4\theta.
\end{cases}</span></p>
<p><strong>【解答】</strong> 极坐标系下 <span class="tex-math tex-display">\Delta_2 u = \frac{1}{r}\frac{\partial}{\partial}\Bigl(r\frac{\partial u}{\partial r}\Bigr) + \frac{1}{r^2}\frac{\partial^2 u}{\partial \theta^2}.</span> <span class="exam-errata">（勘误：第一项分母漏写 <span class="tex-math">r</span>，应为 <span class="tex-math">\frac{\partial}{\partial r}</span>）</span> 令 <span class="tex-math">u(r, \theta) = R(r)\Theta(\theta)</span>，分离变量得到固有值问题 <span class="tex-math tex-display">\begin{cases}
\Theta'' + \lambda\Theta = 0,\\
\Theta(\theta + 2\pi) = \Theta(\theta),
\end{cases}</span> 以及常微分方程 <span class="tex-math tex-display">r^2 R'' + r R' - n^2 R = 0.</span> 解固有值问题得 <span class="tex-math tex-display">\begin{cases}
\lambda_n = n^2,\ n = 1, 2, \dots\\
\Theta_n(\theta) = A_n\cos(n\theta) + B_n\sin(n\theta).
\end{cases}</span> 将 <span class="tex-math">\lambda_n</span> 代入关于 <span class="tex-math">r</span> 的常微分方程 <span class="tex-math">r^2 R'' + r R' - n^2 R = 0</span> 得 <span class="tex-math tex-display">\begin{cases}
R_0 = C_0 + D_0\ln r,\\
R_n = C_n r^n + D_n r^{-n}.
\end{cases}</span> 考虑到圆内问题需满足 <span class="tex-math">|R(0)| &lt; +\infty</span>，取 <span class="tex-math tex-display">R_n = r^n,\quad n = 0, 1, 2, \dots</span> 叠加得到 <span class="tex-math tex-display">u = \sum_{n=0}^{\infty}\bigl(A_n\cos(n\theta) + B_n\sin(n\theta)\bigr)r^n
 = A_0 + \sum_{n=1}^{\infty}\bigl(A_n\cos(n\theta) + B_n\sin(n\theta)\bigr)r^n,</span> <span class="tex-math tex-display">u(2, \theta) = A_0 + \sum_{n=1}^{+\infty}2^n\bigl(A_n\cos(n\theta) + B_n\sin(n\theta)\bigr) = \sin\theta + 2\sin 5\theta - 7\cos 4\theta.</span> 对比系数可得到 <span class="tex-math tex-display">B_1 = \frac{1}{2},\ B_5 = \frac{1}{16},\ A_4 = -\frac{7}{16},\ \text{其余的 } A_n, B_n \text{ 为 } 0.</span> 代入得 <span class="tex-math tex-display">u(r, \theta) = \frac{1}{2}r\sin\theta + \frac{1}{16}r^5\sin 5\theta - \frac{7}{16}r^4\cos 4\theta.</span></p>
</div>

## 六（15 分）

<div class="exam-body" v-pre>
<p>用分离变量法求解下列方程： <span class="tex-math tex-display">\begin{cases}
u_{tt} = 4u_{xx}, \quad (0 &lt; x &lt; 1, t &gt; 0),\\
u(t, 0) = 0,\ u(t, 1) = 1,\\
u(0, x) = \varphi(x) + x,\ u_t(0, x) = \delta\bigl(x - \frac{1}{2}\bigr).
\end{cases}</span></p>
<p><strong>【解答】</strong> 令 <span class="tex-math">u = w + x</span>，则 <span class="tex-math">w</span> 满足的方程如下： <span class="tex-math tex-display">\begin{cases}
w_{tt} = 4w_{xx},\ 0 &lt; x &lt; 1,\ t &gt; 0,\\
w(t, 0) = w(t, 1) = 0,\\
w(0, x) = \varphi(x),\ w_t(0, x) = \delta\bigl(x - \frac{1}{2}\bigr).
\end{cases}</span> 令 <span class="tex-math">w(t, x) = T(t)X(x)</span>，则分离变量得固有值问题 <span class="tex-math tex-display">\begin{cases}
X'' + \lambda X = 0,\\
X(0) = X(1) = 0,
\end{cases}</span> 以及常微分方程 <span class="tex-math tex-display">T'' + 4\lambda T = 0.</span> 解固有值问题得 <span class="tex-math tex-display">\begin{cases}
\lambda_n = n^2\pi^2,\\
X_n = \sin(n\pi x),\ n = 1, 2, \dots
\end{cases}</span> 将 <span class="tex-math">\lambda_n</span> 代入常微分方程中得 <span class="tex-math tex-display">T_n = A_n\cos(2n\pi t) + B_n\sin(2n\pi t).</span> 叠加得 <span class="tex-math tex-display">w(t, x) = \sum_{n=1}^{+\infty}\bigl[A_n\cos(2n\pi t) + B_n\sin(2n\pi t)\bigr]\sin(n\pi x).</span> 代入边界条件得 <span class="tex-math tex-display">w(0, x) = \sum_{n=1}^{+\infty}A_n\sin(n\pi x) = \varphi(x),</span> 模平方为 <span class="tex-math tex-display">\int_0^1 \sin^2(n\pi x)\,\mathrm{d}x = \frac{1}{2},</span> 求出系数 <span class="tex-math">A_n</span> 为 <span class="tex-math tex-display">A_n = 2\int_0^1 \varphi(x)\sin(n\pi x)\,\mathrm{d}x.</span> 另有 <span class="tex-math tex-display">w_t(0, x) = 2\pi\sum_{n=1}^{+\infty}nB_n\sin(n\pi x) = \delta\Bigl(x - \frac{1}{2}\Bigr),</span> 求出系数 <span class="tex-math">B_n</span> 为 <span class="tex-math tex-display">B_n = \frac{1}{n\pi}\int_0^1 \delta\Bigl(x - \frac{1}{2}\Bigr)\sin(n\pi x)\,\mathrm{d}x
 = \frac{1}{n\pi}\sin\frac{n\pi}{2}
 = \begin{cases}
 0, &amp; n = 2k,\ k = 1, 2, \dots\\
 \dfrac{(-1)^k}{(2k+1)\pi}, &amp; n = 2k + 1,\ k = 0, 1, 2, \dots
 \end{cases}</span> 代入 <span class="tex-math">w</span> 的表达式得到 <span class="tex-math tex-display">\begin{aligned}
w(t, x) = {}&amp; 2\sum_{n=1}^{+\infty}\Bigl[\int_0^1 \varphi(x)\sin(n\pi x)\,\mathrm{d}x\Bigr]\cos(2n\pi t)\sin(n\pi x)\\
&amp;+ \frac{1}{\pi}\sum_{k=0}^{+\infty}\frac{(-1)^k}{2k + 1}\sin[2(2k + 1)\pi t]\sin(2k + 1)\pi x.
\end{aligned}</span> 最后得到 <span class="tex-math">u(t, x)</span>： <span class="tex-math tex-display">u(t, x) = w(t, x) + x.</span></p>
</div>

## 七（15 分）

<div class="exam-body" v-pre>
<p>用分离变量法求解下列方程： <span class="tex-math tex-display">\begin{cases}
u_{xx} + u_{yy} + u_{zz} = z, \quad (x^2 + y^2 + z^2 &lt; 1),\\
u|_{x^2 + y^2 + z^2 = 1} = 0
\end{cases}</span></p>
<p><strong>【解答】</strong> 本题是球坐标系下的非齐次问题，需要先寻找特解：在直角坐标系下的特解为 <span class="tex-math">v = \frac{1}{6}z^3</span>，转换到球坐标系下为 <span class="tex-math tex-display">v = \frac{1}{6}r^3\cos^3\theta.</span> 令 <span class="tex-math">u = w + \frac{1}{6}r^3\cos^3\theta</span>，则 <span class="tex-math">w</span> 满足的方程为 <span class="tex-math tex-display">\begin{cases}
\Delta_3 w = 0,\ r &lt; 1,\\
w|_{r=1} = -\frac{1}{6}\cos^3\theta,\ \bigl|w|_{r=0}\bigr| &lt; +\infty.
\end{cases}</span> 可见，这是一个轴对称的球内问题，其通解为 <span class="tex-math tex-display">w(r, \theta) = \sum_{n=0}^{+\infty}A_n r^n P_n(\cos\theta).</span> 代入边界条件 <span class="tex-math tex-display">w|_{r=1} = \sum_{n=0}^{+\infty}A_n P_n(\cos\theta) = -\frac{1}{6}\cos^3\theta.</span> 由于 <span class="tex-math tex-display">P_3(x) = \frac{1}{2}(5x^3 - 3x),\quad P_1(x) = x,</span> 对比可得 <span class="tex-math tex-display">A_3 = -\frac{1}{15},\ A_1 = -\frac{1}{10},\ \text{其余 } A_n = 0.</span> 回代得 <span class="tex-math tex-display">w(r, \theta) = -\frac{1}{10}r\cos\theta - \frac{1}{30}r^3(5\cos^3\theta - 3\cos\theta).</span> 最后得到 <span class="tex-math">u(r, \theta)</span>： <span class="tex-math tex-display">u(r, \theta) = \frac{1}{6}r^3\cos^3\theta + w(r, \theta)
 = -\frac{1}{10}r\cos\theta + \frac{1}{10}r^3\cos\theta
 = \frac{1}{10}(r^3 - r)\cos\theta.</span></p>
</div>

## 八（5 分）

<div class="exam-body" v-pre>
<p>求解下列定解问题： <span class="tex-math tex-display">\begin{cases}
4u_{xx} = u_{tt} + 2u_t + u, \quad (-\infty &lt; x &lt; +\infty, t &gt; 0),\\
u(0, x) = 2\cos x,\ u_t(0, x) = 2x.
\end{cases}</span> 提示：先对泛定方程进行变换成为一个较为简单的泛定方程，再根据初始条件进行求解.</p>
<p><strong>【解答】</strong> 此题涉及单变量微积分中的二阶常微分方程部分，建议大家稍微回忆一下这部分内容。</p>
<p>先进行变换 <span class="tex-math tex-display">v(t, x) = \mathrm{e}^t u(t, x),\ \text{即 } u(t, x) = \mathrm{e}^{-t}v(t, x),</span> 则有 <span class="tex-math tex-display">u_t = \mathrm{e}^{-t}(v_t - v),\quad
u_{tt} = \mathrm{e}^{-t}(v_{vv} - 2v_t + v),\quad
u_{xx} = \mathrm{e}^{-t}v_{xx}.</span> <span class="exam-errata">（勘误：上式 <span class="tex-math">v_{vv}</span> 应为 <span class="tex-math">v_{tt}</span>）</span> 边界条件为 <span class="tex-math tex-display">v(0, x) = u(0, x) = 2\cos x,\qquad
v_t(0, x) = u_t(0, x) + v(0, x) = 2x + 2\cos x.</span> 定解问题化为 <span class="tex-math tex-display">\begin{cases}
v_{tt} = 4v_{xx},\ -\infty &lt; x &lt; +\infty,\ t &gt; 0,\\
v(0, x) = 2\cos x,\ v_t(0, x) = 2x + 2\cos x.
\end{cases}</span> 由 d’Alembert 公式得（<span class="tex-math">a = 2</span>）： <span class="tex-math tex-display">\begin{aligned}
v(t, x) &amp;= \frac{1}{2}\bigl[2\cos(x + at) + 2\cos(x - at)\bigr] + \frac{1}{4}\int_{x-2t}^{x+2t}(2\xi + 2\cos\xi)\,\mathrm{d}\xi\\
&amp;= 2\cos x\cos at + \frac{1}{4}(\xi^2 + 2\sin\xi)\Big|_{x-2t}^{x+2t}\\
&amp;= 2\cos x\cos at + 2xt + \frac{1}{2}\bigl[\sin(x + 2t) - \sin(x - 2t)\bigr]\\
&amp;= (2\cos 2t + \sin 2t)\cos x + 2xt.
\end{aligned}</span> 最终得到 <span class="tex-math">u(t, x)</span>： <span class="tex-math tex-display">u(t, x) = \mathrm{e}^{-t}\bigl[(2\cos 2t + \sin 2t)\cos x + 2xt\bigr].</span></p>
<p><span class="blank"></span></p>
<p>参考公式：包括极坐标和球坐标下的 Laplace 算子表达式，Fourier 级数及其系数的公式，Laplace 和 Fourier 所有性质和变换公式及求解过程中用到的反变换公式，勒让德方程的固有值和固有函数以及勒让德函数 <span class="tex-math">n = 1</span><span style="color: red">[据上下文补]</span><span class="tex-math">\sim</span><span class="tex-math">5</span> 时的表达式.</p>
<p>注：本卷为考后回忆版本，未给具体公式内容，请同学自行参考其它卷子的相关公式.</p>
</div>
