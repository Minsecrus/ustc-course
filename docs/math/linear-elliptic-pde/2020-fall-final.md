---
title: "2020 年秋季学期二阶线性椭圆方程期末试卷（回忆版）"
---

# 2020 年秋季学期二阶线性椭圆方程期末试卷（回忆版）

<div class="exam-links">

[下载 PDF（86 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/linear-elliptic-pde/pdf/2020-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/linear-elliptic-pde/latex/2020-fall-final/2020-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>Exercise 1.</span></dt>
<dd>
<p>Given <span class="tex-math">\varphi \in C(\partial B_1)</span>, let <span class="tex-math tex-display">\begin{equation}
u(x) := \begin{cases}
\dfrac{1 - |x|^2}{n|B_1|} \displaystyle\int_{\partial B_1} \dfrac{\varphi(y)}{|x - y|^2} \,\mathrm{d}S_y, &amp; x \in B_1; \\[10pt]
\varphi(x), &amp; x \in \partial B_1.
\end{cases}
\end{equation}</span> <span class="exam-errata">（勘误：原文分母为 <span class="tex-math">|x - y|^2</span>，对一般维数 <span class="tex-math">n</span> 应为 <span class="tex-math">|x - y|^n</span>（Poisson 核）。）</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Prove that <span class="tex-math">\Delta u(x) = 0</span> in <span class="tex-math">B_1</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Prove that <span class="tex-math">u \in C(\bar{B}_1)</span>.</p>
</dd>
</dl>
</dd>
<dt><span>Exercise 2.</span></dt>
<dd>
<p>Solve the following problems.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>Prove one of the interpolation inequalities in Hölder space, that for any <span class="tex-math">u \in C^1(B_R)</span> and <span class="tex-math">\epsilon &gt; 0</span>, then <span class="tex-math tex-display">\begin{equation}
R^\alpha [u]_{C^{0,\alpha}(B_R)} \le \epsilon R |u|_{L^\infty(B_R)} + C_\epsilon |u|_{L^\infty}.
\end{equation}</span> <span class="exam-errata">（勘误：原文右端第一项为 <span class="tex-math">|u|_{L^\infty(B_R)}</span>，应为 <span class="tex-math">|Du|_{L^\infty(B_R)}</span>；末项省略了区域 <span class="tex-math">B_R</span>。）</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Assume that <span class="tex-math">\operatorname{osc}_{B_r(x)} u \le C_0 r^\alpha</span> for any <span class="tex-math">B_r(x) \subset \bar{B}_1</span>, then show that <span class="tex-math tex-display">\begin{equation}
[u]_{C^{0,\alpha}(\bar{B}_1)} \le C C_0,
\end{equation}</span> where <span class="tex-math">C</span> depends on <span class="tex-math">n</span> and <span class="tex-math">\alpha</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>Suppose that for any nonnegative <span class="tex-math">u \in H^1(\Omega)</span> solving <span class="tex-math">\partial_j(a_{ij}\partial_i u) = 0</span> weakly, we have <span class="tex-math tex-display">\begin{equation}
\sup_{B_{r/2}(x)} u \le C \inf_{B_r(x)} u
\end{equation}</span> for any <span class="tex-math">B_r(x) \subset \bar{B}_1</span>, where <span class="tex-math">C</span> is a constant. Try to prove that <span class="tex-math tex-display">\begin{equation}
[u]_{C^{0,\alpha}(B_{1/2})} \le C |u|_{L^\infty(B_1)}.
\end{equation}</span> <span class="exam-errata">（勘误：式 (4) 右端通常为 <span class="tex-math">\inf_{B_{r/2}(x)} u</span>（Harnack 不等式）。）</span></p>
</dd>
</dl>
</dd>
<dt><span>Exercise 3.</span></dt>
<dd>
<p>If <span class="tex-math">u \in C^3(\Omega) \cap C^1(\bar{\Omega})</span> satisfies the following PDE <span class="tex-math tex-display">\begin{equation}
a_{ij} D_{ij} u + b_i D_i u = f(x, u) \quad \text{in } \Omega,
\end{equation}</span> where <span class="tex-math">(a_{ij})_{n \times n} \ge \lambda I</span>, <span class="tex-math">a_{ij}, b_i \in C^1</span> and <span class="tex-math">f \in C^1(\bar{\Omega} \times \mathbb{R})</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>prove that there exists a constant depending on <span class="tex-math">\lambda, |a_{ij}|, |b_i|, |f|_{C^1(\bar{\Omega} \times [-|u|_{L^\infty}, |u|_{L^\infty}])}</span> s.t. <span class="tex-math tex-display">\begin{equation}
L(|Du|^2) \ge \lambda |D^2 u|^2 - C |Du|^2 - C.
\end{equation}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Prove that <span class="tex-math tex-display">\begin{equation}
\sup_{\Omega} |Du| \le \sup_{|Du|} + c,
\end{equation}</span> where <span class="tex-math">C</span> depends on <span class="tex-math">|u|^{L^\infty}</span> also.</p>
<p><span class="exam-errata">（勘误：式 (8) 原文右端应为 <span class="tex-math">\sup_{\partial\Omega} |Du| + C</span>；且“<span class="tex-math">|u|^{L^\infty}</span>”应为“<span class="tex-math">|u|_{L^\infty}</span>”。）</span></p>
</dd>
</dl>
</dd>
<dt><span>Exercise 4.</span></dt>
<dd>
<p><span class="tex-math">L = \partial_j(a_{ij}\partial_i)</span>, <span class="tex-math">Lu = 0</span>, <span class="tex-math">u \in H^1(B_1)</span> weak solution.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">k \ge 0</span>, <span class="tex-math">v = (u - k)^+</span> prove for any cutoff function <span class="tex-math">\eta \in C_0^1(B_1)</span> that <span class="tex-math tex-display">\begin{equation}
\int |D(\eta v)|^2 \le C \int v^2 |D\eta|^2.
\end{equation}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">A(k, r) := \{x \mid u(x) \ge k\}</span>, prove that <span class="tex-math tex-display">\begin{equation}
\int_{A(k, r)} (u - k)^2 \le \frac{1}{(R - r)^2} |A(k, R)|^{\frac{2}{n}} \int_{A(k, R)} (u - k)^2,
\end{equation}</span> where <span class="tex-math">0 &lt; r &lt; R \le 1</span>.</p>
<p><span class="exam-errata">（勘误：原文右端缺常数 <span class="tex-math">C</span>，且集合定义通常写作 <span class="tex-math">A(k, r) := \{x \in B_r \mid u(x) \ge k\}</span>。）</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>prove that <span class="tex-math tex-display">\begin{equation}
\sup_{B_{\frac{1}{2}}} u \le C |u^+|_{L^2}.
\end{equation}</span></p>
</dd>
</dl>
</dd>
</dl>
<p><span class="exam-recall-note">（回忆版注：原卷整理者说明：题目都是从书上摘的，漏写了很多条件（比如 <span class="tex-math">\Omega</span> 的边界正则性、算子的椭圆性等、常数 <span class="tex-math">C</span> 的依赖性等），但老师试卷上都注明了，不必担心，做不出来可以看看对比下教材看是否漏条件了。）</span></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><strong>Ex1.</strong> 可以看 Evans 第 2 章，学过微分方程 1 应该就能写了。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>Ex2.</strong> 第 1 问参考 [Han Qing] Lemma 4.1.2。第 2、3 问需要参考 [Regularity Theory for Elliptic PDE, Xavier Fernández-Real, Xavier Ros-Oton] 一书，第 2 问看 Appendix A (H1)，第 3 问看 2.1 节。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>Ex3.</strong> [Han-Lin] Proposition 2.18。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>Ex4.</strong> 这是 De Giorgi 迭代，算子比书上简单些，而且从 subsolution 改成了 solution，参考 [Han-Lin] Theorem 4.1。</p>
</dd>
</dl>
</div>
