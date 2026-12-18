---
title: "第 4 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答"
---

# 第 4 届全国大学生数学竞赛决赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-04-final-nonmath) / [答案](/math/cmc/cmc-04-final-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-04-final-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-04-final-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-04-final-nonmath/cmc-04-final-nonmath.tex) · [🗂️ 原合集（第 71 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 380-383 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、简答下列各题（本题 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>计算 <span class="tex-math">\displaystyle\lim_{x\to0+}\left[\ln(x\ln a)\cdot\ln\left(\frac{\ln ax}{\ln(x/a)}\right)\right]</span>，<span class="tex-math">(a&gt;1)</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\text{原式}=\lim_{x\to0+}\ln\left(1+\frac{2\ln a}{\ln x-\ln a}\right)^{\frac{\ln x-\ln a}{2\ln a}2\ln a\frac{\ln x+\ln(\ln a)}{\ln x-\ln a}}=\lim_{x\to0+}\ln \mathrm{e}^{\ln a^2}=2\ln a.</span></p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>设 <span class="tex-math">f(u,v)</span> 具有连续偏导数，且满足 <span class="tex-math">f_u(u,v)+f_v(u,v)=uv</span>，求 <span class="tex-math">y(x)=\mathrm{e}^{-2x}f(x,x)</span> 所满足的一阶微分方程，并求其通解.</p>
<p><strong>【解答】</strong> 由复合函数求导法则，对 <span class="tex-math">y(x)=\mathrm{e}^{-2x}f(x,x)</span> 两端求导，得 <span class="tex-math tex-display">y'(x)=-2\mathrm{e}^{-2x}f(x,x)+\mathrm{e}^{-2x}f_u(x,x)+\mathrm{e}^{-2x}f_v(x,x)=-2y+x^2\mathrm{e}^{-2x}.</span> 因此，所求一阶微分方程为 <span class="tex-math">y'+2y=x^2\mathrm{e}^{-2x}</span>. 该微分方程为一阶线性微分方程，所以由通解公式，有 <span class="tex-math tex-display">y=\mathrm{e}^{-\int 2\,\mathrm{d}x}\left[\int x^2\mathrm{e}^{-2x}\mathrm{e}^{\int 2\,\mathrm{d}x}\,\mathrm{d}x+C\right]=\left(\frac{x^3}{3}+C\right)\mathrm{e}^{-2x}.</span></p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>求在 <span class="tex-math">[0,+\infty)</span> 上的可微函数 <span class="tex-math">f(x)</span>，使 <span class="tex-math">f(x)=\mathrm{e}^{-u(x)}</span>，其中 <span class="tex-math">u=\displaystyle\int_0^xf(t)\,\mathrm{d}t</span>.</p>
<p><strong>【解答】</strong> 由题意，有 <span class="tex-math">\mathrm{e}^{-\int_0^xf(t)\,\mathrm{d}t}=f(x)</span>，即 <span class="tex-math tex-display">\int_0^xf(t)\,\mathrm{d}t=-\ln f(x)</span> 两边求导可得 <span class="tex-math">f'(x)=-f^2(x)</span>，并且 <span class="tex-math">f(0)=\mathrm{e}^0=1</span>，可得 <span class="tex-math">f(x)=\dfrac{1}{x+1}</span>.</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>计算不定积分 <span class="tex-math">\displaystyle\int x\arctan x\ln\left(1+x^2\right)\,\mathrm{d}x</span>.</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math tex-display">\int x\ln\left(1+x^2\right)\,\mathrm{d}x=\frac12\int\ln\left(1+x^2\right)\,\mathrm{d}\left(1+x^2\right)=\frac12\left(1+x^2\right)\ln\left(1+x^2\right)-\frac12x^2+C.</span> 则 <span class="tex-math tex-display">\begin{align*}
\text{原式}&amp;=\int\arctan x\,\mathrm{d}\left[\frac12\left(1+x^2\right)\ln\left(1+x^2\right)-\frac{x^2}{2}\right]\\
&amp;=\frac12\left[\left(1+x^2\right)\ln\left(1+x^2\right)-x^2\right]\arctan x-\frac12\int\left[\ln\left(1+x^2\right)-\frac{x^2}{1+x^2}\right]\,\mathrm{d}x\\
&amp;=\frac12\arctan x\left[\left(1+x^2\right)\ln\left(1+x^2\right)-x^2-3\right]-\frac x2\ln\left(1+x^2\right)+\frac32x+C.
\end{align*}</span></p>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>过直线 <span class="tex-math">\begin{cases}10x+2y-2z=27,\\x+y-z=0\end{cases}</span> 作曲面 <span class="tex-math">3x^2+y^2-z^2=27</span> 的切平面，求此切平面的方程.</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">F(x,y,z)=3x^2+y^2-z^2-27</span>，则曲面法向量为 <span class="tex-math tex-display">\vec n_1=\left(F_x,F_y,F_z\right)=2(3x,y,-z).</span> 过直线的平面束方程为 <span class="tex-math tex-display">10x+2y-2z-27+\lambda(x+y-z)=0,</span> 即 <span class="tex-math">(10+\lambda)x+(2+\lambda)y-(2+\lambda)z-27=0</span>. 其法向量为 <span class="tex-math">\vec n_2=\bigl(10+\lambda,2+\lambda,-(2+\lambda)\bigr)</span>.</p>
<p>设所求切点的坐标为 <span class="tex-math">P_0(x_0,y_0,z_0)</span>，则 <span class="tex-math tex-display">\begin{cases}
(10+\lambda)/3x_0=(2+\lambda)/y_0=(2+\lambda)/z_0\\
3x_0^2+y_0^2-z_0^2=27,\\
(10+\lambda)x_0+(2+\lambda)y_0-(2+\lambda)z_0-27=0.
\end{cases}</span> 解得 <span class="tex-math">x_0=3</span>，<span class="tex-math">y_0=1</span>，<span class="tex-math">z_0=1</span>，<span class="tex-math">\lambda=-1</span>，或 <span class="tex-math">x_0=-3</span>，<span class="tex-math">y_0=-17</span>，<span class="tex-math">z_0=-17</span>，<span class="tex-math">\lambda=-19</span>. 所求切平面方程为 <span class="tex-math">9x+y-z-27=0</span> 或 <span class="tex-math">9x+17y-17z+27=0</span>.</p>
</dd>
</dl>
</div>

