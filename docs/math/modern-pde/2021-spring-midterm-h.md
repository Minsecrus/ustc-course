---
title: "2021 年春季学期微分方程 II（H）期中试卷"
---

# 2021 年春季学期微分方程 II（H）期中试卷

<div class="exam-links">

**试题** / [答案](/math/modern-pde/2021-spring-midterm-h-answers) / [试题+答案](/math/modern-pde/2021-spring-midterm-h-with-answers) · [下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2021-spring-midterm-h.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2021-spring-midterm-h/2021-spring-midterm-h.tex)

</div>

<div class="exam-body" v-pre>
<p>说明：在试卷正文中，我们始终假定 <span class="tex-math">\Omega\subset\mathbb{R}^n</span> 为有界集且具有 <span class="tex-math">C^1</span> 的边界 <span class="tex-math">\partial\Omega</span>．</p>
<dl class="exam-list">
<dt><span>15 分</span></dt>
<dd>
<p>Recall that for <span class="tex-math">u\in C^1(\bar\Omega)</span> the Gauss-Green theorem states that <span class="tex-math tex-display">\int_\Omega \frac{\partial u}{\partial x_i}dx=\int_{\partial\Omega}u(\nu\cdot e_i)d\sigma, \tag{1}</span> where <span class="tex-math">\nu</span> denotes the unit outward normal to <span class="tex-math">\partial\Omega</span>, <span class="tex-math">e_i</span> denotes the <span class="tex-math">i</span>th coordinate vector of <span class="tex-math">\mathbb{R}^n</span> and <span class="tex-math">d\sigma</span> is the area element on <span class="tex-math">\partial\Omega</span>.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Show that for any <span class="tex-math">u\in W^{1,p}(\Omega)</span>, <span class="tex-math">v\in W^{1,q}(\Omega)</span>, where <span class="tex-math">1&lt;p,q&lt;\infty</span> with <span class="tex-math">\frac1p+\frac1q=1</span>, we have the following Green’s formula <span class="tex-math tex-display">\int_\Omega u\frac{\partial v}{\partial x_i}dx=-\int_\Omega \frac{\partial u}{\partial x_i}v\,dx+\int_{\partial\Omega}uv(\nu\cdot e_i)d\sigma \tag{2}</span> where the value of <span class="tex-math">u,v</span> on the boundary <span class="tex-math">\partial\Omega</span> is viewed as the Trace of <span class="tex-math">u</span> and <span class="tex-math">v</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Similarly, we have <span class="tex-math tex-display">\int_\Omega u\Delta v\,dx=-\int_\Omega\langle Du,Dv\rangle dx+\int_{\partial\Omega}u\frac{\partial v}{\partial\nu}d\sigma \tag{3}</span> for any <span class="tex-math">u,v\in H^2(\Omega)</span>.</p>
</dd>
</dl>
</dd>
<dt><span>15 分</span></dt>
<dd>
<p>For <span class="tex-math">2\le p&lt;\infty</span>, apply the Green’s formula (2) to prove the interpolation inequality <span class="tex-math tex-display">\|Du\|^2_{L^p(\Omega)}\le C\|u\|_{L^p(\Omega)}\|D^2u\|_{L^p(\Omega)} \tag{6}</span> for <span class="tex-math">u\in W^{2,p}_0(\Omega)</span>, where <span class="tex-math">C&gt;0</span> is a constant independent of <span class="tex-math">u</span>.</p>
</dd>
<dt><span>15 分</span></dt>
<dd>
<p>Show that <span class="tex-math">H^1(\mathbb{R}^n)=H^1_0(\mathbb{R}^n)</span>.</p>
</dd>
<dt><span>20 分</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>叙述 Sobolev inequality for <span class="tex-math">p&gt;n</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>叙述 Rellich-Kondrachov Compactness Theorem 定理内容</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>Applying the fact <span class="tex-math">W^{1,p}(\Omega)\subset\subset L^p(\Omega)</span>, <span class="tex-math">1\le p\le\infty</span> to show <span class="tex-math">W^{2,p}(\Omega)\subset\subset W^{1,p}(\Omega)</span>.</p>
</dd>
</dl>
</dd>
<dt><span>15 分</span></dt>
<dd>
<p>Show that there exists a constant <span class="tex-math">C&gt;0</span> depending on <span class="tex-math">\Omega</span>, <span class="tex-math">n</span> and <span class="tex-math">1\le p&lt;\infty</span> such that <span class="tex-math tex-display">\|u\|_{W^{1,p}(\Omega)}\le C\left(\|Du\|_{L^p(\Omega)}+\|Tu\|_{L^p(\partial\Omega)}\right)</span> for any <span class="tex-math">u\in W^{1,p}(\Omega)</span>, where <span class="tex-math">T:W^{1,p}(\Omega)\to L^p(\partial\Omega)</span> denotes the trace operator.</p>
</dd>
<dt><span>15 分</span></dt>
<dd>
<p>Consider the bilinear form <span class="tex-math tex-display">B[u,v]=\int_\Omega\left(\sum_{i,j=1}^na^{ij}u_{x_i}v_{x_j}+\sum_{i=1}^nb^iu_{x_i}v+cuv\right)dx</span> for <span class="tex-math">u,v\in H^1_0(\Omega)</span>, where <span class="tex-math">a^{ij},b^i,c\in L^\infty(\Omega)</span>, <span class="tex-math">a^{ij}=a^{ji}</span> and <span class="tex-math">(a^{ij}(x))\ge\theta I&gt;0</span> a.e. <span class="tex-math">x\in\Omega</span>. Prove that there exist constants <span class="tex-math">\alpha,\beta&gt;0</span> and <span class="tex-math">\gamma\ge0</span> such that <span class="tex-math tex-display">\begin{align*}
|B[u,v]|&amp;\le\alpha\|u\|_{H^1_0(\Omega)}\|v\|_{H^1_0(\Omega)}, \qquad\text{(11)}\\
\beta\|u\|^2_{H^1_0(\Omega)}&amp;\le B[u,u]+\gamma\|u\|^2_{L^2(\Omega)}. \qquad\text{(12)}
\end{align*}</span> for all <span class="tex-math">u,v\in H^1_0(\Omega)</span>.</p>
</dd>
<dt><span>15 分</span></dt>
<dd>
<p>Let <span class="tex-math tex-display">Lu=-\sum_{i,j=1}^n\left(a^{ij}(x)u_{x_i}\right)_{x_j}+c(x)u, \tag{13}</span> where <span class="tex-math">a^{ij},c\in L^\infty(\Omega)</span>, <span class="tex-math">a^{ij}=a^{ji}</span> and <span class="tex-math">(a^{ij}(x))\ge\theta I&gt;0</span> a.e. <span class="tex-math">x\in\Omega</span>.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Show that there exists a constant <span class="tex-math">\mu\ge0</span> such that for each <span class="tex-math">f\in H^{-1}(\Omega)</span> and <span class="tex-math">g\in H^1(\Omega)</span>, the boundary-value problem <span class="tex-math tex-display">\begin{cases}
Lu=f &amp; \text{in } \Omega\\
u=g &amp; \text{on } \Omega,
\end{cases} \tag{14}</span> <span class="exam-errata">（勘误：式 (14) 边界条件原文作 on <span class="tex-math">\Omega</span>，应为 on <span class="tex-math">\partial\Omega</span>）</span> has a unique weak solution <span class="tex-math">u\in H^1(\Omega)</span>, provided that <span class="tex-math">c(x)\ge-\mu</span>, <span class="tex-math">x\in\Omega</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Show that the solution <span class="tex-math">u\in H^1(\Omega)</span> in (a) satisfies <span class="tex-math tex-display">\|u\|_{H^1(\Omega)}\le C\left(\|g\|_{H^1(\Omega)}+\|f\|_{H^{-1}(\Omega)}\right).</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
