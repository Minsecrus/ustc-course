---
title: "2026 年春季学期复分析期中试卷（韦勇班）"
---

# 2026 年春季学期复分析期中试卷（韦勇班）

<div class="exam-links">

**试题** / [答案](/math/complex-analysis/2026-spring-midterm-wy-answers) / [试题+答案](/math/complex-analysis/2026-spring-midterm-wy-with-answers) · [下载 PDF（61 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/complex-analysis/pdf/2026-spring-midterm-wy.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-analysis/latex/2026-spring-midterm-wy/2026-spring-midterm-wy.tex)

</div>

<div class="exam-body" v-pre>
<p>注：<span class="tex-math">B(z_0,r)=\{z\in\mathbb{C},\,|z-z_0|&lt;r\}</span> 指的是圆心在 <span class="tex-math">z_0</span>，半径为 <span class="tex-math">r</span> 的圆盘。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f(z)</span> 是一个整函数，假设存在正实数 <span class="tex-math">A</span>、<span class="tex-math">B</span> 和 <span class="tex-math">a</span>，使得对 <span class="tex-math">|z|</span> 足够大时，有 <span class="tex-math">|f(z)|\le A+B|z|^a</span>。证明 <span class="tex-math">f(z)</span> 是一个次数不超过 <span class="tex-math">[a]</span> 的多项式。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15 分）已知 <span class="tex-math">\int_{-\infty}^{\infty}\mathrm{e}^{-\pi x^2}\,\mathrm{d}x=1</span>。用复分析方法证明 <span class="tex-math">\mathrm{e}^{-\pi x^2}</span> 是其自身的傅里叶变换，即对 <span class="tex-math">\forall\,\xi\in\mathbb{R}</span>， <span class="tex-math tex-display">\mathrm{e}^{-\pi\xi^2} = \int_{-\infty}^{\infty} \mathrm{e}^{-\pi x^2}\mathrm{e}^{-2\pi\mathrm{i}x\xi}\,\mathrm{d}x.</span> （提示：考虑顶点为 <span class="tex-math">-R, R, R+\mathrm{i}\xi, -R+\mathrm{i}\xi</span> 的矩形围道，对函数 <span class="tex-math">\mathrm{e}^{-\pi z^2}</span> 应用 Cauchy 积分定理）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/complex-analysis/2026-spring-midterm-wy-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">f\in H(B(0,1))\cap C(\overline{B(0,1)})</span>，且对任意 <span class="tex-math">|z|=1</span>，有 <span class="tex-math">|f(z)|=1</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明若 <span class="tex-math">f</span> 在 <span class="tex-math">B(0,1)</span> 中没有零点，则 <span class="tex-math">f</span> 为常数。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>证明 <span class="tex-math">f</span> 在 <span class="tex-math">B(0,1)</span> 中的零点个数有限。记所有零点为 <span class="tex-math">a_1,\dots,a_m</span>，按重数计数（即零点总个数为 <span class="tex-math">m</span>，一个 <span class="tex-math">k</span> 阶零点按 <span class="tex-math">k</span> 个重合的零点计数），并证明存在 <span class="tex-math">\theta\in\mathbb{R}</span>，使得 <span class="tex-math tex-display">f(z) = \mathrm{e}^{\mathrm{i}\theta}\prod_{j=1}^{m}\frac{a_j-z}{1-\overline{a_j}z}.</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">\varphi:[0,1]\to\mathbb{C}</span> 连续。对 <span class="tex-math">z\in B(0,1)</span>，定义 <span class="tex-math">\displaystyle F(z)=\int_0^1 \frac{\varphi(t)}{1-tz}\,\mathrm{d}t</span>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明 <span class="tex-math">F</span> 在 <span class="tex-math">B(0,1)</span> 上连续。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>设 <span class="tex-math">\gamma\subset B(0,1)</span> 是任意可求长闭曲线。证明 <span class="tex-math">\displaystyle\int_\gamma F(z)\,\mathrm{d}z=0</span>，并由此说明 <span class="tex-math">F</span> 在 <span class="tex-math">B(0,1)</span> 全纯。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>证明 <span class="tex-math">F</span> 在 <span class="tex-math">0</span> 处有幂级数展开 <span class="tex-math">\displaystyle F(z)=\sum_{n=0}^{\infty} a_n z^n,\ |z|&lt;1</span>，并写出 <span class="tex-math">a_n</span> 的表达式。</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>当 <span class="tex-math">\varphi(t)\equiv 1</span> 时，证明 <span class="tex-math">\displaystyle F(z)=\sum_{n=0}^{\infty}\frac{z^n}{n+1},\ |z|&lt;1</span>，并说明该幂级数的收敛半径为 <span class="tex-math">1</span>。</p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15 分）设 <span class="tex-math">P(z)=z^7-5z^3+z-1</span>。求 <span class="tex-math">P</span> 在环域 <span class="tex-math">D_1=\left\{z\in\mathbb{C},\,\frac{1}{4}&lt;|z|&lt;1\right\}</span> 和 <span class="tex-math">D_2=\{z\in\mathbb{C},\,1&lt;|z|&lt;2\}</span> 中的零点个数分别为多少。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（20 分）对 <span class="tex-math">|a|&lt;1</span>，已知 <span class="tex-math">\varphi_a(z)=\dfrac{a-z}{1-\overline{a}z}</span> 是 <span class="tex-math">B(0,1)</span> 的全纯自同构。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>证明对任意 <span class="tex-math">z\in B(0,1)</span>，有 <span class="tex-math">\varphi_a\circ\varphi_a(z)=z</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>设 <span class="tex-math">f:B(0,1)\to B(0,1)</span> 全纯。应用 Schwarz 引理证明 Schwarz–Pick 不等式： <span class="tex-math tex-display">\left|\frac{f(a)-f(z)}{1-\overline{f(a)}f(z)}\right| \le \left|\frac{a-z}{1-\overline{a}z}\right|,\qquad z,a\in B(0,1).</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>设 <span class="tex-math">f:B(0,1)\to B(0,1)</span> 全纯，并且 <span class="tex-math">f</span> 有两个不同的不动点。证明 <span class="tex-math">f(z)\equiv z</span>。</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>设 <span class="tex-math">f:B(0,1)\to B(0,1)</span> 全纯，且 <span class="tex-math">f(0)=0,\,f'(0)=0</span>。证明对任意 <span class="tex-math">z\in B(0,1)</span>，均有 <span class="tex-math">|f(z)|\le |z|^2</span>。如果存在 <span class="tex-math">z_0\in B(0,1)\setminus\{0\}</span>，使得 <span class="tex-math">|f(z_0)|=|z_0|^2</span>，证明存在实数 <span class="tex-math">\theta</span>，使得 <span class="tex-math">f(z)=\mathrm{e}^{\mathrm{i}\theta}z^2</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
