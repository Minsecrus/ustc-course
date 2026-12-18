---
title: "2020 年秋季学期非线性椭圆方程期末试卷"
---

# 2020 年秋季学期非线性椭圆方程期末试卷

<div class="exam-links">

[下载 PDF（74 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/nonlinear-elliptic-pde/pdf/2020-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/nonlinear-elliptic-pde/latex/2020-fall-final/2020-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<p>2020年秋季学期非线性椭圆方程期末考试<br />
授课教师：麻希南</p>
<div class="center">
<p><span><strong>完全非线性椭圆方程期末考试题</strong></span></p>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>1(30分)</strong>，考虑下面的 <em>Hessian</em> 方程 <span class="tex-math tex-display">\begin{equation}
\begin{cases}
\sigma_k(\lambda(D^2 u)) = f(x) &amp; \text{in } \Omega, \\
u = \varphi &amp; \text{on } \partial\Omega.
\end{cases}
\end{equation}</span> 其中 <span class="tex-math">\lambda(D^2 u) = (\lambda_1, \cdots, \lambda_n)</span> 为 <span class="tex-math">\{D^2 u\}</span> 的特征值，<span class="tex-math">\sigma_k(\lambda)</span> 为 <span class="tex-math">k</span> 次基本对称多项式，假设 <span class="tex-math">f \in C^\infty(\overline{\Omega})</span>，且 <span class="tex-math">f &gt; c_0</span>, <span class="tex-math">\varphi \in C^\infty(\overline{\Omega})</span>，<span class="tex-math">\Omega</span> 是一个光滑的 <span class="tex-math">k-1</span> 凸区域：</p>
<p>(a), 请证明如果我们得到了 <span class="tex-math">\|u\|_{C^2(\overline{\Omega})} \le C</span>，<span class="tex-math">C</span> 是一个一致的常数，如何说明方程 <a href="#eq:0.1" data-reference-type="eqref" data-reference="eq:0.1">[eq:0.1]</a> 是一致椭圆的。（等价于证明存在一个常数 <span class="tex-math">C_0</span> 使得对应的对应的 <span class="tex-math">\{F^{ij}\}_{1\le i,j\le n} = \bigl\{\frac{\partial \sigma_k(\lambda(D^2 u))}{\partial u_{ij}}\bigr\}_{1\le i,j\le n} \ge C_0 I</span>。）</p>
<p>(b), 请证明当 <span class="tex-math">\lambda(D^2 u) \in \Gamma_k</span> 时 (<span class="tex-math">\Gamma_k = \{\lambda \in \mathbb{R}^n \mid \sigma_i(\lambda) &gt; 0,\ \forall\, 1 \le i \le k\}</span>)，<span class="tex-math">\frac{\partial^2 \sigma_k^{\frac{1}{k}}(\lambda(D^2 u))}{\partial u_{ij}\partial u_{rs}} \xi_{ij}\xi_{rs} \le 0</span>, 其中 <span class="tex-math">\{\xi_{ij}\}</span> 是 <span class="tex-math">n \times n</span> 的实对称矩阵。</p>
<p>(c), 请证明如果我们得到了两阶导数的一致估计，如何得到 <a href="#eq:0.1" data-reference-type="eqref" data-reference="eq:0.1">[eq:0.1]</a> 会存在唯一允许解 <span class="tex-math">u \in C^\infty(\Omega)</span>？（请写清楚如何使用连续性方法得到解的存在性，以及证明唯一性，和区域内部的高阶的正则性怎么得到。）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>2(20分)</strong>, 证明下面的边界法向梯度估计。</p>
<p>假设 <span class="tex-math">u \in C^2(\Omega) \cap C^1(\overline{\Omega})</span> 满足下面的一致椭圆性方程， <span class="tex-math tex-display">\begin{equation}
\begin{cases}
a_{ij}(x) D_{ij} u + b_i(x) D_i u = f(x, u) &amp; \text{in } \Omega, \\
u = \varphi &amp; \text{on } \partial\Omega.
\end{cases}
\end{equation}</span> <span class="tex-math">\Omega</span> 满足一致外球条件，<span class="tex-math">a_{ij}, b_i \in C(\overline{\Omega})</span>，且 <span class="tex-math">\lambda|\xi|^2 \le a_{ij}\xi_i\xi_j \le \theta|\xi|^2</span>。<span class="tex-math">\nu</span> 为边界的法向（内或者外）因此则有 <span class="tex-math tex-display">\begin{equation}
\left|\frac{\partial u}{\partial \nu}(x)\right| \le C, \quad \forall x \in \partial\Omega
\end{equation}</span> 其中 <span class="tex-math">C</span> 是一个同 <span class="tex-math">\lambda</span>, <span class="tex-math">\Omega</span>, <span class="tex-math">|a_{ij}|_{L^\infty}</span>, <span class="tex-math">|b_i|_{L^\infty}</span>, <span class="tex-math">M = |u|_{L^\infty}</span>, <span class="tex-math">|f|_{L^\infty(\Omega \times [-M, M])}</span>, <em>and</em> <span class="tex-math">|\varphi|_{C^2}(\Omega)</span>, 有关的常数。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>3(10分)</strong>，考虑方程 <a href="#eq:0.1" data-reference-type="eqref" data-reference="eq:0.1">[eq:0.1]</a>，请证明下面的结论。 <span class="tex-math tex-display">\begin{align}
\sup_{\overline{\Omega}} |Du| &amp;\le C\bigl(1 + \sup_{\partial\Omega} |Du|\bigr),  \\
\sup_{\overline{\Omega}} |D^2 u| &amp;\le C\bigl(1 + \sup_{\partial\Omega} |D^2 u|\bigr). 
\end{align}</span> 其中 <span class="tex-math">C</span> 是同 <span class="tex-math">f, \varphi, \Omega</span> 等有关的一致常数。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>4(20分)</strong>，请证明 <em>Calabi–Yau</em> 定理中的复 <em>Monge–Ampere</em> 方程 <span class="tex-math">\det(u_{i\bar{j}} + g_{i\bar{j}}) = f(z)</span> 的两阶导数估计，即 <span class="tex-math tex-display">\begin{equation}
\max_{M} |D^2 u| \le C
\end{equation}</span> 其中 <span class="tex-math">(M, g)</span> 是一个紧致的 <em>Kahler</em> 流形，<span class="tex-math">C</span> 是一个同 <span class="tex-math">|\nabla u|</span> 无关的一致常数。（交换导数时请写清楚交换公式）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>5(20分)</strong>，证明 2003 年管鹏飞老师 <em>Annal</em> 的论文中构造的下解满足 <span class="tex-math">\det(\underline{u}_{ij}) \ge \varepsilon_0</span>，其中 <span class="tex-math">\varepsilon_0</span> 是一个一致的常数。</p>
<p>下面为管鹏飞在文章中构造的下解， <span class="tex-math tex-display">f(x) = \begin{cases}
1 + A\sigma &amp; \textit{if } x \textit{ is closed to } \partial\Omega_0 = \Gamma_1 \\
\varphi_1, &amp; V_1
\end{cases}</span> 其中 <span class="tex-math">\varphi_1</span> 见麻老师讲义的构造。</p>
</dd>
</dl>
</div>
