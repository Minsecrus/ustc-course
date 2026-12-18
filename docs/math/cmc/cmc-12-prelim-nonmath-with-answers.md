---
title: "第 12 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答"
---

# 第 12 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-12-prelim-nonmath) / [答案](/math/cmc/cmc-12-prelim-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-12-prelim-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-12-prelim-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-12-prelim-nonmath/cmc-12-prelim-nonmath.tex) · [🗂️ 原合集（第 29-30 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 214-220 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（每小题 6 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>极限 <span class="tex-math">\displaystyle\lim_{x\to 0}\frac{(x-\sin x)\mathrm{e}^{-x^2}}{\sqrt{1-x^3}-1}=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <strong>【答案】</strong><span class="tex-math">-\dfrac{1}{3}</span>.</p>
<p><strong>【参考解答】</strong>由等价无穷小和洛必达法则，得 <span class="tex-math tex-display">\lim_{x\to 0}\frac{(x-\sin x)\mathrm{e}^{-x^2}}{\sqrt{1-x^3}-1}=-2\lim_{x\to 0}\frac{x-\sin x}{x^3}=-2\lim_{x\to 0}\frac{1-\cos x}{3x^2}=-\frac{1}{3}.</span></p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>设函数 <span class="tex-math">f(x)=(x+1)^n\mathrm{e}^{-x^2}</span>，则 <span class="tex-math">f^{(n)}(-1)=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <strong>【答案】</strong><span class="tex-math">\dfrac{n!}{\mathrm{e}}</span>.</p>
<p><strong>【参考解答】【思路一】</strong>由莱布尼兹公式，得 <span class="tex-math tex-display">\begin{align*}
f^{(n)}(-1)&amp;=\sum_{k=0}^{n}C_n^k\left[(x+1)^n\right]^{(k)}\left(\mathrm{e}^{-x^2}\right)^{(n-k)}\Big|_{x=-1}\\
&amp;=C_n^n\left[(x+1)^n\right]^{(n)}\left(\mathrm{e}^{-x^2}\right)^{(n-n)}\Big|_{x=-1}=n!\,\mathrm{e}^{-1}.
\end{align*}</span></p>
<p><strong>【思路二】</strong>因为 <span class="tex-math">\mathrm{e}^{-x^2}=\mathrm{e}^{-1}+\alpha</span>，其中 <span class="tex-math">\alpha\to 0\ (x\to -1)</span>，故 <span class="tex-math tex-display">f(x)=(x+1)^n\mathrm{e}^{-x^2}=\mathrm{e}^{-1}(x+1)^n+o\big((x+1)^n\big).</span> 于是由 <span class="tex-math">f(x)</span> 泰勒公式中泰勒系数的计算公式，得 <span class="tex-math tex-display">\frac{f^{(n)}(-1)}{n!}=\mathrm{e}^{-1},\ \text{即}\ f^{(n)}(-1)=n!\,\mathrm{e}^{-1}.</span></p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>设 <span class="tex-math">y=f(x)</span> 是由方程 <span class="tex-math">\arctan\dfrac{x}{y}=\ln\sqrt{x^2+y^2}-\dfrac{1}{2}\ln 2+\dfrac{\pi}{4}</span> 确定的隐函数，且满足 <span class="tex-math">f(1)=1</span>，则曲线 <span class="tex-math">y=f(x)</span> 在点 <span class="tex-math">(1,1)</span> 处的切线方程为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <strong>【答案】</strong><span class="tex-math">y=1</span>.</p>
<p><strong>【参考解答】</strong>等式两端关于 <span class="tex-math">x</span> 求导，得 <span class="tex-math tex-display">\frac{\dfrac{y-xy'}{y^2}}{1+\left(\dfrac{x}{y}\right)^2}=\frac{x+yy'}{x^2+y^2},</span> 即 <span class="tex-math">(x+y)y'=y-x</span>，所以 <span class="tex-math">f'(1)=0</span>. 故曲线 <span class="tex-math">y=f(x)</span> 在点 <span class="tex-math">(1,1)</span> 处的切线方程为 <span class="tex-math">y=1</span>.</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>已知 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\sin x}{x}\,\mathrm{d}x=\frac{\pi}{2}</span>，则 <span class="tex-math">\displaystyle\int_0^{+\infty}\!\!\int_0^{+\infty}\frac{\sin x\sin(x+y)}{x(x+y)}\,\mathrm{d}x\,\mathrm{d}y=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <strong>【答案】</strong><span class="tex-math">\dfrac{\pi^2}{8}</span>.</p>
<p><strong>【参考解答】</strong>令 <span class="tex-math">u=x+y</span>，则 <span class="tex-math tex-display">\begin{align*}
I&amp;=\int_0^{+\infty}\frac{\sin x}{x}\,\mathrm{d}x\int_0^{+\infty}\frac{\sin(x+y)}{x+y}\,\mathrm{d}y=\int_0^{+\infty}\frac{\sin x}{x}\,\mathrm{d}x\int_x^{+\infty}\frac{\sin u}{u}\,\mathrm{d}u\\
&amp;=\int_0^{+\infty}\frac{\sin x}{x}\,\mathrm{d}x\left(\int_0^{+\infty}\frac{\sin u}{u}\,\mathrm{d}u-\int_0^{x}\frac{\sin u}{u}\,\mathrm{d}u\right)\\
&amp;=\left(\int_0^{+\infty}\frac{\sin x}{x}\,\mathrm{d}x\right)^2-\int_0^{+\infty}\frac{\sin x}{x}\,\mathrm{d}x\int_0^{x}\frac{\sin u}{u}\,\mathrm{d}u
\end{align*}</span> 令 <span class="tex-math">F(x)=\displaystyle\int_0^{x}\frac{\sin u}{u}\,\mathrm{d}u</span>，则 <span class="tex-math">F'(x)=\dfrac{\sin x}{x}</span>，<span class="tex-math">\displaystyle\lim_{x\to+\infty}F(x)=\frac{\pi}{2}</span>，代入可得 <span class="tex-math tex-display">I=\frac{\pi^2}{4}-\int_0^{+\infty}F(x)F'(x)\,\mathrm{d}x=\frac{\pi^2}{4}-\frac{1}{2}[F(x)]^2\Big|_0^{+\infty}=\frac{\pi^2}{4}-\frac{1}{2}\left(\frac{\pi}{2}\right)^2=\frac{\pi^2}{8}.</span></p>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>设 <span class="tex-math">f(x),g(x)</span> 在 <span class="tex-math">x=0</span> 的某一邻域 <span class="tex-math">U</span> 内有定义，对任意 <span class="tex-math">x\in U</span>，<span class="tex-math">f(x)\ne g(x)</span>，且 <span class="tex-math">\displaystyle\lim_{x\to 0}f(x)=\lim_{x\to 0}g(x)=a&gt;0</span>，则 <span class="tex-math tex-display">\lim_{x\to 0}\frac{[f(x)]^{g(x)}-[g(x)]^{g(x)}}{f(x)-g(x)}=\underline{\hspace{2cm}}.</span></p>
<p><strong>【解答】</strong> <strong>【答案】</strong><span class="tex-math">a^a</span>.</p>
<p><strong>【参考解答】</strong>由极限的保号性，存在一个去心邻域 <span class="tex-math">U_1(0)</span>，当 <span class="tex-math">x\in U_1</span> 时，<span class="tex-math">f(x)&gt;0</span>，<span class="tex-math">g(x)&gt;0</span>. 当 <span class="tex-math">x\to 0</span> 时，<span class="tex-math">\mathrm{e}^x-1\sim x</span>，<span class="tex-math">\ln(1+x)\sim x</span>，故 <span class="tex-math tex-display">\begin{align*}
\text{原式}&amp;=\lim_{x\to 0}[g(x)]^{g(x)}\frac{\left[\dfrac{f(x)}{g(x)}\right]^{g(x)}-1}{f(x)-g(x)}
=a^a\lim_{x\to 0}\frac{\mathrm{e}^{g(x)\ln\frac{f(x)}{g(x)}}-1}{f(x)-g(x)}\\
&amp;=a^a\lim_{x\to 0}\frac{g(x)\ln\dfrac{f(x)}{g(x)}}{f(x)-g(x)}
=a^a\lim_{x\to 0}\frac{g(x)\ln\left[1+\left(\dfrac{f(x)}{g(x)}-1\right)\right]}{f(x)-g(x)}\\
&amp;=a^a\lim_{x\to 0}\frac{g(x)\left[\dfrac{f(x)}{g(x)}-1\right]}{f(x)-g(x)}=a^a.
\end{align*}</span></p>
</dd>
</dl>
</div>

