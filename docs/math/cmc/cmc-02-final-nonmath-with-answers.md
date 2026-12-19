---
title: "第 2 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答"
---

# 第 2 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答

<div class="exam-links">

[试题](/math/cmc/cmc-02-final-nonmath) / [答案](/math/cmc/cmc-02-final-nonmath-answers) / **试题+答案** · [下载 PDF（113 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-02-final-nonmath-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-02-final-nonmath/cmc-02-final-nonmath.tex)

</div>

## 一、计算题（本题共 3 小题，每小题 5 分，共 15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to 0}\left(\frac{\sin x}{x}\right)^{\frac{1}{1-\cos x}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\lim_{x\to 0}\ln\left(\frac{\sin x}{x}\right)^{\frac{1}{1-\cos x}}
&amp;=\lim_{x\to 0}\frac{1}{1-\cos x}\ln\frac{\sin x}{x}
=\lim_{x\to 0}\left(\ln\frac{\sin x}{x}\right)'\Big/\left(\frac{x^2}{2}\right)'
=\lim_{x\to 0}\frac{x\cos x-\sin x}{x^2\sin x}\\
&amp;=\lim_{x\to 0}\frac{(x\cos x-\sin x)'}{(x^3)'}
=\lim_{x\to 0}\frac{-x\sin x}{3x^2}=-\frac{1}{3}.
\end{align*}</span> 所以原式 <span class="tex-math">=e^{-1/3}</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\left(\frac{1}{n+1}+\frac{1}{n+2}+\cdots+\frac{1}{n+n}\right)</span>.</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">\dfrac{1}{n+1}+\dfrac{1}{n+2}+\cdots+\dfrac{1}{n+n}</span> <span class="tex-math tex-display">=\left(\frac{1}{1+\frac{1}{n}}+\frac{1}{1+\frac{1}{n+1}}+\cdots+\frac{1}{1+\frac{n}{n}}\right)\cdot\frac{1}{n}
=\sum_{i=1}^{n}\frac{1}{1+\frac{i}{n}}\cdot\frac{1}{n}</span> <span class="exam-errata">（勘误：上式第二项分母中的 <span class="tex-math">\frac{1}{n+1}</span> 应为 <span class="tex-math">\frac{2}{n}</span>）</span> 所以原式 <span class="tex-math">=\displaystyle\int_0^1\frac{1}{1+x}\,\mathrm{d}x=\ln 2</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>已知 <span class="tex-math">\begin{cases} x=\ln(1+e^{2t}),\\ y=t-\arctan e^{t}, \end{cases}</span> 求 <span class="tex-math">\dfrac{\mathrm{d}^2y}{\mathrm{d}x^2}</span>.</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math tex-display">\frac{\mathrm{d}x}{\mathrm{d}t}=\frac{2e^{2t}}{1+e^{2t}},\qquad
\frac{\mathrm{d}y}{\mathrm{d}t}=1-\frac{e^{t}}{1+e^{2t}}=\frac{e^{2t}-e^{t}+1}{1+e^{2t}},</span> 于是 <span class="tex-math">\dfrac{\mathrm{d}y}{\mathrm{d}x}=\dfrac{e^{2t}-e^{t}+1}{2e^{2t}}</span>，<span class="tex-math">\dfrac{\mathrm{d}}{\mathrm{d}t}\left(\dfrac{\mathrm{d}y}{\mathrm{d}x}\right)=\dfrac{e^{t}-2}{2e^{2t}}</span>，所以 <span class="tex-math tex-display">\frac{\mathrm{d}^2y}{\mathrm{d}x^2}=\frac{\mathrm{d}}{\mathrm{d}t}\left(\frac{\mathrm{d}y}{\mathrm{d}x}\right)\Big/\frac{\mathrm{d}x}{\mathrm{d}t}
=\frac{e^{t}-2}{2e^{2t}}\Big/\frac{e^{2t}+1}{2e^{2t}}
=(e^{t}-2)(e^{2t}+1).</span> <span class="exam-errata">（勘误：上式最后两步有误：<span class="tex-math">\frac{\mathrm{d}x}{\mathrm{d}t}=\frac{2e^{2t}}{1+e^{2t}}</span> 误写为倒数，且除误作乘，正确结果为 <span class="tex-math">\frac{(e^{t}-2)(1+e^{2t})}{4e^{4t}}</span>）</span></p>
</dd>
</dl>
</div>

