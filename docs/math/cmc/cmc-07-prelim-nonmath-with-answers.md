---
title: "第 7 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答"
---

# 第 7 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答

<div class="exam-links">

[试题](/math/cmc/cmc-07-prelim-nonmath) / [答案](/math/cmc/cmc-07-prelim-nonmath-answers) / **试题+答案** · [下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-07-prelim-nonmath-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-07-prelim-nonmath/cmc-07-prelim-nonmath.tex)

</div>

## 一、填空题（共 5 小题，每小题 6 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>极限 <span class="tex-math">\displaystyle\lim_{n\to\infty}n\left(\frac{\sin\frac{\pi}{n}}{n^2+1}+\frac{\sin\frac{2\pi}{n}}{n^2+2}+\cdots+\frac{\sin\pi}{n^2+n}\right)=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math tex-display">\frac{1}{n+1}\sum_{i=1}^{n}\sin\frac{i\pi}{n}\leq\sum_{i=1}^{n}\frac{\sin\frac{i\pi}{n}}{n+\frac{i}{n}}\leq\frac1n\sum_{i=1}^{n}\sin\frac{i\pi}{n},</span> <span class="tex-math tex-display">\begin{align*}
\lim_{n\to\infty}\frac{1}{n+1}\sum_{i=1}^{n}\sin\frac{i\pi}{n}&amp;=\lim_{n\to\infty}\frac{n}{(n+1)\pi}\frac{\pi}{n}\sum_{i=1}^{n}\sin\frac{i\pi}{n}=\frac1\pi\int_0^{\pi}\sin x\,\mathrm{d}x=\frac2\pi,\\
\lim_{n\to\infty}\frac1n\sum_{i=1}^{n}\sin\frac{i\pi}{n}&amp;=\lim_{n\to\infty}\frac1\pi\frac\pi n\sum_{i=1}^{n}\sin\frac{i\pi}{n}=\frac1\pi\int_0^{\pi}\sin x\,\mathrm{d}x=\frac2\pi.
\end{align*}</span> 所以由夹逼准则，可得原极限为 <span class="tex-math">\dfrac2\pi</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">z=z(x,y)</span> 由方程 <span class="tex-math">F\left(x+\dfrac zy,\,y+\dfrac zx\right)=0</span> 所决定，其中 <span class="tex-math">F(u,v)</span> 具有连续偏导数，且 <span class="tex-math">xF_u+yF_v\neq0</span>，则（结果要求不显含有 <span class="tex-math">F</span> 及其偏导数）<span class="tex-math">x\dfrac{\partial z}{\partial x}+y\dfrac{\partial z}{\partial y}=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> 对等式两端关于 <span class="tex-math">x,y</span> 分别求偏导数，有 <span class="tex-math tex-display">\left(1+\frac1y\frac{\partial z}{\partial x}\right)F_u+\left(\frac1x\frac{\partial z}{\partial x}-\frac{z}{x^2}\right)F_v=0\Rightarrow x\frac{\partial z}{\partial x}=\frac{y\left(zF_v-x^2F_u\right)}{xF_u+yF_v},</span> 类似可得 <span class="tex-math">y\dfrac{\partial z}{\partial y}=\dfrac{x\left(zF_u-y^2F_v\right)}{xF_u+yF_v}</span>，于是有 <span class="tex-math tex-display">x\frac{\partial z}{\partial x}+y\frac{\partial z}{\partial y}=\frac{-xy\left(xF_u+yF_v\right)+z\left(xF_u+yF_v\right)}{xF_u+yF_v}=z-xy.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>曲面 <span class="tex-math">z=x^2+y^2+1</span> 在点 <span class="tex-math">M(1,-1,3)</span> 的切平面与曲面 <span class="tex-math">z=x^2+y^2</span> 所围区域的体积为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> 曲面 <span class="tex-math">z=x^2+y^2+1</span> 在点 <span class="tex-math">M(1,-1,3)</span> 切平面： <span class="tex-math tex-display">2(x-1)-2(y+1)-(z-3)=0,\ \text{即}\ z=2x-2y-1.</span> 联立 <span class="tex-math">\begin{cases}z=x^2+y^2,\\ z=2x-2y-1.\end{cases}</span> 所围区域在 <span class="tex-math">xOy</span> 面上的投影 <span class="tex-math">D</span> 为： <span class="tex-math tex-display">D=\left\{(x,y)\,\middle|\,(x-1)^2+(y+1)^2\leq1\right\},</span> 所求体积为 <span class="tex-math tex-display">V=\iint_D\left[(2x-2y-1)-\left(x^2+y^2\right)\right]\mathrm{d}\sigma=\iint_D\left[1-(x-1)^2-(y+1)^2\right]\mathrm{d}\sigma.</span> 令 <span class="tex-math">x-1=r\cos t</span>，<span class="tex-math">y+1=r\sin t</span>，则原积分为 <span class="tex-math tex-display">V=\int_0^{2\pi}\mathrm{d}t\int_0^1\left(1-r^2\right)r\,\mathrm{d}r=\frac\pi2.</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>函数 <span class="tex-math">f(x)=\begin{cases}3, &amp; x\in[-5,0),\\ 0, &amp; x\in[0,5)\end{cases}</span> 在 <span class="tex-math">(-5,5]</span> 的傅里叶级数在 <span class="tex-math">x=0</span> 收敛的值<span class="blank"></span>.</p>
<p><strong>【解答】</strong> 由狄利克雷收敛定理，容易得到 <span class="tex-math">s(0)=\dfrac32</span>.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设区间 <span class="tex-math">(0,+\infty)</span> 上的函数 <span class="tex-math">u(x)</span> 定义为 <span class="tex-math">u(x)=\displaystyle\int_0^{+\infty}\mathrm{e}^{-xt^2}\,\mathrm{d}t</span>，则 <span class="tex-math">u(x)</span> 的初等函数表达式为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math tex-display">u^2(x)=\int_0^{+\infty}\mathrm{e}^{-xt^2}\,\mathrm{d}t\int_0^{+\infty}\mathrm{e}^{-xs^2}\,\mathrm{d}s=\iint\limits_{s\geq0,\,t\geq0}\mathrm{e}^{-x\left(t^2+s^2\right)}\,\mathrm{d}s\,\mathrm{d}t,</span> 所以 <span class="tex-math tex-display">u^2(x)=\int_0^{\frac\pi2}\mathrm{d}\varphi\int_0^{+\infty}\mathrm{e}^{-x\rho^2}\rho\,\mathrm{d}\rho=\frac{\pi}{4x}\int_0^{+\infty}\mathrm{e}^{-x\rho^2}\,\mathrm{d}_{\rho}\left(x\rho^2\right)=-\frac{\pi}{4x}\mathrm{e}^{-x\rho^2}\Big|_{\rho=0}^{\rho=+\infty}=\frac{\pi}{4x}.</span> 所以有 <span class="tex-math">u(x)=\dfrac{\sqrt\pi}{2\sqrt x}</span>.</p>
</dd>
</dl>
</div>

