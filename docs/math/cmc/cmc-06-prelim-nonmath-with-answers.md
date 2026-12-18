---
title: "第 6 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答"
---

# 第 6 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-06-prelim-nonmath) / [答案](/math/cmc/cmc-06-prelim-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-06-prelim-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（82 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-06-prelim-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-06-prelim-nonmath/cmc-06-prelim-nonmath.tex) · [🗂️ 原合集（第 23 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 184-186 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（共有 5 小题，每小题 6 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>已知 <span class="tex-math">y_1=\mathrm{e}^x</span> 和 <span class="tex-math">y_2=x\mathrm{e}^x</span> 是齐次二阶常系数线性微分方程的解，则该微分方程是 <span class="blank"></span>.</p>
<p><strong>【解答】</strong> 由解的表达式可知微分方程对应的特征方程有二重根 <span class="tex-math">r=1</span>，故所求微分方程为 <span class="tex-math tex-display">y''(x)-2y'(x)+y(x)=0.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设有曲面 <span class="tex-math">S: z=x^2+2y^2</span> 和平面 <span class="tex-math">\pi: 2x+2y+z=0</span>，则与 <span class="tex-math">\pi</span> 平行的 <span class="tex-math">S</span> 的切平面方程是<span class="blank"></span>.</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">P_0(x_0,y_0,z_0)</span> 是 <span class="tex-math">S</span> 上一点，则 <span class="tex-math">S</span> 在点 <span class="tex-math">P_0</span> 的切平面方程为 <span class="tex-math">-2x_0(x-x_0)-4y_0(y-y_0)+(z-z_0)=0</span>。由于该切平面与已知平面 <span class="tex-math">L</span> 平行，则 <span class="tex-math">(-2x_0,-4y_0,1)</span> 平行于 <span class="tex-math">(2,2,1)</span>，故存在常数 <span class="tex-math">k\neq0</span>，使得 <span class="tex-math">(-2x_0,-4y_0,1)=k(2,2,1)</span>，故得 <span class="tex-math tex-display">x_0=-1,\quad y_0=-\frac12,\quad z_0=\frac32,</span> 所以切平面方程就为 <span class="tex-math">2x+2y+z+\dfrac32=0</span>.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设 <span class="tex-math">y=y(x)</span> 由 <span class="tex-math">x=\displaystyle\int_1^{y-x}\sin^2\left(\frac{\pi t}{4}\right)\,\mathrm{d}t</span> 所确定，则 <span class="tex-math">\left.\dfrac{\mathrm{d}y}{\mathrm{d}x}\right|_{x=0}=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> 易知 <span class="tex-math">y(0)=1</span>，两边对变量 <span class="tex-math">x</span> 求导，则 <span class="tex-math tex-display">1=\sin^2\left(\frac{\pi}{4}(y-x)\right)(y'-1)\Rightarrow y'=\csc^2\left(\frac{\pi}{4}(y-x)\right)+1.</span> 把 <span class="tex-math">x=0</span> 代入可得 <span class="tex-math">y'=3</span>.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设 <span class="tex-math">x_n=\displaystyle\sum_{k=1}^{n}\frac{k}{(k+1)!}</span>，则 <span class="tex-math">\lim\limits_{n\to\infty}x_n=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">x_n=\sum_{k=1}^{n}\frac{k}{(k+1)!}=\sum_{k=1}^{n}\left[\frac{1}{k!}-\frac{1}{(k+1)!}\right],\qquad 1-\frac{1}{(n+1)!}\to1.</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>已知 <span class="tex-math">\lim\limits_{x\to0}\left(1+x+\dfrac{f(x)}{x}\right)^{\frac1x}=\mathrm{e}^3</span>，则 <span class="tex-math">\lim\limits_{x\to0}\dfrac{f(x)}{x^2}=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">\lim\limits_{x\to0}\left(1+x+\dfrac{f(x)}{x}\right)^{\frac1x}=\mathrm{e}^3</span> 可得 <span class="tex-math">\lim\limits_{x\to0}\dfrac1x\ln\left(1+x+\dfrac{f(x)}{x}\right)=3</span>.</p>
<p>于是 <span class="tex-math">\dfrac1x\ln\left(1+x+\dfrac{f(x)}{x}\right)=3+\alpha</span>，<span class="tex-math">\alpha\to0\ (x\to0)</span>，即有 <span class="tex-math">\dfrac{f(x)}{x^2}=\dfrac{\mathrm{e}^{3x+\alpha x}-1}{x}-1</span>，从而 <span class="tex-math tex-display">\lim_{x\to0}\frac{f(x)}{x^2}=\lim_{x\to0}\frac{\mathrm{e}^{3x+\alpha x}-1}{x}-1=\lim_{x\to0}\frac{3x+\alpha x}{x}-1=2.</span></p>
</dd>
</dl>
</div>

