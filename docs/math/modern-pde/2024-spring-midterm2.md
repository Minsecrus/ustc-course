---
title: "2024 年春季学期现代偏微分方程第二次测验试卷"
---

# 2024 年春季学期现代偏微分方程第二次测验试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/modern-pde/2024-spring-midterm2-answers) / [试题+答案](/math/modern-pde/2024-spring-midterm2-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/pdf/2024-spring-midterm2.pdf) · [⬇️ 下载 PDF（57 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2024-spring-midterm2.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2024-spring-midterm2/2024-spring-midterm2.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20 分）</p>
<dl class="exam-list">
<dt><span>(a).</span></dt>
<dd>
<p>设 <span class="tex-math">n \ge 2</span>，<span class="tex-math">p \ge 1</span>，若 <span class="tex-math">\log|x| \in W^{1,p}(B_1^n)</span>，求 <span class="tex-math">p</span> 的取值范围．</p>
</dd>
<dt><span>(b).</span></dt>
<dd>
<p>设 <span class="tex-math">U \subset \mathbb{R}^n</span> 是连通区域，<span class="tex-math">u \in W^{1,p}(U)</span> 且 <span class="tex-math">Du = 0\text{ a.e. in } U</span>，求证：<span class="tex-math">u = C\text{ a.e. in } U</span>．</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（20 分）</p>
<dl class="exam-list">
<dt><span>(a).</span></dt>
<dd>
<p>设 <span class="tex-math">U \subset \mathbb{R}^n</span> 是有界开集，<span class="tex-math">\partial U \in C^1</span>，<span class="tex-math">u \in W_0^{1,p}(U)</span> 且 <span class="tex-math">1 \le p &lt; n</span>，则对任意 <span class="tex-math">q \in [1, p^*]</span>，存在只依赖于 <span class="tex-math">p, q, n, U</span> 的常数 <span class="tex-math">C</span> 使得 <span class="tex-math tex-display">\|u\|_{L^q(U)} \le C\|Du\|_{L^p(U)}.</span></p>
</dd>
<dt><span>(b).</span></dt>
<dd>
<p>仿照 Poincaré 不等式的证明过程，证明：<span class="tex-math">U \subset \mathbb{R}^n</span> 是有界 <span class="tex-math">C^1</span> 区域，设 <span class="tex-math">V \subset\subset U</span> 开，则对 <span class="tex-math">\forall u \in W^{1,2}(U)</span> 有 <span class="tex-math tex-display">\int_U u^2 \,\mathrm{d}x \le C\left(\int_U |Du|^2 \,\mathrm{d}x + \int_V u^2 \,\mathrm{d}x\right).</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（30 分）设 <span class="tex-math">a_{ij} \in C^1(\overline{U})</span>，<span class="tex-math">0 &lt; \lambda I \le (a_{ij}) \le \Lambda I</span>，<span class="tex-math">b_i \in L^\infty(U)</span>，<span class="tex-math">\partial U \in C^1</span>，<span class="tex-math">f \in L^\infty(U)</span>，若 <span class="tex-math">u</span> 是方程 <span class="tex-math tex-display">\begin{equation}
  \begin{cases}
    -\sum_{i,j} (a_{ij} u_i)_j + \sum_i b_i u_i = f, &amp; \text{in } U \\
    u = 0, &amp; \text{on } \partial U
  \end{cases}
\end{equation}</span> 的光滑解：</p>
<dl class="exam-list">
<dt><span>(a).</span></dt>
<dd>
<p>对 <span class="tex-math">\forall V \subset\subset U</span>，求证：<span class="tex-math">\int_V |Du|^2 \,\mathrm{d}x \le C \int_U (u^2 + f^2) \,\mathrm{d}x</span>，这里 <span class="tex-math">C</span> 依赖于 <span class="tex-math">V, U, L</span> 的系数；</p>
<p>对 <span class="tex-math">\forall x_0 \in \partial U</span>，<span class="tex-math">r \le \operatorname{diam}(U)</span>，有 <span class="tex-math">\int_{B_{r/2}(x_0)\cap U} |Du|^2 \,\mathrm{d}x \le C \int_{B_r(x_0)\cap U} (u^2 + f^2) \,\mathrm{d}x</span>，这里 <span class="tex-math">C</span> 依赖于 <span class="tex-math">r</span> 和 <span class="tex-math">L</span> 的系数；</p>
</dd>
<dt><span>(b).</span></dt>
<dd>
<p>对 <span class="tex-math">\forall V \subset\subset U</span>，求证：<span class="tex-math">\int_V |D^2 u|^2 \,\mathrm{d}x \le C \int_U (u^2 + f^2) \,\mathrm{d}x</span>，这里 <span class="tex-math">C</span> 依赖于 <span class="tex-math">V, U, L</span> 的系数．</p>
</dd>
<dt><span>(c).</span></dt>
<dd>
<p>求证：<span class="tex-math">\int_U |D^2 u|^2 \,\mathrm{d}x \le C \int_U (u^2 + f^2) \,\mathrm{d}x</span>，这里 <span class="tex-math">C</span> 依赖于 <span class="tex-math">U</span> 和 <span class="tex-math">L</span> 的系数．</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（30 分）</p>
<dl class="exam-list">
<dt><span>(a).</span></dt>
<dd>
<p>考虑特征值问题 <span class="tex-math tex-display">\begin{equation}
  \begin{cases}
    \Delta u + \lambda u = 0, &amp; \text{in } U = [0, 2\pi] \times [0, 2\pi] \\
    u = 0, &amp; \text{on } \partial U
  \end{cases}