## 二、（10 分）

<div class="exam-body" v-pre>
<p>设数列 <span class="tex-math">\{a_n\}</span> 满足：<span class="tex-math">a_1=1</span>，<span class="tex-math">a_{n+1}=\dfrac{a_n}{(n+1)(a_n+1)}</span>，<span class="tex-math">n\ge 1</span>. 求极限 <span class="tex-math">\displaystyle\lim_{n\to\infty}n!\,a_n</span>.</p>
<p><strong>【解答】</strong> 由题设可知 <span class="tex-math">a_n&gt;0\ (n\ge 1)</span>. 由于 <span class="tex-math tex-display">\begin{align*}
\frac{1}{a_{n+1}}&amp;=(n+1)\left(1+\frac{1}{a_n}\right)=(n+1)+(n+1)\frac{1}{a_n}\\
&amp;=(n+1)+(n+1)\left(n+n\frac{1}{a_{n-1}}\right)\\
&amp;=(n+1)+(n+1)n+(n+1)n\frac{1}{a_{n-1}}
\end{align*}</span> 如此递推可得 <span class="tex-math">\dfrac{1}{a_{n+1}}=(n+1)!\left(\displaystyle\sum_{k=1}^{n}\frac{1}{k!}+\frac{1}{a_1}\right)=(n+1)!\displaystyle\sum_{k=0}^{n}\frac{1}{k!}</span>. 于是可得 <span class="tex-math tex-display">\lim_{n\to\infty}n!\,a_n=\frac{1}{\displaystyle\lim_{n\to\infty}\sum_{k=0}^{n-1}\frac{1}{k!}}=\frac{1}{\mathrm{e}}.</span></p>
</div>

