---
title: "第 4 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答"
---

# 第 4 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-04-prelim-nonmath) / [答案](/math/cmc/cmc-04-prelim-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-04-prelim-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（90 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-04-prelim-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-04-prelim-nonmath/cmc-04-prelim-nonmath.tex) · [🗂️ 原合集（第 20-21 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 175-179 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、简答下列各题（本题共 5 个小题，每题 6 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求极限 <span class="tex-math">\displaystyle\lim_{n\to\infty}\left(n!\right)^{\frac{1}{n^2}}</span>.</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">\left(n!\right)^{\frac{1}{n^2}}=e^{\frac{1}{n^2}\ln(n!)}</span>，而 <span class="tex-math tex-display">\frac{1}{n^2}\ln\left(n!\right)\le\frac{1}{n}\left(\frac{\ln 1}{1}+\frac{\ln 2}{2}+\cdots+\frac{\ln n}{n}\right),\quad\text{且}\ \lim_{n\to\infty}\frac{\ln n}{n}=0.</span> 所以 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{1}{n}\left(\frac{\ln 1}{1}+\frac{\ln 2}{2}+\cdots+\frac{\ln n}{n}\right)=0</span>. 即 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{1}{n^2}\ln\left(n!\right)=0\Rightarrow\lim_{n\to\infty}\left(n!\right)^{\frac{1}{n^2}}=1</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求通过直线 <span class="tex-math">L:\begin{cases}2x+y-3z+2=0,\\ 5x+5y-4z+3=0\end{cases}</span> 的两个相互垂直的平面 <span class="tex-math">\pi_1,\pi_2</span>，使其中一个平面过点 <span class="tex-math">\left(4,-3,1\right)</span>.</p>
<p><strong>【解答】</strong> 过直线 <span class="tex-math">L</span> 的平面束方程为 <span class="tex-math">\lambda\left(2x+y-3z+2\right)+\mu\left(5x+5y-4z+3\right)=0</span>，即 <span class="tex-math tex-display">(2\lambda+5\mu)x+\left(\lambda+5\mu\right)y-\left(3\lambda+4\mu\right)z+2\lambda+3\mu=0.</span> 若平面 <span class="tex-math">\pi_1</span> 过点 <span class="tex-math">\left(4,-3,1\right)</span>，代入得 <span class="tex-math">\lambda+\mu=0</span>，即 <span class="tex-math">\mu=-\lambda</span>，从而 <span class="tex-math">\pi_1</span> 的方程为 <span class="tex-math">3x+4y-z+1=0</span>.</p>
<p>若平面束中的平面 <span class="tex-math">\pi_2</span> 与 <span class="tex-math">\pi_1</span> 垂直，则 <span class="tex-math">3(2\lambda+5\mu)+4\left(\lambda+5\mu\right)+1\left(3\lambda+4\mu\right)=0</span>. 解得 <span class="tex-math">\lambda=-3\mu</span>，从而平面 <span class="tex-math">\pi_2</span> 的方程为 <span class="tex-math">x-2y-5z+3=0</span>.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知函数 <span class="tex-math">z=u(x,y)e^{ax+by}</span>，且 <span class="tex-math">\dfrac{\partial^2u}{\partial x\partial y}=0</span>，确定常数 <span class="tex-math">a,b</span>，使函数 <span class="tex-math">z=z(x,y)</span> 满足方程 <span class="tex-math tex-display">\frac{\partial^2z}{\partial x\partial y}-\frac{\partial z}{\partial x}-\frac{\partial z}{\partial y}+z=0.</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\frac{\partial z}{\partial x}=e^{ax+by}\left[\frac{\partial u}{\partial x}+au(x,y)\right],\quad
\frac{\partial z}{\partial y}=e^{ax+by}\left[\frac{\partial u}{\partial y}+bu(x,y)\right],</span> <span class="tex-math tex-display">\frac{\partial^2z}{\partial x\partial y}=e^{ax+by}\left[b\frac{\partial u}{\partial x}+a\frac{\partial u}{\partial y}+abu(x,y)\right],</span> <span class="tex-math tex-display">\frac{\partial^2z}{\partial x\partial y}-\frac{\partial z}{\partial x}-\frac{\partial z}{\partial y}+z=e^{ax+by}\left[\left(b-1\right)\frac{\partial u}{\partial x}+(a-1)\frac{\partial u}{\partial y}+(ab-a-b+1)u(x,y)\right],</span> 若是上式等于 0，只有 <span class="tex-math">\left(b-1\right)\dfrac{\partial u}{\partial x}+(a-1)\dfrac{\partial u}{\partial y}+(ab-a-b+1)u(x,y)=0</span>，由此可得 <span class="tex-math">a=b=1</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">u=u(x)</span> 连续可微，<span class="tex-math">u(2)=1</span>，且 <span class="tex-math">\displaystyle\int_L\left(x+2y\right)u\,\mathrm{d}x+\left(x+u^3\right)u\,\mathrm{d}y</span> 在右半平面上与路径无关，求 <span class="tex-math">u(x)</span>.</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">\dfrac{\partial\left[\left(x+2y\right)u\right]}{\partial y}=\dfrac{\partial\left[u\left(x+u^3\right)\right]}{\partial x}</span>，得 <span class="tex-math tex-display">\left(x+4u^3\right)u'=u,\quad\text{即}\quad\frac{dx}{du}-\frac{1}{u}x=4u^2,</span> 这是一个一阶线性微分方程，于是由公式有通解为 <span class="tex-math tex-display">x=e^{\ln u}\left(\int 4u^2e^{-\ln u}du+C\right)=u\left(\int 4udu+C\right)=u\left(2u^2+C\right)</span> 由 <span class="tex-math">u(2)=1</span> 得 <span class="tex-math">C=0</span>，所以 <span class="tex-math">u=\left(\dfrac{x}{2}\right)^{1/3}</span>.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>求极限 <span class="tex-math">\displaystyle\lim_{x\to+\infty}\sqrt[3]{x}\int_x^{x+1}\frac{\sin t}{\sqrt{t+\cos t}}\,\mathrm{d}t</span>.</p>
<p><strong>【解答】</strong> 因为当 <span class="tex-math">x&gt;1</span> 时， <span class="tex-math tex-display">\begin{aligned}
\left|\sqrt[3]{x}\int_x^{x+1}\frac{\sin t}{\sqrt{t+\cos t}}dt\right|&amp;\le\sqrt[3]{x}\int_x^{x+1}\frac{1}{\sqrt{t-1}}dt\\
&amp;\le 2\sqrt[3]{x}\left(\sqrt{x}-\sqrt{x-1}\right)=\frac{2\sqrt[3]{x}}{\sqrt{x}+\sqrt{x-1}}\to 0\left(x\to+\infty\right)
\end{aligned}</span> 所以 <span class="tex-math">\displaystyle\lim_{x\to+\infty}\sqrt[3]{x}\int_x^{x+1}\frac{\sin t}{\sqrt{t+\cos t}}dt=0</span>.</p>
</dd>
</dl>
</div>

