---
title: "2025 年秋季学期高等实分析期中试卷（回忆版）"
---

# 2025 年秋季学期高等实分析期中试卷（回忆版）

<div class="exam-links">

[下载 PDF（54 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/advanced-real-analysis/pdf/2025-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/advanced-real-analysis/latex/2025-fall-midterm/2025-fall-midterm.tex)

</div>

<div class="exam-body" v-pre>
<p>注：所有的记号和定义与 Evans, Gariepy 所著的“Measure Theory and Fine Properties of Functions”书中一致。</p>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>设 <span class="tex-math">\mu, \nu</span> 是 <span class="tex-math">\mathbb{R}^n</span> 上的 Radon 测度。证明：若 <span class="tex-math">A \subset \{x \in \mathbb{R}^n : \underline{D}_\mu \nu(x) \le \alpha\}</span>，则 <span class="tex-math">\nu(A) \le \alpha \mu(A)</span>。</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>设 <span class="tex-math">\mu</span> 是 <span class="tex-math">\mathbb{R}^n</span> 上的 Radon 测度，<span class="tex-math">f \in L^p_{\mathrm{loc}}(\mathbb{R}^n, \mu)</span>，<span class="tex-math">1 \le p &lt; \infty</span>。证明：<span class="tex-math">\lim_{r \to 0} \fint_{B(x,r)} |f - f(x)|^p \,\mathrm{d}\mu = 0</span> 是 <span class="tex-math">\mu</span>-a.e. 成立的。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>设 <span class="tex-math">A \subseteq \mathbb{R}^n</span>，<span class="tex-math">0 \le s &lt; t &lt; \infty</span>。证明：若 <span class="tex-math">\mathcal{H}^s(A) &lt; \infty</span>，则 <span class="tex-math">\mathcal{H}^t(A) = 0</span>。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>设 <span class="tex-math">E \subseteq \mathbb{R}^n</span> 是 <span class="tex-math">\mathcal{H}^s</span>-可测的，且 <span class="tex-math">\mathcal{H}^s(E) &lt; \infty</span>。证明：<span class="tex-math">\lim_{r \to 0} \dfrac{\mathcal{H}^s(E \cap B(x,r))}{\alpha(s) r^s} = 0</span>。<span class="exam-errata">（勘误：漏写条件：应为对 <span class="tex-math">\mathcal{H}^s</span>-a.e. <span class="tex-math">x \in \mathbb{R}^n \setminus E</span>）</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>设 <span class="tex-math">f : \mathbb{R}^n \to \mathbb{R}^m</span> 是 Lipschitz 连续的，且 <span class="tex-math">\mathcal{L}^n(A) &gt; 0</span>，证明：函数图像 <span class="tex-math">G(f; A) := \{(x, f(x)) \in \mathbb{R}^n \times \mathbb{R}^m : x \in A\}</span> 的 Hausdorff 维数为 <span class="tex-math">n</span>。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>设 <span class="tex-math">f : \mathbb{R}^n \to \mathbb{R}^m</span> 是 Lipschitz 连续的，且 <span class="tex-math">n \le m</span>。设 <span class="tex-math">A \subseteq \mathbb{R}^n</span> 是 <span class="tex-math">\mathcal{L}^n</span>-可测的。证明：<span class="tex-math">\int_{\mathbb{R}^m} \mathcal{H}^0(A \cap f^{-1}(y)) \,\mathrm{d}\mathcal{H}^n \le (\operatorname{Lip}(f))^n \mathcal{L}^n(A)</span>。</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>设 <span class="tex-math">K</span> 是 <span class="tex-math">\mathbb{R}^n</span> 中的非空紧集，定义距离函数 <span class="tex-math">d(x) := \operatorname{dist}(x, K)</span>。证明： <span class="tex-math tex-display">\int_a^b \mathcal{H}^{n-1}(\{x : d(x) = t\}) \,\mathrm{d}t = \mathcal{L}^n(\{x : a \le d(x) \le b\}).</span></p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>设 <span class="tex-math">U \subseteq \mathbb{R}^n</span> 是开集，<span class="tex-math">1 &lt; p &lt; \infty</span>，可测函数列 <span class="tex-math">\{f_n\}</span> 满足 <span class="tex-math">\sup_n \|f_n\|_{L^p(U)} &lt; \infty</span>。证明：存在子序列 <span class="tex-math">\{f_{n_k}\}</span> 和函数 <span class="tex-math">f \in L^p(U)</span> 使得 <span class="tex-math">f_{n_k}</span> 在 <span class="tex-math">L^p(U)</span> 中弱收敛于 <span class="tex-math">f</span>。</p>
</dd>
</dl>
</div>
