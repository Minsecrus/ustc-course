---
title: "2018 年春季学期数学分析 B2 期末试卷及参考解答"
---

# 2018 年春季学期数学分析 B2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2018-spring-final) / [答案](/math/mathematical-analysis-b2/2018-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2018-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（98 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2018-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2018-spring-final/2018-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2018-spring-final.pdf) · [🗂️ 原合集（第 20 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（本题 15 分）设 <span class="tex-math">F</span> 具有一阶连续偏导数，<span class="tex-math">w=w(x,y,z)</span> 是方程 <span class="tex-math tex-display">F(x-aw,y-bw,z-cw)=1</span> （其中 <span class="tex-math">a,b,c</span> 为常数）所确定的隐函数，试求 <span class="tex-math">a\dfrac{\partial w}{\partial x}+b\dfrac{\partial w}{\partial y}+c\dfrac{\partial w}{\partial z}</span> 的值。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">G(x,y,z,w)=F(x-aw,y-bw,z-cw)-1</span>，则 <span class="tex-math">w</span> 由 <span class="tex-math">G(x,y,z,w)=0</span> 决定。利用隐函数定理直接计算得 <span class="tex-math tex-display">a\frac{\partial w}{\partial x}+b\frac{\partial w}{\partial y}+c\frac{\partial w}{\partial z}=\frac{aF'_1+bF'_2+cF'_3}{aF'_1+bF'_2+cF'_3}=1.</span></p>
<p><strong>补充说明</strong>若只知 <span class="tex-math">w</span> 局部唯一且可微，也可如下论证：令 <span class="tex-math">\boldsymbol p=(x,y,z)</span>，<span class="tex-math">\boldsymbol d=(a,b,c)</span>。对充分小的 <span class="tex-math">h</span>，<span class="tex-math">w(\boldsymbol p)+h</span> 满足 <span class="tex-math">\boldsymbol p+h\boldsymbol d</span> 处的同一方程（三个传入 <span class="tex-math">F</span> 的变量都不变），由局部唯一性 <span class="tex-math">w(\boldsymbol p+h\boldsymbol d)=w(\boldsymbol p)+h</span>，在 <span class="tex-math">h=0</span> 处求导即得 <span class="tex-math">aw_x+bw_y+cw_z=1</span>。</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（本题 15 分）求二元函数 <span class="tex-math">f(x,y)=e^{x+y^2}</span> 在 <span class="tex-math">(0,0)</span> 的 Taylor 展开的前 4 项（直到 3 次）。</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math tex-display">e^t=1+t+\frac12t^2+\frac16t^3+\cdots</span> 所以 <span class="tex-math tex-display">\begin{align*}
e^{x+y^2}&amp;=1+\left(x+y^2\right)+\frac12\left(x+y^2\right)^2+\frac16\left(x+y^2\right)^3+\cdots\\
&amp;=1+\left(x+y^2\right)+\frac12\left(x^2+2xy^2+y^4\right)+\frac16\left(x^3+3x^2y^2+3xy^4+y^6\right)+\cdots\\
&amp;=1+x+\left(\frac12x^2+y^2\right)+\left(\frac16x^3+xy^2\right)+\cdots
\end{align*}</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（本题 15 分）设 <span class="tex-math">\boldsymbol v=(a_1x^2+2b_1xy+c_1y^2)\boldsymbol i+(a_2x^2+2b_2xy+c_2y^2)\boldsymbol j</span> 是平面向量场。问常数 <span class="tex-math">a_i,b_i,c_i</span>（<span class="tex-math">i=1,2</span>）满足什么条件时，<span class="tex-math">\boldsymbol v</span> 是一个有势场，并求它的一个势函数。</p>
<p><strong>【解答】</strong> <span class="tex-math">\boldsymbol v</span> 是有势场等价于 <span class="tex-math">b_1x+c_1y=a_2x+b_2y</span>，既 <span class="tex-math">b_1=a_2</span>，<span class="tex-math">c_1=b_2</span>。</p>
<p>设 <span class="tex-math">f(x,y)</span> 是势函数，则 <span class="tex-math tex-display">\frac{\partial f}{\partial x}=a_1x^2+2b_1xy+c_1y^2,</span> 这推出 <span class="tex-math tex-display">f(x,y)=\frac{a_1}3x^3+b_1x^2y+c_1xy^2+g(y).</span> 利用 <span class="tex-math tex-display">\frac{\partial f}{\partial y}=b_1x^2+2c_1xy+g'(y)=a_2x^2+2b_2xy+c_2y^2</span> 可得 <span class="tex-math">g'(y)=c_2y^2</span>，所以可取 <span class="tex-math">g(y)=\dfrac{c_2}3y^3</span>。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（本题 15 分）设 <span class="tex-math">p,q</span> 都是正数。求 <span class="tex-math">\displaystyle\int_0^1x^q\left(\ln\frac1x\right)^p\,\mathrm{d}x</span>。</p>
<p><strong>【解答】</strong> 作变换 <span class="tex-math">x=e^{-t}</span>。则 <span class="tex-math tex-display">\begin{align*}
\int_0^1x^q\left(\ln\frac1x\right)^p\,\mathrm{d}x&amp;=\int_0^{+\infty}e^{-qt}\cdot t^p\cdot e^{-t}\,\mathrm{d}t\\
&amp;=\int_0^{+\infty}t^p\cdot e^{-(q+1)t}\,\mathrm{d}t\\
&amp;=\frac1{q+1}\int_0^{+\infty}\left(\frac u{q+1}\right)^pe^{-u}\,\mathrm{d}u\\
&amp;=\frac1{(q+1)^{p+1}}\Gamma(p+1)\\
&amp;=\frac{p\Gamma(p)}{(q+1)^{p+1}}.
\end{align*}</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（本题 10 分）设 <span class="tex-math">L</span> 是平面上光滑的简单闭曲线。<span class="tex-math">\begin{cases}x=\varphi(t),\\y=\psi(t),\end{cases}</span> <span class="tex-math">t\in[0,2\pi]</span> 是其参数方程表示。<span class="tex-math">L</span> 的方向与参数 <span class="tex-math">t</span> 增加的方向一致。证明 <span class="tex-math">L</span> 围成的区域面积 <span class="tex-math">F</span> 等于 <span class="tex-math tex-display">\pi\sum_{n=1}^{\infty}n(a_nd_n-b_nc_n)</span> 其中 <span class="tex-math">(a_n,b_n)</span> 是 <span class="tex-math">\varphi(t)</span> 的 Fourier 系数，<span class="tex-math">(c_n,d_n)</span> 是 <span class="tex-math">\psi(t)</span> 的 Fourier 系数。</p>
<p><strong>【解答】</strong> 根据 Green 公式，<span class="tex-math">L</span> 所围成的面积为 <span class="tex-math tex-display">F=\oint_Lx\,\mathrm{d}y=\int_0^{2\pi}\varphi(t)\cdot\psi'(t)\,\mathrm{d}t.</span> 因为 <span class="tex-math">\varphi(t)</span> 的 Fourier 系数为 <span class="tex-math">(a_n,b_n)</span>，<span class="tex-math">\psi'(t)</span> 的 Fourier 系数为 <span class="tex-math">(nd_n,-nc_n)</span>，所以根据 Parseval 等式的推论，有 <span class="tex-math tex-display">\begin{align*}
\frac1\pi\int_0^{2\pi}\varphi(t)\cdot\psi'(t)\,\mathrm{d}t&amp;=\sum_{n=1}^{\infty}[a_n\cdot nd_n+b_n\cdot(-nc_n)]\\
&amp;=\sum_{n=1}^{\infty}n(a_nd_n-b_nc_n).
\end{align*}</span> 于是 <span class="tex-math tex-display">F=\pi\sum_{n=1}^{\infty}n(a_nd_n-b_nc_n).</span></p>
<p><strong>补充说明</strong>这里“<span class="tex-math">L</span> 的方向”指使区域位于左侧的正向（逆时针）；若参数化为顺时针方向，右端等于面积的相反数。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（本题 10 分）求 <span class="tex-math">f(x)=e^{ax}</span>（<span class="tex-math">a\ne0</span>）在 <span class="tex-math">(-\pi,\pi)</span> 内的 Fourier 级数，并证明： <span class="tex-math tex-display">\frac1\pi\left[\frac1a+\sum_{n=1}^{\infty}\frac{2a}{n^2+a^2}\right]=\frac{\cosh(a\pi)}{\sinh(a\pi)}.</span></p>
<p><strong>【解答】</strong> 设 <span class="tex-math">f(x)</span> 的 Fourier 系数为 <span class="tex-math">(a_n,b_n)</span>。由定义 <span class="tex-math tex-display">a_0=\frac1\pi\int_{-\pi}^{\pi}e^{ax}\,\mathrm{d}x=\frac1{a\pi}\left(e^{a\pi}-e^{-a\pi}\right)=\frac2{a\pi}\sinh(a\pi).</span> <span class="tex-math tex-display">\begin{align*}
a_n&amp;=\frac1\pi\int_{-\pi}^{\pi}e^{ax}\cos nx\,\mathrm{d}x=\frac1\pi\left[\left.\frac1ne^{ax}\sin nx\right|_{-\pi}^{\pi}-\frac an\int_{-\pi}^{\pi}e^{ax}\sin nx\,\mathrm{d}x\right]\\
&amp;=-\frac a{n\pi}\int_{-\pi}^{\pi}e^{ax}\sin nx\,\mathrm{d}x\\
&amp;=-\frac a{n\pi}\left[\left.-\frac{\cos nx}n\cdot e^{ax}\right|_{-\pi}^{\pi}+\frac an\int_{-\pi}^{\pi}e^{ax}\cos nx\,\mathrm{d}x\right]\\
&amp;=\frac a{n^2\pi}\left[(-1)^ne^{a\pi}-(-1)^ne^{-a\pi}\right]-\frac{a^2}{n^2}a_n
\end{align*}</span> 因而 <span class="tex-math tex-display">a_n=\frac{2a(-1)^n}{\pi(n^2+a^2)}\sinh a\pi,\quad(n=1,2,\cdots).</span> <span class="tex-math tex-display">\begin{align*}
b_n&amp;=\frac1\pi\int_{-\pi}^{\pi}e^{ax}\sin nx\,\mathrm{d}x=\frac1\pi\left[\left.\frac1ae^{ax}\sin nx\right|_{-\pi}^{\pi}-\frac na\int_{-\pi}^{\pi}e^{ax}\cos nx\,\mathrm{d}x\right]\\
&amp;=-\frac na\cdot\frac1\pi\int_{-\pi}^{\pi}e^{ax}\cos nx\,\mathrm{d}x=-\frac na\cdot a_n\\
&amp;=\frac{2n(-1)^{n-1}}{\pi(n^2+a^2)}\sinh(a\pi),\quad(n=1,2,\cdots).
\end{align*}</span> 故，<span class="tex-math">e^{ax}</span> 的 Fourier 级数为 <span class="tex-math tex-display">\frac1{a\pi}\sinh(a\pi)+\sum_{n=1}^{\infty}\left[\frac{2a(-1)^n}{\pi(n^2+a^2)}\sinh(a\pi)\cos nx+\frac{2n(-1)^{n-1}}{\pi(n^2+a^2)}\sinh(a\pi)\sin nx\right].</span> 其在 <span class="tex-math">\pi</span> 的值为 <span class="tex-math tex-display">\frac1{a\pi}\sinh(a\pi)+\sum_{n=1}^{\infty}\frac{2a\sinh(a\pi)}{\pi(n^2+a^2)}=\frac{f(\pi)+f(-\pi)}2=\cosh(a\pi).</span></p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（本题 10 分）设曲面 <span class="tex-math">S=\{(x,y,z)\in\mathbb R^3\mid x^2+y^2+z^2=1,\ z&gt;0\}</span>，它的定向与 <span class="tex-math">z</span> 轴正向同侧。设 <span class="tex-math">f(x,y)=\dfrac{1+z}{1+x^2+y^2}</span>，<span class="tex-math">g(x,y)=xy+yz+zx</span>。求积分 <span class="tex-math">\displaystyle\int_S\nabla f\times\nabla g\cdot\,\mathrm{d}\vec S</span>。</p>
<p><strong>【解答】</strong> 可以直接计算，但很复杂。因为 <span class="tex-math tex-display">\operatorname{div}(\nabla f\times\nabla g)=\nabla\cdot(\nabla f\times\nabla g)=\nabla\times\nabla f\cdot\nabla g-\nabla f\cdot\nabla\times\nabla g=0,</span> 可以利用 Gauss 公式，但需要给积分区域加一个底：<span class="tex-math">S_1=\{x^2+y^2\le1,\ z=0\}</span>，<span class="tex-math">S_1</span> 的定向与 <span class="tex-math">z</span> 轴正向相反，既 <span class="tex-math">\boldsymbol n_1=-\boldsymbol k</span>。由 Gauss 公式， <span class="tex-math tex-display">\int_{S\cup S_1}\nabla f\times\nabla g\cdot\,\mathrm{d}\vec S=\iiint_\Omega\operatorname{div}(\nabla f\times\nabla g)\,\mathrm{d}V=0.</span> 所以 <span class="tex-math tex-display">\int_S\nabla f\times\nabla g\cdot\,\mathrm{d}\vec S=-\int_{S_1}\nabla f\times\nabla g\cdot\,\mathrm{d}\vec S=\int_{S_1}\nabla f\times\nabla g\cdot\boldsymbol k\,\mathrm{d}S,</span> 直接计算可得 <span class="tex-math tex-display">\begin{align*}
\nabla f&amp;=\left(\frac{-2x(1+z)}{(1+x^2+y^2)^2},\frac{-2y(1+z)}{(1+x^2+y^2)^2},\frac1{1+x^2+y^2}\right),\\
\nabla g&amp;=(y+z,\ z+x,\ x+y),
\end{align*}</span> 限制在 <span class="tex-math">S_1</span> 上，<span class="tex-math">z=0</span>，所以 <span class="tex-math tex-display">\nabla f\times\nabla g\cdot\boldsymbol k=\frac{-2x^2+2y^2}{(1+x^2+y^2)^2}</span> 利用对称性可得 <span class="tex-math tex-display">\int_{S_1}\nabla f\times\nabla g\cdot\boldsymbol k\,\mathrm{d}S=2\iint_{\{x^2+y^2\le1\}}\frac{y^2-x^2}{(1+x^2+y^2)^2}\,\mathrm{d}x\,\mathrm{d}y=0.</span></p>
<p>由于 <span class="tex-math">\nabla f\times\nabla g=\nabla\times(f\nabla g)</span>，也可以利用 Stokes 公式计算积分。<span class="tex-math">\partial S=\{x^2+y^2=1,\ z=0\}</span> 是 <span class="tex-math">xy</span> 平面的单位圆周，赋予它与 <span class="tex-math">S</span> 相容的定向，由 Stokes 公式可得 <span class="tex-math tex-display">\int_S\nabla f\times\nabla g\cdot\,\mathrm{d}\vec S=\int_S\nabla\times(f\nabla g)\cdot\,\mathrm{d}\vec S=\int_{\partial S}f\nabla g\cdot\,\mathrm{d}\vec r.</span> 由于 <span class="tex-math">f\big|_{\partial S}=\frac12</span>，<span class="tex-math">\int_{\partial S}\nabla g\cdot\,\mathrm{d}\vec r=0</span>，所以原积分 <span class="tex-math">=0</span>。</p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>（本题 10 分）设 <span class="tex-math">|\alpha|\ne1</span>。证明：积分 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{\sin x\sin\alpha x}x\,\mathrm{d}x</span> 收敛，并求其值。</p>
<p><strong>【解答】</strong> 因为 <span class="tex-math">\frac1x</span> 单调递减趋于零，且对任意 <span class="tex-math">b&gt;0</span>， <span class="tex-math tex-display">\begin{align*}
\left|\int_0^b\sin x\sin\alpha x\,\mathrm{d}x\right|&amp;=\left|\int_0^b\frac{\cos(1+\alpha)x-\cos(1-\alpha)x}2\,\mathrm{d}x\right|\\
&amp;=\frac12\left|\frac{\sin(1+\alpha)b}{1+\alpha}-\frac{\sin(1-\alpha)b}{1-\alpha}\right|\\
&amp;\leqslant\frac12\left(\frac1{|1+\alpha|}+\frac1{|1-\alpha|}\right).
\end{align*}</span> 所以根据 Dirichlet 判别法，知 <span class="tex-math">\int_0^{+\infty}\frac{\sin x\sin\alpha x}x\,\mathrm{d}x</span> 收敛。</p>
<p>给定 <span class="tex-math">\beta&gt;0</span>。令 <span class="tex-math tex-display">I(\alpha)=\int_0^{+\infty}\frac{\sin x\sin\alpha x}xe^{-\beta x}\,\mathrm{d}x.</span> 因为 <span class="tex-math tex-display">\left|\sin x\cos\alpha x\,e^{-\beta x}\right|\leqslant e^{-\beta x},</span> 且 <span class="tex-math">\int_0^{+\infty}e^{-\beta x}\,\mathrm{d}x</span> 收敛，所以根据 Weierestrass 判别法知，积分号下关于 <span class="tex-math">\alpha</span> 求导后的积分，关于 <span class="tex-math">\alpha\in\mathbb R</span> 一致收敛。于是 <span class="tex-math tex-display">\begin{align*}
I'(\alpha)&amp;=\int_0^{+\infty}\sin x\cos\alpha x\,e^{-\beta x}\,\mathrm{d}x\\
&amp;=\frac12\int_0^{+\infty}\big[\sin(x+\alpha x)+\sin(x-\alpha x)\big]e^{-\beta x}\,\mathrm{d}x\\
&amp;=\frac12\left[\frac1{1+\alpha}\int_0^{+\infty}\sin t\cdot e^{-\frac{\beta t}{1+\alpha}}\,\mathrm{d}t+\frac1{1-\alpha}\int_0^{+\infty}\sin t\cdot e^{-\frac{\beta t}{1-\alpha}}\,\mathrm{d}t\right]\\
&amp;=\frac12\left[\frac1{1+\alpha}\cdot\frac1{1+\left(\frac\beta{1+\alpha}\right)^2}+\frac1{1-\alpha}\cdot\frac1{1+\left(\frac\beta{1-\alpha}\right)^2}\right]\\
&amp;=\frac12\left[\frac{1+\alpha}{(1+\alpha)^2+\beta^2}+\frac{1-\alpha}{(1-\alpha)^2+\beta^2}\right].
\end{align*}</span> 积分可得 <span class="tex-math tex-display">I(\alpha)=\frac14\ln\left[(1+\alpha)^2+\beta^2\right]-\frac14\ln\left[(1-\alpha)^2+\beta^2\right].\tag{1}</span> 根据 Abel 判别法可知 <span class="tex-math tex-display">\int_0^{+\infty}\frac{\sin x\sin\alpha x}xe^{-\beta x}\,\mathrm{d}x</span> 作为含参变量 <span class="tex-math">\beta</span> 的积分，在 <span class="tex-math">[0,+\infty)</span> 一致收敛。因此它在 <span class="tex-math">[0,+\infty)</span> 上连续。因此在 (1) 中令 <span class="tex-math">\beta=0</span>，得 <span class="tex-math tex-display">\int_0^{+\infty}\frac{\sin x\sin\alpha x}x\,\mathrm{d}x=\frac12\ln\left|\frac{1+\alpha}{1-\alpha}\right|.</span></p>
<p><strong>注</strong>在证明中用到了 <span class="tex-math tex-display">\int_0^{+\infty}\sin x\cdot e^{ax}\,\mathrm{d}t=\frac1{1+a^2},\ (a&gt;0).</span> 只要分部积分两次即可得此式。（原文如此，应为 <span class="tex-math">\int_0^{+\infty}\sin x\cdot e^{-ax}\,\mathrm{d}x</span>。）</p>
<p><strong>补充说明</strong>上面第三个等号的换元只在 <span class="tex-math">1\pm\alpha&gt;0</span> 时直接成立；一般地，对每个实数 <span class="tex-math">k</span> 有 <span class="tex-math">\int_0^{+\infty}e^{-\beta x}\sin kx\,\mathrm{d}x=\dfrac k{\beta^2+k^2}</span>（取 <span class="tex-math">\int_0^{+\infty}e^{(-\beta+\mathrm ik)x}\,\mathrm{d}x</span> 的虚部即得），代入 <span class="tex-math">k=1\pm\alpha</span> 同样得到 <span class="tex-math">I'(\alpha)</span> 的最后表达式。又 <span class="tex-math">I(0)=0</span>，故积分常数为零。</p>
</dd>
</dl>
</div>