## 第二题（12 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">n</span> 为正整数，计算 <span class="tex-math">I=\displaystyle\int_{\mathrm{e}^{-2n\pi}}^{1}\left|\frac{\mathrm{d}}{\mathrm{d}x}\cos\left(\ln\frac1x\right)\right|\,\mathrm{d}x</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">I=\int_{\mathrm{e}^{-2n\pi}}^{1}\left|\frac{\mathrm{d}}{\mathrm{d}x}\cos\left(\ln\frac1x\right)\right|\,\mathrm{d}x=\int_{\mathrm{e}^{-2n\pi}}^{1}\left|\frac{\mathrm{d}}{\mathrm{d}x}\cos(\ln x)\right|\,\mathrm{d}x=\int_{\mathrm{e}^{-2n\pi}}^{1}\left|\sin(\ln x)\right|\frac1x\,\mathrm{d}x.</span> 令 <span class="tex-math">\ln x=u</span>，则有 <span class="tex-math tex-display">I=\int_{-2n\pi}^{0}|\sin(u)|\,\mathrm{d}u=\int_0^{2n\pi}|\sin t|\,\mathrm{d}t=4n\int_0^{\pi/2}|\sin t|\,\mathrm{d}t=4n.</span></p>
</div>

## 第三题（14 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上有二阶导数，且有正常数 <span class="tex-math">A,B</span> 使得 <span class="tex-math">|f(x)|\leq A</span>，<span class="tex-math">|f''(x)|\leq B</span>，证明：对于任意 <span class="tex-math">x\in[0,1]</span>，有 <span class="tex-math">|f'(x)|\leq 2A+\dfrac B2</span>.</p>
<p><strong>【解答】</strong> 由泰勒公式，有 <span class="tex-math tex-display">\begin{align*}
f(0)&amp;=f(x)+f'(x)(0-x)+\frac{f''(\xi)}{2}(0-x)^2,\quad \xi\in(0,x),\\
f(1)&amp;=f(x)+f'(x)(1-x)+\frac{f''(\eta)}{2}(1-x)^2,\quad \eta\in(x,1).
\end{align*}</span> 上面两式相减，得到 <span class="tex-math tex-display">f'(x)=f(1)-f(0)-\frac{f''(\eta)}{2}(1-x)^2+\frac{f''(\xi)}{2}x^2.</span> 由条件 <span class="tex-math">|f(x)|\leq A</span>，<span class="tex-math">|f''(x)|\leq B</span>，得到 <span class="tex-math tex-display">|f'(x)|\leq 2A+\frac B2\left[(1-x)^2+x^2\right].</span> 由于 <span class="tex-math">(1-x)^2+x^2</span> 在 <span class="tex-math">[0,1]</span> 的最大值为 1，所以有 <span class="tex-math">|f'(x)|\leq 2A+\dfrac B2</span>.</p>
</div>

