---
title: "2020 年春季学期数学分析 B2 第 10–11 章测试试卷（4 月 20 日）及参考解答"
---

# 2020 年春季学期数学分析 B2 第 10–11 章测试试卷（4 月 20 日）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2020-spring-test-ch10-11-0420) / [答案](/math/mathematical-analysis-b2/2020-spring-test-ch10-11-0420-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-test-ch10-11-0420-with-answers.pdf) · [⬇️ 下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-test-ch10-11-0420-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2020-spring-test-ch10-11-0420/2020-spring-test-ch10-11-0420.tex) · [🗂️ 原合集（第 16 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">D=\{(u,v)\mid u\ge0,v\ge0\}</span> 为无界区域。求 <span class="tex-math tex-display">\iint_D e^{-u^2-v^2-2uv\cos\alpha}\,\mathrm{d}u\,\mathrm{d}v,</span> 其中 <span class="tex-math">\alpha\in(0,\pi/2)</span> 为常数。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">c=\cos\alpha</span>，在第一象限用 <span class="tex-math">u=r\cos\theta,v=r\sin\theta</span>，得 <span class="tex-math tex-display">I=\int_0^{\pi/2}\int_0^\infty e^{-r^2(1+c\sin2\theta)}r\,\mathrm dr\,\mathrm d\theta
 =\frac14\int_0^\pi\frac{\mathrm d\varphi}{1+c\sin\varphi}.</span> 再令 <span class="tex-math">t=\tan(\varphi/2)</span>， <span class="tex-math tex-display">I=\frac12\int_0^\infty\frac{\mathrm dt}{(t+c)^2+\sin^2\alpha}
 =\frac1{2\sin\alpha}\left(\frac\pi2-\arctan(\cot\alpha)\right)
 =\frac{\alpha}{2\sin\alpha}.</span> 因 <span class="tex-math">0&lt;\alpha&lt;\pi/2</span>，最后的反正切为 <span class="tex-math">\pi/2-\alpha</span>。非负性保证换序合法，计算结果有限也证明可积性。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设曲面 <span class="tex-math">S=\{(x,y,z)\in\mathbb{R}^3\mid x+y+z=1,\ x,y,z\ge0\}</span>。求 <span class="tex-math">\displaystyle\iint_S xyz\,\mathrm{d}S</span>。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">z=1-x-y</span>，则 <span class="tex-math">\,\mathrm{d}S=\sqrt3\,\,\mathrm{d}x\,\mathrm{d}y</span>。积分为 <span class="tex-math tex-display">\sqrt3\int_0^1\int_0^{1-x}xy(1-x-y)\,\mathrm{d}y\,\mathrm{d}x
=\frac{\sqrt3}{6}\int_0^1x(1-x)^3\,\mathrm{d}x=\frac{\sqrt3}{120}.</span></p>
<p><strong>另一证法</strong></p>
<p>也可在投影三角形令 <span class="tex-math">x=rs,\ y=r(1-s)</span>，其中 <span class="tex-math">0\le r,s\le1</span>，且 <span class="tex-math">z=1-r</span>，Jacobi 行列式绝对值为 <span class="tex-math">r</span>。于是所求积分为 <span class="tex-math tex-display">\sqrt3\int_0^1r^3(1-r)\,\mathrm dr
\int_0^1s(1-s)\,\mathrm ds=\frac{\sqrt3}{120}.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">f\in C^1(\mathbb{R}^2)</span>，满足 <span class="tex-math">\displaystyle |\nabla f|^2=\left(\frac{\partial f}{\partial x}\right)^2+\left(\frac{\partial f}{\partial y}\right)^2\equiv1</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">|f(Q)-f(P)|\le|PQ|</span>；</p>
<p><strong>【解答】</strong> 取 <span class="tex-math">\gamma(t)=P+t(Q-P)</span>。链式法则和 <span class="tex-math">|\nabla f|=1</span> 给 <span class="tex-math">|(f\circ\gamma)'(t)|\le|Q-P|</span>。沿 <span class="tex-math">0\le t\le1</span> 积分得 <span class="tex-math">|f(Q)-f(P)|\le|PQ|</span>。</p>
<p><strong>另一证法</strong></p>
<p>用同一线段也可直接应用一元中值定理。若 <span class="tex-math">P\ne Q</span>，存在 <span class="tex-math">t_0\in(0,1)</span> 使 <span class="tex-math">f(Q)-f(P)=(f\circ\gamma)'(t_0)</span>，而此导数绝对值不超过 <span class="tex-math">|Q-P|</span>。<span class="tex-math">P=Q</span> 时结论显然。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设光滑曲线 <span class="tex-math">\boldsymbol r(t)=x(t)\boldsymbol i+y(t)\boldsymbol j</span>（<span class="tex-math">t\in[a,b]</span>）满足 <span class="tex-math tex-display">\frac{\mathrm d\boldsymbol r}{\mathrm dt}=\nabla f(\boldsymbol r(t))=\frac{\partial f}{\partial x}(x(t),y(t))\boldsymbol i+\frac{\partial f}{\partial y}(x(t),y(t))\boldsymbol j,</span> 证明：<span class="tex-math">\boldsymbol r(t)</span> 是直线。已知：连接两点的最短线是直线。</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">\boldsymbol r'=\nabla f</span>、<span class="tex-math">|\nabla f|=1</span>，有 <span class="tex-math">|\boldsymbol r'|=1</span> 及 <span class="tex-math tex-display">\frac{\mathrm d}{\mathrm dt}f(\boldsymbol r(t))=1.</span> 对任意 <span class="tex-math">s&lt;t</span>，上一问给出 <span class="tex-math tex-display">t-s=|f(\boldsymbol r(t))-f(\boldsymbol r(s))|
 \le|\boldsymbol r(t)-\boldsymbol r(s)|
 \le\int_s^t|\boldsymbol r'(\tau)|\,\mathrm d\tau=t-s.</span> 所以每一段弧长等于弦长。若 <span class="tex-math">a&lt;b</span>，对 <span class="tex-math">a\le t\le b</span>， <span class="tex-math">|\boldsymbol r(t)-\boldsymbol r(a)|+|\boldsymbol r(b)-\boldsymbol r(t)|=b-a=|\boldsymbol r(b)-\boldsymbol r(a)|</span>。 三角不等式取等说明三点依次共线，结合长度比例得到 <span class="tex-math tex-display">\boldsymbol r(t)=\boldsymbol r(a)+\frac{t-a}{b-a}
 (\boldsymbol r(b)-\boldsymbol r(a)).</span> 因此为直线段；若 <span class="tex-math">a=b</span> 则退化为一点。</p>
</dd>
</dl>
</dd>
</dl>
</div>