## 三、（12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上连续，<span class="tex-math">f(x)</span> 在 <span class="tex-math">(0,1)</span> 内可导，且 <span class="tex-math">f(0)=0</span>，<span class="tex-math">f(1)=1</span>. 证明：</p>
<p>(1) 存在 <span class="tex-math">x_0\in(0,1)</span> 使得 <span class="tex-math">f(x_0)=2-3x_0</span>；</p>
<p>(2) 存在 <span class="tex-math">\xi,\eta\in(0,1)</span>，且 <span class="tex-math">\xi\ne\eta</span>，使得 <span class="tex-math">[1+f'(\xi)][1+f'(\eta)]=4</span>.</p>
<p><strong>【解答】</strong> (1) 令 <span class="tex-math">F(x)=f(x)-2+3x</span>，则 <span class="tex-math">F(x)</span> 在 <span class="tex-math">[0,1]</span> 上连续，且 <span class="tex-math">F(0)=-2</span>，<span class="tex-math">F(1)=2</span>. 于是由介值定理，存在 <span class="tex-math">x_0\in(0,1)</span>，使得 <span class="tex-math">F(x_0)=0</span>，即 <span class="tex-math tex-display">f(x_0)=2-3x_0.</span></p>
<p>(2) 在区间 <span class="tex-math">[0,x_0]</span>，<span class="tex-math">[x_0,1]</span> 上利用拉格朗日中值定理，存在 <span class="tex-math">\xi,\eta\in(0,1)</span> 且 <span class="tex-math">\xi\ne\eta</span> 使得 <span class="tex-math tex-display">\frac{f(x_0)-f(0)}{x_0-0}=f'(\xi),\quad\frac{f(x_0)-f(1)}{x_0-1}=f'(\eta)</span> 整理即得 <span class="tex-math">[1+f'(\xi)][1+f'(\eta)]=4</span>.</p>
</div>

