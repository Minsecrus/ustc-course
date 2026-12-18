---
title: "2022 年春季学期数学分析 B2 期中试卷及参考解答"
---

# 2022 年春季学期数学分析 B2 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2022-spring-midterm) / [答案](/math/mathematical-analysis-b2/2022-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2022-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2022-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2022-spring-midterm/2022-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2022-spring-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（每小题8分，共24分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求函数 <span class="tex-math">f(x,y)=\sqrt{1-x^2-y^2}</span> 在点 <span class="tex-math">(0,0)</span> 的 4 阶 Taylor 展开式。</p>
<p><strong>【解答】</strong> 利用一元函数的 Taylor 公式 <span class="tex-math tex-display">\sqrt{1+t}=1+\frac12t+\frac{\frac12(-\frac12)}{2!}t^2+o(t^2),</span> <span class="tex-math tex-display">f(x,y)=\sqrt{1-x^2-y^2}=1-\frac12(x^2+y^2)-\frac18(x^2+y^2)^2+R_4.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设函数 <span class="tex-math">u=\sqrt{x^2+y^2+z^2}</span>，曲面 <span class="tex-math">2z=x^2+y^2</span> 在点 <span class="tex-math">M(1,1,1)</span> 处的单位外法向量为 <span class="tex-math">\vec n</span>，求 <span class="tex-math">\left.\dfrac{\partial u}{\partial\vec n}\right|_M</span>。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">F(x,y,z)=x^2+y^2-2z</span>，<span class="tex-math">(F'_x,F'_y,F'_z)=(2x,2y,-2)</span>，<span class="tex-math">\vec n=\frac1{\sqrt3}(1,1,-1)</span>。 <span class="tex-math tex-display">\begin{split}\left.\frac{\partial u}{\partial\vec n}\right|_M&amp;=\left.\left(\frac x{\sqrt{x^2+y^2+z^2}},\frac y{\sqrt{x^2+y^2+z^2}},\frac z{\sqrt{x^2+y^2+z^2}}\right)\right|_M\cdot\vec n\\
&amp;=\frac1{\sqrt3}(1,1,1)\cdot\frac1{\sqrt3}(1,1,-1)=\frac13.\end{split}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>在边长为 1 的正方体 <span class="tex-math">ABCD-A_1B_1C_1D_1</span> 中，<span class="tex-math">N</span> 是 <span class="tex-math">CC_1</span> 的中点，<span class="tex-math">O</span> 是正方形 <span class="tex-math">ABCD</span> 的中心，<span class="tex-math">M</span> 是 <span class="tex-math">A_1D_1</span> 的中点，求点 <span class="tex-math">M</span> 到平面 <span class="tex-math">OB_1N</span> 的距离。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/mathematical-analysis-b2/2022-spring-midterm-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 如图建立坐标系，则下列点的坐标：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/mathematical-analysis-b2/2022-spring-midterm-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p><span class="tex-math tex-display">B_1\left(\tfrac12,\tfrac12,1\right),\quad O(0,0,0),\quad N\left(-\tfrac12,\tfrac12,\tfrac12\right),\quad M\left(0,-\tfrac12,1\right).</span> 过 <span class="tex-math">O,B_1,N</span> 三点的平面方程是 <span class="tex-math tex-display">\begin{vmatrix}x&amp;y&amp;z\\\frac12&amp;\frac12&amp;1\\-\frac12&amp;\frac12&amp;\frac12\end{vmatrix}=-\frac14x-\frac34y+\frac24z=0.</span> 即 <span class="tex-math">x+3y-2z=0</span>。点 <span class="tex-math">M</span> 到平面的距离 <span class="tex-math">d=\dfrac{|3(-\frac12)-2|}{\sqrt{1+9+4}}=\dfrac{\sqrt{14}}4</span>。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">y=\varphi(x)</span> 是方程 <span class="tex-math">\sin y+e^x-xy-1=0</span> 在 <span class="tex-math">(0,0)</span> 点某邻域内确定的隐函数，求 <span class="tex-math">\varphi'(0),\varphi''(0)</span>。</p>
<p><strong>【解答】</strong> 方程两边对 <span class="tex-math">x</span> 求导得 <span class="tex-math">\cos y\,y'(x)+e^x-y-xy'(x)=0</span>，所以 <span class="tex-math">y'(x)=\dfrac{y-e^x}{\cos y-x}</span>。（3分）</p>
<p><span class="tex-math">\varphi'(0)=-1</span>。（5分） <span class="tex-math tex-display">y''(x)=\frac{(y'(x)-e^x)(\cos y-x)-(y-e^x)(-\sin y\,y'(x)-1)}{(\cos y-x)^2}.\qquad\text{（8分）}</span> 所以 <span class="tex-math">\varphi''(0)=-3</span>。（10分）</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（12分）求函数 <span class="tex-math">f(x,y)=x^2y(4-x-y)</span> 在闭区域 <span class="tex-math">D=\{(x,y)\mid x\ge0,\ y\ge0,\ x+y\le6\}</span> 上的最大值与最小值。</p>
<p><strong>【解答】</strong> 先求驻点， <span class="tex-math tex-display">\begin{cases}f'_x=2xy(4-x-y)-x^2y=xy(8-3x-2y)=0,\\f'_y=x^2(4-x-y)-x^2y=x^2(4-x-2y)=0.\end{cases}</span> 解得 <span class="tex-math">x=0</span>，<span class="tex-math">\begin{cases}x=4,\\y=0,\end{cases}</span> <span class="tex-math">\begin{cases}x=2,\\y=1.\end{cases}</span>（6分） <span class="tex-math tex-display">\begin{cases}f''_{xx}=8y-6xy-2y^2,\\f''_{xy}=8x-3x^2-4xy,\\f''_{yy}=-2x^2.\end{cases}</span> 在边界点有 <span class="tex-math">f(0,y)=0,\ f(x,0)=0</span>，在直线 <span class="tex-math">x+y=6</span> 上 <span class="tex-math">z=f(x,6-x)=-12x^2+2x^3</span>，考虑在边界上的最值，<span class="tex-math">\dfrac{\,\mathrm{d}f}{\,\mathrm{d}x}=-24x+6x^2=0</span>。解得 <span class="tex-math">x=0,x=4</span>，<span class="tex-math">f(0,6)=f(6,0)=0,\ f(4,2)=-64</span>。所以在边界 <span class="tex-math">x+y=6</span> 上，最大值是 0，最小值是 <span class="tex-math">-64</span>。综上所述，在区域 <span class="tex-math">D</span> 上，最大值是 4，最小值是 <span class="tex-math">-64</span>。（12分）</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（12分）给定正整数 <span class="tex-math">n</span>，设函数 <span class="tex-math">f(x,y)=\begin{cases}(x+y)^n\ln(x^2+y^2),&amp;(x,y)\ne(0,0),\\0,&amp;(x,y)=(0,0).\end{cases}</span> 讨论 <span class="tex-math">n</span> 为何值时，<span class="tex-math">f(x,y)</span> 在点 <span class="tex-math">(0,0)</span> 处：(1)连续；(2)可微。</p>
<p><strong>【解答】</strong> (1) 令 <span class="tex-math">x=r\cos\theta,y=r\sin\theta</span>， <span class="tex-math tex-display">|(x+y)^n\ln(x^2+y^2)|=|2r^n(\cos\theta+\sin\theta)^n\ln r|&lt;2^{n+1}r^n|\ln r|.</span> <span class="tex-math">\lim\limits_{r\to0^+}2^nr^n\ln r=0=f(0,0)</span> 对任意正整数 <span class="tex-math">n</span> 成立，所以对任意正整数 <span class="tex-math">n</span>，<span class="tex-math">f(x,y)</span> 在 <span class="tex-math">(0,0)</span> 连续。（4分）</p>
<p>(2) <span class="tex-math tex-display">\left|\frac{f(x,y)-f(0,0)}{\sqrt{x^2+y^2}}\right|=|2r^{n-1}(\cos\theta+\sin\theta)^n\ln r|\le2^{n+1}r^{n-1}|\ln r|.</span> 所以 <span class="tex-math">\lim\limits_{(x,y)\to(0,0)}\left|\dfrac{f(x,y)-f(0,0)}{\sqrt{x^2+y^2}}\right|=0</span> 对 <span class="tex-math">n&gt;1</span> 成立，<span class="tex-math">n\ge2</span> 时 <span class="tex-math">f(x,y)-f(0,0)=0\cdot x+0\cdot y+o(\sqrt{x^2+y^2})</span>，<span class="tex-math">f(x,y)</span> 在 <span class="tex-math">(0,0)</span> 可微。（9分）</p>
<p><span class="tex-math">n=1</span> 时，<span class="tex-math">\lim\limits_{x\to0}\dfrac{f(x,0)-f(0,0)}x=\lim\limits_{x\to0}\ln x^2=-\infty</span>，偏导数不存在，所以不可微。（12分）</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（每小题8分，共24分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>计算 <span class="tex-math">\displaystyle\iint_Dy^2\,\mathrm{d}x\,\mathrm{d}y</span>，其中 <span class="tex-math">D</span> 是由摆线 <span class="tex-math">\begin{cases}x=a(t-\sin t),\\y=a(1-\cos t)\end{cases}</span>（<span class="tex-math">0\le t\le2\pi,\ a&gt;0</span>）及 <span class="tex-math">y=0</span> 围成的闭区域。</p>
<p><strong>【解答】</strong> 设参数方程确定了函数 <span class="tex-math">y=y(x),\ 0\le x\le2\pi a</span>。 <span class="tex-math tex-display">\iint_Dy^2\,\mathrm{d}x\,\mathrm{d}y=\int_0^{2\pi a}\,\mathrm{d}x\int_0^{y(x)}y^2\,\mathrm{d}y\qquad\text{（4分）}</span> <span class="tex-math tex-display">\begin{align*}
&amp;=\int_0^{2\pi a}\frac13y^3(x)\,\mathrm{d}x\overset{x=a(t-\sin t)}{=}\int_0^{2\pi}\frac13a^3(1-\cos t)^3\,\mathrm{d}a(t-\sin t)\\
&amp;=\frac{a^4}3\int_0^{2\pi}(1-\cos t)^4\,\mathrm{d}t=\frac{a^4}3\int_0^{2\pi}\left(2\sin^2\tfrac t2\right)^4\,\mathrm{d}t\quad\text{（6分）}\\
&amp;=\frac{64a^4}3\int_0^{\pi/2}\sin^8u\,\mathrm{d}u=\frac{35}{12}\pi a^4.\quad\text{（8分）}
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>计算 <span class="tex-math">\displaystyle\iint_\Sigma|xyz|\,\mathrm{d}S</span>，<span class="tex-math">\Sigma</span> 为锥面 <span class="tex-math">x^2+y^2=z^2</span> 位于平面 <span class="tex-math">z=0,z=1</span> 之间的部分。</p>
<p><strong>【解答】</strong> 根据对称性，只需计算第一卦限部分曲面上的积分再乘以 4。设 <span class="tex-math">\Sigma_1:z=\sqrt{x^2+y^2}</span>，<span class="tex-math">D:x\ge0,y\ge0,x^2+y^2\le1</span>，作极坐标代换，<span class="tex-math">D</span> 转化为 <span class="tex-math">D':\theta\in[0,\frac\pi2],r\in[0,1]</span>。（2分）</p>
<p><span class="tex-math">z'_x=\dfrac x{\sqrt{x^2+y^2}}</span>，<span class="tex-math">z'_y=\dfrac y{\sqrt{x^2+y^2}}</span>，<span class="tex-math">\,\mathrm{d}S=\sqrt{1+z_x'^2+z_y'^2}\,\mathrm{d}x\,\mathrm{d}y=\sqrt2\,\mathrm{d}x\,\mathrm{d}y</span>。（4分） <span class="tex-math tex-display">\begin{align*}
\iint_\Sigma|xyz|\,\mathrm{d}S&amp;=4\iint_{\Sigma_1}xyz\,\mathrm{d}S=4\sqrt2\iint_Dxy\sqrt{x^2+y^2}\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=4\sqrt2\int_0^{\pi/2}\,\mathrm{d}\theta\int_0^1r^3\cos\theta\sin\theta\,r\,\mathrm{d}r=\frac{2\sqrt2}5.\quad\text{（8分）}
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>计算 <span class="tex-math">\displaystyle\iiint_V|z|\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z</span>，其中 <span class="tex-math">V</span> 是曲面 <span class="tex-math">(x^2+y^2+z^2)^2=a^2(x^2+y^2-z^2)</span> 所围成的闭区域（<span class="tex-math">a&gt;0</span>）。</p>
<p><strong>【解答】</strong> 积分区域关于三个坐标面对称，被积函数关于 <span class="tex-math">x,y,z</span> 都是偶函数，只需计算第一卦限部分的积分，令 <span class="tex-math">x=r\sin\theta\cos\varphi,y=r\sin\theta\sin\varphi,z=r\cos\theta</span>，边界曲面化为 <span class="tex-math">r^4=a^2(r^2\sin^2\theta-r^2\cos^2\theta)=-a^2r^2\cos2\theta</span>，即 <span class="tex-math">r^2=-a^2\cos2\theta</span>，第一卦限部分 <span class="tex-math">V':\varphi\in[0,\frac\pi2],\theta\in[\frac\pi4,\frac\pi2],r\in[0,a\sqrt{-\cos2\theta}]</span>。（3分） <span class="tex-math tex-display">\iiint_V|z|\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z=8\int_0^{\pi/2}\,\mathrm{d}\varphi\int_{\pi/4}^{\pi/2}\,\mathrm{d}\theta\int_0^{a\sqrt{-\cos2\theta}}r\cos\theta\,r^2\sin\theta\,\mathrm{d}r\quad\text{（5分）}</span> <span class="tex-math tex-display">=8\cdot\frac\pi2\int_{\pi/4}^{\pi/2}\frac14a^4(-\cos2\theta)^2\cos\theta\sin\theta\,\mathrm{d}\theta=\frac\pi{12}a^4.\quad\text{（8分）}</span></p>
</dd>
</dl>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（10分）已知曲线 <span class="tex-math">5x^2-6xy+5y^2-6x+2y-4=0</span> 是椭圆，利用拉格朗日乘数法求该椭圆的面积。</p>
<p><strong>【解答】</strong> 设椭圆中心点坐标为 <span class="tex-math">(m,n)</span>，令 <span class="tex-math">u=x-m,v=y-n</span>，则 <span class="tex-math">(u,v)</span> 满足的方程应不含一次项， <span class="tex-math tex-display">\begin{split}&amp;5(u+m)^2-6(u+m)(v+n)+5(v+n)^2-6(u+m)+2(v+n)-4\\
={}&amp;5u^2-6uv+5v^2+(10m-6n-6)u+(10n-6m+2)v\\
&amp;+(5m^2-6mn+5n^2-6m+2n-4)=0.\end{split}</span> 所以 <span class="tex-math">\begin{cases}10m-6n-6=0,\\10n-6m+2=0,\end{cases}</span> 解得 <span class="tex-math">\begin{cases}m=\frac34,\\n=\frac14,\end{cases}</span> <span class="tex-math">5m^2-6mn+5n^2-6m+2n-4=-6</span>。（3分）</p>
<p>考虑椭圆上的点到中心的最大最小值。 <span class="tex-math tex-display">F(u,v,\lambda)=u^2+v^2+\lambda(5u^2-6uv+5v^2-6).</span> 条件驻点满足 <span class="tex-math tex-display">\begin{cases}F'_u=2(u+5\lambda u-3\lambda v)=0&amp;(1)\\F'_v=2(v-3\lambda u+5\lambda v)=0&amp;(2)\\F'_\lambda=5u^2-6uv+5v^2-6=0&amp;(3)\end{cases}</span> 已知最大、最小值点不在坐标轴上，<span class="tex-math">u\ne0,v\ne0</span>，由(1)(2)两式得 <span class="tex-math">\dfrac uv=\dfrac{3\lambda}{1+5\lambda}=\dfrac{1+5\lambda}{3\lambda}</span>。整理得 <span class="tex-math">16\lambda^2+10\lambda+1=0</span>，所以 <span class="tex-math">\lambda_1=-\frac12,\lambda_2=-\frac18</span>。</p>
<p><span class="tex-math">\lambda=-\frac12</span> 代回(1)式，得 <span class="tex-math">u=v</span>，代入(3)式得 <span class="tex-math">5u^2-6u^2+5u^2-6=0,\ u^2=\frac32</span>。</p>
<p><span class="tex-math">\lambda=-\frac18</span> 代回(1)式，得 <span class="tex-math">u=-v</span>，代入(3)式得 <span class="tex-math">5u^2+6u^2+5u^2-6=0,\ u^2=\frac38</span>。（7分）</p>
<p>从而可得椭圆长短半轴分别为 <span class="tex-math">\sqrt3,\dfrac{\sqrt3}2</span>。椭圆面积是 <span class="tex-math">S=\pi\sqrt3\cdot\dfrac{\sqrt3}2=\dfrac32\pi</span>。（10分）</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（8分）证明：积分方程 <span class="tex-math tex-display">f(x,y)=1+\int_0^x\,\mathrm{d}u\int_0^yf(u,v)\,\mathrm{d}v</span> 在 <span class="tex-math">D:0\le x\le1,\ 0\le y\le1</span> 上至多有一个连续解。</p>
<p><strong>【解答】</strong> （反证法）假设 <span class="tex-math">f(x,y),f_1(x,y)</span> 是积分方程两个不同的连续解。令 <span class="tex-math">g(x,y)=f(x,y)-f_1(x,y)</span>， <span class="tex-math tex-display">g(x,y)=\int_0^x\,\mathrm{d}u\int_0^yf(u,v)\,\mathrm{d}v-\int_0^x\,\mathrm{d}u\int_0^yf_1(u,v)\,\mathrm{d}v=\int_0^x\,\mathrm{d}u\int_0^yg(u,v)\,\mathrm{d}v.\quad\text{（3分）}</span> 由于 <span class="tex-math">g(x,y)</span> 在 <span class="tex-math">[0,1]\times[0,1]</span> 连续，故有界，设 <span class="tex-math">|g(x,y)|&lt;M</span>，由积分方程可得 <span class="tex-math tex-display">|g(x,y)|\le\int_0^x\,\mathrm{d}u\int_0^yM\,\mathrm{d}v=Mxy.</span> 由此结论，利用积分不等式又可得 <span class="tex-math tex-display">|g(x,y)|\le\int_0^x\,\mathrm{d}u\int_0^y|g(u,v)|\,\mathrm{d}v\le M\int_0^x\,\mathrm{d}u\int_0^yuv\,\mathrm{d}v=M\frac{x^2}2\frac{y^2}2.</span> 归纳可得到 <span class="tex-math">|g(x,y)|\le\dfrac{Mx^ny^n}{(n!)^2}\le\dfrac M{(n!)^2}</span>（6分），对任意自然数 <span class="tex-math">n</span> 成立，令 <span class="tex-math">n\to\infty</span>，可得 <span class="tex-math">g(x,y)=0</span>。所以积分方程只有一个连续解。（8分）</p>
</dd>
</dl>
</div>
