---
title: "2025 年秋季学期数学分析 B1 期中试卷及参考解答"
---

# 2025 年秋季学期数学分析 B1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2025-fall-midterm) / [答案](/math/mathematical-analysis-b1/2025-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2025-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（96 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2025-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2025-fall-midterm/2025-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2025-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（每小题 6 分，共 48 分）计算下列各题。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>用极限定义计算 <span class="tex-math">\displaystyle\lim_{x\to1}x^2</span>。</p>
<p><strong>【解答】</strong> 证明：<span class="tex-math">\forall\varepsilon&gt;0</span>，取 <span class="tex-math">\delta=\min\{1,\frac13\varepsilon\}</span>，则当 <span class="tex-math">0&lt;|x-1|&lt;\delta</span> 时，<span class="tex-math">|x^2-1|=|x-1|\cdot|x+1|&lt;3\delta\le\varepsilon</span>。故 <span class="tex-math">\displaystyle\lim_{x\to1}x^2=1</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\displaystyle\lim_{n\to\infty}\left(1+\frac2n+\frac3{n^2}\right)^n</span>。</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math">\displaystyle=e^{\lim\limits_{n\to\infty}n\ln\left(1+\frac2n+\frac3{n^2}\right)}=e^{\lim\limits_{n\to\infty}n\left(\frac2n+\frac3{n^2}\right)}=e^2</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}(2^n+3^n+5^n)^{\frac1n}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">(5^n)^{\frac1n}&lt;(2^n+3^n+5^n)^{\frac1n}&lt;(3\cdot5^n)^{\frac1n}\Rightarrow\displaystyle\lim_{n\to\infty}(2^n+3^n+5^n)^{\frac1n}=5</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\left(\frac1{x^2}-\frac1{\sin^2x}\right)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\text{原式}=\lim_{x\to0}\frac{\sin^2x-x^2}{x^2\sin^2x}
=\lim_{x\to0}\frac{\bigl(x-\frac16x^3+o(x^3)\bigr)^2-x^2}{x^4}
=\lim_{x\to0}\frac{-\frac13x^4+o(x^4)}{x^4}=-\frac13.</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to1}\frac{x-x^x}{1-x+\ln x}</span>。</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math">\displaystyle=\lim_{x\to1}\frac{1-x^x(\ln x+1)}{-1+\frac1x}=\lim_{x\to1}\frac{x^x\cdot\frac1x+(\ln x+1)^2\cdot x^x}{\frac1{x^2}}=2</span>。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>求参数曲线 <span class="tex-math">\begin{cases}x=t^2\\y=2t^3\end{cases}</span> 上点 <span class="tex-math">(\frac14,\frac14)</span> 处切线的直角坐标方程。</p>
<p><strong>【解答】</strong> 点 <span class="tex-math">(\frac14,\frac14)</span> 对应参数 <span class="tex-math">t=\frac12</span>，切线斜率为 <span class="tex-math">\displaystyle\left.\frac{\mathrm dy}{\mathrm dx}\right|_{t=\frac12}=\left.\frac{(2t^3)'}{(t^2)'}\right|_{t=\frac12}=\left.3t\right|_{t=\frac12}=\frac32</span>。故切线方程为 <span class="tex-math">y=\frac32x-\frac18</span>。</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>求 <span class="tex-math">(x^2e^x)^{(20)}</span>。</p>
<p><strong>【解答】</strong> 原式 <span class="tex-math">=C_{20}^0x^2\cdot(e^x)^{(20)}+C_{20}^1(x^2)^{(1)}\cdot(e^x)^{(19)}+C_{20}^2(x^2)^{(2)}\cdot(e^x)^{(18)}=e^x(x^2+40x+380)</span>。</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p><span class="tex-math">f(x)=\begin{cases}\dfrac\pi2+\ln(1+\sin x),&amp;x\le0\\[4pt]2\arctan(e^x),&amp;x&gt;0\end{cases}</span>，求 <span class="tex-math">f'(x)</span>。</p>
<p><strong>【解答】</strong> 当 <span class="tex-math">x&lt;0</span> 时，<span class="tex-math">f'(x)=\dfrac{\cos x}{1+\sin x}</span>；当 <span class="tex-math">x&gt;0</span> 时，<span class="tex-math">f'(x)=\dfrac{2e^x}{1+e^{2x}}</span>；当 <span class="tex-math">x=0</span> 时， <span class="tex-math tex-display">f'_-(0)=\lim_{x\to0^-}\frac{f(x)-f(0)}{x-0}=\lim_{x\to0^-}\frac{\ln(1+\sin x)}{x}=1,</span> <span class="tex-math tex-display">f'_+(0)=\lim_{x\to0^+}\frac{f(x)-f(0)}{x-0}=\lim_{x\to0^+}\frac{2\arctan(e^x)-\frac\pi2}{x}=1,</span> 故 <span class="tex-math">f'(0)=1</span>。综上，<span class="tex-math">f'(x)=\begin{cases}\dfrac{\cos x}{1+\sin x},&amp;x\le0,\\[6pt]\dfrac{2e^x}{1+e^{2x}},&amp;x&gt;0.\end{cases}</span></p>
<p>注：解法不唯一；若计算思路正确结果错误，建议酌情给分。</p>
<p>【补充说明】按初等函数的自然实定义域求导，负半轴上 <span class="tex-math">\sin x=-1</span> 的点不属于原函数定义域；零点两侧差商一致。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（8 分）求 <span class="tex-math">f(x)=\sqrt[3]{\sin(x^3)}</span> 的带 Peano 余项的 7 阶 Maclaurin 公式，并求 <span class="tex-math">f^{(7)}(0)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">x\to0</span> 时，<span class="tex-math">\sin(x^3)=x^3-\frac{x^9}6+o(x^9)</span>， <span class="tex-math tex-display">f(x)=(x^3)^{\frac13}\cdot\left(1-\frac{x^6}6+o(x^6)\right)^{\frac13}=x\cdot\left(1-\frac{x^6}{18}+o(x^6)\right)=x-\frac{x^7}{18}+o(x^7).\tag*{（6 分）}</span> <span class="tex-math">f^{(7)}(0)=7!\cdot\left(-\frac1{18}\right)=-280</span>。（8分）</p>
<p>【补充说明】按实立方根展开。零点附近 <span class="tex-math">f(x)=x\,[\sin(x^3)/x^3]^{1/3}</span>，括号在零点作光滑补值 <span class="tex-math">1</span> 且保持为正，故此处确实光滑，高阶导数存在；不能仅凭一般函数的 Peano 展开倒推高阶可导性。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（8 分）设函数 <span class="tex-math">f(x)=\begin{cases}x^2\sin\frac1x,&amp;x&lt;0\\ax+b,&amp;x\ge0\end{cases}</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>确定 <span class="tex-math">a,b</span>，使得 <span class="tex-math">f(x)</span> 在 <span class="tex-math">\mathbb R</span> 上可导；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>当 <span class="tex-math">f(x)</span> 在 <span class="tex-math">\mathbb R</span> 上可导时，分析其导函数的连续性，如有间断点指明其类型。</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）由于 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x&gt;0</span> 和 <span class="tex-math">x&lt;0</span> 时均为初等函数，都是可导的，故只需讨论 <span class="tex-math">x=0</span> 处的可导性。由 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处连续得 <span class="tex-math">f(0)=b=\displaystyle\lim_{x\to0^-}f(x)=\lim_{x\to0^-}x^2\sin\frac1x=0</span>；（2分）</p>
<p>再由 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处可导知 <span class="tex-math">f'_+(0)=f'_-(0)</span>，即 <span class="tex-math tex-display">\lim_{x\to0^+}\frac{f(x)-f(0)}{x-0}=a=\lim_{x\to0^-}\frac{x^2\sin\frac1x-0}{x-0}=\lim_{x\to0^-}x\sin\frac1x=0.</span> 故当 <span class="tex-math">a=0,b=0</span> 时，<span class="tex-math">f(x)</span> 在 <span class="tex-math">\mathbb R</span> 上可导。（4分）</p>
<p>（2）由（1）知 <span class="tex-math">f'(0)=0</span>，故 <span class="tex-math">f'(x)=\begin{cases}2x\sin\frac1x-\cos\frac1x,&amp;x&lt;0\\0,&amp;x\ge0\end{cases}</span>。（6分）</p>
<p>由于 <span class="tex-math">\displaystyle\lim_{x\to0^-}f'(x)</span> 不存在，故 <span class="tex-math">x=0</span> 是 <span class="tex-math">f'(x)</span> 的第二类间断点，<span class="tex-math">f'(x)</span> 在其它点处连续。（8分）</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（10 分）已知函数 <span class="tex-math">f(x)=2x^3-3x^2</span> <span class="tex-math">\bigl(x\in[-2,2]\bigr)</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">f(x)</span> 的单调区间、凹凸区间；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">f(x)</span> 的最值。</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）<span class="tex-math">f'(x)=6x(x-1)</span>，故 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[-2,0]</span> 和 <span class="tex-math">[1,2]</span> 上单调递增，在 <span class="tex-math">[0,1]</span> 上单调递减。（3分）</p>
<p>又 <span class="tex-math">f''(x)=6(2x-1)</span>，故 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[-2,\frac12]</span> 上凹，在 <span class="tex-math">[\frac12,2]</span> 上凸。（6分）</p>
<p>（2）由（1）中分析知 <span class="tex-math">x=0</span> 为极大值点，<span class="tex-math">x=1</span> 为极小值点；最值在 <span class="tex-math">\{f(-2)=-28,f(0)=0,f(1)=-1,f(2)=4\}</span> 中取到，故函数最大值为 <span class="tex-math">4</span>，最小值为 <span class="tex-math">-28</span>。（10分）</p>
<p>【补充说明】<span class="tex-math">x&lt;\frac12</span> 时 <span class="tex-math">f''(x)&lt;0</span>，曲线向下弯；<span class="tex-math">x&gt;\frac12</span> 时 <span class="tex-math">f''(x)&gt;0</span>，曲线向上弯。拐点为 <span class="tex-math">(\frac12,-\frac12)</span>。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（8 分）函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[-1,1]</span> 上连续，<span class="tex-math">(-1,1)</span> 内可导，且 <span class="tex-math">f(-1)=f(1)</span>。证明：存在 <span class="tex-math">\xi\in(-1,1)</span> 使得 <span class="tex-math">\xi f(\xi)+f'(\xi)=0</span>。</p>
<p><strong>【解答】</strong> 证明：令 <span class="tex-math">F(x)=f(x)\cdot e^{\frac12x^2}</span>，则 <span class="tex-math">F(-1)=F(1)</span>。（4分）</p>
<p>由 Rolle 中值定理，存在 <span class="tex-math">\xi\in(-1,1)</span> 使得 <span class="tex-math">F'(\xi)=0</span>，代入即得 <span class="tex-math">\xi f(\xi)+f'(\xi)=0</span>。（8分）</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上连续，在 <span class="tex-math">(0,1)</span> 内可导，<span class="tex-math">f(0)=f(1)=0</span> 且 <span class="tex-math">f(x)</span> 不恒为 <span class="tex-math">0</span>。记 <span class="tex-math">M=\displaystyle\max_{0\le x\le1}|f(x)|</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：存在 <span class="tex-math">\xi\in(0,1)</span>，使得 <span class="tex-math">|f'(\xi)|\ge2M</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>进一步证明，存在 <span class="tex-math">\eta\in(0,1)</span>，使得 <span class="tex-math">|f'(\eta)|&gt;2M</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 证明：（1）由闭区间上连续函数最值定理知存在 <span class="tex-math">x_0\in[0,1]</span> 使得 <span class="tex-math">M=|f(x_0)|</span>，且由 <span class="tex-math">f(x)</span> 不恒为 <span class="tex-math">0</span> 知 <span class="tex-math">x_0\ne0,1</span>。由中值定理，存在 <span class="tex-math">\xi_1\in(0,x_0)</span> 和 <span class="tex-math">\xi_2\in(x_0,1)</span> 使得 <span class="tex-math tex-display">\begin{cases}M=\bigl|f(x_0)-f(0)\bigr|=\bigl|f'(\xi_1)\bigr|x_0\\[2pt]M=\bigl|f(x_0)-f(1)\bigr|=\bigl|f'(\xi_2)\bigr|(1-x_0)\end{cases}.\tag*{（3 分）}</span> 于是 <span class="tex-math">|f'(\xi_1)|=\frac M{x_0}</span>，<span class="tex-math">|f'(\xi_2)|=\frac M{1-x_0}</span>。由 <span class="tex-math">\displaystyle\max_{0\le x_0\le1}\left\{\frac1{x_0},\frac1{1-x_0}\right\}\ge2</span> 知，<span class="tex-math">|f'(\xi_1)|</span> 或 <span class="tex-math">|f'(\xi_2)|</span> 有一个 <span class="tex-math">\ge2M</span>。（5分）</p>
<p>（2）反证。设 <span class="tex-math">|f'(x)|\le2M</span>，<span class="tex-math">\forall x\in(0,1)</span>。则由（1）中结论知 <span class="tex-math">\displaystyle\max_{0\le x_0\le1}\left\{\frac1{x_0},\frac1{1-x_0}\right\}\le2</span>，只能是 <span class="tex-math">x_0=\frac12</span>，即 <span class="tex-math">M=|f(\frac12)|</span>。对任意 <span class="tex-math">x\in(0,1)</span>， <span class="tex-math tex-display">\begin{cases}|f(x)|=|f(x)-f(0)|=\bigl|f'(\eta_1)\bigr|x\le2Mx\quad\bigl(x\in(0,\frac12]\bigr),\\[2pt]|f(x)|=|f(x)-f(1)|=\bigl|f'(\eta_2)\bigr|(1-x)\le2M(1-x)\quad\bigl(x\in(\frac12,1)\bigr).\end{cases}</span> 即 <span class="tex-math tex-display">|f(x)|\le g(x)=\begin{cases}2Mx,&amp;x\in[0,\frac12]\\[2pt]2M(1-x),&amp;x\in(\frac12,1]\end{cases}\tag*{（8 分）}</span> 注意到等号不能恒成立，否则由 <span class="tex-math">f(x)</span> 连续知，<span class="tex-math">f(x)\equiv g(x)</span> 或 <span class="tex-math">f(x)\equiv-g(x)</span>，则 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=\frac12</span> 处不可导。不妨设 <span class="tex-math">c\in(0,\frac12)</span> 使得 <span class="tex-math">|f(c)|&lt;g(c)=2Mc</span>，则 <span class="tex-math tex-display">\left|\frac{f(\frac12)-f(c)}{\frac12-c}\right|=\bigl|f'(\xi)\bigr|&gt;\frac{M-2Mc}{\frac12-c}=2M.</span> 矛盾。（10分）</p>
<p>【补充说明】最大模点在内部，先对固定的该点取两个倒数的最大值。反证中的折线函数在内部为正，故若绝对值恒等于该折线，连续性迫使原函数保持固定符号，从而在中心不可导；由此确有严格小于折线的点（由 <span class="tex-math">x\mapsto1-x</span> 的对称性，可设该点在 <span class="tex-math">(0,\frac12)</span> 内），再由中值定理得所需矛盾。</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,+\infty)</span> 上 2 阶可导，<span class="tex-math">\displaystyle\lim_{x\to+\infty}f(x)</span> 和 <span class="tex-math">\displaystyle\lim_{x\to+\infty}f''(x)</span> 存在且有限。证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to+\infty}f''(x)=0</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to+\infty}f'(x)=0</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 证明：（1）设 <span class="tex-math">\displaystyle\lim_{x\to+\infty}f''(x)=A</span>。若 <span class="tex-math">A&gt;0</span>，对 <span class="tex-math">\varepsilon=\dfrac A2</span>，<span class="tex-math">\exists M&gt;0</span>，s.t. <span class="tex-math">x&gt;M</span> 时 <span class="tex-math">\dfrac A2&lt;f''(x)&lt;\dfrac{3A}2</span>。可得 <span class="tex-math">f(x)&gt;\dfrac A4x^2+g(x)</span>（<span class="tex-math">x&gt;M</span>），其中 <span class="tex-math">g(x)</span> 为 1 次多项式（这里可由函数单调性证明，用积分也可以）。这与 <span class="tex-math">\displaystyle\lim_{x\to+\infty}f(x)</span> 存在矛盾。同理可证，<span class="tex-math">A&lt;0</span> 也不成立。故 <span class="tex-math">A=\displaystyle\lim_{x\to+\infty}f''(x)=0</span>。（4分）</p>
<p>（2）对任意 <span class="tex-math">x,h&gt;0</span>，有 Taylor 展开 <span class="tex-math tex-display">f(x+h)=f(x)+f'(x)h+\frac{f''(\xi)}2h^2.</span> 分别取 <span class="tex-math">h=1</span> 和 <span class="tex-math">h=2</span> 可得 <span class="tex-math tex-display">\begin{cases}f(x+1)=f(x)+f'(x)+\frac12f''(\xi_1(x)),\\[2pt]f(x+2)=f(x)+2f'(x)+2f''(\xi_2(x)).\end{cases}\tag*{（6 分）}</span> 两式相减可得： <span class="tex-math tex-display">f'(x)=f(x+2)-f(x+1)-2f''(\xi_2(x))+\frac12f''(\xi_1(x)).</span> 令 <span class="tex-math">x\to+\infty</span>，注意到此时 <span class="tex-math">\xi_i(x)\to+\infty</span> <span class="tex-math">(i=1,2)</span>，得 <span class="tex-math tex-display">\lim_{x\to+\infty}f'(x)=\lim_{x\to+\infty}f(x+2)-\lim_{x\to+\infty}f(x+1)-2\cdot0+0=0.\tag*{（8 分）}</span></p>
<p>【补充说明】（1）中的单调性证明可以在现有假设下严格完成：若 <span class="tex-math">f''&gt;A/2&gt;0</span> 最终成立，令 <span class="tex-math">H(x)=f(x)-Ax^2/4</span>，则 <span class="tex-math">H'</span> 严格递增，固定充分大的 <span class="tex-math">X</span> 后得到 <span class="tex-math">H(x)&gt;H(X)+H'(X)(x-X)</span>，与 <span class="tex-math">f</span> 的有限极限矛盾；负的二阶导极限同理。该路线不需要额外假设 <span class="tex-math">f''</span> 连续。若采用原文提及的积分路线，应另确认所用积分基本定理的适用条件。</p>
</dd>
</dl>
</div>
