---
title: "2026 年春季学期数学分析 B2 期末试卷及参考解答"
---

# 2026 年春季学期数学分析 B2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2026-spring-final) / [答案](/math/mathematical-analysis-b2/2026-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2026-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2026-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2026-spring-final/2026-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2026-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（每小题 6 分，共 24 分）计算下列各题。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>计算曲线积分 <span class="tex-math">\displaystyle\int_L(3xy+4y^2+5x^2)\,\mathrm{d}s</span>，其中 <span class="tex-math">L:\ \dfrac{x^2}4+\dfrac{y^2}5=1</span>，其周长为 <span class="tex-math">a</span>。</p>
<p><strong>【解答】</strong> 积分曲线关于 <span class="tex-math">x,y</span> 轴均对称，<span class="tex-math">\displaystyle\int_L3xy\,\mathrm{d}s=0</span>。由积分曲线方程 <span class="tex-math tex-display">\int_L(3xy+4y^2+5x^2)\,\mathrm{d}s=\int_L4y^2+5x^2\,\mathrm{d}s=\int_L20\,\mathrm{d}s=20a.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>验证积分与路径无关，并计算 <span class="tex-math">\displaystyle\int_{(1,1,1)}^{(2,2,2)}\left(1-\frac1y+\frac yz\right)\,\mathrm{d}x+\left(\frac xz+\frac x{y^2}\right)\,\mathrm{d}y-\frac{xy}{z^2}\,\mathrm{d}z</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">(1,1,1)</span>，<span class="tex-math">(2,2,2)</span> 在第一卦限，此区域为曲面单连通区域， <span class="tex-math tex-display">\begin{align*}
&amp;\left(1-\frac1y+\frac yz\right)\,\mathrm{d}x+\left(\frac xz+\frac x{y^2}\right)\,\mathrm{d}y-\frac{xy}{z^2}\,\mathrm{d}z\\
={}&amp;\,\mathrm{d}x+\left(-\frac1y\,\mathrm{d}x+\frac x{y^2}\,\mathrm{d}y\right)+\left(\frac yz\,\mathrm{d}x+\frac xz\,\mathrm{d}y-\frac{xy}{z^2}\,\mathrm{d}z\right)=\,\mathrm{d}\left(x-\frac xy+\frac{xy}z\right)=\,\mathrm{d}\varphi.
\end{align*}</span> 所以积分与路径无关。 <span class="tex-math tex-display">\int_{(1,1,1)}^{(2,2,2)}\left(1-\frac1y+\frac yz\right)\,\mathrm{d}x+\left(\frac xz+\frac x{y^2}\right)\,\mathrm{d}y-\frac{xy}{z^2}\,\mathrm{d}z=\varphi(2,2,2)-\varphi(1,1,1)=2.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>利用 Euler 积分计算积分 <span class="tex-math">\displaystyle\int_0^{+\infty}\frac{e^{-2t}}{\sqrt{\pi t}}\,\mathrm{d}t</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">u=2t</span>，则 <span class="tex-math">t=u/2</span>，<span class="tex-math">\,\mathrm{d}t=\,\mathrm{d}u/2</span>， <span class="tex-math tex-display">\int_0^{+\infty}\frac{e^{-2t}}{\sqrt{\pi t}}\,\mathrm{d}t=\frac1{\sqrt\pi}\cdot\frac{\sqrt2}2\int_0^{+\infty}u^{-1/2}e^{-u}\,\mathrm{d}u=\frac1{\sqrt\pi}\cdot\frac{\sqrt2}2\Gamma\left(\frac12\right)=\frac1{\sqrt2}.</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">L</span> 为 <span class="tex-math">|x|+|y|=1</span> 所围成的正向曲线，计算 <span class="tex-math">\displaystyle\oint_L\frac{x\,\mathrm{d}y-y\,\mathrm{d}x}{|x|+|y|}</span>。</p>
<p><strong>【解答】</strong> 在 <span class="tex-math">L</span> 上 <span class="tex-math">|x|+|y|=1</span>，所以 <span class="tex-math">\displaystyle\oint_L\frac{x\,\mathrm{d}y-y\,\mathrm{d}x}{|x|+|y|}=\oint_L(x\,\mathrm{d}y-y\,\mathrm{d}x)</span>。 <span class="tex-math tex-display">\text{原积分}=\oint_L(x\,\mathrm{d}y-y\,\mathrm{d}x)\xlongequal{\text{Green 公式}}2\iint_{|x|+|y|\le1}2\,\mathrm{d}x\,\mathrm{d}y=4.</span> （原文如此：按 Green 公式应为 <span class="tex-math">\displaystyle\iint_{|x|+|y|\le1}2\,\mathrm{d}x\,\mathrm{d}y=4</span>。）</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（本题 10 分）计算曲面积分 <span class="tex-math">\displaystyle\iint_S(xy+yz+zx)\,\mathrm{d}S</span>，其中 <span class="tex-math">S</span> 为锥面 <span class="tex-math">z=\sqrt{x^2+y^2}</span> 被柱面 <span class="tex-math">x^2+y^2=2x</span> 所截下部分。</p>
<p><strong>【解答】</strong> 曲面关于 <span class="tex-math">xOz</span> 面对称，所以 <span class="tex-math">\displaystyle\iint_S(xy+yz)\,\mathrm{d}S=0</span>。</p>
<p>曲面 <span class="tex-math">z=\sqrt{x^2+y^2}</span>，投影区域 <span class="tex-math">D:(x-1)^2+y^2\le1</span>。 <span class="tex-math tex-display">z_x=\frac{x}{x^2+y^2},\quad z_y=\frac{y}{x^2+y^2},\quad\,\mathrm{d}S=\sqrt2\,\mathrm{d}x\,\mathrm{d}y,</span> （原文如此，应为 <span class="tex-math">z_x=\dfrac{x}{\sqrt{x^2+y^2}}</span>，<span class="tex-math">z_y=\dfrac{y}{\sqrt{x^2+y^2}}</span>。） <span class="tex-math tex-display">\text{原式}=\iint_Szx\,\mathrm{d}S=\iint_Dx\sqrt{x^2+y^2}\sqrt2\,\mathrm{d}x\,\mathrm{d}y=\frac{64}{15}\sqrt2.</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（本题 12 分）设向量场 <span class="tex-math">\boldsymbol F=(x-z,\ x^3+yz,\ -3xy^2)</span>，计算曲面积分 <span class="tex-math tex-display">\iint_\Sigma(\nabla\times\boldsymbol F)\cdot\boldsymbol n\,\mathrm{d}S,</span> 其中 <span class="tex-math">\Sigma</span> 是锥面 <span class="tex-math">z=2-\sqrt{x^2+y^2}</span> 在 <span class="tex-math">xOy</span> 平面上方的部分，取上侧。</p>
<p><strong>【解答】</strong> <strong>解法1：</strong>补面 <span class="tex-math">\Sigma_1:z=0</span>（<span class="tex-math">x^2+y^2\le4</span>），取下侧。<span class="tex-math">\Sigma+\Sigma_1</span> 为锥体 <span class="tex-math">\Omega</span> 的边界。 <span class="tex-math tex-display">\iint_{\Sigma+\Sigma_1}(\nabla\times\mathbf F)\cdot\mathbf n\,\mathrm{d}S\xlongequal{\text{Gauss 公式}}\iiint_\Omega\nabla\cdot(\nabla\times\mathbf F)\,\mathrm{d}V=0.</span> <span class="tex-math tex-display">\therefore\quad\iint_\Sigma(\nabla\times\mathbf F)\cdot\mathbf n\,\mathrm{d}S=-\iint_{\Sigma_1}(\nabla\times\mathbf F)\cdot\mathbf n\,\mathrm{d}S=\iint_{x^2+y^2\le4}3x^2\,\mathrm{d}x\,\mathrm{d}y=12\pi.</span></p>
<p><strong>解法2：</strong>利用斯托克斯公式把曲面积分化为曲线积分。 <span class="tex-math">\Sigma</span> 与 <span class="tex-math">xOy</span> 平面的交线，即 <span class="tex-math">\Sigma</span> 的边界为 <span class="tex-math">L:x^2+y^2=4</span>，<span class="tex-math">z=0</span>，逆时针方向。 <span class="tex-math tex-display">\begin{align*}
\iint_\Sigma\operatorname{rot}\boldsymbol F\cdot\,\mathrm{d}\boldsymbol S&amp;\xlongequal{\text{Stokes 公式}}\oint_L(x-z)\,\mathrm{d}x+(x^3+yz)\,\mathrm{d}y-3xy^2\,\mathrm{d}z\\
&amp;=\oint_Lx\,\mathrm{d}x+x^3\,\mathrm{d}y\xlongequal{\text{Green 公式}}\iint_{x^2+y^2\le4}3x^2\,\mathrm{d}x\,\mathrm{d}y=12\pi.
\end{align*}</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（本题共 14 分）设 <span class="tex-math">f(x)=\begin{cases}\dfrac{\pi-1}2x,&amp;0\le x\le1,\\[4pt]\dfrac{\pi-x}2,&amp;1&lt;x\le\pi.\end{cases}</span></p>
<p>(1) 将 <span class="tex-math">f(x)</span> 展开为正弦级数；(2) 求级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\left(\frac{\sin n}n\right)^2</span> 和 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{\sin^2n}{n^4}</span> 的和。</p>
<p><strong>【解答】</strong> 将 <span class="tex-math">f(x)</span> 奇延拓到 <span class="tex-math">[-\pi,\pi]</span>，再以 <span class="tex-math">2\pi</span> 为周期延拓到 <span class="tex-math">\mathbb{R}</span>。 <span class="tex-math tex-display">\begin{align*}
b_n&amp;=\frac2\pi\left[\frac{\pi-1}2\int_0^1x\sin(nx)\,\mathrm{d}x+\frac12\int_1^\pi(\pi-x)\sin(nx)\,\mathrm{d}x\right]\\
&amp;=\frac1\pi\left[(\pi-1)\left(-\frac{\cos n}n+\frac{\sin n}{n^2}\right)+\left(\frac{(\pi-1)\cos n}n+\frac{\sin n}{n^2}\right)\right]=\frac{\sin n}{n^2}.
\end{align*}</span> 所以 <span class="tex-math">f(x)</span> 的正弦级数为 <span class="tex-math">f(x)\sim\displaystyle\sum_{n=1}^{\infty}\frac{\sin n}{n^2}\sin(nx)</span>。</p>
<p>由 Dirichlet 收敛定理，<span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,\pi]</span> 上分段光滑且连续，则其正弦级数收敛于自身， <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac{\sin n}{n^2}\sin(nx)=f(x),\quad x\in[0,\pi].</span> 取 <span class="tex-math">x=1</span> 可得 <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac{\sin^2n}{n^2}=\frac{\pi-1}2.</span> 由 Parseval 等式得 <span class="tex-math tex-display">\sum_{n=1}^{\infty}\frac{\sin^2n}{n^4}=\frac2\pi\cdot\frac{\pi(\pi-1)^2}{12}=\frac{(\pi-1)^2}6.</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（本题 15 分）(1) 设函数 <span class="tex-math">u(x,y,z)</span>，<span class="tex-math">v(x,y,z)</span> 在闭区域 <span class="tex-math">\Omega</span> 上有二阶连续偏导数，证明 <span class="tex-math tex-display">\oiint_Su\frac{\partial v}{\partial\boldsymbol n}\,\mathrm{d}S=\iiint_\Omega(u\Delta v+\nabla u\cdot\nabla v)\,\mathrm{d}V,</span> 其中 <span class="tex-math">S</span> 是 <span class="tex-math">\Omega</span> 的整个边界曲面，<span class="tex-math">\boldsymbol n</span> 是 <span class="tex-math">S</span> 的单位外法向。</p>
<p>(2) 设函数 <span class="tex-math">f(x,y,z)</span> 在区域 <span class="tex-math">\Omega=\{(x,y,z)\mid x^2+y^2+z^2\le1\}</span> 上有二阶连续偏导数，且满足 <span class="tex-math tex-display">\Delta f=\frac{\partial^2f}{\partial x^2}+\frac{\partial^2f}{\partial y^2}+\frac{\partial^2f}{\partial z^2}=x^2+y^2+z^2.</span> 计算三重积分 <span class="tex-math tex-display">I=\iiint_\Omega\left(x\frac{\partial f}{\partial x}+y\frac{\partial f}{\partial y}+z\frac{\partial f}{\partial z}\right)\,\mathrm{d}V.</span></p>
<p><strong>【解答】</strong> (1) 由 Gauss 公式 <span class="tex-math tex-display">\oiint_Su\frac{\partial v}{\partial\boldsymbol n}\,\mathrm{d}S=\oiint_Su\nabla v\cdot\boldsymbol n\,\mathrm{d}S=\iiint_V\nabla\cdot(u\nabla v)\,\mathrm{d}V=\iiint_\Omega(u\Delta v+\nabla u\cdot\nabla v)\,\mathrm{d}V.</span> (2) 取 <span class="tex-math">u=\dfrac12(x^2+y^2+z^2)</span>，则 <span class="tex-math">\nabla u=(x,y,z)</span>，故由 (1) 的结论 <span class="tex-math tex-display">\begin{align*}
I&amp;=\iiint_\Omega\left(x\frac{\partial f}{\partial x}+y\frac{\partial f}{\partial y}+z\frac{\partial f}{\partial z}\right)\,\mathrm{d}V=\iiint_\Omega\nabla u\cdot\nabla f\,\mathrm{d}V=\oiint_Su\frac{\partial f}{\partial\boldsymbol n}\,\mathrm{d}S-\iiint_\Omega u\Delta f\,\mathrm{d}V\\
&amp;=\frac12\oiint_S\frac{\partial f}{\partial\boldsymbol n}\,\mathrm{d}S-\frac12\iiint_\Omega(x^2+y^2+z^2)^2\,\mathrm{d}V.
\end{align*}</span> 再利用 Gauss 公式及球坐标变换可得 <span class="tex-math tex-display">I=\frac12\iiint_\Omega\Delta f-(x^2+y^2+z^2)^2\,\mathrm{d}V=\frac12\int_0^{2\pi}\,\mathrm{d}\varphi\int_0^\pi\,\mathrm{d}\theta\int_0^1(r^2-r^4)r^2\sin\theta\,\mathrm{d}r=\frac4{35}\pi.</span></p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（本题共 15 分）设 <span class="tex-math">F(t)=\displaystyle\int_1^{+\infty}\frac{\arctan(tx)}{x^2\sqrt{x^2-1}}\,\mathrm{d}x</span>。</p>
<p>(1) 证明对任何 <span class="tex-math">t</span> 积分收敛，且可微；(2) 计算 <span class="tex-math">F'(t)</span> 及 <span class="tex-math">F(t)</span>。</p>
<p><strong>【解答】</strong> (1) <span class="tex-math">x=1</span> 为瑕点，<span class="tex-math">F(t)=\left(\displaystyle\int_1^2+\int_2^{+\infty}\right)\dfrac{\arctan tx}{x^2\sqrt{x^2-1}}\,\mathrm{d}x</span>。由于 <span class="tex-math">|\arctan(tx)|\le\frac\pi2</span>， <span class="tex-math tex-display">x\to1^+\text{ 时，}\frac1{x^2\sqrt{x^2-1}}\sim\frac1{\sqrt{2(x-1)}}\text{，瑕积分}\int_1^2\frac{\arctan tx}{x^2\sqrt{x^2-1}}\,\mathrm{d}x\text{ 收敛。}</span> <span class="tex-math tex-display">x\to+\infty\text{ 时，}\left|\frac1{x^2\sqrt{x^2-1}}\right|\le\frac1{x^3}\text{，无穷积分}\int_2^{+\infty}\frac{\arctan tx}{x^2\sqrt{x^2-1}}\,\mathrm{d}x\text{ 收敛。}</span> （原文如此：严格地应为 <span class="tex-math">x\ge2</span> 时 <span class="tex-math">\left|\dfrac1{x^2\sqrt{x^2-1}}\right|\le\dfrac2{x^3}</span>，结论不变。）</p>
<p>所以对任意 <span class="tex-math">t\in\mathbb{R}</span> 积分均收敛。</p>
<p>记 <span class="tex-math">f(x,t)=\dfrac{\arctan(tx)}{x^2\sqrt{x^2-1}}</span>，<span class="tex-math">\dfrac{\partial f}{\partial t}=\dfrac1{x(1+t^2x^2)\sqrt{x^2-1}}</span>。由于 <span class="tex-math">f(x,t)</span>，<span class="tex-math">f'_t(x,t)</span> 在 <span class="tex-math">[1,+\infty)\times(-\infty,+\infty)</span> 上连续；<span class="tex-math">\displaystyle\int_1^{+\infty}f(x,t)\,\mathrm{d}x</span> 对任意 <span class="tex-math">t</span> 收敛；对任意 <span class="tex-math">t\in\mathbb{R}</span>，<span class="tex-math">\left|\dfrac{\partial f}{\partial t}\right|\le\dfrac1{x\sqrt{x^2-1}}</span>，且 <span class="tex-math">\displaystyle\int_1^{+\infty}\frac1{x\sqrt{x^2-1}}\,\mathrm{d}x=\frac\pi2</span> 收敛，由魏尔斯特拉斯判别法，<span class="tex-math">\displaystyle\int_1^{+\infty}\frac{\partial f}{\partial t}\,\mathrm{d}x</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 上一致收敛。所以 <span class="tex-math">F(t)</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 内可微，且可积分下求导。</p>
<p>(2) <span class="tex-math tex-display">\begin{align*}
F'(t)&amp;=\int_1^{+\infty}\frac{\,\mathrm{d}x}{x(1+t^2x^2)\sqrt{x^2-1}}\xlongequal{x=\sec u}\int_0^{\frac\pi2}\frac{\,\mathrm{d}u}{1+t^2\sec^2u}\\
&amp;\xlongequal{v=\tan u}\int_0^{+\infty}\frac{\,\mathrm{d}v}{(1+v^2)[1+t^2(1+v^2)]}=\int_0^{+\infty}\left(\frac1{1+v^2}-\frac{t^2}{[1+t^2(1+v^2)]}\right)\,\mathrm{d}v\\
&amp;=\frac\pi2\left(1-\frac{|t|}{\sqrt{1+t^2}}\right).
\end{align*}</span> <span class="tex-math">F(t)</span> 为奇函数，<span class="tex-math">F(0)=0</span>。积分得 <span class="tex-math tex-display">F(t)=\begin{cases}\frac\pi2\left(t+1-\sqrt{1+t^2}\right),&amp;t\ge0,\\[2pt]\frac\pi2\left(t-1+\sqrt{1+t^2}\right),&amp;t&lt;0.\end{cases}</span></p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（本题共 10 分）设 <span class="tex-math">D</span> 是平面有界区域，边界 <span class="tex-math">\partial D</span> 分段光滑，<span class="tex-math">f(x,y)</span>，<span class="tex-math">\varphi(x,y)</span> 在 <span class="tex-math">\overline D</span> 上有二阶连续偏导数，且满足 <span class="tex-math tex-display">\Delta f-2\nabla\varphi\cdot\nabla f=f\qquad(x,y)\in D.</span> (1) 设 <span class="tex-math">w(x,y)</span> 在 <span class="tex-math">\overline D</span> 上有一阶连续偏导数，且 <span class="tex-math">w(x,y)&gt;0</span>，计算 <span class="tex-math">\nabla\cdot(wf\nabla f)</span>，并求出使 <span class="tex-math tex-display">\nabla\cdot(wf\nabla f)=w\left(|\nabla f|^2+f^2\right)</span> 成立的 <span class="tex-math">w(x,y)</span>。</p>
<p>(2) 证明：当 <span class="tex-math">f(x,y)</span> 在 <span class="tex-math">\partial D</span> 恒为 0 时，则它在 <span class="tex-math">D</span> 内也恒为 0。</p>
<p><strong>【解答】</strong> (1) <span class="tex-math">\nabla\cdot\bigl(wf\nabla f\bigr)=w|\nabla f|^2+f\nabla w\cdot\nabla f+wf\Delta f</span>。</p>
<p>比较题中等式得 <span class="tex-math">wf\Delta f+f\nabla w\cdot\nabla f=wf^2</span>。将原方程代入上式： <span class="tex-math tex-display">wf\bigl(f+2\nabla\varphi\cdot\nabla f\bigr)+f\nabla w\cdot\nabla f=wf^2.</span> 这样对题中所求 <span class="tex-math">w(x,y)</span> 只要满足 <span class="tex-math tex-display">\nabla w+2w\nabla\varphi=\boldsymbol0\Longrightarrow\nabla(\ln w)=-2\nabla\varphi,</span> 解得 <span class="tex-math">w(x,y)=Ce^{-2\varphi(x,y)}</span>。由条件 <span class="tex-math">w(x,y)&gt;0</span>，则 <span class="tex-math">C&gt;0</span>。</p>
<p>(2) 由已知条件及 (1) 的结论，利用格林公式 <span class="tex-math tex-display">0=\oint_{\partial D}wf\nabla f\cdot\boldsymbol n\,\mathrm{d}s=\iint_D\nabla\cdot\bigl(wf\nabla f\bigr)\,\mathrm{d}x\,\mathrm{d}y=\iint_Dw\bigl(|\nabla f|^2+f^2\bigr)\,\mathrm{d}x\,\mathrm{d}y.</span> 由于 <span class="tex-math">w&gt;0</span>，且 <span class="tex-math">|\nabla f|^2\ge0</span>，<span class="tex-math">f^2\ge0</span>，故被积函数 <span class="tex-math">w\bigl(|\nabla f|^2+f^2\bigr)\ge0</span> 为 <span class="tex-math">\overline D</span> 上非负连续函数，非负连续函数在有界区域上积分等于零，必有 <span class="tex-math tex-display">w\bigl(|\nabla f|^2+f^2\bigr)\equiv0,\quad(x,y)\in D.</span> <span class="tex-math">|\nabla f|^2+f^2\equiv0\Longrightarrow f\equiv0</span>，<span class="tex-math">\nabla f\equiv\boldsymbol0</span>。因此在 <span class="tex-math">D</span> 内有 <span class="tex-math">f\equiv0</span>。</p>
</dd>
</dl>
</div>
