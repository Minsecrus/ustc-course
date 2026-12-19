---
title: "2016 年春季学期微分方程 II（H）期末试卷（回忆版）"
---

# 2016 年春季学期微分方程 II（H）期末试卷（回忆版）

<div class="exam-links">

[下载 PDF（78 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2016-spring-final-h.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2016-spring-final-h/2016-spring-final-h.tex)

</div>

<div class="exam-body" v-pre>
<p>注：每题 20 分，总分 100 分。所有题目的解答要有详细过程，其中使用的定理或命题需要注明。</p>
<p>除特别说明以外，本试卷中的 <span class="tex-math">U</span> 均是指 <span class="tex-math">\mathbb{R}^n</span> 中的有界开集，并且边界光滑。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">2 \leqslant p \leqslant \infty</span>。证明：存在常数 <span class="tex-math">C &gt; 0</span>，使得如下不等式对任意 <span class="tex-math">u \in C_c^\infty(U)</span> 成立： <span class="tex-math tex-display">\|\nabla u\|_{L^p(U)} \leqslant C \|u\|_{L^p(U)}^{1/2} \|\nabla^2 u\|_{L^p(U)}^{1/2}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>一个迹定理的题，问的是一个函数的迹是否存在，具体忘记。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>令 <span class="tex-math">Lu = -\sum_{i,j=1}^n \partial_j(a^{ij}\partial_i u) + \sum_{i=1}^n b^i \partial_i u + cu</span>，其中 <span class="tex-math">a^{ij}, b^i, c \in L^\infty(U_T)</span>，<span class="tex-math">f \in L^2(U_T)</span>，<span class="tex-math">g \in L^2(U)</span>。并且 <span class="tex-math">a^{ij}</span> 满足一致椭圆条件和对称性 <span class="tex-math">a^{ij} = a^{ji}</span>，<span class="tex-math">c \geqslant 0</span>。今考虑如下抛物方程（20分） <span class="tex-math tex-display">\begin{cases}
\partial_t u + Lu = f &amp; \text{in } U_T \\
u = 0 &amp; \text{on } [0, T] \times \partial U \\
u = g &amp; \text{on } \{t = 0\} \times U.
\end{cases}</span> 请叙述该方程弱解定义，并用 Galerkin 逼近的方法证明能量估计和弱解的存在唯一性。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>一个半线性椭圆方程的题，比较难。（20分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>对 <span class="tex-math">(t, x) \in \mathbb{R}^{1+d}</span>（<span class="tex-math">t \neq |x|</span>）<span class="exam-errata">（勘误：分母 <span class="tex-math">|x|^2 - t^2</span> 在 <span class="tex-math">|t| = |x|</span> 处为零，条件应为 <span class="tex-math">|t| \neq |x|</span>）</span>，定义共形变换（20分） <span class="tex-math tex-display">(t, x) \to (\bar{t}, \bar{x}) := \left(\frac{t}{|x|^2 - t^2},\, \frac{x}{|x|^2 - t^2}\right),</span> 和 Kelvin 变换 <span class="tex-math tex-display">\mathcal{K}u = \bar{u} := u(\bar{t}, \bar{x})\bigl\lvert |\bar{x}|^2 - \bar{t}^2 \bigr\rvert^{(d-1)/2}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：若 <span class="tex-math">\square u = 0</span>，则 <span class="tex-math">\square \bar{u} = 0</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>考虑如下变换 <span class="tex-math tex-display">\mathbf{x}(t, x, \tau) := \gamma\bigl(x,\, t + \tau(|x|^2 - t^2)\bigr), \qquad \text{这里 }\, \gamma := \frac{|x|^2 - t^2}{|x|^2 - \bigl(t + \tau(|x|^2 - t^2)\bigr)^2},</span> 及其对应的函数变换 <span class="tex-math tex-display">w(t, x, \tau) := \gamma^{(d-1)/2} u(\mathbf{x}(t, x, \tau)).</span> 证明它们对应的乘子是 <span class="tex-math tex-display">m = (|x|^2 + t^2)\partial_t u + 2tx \cdot \nabla u + (d - 1)tu.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>在波方程 <span class="tex-math">\square u = 0</span> 两边乘以这个乘子，能得到什么方程（守恒律）？</p>
</dd>
</dl>
<p><span class="exam-note">（注：整理者注——第三问实际上是证明波方程的 Morawetz 恒等式 <span class="tex-math tex-display">\partial_t c - \operatorname{div}\mathbf{r} = 0,</span> 其中 <span class="tex-math tex-display">c := \frac{1}{2}(|x|^2 + t^2)(u_t^2 + |\nabla u|^2) + 2tx \cdot \nabla u\,u_t + (d - 1)tuu_t - \frac{d - 1}{2}u^2</span> 这称作共形能量密度，以及</span></p>
<p><span class="tex-math">\displaystyle \mathbf{r} := \bigl((|x|^2 + t^2)u_t + 2tx \cdot \nabla u + (d - 1)tu\bigr)\nabla u + t(u_t^2 - |\nabla u|^2)x.</span>）</p></dd></dl>
<dt><span>5.</span></dt>
<dd>
<p>令 <span class="tex-math">Lu = -\sum_{i,j=1}^n \partial_j(a^{ij}\partial_i u)</span>，其中 <span class="tex-math">a^{ij} \in C^\infty(\bar{U})</span> 满足一致椭圆条件且 <span class="tex-math">a^{ij} = a^{ji}</span>。设 <span class="tex-math">\lambda_1</span> 是 <span class="tex-math">L</span> 的主特征值。（20分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明： <span class="tex-math tex-display">\lambda_1 = \min\{B[u, u] : u \in H_0^1(U),\ \|u\|_{L^2} = 1\},</span> 其中 <span class="tex-math">B[\cdot, \cdot]</span> 是与 <span class="tex-math">L</span> 对应的双线性型；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：如上最小值可以在某个在 <span class="tex-math">U</span> 内取值为正的函数 <span class="tex-math">w_1</span> 达到，并且 <span class="tex-math">w_1</span> 是 <span class="tex-math">L</span> 的主特征值 <span class="tex-math">\lambda_1</span> 对应的零边值问题的特征函数；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明：若 <span class="tex-math">u \in H_0^1(U)</span> 是 <span class="tex-math">L</span> 的主特征值 <span class="tex-math">\lambda_1</span> 对应的零边值问题的解，那么它必是 <span class="tex-math">w_1</span> 的常数倍。<span class="exam-errata">（勘误：（2）（3）均需补充 <span class="tex-math">U</span> 连通的假设，否则若 <span class="tex-math">U</span> 有多个连通分支，结论可能不成立）</span></p>
</dd>
</dl>
</dd>
</div>
