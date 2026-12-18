---
title: "2019 年春季学期微分方程 II 期中试卷及参考解答"
---

# 2019 年春季学期微分方程 II 期中试卷及参考解答

<div class="exam-links">

[试题](/math/modern-pde/2019-spring-midterm) / [答案](/math/modern-pde/2019-spring-midterm-answers) / **试题+答案** · [下载 PDF（74 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2019-spring-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2019-spring-midterm/2019-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>始终设 <span class="tex-math">U \subset \mathbb{R}^n\ (n \ge 2)</span> 为有界连通开集，其边界 <span class="tex-math">\partial U</span> 光滑。总分 120，满分 100。</strong></p>
<h2 class="unnumbered" id="一判断题4-times-15-分">一、判断题（<span class="tex-math">4 \times 15</span> 分）</h2>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>Hölder 空间 <span class="tex-math">C^{1,\alpha}(\overline{U}),\ 0 &lt; \alpha \le 1</span>，为 Banach 空间。</p>
<p><strong>【解答】</strong> 原卷手写：<span class="tex-math">\checkmark</span></p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>Sobolev 空间 <span class="tex-math">W^{1,p}(U),\ 1 \le p \le \infty</span>，为 Banach 空间。</p>
<p><strong>【解答】</strong> 原卷手写：<span class="tex-math">\checkmark</span></p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>几乎处处可微的函数必然有 1 阶弱导数。</p>
<p><strong>【解答】</strong> 原卷手写：<span class="tex-math">\times</span></p>
</dd>
<dt><span>4)</span></dt>
<dd>
<p>设 <span class="tex-math">u \in W^{1,p}(U),\ 1 \le p &lt; \infty</span>，则存在 <span class="tex-math">u_m \in C^{\infty}(\overline{U})</span> 使得 <span class="tex-math">u_m \to u\ \text{in } W^{1,p}(U)</span>。</p>
<p><strong>【解答】</strong> 原卷手写：<span class="tex-math">\checkmark</span></p>
</dd>
<dt><span>5)</span></dt>
<dd>
<p>设 <span class="tex-math">u \in W^{1,p}(U),\ 1 \le p &lt; \infty</span>，则存在 <span class="tex-math">u_m \in C_0^{\infty}(U)</span> 使得 <span class="tex-math">u_m \to u\ \text{in } W^{1,p}(U)</span>。</p>
<p><strong>【解答】</strong> 原卷手写：<span class="tex-math">\times</span></p>
</dd>
<dt><span>6)</span></dt>
<dd>
<p>设 <span class="tex-math">u \in W^{1,p}(\mathbb{R}^n),\ 1 \le p &lt; \infty</span>，则存在 <span class="tex-math">u_m \in C_0^{\infty}(\mathbb{R}^n)</span> 使得 <span class="tex-math">u_m \to u\ \text{in } W^{1,p}(\mathbb{R}^n)</span>。</p>
<p><strong>【解答】</strong> 原卷手写：<span class="tex-math">\checkmark</span></p>
</dd>
<dt><span>7)</span></dt>
<dd>
<p>设 <span class="tex-math">u \in H^1(U),\ n \ge 3</span>，则 <span class="tex-math">u \in L^{\frac{2n}{n-2}}(U)</span>。</p>
<p><strong>【解答】</strong> 原卷手写：<span class="tex-math">\checkmark</span>（原卷右侧手写：<span class="tex-math">W^{1,2}(U)</span>）</p>
</dd>
<dt><span>8)</span></dt>
<dd>
<p>设 <span class="tex-math">u \in H^1(U),\ n = 2</span>，则 <span class="tex-math">u \in L^{\infty}(U)</span>。</p>
<p><strong>【解答】</strong> 原卷手写：<span class="tex-math">\times</span></p>
</dd>
<dt><span>9)</span></dt>
<dd>
<p>设 <span class="tex-math">u \in W^{1,n+1}(U)</span>，则存在 <span class="tex-math">U</span> 上的连续函数 <span class="tex-math">u^*</span> 使得 <span class="tex-math">u^* = u,\ \text{a.e.}</span></p>
<p><strong>【解答】</strong> 原卷手写：<span class="tex-math">\checkmark</span></p>
</dd>
<dt><span>10)</span></dt>
<dd>
<p>设 <span class="tex-math">\{u_k\}_{k=1}^{\infty}</span> 满足 <span class="tex-math">u_k \in H^1(U)</span> 并且无子列在 <span class="tex-math">L^2(U)</span> 中收敛，则 <span class="tex-math">\{\|u_k\|_{H^1(U)}\}</span> 无界。</p>
<p><strong>【解答】</strong> 原卷手写：<span class="tex-math">\checkmark</span></p>
</dd>
<dt><span>11)</span></dt>
<dd>
<p>设 <span class="tex-math">u \in W^{1,p}(U),\ 1 \le p &lt; \infty</span>，则 <span class="tex-math">u</span> 的迹为零当且仅当 <span class="tex-math">u \in W_0^{1,p}(U)</span>。</p>
<p><strong>【解答】</strong> 原卷手写：<span class="tex-math">\checkmark</span></p>
</dd>
<dt><span>12)</span></dt>
<dd>
<p>对任意 <span class="tex-math">U</span> 和 <span class="tex-math">f \in H^{-1}(U)</span>，必存在唯一的 <span class="tex-math">u \in H_0^1(U)</span> 为 <span class="tex-math">\Delta u - 3u = f</span> 对应的齐次 Dirichlet 边值问题的弱解。</p>
<p><strong>【解答】</strong> 原卷手写：<span class="tex-math">\checkmark</span></p>
</dd>
<dt><span>13)</span></dt>
<dd>
<p>对任意 <span class="tex-math">U</span> 和 <span class="tex-math">f \in H^{-1}(U)</span>，必存在唯一的 <span class="tex-math">u \in H_0^1(U)</span> 为 <span class="tex-math">\Delta u = f</span> 对应的齐次 Dirichlet 边值问题的弱解。</p>
<p><strong>【解答】</strong> 原卷手写：<span class="tex-math">\checkmark</span></p>
</dd>
<dt><span>14)</span></dt>
<dd>
<p>对任意 <span class="tex-math">U</span> 和 <span class="tex-math">f \in H^{-1}(U)</span>，必存在唯一的 <span class="tex-math">u \in H_0^1(U)</span> 为 <span class="tex-math">\Delta u + 2u = f</span> 对应的齐次 Dirichlet 边值问题的弱解。</p>
<p><strong>【解答】</strong> 原卷手写：<span class="tex-math">\times</span></p>
</dd>
<dt><span>15)</span></dt>
<dd>
<p>对任意 <span class="tex-math">U</span>，<span class="tex-math">-\Delta u + \sum_{i=1}^{n} x^i u_i + \frac{n}{2} u = 0</span> 对应的齐次 Dirichlet 边值问题存在弱解 <span class="tex-math">u \in H_0^1(U)</span> 当且仅当 <span class="tex-math">-\Delta v - \sum_{i=1}^{n} x^i v_i - \frac{n}{2} v = 0</span> 对应的齐次 Dirichlet 边值问题存在弱解 <span class="tex-math">v \in H_0^1(U)</span>。</p>
<p><strong>【解答】</strong> 原卷手写：<span class="tex-math">\checkmark</span></p>
</dd>
</dl>
<h2 class="unnumbered" id="二66-分">二（<span class="tex-math">6+6</span> 分）</h2>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">u \in L_{\mathrm{loc}}^1(U)</span>，给出其弱导数 <span class="tex-math">D^{\alpha}u,\ \alpha = (\alpha_1, \cdots, \alpha_n)</span> 的定义，并证明 <span class="tex-math">D^{\alpha}u</span> 若存在则必唯一。</p>
<p><span>【原卷手写评分标注：“的定义”上方注 <span class="tex-math">3</span>，“并证明”上方注 <span class="tex-math">3</span>】</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>令 <span class="tex-math">B_1 := \{x \in \mathbb{R}^n,\ |x| &lt; 1\},\ n \ge 3</span>，求证 <span class="tex-math">B_1</span> 上定义的函数 <span class="tex-math">u(x) = |x|^{2-n},\ (x \in B_1,\ x \ne 0)</span> 的一阶弱导数 <span class="tex-math">D_i u</span>。</p>
<p><span>【原卷手写评分标注：“求”上方注 <span class="tex-math">3</span>，“证”下方划线并注 <span class="tex-math">3</span>】</span></p>
</dd>
</dl>
</div>

