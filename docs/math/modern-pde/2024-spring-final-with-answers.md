---
title: "2024 年春季学期现代偏微分方程期末试卷及参考解答"
---

# 2024 年春季学期现代偏微分方程期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/modern-pde/2024-spring-final) / [答案](/math/modern-pde/2024-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/pdf/2024-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（113 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2024-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2024-spring-final/2024-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\Omega \subset \mathbb{R}^2</span> 有界区域，考虑极小曲面方程 <span class="tex-math">\sum_{i,j=1}^2 a_{ij} u_{ij} = 0</span>，其中 <span class="tex-math">u \in C^3(\overline{\Omega})</span>，<span class="tex-math">a_{ij}(Du) = (1 + |Du|^2)\delta_{ij} - u_i u_j</span>，记 <span class="tex-math">\varphi = |Du|^2</span>，求证：<span class="tex-math">\max\limits_{\overline{\Omega}} \varphi = \max\limits_{\partial\Omega} \varphi</span>.（10分）</p>
<p><strong>【解答】</strong> （作业题，之前也考过）注意到 <span class="tex-math tex-display">\begin{cases}
\sum\limits_{i,j} a_{ij}\partial_{ij} \text{ 以及}\\
\text{平均曲率方程}\ H(u) = f(x)
\end{cases}</span> 在转动坐标系（即做正交变换）下保持不变.</p>
<p><strong>证明：</strong> 要证 <span class="tex-math">\sum_{i,j} a_{ij}\varphi_{ij} \ge 0 \text{ in } \Omega \xRightarrow{\text{M.P.}} \max\limits_{\overline{\Omega}} \varphi = \max\limits_{\partial\Omega} \varphi</span>.</p>
<p><span class="tex-math">\forall p \in \Omega</span>，在一点 <span class="tex-math">p</span> 计算，转动坐标系，不妨设 <span class="tex-math">\partial_{x_1} \parallel Du \Rightarrow u_1 = |Du|</span>，<span class="tex-math">u_2 = 0</span> at <span class="tex-math">p</span>.</p>
<p>由 <span class="tex-math">\varphi_i = 2 u_k u_{ki}</span>，<span class="tex-math">\varphi_{ij} = 2 u_{ki} u_{kj} + 2 u_k u_{kij}</span>，得 <span class="tex-math tex-display">\sum_{i,j} a_{ij}\varphi_{ij}
  = \underbrace{2 \sum_{i,j} a_{ij} u_{ki} u_{kj}}_{\circled{1}}
  + \underbrace{2 \sum_k u_k \left(\sum_{i,j} a_{ij} u_{ijk}\right)}_{\circled{2}}.</span> 对方程 <span class="tex-math">\sum_{i,j} a_{ij} u_{ij} = 0</span> 求导，得 <span class="tex-math">\sum_{i,j} (a_{ij} u_{ijk} + \partial_k a_{ij} \cdot u_{ij}) = 0</span>. 又因为 <span class="tex-math tex-display">\partial_k a_{ij} = 2 u_l u_{lk} \delta_{ij} - u_{ik} u_j - u_{jk} u_i,</span> 所以 <span class="tex-math tex-display">\begin{align*}
  \circled{2}
  &amp;= -2 \sum_{k,i,j} u_k \cdot \partial_k a_{ij} \cdot u_{ij}
   = -4 \sum_{k,l} u_k u_{kl} u_l \Delta u + 4 \sum_{i,j,k} u_k u_{ik} u_j u_{ij} \\
  &amp;= -4 |Du|^2 u_{11} \Delta u + 4 |Du|^2 \sum_i u_{1i}^2 \\
  &amp;\ge -4 |Du|^2 u_{11} u_{22}
   = \frac{4 |Du|^2}{1 + |Du|^2} u_{11}^2 \ge 0 \qquad \text{at } p
