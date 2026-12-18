---
title: "第 2 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答"
---

# 第 2 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-02-prelim-nonmath) / [答案](/math/cmc/cmc-02-prelim-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-02-prelim-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（102 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-02-prelim-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-02-prelim-nonmath/cmc-02-prelim-nonmath.tex) · [🗂️ 原合集（第 17 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 164-169 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、计算下列各题（本题共 5 个小题，每题 5 分，共 25 分，要求写出重要步骤）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">x_n=(1+a)\cdot(1+a^2)\cdots(1+a^{2^n})</span>，其中 <span class="tex-math">|a|&lt;1</span>，求 <span class="tex-math">\displaystyle\lim_{n\to\infty}x_n</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
x_n&amp;=\frac{1}{(1-a)}(1-a)(1+a)\cdot(1+a^2)\cdots(1+a^{2^n})\\
&amp;=\frac{1}{(1-a)}(1-a^2)\cdot(1+a^2)\cdots(1+a^{2^n})\\
&amp;=\frac{1}{(1-a)}(1-a^4)\cdot(1+a^4)\cdots(1+a^{2^n})=\frac{1-a^{2^{n+1}}}{1-a}.
\end{align*}</span> 由于 <span class="tex-math">|a|&lt;1</span>，所以 <span class="tex-math">\displaystyle\lim_{n\to\infty}a^{2^{n+1}}=0\Rightarrow\lim_{n\to\infty}x_n=\frac{1}{1-a}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">\displaystyle\lim_{x\to\infty}e^{-x}\left(1+\frac1x\right)^{x^2}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\lim_{x\to\infty}e^{-x}\left(1+\frac1x\right)^{x^2}
&amp;=\lim_{x\to\infty}\left[e^{-1}\left(1+\frac1x\right)^{x}\right]^{x}\\
&amp;=\exp\left\{\lim_{x\to\infty}\left[\ln\left(1+\frac1x\right)^{x}-1\right]x\right\}
=\exp\left\{\lim_{x\to\infty}x\left[x\ln\left(1+\frac1x\right)-1\right]\right\}\\
&amp;=\exp\left\{\lim_{x\to\infty}x\left[x\left(\frac1x-\frac{1}{2x^2}+o\left(\frac{1}{x^2}\right)\right)-1\right]\right\}=e^{-\frac12}.
\end{align*}</span> 【注】<span class="tex-math">\exp(x)=e^x</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">s&gt;0</span>，求 <span class="tex-math">\displaystyle I_n=\int_0^{+\infty}e^{-sx}x^n\,\mathrm{d}x\ (n=1,2,\cdots)</span>.</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">s&gt;0</span> 时，<span class="tex-math">\displaystyle\lim_{x\to+\infty}e^{-sx}x^n=0</span>，所以 <span class="tex-math tex-display">I_n=-\frac1s\int_0^{+\infty}x^n\,d\left(e^{-sx}\right)
=-\frac1s\left[x^ne^{-sx}\Big|_0^{+\infty}-\int_0^{+\infty}e^{-sx}\,d\left(x^n\right)\right]=\frac ns I_{n-1}.</span> 由此得 <span class="tex-math">\displaystyle I_n=\frac ns I_{n-1}=\frac ns\cdot\frac{n-1}{s}I_{n-2}=\cdots=\frac{n!}{s^{n-1}}I_1</span>. <span class="tex-math tex-display">I_1=\int_0^{+\infty}e^{-sx}x\,\mathrm{d}x=-\frac1s\left[x^ne^{-sx}\Big|_0^{+\infty}-\int_0^{+\infty}e^{-sx}\,\mathrm{d}x\right]=\frac{1}{s^2},</span> <span class="tex-math tex-display">I_n=\frac{n!}{s^{n-1}}I_1=\frac{n!}{s^{n+1}}.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">f(t)</span> 有二阶连续导数，<span class="tex-math">r=\sqrt{x^2+y^2}</span>，<span class="tex-math">g(x,y)=f\left(\dfrac1r\right)</span>，求 <span class="tex-math">\dfrac{\partial^2g}{\partial x^2}+\dfrac{\partial^2g}{\partial y^2}</span>.</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">\dfrac{\partial r}{\partial x}=\dfrac xr,\ \dfrac{\partial r}{\partial y}=\dfrac yr</span>，所以 <span class="tex-math tex-display">\frac{\partial g}{\partial x}=-\frac{x}{r^3}f'\left(\frac1r\right),\quad
\frac{\partial^2g}{\partial x^2}=\frac{x^2}{r^6}f''\left(\frac1r\right)+\frac{2x^2-y^2}{r^5}f'\left(\frac1r\right),</span> 利用对称性，可得 <span class="tex-math tex-display">\frac{\partial g}{\partial y}=-\frac{y}{r^3}f'\left(\frac1r\right),\quad
\frac{\partial^2g}{\partial y^2}=\frac{y^2}{r^6}f''\left(\frac1r\right)+\frac{2y^2-x^2}{r^5}f'\left(\frac1r\right),</span> 所以 <span class="tex-math tex-display">\frac{\partial^2g}{\partial x^2}+\frac{\partial^2g}{\partial y^2}=\frac{1}{r^4}f''\left(\frac1r\right)+\frac{1}{r^3}f'\left(\frac1r\right).</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>求直线 <span class="tex-math">l_1:\begin{cases}x-y=0\\ z=0\end{cases}</span> 与直线 <span class="tex-math">l_2:\dfrac{x-2}{4}=\dfrac{y-1}{-2}=\dfrac{z-3}{-1}</span> 的距离.</p>
<p><strong>【解答】</strong> 直线 <span class="tex-math">l_1</span> 的对称式方程为 <span class="tex-math">l_1:\dfrac x1=\dfrac y1=\dfrac z0</span>，记两直线的方向向量分别为 <span class="tex-math">\vec l_1=(1,1,0)</span>，<span class="tex-math">\vec l_2=(4,-2,-1)</span>，两直线上两定点分别为 <span class="tex-math">P_1(0,0,0)</span>，<span class="tex-math">P_2(2,1,3)</span>，并记 <span class="tex-math tex-display">\vec a=\overrightarrow{P_1P_2}=(2,1,3),\quad \vec l_1\times\vec l_2=(-1,1,-6);</span> 于是两点间的距离为 <span class="tex-math tex-display">d=\frac{\left|\vec a\cdot\left(\vec l_1\times\vec l_2\right)\right|}{\left|\vec l_1\times\vec l_2\right|}=\frac{|-2+1-18|}{\sqrt{38}}=\sqrt{\frac{19}{2}}.</span></p>
</dd>
</dl>
</div>