## 第四题（14 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设一球缺高为 <span class="tex-math">h</span>，所在球半径为 <span class="tex-math">R</span>。证明该球缺的体积为 <span class="tex-math">\dfrac{\pi}{3}(3R-h)h^2</span>，球冠的面积为 <span class="tex-math">2\pi Rh</span>.</p>
<p><strong>【解答】</strong> 设球缺所在球表面方程为 <span class="tex-math">x^2+y^2+z^2\leq R^2</span>，球缺的中心线为 <span class="tex-math">z</span> 轴，且设球缺所在的圆锥顶角为 <span class="tex-math">2\alpha</span>。</p>
<p>记球缺的区域为 <span class="tex-math">\Omega</span>，则其体积为 <span class="tex-math tex-display">\iiint_{\Omega}\,\mathrm{d}V=\int_{R-h}^{R}\,\mathrm{d}z\iint_{D_z}\,\mathrm{d}x\,\mathrm{d}y=\int_{R-h}^{R}\pi\left(R^2-z^2\right)\,\mathrm{d}z=\frac{\pi}{3}(3R-h)h^2.</span> 由于球面的面积微元为 <span class="tex-math">\,\mathrm{d}S=R^2\sin\theta\,\mathrm{d}\theta</span>，故球冠的面积为 <span class="tex-math tex-display">\int_0^{2\pi}\,\mathrm{d}\varphi\int_0^{\alpha}R^2\sin\theta\,\mathrm{d}\theta=2\pi R^2(1-\cos\alpha)=2\pi Rh.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设球体 <span class="tex-math">(x-1)^2+(y-1)^2+(z-1)^2\leq12</span> 被平面 <span class="tex-math">P: x+y+z=6</span> 所截的小球缺为 <span class="tex-math">\Omega</span>。记球缺上的球冠为 <span class="tex-math">\Sigma</span>，方向指向球外，求第二型曲面积分 <span class="tex-math tex-display">I=\iint_{\Sigma}x\,\mathrm{d}y\,\mathrm{d}z+y\,\mathrm{d}z\,\mathrm{d}x+z\,\mathrm{d}x\,\mathrm{d}y.</span></p>
<p><strong>【解答】</strong> 记球缺 <span class="tex-math">\Omega</span> 的底面圆为 <span class="tex-math">P_1</span>，方向指向球缺外，且记 <span class="tex-math">J=\displaystyle\iint_{P_1}x\mathrm{d}yz+y\mathrm{d}z\mathrm{d}x+z\mathrm{d}x\mathrm{d}y</span>. 由高斯公式，有 <span class="tex-math">I+J=\displaystyle\iiint_{\Omega}3\,\mathrm{d}V=3V(\Omega)</span>，其中 <span class="tex-math">V(\Omega)</span> 为 <span class="tex-math">\Omega</span> 的体积。由于平面 <span class="tex-math">P</span> 的正向单位法向量为 <span class="tex-math">\dfrac{-1}{\sqrt3}(1,1,1)</span>，故 <span class="tex-math tex-display">J=\frac{-1}{\sqrt3}\iint_{P_1}(x+y+z)\,\mathrm{d}S=\frac{-6}{\sqrt3}\sigma(P_1)=-2\sqrt3\,\sigma(P_1),</span> 其中 <span class="tex-math">\sigma(P_1)</span> 为 <span class="tex-math">P_1</span> 的面积。故 <span class="tex-math">I=3V(\Omega)-J=3V(\Omega)+2\sqrt3\,\sigma(P_1)</span>.</p>
<p>因为球缺底面圆心为 <span class="tex-math">Q(2,2,2)</span>，而球缺的顶点为 <span class="tex-math">D(3,3,3)</span>，故球缺的高度为 <span class="tex-math">h=|QD|=\sqrt3</span>. 再由 (1) 所证并代入 <span class="tex-math">h=\sqrt3</span> 和 <span class="tex-math">R=2\sqrt3</span> 得 <span class="tex-math tex-display">I=3\cdot\frac{\pi}{3}(3R-h)h^2+2\sqrt3\,\pi\left(2Rh-h^2\right)=33\sqrt3\,\pi.</span></p>
</dd>
</dl>
</div>

## 第五题（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f</span> 在 <span class="tex-math">[a,b]</span> 上非负连续，严格单增，且存在 <span class="tex-math">x_n\in[a,b]</span> 使得 <span class="tex-math tex-display">\left[f(x_n)\right]^n=\frac{1}{b-a}\int_a^b\left[f(x)\right]^n\,\mathrm{d}x,\quad \text{求 }\lim_{n\to\infty}x_n.</span></p>
<p><strong>【解答】</strong> 考虑特殊情形：<span class="tex-math">a=0</span>，<span class="tex-math">b=1</span>。下面证明 <span class="tex-math">\lim\limits_{n\to\infty}x_n=1</span>.</p>
<p>首先，<span class="tex-math">x_n\in[0,1]</span>，即 <span class="tex-math">x_n\leq1</span>，只要证明 <span class="tex-math">\forall\varepsilon&gt;0\ (\varepsilon&lt;1)</span>，<span class="tex-math">\exists N,\forall n&gt;N</span> 时，<span class="tex-math">1-\varepsilon&lt;x_n</span>。由 <span class="tex-math">f</span> 在 <span class="tex-math">[0,1]</span> 上严格单增，就是要证明 <span class="tex-math tex-display">f^n(1-\varepsilon)&lt;\left[f(x_n)\right]^n=\int_0^1\left[f(x)\right]^n\,\mathrm{d}x.</span></p>
<p>由于 <span class="tex-math">\forall c\in(0,1)</span>，有 <span class="tex-math">\displaystyle\int_c^1\left[f(x)\right]^n\,\mathrm{d}x&gt;f^n(c)(1-c)</span>. 取 <span class="tex-math">c=1-\dfrac{\varepsilon}{2}</span>，则 <span class="tex-math">f(1-\varepsilon)&lt;f(c)</span>，即 <span class="tex-math">\dfrac{f(1-\varepsilon)}{f(c)}&lt;1</span>，于是 <span class="tex-math">\lim\limits_{n\to\infty}\left[\dfrac{f(1-\varepsilon)}{f(c)}\right]^n=0</span>，所以 <span class="tex-math">\exists N,\forall n&gt;N</span> 时有 <span class="tex-math">\left[\dfrac{f(1-\varepsilon)}{f(c)}\right]^n&lt;\dfrac{\varepsilon}{2}=1-c</span>. 即 <span class="tex-math tex-display">f^n(1-\varepsilon)&lt;\left[f(c)\right]^n(1-c)\leq\int_c^1\left[f(x)\right]^n\,\mathrm{d}x\leq\int_0^1\left[f(x)\right]^n\,\mathrm{d}x=f^n(x_n).</span> 从而 <span class="tex-math">1-\varepsilon&lt;x_n</span>，由 <span class="tex-math">\varepsilon</span> 的任意性得 <span class="tex-math">\lim\limits_{n\to\infty}x_n=1</span>.</p>
<p>再考虑一般情形。令 <span class="tex-math">F(t)=f(a+t(b-a))</span>，由 <span class="tex-math">f</span> 在 <span class="tex-math">[a,b]</span> 上非负连续，严格单增，知 <span class="tex-math">F</span> 在 <span class="tex-math">[0,1]</span> 上非负连续，严格单增。从而 <span class="tex-math">\exists t_n\in[0,1]</span>，使得 <span class="tex-math">F^n(t_n)=\displaystyle\int_0^1F^n(t)\,\mathrm{d}t</span>，且 <span class="tex-math">\lim\limits_{n\to\infty}t_n=1</span>. 即 <span class="tex-math tex-display">f^n\bigl(a+t_n(b-a)\bigr)=\int_0^1f^n\bigl(a+t(b-a)\bigr)\,\mathrm{d}t.</span> 记 <span class="tex-math">x_n=a+t_n(b-a)</span>，则有 <span class="tex-math">\left[f(x_n)\right]^n=\dfrac{1}{b-a}\displaystyle\int_a^b\left[f(x)\right]^n\,\mathrm{d}x</span>，且 <span class="tex-math">\lim\limits_{n\to\infty}x_n=a+(b-a)=b</span>.</p>
</div>

