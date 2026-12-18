---
title: "2025 年秋季学期凸优化期末试卷"
---

# 2025 年秋季学期凸优化期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/convex-optimization/pdf/2025-fall-final.pdf) · [⬇️ 下载 PDF（53 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/convex-optimization/pdf/2025-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/convex-optimization/latex/2025-fall-final/2025-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/convex-optimization/raw/2025-fall-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>【10 分】</strong>证明如下命题：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><strong>【5 分】</strong>如果 <span class="tex-math">C</span> 是仿射集且 <span class="tex-math">x_0\in C</span>，则集合 <span class="tex-math">V=\{x-x_0\mid x\in C\}</span> 是一个子空间。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p><strong>【5 分】</strong>如果 <span class="tex-math">C\subset\mathbb{R}^n</span> 是凸集，则其在透视函数下的原像 <span class="tex-math">P^{-1}(C)=\{(x,t)\in\mathbb{R}^{n+1}\mid x/t\in C,\ t&gt;0\}</span> 是凸集。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>【10 分】</strong>证明：<span class="tex-math">f(X)=-\log\det X</span> 是凸函数，其中 <span class="tex-math">X\in\mathbb{S}^n_{++}</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>【20 分】</strong>求解如下问题：</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><strong>【10 分】</strong>计算 <span class="tex-math">f(x)=\sum_{i=1}^{r}x_{[i]}</span> 的共轭函数，其中 <span class="tex-math">x_{[i]}</span> 是 <span class="tex-math">x</span> 中第 <span class="tex-math">i</span> 大的元素，<span class="tex-math">x\in\mathbb{R}^n</span>。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p><strong>【10 分】</strong>令 <span class="tex-math">f(X)=-\operatorname{rank}(X)</span>，其中 <span class="tex-math">X\in\mathbb{S}^n_{+}</span>，证明：<span class="tex-math">f(X)</span> 是拟凸函数。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>【10 分】</strong>考虑优化问题： <span class="tex-math tex-display">\begin{array}{rl}
\text{minimize} &amp; x^2+1\\[2pt]
\text{subject to} &amp; (x-2)(x-4)\leq 0.
\end{array}</span></p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><strong>【5 分】</strong>写出此优化问题的 Lagrange 函数，Lagrange 对偶函数以及 Lagrange 对偶问题。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p><strong>【5 分】</strong>求解 Lagrange 对偶问题，判断强对偶性是否成立。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>【20 分】</strong>考虑优化问题： <span class="tex-math tex-display">\begin{array}{rl}
\min &amp; x_1^2+(x_2+1)^2\\[2pt]
\text{s.t.} &amp; x_2\geq e^{x_1}.
\end{array}</span></p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><strong>【10 分】</strong>令 <span class="tex-math">x^*=(x_1^*,x_2^*)</span> 是此优化问题的最优解，写出 KKT 条件。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p><strong>【10 分】</strong>证明：<span class="tex-math">x_2^*=e^{x_1^*}</span> 且 <span class="tex-math">-2&lt;x_1^*&lt;0</span>。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>【20 分】</strong>采用任意范数 <span class="tex-math">\|\cdot\|</span> 时，规范化的最速下降方向为 <span class="tex-math tex-display">\Delta x_{\mathrm{nsd}}=\arg\min\left\{\nabla f(x)^{\top}v \;\middle|\; \|v\|\leq 1\right\},</span> 相应的非规范化的最速下降方向为 <span class="tex-math">\Delta x_{\mathrm{sd}}=\|\nabla f(x)\|_*\Delta x_{\mathrm{nsd}}</span>，其中 <span class="tex-math">\|\cdot\|_*</span> 表示对偶范数，定义为 <span class="tex-math">\|z\|_*=\sup\{z^{\top}x\mid\|x\|\leq 1\}</span>。</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p><strong>【5 分】</strong>证明：采用 <span class="tex-math">l_2</span> 范数时，<span class="tex-math">\Delta x_{\mathrm{sd}}=-\nabla f(x)</span>。</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p><strong>【15 分】</strong>考虑二次范数，即对任意的 <span class="tex-math">z</span>，<span class="tex-math">\|z\|_P=(z^{\top}Pz)^{1/2}</span>，其中 <span class="tex-math">P</span> 为正定矩阵。求采用二次范数时的 <span class="tex-math">\Delta x_{\mathrm{nsd}}</span> 和 <span class="tex-math">\Delta x_{\mathrm{sd}}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><strong>【10 分】</strong>考虑如下优化问题， <span class="tex-math tex-display">\begin{array}{rl}
\min &amp; f(x)=(1/2)x^{\top}Px+q^{\top}x+r\\[2pt]
\text{s.t.} &amp; Ax=b
\end{array}</span> 其中 <span class="tex-math">P\in\mathbb{S}^n_{+}</span>，<span class="tex-math">A\in\mathbb{R}^{p\times n}</span> 且 <span class="tex-math">\operatorname{rank}(A)=p\leq n</span>。证明：如果 <span class="tex-math">P\succ 0</span>，则该优化问题存在唯一最优解。</p>
</dd>
</dl>
</div>
