---
title: "第 1 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答"
---

# 第 1 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-01-final-nonmath) / [答案](/math/cmc/cmc-01-final-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-01-final-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（106 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-01-final-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-01-final-nonmath/cmc-01-final-nonmath.tex) · [🗂️ 原合集（第 66-67 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 361-367 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、计算下列各题（共 20 分，每小题各 5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求极限 <span class="tex-math">\displaystyle\lim_{n\to\infty}\sum_{k=1}^{n-1}\Bigl(1+\frac{k}{n}\Bigr)\sin\frac{k\pi}{n^2}</span>.</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">S_n=\displaystyle\sum_{k=1}^{n-1}\Bigl(1+\frac{k}{n}\Bigr)\sin\frac{k\pi}{n^2}</span>，则 <span class="tex-math tex-display">\begin{align*}
S_n&amp;=\sum_{k=1}^{n-1}\left(1+\frac{k}{n}\right)\left(\frac{k\pi}{n^2}+o\Bigl(\frac{1}{n^2}\Bigr)\right)\\
&amp;=\frac{\pi}{n^2}\sum_{k=1}^{n-1}k+\frac{\pi}{n^3}\sum_{k=1}^{n-1}k^2+o\Bigl(\frac{1}{n}\Bigr)\to\frac{\pi}{2}+\frac{\pi}{3}=\frac{5\pi}{6}.
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>计算 <span class="tex-math">\displaystyle\iint\limits_{\Sigma}\frac{ax\,\mathrm{d}y\,\mathrm{d}z+(z+a)^2\,\mathrm{d}x\,\mathrm{d}y}{\sqrt{x^2+y^2+z^2}}</span>，其中 <span class="tex-math">\Sigma</span> 为下半球面 <span class="tex-math">z=-\sqrt{a^2-y^2-x^2}</span> 的上侧，<span class="tex-math">a</span> 为大于 <span class="tex-math">0</span> 的常数.</p>
<p><strong>【解答】</strong> 将 <span class="tex-math">\Sigma</span>（或分片后）投影到相应坐标平面上化为二重积分逐块计算. <span class="tex-math tex-display">I_1=\frac{1}{a}\iint\limits_{\Sigma}ax\,\mathrm{d}y\,\mathrm{d}z=-2\iint\limits_{D_{yz}}\sqrt{a^2-(y^2+z^2)}\,\mathrm{d}y\,\mathrm{d}z,</span> 其中 <span class="tex-math">D_{yz}</span> 为 <span class="tex-math">yOz</span> 面上的半圆 <span class="tex-math">y^2+z^2\le a^2,\ z\le 0</span>. 用极坐标，得 <span class="tex-math tex-display">I_1=-2\int_{\pi}^{2\pi}\,\mathrm{d}\theta\int_0^a\sqrt{a^2-r^2}\,r\,\mathrm{d}r=-\frac{2}{3}\pi a^3.</span> <span class="tex-math tex-display">\begin{align*}
I_2&amp;=\frac{1}{a}\iint\limits_{\Sigma}(z+a)^2\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=\frac{1}{a}\iint\limits_{D_{xy}}\Bigl[a-\sqrt{a^2-(x^2+y^2)}\Bigr]^2\,\mathrm{d}x\,\mathrm{d}y,
\end{align*}</span> 其中 <span class="tex-math">D_{xy}</span> 为 <span class="tex-math">xOy</span> 平面上的圆域 <span class="tex-math">x^2+y^2\le a^2</span>. 由极坐标，得 <span class="tex-math tex-display">I_2=\frac{1}{a}\int_0^{2\pi}\,\mathrm{d}\theta\int_0^a\left(2a^2-2a\sqrt{a^2-r^2}-r^2\right)r\,\mathrm{d}r=\frac{\pi}{6}a^3.</span> 因此， <span class="tex-math tex-display">I=I_1+I_2=-\frac{\pi}{2}a^3.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>现要设计一个容积为 <span class="tex-math">V</span> 的一个圆柱体的容器. 已知上下两底的材料费为单位面积 <span class="tex-math">a</span> 元，而侧面的材料费为单位面积 <span class="tex-math">b</span> 元. 试给出最节省的设计方案：即高与上下底的直径之比为何值时所需费用最少？</p>
<p><strong>【解答】</strong> 设圆柱容器的高为 <span class="tex-math">h</span>，上下底的径为 <span class="tex-math">r</span>，则有 <span class="tex-math">\pi r^2h=V</span> 或 <span class="tex-math">h=\dfrac{V}{\pi r^2}</span>. 所需费用为 <span class="tex-math tex-display">F(r)=2a\pi r^2+2b\pi rh=2a\pi r^2+\frac{2bV}{r}.</span> 显然，<span class="tex-math">F'(r)=4a\pi r-\dfrac{2bV}{r^2}</span>.</p>
<p>令 <span class="tex-math">F'(r)=0</span>，也即 <span class="tex-math">r^3=\dfrac{bV}{2a\pi}</span>；这时高与底的直径之比为 <span class="tex-math tex-display">\frac{h}{2r}=\frac{V}{2\pi r^3}=\frac{a}{b}.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>已知 <span class="tex-math">f(x)</span> 在 <span class="tex-math">\left(\dfrac14,\dfrac12\right)</span> 内满足 <span class="tex-math">f'(x)=\dfrac{1}{\sin^3x+\cos^3x}</span>，求 <span class="tex-math">f(x)</span>.</p>
<p><strong>【解答】</strong> 由 <span class="tex-math tex-display">\sin^3x+\cos^3x=\frac{1}{\sqrt2}\cos\Bigl(\frac{\pi}{4}-x\Bigr)\Bigl[1+2\sin^2\Bigl(\frac{\pi}{4}-x\Bigr)\Bigr],</span> 得 <span class="tex-math tex-display">I=\sqrt2\int\frac{\,\mathrm{d}x}{\cos\bigl(\frac{\pi}{4}-x\bigr)\bigl[1+2\sin^2\bigl(\frac{\pi}{4}-x\bigr)\bigr]},</span> 令 <span class="tex-math">u=\dfrac{\pi}{4}-x</span>，得 <span class="tex-math tex-display">\begin{align*}
I&amp;=-\sqrt2\int\frac{\,\mathrm{d}u}{\cos u\,(1+2\sin^2u)}\\
&amp;=-\sqrt2\int\frac{\,\mathrm{d}\sin u}{\cos^2u\,(1+2\sin^2u)}\\
&amp;\xlongequal{\text{令 }t=\sin u}-\sqrt2\int\frac{\,\mathrm{d}t}{(1-t^2)(1+1t^2)}=-\frac{\sqrt2}{3}\left[\int\frac{\,\mathrm{d}t}{1-t^2}+\int\frac{2\,\mathrm{d}t}{1+2t^2}\right]\\
&amp;=-\frac{\sqrt2}{3}\left[\frac12\ln\left|\frac{1+t}{1-t}\right|+\sqrt2\arctan\sqrt2t\right]+C\\
&amp;=-\frac{\sqrt2}{6}\ln\left|\frac{1+\sin\bigl(\frac{\pi}{4}-x\bigr)}{1-\sin\bigl(\frac{\pi}{4}-x\bigr)}\right|-\frac23\arctan\Bigl(\sqrt2\sin\Bigl(\frac{\pi}{4}-x\Bigr)\Bigr)+C.
\end{align*}</span> （第三行中的 <span class="tex-math">(1+1t^2)</span> 原文如此，应为 <span class="tex-math">(1+2t^2)</span>.）</p>
</dd>
</dl>
</div>

