---
title: "2024 年春季学期概率论（H）期末试卷"
---

# 2024 年春季学期概率论（H）期末试卷

<div class="exam-links">

[下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-sms/pdf/2024-spring-final-h.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-sms/latex/2024-spring-final-h/2024-spring-final-h.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>第一大题 (<span class="tex-math">10'</span>)</strong>（二选一作答即可）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写一个概率论与其他学科有关的例子</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出一个矩母函数只有纯虚零点的随机变量</p>
</dd>
</dl>
<p><strong>第二大题 (<span class="tex-math">20'</span>)</strong></p>
<p>计算 Wigner 半圆律的矩并验证 Riesz 条件</p>
<p><strong>第三大题 (<span class="tex-math">20'</span>)</strong></p>
<p>计算 <span class="tex-math">n</span> 元正态分布 <span class="tex-math">N(\mu, \Sigma)</span> 的熵</p>
<p><strong>第四大题 (<span class="tex-math">20'</span>)</strong></p>
<p>证明 Curie–Weiss 模型中配分函数满足 <span class="tex-math tex-display">\lim_{N \to \infty} \frac{1}{N} \log Z_{N,\beta,h} = \max_{m \in [-1,1]} \beta d m^2 + \beta h m + S(m)</span></p>
<p><strong>第五大题 (<span class="tex-math">20'</span>)</strong></p>
<p><span class="tex-math">X_1, \dots, X_n, Y_1, \dots, Y_n</span> 是一列独立随机变量，且满足 <span class="tex-math">\mathrm{E}[X_i] = \mathrm{E}[Y_i]</span>，<span class="tex-math">\mathrm{E}[X_i^2] = \mathrm{E}[Y_i^2]</span>，<span class="tex-math">f \colon \mathbb{R}^n \to \mathbb{R}</span> 三阶可微，<span class="tex-math">U = (X_1, \dots, X_n)</span>，<span class="tex-math">V = (Y_1, \dots, Y_n)</span></p>
<p>证明对任何可微函数 <span class="tex-math">g \colon \mathbb{R} \to \mathbb{R}</span> 和 <span class="tex-math">K &gt; 0</span>，有 <span class="tex-math tex-display">\begin{align*}
  \bigl|\mathrm{E}[g(f(U))] - \mathrm{E}[g(f(V))]\bigr|
  &amp;\le C_2(g)\lambda_3(f) \sum_{i=1}^n \left(\mathrm{E}\bigl[|X_i|^3 I_{|X_i| \le K}\bigr] + \mathrm{E}\bigl[|Y_i|^3 I_{|Y_i| \le K}\bigr]\right) \\
  &amp;\quad + C_1(g)\lambda_2(f) \sum_{i=1}^n \left(\mathrm{E}\bigl[X_i^2 I_{|X_i| &gt; K}\bigr] + \mathrm{E}\bigl[Y_i^2 I_{|Y_i| &gt; K}\bigr]\right)
\end{align*}</span> 其中 <span class="tex-math tex-display">\begin{align*}
  C_2(g) &amp;= \frac{1}{6}\|g'\|_\infty + \frac{1}{2}\|g''\|_\infty + \frac{1}{6}\|g'''\|_\infty, \qquad C_1(g) = \|g'\|_\infty + \|g''\|_\infty, \\
  \lambda_r(f) &amp;= \sup\left\{ |\partial_i^p f|^{\frac{r}{p}} : 1 \le i \le n,\, 1 \le p \le r \right\}.
\end{align*}</span></p>
<p>Hint：令 <span class="tex-math">Z_i = (X_1, \dots, X_i, Y_{i+1}, \dots, Y_n)</span>，<span class="tex-math">W_i = (X_1, \dots, 0, Y_{i+1}, \dots, Y_n)</span>，并定义 <span class="tex-math">h(Z_i) = g(f(Z_i))</span>，将 <span class="tex-math">h</span> 在 <span class="tex-math">W_i</span> 处对 <span class="tex-math">X_i</span> 进行展开</p>
<p><strong>第六大题 (<span class="tex-math">20'</span>)</strong></p>
<p><span class="tex-math">H_N = (h_{ij}^N)_{1 \le i,j \le N}</span> 为 <span class="tex-math">N \times N</span> 的对称矩阵，<span class="tex-math">\{h_{ij}^N : 1 \le i \le j \le N\}</span> 为独立同分布随机变量，均同分布于 <span class="tex-math">Y</span>，其中 <span class="tex-math">Y</span> 奇阶矩为零，偶阶矩有界，且 <span class="tex-math">\mathrm{E}[Y^2] = 1</span>。</p>
<p>定义 <span class="tex-math">X_{k,N} = \dfrac{1}{N}\mathrm{Tr}\!\left[\left(\dfrac{H_N}{\sqrt{N}}\right)^k\right]</span>，<span class="tex-math">\gamma_k = \lim\limits_{N \to \infty} \mathrm{E}[X_{k,N}]</span></p>
<p>(i) 写出 <span class="tex-math">\gamma_k</span> (ii) 证明 <span class="tex-math">X_{k,N} \xrightarrow{P} \gamma_k</span> (iii) 证明 <span class="tex-math">X_{k,N} \xrightarrow{\mathrm{a.s.}} \gamma_k</span></p>
</div>
