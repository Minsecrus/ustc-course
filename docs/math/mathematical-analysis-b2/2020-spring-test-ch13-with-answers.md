---
title: "2020 年春季学期数学分析 B2 第 13 章测试试卷及参考解答"
---

# 2020 年春季学期数学分析 B2 第 13 章测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2020-spring-test-ch13) / [答案](/math/mathematical-analysis-b2/2020-spring-test-ch13-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-test-ch13-with-answers.pdf) · [⬇️ 下载 PDF（64 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2020-spring-test-ch13-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2020-spring-test-ch13/2020-spring-test-ch13.tex) · [🗂️ 原合集（第 17 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>计算无穷积分 <span class="tex-math">\displaystyle I=\int_1^{+\infty}t^2e^{t(2-t)}\,\mathrm{d}t</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">u=t-1</span>，则 <span class="tex-math tex-display">I=e\int_0^\infty(u+1)^2e^{-u^2}\,\mathrm du.</span> 三个积分绝对收敛。<span class="tex-math">\int_0^\infty e^{-u^2}\,\mathrm du=\sqrt\pi/2</span>，<span class="tex-math">\int_0^\infty ue^{-u^2}\,\mathrm du=1/2</span>；分部积分得 <span class="tex-math">\int_0^\infty u^2e^{-u^2}\,\mathrm du=\frac12\int_0^\infty e^{-u^2}\,\mathrm du=\sqrt\pi/4</span>。所以 <span class="tex-math tex-display">I=e\left(1+\frac{3\sqrt\pi}{4}\right).</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">\displaystyle F(t)=\int_0^{+\infty}\frac{\sin tx}{1+x^2}\,\mathrm{d}x</span>。求证：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">F(t)</span> 在 <span class="tex-math">(0,+\infty)</span> 上连续；</p>
<p><strong>【解答】</strong> 被积函数对 <span class="tex-math">t</span> 连续，且 <span class="tex-math tex-display">\left|\frac{\sin(tx)}{1+x^2}\right|\le\frac1{1+x^2},\qquad
 \int_0^\infty\frac{\mathrm dx}{1+x^2}&lt;\infty.</span> 对 <span class="tex-math">t_j\to t</span>，由该统一可积控制可交换极限和积分，得 <span class="tex-math">F(t_j)\to F(t)</span>。亦可先使尾部一致小，再在有限积分上取极限。因此 <span class="tex-math">F</span> 在 <span class="tex-math">(0,\infty)</span> 连续。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">F(t)</span> 在 <span class="tex-math">(0,+\infty)</span> 上可导；</p>
<p><strong>【解答】</strong> 任取 <span class="tex-math">0&lt;\delta&lt;T</span>。当 <span class="tex-math">x\ge1</span>，<span class="tex-math">h(x)=x/(1+x^2)</span> 单调趋零，且 <span class="tex-math tex-display">\left|\int_A^B\cos(tx)\,\mathrm dx\right|\le\frac2\delta
 \quad(t\in[\delta,T]).</span> 由一致 Dirichlet 判别法，导数积分 <span class="tex-math">\int_0^\infty x\cos(tx)/(1+x^2)\,\mathrm dx</span> 在该参数区间一致收敛。原积分处处收敛，有限段被积函数及偏导连续，所以可逐参数求导： <span class="tex-math tex-display">F'(t)=\int_0^\infty\frac{x\cos(tx)}{1+x^2}\,\mathrm dx,\quad t&gt;0.</span> 并由同一局部一致收敛性知 <span class="tex-math">F'</span> 连续。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">F(t)</span> 在 <span class="tex-math">(0,+\infty)</span> 上二阶可导且满足方程 <span class="tex-math">\displaystyle F''(t)-F(t)=-\frac1t</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">F_R(t)=\int_0^R\sin(tx)/(1+x^2)\,\mathrm{d}x</span>。在 <span class="tex-math">[a,b]\subset(0,\infty)</span> 上，<span class="tex-math">F_R</span> 由绝对尾界一致趋于 <span class="tex-math">F</span>；<span class="tex-math">F_R'</span> 由 <span class="tex-math">x/(1+x^2)</span> 在 <span class="tex-math">x\ge1</span> 递减及余弦原函数一致有界而一致收敛，故极限为 <span class="tex-math">F'</span>。有限截断满足 <span class="tex-math tex-display">F_R''(t)-F_R(t)=-\frac{1-\cos(Rt)}{t}.</span> 从 <span class="tex-math">s</span> 到 <span class="tex-math">t</span> 积分，振荡项 <span class="tex-math">\int_s^t\cos(Ru)/u\,\,\mathrm{d}u</span> 由分部积分为 <span class="tex-math">O(R^{-1})</span>。取极限得 <span class="tex-math">F'(t)-F'(s)=\int_s^t(F(u)-1/u)\,\mathrm{d}u</span>。右端可微，故 <span class="tex-math">F''(t)-F(t)=-1/t</span>。</p>