## 二、（共 10 分，第（1）小题 4 分，第（2）小题 6 分）求下列极限：

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}n\left[\Bigl(1+\frac{1}{n}\Bigr)^n-e\right]</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\left(1+\frac1n\right)^n-e&amp;=e^{1-\frac{1}{2n}+o(\frac1n)}-e\\
&amp;=e\left[e^{-\frac{1}{2n}+o(\frac1n)}-1\right]\\
&amp;=e\left[\Bigl\{1-\frac{1}{2n}+o\Bigl(\frac1n\Bigr)\Bigr\}-1\right]=e\left[-\frac{1}{2n}+o\Bigl(\frac1n\Bigr)\right].
\end{align*}</span> 因此，<span class="tex-math">\displaystyle\lim_{n\to\infty}n\Bigl[\Bigl(1+\frac1n\Bigr)^n-e\Bigr]=-\frac{e}{2}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\left(\frac{a^{1/n}+b^{1/n}+c^{1/n}}{3}\right)^n</span>，其中 <span class="tex-math">a&gt;0,\ b&gt;0,\ c&gt;0</span>.</p>
<p><strong>【解答】</strong> 由泰勒公式有 <span class="tex-math tex-display">\begin{align*}
a^{1/n}&amp;=e^{\ln a/n}=1+\frac1n\ln a+o\Bigl(\frac1n\Bigr)\quad(n\to+\infty),\\
b^{1/n}&amp;=e^{\ln b/n}=1+\frac1n\ln b+o\Bigl(\frac1n\Bigr)\quad(n\to+\infty),\\
c^{1/n}&amp;=e^{\ln c/n}=1+\frac1n\ln c+o\Bigl(\frac1n\Bigr)\quad(n\to+\infty).
\end{align*}</span> 因此， <span class="tex-math tex-display">\frac13\left(a^{1/n}+b^{1/n}+c^{1/n}\right)=1+\frac1n\ln\sqrt[3]{abc}+o\Bigl(\frac1n\Bigr)\quad(n\to+\infty),</span> <span class="tex-math tex-display">\left(\frac{a^{1/n}+b^{1/n}+c^{1/n}}{3}\right)^n=\left[1+\frac1n\ln\sqrt[3]{abc}+o\Bigl(\frac1n\Bigr)\right]^n.</span> 令 <span class="tex-math">\alpha_n=\dfrac1n\ln\sqrt[3]{abc}+o\Bigl(\dfrac1n\Bigr)</span>，上式可改写成 <span class="tex-math tex-display">\left(\frac{a^{1/n}+b^{1/n}+c^{1/n}}{3}\right)^n=\left[(1+\alpha_n)^{1/\alpha_n}\right]^{n\alpha_n}.</span> 显然，<span class="tex-math">(1+\alpha_n)^{1/\alpha_n}\to e\ (n\to+\infty)</span>， <span class="tex-math tex-display">n\alpha_n\to\ln\sqrt[3]{abc}\quad(n\to+\infty),</span> 所以， <span class="tex-math tex-display">\lim_{n\to\infty}\left(\frac{a^{1/n}+b^{1/n}+c^{1/n}}{3}\right)^n=\sqrt[3]{abc}.</span></p>
</dd>
</dl>
</div>