## 二、（本题 10 分）

<div class="exam-body" v-pre>
<p>求方程 <span class="tex-math">(2x+y-4)\,\mathrm{d}x+(x+y-1)\,\mathrm{d}y=0</span> 的通解.</p>
<p><strong>【解答】</strong> 解 <span class="tex-math">\begin{cases} 2x+y-4=0\\ x+y-1=0 \end{cases}</span>，得 <span class="tex-math">x_0=3</span>，<span class="tex-math">y_0=-2</span>.</p>
<p>作变换 <span class="tex-math">x=t+3</span>，<span class="tex-math">y=u-2</span>. 代入方程得 <span class="tex-math tex-display">(2t+u)\,\mathrm{d}t+(t+u)\,\mathrm{d}u=0,</span> 即 <span class="tex-math">\dfrac{\mathrm{d}u}{\mathrm{d}t}=-\dfrac{2t+u}{t+u}=-\dfrac{2+\frac{u}{t}}{1+\frac{u}{t}}</span>. 令 <span class="tex-math">v=-\dfrac{u}{t}</span><span class="exam-errata">（勘误：应为 <span class="tex-math">v=\dfrac{u}{t}</span>）</span>，则 <span class="tex-math tex-display">u=vt,\quad \frac{\mathrm{d}u}{\mathrm{d}t}=v+t\frac{\mathrm{d}v}{\mathrm{d}t}.</span> 代入上面方程，整理并分离变量可得 <span class="tex-math tex-display">\frac{v+1}{v^2+2v+2}\,\mathrm{d}v=-\frac{\mathrm{d}t}{t}.</span> 积分得 <span class="tex-math">\dfrac{1}{2}\ln(v^2+2v+2)=-\ln|t|+C_1</span>. 化简得 <span class="tex-math tex-display">v^2+2v+2=\frac{C_2}{t^2},\quad\text{其中 } C_2=e^{2C_1}.</span> 代回 <span class="tex-math">v=\dfrac{u}{t}</span> 得 <span class="tex-math">u^2+2ut+2t^2=C_2</span>.</p>
<p>再代回 <span class="tex-math">u=y+2</span>，<span class="tex-math">t=x-3</span> 得到原方程通解 <span class="tex-math tex-display">2x^2+2xy+y^2-8x-2y=C,\quad\text{其中 } C=C_2-10.</span></p>
</div>

