---
title: "2005 年春季学期数学物理方程（A）期末试卷"
---

# 2005 年春季学期数学物理方程（A）期末试卷

<div class="exam-links">

**试题** / [答案](/math/equations-of-mathematical-physics/2005-spring-final-a-answers) / [试题+答案](/math/equations-of-mathematical-physics/2005-spring-final-a-with-answers) · [下载 PDF（45 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2005-spring-final-a.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2005-spring-final-a/2005-spring-final-a.tex)

</div>

## 一、填空题（30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">0 &lt; x_0 &lt; l</span>，<span class="tex-math">\delta(x - x_0)</span> 在 <span class="tex-math">[0, l]</span> 上按照正弦函数系 <span class="tex-math">\left\{\sin\dfrac{n\pi x}{l}\right\}</span> 的展开式为 <span class="tex-math tex-display">\delta(x - x_0) = \underline{\hspace{5cm}},</span> <span class="tex-math">\delta'(x - x_0)</span> 在 <span class="tex-math">[0, l]</span> 上按照余弦函数系 <span class="tex-math">\left\{\cos\dfrac{n\pi x}{l}\right\}</span> 的展开式为 <span class="tex-math tex-display">\delta'(x - x_0) = \underline{\hspace{5cm}}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\left(\dfrac{\partial}{\partial x} + \dfrac{\partial}{\partial y}\right)^2 \delta(x,y)</span> 的 Fourier 变换是 <span class="blank"></span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知 <span class="tex-math">f(x)</span> 的 Fourier 变换为 <span class="tex-math">\mathcal{F}[f(x)] = \dfrac{A}{2}\bigl(\delta(\lambda + \lambda_0) + \delta(\lambda - \lambda_0)\bigr)</span>，则 <span class="tex-math tex-display">f(x) = \underline{\hspace{4cm}}.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\Delta_2 u = f(x,y)</span> 在平面区域 <span class="tex-math">D: 0 &lt; \arg z &lt; \dfrac{1}{3}\pi</span> 内第一边值问题的 Green 函数是 <span class="blank"></span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>固有值问题 <span class="tex-math tex-display">\begin{cases}
y'' + \lambda y = 0,\quad (0 &lt; x &lt; 1), \\
y(0) = 0,\ y(1) = 0
\end{cases}</span> 的固有值为 <span class="blank"></span>，固有函数为 <span class="blank"></span>，固有函数的模平方为 <span class="blank"></span>.</p>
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
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10 分） <span class="tex-math tex-display">\begin{cases}
u_{xx} - u_{yy} + \cos x = 0,\quad (-\infty &lt; x, y &lt; +\infty), \\
u(x,0) = 0,\ u_y(x,0) = 4x.
\end{cases}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10 分） <span class="tex-math tex-display">\begin{cases}
3\dfrac{\partial^2 u}{\partial x^2} + 10\dfrac{\partial^2 u}{\partial x\partial y} + 3\dfrac{\partial^2 u}{\partial y^2} = 0,\quad (-\infty &lt; x &lt; +\infty,\ y &gt; 0), \\[6pt]
u\big|_{y=0} = 0,\ \left.\dfrac{\partial u}{\partial y}\right|_{y=0} = \varphi(x).
\end{cases}</span></p>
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
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15 分） <span class="tex-math tex-display">\begin{cases}
\Delta_2 u = x^2 - y^2,\quad (r^2 = x^2 + y^2 &lt; a^2), \\
\left.\left(\dfrac{\partial u}{\partial r} + u\right)\right|_{x^2+y^2=a^2} = 0.
\end{cases}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15 分） <span class="tex-math tex-display">\begin{cases}
\dfrac{\partial^2 u}{\partial t^2} = \dfrac{a^2}{r}\dfrac{\partial}{\partial r}\!\left(r\dfrac{\partial u}{\partial r}\right),\quad \bigl(t &gt; 0,\ 0 &lt; r = \sqrt{x^2 + y^2} &lt; b\bigr), \\[6pt]
u\big|_{r=0}\text{ 有界},\ \left.\dfrac{\partial u}{\partial r}\right|_{r=b} = 0, \\[6pt]
u\big|_{t=0} = \varphi(r),\ \left.\dfrac{\partial u}{\partial t}\right|_{t=0} = 0.
\end{cases}</span></p>
</dd>
</dl>
<p>注：<span class="tex-math">\displaystyle\int_0^{+\infty} \mathrm{e}^{-a^2 x^2}\cos bx\,\mathrm{d}x = \frac{\sqrt{\pi}}{2a}\mathrm{e}^{-\frac{b^2}{4a^2}},\quad (a &gt; 0)</span>.</p>
</div>
