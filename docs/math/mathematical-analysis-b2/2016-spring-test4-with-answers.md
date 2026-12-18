---
title: "2016 年春季学期数学分析 B2 第四次测试试卷及参考解答"
---

# 2016 年春季学期数学分析 B2 第四次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2016-spring-test4) / [答案](/math/mathematical-analysis-b2/2016-spring-test4-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2016-spring-test4-with-answers.pdf) · [⬇️ 下载 PDF（82 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2016-spring-test4-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2016-spring-test4/2016-spring-test4.tex) · [🗂️ 原合集（第 14-15 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（16分，每小题8分）判断下列积分是否收敛：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\sin\sqrt x}{\sqrt x(1+x)}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">t=\sqrt x</span>，原积分成为 <span class="tex-math">2\int_0^\infty \sin t/(1+t^2)\,\mathrm{d}t</span>。其绝对值被 <span class="tex-math">2/(1+t^2)</span> 控制，后者在 <span class="tex-math">[0,\infty)</span> 可积，故绝对收敛。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_1^{+\infty}(\ln x)^2\frac{\sin x}{x}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">g(x)=(\ln x)^2/x</span>，则 <span class="tex-math tex-display">g'(x)=\frac{\ln x(2-\ln x)}{x^2}\le0\quad(x\ge e^2),\qquad g(x)\to0.</span> <span class="tex-math">\sin x</span> 的原函数有界，故Dirichlet判别法给出收敛。 在 <span class="tex-math">I_k=[2k\pi+\pi/4,2k\pi+3\pi/4]</span> 上，<span class="tex-math">|\sin x|\ge1/\sqrt2</span>，<span class="tex-math">x\le3k\pi</span>，故对 <span class="tex-math">k\ge2</span>， <span class="tex-math tex-display">\int_{I_k}g(x)|\sin x|\,\mathrm dx
 \ge\frac{(\ln(2k\pi))^2}{6\sqrt2\,k}.</span> 这些区间互不相交，右侧级数发散，故绝对值积分发散。原积分条件收敛。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（12分）证明： <span class="tex-math tex-display">\sum_{k=0}^{+\infty}\left(\frac{\cos((6k+1)x)}{6k+1}-\frac{\cos((6k+5)x)}{6k+5}\right)
