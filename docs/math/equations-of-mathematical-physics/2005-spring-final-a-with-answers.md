---
title: "2005 年春季学期数学物理方程（A）期末试卷及参考解答"
---

# 2005 年春季学期数学物理方程（A）期末试卷及参考解答

<div class="exam-links">

[试题](/math/equations-of-mathematical-physics/2005-spring-final-a) / [答案](/math/equations-of-mathematical-physics/2005-spring-final-a-answers) / **试题+答案** · [下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2005-spring-final-a-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2005-spring-final-a/2005-spring-final-a.tex)

</div>

## 一、填空题（30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">0 &lt; x_0 &lt; l</span>，<span class="tex-math">\delta(x - x_0)</span> 在 <span class="tex-math">[0, l]</span> 上按照正弦函数系 <span class="tex-math">\left\{\sin\dfrac{n\pi x}{l}\right\}</span> 的展开式为 <span class="tex-math tex-display">\delta(x - x_0) = \underline{\hspace{5cm}},</span> <span class="tex-math">\delta'(x - x_0)</span> 在 <span class="tex-math">[0, l]</span> 上按照余弦函数系 <span class="tex-math">\left\{\cos\dfrac{n\pi x}{l}\right\}</span> 的展开式为 <span class="tex-math tex-display">\delta'(x - x_0) = \underline{\hspace{5cm}}.</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\delta(x - x_0) = \frac{2}{l}\sum_{n=1}^{+\infty} \sin\frac{n\pi}{l}x_0 \sin\frac{n\pi}{l}x;\qquad
\delta'(x - x_0) = \frac{2n\pi}{l^2}\sum_{n=1}^{+\infty} \sin\frac{n\pi}{l}x_0 \cos\frac{n\pi}{l}x.</span> <span class="exam-errata">（勘误：第二式中求和指标 <span class="tex-math">n</span> 应移入求和号内，即 <span class="tex-math">\dfrac{2\pi}{l^2}\sum_{n=1}^{+\infty} n\sin\dfrac{n\pi}{l}x_0 \cos\dfrac{n\pi}{l}x</span>）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\left(\dfrac{\partial}{\partial x} + \dfrac{\partial}{\partial y}\right)^2 \delta(x,y)</span> 的 Fourier 变换是 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\mathcal{F}\!\left[\left(\dfrac{\partial}{\partial x} + \dfrac{\partial}{\partial y}\right)^2 \delta(x,y)\right] = -(\lambda + \mu)^2</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知 <span class="tex-math">f(x)</span> 的 Fourier 变换为 <span class="tex-math">\mathcal{F}[f(x)] = \dfrac{A}{2}\bigl(\delta(\lambda + \lambda_0) + \delta(\lambda - \lambda_0)\bigr)</span>，则 <span class="tex-math tex-display">f(x) = \underline{\hspace{4cm}}.</span></p>
<p><strong>【解答】</strong> <span class="tex-math">f(x) = \dfrac{A}{2\pi}\cos\lambda_0 x</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\Delta_2 u = f(x,y)</span> 在平面区域 <span class="tex-math">D: 0 &lt; \arg z &lt; \dfrac{1}{3}\pi</span> 内第一边值问题的 Green 函数是 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">G(z;z_0) = \dfrac{1}{2\pi}\ln\left|\dfrac{z^3 - \bar{z}_0^3}{z^3 - z_0^3}\right|</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>固有值问题 <span class="tex-math tex-display">\begin{cases}
y'' + \lambda y = 0,\quad (0 &lt; x &lt; 1), \\
y(0) = 0,\ y(1) = 0
\end{cases}</span> 的固有值为 <span class="blank"></span>，固有函数为 <span class="blank"></span>，固有函数的模平方为 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\lambda_n = \left(\dfrac{2ns+1}{2}\pi\right)^2,\ n = 0, 1, 2, \cdots</span>；<span class="tex-math">y_n(x) = \sin\dfrac{2n+1}{2}\pi x</span>，<span class="tex-math">\|y_n(x)\|^2 = \dfrac{1}{2}</span>. <span class="exam-errata">（勘误：原文答案对应边界条件 <span class="tex-math">y(0) = 0,\ y'(1) = 0</span>（且 <span class="tex-math">2ns+1</span> 疑为 <span class="tex-math">2n+1</span>）；对本题 <span class="tex-math">y(0) = 0,\ y(1) = 0</span>，应为 <span class="tex-math">\lambda_n = (n\pi)^2</span>，<span class="tex-math">y_n(x) = \sin n\pi x</span>（<span class="tex-math">n = 1, 2, \cdots</span>），<span class="tex-math">\|y_n(x)\|^2 = \frac{1}{2}</span>）</span></p>
</dd>
</dl>
</div>