## 三、（本题 15 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 的某邻域内有二阶连续导数，且 <span class="tex-math">f(0),f'(0),f''(0)</span> 均不为零. 证明：存在唯一一组实数 <span class="tex-math">k_1,k_2,k_3</span>，使得 <span class="tex-math tex-display">\lim_{h\to 0}\frac{k_1f(h)+k_2f(2h)+k_3f(3h)-f(0)}{h^2}=0.</span></p>
<p><strong>【解答】</strong> 如果结论成立，则 <span class="tex-math tex-display">\lim_{h\to 0}\bigl(k_1f(h)+k_2f(2h)+k_3f(3h)-f(0)\bigr)=(k_1+k_2+k_3-1)f(0)=0.</span> 由于 <span class="tex-math">f(0)\ne 0</span>，所以 <span class="tex-math tex-display">\begin{equation*}
k_1+k_2+k_3-1=0. \tag{1}
\end{equation*}</span> 由洛必达法则 <span class="tex-math tex-display">\begin{align*}
0&amp;=\lim_{h\to 0}\frac{k_1f(h)+k_2f(2h)+k_3f(3h)-f(0)}{h^2}\\
&amp;=\lim_{h\to 0}\frac{k_1f'(h)+2k_2f'(2h)+3k_3f'(3h)}{2h}, \tag{2}
\end{align*}</span> 由 (2) 式知 <span class="tex-math tex-display">0=\lim_{h\to 0}\bigl(k_1f'(h)+2k_2f'(2h)+3k_3f'(3h)\bigr)=(k_1+2k_2+3k_3)f'(0).</span> 由于 <span class="tex-math">f'(0)\ne 0</span>，所以 <span class="tex-math tex-display">\begin{equation*}
k_1+2k_2+3k_3=0. \tag{3}
\end{equation*}</span> 对 (2) 式再用一次洛必达法则，有 <span class="tex-math tex-display">0=\lim_{h\to 0}\frac{k_1f''(h)+4k_2f''(2h)+9k_3f''(3h)}{2}=(k_1+4k_2+9k_3)f''(0).</span> 由于 <span class="tex-math">f''(0)\ne 0</span>，所以 <span class="tex-math tex-display">\begin{equation*}
k_1+4k_2+9k_3=0. \tag{4}
\end{equation*}</span> 将 (1)，(3)，(4) 联立得关于 <span class="tex-math">k_1,k_2,k_3</span> 的非齐次线性方程组 <span class="tex-math tex-display">\begin{cases}
k_1+k_2+k_3=1,\\
k_1+2k_2+3k_3=0,\\
k_1+4k_2+9k_3=0.
\end{cases}</span> 它的系数行列式 <span class="tex-math">\begin{vmatrix} 1&amp;1&amp;1\\ 1&amp;2&amp;3\\ 1&amp;4&amp;9 \end{vmatrix}\ne 0</span>，由克莱姆法则，存在唯一的一组实数 <span class="tex-math">k_1,k_2,k_3</span> 满足上述方程组，并得 <span class="tex-math tex-display">k_1=3,\quad k_2=-3,\quad k_3=1.</span></p>
</div>

## 四、（本题 17 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\Sigma_1:\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}=1</span>，其中 <span class="tex-math">a&gt;b&gt;c&gt;0</span>，<span class="tex-math">\Sigma_2:z^2=x^2+y^2</span>，<span class="tex-math">\Gamma</span> 为 <span class="tex-math">\Sigma_1</span> 和 <span class="tex-math">\Sigma_2</span> 的交线. 求椭球面 <span class="tex-math">\Sigma_1</span> 在 <span class="tex-math">\Gamma</span> 上各点的切平面到原点距离的最大值和最小值.</p>
<p><strong>【解答】</strong> 椭球面的法向量为：<span class="tex-math">\vec{n}=\left(\dfrac{x}{a^2},\dfrac{y}{b^2},\dfrac{z}{c^2}\right)</span>，则椭球面在点 <span class="tex-math">(x,y,z)</span> 的切平面 <span class="tex-math tex-display">\begin{align*}
\pi:\ &amp;\frac{x}{a^2}(\xi-x)+\frac{y}{b^2}(\eta-y)+\frac{z}{c^2}(\zeta-z)\\
&amp;=\frac{x}{a^2}\xi+\frac{y}{b^2}\eta+\frac{z}{c^2}\zeta-1=0.
\end{align*}</span> 切平面到原点的距离为 <span class="tex-math">\mathrm{d}(x,y,z)=\left(\dfrac{x^2}{a^4}+\dfrac{y^2}{b^4}+\dfrac{z^2}{c^4}\right)^{-\frac{1}{2}}</span>.</p>
<p>求 <span class="tex-math">\mathrm{d}(x,y,z)</span> 在 <span class="tex-math">\Gamma</span> 上的极大（小）值，等同于求 <span class="tex-math tex-display">u=\frac{x^2}{a^4}+\frac{y^2}{b^4}+\frac{z^2}{c^4}</span> 在 <span class="tex-math">\Gamma</span> 上的极小（大）值. 设 <span class="tex-math tex-display">L=\frac{x^2}{a^4}+\frac{y^2}{b^4}+\frac{z^2}{c^4}+\lambda(z^2-x^2-y^2)-\mu\left(\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}-1\right).</span> 令 <span class="tex-math tex-display">\begin{aligned}
L_x&amp;=\frac{2x}{a^4}-2\lambda x-\frac{2\mu x}{a^2}=2x\left(\frac{1}{a^4}-\lambda-\frac{\mu}{a^2}\right)=0\\
L_y&amp;=\frac{2y}{b^4}-2\lambda y-\frac{2\mu y}{b^2}=2y\left(\frac{1}{b^4}-\lambda-\frac{\mu}{b^2}\right)=0\\
L_z&amp;=\frac{2z}{c^4}+2\lambda z-\frac{2\mu z}{c^2}=2z\left(\frac{1}{c^4}+\lambda-\frac{\mu}{c^2}\right)=0\\
L_\lambda&amp;=z^2-x^2-y^2=0\\
L_\mu&amp;=1-\left(\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}\right)=0
\end{aligned}</span> 则对上面等式构成的方程组，讨论解的情况：</p>
<p>(1) 如 <span class="tex-math">x,y,z</span> 都不为 <span class="tex-math">0</span>，则 <span class="tex-math tex-display">\begin{equation*}
\frac{1}{a^4}-\lambda-\frac{\mu}{a^2}=0,\quad \frac{1}{b^4}-\lambda-\frac{\mu}{b^2}=0,\quad \frac{1}{c^4}+\lambda-\frac{\mu}{c^2}=0. \tag{*}
\end{equation*}</span> 此时必有 <span class="tex-math">\lambda=-\dfrac{1}{a^2b^2}</span>，<span class="tex-math">\mu=\dfrac{1}{a^2}+\dfrac{1}{b^2}</span>，且 <span class="tex-math">a^2b^2=c^2(a^2+b^2+c^2)</span>. 由 <span class="tex-math tex-display">xL_x+yL_y+zL_z=2\left(\frac{x^2}{a^4}+\frac{y^2}{b^4}+\frac{z^2}{c^4}\right)-2\mu=0,</span> 得 <span class="tex-math tex-display">\mu=\frac{x^2}{a^4}+\frac{y^2}{b^4}+\frac{z^2}{c^4}=u=\frac{1}{a^2}+\frac{1}{b^2}.</span> 这时，所有的切平面到原点的距离为常值.</p>
<p>(2) 若 <span class="tex-math">x,y,z</span> 至少有一个为 <span class="tex-math">0</span>. 取 <span class="tex-math">x=0</span>，则两个曲面为 <span class="tex-math tex-display">z^2=y^2,\quad 1-\left(\frac{1}{b^2}+\frac{1}{c^2}\right)z^2=0,</span> 于是 <span class="tex-math">z^2=y^2=\dfrac{b^2c^2}{b^2+c^2}</span>，<span class="tex-math">u_1=\dfrac{y^2}{b^4}+\dfrac{z^2}{c^4}=\dfrac{b^4+c^4}{b^2c^2(b^2+c^2)}</span>，这时 <span class="tex-math tex-display">\lambda=\frac{1}{b^2}\left(\frac{1}{b^2}-\mu\right)=\frac{1}{c^2}\left(\mu-\frac{1}{c^2}\right),\quad \mu=\frac{b^4+c^4}{b^2c^2(b^2+c^2)}.</span> 类似地，取 <span class="tex-math">y=0</span>，可得 <span class="tex-math tex-display">z^2=x^2=\frac{a^2c^2}{a^2+c^2},\quad u_2=\frac{a^4+c^4}{a^2c^2(a^2+c^2)}.</span> 若取 <span class="tex-math">z=0</span>，有 <span class="tex-math">\Sigma_2</span> 可得 <span class="tex-math">x=y=0</span>，而原点不在 <span class="tex-math">\Sigma_1</span> 上. 矛盾.</p>
<p>由于 <span class="tex-math tex-display">\begin{align*}
u_2-u_1&amp;=\frac{a^4+c^4}{a^2c^2(a^2+c^2)}-\frac{b^4+c^4}{b^2c^2(b^2+c^2)}\\
&amp;=\frac{(a^4+c^4)b^2(b^2+c^2)-(b^4+c^4)a^2(a^2+c^2)}{a^2b^2c^4(a^2+c^2)(b^2+c^2)}\\
&amp;=\frac{(a^2-b^2)(b^2-c^2)(a^2-c^2)c^2}{a^2b^2c^4(a^2+c^2)(b^2+c^2)}&gt;0.
\end{align*}</span> 综上所述，若 <span class="tex-math">a^2b^2=c^2(a^2+b^2+c^2)</span>，所求切平面到原点的距离为常值 <span class="tex-math">\dfrac{ab}{\sqrt{a^2+b^2}}</span>；</p>
<p>若 <span class="tex-math">a^2b^2\ne c^2(a^2+b^2+c^2)</span>，则方程组 (*) 无解，这时，所求切平面中离原点最近距离和最远距离分别为 <span class="tex-math tex-display">\mathrm{d}_{\max}=bc\sqrt{\frac{b^2+c^2}{b^4+c^4}}\quad\text{和}\quad \mathrm{d}_{\min}=ac\sqrt{\frac{a^2+c^2}{a^4+c^4}},</span> 分别在以下两点取得： <span class="tex-math tex-display">\left(0,\frac{\pm bc}{\sqrt{b^2+c^2}},\frac{\pm bc}{\sqrt{b^2+c^2}}\right),\quad
\left(\frac{\pm ac}{\sqrt{a^2+c^2}},0,\frac{\pm ac}{\sqrt{a^2+c^2}}\right).</span></p>
</div>