## 第二题（12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">M</span> 是以三个正半轴为母线的半圆锥面，求其方程。</p>
<p><strong>【解答】</strong> 显然 <span class="tex-math">O(0,0,0)</span> 为 <span class="tex-math">M</span> 的顶点，<span class="tex-math">A(1,0,0)</span>，<span class="tex-math">B(0,1,0)</span>，<span class="tex-math">C(0,0,1)</span> 在 <span class="tex-math">M</span> 上。由三点决定的平面 <span class="tex-math">x+y+z=1</span> 与球面 <span class="tex-math">x^2+y^2+z^2=1</span> 的交线 <span class="tex-math">L</span> 是 <span class="tex-math">M</span> 的准线。</p>
<p>设 <span class="tex-math">P(x,y,z)</span> 是 <span class="tex-math">M</span> 上的点，<span class="tex-math">(u,v,w)</span> 是 <span class="tex-math">M</span> 的母线 <span class="tex-math">OP</span> 与 <span class="tex-math">L</span> 的交点，则 <span class="tex-math">OP</span> 的方程为 <span class="tex-math tex-display">\frac xu=\frac yv=\frac zw=\frac1t,\ \text{即}\ u=xt,\ v=yt,\ z=zt.</span> <span class="exam-errata">（勘误：上式末尾 <span class="tex-math">z=zt</span> 应为 <span class="tex-math">w=zt</span>）</span> 代入准线方程，得 <span class="tex-math">\begin{cases}(x+y+z)t=1,\\ \left(x^2+y^2+z^2\right)t^2=1\end{cases}</span> 消去 <span class="tex-math">t</span>，得圆锥面 <span class="tex-math">M</span> 的方程为 <span class="tex-math">xy+yz+zx=0</span>.</p>
</div>

