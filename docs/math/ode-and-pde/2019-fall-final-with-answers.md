---
title: "2019 年秋季学期微分方程 I 期末试卷及参考解答"
---

# 2019 年秋季学期微分方程 I 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/ode-and-pde/2019-fall-final) / [答案](/math/ode-and-pde/2019-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/ode-and-pde/pdf/2019-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（96 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/ode-and-pde/pdf/2019-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/ode-and-pde/latex/2019-fall-final/2019-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p><span>考试日期：2020 年 1 月 14 日授课教师：张永兵</span></p>
</div>
</div>

## 一、简答题（只需结果，每小题 5 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>设 <span class="tex-math">\Phi(x) = \Phi(|x|)</span> 为 <span class="tex-math">\mathbb{R}^3 - \{0\}</span> 上的调和函数，并且 <span class="tex-math tex-display">\lim_{r := |x| \to \infty} \Phi(x) = 0, \qquad \int_{\partial B_R(0)} \frac{\partial \Phi}{\partial r}\, dS = -1.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>给出 <span class="tex-math">\Phi(x),\, x \in \mathbb{R}^3 - \{0\}</span> 具体表达式。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\Phi(x) = \frac{1}{4\pi|x|}, \quad x \ne 0.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">f \in C_0^\infty(\mathbb{R}^3)</span>，给出 <span class="tex-math">\triangle u = f</span> 的一个有界解 <span class="tex-math">u(x)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">u(x) = -\int_{\mathbb{R}^3} \Phi(x-y)f(y)\,dy = -\int_{\mathbb{R}^3} \frac{f(y)}{4\pi|x-y|}\,dy.</span></p>
</dd>
</dl>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>设 <span class="tex-math">x = (x_1, x_2, x_3) \in \mathbb{R}_+^3,\, \widetilde{x} = (x_1, x_2, -x_3),\, g \in C_0^\infty(\partial \mathbb{R}_+^3)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>给出 <span class="tex-math">\mathbb{R}_+^3</span> 上拉普拉斯算子的 Green 函数 <span class="tex-math">G(x,y)</span> 以及 <span class="tex-math">\frac{\partial G}{\partial y_3}</span> 的表达式。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
  G(x,y) &amp;= \frac{1}{4\pi|y-x|} - \frac{1}{4\pi|y-\widetilde{x}|}, \quad x,y \in \partial\mathbb{R}_+^3, \qquad\text{\textcolor{#1f4fbf}{[手写：3分]}} \\[3pt]
  \frac{\partial G}{\partial y_3} &amp;= -\frac{1}{4\pi}\left[\frac{y_3 - x_3}{|y-x|^3} - \frac{y_3 + x_3}{|y-\widetilde{x}|^3}\right]. \qquad\text{\textcolor{#1f4fbf}{[手写：2分]}}
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给出 <span class="tex-math">\begin{cases} \triangle u = 0, &amp; \text{in } \mathbb{R}_+^3 \\ u = g, &amp; \text{on } \partial \mathbb{R}_+^3 \end{cases}</span> 的一个解 <span class="tex-math">u(x)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">u(x) = -\int_{\partial\mathbb{R}_+^n} g(y)\frac{\partial G}{\partial\nu}\,dS_y = \frac{x_3}{2\pi}\int_{\partial\mathbb{R}_+^n} \frac{g(y)}{|y-x|^3}\,dy. \tag*{\textcolor{#1f4fbf}{[手写：5分]}}</span> <span style="color: blue!65!black">（原件于前式 <span class="tex-math">-\int_{\partial\mathbb{R}_+^n} g(y)\frac{\partial G}{\partial\nu}\,dS_y</span> 下方另有手写：3分）</span></p>
</dd>
</dl>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>定义 <span class="tex-math">\Phi(x,t) = \frac{1}{(4\pi t)^{\frac{n}{2}}} e^{-\frac{|x|^2}{4t}},\, x \in \mathbb{R}^n,\, t &gt; 0</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>分别计算 <span class="tex-math">\frac{\partial \Phi}{\partial t}</span> 与 <span class="tex-math">\triangle_x \Phi</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\Phi_t = \triangle\Phi = \left(-\frac{n}{2t} + \frac{|x|^2}{4t^2}\right)\Phi(x,t).</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给出初值问题 <span class="tex-math">\begin{cases} u_t - \triangle_x u = 0, &amp; \text{in } \mathbb{R}^n \times (0,\infty) \\ u = g, &amp; \text{on } \mathbb{R}^n \times \{t = 0\} \end{cases}</span> 的一个解 <span class="tex-math">u(x,t)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">u(x,t) = \int_{\mathbb{R}^n}\Phi(x-y,t)g(y)\,dy = \frac{1}{(4\pi t)^{n/2}}\int_{\mathbb{R}^n} e^{-\frac{|x-y|^2}{4t}}g(y)\,dy, \quad x \in \mathbb{R}^n,\, t &gt; 0.</span></p>
</dd>
</dl>
</dd>
</dl>
<h2 class="unnumbered" id="二1510-分">二（<span class="tex-math">15+10</span> 分）</h2>
<p>设 <span class="tex-math">a, b, h, l</span> 为正常数，并且 <span class="tex-math">b &lt; l</span>。</p>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>求如下初边值问题的解 <span class="tex-math">u(t,x)</span> <span class="tex-math tex-display">\begin{cases}
    u_{tt} = a^2 u_{xx}, \quad t &gt; 0,\, 0 &lt; x &lt; l, \\
    u(t,0) = u(t,l) = 0, \\
    u_t(0,x) = 0, \\
    u(0,x) = \begin{cases}
      \dfrac{h}{b}x, &amp; 0 \le x \le b; \\[0.5em]
      \dfrac{h}{l-b}(l - x), &amp; b \le x \le l.
    \end{cases}
  \end{cases}</span></p>
<p><strong>【解答】</strong> （原参考解答此处标题为“题一解答”（原文如此），实为本大题第 1 小题。）</p>
<p>[1，5分] 令 <span class="tex-math tex-display">u(t,x) = T(t)X(x),</span> 由方程得 <span class="tex-math tex-display">\frac{T''}{a^2 T} = \frac{X''}{X} = -\lambda,</span> 对应固有值问题为 <span class="tex-math tex-display">\begin{cases}
    X'' + \lambda X = 0, \\
    X(0) = X(l) = 0.
  \end{cases}
  \tag*{\textcolor{#1f4fbf}{[手写：3分]}}</span> 固有值问题的解为 <span class="tex-math tex-display">X_n(x) = \sin\frac{n\pi x}{l}, \quad \lambda_n = \left(\frac{n\pi}{l}\right)^2, \quad n \ge 1. \tag*{\textcolor{#1f4fbf}{[手写：2分]}}</span></p>
<p>[2，5分] 相应的， <span class="tex-math tex-display">T_n(t) = C_n\cos\frac{an\pi t}{l} + D_n\sin\frac{an\pi t}{l}, \tag*{\textcolor{#1f4fbf}{[手写：2分]}}</span> 通解为 <span class="tex-math tex-display">u(t,x) = \sum_{n \ge 1}\left(C_n\cos\frac{an\pi t}{l} + D_n\sin\frac{an\pi t}{l}\right)\sin\frac{n\pi x}{l}.</span> 由 <span class="tex-math">u_t(0,x) = 0</span> 可知 <span class="tex-math">D_n = 0</span>，因此通解为 <span class="tex-math tex-display">u(t,x) = \sum_{n \ge 1} C_n\cos\frac{an\pi t}{l}\sin\frac{n\pi x}{l}. \tag*{\textcolor{#1f4fbf}{[手写：3分]}}</span></p>
<p>[3，5分] <span class="tex-math tex-display">u(0,x) =
  \begin{cases}
    \dfrac{h}{b}x, &amp; 0 \le x \le b; \\[8pt]
    \dfrac{h}{l-b}(l-x), &amp; b \le x \le l.
  \end{cases}</span> <span class="tex-math">\sum_{n \ge 1} C_n\sin\frac{n\pi x}{l} = u(0,x)</span> 两边同乘以 <span class="tex-math">\sin\frac{n\pi x}{l}</span> 积分得 <span class="tex-math tex-display">\frac{C_n l}{2} = \int_0^b \frac{h}{b}x\sin\frac{n\pi x}{l}\,dx + \int_b^l \frac{h}{l-b}(l-x)\sin\frac{n\pi x}{l}\,dx, \tag*{\textcolor{#1f4fbf}{[手写：2分]}}</span> 即 <span class="tex-math tex-display">\frac{C_n l}{2} = \frac{hl}{b(l-b)}\left(\frac{l}{n\pi}\right)^2 \sin\frac{n\pi b}{l},</span> 因此 <span class="tex-math tex-display">\boxed{u(t,x) = \frac{2hl^2}{b(l-b)\pi^2}\sum_{n=1}^{\infty}\frac{1}{n^2}\sin\frac{n\pi b}{l}\cos\frac{an\pi t}{l}\sin\frac{n\pi x}{l}.} \tag*{\textcolor{#1f4fbf}{[手写：3分]}}</span></p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>利用能量方法证明如上初边值问题的解唯一。</p>
<p><strong>【解答】</strong> 定义设 <span class="tex-math">u_1, u_2</span> 为两个解，定义 <span class="tex-math">w(t,x) = u_1 - u_2</span>。则 <span class="tex-math tex-display">\begin{cases}
    w_{tt} = a^2 w_{xx}, \quad t &gt; 0,\ x \in (0,l), \\
    w(t,0) = w(t,l) = 0, \\
    w(0,x) = w_t(0,x) = 0.
  \end{cases}
  \tag*{\textcolor{#1f4fbf}{[手写：2分]}}</span> 定义 <span class="tex-math tex-display">\boxed{E(t) = \frac{1}{2}\int_0^l (w_t^2 + a^2 w_x^2)\,dx} \tag*{\textcolor{#1f4fbf}{[手写：3分]}}</span> 则由 <span class="tex-math">w(0,x) = 0</span> 得 <span class="tex-math">w_x(0,x) = 0</span>，以及 <span class="tex-math">w_t(0,x) = 0</span>，<u>因此 <span class="tex-math">E(0) = 0</span>。</u> <span style="color: blue!65!black">[手写：2分]</span></p>
<p>由 <span class="tex-math">w(t,0) = w(t,l) = 0</span>，可知 <span class="tex-math">w_t(t,0) = w_t(t,l) = 0</span>。分部积分得 <span class="tex-math tex-display">\begin{align*}
  \frac{d}{dt}E(t) &amp;= \int_0^l (w_t w_{tt} + a^2 w_x w_{xt})\,dx \tag*{\textcolor{#1f4fbf}{[手写：3分]}} \\
  &amp;= \int_0^l w_t(w_{tt} - a^2 w_{xx})\,dx + a^2(w_x w_t)_0^l \\
  &amp;= 0.
\end{align*}</span> 因此 <span class="tex-math">w \equiv 0</span>，解唯一。</p>
</dd>
</dl>
</div>

## 三（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u \in C^2(U) \cap C(\overline{U})</span>。建立固有值问题，并利用固有值问题的解求解 <span class="tex-math tex-display">\begin{cases}
    \triangle_3 u = 0, &amp; \text{in } U := \{(x,y,z) \in \mathbb{R}^3 \mid x^2 + y^2 + z^2 &lt; 1\}, \\
    u = (1 + z)^2, &amp; \text{on } \partial U.
  \end{cases}</span></p>
<p><strong>【解答】</strong> [1，5分] Laplace 方程在球坐标下的轴对称边值问题：设轴对称函数 <span class="tex-math">u = u(r,\theta,\varphi) = u(r,\theta)</span> 满足 <span class="tex-math">\triangle_3 u = 0</span>，即 <span class="tex-math tex-display">\frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial u}{\partial r}\right) + \frac{1}{r^2\sin\theta}\frac{\partial}{\partial\theta}\left(\sin\theta\frac{\partial u}{\partial\theta}\right) = 0. \tag{1}</span> 令 <span class="tex-math">u(r,\theta) = R(r)\Theta(\theta)</span>，则分离变量得 <span class="tex-math tex-display">\frac{r^2\triangle_3 u}{u} = \frac{(r^2 R')'}{R} + \frac{1}{\sin\theta}\frac{(\sin\theta\Theta')'}{\Theta} = 0,</span> 因此 <span class="tex-math tex-display">\begin{cases}
    \dfrac{1}{\sin\theta}(\sin\theta\Theta')' + \lambda\Theta = 0, \\[8pt]
    (r^2 R')' - \lambda R = 0.
  \end{cases}</span> 从而建立固有值问题 <span class="tex-math tex-display">\begin{cases}
    \dfrac{1}{\sin\theta}(\sin\theta\Theta')' + \lambda\Theta = 0, \quad \theta \in (0,\pi) \\[8pt]
    |\Theta(0)| &lt; \infty, \quad |\Theta(\pi)| &lt; \infty.
  \end{cases}
  \tag*{\textcolor{#1f4fbf}{[手写：3分]}}</span> 【令 <span class="tex-math">x = \cos\theta,\, y(x) = \Theta(\arccos x)</span>，则它等价于 <span class="tex-math">\begin{cases} [(1-x^2)y']' + \lambda y = 0, &amp; -1 &lt; x &lt; 1, \\ |y(\pm 1)| &lt; \infty. \end{cases}</span> 其解为 <span class="tex-math">\begin{cases} \lambda_n = n(n+1), &amp; n = 0,1,2,\cdots, \\ X_n(x) = P_n(x). \end{cases}</span>】 当 <span class="tex-math">\lambda_n = n(n+1)</span> 时，有相应固有函数 <span class="tex-math tex-display">\Theta_n(\theta) = P_n(\cos\theta), \quad n = 0,1,2,\cdots \tag*{\textcolor{#1f4fbf}{[手写：2分]}}</span></p>
<p>[2，5分] 对于 <span class="tex-math">\lambda_n</span> 求解相应的关于 <span class="tex-math">R(r)</span> 的方程（欧拉方程） <span class="tex-math tex-display">r^2 R'' + 2r R' - n(n+1)R = 0</span> 得到通解 <span class="tex-math tex-display">R_n(r) = C_n r^n + D_n r^{-n-1}.</span> 球内问题通解为 <span class="tex-math tex-display">u(r,\theta) = \sum_{n=0}^{\infty} C_n r^n P_n(\cos\theta). \tag*{\textcolor{#1f4fbf}{[手写：3分]}}</span> <span class="tex-math tex-display">\begin{gather*}
  P_0 = 1, \quad P_1(\cos\theta) = \cos\theta, \quad P_2(\cos\theta) = \frac{1}{2}(3\cos^2\theta - 1). \\[4pt]
  (1+\cos\theta)^2 = \frac{4}{3} + 2\cos\theta + \frac{2}{3}P_2(\cos\theta) \\[4pt]
  \boxed{u = \frac{4}{3} + 2r\cos\theta + r^2\left(\cos^2\theta - \frac{1}{3}\right) = \frac{4}{3} + 2z + z^2 - \frac{1}{3}(x^2 + y^2 + z^2).} \tag*{\textcolor{#1f4fbf}{[手写：2分]}}
\end{gather*}</span></p>
</div>

## 四（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">U = \{(x,y) \in \mathbb{R}^2 \mid x^2 + y^2 &lt; 1,\, y &gt; 0\}</span>，<span class="tex-math">u \in C^2(U) \cap C(\overline{U})</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\begin{cases} \triangle_2 u = u_{xx} + u_{yy} = 0, &amp; \text{in } U \\ u = 0, &amp; \text{on } \partial U \cap \{y = 0\} \end{cases}</span> 的通解。</p>
<p><strong>【解答】</strong> [1，5分] <span class="tex-math tex-display">\begin{cases}
    \triangle_2 u = u_{rr} + \dfrac{1}{r}u_r + \dfrac{1}{r^2}u_{\theta\theta} = 0, \quad 0 \le r &lt; 1,\ 0 &lt; \theta &lt; \pi, \\[8pt]
    u = y(10 - 12y^2), \quad \text{on } \partial U.
  \end{cases}</span> 令 <span class="tex-math">u(r,\theta) = R(r)\Theta(\theta)</span>，代入方程得 <span class="tex-math tex-display">\frac{R'' + \frac{1}{r}R'}{R} + \frac{1}{r^2}\frac{\Theta''}{\Theta} = 0, \tag*{\textcolor{#1f4fbf}{[手写：2分]}}</span> 因此有固有值问题 <span class="tex-math tex-display">\begin{cases}
    \Theta'' + \lambda\Theta = 0, &amp; \theta \in (0,\pi) \\
    \Theta(0) = \Theta(\pi) = 0.
  \end{cases}
  \tag*{\textcolor{#1f4fbf}{[手写：3分]}}</span> 以及 <span class="tex-math tex-display">r^2 R'' + r R' - \lambda R = 0.</span></p>
<p>[2，5分] 因此 <span class="tex-math tex-display">\Theta_n(\theta) = \sin n\theta, \quad \lambda_n = n^2, \quad n \ge 1.</span> 相应有 <span class="tex-math tex-display">R_n(r) = A_n r^n + B_n r^{-n}, \tag*{\textcolor{#1f4fbf}{[手写：2分]}}</span> <span class="tex-math">B_n = 0</span>，通解为 <span class="tex-math tex-display">\boxed{u(r,\theta) = \sum_{n=1}^{\infty} A_n r^n \sin n\theta.} \tag*{\textcolor{#1f4fbf}{[手写：3分]}}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求解 <span class="tex-math">\begin{cases} \triangle_2 u = u_{xx} + u_{yy} = 0, &amp; \text{in } U \\ u = y(10 - 12y^2), &amp; \text{on } \partial U. \end{cases}</span></p>
<p><strong>【解答】</strong> [3，5分] <span class="tex-math tex-display">u|_{r=1} = \sin\theta(10 - 12\sin^2\theta).</span> 设 <span class="tex-math">u = A_1 r\sin\theta + A_2 r^2\sin 2\theta + A_3 r^3\sin 3\theta</span>，则 <span class="tex-math tex-display">\begin{align*}
  u|_{r=1} &amp;= A_1\sin\theta + A_2\sin 2\theta + A_3\sin\theta(3\cos^2\theta - \sin^2\theta) \tag*{\textcolor{#1f4fbf}{[手写：2分]}} \\
  &amp;= A_1\sin\theta + A_2\sin 2\theta + A_3\sin\theta(3 - 4\sin^2\theta) \\
  &amp;= \sin\theta(10 - 12\sin^2\theta)
\end{align*}</span> 因此 <span class="tex-math tex-display">A_1 = 1, \quad A_2 = 0, \quad A_3 = 3,</span> <span class="tex-math tex-display">\boxed{u = r\sin\theta + 3r^3\sin 3\theta = y + 3y(3x^2 - y^2).} \tag*{\textcolor{#1f4fbf}{[手写：3分]}}</span> <span style="color: blue!65!black">（原件底部手写批注：<span class="tex-math">10\sin\theta - 12r^3\sin 3\theta.</span>）</span></p>
</dd>
</dl>
</div>

## 五（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>设 <span class="tex-math">U \subset \mathbb{R}^n</span> 为有界开集，<span class="tex-math">u \in C^\infty(\overline{U})</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\triangle u = 0</span>，证明 <span class="tex-math tex-display">\max_{\partial U} |Du|^2 = \max_{\overline{U}} |Du|^2.</span></p>
<p><strong>【解答】</strong> 原参考解答未给出第五大题的完整解答，仅注：最后一题第一问是对 <span class="tex-math">|Du|^2</span> 求拉普拉斯然后用（下调和函数的）极大值原理，其他的 Evans 书上都有。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\begin{cases} \triangle u = f, &amp; \text{in } U \\ u = g, &amp; \text{on } \partial U. \end{cases}</span> 证明存在常数 <span class="tex-math">C(U,n) &gt; 0</span> 使得 <span class="tex-math tex-display">\max_{\overline{U}} |u| \le C(U,n)\left(\max_{\overline{U}} |f| + \max_{\partial U} |g|\right).</span></p>
</dd>
</dl>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>设 <span class="tex-math">u : \mathbb{R}^n \to \mathbb{R}</span> 为调和函数。记 <span class="tex-math">\omega_n</span> 为单位球体积。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>利用调和函数平均值公式证明 <span class="tex-math tex-display">\frac{\partial u}{\partial x_i}(x_0) = \frac{1}{\omega_n R^n} \int_{B_R(x_0)} \frac{\partial u}{\partial x_i}(y)\, dy.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">u \ge 0</span>。证明 <span class="tex-math">u</span> 为常值函数。</p>
</dd>
</dl>
</dd>
</dl>
</div>

### 参考公式

<div class="exam-body" v-pre>
<p>极坐标 <span class="tex-math">(r,\theta)</span> 下，<span class="tex-math">\triangle_2 u = u_{rr} + \frac{1}{r} u_r + \frac{1}{r^2} u_{\theta\theta}</span>。</p>
<p>球坐标 <span class="tex-math">(r,\theta,\varphi)</span> 下（其中 <span class="tex-math">(x,y,z) = (r\sin\theta\cos\varphi,\, r\sin\theta\sin\varphi,\, r\cos\theta)</span>）， <span class="tex-math tex-display">\triangle_3 u = \frac{1}{r^2} \frac{\partial}{\partial r}\left(r^2 \frac{\partial u}{\partial r}\right) + \frac{1}{r^2 \sin\theta} \frac{\partial}{\partial \theta}\left(\sin\theta \frac{\partial u}{\partial \theta}\right) + \frac{1}{r^2 \sin^2\theta} \frac{\partial^2 u}{\partial \varphi^2}.</span></p>
<p>Legendre 多项式的 Rodrigues 公式： <span class="tex-math tex-display">P_n(x) = \frac{1}{2^n n!} \frac{d^n}{dx^n}(x^2 - 1)^n, \quad n \ge 0.</span></p>
<p>最大值原理：设 <span class="tex-math">U \subset \mathbb{R}^n</span> 为有界开集，<span class="tex-math">u \in C^2(\overline{U})</span>，<span class="tex-math">\triangle u \ge 0</span> in <span class="tex-math">U</span>，则 <span class="tex-math tex-display">\max_{\overline{U}} u = \max_{\partial U} u.</span></p>
</div>