## 第二题（10 分）

<div class="exam-body" v-pre>
<p>计算 <span class="tex-math">\displaystyle\int_0^{+\infty}e^{-2x}\left|\sin x\right|\,\mathrm{d}x</span>.</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math tex-display">\int_0^{n\pi}e^{-2x}|\sin x|dx=\sum_{k=1}^n\int_{(k-1)\pi}^{k\pi}e^{-2x}|\sin x|dx=\sum_{k=1}^n\int_{(k-1)\pi}^{k\pi}\left(-1\right)^{k-1}e^{-2x}\sin xdx</span> 应用分部积分法，有 <span class="tex-math tex-display">\int_{(k-1)\pi}^{k\pi}\left(-1\right)^{k-1}e^{-2x}\sin xdx=\frac{1}{5}e^{-2k\pi}\left(1+e^{2\pi}\right)</span> 所以有 <span class="tex-math tex-display">\int_0^{n\pi}e^{-2x}|\sin x|dx=\frac{1}{5}\left(1+e^{2\pi}\right)\sum_{k=1}^ne^{-2k\pi}=\frac{1}{5}\left(1+e^{2\pi}\right)\frac{e^{-2\pi}-e^{-2(n+1)\pi}}{1-e^{-2\pi}}</span> 当 <span class="tex-math">n\pi\le x\le(n+1)\pi</span> 时， <span class="tex-math tex-display">\int_0^{n\pi}e^{-2x}|\sin x|dx\le\int_0^{x}e^{-2x}|\sin x|dx\le\int_0^{(n+1)\pi}e^{-2x}|\sin x|dx</span> 当 <span class="tex-math">n\to\infty</span>，由两边夹法则，得 <span class="tex-math tex-display">\int_0^{\infty}e^{-2x}|\sin x|dx=\lim_{x\to\infty}\int_0^{x}e^{-2x}|\sin x|dx=\frac{1}{5}\,\frac{e^{2\pi}+1}{e^{2\pi}-1}.</span></p>
<p><span><strong>【注】</strong></span>如果最后不用夹逼准则，而用 <span class="tex-math tex-display">\int_0^{\infty}e^{-2x}|\sin x|dx=\lim_{n\to\infty}\int_0^{n\pi}e^{-2x}|\sin x|dx=\frac{1}{5}\,\frac{e^{2\pi}+1}{e^{2\pi}-1}.</span> 需要先说明 <span class="tex-math">\displaystyle\int_0^{\infty}e^{-2x}|\sin x|dx</span> 收敛。</p>
</div>

