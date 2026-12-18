---
title: "2021 年春季学期数学分析 A2 第一次单元测试试卷及参考解答"
---

# 2021 年春季学期数学分析 A2 第一次单元测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2021-spring-test1) / [答案](/math/mathematical-analysis-a2/2021-spring-test1-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2021-spring-test1-with-answers.pdf) · [⬇️ 下载 PDF（93 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2021-spring-test1-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2021-spring-test1/2021-spring-test1.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2021-spring-test1.pdf)

</div>

## 一、计算（给出必要的计算步骤）（每小题 10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对方程 <span class="tex-math">e^z-xyz=0</span>，求 <span class="tex-math">\dfrac{\partial z}{\partial x}</span>，<span class="tex-math">\dfrac{\partial^2z}{\partial x^2}</span>，<span class="tex-math">\dfrac{\partial^2z}{\partial x\partial y}</span>。</p>
<p><strong>【解答】</strong> <strong>求 <span class="tex-math">\dfrac{\partial z}{\partial x}</span>.</strong> 令 <span class="tex-math">H=e^z-xyz</span>。在零集上 <span class="tex-math">xyz=e^z&gt;0</span>，故 <span class="tex-math">x,y,z</span> 均非零，且 <span class="tex-math">H_z=e^z-xy=xy(z-1)</span>。当 <span class="tex-math">z\ne1</span> 时存在光滑局部隐函数，由链式法则 <span class="tex-math tex-display">(e^z-xy)z_x-yz=0,\qquad
\boxed{z_x=\frac{yz}{e^z-xy}=\frac{z}{x(z-1)}}.</span> 当 <span class="tex-math">z=1</span> 时，若存在具有有限 <span class="tex-math">x</span> 偏导的隐函数，则同一链式关系会给出 <span class="tex-math">0\cdot z_x=y</span>，与 <span class="tex-math">y\ne0</span> 矛盾，因此此处没有这样的有限偏导。</p>
<p><strong>求 <span class="tex-math">\dfrac{\partial^2z}{\partial x^2}</span>.</strong> 在 <span class="tex-math">z\ne1</span> 的局部隐函数分支上， <span class="tex-math tex-display">z_x=\frac1x\frac z{z-1},\qquad
\frac{\,\mathrm{d}}{\,\mathrm{d}z}\frac z{z-1}=-\frac1{(z-1)^2}.</span> 故 <span class="tex-math tex-display">z_{xx}=-\frac{z}{x^2(z-1)}-\frac{z_x}{x(z-1)^2}
=\boxed{-\frac{z(z^2-2z+2)}{x^2(z-1)^3}}.</span></p>
<p><strong>求 <span class="tex-math">\dfrac{\partial^2z}{\partial x\partial y}</span>.</strong> 当 <span class="tex-math">z\ne1</span> 时，隐函数求导给出 <span class="tex-math">z_y=z/[y(z-1)]</span>。因此 <span class="tex-math tex-display">z_{xy}=\frac{\partial}{\partial y}\frac{z}{x(z-1)}
=-\frac{z_y}{x(z-1)^2}
=\boxed{-\frac{z}{xy(z-1)^3}}.</span> 局部分支光滑，故 <span class="tex-math">z_{yx}=z_{xy}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbf f(x,y)=(e^x\cos y,e^x\sin y)</span>，求 <span class="tex-math">\mathbf J\mathbf f</span> 和 <span class="tex-math">\mathbf J(\mathbf f^{-1})</span>。</p>
<p><strong>【解答】</strong> <strong>求 <span class="tex-math">\mathbf J\mathbf f</span>.</strong> <span class="tex-math tex-display">\boxed{\mathbf J\mathbf f(x,y)=
\begin{pmatrix}e^x\cos y&amp;-e^x\sin y\\e^x\sin y&amp;e^x\cos y\end{pmatrix}},
\qquad \det \mathbf J\mathbf f=e^{2x}&gt;0.</span></p>
<p><strong>求 <span class="tex-math">\mathbf J(\mathbf f^{-1})</span>.</strong> 因为 <span class="tex-math">\mathbf f(x,y+2\pi)=\mathbf f(x,y)</span>，映射没有整体反函数。但由 <span class="tex-math">\det \mathbf J\mathbf f=e^{2x}&gt;0</span>，每一点附近都有光滑局部逆。在 <span class="tex-math">(u,v)=\mathbf f(x,y)</span> 处， <span class="tex-math tex-display">\boxed{\mathbf J(\mathbf f^{-1})(u,v)
=[\mathbf J\mathbf f(x,y)]^{-1}
=\frac1{u^2+v^2}\begin{pmatrix}u&amp;v\\-v&amp;u\end{pmatrix}}.</span> 这里 <span class="tex-math">\mathbf f^{-1}</span> 仅表示选定的局部逆。也可用 <span class="tex-math">x=\frac12\ln(u^2+v^2)</span> 和局部光滑角度 <span class="tex-math">y=\theta(u,v)</span> 求导验证；相邻角度分支相差常数 <span class="tex-math">2k\pi</span>，不影响该矩阵。</p>
<p>注：第一题的隐函数和逆函数导数按正则局部分支理解；题面不主张全局单值逆函数存在。</p>
</dd>
</dl>
</div>

