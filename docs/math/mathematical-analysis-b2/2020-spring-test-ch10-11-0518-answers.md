---
title: "2020 年春季学期数学分析 B2 第 10–11 章测试试卷（5 月 18 日）参考解答"
---

# 2020 年春季学期数学分析 B2 第 10–11 章测试试卷（5 月 18 日）参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2020-spring-test-ch10-11-0518) / **答案** / [试题+答案](/math/mathematical-analysis-b2/2020-spring-test-ch10-11-0518-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-test-ch10-11-0518-answers.pdf) · [⬇️ 下载 PDF（43 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-test-ch10-11-0518-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2020-spring-test-ch10-11-0518/2020-spring-test-ch10-11-0518.tex) · [🗂️ 原合集（第 16 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>7.</span></dt>
<dd>
<p>场 <span class="tex-math">\boldsymbol v\times\boldsymbol r=(bz-cy,cx-az,ay-bx)</span>，其旋度依次为 <span class="tex-math">a-(-a), b-(-b), c-(-c)</span>，所以为 <span class="tex-math">2\boldsymbol v</span>。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>由 <span class="tex-math">\nabla\times(f\nabla g)=\nabla f\times\nabla g</span> 和 Stokes 公式，积分化为赤道上的 <span class="tex-math">\oint f\,\,\mathrm{d}g</span>。赤道上 <span class="tex-math">z=0,\ x^2+y^2=1</span>，因此 <span class="tex-math">f=1/2</span>，闭曲线上的全微分积分为零。所求为零。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">w=f-g</span>，则 <span class="tex-math">\Delta w=0</span> 且边界上 <span class="tex-math">w=0</span>。对 <span class="tex-math">w\nabla w</span> 使用散度公式， <span class="tex-math tex-display">\int_\Omega|\nabla w|^2\,dV
=\int_{\partial\Omega} w\,\partial_nw\,dS-\int_\Omega w\Delta w\,dV=0 .</span> 由连续性，<span class="tex-math">\nabla w</span> 在 <span class="tex-math">\Omega</span> 内恒零。每个连通分支上 <span class="tex-math">w</span> 为常数，每个分支有界且非空，故边界非空。若分支边界点在 <span class="tex-math">\Omega</span> 内，该点的小连通球与分支相交，整个球应落在分支内，矛盾。因此分支的边界属于 <span class="tex-math">\partial\Omega</span>，由连续性知各常数均为零，故 <span class="tex-math">f=g</span> 于 <span class="tex-math">\overline\Omega</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>令 <span class="tex-math">\boldsymbol w=\boldsymbol v_1-\boldsymbol v_2</span>，则 <span class="tex-math">\nabla\times\boldsymbol w=0</span>、<span class="tex-math">\nabla\cdot\boldsymbol w=0</span> 且边界为零。由 <span class="tex-math tex-display">\Delta\boldsymbol w=\nabla(\nabla\cdot\boldsymbol w)
 -\nabla\times(\nabla\times\boldsymbol w)=0,</span> 每一分量 <span class="tex-math">w_i</span> 调和且零边界。Green 公式给出 <span class="tex-math tex-display">\iiint_\Omega|\nabla w_i|^2\,\mathrm dV
 =\iint_{\partial\Omega}w_i\partial_nw_i\,\mathrm dS
 -\iiint_\Omega w_i\Delta w_i\,\mathrm dV=0.</span> 所以每个 <span class="tex-math">w_i</span> 在每一连通分支上为常数，由零边界和连续性知常数为零。故 <span class="tex-math">\boldsymbol v_1=\boldsymbol v_2</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