## 五、（本题 16 分）

<div class="exam-body" v-pre>
<p>已知 <span class="tex-math">\Sigma</span> 是空间曲线 <span class="tex-math">\begin{cases} x^2+3y^2=1\\ z=0 \end{cases}</span> 绕着 <span class="tex-math">y</span> 旋转而成的椭球面，<span class="tex-math">S</span> 表示曲面 <span class="tex-math">\Sigma</span> 的上半部分（<span class="tex-math">z\ge 0</span>），<span class="tex-math">\Pi</span> 是椭球面 <span class="tex-math">S</span> 在 <span class="tex-math">P(x,y,z)</span> 点处的切平面，<span class="tex-math">\rho(x,y,z)</span> 是原点到切平面 <span class="tex-math">\Pi</span> 的距离，<span class="tex-math">\lambda,\mu,\nu</span> 表示 <span class="tex-math">S</span> 的外法线的方向余弦.</p>
<p>1）计算 <span class="tex-math">\displaystyle\iint_S\frac{z}{\rho(x,y,z)}\,\mathrm{d}S</span>；</p>
<p>2）计算 <span class="tex-math">\displaystyle\iint_S z(\lambda x+3\mu y+\nu z)\,\mathrm{d}S</span>，其中 <span class="tex-math">\Sigma</span> 为外侧.</p>
<p><strong>【解答】</strong> <span class="tex-math">\Sigma</span> 的方程为 <span class="tex-math">x^2+3y^2+z^2=1</span>. 记 <span class="tex-math tex-display">F(x,y,z)=x^2+3y^2+z^2-1,</span> 则椭球面 <span class="tex-math">\Sigma</span> 在点 <span class="tex-math">P(x,y,z)</span> 处的法向量为：<span class="tex-math">\vec{n}=(F_x,F_y,F_z)\big|_P=2(x,3y,z)\big|_P</span>. 故 <span class="tex-math">\Sigma</span> 在点 <span class="tex-math">P(x,y,z)</span> 处的切平面 <span class="tex-math">\Pi</span> 的方程为： <span class="tex-math tex-display">x(X-x)+3y(Y-y)+z(Z-z)=0\quad\text{即}\quad xX+3yY+zZ=1,</span> 从而 <span class="tex-math">\rho(x,y,z)=(x^2+9y^2+z^2)^{-\frac{1}{2}}</span>.</p>
<p>(1) 在曲面 <span class="tex-math">S</span> 上， <span class="tex-math tex-display">z=\sqrt{1-x^2-3y^2},\quad z_x=-\frac{x}{z},\quad z_y=-\frac{3y}{z},</span> 所以 <span class="tex-math">\,\mathrm{d}S=\sqrt{1+z_x^2+z_y^2}\,\mathrm{d}x\,\mathrm{d}y=\dfrac{\sqrt{1+6y^2}}{z}\,\mathrm{d}x\,\mathrm{d}y</span>， <span class="tex-math tex-display">\rho(x,y,z)=(1+6y^2)^{-\frac{1}{2}},</span> 记 <span class="tex-math">D_{xy}:x^2+3y^2\le 1</span>，令 <span class="tex-math tex-display">x=r\cos\theta,\quad y=\frac{\sqrt{3}}{3}r\sin\theta,\quad 0\le r\le 1,\ 0\le\theta\le 2\pi,</span> 得 <span class="tex-math tex-display">\begin{align*}
\iint_S\frac{z}{\rho(x,y,z)}\,\mathrm{d}S&amp;=\iint_{D_{xy}}(1+6y^2)\,\mathrm{d}x\,\mathrm{d}y
=\frac{\sqrt{3}}{3}\int_0^{2\pi}\,\mathrm{d}\theta\int_0^1(1+2r^2\sin^2\theta)r\,\mathrm{d}r\\
&amp;=\frac{\sqrt{3}}{3}\left(\pi+2\int_0^{2\pi}\sin^2\theta\,\mathrm{d}\theta\int_0^1r^3\,\mathrm{d}r\right)
=\frac{\sqrt{3}}{3}\left(\pi+\frac{1}{2}\int_0^{2\pi}\sin^2\theta\,\mathrm{d}\theta\right)\\
&amp;=\frac{\sqrt{3}}{3}\left(\frac{3}{2}\pi-\frac{1}{4}\int_0^{2\pi}\cos 2\theta\,\mathrm{d}\theta\right)=\frac{\sqrt{3}}{2}\pi.
\end{align*}</span></p>
<p>(2) 补充 <span class="tex-math">xOy</span> 面上椭圆围成的部分坐标面 <span class="tex-math">S_1</span> 与 <span class="tex-math">S</span> 构成闭合曲面记为 <span class="tex-math">S_0</span>，由于 <span class="tex-math">S_1</span>：<span class="tex-math">z=0</span>，从而 <span class="tex-math tex-display">\iint_{S_1}z(\lambda x+3\mu y+\nu z)\,\mathrm{d}S=0.</span> 故 <span class="tex-math tex-display">\begin{align*}
\iint_S z(\lambda x+3\mu y+\nu z)\,\mathrm{d}S
&amp;=\oiint_{S_0}z(\lambda x+3\mu y+\nu z)\,\mathrm{d}S=6\iiint_V z\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z,
\end{align*}</span> 其中 <span class="tex-math">V:x^2+3y^3+z^2\le 1,\ z\ge 0</span><span class="exam-errata">（勘误：应为 <span class="tex-math">3y^2</span>）</span>.</p>
<p>令 <span class="tex-math">x=r\sin\varphi\cos\theta</span>，<span class="tex-math">y=\dfrac{\sqrt{3}}{3}r\sin\varphi\sin\theta</span>，<span class="tex-math">z=\cos\varphi</span><span class="exam-errata">（勘误：应为 <span class="tex-math">z=r\cos\varphi</span>）</span>，得 <span class="tex-math tex-display">\begin{align*}
\iint_S z(\lambda x+3\mu y+\nu z)\,\mathrm{d}S
&amp;=2\sqrt{3}\int_0^{2\pi}\,\mathrm{d}\theta\int_0^{\frac{\pi}{2}}\sin\varphi\cos\varphi\,\mathrm{d}\varphi\int_0^1r^3\,\mathrm{d}r=\frac{\sqrt{3}}{2}\pi.
\end{align*}</span></p>
</div>