\end{equation}</span> 试求第一、第二特征值及特征函数．</p>
</dd>
<dt><span>(b).</span></dt>
<dd>
<p>考虑方程 <span class="tex-math tex-display">\begin{equation}
  \begin{cases}
    \Delta u + \dfrac{5}{4} u = x - a\sin x, &amp; \text{in } U = [0, 2\pi] \times [0, 2\pi] \\
    u = 0, &amp; \text{on } \partial U
  \end{cases}
\end{equation}</span> 问 <span class="tex-math">a</span> 取多少时，方程存在解？</p>
</dd>
<dt><span>(c).</span></dt>
<dd>
<p>考虑 <span class="tex-math tex-display">\begin{equation}
  \begin{cases}
    \Delta u + u = f, &amp; \text{in } U = [0, 2\pi] \times [0, 2\pi] \\
    u = 0, &amp; \text{on } \partial U
  \end{cases}
\end{equation}</span> 这里 <span class="tex-math">f \in L^2(U)</span>，求证：该方程存在唯一弱解 <span class="tex-math">u \in H_0^1(U)</span> 且 <span class="tex-math">\|u\|_{L^2} \le C\|f\|_{L^2}</span>，并求出合适的 <span class="tex-math">C</span>．</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">n \ge 3</span>，<span class="tex-math">a_{ij} \in L^\infty(B_1)</span>，<span class="tex-math">0 &lt; \lambda I \le (a_{ij}) \le \Lambda I</span>，<span class="tex-math">c \in L^\infty(B_1)</span>，考虑方程 <span class="tex-math">-\sum_{i,j} (a_{ij} u_i)_j + c u = 0\text{ in } B_1(0)</span>，设 <span class="tex-math">u &gt; 0</span>，<span class="tex-math">u \in C^\infty(B_1)</span> 是方程的弱解，</p>
<dl class="exam-list">
<dt><span>(a).</span></dt>
<dd>
<p>证明：对 <span class="tex-math">\forall p \ge 2</span>，<span class="tex-math">0 &lt; r &lt; R \le 1</span>，有 <span class="tex-math tex-display">\left(\int_{B_r} u^{\frac{np}{n-2}} \,\mathrm{d}x\right)^{\frac{n-2}{np}} \le \frac{C}{(R-r)^{\frac{2}{p}}} \left(\int_{B_R} u^p\right)^{\frac{1}{p}}</span> 其中，<span class="tex-math">C</span> 依赖于 <span class="tex-math">n, p, |c|_{L^\infty}, \lambda, \Lambda</span>；</p>
</dd>
<dt><span>(b).</span></dt>
<dd>
<p>记 <span class="tex-math">\chi = \dfrac{n}{n-2}</span>，取合适的 <span class="tex-math">P_k = p\chi^k</span>，<span class="tex-math">r_k = \dfrac{1}{2} + \dfrac{1}{2^{k+1}}</span> 迭代 (a) 得到：对 <span class="tex-math">\forall p \ge 2</span> 有 <span class="tex-math tex-display">\|u\|_{L^\infty(B_{\frac{1}{2}})} \le C \|u\|_{L^p(B_1)}</span> 其中，<span class="tex-math">C</span> 依赖于 <span class="tex-math">n, p, |c|_{L^\infty}, \lambda, \Lambda</span>．</p>
</dd>
</dl>
</dd>
</dl>
</div>