## 第二题（15 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 上具有二阶导数，并且 <span class="tex-math tex-display">f''(x)&gt;0,\quad \lim_{x\to+\infty}f'(x)=\alpha&gt;0,\quad \lim_{x\to-\infty}f'(x)=\beta&lt;0,</span> 且存在一点 <span class="tex-math">x_0</span>，使得 <span class="tex-math">f(x_0)&lt;0</span>. 证明：方程 <span class="tex-math">f(x)=0</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 恰有两个实根.</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">\displaystyle\lim_{x\to+\infty}f'(x)=\alpha&gt;0</span>，必有一个充分大的 <span class="tex-math">a&gt;x_0</span>，使得 <span class="tex-math">f'(a)&gt;0</span>. <span class="tex-math">f''(x)&gt;0</span> 可知 <span class="tex-math">y=f(x)</span> 对应的图形为凹函数，从而 <span class="tex-math">f(x)&gt;f(a)+f'(a)(x-a)\ (x&gt;a)</span>. 当 <span class="tex-math">x\to+\infty</span> 时， <span class="tex-math tex-display">f(+\infty)+f'(a)(x-a)\to+\infty.</span> 故存在 <span class="tex-math">b&gt;a</span>，使得 <span class="tex-math">f(b)&gt;f(a)+f'(a)(b-a)&gt;0</span>.</p>
<p>由 <span class="tex-math">\displaystyle\lim_{x\to-\infty}f'(x)=\beta&lt;0</span>，必有一个充分大的 <span class="tex-math">c&lt;x_0</span>，使得 <span class="tex-math">f'(c)&gt;0</span>（原文如此）. <span class="tex-math">f''(x)&gt;0</span> 可知 <span class="tex-math">y=f(x)</span> 为凹函数，从而 <span class="tex-math">f(x)&gt;f(c)+f'(c)(x-c)\quad(x&lt;c)</span>. 当 <span class="tex-math">x\to-\infty</span> 时， <span class="tex-math tex-display">f(-\infty)+f'(c)(x-c)\to+\infty.</span> 故存在 <span class="tex-math">d&lt;c</span>，使得 <span class="tex-math">f(d)&gt;f(c)+f'(c)(d-c)&gt;0</span>.</p>
<p>在 <span class="tex-math">[x_0,b]</span> 和 <span class="tex-math">[d,x_0]</span> 利用零点定理，<span class="tex-math">\exists x_1\in(x_0,b),\ x_2\in(d,x_0)</span> 使得 <span class="tex-math">f(x_1)=f(x_2)=0</span>.</p>
<p>下面证明方程 <span class="tex-math">y=f(x)</span> 只有两个实根.</p>
<p>用反证法。假设 <span class="tex-math">f(x)=0</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 内有三个实根，不妨设为 <span class="tex-math">x_1,x_2,x_3</span> 且 <span class="tex-math">x_1&lt;x_2&lt;x_3</span>。对 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[x_1,x_2]</span>，<span class="tex-math">[x_2,x_3]</span> 上分别用罗尔定理，则各至少存在一点 <span class="tex-math">\xi_1\in(x_1,x_2)</span>，<span class="tex-math">\xi_2\in(x_2,x_3)</span>，使得 <span class="tex-math">f'(\xi_1)=f'(\xi_2)=0</span>。再将 <span class="tex-math">f'(x)</span> 在 <span class="tex-math">[\xi_1,\xi_2]</span> 上应用罗尔定理，则至少存在一点 <span class="tex-math">\eta\in(\xi_1,\xi_2)</span>，使得 <span class="tex-math">f''(\eta)=0</span>，与已知条件 <span class="tex-math">f''(x)&gt;0</span> 矛盾，所以方程不能多于两个实根。</p>
</div>