## 四、（12 分）

<div class="exam-body" v-pre>
<p>已知 <span class="tex-math">z=xf\left(\dfrac{y}{x}\right)+2y\varphi\left(\dfrac{x}{y}\right)</span>，其中 <span class="tex-math">f,\varphi</span> 均为二阶可微函数.</p>
<p>(1) 求 <span class="tex-math">\dfrac{\partial z}{\partial x}</span>，<span class="tex-math">\dfrac{\partial^2 z}{\partial x\partial y}</span>；</p>
<p>(2) 当 <span class="tex-math">f=\varphi</span>，且 <span class="tex-math">\left.\dfrac{\partial^2 z}{\partial x\partial y}\right|_{x=a}=-by^2</span> 时，求 <span class="tex-math">f(y)</span>.</p>
<p><strong>【解答】</strong> (1) 由复合函数求导法则，得 <span class="tex-math tex-display">\begin{align*}
\frac{\partial z}{\partial x}&amp;=f\left(\frac{y}{x}\right)+xf'\left(\frac{y}{x}\right)\left(-\frac{y}{x^2}\right)+2y\varphi'\left(\frac{x}{y}\right)\cdot\frac{1}{y}=f\left(\frac{y}{x}\right)-\frac{y}{x}f'\left(\frac{y}{x}\right)+2\varphi'\left(\frac{x}{y}\right)\\
\frac{\partial^2 z}{\partial x\partial y}&amp;=f'\left(\frac{y}{x}\right)\cdot\frac{1}{x}-\frac{1}{x}f'\left(\frac{y}{x}\right)-\frac{y}{x}f''\left(\frac{y}{x}\right)\cdot\frac{1}{x}+2\varphi''\left(\frac{x}{y}\right)\left(-\frac{x}{y^2}\right)\\
&amp;=-\frac{y}{x^2}f''\left(\frac{y}{x}\right)-\frac{2x}{y^2}\varphi''\left(\frac{x}{y}\right)
\end{align*}</span></p>
<p>(2) 由 (1) 得 <span class="tex-math">\dfrac{y}{a^2}f''\left(\dfrac{y}{a}\right)+\dfrac{2a}{y^2}f''\left(\dfrac{a}{y}\right)=by^2</span>. 令 <span class="tex-math">\dfrac{y}{a}=u</span>，得 <span class="tex-math tex-display">\frac{u}{a}f''(u)+\frac{2}{au^2}f''\left(\frac{1}{u}\right)=a^2bu^2</span> 即 <span class="tex-math">u^3f''(u)+2f''\left(\dfrac{1}{u}\right)=a^3bu^4</span>. 令 <span class="tex-math">u=\dfrac{1}{u}</span>，得 <span class="tex-math">2f''\left(\dfrac{1}{u}\right)+4u^3f''(u)=2a^3b\dfrac{1}{u}</span>. 两式求解得 <span class="tex-math">f''(u)=\dfrac{a^3b}{3}\left(\dfrac{2}{u^4}-u\right)</span>. 两次积分得 <span class="tex-math tex-display">f(u)=\frac{a^3b}{3}\left(\frac{1}{3u^2}-\frac{u^3}{6}\right)+C_1u+C_2</span> 由变量符号描述的无关性，即 <span class="tex-math">f(y)=\dfrac{a^3b}{3}\left(\dfrac{1}{3y^2}-\dfrac{y^3}{6}\right)+C_1y+C_2</span>.</p>
</div>

## 五、（12 分）

