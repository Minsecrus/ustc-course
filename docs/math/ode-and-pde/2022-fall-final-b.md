---
title: "2022 年秋季学期微分方程 I 期末试卷（B 卷）"
---

# 2022 年秋季学期微分方程 I 期末试卷（B 卷）

<div class="exam-links">

[下载 PDF（65 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/ode-and-pde/pdf/2022-fall-final-b.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/ode-and-pde/latex/2022-fall-final-b/2022-fall-final-b.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>注意：</strong>1. 计算题只写结果不写过程，不给分. 所有题目中使用的定理或者命题需要注明.<br />
2. 必须用题目指定的方法计算或者证明，否则不得分.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(20 分) 利用分离变量法求解方程 <span class="tex-math tex-display">\begin{cases}
\partial_t u - \partial_x^2 u = Ax, \;\; 0 &lt; x &lt; l \\[4pt]
u(x,0) = 0, \;\; 0 \le x \le l \\[4pt]
u(0,t) = 0, \; u(l,t) = Bt, \;\; t \ge 0,
\end{cases}</span> 其中，<span class="tex-math">A, B</span> 是常数.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>如果已知 (形式上) 有如下关系 <span class="tex-math tex-display">\left( e^{-i 4\pi^2 |\xi|^2 t} \right)\check{\vphantom{x}\mkern4mu}\,(x) = \frac{1}{(4i\pi t)^{n/2}} e^{-i\frac{|x|^2}{4t}} ; \quad \xi, x \in \mathbb{R}^n,</span> 其中 <span class="tex-math">i = \sqrt{-1}</span> 表示虚数单位.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>(10 分) 用 Fourier 变换方法求解薛定谔方程的解 <span class="tex-math tex-display">\begin{cases}
  i\partial_t u + \Delta u = 0, \;\; x \in \mathbb{R}^n \\[4pt]
  u(x,0) = f(x).
  \end{cases}</span> (这里 <span class="tex-math">u : \mathbb{R}^n \times \mathbb{R} \mapsto \mathbb{C}</span> 是一个取值为复数的函数.)</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>(10 分) 薛定谔方程是否具有有限传播速度? 当时间 <span class="tex-math">t \to +\infty</span> 时，<span class="tex-math">u(x,t)</span> 会怎样? 回答并简要说明理由.</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(15 分) 令 <span class="tex-math">\mathbb{R}_+^2</span> 表示上半平面，用格林函数法求解边值问题 <span class="tex-math tex-display">\begin{cases}
\Delta u = 0, \;\; (x,y) \in \mathbb{R}_+^2 \\[4pt]
u(x,0) = f(x).
\end{cases}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(15 分) 令 <span class="tex-math">B</span> 表示 <span class="tex-math">\mathbb{R}^n</span> 中的球 <span class="tex-math">B_R(x_0)</span>. 设 <span class="tex-math">u \in C^1(\bar{B}) \cap C^2(B)</span> 是调和的，证明: <span class="tex-math tex-display">|Du(x_0)| \le \frac{n}{R} \max_{\bar{B}} |u|.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(15 分) 用极大值原理证明: 热传导方程 <span class="tex-math tex-display">\begin{cases}
\partial_t u - \partial_x^2 u - 2\partial_x u - 2u = 0, \;\; 0 &lt; x &lt; l,\; 0 &lt; t \le T, \\[4pt]
u(0,t) = 0, \;\; u_x(l,t) + u(l,t) = 0, \;\; 0 \le t \le T, \\[4pt]
u(x,0) = 0, \;\; 0 \le x \le l.
\end{cases}</span> 的古典解只有零解.<br />
(提示: 考虑函数 <span class="tex-math">v = e^{-\lambda t} u(x,t)</span>，其中 <span class="tex-math">\lambda</span> 需要选取.)</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">u(x,t)</span> 是自由波动方程 <span class="tex-math tex-display">\begin{cases}
\partial_t^2 u - \Delta u = 0, \;\; x \in \mathbb{R}^n \\[4pt]
u(x,0) = f(x), \;\; u_t(x,0) = g(x).
\end{cases}</span> 的解. 其中 <span class="tex-math">f(x), g(x)</span> 是光滑函数，并且在以原点为中心半径为 <span class="tex-math">R</span> 的球 <span class="tex-math">B_R</span> 外恒为零.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>(10 分) 定义 <span class="tex-math tex-display">M(t) = \int_{\mathbb{R}^n} x \cdot \nabla u(x,t) \partial_t u(x,t) dx.</span> 证明: 对于任意的时间 <span class="tex-math">t \ge 0</span>，存在 <span class="tex-math">C = C(R, t, \|\nabla f\|_2, \|g\|_2)</span> (即 <span class="tex-math">C</span> 与 <span class="tex-math">R, t, \|\nabla f\|_2, \|g\|_2</span> 有关)，使得 <span class="tex-math">|M(t)| &lt; C(R, t, \|\nabla f\|_2, \|g\|_2) &lt; +\infty</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>(10 分) 证明: <span class="tex-math tex-display">\frac{dM}{dt} = -\frac{n}{2} \int_{\mathbb{R}^n} u_t^2 dx + \left(\frac{n}{2} - 1\right) \int_{\mathbb{R}^n} |\nabla u|^2 dx.</span></p>
</dd>
</dl>
</dd>
</dl>
<p><strong>一些可能用到的事实:</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>Fourier 变换及逆变换: <span class="tex-math tex-display">\hat{f}(\xi) = \int_{\mathbb{R}^n} f(x) e^{-2\pi i x \cdot \xi} dx, \quad \check{g}(x) = \int_{\mathbb{R}^n} g(\xi) e^{2\pi i x \cdot \xi} d\xi.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在第 6 题中, <span class="tex-math tex-display">\|\nabla f\|_2 = \left( \int_{\mathbb{R}^n} |(\nabla f)(x)|^2 dx \right)^{\frac{1}{2}}, \quad \|g\|_2 = \left( \int_{\mathbb{R}^n} |g(x)|^2 dx \right)^{\frac{1}{2}}.</span></p>
</dd>
</dl>
</div>
