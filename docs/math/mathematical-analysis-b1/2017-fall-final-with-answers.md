---
title: "2017 年秋季学期数学分析 B1 期末试卷及参考解答"
---

# 2017 年秋季学期数学分析 B1 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2017-fall-final) / [答案](/math/mathematical-analysis-b1/2017-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2017-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（100 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2017-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2017-fall-final/2017-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2017-fall-final.pdf) · [🗂️ 原合集（第 27-28 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-sxl-handwritten-solutions.pdf) · [🗂️ 原合集（第 6 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/mathematical-analysis-b1-final-hard-problems-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（本题 10 分）设 <span class="tex-math">a_0,a_1,\cdots,a_n</span> 是 <span class="tex-math">n+1</span> 个实数，<span class="tex-math">x_0\in\mathbb R</span>，求 <span class="tex-math">n</span> 次多项式 <span class="tex-math">P_n(x)</span> 满足 <span class="tex-math tex-display">P_n^{(k)}(x_0)=a_k,\qquad k=0,1,\cdots,n.</span></p>
<p><strong>【解答】</strong> 由 Taylor 展开，有 <span class="tex-math tex-display">P_n(x)=\sum_{k=0}^n\frac{P_n^{(k)}(x_0)}{k!}(x-x_0)^k=\sum_{k=0}^n\frac{a_k}{k!}(x-x_0)^k.</span></p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（本题 24 分，每小题 6 分）求积分和不定积分</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>计算 <span class="tex-math">\displaystyle\int\frac1{\sin x}\,dx</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\int\frac1{\sin x}\,dx
&amp;=\int\frac{\sin^2\frac x2+\cos^2\frac x2}{2\sin\frac x2\cos\frac x2}\,dx
=\frac12\int\left(\frac{\sin\frac x2}{\cos\frac x2}+\frac{\cos\frac x2}{\sin\frac x2}\right)dx\\
&amp;=-\ln\left|\cos\frac x2\right|+\ln\left|\sin\frac x2\right|+C.
\end{align*}</span> <strong>注：</strong>若遗漏 <span class="tex-math">C</span>，则扣 1 分。</p>
<p><strong>手写解答（孙旭磊）：</strong> <span class="tex-math tex-display">\int\frac{dx}{2\sin\frac x2\cos\frac x2}
=\int\frac{\sec^2\frac x2}{2\tan\frac x2}\,dx
=\int\frac{d\tan\frac x2}{\tan\frac x2}=\ln\left|\tan\frac x2\right|+C.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算 <span class="tex-math">\displaystyle\int e^{\sqrt[3]x}\,dx</span>；</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">t=\sqrt[3]x</span>，<span class="tex-math">x=t^3</span>，<span class="tex-math">dx=3t^2\,dt</span>， <span class="tex-math tex-display">\begin{align*}
\int e^{\sqrt[3]x}\,dx
&amp;=\int e^t3t^2\,dt=3t^2e^t-6\int e^tt\,dt\\
&amp;=3t^2e^t-6te^t+6e^t+C\\
&amp;=3\sqrt[3]{x^2}e^{\sqrt[3]x}-6\sqrt[3]x\,e^{\sqrt[3]x}+6e^{\sqrt[3]x}+C.
\end{align*}</span> <strong>注：</strong>若遗漏 <span class="tex-math">C</span>，则扣 1 分。</p>
<p><strong>手写解答（孙旭磊）：</strong> <span class="tex-math tex-display">\begin{align*}
\int e^t\,d(t^3)&amp;=3\int t^2\,de^t
=3\left(t^2e^t-\int e^t\,d(t^2)\right)
=3\left(t^2e^t-2\int t\,de^t\right)\\
&amp;=3\left(t^2e^t-2te^t+2\int e^t\,dt\right)
=3(t^2e^t-2te^t+2e^t)+C\\
&amp;=3\left(x^{\frac23}e^{\sqrt[3]x}-2\sqrt[3]x\,e^{\sqrt[3]x}+2e^{\sqrt[3]x}\right)+C.
\end{align*}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>计算 <span class="tex-math">\displaystyle\int_0^1\frac{x^2\arctan x}{1+x^2}\,dx</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\int_0^1\frac{x^2\arctan x}{1+x^2}\,dx
&amp;=\int_0^1\left(\arctan x-\frac{\arctan x}{1+x^2}\right)dx
=\int_0^1\arctan x\,dx-\int_0^1\frac{\arctan x}{1+x^2}\,dx\\
&amp;=\left.x\arctan x\right|_0^1-\int_0^1\frac{x}{1+x^2}\,dx
-\left.\frac12(\arctan x)^2\right|_0^1\\
&amp;=\frac\pi4-\left.\frac12\ln(1+x^2)\right|_0^1-\frac{\pi^2}{32}
=\frac\pi4-\frac12\ln2-\frac{\pi^2}{32}.
\end{align*}</span> （手写解答将第二项写为 <span class="tex-math">\int_0^1\arctan x\,d(\arctan x)</span>，结果相同。）</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>计算 <span class="tex-math">\displaystyle I=\int_{-\frac\pi2}^{\frac\pi2}\frac{\sin^2x}{1+e^x}\,dx</span>。</p>
<p><strong>【解答】</strong> 作变换 <span class="tex-math">x=-t</span>， <span class="tex-math tex-display">\begin{align*}
I&amp;=\int_{-\frac\pi2}^{\frac\pi2}\frac{\sin^2x}{1+e^x}\,dx
=-\int_{\frac\pi2}^{-\frac\pi2}\frac{\sin^2t}{1+e^{-t}}\,dt
=\int_{-\frac\pi2}^{\frac\pi2}\frac{e^x\sin^2x}{1+e^x}\,dx\\
&amp;=\int_{-\frac\pi2}^{\frac\pi2}\sin^2x\,dx-
\int_{-\frac\pi2}^{\frac\pi2}\frac{\sin^2x}{1+e^x}\,dx.
\end{align*}</span> 所以 <span class="tex-math tex-display">I=\frac12\int_{-\frac\pi2}^{\frac\pi2}\sin^2x\,dx
=\int_0^{\frac\pi2}\sin^2x\,dx
=\int_0^{\frac\pi2}\frac{1-\cos2x}2\,dx=\frac\pi4.</span></p>
<p><strong>手写解答（孙旭磊）：</strong> <span class="tex-math tex-display">\begin{align*}
I&amp;=\int_{-\frac\pi2}^0\frac{\sin^2x}{1+e^x}\,dx+\int_0^{\frac\pi2}\frac{\sin^2x}{1+e^x}\,dx
=\int_0^{\frac\pi2}\sin^2x\left(\frac1{1+e^{-x}}+\frac1{1+e^x}\right)dx\\
&amp;=\int_0^{\frac\pi2}\sin^2x\,dx
=\int_0^{\frac\pi2}\frac{1-\cos2x}2\,dx
=\left.\left(\frac x2-\frac{\sin2x}4\right)\right|_0^{\frac\pi2}=\frac\pi4.
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（本题 14 分，每小题 7 分）求解下面的微分方程：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">y'''+y''+y'+y=0</span> 实的通解。</p>
<p><strong>【解答】</strong> 特征方程为 <span class="tex-math">\lambda^3+\lambda^2+\lambda+1=(\lambda+1)(\lambda^2+1)=0</span>。有特征根 <span class="tex-math">\lambda=-1,i,-i</span>。（1分）</p>
<p>因此原方程有实函数解 <span class="tex-math">y_1(x)=e^{-x}</span>，和一对复函数解 <span class="tex-math">e^{ix},e^{-ix}</span>。（2分）</p>
<p>因而 <span class="tex-math">y_2(x)=\sin x=\dfrac{e^{ix}-e^{-ix}}{2i}</span> 和 <span class="tex-math">y_3(x)=\cos x=\dfrac{e^{ix}+e^{-ix}}2</span> 是实函数解。（2分）</p>
<p>由于 <span class="tex-math">\{e^{-x},\sin x,\cos x\}</span> 线性无关，故，它是原方程的基本解组。于是原方程的通解为 <span class="tex-math tex-display">y(x)=C_1e^{-x}+C_2\sin x+C_3\cos x,</span> 其中 <span class="tex-math">C_1,C_2,C_3</span> 是独立常数。（2分）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\begin{cases}y'+2xy=4x,\\y(0)=0\end{cases}</span> 的解。</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math tex-display">(e^{x^2}y)'=e^{x^2}(y'+2xy)=4xe^{x^2},</span>（2分）</p>
<p>所以 <span class="tex-math tex-display">e^{x^2}y=\int4xe^{x^2}\,dx=2e^{x^2}+C.</span>（3分）</p>
<p>由此 <span class="tex-math">y(x)=2+Ce^{-x^2}</span>。因为 <span class="tex-math">y(0)=0</span>，所以 <span class="tex-math">C=-2</span>。故，<span class="tex-math">y=2-2e^{-x^2}</span>。（2分）</p>
<p><strong>手写解答（孙旭磊，常数变易法）：</strong><span class="tex-math">y'+2xy=0\Rightarrow y=Ce^{-x^2}</span>。将 <span class="tex-math">y=ue^{-x^2}</span> 代入，得 <span class="tex-math">u'e^{-x^2}=4x\Rightarrow u=\int2e^{x^2}\,dx^2=2e^{x^2}+C</span>，<span class="tex-math">\therefore y=2+Ce^{-x^2}</span>。由 <span class="tex-math">y(0)=0\Rightarrow C=-2\Rightarrow y=2-2e^{-x^2}</span>。</p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（本题 10 分）设 <span class="tex-math">f(x)</span> 是在 <span class="tex-math">\left[0,\frac\pi2\right]</span> 上非负单调递增的连续函数。求证： <span class="tex-math tex-display">x\int_0^xf(t)\sin t\,dt\ge(1-\cos x)\int_0^xf(t)\,dt,\qquad\left(0\le x\le\frac\pi2\right).</span></p>
<p><strong>【解答】</strong> <strong>证明</strong>设 <span class="tex-math">g(x)=\dfrac{1-\cos x}{x}</span>。令 <span class="tex-math tex-display">h(x)=\int_0^xf(t)\sin t\,dt-g(x)\int_0^xf(t)\,dt.</span> 只需证明 <span class="tex-math">h(x)\ge0</span>。（2分）</p>
<p>显然 <span class="tex-math">h(x)</span> 在 <span class="tex-math">\left(0,\frac\pi2\right]</span> 上可导，且 <span class="tex-math tex-display">h'(x)=f(x)\sin x-g'(x)\int_0^xf(t)\,dt-g(x)f(x).</span> 易知 <span class="tex-math">g(x)</span> 在 <span class="tex-math">\left[0,\frac\pi2\right]</span> 上单调递增可导，且，<span class="tex-math">xg'(x)+g(x)=\sin x</span>。由 <span class="tex-math">f</span> 的递增性，有 <span class="tex-math tex-display">g'(x)\int_0^xf(t)\,dt+g(x)f(x)
\le g'(x)xf(x)+g(x)f(x)=f(x)\sin x.</span> 故，<span class="tex-math">h'(x)\ge0</span>。这说明 <span class="tex-math">h(x)</span> 在 <span class="tex-math">\left[0,\frac\pi2\right]</span> 上递增。因为 <span class="tex-math">h(0)=0</span>，所以 <span class="tex-math">h(x)\ge0</span>。（8分）</p>
<p><strong>手写解答（孙旭磊）：</strong>注意 <span class="tex-math">\sin t\,dt=2\,d\bigl(\sin^2\frac t2\bigr)</span>，<span class="tex-math">1-\cos x=2\sin^2\frac x2</span>， <span class="tex-math tex-display">\begin{gather*}
\Longleftarrow\quad x\int_0^xf(t)\,d\sin^2\frac t2\ge\sin^2\frac x2\int_0^xf(t)\,dt\\
\Longleftarrow\ \text{（分部积分）}\quad xf(x)\sin^2\frac x2-x\int_0^x\sin^2\frac t2\,df(t)\ge xf(x)\sin^2\frac x2-\sin^2\frac x2\int_0^xt\,df(t)\\
\Longleftarrow\quad \int_0^x\frac tx\,df(t)\ge\int_0^x\frac{\sin^2\frac t2}{\sin^2\frac x2}\,df(t)\\
\Longleftarrow\quad\int_0^x\left(\frac tx-\frac{\sin^2\frac t2}{\sin^2\frac x2}\right)f'(t)\,dt\ge0\ \text{（若 $f(x)$ 可导即证）}.
\end{gather*}</span> （因 <span class="tex-math">\sin^2\frac t2</span> 在 <span class="tex-math">\left[0,\frac\pi2\right]</span> 上下凸，其图像不高于两端点的弦，括号内非负；<span class="tex-math">f</span> 递增，故 <span class="tex-math">f'\ge0</span>。）</p>
<p><strong>（不可导的证法）</strong> <span class="tex-math tex-display">\begin{gather*}
\Longleftarrow\quad x\int_0^xf(t)\,d\sin^2\frac t2\ge\sin^2\frac x2\int_0^xf(t)\,dt
\quad\Longleftarrow\quad\int_0^xf(t)\,d\frac{\sin^2\frac t2}{\sin^2\frac x2}\ge\int_0^xf(t)\,d\frac tx\\
\left(\text{设 } g(t)=\sin^2\frac t2\Big/\sin^2\frac x2,\ h(t)=\frac tx\right)\\
\Longleftarrow\quad\int_0^1f(g^{-1}(x))\,dx\ge\int_0^1f(h^{-1}(x))\,dx
\quad\Longleftarrow\quad g^{-1}(x)\ge h^{-1}(x),\ \forall x\in[0,1]\\
\Longleftarrow\quad g(t)\le h(t),\ \forall t\in[0,x]
\quad\Longleftarrow\quad g(t)\text{ 为下凸函数}.
\end{gather*}</span></p>
<p><strong>另证（Chebyshev 不等式）：</strong>若函数 <span class="tex-math">f(x),g(x)</span> 是 <span class="tex-math">[a,b]</span> 上的连续函数，且 <span class="tex-math">f(x),g(x)</span> 在 <span class="tex-math">[a,b]</span> 上单调性一致，则有 <span class="tex-math tex-display">\int_a^bf(x)\,dx\int_a^bg(x)\,dx\le(b-a)\int_a^bf(x)g(x)\,dx.</span> <span class="tex-math">f(t)</span> 与 <span class="tex-math">\sin t</span> 在 <span class="tex-math">[0,x]\subseteq\left[0,\frac\pi2\right]</span> 上均递增，故 <span class="tex-math tex-display">\int_0^xf(t)\,dt\cdot\underbrace{\int_0^x\sin t\,dt}_{=1-\cos x}\le x\int_0^xf(t)\sin t\,dt.</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（本题 12 分）设 <span class="tex-math">u_n(x)=(-1)^nxe^{-nx}</span>。证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^\infty u_n(x)</span> 在 <span class="tex-math">[0,1]</span> 上一致收敛；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>对于任何 <span class="tex-math">x\in[0,1]</span>，<span class="tex-math">\displaystyle\sum_{n=1}^\infty|u_n(x)|</span> 收敛；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\sum_{n=1}^\infty|u_n(x)|</span> 在 <span class="tex-math">[0,1]</span> 上不一致收敛。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>注：</strong>(1) 5 分，(2) 2 分，(3) 5 分。</p>
<p><strong>证明</strong>(1) 因为 <span class="tex-math">\sum_{n=1}^m(-1)^n</span> 一致有界（2 分），对任意 <span class="tex-math">x\in[0,1]</span>，数列 <span class="tex-math">\{xe^{-nx}\}</span> 单调递减，且 <span class="tex-math">xe^{-nx}</span> 的最大值是 <span class="tex-math">\frac1ne^{-1}</span>，这说明函数列 <span class="tex-math">\{xe^{-nx}\}</span> 在 <span class="tex-math">[0,1]</span> 上一致趋于 <span class="tex-math">0</span>，所以由一致收敛的 Dirichlet 判别法，可知 <span class="tex-math">\sum_{n=1}^\infty u_n(x)</span> 在 <span class="tex-math">[0,1]</span> 上一致收敛（3 分）。</p>
<p>(2) <span class="tex-math">x=0</span> 时，<span class="tex-math">\sum_{n=1}^\infty|u_n(x)|</span> 显然收敛；当 <span class="tex-math">x\in(0,1]</span> 时，<span class="tex-math">0&lt;e^{-x}&lt;1</span>，故，<span class="tex-math">\sum_{n=1}^\infty|u_n(x)|</span> 也收敛。</p>
<p>(3) 计算可得 <span class="tex-math tex-display">S(x)=\sum_{n=1}^\infty|u_n(x)|=
\begin{cases}0,&amp;x=0,\\\dfrac{x}{e^x-1},&amp;x\in(0,1].\end{cases}</span>（2分）</p>
<p>因为 <span class="tex-math">|u_n(x)|</span> 连续，而 <span class="tex-math">S(x)</span> 不连续，所以 <span class="tex-math">\sum_{n=1}^\infty|u_n(x)|</span> 在 <span class="tex-math">[0,1]</span> 上不一致收敛。（3分）</p>
<p><strong>手写解答（孙旭磊）：</strong>(1) <span class="tex-math">a_n=(-1)^n</span> 部分和有界，<span class="tex-math">b_n=xe^{-nx}</span> 单调递减；<span class="tex-math">x&gt;0</span> 时，<span class="tex-math">b_n\le\dfrac x{nx}=\dfrac1n\to0</span>；<span class="tex-math">x=0</span> 时，<span class="tex-math">b_n=0</span>。<span class="tex-math">\therefore</span> 一致收敛。</p>
<p>(2) <span class="tex-math">|u_n(x)|=\dfrac x{(e^x)^n}</span>。<span class="tex-math">x&gt;0</span> 时，<span class="tex-math">\because e^x&gt;1</span>，<span class="tex-math">\therefore</span> 收敛；<span class="tex-math">x=0</span> 时，级数 <span class="tex-math">=0</span>，<span class="tex-math">\therefore</span> 收敛。</p>
<p>(3) 若其一致收敛，则 <span class="tex-math">\displaystyle\sum_{n=1}^\infty|u_n(x)|=\frac x{e^x}\cdot\frac1{1-\frac1{e^x}}=\frac x{e^x-1}\triangleq f(x)</span>，<span class="tex-math">x\in(0,1]</span>。由连续性知 <span class="tex-math">\displaystyle\lim_{x\to0}f(x)\overset{\text{L'H}}{=}\lim_{x\to0}\frac1{e^x}=1</span>，而 <span class="tex-math">\sum_{n=1}^\infty|u_n(0)|=0</span>，矛盾。<span class="tex-math">\therefore</span> 不一致收敛。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（本题 10 分）求函数 <span class="tex-math">f(x)=\ln(1+x)</span> 在 <span class="tex-math">x=2</span> 处的 Taylor 级数展开，并指出收敛集合。</p>
<p><strong>【解答】</strong> Taylor 展开部分给 4 分。一种硬算，求在 <span class="tex-math">x=2</span> 处的高阶导数，另一种方法如下：令 <span class="tex-math">x=2+y</span>， <span class="tex-math tex-display">\begin{align*}
\ln(1+x)&amp;=\ln(3+y)=\ln3+\ln\left(1+\frac y3\right)=\ln3+\sum_{n=1}^\infty(-1)^{n-1}\frac1n\left(\frac y3\right)^n\\
&amp;=\ln3+\sum_{n=1}^\infty\frac{(-1)^{n-1}}{n\cdot3^n}(x-2)^n.
\end{align*}</span> 收敛半径为 3。（2 分）在右端点 <span class="tex-math">x=5</span> 处收敛。（2 分）在左端点 <span class="tex-math">x=-1</span> 处发散。（2 分）</p>
<p><strong>手写解答（孙旭磊）：</strong>设 <span class="tex-math">x-2=3y</span>，则 <span class="tex-math tex-display">\begin{align*}
f(x)&amp;=\ln(3y+3)=\ln3+\ln(1+y)
=\ln3+\sum_{n=1}^\infty(-1)^{n+1}\frac{y^n}n\qquad(-1&lt;y\le1)\\
&amp;=\ln3+\sum_{n=1}^\infty(-1)^{n+1}\frac{(x-2)^n}{n\cdot3^n}\qquad(-1&lt;x\le5).
\end{align*}</span></p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（本题 10 分）已知函数 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">(a,b)</span> 上可导，<span class="tex-math">x_0\in(a,b)</span>。定义函数 <span class="tex-math tex-display">g(x)=\begin{cases}\dfrac{f(x)-f(x_0)}{x-x_0},&amp;x\in(a,b)\setminus\{x_0\},\\[2mm]f'(x_0),&amp;x=x_0.\end{cases}</span> 设 <span class="tex-math">g(x)</span> 在 <span class="tex-math">x_0</span> 可导，且 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x_0</span> 二阶可导。求证：<span class="tex-math">g'(x)</span> 在 <span class="tex-math">x_0</span> 连续。</p>
<p><strong>【解答】</strong> <strong>证明</strong>函数 <span class="tex-math">g(x)</span> 在 <span class="tex-math">x\ne x_0</span> 时可导，且由 <span class="tex-math tex-display">f(x)=f(x_0)+g(x)(x-x_0),\quad(x\ne x_0)</span> 可得 <span class="tex-math tex-display">\begin{cases}f'(x)=g'(x)(x-x_0)+g(x),&amp;(x\ne x_0)\\f'(x_0)=g(x_0).\end{cases}</span>（3分）</p>
<p>依定义 <span class="tex-math tex-display">f''(x_0)=\lim_{x\to x_0}\frac{f'(x)-f'(x_0)}{x-x_0}
=\lim_{x\to x_0}\frac{g'(x)(x-x_0)+g(x)-g(x_0)}{x-x_0}.</span> 由此及 <span class="tex-math">g</span> 在 <span class="tex-math">x_0</span> 可导，可推出 <span class="tex-math">\lim\limits_{x\to x_0}g'(x)</span> 存在。（3分）</p>
<p>由中值定理， <span class="tex-math tex-display">g'(x_0)=\lim_{x\to x_0}\frac{g(x)-g(x_0)}{x-x_0}
=\lim_{x\to x_0}g'(\xi)\quad(\xi\in(x_0,x))\qquad
=\lim_{x\to x_0}g'(x).</span> 证毕。（4分）</p>
<p><strong>另证（据手写解答整理）：</strong>置 <span class="tex-math">h=x-x_0</span>。由 <span class="tex-math">f</span> 在 <span class="tex-math">x_0</span> 二阶可导， <span class="tex-math tex-display">f(x_0+h)=f(x_0)+f'(x_0)h+\tfrac12 f''(x_0)h^2+o(h^2),\qquad
 f'(x_0+h)=f'(x_0)+f''(x_0)h+o(h).</span> 于是 <span class="tex-math tex-display">g'(x_0)=\lim_{h\to0}\frac{g(x_0+h)-g(x_0)}h=\lim_{h\to0}\frac{f(x_0+h)-f(x_0)-f'(x_0)h}{h^2}=\frac12f''(x_0),</span> 且当 <span class="tex-math">h\ne0</span> 时， <span class="tex-math tex-display">g'(x_0+h)=\frac{h f'(x_0+h)-f(x_0+h)+f(x_0)}{h^2}
 \longrightarrow f''(x_0)-\tfrac12 f''(x_0)=\tfrac12 f''(x_0).</span> 从而 <span class="tex-math">\lim\limits_{x\to x_0}g'(x)=g'(x_0)</span>，<span class="tex-math">g'</span> 在 <span class="tex-math">x_0</span> 连续。</p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>（本题 10 分）设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上有二阶连续导函数，且 <span class="tex-math">f(0)f(1)\ge0</span>。求证： <span class="tex-math tex-display">\int_0^1|f'(x)|\,dx\le2\int_0^1|f(x)|\,dx+\int_0^1|f''(x)|\,dx.</span></p>
<p><strong>【解答】</strong> <strong>证明</strong>设 <span class="tex-math">M=\max\limits_{x\in[0,1]}|f'(x)|=|f'(x_1)|</span>，<span class="tex-math">m=\min\limits_{x\in[0,1]}|f'(x)|=|f'(x_0)|</span>。则有 <span class="tex-math tex-display">\int_0^1|f''(x)|\,dx\ge\left|\int_{x_0}^{x_1}f''(x)\,dx\right|
=|f'(x_1)-f'(x_0)|\ge M-m.</span> 另一方面，有 <span class="tex-math">\int_0^1|f'(x)|\,dx\le M\int_0^1dx=M</span>。故，只需证明 <span class="tex-math tex-display">m\le2\int_0^1|f(x)|\,dx.\tag{2}</span>（2分）</p>
<p>若 <span class="tex-math">f'(x)</span> 在 <span class="tex-math">[0,1]</span> 中有零点，则 <span class="tex-math">m=0</span>。此时 (2) 显然成立。现在假设 <span class="tex-math">f'(x)</span> 在 <span class="tex-math">[0,1]</span> 上无零点，不妨设 <span class="tex-math">f'(x)&gt;0</span>，因而 <span class="tex-math">f(x)</span> 严格递增。下面分两种情形讨论。</p>
<p>情形 1. <span class="tex-math">f(0)\ge0</span>。此时 <span class="tex-math">f(x)\ge0</span>（<span class="tex-math">x\in[0,1]</span>）。由 <span class="tex-math">f'(x)=|f'(x)|\ge m</span>，得 <span class="tex-math tex-display">\begin{align*}
\int_0^1|f(x)|\,dx&amp;=\int_0^1f(x)\,dx=\int_0^1(f(x)-f(0))\,dx+f(0)\\
&amp;\ge\int_0^1(f(x)-f(0))\,dx=\int_0^1f'(\xi)x\,dx\ge\int_0^1mx\,dx=\frac12m.
\end{align*}</span> 故，(2) 成立。（4分）</p>
<p>情形 2. <span class="tex-math">f(0)&lt;0</span>。此时有 <span class="tex-math">f(1)\le0</span>，根据 <span class="tex-math">f</span> 的递增性，有 <span class="tex-math">f(x)\le0</span>（<span class="tex-math">x\in[0,1]</span>）。 <span class="tex-math tex-display">\begin{align*}
\int_0^1|f(x)|\,dx&amp;=-\int_0^1f(x)\,dx=\int_0^1(f(1)-f(x))\,dx-f(1)\\
&amp;\ge\int_0^1|f(1)-f(x)|\,dx=\int_0^1|f'(\xi)|(1-x)\,dx\ge\int_0^1m(1-x)\,dx=\frac12m.
\end{align*}</span> 此时，(2) 也成立。（4分）</p>
<p><strong>手写解答（孙旭磊）：</strong>设 <span class="tex-math">|f'(x_1)|=M=\max|f'(x)|</span>，<span class="tex-math">|f'(x_2)|=m=\min|f'(x)|</span>。则 <span class="tex-math">\int_0^1|f'(x)|\,dx\le M</span>， <span class="tex-math tex-display">\int_0^1|f''(x)|\,dx\ge\int_{x_2}^{x_1}|f''(x)|\,dx\ge\left|\int_{x_2}^{x_1}f''(x)\,dx\right|=|f'(x_1)-f'(x_2)|\ge M-m,</span> <span class="tex-math">\therefore</span> 只需证 <span class="tex-math">\int_0^1|f(x)|\,dx\ge\dfrac m2</span>。<span class="tex-math">f(0)f(1)\ge0\Rightarrow</span> 不妨设 <span class="tex-math">f(0),f(1)\ge0</span>。若 <span class="tex-math">\exists x_0\in[0,1]</span>，s.t. <span class="tex-math">f'(x_0)=0</span>，则 <span class="tex-math">m=0</span>，显然成立。若不存在，不妨设 <span class="tex-math">\forall x\in[0,1]</span>，<span class="tex-math">f'(x)&gt;0\Rightarrow m=\min f'(x)</span>。则 <span class="tex-math tex-display">f(x)\ge f(0)+\int_0^xf'(t)\,dt\ge f(0)+mx,\qquad
\int_0^1|f(x)|\,dx\ge\int_0^1mx\,dx=\left.m\cdot\frac{x^2}2\right|_0^1=\frac m2.</span> <span class="tex-math">\therefore</span> 得证。</p>
</dd>
</dl>
</div>