## 第六题（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A_n=\dfrac{n}{n^2+1}+\dfrac{n}{n^2+2^2}+\cdots+\dfrac{n}{n^2+n^2}</span>，求 <span class="tex-math">\lim\limits_{n\to\infty}n\left(\dfrac{\pi}{4}-A_n\right)</span>.</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">f(x)=\dfrac{1}{1+x^2}</span>，因 <span class="tex-math">A_n=\dfrac1n\displaystyle\sum_{i=1}^{n}\frac{1}{1+i^2/n^2}</span>，所以有 <span class="tex-math">\lim\limits_{n\to\infty}A_n=\displaystyle\int_0^1f(x)\,\mathrm{d}x=\frac{\pi}{4}</span>.</p>
<p>记 <span class="tex-math">x_i=\dfrac in</span>，则 <span class="tex-math">A_n=\displaystyle\sum_{i=1}^{n}\int_{x_{i-1}}^{x_i}f(x_i)\,\mathrm{d}x</span>，故 <span class="tex-math">J_n=n\displaystyle\sum_{i=1}^{n}\int_{x_{i-1}}^{x_i}\left[f(x)-f(x_i)\right]\,\mathrm{d}x</span>.</p>
<p>由拉格朗日中值，存在 <span class="tex-math">\zeta_i\in(x_{i-1},x_i)</span> 使得 <span class="tex-math">J_n=n\displaystyle\sum_{i=1}^{n}\int_{x_{i-1}}^{x_i}f'(\zeta)(x-x_i)\,\mathrm{d}x</span>.</p>
<p>记 <span class="tex-math">m_i,M_i</span> 分别是 <span class="tex-math">f'(x)</span> 在 <span class="tex-math">[x_{i-1},x_i]</span> 上的最大值和最小值，则 <span class="tex-math">m_i\leq f'(\zeta_i)\leq M_i</span>，故积分 <span class="tex-math">\displaystyle\int_{x_{i-1}}^{x_i}f'(\zeta)(x-x_i)\,\mathrm{d}x</span> 介于 <span class="tex-math">m_i\displaystyle\int_{x_{i-1}}^{x_i}(x-x_i)\,\mathrm{d}x</span>，<span class="tex-math">M_i\displaystyle\int_{x_{i-1}}^{x_i}(x-x_i)\,\mathrm{d}x</span> 之间，所以存在 <span class="tex-math">\eta_i\in(x_{i-1},x_i)</span> 使得 <span class="tex-math tex-display">\int_{x_{i-1}}^{x_i}f'(\zeta_i)(x-x_i)\,\mathrm{d}x=-f'(\eta_i)(x_i-x_{i-1})^2/2.</span> 于是，有 <span class="tex-math">J_n=-\dfrac n2\displaystyle\sum_{i=1}^{n}f'(\eta_i)(x_i-x_{i-1})^2=-\frac{1}{2n}\sum_{i=1}^{n}f'(\eta_i)</span>. 从而 <span class="tex-math tex-display">\lim_{n\to\infty}n\left(\frac{\pi}{4}-A_n\right)=\lim_{n\to\infty}J_n=-\frac12\int_0^1f'(x)\,\mathrm{d}x=-\frac12\left[f(1)-f(0)\right]=\frac14.</span></p>
</div>