## 第三题（10 分）

<div class="exam-body" v-pre>
<p>求方程 <span class="tex-math">x^2\sin\dfrac{1}{x}=2x-501</span> 的近似解，精确到 <span class="tex-math">0.001</span>.</p>
<p><strong>【解答】</strong> 由泰勒公式 <span class="tex-math">\sin t=t-\dfrac{\sin\left(\theta t\right)}{2}t^2\ \left(0&lt;\theta&lt;1\right)</span>。令 <span class="tex-math">t=\dfrac{1}{x}</span> 得 <span class="tex-math tex-display">\sin\frac{1}{x}=\frac{1}{x}-\frac{\sin\left(\dfrac{\theta}{x}\right)}{2}\left(\frac{1}{x}\right)^2,</span> 代入原方程，得 <span class="tex-math tex-display">x-\frac{1}{2}\sin\left(\frac{\theta}{x}\right)=2x-501\ \text{即}\ x=501-\frac{1}{2}\sin\left(\frac{\theta}{x}\right)\text{。}</span> 由此知 <span class="tex-math">x&gt;500</span>，<span class="tex-math">0&lt;\dfrac{\theta}{x}&lt;\dfrac{1}{500}</span>，所以有 <span class="tex-math">\left|x-501\right|=\dfrac{1}{2}\left|\sin\left(\dfrac{\theta}{x}\right)\right|\le\dfrac{1}{2}\dfrac{\theta}{x}&lt;\dfrac{1}{1000}=0.001</span>，即当 <span class="tex-math">x=501</span> 即为满足题设条件的解。</p>
</div>