\end{align*}</span> （在 <span class="tex-math">p</span> 处有 <span class="tex-math">(a_{ij}) = \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 1 + |Du|^2 \end{pmatrix}</span>，由方程 <span class="tex-math">\sum_{i,j} a_{ij} u_{ij} = 0 \Rightarrow u_{11} + (1 + |Du|^2) u_{22} = 0</span> at <span class="tex-math">p</span>）。</p>
<p>显然 <span class="tex-math">\circled{1} \ge 0 \Rightarrow \sum_{i,j} a_{ij}\varphi_{ij} \ge 0 \text{ in } \Omega</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\Omega \subset \mathbb{R}^2</span> 有界区域，考虑平均曲率方程 <span class="tex-math">H(u) \triangleq \sum_{i=1}^2 D_i\left(\frac{u_i}{\sqrt{1+|Du|^2}}\right) = f(x)</span>，即 <span class="tex-math">\sum_{i,j=1}^2 a_{ij} u_{ij} = f(x)(1+|Du|^2)^{\frac{3}{2}}</span>，其中 <span class="tex-math">u \in C^3(\overline{\Omega})</span>，<span class="tex-math">f \in C^1(\overline{\Omega})</span>，求证：<span class="tex-math">\max\limits_{\overline{\Omega}} |Du| \le C\bigl(\max_{\partial\Omega} |Du| + 1\bigr)</span>，其中 <span class="tex-math">C</span> 依赖于 <span class="tex-math">|u|_{L^\infty}</span>，<span class="tex-math">|f|_{C^1}</span>.（10分）</p>
<p>（Hint: 考虑辅助函数 <span class="tex-math">\varphi = \mathrm{e}^{\alpha_0 u} |Du|^2</span>，<span class="tex-math">\alpha_0</span> 充分大待定.）</p>
<p><strong>【解答】</strong> </p>
<p><strong>证明：</strong> 考虑辅助函数 <span class="tex-math">\varphi = \mathrm{e}^{\alpha u} |Du|^2</span>，<span class="tex-math">\alpha &gt; 0</span> 充分大待定.</p>
<p>设 <span class="tex-math">\max\limits_{\overline{\Omega}} \varphi</span> 在 <span class="tex-math">x_0 \in \overline{\Omega}</span> 达到.</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>若 <span class="tex-math">x_0 \in \partial\Omega</span>，trivial.</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>若 <span class="tex-math">x_0 \in \Omega</span>，不妨设 <span class="tex-math">|Du|(x_0) &gt; 1</span>（否则 <span class="tex-math">\varphi \le \varphi(x_0) \le C \Rightarrow \max\limits_{\overline{\Omega}} |Du| \le C</span>）。</p>
<p>考虑 <span class="tex-math">\phi = \log\varphi = \alpha u + \log |Du|^2</span>，则 <span class="tex-math">\phi</span> 在 <span class="tex-math">x_0 \in \Omega</span> 达到局部最大值. 故在 <span class="tex-math">x_0</span> 处有 <span class="tex-math tex-display">\begin{align*}
    0 &amp;= \phi_i = \alpha u_i + \frac{2 u_k u_{ki}}{|Du|^2}, \qquad\text{\circled{1}} \\
    0 &amp;\ge (\phi_{ij}) = \left(\alpha u_{ij} + \frac{2 u_{ki} u_{kj} + 2 u_k u_{kij}}{|Du|^2} - \frac{D_i(|Du|^2) D_j(|Du|^2)}{|Du|^4}\right). \qquad\text{\circled{2}}