## 二、（本题 15 分）

<div class="exam-body" v-pre>
<p>设曲面 <span class="tex-math">\Sigma: z^2=x^2+y^2</span>，<span class="tex-math">1\le z\le z</span>（原文如此，应为 <span class="tex-math">1\le z\le 2</span>），其面密度为常数 <span class="tex-math">\rho</span>. 求在原点处的质量为 1 的质点和 <span class="tex-math">\Sigma</span> 之间的引力（记引力常数为 <span class="tex-math">G</span>）.</p>
<p><strong>【解答】</strong> 设引力 <span class="tex-math">\vec F=\left(F_x,F_y,F_z\right)</span>. 由对称性记 <span class="tex-math">r=\sqrt{x^2+y^2+z^2}</span>，从原点出发过点 <span class="tex-math">(x,y,z)</span> 的射线与 <span class="tex-math">z</span> 轴的夹角为 <span class="tex-math">\theta</span>. 则有 <span class="tex-math">\cos\theta=\dfrac zr</span>. 质点和面积微元之间的引力为 <span class="tex-math">\,\mathrm{d}S</span> 之间的引力为 <span class="tex-math">\,\mathrm{d}F=G\dfrac{\rho\,\mathrm{d}S}{r^2}</span>，而 <span class="tex-math">\,\mathrm{d}F_z=G\dfrac{\rho\,\mathrm{d}S}{r^2}\cos\theta=G\rho\dfrac{z}{r^3}\,\mathrm{d}S</span>，所以 <span class="tex-math tex-display">F_z=\iint_{\Sigma}G\rho\frac{z}{r^3}\,\mathrm{d}S.</span> 在 <span class="tex-math">z</span> 轴上的区间 <span class="tex-math">[1,2]</span> 上取小区间 <span class="tex-math">[z,z+\,\mathrm{d}z]</span>，相应于该小区间有 <span class="tex-math">\,\mathrm{d}S=2\pi z\sqrt2\,\mathrm{d}z</span>. 而 <span class="tex-math">r=\sqrt{2z^2}=\sqrt2z</span>，就有 <span class="tex-math tex-display">F_z=\iint_{\Sigma}G\rho\frac{z}{r^3}\,\mathrm{d}S=\int_1^2G\rho\frac{2\sqrt2\pi z^2}{2\sqrt2z^3}\,\mathrm{d}z=G\rho\pi\int_1^2\frac1z\,\mathrm{d}z=G\rho\pi\ln2.</span></p>
</div>

