---
title: "2005 年春季学期数学物理方程（A）期末试卷参考解答"
---

# 2005 年春季学期数学物理方程（A）期末试卷参考解答

<div class="exam-links">

[试题](/math/equations-of-mathematical-physics/2005-spring-final-a) / **答案** / [试题+答案](/math/equations-of-mathematical-physics/2005-spring-final-a-with-answers) · [下载 PDF（57 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2005-spring-final-a-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2005-spring-final-a/2005-spring-final-a.tex)

</div>

## 一、填空题（30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math tex-display">\delta(x - x_0) = \frac{2}{l}\sum_{n=1}^{+\infty} \sin\frac{n\pi}{l}x_0 \sin\frac{n\pi}{l}x;\qquad
\delta'(x - x_0) = \frac{2n\pi}{l^2}\sum_{n=1}^{+\infty} \sin\frac{n\pi}{l}x_0 \cos\frac{n\pi}{l}x.</span> <span class="exam-errata">（勘误：第二式中求和指标 <span class="tex-math">n</span> 应移入求和号内，即 <span class="tex-math">\dfrac{2\pi}{l^2}\sum_{n=1}^{+\infty} n\sin\dfrac{n\pi}{l}x_0 \cos\dfrac{n\pi}{l}x</span>）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\mathcal{F}\!\left[\left(\dfrac{\partial}{\partial x} + \dfrac{\partial}{\partial y}\right)^2 \delta(x,y)\right] = -(\lambda + \mu)^2</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">f(x) = \dfrac{A}{2\pi}\cos\lambda_0 x</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">G(z;z_0) = \dfrac{1}{2\pi}\ln\left|\dfrac{z^3 - \bar{z}_0^3}{z^3 - z_0^3}\right|</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\lambda_n = \left(\dfrac{2ns+1}{2}\pi\right)^2,\ n = 0, 1, 2, \cdots</span>；<span class="tex-math">y_n(x) = \sin\dfrac{2n+1}{2}\pi x</span>，<span class="tex-math">\|y_n(x)\|^2 = \dfrac{1}{2}</span>. <span class="exam-errata">（勘误：原文答案对应边界条件 <span class="tex-math">y(0) = 0,\ y'(1) = 0</span>（且 <span class="tex-math">2ns+1</span> 疑为 <span class="tex-math">2n+1</span>）；对本题 <span class="tex-math">y(0) = 0,\ y(1) = 0</span>，应为 <span class="tex-math">\lambda_n = (n\pi)^2</span>，<span class="tex-math">y_n(x) = \sin n\pi x</span>（<span class="tex-math">n = 1, 2, \cdots</span>），<span class="tex-math">\|y_n(x)\|^2 = \frac{1}{2}</span>）</span></p>
</dd>
</dl>
</div>

## 二、解下列初值问题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">u(t,x) = \ln(\mathrm{e}^x + t)</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">u(x,y) = -\cos x \cos y + \cos x + 4xy</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">u(x,y) = \dfrac{3}{8}\displaystyle\int_{x-3y}^{x-\frac{1}{3}y} \varphi(\xi)\,\mathrm{d}\xi</span>.</p>
</dd>
</dl>
</div>

## 三、解下列定解问题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">u(t,x) = \dfrac{1}{2\sqrt{\pi}}\displaystyle\int_0^t f(\tau,x) * \dfrac{\mathrm{e}^{-\frac{x^2}{4(t-\tau)} - h(t-\tau)}}{\sqrt{t-\tau}}\,\mathrm{d}\tau</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">u(r,\theta) = \left(\dfrac{r^4}{12} - \dfrac{a^3 + 4a^2}{12(a+2)}r^2\right)\cos 2\theta</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math tex-display">\varphi(r) = A_0 + \sum_{n=1}^{+\infty} A_n J_0(\omega_n r),\qquad
A_0 = \frac{2}{b^2}\int_0^b r\varphi(r)\,\mathrm{d}r,\qquad
A_n = \frac{2}{b^2 J_0^2(\omega_n b)}\int_0^b r\varphi(r) J_0(\omega_n r)\,\mathrm{d}r,</span> 其中 <span class="tex-math">\omega_n</span> 为方程 <span class="tex-math">J_1(\omega b) = 0</span> 的第 <span class="tex-math">n</span> 个正根，<span class="tex-math">n = 1, 2, \cdots</span>。 <span class="exam-errata">（勘误：此处只给出了初值 <span class="tex-math">\varphi(r)</span> 的展开式；原定解问题的解应为 <span class="tex-math">u(t,r) = A_0 + \sum_{n=1}^{+\infty} A_n \cos(a\omega_n t) J_0(\omega_n r)</span>）</span></p>
</dd>
</dl>
<p>注：<span class="tex-math">\displaystyle\int_0^{+\infty} \mathrm{e}^{-a^2 x^2}\cos bx\,\mathrm{d}x = \frac{\sqrt{\pi}}{2a}\mathrm{e}^{-\frac{b^2}{4a^2}},\quad (a &gt; 0)</span>.</p>
</div>