## 三（8 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u \in H_0^1(U),\ v \in H^1(U)</span>。<u>利用逼近方法</u>证明 <span class="tex-math">\displaystyle\int_U u D_i v\,dx = -\int_U D_i u v\,dx</span>。</p>
<p><span>【原卷在“利用逼近方法”下方有手写下划线】</span></p>
<h2 class="unnumbered" id="四610-分">四（<span class="tex-math">6+10</span> 分）</h2>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">u \in H^1(U)</span> 满足 <span class="tex-math">Du = 0\,(\text{a.e.})</span>，证明 <span class="tex-math">u</span> 为常值函数 <span class="tex-math">(\text{a.e.})</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明存在与 <span class="tex-math">u</span> 无关的常数 <span class="tex-math">\beta &gt; 0</span> 使得 <span class="tex-math tex-display">\int_U |Du|^2\,dx + \int_{\partial U} (Tu)^2 \ge \beta \|u\|_{H^1(U)}^2, \quad \forall u \in H^1(U),</span> 其中 <span class="tex-math">Tu</span> 为 <span class="tex-math">u</span> 的迹。</p>
</dd>
</dl>
<h2 class="unnumbered" id="五66-分">五（<span class="tex-math">6+6</span> 分）<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a></h2>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">f \in L^2(U)</span>。对于 <span class="tex-math">u \in H^1(U)</span>，合理定义如下边值问题的弱解，并论证弱解的存在性和唯一性（其中 <span class="tex-math">\nu</span> 为单位外法向） <span class="tex-math tex-display">\begin{cases}
      -\Delta u = f &amp; \text{in } U, \\
      u + 3\dfrac{\partial u}{\partial \nu} = 0 &amp; \text{on } \partial U.
    \end{cases}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">f \in L^2(U)</span>。对于 <span class="tex-math">u \in H_0^2(U)</span>，合理定义如下边值问题的弱解，并论证弱解的存在性和唯一性 <span class="tex-math tex-display">\begin{cases}
      \Delta^2 u - 3\Delta u + 5u = f &amp; \text{in } U, \\
      u = \dfrac{\partial u}{\partial \nu} = 0 &amp; \text{on } \partial U.
    \end{cases}</span></p>
