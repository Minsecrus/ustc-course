---
title: "2023 年春季学期数学分析 A2 期末试卷及参考解答"
---

# 2023 年春季学期数学分析 A2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2023-spring-final) / [答案](/math/mathematical-analysis-a2/2023-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2023-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（92 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2023-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2023-spring-final/2023-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2023-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（15 分） 设函数 <span class="tex-math">z=z(x,y)</span> 是由 <span class="tex-math">z=x+y\varphi(z)</span> 所确定的隐函数，<span class="tex-math">u=f(z)</span>，求 <span class="tex-math">\partial_x(\varphi^2(z)\partial_xu)</span>.</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">f,\varphi</span> 二阶可微，并在 <span class="tex-math">D=1-y\varphi'(z)\ne0</span> 的局部分支上讨论。隐函数求导得 <span class="tex-math tex-display">z_x=\frac1D,\qquad z_y=\frac{\varphi(z)}D,</span> 故 <span class="tex-math">u_x=\dfrac{f'(z)}D</span>，<span class="tex-math">u_y=\varphi(z)u_x</span>。</p>
<p><strong>解法一（直接计算）</strong>：<span class="tex-math">\varphi^2(z)\partial_xu=\dfrac{\varphi^2(z)f'(z)}{1-y\varphi'(z)}</span> 看作 <span class="tex-math">z</span>（及 <span class="tex-math">y</span>）的函数，对 <span class="tex-math">x</span> 求导只需对 <span class="tex-math">z</span> 求导再乘 <span class="tex-math">z_x=1/D</span>： <span class="tex-math tex-display">\boxed{\partial_x\bigl(\varphi^2(z)\partial_xu\bigr)
=\frac{2\varphi\varphi'f'+\varphi^2f''}{D^2}+\frac{y\varphi^2\varphi''f'}{D^3}},</span> 其中 <span class="tex-math">D=1-y\varphi'(z)</span>，各函数均在 <span class="tex-math">z</span> 处取值。</p>
<p><strong>解法二（化为 <span class="tex-math">u_{yy}</span>）</strong>：由 <span class="tex-math">z_y=\varphi z_x</span> 得 <span class="tex-math">\partial_y\varphi(z)=\varphi'z_y=\varphi\,\varphi'z_x=\varphi\,\partial_x\varphi(z)</span>。于是 <span class="tex-math tex-display">u_{yy}=\partial_y(\varphi u_x)=(\partial_y\varphi)u_x+\varphi\,\partial_x(u_y)
=\varphi(\partial_x\varphi)u_x+\varphi\,\partial_x(\varphi u_x)
=\partial_x(\varphi^2u_x),</span> 即所求量等于 <span class="tex-math">\dfrac{\partial^2u}{\partial y^2}</span>，展开即得上式。</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（15 分） 求函数 <span class="tex-math">f(x,y)=x+y+xy</span> 在曲线 <span class="tex-math">x^2+xy+y^2=3</span> 上的最大方向导数。</p>
<p><strong>【解答】</strong> 在每一点，方向导数的最大值为 <span class="tex-math">|\nabla f|</span>，其中 <span class="tex-math">\nabla f=(1+y,1+x)</span>。令 <span class="tex-math">s=x+y,\ p=xy</span>。由约束 <span class="tex-math">s^2-p=3</span>，得 <span class="tex-math">p=s^2-3</span>，且 <span class="tex-math tex-display">(x-y)^2=s^2-4p=12-3s^2\ge0,</span> 所以 <span class="tex-math">s\in[-2,2]</span>。于是 <span class="tex-math tex-display">|\nabla f|^2=2+2s+s^2-2p=9-(s-1)^2\le9.</span> 当 <span class="tex-math">s=1,\ p=-2</span>，即 <span class="tex-math">(x,y)=(2,-1)</span> 或 <span class="tex-math">(-1,2)</span> 时达到上界。故最大方向导数为 <span class="tex-math">\boxed3</span>，分别沿 <span class="tex-math">(0,1)</span>、<span class="tex-math">(1,0)</span> 方向取得。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（15 分） 令区域 <span class="tex-math">D=\left\{(x,y)\in\mathbb R^2:r^2\le\frac{x^2}{a^2}+\frac{y^2}{b^2}\le R^2,\ R&gt;r&gt;0\right\}</span>. 计算极限 <span class="tex-math tex-display">\lim_{r\to0_+,R\to+\infty}\iint_D\frac{e^{-\left(\frac{x^2}{a^2}+\frac{y^2}{b^2}\right)}}{\sqrt{\frac{x^2}{a^2}+\frac{y^2}{b^2}}}\,\,\mathrm{d}x\,\mathrm{d}y.</span></p>
<p><strong>【解答】</strong> 令 <span class="tex-math">x=|a|\rho\cos\theta,\ y=|b|\rho\sin\theta</span>（题式要求 <span class="tex-math">ab\ne0</span>），雅可比行列式为 <span class="tex-math">|ab|\rho</span>。在有限环带上 <span class="tex-math tex-display">\iint_D\frac{e^{-\left(\frac{x^2}{a^2}+\frac{y^2}{b^2}\right)}}{\sqrt{\frac{x^2}{a^2}+\frac{y^2}{b^2}}}\,\,\mathrm{d}x\,\mathrm{d}y
=\int_0^{2\pi}\,\mathrm{d}\theta\int_r^R\frac{e^{-\rho^2}}{\rho}|ab|\rho\,\,\mathrm{d}\rho
=2\pi|ab|\int_r^Re^{-\rho^2}\,\mathrm{d}\rho.</span> 令 <span class="tex-math">r\to0_+,\ R\to+\infty</span>，由 <span class="tex-math">\displaystyle\int_0^{+\infty}e^{-\rho^2}\,\mathrm{d}\rho=\frac{\sqrt\pi}2</span>，所求极限为 <span class="tex-math">\boxed{\pi^{3/2}|ab|}</span>。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（15 分） 设 <span class="tex-math">\Sigma_+</span> 是椭球面 <span class="tex-math">\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}=1</span> 的上半部分，即 <span class="tex-math">z\ge0,\ a,b,c&gt;0</span>，法向朝上，计算第二型曲面积分 <span class="tex-math tex-display">\iint_{\Sigma_+}\frac{zx}{a^2}\,\mathrm{d}y\,\mathrm{d}z+\frac{yz}{b^2}\,\mathrm{d}z\,\mathrm{d}x+\frac{z^2}{c^2}\,\mathrm{d}x\,\mathrm{d}y.</span></p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\mathbf F=\left(\dfrac{zx}{a^2},\dfrac{yz}{b^2},\dfrac{z^2}{c^2}\right)</span>，<span class="tex-math">\Omega_+</span> 为上半椭球体。补上 <span class="tex-math">z=0</span> 的底面，该面上 <span class="tex-math">\mathbf F=\mathbf 0</span>，通量为零；而 <span class="tex-math">\Sigma_+</span> 上指定的向上法向即 <span class="tex-math">\Omega_+</span> 的外法向。由 Gauss 公式，原积分为 <span class="tex-math tex-display">\left(\frac1{a^2}+\frac1{b^2}+\frac2{c^2}\right)\iiint_{\Omega_+}z\,\,\mathrm{d}V.</span> 代换 <span class="tex-math">(x,y,z)=(au,bv,cw)</span>，由 <span class="tex-math">w</span> 层截面积 <span class="tex-math">\pi(1-w^2)</span> 得 <span class="tex-math tex-display">\iiint_{\Omega_+}z\,\,\mathrm{d}V=abc^2\pi\int_0^1w(1-w^2)\,\,\mathrm{d}w
=\frac{\pi abc^2}{4}.</span> 故 <span class="tex-math tex-display">\boxed{\iint_{\Sigma_+}\cdots=\frac{\pi}{4}\left(\frac{bc^2}{a}+\frac{ac^2}{b}+2ab\right)}.</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（10 分） 圆盘 <span class="tex-math">D=(x,y)\in\mathbb R^2:(x-1)^2+(y-1)^2\le4</span>. 设二元函数 <span class="tex-math">f(x,y)\in C^2(D)</span> 满足 <span class="tex-math">f(1,1)=0</span>，<span class="tex-math">f</span> 在 <span class="tex-math">(1,1)</span> 处取到极值，以及存在常数 <span class="tex-math">M&gt;0</span> 使得对任意 <span class="tex-math">(x,y)\in D</span> 都有 <span class="tex-math">|\partial_x^2f(x,y)|\le M</span>，<span class="tex-math">|\partial_{xy}^2f(x,y)|\le M</span>，<span class="tex-math">|\partial_y^2f(x,y)|\le M</span>. 证明： <span class="tex-math tex-display">\iint_{[0,1]^2}f(x,y)\,\,\mathrm{d}x\,\mathrm{d}y\le\frac{7M}{12}.</span></p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">(1,1)</span> 是 <span class="tex-math">D</span> 的内部极值点，<span class="tex-math">\nabla f(1,1)=\mathbf 0</span>。任取 <span class="tex-math">(x,y)\in[0,1]^2</span>，连接它与 <span class="tex-math">(1,1)</span> 的线段长度不超过 <span class="tex-math">\sqrt2&lt;2</span>，包含于 <span class="tex-math">D</span>。沿线段使用带 Lagrange 余项的 Taylor 公式，存在线段上某点 <span class="tex-math">\xi</span> 使 <span class="tex-math tex-display">f(x,y)=\frac12\left[f_{xx}(\xi)(x-1)^2
+2f_{xy}(\xi)(x-1)(y-1)+f_{yy}(\xi)(y-1)^2\right].</span> 故 <span class="tex-math tex-display">f(x,y)\le |f(x,y)|\le\frac M2\bigl(|x-1|+|y-1|\bigr)^2=\frac M2(2-x-y)^2.</span> 积分并令 <span class="tex-math">u=1-x,\ v=1-y</span>， <span class="tex-math tex-display">\iint_{[0,1]^2}f\,\,\mathrm{d}x\,\mathrm{d}y
\le\frac M2\int_0^1\!\!\int_0^1(u+v)^2\,\,\mathrm{d}u\,\mathrm{d}v
=\frac M2\left(\frac13+\frac12+\frac13\right)
=\frac{7M}{12}.</span></p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（10 分） 证明二元函数泰勒公式的唯一性：若有 <span class="tex-math tex-display">\sum_{i+j=0}^{n}A_{ij}x^iy^j+o\left(\sqrt{x^2+y^2}^{\,n}\right)=0\quad((x,y)\to(0,0)).</span> 证明：<span class="tex-math">A_{ij}=0</span>，其中 <span class="tex-math">i,j</span> 是非负整数，<span class="tex-math">i+j=0,1,\cdots,n</span>.</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">P=\sum_{i+j\le n}A_{ij}x^iy^j</span>。题设给出 <span class="tex-math">P=o\bigl((x^2+y^2)^{n/2}\bigr)</span>。若 <span class="tex-math">P</span> 不恒为零，记其最低次非零齐次部分为 <span class="tex-math">P_m</span>，<span class="tex-math">0\le m\le n</span>。对任意单位向量 <span class="tex-math">e</span> 及 <span class="tex-math">t&gt;0</span>， <span class="tex-math tex-display">P(te)=t^mP_m(e)+O(t^{m+1})=o(t^n).</span> 除以 <span class="tex-math">t^m</span> 后令 <span class="tex-math">t\to0^+</span>，得 <span class="tex-math">P_m(e)=0</span>。由齐次性，<span class="tex-math">P_m</span> 在所有非零点为零，从而作为多项式恒为零（<span class="tex-math">m=0</span> 时它是零常数），与选择矛盾。因此 <span class="tex-math">P</span> 恒为零，其所有单项式系数 <span class="tex-math">A_{ij}=0</span>。</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（10 分） 证明：对任意实数 <span class="tex-math">x&gt;0,\ y\in\mathbb R</span>，都有 <span class="tex-math">xy\le x\log x-x+e^y</span>.</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">t=y-\log x</span>。由 <span class="tex-math">e^t\ge1+t</span>（当且仅当 <span class="tex-math">t=0</span> 取等号；这可由 <span class="tex-math">e^t-1-t</span> 的导数 <span class="tex-math">e^t-1</span> 在 <span class="tex-math">t=0</span> 左负右正得出）， <span class="tex-math tex-display">e^y=xe^t\ge x(1+y-\log x).</span> 移项得 <span class="tex-math">xy\le x\log x-x+e^y</span>，等号当且仅当 <span class="tex-math">y=\log x</span>。</p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>（10 分） 设函数 <span class="tex-math">f(x,y)\in C^2(R)</span> 且满足 <span class="tex-math">f(0,0)=0</span>，<span class="tex-math">\Delta f=x^2+y^2</span>. 设 <span class="tex-math">\Gamma:\{x^2+y^2=1\}</span> 为单位圆周。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明：<span class="tex-math">\displaystyle\int_0^1 f_x(x(u),y(u))x'(u)+f_y(x(u),y(u))y'(u)\,\,\mathrm{d}u=f(x(t),y(t))-f(x(0),y(0))</span>.</p>
<p><strong>【解答】</strong> （原卷积分上限印作 <span class="tex-math">1</span>，按右端应为 <span class="tex-math">t</span>。）取曲线的分段 <span class="tex-math">C^1</span> 参数表示 <span class="tex-math">\gamma(u)=(x(u),y(u))</span>。在每个光滑参数段上由链式法则， <span class="tex-math tex-display">\frac{\,\mathrm{d}}{\,\mathrm{d}u}f(\gamma(u))
=f_x(x(u),y(u))x'(u)+f_y(x(u),y(u))y'(u).</span> 由微积分基本定理逐段积分并相加，内部分段端点值抵消，得到 <span class="tex-math tex-display">\int_0^t\left[f_x(x(u),y(u))x'(u)+f_y(x(u),y(u))y'(u)\right]\,\mathrm{d}u
=f(x(t),y(t))-f(x(0),y(0)).</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>计算曲线积分 <span class="tex-math">\displaystyle\int_\Gamma f(x,y)\,\,\mathrm{d}\ell</span>.</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">g=\dfrac{(x^2+y^2)^2}{16}</span>，则 <span class="tex-math">\Delta g=x^2+y^2</span>，所以 <span class="tex-math">h=f-g</span> 是调和函数，且 <span class="tex-math">h(0,0)=0</span>。由调和函数的平均值性质，<span class="tex-math">h</span> 在单位圆周上的平均值为 <span class="tex-math">h(0,0)=0</span>；而圆周上恒有 <span class="tex-math">g=\dfrac1{16}</span>。故 <span class="tex-math tex-display">\int_\Gamma f\,\,\mathrm{d}\ell=\int_\Gamma g\,\,\mathrm{d}\ell=\frac{2\pi}{16}=\boxed{\frac{\pi}{8}}.</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