## 第三题（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">y=f(x)</span> 由参数方程 <span class="tex-math">\begin{cases}x=2t+t^2\\ y=\psi(t)\end{cases}\ (t&gt;-1)</span> 所确定. 且 <span class="tex-math">\dfrac{d^2y}{dx^2}=\dfrac{3}{4(1+t)}</span>，其中 <span class="tex-math">\psi(t)</span> 具有二阶导数，曲线 <span class="tex-math">y=\psi(t)</span> 与 <span class="tex-math">\displaystyle y=\int_1^{t^2}e^{-u^2}\,\mathrm{d}u+\frac{3}{2e}</span> 在 <span class="tex-math">t=1</span> 处相切. 求函数 <span class="tex-math">\psi(t)</span>.</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">\dfrac{dy}{dx}=\dfrac{\psi'(t)}{2+2t}</span>， <span class="tex-math tex-display">\frac{\mathrm d^2y}{\mathrm dx^2}=\frac{1}{2+2t}\,\frac{(2+2t)\psi''(t)-2\psi'(t)}{(2+2t)^3}=\frac{(1+t)\psi''(t)-\psi'(t)}{4(1+t)^3}.</span> 由题设 <span class="tex-math">\dfrac{d^2y}{dx^2}=\dfrac{3}{4(1+t)}</span>，故 <span class="tex-math tex-display">\frac{(1+t)\psi''(t)-\psi'(t)}{4(1+t)^3}=\frac{3}{4(1+t)},</span> 从而有 <span class="tex-math">(1+t)\psi''(t)-\psi'(t)=3(1+t)^2</span>，即 <span class="tex-math tex-display">\psi''(t)-\frac{1}{(1+t)}\psi'(t)=3(1+t).</span> 设 <span class="tex-math">u=\psi'(t)</span>，故有 <span class="tex-math">u'-\dfrac{1}{(1+t)}u=3(1+t)</span>，由一阶非齐次线性微分方程通解计算公式，有 <span class="tex-math tex-display">\begin{align*}
u&amp;=e^{-\int\left(-\frac{1}{1+t}\right)\,\mathrm{d}t}\left[\int 3(1+t)e^{\int\left(-\frac{1}{1+t}\right)\,\mathrm{d}t}\,\mathrm{d}t+C_1\right]\\
&amp;=(1+t)\left[\int 3(1+t)(1+t)^{-1}\,\mathrm{d}t+C_1\right]=(1+t)(3t+C_1).
\end{align*}</span> 由曲线 <span class="tex-math">y=\psi(t)</span> 与 <span class="tex-math">\displaystyle y=\int_1^{t^2}e^{-u^2}\,\mathrm{d}u+\frac{3}{2e}</span> 在 <span class="tex-math">t=1</span> 处相切知 <span class="tex-math">\psi(1)=\dfrac{3}{2e}</span>，<span class="tex-math">\psi'(1)=\dfrac2e</span>. 所以有 <span class="tex-math tex-display">u\big|_{t=1}=\psi'(1)=\frac2e\Rightarrow C_1=\frac1e-3.</span> 于是有 <span class="tex-math tex-display">\psi(t)=\int(1+t)(3t+C_1)\,\mathrm{d}t=t^3+\frac{3+C_1}{2}t^2+C_1t+C_2.</span> 由 <span class="tex-math">\psi(1)=\dfrac{3}{2e}\Rightarrow C_2=2</span>，于是有 <span class="tex-math">\psi(t)=t^3+\dfrac{1}{2e}t^2+\left(\dfrac1e-3\right)t+2\ (t&gt;-1)</span>.</p>
</div>