## 二、（15 分）

<div class="exam-body" v-pre>
<p>将函数 <span class="tex-math">z=\dfrac1{1-xy}</span> 在 <span class="tex-math">(0,0)</span> 处作 Taylor 展开，并求出 <span class="tex-math">\dfrac{\partial^{n+m}z}{\partial x^n\partial y^m}(0,0)</span>，其中 <span class="tex-math">n</span> 和 <span class="tex-math">m</span> 是任意非负整数。</p>
<p><strong>【解答】</strong> <strong>Taylor 展开.</strong> 当 <span class="tex-math">|xy|&lt;1</span> 时，几何级数给出 <span class="tex-math tex-display">\boxed{\frac1{1-xy}=\sum_{k=0}^{\infty}x^ky^k}.</span> 更具体地，令 <span class="tex-math">K=\lfloor N/2\rfloor</span>，则 <span class="tex-math tex-display">\frac1{1-xy}=\sum_{k=0}^Kx^ky^k+\frac{(xy)^{K+1}}{1-xy}.</span> 若 <span class="tex-math">r=\sqrt{x^2+y^2}\to0</span>，余项为 <span class="tex-math">O(r^{2K+2})=o(r^N)</span>，故其 <span class="tex-math">N</span> 阶 Taylor 多项式为 <span class="tex-math">\sum_{k=0}^{\lfloor N/2\rfloor}x^ky^k</span>。</p>
<p><strong>高阶偏导.</strong> 由原点 Taylor 级数 <span class="tex-math">\sum_{k\ge0}x^ky^k</span>，单项式 <span class="tex-math">x^ny^m</span> 的系数在 <span class="tex-math">n=m</span> 时为 <span class="tex-math">1</span>，否则为 <span class="tex-math">0</span>。所以 <span class="tex-math tex-display">\boxed{\frac{\partial^{n+m}z}{\partial x^n\partial y^m}(0,0)=
\begin{cases}(n!)^2,&amp;n=m,\\0,&amp;n\ne m.\end{cases}}</span> 该式也包括 <span class="tex-math">n=m=0</span> 的情形。</p>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x,y)=|x-y|\varphi(x,y)</span>，其中 <span class="tex-math">\varphi(x,y)</span> 在点 <span class="tex-math">(0,0)</span> 的某个邻域内连续，问：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>当且仅当 <span class="tex-math">\varphi(x,y)</span> 满足什么条件时？偏导数 <span class="tex-math">f_x'(0,0)</span> 和 <span class="tex-math">f_y'(0,0)</span> 存在（需说明理由）。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">c=\varphi(0,0)</span>。由于 <span class="tex-math">f(0,0)=0</span>， <span class="tex-math tex-display">\frac{f(h,0)}h=\frac{|h|}h\varphi(h,0),\qquad
\frac{f(0,h)}h=\frac{|h|}h\varphi(0,h).</span> 由连续性，两式的右极限均为 <span class="tex-math">c</span>、左极限均为 <span class="tex-math">-c</span>。因此每个偏导存在当且仅当 <span class="tex-math">c=0</span>；条件成立时两偏导都为 <span class="tex-math">0</span>。故所求充要条件为 <span class="tex-math">\boxed{\varphi(0,0)=0}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>当且仅当 <span class="tex-math">\varphi(x,y)</span> 满足什么条件时？<span class="tex-math">f(x,y)</span> 在 <span class="tex-math">(0,0)</span> 处可微（需说明理由）。</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">f</span> 在原点可微，则偏导存在，故由前问必有 <span class="tex-math">\varphi(0,0)=0</span>。反之设该条件成立，由连续性， <span class="tex-math tex-display">\frac{|f(x,y)-f(0,0)|}{\sqrt{x^2+y^2}}
=\frac{|x-y|\,|\varphi(x,y)|}{\sqrt{x^2+y^2}}
\le\sqrt2|\varphi(x,y)|\longrightarrow0.</span> 故 <span class="tex-math">f</span> 可微且微分为零。充要条件仍为 <span class="tex-math">\boxed{\varphi(0,0)=0}</span>。</p>
</dd>
</dl>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">F(x,y,z)</span> 和 <span class="tex-math">G(x,y,z)</span> 有连续偏导数，<span class="tex-math">\dfrac{\partial(F,G)}{\partial(x,z)}\ne0</span>，曲线 <span class="tex-math">\Gamma:\begin{cases}F(x,y,z)=0,\\G(x,y,z)=0\end{cases}</span> 过点 <span class="tex-math">(x_0,y_0,z_0)</span>，记 <span class="tex-math">\Gamma</span> 在 <span class="tex-math">oxy</span> 平面上的投影曲线为 <span class="tex-math">L</span>，求 <span class="tex-math">L</span> 上过点 <span class="tex-math">(x_0,y_0)</span> 的切线方程。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">D_{xz}=\dfrac{\partial(F,G)}{\partial(x,z)}\ne0</span>，<span class="tex-math">D_{yz}=\dfrac{\partial(F,G)}{\partial(y,z)}</span>，均在 <span class="tex-math">(x_0,y_0,z_0)</span> 处计算。</p>
<p>由隐函数定理，在给定空间点附近，交线可由 <span class="tex-math">y</span> 参数化为 <span class="tex-math">(x(y),y,z(y))</span>。对 <span class="tex-math">F=G=0</span> 求导并解线性方程组，得 <span class="tex-math">x'(y_0)=-D_{yz}/D_{xz}</span>。投影速度为 <span class="tex-math">(x'(y_0),1)</span>，必非零，所以切线方程是 <span class="tex-math tex-display">D_{xz}(x-x_0)+D_{yz}(y-y_0)=0.</span> <span class="tex-math">D_{yz}=0</span> 时是 <span class="tex-math">x=x_0</span>。此切线对应题给空间点的局部投影支；若全局投影还有别支经过同一平面点，题设未要求各支切线相同。</p>
</div>

