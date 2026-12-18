---
title: "2025 年秋季学期数学分析 A1 期末试卷（回忆版）及参考解答"
---

# 2025 年秋季学期数学分析 A1 期末试卷（回忆版）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2025-fall-final) / [答案](/math/mathematical-analysis-a1/2025-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2025-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（85 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2025-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2025-fall-final/2025-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2025-fall-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>计算下列各题：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)</span> 为 <span class="tex-math">2n</span> 次多项式，求 <span class="tex-math">\int f(x)\sin x\,\mathrm{d}x</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算 <span class="tex-math">I=\displaystyle\int_0^{\pi/2}\frac{\tan^3x}{1+\tan^3x}\,\mathrm{d}x</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>计算 <span class="tex-math">J=\displaystyle\int_0^{+\infty}\frac{1+x^2}{1+x^4}\,\mathrm{d}x</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>圆周 <span class="tex-math">(x-2)^2+y^2=1</span> 绕 <span class="tex-math">y</span> 轴旋转一周，求旋转曲面表面积。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 反复分部积分并用 <span class="tex-math">f^{(k)}\equiv0</span>（<span class="tex-math">k&gt;2n</span>），得 <span class="tex-math tex-display">\int f(x)\sin x\,\mathrm{d}x=\sin x\sum_{j=0}^{n-1}(-1)^jf^{(2j+1)}(x)-\cos x\sum_{j=0}^n(-1)^jf^{(2j)}(x)+C.</span></p>
<p>(2) 令 <span class="tex-math">t=\pi/2-x</span>，则 <span class="tex-math">\tan x=\cot t=1/\tan t</span>，从而 <span class="tex-math tex-display">I=\int_0^{\pi/2}\frac1{1+\tan^3x}\,\mathrm{d}x,\quad 2I=\int_0^{\pi/2}1\,\mathrm{d}x=\frac\pi2,\quad I=\frac\pi4.</span></p>
<p>(3) 因 <span class="tex-math">1+x^4=(x^2+\sqrt2x+1)(x^2-\sqrt2x+1)</span>，且 <span class="tex-math tex-display">\frac{1+x^2}{1+x^4}=\frac12\left(\frac1{x^2+\sqrt2x+1}+\frac1{x^2-\sqrt2x+1}\right),</span> 并配方 <span class="tex-math">x^2\pm\sqrt2x+1=(x\pm1/\sqrt2)^2+1/2</span>，故 <span class="tex-math tex-display">J=\frac{\sqrt2}2\left[\arctan\!\left(\sqrt2\left(x+\frac1{\sqrt2}\right)\right)+\arctan\!\left(\sqrt2\left(x-\frac1{\sqrt2}\right)\right)\right]_0^{+\infty}=\frac\pi{\sqrt2}.</span></p>
<p>(4) 参数化 <span class="tex-math">x=2+\cos t</span>，<span class="tex-math">y=\sin t</span>（<span class="tex-math">0\le t\le2\pi</span>），则 <span class="tex-math">\,\mathrm{d}s=\sqrt{(-\sin t)^2+(\cos t)^2}\,\mathrm{d}t=\,\mathrm{d}t</span>，绕 <span class="tex-math">y</span> 轴旋转面积 <span class="tex-math tex-display">S=\int_0^{2\pi}2\pi x\,\mathrm{d}s=\int_0^{2\pi}2\pi(2+\cos t)\,\mathrm{d}t=8\pi^2.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知 <span class="tex-math">f\in C^\infty(-1,1)</span> 且对任意 <span class="tex-math">x\in(-1,1)</span>，<span class="tex-math">|f^{(n)}(x)|\le n!|x|</span>（<span class="tex-math">n=0,1,2,\ldots</span>），证明 <span class="tex-math">f\equiv0</span>。</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">n=0</span> 得 <span class="tex-math">f(0)=0</span>，且对 <span class="tex-math">n\ge1</span> 有 <span class="tex-math">f^{(n)}(0)=0</span>。对固定 <span class="tex-math">x\in(-1,1)</span> 作 <span class="tex-math">0</span> 处泰勒展开并用拉格朗日余项： <span class="tex-math tex-display">f(x)=\sum_{k=0}^n\frac{f^{(k)}(0)}{k!}x^k+R_n(x)=R_n(x),\qquad R_n(x)=\frac{f^{(n+1)}(\xi)}{(n+1)!}x^{n+1},</span> 其中 <span class="tex-math">\xi</span> 介于 <span class="tex-math">0</span> 与 <span class="tex-math">x</span> 之间。由条件 <span class="tex-math tex-display">|R_n(x)|\le\frac{(n+1)!|\xi|}{(n+1)!}|x|^{n+1}\le|x|^{n+2}\xrightarrow{n\to\infty}0,</span> 故 <span class="tex-math">f(x)=0</span>，任意 <span class="tex-math">x\in(-1,1)</span> 成立。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知 <span class="tex-math">f\in C^1[0,2]</span>，<span class="tex-math">f(0)=f(2)=1</span>，且 <span class="tex-math">|f'(x)|\le1</span>，证明 <span class="tex-math">1\le\int_0^2f(x)\,\mathrm{d}x\le3</span>。</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">|f'|\le1</span> 得对任意 <span class="tex-math">x\in[0,2]</span>， <span class="tex-math tex-display">\begin{gather*}
f(x)\ge f(0)-\int_0^x|f'|\ge1-x,\\
f(x)\ge f(2)-\int_x^2|f'|\ge1-(2-x)=x-1.
\end{gather*}</span> 故 <span class="tex-math">f(x)\ge\max(1-x,x-1)=|x-1|</span>，从而 <span class="tex-math">\int_0^2f\ge\int_0^2|x-1|\,\mathrm{d}x=1</span>。同理 <span class="tex-math tex-display">f(x)\le1+x,\quad f(x)\le1+(2-x)=3-x\quad\Rightarrow\quad f(x)\le\min(1+x,3-x)=2-|x-1|,</span> 故 <span class="tex-math">\int_0^2f\le\int_0^2(2-|x-1|)\,\mathrm{d}x=3</span>。</p>
<p>注（版本差异）：手写回忆版只列 <span class="tex-math">f(0)=f(2)=1</span>、<span class="tex-math">|f'(x)|\le1</span>，没有 <span class="tex-math">C^1[0,2]</span> 的明确条件。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">f</span> 在 <span class="tex-math">[A,B]</span> 上可积，<span class="tex-math">(a,b)\subset(A,B)</span>， <span class="tex-math tex-display">F(h)=\int_a^b(f(x+h)-f(x))\,\mathrm{d}x.</span> （1）求 <span class="tex-math">\lim\limits_{h\to0}F(h)</span>；（2）若 <span class="tex-math">f</span> 在 <span class="tex-math">[A,B]</span> 上连续，求 <span class="tex-math">F'(0)</span>。</p>
<p><strong>【解答】</strong> 以下先设 <span class="tex-math">A&lt;a&lt;b&lt;B</span>；各端点相等时的结论见下方注。</p>
<p>（1）变元代换得 <span class="tex-math tex-display">F(h)=\int_b^{b+h}f(t)\,\mathrm{d}t-\int_a^{a+h}f(t)\,\mathrm{d}t.</span> 因 <span class="tex-math">f</span> 在闭区间上可积从而有界：<span class="tex-math">|f|\le M</span>，故 <span class="tex-math">|F(h)|\le2M|h|\to0</span>，即 <span class="tex-math">\lim_{h\to0}F(h)=0</span>。</p>
<p>（2）由上式 <span class="tex-math tex-display">\frac{F(h)}h=\frac1h\int_b^{b+h}f(t)\,\mathrm{d}t-\frac1h\int_a^{a+h}f(t)\,\mathrm{d}t.</span> 由积分第一中值定理，存在 <span class="tex-math">\xi_h\in[\min(b,b+h),\max(b,b+h)]</span>、<span class="tex-math">\eta_h\in[\min(a,a+h),\max(a,a+h)]</span> 使右端等于 <span class="tex-math">f(\xi_h)-f(\eta_h)</span>；令 <span class="tex-math">h\to0</span> 并用连续性得 <span class="tex-math">F'(0)=f(b)-f(a)</span>。</p>
<p>注（版本差异）：手写回忆版写 <span class="tex-math">(a,b)\subset[A,B]</span>；排版版写 <span class="tex-math">(a,b)\subset(A,B)</span>。两版均未直接写 <span class="tex-math">A&lt;a&lt;b&lt;B</span>。两版中的 <span class="tex-math">F</span> 自然定义在 <span class="tex-math">A-a\le h\le B-b</span>。只要非零可用的 <span class="tex-math">h</span> 趋于零，换元得到 <span class="tex-math tex-display">F(h)=\int_b^{b+h}f(t)\,\mathrm dt-\int_a^{a+h}f(t)\,\mathrm dt ,</span> 故 <span class="tex-math">|F(h)|\le2\sup|f|\,|h|\to0</span>。若 <span class="tex-math">f</span> 连续，两段积分除以 <span class="tex-math">h</span> 分别趋于 <span class="tex-math">f(b)</span> 和 <span class="tex-math">f(a)</span>。<span class="tex-math">A&lt;a&lt;b&lt;B</span> 时为通常双侧极限及导数；只有 <span class="tex-math">a=A</span> 时取右侧，只有 <span class="tex-math">b=B</span> 时取左侧；两端同时重合时，零是孤立定义点，题问极限及导数无定义。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">f</span> 为非常值连续周期函数（周期 <span class="tex-math">T&gt;0</span>），<span class="tex-math">F'=f</span>，令 <span class="tex-math">c=\dfrac1T\int_0^Tf(t)\,\mathrm{d}t</span>，证明 <span class="tex-math">F(x)-cx</span> 以 <span class="tex-math">T</span> 为周期。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">g(x)=F(x)-cx</span>，则 <span class="tex-math tex-display">\begin{align*}
g(x+T)-g(x)&amp;=F(x+T)-F(x)-cT\\
&amp;=\int_x^{x+T}f(t)\,\mathrm{d}t-\int_0^Tf(t)\,\mathrm{d}t=0,
\end{align*}</span> 其中用到 <span class="tex-math">f</span> 的周期性使 <span class="tex-math">\int_x^{x+T}f=\int_0^Tf</span>。</p>
<p>注（版本差异）：手写回忆版只说“<span class="tex-math">f(x)</span> 以 <span class="tex-math">T</span> 为周期，有原函数 <span class="tex-math">F(x)</span>”，证明存在以 <span class="tex-math">T</span> 为周期的 <span class="tex-math">g(x)</span>，使 <span class="tex-math tex-display">F(x)=\left(\frac1T\int_0^Tf(x)\,\mathrm{d}x\right)x+g(x).</span> 手写版未注明 <span class="tex-math">f</span> 连续、非常值或 <span class="tex-math">T&gt;0</span>，积分内外同用 <span class="tex-math">x</span>。对手写版，只要求 <span class="tex-math">F'=f</span> 且 <span class="tex-math">f</span> 以 <span class="tex-math">T&gt;0</span> 为周期。由 <span class="tex-math">(F(x+T)-F(x))'=0</span>，增量恒为 <span class="tex-math">F(T)-F(0)</span>，故令 <span class="tex-math">c=(F(T)-F(0))/T</span> 便有 <span class="tex-math">F(x)-cx</span> 为周期函数。如果 <span class="tex-math">f</span> 在一周期黎曼可积，Newton–Leibniz 公式给出原写的积分系数。仅有原函数不保证可积，例如在零点附近令 <span class="tex-math">F(x)=x^2\sin(x^{-2})</span> 且 <span class="tex-math">F(0)=0</span>，乘上在零点为一、支撑于一个周期内部的光滑截断，再作周期延拓，所得导数周期而无界。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设 <span class="tex-math">f:\mathbb R\to\mathbb R</span> 且当 <span class="tex-math">x&gt;0</span> 时 <span class="tex-math">f(x)\ge\dfrac1x</span>，证明 <span class="tex-math">f</span> 在 <span class="tex-math">\mathbb R</span> 上无原函数。</p>
<p><strong>【解答】</strong> 反证。若存在 <span class="tex-math">F</span> 使 <span class="tex-math">F'=f</span> 于 <span class="tex-math">\mathbb R</span>，令 <span class="tex-math">G(x)=F(x)-\ln x</span>（<span class="tex-math">x&gt;0</span>），则 <span class="tex-math">G</span> 在 <span class="tex-math">(0,+\infty)</span> 上可导，且 <span class="tex-math tex-display">G'(x)=F'(x)-\frac1x=f(x)-\frac1x\ge0\quad(x&gt;0),</span> 故 <span class="tex-math">G</span> 在 <span class="tex-math">(0,+\infty)</span> 上单调不减。于是对 <span class="tex-math">0&lt;a\le1</span> 有 <span class="tex-math">G(a)\le G(1)</span>，即 <span class="tex-math tex-display">F(a)-\ln a\le F(1)-\ln1=F(1),</span> 从而 <span class="tex-math">F(a)\le F(1)+\ln a\xrightarrow{a\to0^+}-\infty</span>。 故 <span class="tex-math">F</span> 在 <span class="tex-math">0</span> 的右邻域内无下界，与 <span class="tex-math">F</span> 在 <span class="tex-math">0</span> 处连续（更不用说可导）矛盾。故 <span class="tex-math">f</span> 在 <span class="tex-math">\mathbb R</span> 上无原函数。</p>
<p>注（版本差异）：手写回忆版明确写 <span class="tex-math">f\in C(-\infty,+\infty)</span>，同时 <span class="tex-math">x&gt;0</span> 时 <span class="tex-math">f(x)\ge1/x</span>，要求证无原函数；所附解答题干删除了连续条件，只写 <span class="tex-math">f:\mathbb R\to\mathbb R</span>。这是实质条件差异。对排版版，上述解答证明不存在全轴原函数；手写版还要求 <span class="tex-math">f</span> 在全实轴连续，与 <span class="tex-math">f(x)\ge1/x</span>（<span class="tex-math">x&gt;0</span>）在零点附近矛盾，没有满足全部前提的函数。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设 <span class="tex-math">a&gt;0</span>，<span class="tex-math">f:\mathbb R\to\mathbb R</span> 连续且在 <span class="tex-math">\mathbb R</span> 上有下界，且存在 <span class="tex-math">C</span> 使 <span class="tex-math tex-display">f(x)+a\int_{x-1}^xf(t)\,\mathrm{d}t=C\qquad(\forall x\in\mathbb R),</span> 证明 <span class="tex-math">f</span> 为常值。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">m=\inf_{\mathbb R}f\in\mathbb R</span>，<span class="tex-math">g(x)=f(x)-m\ge0</span> 且 <span class="tex-math">\inf_{\mathbb R}g=0</span>。代入得 <span class="tex-math tex-display">g(x)+a\int_{x-1}^xg(t)\,\mathrm{d}t=C-m(1+a)=:A\quad(\forall x),\quad\Rightarrow A\ge0.\tag{*}</span> 设 <span class="tex-math">I(x)=\int_{x-1}^xg(t)\,\mathrm{d}t</span>，则 <span class="tex-math">I'(x)=g(x)-g(x-1)</span>，由（*）有 <span class="tex-math">g=A-aI\in C^1</span>，对（*）求导得 <span class="tex-math tex-display">g'(x)+a(g(x)-g(x-1))=0.</span> 令 <span class="tex-math">h(x)=e^{ax}g(x)</span>，则 <span class="tex-math tex-display">h'(x)=e^{ax}(ag(x)+g'(x))=ae^{ax}g(x-1)\ge0,</span> 故 <span class="tex-math">h</span> 单调不减，从而对 <span class="tex-math">t\in[x-1,x]</span> 有 <span class="tex-math">e^{at}g(t)\le e^{ax}g(x)</span>。于是由（*）估计 <span class="tex-math tex-display">\begin{align*}
A&amp;=g(x)+a\int_{x-1}^xe^{at}g(t)e^{-at}\,\mathrm{d}t\\
&amp;\le g(x)+ae^{ax}g(x)\int_{x-1}^xe^{-at}\,\mathrm{d}t=e^ag(x),
\end{align*}</span> 即 <span class="tex-math">g(x)\ge Ae^{-a}</span>。取下确界并用 <span class="tex-math">\inf_{\mathbb R}g=0</span> 得 <span class="tex-math">0\ge Ae^{-a}</span>，故 <span class="tex-math">A\le0</span>，结合 <span class="tex-math">A\ge0</span> 得 <span class="tex-math">A=0</span>。再由（*）与 <span class="tex-math">g\ge0</span> 知 <span class="tex-math">g\equiv0</span>，即 <span class="tex-math">f\equiv m</span> 为常值。</p>
</dd>
</dl>
</div>