## 三、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=1</span> 点附近有定义，且在 <span class="tex-math">x=1</span> 点可导，并已知 <span class="tex-math">f(1)=0,\ f'(1)=2</span>. 求 <span class="tex-math tex-display">\lim_{x\to0}\frac{f(\sin^2x+\cos x)}{x^2+x\tan x}.</span></p>
<p><strong>【解答】</strong> 由题设可知： <span class="tex-math tex-display">\lim_{y\to1}\frac{f(y)-f(1)}{y-1}=\lim_{y\to1}\frac{f(y)}{y-1}=f'(1)=2.</span> 令 <span class="tex-math">y=\sin^2x+\cos x</span>，那么当 <span class="tex-math">x\to0</span> 时， <span class="tex-math tex-display">y=\sin^2x+\cos x\to1,</span> 故由上式有 <span class="tex-math">\displaystyle\lim_{x\to0}\frac{f(\sin^2x+\cos x)}{\sin^2x+\cos x-1}=2</span>. <span class="tex-math tex-display">\begin{align*}
&amp;\lim_{x\to0}\frac{f(\sin^2x+\cos x)}{x^2+x\tan x}\\
={}&amp;\lim_{x\to0}\left(\frac{f(\sin^2x+\cos x)}{\sin^2x+\cos x-1}\times\frac{\sin^2x+\cos x-1}{x^2+x\tan x}\right)\\
={}&amp;2\lim_{x\to0}\frac{\sin^2x+\cos x-1}{x^2+x\tan x}=\frac12.
\end{align*}</span> <span style="color: red">【注】</span>最后一步的极限可用常规的办法——洛比达法则或泰劳展开——求出.</p>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,+\infty)</span> 上连续，并且无穷积分 <span class="tex-math">\displaystyle\int_0^{\infty}f(x)\,\mathrm{d}x</span> 收敛. 求 <span class="tex-math tex-display">\lim_{y\to+\infty}\frac{1}{y}\int_0^y xf(x)\,\mathrm{d}x.</span></p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\displaystyle\int_0^{+\infty}f(x)\,\mathrm{d}x=l</span>，并令 <span class="tex-math tex-display">F(x)=\int_0^x f(t)\,\mathrm{d}t,\quad\text{则}\quad F'(x)=f(x),</span> 并有 <span class="tex-math">\displaystyle\lim_{x\to+\infty}F(x)=l</span>.</p>
<p>对于任意的 <span class="tex-math">y&gt;0</span>，有 <span class="tex-math tex-display">\begin{align*}
\frac1y\int_0^y xf(x)\,\mathrm{d}x&amp;=\frac1y\int_0^y x\,\mathrm{d}F(x)\\
&amp;=\frac1y\,xF(x)\Big|_{x=0}^{x=y}-\frac1y\int_0^yF(x)\,\mathrm{d}x\\
&amp;=F(y)-\frac1y\int_0^yF(x)\,\mathrm{d}x.
\end{align*}</span> 根据洛比达法则和变上限积分的求导公式，不难看出 <span class="tex-math tex-display">\lim_{y\to+\infty}\frac1y\int_0^yF(x)\,\mathrm{d}x=\lim_{y\to+\infty}F(y)=l.</span> 因此，<span class="tex-math">\displaystyle\lim_{y\to+\infty}\frac1y\int_0^y xf(x)\,\mathrm{d}x=l-l=0</span>.</p>
</div>