## 第四题（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">a_n&gt;0</span>，<span class="tex-math">S_n=\displaystyle\sum_{k=1}^na_k</span>，证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>当 <span class="tex-math">\alpha&gt;1</span> 时，级数 <span class="tex-math">\displaystyle\sum_{n=1}^{+\infty}\frac{a_n}{S_n^\alpha}</span> 收敛；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>当 <span class="tex-math">\alpha\le1</span>，且 <span class="tex-math">S_n\to\infty\ (n\to\infty)</span> 时，<span class="tex-math">\displaystyle\sum_{n=1}^{+\infty}\frac{a_n}{S_n^\alpha}</span> 发散.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 令 <span class="tex-math">f(x)=x^{1-\alpha}</span>，<span class="tex-math">x\in[S_{n-1},S_n]</span>，将 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[S_{n-1},S_n]</span> 上用拉格朗日中值定理，存在 <span class="tex-math">\xi\in(S_{n-1},S_n)</span>，使得 <span class="tex-math">f(S_n)-f(S_{n-1})=f'(\xi)(S_n-S_{n-1})</span>，即 <span class="tex-math tex-display">S_n^{1-\alpha}-S_{n-1}^{1-\alpha}=(1-\alpha)\xi^{-\alpha}a_n.</span> (1) 当 <span class="tex-math">\alpha&gt;1</span> 时，<span class="tex-math">\dfrac{1}{S_{n-1}^{\alpha-1}}-\dfrac{1}{S_n^{\alpha-1}}=(\alpha-1)\dfrac{a_n}{\xi^\alpha}\ge(\alpha-1)\dfrac{a_n}{S_n^\alpha}</span>，显然 <span class="tex-math">\left\{\dfrac{1}{S_{n-1}^{\alpha-1}}-\dfrac{1}{S_n^{\alpha-1}}\right\}</span> 的前 <span class="tex-math">n</span> 项和有界，从而收敛，所以级数 <span class="tex-math">\displaystyle\sum_{n=1}^{+\infty}\frac{a_n}{S_n^\alpha}</span> 收敛。</p>
<p>(2) 当 <span class="tex-math">\alpha=1</span> 时，因为 <span class="tex-math">a_n&gt;0</span>，<span class="tex-math">S_n</span> 单调递增，所以 <span class="tex-math tex-display">\sum_{k=n+1}^{n+p}\frac{a_k}{S_k}\ge\frac{1}{S_{n+p}}\sum_{k=n+1}^{n+p}a_k=\frac{S_{n+p}-S_n}{S_{n+p}}=1-\frac{S_n}{S_{n+p}}</span> 因为 <span class="tex-math">S_n\to+\infty</span> 对任意的 <span class="tex-math">n</span>，当 <span class="tex-math">p\in N</span>，<span class="tex-math">\dfrac{S_n}{S_{n+p}}&lt;\dfrac12</span>，从而 <span class="tex-math">\displaystyle\sum_{k=n+1}^{n+p}\frac{a_k}{S_k}\ge\frac12</span>. 所以级数 <span class="tex-math">\displaystyle\sum_{n=1}^{+\infty}\frac{a_n}{S_n^\alpha}</span> 发散。</p>
<p>(3) 当 <span class="tex-math">\alpha&lt;1</span> 时，<span class="tex-math">\dfrac{a_n}{S_n^\alpha}\ge\dfrac{a_n}{S_n}</span>，由 <span class="tex-math">\displaystyle\sum_{n=1}^{+\infty}\frac{a_n}{S_n}</span> 发散及比较判别法，<span class="tex-math">\displaystyle\sum_{n=1}^{+\infty}\frac{a_n}{S_n^\alpha}</span> 发散。</p>
</div>