<div class="exam-body" v-pre>
<p>计算 <span class="tex-math">I=\displaystyle\oint_{\Gamma}\left|\sqrt{3}y-x\right|\,\mathrm{d}x-5z\,\mathrm{d}z</span>，其中 <span class="tex-math">\Gamma:\begin{cases}x^2+y^2+z^2=8,\\ x^2+y^2=2z\end{cases}</span> 从 <span class="tex-math">z</span> 轴正向往坐标原点看去取逆时钟方向.</p>
<p><strong>【解答】</strong> <strong>【思路一】</strong>改写曲线方程可得参数方程为 <span class="tex-math tex-display">\begin{cases}z=2\\ x^2+y^2=4\end{cases}\Rightarrow\begin{cases}x=2\cos\theta\\ y=2\sin\theta\\ z=2\end{cases}</span> 其中 <span class="tex-math">\theta:0\to 2\pi</span>. 由于曲线上 <span class="tex-math">z=2</span>，积分定义在积分曲线上，故 <span class="tex-math">\,\mathrm{d}z=0</span>. 于是由曲线积分的直接参数方程计算方法，得 <span class="tex-math tex-display">\begin{align*}
I&amp;=\oint_{\Gamma}\left|\sqrt{3}y-x\right|\,\mathrm{d}x=-\int_0^{2\pi}\left|2\sqrt{3}\sin\theta-2\cos\theta\right|2\sin\theta\,\mathrm{d}\theta\\
&amp;=-8\int_0^{2\pi}\left|\frac{\sqrt{3}}{2}\sin\theta-\frac{1}{2}\cos\theta\right|\sin\theta\,\mathrm{d}\theta-8\int_0^{2\pi}\left|\cos\left(\theta+\frac{\pi}{3}\right)\right|\sin\theta\,\mathrm{d}\theta\ \text{（原文如此）}
\end{align*}</span> 令 <span class="tex-math">\theta+\dfrac{\pi}{3}=t</span>，根据周期函数的积分性质，得 <span class="tex-math tex-display">\begin{align*}
I&amp;=-8\int_{\frac{\pi}{3}}^{2\pi+\frac{\pi}{3}}|\cos t|\sin\left(t-\frac{\pi}{3}\right)\,\mathrm{d}t=-8\int_{-\pi}^{\pi}|\cos t|\sin\left(t-\frac{\pi}{3}\right)\,\mathrm{d}t\\
&amp;=-4\int_{-\pi}^{\pi}|\cos t|\left(\sin t-\sqrt{3}\cos t\right)\,\mathrm{d}t=8\sqrt{3}\int_0^{\pi}|\cos t|\cos t\,\mathrm{d}t\quad\left(u=t-\frac{\pi}{2}\right)\\
&amp;=-8\sqrt{3}\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}|\sin u|\sin u\,\mathrm{d}u=0
\end{align*}</span></p>
<p><strong>【思路二】</strong>积分曲线方程可表示为 <span class="tex-math">\begin{cases}z=2\\ x^2+y^2=4\end{cases}</span>. 由于曲线上 <span class="tex-math">z=2</span>，积分定义在积分曲线上，故 <span class="tex-math">\,\mathrm{d}z=0</span>. 于是 <span class="tex-math tex-display">I=\oint_{\Gamma}\left|\sqrt{3}y-x\right|\,\mathrm{d}x=\oint_{C}\left|\sqrt{3}y-x\right|\,\mathrm{d}x</span> 其中 <span class="tex-math">C</span> 为 <span class="tex-math">xOy</span> 面上的圆 <span class="tex-math">x^2+y^2=4</span>，方向取逆时钟方向. <span class="tex-math">C</span> 上 <span class="tex-math">(x,y)</span> 处的法向量为 <span class="tex-math">\vec{n}=\{x,y\}</span>，<span class="tex-math">\vec{t}=\{-y,x\}</span>，且 <span class="tex-math">\vec{t}^{\,0}=\left\{-\dfrac{y}{2},\dfrac{x}{2}\right\}</span>. 于是由两类曲线积分之间的关系，得 <span class="tex-math tex-display">I=\oint_{C}\left|\sqrt{3}y-x\right|\left(-\frac{y}{2}\right)\,\mathrm{d}s</span> 由于积分曲线关于原点对称，且被积函数 <span class="tex-math tex-display">f(x,y)=\left|\sqrt{3}y-x\right|\left(-\frac{y}{2}\right)</span> 关于 <span class="tex-math">x,y</span> 变量为奇函数，即 <span class="tex-math">f(-x,-y)=-f(x,y)</span>，故由对弧长的曲线积分偶倍奇零的计算性质，得 <span class="tex-math">I=0</span>.</p>
</div>

