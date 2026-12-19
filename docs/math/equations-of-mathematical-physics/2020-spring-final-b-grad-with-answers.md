---
title: "2020 年春季学期数理方程（B）期末试卷（毕业年级重修）及参考解答"
---

# 2020 年春季学期数理方程（B）期末试卷（毕业年级重修）及参考解答

<div class="exam-links">

[试题](/math/equations-of-mathematical-physics/2020-spring-final-b-grad) / [答案](/math/equations-of-mathematical-physics/2020-spring-final-b-grad-answers) / **试题+答案** · [下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/equations-of-mathematical-physics/pdf/2020-spring-final-b-grad-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/equations-of-mathematical-physics/latex/2020-spring-final-b-grad/2020-spring-final-b-grad.tex)

</div>

## 一、（共 18 分）

<div class="exam-body" v-pre>
<p>求解下列 Cauchy 问题.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
u_{tt} = 4u_{xx}, &amp; (t&gt;0,\ -\infty&lt;x&lt;+\infty)\\
u\big|_{t=0} = x^2,\quad u_t\big|_{t=0} = \cos 2x.
\end{cases}</span></p>
<p><strong>【解答】</strong> 通解 <span class="tex-math">u(t,x) = f(x-2t) + g(x+2t)</span>. 代入初值条件： <span class="tex-math tex-display">\begin{cases}
u(0,x) = f(x) + g(x) = x^2, &amp; \text{\textcircled{1}}\\
u_t(0,x) = -2f'(x) + 2g'(x) = \cos 2x. &amp; \text{\textcircled{2}}
\end{cases}</span> ② 积分得 <span class="tex-math tex-display">-f(x) + g(x) = \frac{1}{4}\sin 2x. \qquad \text{\textcircled{3}}</span> 联立 ①③ 解得 <span class="tex-math tex-display">\begin{cases}
f(x) = \dfrac{1}{2}\left(x^2 - \dfrac{1}{4}\sin 2x\right),\\[2mm]
g(x) = \dfrac{1}{2}\left(x^2 + \dfrac{1}{4}\sin 2x\right).
\end{cases}</span> <span class="tex-math tex-display">\Rightarrow\ u(t,x) = \frac{1}{2}\left[(x-2t)^2 - \frac{1}{4}\sin 2(x-2t)\right] + \frac{1}{2}\left[(x+2t)^2 + \frac{1}{4}\sin 2(x+2t)\right].</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
\dfrac{\partial^2 u}{\partial x\partial y} = 20,\\[3mm]
u(0,y) = y^2,\quad u(x,0) = \sin x.
\end{cases}</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\frac{\partial^2 u}{\partial x\partial y} = 20 \xrightarrow{\text{积分}} u(x,y) = 20xy + f(x) + g(y).</span> 代入初值条件 <span class="tex-math tex-display">\begin{cases}
u(0,y) = g(y) = y^2,\\
u(x,0) = f(x) = \sin x.
\end{cases}</span> <span class="tex-math tex-display">\Rightarrow\ u(t,x) = 20xy + y^2 + \sin x.</span> <span class="exam-errata">（勘误：上式左端 <span class="tex-math">u(t,x)</span> 应为 <span class="tex-math">u(x,y)</span>）</span></p>
</dd>
</dl>
</div>

## 二、（共 18 分）

