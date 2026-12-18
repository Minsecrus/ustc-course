---
title: "第 5 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答"
---

# 第 5 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-05-prelim-nonmath) / [答案](/math/cmc/cmc-05-prelim-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-05-prelim-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（82 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-05-prelim-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-05-prelim-nonmath/cmc-05-prelim-nonmath.tex) · [🗂️ 原合集（第 22 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 180-183 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、解答下列各题（共 4 小题，每小题 6 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求极限 <span class="tex-math">\displaystyle\lim_{n\to\infty}\left(1+\sin\pi\sqrt{1+4n^2}\right)^n</span>.</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">\sin\left(\pi\sqrt{1+4n^2}\right)=\sin\left(\pi\sqrt{1+4n^2}-2n\pi\right)=\sin\dfrac{\pi}{\sqrt{1+4n^2}+2n}</span>. <span class="tex-math tex-display">\begin{align*}
\text{原式}&amp;=\lim_{n\to\infty}\left(1+\sin\frac{\pi}{\sqrt{1+4n^2}+2n}\right)^n\\
&amp;=\exp\left[\lim_{n\to\infty}n\ln\left(1+\sin\frac{\pi}{\sqrt{1+4n^2}+2n}\right)\right]
=\exp\left[\lim_{n\to\infty}n\sin\frac{\pi}{\sqrt{1+4n^2}+2n}\right]\\
&amp;=\exp\left[\lim_{n\to\infty}\frac{n\pi}{\sqrt{1+4n^2}+2n}\right]=\mathrm{e}^{\frac{\pi}{4}}.
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>证明广义积分 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\sin x}{x}\,\mathrm{d}x</span> 不是绝对收敛的。</p>
<p><strong>【解答】</strong> <span class="tex-math">a_n=\displaystyle\int_{n\pi}^{(n+1)\pi}\frac{|\sin x|}{x}\,\mathrm{d}x</span>. 只要证明 <span class="tex-math">\displaystyle\sum_{n=0}^{\infty}a_n</span> 发散.</p>
<p>因为 <span class="tex-math tex-display">a_n\geq\frac{1}{(n+1)\pi}\int_{n\pi}^{(n+1)\pi}|\sin x|\,\mathrm{d}x=\frac{1}{(n+1)\pi}\int_0^{\pi}\sin x\,\mathrm{d}x=\frac{2}{(n+1)\pi}.</span> <span class="tex-math">\displaystyle\sum_{n=0}^{\infty}\frac{2}{(n+1)\pi}</span> 发散. 由正项级数的比较判别法可知，<span class="tex-math">\displaystyle\sum_{n=0}^{\infty}a_n</span> 发散，即 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\sin x}{x}\,\mathrm{d}x</span> 不绝对收敛.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">y=y(x)</span> 由 <span class="tex-math">x^3+3x^2y-2y^3=2</span> 所确定，求 <span class="tex-math">y(x)</span> 的极值。</p>
<p><strong>【解答】</strong> 方程两边对 <span class="tex-math">x</span> 求导，得 <span class="tex-math">3x^2+6xy+3x^2y'-6y^2y'=0\Rightarrow y'=\dfrac{x(x+2y)}{2y^2-x^2}</span>.</p>
<p>令 <span class="tex-math">y'(x)=0\Rightarrow x=0,\ x=-2y</span>。将 <span class="tex-math">x=0,\ x=-2y</span> 代入所给方程，得 <span class="tex-math tex-display">x=0,\ y=-1;\quad x=-2,\ y=1.</span> 又有 <span class="tex-math tex-display">y''=\frac{\left(2y^2-x^2\right)\left(2x+2xy'+2y\right)+\left(x^2+2xy\right)\left(4yy'-2x\right)}{\left(2y^2-x^2\right)^2},</span> 从而有 <span class="tex-math tex-display">y''\Big|_{\substack{x=0\\ y=-1\\ y'=0}}=-1&lt;0,\qquad y''\Big|_{\substack{x=-2\\ y=1\\ y'=0}}=1&gt;0.</span> 所以，<span class="tex-math">y(0)=-1</span> 为极大值，<span class="tex-math">y(-2)=1</span> 为极小值。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>过曲线 <span class="tex-math">y=\sqrt[3]{x}\ (x\geq 0)</span> 上的点 <span class="tex-math">A</span> 作切线，使得该切线与曲线及 <span class="tex-math">x</span> 轴所围成的平面图形的面积为 <span class="tex-math">\dfrac{3}{4}</span>。求点 <span class="tex-math">A</span> 的坐标。</p>
<p><strong>【解答】</strong> 设切点 <span class="tex-math">A</span> 的坐标为 <span class="tex-math">\left(t,\sqrt[3]{t}\right)</span>，曲线过 <span class="tex-math">A</span> 点的切线为 <span class="tex-math">y-\sqrt[3]{t}=\dfrac{1}{3\sqrt[3]{t^2}}(x-t)</span>。</p>
<p>令 <span class="tex-math">y=0</span>，可得切线与 <span class="tex-math">x</span> 轴交点的横坐标为 <span class="tex-math">x_0=-2t</span>. 因此平面图形的面积 <span class="tex-math">S=\triangle Ax_0t</span> 的面积 <span class="tex-math">-</span> 曲边梯形 <span class="tex-math">OtA</span> 的面积 <span class="tex-math tex-display">S=\frac{1}{2}\sqrt[3]{t}\cdot 3t-\int_0^t\sqrt[3]{x}\,\mathrm{d}x=\frac{3}{4}t\sqrt[3]{t}=\frac{3}{4}\Rightarrow t=1.</span> 所以 <span class="tex-math">A</span> 的坐标为 <span class="tex-math">(1,1)</span>。</p>
</dd>
</dl>
</div>

## 第二题（12 分）

<div class="exam-body" v-pre>
<p>计算定积分 <span class="tex-math">I=\displaystyle\int_{-\pi}^{\pi}\frac{x\sin x\cdot\arctan\mathrm{e}^x}{1+\cos^2x}\,\mathrm{d}x</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
I&amp;=\int_{-\pi}^{0}\frac{x\sin x\cdot\arctan\mathrm{e}^x}{1+\cos^2x}\,\mathrm{d}x+\int_0^{\pi}\frac{x\sin x\cdot\arctan\mathrm{e}^x}{1+\cos^2x}\,\mathrm{d}x\\
&amp;=\int_0^{\pi}\frac{x\sin x\cdot\arctan\mathrm{e}^{-x}}{1+\cos^2x}\,\mathrm{d}x+\int_0^{\pi}\frac{x\sin x\cdot\arctan\mathrm{e}^x}{1+\cos^2x}\,\mathrm{d}x\\
&amp;=\int_0^{\pi}\left(\arctan\mathrm{e}^{-x}+\arctan\mathrm{e}^x\right)\frac{x\sin x}{1+\cos^2x}\,\mathrm{d}x\\
&amp;=\frac{\pi}{2}\int_0^{\pi}\frac{x\sin x}{1+\cos^2x}\,\mathrm{d}x=\left(\frac{\pi}{2}\right)^2\int_0^{\pi}\frac{\sin x}{1+\cos^2x}\,\mathrm{d}x
=-\left(\frac{\pi}{2}\right)^2\arctan(\cos x)\Big|_0^{\pi}=\frac{\pi^3}{8}.
\end{align*}</span> （其中 <span class="tex-math">\arctan\mathrm{e}^{-x}+\arctan\mathrm{e}^x=\dfrac{\pi}{2}</span>，另外 <span class="tex-math tex-display">\int_0^{\pi}\frac{x\sin x}{1+\cos^2x}\,\mathrm{d}x=\int_0^{\pi}\frac{(\pi-u)\sin u}{1+\cos^2u}\,\mathrm{d}u=-\int_0^{\pi}\frac{x\sin x}{1+\cos^2x}\,\mathrm{d}x+\pi\int_0^{\pi}\frac{\sin x}{1+\cos^2x}\,\mathrm{d}x.</span> 这样可以得到第二个 <span class="tex-math">\dfrac{\pi}{2}</span>）</p>
</div>

## 第三题（12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处存在二阶导数 <span class="tex-math">f''(0)</span>，且 <span class="tex-math">\displaystyle\lim_{x\to0}\frac{f(x)}{x}=0</span>. 证明：级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\left|f\left(\frac{1}{n}\right)\right|</span> 收敛。</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处连续且 <span class="tex-math">\displaystyle\lim_{x\to0}\frac{f(x)}{x}=0</span>，则 <span class="tex-math tex-display">f(0)=\lim_{x\to0}f(x)=\lim_{x\to0}\frac{f(x)}{x}\cdot x=0,\quad f'(0)=\lim_{x\to0}\frac{f(x)-f(0)}{x-0}=0.</span> 应用洛必达法则，则有 <span class="tex-math">\displaystyle\lim_{x\to0}\frac{f(x)}{x^2}=\lim_{x\to0}\frac{f'(x)}{2x}=\lim_{x\to0}\frac{f'(x)-f'(0)}{2(x-0)}=\frac{1}{2}f''(0)</span>. 所以 <span class="tex-math tex-display">\lim_{x\to0}\frac{\left|f\left(\frac{1}{n}\right)\right|}{\frac{1}{n^2}}=\frac{1}{2}f''(0).</span> 由于 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{1}{n^2}</span> 收敛，所以 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\left|f\left(\frac{1}{n}\right)\right|</span> 收敛。</p>
</div>

## 第四题（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">|f(x)|\leq\pi,\ f'(x)\geq m&gt;0\ (a\leq x\leq b)</span>，证明： <span class="tex-math tex-display">\left|\int_a^b\sin f(x)\,\mathrm{d}x\right|\leq\frac{2}{m}.</span></p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">f'(x)\geq m&gt;0\ (a\leq x\leq b)</span>，所以 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[a,b]</span> 上严格单调增加，从而有反函数。设 <span class="tex-math">A=f(a),\ B=f(b)</span>，<span class="tex-math">\varphi</span> 是 <span class="tex-math">f</span> 的反函数，则 <span class="tex-math tex-display">0&lt;\varphi'(y)=\frac{1}{f'(x)}\leq\frac{1}{m},</span> 又 <span class="tex-math">|f(x)|\leq\pi</span>，则 <span class="tex-math">-\pi\leq A&lt;B\leq\pi</span>，所以 <span class="tex-math tex-display">\left|\int_a^b\sin f(x)\,\mathrm{d}x\right|\xlongequal{x=\varphi(y)}\left|\int_A^B\varphi'(y)\sin y\,\mathrm{d}y\right|\leq\int_0^{\pi}\frac{\sin y}{m}\,\mathrm{d}y=\frac{2}{m}.</span></p>
</div>

## 第五题（14 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\Sigma</span> 是一个光滑封闭曲面，方向朝外，给定第二型的曲面积分 <span class="tex-math tex-display">I=\iint_{\Sigma}\left(x^3-x\right)\,\mathrm{d}y\,\mathrm{d}z+\left(2y^3-y\right)\,\mathrm{d}z\,\mathrm{d}x+\left(3z^3-z\right)\,\mathrm{d}x\,\mathrm{d}y.</span> 试确定曲面 <span class="tex-math">\Sigma</span>，使得积分 <span class="tex-math">I</span> 的值最小，并求该最小值。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\Sigma</span> 围成的立体的体积为 <span class="tex-math">V</span>，则由高斯公式，有 <span class="tex-math tex-display">I=\iiint_V\left(3x^2+6y^2+9z^2-3\right)\,\mathrm{d}V=3\iiint_V\left(x^2+2y^2+3z^2-1\right)\,\mathrm{d}V.</span> 为了使得 <span class="tex-math">I</span> 达到最小，就是要求 <span class="tex-math">V</span> 使得 <span class="tex-math">x^2+2y^2+3z^2-1\leq0</span> 的最大空间区域，即 <span class="tex-math tex-display">V=\left\{(x,y,z)\mid x^2+2y^2+3z^2\leq1\right\}.</span> 所以 <span class="tex-math">V</span> 是一个椭球，<span class="tex-math">\Sigma</span> 是椭球 <span class="tex-math">V</span> 的表面时，积分 <span class="tex-math">I</span> 最小。</p>
<p>为了求该最小值，做变换 <span class="tex-math">x=u,\ y=v/\sqrt{2},\ z=w/\sqrt{3}</span>，<span class="tex-math">\dfrac{\partial(x,y,z)}{\partial(u,v,w)}=\dfrac{1}{\sqrt{6}}</span>， <span class="tex-math tex-display">\begin{align*}
I&amp;=\frac{3}{\sqrt{6}}\iiint\limits_{u^2+v^2+w^2\leq1}\left(u^2+v^2+w^2-1\right)\,\mathrm{d}V\\
&amp;=\frac{3}{\sqrt{6}}\int_0^{2\pi}\,\mathrm{d}\varphi\int_0^{\pi}\,\mathrm{d}\theta\int_0^1\left(r^2-1\right)r^2\sin\theta\,\mathrm{d}r=-\frac{4\sqrt{6}}{15}\pi.
\end{align*}</span></p>
</div>

## 第六题（14 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">I_a(r)=\displaystyle\int_C\frac{y\,\mathrm{d}x-x\,\mathrm{d}y}{\left(x^2+y^2\right)^a}</span>，其中 <span class="tex-math">a</span> 为常数，曲线 <span class="tex-math">C</span> 为椭圆 <span class="tex-math">x^2+xy+y^2=r^2</span>，取正向。求极限 <span class="tex-math">\displaystyle\lim_{r\to+\infty}I_a(r)</span>.</p>
<p><strong>【解答】</strong> 作变换 <span class="tex-math">x=\dfrac{u-v}{\sqrt{2}},\ y=\dfrac{u+v}{\sqrt{2}}</span>. 曲线 <span class="tex-math">C</span> 变为 <span class="tex-math">uOv</span> 平面上的 <span class="tex-math">\Gamma:\dfrac{3}{2}u^2+\dfrac{1}{2}v^2=r^2</span>，也是取正向且有 <span class="tex-math">x^2+y^2=u^2+v^2</span>，<span class="tex-math">y\,\mathrm{d}x-x\,\mathrm{d}y=v\,\mathrm{d}u-u\,\mathrm{d}v</span>， <span class="tex-math tex-display">I_a(r)=\int_{\Gamma}\frac{v\,\mathrm{d}u-u\,\mathrm{d}v}{\left(u^2+v^2\right)^a}.</span> 作变换 <span class="tex-math">u=\sqrt{\dfrac{2}{3}}r\cos\theta,\ v=\sqrt{2}r\sin\theta</span>，则有 <span class="tex-math">v\,\mathrm{d}u-u\,\mathrm{d}v=-\dfrac{2}{\sqrt{3}}r^2\,\mathrm{d}\theta</span>， <span class="tex-math tex-display">I_a(r)=-\frac{2r^{2(1-a)}}{\sqrt{3}}\int_0^{2\pi}\frac{\,\mathrm{d}\theta}{\left(2\cos^2\theta/3+2\sin^2\theta\right)^a}=-\frac{2r^2}{\sqrt{3}}J_a\text{（原文如此）},</span> 其中 <span class="tex-math">J_a=\displaystyle\int_0^{2\pi}\frac{\,\mathrm{d}\theta}{\left(2\cos^2\theta/3+2\sin^2\theta\right)^a}</span>，<span class="tex-math">0&lt;J_a&lt;+\infty</span>.</p>
<p>因此当 <span class="tex-math">a&gt;1</span> 和 <span class="tex-math">a&lt;1</span>，所求极限分别为 <span class="tex-math">0</span> 和 <span class="tex-math">-\infty</span>。当 <span class="tex-math">a=1</span>， <span class="tex-math tex-display">J_1=\int_0^{2\pi}\frac{\,\mathrm{d}\theta}{2\cos^2\theta/3+2\sin^2\theta}=\sqrt{3}\pi.</span> 所求极限为 <span class="tex-math tex-display">\lim_{r\to+\infty}I_a(r)=\begin{cases}0, &amp; a&gt;1,\\ -\infty, &amp; a&lt;1,\\ -2\pi, &amp; a=1.\end{cases}</span></p>
</div>

## 第七题（14 分）

<div class="exam-body" v-pre>
<p>判断级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{1+\frac{1}{2}+\cdots+\frac{1}{n}}{(n+1)(n+2)}</span> 的敛散性，若收敛，求其和。</p>
<p><strong>【解答】</strong> (1) 记 <span class="tex-math">a_n=1+\dfrac{1}{2}+\cdots+\dfrac{1}{n},\ u_n=\dfrac{a_n}{(n+1)(n+2)},\ n=1,2,\cdots</span>。</p>
<p>因为 <span class="tex-math">n</span> 充分大时 <span class="tex-math tex-display">0&lt;a_n=1+\frac{1}{2}+\cdots+\frac{1}{n}&lt;1+\int_1^n\frac{1}{x}\,\mathrm{d}x=1+\ln n&lt;\sqrt{n},</span> 所以 <span class="tex-math">u_n\leq\dfrac{\sqrt{n}}{(n+1)(n+2)}&lt;\dfrac{1}{n^{3/2}}</span>，而 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{1}{n^{3/2}}</span> 收敛，所以 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}u_n</span> 收敛。</p>
<p>(2) <span class="tex-math">a_k=1+\dfrac{1}{2}+\cdots+\dfrac{1}{k}\ (k=1,2,\cdots)</span>，则 <span class="tex-math tex-display">\begin{align*}
S_n&amp;=\sum_{k=1}^{n}\frac{1+\frac{1}{2}+\cdots+\frac{1}{k}}{(k+1)(k+2)}=\sum_{k=1}^{n}\frac{a_k}{(k+1)(k+2)}\\
&amp;=\sum_{k=1}^{n}\left(\frac{a_k}{k+1}-\frac{a_k}{k+2}\right)=\left(\frac{a_1}{2}-\frac{a_1}{3}\right)+\left(\frac{a_2}{3}-\frac{a_2}{4}\right)+\cdots+\left(\frac{a_{n-1}}{n}-\frac{a_{n-1}}{n+1}\right)+\left(\frac{a_n}{n+1}-\frac{a_n}{n+2}\right)\\
&amp;=\frac{1}{2}a_1+\frac{1}{3}\left(a_2-a_1\right)+\frac{1}{4}\left(a_3-a_2\right)+\cdots+\frac{1}{n+1}\left(a_n-a_{n-1}\right)-\frac{1}{n+1}a_n\\
&amp;=\left(\frac{1}{1\cdot2}+\frac{1}{2\cdot3}+\cdots+\frac{1}{n\cdot(n-1)}\right)-\frac{1}{n+2}a_n=1-\frac{1}{n}-\frac{1}{n+2}a_n.
\end{align*}</span> 因为 <span class="tex-math">0&lt;a_n&lt;1+\ln n</span>，所以 <span class="tex-math">0&lt;\dfrac{a_n}{n+2}&lt;\dfrac{1+\ln n}{n+2}</span> 且 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{1+\ln n}{n+2}=0</span>，所以 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{a_n}{n+2}=0</span>. 于是 <span class="tex-math">S=\displaystyle\lim_{n\to\infty}S_n=1-0-0=1</span>.</p>
</div>
