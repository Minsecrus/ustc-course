---
title: "2014 年春季学期微分方程 II（H）期末试卷"
---

# 2014 年春季学期微分方程 II（H）期末试卷

<div class="exam-links">

[下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2014-spring-final-h.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2014-spring-final-h/2014-spring-final-h.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>1. (20 分)</strong> 设 <span class="tex-math">\Omega = (0,2)\times (0,2) \subset R^2</span>，</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p><strong>(6 分)</strong> 求 <span class="tex-math tex-display">\begin{cases}
      \Delta u + \lambda u = 0, &amp; \text{in } \Omega, \\
      u|_{\partial\Omega} = 0
    \end{cases}</span> 的第一、第二特征值及相应的特征函数.</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p><strong>(6 分)</strong> 对哪些 <span class="tex-math">a</span>，方程 <span class="tex-math tex-display">\begin{cases}
      \Delta u + 2\pi^2 u = 2x_1 - a, &amp; \text{in } \Omega, \\
      u|_{\partial\Omega} = 0
    \end{cases}</span> 至少有一解？</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p><strong>(8 分)</strong> 若 <span class="tex-math">\displaystyle\int_{\Omega} \sin\left(\frac{\pi}{2}x\right)\sin\left(\frac{\pi}{2}y\right)v(x,y)\,dxdy = 0</span>，对任意 <span class="tex-math">v \in H_0^1(\Omega)</span>.</p>
<p>证明： <span class="tex-math tex-display">\|v\|_{L^2}^2 \le \frac{2}{\pi^2}\|Dv\|_{L^2}^2.</span></p>
</dd>
</dl>
<p><strong>2. (10 分)</strong> 设 <span class="tex-math">u</span> 满足 <span class="tex-math tex-display">\begin{cases}
    \Delta u = x^2 + 1, &amp; \text{in } B_1(0) \subset R^2, \\
    u|_{\partial B_1(0)} = 0,
  \end{cases}</span> 求 <span class="tex-math">u(0,0)</span>.</p>
<p><strong>3. (15 分)</strong> 设 <span class="tex-math">\Omega = \{x \mid 1 &lt; |x| &lt; 2\} \subset R^3</span>，求极小： <span class="tex-math tex-display">I = \inf_{w - (2|x|-1) \in H_0^1(\Omega)} \int_{\Omega} \left(|Dw|^2 + 4w\right)dx.</span></p>
<p><strong>4. (25 分)</strong> 设 <span class="tex-math">(x_1, x_2) \in B_1(0) \subset R^2</span>，</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p><strong>(5 分)</strong> 若 <span class="tex-math">u \in C^{\infty}\!\left(\overline{B_1(0)}\right)</span> 为方程 <span class="tex-math">\Delta u = 1,\ \text{in } B_1(0)</span> 的解，求证： <span class="tex-math tex-display">\max_{\overline{B_1(0)}} |Du| \le \max_{\partial B_1(0)} |Du|.</span></p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p><strong>(10 分)</strong> 若 <span class="tex-math">u \in C^{\infty}\!\left(\overline{B_1(0)}\right)</span> 为方程 <span class="tex-math">\Delta u = f(x),\ \text{in } B_1(0)</span> 的解，求证：存在常数 <span class="tex-math">C_1</span>，使得 <span class="tex-math tex-display">\max_{\overline{B_1(0)}} |Du| \le C_1\left(\max_{\partial B_1(0)} |Du| + \max_{\overline{B_1(0)}} |u|\right).</span></p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p><strong>(10 分)</strong> 若 <span class="tex-math">u &gt; 0</span>，且 <span class="tex-math">u \in C^{\infty}\!\left(\overline{B_1(0)}\right)</span> 为方程 <span class="tex-math">(1+x_2^2)u_{11} + (3+x_1^2)u_{22} = 0,\ \text{in } B_1(0)</span> 的解，求证：存在常数 <span class="tex-math">C_2</span>，使得 <span class="tex-math tex-display">\sup_{B_{\frac{1}{2}}(0)} u \le C_2 \inf_{\partial B_{\frac{1}{2}}(0)} u.</span></p>
</dd>
</dl>
<p><strong>5. (10 分)</strong> 求方程 <span class="tex-math">u_{xx} - y^2 u_{yy} = 0</span> 过点 <span class="tex-math">(1,2)</span> 的特征线.</p>
<p><strong>6. (10 分)</strong> <span class="tex-math tex-display">\begin{cases}
    u_t - \Delta u + u = 0, &amp; \text{in } \Omega \times (0, +\infty),\ \Omega = B_1(0) \subset R^2, \\
    u|_{\partial\Omega} = 0, \\
    u(x,0) = 1 - |x|^2,
  \end{cases}</span> 求证：<span class="tex-math">|u(x,t)| \le e^{-t},\ \text{in } \Omega \times (0, +\infty)</span>.</p>
<p><strong>7.</strong> <strong>1) (15 分)</strong> <span class="tex-math tex-display">\begin{cases}
    u_t = \Delta u, &amp; \text{in } \Omega \times (0, +\infty),\ \Omega = [0,1]\times[0,1] \subset R^2, \\
    u|_{\partial\Omega} = 0, \\
    u(x,0) = \sin x \cos y,
  \end{cases}</span> 求证：<span class="tex-math">\displaystyle\lim_{t\to +\infty} \|u(x,t)\|_{L^{\infty}(\Omega)} = 0</span>.</p>