<div class="exam-body" v-pre>
<p>求以下固有值问题的固有值和固有函数.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
Y''(x) + \lambda Y(x) = 0, &amp; (0&lt;x&lt;\pi)\\
Y'(0) = 0,\quad Y'(\pi) = 0.
\end{cases}</span></p>
<p><strong>【解答】</strong> 由 S-L 定理 <span class="tex-math">\Rightarrow \lambda \geqslant 0</span>.</p>
<p>不含 I、III 类边界条件 <span class="tex-math">\Rightarrow \lambda = 0</span> 对应 <span class="tex-math">Y_0(x) = 1</span>.</p>
<p><span class="tex-math">\lambda = k^2 &gt; 0</span> 时，通解为 <span class="tex-math">Y(x) = A\cos kx + B\sin kx</span>. 代入边界条件： <span class="tex-math tex-display">\begin{cases}
Y'(0) = Bk = 0 \Rightarrow B = 0,\\
Y'(\pi) = -Ak\sin k\pi = 0 \Rightarrow k = n,\quad n = 1,2,3,\dots
\end{cases}</span> <span class="tex-math">\Rightarrow</span> 固有值 <span class="tex-math">\lambda_n = n^2</span>，相应的固有函数 <span class="tex-math">Y_n(x) = \cos nx</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
x^2Y''(x) + xY'(x) + \lambda Y(x) = 0, &amp; (1&lt;x&lt;b)\\
Y(1) = 0,\quad Y'(b) = 0.
\end{cases}</span></p>
<p><strong>【解答】</strong> 由 S-L 定理，含 I 类边界条件 <span class="tex-math">\Rightarrow \lambda = k^2 &gt; 0</span>.</p>
<p>令 <span class="tex-math">x = \mathrm{e}^t</span>，<span class="tex-math">t = \ln x</span>，则 <span class="tex-math tex-display">\frac{\,\mathrm{d}Y}{\,\mathrm{d}x} = \frac{\,\mathrm{d}Y}{\,\mathrm{d}t}\cdot\frac{\,\mathrm{d}t}{\,\mathrm{d}x} = \frac{1}{x}\cdot\frac{\,\mathrm{d}Y}{\,\mathrm{d}t},</span> <span class="tex-math tex-display">\frac{\,\mathrm{d}^2 Y}{\,\mathrm{d}x^2} = \frac{1}{x}\cdot\frac{\,\mathrm{d}^2 Y}{\,\mathrm{d}t^2}\cdot\frac{\,\mathrm{d}t}{\,\mathrm{d}x} - \frac{1}{x^2}\cdot\frac{\,\mathrm{d}Y}{\,\mathrm{d}t} = \frac{1}{x^2}\left(\frac{\,\mathrm{d}^2 Y}{\,\mathrm{d}t^2} - \frac{\,\mathrm{d}Y}{\,\mathrm{d}t}\right)</span> <span class="tex-math">\Rightarrow\ x^2Y''(x) + xY'(x) = \dfrac{\,\mathrm{d}^2 Y}{\,\mathrm{d}t^2}</span> <span class="tex-math">\Rightarrow</span> 原方程化为 <span class="tex-math">\dfrac{\,\mathrm{d}^2 Y}{\,\mathrm{d}t^2} + \lambda Y = 0</span>.</p>
<p>通解 <span class="tex-math">Y(t) = A\cos kt + B\sin kt</span>，即 <span class="tex-math">Y(x) = A\cos(k\ln x) + B\sin(k\ln x)</span>.</p>
<p>代入边界条件： <span class="tex-math tex-display">\begin{cases}
Y(1) = A = 0,\\
Y'(b) = B\cos(k\ln b)\cdot\dfrac{k}{b} = 0 \Rightarrow k\ln b = \dfrac{\pi}{2} + n\pi,\quad n = 0,1,2,\dots
\end{cases}</span> <span class="tex-math">\Rightarrow</span> 固有值 <span class="tex-math">\lambda_n = \left(\dfrac{2n+1}{2\ln b}\pi\right)^2</span>，相应的固有函数 <span class="tex-math">Y_n(x) = \sin\left(\sqrt{\lambda_n}\ln x\right)</span>.</p>
</dd>
</dl>
</div>

