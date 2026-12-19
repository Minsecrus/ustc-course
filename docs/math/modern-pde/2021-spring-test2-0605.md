---
title: "2021 年春季学期微分方程 II 第二次阶段测验试卷（6 月 5 日）"
---

# 2021 年春季学期微分方程 II 第二次阶段测验试卷（6 月 5 日）

<div class="exam-links">

[下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2021-spring-test2-0605.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2021-spring-test2-0605/2021-spring-test2-0605.tex)

</div>

<div class="exam-body" v-pre>
<p>除特别说明外，试卷中的 <span class="tex-math">U</span> 均为 <span class="tex-math">\mathbb{R}^n</span> 中的有界区域，<span class="tex-math">\partial U \in C^\infty</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（15 分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">\partial U \in C^1</span>，则边值问题 <span class="tex-math tex-display">\begin{cases}
\Delta u - u = 1 &amp; \text{in } U \\
\dfrac{\partial u}{\partial \nu} = 0 &amp; \text{on } \partial U
\end{cases}</span> 的解 <span class="tex-math">u \in C^2(U) \cap C^1(\bar{U})</span> 在 <span class="tex-math">U</span> 内是否可能是严格正的？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">f \in L^2(U)</span>。利用变分法证明方程 <span class="tex-math tex-display">\begin{cases}
-\Delta u = f &amp; \text{in } U \\
u = 0 &amp; \text{on } \partial U
\end{cases}</span> 存在唯一弱解 <span class="tex-math">u \in H_0^1(U)</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">U = (0,2) \times (0,2)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math tex-display">\begin{cases}
\Delta u + \lambda u = 0 &amp; \text{in } U \\
u = 0 &amp; \text{on } \partial U
\end{cases}</span> 的第一、第二特征值及对应的特征函数。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对于哪些 <span class="tex-math">a</span>，方程 <span class="tex-math tex-display">\begin{cases}
\Delta u + 2\pi^2 u = x^2 y^2 - axy &amp; \text{in } U \\
u = 0 &amp; \text{on } \partial U
\end{cases}</span> 至少有一解？</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明：方程 <span class="tex-math tex-display">\begin{cases}
\Delta u + \dfrac{\pi^2}{4} u = x &amp; \text{in } U \\
u = 0 &amp; \text{on } \partial U
\end{cases}</span> 存在唯一弱解 <span class="tex-math">u \in H_0^1(U)</span>，且满足 <span class="tex-math">\|u\|_{L^2(U)}^2 \le \dfrac{256}{3\pi^4}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">U = \{x = (x_1, x_2) \mid 1 &lt; |x| &lt; 3\}</span>，计算 <span class="tex-math">\displaystyle\inf_{u - (|x|-1) \in H_0^1(U)} \int_U \left(|\nabla u|^2 - 2u\right) \,\mathrm{d}x</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">u \in H^1(U)</span> 为方程 <span class="tex-math tex-display">Lu = -\Delta u + c(x)u = f \quad \text{in } U</span> 的弱解，<span class="tex-math">c \in L^\infty(U)</span>，<span class="tex-math">f \in L^2(U)</span>。证明：对于任意有界区域 <span class="tex-math">V \subset\subset U</span>，</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\|Du\|_{L^2(V)} \le C\left(\|f\|_{L^2(U)} + \|u\|_{L^2(U)}\right)</span>，</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\|D^2 u\|_{L^2(V)} \le C\left(\|f\|_{L^2(U)} + \|u\|_{L^2(U)}\right)</span>，其中 <span class="tex-math">C</span> 仅依赖于 <span class="tex-math">n, V, U</span> 及 <span class="tex-math">L</span> 的系数。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">f, g \in C^0(\bar{U})</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">u \in C^2(U) \cap C^0(\bar{U})</span> 满足方程 <span class="tex-math tex-display">\begin{cases}
\Delta u = f &amp; \text{in } U \\
u = g &amp; \text{on } \partial U,
\end{cases}</span> 证明：<span class="tex-math">\|u\|_{L^\infty(\bar{U})} \le C\left(\|f\|_{L^\infty(\bar{U})} + \|g\|_{L^\infty(\partial U)}\right)</span>，其中 <span class="tex-math">C</span> 仅依赖于 <span class="tex-math">\operatorname{diam}(U)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">u \in C^2(U) \cap C^0(\bar{U})</span> 满足方程 <span class="tex-math tex-display">\begin{cases}
\displaystyle\sum_{i,j=1}^n a^{ij} u_{x_i x_j} = f &amp; \text{in } U \\
u = g &amp; \text{on } \partial U,
\end{cases}</span> 其中 <span class="tex-math">a^{ij} = a^{ji}</span>，<span class="tex-math">a^{ij} \in C^0(\bar{U})</span>（<span class="tex-math">i,j = 1,\dots,n</span>），存在常数 <span class="tex-math">0 &lt; \lambda \le \Lambda &lt; +\infty</span> 使得对于几乎处处的 <span class="tex-math">x \in U</span>，<span class="tex-math">\xi \in \mathbb{R}^n</span>，<span class="tex-math">\lambda |\xi|^2 \le \sum_{i,j=1}^n a^{ij}(x)\xi_i \xi_j \le \Lambda |\xi|^2</span>，证明：<span class="tex-math">\|u\|_{L^\infty(\bar{U})} \le C\left(\|f\|_{L^\infty(\bar{U})} + \|g\|_{L^\infty(\partial U)}\right)</span>，其中 <span class="tex-math">C</span> 仅依赖于 <span class="tex-math">\operatorname{diam}(U), \lambda, \Lambda</span>。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（20 分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>算子 <span class="tex-math">L</span> 定义为 <span class="tex-math">Lu := -\Delta u + c(x)u</span>，<span class="tex-math">u \in H^1(U)</span>，其中 <span class="tex-math">c \in L^\infty(U)</span> 为非负函数，若 <span class="tex-math tex-display">\begin{cases}
Lu_1 \le Lu_2 &amp; \text{in } \mathcal{D}'(U) \\
u_1 \le u_2 &amp; \text{on } \partial U
\end{cases}</span> 证明：<span class="tex-math">u_1 \le u_2</span> in <span class="tex-math">U</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>考虑方程 <span class="tex-math tex-display">\begin{cases}
-\Delta u + \sin u = 1 &amp; \text{in } U \\
u = 0 &amp; \text{on } \partial U
\end{cases}</span> ① 给出方程的上解 <span class="tex-math">\bar{u} \in H^1(U)</span>，下解 <span class="tex-math">\underline{u} \in H^1(U)</span>。<br />
② 证明：以上方程存在弱解 <span class="tex-math">u \in H_0^1(U)</span>。</p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（20 分）对于 <span class="tex-math">\sigma &gt; 0</span>，考虑 <span class="tex-math">u_\sigma \in H^1(U)</span> 为如下问题的解： <span class="tex-math tex-display">\sigma \int_U \nabla u_\sigma \cdot \nabla v \,\mathrm{d}x + \int_U u_\sigma v \,\mathrm{d}x = \int_U fv \,\mathrm{d}x, \quad \forall v \in H^1(U)</span> 证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">f \in L^2(U)</span>，则以上问题存在唯一解。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>以上问题对应的 Euler-Lagrange 方程为 <span class="tex-math tex-display">\begin{cases}
-\sigma \Delta u + u = f &amp; \text{in } U \\
\dfrac{\partial u}{\partial \nu} = 0 &amp; \text{on } \partial U.
\end{cases}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>当 <span class="tex-math">\sigma \to +\infty</span> 时，<span class="tex-math">u_\sigma \to \dfrac{1}{|U|} \displaystyle\int_U f(x) \,\mathrm{d}x</span> in <span class="tex-math">H^1(U)</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