## 第三题（12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(a,b)</span> 内二次可导，且存在常数 <span class="tex-math">\alpha,\beta</span>，使得对于 <span class="tex-math">\forall x\in(a,b)</span>，有 <span class="tex-math">f'(x)=\alpha f(x)+\beta f''(x)</span>，则 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(a,b)</span> 内无穷次可导.</p>
<p><strong>【解答】</strong> 1. 若 <span class="tex-math">\beta=0</span>。对于 <span class="tex-math">\forall x\in(a,b)</span>，有 <span class="tex-math tex-display">f'(x)=\alpha f(x),\ f''(x)=\alpha f'(x)=\alpha^2f(x),\ \cdots,\ f^{(n)}(x)=\alpha^nf(x).</span> 从而 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(a,b)</span> 内无穷次可导。</p>
<p>2. 若 <span class="tex-math">\beta\neq0</span>。对于 <span class="tex-math">\forall x\in(a,b)</span>，有 <span class="tex-math tex-display">f'(x)=\frac{f'(x)-\alpha f(x)}{\beta}=A_1f'(x)+B_1f(x),\tag{1}</span> <span class="exam-errata">（勘误：式 (1) 左端应为 <span class="tex-math">f''(x)</span>，且 <span class="tex-math">B_1</span> 应为 <span class="tex-math">-\frac{\alpha}{\beta}</span>）</span>其中 <span class="tex-math">A_1=\dfrac1\beta</span>，<span class="tex-math">B_1=\dfrac\alpha\beta</span>.</p>
<p>因为 (1) 右端可导，从而有 <span class="tex-math tex-display">f'''(x)=A_1f''(x)+B_1f'(x).</span> 设 <span class="tex-math">f^{(n)}(x)=A_1f^{(n-1)}(x)+B_1f^{(n-2)}(x)</span>，<span class="tex-math">n&gt;1</span>，则 <span class="tex-math">f^{(n+1)}(x)=A_1f^{(n)}(x)+B_1f^{(n-1)}(x)</span>. 所以 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(a,b)</span> 内无穷次可导。</p>
</div>

## 第四题（14 分）

<div class="exam-body" v-pre>
<p>求级数 <span class="tex-math">\displaystyle\sum_{n=0}^{\infty}\frac{n^3+2}{(n+1)!}(x-1)^n</span> 的收敛域与和函数.</p>
<p><strong>【解答】</strong> 因 <span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{a_{n+1}}{a_n}=\lim_{n\to\infty}\frac{(n+1)^3+2}{(n+1)\left(n^3+2\right)}=0</span>. 所以收敛半径为 <span class="tex-math">R=+\infty</span>，即收敛域为 <span class="tex-math">(-\infty,+\infty)</span>。由 <span class="tex-math tex-display">\frac{n^3+2}{(n+1)!}=\frac{(n+1)n(n-1)}{(n+1)!}+\frac{n+1}{(n+1)!}+\frac{1}{(n+1)!}=\frac{1}{(n-2)!}+\frac{1}{(n)!}+\frac{1}{(n+1)!}\quad(n\geq2)</span> 及幂级数 <span class="tex-math">\displaystyle\sum_{n=2}^{\infty}\frac{(x-1)^n}{(n-2)!}</span>，<span class="tex-math">\displaystyle\sum_{n=0}^{\infty}\frac{(x-1)^n}{(n)!}</span>，<span class="tex-math">\displaystyle\sum_{n=0}^{\infty}\frac{(x-1)^n}{(n+1)!}</span> 的收敛域都为 <span class="tex-math">(-\infty,+\infty)</span>，得 <span class="tex-math tex-display">\sum_{n=0}^{\infty}\frac{n^3+2}{(n+1)!}(x-1)^n=\sum_{n=2}^{\infty}\frac{(x-1)^n}{(n-2)!}+\sum_{n=0}^{\infty}\frac{(x-1)^n}{(n)!}+\sum_{n=0}^{\infty}\frac{(x-1)^n}{(n+1)!}</span> 用 <span class="tex-math">S_1(x),S_2(x),S_3(x)</span> 分别表示上式右端三个幂级数的和，依据 <span class="tex-math">\mathrm{e}^x</span> 的幂级数展开式可得到 <span class="tex-math tex-display">\begin{gather*}
S_1(x)=(x-1)^2\sum_{n=0}^{\infty}\frac{(x-1)^n}{n!}=(x-1)^2\mathrm{e}^{x-1},\quad S_2(x)=\mathrm{e}^{x-1},\\
(x-1)S_3(x)=\sum_{n=0}^{\infty}\frac{(x-1)^{n+1}}{(n+1)!}=\sum_{n=1}^{\infty}\frac{(x-1)^n}{n!}=\mathrm{e}^{x-1}-1,
\end{gather*}</span> 当 <span class="tex-math">x\neq1</span> 时，有 <span class="tex-math">S_3(x)=\dfrac{\mathrm{e}^{x-1}-1}{x-1}</span>. 又由于 <span class="tex-math">S_3(1)=1</span>.</p>
<p>综合以上讨论，最终幂级数的和函数为 <span class="tex-math tex-display">S(x)=\begin{cases}\left(x^2-2x+2\right)\mathrm{e}^{x-1}+\dfrac{1}{x-1}\left(\mathrm{e}^{x-1}-1\right), &amp; x\neq1,\\[2mm] 2, &amp; x=1.\end{cases}</span></p>
</div>

## 第五题（16 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f</span> 在 <span class="tex-math">[0,1]</span> 上连续，且 <span class="tex-math">\displaystyle\int_0^1f(x)\,\mathrm{d}x=0</span>，<span class="tex-math">\displaystyle\int_0^1xf(x)\,\mathrm{d}x=1</span>. 试证：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\exists x_0\in[0,1]</span> 使得 <span class="tex-math">|f(x_0)|&gt;4</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\exists x_1\in[0,1]</span> 使得 <span class="tex-math">|f(x_1)|=4</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 若 <span class="tex-math">\forall x\in[0,1]</span>，<span class="tex-math">|f(x)|\leq4</span>，则 <span class="tex-math tex-display">1=\int_0^1\left(x-\frac12\right)f(x)\,\mathrm{d}x\leq\int_0^1\left|x-\frac12\right||f(x)|\,\mathrm{d}x\leq4\int_0^1\left|x-\frac12\right|\,\mathrm{d}x=1.</span> 因此 <span class="tex-math">\displaystyle\int_0^1\left|x-\frac12\right||f(x)|\,\mathrm{d}x=1</span>. 而 <span class="tex-math">4\displaystyle\int_0^1\left|x-\frac12\right|\,\mathrm{d}x=1</span>，故 <span class="tex-math">\displaystyle\int_0^1\left|x-\frac12\right|\left(4-|f(x)|\right)\,\mathrm{d}x=0</span>. 所以对于任意的 <span class="tex-math">\forall x\in[0,1]</span>，<span class="tex-math">|f(x)|=4</span>，由连续性知 <span class="tex-math">f(x)\equiv4</span> 或 <span class="tex-math">f(x)\equiv-4</span>。这与条件 <span class="tex-math">\displaystyle\int_0^1f(x)\,\mathrm{d}x=0</span> 矛盾。所以 <span class="tex-math">\exists x_0\in[0,1]</span> 使得 <span class="tex-math">|f(x_0)|&gt;4</span>.</p>
<p>(2) 先证 <span class="tex-math">\exists x_2\in[0,1]</span> 使得 <span class="tex-math">|f(x_2)|&lt;4</span>. 若不然，对于 <span class="tex-math">\forall x\in[0,1]</span>，<span class="tex-math">|f(x)|\geq4</span> 成立，则 <span class="tex-math">f(x)\geq4</span> 或 <span class="tex-math">f(x)\leq-4</span> 恒成立，与 <span class="tex-math">\displaystyle\int_0^1f(x)\,\mathrm{d}x=0</span> 矛盾。</p>
<p>再由 <span class="tex-math">f(x)</span> 的连续性及 (1) 的结果，利用介值定理，可得 <span class="tex-math">\exists x_1\in[0,1]</span> 使得 <span class="tex-math">|f(x_1)|=4</span>.</p>
</div>

## 第六题（16 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x,y)</span> 在 <span class="tex-math">x^2+y^2\leq1</span> 上有连续的二阶导数，<span class="tex-math">f_{xx}^2+2f_{xy}^2+f_{yy}^2\leq M</span>. 若 <span class="tex-math">f(0,0)=f_x(0,0)=f_y(0,0)=0</span>，证明： <span class="tex-math tex-display">\left|\iint\limits_{x^2+y^2\leq1}f(x,y)\,\mathrm{d}x\,\mathrm{d}y\right|\leq\frac{\pi\sqrt M}{4}.</span></p>
<p><strong>【解答】</strong> 在点 <span class="tex-math">(0,0)</span> 展开 <span class="tex-math">f(x,y)</span> 得 <span class="tex-math tex-display">f(x,y)=\frac12\left(x\frac{\partial}{\partial x}+y\frac{\partial}{\partial y}\right)^2f(\theta x,\theta y)=\frac12\left(x^2\frac{\partial^2}{\partial x^2}+2xy\frac{\partial^2}{\partial x\partial y}+y^2\frac{\partial^2}{\partial y^2}\right)^2f(\theta x,\theta y)</span> 其中 <span class="tex-math">\theta\in(0,1)</span>。</p>
<p>记 <span class="tex-math">(u,v,w)=\left(\dfrac{\partial^2}{\partial x^2},\dfrac{\partial^2}{\partial x\partial y},\dfrac{\partial^2}{\partial y^2}\right)^2f(\theta x,\theta y)</span>，则 <span class="tex-math">f(x,y)=\dfrac12\left(ux^2+2vxy+wy^2\right)</span>. 由于 <span class="tex-math">\left\|\left(u,\sqrt2u,w\right)\right\|=\sqrt{u^2+2v^2+w^2}\leq\sqrt M</span><span class="exam-errata">（勘误：<span class="tex-math">(u,\sqrt2u,w)</span> 应为 <span class="tex-math">(u,\sqrt2v,w)</span>）</span>以及 <span class="tex-math">\left\|\left(x^2,\sqrt2xy,y^2\right)\right\|=x^2+y^2</span>，于是有 <span class="tex-math tex-display">\left|\left(u,\sqrt2u,w\right)\cdot\left(x^2,\sqrt2xy,y^2\right)\right|\leq\sqrt M\left(x^2+y^2\right),</span> 即 <span class="tex-math">|f(x,y)|\leq\dfrac12\sqrt M\left(x^2+y^2\right)</span>. 从而 <span class="tex-math tex-display">\left|\iint\limits_{x^2+y^2\leq1}f(x,y)\,\mathrm{d}x\,\mathrm{d}y\right|\leq\frac{\sqrt M}{2}\iint\limits_{x^2+y^2\leq1}\left(x^2+y^2\right)\,\mathrm{d}x\,\mathrm{d}y=\frac{\pi\sqrt M}{4}.</span></p>
</div>
