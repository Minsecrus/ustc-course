---
title: "2023 年秋季学期非参数统计期末试卷"
---

# 2023 年秋季学期非参数统计期末试卷

<div class="exam-links">

[下载 PDF（61 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/nonparametric-statistics/pdf/2023-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/nonparametric-statistics/latex/2023-fall-final/2023-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>1.</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>给出一样本统计量定义<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a>，并举一例。（<span class="tex-math">5'</span>）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给出两样本 <span class="tex-math">U</span> 统计量定义，并举一例。（<span class="tex-math">5'</span>）</p>
</dd>
</dl>
<p><strong>2.</strong> 线性秩统计量 <span class="tex-math">L_{ni} = \sum_{i=1}^{n} c_{ni} a_n(R_i)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（<span class="tex-math">c_{ni}</span> 和 <span class="tex-math">a_n(\cdot)</span> 满足 <span class="tex-math">a_n(i) = b_n \varphi\!\left(\dfrac{i}{n+1}\right)</span>，<span class="tex-math">i = 1, \cdots, n</span>；<span class="tex-math">\varphi : [0,1] \to \mathbb{R}</span>）<span class="tex-math">c_{ni}</span> 和 <span class="tex-math">\varphi(\cdot)</span> 满足什么条件时，<span class="tex-math">L_{ni}</span> 具有渐近正态性。（<span class="tex-math">5'</span>）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Hájek representation Theorem 叙述。（<span class="tex-math">5'</span>）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>叙述 <span class="tex-math">L_n</span> 渐近正态性证明思路。（<span class="tex-math">5'</span>）</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>举一例，并说明其满足 (1) 中条件。（<span class="tex-math">5'</span>）</p>
</dd>
</dl>
<p><strong>3.</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出核密度估计 <span class="tex-math">\hat{f}_h(x)</span> 的表达式（已给出 <span class="tex-math">K(\cdot)</span> 的定义）。（<span class="tex-math">5'</span>）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明 <span class="tex-math">\hat{f}_h(x)</span> 是密度函数。（<span class="tex-math">5'</span>）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">n \to \infty</span>；<span class="tex-math">h_n \to 0</span>，<span class="tex-math">nh \to +\infty</span>，求证 <span class="tex-math">\hat{f}_h \xrightarrow{P} f</span>。（<span class="tex-math">10'</span>）</p>
</dd>
</dl>
<p><strong>4.</strong> <span class="tex-math">\hat{f} = \mathop{\arg\min}\limits_{f} \displaystyle\sum_{i=1}^{n} \bigl(y_i - f(x_i)\bigr)^2 + \lambda \int_a^b [f''(x)]^2\,\mathrm{d}x</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>自然三次样条函数定义。（<span class="tex-math">5'</span>）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\eta_1, \cdots, \eta_N</span> 是节点在 <span class="tex-math">x_1, \cdots, x_n</span> 上自然三次样条函数的一组基，则节点在 <span class="tex-math">x_1, \cdots, x_n</span> 上自然三次样条函数 <span class="tex-math">g(x) = \sum_{j=1}^{N} \beta_j \eta_j(x)</span>。求证：<span class="tex-math">N = n</span>。（<span class="tex-math">5'</span>）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math tex-display">\hat{\beta} = \mathop{\arg\min}\limits_{\beta} \sum_{i=1}^{n} \left(y_i - \sum_{j=1}^{n} \beta_j \eta_j(x_i)\right)^2 + \lambda \int_a^b \left(\sum_{j=1}^{n} \beta_j \eta_j''(x)\right)^2 \mathrm{d}x</span> 的解析解。（<span class="tex-math">8'</span>）</p>
</dd>
</dl>
<p><strong>5.</strong> 单指标模型（single index model）定义，以及可识别的条件，以及为什么这些条件可让模型可识别。（<span class="tex-math">15'</span>）</p>
<p><strong>6.</strong> 回顾第 4 题。自然三次样条函数的估计为 <span class="tex-math">\hat{f} = \bigl(\hat{f}(x_1), \cdots, \hat{f}(x_n)\bigr)'</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出矩阵 <span class="tex-math">S</span> 使得 <span class="tex-math">\hat{f} = Sy</span>，其中 <span class="tex-math">y = (y_1, \cdots, y_n)'</span>。（<span class="tex-math">2'</span>）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对留一交叉验证，求证 <span class="tex-math tex-display">\sum_{i=1}^{n} \bigl(y_i - \hat{f}^{(-i)}(x_i)\bigr)^2 = \sum_{i=1}^{n} \left(\frac{y_i - \hat{f}(x_i)}{1 - S_{ii}}\right)^2.</span> 注：Sherman–Morrison 公式：<span class="tex-math">(A + uv')^{-1} = A^{-1} - \dfrac{A^{-1}uv'A^{-1}}{1 + v'A^{-1}u}</span>，其中 <span class="tex-math">A</span> 是 <span class="tex-math">n</span> 阶可逆阵，<span class="tex-math">u, v</span> 是 <span class="tex-math">n</span> 维列向量。（<span class="tex-math">15'</span>）</p>
</dd>
</dl>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原件手写为“一样本统计量”，对照第 (2) 问疑指“一样本 <span class="tex-math">U</span> 统计量”。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