## 第五题（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">l</span> 是过原点、方向为 <span class="tex-math">(\alpha,\beta,\gamma)</span>（其中 <span class="tex-math">\alpha^2+\beta^2+\gamma^2=1</span>）的直线，均匀椭球 <span class="tex-math">\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}\le1</span>（其中 <span class="tex-math">0&lt;c&lt;b&lt;a</span>，密度为 1）绕 <span class="tex-math">l</span> 旋转.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求其转动惯量；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求其转动惯量关于方向 <span class="tex-math">(\alpha,\beta,\gamma)</span> 的最大值和最小值.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 设旋转轴 <span class="tex-math">l</span> 的方向向量为 <span class="tex-math">\vec s=(\alpha,\beta,\gamma)</span>，椭球内任意点 <span class="tex-math">P(x,y,z)</span> 的径向量为 <span class="tex-math">\vec r</span>，则点 <span class="tex-math">P</span> 到旋转轴 <span class="tex-math">l</span> 的距离的平方为 <span class="tex-math tex-display">d^2=\vec r^{\,2}-(\vec r\cdot\vec s)=(1-\alpha^2)x^2+(1-\beta^2)y^2+(1-\gamma^2)z^2-2\alpha\beta xy-2\beta\gamma yz-2\alpha\gamma xz</span> 由积分区域的对称性可知 <span class="tex-math tex-display">\iiint\limits_\Omega(2\alpha\beta xy+2\beta\gamma yz+2\alpha\gamma xz)\,\mathrm{d}V=0,</span> 其中 <span class="tex-math">\Omega=\left\{(x,y,z)\,\middle|\,\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}\le1\right\}</span>，而 <span class="tex-math tex-display">\iiint\limits_\Omega x^2dV=\int_{-a}^ax^2\,\mathrm{d}x\iint\limits_{\frac{y^2}{b^2}+\frac{z^2}{c^2}\le1-\frac{x^2}{a^2}}\,\mathrm{d}y\,\mathrm{d}z
=\int_{-a}^ax^2\cdot\pi ab\left(1-\frac{x^2}{a^2}\right)dx=\frac{4a^3bc\pi}{15}.</span> 或者使用换元法，有 <span class="tex-math tex-display">\iiint\limits_\Omega x^2dV=\int_0^{2\pi}d\theta\int_0^{\pi}d\varphi\int_0^1a^2r^2\sin^2\varphi\cos^2\theta\cdot abcr^2\sin\varphi dr=\frac{4a^3bc\pi}{15}.</span> 所以可得 <span class="tex-math tex-display">\iiint\limits_\Omega y^2\,\mathrm{d}V=\frac{4ab^3c\pi}{15},\quad\iiint\limits_\Omega y^2\,\mathrm{d}V=\frac{4abc^3\pi}{15}\text{（原文如此）}.</span> 由转动惯量的定义，有 <span class="tex-math tex-display">I_l=\iiint\limits_\Omega d^2\,\mathrm{d}V=\frac{4abc\pi}{15}\left[(1-\alpha^2)a^2+(1-\beta^2)b^2+(1-\gamma^2)c^2\right].</span> (2) 考虑函数 <span class="tex-math">V(\alpha,\beta,\gamma)=(1-\alpha^2)a^2+(1-\beta^2)b^2+(1-\gamma^2)c^2</span> 在约束条件 <span class="tex-math">\alpha^2+\beta^2+\gamma^2=1</span> 的约束条件下的条件极值。 <span class="tex-math tex-display">L(\alpha,\beta,\gamma,\lambda)=(1-\alpha^2)a^2+(1-\beta^2)b^2+(1-\gamma^2)c^2+\lambda(\alpha^2+\beta^2+\gamma^2-1)</span> 令 <span class="tex-math">L'_\alpha(\alpha,\beta,\gamma,\lambda)=0</span>，<span class="tex-math">L'_\beta(\alpha,\beta,\gamma,\lambda)=0</span>，<span class="tex-math">L'_\gamma(\alpha,\beta,\gamma,\lambda)=0</span>，<span class="tex-math">L'_\lambda(\alpha,\beta,\gamma,\lambda)=0</span>，解得极值点为 <span class="tex-math tex-display">Q_1(\pm1,0,0,a^2),\ Q_2(0,\pm1,0,b^2),\ Q_1(0,0,\pm1,c^2),</span> 比较可知，绕 <span class="tex-math">z</span> 轴（短轴）的转动惯量最大，并且有 <span class="tex-math">I_{\max}=\dfrac{4abc\pi}{15}(a^2+b^2)</span>. 绕 <span class="tex-math">x</span> 轴（长轴）的转动惯量最小，并且有 <span class="tex-math">I_{\max}=\dfrac{4abc\pi}{15}(b^2+c^2)</span>（原文如此，应为 <span class="tex-math">I_{\min}</span>）.</p>
</div>