## 三、（共 18 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求周期边界条件下 <span class="tex-math tex-display">\begin{cases}
u_{tt} = u_{xx}, &amp; (t&gt;0,\ 0&lt;x&lt;1)\\
u(t,0) = u(t,1),\quad u_x(t,0) = u_x(t,1)
\end{cases}</span> 的分离变量解 <span class="tex-math">u = T(t)X(x)</span>.</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">u(t,x) = T(t)X(x)</span>，有 <span class="tex-math tex-display">\frac{T''(t)}{T(t)} = \frac{X''(x)}{X(x)} = -\lambda.</span> 解固有值问题 <span class="tex-math tex-display">\begin{cases}
X''(x) + \lambda X(x) = 0,\\
X(0) = X(1),\quad X'(0) = X'(1).
\end{cases}</span> 由 S-L 定理，含 I 类周期边界条件，<span class="tex-math">\lambda = k^2 &gt; 0</span><span class="exam-errata">（勘误：周期边界条件还应包含特征值 <span class="tex-math">\lambda = 0</span>，即 <span class="tex-math">\lambda = k^2 \ge 0</span>）</span>.</p>
<p>通解 <span class="tex-math">X(x) = A\cos kx + B\sin kx</span>. 代入边界条件： <span class="tex-math tex-display">\begin{cases}
X(0) = A = A\cos k + B\sin k = X(1),\\
X'(0) = kB = -kA\sin k + kB\cos k = X'(1).
\end{cases}</span> 整理得 <span class="tex-math tex-display">\begin{pmatrix}\cos k - 1 &amp; \sin k\\ -\sin k &amp; \cos k - 1\end{pmatrix}
\begin{pmatrix}A\\ B\end{pmatrix} = \begin{pmatrix}0\\ 0\end{pmatrix}.</span> 要使上述方程组有非零解，系数行列式应为 0： <span class="tex-math tex-display">\begin{vmatrix}\cos k - 1 &amp; \sin k\\ -\sin k &amp; \cos k - 1\end{vmatrix}
= (\cos k - 1)^2 + \sin^2 k = 2 - 2\cos k = 0</span> <span class="tex-math">\Rightarrow\ \cos k = 1</span>，<span class="tex-math">k = 2n\pi</span>，<span class="tex-math">n = 1,2,3,\dots</span></p>
<p><span class="tex-math">\Rightarrow</span> 固有值 <span class="tex-math">\lambda_n = 4n^2\pi^2</span>，相应的固有函数 <span class="tex-math">X_n(x) = \left\{\begin{matrix}\cos 2n\pi x\\ \sin 2n\pi x\end{matrix}\right\}</span>.</p>
<p>解关于 <span class="tex-math">t</span> 的方程：<span class="tex-math">T''(t) + \lambda T(t) = 0</span> <span class="tex-math">\Rightarrow\ T_n(t) = C_n\cos 2n\pi t + D_n\sin 2n\pi t</span> <span class="tex-math tex-display">\begin{align*}
\Rightarrow\ u(t,x) = \sum_{n=1}^{\infty} \Big[&amp;(C_n\cos 2n\pi t + D_n\sin 2n\pi t)\cdot\cos 2n\pi x\\
&amp;+ (C_n'\cos 2n\pi t + D_n'\sin 2n\pi t)\cdot\sin 2n\pi x\Big].
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求解 <span class="tex-math tex-display">\begin{cases}
u_{tt} = u_{xx}, &amp; (t&gt;0,\ 0&lt;x&lt;1)\\
u(t,0) = u(t,1),\quad u_x(t,0) = u_x(t,1),\\
u(0,x) = \sin 2\pi x,\quad u_t(0,x) = 2\pi\cos 2\pi x.
\end{cases}</span></p>
<p><strong>【解答】</strong> 由 (1) 已知分离变量解的形式，代入初始条件： <span class="tex-math tex-display">u(0,x) = \sum_{n=1}^{\infty} \left(C_n\cos 2n\pi x + C_n'\sin 2n\pi x\right) = \sin 2\pi x,</span> 由固有函数的正交性 <span class="tex-math">C_1' = 1</span>，其余系数为 0； <span class="tex-math tex-display">u_t(0,x) = \sum_{n=1}^{\infty} 2n\pi\left(D_n\cos 2n\pi x + D_n'\sin 2n\pi x\right) = 2\pi\cos 2\pi x,</span> 由固有函数的正交性 <span class="tex-math">D_1 = 1</span>，其余系数为 0. <span class="tex-math tex-display">\Rightarrow\ u(t,x) = \cos 2\pi t\sin 2\pi x + \sin 2\pi t\cos 2\pi x = \sin 2\pi(t+x).</span></p>
</dd>
</dl>
</div>

## 四、（共 14 分）

<div class="exam-body" v-pre>
<p>求解 <span class="tex-math tex-display">\begin{cases}
u_t = u_{xx} + u &amp; (t&gt;0,\ -\infty&lt;x&lt;+\infty)\\
u\big|_{t=0} = \delta(x+1)
\end{cases}</span></p>
<p><strong>【解答】</strong> 作傅立叶变换： <span class="tex-math tex-display">\begin{cases}
\hat{u}_t = (-\lambda^2 + 1)\hat{u},\\
\hat{u}\big|_{t=0} = \mathrm{e}^{\mathrm{i}\lambda}.
\end{cases}</span> <span class="tex-math">\Rightarrow</span> 通解 <span class="tex-math">\hat{u}(t,\lambda) = C\mathrm{e}^{(1-\lambda^2)t}</span>. 代入初值条件 <span class="tex-math">\hat{u}(0,\lambda) = C = \mathrm{e}^{\mathrm{i}\lambda}</span> <span class="tex-math tex-display">\Rightarrow\ \hat{u}(t,\lambda) = \mathrm{e}^{(1-\lambda^2)t}\cdot\mathrm{e}^{\mathrm{i}\lambda} = \mathrm{e}^{t}\cdot\mathrm{e}^{-t\lambda^2}\cdot\mathrm{e}^{\mathrm{i}\lambda}.</span> 计算反变换： <span class="tex-math tex-display">\begin{align*}
F^{-1}\left[\mathrm{e}^{-t\lambda^2}\right] &amp;= \frac{1}{2\pi}\int_{-\infty}^{+\infty} \mathrm{e}^{-t\lambda^2}\cdot\mathrm{e}^{\mathrm{i}\lambda x}\,\mathrm{d}\lambda
= \frac{1}{2\pi}\int_{-\infty}^{+\infty} \mathrm{e}^{-t\left(\lambda - \frac{\mathrm{i}x}{2t}\right)^2}\,\mathrm{d}\lambda\cdot\mathrm{e}^{-\frac{x^2}{4t}}\\
&amp;= \frac{1}{2\sqrt{\pi t}}\cdot\mathrm{e}^{-\frac{x^2}{4t}}
\end{align*}</span> <span class="tex-math tex-display">\Rightarrow\ u(t,x) = \mathrm{e}^{t}\cdot\left[\frac{1}{2\sqrt{\pi t}}\cdot\mathrm{e}^{-\frac{x^2}{4t}} \ast \delta(x+1)\right]
= \frac{\mathrm{e}^{t}}{2\sqrt{\pi t}}\cdot\mathrm{e}^{-\frac{(x+1)^2}{4t}}.</span></p>
</div>

## 五、（共 18 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">P_n</span> 为 <span class="tex-math">n</span>-阶勒让德函数，写出 <span class="tex-math">P_0(x), P_1(x), P_2(x)</span>，并计算积分 <span class="tex-math">\displaystyle\int_{-1}^{1}(20+x)\,P_2(x)\,\mathrm{d}x</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">P_0(x) = 1</span>，<span class="tex-math">P_1(x) = x</span>，<span class="tex-math">P_2(x) = \dfrac{1}{2}(3x^2 - 1)</span>. <span class="tex-math tex-display">\int_{-1}^{1}(20+x)P_2(x)\,\mathrm{d}x = 20\int_{-1}^{1}P_0(x)P_2(x)\,\mathrm{d}x + \int_{-1}^{1}P_1(x)P_2(x)\,\mathrm{d}x = 0.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求解以下定解问题，其中 <span class="tex-math">(r,\theta,\varphi)</span> 为球坐标 <span class="tex-math tex-display">\begin{cases}
\Delta_3 u = 0, &amp; (r&lt;2)\\
u\big|_{r=2} = 3\cos 2\theta.
\end{cases}</span></p>
<p><strong>【解答】</strong> 球内轴对称问题通解： <span class="tex-math tex-display">u(r,\theta) = \sum_{n=0}^{\infty} C_n\left(\frac{r}{2}\right)^n P_n(\cos\theta).</span> 代入边界条件： <span class="tex-math tex-display">u(2,\theta) = \sum_{n=0}^{\infty} C_nP_n(\cos\theta) = 3\cos 2\theta,</span> 其中 <span class="tex-math tex-display">3\cos 2\theta = 3\cdot(2\cos^2\theta - 1) = 6\cos^2\theta - 3 = 4\cdot\frac{1}{2}(3\cos^2\theta - 1) - 1 = 4P_2(\cos\theta) - P_0(\cos\theta)</span> <span class="tex-math tex-display">\Rightarrow\ u(2,\theta) = \sum_{n=0}^{\infty} C_nP_n(\cos\theta) = 4P_2(\cos\theta) - P_0(\cos\theta)</span> <span class="tex-math">\Rightarrow\ C_0 = -1</span>，<span class="tex-math">C_2 = 4</span>，其余为 0 <span class="tex-math tex-display">\Rightarrow\ u(r,\theta) = r^2\cdot P_2(\cos\theta) - 1.</span></p>
</dd>
</dl>
</div>

## 六、（共 14 分）

<div class="exam-body" v-pre>
<p>已知平面区域 <span class="tex-math">D = \{(x,y)\mid -\infty&lt;x&lt;+\infty,\ y&lt;1\}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出 <span class="tex-math">D</span> 内泊松方程第一边值问题的格林函数所满足的定解问题，并求出 Green 函数。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{cases}
\Delta_2 G = -\delta(M - M_0),\\
G\big|_{\partial D} = G\big|_{y=1} = 0.
\end{cases}</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/equations-of-mathematical-physics/2020-spring-final-b-grad-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><span class="tex-math tex-display">\begin{align*}
G(M;M_0) &amp;= \frac{1}{2\pi}\ln r - \frac{1}{2\pi}\ln r'\\
&amp;= \frac{1}{2\pi}\ln\frac{r}{r'} = \frac{1}{2\pi}\ln\left(\frac{(x-\xi)^2 + (y-\eta)^2}{(x-\xi)^2 + (y-2+\eta)^2}\right)^{\frac{1}{2}}\\
&amp;= \frac{1}{4\pi}\ln\frac{(x-\xi)^2 + (y-\eta)^2}{(x-\xi)^2 + (y-2+\eta)^2}.
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求解定解问题：其中常数 <span class="tex-math">a&gt;0</span> <span class="tex-math tex-display">\begin{cases}
u_{xx} + a^2u_{yy} = 0, &amp; (-\infty&lt;x&lt;+\infty,\ y&lt;1)\\
u\big|_{y=1} = \varphi(x).
\end{cases}</span></p>
<p><strong>【解答】</strong> 令 <span class="tex-math">s = x</span>，<span class="tex-math">t = \dfrac{y}{a}</span>，则问题化为 <span class="tex-math tex-display">\begin{cases}
u_{ss} + u_{tt} = 0, &amp; -\infty&lt;s&lt;+\infty,\ t&lt;\dfrac{1}{a}\\[2mm]
u\big|_{t=\frac{1}{a}} = \varphi(s).
\end{cases}</span> 由 (1) 知基本解为 <span class="tex-math tex-display">G(M;M_0) = \frac{1}{4\pi}\ln\frac{(s-\xi)^2 + (t-\eta)^2}{(s-\xi)^2 + \left(t - \frac{2}{a} + \eta\right)^2},</span> <span class="tex-math tex-display">\frac{\partial G}{\partial n}\bigg|_{\eta=\frac{1}{a}} = \frac{\partial G}{\partial \eta}\bigg|_{\eta=\frac{1}{a}} = \frac{1}{\pi}\,\frac{t - \frac{1}{a}}{(s-\xi)^2 + \left(t - \frac{1}{a}\right)^2}.</span> <span class="tex-math tex-display">\begin{align*}
\Rightarrow\ u(s,t) &amp;= -\int_{-\infty}^{+\infty}\varphi(\xi)\cdot\frac{\partial G}{\partial n}\bigg|_{\eta=\frac{1}{a}}\,\mathrm{d}\xi
= -\frac{1}{\pi}\int_{-\infty}^{+\infty}\frac{\varphi(\xi)\left(t - \frac{1}{a}\right)}{(s-\xi)^2 + \left(t - \frac{1}{a}\right)^2}\,\mathrm{d}\xi\\
\Rightarrow\ u(x,y) &amp;= -\frac{1}{\pi}\int_{-\infty}^{+\infty}\frac{\varphi(\xi)\left(\frac{y}{a} - \frac{1}{a}\right)}{(x-\xi)^2 + \left(\frac{y}{a} - \frac{1}{a}\right)^2}\,\mathrm{d}\xi
= -\frac{a}{\pi}\int_{-\infty}^{+\infty}\frac{\varphi(\xi)(y-1)}{a^2(x-\xi)^2 + (y-1)^2}\,\mathrm{d}\xi.
\end{align*}</span></p>
</dd>
</dl>
</div>

## 参考公式

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>直角坐标系：<span class="tex-math">\Delta_3 u = \dfrac{\partial^2 u}{\partial x^2} + \dfrac{\partial^2 u}{\partial y^2} + \dfrac{\partial^2 u}{\partial z^2}</span>，</p>
<p>柱坐标系：<span class="tex-math">\Delta_3 u = \dfrac{1}{r}\dfrac{\partial}{\partial r}\left(r\dfrac{\partial u}{\partial r}\right) + \dfrac{1}{r^2}\dfrac{\partial^2 u}{\partial \theta^2} + \dfrac{\partial^2 u}{\partial z^2}</span>，</p>
<p>球坐标系：<span class="tex-math">\Delta_3 u = \dfrac{1}{r^2}\dfrac{\partial}{\partial r}\left(r^2\dfrac{\partial u}{\partial r}\right) + \dfrac{1}{r^2\sin\theta}\dfrac{\partial}{\partial \theta}\left(\sin\theta\dfrac{\partial u}{\partial \theta}\right) + \dfrac{1}{r^2\sin^2\theta}\dfrac{\partial^2 u}{\partial \varphi^2}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">\omega</span> 是 <span class="tex-math">J_\nu(\omega a) = 0</span> 的一个正根，则有模平方 <span class="tex-math">N_{\nu 1}^2 = \|J_\nu(\omega x)\|_1^2 = \dfrac{a^2}{2}J_{\nu+1}^2(\omega a)</span>.</p>
<p>若 <span class="tex-math">\omega</span> 是 <span class="tex-math">J_\nu'(\omega a) = 0</span> 的一个正根，则有模平方 <span class="tex-math">N_{\nu 2}^2 = \|J_\nu(\omega x)\|_2^2 = \dfrac{1}{2}\left[a^2 - \dfrac{\nu^2}{\omega^2}\right]J_\nu^2(\omega a)</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>勒让德多项式：<span class="tex-math">P_n(x) = \dfrac{1}{2^n n!}\dfrac{d^n}{dx^n}(x^2-1)^n,\ n = 0,1,2,3,\dots</span>，</p>
<p>母函数：<span class="tex-math">(1 - 2xt + t^2)^{-\frac{1}{2}} = \displaystyle\sum_{n=0}^{+\infty} P_n(x)t^n</span>，递推公式：<span class="tex-math">P_{n+1}'(x) - P_{n-1}'(x) = (2n+1)P_n(x)</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\frac{1}{\pi}\int_0^{+\infty} e^{-a^2\lambda^2 t}e^{i\lambda x}d\lambda = \frac{1}{\pi}\int_0^{+\infty} e^{-a^2\lambda^2 t}\cos\lambda x\,d\lambda = \frac{1}{2a\sqrt{\pi t}}\exp\left(-\frac{x^2}{4a^2t}\right)</span><span class="exam-errata">（勘误：第一个等号不成立，左端应为 <span class="tex-math">\frac{1}{2\pi}\int_{-\infty}^{+\infty}</span> 或取实部（因虚部 <span class="tex-math">\sin\lambda x</span> 在 <span class="tex-math">(0,+\infty)</span> 上积分不为零））</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>2 维泊松方程基本解为 <span class="tex-math">u = \frac{1}{2\pi}\ln r</span>，这里 <span class="tex-math">(r,\theta)</span> 为极坐标。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>由平面区域 D 内 Poisson 方程第一边值问题的格林函数 <span class="tex-math">G(M;M_0)</span>，求得 Poisson 方程第一边值问题解 <span class="tex-math">u(M)</span> 的公式是： <span class="tex-math tex-display">u(M) = -\int\limits_S \varphi(M_0)\frac{\partial G}{\partial n}(M;M_0)\,dS + \iint\limits_D f(M_0)G(M;M_0)\,dM_0.</span> 其中 <span class="tex-math">S</span> 为 D 的边界。</p>
</dd>
</dl>
</div>