<p><strong>2) (10 分)</strong> <span class="tex-math tex-display">\begin{cases}
    u_t = \Delta u, &amp; \text{in } \Omega \times (0, +\infty), \\
    u|_{\partial\Omega} = 0, \\
    u(x,0) = u_0(x) \in C^2(\overline{\Omega}),
  \end{cases}</span> 其中 <span class="tex-math">\Omega \subset [0,1]\times[0,1]</span> 为光滑区域，证明 <span class="tex-math">\displaystyle\lim_{t\to +\infty} \|u(x,t)\|_{L^{\infty}(\Omega)} = 0</span>（提示：令 <span class="tex-math">v = e^{-2t}\cos x_1 \cos x_2</span>，利用比较定理）.</p>
<p><strong>8. (25 分)</strong> 设 <span class="tex-math">u \in C_1^2\!\left(\overline{\Omega}\times(0,+\infty)\right)</span> 满足： <span class="tex-math tex-display">\begin{cases}
    u_t = \Delta u, &amp; \text{in } \Omega \times (0, +\infty),\ \Omega = B_1(0) \subset R^3, \\
    \left.\dfrac{\partial u}{\partial n}\right|_{\partial\Omega} = 0, \\
    u(x,0) = 1 - |x|^2.
  \end{cases}</span></p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p><strong>(5 分)</strong> 求证： <span class="tex-math tex-display">\overline{u(x,t)} := \frac{1}{|\Omega|}\int_{\Omega} u(x,t)\,dx \equiv \frac{2}{5}.</span></p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p><strong>(10 分)</strong> 若 <span class="tex-math">u \in C^2(\overline{\Omega})</span>，<span class="tex-math">\left.\dfrac{\partial u}{\partial n}\right|_{\partial\Omega} = 0</span>，<span class="tex-math">\Omega \subset R^n</span> 为有界光滑区域，求证： <span class="tex-math tex-display">\int_{\Omega} |Du|^2\,dx \le C_0^2 \int_{\Omega} |\Delta u|^2\,dx,</span> 其中 <span class="tex-math">C_0</span> 为 Evans 书 5.8.1 节定理 1 中 Poincare 不等式中的常数.（提示：利用 Poincare 不等式以及公式 <span class="tex-math">\displaystyle\int_{\Omega} \Delta u\,dx = \int_{\partial\Omega} \frac{\partial u}{\partial n}\,dS</span>）.</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p><strong>(5 分)</strong> 令 <span class="tex-math">\displaystyle g(t) = \int_{\Omega} |Du|^2\,dx</span>. 求证：<span class="tex-math">\displaystyle\lim_{t\to +\infty} g(t) = 0</span>.</p>
</dd>
<dt><span>4)</span></dt>
<dd>
<p><strong>(5 分)</strong> 求证：<span class="tex-math">\displaystyle\lim_{t\to +\infty} \int_{\Omega} \left|u(x,t) - \frac{2}{5}\right|^2 dx = 0</span>.</p>
</dd>
</dl>
<p><strong>9. (20 分)</strong> 考虑如下方程的光滑解： <span class="tex-math tex-display">\begin{cases}
    u_{tt} = \Delta u + f(x,t), &amp; \text{in } \Omega \times (0, T), \\
    \left.\left(\dfrac{\partial u}{\partial n} + u\right)\right|_{\partial\Omega} = 0, \\
    u(x,0) = g(x),\ \dfrac{\partial u}{\partial t}(x,0) = h(x),
  \end{cases}</span> 其中 <span class="tex-math tex-display">E(t) = \frac{1}{2}\int_{\Omega}\left(u_t^2 + |Du|^2\right)dx + \frac{1}{2}\int_{\partial\Omega} u^2\,dS,</span> <span class="tex-math">f, g, h</span> 光滑，<span class="tex-math">\Omega \subset R^n</span> 为有界光滑区域.</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p><strong>(10 分)</strong> 求证： <span class="tex-math tex-display">E(t) \le C_1(T)\left(E(0) + \int_0^T\int_{\Omega} f^2\,dxdt\right).</span></p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p><strong>(10 分)</strong> 求证： <span class="tex-math tex-display">\sup_{t\in [0,T]} \|u_{tt}\|_{L^2(\Omega)} \le C_2(T)\left[\|f\|_{H^1(0,T;L^2(\Omega))} + \|g\|_{H^2} + \|h\|_{H^1}\right].</span></p>
</dd>
</dl>
</div>
