---
title: "2016 年秋季学期高等实分析期末试卷"
---

# 2016 年秋季学期高等实分析期末试卷

<div class="exam-links">

[下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/advanced-real-analysis/pdf/2016-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/advanced-real-analysis/latex/2016-fall-final/2016-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<p>注：一切定义、约定、定理的陈述以课本为准。</p>
</div>

## 一、定义题（30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>什么是逼近连续性（approximate continuity）？</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>什么是 isodiametric 不等式？</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>什么是一个线性映射的 Jacobian？</p>
</dd>
</dl>
</div>

## 二、验证性质（40 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求证：教材上定义的 Hausdorff（外）测度是 Borel（外）测度。（10分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\{f_k\}_{k=1}^\infty</span> 是 <span class="tex-math">\mathbb{R}^n</span> 上紧支于单位球上的光滑函数，且 <span class="tex-math">\|f_k\|_{W^{1,p}(B(0,1))}</span> 一致有界（对于某个 <span class="tex-math">1 &lt; p &lt; n</span>），令 <span class="tex-math">f_k^\epsilon := \eta_\epsilon * f_k</span> 为 <span class="tex-math">f_k</span> 的磨光函数，求证：当 <span class="tex-math">\epsilon \to 0+</span> 时，<span class="tex-math">\|f_k^\epsilon - f_k\|_{L^p}</span>（关于 <span class="tex-math">k</span>）一致收敛到 <span class="tex-math">0</span>。（10分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">f : \mathbb{U} \to \mathbb{R}</span><span class="exam-errata">（勘误：原文定义域写作 <span class="tex-math">\mathbb{U}</span>，应为 <span class="tex-math">U</span>）</span> 是开集 <span class="tex-math">U</span> 上定义的 Lipschitz 连续函数，求证：<span class="tex-math">f \in W^{1,\infty}_{\mathrm{loc}}(U)</span>。（20分）</p>
</dd>
</dl>
</div>

## 三、定理证明（30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">f : \mathbb{R}^n \to \mathbb{R}^m</span> 是局部 Lipschitz 连续的函数，令 <span class="tex-math">Z : \{x \in \mathbb{R}^n : f(x) = 0\}</span><span class="exam-errata">（勘误：原文漏写等号，应为 <span class="tex-math">Z := \{x \in \mathbb{R}^n : f(x) = 0\}</span> 或 <span class="tex-math">Z = \{\cdots\}</span>）</span>. 求证：<span class="tex-math">Df(x) = 0</span> for <span class="tex-math">\mathcal{L}^n</span>-a.e. <span class="tex-math">x \in Z</span>.（15分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">L : \mathbb{R}^n \to \mathbb{R}^m</span> 是线性映射，<span class="tex-math">n \le m</span>. 求证：对任意 <span class="tex-math">A \subseteq \mathbb{R}^n</span>，成立（15分） <span class="tex-math tex-display">\mathcal{H}^n(L(A)) = [L]\mathcal{L}^n(A).</span></p>
</dd>
</dl>
</div>
