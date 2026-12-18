---
title: "2020 年春季学期微分方程 II（H）期中试卷"
---

# 2020 年春季学期微分方程 II（H）期中试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/pdf/2020-spring-midterm-h.pdf) · [⬇️ 下载 PDF（50 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2020-spring-midterm-h.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2020-spring-midterm-h/2020-spring-midterm-h.tex)

</div>

<div class="exam-body" v-pre>
<p>说明：请完成不少于五个题，成绩取分数最高的五个题之和；开卷考试。</p>
<dl class="exam-list">
<dt><span>20 分</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Let <span class="tex-math">\Omega=B(0,\frac12)=\{x\in\mathbb{R}^n:\ |x|&lt;1/2\}</span> be a ball of radius <span class="tex-math">1/2</span> in <span class="tex-math">\mathbb{R}^n</span>. Consider the function <span class="tex-math">u(x)=\log|\log|x||</span>. Such a function is smooth in the domain <span class="tex-math">\Omega\setminus\{0\}</span> but approaches <span class="tex-math">\infty</span> as <span class="tex-math">|x|</span> goes to zero. Whether <span class="tex-math">u(x)</span> belongs to some Sobolev space <span class="tex-math">W^{1,p}(\Omega)</span>? If so, for which values of <span class="tex-math">p</span> does <span class="tex-math">u(x)</span> belong to Sobolev space <span class="tex-math">W^{1,p}(\Omega)</span>?</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Let <span class="tex-math">\Omega=\{0&lt;x&lt;1,\ 0&lt;y&lt;x^4\}</span>. Show that the function <span class="tex-math">u(x,y)=1/x</span> belongs to <span class="tex-math">H^1(\Omega)</span>, but does not belong to <span class="tex-math">L^5(\Omega)</span>. Is this consistent with the Sobolev embedding theorem?</p>
</dd>
</dl>
</dd>
<dt><span>20 分</span></dt>
<dd>
<p>Let <span class="tex-math">\Omega\subset\mathbb{R}^n</span> be a bounded open set. Prove the following properties of Sobolev spaces.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Let <span class="tex-math">u\in W^{1,p}(\Omega)</span> and <span class="tex-math">v\in W^{1,q}_0(\Omega)</span>, where <span class="tex-math">1&lt;p,q&lt;\infty</span> satisfies <span class="tex-math">\frac1p+\frac1q=1</span>. Then <span class="tex-math tex-display">\int_\Omega D^\alpha u v\,\mathrm{d}x=-\int_\Omega uD^\alpha v\,\mathrm{d}x,\qquad |\alpha|=1.</span></p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Assume <span class="tex-math">u\in W^{1,p}_0(\Omega)</span>, <span class="tex-math">1\le p&lt;\infty</span>. Let <span class="tex-math">\bar u</span> be the zero extension of <span class="tex-math">u</span> to <span class="tex-math">\mathbb{R}^n\setminus\Omega</span> i.e., we define <span class="tex-math tex-display">\bar u(x):=\begin{cases} u(x), &amp; x\in\Omega\\ 0, &amp; x\in\mathbb{R}^n\setminus\Omega\end{cases}</span> Show that <span class="tex-math">\bar u\in W^{1,p}_0(\tilde\Omega)</span> for any open set <span class="tex-math">\tilde\Omega</span> satisfying <span class="tex-math">\Omega\subset\subset\tilde\Omega</span>.</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>Given two nonnegative functions <span class="tex-math">u,v\in W^{1,p}(\Omega)</span>, we define <span class="tex-math">\omega(x)=\min\{u(x),v(x)\}</span> for <span class="tex-math">x\in\Omega</span>. Then <span class="tex-math">\omega\in W^{1,p}(\Omega)</span>.</p>
</dd>
</dl>
</dd>
<dt><span>20 分</span></dt>
<dd>
<p>Let <span class="tex-math">B=B(0,1)</span> be an open unit ball centered at the origin, and denote <span class="tex-math">B^+=B\cap\{x_n&gt;0\}</span> and <span class="tex-math">B^-=B\cap\{x_n&lt;0\}</span>. Given <span class="tex-math">u\in W^{1,p}(B^+)</span>, <span class="tex-math">1\le p\le\infty</span>, we consider the reflection of <span class="tex-math">u</span> across the plane <span class="tex-math">\{x_n=0\}</span>, i.e., we set <span class="tex-math tex-display">\bar u(x):=\begin{cases} u(x), &amp; x\in B^+\\ u(x_1,\cdots,x_{n-1},-x_n), &amp; x\in B^-\end{cases}</span> Show that <span class="tex-math">\bar u\in W^{1,p}(B)</span> and <span class="tex-math tex-display">\|\bar u\|_{W^{1,p}(B)}\le 2\|u\|_{W^{1,p}(B^+)}.</span> (Hint: write down the weak derivatives of <span class="tex-math">\bar u</span>; you may need to use a cut-off function.)</p>
</dd>
<dt><span>20 分</span></dt>
<dd>
<p>Let <span class="tex-math">\Omega\subset\mathbb{R}^n</span> be a bounded open set with a <span class="tex-math">C^1</span> boundary.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Show that <span class="tex-math">H^2(\Omega)\subset\subset H^1(\Omega)</span> (Hint: use the fact <span class="tex-math">H^1(\Omega)\subset\subset L^2(\Omega)</span>).</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>For any <span class="tex-math">\varepsilon&gt;0</span>, prove that there exists a constant <span class="tex-math">C_\varepsilon&gt;0</span> such that <span class="tex-math tex-display">\|Du\|_{L^2(\Omega)}\le\varepsilon\|u\|_{H^2(\Omega)}+C_\varepsilon\|u\|_{L^2(\Omega)}</span> holds for all <span class="tex-math">u\in H^2(\Omega)</span>, by a contradiction argument based on the compact embedding in item (a).</p>
</dd>
</dl>
</dd>
<dt><span>20 分</span></dt>
<dd>
<p>Let <span class="tex-math">\Omega\subset\mathbb{R}^n</span> be a bounded open set with <span class="tex-math">C^1</span> boundary <span class="tex-math">\partial\Omega</span>. Assume that <span class="tex-math">a^{ij},b^i,c\in L^\infty(\Omega)</span> and <span class="tex-math tex-display">a^{ij}=a^{ji}\quad (i,j=1,\cdots,n),\qquad (a^{ij}(x))\ge\theta\mathrm{I}&gt;0\ \text{a.e. } x\in\Omega.</span> Let <span class="tex-math">L</span> denote a second-order elliptic partial differential operator of divergence form <span class="tex-math tex-display">Lu=-\sum_{i,j=1}^n\bigl(a^{ij}(x)u_{x_i}\bigr)_{x_j}+\sum_{i=1}^n b^i(x)u_{x_i}+c(x)u.</span> Suppose that the uniqueness of weak solution to the following Dirichlet boundary value problem <span class="tex-math tex-display">\begin{equation}
\tag{1}
\begin{cases} Lu=f &amp; \text{in } \Omega\\ u=g &amp; \text{on } \partial\Omega\end{cases}
\end{equation}</span> holds for each <span class="tex-math">f\in H^{-1}(\Omega)</span> and <span class="tex-math">g\in H^1(\Omega)</span>. Show that there exists a constant <span class="tex-math">C&gt;0</span> such that the unique weak solution <span class="tex-math">u\in H^1(\Omega)</span> of (1) satisfies <span class="tex-math tex-display">\|u\|_{H^1(\Omega)}\le C\bigl(\|f\|_{H^{-1}(\Omega)}+\|g\|_{H^1(\Omega)}\bigr).</span></p>
</dd>
<dt><span>20 分</span></dt>
<dd>
<p>Let <span class="tex-math">\Omega\subset\mathbb{R}^n</span> be a bounded open set. Assume that <span class="tex-math">a^{ij},b^i,c\in L^\infty(\Omega)</span> and <span class="tex-math tex-display">a^{ij}=a^{ji}\quad (i,j=1,\cdots,n),\qquad (a^{ij}(x))\ge\theta\mathrm{I}&gt;0\ \text{a.e. } x\in\Omega.</span> Let <span class="tex-math">L</span> denote a second-order elliptic partial differential operator of divergence form <span class="tex-math tex-display">Lu=-\sum_{i,j=1}^n\bigl(a^{ij}(x)u_{x_i}\bigr)_{x_j}+\sum_{i=1}^n b^i(x)u_{x_i}+c(x)u.</span> Prove that either (<span class="tex-math">\alpha</span>) for each <span class="tex-math">f\in H^{-1}(\Omega)</span> there exists a unique weak solution of <span class="tex-math tex-display">\begin{cases} Lu=f &amp; \text{in } \Omega\\ u=0 &amp; \text{on } \partial\Omega,\end{cases}</span> or else (<span class="tex-math">\beta</span>) there exists a nonzero weak solution of <span class="tex-math tex-display">\begin{cases} Lu=0 &amp; \text{in } \Omega\\ u=0 &amp; \text{on } \partial\Omega.\end{cases}</span></p>
</dd>
</dl>
</div>