## 五、（10 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">u=f(x,y)</span> 具有二阶连续偏导数，且满足 <span class="tex-math">\dfrac{\partial^2u}{\partial x^2}+\dfrac{\partial^2u}{\partial y^2}=0</span>，证明函数 <span class="tex-math">v=f(x^2-y^2,2xy)</span> 也满足 <span class="tex-math">\dfrac{\partial^2v}{\partial x^2}+\dfrac{\partial^2v}{\partial y^2}=0</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">X=x^2-y^2,Y=2xy</span>，以下 <span class="tex-math">f</span> 的偏导均在 <span class="tex-math">(X,Y)</span> 处计算。链式法则给出 <span class="tex-math tex-display">\begin{aligned}
v_{xx}&amp;=2f_X+4x^2f_{XX}+8xyf_{XY}+4y^2f_{YY},\\
v_{yy}&amp;=-2f_X+4y^2f_{XX}-8xyf_{XY}+4x^2f_{YY}.
\end{aligned}</span> 两式相加得到 <span class="tex-math tex-display">\boxed{v_{xx}+v_{yy}=4(x^2+y^2)(f_{XX}+f_{YY})=0},</span> 其中最后一步用了题设的调和条件。</p>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p>设平面点集 <span class="tex-math">D\subset\mathbf R^2</span>，且 <span class="tex-math">D</span> 上每个连续函数都有界，证明 <span class="tex-math">D</span> 是紧致集。</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">D=\varnothing</span> 则紧致。否则连续函数 <span class="tex-math">q\mapsto\|q\|</span> 在 <span class="tex-math">D</span> 上有界，故 <span class="tex-math">D</span> 有界。若 <span class="tex-math">D</span> 不闭，取 <span class="tex-math">p\in\overline D\setminus D</span>，则 <span class="tex-math tex-display">h(q)=\frac1{\|q-p\|},\qquad q\in D,</span> 处处有定义且连续。但存在 <span class="tex-math">q_k\in D</span> 趋于 <span class="tex-math">p</span>，从而 <span class="tex-math">h(q_k)\to+\infty</span>，与题设矛盾。因此 <span class="tex-math">D</span> 闭。由欧氏空间的闭有界紧致定理，<span class="tex-math">D</span> 为紧集。</p>
</div>