\end{align*}</span> 在 <span class="tex-math">x_0</span> 处，转动坐标系，不妨设 <span class="tex-math">u_1 = |Du|</span>，<span class="tex-math">u_2 = 0</span>，于是 <span class="tex-math tex-display">(a_{ij}) = \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; 1 + |Du|^2 \end{pmatrix} \qquad \text{at } x_0.</span> 由 <span class="tex-math">\circled{1} \Rightarrow u_{11} = -\frac{\alpha}{2}|Du|^2</span>，<span class="tex-math">u_{12} = 0</span>.</p>
<p>由方程 <span class="tex-math">\sum_{i,j} a_{ij} u_{ij} = f(x)(1 + |Du|^2)^{\frac{3}{2}} \xRightarrow{\text{at } x_0} (1 + |Du|^2) u_{22} = f(1 + |Du|^2)^{\frac{3}{2}} + \frac{\alpha}{2}|Du|^2</span>.</p>
<p>由 <span class="tex-math">\circled{2}</span> 得 <span class="tex-math tex-display">\begin{align*}
    0 &amp;\ge \sum_{i,j} a_{ij}\phi_{ij}
       = \alpha \sum_{i,j} a_{ij} u_{ij}
       + \frac{2 \sum_{i,j} a_{ij} u_{ki} u_{kj}}{|Du|^2} \\
      &amp;\qquad + \frac{2 \sum_k u_k \left(\sum_{i,j} a_{ij} u_{ijk}\right)}{|Du|^2}
       - \sum_{i,j} \frac{a_{ij} D_i(|Du|^2) D_j(|Du|^2)}{|Du|^4} \\
      &amp;\xlongequal{\circled{1},\,\text{方程}}
         \alpha f(x)(1 + |Du|^2)^{\frac{3}{2}}
       + \frac{2}{|Du|^2}\left[u_{11}^2 + (1 + |Du|^2) u_{22}^2\right] \\
      &amp;\qquad + \underbrace{\frac{2 \sum_k u_k \left(\sum_{i,j} a_{ij} u_{ijk}\right)}{|Du|^2}}_{A}
       - \alpha^2 \underbrace{\sum_{i,j} a_{ij} u_i u_j}_{=\,|Du|^2} \\
      &amp;= \alpha f(x)(1 + |Du|^2)^{\frac{3}{2}}
       - \frac{\alpha^2}{2}|Du|^2
       + \underbrace{\frac{2}{|Du|^2(1 + |Du|^2)}\left[f(1 + |Du|^2)^{\frac{3}{2}} + \frac{\alpha}{2}|Du|^2\right]^2}_{\ge\, 0}
       + A. \tag*{\circled{*}}
\end{align*}</span> 对方程求导，得 <span class="tex-math tex-display">\sum_{i,j} (a_{ij} u_{ijk} + \partial_k a_{ij} \cdot u_{ij})
    = 3 f (1 + |Du|^2)^{\frac{1}{2}} u_l u_{lk} + f_k (1 + |Du|^2)^{\frac{3}{2}}.</span> 取 <span class="tex-math">k = 1</span>，注意到 <span class="tex-math">\partial_1 a_{ij} = 2 |Du| u_{11} \delta_{ij} - u_{1i} u_j - u_{1j} u_i</span>，于是 <span class="tex-math tex-display">\begin{align*}
    A &amp;= \frac{2}{|Du|} \sum_{i,j} a_{ij} u_{ij1}
       = -\frac{2}{|Du|} \sum_{i,j} \partial_1 a_{ij} \cdot u_{ij}
         + 6 f (1 + |Du|^2)^{\frac{1}{2}} u_{11}
         + \frac{2 f_1 (1 + |Du|^2)^{\frac{3}{2}}}{|Du|} \\
      &amp;= -4 u_{11} \Delta u + 4 \sum_i u_{1i}^2
         + 6 f (1 + |Du|^2)^{\frac{1}{2}} u_{11}
         + \frac{2 f_1 (1 + |Du|^2)^{\frac{3}{2}}}{|Du|} \\
      &amp;= -4 u_{11} u_{22}
         + 6 f (1 + |Du|^2)^{\frac{1}{2}} u_{11}
         + \frac{2 f_1 (1 + |Du|^2)^{\frac{3}{2}}}{|Du|} \\
      &amp;= \frac{2\alpha |Du|^2}{1 + |Du|^2}\left[f(1 + |Du|^2)^{\frac{3}{2}} + \frac{\alpha}{2}|Du|^2\right]
         - 3\alpha f (1 + |Du|^2)^{\frac{1}{2}} |Du|^2
         + \frac{2 f_1}{|Du|}(1 + |Du|^2)^{\frac{3}{2}} \\
      &amp;= -\alpha f(x)(1 + |Du|^2)^{\frac{1}{2}} |Du|^2
         + \frac{\alpha^2 |Du|^4}{1 + |Du|^2}
         + \frac{2 f_1}{|Du|}(1 + |Du|^2)^{\frac{3}{2}}.