## 第四题（12 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">y=f(x)</span> 二阶可导，且 <span class="tex-math">f''(x)&gt;0,f(0)=0,f'(0)=0</span>. 求 <span class="tex-math">\displaystyle\lim_{x\to 0}\frac{x^3f(u)}{f(x)\sin^3u}</span>，其中 <span class="tex-math">u</span> 是曲线 <span class="tex-math">y=f(x)</span> 上点 <span class="tex-math">P(x,f(x))</span> 处切线在 <span class="tex-math">x</span> 轴上的截距.</p>
<p><strong>【解答】</strong> <span class="tex-math">y=f(x)</span> 上点 <span class="tex-math">P(x,f(x))</span> 处切线方程为 <span class="tex-math">Y-f(x)=f'(x)\left(X-x\right)</span>。令 <span class="tex-math">Y=0</span>，<span class="tex-math">X=x-\dfrac{f(x)}{f'(x)}</span>，由此得 <span class="tex-math">u=x-\dfrac{f(x)}{f'(x)}</span> 且有 <span class="tex-math tex-display">\lim_{x\to 0}u=\lim_{x\to 0}\left[x-\frac{f(x)}{f'(x)}\right]=-\lim_{x\to 0}\left[\frac{\dfrac{f(x)-f(0)}{x}}{\dfrac{f'(x)-f'(0)}{x}}\right]=\frac{f'(0)}{f''(0)}=0.</span> 由 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处的二阶泰勒公式， <span class="tex-math tex-display">f(x)=f(0)+f'(0)x+\frac{f''(0)}{2}x^2+o(x^2)=\frac{f''(0)}{2}x^2+o(x^2)</span> 可得 <span class="tex-math tex-display">\begin{aligned}
\lim_{x\to 0}\frac{u}{x}&amp;=1-\lim_{x\to 0}\frac{f(x)}{xf'(x)}=1-\lim_{x\to 0}\frac{\dfrac{f''(0)}{2}x^2+o(x^2)}{xf'(x)}\\
&amp;=1-\frac{1}{2}\lim_{x\to 0}\frac{f''(0)+o(1)}{\dfrac{f'(x)-f'(0)}{x}}=1-\frac{1}{2}\,\frac{f''(0)}{f''(0)}=\frac{1}{2}.
\end{aligned}</span> <span class="tex-math tex-display">\lim_{x\to 0}\frac{x^3f(u)}{f(x)\sin^3u}=\lim_{x\to 0}\frac{x^3\left(\dfrac{f''(0)}{2}u^2+o(u^2)\right)}{u^3\left(\dfrac{f''(0)}{2}x^2+o(x^2)\right)}=\lim_{x\to 0}\frac{x}{u}=2.</span></p>
</div>

## 第五题（12 分）

<div class="exam-body" v-pre>
<p>求最小实数 <span class="tex-math">C</span>，使得满足 <span class="tex-math">\displaystyle\int_0^1\left|f(x)\right|\,\mathrm{d}x=1</span> 的连续的函数 <span class="tex-math">f(x)</span> 都有 <span class="tex-math tex-display">\int_0^1f\left(\sqrt{x}\right)\,\mathrm{d}x\le C.</span></p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">\displaystyle\int_0^1\left|f\left(\sqrt{x}\right)\right|dx=\int_0^1\left|f(t)\right|2tdt\le2\int_0^1\left|f(t)\right|dt=2</span>，取 <span class="tex-math">f_n(x)=(n+1)x^n</span>，则有 <span class="tex-math tex-display">\int_0^1\left|f_n(x)\right|dx=\int_0^1f_n(x)dx=1</span> 而 <span class="tex-math">\displaystyle\int_0^1f_n\left(\sqrt{x}\right)dx=2\int_0^1tf_n\left(t\right)dt=2\frac{n+1}{n+2}=2\left(1-\frac{1}{n+2}\right)\to2\left(n\to\infty\right)</span>。因此最小的实数为 <span class="tex-math">C=2</span>。</p>
</div>

## 第六题（12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 为连续函数，<span class="tex-math">t&gt;0</span>. <span class="tex-math">\Omega</span> 是由抛物面 <span class="tex-math">z=x^2+y^2</span> 和球面 <span class="tex-math">x^2+y^2+z^2=t^2\ (t&gt;0)</span> 所围成起来的部分。定义 <span class="tex-math">\displaystyle F(t)=\iiint\limits_{\Omega}f\left(x^2+y^2+z^2\right)dV</span>，求 <span class="tex-math">F'(t)</span>.</p>
<p><strong>【解答】</strong> <span><strong>【解法一】</strong></span>即 <span class="tex-math">g=g(t)=\dfrac{\sqrt{1+4t^2}-1}{2}</span>，则 <span class="tex-math">\Omega</span> 在 <span class="tex-math">xOy</span> 面上的投影为 <span class="tex-math">x^2+y^2\le g</span>。在曲线 <span class="tex-math">S:\begin{cases}z=x^2+y^2,\\ x^2+y^2+z^2=t^2\end{cases}</span> 上任取一点 <span class="tex-math">(x,y,z)</span>，则圆雕（原文如此）到点的射线和 <span class="tex-math">z</span> 轴的夹角为 <span class="tex-math tex-display">\theta_t=\arccos\frac{z}{t}=\arccos\frac{g}{t}\text{。}</span> 取 <span class="tex-math">\Delta t&gt;0</span>，则 <span class="tex-math">\theta_t&gt;\theta_{t+\Delta t}</span>。对于固定的 <span class="tex-math">t&gt;0</span>，考虑积分差 <span class="tex-math">F(t+\Delta t)-F(t)</span>，这是一个在厚度为 <span class="tex-math">\Delta t</span> 的球壳上的积分。原点到球壳边缘上的点的射线和 <span class="tex-math">z</span> 轴的夹角在 <span class="tex-math">\theta_t,\theta_{t+\Delta t}</span> 之间。用球坐标计算积分，由积分的连续性可知，存在 <span class="tex-math">\alpha=\alpha\left(\Delta t\right)</span>，<span class="tex-math">\theta_{t+\Delta t}\le\alpha\le\theta_t</span> 使得 <span class="tex-math tex-display">F(t+\Delta t)-F(t)=\int_0^{2\pi}d\varphi\int_0^{\alpha}d\theta\int_t^{t+\Delta t}f(r^2)r^2\sin\theta dr</span> 即 <span class="tex-math">\displaystyle F(t+\Delta t)-F(t)=2\pi\left(1-\cos\alpha\right)\int_t^{t+\Delta t}f(r^2)r^2dr</span>. 当 <span class="tex-math">\Delta t\to0^+</span>， <span class="tex-math tex-display">\cos\alpha\to\cos\theta_t=\frac{g(t)}{t},\quad\frac{1}{\Delta t}\int_t^{t+\Delta t}f(r^2)r^2dr\to t^2f(t^2).</span> 故 <span class="tex-math">F(t)</span> 的右导数为 <span class="tex-math tex-display">2\pi\left(1-\frac{g(t)}{t}\right)t^2f(t^2)=\pi\left(2t+1-\sqrt{1+4t^2}\right)tf(t^2).</span> 当 <span class="tex-math">\Delta t&lt;0</span>，考虑 <span class="tex-math">F(t+\Delta t)-F(t)</span> 可得到同样的左导数，因此 <span class="tex-math tex-display">F'(t)=\pi\left(2t+1-\sqrt{1+4t^2}\right)tf(t^2).</span></p>
<p><span><strong>【解法二】</strong></span>令 <span class="tex-math">x=r\cos\theta,y=r\sin\theta,z=z</span>，则区域 <span class="tex-math">\Omega</span> 表示为 <span class="tex-math tex-display">\Omega:0\le\theta\le2\pi,0\le r\le a,r^2\le z\le\sqrt{t^2-r^2},</span> 其中 <span class="tex-math">a</span> 满足 <span class="tex-math">a^2+a^4=t^2</span>，<span class="tex-math">a=\dfrac{\sqrt{1+4t^2}-1}{2}</span>，有 <span class="tex-math tex-display">F(t)=\int_0^{2\pi}d\theta\int_0^ardr\int_{r^2}^{\sqrt{t^2-r^2}}f(r^2+z^2)dz=2\pi\int_0^a\left[\int_{r^2}^{\sqrt{t^2-r^2}}f(r^2+z^2)dz\right]rdr</span> 从而有 <span class="tex-math tex-display">F'(t)=2\pi\left[a\int_{a^2}^{\sqrt{t^2-a^2}}f(a^2+z^2)dz\frac{da}{dt}+\int_0^arf(r^2+t^2-r^2)\frac{t}{\sqrt{t^2-r^2}}dr\right]</span> 注意到 <span class="tex-math">\sqrt{t^2-a^2}=a^2</span>，第一个积分为 0，所以有 <span class="tex-math tex-display">F'(t)=2\pi tf\left(t^2\right)\int_0^a\frac{r}{\sqrt{t^2-r^2}}dr=-\pi tf\left(t^2\right)\int_0^a\frac{d\left(t^2-r^2\right)}{\sqrt{t^2-r^2}}</span> 所以 <span class="tex-math">F'(t)=\pi tf(t^2)\left(2t+1-\sqrt{1+4t^2}\right)</span>.</p>
</div>

## 第七题（14 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n</span> 和 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}b_n</span> 为正项级数，</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">\displaystyle\lim_{n\to\infty}\left(\frac{a_n}{a_{n+1}b_n}-\frac{1}{b_{n+1}}\right)&gt;0</span>，则 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n</span> 收敛；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若 <span class="tex-math">\displaystyle\lim_{n\to\infty}\left(\frac{a_n}{a_{n+1}b_n}-\frac{1}{b_{n+1}}\right)&lt;0</span> 且 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}b_n</span> 发散，则 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n</span> 发散.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 设 <span class="tex-math">\displaystyle\lim_{n\to\infty}\left(\frac{a_n}{a_{n+1}b_n}-\frac{1}{b_{n+1}}\right)=2\delta&gt;\delta&gt;0</span>，则存在 <span class="tex-math">N\in\mathbf{N}</span>，对于任意的 <span class="tex-math">n\ge N</span> 时， <span class="tex-math tex-display">\frac{a_n}{a_{n+1}b_n}-\frac{1}{b_{n+1}}&gt;\delta,\quad\frac{a_n}{b_n}-\frac{a_{n+1}}{b_{n+1}}&gt;\delta a_{n+1},\quad a_{n+1}&lt;\frac{1}{\delta}\left(\frac{a_n}{b_n}-\frac{a_{n+1}}{b_{n+1}}\right)</span> <span class="tex-math tex-display">\sum_{n=N}^{m}a_{n+1}&lt;\frac{1}{\delta}\sum_{n=N}^{m}\left(\frac{a_n}{b_n}-\frac{a_{n+1}}{b_{n+1}}\right)\le\frac{1}{\delta}\left(\frac{a_N}{b_N}-\frac{a_{m+1}}{b_{m+1}}\right)\le\frac{1}{\delta}\,\frac{a_N}{b_N},</span> 因而 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n</span> 的部分和有上界，从而 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n</span> 收敛。</p>
<p>(2) 若 <span class="tex-math">\displaystyle\lim_{n\to\infty}\left(\frac{a_n}{a_{n+1}b_n}-\frac{1}{b_{n+1}}\right)&lt;\delta&lt;0</span>，则存在 <span class="tex-math">N\in\mathbf{N}</span>，对于任意的 <span class="tex-math">n\ge N</span> 时，<span class="tex-math">\dfrac{a_n}{a_{n+1}}&lt;\dfrac{b_n}{b_{n+1}}</span>，有 <span class="tex-math tex-display">a_{n+1}&gt;\frac{b_{n+1}}{b_n}a_n&gt;\cdots&gt;\frac{b_{n+1}}{b_n}\,\frac{b_n}{b_{n-1}}\cdots\frac{b_{N+1}}{b_N}a_N=\frac{a_N}{b_N}b_{n+1},</span> 于是由 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}b_n</span> 发散，得到 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_n</span> 发散。</p>
</div>