=\begin{cases}
\dfrac{\pi}{2\sqrt3},&amp;x\in[0,\pi/3),\\[3pt]
\dfrac{\pi}{4\sqrt3},&amp;x=\pi/3,\\[3pt]
0,&amp;x\in(\pi/3,2\pi/3),\\[3pt]
-\dfrac{\pi}{4\sqrt3},&amp;x=2\pi/3,\\[3pt]
-\dfrac{\pi}{2\sqrt3},&amp;x\in(2\pi/3,\pi].
\end{cases}</span></p>
<p><strong>【解答】</strong> 令 <span class="tex-math">A=\pi/(2\sqrt3)</span>，在 <span class="tex-math">[0,\pi]</span> 上取阶梯函数：在 <span class="tex-math">[0,\pi/3)</span> 为 <span class="tex-math">A</span>，在 <span class="tex-math">(\pi/3,2\pi/3)</span> 为 <span class="tex-math">0</span>，在 <span class="tex-math">(2\pi/3,\pi]</span> 为 <span class="tex-math">-A</span>，跳点取中值；作偶延拓及 <span class="tex-math">2\pi</span> 周期延拓得到 <span class="tex-math">F</span>。于是 <span class="tex-math">b_n=0,\ a_0=0</span>，且 <span class="tex-math tex-display">a_n=\frac{2A}{\pi n}\left(\sin\frac{n\pi}3+\sin\frac{2n\pi}3\right).</span> 故 <span class="tex-math">a_{6k+1}=1/(6k+1)</span>，<span class="tex-math">a_{6k+5}=-1/(6k+5)</span>，其余为零。函数分段光滑，Dirichlet定理说明对应级数在连续点取 <span class="tex-math">F(x)</span>，跳点取两侧平均值。因此题中级数的和依次为 <span class="tex-math">A,A/2,0,-A/2,-A</span>，对应题设五个区段和点，含端点 <span class="tex-math">0,\pi</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（12分）判断积分 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\sin(ux)}{x}\,\mathrm{d}x</span> 是否关于 <span class="tex-math">u&gt;0</span> 一致收敛。</p>
<p><strong>【解答】</strong> 对固定 <span class="tex-math">u&gt;0</span>，换元 <span class="tex-math">t=ux</span> 得积分为 <span class="tex-math">\int_0^\infty\sin t/t\,\mathrm dt=\pi/2</span>。任取 <span class="tex-math">A&gt;0</span>，有 <span class="tex-math tex-display">\left|\int_0^A\frac{\sin(ux)}x\,\mathrm dx\right|\le uA\to0\quad(u\to0+).</span> 因此尾积分 <span class="tex-math">\int_A^\infty\sin(ux)/x\,\mathrm dx\to\pi/2</span>。无论 <span class="tex-math">A</span> 多大，尾积分都不能对全部 <span class="tex-math">u&gt;0</span> 一致趋零，故在该参数集合上不一致收敛。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（20分）计算下列积分：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{+\infty}\frac{1-e^{-x}}{x}\cos x\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">g(x)=(1-e^{-x})/x=\int_0^1e^{-ux}\,\mathrm{d}u</span>。对 <span class="tex-math">\delta&gt;0</span>，绝对可积允许交换积分，得 <span class="tex-math tex-display">\int_0^\infty e^{-\delta x}g(x)\cos x\,\mathrm{d}x
=\int_0^1\frac{\delta+u}{1+(\delta+u)^2}\,\mathrm{d}u
=\frac12\log\frac{1+(1+\delta)^2}{1+\delta^2}.</span> <span class="tex-math">e^{-\delta x}g(x)</span> 非负递减且不超过 <span class="tex-math">1/x</span>，积分分部给尾段绝对值的统一上界 <span class="tex-math">2/T</span>，因此 <span class="tex-math">\delta\downarrow0</span> 时可先在 <span class="tex-math">[0,T]</span> 取极限再令 <span class="tex-math">T\to\infty</span>。所求为 <span class="tex-math">\frac12\log2</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\ln(1+a^2x^2)-\ln(1+b^2x^2)}{x^2}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">A\ge0</span>，令 <span class="tex-math tex-display">J(A)=\int_0^\infty\frac{\ln(1+A^2x^2)}{x^2}\,\mathrm dx.</span> 零点附近被积函数有界，无穷远为 <span class="tex-math">O(\log x/x^2)</span>，故绝对可积。分部积分的边界项 <span class="tex-math">\ln(1+A^2x^2)/x</span> 在两端均趋零，因此 <span class="tex-math tex-display">J(A)=2A^2\int_0^\infty\frac{\mathrm dx}{1+A^2x^2}.</span> <span class="tex-math">A=0</span> 时为零；<span class="tex-math">A&gt;0</span> 时换元 <span class="tex-math">t=Ax</span> 得 <span class="tex-math">J(A)=\pi A</span>。所求积分为 <span class="tex-math">J(|a|)-J(|b|)=\pi(|a|-|b|)</span>，适用于全部实数 <span class="tex-math">a,b</span>。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（20分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\displaystyle\frac2\pi\int_0^{+\infty}\frac{\sin^2u}{u^2}\cos(2ux)\,\mathrm{d}u=\begin{cases}1-x,&amp;x\in[0,1],\\0,&amp;x&gt;1.\end{cases}</span></p>
<p><strong>【解答】</strong> 用约定 <span class="tex-math">\widehat h(\xi)=\int_{\mathbb R}h(t)e^{-it\xi}\,dt</span>，取 <span class="tex-math">h=\mathbf1_{[-1/2,1/2]}</span>。其自卷积是连续三角函数 <span class="tex-math">(h*h)(x)=(1-|x|)_+</span>，因为卷积积分就是两个单位区间的交长。由卷积定理，<span class="tex-math">\widehat{h*h}(\xi)=(\sin(\xi/2)/(\xi/2))^2</span>，在零点按连续延拓，且在全轴可积。Fourier 反演对连续的 <span class="tex-math">h*h</span> 处处成立。代入 <span class="tex-math">\xi=2u</span>，利用偶性消去正弦项，得 <span class="tex-math tex-display">(h*h)(x)=\frac2\pi\int_0^\infty\left(\frac{\sin u}{u}\right)^2\cos(2ux)\,du.</span> 所以 <span class="tex-math">0\le x\le1</span> 时为 <span class="tex-math">1-x</span>，<span class="tex-math">x&gt;1</span> 时为零，尤其 <span class="tex-math">x=1</span> 处为零。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算：<span class="tex-math">\displaystyle\int_{-\infty}^{+\infty}\frac{\sin^3x}{x^3}\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 被积函数在零点连续延拓为 <span class="tex-math">1</span>，无穷远绝对可积，且是偶函数。令 <span class="tex-math">g(x)=3\sin x-\sin3x=4\sin^3x</span>。则 <span class="tex-math">g(x)=O(x^3)</span>、<span class="tex-math">g'(x)=O(x^2)</span> 于零点，且两者在无穷远有界。两次分部积分得到 <span class="tex-math tex-display">\begin{aligned}
\int_0^\infty\frac{g(x)}{x^3}\,\mathrm dx
&amp;=\frac12\int_0^\infty\frac{g'(x)}{x^2}\,\mathrm dx\\
&amp;=\frac12\int_0^\infty\frac{-3\sin x+9\sin3x}{x}\,\mathrm dx
=\frac{3\pi}{2}.
\end{aligned}</span> 各边界项由上述估计为零，最后两项均由Dirichlet积分收敛。故全实轴原积分为 <span class="tex-math">2\cdot\frac14\cdot3\pi/2=3\pi/4</span>。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10分）计算极坐标下曲线 <span class="tex-math">r^4=\sin^5\theta\cos^3\theta</span> 所围成的区域面积。</p>
<p><strong>【解答】</strong> 右端非负要求 <span class="tex-math">\sin\theta\cos\theta\ge0</span>，所以曲线有第一、三象限两个中心对称叶片。总面积为 <span class="tex-math tex-display">S=2\cdot\frac12\int_0^{\pi/2}
 \sin^{5/2}\theta\cos^{3/2}\theta\,\mathrm d\theta
 =\frac12B(7/4,5/4).</span> 由 <span class="tex-math">\Gamma(7/4)=\frac34\Gamma(3/4)</span>、<span class="tex-math">\Gamma(5/4)=\frac14\Gamma(1/4)</span>、<span class="tex-math">\Gamma(3)=2</span>， <span class="tex-math tex-display">S=\frac3{64}\Gamma(1/4)\Gamma(3/4)
 =\frac{3\pi}{64\sin(\pi/4)}=\frac{3\sqrt2\pi}{64}.</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（10分）计算 <span class="tex-math">e^{-x^2}</span> 的 Fourier 变换。</p>
<p><strong>【解答】</strong> 取 <span class="tex-math">\widehat f(u)=\int_{\mathbb R}e^{-x^2}e^{-iux}\,\mathrm dx</span>。因 <span class="tex-math">|x|e^{-x^2}</span> 可积，可以在积分号下求导。分部积分的边界项为零，故 <span class="tex-math tex-display">\widehat f'(u)=\frac i2\int_{\mathbb R}(e^{-x^2})'e^{-iux}\,\mathrm dx=-\frac u2\widehat f(u).</span> 由 <span class="tex-math">\widehat f(0)=\sqrt\pi</span> 得 <span class="tex-math">\widehat f(u)=\sqrt\pi\,e^{-u^2/4}</span>。若定义正变换为上述积分的 <span class="tex-math">1/(2\pi)</span> 倍，则结果为 <span class="tex-math">e^{-u^2/4}/(2\sqrt\pi)</span>。</p>
</dd>
</dl>
</div>
