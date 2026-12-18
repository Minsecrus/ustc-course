---
title: "第 8 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答"
---

# 第 8 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-08-prelim-nonmath) / [答案](/math/cmc/cmc-08-prelim-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-08-prelim-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（89 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-08-prelim-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-08-prelim-nonmath/cmc-08-prelim-nonmath.tex) · [🗂️ 原合集（第 25 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 191-195 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（满分 30 分，每小题 5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>若 <span class="tex-math">f(x)</span> 在点 <span class="tex-math">x=a</span> 处可导，且 <span class="tex-math">f(a)\neq0</span>，则 <span class="tex-math">\displaystyle\lim_{n\to+\infty}\left[\frac{f(a+1/n)}{f(a)}\right]^n=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">\displaystyle\lim_{x\to+\infty}\left(\frac{f\left(a+\frac1x\right)}{f(a)}\right)^x=\lim_{x\to0^+}\left(\frac{f(a+x)}{f(a)}\right)^{\frac1x}</span>，由已知条件：<span class="tex-math">f(x)</span> 在点 <span class="tex-math">x=a</span> 处可导，且 <span class="tex-math">f(a)\neq0</span>，由带皮亚诺余项的泰勒公式，有 <span class="tex-math tex-display">f(x)=f(a)+f'(a)(x-a)+o(x-a)</span> 可得 <span class="tex-math">f(a+x)=f(a)+f'(a)x+o(x)</span>，将其代入极限式，则有 <span class="tex-math tex-display">\begin{align*}
\lim_{x\to0^+}\left(\frac{f(a+x)}{f(a)}\right)^{\frac1x}&amp;=\lim_{n\to+\infty}\left(\frac{f(a)+f'(a)x+o(x)}{f(a)}\right)^{\frac1x}=\lim_{n\to+\infty}\left[1+\left(\frac{f'(a)}{f(a)}x+o(x)\right)\right]^{\frac1x}\\
&amp;=\lim_{n\to+\infty}\left\{\left[1+\left(\frac{f'(a)}{f(a)}x+o(x)\right)\right]^{\frac{1}{\frac{f'(a)}{f(a)}x+o(x)}}\right\}^{\frac1x\left[\frac{f'(a)}{f(a)}x+o(x)\right]}\\
&amp;=\mathrm{e}^{\lim\limits_{n\to+\infty}\frac{f'(a)}{f(a)}\left[1+\frac{o(x)}{x}\right]}=\mathrm{e}^{\frac{f'(a)}{f(a)}}.
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若 <span class="tex-math">f(1)=0</span>，<span class="tex-math">f'(1)</span> 存在，则极限 <span class="tex-math">I=\displaystyle\lim_{x\to0}\frac{f\left(\sin^2x+\cos x\right)\tan3x}{\left(\mathrm{e}^{x^2}-1\right)\sin x}=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
I&amp;=\lim_{x\to0}\frac{f\left(\sin^2x+\cos x\right)\cdot3x}{x^2\cdot x}=3\lim_{x\to0}\frac{f\left(\sin^2x+\cos x\right)}{x^2}\\
&amp;=3\lim_{x\to0}\frac{f\left(\sin^2x+\cos x\right)-f(1)}{\sin^2x+\cos x-1}\cdot\frac{\sin^2x+\cos x-1}{x^2}\\
&amp;=3f'(1)\cdot\lim_{x\to0}\frac{\sin^2x+\cos x-1}{x^2}=3f'(1)\cdot\lim_{x\to0}\left(\frac{\sin^2x}{x^2}+\frac{\cos x-1}{x^2}\right)\\
&amp;=3f'(1)\cdot\left(1-\frac12\right)=\frac32f'(1).
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)</span> 有连续导数，且 <span class="tex-math">f(1)=2</span>. 记 <span class="tex-math">z=f\left(\mathrm{e}^xy^2\right)</span>，若 <span class="tex-math">\dfrac{\partial z}{\partial x}=z</span>，<span class="tex-math">f(x)</span> 在 <span class="tex-math">x&gt;0</span> 的表达式为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> 由题设，得 <span class="tex-math">\dfrac{\partial z}{\partial x}=f'\left(\mathrm{e}^xy^2\right)\mathrm{e}^xy^2=f\left(\mathrm{e}^xy^2\right)</span>. 令 <span class="tex-math">u=\mathrm{e}^xy^2</span>，得到当 <span class="tex-math">u&gt;0</span>，有 <span class="tex-math">f'(u)u=f(u)</span>，即 <span class="tex-math tex-display">\frac{f'(u)}{f(u)}=\frac1u\Rightarrow\bigl(\ln f(u)\bigr)'=(\ln u)'.</span> 所以有 <span class="tex-math">\ln f(u)=\ln u+C_1</span>，<span class="tex-math">f(u)=Cu</span>. 再由初值条件 <span class="tex-math">f(1)=2</span>，可得 <span class="tex-math">C=2</span>，即 <span class="tex-math">f(u)=2u</span>. 所以当 <span class="tex-math">x&gt;0</span> 时，有 <span class="tex-math">f(x)=2x</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)=\mathrm{e}^x\sin2x</span>，则 <span class="tex-math">f^{(4)}(0)=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> 由带皮亚诺余项余项的麦克劳林公式，有 <span class="tex-math tex-display">f(x)=\left[1+x+\frac{1}{2!}x^2+\frac{1}{3!}x^3+o\left(x^3\right)\right]\cdot\left[2x-\frac{1}{3!}(2x)^3+o\left(x^4\right)\right]</span> 所以 <span class="tex-math">f(x)</span> 展开式的 4 次项为 <span class="tex-math">-\dfrac{1}{3!}\left(2x^3\right)\cdot x+\dfrac{2}{3!}x^4=-x^4</span>，即有 <span class="tex-math tex-display">\frac{f^{(4)}(0)}{4!}=-1,\ \text{故}\ f^{(4)}(0)=-24.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>曲面 <span class="tex-math">z=\dfrac{x^2}{2}+y^2</span> 平行于平面 <span class="tex-math">2x+2y-z=0</span> 的切平面方程为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> 移项，曲面的一般式方程为 <span class="tex-math">F(x,y,z)=\dfrac{x^2}{2}+y^2-z=0</span>，有 <span class="tex-math tex-display">\begin{gather*}
\vec n(x,y,z)=\left(F'_x,F'_y,F'_z\right)=(x,2y,-1).\\
\vec n(x,y,z)/\!/\vec n_1\Rightarrow(x,2y,-1)/\!/(2,2,-1),
\end{gather*}</span> 可得 <span class="tex-math">\dfrac x2=\dfrac{2y}{2}=\dfrac{-1}{-1}</span>. 由此可得 <span class="tex-math">x=2</span>，<span class="tex-math">y=1</span>，将它代入到曲面方程，可得 <span class="tex-math">z=3</span>，即曲面上点 <span class="tex-math">(2,1,3)</span> 处切平面与已知平面平行，所以由平面的点法式方程可得切平面方程为 <span class="tex-math tex-display">2(x-2)+2(y-1)-(z-3)=0,\ \text{即}\ 2x+2y-z=3.</span></p>
</dd>
</dl>
</div>

## 第二题（14 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上可导，<span class="tex-math">f(0)=0</span>，且当 <span class="tex-math">x\in(0,1)</span>，<span class="tex-math">0&lt;f'(x)&lt;1</span>. 试证：当 <span class="tex-math">a\in(0,1)</span> 时，有 <span class="tex-math tex-display">\left(\int_0^af(x)\,\mathrm{d}x\right)^2&gt;\int_0^af^3(x)\,\mathrm{d}x.</span></p>
<p><strong>【解答】</strong> 不等式的证明转换为证明不等式 <span class="tex-math">\displaystyle\left(\int_0^af(x)\,\mathrm{d}x\right)^2-\int_0^af^3(x)\,\mathrm{d}x&gt;0</span>. 于是对函数求导， <span class="tex-math tex-display">F'(x)=2f(x)\int_0^xf(t)\,\mathrm{d}t-f^3(x)=2f(x)\left(\int_0^xf(t)\,\mathrm{d}t-f^2(x)\right)</span> 已知条件 <span class="tex-math">f(0)=0</span>，可得 <span class="tex-math">F'(0)=0</span>，并且由 <span class="tex-math">0&lt;f'(x)&lt;1</span>，所以函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(0,1)</span> 内单调增加，即 <span class="tex-math">f(x)&gt;0</span>，所以只要证明 <span class="tex-math">g(x)=2\displaystyle\int_0^xf(t)\,\mathrm{d}t-f^2(x)&gt;0</span>.</p>
<p>又 <span class="tex-math">g(0)=0</span>，所以只要证明 <span class="tex-math">g'(x)&gt;0</span>，于是有 <span class="tex-math tex-display">g'(x)=2f(x)-2f(x)f'(x)=2f(x)\bigl[1-f'(x)\bigr]&gt;0</span> 所以 <span class="tex-math">g(x)</span> 单调增加，所以 <span class="tex-math">g(x)&gt;0</span>，<span class="tex-math">x&gt;0</span>. 所以也就有 <span class="tex-math">g(x)=2\displaystyle\int_0^xf(t)\,\mathrm{d}t-f^2(x)&gt;0</span>，即 <span class="tex-math">F'(x)&gt;0</span>，可得 <span class="tex-math">F(x)&gt;0</span>，因此 <span class="tex-math">F(x)=\left(\displaystyle\int_0^xf(t)\,\mathrm{d}t\right)^2-\displaystyle\int_0^xf^3(t)\,\mathrm{d}t</span> 单调增加，所以 <span class="tex-math">F(a)&gt;F(0)=0</span>，即有 <span class="tex-math tex-display">F(a)=\left(\int_0^af(t)\,\mathrm{d}t\right)^2-\int_0^af^3(t)\,\mathrm{d}t&gt;0\Rightarrow\left(\int_0^af(t)\,\mathrm{d}t\right)^2&gt;\int_0^af^3(t)\,\mathrm{d}t.</span></p>
</div>

## 第三题（14 分）

<div class="exam-body" v-pre>
<p>某物体所在的空间区域为 <span class="tex-math">\Omega:x^2+y^2+2z^2\le x+y+2z</span>，密度函数为 <span class="tex-math">x^2+y^2+z^2</span>，求质量 <span class="tex-math tex-display">M=\iiint\limits_{\Omega}\left(x^2+y^2+z^2\right)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z.</span></p>
<p><strong>【解答】</strong> 令 <span class="tex-math">u=x-\dfrac12</span>，<span class="tex-math">v=y-\dfrac12</span>，<span class="tex-math">w=\sqrt2\left(z-\dfrac12\right)</span>，即 <span class="tex-math tex-display">x=u+\frac12,\quad y=v+\frac12,\quad z=\frac{w}{\sqrt2}+\frac12,</span> 则椭球面转换为变量为 <span class="tex-math">u,v,w</span> 的单位球域，即 <span class="tex-math">\Omega_{uvw}:u^2+v^2+w^2\le1</span>. 则由三重积分的换元法公式，即 <span class="tex-math tex-display">M=\iiint\limits_{\Omega}\left(x^2+y^2+z^2\right)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z=\iiint\limits_{\Omega_{uvw}}F(u,v,w)\left|\frac{\partial(x,y,z)}{\partial(u,v,w)}\right|\,\mathrm{d}u\,\mathrm{d}v\,\mathrm{d}w.</span> <span class="tex-math tex-display">F(u,v,w)=\left(u+\frac12\right)^2+\left(v+\frac12\right)^2+\left(\frac{w}{\sqrt2}+\frac12\right)^2=u^2+u+v^2+v+\frac{w^2}{2}+\frac{w}{\sqrt2}+\frac34</span> <span class="tex-math tex-display">\left|\frac{\partial(x,y,z)}{\partial(u,v,w)}\right|=\left|\begin{vmatrix}
\dfrac{\partial x}{\partial u} &amp; \dfrac{\partial x}{\partial v} &amp; \dfrac{\partial x}{\partial w}\\[2ex]
\dfrac{\partial y}{\partial u} &amp; \dfrac{\partial y}{\partial v} &amp; \dfrac{\partial y}{\partial w}\\[2ex]
\dfrac{\partial z}{\partial u} &amp; \dfrac{\partial y}{\partial v} &amp; \dfrac{\partial y}{\partial w}
\end{vmatrix}\right|=\left|\begin{vmatrix}
1 &amp; 0 &amp; 0\\
0 &amp; 1 &amp; 0\\
0 &amp; 0 &amp; \dfrac{1}{\sqrt2}
\end{vmatrix}\right|=\frac{1}{\sqrt2}</span> 所以原积分就等于 <span class="tex-math tex-display">M=\iiint\limits_{\Omega_{uvw}}\left(u^2+u+v^2+v+\frac{w^2}{2}+\frac{w}{\sqrt2}+\frac34\right)\frac{1}{\sqrt2}\,\mathrm{d}u\,\mathrm{d}v\,\mathrm{d}w</span> 由于单元圆域 <span class="tex-math">\Omega_{uvw}:u^2+v^2+w^2\le1</span> 关于三个坐标面都对称，所以积分也就等于 <span class="tex-math tex-display">M=\frac{1}{\sqrt2}\iiint\limits_{\Omega_{uvw}}\left(u^2+v^2+\frac{w^2}{2}\right)\,\mathrm{d}u\,\mathrm{d}v\,\mathrm{d}w+\frac{3}{4\sqrt2}\iiint\limits_{\Omega_{uvw}}\,\mathrm{d}u\,\mathrm{d}v\,\mathrm{d}w</span> 其中 <span class="tex-math">\dfrac{3}{4\sqrt2}\displaystyle\iiint\limits_{\Omega_{uvw}}\,\mathrm{d}u\,\mathrm{d}v\,\mathrm{d}w=\dfrac{3}{4\sqrt2}\dfrac{4\pi}{3}=\dfrac{\pi}{\sqrt2}</span>.</p>
<p>由于积分区域具有轮换对称性，所以有 <span class="tex-math tex-display">\begin{gather*}
\iiint\limits_{\Omega_{uvw}}u^2\,\mathrm{d}u\,\mathrm{d}v\,\mathrm{d}w=\iiint\limits_{\Omega_{uvw}}v^2\,\mathrm{d}u\,\mathrm{d}v\,\mathrm{d}w=\iiint\limits_{\Omega_{uvw}}w^2\,\mathrm{d}u\,\mathrm{d}v\,\mathrm{d}w\\
\iiint\limits_{\Omega_{uvw}}\left(u^2+v^2+\frac{w^2}{2}\right)\,\mathrm{d}u\,\mathrm{d}v\,\mathrm{d}w=\frac52\iiint\limits_{\Omega_{uvw}}u^2\,\mathrm{d}u\,\mathrm{d}v\,\mathrm{d}w=\frac56\iiint\limits_{\Omega_{uvw}}\left(u^2+v^2+w^2\right)\,\mathrm{d}u\,\mathrm{d}v\,\mathrm{d}w
\end{gather*}</span> 所以 <span class="tex-math tex-display">\begin{align*}
&amp;\frac{1}{\sqrt2}\iiint\limits_{\Omega_{uvw}}\left(u^2+v^2+\frac{w^2}{2}\right)\,\mathrm{d}u\,\mathrm{d}v\,\mathrm{d}w=\frac{5}{6\sqrt2}\iiint\limits_{\Omega_{uvw}}\left(u^2+v^2+w^2\right)\,\mathrm{d}u\,\mathrm{d}v\,\mathrm{d}w\\
={}&amp;\frac{5}{6\sqrt2}\int_0^{2\pi}\,\mathrm{d}\theta\int_0^{\pi}\,\mathrm{d}\varphi\int_0^1r^2\cdot r^2\sin\varphi\,\mathrm{d}r=\frac{5}{6\sqrt2}\cdot2\pi\cdot\bigl[-\cos\varphi\bigr]_0^{\pi}\cdot\left[\frac{r^5}{5}\right]_0^1=\frac{5\pi}{3\sqrt2}\cdot2\cdot\frac15=\frac{\sqrt2\pi}{3}
\end{align*}</span> 所以最终的结果就为 <span class="tex-math">M=\dfrac{\sqrt2\pi}{3}+\dfrac{\pi}{\sqrt2}=\dfrac{\sqrt2\pi}{3}+\dfrac{\sqrt2\pi}{2}=\dfrac{5\sqrt2\pi}{6}</span>.</p>
</div>

## 第四题（14 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在闭区间 <span class="tex-math">[0,1]</span> 上具有连续导数，<span class="tex-math">f(0)=0</span>，<span class="tex-math">f(1)=1</span>. 证明： <span class="tex-math tex-display">\lim_{n\to\infty}n\left(\int_0^1f(x)\,\mathrm{d}x-\frac1n\sum_{k=1}^{n}f\left(\frac kn\right)\right)=-\frac12.</span></p>
<p><strong>【解答】</strong> 将区间 <span class="tex-math">[0,1]</span> <span class="tex-math">n</span> 等份，分点 <span class="tex-math">x_k=\dfrac kn</span>，则 <span class="tex-math">\Delta x_k=\dfrac1n</span>，且 <span class="tex-math tex-display">\begin{align*}
&amp;\lim_{n\to\infty}n\left(\int_0^1f(x)\,\mathrm{d}x-\frac1n\sum_{k=1}^{n}f\left(\frac kn\right)\right)=\lim_{n\to\infty}n\left(\sum_{k=1}^{n}\int_{x_{k-1}}^{x_k}f(x)\,\mathrm{d}x-\sum_{k=1}^{n}f(x_k)\Delta x_k\right)\\
={}&amp;\lim_{n\to\infty}n\left(\sum_{k=1}^{n}\int_{x_{k-1}}^{x_k}\bigl[f(x)-f(x_k)\bigr]\,\mathrm{d}x\right)=\lim_{n\to\infty}n\left(\sum_{k=1}^{n}\int_{x_{k-1}}^{x_k}\frac{f(x)-f(x_k)}{x-x_k}(x-x_k)\,\mathrm{d}x\right)\\
={}&amp;\lim_{n\to\infty}n\left(\sum_{k=1}^{n}\frac{f(\xi_k)-f(x_k)}{\xi_k-x_k}\int_{x_{k-1}}^{x_k}(x-x_k)\,\mathrm{d}x\right),\quad\xi_k\in(x_{k-1},x_k)\\
={}&amp;\lim_{n\to\infty}n\left(\sum_{k=1}^{n}f'(\eta_k)\int_{x_{k-1}}^{x_k}(x-x_k)\,\mathrm{d}x\right)=\lim_{n\to\infty}n\left(\sum_{k=1}^{n}f'(\eta_k)\left[-\frac12(x_k-x_{k-1})^2\right]\right)\\
={}&amp;-\frac12\lim_{n\to\infty}\left(\sum_{k=1}^{n}f'(\eta_k)(x_k-x_{k-1})\right)=-\frac12\int_0^1f'(x)\,\mathrm{d}x=-\frac12.
\end{align*}</span></p>
</div>

## 第五题（14 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[0,1]</span> 上连续，且 <span class="tex-math">I=\displaystyle\int_0^1f(x)\,\mathrm{d}x\neq0</span>. 证明：在 <span class="tex-math">(0,1)</span> 内存在不同的两点 <span class="tex-math">x_1,x_2</span>，使得 <span class="tex-math">\dfrac{1}{f(x_1)}+\dfrac{1}{f(x_2)}=\dfrac2I</span>.</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">F(x)=\dfrac1I\displaystyle\int_0^xf(t)\,\mathrm{d}t</span>，则 <span class="tex-math">F(0)=0</span>，<span class="tex-math">F(1)=1</span>. 由介值定理，存在 <span class="tex-math">\xi\in(0,1)</span>，使得 <span class="tex-math">F(\xi)=\dfrac12</span>. 在两个子区间 <span class="tex-math">(0,\xi)</span>，<span class="tex-math">(\xi,1)</span> 上分别应用拉格朗日中值定理： <span class="tex-math tex-display">\begin{gather*}
F'(x_1)=\frac{f(x_1)}{I}=\frac{F(\xi)-F(0)}{\xi-0}=\frac{1/2}{\xi},\quad x_1\in(0,\xi),\\
F'(x_2)=\frac{f(x_2)}{I}=\frac{F(1)-F(\xi)}{1-\xi}=\frac{1/2}{1-\xi},\quad x_2\in(\xi,1),\\
\frac{I}{f(x_1)}+\frac{I}{f(x_2)}=\frac{1}{F'(x_1)}+\frac{1}{F'(x_2)}=\frac{\xi}{1/2}+\frac{1-\xi}{1/2}=2.
\end{gather*}</span></p>
</div>

## 第六题（14 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 上可导，且 <span class="tex-math">f(x)=f(x+2)=f\left(x+\sqrt3\right)</span>，用傅里叶（Fourier）级数理论证明 <span class="tex-math">f(x)</span> 为常数。</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">f(x)=f(x+2)=f\left(x+\sqrt3\right)</span> 可知，<span class="tex-math">f</span> 是以 <span class="tex-math">2,\sqrt3</span> 为周期的函数，所以它的傅里叶系数为 <span class="tex-math tex-display">a_n=\int_{-1}^{1}f(x)\cos n\pi x\,\mathrm{d}x,\quad b_n=\int_{-1}^{1}f(x)\sin n\pi x\,\mathrm{d}x</span> 由于 <span class="tex-math">f(x)=f\left(x+\sqrt3\right)</span>，所以 <span class="tex-math tex-display">\begin{align*}
a_n&amp;=\int_{-1}^{1}f(x)\cos n\pi x\,\mathrm{d}x=\int_{-1}^{1}f\left(x+\sqrt3\right)\cos n\pi x\,\mathrm{d}x\\
&amp;=\int_{-1+\sqrt3}^{1+\sqrt3}f(t)\cos n\pi\left(t-\sqrt3\right)\,\mathrm{d}t\\
&amp;=\int_{-1+\sqrt3}^{1+\sqrt3}f(t)\left[\cos n\pi t\cos\sqrt3n\pi+\sin n\pi t\sin\sqrt3n\pi\right]\,\mathrm{d}t\\
&amp;=\cos\sqrt3n\pi\int_{-1+\sqrt3}^{1+\sqrt3}f(t)\cos n\pi t\,\mathrm{d}t+\sin\sqrt3n\pi\int_{-1+\sqrt3}^{1+\sqrt3}f(t)\sin n\pi t\,\mathrm{d}t\\
&amp;=\cos\sqrt3n\pi\int_{-1}^{1}f(t)\cos n\pi t\,\mathrm{d}t+\sin\sqrt3n\pi\int_{-1}^{1}f(t)\sin n\pi t\,\mathrm{d}t
\end{align*}</span> 所以 <span class="tex-math">a_n=a_n\cos\sqrt3n\pi+b_n\sin\sqrt3n\pi</span>；同理可得 <span class="tex-math tex-display">b_n=b_n\cos\sqrt3n\pi-a_n\sin\sqrt3n\pi.</span> 联立，有 <span class="tex-math tex-display">\begin{cases}
a_n=a_n\cos\sqrt3n\pi+b_n\sin\sqrt3n\pi\\
b_n=b_n\cos\sqrt3n\pi-a_n\sin\sqrt3n\pi
\end{cases}</span> 得 <span class="tex-math">a_n=b_n=0\ (n=1,2,\cdots)</span>. 而 <span class="tex-math">f</span> 可导，其 Fourier 级数处处收敛于 <span class="tex-math">f(x)</span>，所以有 <span class="tex-math tex-display">f(x)=\frac{a_0}{2}+\sum_{n=1}^{\infty}\left(a_n\cos nx+b_n\sin nx\right)=\frac{a_0}{2},</span> 其中 <span class="tex-math">a_0=\displaystyle\int_{-1}^{1}f(x)\,\mathrm{d}x</span> 为常数.</p>
</div>