## 第六题（15 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">\varphi(x)</span> 具有连续的导数，在围绕原点的任意光滑的简单闭曲线 <span class="tex-math">C</span> 上，曲线积分 <span class="tex-math">\displaystyle\oint\limits_C\frac{2xy\,\mathrm{d}x+\varphi(x)\,\mathrm{d}y}{x^4+y^2}</span> 的值为常数.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">L</span> 为正向闭曲线 <span class="tex-math">(x-2)^2+y^2=1</span>. 证明：<span class="tex-math">\displaystyle\oint\limits_L\frac{2xy\,\mathrm{d}x+\varphi(x)\,\mathrm{d}y}{x^4+y^2}=0</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求函数 <span class="tex-math">\varphi(x)</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">C</span> 是围绕原点的光滑简单正向闭曲线，求 <span class="tex-math">\displaystyle\oint\limits_C\frac{2xy\,\mathrm{d}x+\varphi(x)\,\mathrm{d}y}{x^4+y^2}</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 设 <span class="tex-math">\displaystyle\oint\limits_L\frac{2xy\,\mathrm{d}x+\varphi(x)\,\mathrm{d}y}{x^4+y^2}=I</span>，将曲线 <span class="tex-math">L</span> 分割成两段 <span class="tex-math">L=L_1+L_2</span>。设 <span class="tex-math">L_0</span> 不经过原点的光滑曲线，使得 <span class="tex-math">L_0\cup L_1^-</span> 和 <span class="tex-math">L_0\cup L_2</span> 分别组成围绕原点的分段光滑闭曲线. 由已知条件可知 <span class="tex-math">L_0\cup L_1^-</span> 和 <span class="tex-math">L_0\cup L_2</span> 上曲线积分相等，有 <span class="tex-math tex-display">\begin{gather*}
\oint\limits_{L_0\cup L_1^-}\frac{2xy\,\mathrm{d}x+\varphi(x)\,\mathrm{d}y}{x^4+y^2}=\oint\limits_{L_0\cup L_2}\frac{2xy\,\mathrm{d}x+\varphi(x)\,\mathrm{d}y}{x^4+y^2}\\
\Rightarrow\int\limits_{L_2}+\int\limits_{L_0}=\int\limits_{L_0}+\int\limits_{L_1^-}
\Rightarrow\int\limits_{L_2}-\int\limits_{L_1^-}=0
\Rightarrow\int\limits_{L_2+L_1}=0
\Rightarrow\oint\limits_L\frac{2xy\,\mathrm{d}x+\varphi(x)\,\mathrm{d}y}{x^4+y^2}=0.
\end{gather*}</span></p>
<p>(2) 设 <span class="tex-math">P(x,y)=\dfrac{2xy}{x^4+y^2}</span>，<span class="tex-math">Q(x,y)=\dfrac{\varphi(x)}{x^4+y^2}</span>. 令 <span class="tex-math">\dfrac{\partial P}{\partial y}=\dfrac{\partial Q}{\partial x}</span>，即 <span class="tex-math tex-display">\frac{2x^5-2xy^2}{(x^4+y^2)^2}=\frac{\varphi'(x)(x^4+y^2)-4x^3\varphi(x)}{(x^4+y^2)^2}.</span> 解得 <span class="tex-math">\varphi(x)=-x^2</span>.</p>
<p>(3) 设 <span class="tex-math">D</span> 为正向闭曲线 <span class="tex-math">C_a:x^4+y^2=1</span> 所围的闭区域，则 <span class="tex-math tex-display">\oint\limits_C\frac{2xy\,\mathrm{d}x+\varphi(x)\,\mathrm{d}y}{x^4+y^2}=\oint\limits_{C_a}\frac{2xy\,\mathrm{d}x-x^2\,\mathrm{d}y}{x^4+y^2}</span> 利用格林公式，有 <span class="tex-math tex-display">\oint\limits_{C_a}\frac{2xy\,\mathrm{d}x-x^2\,\mathrm{d}y}{x^4+y^2}=\oint\limits_{C_a}2xy\,\mathrm{d}x-x^2\,\mathrm{d}y=\iint\limits_D(-4x)\,\mathrm{d}x\,\mathrm{d}y=0.</span></p>
</div>
