---
title: "2020 年春季学期数学分析 B2 第 10–11 章测试试卷（4 月 26 日）及参考解答"
---

# 2020 年春季学期数学分析 B2 第 10–11 章测试试卷（4 月 26 日）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2020-spring-test-ch10-11-0426) / [答案](/math/mathematical-analysis-b2/2020-spring-test-ch10-11-0426-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-test-ch10-11-0426-with-answers.pdf) · [⬇️ 下载 PDF（55 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-test-ch10-11-0426-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2020-spring-test-ch10-11-0426/2020-spring-test-ch10-11-0426.tex) · [🗂️ 原合集（第 16 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>4.</span></dt>
<dd>
<p>求积分：<span class="tex-math">\displaystyle\int_0^{\pi/6}\,\mathrm{d}y\int_y^{\pi/6}\frac{\cos x}{x}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 被积函数在 <span class="tex-math">0&lt;x\le\pi/6</span> 非负。区域为 <span class="tex-math">0\le y\le x\le\pi/6</span>。用 Tonelli 定理或先截断后单调取极限， <span class="tex-math tex-display">I=\int_0^{\pi/6}\frac{\cos x}{x}
 \left(\int_0^x\mathrm dy\right)\mathrm dx
 =\int_0^{\pi/6}\cos x\,\mathrm dx=\frac12.</span> 原累次积分内层在 <span class="tex-math">y=0</span> 发散，但外层按端点广义积分理解，以上有限结果证明其收敛。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>求曲面 <span class="tex-math">(x^2+y^2+z^2)^2=2xy</span>（<span class="tex-math">x,y\ge0</span>）的面积。</p>
<p><strong>【解答】</strong> 用球坐标 <span class="tex-math">x=r\sin\theta\cos\phi,y=r\sin\theta\sin\phi,z=r\cos\theta</span>。除原点外， <span class="tex-math tex-display">r=\sin\theta\sqrt{\sin2\phi},\qquad0&lt;\theta&lt;\pi,\quad0&lt;\phi&lt;\pi/2.</span> 该开矩形一一覆盖曲面除原点。令 <span class="tex-math">q=\sin2\phi</span>，则 <span class="tex-math">r_\theta=\cos\theta\sqrt q</span>，<span class="tex-math">r_\phi=\sin\theta\cos2\phi/\sqrt q</span>。 径向曲面的面积元为 <span class="tex-math tex-display">r\sin\theta\sqrt{r^2+r_\theta^2+r_\phi^2/\sin^2\theta}\,
 \mathrm d\theta\,\mathrm d\phi.</span> 根号内 <span class="tex-math">=q+\cos^22\phi/q=1/q</span>，故面积元为 <span class="tex-math">\sin^2\theta\,\mathrm d\theta\,\mathrm d\phi</span>。取开矩形的递增紧子域积分并取极限，得 <span class="tex-math tex-display">|S|=\int_0^{\pi/2}\int_0^\pi\sin^2\theta\,\mathrm d\theta\,\mathrm d\phi
 =\frac{\pi^2}{4}.</span> 遗漏的原点面积为零。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">D</span> 是平面有界区域，<span class="tex-math">L=\partial D</span> 是光滑曲线。<span class="tex-math">\boldsymbol n</span> 是 <span class="tex-math">\partial D</span> 的单位外法向量，<span class="tex-math">\boldsymbol v\in C^1(D)</span>，<span class="tex-math">\boldsymbol v=P\boldsymbol i+Q\boldsymbol j</span>。用 Green 公式证明： <span class="tex-math tex-display">\int_L(\boldsymbol v\cdot\boldsymbol n)\,\mathrm{d}s=\iint_D\left(\frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}\right)\,\mathrm{d}x\,\mathrm{d}y.</span></p>
<p><strong>【解答】</strong> 将 <span class="tex-math">L</span> 取正向，则沿弧长参数单位切向量 <span class="tex-math">(\mathrm dx/\mathrm ds,\mathrm dy/\mathrm ds)</span> 右转四分之一周为单位外法向量。因此 <span class="tex-math">(\boldsymbol v\cdot\boldsymbol n)\,\mathrm ds=P\,\mathrm dy-Q\,\mathrm dx</span>。对 <span class="tex-math">(-Q,P)</span> 应用 Green 公式，得 <span class="tex-math tex-display">\int_L (P\,\mathrm dy-Q\,\mathrm dx)=\iint_D(P_x+Q_y)\,\mathrm dx\,\mathrm dy.</span> 注：原题的 <span class="tex-math">C^1(D)</span> 若仅指开域内部，未保证边界值存在；这里按使用 Green 公式所需的正则性理解，即 <span class="tex-math">\boldsymbol v</span> 在含 <span class="tex-math">\overline D</span> 的开邻域上为 <span class="tex-math">C^1</span>。</p>
</dd>
</dl>
</div>
