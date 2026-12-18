---
title: "2021 年春季学期数学分析 A2 第二次单元测试试卷"
---

# 2021 年春季学期数学分析 A2 第二次单元测试试卷

<div class="exam-links">

阅读：**试题** / [答案](/math/mathematical-analysis-a2/2021-spring-test2-answers) / [试题+答案](/math/mathematical-analysis-a2/2021-spring-test2-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2021-spring-test2.pdf) · [⬇️ 下载 PDF（49 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2021-spring-test2.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2021-spring-test2/2021-spring-test2.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2021-spring-test2.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>计算下列积分（每题 10 分，共 40 分）：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^1\,\mathrm{d}x\int_0^{\sqrt{1-x^2}}\sqrt{x^2+y^2}\,\mathrm{d}y</span>；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\iint\limits_{x^2+y^2\le ax}xy^2\,\mathrm{d}x\,\mathrm{d}y</span>，其中常数 <span class="tex-math">a&gt;0</span>；</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\iiint\limits_\Omega\frac{\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z}{(1+x+y+z)^3}</span>，其中 <span class="tex-math">\Omega</span> 为平面 <span class="tex-math">z=0</span>，<span class="tex-math">y=0</span>，<span class="tex-math">z=0</span>（原文如此）和平面 <span class="tex-math">x+y+z=1</span> 所围成的四面体；</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\iiint\limits_{x^2+y^2+z^2\le1}\cos x\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z</span>.</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>证明：（10 分） <span class="tex-math tex-display">1\le\iint\limits_{[0,1]^2}(\sin x^2+\cos y^2)\,\mathrm{d}x\,\mathrm{d}y\le\sqrt2.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>计算由 <span class="tex-math">(x^2+y^2+z^2)^{2021}=z^{4041}</span> 围成的区域的体积，结果中的大整数乘积不必算出。（15 分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>计算下列 <span class="tex-math">n</span> 重积分（15 分） <span class="tex-math tex-display">\int\!\cdots\!\int\limits_\Omega\sqrt{x_1+x_2+\cdots+x_n}\,\mathrm{d}x_1\,\mathrm{d}x_2\cdots\,\mathrm{d}x_n,</span> 其中 <span class="tex-math">\Omega=\{(x_1,x_2,\ldots,x_n)\mid x_1+x_2+\cdots+x_n\le1,\ x_i\ge0,\ i=1,2,\ldots,n\}</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设函数 <span class="tex-math">f(x,y)</span> 定义在有界矩形 <span class="tex-math">[a,b]\times[c,d]</span> 上。对于任意 <span class="tex-math">x\in[a,b]</span>，<span class="tex-math">f(x,y)</span> 关于 <span class="tex-math">y</span> 在 <span class="tex-math">[c,d]</span> 上为单调增函数，对于任意 <span class="tex-math">y\in[c,d]</span>，<span class="tex-math">f(x,y)</span> 关于 <span class="tex-math">x</span> 在 <span class="tex-math">[a,b]</span> 上为单调增函数，证明 <span class="tex-math">f</span> 在 <span class="tex-math">[a,b]\times[c,d]</span> 上的间断点全体是二维零测集。（10 分）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">D</span> 是 <span class="tex-math">\mathbb R^2</span> 中有界闭区域，其面积为 <span class="tex-math">\mu</span>。<span class="tex-math">u(x,y)&gt;0</span> 在 <span class="tex-math">D</span> 上连续，其最大值和最小值分别为 <span class="tex-math">M</span> 和 <span class="tex-math">m</span>。定义 <span class="tex-math tex-display">f_p(u)=\left(\frac1\mu\iint\limits_Du^p(x,y)\,\mathrm{d}x\,\mathrm{d}y\right)^{1/p},</span> 证明：（10 分）</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{p\to+\infty}f_p(u)=M</span>，<span class="tex-math">\displaystyle\lim_{p\to-\infty}f_p(u)=m</span>；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{p\to0}f_p(u)=\exp\left(\frac1\mu\iint\limits_D\ln u(x,y)\,\mathrm{d}x\,\mathrm{d}y\right)</span>.</p>
</dd>
</dl>
</dd>
</dl>
</div>
