---
title: "第 3 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答"
---

# 第 3 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-03-prelim-nonmath) / [答案](/math/cmc/cmc-03-prelim-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-03-prelim-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-03-prelim-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-03-prelim-nonmath/cmc-03-prelim-nonmath.tex) · [🗂️ 原合集（第 18-19 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 170-174 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、计算下列各题（本题共 4 个小题，每题 6 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\frac{(1+x)^{\frac{2}{x}}-\mathrm{e}^2\bigl(1-\ln(1+x)\bigr)}{x}</span>.</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math tex-display">\frac{(1+x)^{\frac{2}{x}}-\mathrm{e}^2\bigl(1-\ln(1+x)\bigr)}{x}
=\frac{\mathrm{e}^{\frac{2}{x}\ln(1+x)}-\mathrm{e}^2\bigl(1-\ln(1+x)\bigr)}{x},</span> <span class="tex-math tex-display">\lim_{x\to0}\frac{\mathrm{e}^2\ln(1+x)}{x}=\mathrm{e}^2,</span> <span class="tex-math tex-display">\begin{aligned}
\lim_{x\to0}\frac{\mathrm{e}^{\frac{2}{x}\ln(1+x)}-\mathrm{e}^2}{x}
&amp;=\mathrm{e}^2\lim_{x\to0}\frac{\mathrm{e}^{\frac{2}{x}\ln(1+x)-2}-1}{x}
=\mathrm{e}^2\lim_{x\to0}\frac{\frac{2}{x}\ln(1+x)-2}{x}\\
&amp;=2\mathrm{e}^2\lim_{x\to0}\frac{\ln(1+x)-x}{x^2}
=2\mathrm{e}^2\lim_{x\to0}\frac{\frac{1}{1+x}-1}{2x}=-\mathrm{e}^2.
\end{aligned}</span> 所以 <span class="tex-math">\displaystyle\lim_{x\to0}\frac{(1+x)^{\frac{2}{x}}-\mathrm{e}^2\bigl(1-\ln(1+x)\bigr)}{x}=0</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">a_n=\cos\dfrac{\theta}{2}\cdot\cos\dfrac{\theta}{2^2}\cdot\cdots\cdot\cos\dfrac{\theta}{2^n}</span>，求 <span class="tex-math">\displaystyle\lim_{n\to\infty}a_n</span>.</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">\theta=0</span>，则 <span class="tex-math">\displaystyle\lim_{n\to\infty}a_n=1</span>.</p>
<p>若 <span class="tex-math">\theta\neq0</span>，则当 <span class="tex-math">n</span> 充分大，使得 <span class="tex-math">0&lt;\left|\dfrac{\theta}{2^n}\right|&lt;\dfrac{\pi}{2}</span> 时， <span class="tex-math tex-display">\begin{aligned}
a_n&amp;=\cos\frac{\theta}{2}\cdot\cos\frac{\theta}{2^2}\cdot\cdots\cdot\cos\frac{\theta}{2^n}
=\cos\frac{\theta}{2}\cdot\cos\frac{\theta}{2^2}\cdot\cdots\cdot\cos\frac{\theta}{2^n}\cdot\sin\frac{\theta}{2^n}\cdot\frac{1}{\sin\frac{\theta}{2^n}}\\
&amp;=\cos\frac{\theta}{2}\cdot\cos\frac{\theta}{2^2}\cdot\cdots\cdot\cos\frac{\theta}{2^{n-2}}\cdot\frac{1}{2^2}\sin\frac{\theta}{2^{n-2}}\cdot\frac{1}{\sin\frac{\theta}{2^n}}
=\frac{\sin\theta}{2^n\sin\frac{\theta}{2^n}}.
\end{aligned}</span> 从而有， <span class="tex-math tex-display">\lim_{n\to\infty}a_n=\lim_{n\to\infty}\frac{\sin\theta}{2^n\sin\frac{\theta}{2^n}}=\frac{\sin\theta}{\theta}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">\displaystyle\iint\limits_D\operatorname{sgn}(xy-1)\,\mathrm{d}x\,\mathrm{d}y</span>，其中 <span class="tex-math">D=\bigl\{(x,y)\bigm|0\le x\le2,\ 0\le y\le2\bigr\}</span>.</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">D_1=\left\{(x,y)\,\middle|\,0\le x\le\dfrac12,\ 0\le y\le2\right\}</span>， <span class="tex-math tex-display">D_2=\left\{(x,y)\,\middle|\,\frac12\le x\le2,\ 0\le y\le\frac1x\right\},\quad
D_3=\left\{(x,y)\,\middle|\,\frac12\le x\le2,\ \frac1x\le y\le2\right\},</span> <span class="tex-math tex-display">\iint\limits_{D_1\cup D_2}\,\mathrm{d}x\,\mathrm{d}y=1+\int_{\frac12}^{2}\frac{\,\mathrm{d}x}{x}=1+2\ln2,\qquad
\iint\limits_{D_3}\,\mathrm{d}x\,\mathrm{d}y=3-2\ln2,</span> <span class="tex-math tex-display">\iint\limits_D\operatorname{sgn}(xy-1)\,\mathrm{d}x\,\mathrm{d}y=\iint\limits_{D_3}\,\mathrm{d}x\,\mathrm{d}y-\iint\limits_{D_1\cup D_2}\,\mathrm{d}x\,\mathrm{d}y=2-4\ln2.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{2n-1}{2^n}x^{2n-2}</span> 的和函数，并求级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{2n-1}{2^{2n-1}}</span> 的和。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">S(x)=\displaystyle\sum_{n=1}^{\infty}\frac{2n-1}{2^n}x^{2n-2}</span>，定义区间为 <span class="tex-math">(-\sqrt2,\sqrt2)</span>. <span class="tex-math">\forall x\in(-\sqrt2,\sqrt2)</span>，则 <span class="tex-math tex-display">\int_0^x S(t)\,\mathrm{d}t=\sum_{n=1}^{\infty}\int_0^x\frac{2n-1}{2^n}t^{2n-2}\,\mathrm{d}t=\sum_{n=1}^{\infty}\frac{x^{2n-1}}{2^n}
=\frac{x}{2}\sum_{n=1}^{\infty}\left(\frac{x^2}{2}\right)^{n-1}=\frac{x}{2-x^2}.</span> 所以有 <span class="tex-math">S(x)=\left(\dfrac{x}{2-x^2}\right)'=\dfrac{2+x^2}{(2-x^2)^2}</span>，<span class="tex-math">x\in(-\sqrt2,\sqrt2)</span>. <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac{2n-1}{2^{2n-1}}=\sum_{n=1}^{\infty}\frac{2n-1}{2^n}\left(\frac{1}{\sqrt2}\right)^{2n-2}=S\left(\frac{1}{\sqrt2}\right)=\frac{10}{9}.</span></p>
</dd>
</dl>
</div>