## 五、（共 12 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上连续，在 <span class="tex-math">(0,1)</span> 内可微，且 <span class="tex-math">f(0)=f(1)=0,\ f\bigl(\frac12\bigr)=1</span>. 证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>存在一个 <span class="tex-math">\xi\in\left(\dfrac12,1\right)</span> 使得 <span class="tex-math">f(\xi)=\xi</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>存在一个 <span class="tex-math">\eta\in(0,\xi)</span> 使得 <span class="tex-math">f'(\eta)=f(\eta)-\eta+1</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 令 <span class="tex-math">F(x)=f(x)-x</span>，则 <span class="tex-math">F(x)</span> 在 <span class="tex-math">[0,1]</span> 上连续，且有 <span class="tex-math">F\left(\dfrac12\right)=\dfrac12&gt;0,\ F(1)=-1&lt;0</span>，所以，存在一个 <span class="tex-math">\xi\in\left(\dfrac12,1\right)</span>，使得 <span class="tex-math">F(\xi)=0</span>，即 <span class="tex-math">f(\xi)=\xi</span>.</p>
<p>(2) 令 <span class="tex-math">G(x)=e^{-x}[f(x)-x]</span>，那么 <span class="tex-math">G(0)=G(\xi)=0</span>. 这样，存在一个 <span class="tex-math">\eta\in(0,\xi)</span>，使得 <span class="tex-math">G'(\eta)=0</span>，即 <span class="tex-math tex-display">G'(\eta)=e^{-\eta}[f'(\eta)-1]-e^{-\eta}[f(\eta)-\eta]=0.</span> 也即 <span class="tex-math">f'(\eta)=f(\eta)-\eta+1</span>.</p>
</div>

## 六、（14 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n&gt;1</span> 为整数，<span class="tex-math">F(x)=\displaystyle\int_0^x e^{-t}\Bigl(1+\frac{t}{1!}+\frac{t^2}{2!}+\dots+\frac{t^n}{n!}\Bigr)\,\mathrm{d}t</span>. 证明：方程 <span class="tex-math">F(x)=\dfrac{n}{2}</span> 在 <span class="tex-math">\left(\dfrac{n}{2},n\right)</span> 内至少有一个根.</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math tex-display">e^{-t}\left(1+\frac{t}{1!}+\frac{t^2}{2!}+\dots+\frac{t^n}{n!}\right)&lt;1,\quad\forall t&gt;0,</span> 故有 <span class="tex-math tex-display">F\left(\frac{n}{2}\right)=\int_0^{\frac{n}{2}}e^{-t}\left(1+\frac{t}{1!}+\frac{t^2}{2!}+\dots+\frac{t^n}{n!}\right)\,\mathrm{d}t&lt;\frac{n}{2}.</span> 下面只需证明 <span class="tex-math">F(n)&gt;\dfrac{n}{2}</span> 即可. 由于 <span class="tex-math tex-display">\begin{align*}
F(n)&amp;=\int_0^n e^{-t}\left(1+\frac{t}{1!}+\frac{t^2}{2!}+\dots+\frac{t^n}{n!}\right)\,\mathrm{d}t\\
&amp;=-\int_0^n\left(1+\frac{t}{1!}+\frac{t^2}{2!}+\dots+\frac{t^n}{n!}\right)\,\mathrm{d}e^{-t}\\
&amp;=1-e^{-n}\left(1+\frac{n}{1!}+\frac{n^2}{2!}+\dots+\frac{n^n}{n!}\right)\\
&amp;\qquad+\int_0^n e^{-t}\left(1+\frac{t}{1!}+\frac{t^2}{2!}+\dots+\frac{t^{n-1}}{(n-1)!}\right)\,\mathrm{d}t,
\end{align*}</span> 由此推出 <span class="tex-math tex-display">\begin{align*}
F(n)&amp;=\int_0^n e^{-t}\left(1+\frac{t}{1!}+\frac{t^2}{2!}+\dots+\frac{t^n}{n!}\right)\,\mathrm{d}t\\
&amp;=1-e^{-n}\left(1+\frac{n}{1!}+\frac{n^2}{2!}+\dots+\frac{n^n}{n!}\right)\\
&amp;\qquad+1-e^{-n}\left(1+\frac{n}{1!}+\frac{n^2}{2!}+\dots+\frac{n^{n-1}}{(n-1)!}\right)\\
&amp;\qquad+\dots+1-e^{-n}\left(1+\frac{n}{1!}\right)+1-e^{-n}.
\end{align*}</span> 记 <span class="tex-math">a_i=\dfrac{n^i}{i!}</span>，那么 <span class="tex-math">a_0=1&lt;a_1&lt;a_2&lt;\dots&lt;a_n</span>. 观察下面的方阵 <span class="tex-math tex-display">\begin{align*}
&amp;\begin{pmatrix}
a_0 &amp; 0 &amp; \cdots &amp; 0\\
a_0 &amp; a_1 &amp; \cdots &amp; 0\\
\dots &amp; \dots &amp; \ddots &amp; 0\\
a_0 &amp; a_1 &amp; \cdots &amp; a_n
\end{pmatrix}
+
\begin{pmatrix}
a_0 &amp; a_1 &amp; \cdots &amp; a_n\\
0 &amp; a_1 &amp; \cdots &amp; a_n\\
0 &amp; \dots &amp; \ddots &amp; \dots\\
0 &amp; 0 &amp; 0 &amp; a_n
\end{pmatrix}\\
={}&amp;\begin{pmatrix}
2a_0 &amp; a_1 &amp; \cdots &amp; a_n\\
a_0 &amp; 2a_1 &amp; \cdots &amp; a_n\\
\dots &amp; \dots &amp; \dots &amp; \dots\\
a_0 &amp; a_1 &amp; \cdots &amp; 2a_n
\end{pmatrix}.
\end{align*}</span> 整个矩阵的所有元素之和为 <span class="tex-math tex-display">\begin{align*}
&amp;(n+2)(1+a_1+a_2+\cdots+a_n)\\
={}&amp;(n+2)\left(1+\frac{n}{1!}+\frac{n^2}{2!}+\dots+\frac{n^n}{n!}\right).
\end{align*}</span> 基于上述观察，由（*）式我们便得到 <span class="tex-math tex-display">\begin{align*}
F(n)&amp;&gt;n+1-\frac{(n+2)}{2}e^{-n}\left(1+\frac{n}{1!}+\frac{n^2}{2!}+\dots+\frac{n^n}{n!}\right)\\
&amp;&gt;n+1-\frac{(n+2)}{2}=\frac{n}{2}.
\end{align*}</span></p>
</div>

## 七、（12 分）

<div class="exam-body" v-pre>
<p>是否存在 <span class="tex-math">\mathbb{R}^1</span> 中的可微函数 <span class="tex-math">f(x)</span> 使得 <span class="tex-math">f(f(x))=1+x^2+x^4-x^3-x^5</span>？若存在，请给出一个例子；若不存在，请给出证明.</p>
<p><strong>【解答】</strong> <strong>【思路一】</strong>：不存在. 假设存在 <span class="tex-math">\mathbb{R}^1</span> 中的可微函数 <span class="tex-math">f(x)</span> 使得 <span class="tex-math tex-display">f(f(x))=1+x^2+x^4-x^3-x^5.</span> 考虑方程 <span class="tex-math">f(f(x))=x</span>，即 <span class="tex-math tex-display">1+x^2+x^4-x^3-x^5=x,\quad\text{或}\quad(x-1)(x^4+x^2+1)=0.</span> 此方程有惟一实数根 <span class="tex-math">x=1</span>，即 <span class="tex-math">f(f(x))</span> 有惟一不动点 <span class="tex-math">x=1</span>.</p>
<p>下面说明 <span class="tex-math">x=1</span> 也是 <span class="tex-math">f(x)</span> 的不动点.</p>
<p>事实上，令 <span class="tex-math">f(1)=t</span>，则 <span class="tex-math tex-display">f(t)=f(f(1))=1,\quad f(f(t))=f(1)=t,</span> 因此 <span class="tex-math">t=1</span>. 如所需. 记 <span class="tex-math">g(x)=f(f(x))</span>，则一方面， <span class="tex-math tex-display">\bigl[g(x)\bigr]'=\bigl[f(f(x))\bigr]'\Rightarrow g'(1)=\bigl(f'(1)\bigr)^2\ge0.</span> 另一方面， <span class="tex-math tex-display">\begin{align*}
g'(x)&amp;=\left(1+x^2+x^4-x^3-x^5\right)'\\
&amp;=2x+4x^3-3x^2-5x^4,
\end{align*}</span> 从而 <span class="tex-math">g'(1)=-2</span>. 矛盾. 所以，不存在 <span class="tex-math">\mathbb{R}^1</span> 中的可微函数 <span class="tex-math">f(x)</span> 使得 <span class="tex-math tex-display">f(f(x))=1+x^2+x^4-x^3-x^5.</span></p>
<p><strong>【思路二】</strong>：满足条件的函数不存在. 理由如下：</p>
<p>首先，不存在 <span class="tex-math">x_k\to+\infty</span>，使 <span class="tex-math">f(x_k)</span> 有界，否则 <span class="tex-math tex-display">f(f(x_k))=1+x_k^2+x_k^4-x_k^3-x_k^5</span> 有界，矛盾. 因此 <span class="tex-math">\displaystyle\lim_{x\to+\infty}f(x)=\infty</span>. 从而由连续函数的介值性有 <span class="tex-math">\displaystyle\lim_{x\to+\infty}f(x)=+\infty</span> 或 <span class="tex-math">\displaystyle\lim_{x\to+\infty}f(x)=-\infty</span>.</p>
<p>若 <span class="tex-math">\displaystyle\lim_{x\to+\infty}f(x)=+\infty</span>，则 <span class="tex-math tex-display">\lim_{x\to+\infty}f(f(x))=\lim_{y\to+\infty}f(y)=-\infty,\ \text{矛盾}.</span> 若 <span class="tex-math">\displaystyle\lim_{x\to+\infty}f(x)=-\infty</span>，则 <span class="tex-math tex-display">\lim_{x\to+\infty}f(f(x))=\lim_{y\to-\infty}f(y)=+\infty,\ \text{矛盾}.</span> 因此，无论哪种情况都不可能.</p>
</div>

