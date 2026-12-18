---
title: "第 9 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答"
---

# 第 9 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-09-prelim-nonmath) / [答案](/math/cmc/cmc-09-prelim-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-09-prelim-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（114 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-09-prelim-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-09-prelim-nonmath/cmc-09-prelim-nonmath.tex) · [🗂️ 原合集（第 26 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 196-203 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（本题 42 分，共 6 小题，每小题 7 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知可导函数 <span class="tex-math">f(x)</span> 满足 <span class="tex-math">\displaystyle f(x)\cos x+2\int_0^x f(t)\sin t\,\mathrm{d}t=x+1</span>，则 <span class="tex-math">f(x)=\underline{\hspace{3cm}}</span>。</p>
<p><strong>【解答】</strong> 首先令 <span class="tex-math">x=0</span>，则由等式可得 <span class="tex-math">f(0)=1</span>；对等式两端求导数，则有 <span class="tex-math tex-display">\begin{align*}
&amp;f'(x)\cos x-f(x)\sin x+2f(x)\sin x=1\\
\Rightarrow\ &amp;f'(x)\cos x+f(x)\sin x=1\\
\Rightarrow\ &amp;f'(x)+f(x)\tan x=\sec x
\end{align*}</span> 这是一个非齐次的一阶线性微分方程，由计算公式可得 <span class="tex-math tex-display">\begin{align*}
f(x)&amp;=\mathrm{e}^{-\int\tan x\,\mathrm{d}x}\left(\int\sec x\,\mathrm{e}^{\int\tan x\,\mathrm{d}x}\,\mathrm{d}x+C\right)\\
&amp;=\mathrm{e}^{\ln\cos x}\left(\int\frac{1}{\cos x}\mathrm{e}^{-\ln\cos x}\,\mathrm{d}x+C\right)\\
&amp;=\cos x\left(\int\frac{1}{\cos^2 x}\,\mathrm{d}x+C\right)\\
&amp;=\cos x(\tan x+C)=\sin x+C\cos x
\end{align*}</span> 代入初值 <span class="tex-math">f(0)=1</span>，得 <span class="tex-math">C=1</span>，所以 <span class="tex-math">f(x)=\cos x+\sin x</span>。只要求出满足条件的 <span class="tex-math">f(x)</span> 即可，并没有求出所有满足条件的函数。只要满足条件的 <span class="tex-math">f(x)</span> 都为所求的函数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>极限 <span class="tex-math">\displaystyle\lim_{n\to\infty}\sin^2\left(\pi\sqrt{n^2+n}\right)=\underline{\hspace{3cm}}</span>。</p>
<p><strong>【解答】</strong> 由于有平方，所以直接由正弦函数公式 <span class="tex-math tex-display">\begin{gather*}
\sin(n\pi+x)=\pm\sin x\Rightarrow\sin^2(n\pi+x)=\sin^2 x,\\
\Rightarrow\sin^2(x-n\pi)=\sin^2 x,\ n\in\mathbb{Z}
\end{gather*}</span> 于是有 <span class="tex-math tex-display">\begin{align*}
\sin^2\left(\pi\sqrt{n^2+n}\right)&amp;=\sin^2\left(\pi\sqrt{n^2+n}-n\pi\right)\\
&amp;=\sin^2\pi\left(\sqrt{n^2+n}-n\right)=\sin^2\frac{n\pi}{\sqrt{n^2+n}+n}
\end{align*}</span> 所以 <span class="tex-math tex-display">\begin{align*}
\lim_{n\to\infty}\sin^2\left(\pi\sqrt{n^2+n}\right)&amp;=\lim_{n\to\infty}\sin^2\frac{n\pi}{\sqrt{n^2+n}+n}\\
&amp;=\lim_{n\to\infty}\sin^2\frac{n\pi}{\sqrt{n^2+n}+n}=\lim_{n\to\infty}\sin^2\frac{\pi}{2}=1.
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">w=f(u,v)</span> 具有二阶连续偏导数，且 <span class="tex-math">u=x-cy</span>，<span class="tex-math">v=x+cy</span>，其中 <span class="tex-math">c</span> 为非零常数，则 <span class="tex-math">\displaystyle w_{xx}-\frac{1}{c^2}w_{yy}=\underline{\hspace{3cm}}</span>。</p>
<p><strong>【解答】</strong> 这里的复合结构是已知的，所以直接有变量关系图。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/cmc/cmc-09-prelim-nonmath-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>由复合函数求导数，有变量关系图。于是有 <span class="tex-math">w_x=f'_u+f'_v</span>，<span class="tex-math">w_y=-cf'_u+cf'_v</span>；由于连个偏导数仍然具有与原函数函数相同的复合结构，所以对上面的导函数继续求导，则有 <span class="tex-math tex-display">\begin{align*}
w_{xx}&amp;=\left(f'_u\right)'_x+\left(f'_v\right)'_x=f''_{uu}+f''_{uv}+f''_{vu}+f''_{vv}=f''_{uu}+2f''_{uv}+f''_{vv},\\
w_{yy}&amp;=-c\left(f'_u\right)'_y+c\left(f'_v\right)'_y\\
&amp;=-c\left[-cf''_{uu}+cf''_{uv}\right]+c\left[-cf''_{vu}+cf''_{vv}\right]\\
&amp;=c^2\left[f''_{uu}-f''_{uv}-f''_{vu}+f''_{vv}\right]=c^2\left[f''_{uu}-2f''_{uv}+f''_{vv}\right]
\end{align*}</span> 所以 <span class="tex-math tex-display">\begin{align*}
w_{xx}-\frac{1}{c^2}w_{yy}&amp;=f''_{uu}+2f''_{uv}+f''_{vv}-\frac{1}{c^2}\left[c^2\left(f''_{uu}-2f''_{uv}+f''_{vv}\right)\right]\\
&amp;=f''_{uu}+2f''_{uv}+f''_{vv}-\left(f''_{uu}-2f''_{uv}+f''_{vv}\right)=4f''_{uv}.
\end{align*}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">f(x)</span> 具有二阶连续导数，且 <span class="tex-math">f(0)=f'(0)=0</span>，<span class="tex-math">f''(0)=6</span>，则 <span class="tex-math">\displaystyle\lim_{x\to0}\frac{f\left(\sin^2 x\right)}{x^4}=\underline{\hspace{3cm}}</span>。</p>
<p><strong>【解答】</strong> 【解法一】这里是求极限，并且是求自变量趋于 0 的极限；毫无疑问，就是用带皮亚诺余项的泰勒公式，并且由于函数由二阶连续导数，所以可以在 0 点可以展开为二阶带皮亚诺余项的泰勒公式，即有 <span class="tex-math tex-display">\begin{align*}
f(x)&amp;=f(0)+f'(0)x+\frac{f''(0)}{2!}x^2+o\left(x^2\right)\\
&amp;=3x^2+o\left(x^2\right)
\end{align*}</span> 由此可得 <span class="tex-math">f\left(\sin^2 x\right)=3\sin^4 x+o\left(\sin^4 x\right)</span>，所以将其代入可得极限为 <span class="tex-math tex-display">\lim_{x\to0}\frac{f\left(\sin^2 x\right)}{x^4}=\lim_{x\to0}\frac{3\sin^4 x+o\left(\sin^4 x\right)}{x^4}=3.</span> 【解法二】洛必达法则。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>不定积分 <span class="tex-math">\displaystyle I=\int\frac{\mathrm{e}^{-\sin x}\sin 2x}{(1-\sin x)^2}\,\mathrm{d}x=\underline{\hspace{3cm}}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle I=\int\frac{\mathrm{e}^{-\sin x}\sin 2x}{(1-\sin x)^2}\,\mathrm{d}x=\int\frac{\mathrm{e}^{-\sin x}2\sin x}{(1-\sin x)^2}\,\mathrm{d}\sin x</span>，令 <span class="tex-math">\sin x=t</span>，则有 <span class="tex-math tex-display">I=2\int\frac{t\mathrm{e}^{-t}}{(1-t)^2}\,\mathrm{d}t.</span> <span class="tex-math tex-display">\begin{align*}
\int\frac{t\mathrm{e}^{-t}}{(1-t)^2}\,\mathrm{d}t&amp;=-\int\frac{\mathrm{e}^{-t}-t\mathrm{e}^{-t}-\mathrm{e}^{-t}}{(1-t)^2}\,\mathrm{d}t\\
&amp;=-\int\frac{\mathrm{e}^{-t}(1-t)-\mathrm{e}^{-t}}{(1-t)^2}\,\mathrm{d}t=-\int\frac{\mathrm{e}^{-t}}{1-t}\,\mathrm{d}t+\int\frac{\mathrm{e}^{-t}}{(1-t)^2}\,\mathrm{d}t
\end{align*}</span> <span class="tex-math tex-display">\begin{align*}
-\int\frac{\mathrm{e}^{-t}}{1-t}\,\mathrm{d}t&amp;=\int\frac{1}{1-t}\,\mathrm{d}\mathrm{e}^{-t}=\frac{\mathrm{e}^{-t}}{1-t}-\int\mathrm{e}^{-t}\,\mathrm{d}\left(\frac{1}{1-t}\right)\\
&amp;=\frac{\mathrm{e}^{-t}}{1-t}-\int\frac{\mathrm{e}^{-t}}{(1-t)^2}\,\mathrm{d}t
\end{align*}</span> 代入上式可得 <span class="tex-math">\displaystyle\int\frac{t\mathrm{e}^{-t}}{(1-t)^2}\,\mathrm{d}t=\frac{\mathrm{e}^{-t}}{1-t}+C</span>，由于 <span class="tex-math">\sin x=t</span>，所以 <span class="tex-math tex-display">I=\int\frac{\mathrm{e}^{-\sin x}\sin 2x}{(1-\sin x)^2}\,\mathrm{d}x=\frac{2\mathrm{e}^{-\sin x}}{1-\sin x}+C.</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>记曲面 <span class="tex-math">z^2=x^2+y^2</span> 和 <span class="tex-math">z=\sqrt{4-x^2-y^2}</span> 围成的空间区域为 <span class="tex-math">V</span>，则三重积分 <span class="tex-math">\displaystyle\iiint\limits_V z\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z=\underline{\hspace{3cm}}</span>。</p>
<p><strong>【解答】</strong> 【参考解答一】由两个方程，可得边界线方程为 <span class="tex-math">x^2+y^2=2</span>，这个题目由被积函数的结构，只包含一个变量 <span class="tex-math">z</span>，而且用平行于 <span class="tex-math">xOy</span> 的平面取截取立体区域，截面都为圆，所以考虑先二后一的截面法计算要简单。以 <span class="tex-math">z=\sqrt2</span> 作为分割面，将区域分割成上下两部分，则有 <span class="tex-math tex-display">\iiint\limits_V z\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z=\iiint\limits_{\Omega_{\text{上}}}z\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z+\iiint\limits_{\Omega_{\text{下}}}z\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z</span> 其中上下积分区域可以描述为 <span class="tex-math tex-display">\begin{gather*}
\Omega_{\text{上}}:\sqrt2\le z\le2,\ x^2+y^2\le4-z^2;\\
\Omega_{\text{下}}:0\le z\le\sqrt2,\ x^2+y^2\le z^2;
\end{gather*}</span> 所以有 <span class="tex-math tex-display">\begin{align*}
\iiint\limits_{\Omega_{\text{上}}}z\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z&amp;=\int_{\sqrt2}^2 z\,\mathrm{d}z\iint\limits_{D(x)}\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=\int_{\sqrt2}^2 z\left(\pi\left(4-z^2\right)\right)\,\mathrm{d}z=\int_{\sqrt2}^2\left(4\pi z-\pi z^3\right)\,\mathrm{d}z\\
&amp;=\left[2\pi z^2-\frac{\pi z^4}{4}\right]_{\sqrt2}^2=\pi\\
\iiint\limits_{\Omega_{\text{下}}}z\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z&amp;=\int_0^{\sqrt2}z\,\mathrm{d}z\iint\limits_{D(z)}\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=\int_0^{\sqrt2}\pi z^3\,\mathrm{d}z=\left[\frac{\pi z^4}{4}\right]_0^{\sqrt2}=\pi
\end{align*}</span> 所以 <span class="tex-math">\displaystyle\iiint\limits_V z\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z=\iiint\limits_{\Omega_{\text{上}}}z\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z+\iiint\limits_{\Omega_{\text{下}}}z\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z=2\pi</span>.</p>
<p>【参考解答二】使用球面坐标 <span class="tex-math tex-display">\begin{align*}
I&amp;=\iiint\limits_V z\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z\\
&amp;=\int_0^{2\pi}\,\mathrm{d}\theta\int_0^{\pi/4}\,\mathrm{d}\varphi\int_0^2\rho\cos\varphi\cdot\rho^2\sin\varphi\,\mathrm{d}\rho\\
&amp;=2\pi\cdot\frac12\sin^2\varphi\Big|_0^{\pi/4}\cdot\frac14\rho^4\Big|_0^2=2\pi
\end{align*}</span></p>
</dd>
</dl>
</div>

## 二、（本题 14 分）

<div class="exam-body" v-pre>
<p>设二元函数 <span class="tex-math">f(x,y)</span> 在平面上有连续的二阶偏导数，对任意角度 <span class="tex-math">\alpha</span>，定义一元函数 <span class="tex-math tex-display">g_\alpha(t)=f(t\cos\alpha,t\sin\alpha),</span> 若对任何 <span class="tex-math">\alpha</span> 都有 <span class="tex-math">\dfrac{\,\mathrm{d}g_\alpha(0)}{\,\mathrm{d}t}=0</span> 且 <span class="tex-math">\dfrac{\,\mathrm{d}^2 g_\alpha(0)}{\,\mathrm{d}t^2}&gt;0</span>，证明：<span class="tex-math">f(0,0)</span> 是 <span class="tex-math">f(x,y)</span> 的极小值。</p>
<p><strong>【解答】</strong> 根据基于二元函数极值判定极小值的充分条件，如果函数在 <span class="tex-math">(0,0)</span> 点取到极小值，第一步，判定梯度向量为零向量，即 <span class="tex-math">\nabla f(0,0)=\left(f'_x(0,0),f'_y(0,0)\right)=\vec0</span>；</p>
<p>第二步：判定黑塞矩阵为正定矩阵，对于存在二阶连续偏导数的函数，即由三个偏导数构成的矩阵 <span class="tex-math tex-display">\begin{pmatrix}f''_{xx}&amp;f''_{xy}\\ f''_{yx}&amp;f''_{yy}\end{pmatrix}_{(0,0)}=\begin{pmatrix}f''_{xx}&amp;f''_{xy}\\ f''_{xy}&amp;f''_{yy}\end{pmatrix}_{(0,0)}</span> 为正定矩阵。</p>
<p>如果符合这样两个前提条件，则可以判定函数 <span class="tex-math">f(x,y)</span> 在原点 <span class="tex-math">(0,0)</span> 取到极小值，即 <span class="tex-math">f(0,0)</span> 是 <span class="tex-math">f(x,y)</span> 的极小值。</p>
<p>下面，就依据已知条件我们来验证这样两个条件是满足的。两个步骤中需要二元函数的一阶、二阶偏导数，而已知条件是计算函数 <span class="tex-math">g_\alpha(t)</span> 关于 <span class="tex-math">t</span> 的导数，下面就来计算一下，是否会出现需要的描述形式。</p>
<p>根据已知条件，对函数 <span class="tex-math">g_\alpha(t)</span> 关于 <span class="tex-math">t</span> 求导数，其实又是一个复合函数求导数，令 <span class="tex-math">x=t\cos\alpha</span>，<span class="tex-math">y=t\sin\alpha</span>，绘制变量关系图，可得 <span class="tex-math tex-display">\begin{align*}
&amp;g'_\alpha(t)=f'_x(t\cos\alpha,t\sin\alpha)\cdot\cos\alpha+f'_y(t\cos\alpha,t\sin\alpha)\cdot\sin\alpha\\
\Rightarrow\ &amp;g'_\alpha(0)=f'_x(0,0)\cdot\cos\alpha+f'_y(0,0)\cdot\sin\alpha=\left[f'_x(0,0),f'_y(0,0)\right]\cdot(\cos\alpha,\sin\alpha)\\
&amp;=\left\|\left[f'_x(0,0),f'_y(0,0)\right]\right\|\cos\theta,\ \theta=\left(\left[f'_x(0,0),f'_y(0,0)\right],(\cos\alpha,\sin\alpha)\right)=0
\end{align*}</span> 要求对于任意的任何 <span class="tex-math">\alpha</span> 都有 <span class="tex-math">\dfrac{\,\mathrm{d}g_\alpha(0)}{\,\mathrm{d}t}=0</span>，则必定有 <span class="tex-math tex-display">\left\|\left[f'_x(0,0),f'_y(0,0)\right]\right\|=0\Rightarrow f'_x(0,0)=0,\ f'_y(0,0)=0</span> 因此 <span class="tex-math">(0,0)</span> 是二元函数 <span class="tex-math">f(x,y)</span> 的驻点。</p>
<p>根据已知条件，继续求二阶导数，则有 <span class="tex-math tex-display">\begin{align*}
g''_\alpha(t)&amp;=\left(f'_x\right)'_x\cdot\cos\alpha+\left(f'_y\right)'_x\cdot\sin\alpha\\
&amp;=\cos\alpha\left[f''_{xx}\cdot\cos\alpha+f''_{xy}\cdot\sin\alpha\right]+\sin\alpha\left[f''_{yx}\cdot\cos\alpha+f''_{yy}\cdot\sin\alpha\right]\\
&amp;=(\cos\alpha,\sin\alpha)\begin{pmatrix}f''_{xx}\cdot\cos\alpha+f''_{xy}\cdot\sin\alpha\\ f''_{yx}\cdot\cos\alpha+f''_{yy}\cdot\sin\alpha\end{pmatrix}\\
&amp;=(\cos\alpha,\sin\alpha)\begin{pmatrix}f''_{xx}&amp;f''_{xy}\\ f''_{yx}&amp;f''_{yy}\end{pmatrix}\begin{pmatrix}\cos\alpha\\ \sin\alpha\end{pmatrix}
\end{align*}</span> 则由 <span class="tex-math">\dfrac{\,\mathrm{d}^2 g_\alpha(0)}{\,\mathrm{d}t^2}&gt;0</span>，有 <span class="tex-math tex-display">(\cos\alpha,\sin\alpha)\begin{pmatrix}f''_{xx}(0,0)&amp;f''_{xy}(0,0)\\ f''_{xy}(0,0)&amp;f''_{yy}(0,0)\end{pmatrix}\begin{pmatrix}\cos\alpha,\\ \sin\alpha\end{pmatrix}&gt;0</span> 由 <span class="tex-math">\alpha</span> 的任意性，并且向量 <span class="tex-math">(\cos\alpha,\sin\alpha)</span> 为非零向量，由此可知这是一个正定二次型，并且矩阵为实对称矩阵，所以矩阵为正定矩阵。矩阵正定，所以驻点为极小值点。</p>
</div>

## 三、（本题 14 分）

<div class="exam-body" v-pre>
<p>设曲线 <span class="tex-math">\Gamma</span> 为曲线 <span class="tex-math">x^2+y^2+z^2=1</span>，<span class="tex-math">x+z=1</span>，<span class="tex-math">x\ge0</span>，<span class="tex-math">y\ge0</span>，<span class="tex-math">z\ge0</span> 上从点 <span class="tex-math">A(1,0,0)</span> 到点 <span class="tex-math">B(0,0,1)</span> 的一段。求曲线积分 <span class="tex-math">\displaystyle I=\int_\Gamma y\,\mathrm{d}x+z\,\mathrm{d}y+x\,\mathrm{d}z</span>.</p>
<p><strong>【解答】</strong> 【参考解答一】对于曲线积分，尤其是开放曲线的曲线积分，最开始应该考虑的积分计算的直接法，即写出曲线的参数方程来计算曲线积分。用连个方程消去 <span class="tex-math">z</span>，即由 <span class="tex-math">x+z=1</span>，<span class="tex-math">z=1-x</span> 代入球面方程，则有 <span class="tex-math tex-display">\begin{align*}
&amp;x^2+y^2+(1-x)^2=1\Rightarrow2x^2-2x+y^2=0\\
\Rightarrow\ &amp;2\left(x-\frac12\right)^2+y^2=\frac12\Rightarrow4\left(x-\frac12\right)^2+2y^2=1\\
\Rightarrow\ &amp;x=\frac12+\frac12\cos t,\ y=\frac{\sqrt2}{2}\sin t,\\
\Rightarrow\ &amp;z=1-x=\frac12-\frac12\cos t,\ t:0\to\pi
\end{align*}</span> 将它代入积分表达式，则有 <span class="tex-math tex-display">\begin{align*}
I&amp;=\int_0^\pi\left[\frac{\sqrt2}{2}\sin t\left(-\frac12\sin t\right)+\left(\frac12-\frac12\cos t\right)\left(\frac{\sqrt2}{2}\cos t\right)+\left(\frac12+\frac12\cos t\right)\left(\frac12\sin t\right)\right]\,\mathrm{d}t\\
&amp;=I=\int_0^\pi\left[-\frac{\sqrt2}{4}\sin^2 t+\left(\frac{\sqrt2}{4}\cos t-\frac{\sqrt2}{4}\cos^2 t\right)+\left(\frac14\sin t+\frac14\cos t\sin t\right)\right]\,\mathrm{d}t\\
&amp;=I=\int_0^\pi\left[-\frac{\sqrt2}{4}+\frac{\sqrt2}{4}\cos t+\frac14\sin t+\frac14\cos t\sin t\right]\,\mathrm{d}t\\
&amp;=-\frac{\pi\sqrt2}{4}+\frac14\Bigl[-\cos t\Bigr]_0^\pi=\frac12-\frac{\pi\sqrt2}{4}.
\end{align*}</span></p>
<p>【参考解答二】记 <span class="tex-math">\Gamma_1</span> 为从 <span class="tex-math">B</span> 到 <span class="tex-math">A</span> 的直线段，则 <span class="tex-math tex-display">x=t,\ y=0,\ z=1-t,\ 0\le t\le1,</span> <span class="tex-math tex-display">\int\limits_{\Gamma_1}y\,\mathrm{d}x+z\,\mathrm{d}y+x\,\mathrm{d}z=\int_0^1 t\,\mathrm{d}(1-t)=-\frac12.</span> 设 <span class="tex-math">\Gamma</span> 和 <span class="tex-math">\Gamma_1</span> 围成的平面区域 <span class="tex-math">\Sigma</span>，方向按右手法则. 由 Stokes 公式得到 <span class="tex-math tex-display">\begin{align*}
\left(\int\limits_\Gamma+\int\limits_{\Gamma_1}\right)y\,\mathrm{d}x+z\,\mathrm{d}y+x\,\mathrm{d}z&amp;=\iint\limits_\Sigma\begin{vmatrix}\,\mathrm{d}y\,\mathrm{d}z&amp;\,\mathrm{d}z\,\mathrm{d}x&amp;\,\mathrm{d}x\,\mathrm{d}y\\[2pt] \dfrac{\partial}{\partial x}&amp;\dfrac{\partial}{\partial y}&amp;\dfrac{\partial}{\partial z}\\[6pt] y&amp;z&amp;x\end{vmatrix}.\\
&amp;=-\iint\limits_\Sigma\,\mathrm{d}y\,\mathrm{d}z+\,\mathrm{d}z\,\mathrm{d}x+\,\mathrm{d}x\,\mathrm{d}y
\end{align*}</span> 右边三个积分都是 <span class="tex-math">\Sigma</span> 在各个坐标面上的投影面积，而 <span class="tex-math">\Sigma</span> 在 <span class="tex-math">zx</span> 面上投影面积为零. 故 <span class="tex-math tex-display">I+\int\limits_{\Gamma_1}=-\iint\limits_\Sigma\,\mathrm{d}y\,\mathrm{d}z+\,\mathrm{d}x\,\mathrm{d}y.</span> 曲线 <span class="tex-math">\Gamma</span> 在 <span class="tex-math">xy</span> 面上投影的方程为 <span class="tex-math tex-display">\frac{(x-1/2)^2}{(1/2)^2}+\frac{y^2}{\left(1/\sqrt2\right)^2}=1.</span> 又该投影（半个椭圆）的面积得知 <span class="tex-math">\displaystyle\iint\limits_\Sigma\,\mathrm{d}x\,\mathrm{d}y=\frac{\pi}{4\sqrt2}</span>. 同理，<span class="tex-math">\displaystyle\iint\limits_\Sigma\,\mathrm{d}y\,\mathrm{d}z=\frac{\pi}{4\sqrt2}</span>. 这样就有 <span class="tex-math tex-display">I=\frac12-\frac{\pi}{2\sqrt2}.</span></p>
</div>

## 四、（本题 15 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)&gt;0</span> 且在实轴上连续，若对任意实数 <span class="tex-math">t</span>，有 <span class="tex-math">\displaystyle\int_{-\infty}^{+\infty}\mathrm{e}^{-|t-x|}f(x)\,\mathrm{d}x\le1</span>。证明：<span class="tex-math">\forall a,b</span>，<span class="tex-math">a&lt;b</span>，有 <span class="tex-math">\displaystyle\int_a^b f(x)\,\mathrm{d}x\le\frac{b-a+2}{2}</span>.</p>
<p><strong>【解答】</strong> 根据题目的条件，函数 <span class="tex-math">f(x)&gt;0</span>，而且自然常数为底的函数也是大于 0 的，所以，可以知道已知积分中的被积函数 <span class="tex-math">\mathrm{e}^{-|t-x|}f(x)&gt;0</span>，并且积分区间越大，积分值越大，所以由原积分 <span class="tex-math">\displaystyle\int_{-\infty}^{+\infty}\mathrm{e}^{-|t-x|}f(x)\,\mathrm{d}x\le1</span>，当然也就可以得到 <span class="tex-math">\forall a,b\ (a&lt;b)</span>， <span class="tex-math tex-display">\int_a^b\mathrm{e}^{-|t-x|}f(x)\,\mathrm{d}x\le1.</span> 右边要出现 <span class="tex-math">b-a</span> 的表达式，于是由积分的保序性，两边同时关于 <span class="tex-math">t</span> 变量在 <span class="tex-math">[a,b]</span> 积分，可得 <span class="tex-math tex-display">\int_a^b\left[\int_a^b\mathrm{e}^{-|t-x|}f(x)\,\mathrm{d}x\right]\,\mathrm{d}t\le b-a.</span> 左边就是一个先对 <span class="tex-math">x</span> 后对 <span class="tex-math">t</span> 积分的二重积分的累次积分表达式，对于它的操作，好像就积分而言不能执行什么有效的处理。但是，看到二重积分的累次积分表达式，可以尝试性的考虑交换积分次序，即先对 <span class="tex-math">t</span> 求积分，再对 <span class="tex-math">x</span> 积分，于是左边的累次积分也就等于 <span class="tex-math tex-display">\int_a^b\left[\int_a^b\mathrm{e}^{-|t-x|}f(x)\,\mathrm{d}x\right]\,\mathrm{d}t=\int_a^b\left[f(x)\int_a^b\mathrm{e}^{-|t-x|}\,\mathrm{d}t\right]\,\mathrm{d}x</span> 里面对 <span class="tex-math">t</span> 积分，应该就是属于可以计算的了。只要考虑将绝对值去掉就可以了。由于在积分中对 <span class="tex-math">x</span> 在 <span class="tex-math">[a,b]</span> 区间上积分，所以 <span class="tex-math">x</span> 夹在 <span class="tex-math">a</span>，<span class="tex-math">b</span> 之间，因此以 <span class="tex-math">x</span> 作为区间的分割点，则有 <span class="tex-math tex-display">\begin{align*}
\int_a^b\mathrm{e}^{-|t-x|}\,\mathrm{d}t&amp;=\int_a^x\mathrm{e}^{t-x}\,\mathrm{d}t+\int_x^b\mathrm{e}^{x-t}\,\mathrm{d}t\\
&amp;=\Bigl[\mathrm{e}^{t-x}\Bigr]_a^x+\Bigl[-\mathrm{e}^{x-t}\Bigr]_x^b=1-\mathrm{e}^{a-x}-\mathrm{e}^{x-b}+1=2-\mathrm{e}^{a-x}-\mathrm{e}^{x-b}
\end{align*}</span> 所以上面的不等式等价于 <span class="tex-math tex-display">\int_a^b\left[f(x)\left(2-\mathrm{e}^{a-x}-\mathrm{e}^{x-b}\right)\right]\,\mathrm{d}x\le b-a.</span> 将左边拆开，则有 <span class="tex-math tex-display">\int_a^b\left[f(x)\left(2-\mathrm{e}^{a-x}-\mathrm{e}^{x-b}\right)\right]\,\mathrm{d}x=2\int_a^b f(x)\,\mathrm{d}x-\int_a^b\left[f(x)\mathrm{e}^{a-x}\right]\,\mathrm{d}x-\int_a^b\left[f(x)\mathrm{e}^{x-b}\right]\,\mathrm{d}x\le b-a.</span> 即 <span class="tex-math tex-display">\int_a^b f(x)\,\mathrm{d}x\le\frac{b-a}{2}+\frac12\int_a^b\left[f(x)\mathrm{e}^{a-x}\right]\,\mathrm{d}x+\frac12\int_a^b\left[f(x)\mathrm{e}^{x-b}\right]\,\mathrm{d}x</span> 这样，再由已知条件，并且有 <span class="tex-math">t</span> 的任意性，可以将右边的两个积分改写成 <span class="tex-math tex-display">\int_a^b\mathrm{e}^{a-x}f(x)\,\mathrm{d}x=\int_a^b\mathrm{e}^{-|x-a|}f(x)\,\mathrm{d}x\le\int_{-\infty}^{+\infty}\mathrm{e}^{-|x-a|}f(x)\,\mathrm{d}x\le1</span> 因为 <span class="tex-math">x</span> 属于 <span class="tex-math">(-\infty,+\infty)</span> 都有积分小于等于 1，所以同理可得 <span class="tex-math">\displaystyle\int_a^b\mathrm{e}^{x-b}f(x)\,\mathrm{d}x\le1</span>. <span class="tex-math tex-display">\int_a^b f(x)\,\mathrm{d}x\le\frac{b-a}{2}+1.</span></p>
</div>

## 五、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\{a_n\}</span> 为一个数列，<span class="tex-math">p</span> 为固定的正整数，若 <span class="tex-math">\displaystyle\lim_{n\to\infty}\left(a_{n+p}-a_n\right)=\lambda</span>. 证明：<span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{a_n}{n}=\frac{\lambda}{p}</span>.</p>
<p><strong>【解答】</strong> 对于 <span class="tex-math">i=0,1,\dots,p-1</span>，记 <span class="tex-math tex-display">A_n^{(i)}=a_{(n+1)p+i}-a_{np+i}.</span> 由题设 <span class="tex-math">\displaystyle\lim_{n\to\infty}A_n^{(i)}=\lambda</span>，从而 <span class="tex-math tex-display">\lim_n\frac{A_1^{(i)}+A_2^{(i)}+\cdots+A_n^{(i)}}{n}=\lambda.</span> 而 <span class="tex-math">A_1^{(i)}+A_2^{(i)}+\cdots+A_n^{(i)}=a_{(n+1)p+i}-a_{p+i}</span>. 由题设知 <span class="tex-math tex-display">\lim_{n\to\infty}\frac{a_{(n+1)p+i}}{(n+1)p+i}=\lim_{n\to\infty}\frac{a_{(n+1)p+i}}{n}\,\frac{n}{(n+1)p+i}=\frac{\lambda}{p}</span> 对正整数 <span class="tex-math">m</span>，设 <span class="tex-math">m=np+i</span>，其中 <span class="tex-math">0,1,\dots,p-1</span>，从而可以把正整数依照 <span class="tex-math">i</span> 分为 <span class="tex-math">p</span> 个子列类。考虑任何这样的子列，下面极限 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{a_{(n+1)p+i}}{(n+1)p+i}=\frac{\lambda}{p}</span>，故 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{a_m}{m}=\frac{\lambda}{p}</span>.</p>
</div>
