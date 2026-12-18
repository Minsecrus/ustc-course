---
title: "2021 年秋季学期二阶线性椭圆方程期末试卷"
---

# 2021 年秋季学期二阶线性椭圆方程期末试卷

<div class="exam-links">

[下载 PDF（43 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-elliptic-pde/pdf/2021-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-elliptic-pde/latex/2021-fall-final/2021-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">\Omega \subset \mathbb{R}^n</span> 为有界区域，<span class="tex-math">u \in W^{1,p}(\Omega)</span>，<span class="tex-math">p &gt; 1</span> 满足方程 <span class="tex-math tex-display">\begin{equation}
\int_{\Omega} |Du|^{p-2}\, Du \cdot D\phi = 0 \qquad \forall \phi \in C_0^{\infty}(\Omega).
\end{equation}</span> 证明：若 <span class="tex-math">p = n</span>，则存在 <span class="tex-math">\alpha \in (0, 1)</span> 使得 <span class="tex-math">u \in C^{\alpha}(\Omega)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">B_2 = \{x : |x| &lt; 2\}</span>，<span class="tex-math">u \in W^{1,p}(B_2) \cap L_{\mathrm{loc}}^{\infty}(B_2)</span>，<span class="tex-math">p &gt; 1</span> 满足方程 <span class="tex-math tex-display">\begin{equation}
\int_{B_2} |Du|^{p-2}\, Du \cdot D\phi = 0 \qquad \forall \phi \in C_0^{\infty}(B_2).
\end{equation}</span> 证明：若 <span class="tex-math">1 &lt; p &lt; n</span>，则存在常数 <span class="tex-math">C = C(n, p)</span> 使得 <span class="tex-math tex-display">\begin{equation}
\sup_{B_{\frac{1}{2}}} u^+ \le C \left(\int_{B_1} |u|^p\right)^{\frac{1}{p}}
\end{equation}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">\Omega \subset \mathbb{R}^n</span> 是 <span class="tex-math">C^1</span> 有界区域。设 <span class="tex-math">a^{ij}</span> 可测且满足 <span class="tex-math">[\lambda, \Lambda]</span> 一致椭圆条件。设 <span class="tex-math">f \in L^q</span>，<span class="tex-math">q &gt; \frac{n}{2}</span>。设 <span class="tex-math">u \in W^{1,2}</span> 满足方程 <span class="tex-math tex-display">\begin{equation}
\int_{\Omega} a^{ij} D_i u D_j \phi \le \int_{\Omega} f\phi \qquad \forall \phi \in W_0^{1,2}(\Omega),\quad \phi \ge 0
\end{equation}</span> 证明：存在常数 <span class="tex-math">C = C(n, \lambda, \Lambda, \Omega, q)</span> 使得 <span class="tex-math tex-display">\begin{equation}
\sup_{\Omega} u \le \sup_{\partial\Omega} u^+ + C\left(\|u\|_{L^2} + \|f\|_{L^q}\right)
\end{equation}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">\Omega \subset \mathbb{R}^n</span> 是有界长方体。设 <span class="tex-math">u \in C^2(\Omega) \cap C(\overline{\Omega})</span>。设 <span class="tex-math">a^{ij}</span> 是有界可测且处处正定。设 <span class="tex-math">D^* = \left|\det[a^{ij}]\right|^{\frac{1}{n}}</span>。证明： <span class="tex-math tex-display">\begin{equation}
\sup_{\Omega} u \le \sup_{\partial\Omega} u^+ + C(n)\,|\Omega|^{\frac{1}{n}} \left\|\frac{a^{ij} D_{ij} u}{D^*}\right\|_{L^n}
\end{equation}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">F \in C(\mathbb{R}^{n^2} \times \mathbb{R}^n)</span> 满足一致椭圆条件且 <span class="tex-math">F(0, x) = 0</span>。若 <span class="tex-math">u</span> 是方程 <span class="tex-math">F(D^2 u, x) = 0</span> 的粘性解，<span class="tex-math">u \ge 0</span> 且存在 <span class="tex-math">x_0</span> 使得 <span class="tex-math">u(x_0) = 0</span>，则 <span class="tex-math">u \equiv 0</span>。</p>
</dd>
</dl>
</div>