## 八、（12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,\infty)</span> 上一致连续，且对于固定的 <span class="tex-math">x\in[0,\infty)</span>，当自然数 <span class="tex-math">n\to\infty</span> 时 <span class="tex-math">f(x+n)\to0</span>. 证明函数序列 <span class="tex-math">\{f(x+n):n=1,2,\dots\}</span> 在 <span class="tex-math">[0,1]</span> 上一致收敛于 <span class="tex-math">0</span>.</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,\infty)</span> 上一致连续，故对于任意给定的 <span class="tex-math">\varepsilon&gt;0</span>，存在一个 <span class="tex-math">\delta&gt;0</span> 使得 <span class="tex-math tex-display">\left|f(x_1)-f(x_2)\right|&lt;\frac{\varepsilon}{2},\quad\text{只要}\ \left|x_1-x_2\right|&lt;\delta\quad(x_1\ge0,\ x_2\ge0).</span> 取一个充分大的自然数 <span class="tex-math">m</span>，使得 <span class="tex-math">m&gt;\delta^{-1}</span>，并在 <span class="tex-math">[0,1]</span> 中取 <span class="tex-math">m</span> 个点： <span class="tex-math tex-display">x_1=0&lt;x_2&lt;\dots&lt;x_m=1,</span> 其中 <span class="tex-math">x_j=\dfrac{j}{m}\ (j=1,2,\dots,m)</span>. 这样，对于每一个 <span class="tex-math">j</span>， <span class="tex-math tex-display">\left|x_{j+1}-x_j\right|=\frac{1}{m}&lt;\delta.</span></p>
<p>又由于 <span class="tex-math">\displaystyle\lim_{n\to\infty}f(x+n)=0</span>，故对于每一个 <span class="tex-math">x_j</span>，存在一个 <span class="tex-math">N_j</span> 使得 <span class="tex-math">\left|f(x_j+n)\right|&lt;\dfrac{\varepsilon}{2}</span>，只要 <span class="tex-math">n&gt;N_j</span>，这里的 <span class="tex-math">\varepsilon</span> 是前面给定的.</p>
<p>令 <span class="tex-math">N=\max\{N_1,\dots,N_m\}</span>，那么只要 <span class="tex-math">n&gt;N</span>，则 <span class="tex-math tex-display">\left|f(x_j+n)\right|&lt;\frac{\varepsilon}{2},</span> 其中 <span class="tex-math">j=1,2,\dots,m</span>. 设 <span class="tex-math">x\in[0,1]</span> 是任意一点，这时总有一个 <span class="tex-math">x_j</span> 使得 <span class="tex-math">x\in[x_j,x_{j+1}]</span>.</p>
<p>由 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,+\infty)</span> 上一致连续性及 <span class="tex-math">\left|x-x_j\right|&lt;\delta</span>，可知， <span class="tex-math tex-display">\left|f(x_j+n)-f(x+n)\right|&lt;\frac{\varepsilon}{2}\quad(\forall n=1,2,\dots);</span> 另一方面，只要 <span class="tex-math">n&gt;N</span>，则 <span class="tex-math">\left|f(x_j+n)\right|&lt;\dfrac{\varepsilon}{2}</span>.</p>
<p>这样，由后面证得的两个式子就得到：只要 <span class="tex-math tex-display">n&gt;N,\ x\in[0,1],\quad\text{则}\quad\left|f(x+n)\right|&lt;\varepsilon,</span> 注意到这里的 <span class="tex-math">N</span> 的选取与点 <span class="tex-math">x</span> 无关，这就证实了函数序列 <span class="tex-math">\{f(x+n):n=1,2,\dots\}</span> 在 <span class="tex-math">[0,1]</span> 上一致收敛于 <span class="tex-math">0</span>.</p>
</div>