\end{align*}</span> 代入 <span class="tex-math">\circled{*}</span> 式，得 <span class="tex-math tex-display">\begin{align*}
    0 &amp;\ge \alpha^2 \frac{|Du|^4}{1 + |Du|^2} - \frac{\alpha^2}{2}|Du|^2
         + \alpha f(x)\left((1 + |Du|^2)^{\frac{3}{2}} - (1 + |Du|^2)^{\frac{1}{2}} |Du|^2\right)
         + \frac{2 f_1}{|Du|}(1 + |Du|^2)^{\frac{3}{2}} \\
      &amp;= \frac{\alpha^2}{2} \frac{|Du|^4}{1 + |Du|^2} - \frac{\alpha^2}{2}\frac{|Du|^2}{1 + |Du|^2}
         + \alpha f (1 + |Du|^2)^{\frac{1}{2}}
         + \frac{2 f_1}{|Du|}(1 + |Du|^2)^{\frac{3}{2}} \\
      &amp;\ge \frac{\alpha^2}{4}|Du|^2 - C_1 |Du|^2 - \frac{\alpha^2}{2} - C_1 \alpha |Du| \qquad \bigl(|Du|(x_0) &gt; 1,\ C_1 \sim |f|_{C^1}\bigr).
\end{align*}</span> 取 <span class="tex-math">\alpha</span> 充分大，得 <span class="tex-math">C|Du|^2 - C|Du| - C \le 0 \Rightarrow |Du|(x_0) \le C</span>.</p>
</dd>
</dl>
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
<p><strong>【解答】</strong> （Harnack 不等式）见笔记和 Evans 书.</p>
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
<p><strong>【解答】</strong> （Pohozaev 恒等式）见笔记和 Evans 书.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">u</span> 满足 <span class="tex-math">\Delta u = 0 \text{ in } B_1^n \setminus \{0\}</span>，<span class="tex-math">|u| \le M</span>，<span class="tex-math">n \ge 3</span>.<br />
求证：<span class="tex-math">u</span> 可以延拓到 <span class="tex-math">B_1^n</span> 上使得 <span class="tex-math">\Delta u = 0 \text{ in } B_1^n</span>.（10分）</p>
<p><strong>【解答】</strong> </p>
<p><strong>证明：</strong> 只需证：<span class="tex-math">\int_{B_1} u \Delta\varphi \,\mathrm{d}x = 0</span>，<span class="tex-math">\forall \varphi \in C_c^\infty(B_1)</span>，即 <span class="tex-math">u</span> 分布意义下是调和的，则由 Weyl 引理 <span class="tex-math">\Rightarrow u \in C^\infty(B_1)</span> 且 <span class="tex-math">\Delta u = 0 \text{ in } B_1</span>.</p>
<p>考虑截断函数 <span class="tex-math">\rho \in C_c^\infty(B_{2\varepsilon})</span>，s.t. <span class="tex-math">\rho = 1 \text{ in } B_\varepsilon</span>，<span class="tex-math">0 \le \rho \le 1</span>，<span class="tex-math">|\nabla^k \rho| \le \frac{C_{n,k}}{\varepsilon^k}</span>.</p>
<p><span class="tex-math">\forall \varphi \in C_c^\infty(B_1)</span>， <span class="tex-math tex-display">\begin{align*}
  \int_{B_1} u \Delta\varphi \,\mathrm{d}x
  &amp;= \underbrace{\int_{B_1} u \Delta\bigl(\varphi(1 - \rho)\bigr) \,\mathrm{d}x}_{=\,0\ (\Delta u = 0 \text{ in } B_1 \setminus \{0\})}
   + \int_{B_1} u \Delta(\varphi\rho) \,\mathrm{d}x \\
  &amp;= \int_{B_1} u \cdot \Bigl[\underbrace{\Delta\varphi \cdot \rho}_{\circled{1}} + \underbrace{2\nabla\varphi \cdot \nabla\rho}_{\circled{2}} + \underbrace{\varphi \Delta\rho}_{\circled{3}}\Bigr] \,\mathrm{d}x.