## 第二题（本题两问，每问 8 分，共 16 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{a_n\}_{n=0}^{\infty}</span> 为数列，<span class="tex-math">a,\lambda</span> 为有限数，求证：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>如果 <span class="tex-math">\displaystyle\lim_{n\to\infty}a_n=a</span>，则 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{a_1+a_2+\cdots+a_n}{n}=a</span>；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>如果存在正整数 <span class="tex-math">p</span>，使得 <span class="tex-math">\displaystyle\lim_{n\to\infty}(a_{n+p}-a_n)=\lambda</span>，则 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{a_n}{n}=\frac{\lambda}{p}</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. 由 <span class="tex-math">\displaystyle\lim_{n\to\infty}a_n=a</span>，<span class="tex-math">\exists M&gt;0</span> 使得 <span class="tex-math">|a_n|\le M</span>，且 <span class="tex-math">\forall\varepsilon&gt;0</span>，<span class="tex-math">\exists N_1\in\mathbf{N}</span>，当 <span class="tex-math">n&gt;N_1</span> 时，<span class="tex-math">|a_n-a|&lt;\dfrac{\varepsilon}{2}</span>. 因为 <span class="tex-math">\exists N_2&gt;N_1</span>，当 <span class="tex-math">n&gt;N_2</span> 时，<span class="tex-math">\dfrac{N_1(M+|a|)}{n}&lt;\dfrac{\varepsilon}{2}</span>. 于是 <span class="tex-math tex-display">\left|\frac{a_1+a_2+\cdots+a_n}{n}-a\right|\le\frac{N_1(M+|a|)}{n}\frac{\varepsilon}{2}+\frac{n-N_1}{n}\frac{\varepsilon}{2}&lt;\varepsilon,</span> 所以 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{a_1+a_2+\cdots+a_n}{n}=a</span>.</p>
<p>2. 对于 <span class="tex-math">i=0,1,\cdots,p-1</span>，令 <span class="tex-math">A_n^{(i)}=a_{(n+1)p+i}-a_{np+i}</span>，易知 <span class="tex-math">\bigl\{A_n^{(i)}\bigr\}</span> 为 <span class="tex-math">\{a_{n+p}-a_n\}</span> 的子列。由于 <span class="tex-math">\displaystyle\lim_{n\to\infty}(a_{n+p}-a_n)=\lambda</span>，知 <span class="tex-math">\displaystyle\lim_{n\to\infty}A_n^{(i)}=\lambda</span>，从而 <span class="tex-math tex-display">\lim_{n\to\infty}\frac{A_1^{(i)}+A_2^{(i)}+\cdots+A_n^{(i)}}{n}=\lambda,</span> 而 <span class="tex-math">A_1^{(i)}+A_2^{(i)}+\cdots+A_n^{(i)}=a_{(n+1)p+i}-a_{p+i}</span>，所以 <span class="tex-math tex-display">\lim_{n\to\infty}\frac{a_{(n+1)p+i}-a_{p+i}}{n}=\lambda.</span> 由 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{a_{p+i}}{n}=0</span>，知 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{a_{(n+1)p+i}}{n}=\lambda</span>. 从而 <span class="tex-math tex-display">\lim_{n\to\infty}\frac{a_{(n+1)p+i}}{(n+1)p+i}=\lim_{n\to\infty}\frac{n}{(n+1)p+i}\cdot\frac{a_{(n+1)p+i}}{n}=\frac{\lambda}{p}.</span> <span class="tex-math">\forall m\in\mathbf{N}</span>，<span class="tex-math">\exists n,p,i\in\mathbf{N}</span>，<span class="tex-math">(0\le i\le p-1)</span>，使得 <span class="tex-math">m=np+i</span>，且当 <span class="tex-math">m\to\infty</span> 时，<span class="tex-math">n\to\infty</span>，所以有 <span class="tex-math">\displaystyle\lim_{m\to\infty}\frac{a_m}{m}=\frac{\lambda}{p}</span>.</p>
</div>