## 三、（本题 15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[1,+\infty)</span> 连续可导， <span class="tex-math tex-display">f'(x)=\frac{1}{1+f^2(x)}\left[\sqrt{\frac1x}-\sqrt{\ln\left(1+\frac1x\right)}\right],</span> 证明：<span class="tex-math">\displaystyle\lim_{x\to+\infty}f(x)</span> 存在.</p>
<p><strong>【解答】</strong> 当 <span class="tex-math">t&gt;0</span> 时，对函数 <span class="tex-math">\ln(1+x)</span> 在区间 <span class="tex-math">[0,t]</span> 上用拉格朗日中值定理，有 <span class="tex-math tex-display">\ln(1+t)=\frac{t}{1+\xi},\quad 0&lt;\xi&lt;t.</span> 由此可得 <span class="tex-math">\dfrac{t}{1+t}&lt;\ln(1+t)&lt;t</span>. 取 <span class="tex-math">t=\dfrac1x</span>，有 <span class="tex-math tex-display">\frac{1}{1+x}&lt;\ln\left(1+\frac1x\right)&lt;\frac1x.</span> 当 <span class="tex-math">x\ge1</span> 时，<span class="tex-math">f'(x)&gt;0</span>，即 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[1,+\infty)</span> 上单调增加. 又 <span class="tex-math tex-display">\begin{align*}
f'(x)&amp;\le\sqrt{\frac1x}-\sqrt{\ln\left(1+\frac1x\right)}\le\sqrt{\frac1x}-\sqrt{\frac{1}{x+1}}=\frac{\sqrt{x+1}-\sqrt x}{\sqrt{x+1}\sqrt x}\\
&amp;=\frac{1}{\sqrt{x(x+1)}\left(\sqrt{x+1}+\sqrt x\right)}\le\frac{1}{2\sqrt{x^3}}.
\end{align*}</span> 故 <span class="tex-math">\displaystyle\int_1^xf'(t)\,\mathrm{d}t\le\int_1^x\frac{1}{2\sqrt{t^3}}\,\mathrm{d}t</span>，所以 <span class="tex-math">f(x)-f(1)\le1-\dfrac{1}{\sqrt x}\le1</span>. 即 <span class="tex-math">f(x)\le f(1)+1</span>，<span class="tex-math">f(x)</span> 有上界. 由于 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[1,+\infty)</span> 上单调增加且有上界，所以 <span class="tex-math">\displaystyle\lim_{x\to+\infty}f(x)</span> 存在.</p>
</div>