\end{align*}</span> <span class="tex-math">\because |u| \le M</span>，<span class="tex-math">\therefore |\circled{1}| \le C M \varepsilon^n</span>，<span class="tex-math">|\circled{2}| \le C M \varepsilon^{n-1}</span>，<span class="tex-math">|\circled{3}| \le C M \varepsilon^{n-2}</span>.</p>
<p>当 <span class="tex-math">n \ge 3</span> 时，有 <span class="tex-math">|\circled{1} + \circled{2} + \circled{3}| \le C M \varepsilon^{n-2} \to 0 \ (\varepsilon\to 0)</span>， <span class="tex-math tex-display">\Rightarrow \int_{B_1} u \Delta\varphi \,\mathrm{d}x = 0, \quad \forall \varphi \in C_c^\infty(B_1)
  \xRightarrow{\text{Weyl 引理}} u \in C^\infty(B_1),\ \Delta u = 0 \text{ in } B_1. </span></p>
<p><strong>附：Weyl 引理及其推论的证明</strong></p>
<p>设 <span class="tex-math">\Omega \subset \mathbb{R}^n</span> 为开区域，<span class="tex-math">n \ge 3</span>.</p>
<p><strong>引理（Weyl 引理）：</strong>设 <span class="tex-math">u \in \mathcal{D}'(\Omega)</span>（<span class="tex-math">\Omega</span> 上的分布，即 <span class="tex-math">C_c^\infty(\Omega)</span> 的有界线性泛函），若 <span class="tex-math">\langle u, \Delta\varphi \rangle = 0</span>，<span class="tex-math">\forall \varphi \in C_c^\infty(\Omega)</span>，则 <span class="tex-math">\exists\, v \in C^\infty(\Omega)</span> 且 <span class="tex-math">\Delta v = 0 \text{ in } \Omega</span>，s.t. <span class="tex-math">u = v \text{ in } \mathcal{D}'(\Omega)</span>.</p>
<p><strong>证明：</strong> 对 <span class="tex-math">\forall</span> 开集 <span class="tex-math">W \subset\subset \Omega</span>，设 <span class="tex-math">f</span> 是 <span class="tex-math">W</span> 的截断函数（即：<span class="tex-math">f = 1 \text{ in } W</span>，<span class="tex-math">0 \le f \le 1</span>，<span class="tex-math">f \in C_c^\infty(\Omega)</span>）。</p>
<p>考虑基本解 <span class="tex-math">\Gamma(r) = c_n r^{2-n}</span>，<span class="tex-math">\Gamma(x) \triangleq \Gamma(|x|)</span>，则有：<span class="tex-math">-\Delta\Gamma = \delta \text{ in } \mathcal{D}'(\Omega)</span>（即：<span class="tex-math">-\int \Gamma \Delta\phi = \phi(0)</span>，<span class="tex-math">\forall \phi \in C_c^\infty</span>）。</p>
<p>记 <span class="tex-math">A(x, y) = \Delta f(y) \Gamma(x, y) - 2 \nabla f(y) \cdot \nabla\Gamma(x - y)</span>，<span class="tex-math">x \in W,\ y \in \Omega</span>. 则由 <span class="tex-math">x \in W \Rightarrow \exists\,\varepsilon&gt; 0</span>，s.t. <span class="tex-math">B_\varepsilon(x) \subset W \Rightarrow</span> 当 <span class="tex-math">y \in B_\varepsilon(x)</span>，有 <span class="tex-math">\Delta f(y) = 0</span>，<span class="tex-math">\nabla f(y) = 0 \Rightarrow A(x, y)</span> 良定且固定 <span class="tex-math">x</span>，有 <span class="tex-math">A(x, \cdot) \in C_c^\infty(\Omega)</span>.</p>
<p>记 <span class="tex-math">v(x) = \langle u, A(x, \cdot) \rangle</span>，<span class="tex-math">x \in W \Rightarrow v \in C^\infty(W)</span>，<span class="tex-math">\Delta v = 0</span>.</p>
<p>对 <span class="tex-math">\forall g \in C_c^\infty(W)</span>，有： <span class="tex-math tex-display">\begin{align*}
\int_W v(x) g(x) \,\mathrm{d}x
&amp;= \left\langle u,\ \int_W A(x, \cdot) g(x) \,\mathrm{d}x \right\rangle \\
&amp;= \bigl\langle u(y),\ \Delta f(y) (\Gamma * g)(y) + 2 \nabla f(y) \cdot (\nabla\Gamma * g)(y) \bigr\rangle \\
&amp;= \Bigl\langle u,\ \Delta\bigl(\underbrace{f \cdot \Gamma * g}_{\in\, C_c^\infty(\Omega)}\bigr) - f \cdot (\Gamma * \Delta g) \Bigr\rangle
 = \bigl\langle u,\ -f \cdot (\Gamma * \Delta g) \bigr\rangle \\