## 第三题（15 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在闭区间 <span class="tex-math">[-1,1]</span> 上具有连续的三阶导数，且 <span class="tex-math">f(-1)=0</span>，<span class="tex-math">f(1)=1</span>，<span class="tex-math">f'(0)=0</span>，求证：在开区间 <span class="tex-math">(-1,1)</span> 内至少存在一点 <span class="tex-math">x_0</span>，使得 <span class="tex-math">f'''(x_0)=3</span>.</p>
<p><strong>【解答】</strong> 由麦克劳林公式，得 <span class="tex-math">f(x)=f(0)+\dfrac{1}{2!}f''(0)x^2+\dfrac{1}{3!}f'''(\eta)x^3</span>，<span class="tex-math">\eta</span> 介于 <span class="tex-math">0</span> 和 <span class="tex-math">x</span> 之间，<span class="tex-math">x\in[-1,1]</span>. 分别取 <span class="tex-math">x=1</span>，<span class="tex-math">x=-1</span>，得 <span class="tex-math tex-display">1=f(1)=f(0)+\frac{1}{2!}f''(0)+\frac{1}{3!}f'''(\eta_1),\quad 0&lt;\eta_1&lt;1.</span> <span class="tex-math tex-display">0=f(-1)=f(0)+\frac{1}{2!}f''(0)-\frac{1}{3!}f'''(\eta_2),\quad -1&lt;\eta_2&lt;0.</span> 两式相减，得 <span class="tex-math">f'''(\eta_1)+f'''(\eta_2)=6</span>.</p>
<p>由于 <span class="tex-math">f'''(x)</span> 在闭区间 <span class="tex-math">[-1,1]</span> 上连续，因此 <span class="tex-math">f'''(x)</span> 在闭区间 <span class="tex-math">[\eta_2,\eta_1]</span> 上有最大值 <span class="tex-math">M</span> 和最小值 <span class="tex-math">m</span>，从而有 <span class="tex-math">m\le\dfrac{f'''(\eta_1)+f'''(\eta_2)}{2}\le M</span>.</p>
<p>再由闭区间上连续函数的介值定理，至少存在一点 <span class="tex-math">x_0\in[\eta_2,\eta_1]\subset(-1,1)</span>，使得 <span class="tex-math tex-display">f'''(x_0)=\frac{f'''(\eta_1)+f'''(\eta_2)}{2}=3.</span></p>
</div>

