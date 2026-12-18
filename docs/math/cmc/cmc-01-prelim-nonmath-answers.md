---
title: "第 1 届全国大学生数学竞赛初赛（非数学类）试卷参考解答"
---

# 第 1 届全国大学生数学竞赛初赛（非数学类）试卷参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-01-prelim-nonmath) / **答案** / [试题+答案](/math/cmc/cmc-01-prelim-nonmath-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-01-prelim-nonmath-answers.pdf) · [⬇️ 下载 PDF（82 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-01-prelim-nonmath-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-01-prelim-nonmath/cmc-01-prelim-nonmath.tex) · [🗂️ 原合集（第 16 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 158-163 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（本题共 4 个小题，每题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>令 <span class="tex-math">\sqrt{1-x-y}=u</span>，<span class="tex-math">1+\dfrac{y}{x}=v</span>，解得 <span class="tex-math">x=\dfrac{1-u^2}{v}</span>，<span class="tex-math">y=\dfrac{(1-u^2)(v-1)}{v}</span>， <span class="tex-math tex-display">D_{uv}=\bigl\{(u,v)\mid 0&lt;u\le 1,\ 1\le v&lt;+\infty\bigr\},</span> <span class="tex-math tex-display">\frac{\partial(x,y)}{\partial(u,v)}=
\begin{vmatrix}
\dfrac{\partial x}{\partial u} &amp; \dfrac{\partial x}{\partial v}\\[2mm]
\dfrac{\partial y}{\partial u} &amp; \dfrac{\partial y}{\partial v}
\end{vmatrix}
=\begin{vmatrix}
-\dfrac{2u}{v} &amp; -\dfrac{1-u^2}{v^2}\\[3mm]
-\dfrac{2u(v-1)}{v} &amp; \dfrac{1-u^2}{v^2}
\end{vmatrix}
=\frac{2u(u^2-1)}{v^2},</span> <span class="tex-math tex-display">\left|\frac{\partial(x,y)}{\partial(u,v)}\right|=\frac{2u(1-u^2)}{v^2},\qquad
\frac{(x+y)\ln\left(1+\dfrac{y}{x}\right)}{\sqrt{1-x-y}}=\frac{(1-u^2)\ln v}{u},</span> 所以由二重积分换元法的积分变换公式，原积分也就等于 <span class="tex-math tex-display">\begin{align*}
\iint\limits_D \frac{(x+y)\ln\left(1+\dfrac{y}{x}\right)}{\sqrt{1-x-y}}\,\mathrm{d}x\,\mathrm{d}y
&amp;=2\iint\limits_{D_{uv}}(1-u^2)^2\cdot\frac{\ln v}{v^2}\,\mathrm{d}u\,\mathrm{d}v\\
&amp;=2\int_0^1(1-u^2)^2\,\mathrm{d}u\int_1^{+\infty}\frac{\ln v}{v^2}\,\mathrm{d}v=2\cdot\frac{8}{15}\cdot 1=\frac{16}{15}.
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>令 <span class="tex-math">A=\displaystyle\int_0^2 f(x)\,\mathrm{d}x</span>，<span class="tex-math">f(x)=3x^2-2-A</span>， <span class="tex-math tex-display">\int_0^2\left(3x^2-2-A\right)\,\mathrm{d}x=\Bigl[x^3-2x-Ax\Bigr]_0^2=8-4-2A=4-2A,</span> 所以 <span class="tex-math">A=4-2A\Rightarrow A=\dfrac{4}{3}</span>，代入所设函数表达式，得 <span class="tex-math tex-display">f(x)=3x^2-2-A=3x^2-2-\frac{4}{3}=3x^2-\frac{10}{3}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>曲面在任意点 <span class="tex-math">(x,y,z)</span> 处的法向量可以取为 <span class="tex-math">\vec n_S=\left(f'_x,f'_y,-1\right)=(x,2y,-1)</span>。平面 <span class="tex-math">\pi:2x+2y-z=0</span> 的法向量为 <span class="tex-math">\vec n_\pi=(2,2,-1)</span>。于切平面的法向量与平面 <span class="tex-math">\pi</span> 的法向量平行，也就有 <span class="tex-math tex-display">\vec n_S\,/\!/\,\vec n_\pi=(x,2y,-1)\,/\!/\,(2,2,-1),</span> 所以 <span class="tex-math">\dfrac{x}{2}=\dfrac{2y}{2}=\dfrac{-1}{-1}</span>，即 <span class="tex-math">\dfrac{x}{2}=y=1</span>，得 <span class="tex-math">x=2</span>，<span class="tex-math">y=1</span>， <span class="tex-math tex-display">z(2,1)=\left.\left(\frac{x^2}{2}+y^2-2\right)\right|_{(2,1)}=2+1-2=1.</span> 因此，所求的平面即为经过点 <span class="tex-math">(2,1,1)</span>，法向量为 <span class="tex-math">\vec n_S=(2,2,-1)</span> 的平面，于是有平面的点法式方程，有 <span class="tex-math">2(x-2)+2(y-1)-(z-1)=0</span>，展开化简后有 <span class="tex-math">2x+2y-z-5=0</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>对等式两端分别关于 <span class="tex-math">x</span> 求导数，<span class="tex-math">e^{f(y)}+xe^{f(y)}f'(y)y'(x)=e^y\cdot y'(x)\ln 29</span>。因为 <span class="tex-math">xe^{f(y)}=e^y\ln 29</span>，所以 <span class="tex-math tex-display">y'(x)=\frac{e^{f(y)}}{\bigl[1-f'(y)\bigr]e^y\ln 29},</span> <span class="tex-math tex-display">\begin{align*}
\frac{\mathrm{d}^2y}{\mathrm{d}x^2}&amp;=\bigl[y'(x)\bigr]'=\left[\frac{e^{f(y)}}{e^y\bigl[1-f'(y)\bigr]\ln 29}\right]'_x\\
&amp;=\frac{\left(e^{f(y)}\right)'\cdot e^y\bigl[1-f'(y)\bigr]-e^{f(y)}\cdot\Bigl\{e^y\bigl[1-f'(y)\bigr]\Bigr\}'_x}{e^{2y}\bigl[1-f'(y)\bigr]^2\ln 29}\\
&amp;=\Bigl\{e^{f(y)}\cdot f'(y)\cdot y'(x)\cdot e^y\bigl[1-f'(y)\bigr]\\
&amp;\qquad-e^{f(y)}\cdot e^yy'(x)\bigl[1-f'(y)-f''(y)\bigr]\Bigr\}\Big/\Bigl\{e^{2y}\bigl[1-f'(y)\bigr]^2\ln 29\Bigr\}\\
&amp;=\frac{e^{f(y)}y'(x)\cdot\bigl\{2f'(y)-f'^2(y)-1+f''(y)\bigr\}}{e^y\bigl[1-f'(y)\bigr]^2\ln 29}.
\end{align*}</span> 代入一阶导数表达式 <span class="tex-math">y'(x)=\dfrac{e^{f(y)}}{\bigl[1-f'(y)\bigr]e^y\ln 29}</span>，有 <span class="tex-math tex-display">y''=\frac{e^{2f(y)}\bigl\{2f'(y)-f'^2(y)-1+f''(y)\bigr\}}{e^{2y}\bigl[1-f'(y)\bigr]^3\ln^2 29}.</span> 由原等式 <span class="tex-math">xe^{f(y)}=e^y\ln 29</span> 可以推得 <span class="tex-math">\dfrac{e^{2f(y)}}{e^{2y}\ln^2 29}=\left(\dfrac{e^{f(y)}}{e^y\ln 29}\right)^2=\dfrac{1}{x^2}</span>，所以 <span class="tex-math tex-display">y''=\frac{2f'(y)-f'^2(y)-1+f''(y)}{x^2\bigl[1-f'(y)\bigr]^3}=\frac{-[1-f'(y)]^2+f''(y)}{x^2[1-f'(y)]^3}.</span></p>
</dd>
</dl>
</div>

## 第二题（5 分）

<div class="exam-body" v-pre>
<p>原式 <span class="tex-math">=\displaystyle\lim_{x\to 0}e^{\frac{e}{x}\ln\left(\frac{e^x+e^{2x}+\cdots+e^{nx}}{n}\right)}=e^{\lim\limits_{x\to 0}\frac{e}{x}\ln\left(\frac{e^x+e^{2x}+\cdots+e^{nx}}{n}\right)}</span>.</p>
<p>由洛必达法则，有 <span class="tex-math tex-display">\begin{align*}
&amp;\lim_{x\to 0}\frac{e\bigl[\ln(e^x+e^{2x}+\cdots+e^{nx})-\ln n\bigr]}{x}=\lim_{x\to 0}\frac{e(e^x+2e^x+\cdots+ne^{nx})}{e^x+e^{2x}+\cdots+e^{nx}}\\
={}&amp;\frac{e(1+2+\cdots+n)}{n}=\frac{n+1}{2}e,
\end{align*}</span> 于是 <span class="tex-math">\displaystyle\lim_{x\to 0}\left(\frac{e^x+e^{2x}+\cdots+e^{nx}}{n}\right)^{\frac{e}{x}}=e^{\frac{n+1}{2}e}</span>.</p>
</div>

## 第三题（15 分）

<div class="exam-body" v-pre>
<p>由题设，知 <span class="tex-math">f(0)=0</span>，<span class="tex-math">g(0)=0</span>. 令 <span class="tex-math">u=xt</span>，得 <span class="tex-math">g(x)=\dfrac{\int_0^x f(u)\,\mathrm{d}u}{x}\ (x\ne 0)</span>， <span class="tex-math tex-display">g'(x)=\frac{xf(x)-\int_0^x f(u)\,\mathrm{d}u}{x^2}\quad(x\ne 0).</span> 由导数定义有 <span class="tex-math">g'(0)=\displaystyle\lim_{x\to 0}\frac{\int_0^x f(u)du}{x^2}=\lim_{x\to 0}\frac{f(x)}{2x}=\frac{A}{2}</span>. 由于 <span class="tex-math tex-display">\begin{align*}
\lim_{x\to 0}g'(x)&amp;=\lim_{x\to 0}\frac{xf(x)-\int_0^x f(u)du}{x^2}\\
&amp;=\lim_{x\to 0}\frac{f(x)}{x}-\lim_{x\to 0}\frac{\int_0^x f(u)du}{x^2}=A-\frac{A}{2}=\frac{A}{2}=g'(0),
\end{align*}</span> 从而知 <span class="tex-math">g'(x)</span> 在 <span class="tex-math">x=0</span> 处连续.</p>
</div>

## 第四题（15 分）

<div class="exam-body" v-pre>
<p><strong>【参考证法一】</strong>由于区域 <span class="tex-math">D</span> 为一正方形，可以直接用对坐标曲线积分的计算法计算. <span class="tex-math tex-display">\begin{align*}
\text{左边}&amp;=\int_0^\pi\pi e^{\sin y}\,\mathrm{d}y-\int_\pi^0\pi e^{-\sin x}\,\mathrm{d}x=\pi\int_0^\pi\left(e^{\sin x}+e^{-\sin x}\right)\,\mathrm{d}x,\\
\text{右边}&amp;=\int_0^\pi\pi e^{-\sin y}dy-\int_\pi^0\pi e^{\sin x}dx=\pi\int_0^\pi\left(e^{\sin x}+e^{-\sin x}\right)\,\mathrm{d}x,
\end{align*}</span> 所以 <span class="tex-math">\displaystyle\oint\limits_L xe^{\sin y}\,\mathrm{d}y-ye^{-\sin x}\,\mathrm{d}x=\oint\limits_L xe^{-\sin y}\,\mathrm{d}y-ye^{\sin x}\,\mathrm{d}x</span>.</p>
<p>由于 <span class="tex-math">e^{\sin x}+e^{-\sin x}\ge 2+\sin^2x</span>， <span class="tex-math tex-display">\oint\limits_L xe^{\sin y}\,\mathrm{d}y-ye^{-\sin x}\,\mathrm{d}x=\pi\int_0^\pi\left(e^{\sin x}+e^{-\sin x}\right)\,\mathrm{d}x\ge\frac{5}{2}\pi^2.</span></p>
<p><strong>【参考证法二】</strong>(1) 根据格林公式，有 <span class="tex-math tex-display">\begin{align*}
\oint\limits_L xe^{\sin y}\,\mathrm{d}y-ye^{-\sin x}\,\mathrm{d}x&amp;=\iint\limits_D\left(e^{\sin y}+e^{-\sin x}\right)\,\mathrm{d}\sigma,\\
\oint\limits_L xe^{-\sin y}\,\mathrm{d}y-ye^{\sin x}\,\mathrm{d}x&amp;=\iint\limits_D\left(e^{-\sin y}+e^{\sin x}\right)\,\mathrm{d}\sigma.
\end{align*}</span> 因为关于 <span class="tex-math">y=x</span> 对称，所以 <span class="tex-math tex-display">\iint\limits_D\left(e^{\sin y}+e^{-\sin x}\right)\,\mathrm{d}\sigma=\iint\limits_D\left(e^{-\sin y}+e^{\sin x}\right)\,\mathrm{d}\sigma,</span> 故 <span class="tex-math tex-display">\oint\limits_L xe^{\sin y}\,\mathrm{d}y-ye^{-\sin x}\,\mathrm{d}x=\oint\limits_L xe^{-\sin y}\,\mathrm{d}y-ye^{\sin x}\,\mathrm{d}x.</span> (2) 由 <span class="tex-math">e^t+e^{-t}=2\displaystyle\sum_{n=0}^\infty\frac{t^{2n}}{(2n)!}\ge 2+t^2</span>， <span class="tex-math tex-display">\oint\limits_L xe^{\sin y}\,\mathrm{d}y-ye^{-\sin x}\,\mathrm{d}x=\iint\limits_D\left(e^{\sin y}+e^{-\sin x}\right)\,\mathrm{d}\sigma=\iint\limits_D\left(e^{\sin x}+e^{-\sin x}\right)d\delta\ge\frac{5}{2}\pi^2.</span></p>
</div>

## 第五题（10 分）

<div class="exam-body" v-pre>
<p><strong>【参考解法】</strong>根据二阶线性非齐次微分方程解的结构的有关知识，由题设可知：<span class="tex-math">e^{2x}</span> 与 <span class="tex-math">e^{-x}</span> 是相应齐次方程两个线性无关的解，且 <span class="tex-math">xe^x</span> 是非齐次的一个特解. 因此可以用下述两种解法。</p>
<p><strong>【解法一】</strong>：故此方程式 <span class="tex-math">y''-y'-2y=f(x)</span>。将 <span class="tex-math">y=xe^x</span> 代入上式，得 <span class="tex-math tex-display">f(x)=(xe^x)''-(xe^x)'-2xe^x=2e^x+xe^x-e^x-xe^x-2xe^x=e^x-2xe^x,</span> 因此所求方程为 <span class="tex-math">y''-y'-2y=e^x-2xe^x</span>.</p>
<p><strong>【解法二】</strong>故 <span class="tex-math">y=xe^x+c_1e^{2x}+c_2e^{-x}</span>，是所求方程的通解，由 <span class="tex-math tex-display">y'=e^x+xe^x+2c_1e^{2x}-c_2e^{-x},\quad y''=4c_1e^{2x}+c_2e^{-x}+2e^x+xe^x,</span> 消去 <span class="tex-math">c_1,c_2</span> 得所求方程为 <span class="tex-math">y''-y'-2y=e^x-2xe^x</span>.</p>
</div>

## 第六题（10 分）

<div class="exam-body" v-pre>
<p>因抛物线过原点，故 <span class="tex-math">c=1</span>，由题设有 <span class="tex-math tex-display">\int_0^1(ax^2+bx)dx=\frac{a}{3}+\frac{b}{2}=\frac{1}{3}.\ \text{即}\ b=\frac{2}{3}(1-a),</span> <span class="tex-math tex-display">\begin{align*}
\text{而 }V&amp;=\pi\int_0^1(ax^2+bx)^2dx=\pi\Bigl[\frac{1}{5}a^2+\frac{1}{2}ab+\frac{1}{3}b^2\Bigr]\\
&amp;=\pi\Bigl[\frac{1}{5}a^2+\frac{1}{3}a(1-a)+\frac{1}{3}\cdot\frac{4}{9}(1-a)^2\Bigr].
\end{align*}</span> 令 <span class="tex-math">\dfrac{dv}{da}=\pi\Bigl[\dfrac{2}{5}a+\dfrac{1}{3}-\dfrac{2}{3}a-\dfrac{8}{27}(1-a)\Bigr]=0</span>，得 <span class="tex-math">a=-\dfrac{5}{4}</span>，代入 <span class="tex-math">b</span> 的表达式得 <span class="tex-math">b=\dfrac{3}{2}</span>. 所以 <span class="tex-math">y\ge 0</span>。</p>
<p>又因 <span class="tex-math">\left.\dfrac{d^2v}{da^2}\right|_{a=-\frac{5}{4}}=\pi\Bigl[\dfrac{2}{5}-\dfrac{2}{3}+\dfrac{8}{27}\Bigr]=\dfrac{4}{135}\pi&gt;0</span> 及实际情况，当 <span class="tex-math">a=-\dfrac{5}{4}</span>，<span class="tex-math">b=\dfrac{3}{2}</span>，<span class="tex-math">c=1</span> 时，体积最小.</p>
</div>

## 第七题（15 分）

<div class="exam-body" v-pre>
<p>先解一阶常系数微分方程 <span class="tex-math">u_n'(x)-u_n(x)=x^{n-1}e^x</span>，通解为 <span class="tex-math tex-display">u_n(x)=e^{\int\,\mathrm{d}x}\left(\int x^{n-1}e^xe^{-\int\,\mathrm{d}x}\,\mathrm{d}x+c\right)=e^x\left(\frac{x^n}{n}+c\right).</span> 由条件 <span class="tex-math">u_n(1)=\dfrac{e}{n}</span>，得 <span class="tex-math">c=0</span>，故 <span class="tex-math">u_n(x)=\dfrac{x^ne^x}{n}</span>，从而 <span class="tex-math tex-display">\sum_{n=1}^\infty u_n(x)=\sum_{n=1}^\infty\frac{x^ne^x}{n}=e^x\sum_{n=1}^\infty\frac{x^n}{n}.\quad s(x)=\sum_{n=1}^\infty\frac{x^n}{n},</span> 其收敛域为 <span class="tex-math">[-1,1)</span>，当 <span class="tex-math">x\in(-1,1)</span> 时，有 <span class="tex-math">s'(x)=\displaystyle\sum_{n=1}^\infty x^{n-1}=\frac{1}{1-x}</span>，故 <span class="tex-math tex-display">s(x)=\int_0^x\frac{1}{1-t}dt=-\ln(1-x).</span> 当 <span class="tex-math">x=-1</span> 时，<span class="tex-math">\displaystyle\sum_{n=1}^\infty u_n(x)=-e^{-1}\ln 2</span>. 于是，当 <span class="tex-math">-1\le x&lt;1</span> 时，有 <span class="tex-math tex-display">\sum_{n=1}^\infty u_n(x)=-e^x\ln(1-x).</span></p>
</div>

## 第八题（10 分）

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\int_0^{+\infty}x^{t^2}dt\le\sum_{n=0}^\infty x^{n^2}\le 1+\int_0^{+\infty}x^{t^2}dt,</span> <span class="tex-math tex-display">\begin{align*}
\int_0^{+\infty}x^{t^2}\,\mathrm{d}t&amp;=\int_0^{+\infty}e^{-t^2\ln\frac{1}{x}}\,\mathrm{d}t=\frac{1}{\sqrt{\ln\frac{1}{x}}}\int_0^{+\infty}e^{-\left(t\sqrt{\ln\frac{1}{x}}\right)^2}\,\mathrm{d}\left(t\sqrt{\ln\frac{1}{x}}\right)\\
&amp;=\frac{1}{\sqrt{\ln\frac{1}{x}}}\int_0^{+\infty}e^{-t^2}\,\mathrm{d}t=\frac{1}{2}\sqrt{\frac{\pi}{\ln\frac{1}{x}}}\sim\frac{1}{2}\sqrt{\frac{\pi}{1-x}}.
\end{align*}</span></p>
</div>