&amp;= \langle u,\ f \cdot g \rangle
 = \langle u,\ g \rangle
 \implies u|_W = v \text{ in } \mathcal{D}'(\Omega).
\end{align*}</span> 对 <span class="tex-math">W_1 \subset\subset W_2 \subset\subset \Omega</span>，得到 <span class="tex-math">v_1 = u|_{W_1}</span>，<span class="tex-math">v_2 = u|_{W_2} \text{ in } \mathcal{D}'(\Omega) \Rightarrow v_2|_{W_1} = v_1 \xRightarrow{\text{拼接}} u = v \text{ in } \mathcal{D}'(\Omega)</span>.</p>
<p><strong>推论（Cor）：</strong>若 <span class="tex-math">u \in L_{\mathrm{loc}}^1(\Omega)</span>，<span class="tex-math">\int_\Omega u \Delta\varphi \,\mathrm{d}x = 0</span>，<span class="tex-math">\forall \varphi \in C_c^\infty(\Omega)</span>，则 <span class="tex-math">\exists\, v \in C^\infty(\Omega)</span> 且 <span class="tex-math">\Delta v = 0 \text{ in } \Omega</span>，s.t. <span class="tex-math">u \xlongequal{\text{a.e.}} v</span>.</p>
<p><strong>证明：</strong> 由 Weyl 引理 <span class="tex-math">\Rightarrow u = v \text{ in } \mathcal{D}'(\Omega)</span>.</p>
<p><span class="tex-math">\because u, v \in L_{\mathrm{loc}}^1(\Omega)</span>，<span class="tex-math">u = v \text{ in } \mathcal{D}'(\Omega) \Rightarrow \int_\Omega (u - v)\phi \,\mathrm{d}x = 0</span>，<span class="tex-math">\forall \phi \in C_c^\infty(\Omega)</span>.</p>
<p><span class="tex-math">\therefore</span> 记 <span class="tex-math">w = u - v</span>，对 <span class="tex-math">\forall \phi \in C_c^\infty(\Omega)</span>，记 <span class="tex-math">\phi_\varepsilon\triangleq \eta_\varepsilon* \phi</span>，<span class="tex-math">w_\varepsilon\triangleq \eta_\varepsilon* w</span>，有 <span class="tex-math tex-display">0 = \int_\Omega w \phi_\varepsilon\,\mathrm{d}x = \int_\Omega w_\varepsilon\phi \,\mathrm{d}x \implies w_\varepsilon= 0.</span> <span class="tex-math">\because w \in L_{\mathrm{loc}}^1 \Rightarrow w_\varepsilon\xrightarrow{L_{\mathrm{loc}}^1} w \Rightarrow w \xlongequal{\text{a.e.}} 0</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\Omega \subset \mathbb{R}^n</span> 有界光滑，<span class="tex-math">p \in [2, +\infty)</span>，求证：<span class="tex-math">\|Du\|_{L^p} \le C \|u\|_{L^p}^{\frac{1}{2}} \|D^2 u\|_{L^p}^{\frac{1}{2}}</span>，<span class="tex-math">\forall u \in W_0^{1,p}(\Omega) \cap W^{2,p}(\Omega)</span>，其中 <span class="tex-math">C</span> 依赖于 <span class="tex-math">n</span>，<span class="tex-math">p</span>.（10分）</p>
<p><strong>【解答】</strong> </p>
<p><strong>证明：</strong> <span class="tex-math">\forall u \in W_0^{1,p}(\Omega) \cap W^{2,p}(\Omega)</span>，<span class="tex-math">\exists\, v_k \in C_c^\infty(\Omega)</span>，<span class="tex-math">w_k \in C^\infty(\overline{\Omega})</span>，s.t. <span class="tex-math tex-display">v_k \xrightarrow{W^{1,p}} u, \qquad w_k \xrightarrow{W^{2,p}} u \implies |w_k|_{W^{2,p}} \le C \text{（独立于 $k$）}.</span> 于是 <span class="tex-math tex-display">\begin{array}{ccl}
  \displaystyle \int_\Omega \nabla v_k \cdot \nabla w_k \cdot |\nabla w_k|^{p-2} \,\mathrm{d}x
  &amp; \xlongequal{v_k \in C_c^\infty(\Omega)}
  &amp; \displaystyle -\int_\Omega v_k \cdot \operatorname{div}\bigl(|\nabla w_k|^{p-2}\nabla w_k\bigr) \,\mathrm{d}x \\[10pt]
  \Big\downarrow \scriptstyle k \to \infty\text{（Claim）}
  &amp; &amp; \displaystyle \le C |v_k|_{L^p} |\nabla w_k|_{L^p}^{p-2} |\nabla^2 w_k|_{L^p} \\[8pt]
  &amp; &amp; \qquad \Big\downarrow \scriptstyle k \to \infty \\[8pt]
  \displaystyle \int_\Omega |Du|^p \,\mathrm{d}x
  &amp; \le
  &amp; \displaystyle C |u|_{L^p} |\nabla u|_{L^p}^{p-2} |\nabla^2 u|_{L^p}.
  \end{array}</span></p>