## 第四题（15 分）

<div class="exam-body" v-pre>
<p>在平面上，有一条从点 <span class="tex-math">(a,0)</span> 向右的射线，线密度为 <span class="tex-math">\rho</span>。在点 <span class="tex-math">(0,h)</span> 处（其中 <span class="tex-math">h&gt;0</span>）有一质量为 <span class="tex-math">m</span> 的质点。求射线对该质点的引力。</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">x</span> 轴的 <span class="tex-math">x</span> 处取一小段 <span class="tex-math">\,\mathrm{d}x</span>，其质量为 <span class="tex-math">\rho\,\mathrm{d}x</span>，到质点的距离为 <span class="tex-math">\sqrt{h^2+x^2}</span>，这一小段与质点的引力是 <span class="tex-math">\,\mathrm{d}F=\dfrac{Gm\rho\,\mathrm{d}x}{h^2+x^2}</span>（其中 <span class="tex-math">G</span> 为引力常数），则有 <span class="tex-math tex-display">\begin{aligned}
F_x&amp;=\int_a^{+\infty}\,\mathrm{d}F_x=\int_a^{+\infty}\frac{Gm\rho x\,\mathrm{d}x}{(h^2+x^2)^{3/2}}=\frac{Gm\rho}{2}\int_a^{+\infty}\frac{\,\mathrm{d}(x^2)}{(h^2+x^2)^{3/2}}\\
&amp;=-Gm\rho(h^2+x^2)^{-1/2}\Big|_a^{+\infty}=\frac{Gm\rho}{\sqrt{h^2+a^2}}.
\end{aligned}</span> 类似有 <span class="tex-math tex-display">\begin{aligned}
F_y&amp;=\int_a^{+\infty}\,\mathrm{d}F_y=\int_a^{+\infty}\frac{Gm\rho h\,\mathrm{d}x}{(h^2+x^2)^{3/2}}=\int_{\arctan\frac{a}{h}}^{\frac{\pi}{2}}\frac{Gm\rho h^2\sec^2t\,\mathrm{d}t}{h^3\sec^3t}\\
&amp;=\frac{Gm\rho}{h}\int_{\arctan\frac{a}{h}}^{\frac{\pi}{2}}\cos t\,\mathrm{d}t=\frac{Gm\rho}{h}\left(1-\sin\arctan\frac{a}{h}\right)
\end{aligned}</span> 所求引力向量为 <span class="tex-math">\vec{F}=(F_x,F_y)</span>.</p>
</div>