</dd>
</dl>
<h2 class="unnumbered" id="六12-分">六（12 分）<a href="#fn2" class="footnote-ref" id="fnref2" role="doc-noteref"><sup>2</sup></a></h2>
<p>考虑边值问题 <span class="tex-math tex-display">\begin{cases}
    Lu = -\Delta u + b^i(x) u_i + c(x) u = f &amp; \text{in } U, \\
    \dfrac{\partial u}{\partial \nu} = 0 &amp; \text{on } \partial U,
  \end{cases}</span> 其中 <span class="tex-math">b^i, c \in C^1(\overline{U}),\ f \in L^2(U)</span>。如果 <span class="tex-math">u \in H^1(U)</span> 使得 <span class="tex-math tex-display">B[u, v] = \int_U \left(u_i v_i + b^i u_i v + c u v\right)dx = \int_U f v\,dx, \quad \forall v \in H^1(U),</span> 则称 <span class="tex-math">u</span> 为该边值问题的弱解。请论证</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>何时对任意 <span class="tex-math">f \in L^2(U)</span> 弱解存在唯一？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>什么情况下弱解不存在？</p>
</dd>
</dl>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原卷题号印刷为“四”，手写划去并更正为“五”。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
<li id="fn2"><p>原卷题号印刷为“五”，手写划去并更正为“六”。<a href="#fnref2" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