## 四、（本题 15 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[-2,2]</span> 上二阶可导，且 <span class="tex-math">|f(x)|&lt;1</span>，又 <span class="tex-math">f^2(0)+\left[f'(0)\right]^2=4</span>. 试证在 <span class="tex-math">(-2,2)</span> 内至少存在一点 <span class="tex-math">\xi</span>，使得 <span class="tex-math">f(\xi)+f''(\xi)=0</span>.</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">[-2,0]</span> 与 <span class="tex-math">[0,2]</span> 上分别对 <span class="tex-math">f(x)</span> 应用拉格朗日中值定理，可知存在 <span class="tex-math">\xi_1\in(-2,0)</span>，<span class="tex-math">\xi_2\in(0,2)</span>，使得 <span class="tex-math tex-display">f'(\xi_1)=\frac{f(0)-f(-2)}{2},\quad f'(\xi_2)=\frac{f(2)-f(0)}{2}.</span> 由于 <span class="tex-math">|f(x)|&lt;1</span>，所以 <span class="tex-math">\left|f'(\xi_1)\right|\le1</span>，<span class="tex-math">\left|f'(\xi_2)\right|\le1</span>.</p>
<p>设 <span class="tex-math">F(x)=f^2(x)+\left[f'(x)\right]^2</span>，则 <span class="tex-math tex-display">\left|F(\xi_1)\right|\le2,\quad\left|F(\xi_2)\right|\le2\tag{*}</span> 由于 <span class="tex-math">F(0)=f^2(0)+\left[f'(0)\right]^2=4</span>，且 <span class="tex-math">F(x)</span> 在 <span class="tex-math">[\xi_1,\xi_2]</span> 上的连续函数，应用闭区间上连续函数的最大值定理，<span class="tex-math">F(x)</span> 在 <span class="tex-math">[\xi_1,\xi_2]</span> 上必定能够取得最大值，设为 <span class="tex-math">M</span>. 则当 <span class="tex-math">\xi</span> 为 <span class="tex-math">F(x)</span> 的最大值点时，<span class="tex-math">M=F(\xi)\ge4</span>，由 (*) 式知 <span class="tex-math">\xi\in(\xi_1,\xi_2)</span>. 所以 <span class="tex-math">\xi</span> 必是 <span class="tex-math">F(x)</span> 的极大值点. 注意到 <span class="tex-math">F(x)</span> 可导，由极值的必要条件可知 <span class="tex-math tex-display">F'(\xi)=2f'(\xi)\left[f(\xi)+f''(\xi)\right]=0.</span> 由于 <span class="tex-math">F(\xi)=f^2(\xi)+\left[f'(\xi)\right]^2\ge4</span>，<span class="tex-math">|f(\xi)|\le1</span>，可知 <span class="tex-math">f'(\xi)\neq0</span>. 由上式知 <span class="tex-math tex-display">f(\xi)+f''(\xi)=0.</span></p>
</div>

## 五、（本题 15 分）

<div class="exam-body" v-pre>
<p>求二重积分 <span class="tex-math">\displaystyle I=\iint\limits_{x^2+y^2\le1}\left|x^2+y^2-x-y\right|\,\mathrm{d}x\,\mathrm{d}y</span>.</p>
<p><strong>【解答】</strong> 由对称性，可以只考虑区域 <span class="tex-math">y\ge x</span>，由极坐标变换得 <span class="tex-math tex-display">\begin{align*}
I&amp;=2\int_{\pi/4}^{5\pi/4}\,\mathrm{d}\varphi\int_0^1\left|r-\sqrt2\sin\left(\varphi+\frac\pi4\right)\right|r^2\,\mathrm{d}r\\
&amp;=2\int_0^{\pi}\,\mathrm{d}\varphi\int_0^1\left|r-\sqrt2\cos\varphi\right|r^2\,\mathrm{d}r
\end{align*}</span> 后一个积分里，<span class="tex-math">(\varphi,r)</span> 所在的区域为矩形： <span class="tex-math tex-display">D: 0\le\varphi\le\pi,\ 0\le r\le1.</span> 把 <span class="tex-math">D</span> 分解为 <span class="tex-math">D_1\cup D_2</span>，其中 <span class="tex-math">D_1: 0\le\varphi\le\dfrac\pi2,\ 0\le r\le1</span>，<span class="tex-math">D_2: \dfrac\pi2\le\varphi\le\pi,\ 0\le r\le1</span>. 又记 <span class="tex-math">D_3: \dfrac\pi4\le\varphi\le\dfrac\pi2,\ \sqrt2\cos\varphi\le r\le1</span>. 这里 <span class="tex-math">D_3</span> 是 <span class="tex-math">D_1</span> 的子集，且记 <span class="tex-math tex-display">I_i=\iint\limits_{D_i}\left|r-\sqrt2\cos\varphi\right|r^2\,\mathrm{d}\varphi\,\mathrm{d}r,\quad(i=1,2,3),</span> 则 <span class="tex-math">I=2(I_1+I_2)</span>. 注意到 <span class="tex-math">\left(r-\sqrt2\cos\varphi\right)r^2</span> 在 <span class="tex-math">D_1\setminus D_3</span>，<span class="tex-math">D_2</span>，<span class="tex-math">D_3</span> 的符号分别为负、正、正，则 <span class="tex-math tex-display">\begin{align*}
I_3&amp;=\int_{\pi/4}^{\pi/2}\,\mathrm{d}\varphi\int_{\sqrt2\cos\varphi}^1\left(r-\sqrt2\cos\varphi\right)r^2\,\mathrm{d}r=\frac{3\pi}{32}+\frac14-\frac{\sqrt2}{3}\\
I_1&amp;=\iint\limits_{D_1}\left(\sqrt2\cos\varphi-r\right)r^2\,\mathrm{d}\varphi\,\mathrm{d}r+2I_3=\frac{\pi}{16}+\frac12-\frac{\sqrt2}{3}.\\
I_2&amp;=\iint\limits_{D_2}\left(r-\sqrt2\cos\varphi\right)r^2\,\mathrm{d}\varphi\,\mathrm{d}r=\frac\pi8+\frac{\sqrt2}{3}.
\end{align*}</span> 所以就有 <span class="tex-math">I=2(I_1+I_2)=1+\dfrac{3\pi}{8}</span>.</p>
</div>

## 六、（本题 15 分）

<div class="exam-body" v-pre>
<p>若对于任何收敛于零的序列 <span class="tex-math">\{x_n\}</span>，级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_nx_n</span> 都是收敛的，试证明级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}|a_n|</span> 收敛.</p>
<p><strong>【解答】</strong> 反证法. 若 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}|a_n|</span> 发散，必有 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}|a_n|=\infty</span>，则存在自然数 <span class="tex-math">m_1&lt;m_2&lt;\cdots&lt;m_k&lt;\cdots</span>，使得 <span class="tex-math tex-display">\sum_{i=1}^{m_1}|a_i|\ge1,\quad\sum_{i=m_{k-1}+1}^{m_k}|a_i|\ge k\ (k=2,3,\cdots)</span> 取 <span class="tex-math">x_i=\dfrac1k\operatorname{sgn}a_i\ (m_{k-1}\le i\le m_k)</span>，则 <span class="tex-math tex-display">\sum_{i=m_{k-1}+1}^{m_k}a_ix_i=\sum_{i=m_{k-1}+1}^{m_k}\frac{|a_i|}{k}\ge1.</span> 由此可知，存在数列 <span class="tex-math">\{x_n\}\to0\ (n\to\infty)</span>，使得 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}a_nx_n</span> 发散，矛盾. 所以 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}|a_n|</span> 收敛.</p>
</div>