## 七、（10 分）

<div class="exam-body" v-pre>
<p>设二元函数 <span class="tex-math">F(x,y)</span> 在 <span class="tex-math">\mathbf R^2</span> 上具有二阶连续偏导数，<span class="tex-math">F(x,y)=0</span> 的解集形成一条不自交的封闭曲线 <span class="tex-math">L</span>，记 <span class="tex-math">L</span> 所围成的区域为 <span class="tex-math">D</span>。证明：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">F(x,y)</span> 必在区域 <span class="tex-math">D</span> 的内部取到最大值或最小值。</p>
<p><strong>【解答】</strong> 由 Jordan 曲线定理，<span class="tex-math">D^\circ</span> 是非空有界连通域，<span class="tex-math">\partial D^\circ=L</span>，其闭包紧。由于 <span class="tex-math">F</span> 的零集恰为 <span class="tex-math">L</span>，连续函数 <span class="tex-math">F</span> 在 <span class="tex-math">D^\circ</span> 内恒正或恒负，且在 <span class="tex-math">L</span> 上为零。若恒正，<span class="tex-math">F</span> 在紧集 <span class="tex-math">\overline{D^\circ}</span> 的最大值为正，故在内部取得；若恒负，最小值为负，同样在内部取得。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若对 <span class="tex-math">D</span> 内任意点 <span class="tex-math">(x,y)</span>，<span class="tex-math">F_{xx}''+F_{yy}''&gt;0</span>，则 <span class="tex-math">F(x,y)</span> 在 <span class="tex-math">D</span> 内恒小于 <span class="tex-math">0</span>。</p>
<p><strong>【解答】</strong> 按教材的区域定义，<span class="tex-math">D</span> 指曲线 <span class="tex-math">L</span> 围成的开区域，<span class="tex-math">\partial D=L</span>。闭包 <span class="tex-math">\overline D</span> 有界且闭，<span class="tex-math">F</span> 在 <span class="tex-math">\overline D</span> 上连续，在 <span class="tex-math">L</span> 上恒为零。若存在 <span class="tex-math">p\in D</span> 使 <span class="tex-math">F(p)\ge0</span>，则 <span class="tex-math">F</span> 在 <span class="tex-math">\overline D</span> 上的最大值一定能在内点取得。确切地说，最大值为正时，任一最大值点都不能在 <span class="tex-math">L</span> 上。最大值为零时，<span class="tex-math">p</span> 就是一个最大值点。</p>
<p>设 <span class="tex-math">q\in D</span> 为这样的最大值点。将 <span class="tex-math">F</span> 分别沿过 <span class="tex-math">q</span> 的两条坐标直线限制为一元函数，由二阶必要条件得到 <span class="tex-math">F_{xx}(q)\le0</span> 和 <span class="tex-math">F_{yy}(q)\le0</span>。这与 <span class="tex-math">F_{xx}(q)+F_{yy}(q)&gt;0</span> 矛盾。因此 <span class="tex-math">F&lt;0</span> 在 <span class="tex-math">D</span> 内恒成立，且 <span class="tex-math">F=0</span> 在边界 <span class="tex-math">L</span> 上成立。</p>
</dd>
</dl>
</div>

## 八、（10 分）

<div class="exam-body" v-pre>
<p>设二元函数 <span class="tex-math">z=f(x,y)</span> 在 <span class="tex-math">\mathbf R^2</span> 上具有一阶连续偏导数，且满足 <span class="tex-math">xf_x'(x,y)+yf_y'(x,y)=0</span>，证明 <span class="tex-math">f(x,y)</span> 是常数。</p>
<p><strong>【解答】</strong> 固定任意 <span class="tex-math">(x,y)</span>，令 <span class="tex-math">g(t)=f(tx,ty)</span>，<span class="tex-math">t&gt;0</span>。由题设， <span class="tex-math tex-display">g'(t)=xf_x(tx,ty)+yf_y(tx,ty)
=\frac{(tx)f_x(tx,ty)+(ty)f_y(tx,ty)}t=0.</span> 故 <span class="tex-math">g(t)=g(1)=f(x,y)</span>。令 <span class="tex-math">t\to0^+</span>，利用 <span class="tex-math">f</span> 在原点连续，得 <span class="tex-math">f(x,y)=f(0,0)</span>。因此 <span class="tex-math">f</span> 在 <span class="tex-math">\mathbf R^2</span> 上为常数。</p>
</div>