## 六、（本题 12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 是在 <span class="tex-math">(-\infty,+\infty)</span> 内的可微函数，且满足 (1) <span class="tex-math">f(x)&gt;0</span>；(2) <span class="tex-math">|f'(x)|\le mf(x)</span>，其中 <span class="tex-math">0&lt;m&lt;1</span>. 任取 <span class="tex-math">a_0</span>，定义 <span class="tex-math">a_n=\ln f(a_{n-1})</span>，<span class="tex-math">n=1,2,\cdots</span>. 证明：级数 <span class="tex-math">\displaystyle\sum_{n=1}^{+\infty}(a_n-a_{n-1})</span> 绝对收敛.</p>
<p><strong>【解答】</strong> 由微分中值定理 <span class="tex-math tex-display">\begin{align*}
a_n-a_{n-1}&amp;=\ln f(a_{n-1})-\ln f(a_{n-2})\\
&amp;=\frac{f'(\xi)}{f(\xi)}(a_{n-1}-a_{n-2}),
\end{align*}</span> 其中 <span class="tex-math">\xi_{n-1}</span> 在 <span class="tex-math">a_{n-1},a_n</span> 之间. 于是 <span class="tex-math tex-display">|a_n-a_{n-1}|\le\left|\frac{f'(\xi)}{f(\xi)}\right||a_{n-1}-a_{n-2}|\le m|a_{n-1}-a_{n-2}|,</span> 由归纳法知 <span class="tex-math tex-display">\begin{align*}
&amp;|a_{n-1}-a_{n-2}|\le m^{n-1}|a_1-a_0|,\ |a_n-a_{n-1}|\\
&amp;\le m^n|a_1-a_0|\sum_{k=n+1}^{n+p}|a_k-a_{k-1}|\\
&amp;\le(m^{n+p-1}+\cdots+m^n)|a_1-a_0|
\end{align*}</span> 由于 <span class="tex-math">m&lt;1</span>，故 <span class="tex-math">\forall\varepsilon&gt;0</span>，<span class="tex-math">\exists N</span>，当 <span class="tex-math">n&gt;N</span> 时， <span class="tex-math tex-display">\sum_{k=n+1}^{n+p}|a_k-a_{k-1}|&lt;\varepsilon,</span> 由 Cauchy 准则知级数 <span class="tex-math">\displaystyle\sum_{n=1}^{+\infty}(a_n-a_{n-1})</span> 绝对收敛.</p>
</div>

## 七、（本题 15 分）

<div class="exam-body" v-pre>
<p>问：在区间 <span class="tex-math">[0,2]</span> 上是否存在连续可微的函数 <span class="tex-math">f(x)</span>，满足 <span class="tex-math tex-display">f(0)=f(2)=1,\quad |f'(x)|\le 1,\quad \left|\int_0^2 f(x)\,\mathrm{d}x\right|\le 1\,?</span> 请说明理由.</p>
<p><strong>【解答】</strong> 不存在. 利用定积分的区间可加性 <span class="tex-math tex-display">\int_0^2 f(x)\,\mathrm{d}x=\int_0^1 f(x)\,\mathrm{d}x+\int_1^2 f(x)\,\mathrm{d}x.</span> 对右端第一项，利用微分中值定理，并注意到条件 <span class="tex-math">f(0)=1</span> 及 <span class="tex-math">|f'(x)|\le 1</span>，存在 <span class="tex-math">0&lt;\varepsilon&lt;x</span>， <span class="tex-math tex-display">f(x)=f(0)+f'(\varepsilon)x=1+f'(\varepsilon)x\ge 1-x\quad(\forall x\in[0,1]).</span> 从而 <span class="tex-math">\displaystyle\int_0^1 f(x)\,\mathrm{d}x\ge\int_0^1(1-x)\,\mathrm{d}x=\frac{1}{2}</span>.</p>
<p>类似地，当 <span class="tex-math">x\in[1,2]</span> 时， <span class="tex-math tex-display">f(x)=f(2)+f'(\eta)(x-2)\ge x-1.</span> 所以 <span class="tex-math">\displaystyle\int_1^2 f(x)\,\mathrm{d}x\ge\int_1^2(x-1)\,\mathrm{d}x=\frac{1}{2}</span>，于是， <span class="tex-math tex-display">\int_0^2 f(x)\,\mathrm{d}x\ge 1.</span> 利用反证法，假设这种 <span class="tex-math">f</span> 存在，由 <span class="tex-math">\left|\displaystyle\int_0^2 f(x)\,\mathrm{d}x\right|\le 1</span> 及 <span class="tex-math">\displaystyle\int_0^2 f(x)\,\mathrm{d}x\ge 1</span> 知 <span class="tex-math tex-display">\int_0^2 f(x)\,\mathrm{d}x=1=\int_0^1(1-x)\,\mathrm{d}x+\int_1^2(x-1)\,\mathrm{d}x.</span> 记 <span class="tex-math">g(x)\equiv\begin{cases} 1-x, &amp; 0\le x\le 1,\\ x-1, &amp; 1&lt;x\le 2, \end{cases}</span> 由此表明二连续函数 <span class="tex-math">f(x)\ge g(x)</span> 的积分值相等，从而 <span class="tex-math">f(x)=g(x)</span> 在 <span class="tex-math">[0,2]</span> 上，但这与 <span class="tex-math">f</span> 的可微性矛盾，所以 <span class="tex-math">f</span> 不存在.</p>
</div>