<p><strong>另一证法</strong></p>
<p>令 <span class="tex-math">F_\varepsilon(t)=\int_0^\infty e^{-\varepsilon x}\sin(tx)/(1+x^2)\,\mathrm dx</span>，<span class="tex-math">\varepsilon&gt;0</span>。指数衰减允许在积分号下求两次导数， <span class="tex-math tex-display">F_\varepsilon''(t)-F_\varepsilon(t)=-\int_0^\infty e^{-\varepsilon x}\sin(tx)\,\mathrm dx
 =-\frac{t}{t^2+\varepsilon^2}.</span> 由可积控制 <span class="tex-math">1/(1+x^2)</span>，<span class="tex-math">F_\varepsilon\to F</span> 一致。任取紧区间 <span class="tex-math">[a,b]\subset(0,\infty)</span>，<span class="tex-math">F_\varepsilon'</span> 的积分在 <span class="tex-math">x\ge M\ge1</span> 上的尾项由 <span class="tex-math">2M/[a(1+M^2)]</span> 一致控制（分部积分，<span class="tex-math">e^{-\varepsilon x}x/(1+x^2)</span> 单调递减）。故 <span class="tex-math">F_\varepsilon'</span> 在 <span class="tex-math">[a,b]</span> 一致收敛于 <span class="tex-math">F'</span>。由上式 <span class="tex-math">F_\varepsilon''</span> 在该区间上一致收敛于 <span class="tex-math">F(t)-1/t</span>；对导数的积分恒等式取极限，得 <span class="tex-math">F\in C^2(0,\infty)</span> 且 <span class="tex-math">F''-F=-1/t</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">|\alpha|\ne1</span>，证明积分 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\sin x\sin\alpha x}{x}\,\mathrm{d}x</span> 收敛，并求其值。</p>
<p><strong>【解答】</strong> <strong>收敛性。</strong><span class="tex-math">\alpha=0</span> 时积分为零。否则令 <span class="tex-math">A=1-\alpha,B=1+\alpha</span>，由 <span class="tex-math">|\alpha|\ne1</span> 知两者非零。零点附近原被积函数为 <span class="tex-math">O(x)</span>。在 <span class="tex-math">x\ge1</span>， <span class="tex-math tex-display">\frac{\sin x\sin(\alpha x)}x=\frac{\cos(Ax)-\cos(Bx)}{2x}.</span> 设 <span class="tex-math">M(x)=\sin(Ax)/A-\sin(Bx)/B</span>，则 <span class="tex-math">M</span> 有界且 <span class="tex-math">M'=\cos(Ax)-\cos(Bx)</span>。故 <span class="tex-math tex-display">\int_1^X\frac{\cos(Ax)-\cos(Bx)}x\,\mathrm dx
 =\left[\frac{M(x)}x\right]_1^X+\int_1^X\frac{M(x)}{x^2}\,\mathrm dx</span> 有极限，证明原积分收敛。</p>
<p><strong>积分值。</strong>令 <span class="tex-math">A=|1-\alpha|</span>、<span class="tex-math">B=|1+\alpha|</span>，均正。积化和差得被积函数为 <span class="tex-math">(\cos Ax-\cos Bx)/(2x)</span>；零点处可积，无穷远处由 Dirichlet 判别收敛。乘以 <span class="tex-math">e^{-\varepsilon x}</span> 后利用 <span class="tex-math">\cos Ax-\cos Bx=\int_A^B x\sin(tx)\,\mathrm dt</span>，绝对可积保证交换积分， <span class="tex-math tex-display">I_\varepsilon=\frac12\int_A^B\frac{t}{t^2+\varepsilon^2}\,\mathrm dt=\frac14\log\frac{B^2+\varepsilon^2}{A^2+\varepsilon^2}.</span> 两频率 <span class="tex-math">A,B&gt;0</span> 固定，阻尼余弦尾积分从 <span class="tex-math">M</span> 起分别由 <span class="tex-math">2/(AM)</span>、<span class="tex-math">2/(BM)</span> 一致控制。令 <span class="tex-math">\varepsilon\downarrow0</span> 得 <span class="tex-math">I=\tfrac12\log|(1+\alpha)/(1-\alpha)|</span>，包括 <span class="tex-math">\alpha=0</span>。</p>
</dd>
</dl>
</div>