## 六、（12 分）

<div class="exam-body" v-pre>
<p>证明 <span class="tex-math">f(n)=\displaystyle\sum_{m=1}^{n}\int_0^m\cos\frac{2\pi n[x+1]}{m}\,\mathrm{d}x</span> 等于 <span class="tex-math">n</span> 的所有因子（包 1 和 <span class="tex-math">n</span> 本身）之和，其中 <span class="tex-math">[x+1]</span> 表示不超过 <span class="tex-math">x+1</span> 的最大整数，并计算 <span class="tex-math">f(2021)</span>.</p>
<p><strong>【解答】</strong> 由积分对区间的可加性，有 <span class="tex-math tex-display">\begin{align*}
\int_0^m\cos\frac{2\pi n[x+1]}{m}\,\mathrm{d}x&amp;=\sum_{k=1}^{m}\int_{k-1}^{k}\cos\frac{2\pi n[x+1]}{m}\,\mathrm{d}x\\
&amp;=\sum_{k=1}^{m}\int_{k-1}^{k}\cos\frac{2\pi nk}{m}\,\mathrm{d}x=\sum_{k=1}^{m}\cos k\frac{2\pi n}{m}
\end{align*}</span> 如果 <span class="tex-math">m</span> 是 <span class="tex-math">n</span> 的因子，则 <span class="tex-math">\displaystyle\int_0^m\cos\frac{2\pi n[x+1]}{m}\,\mathrm{d}x=m</span>；否则，由三角恒等式，有 <span class="tex-math tex-display">\sum_{k=1}^{m}\cos kt=\cos\frac{m+1}{2}t\cdot\frac{\sin\dfrac{mt}{2}}{\sin\dfrac{t}{2}}</span> 于是得 <span class="tex-math tex-display">\int_0^m\cos\frac{2\pi n[x+1]}{m}\,\mathrm{d}x=\cos\left(\frac{m+1}{2}\cdot\frac{2\pi n}{m}\right)\cdot\frac{\sin\left(\dfrac{m}{2}\cdot\dfrac{2\pi n}{m}\right)}{\sin\dfrac{2\pi n}{2m}}=0</span> 由此得 <span class="tex-math">f(2021)=1+43+47+2021=2112</span>.</p>
</div>

