---
title: "2023 年春季学期数学分析 B2 期中试卷及参考解答"
---

# 2023 年春季学期数学分析 B2 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2023-spring-midterm) / [答案](/math/mathematical-analysis-b2/2023-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2023-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（91 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2023-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2023-spring-midterm/2023-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2023-spring-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（15分）讨论函数 <span class="tex-math tex-display">z=f(x,y)=\begin{cases}\dfrac{x^3-y^3}{x^2+y^2},&amp;x^2+y^2\ne0,\\[1ex]0,&amp;x^2+y^2=0\end{cases}</span> 在 <span class="tex-math">(0,0)</span> 处的 (1) 连续；(2) 可偏导；(3) 可微性。</p>
<p><strong>【解答】</strong> (1) 连续性：<span class="tex-math">0\le\left|\dfrac{x^3-y^3}{x^2+y^2}\right|=|x-y|\left|\dfrac{x^2+y^2+xy}{x^2+y^2}\right|\le\dfrac32|x-y|\to0</span>。</p>
<p>(2) 偏导数：<span class="tex-math">f'_x(0,0)=\lim\limits_{x\to0}\dfrac{f(x,0)-f(0,0)}x=1</span>。同理：<span class="tex-math">f'_y(0,0)=\lim\limits_{y\to0}\dfrac{f(0,y)-f(0,0)}y=-1</span>。</p>
<p>(3) 全微分： <span class="tex-math tex-display">\begin{align*}
&amp;\lim_{x\to0,y\to0}\frac{f(x,y)-f(0,0)-x+y}{\sqrt{x^2+y^2}}
=\lim_{x\to0,y\to0}\frac{\frac{x^3-y^3}{x^2+y^2}-x+y}{\sqrt{x^2+y^2}}\\
&amp;=\lim_{x\to0,y\to0}\frac{x^3-y^3-(x-y)(x^2+y^2)}{(x^2+y^2)^{3/2}}
=\lim_{x\to0,y\to0}\frac{x^3-y^3-x^3-xy^2+x^2y+y^3}{(x^2+y^2)^{3/2}}\\
&amp;=\lim_{x\to0,y\to0}\frac{x^2y-xy^2}{(x^2+y^2)^{3/2}}\ne0\quad(\text{该极限不存在}).\quad\text{故不可微。}
\end{align*}</span></p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（12分，每小题6分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设二元函数 <span class="tex-math">z=f(s,t)</span> 有二阶连续偏导数，求 <span class="tex-math">z=f(xy,x)</span> 的偏导数 <span class="tex-math">\dfrac{\partial^2z}{\partial y\partial x}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{\partial z}{\partial x}=yf'_1+f'_2</span>。进一步：<span class="tex-math">\dfrac{\partial^2z}{\partial y\partial x}=f'_1+yxf''_{11}+xf''_{21}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求由方程 <span class="tex-math">z^3-3xyz=a^3</span> 在点 <span class="tex-math">(0,0,1)</span> 附近所确定函数 <span class="tex-math">z(x,y)</span> 的偏导数 <span class="tex-math">\dfrac{\partial^2z}{\partial y\partial x}</span>，其中 <span class="tex-math">a</span> 为给定的正常数。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">F(x,y,z)=z^3-3xyz-a^3</span>，则 <span class="tex-math">\dfrac{\partial z}{\partial x}=-\dfrac{F'_x}{F'_z}=\dfrac{yz}{z^2-xy}</span>，<span class="tex-math">\dfrac{\partial z}{\partial y}=-\dfrac{F'_y}{F'_z}=\dfrac{xz}{z^2-xy}</span>。得 <span class="tex-math tex-display">\begin{align*}
\frac{\partial^2z}{\partial y\partial x}&amp;=\frac\partial{\partial y}\left(\frac{\partial z}{\partial x}\right)=\frac\partial{\partial y}\left(\frac{yz}{z^2-xy}\right)\\
&amp;=\frac{(z+yz'_y)(z^2-xy)-yz(2zz'_y-x)}{(z^2-xy)^2}\\
&amp;=\frac{\left(z+\frac{xyz}{z^2-xy}\right)(z^2-xy)-yz\left(2z\frac{xz}{z^2-xy}-x\right)}{(z^2-xy)^2}\\
&amp;=\frac{z(z^4-2xyz^2-x^2y^2)}{(z^2-xy)^3}.
\end{align*}</span> 所以 <span class="tex-math">\left.\dfrac{\partial^2z}{\partial y\partial x}\right|_{(0,0,1)}=1</span>。</p>
<p>整理注：基点 <span class="tex-math">(0,0,1)</span> 属于原方程当且仅当 <span class="tex-math">a=1</span>。此时 <span class="tex-math">F_z=3\ne0</span>，上式在该点的值为 <span class="tex-math">1</span>。当 <span class="tex-math">a\ne1</span> 时没有通过该点的解支。若讨论一般参数的轴上基点 <span class="tex-math">(0,0,a)</span>，则 <span class="tex-math">F_z=3a^2\ne0</span>，同一公式在该点给出 <span class="tex-math">z_{xy}=1/a</span>。</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（12分，每小题6分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>计算二重积分 <span class="tex-math">\displaystyle\iint_D\frac{1-x^2-y^2}{1+x^2+y^2}\,\mathrm{d}x\,\mathrm{d}y</span>，其中 <span class="tex-math">D=\{(x,y)\mid x^2+y^2\le1,\ y\ge0\}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
\iint_D\frac{1-x^2-y^2}{1+x^2+y^2}\,\mathrm{d}x\,\mathrm{d}y
&amp;=2\iint_{D_1}\frac{1-x^2-y^2}{1+x^2+y^2}\,\mathrm{d}x\,\mathrm{d}y
=2\int_0^{\pi/2}\,\mathrm{d}\theta\int_0^1\frac{1-r^2}{1+r^2}r\,\mathrm{d}r\\
&amp;=\pi\int_0^1\left(\frac2{1+r^2}-1\right)r\,\mathrm{d}r
=\left.\pi\left(\ln(1+r^2)-\frac12r^2\right)\right|_0^1
=\pi\left(\ln2-\frac12\right).
\end{align*}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>计算三重积分 <span class="tex-math">\displaystyle\iiint_V(x+y+z)\,\mathrm{d}v</span>，其中积分区域 <span class="tex-math">V</span> 由曲面 <span class="tex-math">z=\sqrt{x^2+y^2}</span> 和曲面 <span class="tex-math">z=\sqrt{1-x^2-y^2}</span> 所围成。</p>
<p><strong>【解答】</strong> 分析：用三重积分的对称性，第一二项的积分为零。</p>
<p>解析：<span class="tex-math">I=\iiint_Vz\,\mathrm{d}v</span>。由对称性：<span class="tex-math">\iiint_Vx\,\mathrm{d}v=0</span> 和 <span class="tex-math">\iiint_Vy\,\mathrm{d}v=0</span>。故有： <span class="tex-math tex-display">\begin{split}\iiint_Vz\,\mathrm{d}v&amp;=\int_0^{2\pi}\,\mathrm{d}\theta\int_0^{\pi/4}\,\mathrm{d}\varphi\int_0^1\rho^3\sin\varphi\cos\varphi\,\mathrm{d}\rho\\
&amp;=\frac\pi2\int_0^{\pi/4}\sin\varphi\cos\varphi\,\mathrm{d}\varphi
=\left.\frac\pi2\cdot\frac12\sin^2\varphi\right|_0^{\pi/4}=\frac\pi8.\end{split}</span></p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（15分）已知 <span class="tex-math">f(x,y)</span> 满足：<span class="tex-math">f''_{xy}(x,y)=2(y+1)e^x</span>，<span class="tex-math">f'_x(x,0)=(1+x)e^x</span>，<span class="tex-math">f(0,y)=y^2+2y</span>。 (1) 求 <span class="tex-math">f(x,y)</span> 的极值；(2) 用拉格朗日乘数法求 <span class="tex-math">f(x,y)</span> 在条件下 <span class="tex-math">ye^x=1</span> 的极值。</p>
<p><strong>【解答】</strong> (1) 由 <span class="tex-math">f''_{xy}(x,y)=2(y+1)e^x</span> 得 <span class="tex-math">f'_x(x,y)=(1+y)^2e^x+g(x)</span>。由 <span class="tex-math">f'_x(x,0)=(1+x)e^x\Rightarrow g(x)=xe^x\Rightarrow f'_x(x,y)=(1+y)^2e^x+xe^x</span>。再对 <span class="tex-math">x</span> 积分：<span class="tex-math">f(x,y)=(1+y)^2e^x+(x-1)e^x+h(y)</span>。由 <span class="tex-math">f(0,y)=y^2+2y\Rightarrow h(y)=0</span>。所以 <span class="tex-math">f(x,y)=(1+y)^2e^x+(x-1)e^x</span>。下面求 <span class="tex-math">f(x,y)</span> 的极值： <span class="tex-math tex-display">\begin{cases}f'_x(x,y)=(1+y)^2e^x+xe^x=0,\\f'_y(x,y)=2(y+1)e^x=0\end{cases}\Rightarrow(x,y)=(0,-1).</span> 再： <span class="tex-math tex-display">\begin{cases}f''_{xx}(x,y)=(1+y)^2e^x+(x+1)e^x,\\f''_{xy}(x,y)=2(y+1)e^x,\\f''_{yy}(x,y)=2e^x.\end{cases}</span> 有 <span class="tex-math">A=f''_{xx}(0,-1)=1</span>，<span class="tex-math">B=f''_{xy}(0,-1)=0</span>，<span class="tex-math">C=f''_{yy}(0,-1)=2</span>。由 <span class="tex-math">B^2-AC=-2&lt;0</span>，<span class="tex-math">A=1&gt;0</span>，极小值 <span class="tex-math">f(0,-1)=-1</span>。</p>
<p>(2) 从条件中解出 <span class="tex-math">y=e^{-x}</span>，代入 <span class="tex-math">f(x,y)</span> 中，可看出有极小值。由拉格朗日乘数法，构造： <span class="tex-math tex-display">L(x,y,\lambda)=(1+y)^2e^x+(x-1)e^x+\lambda(ye^x-1).</span> 有 <span class="tex-math tex-display">\begin{cases}(1+y)^2e^x+xe^x+\lambda ye^x=0,\\2(y+1)e^x+\lambda e^x=0,\\ye^x-1=0,\end{cases}\quad\text{即}\quad\begin{cases}(1+y)^2+x+\lambda y=0,\\2(y+1)+\lambda=0,\\ye^x=1\end{cases}\Rightarrow\begin{cases}x=0,\\y=1,\\\lambda=-4.\end{cases}</span> 故条件极值点为 <span class="tex-math">(0,1)</span>，条件极小值为 <span class="tex-math">3</span>。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（16分，每小题8分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">a,b</span> 是正数，<span class="tex-math">\Gamma</span> 是椭圆 <span class="tex-math">\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1</span>，计算第一型曲线积分 <span class="tex-math">\displaystyle\int_\Gamma|xy|\,\mathrm{d}s</span>。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\Gamma</span> 的参数方程为：<span class="tex-math">x=a\cos\varphi</span>，<span class="tex-math">y=b\sin\varphi</span>，<span class="tex-math">0\le\varphi\le2\pi</span>。所以 <span class="tex-math tex-display">\begin{align*}
\int_\Gamma|xy|\,\mathrm{d}s&amp;=ab\int_0^{2\pi}|\cos\varphi\sin\varphi|\sqrt{a^2\sin^2\varphi+b^2\cos^2\varphi}\,\mathrm{d}\varphi\\
&amp;=4ab\int_0^{\pi/2}\sin\varphi\cos\varphi\sqrt{(a^2-b^2)\sin^2\varphi+b^2}\,\mathrm{d}\varphi\\
&amp;=2ab\int_0^1\sqrt{(a^2-b^2)t+b^2}\,\mathrm{d}t
=\left.2ab\frac2{3(a^2-b^2)}\bigl((a^2-b^2)t+b^2\bigr)^{3/2}\right|_0^1\\
&amp;=\frac{4ab}{3(a^2-b^2)}(a^3-b^3)=\frac{4ab}{3(a+b)}(a^2+b^2+ab).
\end{align*}</span> 注：以上在 <span class="tex-math">a&gt;b</span> 的情况下推出结论；当 <span class="tex-math">a&lt;b</span> 和 <span class="tex-math">a=b</span> 情况时，所得结论一样。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">a,b,c</span> 是常数，<span class="tex-math">S</span> 是圆球面 <span class="tex-math">x^2+y^2+z^2=R^2</span>（<span class="tex-math">R&gt;0</span>），计算第一型曲面积分 <span class="tex-math">\displaystyle\oiint_S(ax+by+cz)^2\,\mathrm{d}S</span>。</p>
<p><strong>【解答】</strong> 由对称性可知有：<span class="tex-math">\oiint_Sxy\,\mathrm{d}S=\oiint_Syz\,\mathrm{d}S=\oiint_Szx\,\mathrm{d}S=0</span>，且 <span class="tex-math">\oiint_Sx^2\,\mathrm{d}S=\oiint_Sy^2\,\mathrm{d}S=\oiint_Sz^2\,\mathrm{d}S</span>。因此 <span class="tex-math tex-display">\begin{align*}
\oiint_S(ax+by+cz)^2\,\mathrm{d}S&amp;=\oiint_S(a^2+b^2+c^2)x^2\,\mathrm{d}S
=\frac{a^2+b^2+c^2}3\oiint_S(x^2+y^2+z^2)\,\mathrm{d}S\\
&amp;=\frac{a^2+b^2+c^2}3\oiint_SR^2\,\mathrm{d}S=\frac{a^2+b^2+c^2}3\cdot4\pi R^4.
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（10分）证明曲面 <span class="tex-math">z+\sqrt{x^2+y^2+z^2}=x^3f\left(\dfrac yx\right)</span> 上任意点处的切平面在 <span class="tex-math">Oz</span> 轴上的截距与切点到原点的距离之比为常数，并求此常数。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">r=\sqrt{x^2+y^2+z^2}</span>，则 <span class="tex-math">r</span> 表示点 <span class="tex-math">(x,y,z)</span> 到原点的距离。设 <span class="tex-math">u=\dfrac yx</span>，且 <span class="tex-math">F(x,y,z)=z+r-x^3f(u)</span>。则 <span class="tex-math tex-display">F'_x(x,y,z)=\frac xr-3x^2f(u)+xyf'(u),\quad F'_y(x,y,z)=\frac yr-x^2f'(u),\quad F'_z(x,y,z)=\frac zr+1.</span> 则曲面在任意点 <span class="tex-math">(x,y,z)</span> 的切平面方程为： <span class="tex-math tex-display">F'_x(x,y,z)(X-x)+F'_y(x,y,z)(Y-y)+F'_z(x,y,z)(Z-z)=0,</span> 即 <span class="tex-math">F'_xX+F'_yY+F'_zZ=F'_xx+F'_yy+F'_zz=-2(r+z)</span>。当 <span class="tex-math">F'_xF'_y\ne0</span> 时，可写成截距式方程： <span class="tex-math tex-display">\frac X{-\frac{2(r+z)}{F'_x}}+\frac Y{-\frac{2(r+z)}{F'_y}}+\frac Z{-\frac{2(r+z)}{F'_z}}=1.</span> 切平面在 <span class="tex-math">Oz</span> 轴上的截距为：<span class="tex-math">c=-\dfrac{2(r+z)}{F'_z}=-\dfrac{2(r+z)}{z/r+1}=-2r</span>。故截距与切点到原点的距离为：<span class="tex-math">-2</span>。</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">f(x,y)</span> 为开区域 <span class="tex-math">D\subseteq\mathbb R^2</span> 上的连续可偏导函数，<span class="tex-math">u,v</span> 为 <span class="tex-math">\mathbb R^2</span> 上夹角为 <span class="tex-math">a</span> 的单位向量。证明： <span class="tex-math tex-display">\left(\left(\frac{\partial f}{\partial x}\right)^2+\left(\frac{\partial f}{\partial y}\right)^2\right)\sin^2a\le2\left(\left(\frac{\partial f}{\partial u}\right)^2+\left(\frac{\partial f}{\partial v}\right)^2\right).</span></p>
<p><strong>【解答】</strong> 设方向 <span class="tex-math">u</span> 的方向角为 <span class="tex-math">\theta</span>，则 <span class="tex-math">u</span> 的方向余弦为 <span class="tex-math">\{\cos\theta,\sin\theta\}</span>，<span class="tex-math">v</span> 的方向余弦为 <span class="tex-math">\{\cos(\theta+a),\sin(\theta+a)\}</span>。于是： <span class="tex-math tex-display">\frac{\partial f}{\partial u}=\frac{\partial f}{\partial x}\cos\theta+\frac{\partial f}{\partial y}\sin\theta,\quad
\frac{\partial f}{\partial v}=\frac{\partial f}{\partial x}\cos(\theta+a)+\frac{\partial f}{\partial y}\sin(\theta+a).</span> 有 <span class="tex-math tex-display">\frac{\partial f}{\partial u}\sin(\theta+a)=\frac{\partial f}{\partial x}\cos\theta\sin(\theta+a)+\frac{\partial f}{\partial y}\sin\theta\sin(\theta+a),</span> 和 <span class="tex-math tex-display">\frac{\partial f}{\partial v}\sin\theta=\frac{\partial f}{\partial x}\cos(\theta+a)\sin\theta+\frac{\partial f}{\partial y}\sin(\theta+a)\sin\theta.</span> 得 <span class="tex-math tex-display">\begin{align*}
\frac{\partial f}{\partial u}\sin(\theta+a)-\frac{\partial f}{\partial v}\sin\theta
&amp;=\frac{\partial f}{\partial x}\cos\theta\sin(\theta+a)-\frac{\partial f}{\partial x}\cos(\theta+a)\sin\theta\\
&amp;=\frac{\partial f}{\partial x}\bigl(\cos\theta\sin(\theta+a)-\cos(\theta+a)\sin\theta\bigr)=\frac{\partial f}{\partial x}\sin a.
\end{align*}</span> 设 <span class="tex-math">\sin a\ne0</span> 时（当 <span class="tex-math">\sin a=0</span> 时不等式成立），于是： <span class="tex-math tex-display">\frac{\partial f}{\partial x}=\frac1{\sin a}\left(\frac{\partial f}{\partial u}\sin(\theta+a)-\frac{\partial f}{\partial v}\sin\theta\right).</span> 同理：由 <span class="tex-math">\dfrac{\partial f}{\partial u}=\dfrac{\partial f}{\partial x}\cos\theta+\dfrac{\partial f}{\partial y}\sin\theta</span>，<span class="tex-math">\dfrac{\partial f}{\partial v}=\dfrac{\partial f}{\partial x}\cos(\theta+a)+\dfrac{\partial f}{\partial y}\sin(\theta+a)</span>，有 <span class="tex-math tex-display">\frac{\partial f}{\partial u}\cos(\theta+a)=\frac{\partial f}{\partial x}\cos\theta\cos(\theta+a)+\frac{\partial f}{\partial y}\sin\theta\cos(\theta+a),</span> 和 <span class="tex-math tex-display">\frac{\partial f}{\partial v}\cos\theta=\frac{\partial f}{\partial x}\cos(\theta+a)\cos\theta+\frac{\partial f}{\partial y}\sin(\theta+a)\cos\theta.</span> 得 <span class="tex-math tex-display">\begin{align*}
\frac{\partial f}{\partial u}\cos(\theta+a)-\frac{\partial f}{\partial v}\cos\theta
&amp;=\frac{\partial f}{\partial y}\sin\theta\cos(\theta+a)-\frac{\partial f}{\partial y}\sin(\theta+a)\cos\theta\\
&amp;=\frac{\partial f}{\partial y}\bigl(\sin\theta\cos(\theta+a)-\sin(\theta+a)\cos\theta\bigr)=-\frac{\partial f}{\partial y}\sin a.
\end{align*}</span> 于是： <span class="tex-math tex-display">\frac{\partial f}{\partial x}=\frac1{\sin a}\left(\frac{\partial f}{\partial u}\sin(\theta+a)-\frac{\partial f}{\partial v}\sin\theta\right),\quad
\frac{\partial f}{\partial y}=-\frac1{\sin a}\left(\frac{\partial f}{\partial u}\cos(\theta+a)-\frac{\partial f}{\partial v}\cos\theta\right).</span> 故： <span class="tex-math tex-display">\begin{align*}
\left(\frac{\partial f}{\partial x}\right)^2+\left(\frac{\partial f}{\partial y}\right)^2
&amp;=\frac1{\sin^2a}\left(\left(\frac{\partial f}{\partial u}\right)^2+\left(\frac{\partial f}{\partial v}\right)^2-2\frac{\partial f}{\partial u}\frac{\partial f}{\partial v}\cos a\right)\\
&amp;\le\frac1{\sin^2a}\left(\left(\frac{\partial f}{\partial u}\right)^2+\left(\frac{\partial f}{\partial v}\right)^2+2\left|\frac{\partial f}{\partial u}\right|\left|\frac{\partial f}{\partial v}\right|\right)\\
&amp;\le\frac2{\sin^2a}\left(\left(\frac{\partial f}{\partial u}\right)^2+\left(\frac{\partial f}{\partial v}\right)^2\right).
\end{align*}</span> 于是：<span class="tex-math">\left(\left(\dfrac{\partial f}{\partial x}\right)^2+\left(\dfrac{\partial f}{\partial y}\right)^2\right)\sin^2a\le2\left(\left(\dfrac{\partial f}{\partial u}\right)^2+\left(\dfrac{\partial f}{\partial v}\right)^2\right)</span>。</p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>（10分）二元函数 <span class="tex-math">f(x,y)</span> 被称为凸函数是指：对任意 <span class="tex-math">(x_1,y_1),(x_2,y_2)\in\mathbb R^2</span>，<span class="tex-math">t\in[0,1]</span>，都有如下不等式： <span class="tex-math tex-display">f(tx_1+(1-t)x_2,ty_1+(1-t)y_2)\le tf(x_1,y_1)+(1-t)f(x_2,y_2).</span> 假设函数 <span class="tex-math">f</span> 是可微的，求证：<span class="tex-math">f</span> 是凸函数等当且仅当对任意 <span class="tex-math">(x_1,y_1),(x_2,y_2)\in\mathbb R^2</span>，有 <span class="tex-math tex-display">(x_1-x_2)f'_x(x_1,y_1)+(y_1-y_2)f'_y(x_1,y_1)\ge f(x_1,y_1)-f(x_2,y_2).</span></p>
<p><strong>【解答】</strong> 必要性：<span class="tex-math">f(x_1+t(x_2-x_1),y_1+t(y_2-y_1))\le f(x_1,y_1)+t\bigl(f(x_2,y_2)-f(x_1,y_1)\bigr)</span>。有： <span class="tex-math tex-display">f(x_1+t(x_2-x_1),y_1+t(y_2-y_1))-f(x_1,y_1)\le t\bigl(f(x_2,y_2)-f(x_1,y_1)\bigr),\quad t\in(0,1).</span> 上式乘 <span class="tex-math">\dfrac1t</span>，令 <span class="tex-math">t\to0^+</span>，即得必要性。</p>
<p>充分性：<span class="tex-math">t\in(0,1)</span>，记 <span class="tex-math">P_t=((1-t)x_1+tx_2,(1-t)y_1+ty_2)</span>。有： <span class="tex-math tex-display">\begin{split}&amp;[(1-t)x_1+tx_2-x_2]\frac{\partial f}{\partial x}(P_t)+[(1-t)y_1+ty_2-y_2]\frac{\partial f}{\partial y}(P_t)\\
&amp;=(1-t)(x_1-x_2)\frac{\partial f}{\partial x}(P_t)+(1-t)(y_1-y_2)\frac{\partial f}{\partial y}(P_t)\ge f(P_t)-f(x_2,y_2),\end{split}\tag{1}</span> <span class="tex-math tex-display">\begin{split}&amp;[(1-t)x_1+tx_2-x_1]\frac{\partial f}{\partial x}(P_t)+[(1-t)y_1+ty_2-y_1]\frac{\partial f}{\partial y}(P_t)\\
&amp;=t(x_2-x_1)\frac{\partial f}{\partial x}(P_t)+t(y_2-y_1)\frac{\partial f}{\partial y}(P_t)\ge f(P_t)-f(x_1,y_1).\end{split}\tag{2}</span> 又：<span class="tex-math">(1)\times t+(2)\times(1-t)\Rightarrow0\ge f(P_t)-tf(x_2,y_2)-(1-t)f(x_1,y_1)</span>。</p>
<p>整理注：解析原文中必要性第二式右端误作 <span class="tex-math">t\bigl(f(x_2,y_2)+f(x_1,y_1)\bigr)</span>；(1) 式第二行误作 <span class="tex-math">(1-t)(x_1,x_2)\frac{\partial f}{\partial x}(P_t)+(1-t)(y_1,y_2)\frac{\partial f}{\partial x}(P_t)</span>；(2) 式第一行漏写 <span class="tex-math">\frac{\partial f}{\partial x}(P_t)</span>。以上已按上下文改正。</p>
</dd>
</dl>
</div>
