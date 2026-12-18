---
title: "2019 年秋季学期微分几何期中试卷"
---

# 2019 年秋季学期微分几何期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/differential-geometry/2019-fall-midterm-answers) / [试题+答案](/math/differential-geometry/2019-fall-midterm-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/pdf/2019-fall-midterm.pdf) · [⬇️ 下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differential-geometry/pdf/2019-fall-midterm.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/latex/2019-fall-midterm/2019-fall-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2019-fall-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2019-fall-midterm-2.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">S : \vec{r} = \vec{r}(u, v) = (u, v, f(u, v))^{T}</span>，<span class="tex-math">(u, v) \in D</span> 为 <span class="tex-math">\mathbb{R}^{3}</span> 中的光滑参数曲面。其中，<span class="tex-math">D</span> 为 <span class="tex-math">\mathbb{R}^{2}</span> 上的的（原文如此）单连通区域。计算曲面 <span class="tex-math">S</span> 的 Gauss 曲率和平均曲率。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（20 分）考虑 <span class="tex-math">\mathbb{R}^{3}</span> 中的参数曲面 <span class="tex-math">S : \vec{r} = \vec{r}(u, v) = (u, v, f(u, v))^{T}</span>，<span class="tex-math">u, v \in (-\pi/2, \pi/2)</span>。其中，<span class="tex-math">f(u, v) = \log\cos(u) - \log\cos(v)</span>。</p>
<p>(i) 计算曲面 <span class="tex-math">S</span> 的第一基本形式和第二基本形式。</p>
<p>(ii) 证明 <span class="tex-math">S</span> 是极小曲面。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">C : \vec{r} = \vec{r}(s)</span>，<span class="tex-math">s \in [c, d] \subset (a, b)</span> 为 <span class="tex-math">\mathbb{R}^{2}</span> 中的正则光滑曲线，其中 <span class="tex-math">s</span> 为弧长参数。记 <span class="tex-math">\vec{t}(s) = \vec{r}'(s)</span>，并记 <span class="tex-math">\vec{n}(s)</span> 为 <span class="tex-math">\mathbb{R}^{2}</span> 上由 <span class="tex-math">\vec{t}(s)</span> 逆时针旋转 <span class="tex-math">\pi/2</span> 得到的向量。我们知道： <span class="tex-math tex-display">\vec{t}'(s) = \kappa(s)\,\vec{n}(s).</span> 其中，<span class="tex-math">\kappa(s)</span> 为平面曲线 <span class="tex-math">C</span> 的曲率。如下定义函数 <span class="tex-math">\theta = \theta(s)</span>，<span class="tex-math">s \in [c, d]</span>： <span class="tex-math tex-display">\theta(s) = \int_{c}^{s} \kappa(u)\,du.</span> 试证：<span class="tex-math">\forall s_{1}, s_{2} \in [c, d]</span>， <span class="tex-math tex-display">\bigl(\vec{t}(s_{2}), \vec{n}(s_{2})\bigr)
  = \bigl(\vec{t}(s_{1}), \vec{n}(s_{1})\bigr)
  \begin{pmatrix}
    \cos\bigl(\theta(s_2) - \theta(s_1)\bigr)&amp; -\sin\bigl(\theta(s_2) - \theta(s_1)\bigr)\\
    \sin\bigl(\theta(s_2) - \theta(s_1)\bigr)&amp; \cos\bigl(\theta(s_2) - \theta(s_1)\bigr)
  \end{pmatrix}.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">C : \vec{r} = \vec{r}(s)</span>，<span class="tex-math">s \in (a, b)</span> 为 <span class="tex-math">\mathbb{R}^{3}</span> 中的正则光滑曲线，其中 <span class="tex-math">s</span> 为弧长参数。记 <span class="tex-math">\kappa(s), \tau(s)</span> 为 <span class="tex-math">C</span> 的曲率和挠率。假定 <span class="tex-math">C</span> 落在某个半径为 <span class="tex-math">R</span> 的球面上并且 <span class="tex-math">\tau(s)</span> 处处非零。</p>
<p>(i) 试证 <span class="tex-math">\kappa(s)</span> 处处非零。</p>
<p>(ii) 试证 <span class="tex-math">\dfrac{\kappa}{\tau}\dfrac{d}{ds}\Bigl(\dfrac{1}{\kappa^{2}\tau}\dfrac{d\kappa}{ds}\Bigr)</span> 为常数，并求出这个常数。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（30 分）给定 <span class="tex-math">\mathbb{R}^{3}</span> 中的正则光滑曲线 <span class="tex-math">C : \vec{\rho} = \vec{\rho}(u)</span>，<span class="tex-math">u \in (u_{0}, u_{1})</span>。这里，<span class="tex-math">u</span> 为弧长参数。记 <span class="tex-math">\kappa(u)</span> 为曲线 <span class="tex-math">C</span> 的曲率。假定 <span class="tex-math">\forall u \in (u_{0}, u_{1})</span> 有 <span class="tex-math">0 &lt; \kappa(u) &lt; 1/a</span>，其中 <span class="tex-math">a</span> 是一个正实数。记 <span class="tex-math">\vec{N} = \vec{N}(u)</span> 和 <span class="tex-math">\vec{B} = \vec{B}(u)</span> 为曲线 <span class="tex-math">C</span> 的主法向量和副法向量。考察参数曲面 <span class="tex-math tex-display">S : \vec{r} = \vec{r}(u, v) = \vec{\rho}(u) + a\vec{N}(u)\cos v + a\vec{B}(u)\sin v,
  \quad u \in (u_{0}, u_{1}),\ v \in (0, 2\pi).</span></p>
<p>(i) 证明：<span class="tex-math">S</span> 为正则曲面。</p>
<p>(ii) 判断 <span class="tex-math">\vec{r}_{u}(u, v)</span> 和 <span class="tex-math">\vec{r}_{v}(u, v)</span> 是否为 <span class="tex-math">S</span> 在点 <span class="tex-math">\vec{r}(u, v)</span> 处的主方向，并说明理由。</p>
<p>(iii) 当 <span class="tex-math">\vec{\rho}</span> 为平面曲线时，求曲面 <span class="tex-math">S</span> 的主曲率、平均曲率，并判断该曲面是否为极小曲面。<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a></p>
</dd>
</dl>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>原卷此处下方有手写批注“<span class="tex-math">\tau = 0</span>，<span style="color: red">[原卷字迹不清]</span>”。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