## 七、（14 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">u_n=\displaystyle\int_0^1\frac{\,\mathrm{d}t}{(1+t^4)^n}\quad(n\ge 1)</span>.</p>
<p>(1) 证明数列 <span class="tex-math">\{u_n\}</span> 收敛，并求极限 <span class="tex-math">\displaystyle\lim_{n\to\infty}u_n</span>；</p>
<p>(2) 证明级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}(-1)^nu_n</span> 条件收敛；</p>
<p>(3) 证明当 <span class="tex-math">p\ge 1</span> 时级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{u_n}{n^p}</span> 收敛，并求级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{u_n}{n}</span> 的和.</p>
<p><strong>【解答】</strong> (1) 对任意 <span class="tex-math">\varepsilon&gt;0</span>，取 <span class="tex-math">0&lt;a&lt;\dfrac{\varepsilon}{2}</span>，将积分区间分成两段，得 <span class="tex-math tex-display">u_n=\int_0^1\frac{\,\mathrm{d}t}{(1+t^4)^n}=\int_0^a\frac{\,\mathrm{d}t}{(1+t^4)^n}+\int_a^1\frac{\,\mathrm{d}t}{(1+t^4)^n}</span> 由于 <span class="tex-math tex-display">\int_a^1\frac{\,\mathrm{d}t}{(1+t^4)^n}\le\frac{1-a}{(1+a^4)^n}&lt;\frac{1}{(1+a^4)^n}\to 0\ (n\to\infty)</span> 所以存在正整数 <span class="tex-math">N</span>，当 <span class="tex-math">n&gt;N</span> 时，<span class="tex-math">\displaystyle\int_a^1\frac{\,\mathrm{d}t}{(1+t^4)^n}&lt;\frac{\varepsilon}{2}</span>，从而 <span class="tex-math tex-display">0\le u_n&lt;a+\int_a^1\frac{\,\mathrm{d}t}{(1+t^4)^n}&lt;\frac{\varepsilon}{2}+\frac{\varepsilon}{2}=\varepsilon</span> 所以 <span class="tex-math">\displaystyle\lim_{n\to\infty}u_n=0</span>.</p>
<p>(2) 显然 <span class="tex-math">0&lt;u_{n+1}=\displaystyle\int_0^1\frac{\,\mathrm{d}t}{(1+t^4)^{n+1}}\le\int_0^1\frac{\,\mathrm{d}t}{(1+t^4)^n}=u_n</span>，即 <span class="tex-math">u_n</span> 单调递减，又 <span class="tex-math">\displaystyle\lim_{n\to\infty}u_n=0</span>，故由莱布尼兹判别法知，<span class="tex-math">\displaystyle\sum_{n=1}^{\infty}(-1)^nu_n</span> 收敛. 又当 <span class="tex-math">n\ge 2</span> 时，有 <span class="tex-math tex-display">u_n=\int_0^1\frac{\,\mathrm{d}t}{(1+t^4)^n}\ge\int_0^1\frac{\,\mathrm{d}t}{(1+t)^n}=\frac{1}{n-1}\left(1-2^{1-n}\right)</span> 由于 <span class="tex-math">\displaystyle\sum_{n=2}^{\infty}\frac{1}{n-1}</span> 发散，<span class="tex-math">\displaystyle\sum_{n=2}^{\infty}\frac{1}{n-1}\frac{1}{2^{n-1}}</span> 收敛，所以 <span class="tex-math">\displaystyle\sum_{n=2}^{\infty}\frac{1}{n-1}\left(1-\frac{1}{2^{n-1}}\right)</span> 发散，从而 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}u_n</span> 发散. 因此级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}(-1)^nu_n</span> 条件收敛.</p>
<p>(3) 先求 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{u_n}{n}</span> 的和. 因为 <span class="tex-math tex-display">\begin{align*}
u_n&amp;=\int_0^1\frac{\,\mathrm{d}t}{(1+t^4)^n}=\frac{t}{(1+t^4)^n}\bigg|_0^1+n\int_0^1\frac{4t^4}{(1+t^4)^{n+1}}\,\mathrm{d}t\\
&amp;=\frac{1}{2^n}+4n\int_0^1\frac{t^4}{(1+t^4)^{n+1}}\,\mathrm{d}t=\frac{1}{2^n}+4n\int_0^1\frac{1+t^4-1}{(1+t^4)^{n+1}}\,\mathrm{d}t\\
&amp;=\frac{1}{2^n}+4n\left(u_n-u_{n+1}\right)
\end{align*}</span> 所以 <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac{u_n}{n}=\sum_{n=1}^{\infty}\frac{1}{n2^n}+4\sum_{n=1}^{\infty}\left(u_n-u_{n+1}\right)=\sum_{n=1}^{\infty}\frac{1}{n2^n}+4u_1</span> 由 <span class="tex-math">\ln(1+x)=\displaystyle\sum_{n=1}^{\infty}(-1)^{n-1}\frac{x^n}{n}</span>，取 <span class="tex-math">x=-\dfrac{1}{2}</span>，得 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{1}{n2^n}=\ln 2</span>，又 <span class="tex-math tex-display">u_1=\int_0^1\frac{\,\mathrm{d}t}{1+t^4}=\frac{\sqrt{2}}{8}\left[\pi+2\ln(1+\sqrt{2})\right]</span> 故得 <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac{u_n}{n}=\ln 2+\frac{\sqrt{2}}{2}\left[\pi+2\ln(1+\sqrt{2})\right].</span> 由于当 <span class="tex-math">p\ge 1</span> 时，有 <span class="tex-math">\dfrac{u_n}{n^p}\le\dfrac{u_n}{n}</span>，又 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{u_n}{n}</span> 收敛，所以级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{u_n}{n^p}</span> 收敛.</p>
</div>