## 二、解下列初值问题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分） <span class="tex-math tex-display">\begin{cases}
\dfrac{\partial u}{\partial t} - \mathrm{e}^{-x}\dfrac{\partial u}{\partial x} = 0,\quad (t &gt; 0,\ -\infty &lt; x &lt; +\infty), \\[6pt]
u\big|_{t=0} = x.
\end{cases}</span></p>
<p><strong>【解答】</strong> <span class="tex-math">u(t,x) = \ln(\mathrm{e}^x + t)</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10 分） <span class="tex-math tex-display">\begin{cases}
u_{xx} - u_{yy} + \cos x = 0,\quad (-\infty &lt; x, y &lt; +\infty), \\
u(x,0) = 0,\ u_y(x,0) = 4x.
\end{cases}</span></p>
<p><strong>【解答】</strong> <span class="tex-math">u(x,y) = -\cos x \cos y + \cos x + 4xy</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10 分） <span class="tex-math tex-display">\begin{cases}
3\dfrac{\partial^2 u}{\partial x^2} + 10\dfrac{\partial^2 u}{\partial x\partial y} + 3\dfrac{\partial^2 u}{\partial y^2} = 0,\quad (-\infty &lt; x &lt; +\infty,\ y &gt; 0), \\[6pt]
u\big|_{y=0} = 0,\ \left.\dfrac{\partial u}{\partial y}\right|_{y=0} = \varphi(x).
\end{cases}</span></p>
<p><strong>【解答】</strong> <span class="tex-math">u(x,y) = \dfrac{3}{8}\displaystyle\int_{x-3y}^{x-\frac{1}{3}y} \varphi(\xi)\,\mathrm{d}\xi</span>.</p>
</dd>
</dl>
</div>

## 三、解下列定解问题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分） <span class="tex-math tex-display">\begin{cases}
u_t - u_{xx} + hu = f(t,x),\quad (t &gt; 0,\ -\infty &lt; x &lt; +\infty), \\
u(0,x) = 0.
\end{cases}</span></p>
<p><strong>【解答】</strong> <span class="tex-math">u(t,x) = \dfrac{1}{2\sqrt{\pi}}\displaystyle\int_0^t f(\tau,x) * \dfrac{\mathrm{e}^{-\frac{x^2}{4(t-\tau)} - h(t-\tau)}}{\sqrt{t-\tau}}\,\mathrm{d}\tau</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15 分） <span class="tex-math tex-display">\begin{cases}
\Delta_2 u = x^2 - y^2,\quad (r^2 = x^2 + y^2 &lt; a^2), \\
\left.\left(\dfrac{\partial u}{\partial r} + u\right)\right|_{x^2+y^2=a^2} = 0.
\end{cases}</span></p>
<p><strong>【解答】</strong> <span class="tex-math">u(r,\theta) = \left(\dfrac{r^4}{12} - \dfrac{a^3 + 4a^2}{12(a+2)}r^2\right)\cos 2\theta</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15 分） <span class="tex-math tex-display">\begin{cases}
\dfrac{\partial^2 u}{\partial t^2} = \dfrac{a^2}{r}\dfrac{\partial}{\partial r}\!\left(r\dfrac{\partial u}{\partial r}\right),\quad \bigl(t &gt; 0,\ 0 &lt; r = \sqrt{x^2 + y^2} &lt; b\bigr), \\[6pt]
u\big|_{r=0}\text{ 有界},\ \left.\dfrac{\partial u}{\partial r}\right|_{r=b} = 0, \\[6pt]
u\big|_{t=0} = \varphi(r),\ \left.\dfrac{\partial u}{\partial t}\right|_{t=0} = 0.
\end{cases}</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\varphi(r) = A_0 + \sum_{n=1}^{+\infty} A_n J_0(\omega_n r),\qquad
A_0 = \frac{2}{b^2}\int_0^b r\varphi(r)\,\mathrm{d}r,\qquad
A_n = \frac{2}{b^2 J_0^2(\omega_n b)}\int_0^b r\varphi(r) J_0(\omega_n r)\,\mathrm{d}r,</span> 其中 <span class="tex-math">\omega_n</span> 为方程 <span class="tex-math">J_1(\omega b) = 0</span> 的第 <span class="tex-math">n</span> 个正根，<span class="tex-math">n = 1, 2, \cdots</span>。 <span class="exam-errata">（勘误：此处只给出了初值 <span class="tex-math">\varphi(r)</span> 的展开式；原定解问题的解应为 <span class="tex-math">u(t,r) = A_0 + \sum_{n=1}^{+\infty} A_n \cos(a\omega_n t) J_0(\omega_n r)</span>）</span></p>
</dd>
</dl>
<p>注：<span class="tex-math">\displaystyle\int_0^{+\infty} \mathrm{e}^{-a^2 x^2}\cos bx\,\mathrm{d}x = \frac{\sqrt{\pi}}{2a}\mathrm{e}^{-\frac{b^2}{4a^2}},\quad (a &gt; 0)</span>.</p>
</div>