<p><strong>Claim：</strong><span class="tex-math">\lim\limits_{k \to \infty} \int_\Omega \nabla v_k \cdot \nabla w_k |\nabla w_k|^{p-2} \,\mathrm{d}x = \int_\Omega |Du|^p \,\mathrm{d}x</span>，<span class="tex-math">p \ge 2</span>.</p>
<p><strong>Claim 的证明：</strong>注意 <span class="tex-math">\nabla v_k \cdot \nabla w_k |\nabla w_k|^{p-2} = (\nabla v_k - \nabla w_k) \cdot \nabla w_k |\nabla w_k|^{p-2} + |\nabla w_k|^p</span>. <span class="tex-math tex-display">\begin{align*}
  \because\quad \left|\int_\Omega (\nabla v_k - \nabla w_k) \cdot \nabla w_k |\nabla w_k|^{p-2} \,\mathrm{d}x\right|
  &amp;\le C |\nabla v_k - \nabla w_k|_{L^p} |\nabla w_k|_{L^p}^{p-1} \\
  &amp;\le C |\nabla v_k - \nabla w_k|_{L^p} \to 0 \qquad (k \to \infty),
\end{align*}</span> <span class="tex-math tex-display">\therefore\quad \lim_{k \to \infty} \int_\Omega \nabla v_k \cdot \nabla w_k |\nabla w_k|^{p-2} \,\mathrm{d}x
  = \lim_{k \to \infty} \int_\Omega |\nabla w_k|^p \,\mathrm{d}x
  = \int_\Omega |Du|^p \,\mathrm{d}x. </span></p>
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
<p><strong>【解答】</strong> 见笔记和 Evans 书.</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（有限传播速度）设 <span class="tex-math">u</span> 是 <span class="tex-math">u_{tt} - \Delta u = 0 \text{ in } \mathbb{R}^n \times (0, \infty)</span> 的光滑解，设 <span class="tex-math">x_0 \in \mathbb{R}^n</span>，<span class="tex-math">t_0 &gt; 0</span>，记 <span class="tex-math">K \triangleq \{(x, t) : |x - x_0| \le t_0 - t\}</span>，<span class="tex-math">K_t \triangleq \{x : |x - x_0| \le t_0 - t\}</span>，求证：若 <span class="tex-math">u = u_t = 0 \text{ in } K_0</span>，则 <span class="tex-math">u \equiv 0 \text{ in } K</span>.（10分）</p>
<p><strong>【解答】</strong> 见笔记和 Evans 书.</p>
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
<p><strong>【解答】</strong> </p>
<p><strong>证明：</strong> 方程 <span class="tex-math">\times u_t</span> 积分，得 <span class="tex-math tex-display">\int_U \bigl(u_t u_{tt} + d u_t^2 - \Delta u \cdot u_t + c u u_t\bigr) \,\mathrm{d}x = 0.</span> 对 <span class="tex-math">-\int_U \Delta u \cdot u_t \,\mathrm{d}x</span> 分部积分（注意：<span class="tex-math">u_t = 0 \text{ on } \partial U \times [0, T]</span>）得 <span class="tex-math">\int_U u_i u_{it} \,\mathrm{d}x</span>，从而 <span class="tex-math tex-display">\frac{1}{2}\frac{\,\mathrm{d}}{\,\mathrm{d}t} \int_U \bigl(u_t^2 + |Du|^2\bigr) \,\mathrm{d}x = -\int_U d u_t^2 \,\mathrm{d}x + \int_U c u u_t \,\mathrm{d}x.</span> 进一步有 <span class="tex-math tex-display">\frac{1}{2}\frac{\,\mathrm{d}}{\,\mathrm{d}t} \int_U \bigl(u_t^2 + |Du|^2 + u^2\bigr) \,\mathrm{d}x
  = \int_U \bigl(-d u_t^2 + (c + 1) u u_t\bigr) \,\mathrm{d}x
  \le C \int_U \bigl(u_t^2 + u^2\bigr) \,\mathrm{d}x.</span> 设 <span class="tex-math">\eta(t) = \int_U \bigl(u_t^2(t) + |Du|^2(t) + u^2(t)\bigr) \,\mathrm{d}x</span>，则 <span class="tex-math">\eta'(t) \le C \eta(t)</span>，于是 <span class="tex-math tex-display">\eta(t) \le \mathrm{e}^{Ct} \eta(0) = 0 \implies u \equiv 0 \quad \text{on } U \times [0, T]. </span></p>
</dd>
</dl>
</dd>
</dl>
</div>
