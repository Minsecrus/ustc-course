---
title: "2020 年秋季学期微分方程 I 期末试卷"
---

# 2020 年秋季学期微分方程 I 期末试卷

<div class="exam-links">

[下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/ode-and-pde/pdf/2020-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/ode-and-pde/latex/2020-fall-final/2020-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<table>
<tbody>
<tr>
<td style="text-align: left;">授课教师：赵立丰</td>
</tr>
<tr>
<td style="text-align: left;">教材：谷超豪、李大潜</td>
</tr>
<tr>
<td style="text-align: left;">《数学物理方程》</td>
</tr>
</tbody>
</table>
<div class="center">
<p><span><strong>中 国 科 学 技 术 大 学</strong></span><br />
<span><strong>2020–2021秋季学期<u>微分方程I</u>期末试卷</strong></span></p>
</div>
<p><strong>注意：</strong>未按题目中规定的方法进行计算，不给分. 计算题只写结果不写过程，不给分. 所有题目中使用的定理、命题或者结论需要注明.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>(15分)用分离变量法解下列弦振动方程 <span class="tex-math tex-display">\begin{cases}
\partial_t^2 u - \partial_x^2 u = -2b\partial_t u + g(x,t), &amp; 0 &lt; x &lt; l,\ t &gt; 0, \\
u(0,t) = u(l,t) = 0, &amp; t \ge 0, \\
u(x,0) = u_t(x,0) = 0, &amp; 0 \le x \le l,
\end{cases}</span> 其中 <span class="tex-math">b &gt; 0</span> 是常数.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>(15分)用能量方法证明解的唯一性.</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>(15分)求解方程 <span class="tex-math tex-display">\begin{cases}
u_t = \Delta u + \vec{b} \cdot \nabla u, &amp; \text{in } \mathbb{R}^n \times [0,\infty) \\
u(x,0) = u_0(x)
\end{cases}</span> 其中 <span class="tex-math">\vec{b} = (1,1,\cdots,1)</span>. (提示：用 Fourier 变换方法或者其它方法.)</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>(5分)若 <span class="tex-math">u_0</span> 是可积函数，当 <span class="tex-math">t \to +\infty</span> 时，解的渐近性态如何？</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(10分)设 <span class="tex-math">u</span>，<span class="tex-math">v</span> 分别满足 <span class="tex-math">\mathbb{R}^3</span> 上的波动方程 <span class="tex-math">\partial_t^2 u - \Delta u = f(x,t)</span>，<span class="tex-math">\partial_t^2 v - \Delta v = (f 1_E)(x,t)</span>，其中 <span class="tex-math">E = \{(x,t) \mid |x| &gt; |t|\}</span>，<span class="tex-math">1_E(t,x)</span> 表示 <span class="tex-math">E</span> 上的示性函数. 并且 <span class="tex-math">u(0) = v(0)</span>，<span class="tex-math">\partial_t u(0) = \partial_t v(0)</span>. 证明：当 <span class="tex-math">|x| &gt; |t|</span> 时，<span class="tex-math">u(x,t) = v(x,t)</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">\Omega</span> 是 <span class="tex-math">\mathbb{R}^3</span> 中的有界区域并且边界是光滑的. 设 <span class="tex-math">x_0 \in \Omega</span>，<span class="tex-math">G(x,x_0)</span> 表示 <span class="tex-math">\Omega</span> 上的格林函数.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>(10分)证明格林函数是唯一的.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>(10分)证明：对于任意的 <span class="tex-math">x \in \Omega \setminus \{x_0\}</span>，<span class="tex-math">-\frac{1}{4\pi|x-x_0|} &lt; G(x,x_0) &lt; 0</span>.</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(20分)称函数 <span class="tex-math">u</span> 在 <span class="tex-math">\Omega \subset \mathbb{R}^3</span> 上是次调和的，如果在 <span class="tex-math">\Omega</span> 上 <span class="tex-math">\Delta u \ge 0</span>. 证明：<span class="tex-math">u \in C(\overline{\Omega}) \cap C^2(\Omega)</span> 是次调和的，当且仅当对于任意的球 <span class="tex-math">B(x_0,r) \subset \Omega</span>，有 <span class="tex-math tex-display">u(x_0) \le \frac{1}{4\pi r^2} \int_{|\omega|=1} u(x_0 + r\omega)\,dS(\omega).</span></p>
</dd>
</dl>
</div>
