---
title: "2021 年春季学期微分方程 II 期末试卷"
---

# 2021 年春季学期微分方程 II 期末试卷

<div class="exam-links">

[下载 PDF（66 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2021-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2021-spring-final/2021-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<p>除特别说明外，试卷中的 <span class="tex-math">U</span> 均为 <span class="tex-math">\mathbb{R}^n</span> 中的有界区域，<span class="tex-math">\partial U \in C^{\infty}</span>. 对于给定的 <span class="tex-math">T &gt; 0</span>，<span class="tex-math">U_T = U \times (0, T]</span>.</p>
<p><strong>1. (15 分)</strong> 设 <span class="tex-math">u \in C_1^2(U_T)</span> 为方程 <span class="tex-math tex-display">u_t - \Delta u = 0 \quad \text{in } U_T</span> 的解，<span class="tex-math">u &gt; 0\ \text{in } U_T</span>. 设 <span class="tex-math">V \subset\subset U</span> 连通，证明：对于任意 <span class="tex-math">0 &lt; t_1 &lt; t_2 \le T</span>，存在常数 <span class="tex-math">C</span>，使得 <span class="tex-math tex-display">\sup_V u(\cdot, t_1) \le C \inf_V u(\cdot, t_2),</span> 其中 <span class="tex-math">C</span> 仅依赖于 <span class="tex-math">n, V, t_1, t_2</span>.</p>
<p><strong>2. (15 分)</strong> 给定 <span class="tex-math">0 &lt; \rho &lt; R</span>，设 <span class="tex-math">u \in C_1^2(K_{R+\rho}) \cap C(\overline{K_{R+\rho}})</span> 满足方程 <span class="tex-math tex-display">u_t - \Delta u = 0 \quad \text{in } K_{R+\rho},</span> 其中 <span class="tex-math">K_R := \{(x, t) : |x|^2 + |t| &lt; R^2,\ t &lt; 0\}</span>，证明 <span class="tex-math tex-display">\sup_{K_R} |\nabla u| \le \frac{C}{\rho} \sup_{K_{R+\rho}} |u|,</span> 其中 <span class="tex-math">C</span> 仅依赖于 <span class="tex-math">n, R</span>.（提示：考虑辅助函数 <span class="tex-math">\varphi = [(R+\rho)^2 - |x|^2 + t]^2 |\nabla u|^2 + \alpha u^2</span>）</p>
<p><strong>3. (10 分)</strong> 设 <span class="tex-math">u(x, t)</span> 是 <span class="tex-math">[0, 2] \times \overline{\mathbb{R}}_+</span> 中初边值问题 <span class="tex-math tex-display">\begin{cases}
    u_t = u_{xx}, \\
    u_x|_{x=0} = 1,\ u_x|_{x=2} = 13, \\
    u|_{t=0} = x^3 + x
  \end{cases}</span> 的解. 问：<span class="tex-math">\displaystyle\lim_{t\to +\infty} u(x, t)</span> 是否存在？若是请求出，否则说明理由.</p>
<p><strong>4. (25 分)</strong> 设 <span class="tex-math">u \in C_2^3(U_T) \cap C(\overline{U_T})</span> 满足方程 <span class="tex-math tex-display">\begin{cases}
    u_t - \displaystyle\sum_{i,j=1}^{n} \left(a^{ij} u_{x_i}\right)_{x_j} = f &amp; \text{in } U_T, \\
    u = 0 &amp; \text{on } \partial U \times [0, T], \\
    u = g &amp; \text{on } U \times \{t = 0\},
  \end{cases}</span> 其中 <span class="tex-math">a^{ij}, f \in C^{\infty}(\overline{U_T}),\ g \in C^{\infty}(U),\ a^{ij} = a^{ji}</span>，存在常数 <span class="tex-math">0 &lt; \lambda \le \Lambda &lt; +\infty</span> 使得对于几乎处处的 <span class="tex-math">(x, t) \in U_T</span>，<span class="tex-math">\xi \in \mathbb{R}^n</span>，<span class="tex-math">\displaystyle\lambda |\xi|^2 \le \sum_{i,j=1}^{n} a^{ij}(x, t) \xi_i \xi_j \le \Lambda |\xi|^2</span>，证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\|\mathbf{u}\|_{L^{\infty}(0,T; L^2(U))} + \|\mathbf{u}\|_{L^2(0,T; H_0^1(U))} \le C\left(\|\mathbf{f}\|_{L^2(0,T; L^2(U))} + \|g\|_{L^2(U)}\right)</span>,</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\|\mathbf{u}\|_{L^{\infty}(0,T; H_0^1(U))} + \|\mathbf{u}'\|_{L^2(0,T; L^2(U))} \le C\left(\|\mathbf{f}\|_{L^2(0,T; L^2(U))} + \|g\|_{H_0^1(U)}\right)</span>,</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\|\mathbf{u}'\|_{L^{\infty}(0,T; L^2(U))} + \|\mathbf{u}'\|_{L^2(0,T; H_0^1(U))} \le C\left(\|\mathbf{f}\|_{H^1(0,T; L^2(U))} + \|g\|_{H^2(U)}\right)</span>，其中 <span class="tex-math">C</span> 仅依赖于 <span class="tex-math">U, T</span> 及 <span class="tex-math">L</span> 的系数.</p>
</dd>
</dl>
<p><strong>5. (15 分)</strong> 设 <span class="tex-math">u</span> 为方程 <span class="tex-math">\displaystyle u_{tt} - \sum_{i,j=1}^{n} a^{ij} u_{x_i x_j} = 0\ \text{in } \mathbb{R}^n \times (0, +\infty)</span> 的光滑解，其中 <span class="tex-math">a^{ij} := a^{ij}(x) \in C^{\infty}(\mathbb{R}^n)</span>. 取 <span class="tex-math">q</span> 为满足方程 <span class="tex-math tex-display">\begin{cases}
    \displaystyle\sum_{i,j=1}^{n} a^{ij} q_{x_i} q_{x_j} = 1,\ q &gt; 0 &amp; \text{in } \mathbb{R}^n - \{x_0\}, \\
    q(x_0) = 0
  \end{cases}</span> 的光滑解，定义特征锥 <span class="tex-math">K := \{(x, t) : q(x) &lt; t_0 - t\}</span>，<span class="tex-math">K_t := \{x \mid q(x) &lt; t_0 - t\}</span>. 证明：若 <span class="tex-math">u \equiv u_t \equiv 0\ \text{on } K_0</span>，则 <span class="tex-math">u \equiv 0\ \text{in } K</span>.</p>
<p><strong>6. (10 分)</strong> 设 <span class="tex-math">u(x, t)</span> 是 <span class="tex-math">[0, 1] \times \overline{\mathbb{R}}_+</span> 中初边值问题 <span class="tex-math tex-display">\begin{cases}
    u_{tt} = u_{xx}, \\
    u|_{x=0} = u|_{x=1} = 0, \\
    u|_{t=0} = 0,\ u_t|_{t=0} = x^2(1 - x)
  \end{cases}</span> 的解. 求 <span class="tex-math">\displaystyle\lim_{t\to +\infty} \int_0^1 \left[u_t^2(x, t) + u_x^2(x, t)\right] dx</span>.</p>
<p><strong>7. (10 分)</strong> 设 <span class="tex-math">U = B_1^2(0)</span>，<span class="tex-math">u(x, y)</span> 是方程 <span class="tex-math tex-display">\begin{cases}
    \Delta u = xy &amp; \text{in } U, \\
    u = 0 &amp; \text{on } \partial U
  \end{cases}</span> 的解，求 <span class="tex-math">u(0, 0)</span>.</p>
<p><strong>8. (10 分)</strong> 设 <span class="tex-math">u \in C^2(U) \cap C^0(\overline{U})</span> 满足方程 <span class="tex-math tex-display">\begin{cases}
    \Delta u = f &amp; \text{in } U, \\
    u = g &amp; \text{on } \partial U,
  \end{cases}</span> 其中 <span class="tex-math">f, g \in C^0(\overline{U})</span>，证明： <span class="tex-math tex-display">\|u\|_{L^{\infty}(\overline{U})} \le C\left(\|f\|_{L^{\infty}(\overline{U})} + \|g\|_{L^{\infty}(\partial U)}\right),</span> 其中 <span class="tex-math">C</span> 仅依赖于 <span class="tex-math">\mathrm{diam}(U)</span>.</p>
<p><strong>9. (10 分)</strong> 设 <span class="tex-math">U</span> 为有界凸区域，证明：方程 <span class="tex-math tex-display">\begin{cases}
    \Delta u + u^{\frac{n+2}{n-2}} = 0 &amp; \text{in } U, \\
    u = 0 &amp; \text{on } \partial U
  \end{cases}</span> 的正解 <span class="tex-math">u \in C^{\infty}(U)</span> 不存在.</p>
<p><span>【原卷手写修改标注：题干中“<span class="tex-math">U</span>”被斜线划去并在下方手写“<span class="tex-math">\mathbb{R}^n</span>”；方程中指数“<span class="tex-math">\frac{n+2}{n-2}</span>”被斜线划去并在上方手写“<span class="tex-math">\frac{n}{n-2}</span>”。】</span></p>
</div>
