---
title: "2024 年春季学期现代偏微分方程期末试卷"
---

# 2024 年春季学期现代偏微分方程期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/modern-pde/2024-spring-final-answers) / [试题+答案](/math/modern-pde/2024-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/pdf/2024-spring-final.pdf) · [⬇️ 下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2024-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2024-spring-final/2024-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\Omega \subset \mathbb{R}^2</span> 有界区域，考虑极小曲面方程 <span class="tex-math">\sum_{i,j=1}^2 a_{ij} u_{ij} = 0</span>，其中 <span class="tex-math">u \in C^3(\overline{\Omega})</span>，<span class="tex-math">a_{ij}(Du) = (1 + |Du|^2)\delta_{ij} - u_i u_j</span>，记 <span class="tex-math">\varphi = |Du|^2</span>，求证：<span class="tex-math">\max\limits_{\overline{\Omega}} \varphi = \max\limits_{\partial\Omega} \varphi</span>.（10分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\Omega \subset \mathbb{R}^2</span> 有界区域，考虑平均曲率方程 <span class="tex-math">H(u) \triangleq \sum_{i=1}^2 D_i\left(\frac{u_i}{\sqrt{1+|Du|^2}}\right) = f(x)</span>，即 <span class="tex-math">\sum_{i,j=1}^2 a_{ij} u_{ij} = f(x)(1+|Du|^2)^{\frac{3}{2}}</span>，其中 <span class="tex-math">u \in C^3(\overline{\Omega})</span>，<span class="tex-math">f \in C^1(\overline{\Omega})</span>，求证：<span class="tex-math">\max\limits_{\overline{\Omega}} |Du| \le C\bigl(\max_{\partial\Omega} |Du| + 1\bigr)</span>，其中 <span class="tex-math">C</span> 依赖于 <span class="tex-math">|u|_{L^\infty}</span>，<span class="tex-math">|f|_{C^1}</span>.（10分）</p>
<p>（Hint: 考虑辅助函数 <span class="tex-math">\varphi = \mathrm{e}^{\alpha_0 u} |Du|^2</span>，<span class="tex-math">\alpha_0</span> 充分大待定.）</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（Harnack’s 不等式）设 <span class="tex-math">\Omega \subset \mathbb{R}^n</span> 有界区域，<span class="tex-math">a_{ij} \in C^2(\overline{\Omega})</span> 且 <span class="tex-math">0 &lt; \lambda I \le (a_{ij}) \le \Lambda I &lt; \infty</span>，设 <span class="tex-math">u \in C^3(\overline{\Omega})</span> 是 <span class="tex-math">\sum_{i,j=1}^n a_{ij} u_{ij} = 0</span>，<span class="tex-math">u &gt; 0 \text{ in } \Omega</span> 的解.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证：对 <span class="tex-math">\forall B_{2r}(x_0) \subset\subset \Omega</span>，有 <span class="tex-math">\sup\limits_{B_r(x_0)} |D(\log u)| \le \frac{C}{r}</span>，其中 <span class="tex-math">C</span> 依赖于 <span class="tex-math">a_{ij}</span> 和 <span class="tex-math">n</span>.（10分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求证：对 <span class="tex-math">\forall \Omega' \subset\subset \Omega</span> 连通，有 <span class="tex-math">\sup\limits_{\Omega'} u \le C \inf\limits_{\Omega'} u</span>，其中 <span class="tex-math">C</span> 依赖于 <span class="tex-math">\Omega', \Omega, a_{ij}</span> 和 <span class="tex-math">n</span>.（5分）</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（Pohozaev 恒等式）设 <span class="tex-math">u \in C^2(\overline{\Omega})</span> 是方程 <span class="tex-math tex-display">\begin{equation}
\begin{cases}
\Delta u + |u|^{p-1}u = 0, &amp; \text{in } \Omega, \\
u = 0, &amp; \text{on } \partial\Omega
\end{cases}
\end{equation}</span> 的解，其中 <span class="tex-math">\Omega \subset \mathbb{R}^n</span> 关于原点 <span class="tex-math">O</span> 是星状的且 <span class="tex-math">\partial\Omega \in C^1</span>，<span class="tex-math">n \ge 3</span>，<span class="tex-math">p &gt; 1</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证： <span class="tex-math tex-display">\frac{n-2}{2} \int_\Omega |Du|^2 \,\mathrm{d}x + \frac{1}{2} \int_{\partial\Omega} |Du|^2 (\nu \cdot x) \,\mathrm{d}\sigma = \frac{n}{p+1} \int_\Omega |u|^{p+1} \,\mathrm{d}x,</span> 其中 <span class="tex-math">\nu</span> 是 <span class="tex-math">\partial\Omega</span> 的单位外法向.（10分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求证：若 <span class="tex-math">p &gt; \frac{n+2}{n-2}</span>，则 <span class="tex-math">u \equiv 0 \text{ in } \Omega</span>.（5分）</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">u</span> 满足 <span class="tex-math">\Delta u = 0 \text{ in } B_1^n \setminus \{0\}</span>，<span class="tex-math">|u| \le M</span>，<span class="tex-math">n \ge 3</span>.<br />
求证：<span class="tex-math">u</span> 可以延拓到 <span class="tex-math">B_1^n</span> 上使得 <span class="tex-math">\Delta u = 0 \text{ in } B_1^n</span>.（10分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\Omega \subset \mathbb{R}^n</span> 有界光滑，<span class="tex-math">p \in [2, +\infty)</span>，求证：<span class="tex-math">\|Du\|_{L^p} \le C \|u\|_{L^p}^{\frac{1}{2}} \|D^2 u\|_{L^p}^{\frac{1}{2}}</span>，<span class="tex-math">\forall u \in W_0^{1,p}(\Omega) \cap W^{2,p}(\Omega)</span>，其中 <span class="tex-math">C</span> 依赖于 <span class="tex-math">n</span>，<span class="tex-math">p</span>.（10分）</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">U \subset \mathbb{R}^n</span> 是有界光滑区域，<span class="tex-math">0 &lt; T &lt; \infty</span>，若 <span class="tex-math">u \in C^\infty(\overline{U} \times [0, T])</span> 是方程 <span class="tex-math tex-display">\begin{equation}
\begin{cases}
u_t - \Delta u = f, &amp; \text{in } U_T = U \times (0, T), \\
u = 0, &amp; \text{on } \partial U \times [0, T], \\
u = g, &amp; \text{on } U \times \{t = 0\}
\end{cases}
\end{equation}</span> 的解，<span class="tex-math">f, g</span> 光滑；</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求证： <span class="tex-math tex-display">\max_{t \in [0, T]} \|u(t)\|_{L^2(U)} + \|u\|_{L^2(0, T; H_0^1(U))} \le C\left(\|f\|_{L^2(0, T; L^2(U))} + \|g\|_{L^2(U)}\right),</span> 其中 <span class="tex-math">C</span> 依赖于 <span class="tex-math">U, T</span>.（Hint: 乘 <span class="tex-math">u</span> 积分.）（10分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求证： <span class="tex-math tex-display">\max_{t \in [0, T]} \|u(t)\|_{H_0^1(U)} + \|u'\|_{L^2(0, T; L^2(U))} \le C\left(\|f\|_{L^2(0, T; L^2(U))} + \|g\|_{H_0^1(U)}\right),</span> 其中 <span class="tex-math">C</span> 依赖于 <span class="tex-math">U, T</span>.（Hint: 乘 <span class="tex-math">u_t</span> 积分.）（10分）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求证： <span class="tex-math tex-display">\max_{t \in [0, T]} \|u'(t)\|_{L^2(U)} + \|u'\|_{L^2(0, T; H_0^1(U))} \le C\left(\|f\|_{H^1(0, T; L^2(U))} + \|g\|_{H^2(U)}\right),</span> 其中 <span class="tex-math">C</span> 依赖于 <span class="tex-math">U, T</span>.（Hint: 方程关于 <span class="tex-math">t</span> 求导后，乘 <span class="tex-math">u_t</span> 积分.）（10分）</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（有限传播速度）设 <span class="tex-math">u</span> 是 <span class="tex-math">u_{tt} - \Delta u = 0 \text{ in } \mathbb{R}^n \times (0, \infty)</span> 的光滑解，设 <span class="tex-math">x_0 \in \mathbb{R}^n</span>，<span class="tex-math">t_0 &gt; 0</span>，记 <span class="tex-math">K \triangleq \{(x, t) : |x - x_0| \le t_0 - t\}</span>，<span class="tex-math">K_t \triangleq \{x : |x - x_0| \le t_0 - t\}</span>，求证：若 <span class="tex-math">u = u_t = 0 \text{ in } K_0</span>，则 <span class="tex-math">u \equiv 0 \text{ in } K</span>.（10分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">U \subset \mathbb{R}^n</span> 有界光滑，<span class="tex-math">0 &lt; T &lt; \infty</span>，设 <span class="tex-math">u</span> 是方程 <span class="tex-math tex-display">\begin{equation}
  \begin{cases}
  u_{tt} + d u_t - \Delta u + c u = 0, &amp; \text{in } U_T = U \times [0, T], \\
  u = 0, &amp; \text{on } \partial U \times [0, T], \\
  u = u_t = 0, &amp; \text{on } U \times \{t = 0\}
  \end{cases}
\end{equation}</span> 的光滑解，其中 <span class="tex-math">d, c</span> 是有界函数，求证：<span class="tex-math">u \equiv 0 \text{ in } U \times [0, T]</span>.（10分）</p>
</dd>
</dl>
</dd>
</dl>
</div>
