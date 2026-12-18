---
title: "2018 年秋季学期微分几何（H）期末试卷"
---

# 2018 年秋季学期微分几何（H）期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/pdf/2018-fall-final-h.pdf) · [⬇️ 下载 PDF（51 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differential-geometry/pdf/2018-fall-final-h.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/latex/2018-fall-final-h/2018-fall-final-h.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2018-fall-final-h.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>（12 分）曲面 <span class="tex-math">\Sigma</span> 的第一基本形式为 <span class="tex-math tex-display">\mathrm{I} = \frac{1}{x^2 + y^2 + 1}\,(dx^2 + dy^2).</span> 计算其 Gauss 曲率。</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>（16 分）设曲面 <span class="tex-math">\Sigma</span> 上以点 <span class="tex-math">p</span> 为中心，<span class="tex-math">r</span> 为半径的测地圆周长为 <span class="tex-math">L(r)</span>，<span class="tex-math">K(p)</span> 为 <span class="tex-math">p</span> 处曲面的 Gauss 曲率。证明： <span class="tex-math tex-display">K(p) = \lim_{r \to 0+} \frac{3}{\pi} \cdot \frac{2\pi r - L(r)}{r^3}.</span></p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>（14 分）曲面 <span class="tex-math">\Sigma</span> 有第一基本形式 <span class="tex-math">\mathrm{I} = dx^2 + G(x, y)\,dy^2</span>，且 <span class="tex-math">G(O, y) = 1</span>（原文如此），<span class="tex-math">\partial_x G(0, y) = 0</span> 对任意 <span class="tex-math">y</span> 恒成立。若该曲面的 Gauss 曲率是正常数，求证：<span class="tex-math">\Sigma</span> 上每一条 <span class="tex-math">y</span>-线（即 <span class="tex-math">x</span> 为常数）具有常测地曲率。</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">C</span> 是曲面 <span class="tex-math">\Sigma</span> 上的一条光滑闭曲线，围成单连通区域 <span class="tex-math">\Omega</span>。<span class="tex-math">\Sigma</span> 上幺正标架为 <span class="tex-math">\{\vec{e}_1, \vec{e}_2, \vec{e}_3\}</span>，其中 <span class="tex-math">\vec{e}_3</span> 是法向量。<span class="tex-math">\vec{v}(s)</span> 是沿着 <span class="tex-math">C</span> 定义的单位曲面切向量场。若 <span class="tex-math">\vec{v}(s)</span> 与 <span class="tex-math">\vec{e}_1</span> 的夹角 <span class="tex-math">\theta</span> 是常数，请证明： <span class="tex-math tex-display">\int_C \Bigl\langle \frac{D\vec{v}}{ds}, \vec{e}_3 \times \vec{v} \Bigr\rangle\, ds = -\iint_{\Omega} K\, dA.</span></p>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">C</span> 为曲面 <span class="tex-math">\Sigma</span> 上的一条光滑曲线，其曲率处处非零、若 <span class="tex-math">C</span> 既是测地线，又是曲率线，证明它必定是平面曲线。</p>
</dd>
<dt><span>6、</span></dt>
<dd>
<p>（12 分）设 <span class="tex-math">\Sigma</span> 是 <span class="tex-math">E^3</span> 中的可定向曲面，<span class="tex-math">\vec{r}</span> 是位置向量。在曲面上取局部幺正标架场 <span class="tex-math">\{\vec{e}_1, \vec{e}_2, \vec{e}_3\}</span>，其中 <span class="tex-math">\vec{e}_3</span> 是法向量。求证：如下函数可以在 <span class="tex-math">\Sigma</span> 上被整体定义： <span class="tex-math tex-display">\Phi := \langle \vec{r}, \vec{e}_1 \rangle\, \omega_2^3 - \langle \vec{r}, \vec{e}_2 \rangle\, \omega_1^3.</span></p>
</dd>
<dt><span>7、</span></dt>
<dd>
<p>（26 分）设 <span class="tex-math">\Sigma</span> 是 <span class="tex-math">E^3</span> 中的无边紧曲面，<span class="tex-math">K</span> 为其 Gauss 曲率。</p>
<p>（1）若存在 <span class="tex-math">f \in C^\infty(\Sigma)</span>，使得 <span class="tex-math">K = \Delta_\Sigma f</span>，求证：<span class="tex-math">\Sigma</span> 同胚于环面；</p>
<p>（2）若 <span class="tex-math">\Sigma</span> 为凸曲面，求证 <span class="tex-math">K \ge 0</span> 处处成立；</p>
<p>（3）若 <span class="tex-math">\Sigma</span> 为凸曲面，<span class="tex-math">\phi \in C^\infty(\Sigma)</span>，求证：不存在 <span class="tex-math">\eta \in C^\infty(\Sigma)</span>，使得 <span class="tex-math tex-display">\Delta_\Sigma \eta + \langle \nabla\phi, \nabla\eta \rangle = K.</span></p>
</dd>
</dl>
</div>