## 第五题（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">z=z(x,y)</span> 是由方程 <span class="tex-math">F\left(z+\dfrac1x,\ z-\dfrac1y\right)=0</span> 确定的隐函数，且具有连续的二阶偏导数，求证： <span class="tex-math tex-display">x^2\frac{\partial z}{\partial x}-y^2\frac{\partial z}{\partial y}=1\ \text{和}\
x^3\frac{\partial^2z}{\partial x^2}+xy(x-y)\frac{\partial^2z}{\partial x\partial y}-y^3\frac{\partial^2z}{\partial y^2}+2=0.</span></p>
<p><strong>【解答】</strong> 对方程两边分别关于 <span class="tex-math">x,y</span> 求导， <span class="tex-math tex-display">\frac{\partial z}{\partial x}F_u'-\frac{1}{x^2}F_u'+\frac{\partial z}{\partial x}F_v'=0,\qquad
F_u'\frac{\partial z}{\partial y}+F_v'\frac{\partial z}{\partial y}+F_v'\frac{1}{y^2}=0</span> 由此可得 <span class="tex-math">\dfrac{\partial z}{\partial x}=\dfrac{F_u'}{x^2(F_u'+F_v')}</span>，<span class="tex-math">\dfrac{\partial z}{\partial y}=\dfrac{-F_v'}{y^2(F_u'+F_v')}</span>，所以 <span class="tex-math">x^2\dfrac{\partial z}{\partial x}-y^2\dfrac{\partial z}{\partial y}=1</span>. 对该式再关于 <span class="tex-math">x,y</span> 求导，有 <span class="tex-math tex-display">2x\frac{\partial z}{\partial x}+x^2\frac{\partial^2z}{\partial x^2}-y^2\frac{\partial^2z}{\partial y\partial x}=0,\qquad
x^2\frac{\partial^2z}{\partial x\partial y}-2y\frac{\partial z}{\partial y}-y^2\frac{\partial^2z}{\partial y^2}=0</span> 第一个等式乘以 <span class="tex-math">x</span>，第二个等式乘以 <span class="tex-math">y</span>，相加借助于第一个等式的结论可得 <span class="tex-math tex-display">x^3\frac{\partial^2z}{\partial x^2}+xy(x-y)\frac{\partial^2z}{\partial x\partial y}-y^3\frac{\partial^2z}{\partial y^2}+2=0.</span></p>
</div>

## 第六题（15 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 连续，<span class="tex-math">a,b,c</span> 为常数，<span class="tex-math">\Sigma</span> 是单位球面 <span class="tex-math">x^2+y^2+z^2=1</span>。记第一型曲面积分 <span class="tex-math tex-display">I=\iint\limits_{\Sigma}f(ax+by+cz)\,\mathrm{d}S.</span> 求证：<span class="tex-math">I=2\pi\displaystyle\int_{-1}^{1}f\left(\sqrt{a^2+b^2+c^2}\,u\right)\,\mathrm{d}u</span>.</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">\Sigma</span> 的面积为 <span class="tex-math">4\pi</span>。当 <span class="tex-math">a,b,c</span> 都为零时，等式显然成立。当它们不全为 <span class="tex-math">0</span> 时，可知原点到平面 <span class="tex-math">ax+by+cz+d=0</span> 的距离是 <span class="tex-math">\dfrac{|d|}{\sqrt{a^2+b^2+c^2}}</span>。</p>
<p>设平面 <span class="tex-math">P_u:u=\dfrac{ax+by+cz}{\sqrt{a^2+b^2+c^2}}</span> 其中 <span class="tex-math">u</span> 固定，则 <span class="tex-math">|u|</span> 是原点到平面 <span class="tex-math">P_u</span> 的距离，从而 <span class="tex-math">-1\le u\le1</span>。两平面 <span class="tex-math">P_u</span> 和 <span class="tex-math">P_{u+\,\mathrm{d}u}</span> 截单位球 <span class="tex-math">\Sigma</span> 的截下的部分上，被积函数取值为 <span class="tex-math">f\left(\sqrt{a^2+b^2+c^2}\,u\right)</span>。这部分摊开可以看成是一个细长条，这个细长条的长是 <span class="tex-math">2\pi\sqrt{1-u^2}</span>，宽是 <span class="tex-math">\dfrac{\,\mathrm{d}u}{\sqrt{1-u^2}}</span>，它的面积为 <span class="tex-math">2\pi\,\mathrm{d}u</span>，故得证。</p>
</div>
