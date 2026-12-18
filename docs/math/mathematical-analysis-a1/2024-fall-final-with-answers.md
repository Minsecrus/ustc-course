---
title: "2024 年秋季学期数学分析 A1 期末试卷及参考解答"
---

# 2024 年秋季学期数学分析 A1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2024-fall-final) / [答案](/math/mathematical-analysis-a1/2024-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2024-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（86 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2024-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2024-fall-final/2024-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2024-fall-final.pdf)

</div>

<div class="exam-body" v-pre>
<p>本试卷共 7 道大题。第 2 至 6 题每题 10 分，第 7 题 5 分。</p>
<dl class="exam-list">
<dt><span>问题 1.</span></dt>
<dd>
<p>计算题。每题 9 分，共 45 分。</p>
<dl class="exam-list">
<dt><span>问题 1.1.</span></dt>
<dd>
<p>已知三次多项式 <span class="tex-math">f(x)</span> 满足 <span class="tex-math">f^{(i)}(1)=1</span>（<span class="tex-math">i=0,1,2,3</span>）。求不定积分 <span class="tex-math tex-display">\int\frac{f(x)}{(x-1)^2}\,\mathrm{d}x.</span></p>
<p><strong>【解答】</strong> 由给定四个导数值， <span class="tex-math tex-display">f(x)=1+(x-1)+\tfrac12(x-1)^2+\tfrac16(x-1)^3.</span> 故在 <span class="tex-math">x&lt;1</span> 或 <span class="tex-math">x&gt;1</span> 的任一区间上， <span class="tex-math tex-display">\boxed{\int\frac{f(x)}{(x-1)^2}\,\mathrm dx
=-\frac1{x-1}+\ln|x-1|+\frac x2+\frac{(x-1)^2}{12}+C}.</span> 这是将 <span class="tex-math">(x-1)^{-2}+(x-1)^{-1}+1/2+(x-1)/6</span> 逐项积分的结果。</p>
</dd>
<dt><span>问题 1.2.</span></dt>
<dd>
<p>已知 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,3]</span> 上连续，单调递增且有反函数 <span class="tex-math">f^{-1}(x)</span>。已知 <span class="tex-math">f(0)=0</span>，<span class="tex-math">f(3)=2</span>，且 <span class="tex-math">\int_0^3f(x)\,\mathrm{d}x=2</span>。求 <span class="tex-math">\int_0^2f^{-1}(x)\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">f</span> 连续且严格递增，将矩形 <span class="tex-math">[0,3]\times[0,2]</span> 分成曲线下方与曲线上方两部分。下方区域面积为 <span class="tex-math">\int_0^3f(x)\,\mathrm dx</span>；上方区域在高度 <span class="tex-math">y</span> 的水平宽度为 <span class="tex-math">f^{-1}(y)</span>，面积为 <span class="tex-math">\int_0^2f^{-1}(y)\,\mathrm dy</span>。所以 <span class="tex-math tex-display">\int_0^3f(x)\,\mathrm dx+\int_0^2f^{-1}(y)\,\mathrm dy=6,</span> 由题设得 <span class="tex-math">\boxed{\int_0^2f^{-1}(y)\,\mathrm dy=4}</span>。</p>
</dd>
<dt><span>问题 1.3.</span></dt>
<dd>
<p>求定积分 <span class="tex-math tex-display">\int_{-\pi}^{\pi}\frac{\sin^2x}{1+e^{-x}}\,\mathrm{d}x</span> 的值。</p>
<p><strong>【解答】</strong> 设所求为 <span class="tex-math">I</span>。代换 <span class="tex-math">x=-t</span> 得 <span class="tex-math">I=\int_{-\pi}^{\pi}\sin^2x/(1+e^x)\,\mathrm dx</span>。由于 <span class="tex-math tex-display">\frac1{1+e^{-x}}+\frac1{1+e^x}=1,</span> 两式相加得 <span class="tex-math">2I=\int_{-\pi}^{\pi}\sin^2x\,\mathrm dx=\pi</span>。故 <span class="tex-math">\boxed{I=\pi/2}</span>。</p>
</dd>
<dt><span>问题 1.4.</span></dt>
<dd>
<p>已知 <span class="tex-math">f(x)=\int_0^xe^{-t^2}\,\mathrm{d}t</span>。求定积分 <span class="tex-math">\int_0^1x^2f(x)\,\mathrm{d}x</span> 的值。（结果中可含有 <span class="tex-math">f(x)</span>。）</p>
<p><strong>【解答】</strong> 因 <span class="tex-math">f'(x)=e^{-x^2}</span>，分部积分得 <span class="tex-math tex-display">\int_0^1x^2f(x)\,\mathrm dx
=\frac{f(1)}3-\frac13\int_0^1x^3e^{-x^2}\,\mathrm dx.</span> 令 <span class="tex-math">u=x^2</span>，有 <span class="tex-math tex-display">\int_0^1x^3e^{-x^2}\,\mathrm dx
=\frac12\int_0^1ue^{-u}\,\mathrm du
=\frac12-\frac1e.</span> 故所求为 <span class="tex-math">\boxed{f(1)/3-1/6+1/(3e)}</span>。</p>
</dd>
<dt><span>问题 1.5.</span></dt>
<dd>
<p>求曲线 <span class="tex-math">y=(x-1)(x-2)</span> 与 <span class="tex-math">x</span> 轴围成的封闭图形绕 <span class="tex-math">y</span> 轴旋转得到的旋转体的体积。</p>
<p><strong>【解答】</strong> 封闭区域对应 <span class="tex-math">1\le x\le2</span>，高度为 <span class="tex-math">-(x-1)(x-2)</span>。绕 <span class="tex-math">y</span> 轴的柱壳半径为 <span class="tex-math">x</span>，故 <span class="tex-math tex-display">V=2\pi\int_1^2x[-(x-1)(x-2)]\,\mathrm dx
=2\pi\left[-\frac{x^4}{4}+x^3-x^2\right]_1^2
=\boxed{\frac\pi2}.</span></p>
</dd>
</dl>
</dd>
<dt><span>问题 2.</span></dt>
<dd>
<p>已知 <span class="tex-math tex-display">f(x)=\begin{cases}\dfrac1{(x-1)^{\alpha-1}},&amp;1&lt;x\le e,\\[2ex]\dfrac1{x\ln^{\alpha+1}x},&amp;x&gt;e,\end{cases}</span> 则当反常积分 <span class="tex-math">\int_1^{+\infty}f(x)\,\mathrm{d}x</span> 收敛时，求 <span class="tex-math">\alpha</span> 的取值范围。</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">x=1</span> 附近， <span class="tex-math tex-display">\int_1^e(x-1)^{1-\alpha}\,\mathrm dx</span> 收敛当且仅当 <span class="tex-math">1-\alpha&gt;-1</span>，即 <span class="tex-math">\alpha&lt;2</span>。令 <span class="tex-math">u=\ln x</span>， <span class="tex-math tex-display">\int_e^\infty\frac{\mathrm dx}{x\ln^{\alpha+1}x}
=\int_1^\infty u^{-\alpha-1}\,\mathrm du,</span> 收敛当且仅当 <span class="tex-math">\alpha&gt;0</span>。两段都必须收敛，所以 <span class="tex-math">\boxed{0&lt;\alpha&lt;2}</span>。</p>
</dd>
<dt><span>问题 3.</span></dt>
<dd>
<p>已知 <span class="tex-math">f(x)</span> 在 <span class="tex-math">\mathbb R</span> 上连续，且 <span class="tex-math">\int_0^xtf(2x-t)\,\mathrm{d}t=\frac12\arctan x^2</span>。若 <span class="tex-math">f(1)=1</span>，求 <span class="tex-math">\int_1^2f(x)\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">u=2x-t</span>，题设变成 <span class="tex-math tex-display">2x\int_x^{2x}f(u)\,\mathrm du-\int_x^{2x}uf(u)\,\mathrm du
=\tfrac12\arctan(x^2).</span> 由 <span class="tex-math">f</span> 连续，微积分基本定理允许对上述变限积分求导： <span class="tex-math tex-display">2\int_x^{2x}f(u)\,\mathrm du
+2x[2f(2x)-f(x)]-[4xf(2x)-xf(x)]
=\frac{x}{1+x^4}.</span> 故 <span class="tex-math">2\int_x^{2x}f-xf(x)=x/(1+x^4)</span>。取 <span class="tex-math">x=1</span> 并用 <span class="tex-math">f(1)=1</span>，得 <span class="tex-math tex-display">\boxed{\int_1^2f(x)\,\mathrm dx=\frac34}.</span></p>
</dd>
<dt><span>问题 4.</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)\in R[a,b]</span>，且 <span class="tex-math">f(x)&gt;0</span>，<span class="tex-math">\forall x\in[a,b]</span>。证明：<span class="tex-math">\int_a^bf(x)\,\mathrm{d}x&gt;0</span>。</p>
<p>又问：若 <span class="tex-math">f(x)\in R[a,b]</span>，<span class="tex-math">f(x)</span> 非负且不恒为 0，上述结论是否仍正确？若正确请给出证明，若不正确请给出反例。</p>
<p><strong>【解答】</strong> （1）设 <span class="tex-math">a&lt;b</span>。因 <span class="tex-math">f&gt;0</span>，有 <span class="tex-math">\int_a^b f(x)\,dx\ge0</span>。反设积分等于零，则由可加性和非负性，<span class="tex-math">f</span> 在 <span class="tex-math">[a,b]</span> 的每个非退化闭子区间上的积分都等于零。</p>
<p>令 <span class="tex-math">J_0=[a,b]</span>。若已取非退化闭区间 <span class="tex-math">J_{n-1}</span>，由其上积分为零，可取一个分割，使 <span class="tex-math">f</span> 的上和小于 <span class="tex-math">|J_{n-1}|/n</span>，其中 <span class="tex-math">|J_{n-1}|</span> 是区间长度。若每个分割小区间上 <span class="tex-math">f</span> 的上确界都至少为 <span class="tex-math">1/n</span>，上和就不小于 <span class="tex-math">|J_{n-1}|/n</span>。故至少有一个小区间上的上确界小于 <span class="tex-math">1/n</span>。在该小区间内取非退化闭子区间 <span class="tex-math">J_n</span>。于是 <span class="tex-math">J_n\subset J_{n-1}</span>，且 <span class="tex-math">f(x)&lt;1/n</span> 在 <span class="tex-math">J_n</span> 上成立。</p>
<p>由嵌套非空紧区间的交非空，可取 <span class="tex-math">x_*\in\bigcap_{n\ge1}J_n</span>，得到 <span class="tex-math">f(x_*)\le0</span>，与题设矛盾。因此 <span class="tex-math">\int_a^b f(x)\,dx&gt;0</span>。若 <span class="tex-math">a=b</span>，教材约定 <span class="tex-math">\int_a^a f(x)\,dx=0</span>，此时不成立严格正的结论。</p>
<p>（2）结论不再成立。取 <span class="tex-math">x_0\in(a,b)</span>，定义 <span class="tex-math">f(x_0)=1</span>，并令其余点 <span class="tex-math">f(x)=0</span>。此函数非负且不恒为零。给定 <span class="tex-math">\varepsilon&gt;0</span>，在分割中把 <span class="tex-math">x_0</span> 放在一个长度小于 <span class="tex-math">\varepsilon</span> 的小区间内部，则下和为零，上和小于 <span class="tex-math">\varepsilon</span>。所以 <span class="tex-math">f</span> 黎曼可积且 <span class="tex-math">\int_a^b f(x)\,\mathrm dx=0</span>。</p>
</dd>
<dt><span>问题 5.</span></dt>
<dd>
<p>已知 <span class="tex-math">f(x)\in C^1[0,1]</span>，且 <span class="tex-math">f(0)=0</span>。证明： <span class="tex-math tex-display">\int_0^1f(x)\,\mathrm{d}x\le\frac23\left(\int_0^1(f'(x))^2\,\mathrm{d}x\right)^{\frac12}.</span></p>
<p><strong>【解答】</strong> 分部积分给出 <span class="tex-math">\int_0^1 f(x)\,dx=\int_0^1(1-x)f'(x)\,dx</span>。由 Cauchy–Schwarz 不等式， <span class="tex-math tex-display">\int_0^1 f(x)\,dx\le\left(\int_0^1(1-x)^2\,dx\right)^{1/2}\|f'\|_2
=\frac1{\sqrt3}\|f'\|_2\le\frac23\|f'\|_2,</span> 其中 <span class="tex-math">\|f'\|_2=\left(\int_0^1(f'(x))^2\,\mathrm{d}x\right)^{1/2}</span>。因为 <span class="tex-math">1/\sqrt3&lt;2/3</span>，题设不等式等号当且仅当 <span class="tex-math">f\equiv0</span>。加强后的常数 <span class="tex-math">1/\sqrt3</span> 可由 <span class="tex-math">f(x)=x-x^2/2</span> 达到。</p>
</dd>
<dt><span>问题 6.</span></dt>
<dd>
<p>已知 <span class="tex-math">f(x)</span> 在任意有限区间上可积，且 <span class="tex-math">\displaystyle\lim_{x\to+\infty}f(x)=l</span>。证明： <span class="tex-math tex-display">\lim_{x\to+\infty}\frac{\int_0^xf(x)\,\mathrm{d}x}x=l.</span></p>
<p><strong>【解答】</strong> 任给 <span class="tex-math">\varepsilon&gt;0</span>，取 <span class="tex-math">X&gt;0</span>，使 <span class="tex-math">t\ge X</span> 时 <span class="tex-math">|f(t)-l|&lt;\varepsilon</span>。局部可积性保证 <span class="tex-math">C_X=\left|\int_0^X(f(t)-l)\,\mathrm dt\right|&lt;\infty</span>。当 <span class="tex-math">x&gt;X</span>， <span class="tex-math tex-display">\left|\frac1x\int_0^xf(t)\,\mathrm dt-l\right|
\le\frac{C_X}{x}+\frac1x\int_X^x|f(t)-l|\,\mathrm dt
\le\frac{C_X}{x}+\varepsilon.</span> 先令 <span class="tex-math">x\to\infty</span>，再令 <span class="tex-math">\varepsilon\downarrow0</span>，即得极限为 <span class="tex-math">l</span>。</p>
</dd>
<dt><span>问题 7.</span></dt>
<dd>
<p>已知 <span class="tex-math">f(x)\in C^3(-\infty,+\infty)</span>，且 <span class="tex-math">|f(x)|</span>，<span class="tex-math">|f'''(x)|</span> 在 <span class="tex-math">\mathbb R</span> 上均有界。证明：<span class="tex-math">|f'(x)|</span>，<span class="tex-math">|f''(x)|</span> 在 <span class="tex-math">\mathbb R</span> 上有界。记 <span class="tex-math">M_i=\sup\limits_{x\in\mathbb R}f^{(i)}(x)</span>（<span class="tex-math">i=0,1,2,3</span>）（原文如此）。证明： <span class="tex-math tex-display">M_1\le\frac12(9M_0^2M_3)^{\frac13}.</span></p>
<p><strong>【解答】</strong> （1）已知 <span class="tex-math">f\in C^3(\mathbb{R})</span>、<span class="tex-math">M_0=\sup_{\mathbb{R}}|f|</span> 与 <span class="tex-math">M_3=\sup_{\mathbb{R}}|f'''|</span> 有限，证明 <span class="tex-math">f',f''</span> 均有界。</p>
<p>对任意 <span class="tex-math">x\in\mathbb{R}</span>、<span class="tex-math">h&gt;0</span>，在 <span class="tex-math">x</span> 对 <span class="tex-math">f(x\pm h)</span> 作二阶 Taylor 展开，两个余项的绝对值均不超过 <span class="tex-math">M_3h^3/6</span>。相减并取绝对值，得到 <span class="tex-math">2h|f'(x)|\le2M_0+M_3h^3/3</span>。相加并移去 <span class="tex-math">2f(x)</span>，得到 <span class="tex-math tex-display">h^2|f''(x)|\le |f(x+h)+f(x-h)-2f(x)|+\frac{M_3h^3}{3}
\le 4M_0+\frac{M_3h^3}{3}.</span> 取 <span class="tex-math">h=1</span>，即得对所有 <span class="tex-math">x</span> 成立的界 <span class="tex-math">|f'(x)|\le M_0+M_3/6</span>、<span class="tex-math">|f''(x)|\le4M_0+M_3/3</span>。零参数情形也包含在上述估计中。</p>
<p>（2）对任意 <span class="tex-math">x\in\mathbb R,\ h&gt;0</span>，Taylor 公式相减得 <span class="tex-math tex-display">f(x+h)-f(x-h)=2hf'(x)+\frac{h^3}{6}
\bigl(f'''(\xi_+)+f'''(\xi_-)\bigr),</span> 其中 <span class="tex-math">\xi_+\in(x,x+h)</span>，<span class="tex-math">\xi_-\in(x-h,x)</span>。所以 <span class="tex-math tex-display">|f'(x)|\le\frac{M_0}{h}+\frac{M_3h^2}{6}.</span> 若 <span class="tex-math">M_0=0</span>，则 <span class="tex-math">f\equiv0</span>；若 <span class="tex-math">M_3=0</span>，则 <span class="tex-math">f</span> 是有界的至多二次多项式，必为常数，二者均有 <span class="tex-math">M_1=0</span>。否则取 <span class="tex-math">h=(3M_0/M_3)^{1/3}</span>，得到 <span class="tex-math tex-display">|f'(x)|\le\tfrac12(9M_0^2M_3)^{1/3}.</span> 对 <span class="tex-math">x</span> 取上确界，即 <span class="tex-math tex-display">\boxed{M_1\le\tfrac12(9M_0^2M_3)^{1/3}}.</span></p>
</dd>
</dl>
</div>
