---
title: "2020 年春季学期数学分析 B2 第 12 章测试试卷及参考解答"
---

# 2020 年春季学期数学分析 B2 第 12 章测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2020-spring-test-ch12) / [答案](/math/mathematical-analysis-b2/2020-spring-test-ch12-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-test-ch12-with-answers.pdf) · [⬇️ 下载 PDF（50 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-test-ch12-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2020-spring-test-ch12/2020-spring-test-ch12.tex) · [🗂️ 原合集（第 17 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求函数 <span class="tex-math">y=|x|,\ x\in[-\pi,\pi]</span> 的 Fourier 级数。</p>
<p><strong>【解答】</strong> 偶性给出 <span class="tex-math">b_n=0</span>，且 <span class="tex-math tex-display">a_0=\frac2\pi\int_0^\pi x\,\mathrm dx=\pi,\qquad
 a_n=\frac2\pi\left[\frac{x\sin nx}{n}+\frac{\cos nx}{n^2}\right]_0^\pi
 =\frac{2((-1)^n-1)}{\pi n^2}.</span> 所以 <span class="tex-math tex-display">|x|=\frac\pi2-\frac4\pi\sum_{k=0}^\infty\frac{\cos((2k+1)x)}{(2k+1)^2},
 \quad -\pi\le x\le\pi.</span> Dirichlet 定理根据连续的分段光滑周期延拓识别和函数；系数绝对可和还保证一致收敛。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求级数的和：<span class="tex-math">\displaystyle\frac4\pi\sum_{n=0}^{+\infty}\frac{\sin(2n+1)x}{(2n+1)^3},\ x\in[-\pi,\pi]</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">g(x)=x(\pi-|x|)/2</span>，并作 <span class="tex-math">2\pi</span> 周期延拓。它为连续奇函数，在 <span class="tex-math">(0,\pi)</span> 有 <span class="tex-math">g''=-1</span>，且 <span class="tex-math">g(0)=g(\pi)=0</span>。两次分部积分给 <span class="tex-math tex-display">b_n=\frac2\pi\int_0^\pi g(x)\sin(nx)\,\mathrm{d}x
=\frac{2(1-(-1)^n)}{\pi n^3}.</span> 分段光滑的连续周期函数在各点由 Fourier 级数给出原值，所以题给级数等于 <span class="tex-math">x(\pi-|x|)/2</span>，含两端点。</p>
<p><strong>另一证法</strong></p>
<p>也可从第 1 题的余弦展开出发。该展开在 <span class="tex-math">[-\pi,\pi]</span> 上绝对且一致收敛，从 <span class="tex-math">0</span> 到 <span class="tex-math">x</span> 逐项积分可得 <span class="tex-math tex-display">\frac{x|x|}{2}=\frac{\pi x}{2}-
\frac4\pi\sum_{n=0}^\infty\frac{\sin((2n+1)x)}{(2n+1)^3}.</span> 移项即得到整个闭区间上的同一和函数。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">\{b_n\}</span> 是单调下降且非负数列，且级数 <span class="tex-math">\displaystyle\sum_{n=1}^{+\infty}b_n\sin nx</span> 在 <span class="tex-math">[-\pi,\pi]</span> 一致收敛。证明： <span class="tex-math tex-display">\lim_{n\to\infty}nb_n=0.</span></p>
<p><strong>【解答】</strong> 一致 Cauchy 准则给出 <span class="tex-math tex-display">A_n:=\sum_{k=n+1}^{2n}b_k\sin\left(\frac{k\pi}{4n}\right)\to0.</span> 在此指标区间正弦不小于 <span class="tex-math">1/\sqrt2</span>，且 <span class="tex-math">b_k\ge b_{2n}\ge0</span>，所以 <span class="tex-math">0\le nb_{2n}/\sqrt2\le A_n</span>，从而 <span class="tex-math">2nb_{2n}\to0</span>。又 <span class="tex-math tex-display">0\le(2n+1)b_{2n+1}\le\frac{2n+1}{2n}\,(2nb_{2n})\to0.</span> 偶、奇两子列均趋零，因此 <span class="tex-math">nb_n\to0</span>。</p>
</dd>
</dl>
</div>
