---
title: "2019 年春季学期数学分析 B2 期末试卷及参考解答"
---

# 2019 年春季学期数学分析 B2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2019-spring-final) / [答案](/math/mathematical-analysis-b2/2019-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2019-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（112 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2019-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2019-spring-final/2019-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2019-spring-final.pdf) · [🗂️ 原合集（第 21 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（本题 10 分）设已知方程 <span class="tex-math">\phi\left(x+\frac zy+\frac zx\right)=0</span> 确定了隐函数 <span class="tex-math">z=f(x,y)</span>。求 <span class="tex-math">x\frac{\partial z}{\partial x}+y\frac{\partial z}{\partial y}</span>。</p>
<p><strong>【解答】</strong> 本题主要考察对复合函数求导和隐函数求导，由于题目已经说明方程 <span class="tex-math">F(x,y,z)=\phi\left(x+\frac zy+\frac zx\right)=0</span> 确定了隐函数 <span class="tex-math">z=f(x,y)</span>。因此， <span class="tex-math tex-display">F'_z=\phi'\left(x+\frac zy+\frac zx\right)\left(\frac1y+\frac1x\right)\ne0,</span> 所以 <span class="tex-math">\phi'\ne0</span>。可记 <span class="tex-math">w=x+\frac zy+\frac zx</span>。且 <span class="tex-math">z=f(x,y)</span>，则分别对 <span class="tex-math">x,y</span> 求导，得 <span class="tex-math tex-display">\begin{gather*}
\phi'(w)\cdot\left(1+\frac{z'_x}y+\frac{z'_xx-z}{x^2}\right)=0,\\
\phi'(w)\cdot\left(\frac{z'_yy-z}{y^2}+\frac{z'_y}x\right)=0.
\end{gather*}</span> 因此， <span class="tex-math tex-display">1+\frac{z'_x}y+\frac{z'_xx-z}{x^2}=0,\qquad\frac{z'_yy-z}{y^2}+\frac{z'_y}x=0.</span> 因而 <span class="tex-math tex-display">x\frac{\partial z}{\partial x}+y\frac{\partial z}{\partial y}=z-\frac{x^2y}{x+y}.</span></p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（本题 10 分）求曲面 <span class="tex-math">z=\sqrt{x^2+y^2}</span> 包含在圆柱 <span class="tex-math">x^2+y^2=2x</span> 内的部分面积。</p>
<p><strong>【解答】</strong> 首先弄清楚所求曲面的定义域。记 <span class="tex-math">D=\{(x,y)\mid x^2+y^2\leqslant2x\}</span>。它是一个半径为 1 的圆，面积为 <span class="tex-math">\sigma(D)=\pi</span>。</p>
<p>对于曲面 <span class="tex-math">z=\sqrt{x^2+y^2}</span> 有 <span class="tex-math">z'_x=\frac x{\sqrt{x^2+y^2}}</span>，<span class="tex-math">z'_x=\frac y{\sqrt{x^2+y^2}}</span>（原文如此，后者应为 <span class="tex-math">z'_y</span>）。</p>
<p>于是，利用求曲面 <span class="tex-math">z=f(x,y)</span>，<span class="tex-math">(x,y)\in D</span> 面积的公式 <span class="tex-math tex-display">\sigma(S)=\iint_D\sqrt{1+(f'_x)^2+(f'_y)^2}\,\mathrm{d}x\,\mathrm{d}y</span> 那么所求曲面面积为 <span class="tex-math tex-display">\begin{align*}
S&amp;=\iint_D\sqrt{1+(z'_x)^2+(z'_y)^2}\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=\iint_D\sqrt{1+\frac{x^2}{x^2+y^2}+\frac{y^2}{x^2+y^2}}\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=\iint_D\sqrt2\,\mathrm{d}x\,\mathrm{d}y\\
&amp;=\sqrt2\cdot\sigma(D)=\sqrt2\pi.
\end{align*}</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（本题 10 分）求积分 <span class="tex-math">I=\displaystyle\iiint\limits_V\sqrt{1-\frac{x^2}{a^2}-\frac{y^2}{b^2}-\frac{z^2}{c^2}}\,\mathrm{d}V</span>，其中 <span class="tex-math">V</span> 为椭球 <span class="tex-math">\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}=1</span> 内部。</p>
<p><strong>【解答】</strong> 首先作变换 <span class="tex-math">x=au</span>，<span class="tex-math">y=bv</span>，<span class="tex-math">z=cw</span> 把问题化简，不要忘了 Jacobi：<span class="tex-math">\frac{\partial(x,y,z)}{\partial(u,v,w)}=abc</span>。</p>
<p>这样积分就简化成 <span class="tex-math tex-display">\begin{align*}
I&amp;=\iiint\limits_V\sqrt{1-\frac{x^2}{a^2}-\frac{y^2}{b^2}-\frac{z^2}{c^2}}\,\mathrm{d}V\\
&amp;=\iiint\limits_B\sqrt{1-u^2-v^2-w^2}\,\frac{\partial(x,y,z)}{\partial(u,v,w)}\,\mathrm{d}u\,\mathrm{d}v\,\mathrm{d}w\\
&amp;=abc\iiint\limits_B\sqrt{1-u^2-v^2-w^2}\,\mathrm{d}u\,\mathrm{d}v\,\mathrm{d}w
\end{align*}</span> 这里 <span class="tex-math">B=\{(u,v,w)\mid u^2+v^2+w^2\leqslant1\}</span>。</p>
<p>再作球坐标变换 <span class="tex-math">u=r\sin\theta\cos\varphi</span>，<span class="tex-math">v=r\sin\theta\sin\varphi</span>，<span class="tex-math">w=r\cos\theta</span>，<span class="tex-math">r\in(0,1)</span>，<span class="tex-math">\theta\in(0,\pi)</span>，<span class="tex-math">\varphi\in(0,2\pi)</span>。则有 <span class="tex-math tex-display">\begin{align*}
\iiint\limits_B\sqrt{1-u^2-v^2-w^2}\,\mathrm{d}u\,\mathrm{d}v\,\mathrm{d}w&amp;=\iiint\limits_{\substack{0\leqslant r\leqslant1\\0\leqslant\theta\leqslant\pi\\0\leqslant\varphi\leqslant2\pi}}\sqrt{1-r^2}\cdot r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi\\
&amp;=\int_0^1\sqrt{1-r^2}\cdot r^2\,\mathrm{d}r\int_0^\pi\sin\theta\,\mathrm{d}\theta\int_0^{2\pi}\,\mathrm{d}\varphi\\
&amp;=4\pi\int_0^1\sqrt{1-r^2}\cdot r^2\,\mathrm{d}r\\
&amp;=4\pi\cdot\frac\pi{16}=\frac{\pi^2}4.
\end{align*}</span> 故 <span class="tex-math">I=\frac{\pi^2}4abc</span>。当然，你也可以将上述两个变换合并成一步。这里涉及一个单变量积分 <span class="tex-math">\int_0^1\sqrt{1-r^2}\cdot r^2\,\mathrm{d}r</span>，可以用换元法，令 <span class="tex-math">r=\sin t</span> <span class="tex-math tex-display">\begin{align*}
\int_0^1\sqrt{1-r^2}\cdot r^2\,\mathrm{d}r&amp;=\int_0^{\frac\pi2}\cos^2t\sin^2t\,\mathrm{d}t\\
&amp;=\frac14\int_0^{\frac\pi2}\sin^22t\,\mathrm{d}t=\frac18\int_0^\pi\sin^2u\,\mathrm{d}u\\
&amp;=\frac18\int_0^\pi\frac{1-\cos2u}2\,\mathrm{d}u=\frac1{16}\pi
\end{align*}</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（本题 10 分）设 <span class="tex-math">\vec v=\dfrac{y^2+z^2}{r^3}\mathbf i-\dfrac{xy}{r^3}\mathbf j-\dfrac{xz}{r^3}\mathbf k</span> 是定义在 <span class="tex-math">\mathbb R^3\backslash\{0\}</span> 上的向量场，其中 <span class="tex-math">r=\sqrt{x^2+y^2+z^2}</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\vec v</span> 的旋度 <span class="tex-math">\nabla\times\vec v=0</span>；</p>
<p><strong>【解答】</strong> (1) 就是验证，可以一个一个分量算：<span class="tex-math">\nabla\times\vec v</span> 的第一个分量等于 <span class="tex-math tex-display">\begin{align*}
&amp;-\frac\partial{\partial y}\frac{xz}{r^3}+\frac\partial{\partial z}\frac{xy}{r^3}\\
={}&amp;\frac{3xz}{r^4}\frac yr-\frac{3xy}{r^4}\frac zr=0;
\end{align*}</span> 第二个分量等于 <span class="tex-math tex-display">\begin{align*}
&amp;\frac\partial{\partial z}\frac{y^2+z^2}{r^3}+\frac\partial{\partial x}\frac{xz}{r^3}\\
={}&amp;\frac{2z}{r^3}-\frac{3(y^2+z^2)}{r^4}\frac zr+\frac z{r^3}-\frac{3xz}{r^4}\frac xr\\
={}&amp;\frac1{r^5}(3zr^2-3zr^2)=0;
\end{align*}</span> 第三个分量等于 <span class="tex-math tex-display">\begin{align*}
&amp;-\frac\partial{\partial x}\frac{xy}{r^3}-\frac\partial{\partial y}\frac{y^2+z^2}{r^3}\\
={}&amp;-\frac y{r^3}+\frac{3xy}{r^4}\frac xr-\frac{2y}{r^3}+\frac{3(y^2+z^2)}{r^4}\frac yr\\
={}&amp;\frac1{r^5}(-3yr^2+3yx^2+3y(y^2+z^2))=0.
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求向量场 <span class="tex-math">\vec v</span> 的势函数。</p>
<p><strong>【解答】</strong> (2) 就是解方程，也就是要求一个函数 <span class="tex-math">\phi</span>，使得 <span class="tex-math">\nabla\phi=\vec v</span>，比较第三个分量 <span class="tex-math">\dfrac{\partial\phi}{\partial z}=-\dfrac{xz}{r^3}</span> 可得 <span class="tex-math tex-display">\phi(x,y,z)=\frac xr+f(x,y).</span> 这里 <span class="tex-math">f(x,y)</span> 是积分常数。代入到第二个分量 <span class="tex-math">\dfrac{\partial\phi}{\partial y}=-\dfrac{xy}{r^3}</span> 可得 <span class="tex-math">\dfrac{\partial f}{\partial y}=0</span>。最后利用 <span class="tex-math tex-display">\frac{\partial\phi}{\partial x}=\frac{y^2+z^2}{r^3}=\frac\partial{\partial x}\frac xr</span> 可得 <span class="tex-math">\dfrac{\partial f}{\partial x}=0</span>，所以 <span class="tex-math tex-display">\phi=\frac xr+c.</span> 当然，如果你猜出来了也可以，但是需要验证！</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（本题 15 分）设向量场 <span class="tex-math">\vec v=-x\mathbf i+xy\mathbf j+\sqrt{x^2+y^2+z^2-\frac14}\,\mathbf k</span>，曲面 <span class="tex-math">S=\{x^2+y^2+z^2=1\}</span>，它的正向是外法向。求向量场 <span class="tex-math">\nabla\times\vec v</span> 在定向曲面 <span class="tex-math">S</span> 上的积分 <span class="tex-math tex-display">\iint_S\nabla\times\vec v\cdot\,\mathrm{d}\vec S.</span></p>
<p><strong>【解答】</strong> 这一题有两种方法。</p>
<p>方法 1：直接计算可得 <span class="tex-math tex-display">\nabla\times\vec v=\frac y{\sqrt{r^2-\frac14}}\mathbf i-\frac x{\sqrt{r^2-\frac14}}\mathbf j+y\mathbf k.\tag*{（……2分）}</span> 单位球面的单位外法向场 <span class="tex-math">\vec n=x\mathbf i+y\mathbf j+z\mathbf k</span>，所以 <span class="tex-math tex-display">\nabla\times\vec v\cdot\vec n=yz.</span> 将曲面 <span class="tex-math">S</span> 分为两部分：<span class="tex-math">S^+:\ z=\sqrt{1-x^2-y^2}</span>，<span class="tex-math">S^-:\ z=-\sqrt{1-x^2-y^2}</span>，他们有相同的面积元 <span class="tex-math">\,\mathrm{d}S=\dfrac1{\sqrt{1-x^2-y^2}}\,\mathrm{d}x\,\mathrm{d}y</span>。所以 <span class="tex-math tex-display">\begin{align*}
&amp;\iint_S\nabla\times\vec v\cdot\,\mathrm{d}\vec S=\iint_Syz\,\mathrm{d}S\\
={}&amp;\iint_{S^+}yz\,\mathrm{d}S+\iint_{S^-}yz\,\mathrm{d}S\\
={}&amp;\iint_{x^2+y^2&lt;1}y\sqrt{1-x^2-y^2}\frac1{\sqrt{1-x^2-y^2}}\,\mathrm{d}x\,\mathrm{d}y-{}\\
&amp;\qquad\iint_{x^2+y^2&lt;1}y\sqrt{1-y^2-z^2}\frac1{\sqrt{1-x^2-y^2}}\,\mathrm{d}x\,\mathrm{d}y\\
={}&amp;0
\end{align*}</span> （原文如此，最后一个被积函数中的 <span class="tex-math">\sqrt{1-y^2-z^2}</span> 应为 <span class="tex-math">\sqrt{1-x^2-y^2}</span>。）</p>
<p>方法 2：记 <span class="tex-math">\vec F=\frac2{\sqrt3}y\mathbf i-\frac2{\sqrt3}x\mathbf j+y\mathbf k</span>。则在 <span class="tex-math">S</span> 上 <span class="tex-math">\nabla\times\vec v=\vec F</span>。因为 <span class="tex-math">\vec F</span> 在 <span class="tex-math">B=\{x^2+y^2+y^2\leqslant1\}</span>（原文如此，应为 <span class="tex-math">x^2+y^2+z^2\leqslant1</span>）上光滑。故，由 Gauss 公式，有 <span class="tex-math tex-display">\iint_S\nabla\times\vec v\cdot\,\mathrm{d}\vec S=\iint_S\vec F\cdot\,\mathrm{d}\vec S=\iiint_B\operatorname{div}\vec F\,\mathrm{d}\sigma=0.</span></p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（本题 15 分）计算无穷积分 <span class="tex-math">I=\displaystyle\int_1^{+\infty}t^2e^{t(2-t)}\,\mathrm{d}t</span>。</p>
<p><strong>【解答】</strong> 类似这样的题目，就是要设法化成“标准”形式，所谓标准形式就是能够用 <span class="tex-math">\Gamma</span> 函数表示，并利用 <span class="tex-math">\Gamma</span> 函数的特殊值得到结果。 <span class="tex-math tex-display">\begin{align*}
I&amp;=\int_1^{+\infty}t^2e^{-(t-1)^2+1}\,\mathrm{d}t\\
&amp;=\int_0^{+\infty}(u+1)^2e^{-u^2+1}\,\mathrm{d}u&amp;&amp;\text{（作变换 $t=u+1$）}\\
&amp;=e\left[\int_0^{+\infty}u^2e^{-u^2}\,\mathrm{d}u+2\int_0^{+\infty}ue^{-u^2}\,\mathrm{d}u+\int_0^{+\infty}e^{-u^2}\,\mathrm{d}u\right]\\
&amp;=e\left[\frac12\int_0^{+\infty}\sqrt we^{-w}\,\mathrm{d}w+\int_0^{+\infty}e^{-w}\,\mathrm{d}w+\frac12\int_0^{+\infty}w^{-\frac12}e^{-w}\,\mathrm{d}w\right]\\
&amp;=e\left[\frac12\Gamma\left(\frac32\right)+\Gamma(1)+\frac12\Gamma\left(\frac12\right)\right]\\
&amp;=e\left(\frac14\sqrt\pi+1+\frac12\sqrt\pi\right)\\
&amp;=e\left(\frac34\sqrt\pi+1\right)
\end{align*}</span></p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（本题 15 分）设 <span class="tex-math">f(x)=\cosh(x-1)</span>，<span class="tex-math">0\leqslant x\leqslant1</span>。求该函数的余弦级数，并证明： <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac1{n^2\pi^2+1}=\frac1{e^2-1}.</span></p>
<p><strong>【解答】</strong> 将 <span class="tex-math">f(x)</span> 偶延拓到 <span class="tex-math">[-1,1]</span> 使之成为偶函数，再以 2 为周期延拓到 <span class="tex-math">(-\infty,\infty)</span> 使之成为整个数轴上的偶函数，此时 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(-\infty,\infty)</span> 上连续。但是在具体计算 Fourier 系数时，并不需要将上述结果的表示写出来，因为计算系数的积分只涉及到 <span class="tex-math">[0,1]</span> 区间。注意本题不再是标准的 <span class="tex-math">[-\pi,\pi]</span>，而是 <span class="tex-math">[-1,1]</span>。</p>
<p>由于是偶延拓，所以 <span class="tex-math">b_n=0</span>，在计算 <span class="tex-math">a_n</span> 时，利用两次分部积分即可。 <span class="tex-math tex-display">a_0=2\int_0^1f(x)\,\mathrm{d}x=2\int_0^1\cosh(x-1)\,\mathrm{d}x=2\sinh(x-1)\Big|_0^1=2\sinh1.</span> <span class="tex-math tex-display">\begin{align*}
a_n&amp;=2\int_0^1f(x)\cos n\pi x\,\mathrm{d}x=2\int_0^1\cosh(x-1)\cos n\pi x\,\mathrm{d}x\\
&amp;=2\left[\left.\frac{\cosh(x-1)}{n\pi}\sin n\pi x\right|_0^1-\frac1{n\pi}\int_0^1\sinh(x-1)\sin n\pi x\,\mathrm{d}x\right]\\
&amp;=-\frac2{n\pi}\int_0^1\sinh(x-1)\sin n\pi x\,\mathrm{d}x\\
&amp;=-\frac2{n\pi}\left[\left.-\frac{\sinh(x-1)\cos n\pi x}{n\pi}\right|_0^1+\frac1{n\pi}\int_0^1\cosh(x-1)\cos n\pi x\,\mathrm{d}x\right]\\
&amp;=\frac{2\sinh1}{n^2\pi^2}-\frac1{n^2\pi^2}a_n.
\end{align*}</span> 故，<span class="tex-math">a_n=\frac{2\sinh1}{n^2\pi^2+1}</span>。</p>
<p>于是所求 Fourier 级数为 <span class="tex-math tex-display">\cosh(x-1)=\sinh1+\sum_{n=1}^{\infty}\frac{2\sinh1}{n^2\pi^2+1}\cos n\pi x,\quad x\in[0,1].</span> 在上式中取 <span class="tex-math">x=0</span> 可得（注意此点不是间断点） <span class="tex-math tex-display">\cosh1=\sinh1+\sum_{n=1}^{\infty}\frac{2\sinh1}{n^2\pi^2+1}.</span> 因而， <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac1{n^2\pi^2+1}=\frac1{e^2-1}.</span> 这里涉及到关于双曲函数的一些简单性质。所谓双曲函数定义如下（第一册介绍过） <span class="tex-math tex-display">\cosh x=\frac{e^x+e^{-x}}2,\quad\sinh x=\frac{e^x-e^{-x}}2</span> 它们满足 <span class="tex-math tex-display">(\cosh x)'=\sinh x,\ (\sinh x)'=\cosh x.\qquad\cosh^2x-\sinh^2x=1</span> 等等类似三角函数的公式。双曲函数并不复杂，但是也是常用的函数，希望大家掌握。</p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>（本题 15 分，每小题 5 分）设 <span class="tex-math">F(t)=\displaystyle\int_0^{+\infty}\frac{\sin tx}{1+x^2}\,\mathrm{d}x</span>。求证：</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p><span class="tex-math">F(t)</span> 在 <span class="tex-math">(0,+\infty)</span> 上连续。</p>
<p><strong>【解答】</strong> 1) 解决第一问是比较简单的，只要利用 Weierstrass 判别法就可以。记 <span class="tex-math">f(x,t)=\frac{\sin tx}{1+x^2}</span>。则 <span class="tex-math">|f(x,t)|\leqslant\frac1{1+x^2}</span>。由于 <span class="tex-math">f(x,t)</span> 是二元连续函数，且 <span class="tex-math">\int_0^{+\infty}\frac1{1+x^2}\,\mathrm{d}x</span> 收敛，根据 Weierestrass 判别法知 <span class="tex-math">F(t)</span> 在 <span class="tex-math">(0,+\infty)</span> 上连续。</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p><span class="tex-math">F(t)</span> 在 <span class="tex-math">(0,+\infty)</span> 上可导。</p>
<p><strong>【解答】</strong> 2) 要证明积分对参变量 <span class="tex-math">t</span> 在 <span class="tex-math">(0,+\infty)</span> 可导，首先对被积函数求偏导，然后判断偏导数的积分 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\partial f}{\partial t}\,\mathrm{d}x</span> 在什么范围内一致收敛。显然 <span class="tex-math">\frac{\partial f}{\partial t}=\frac{x\cos tx}{1+x^2}</span>。直接判断 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\partial f}{\partial t}\,\mathrm{d}x</span> 在 <span class="tex-math">t\in(0,+\infty)</span> 上一致收敛是有困难的。因此，必须牢记题目要证明的是 <span class="tex-math">F(t)</span> 在 <span class="tex-math">(0,+\infty)</span> 上可导。因此，任给一点 <span class="tex-math">t&gt;0</span>，一定存在 <span class="tex-math">t_0&gt;0</span> 使得 <span class="tex-math">t&gt;t_0&gt;0</span>，这样如果能证明 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\partial f}{\partial t}\,\mathrm{d}x</span> 在 <span class="tex-math">[t_0,+\infty)</span> 上积分一致收敛，那么函数 <span class="tex-math">F(t)</span> 在 <span class="tex-math">[t_0,+\infty)</span> 上可导，当然在 <span class="tex-math">t</span> 可导，根据 <span class="tex-math">t</span> 的任意性，就证得 <span class="tex-math">F(t)</span> 在 <span class="tex-math">(0,+\infty)</span> 上可导。这也是我在讲课中反复强调的一点，求导是局部问题，一致是整体问题。只要在包含任意一点（局部）的区间内（整体）一致收敛，就可得到求导的结果。（连续性也有类似情形）。</p>
<p>因为 <span class="tex-math">\frac x{1+x^2}</span> 在 <span class="tex-math">x&gt;1</span> 递减趋于 0，且对于任意 <span class="tex-math">t_0&gt;0</span>，<span class="tex-math">\left|\int_{t_0}^b\cos tx\,\mathrm{d}x\right|\leqslant\frac2{t_0}</span>。根据 Dirichlet 判别法知，<span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\partial f}{\partial t}(x,t)\,\mathrm{d}x</span> 在 <span class="tex-math">[t_0,+\infty)</span> 上一致收敛。故，<span class="tex-math">F(t)</span> 在 <span class="tex-math">(0,+\infty)</span> 上可导，且 <span class="tex-math tex-display">F'(t)=\int_0^{+\infty}\frac{x\cos tx}{1+x^2}\,\mathrm{d}x\tag{1}</span></p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p><span class="tex-math">F(t)</span> 在 <span class="tex-math">(0,+\infty)</span> 上二阶可导且满足方程 <span class="tex-math">F''(t)-F(t)=-\dfrac1t</span>。</p>
<p><strong>【解答】</strong> 3) 第三个问题涉及到二阶导数，显然不能直接对参变量求导，因此对 (1) 式右端分部积分，得 <span class="tex-math tex-display">\begin{align*}
F'(t)&amp;=-\frac1t\int_0^{+\infty}\frac{(1-x^2)\sin tx}{(1+x^2)^2}\,\mathrm{d}x\\
&amp;=-\frac1t\int_0^{+\infty}\frac{\sin tx}{(1+x^2)^2}\,\mathrm{d}x+\frac2t\int_0^{+\infty}\frac{x^2\sin tx}{(1+x^2)^2}\,\mathrm{d}x.
\end{align*}</span> （原文如此：第二行第一个积分的分母应为 <span class="tex-math">1+x^2</span>。）</p>
<p>故， <span class="tex-math tex-display">tF'(t)+F(t)=2\int_0^{+\infty}\frac{x^2\sin tx}{(1+x^2)^2}\,\mathrm{d}x.\tag{2}</span> 上式还可表为 <span class="tex-math tex-display">tF'(t)-F(t)=-2\int_0^{+\infty}\frac{\sin tx}{(1+x^2)^2}\,\mathrm{d}x.\tag{3}</span> 因为 <span class="tex-math">\frac{\sin tx}{(1+x^2)^2}</span> 关于 <span class="tex-math">t</span> 的导函数为 <span class="tex-math">\frac{x\cos tx}{(1+x^2)^2}</span>，它有控制函数 <span class="tex-math">\frac x{(1+x^2)^2}</span>。根据 Weierestrass 判别法知 <span class="tex-math">tF'(t)-F(t)</span> 在 <span class="tex-math">(0,+\infty)</span> 上可导，且 <span class="tex-math tex-display">(tF'(t)-F(t))'=-2\int_0^{+\infty}\frac{x\cos tx}{(1+x^2)^2}\,\mathrm{d}x.</span> 这说明 <span class="tex-math">F(x)</span>（原文如此，即 <span class="tex-math">F(t)</span>）在 <span class="tex-math">(0,+\infty)</span> 上有二阶导数，且 <span class="tex-math tex-display">tF''(t)=-2\int_0^{+\infty}\frac{x\cos tx}{(1+x^2)^2}\,\mathrm{d}x.</span> 对上式右端分部积分，得 <span class="tex-math tex-display">\begin{align*}
tF''(t)&amp;=\left.\frac{\cos tx}{1+x^2}\right|_{x=0}^{x=+\infty}-\int_0^{+\infty}\frac{-t\sin tx}{1+x^2}\,\mathrm{d}x\\
&amp;=-1+t\int_0^{+\infty}\frac{\sin tx}{1+x^2}\,\mathrm{d}x\\
&amp;=-1+tF(t).
\end{align*}</span> 因而 <span class="tex-math">F''(t)-F(t)=-\frac1t</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
