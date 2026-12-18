---
title: "2026 年春季学期数值分析（H）期末试卷"
---

# 2026 年春季学期数值分析（H）期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/pdf/2026-spring-final-h.pdf) · [⬇️ 下载 PDF（44 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/numerical-analysis/pdf/2026-spring-final-h.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/latex/2026-spring-final-h/2026-spring-final-h.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/numerical-analysis/raw/2026-spring-final-h.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对混合边值问题 <span class="tex-math tex-display">\begin{cases}
-u''=f \quad \text{on } [0,1]\\
u(0)=u'(1)=0
\end{cases}</span> 进行 <span class="tex-math">N</span> 等分离散：<span class="tex-math">0=x_0&lt;x_1&lt;\cdots&lt;x_N=1</span>，得到 <span class="tex-math">AU=F</span>. 可否使得到的 <span class="tex-math">A</span> 是对称正定矩阵？</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>回忆 Jacobi 迭代矩阵 <span class="tex-math">G_J=I-D^{-1}A</span>，已知其特征值 <span class="tex-math">\mu_k=\cos\bigl(\frac{(2k-1)\pi}{2N}\bigr)</span>，<span class="tex-math">k=1,2,\cdots N</span>。求对应的加权 Jacobi 迭代矩阵，如何选取 <span class="tex-math">\omega</span> 得到最佳的平滑因子？</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>我们使用 V-cycle 格式求解这个方程组。写出 <span class="tex-math">I_h^{2h}</span> 和 <span class="tex-math">I_{2h}^h</span> 的表达式，并写出完整的 V-cycle 算法。估计单次 V-cycle 的计算复杂度和收敛到预期精度的计算复杂度。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>写出完整的 Full Multigrid 算法并估算收敛到预期精度的计算复杂度。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>至少举出两个多重网格法表现不佳的例子，分析原因并给出解决方案。</p>
</dd>
</dl>
</div>
