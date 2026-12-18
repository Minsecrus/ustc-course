---
title: "2014 年春季学期数学分析 B2 第一次测试试卷及参考解答"
---

# 2014 年春季学期数学分析 B2 第一次测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2014-spring-test1) / [答案](/math/mathematical-analysis-b2/2014-spring-test1-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2014-spring-test1-with-answers.pdf) · [⬇️ 下载 PDF（76 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2014-spring-test1-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2014-spring-test1/2014-spring-test1.tex) · [🗂️ 原合集（第 2-3 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10分，每小题5分）概念题。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>叙述 <span class="tex-math">n</span> 元函数 <span class="tex-math">z=f(x)=f(x_1,x_2,\ldots,x_n)</span> 在其定义域 <span class="tex-math">D</span> 中一点 <span class="tex-math">x</span> 可微的定义。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">x</span> 是定义域 <span class="tex-math">D\subset\mathbb R^n</span> 的内点。若存在常数 <span class="tex-math">A_1,\ldots,A_n</span>，使 <span class="tex-math tex-display">f(x+h)-f(x)=\sum_{i=1}^nA_i h_i+o(\|h\|)\qquad(h\to0),</span> 则称 <span class="tex-math">f</span> 在 <span class="tex-math">x</span> 可微。这里 <span class="tex-math">\|h\|=(\sum h_i^2)^{1/2}</span>，余项除以 <span class="tex-math">\|h\|</span> 的极限为零。取 <span class="tex-math">h=t e_i</span> 即知 <span class="tex-math">A_i=\partial_i f(x)</span>；线性映射 <span class="tex-math">h\mapsto\sum_i A_i h_i</span> 为该点的全微分。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>叙述二元函数 <span class="tex-math">f(x,y)</span> 在 <span class="tex-math">(x_0,y_0)</span> 沿方向 <span class="tex-math">e=(u_0,v_0)</span> 的方向导数的定义。</p>
<p><strong>【解答】</strong> 取方向 <span class="tex-math">e</span> 的单位向量 <span class="tex-math">\boldsymbol s=e/\lVert e\rVert</span>（<span class="tex-math">e\ne0</span>），基点 <span class="tex-math">P=(x_0,y_0)</span>。按双侧定义，若极限 <span class="tex-math tex-display">D_{\boldsymbol s}f(P)=\lim_{t\to0}\frac{f(P+t\boldsymbol s)-f(P)}{t}</span> 存在，则称为 <span class="tex-math">f</span> 沿该方向的方向导数。采用沿射线的单侧定义时同式取 <span class="tex-math">t\downarrow0</span>；双侧极限存在当且仅当正、反两方向的单侧导数存在且互为相反数。若 <span class="tex-math">e</span> 已是单位向量，则 <span class="tex-math">\boldsymbol s=e</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（15分）下面的函数在原点的连续性如何？偏导数是否存在？是否可微？（要说明理由） <span class="tex-math tex-display">f(x,y)=\begin{cases}(x^2+y^2)\sin\dfrac{1}{\sqrt{x^2+y^2}},&amp;(x,y)\ne(0,0),\\0,&amp;(x,y)=(0,0).
\end{cases}</span></p>
<p><strong>【解答】</strong> <strong>连续性.</strong> 记 <span class="tex-math">r=\sqrt{x^2+y^2}</span>。当 <span class="tex-math">r&gt;0</span> 时，<span class="tex-math">|f(x,y)|=r^2|\sin(1/r)|\le r^2\to0=f(0,0)</span>，故原点连续。</p>
<p><strong>偏导数.</strong> 由定义， <span class="tex-math tex-display">f_x(0,0)=\lim_{h\to0}h\sin(1/|h|)=0,</span> 因为差商的绝对值不超过 <span class="tex-math">|h|</span>。同理 <span class="tex-math">f_y(0,0)=0</span>，两个偏导数均存在。</p>
<p><strong>可微性.</strong> 两个偏导数均为零。对 <span class="tex-math">r=\sqrt{h^2+k^2}&gt;0</span>， <span class="tex-math tex-display">\frac{|f(h,k)-f(0,0)-0h-0k|}{r}
 =r|\sin(1/r)|\le r\to0.</span> 故 <span class="tex-math">f</span> 在原点可微，且 <span class="tex-math">\mathrm df(0,0)=0</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（15分）求函数 <span class="tex-math">f(x,y)=(1+e^y)\cos x-ye^y</span> 的极值点。</p>
<p><strong>【解答】</strong> 有 <span class="tex-math tex-display">f_x=-(1+e^y)\sin x,\qquad f_y=e^y(\cos x-1-y).</span> 驻点只能为 <span class="tex-math">P_k=(2k\pi,0)</span> 或 <span class="tex-math">Q_k=((2k+1)\pi,-2)</span>，<span class="tex-math">k\in\mathbb Z</span>。又 <span class="tex-math tex-display">f_{xx}=-(1+e^y)\cos x,\quad f_{xy}=-e^y\sin x,\quad
 f_{yy}=e^y(\cos x-2-y).</span> 在 <span class="tex-math">P_k</span>，Hessian为 <span class="tex-math">\operatorname{diag}(-2,-1)</span>，负定，故均为严格局部极大值点，值为 <span class="tex-math">2</span>。在 <span class="tex-math">Q_k</span>，Hessian为 <span class="tex-math">\operatorname{diag}(1+e^{-2},-e^{-2})</span>，行列式小于零，故均为鞍点。函数处处光滑，极值点必为驻点，因此没有极小值点。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15分）求函数 <span class="tex-math">\displaystyle f(x,y)=\frac{x}{a}+\frac{y}{b}</span> 在条件 <span class="tex-math">x^2+y^2=1</span> 之下的条件极值。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\boldsymbol c=(1/a,1/b)</span>，其长度 <span class="tex-math">M=\sqrt{a^2+b^2}/|ab|</span>。单位圆上将 <span class="tex-math">\boldsymbol c/M</span> 作为角参数零方向，目标函数即 <span class="tex-math">M\cos t</span>，所以极大值 <span class="tex-math">M</span> 在 <span class="tex-math">\boldsymbol c/M</span> 取得，极小值 <span class="tex-math">-M</span> 在其对径点取得，且无其他极值点。题给分式要求 <span class="tex-math">a,b\ne0</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（20分）求常数 <span class="tex-math">c</span> 使得变换 <span class="tex-math">\begin{cases}u=2x+y,\\v=x+cy\end{cases}</span> 将方程 <span class="tex-math tex-display">2\frac{\partial^2z}{\partial x^2}-5\frac{\partial^2z}{\partial x\partial y}+2\frac{\partial^2z}{\partial y^2}=0</span> 简化为 <span class="tex-math">\displaystyle\frac{\partial^2z}{\partial u\partial v}=0</span>，其中二阶偏导数都连续。</p>
<p><strong>【解答】</strong> 写 <span class="tex-math">z(x,y)=Z(u,v)</span>。链式法则给出 <span class="tex-math tex-display">\begin{aligned}
z_{xx}&amp;=4Z_{uu}+4Z_{uv}+Z_{vv},\\
z_{xy}&amp;=2Z_{uu}+(2c+1)Z_{uv}+cZ_{vv},\\
z_{yy}&amp;=Z_{uu}+2cZ_{uv}+c^2Z_{vv}.
\end{aligned}</span> 因此原方程化为 <span class="tex-math tex-display">(3-6c)Z_{uv}+(2c-1)(c-2)Z_{vv}=0.</span> 必须使后一个系数为零且前一个非零。候选 <span class="tex-math">c=1/2</span> 使变换Jacobian <span class="tex-math">2c-1=0</span>，不可取；<span class="tex-math">c=2</span> 时Jacobian为 <span class="tex-math">3</span>，方程为 <span class="tex-math">-9Z_{uv}=0</span>。故唯一答案是 <span class="tex-math">c=2</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（15分）求在 <span class="tex-math">\mathbb{R}^2</span> 上满足方程组 <span class="tex-math">\displaystyle\begin{cases}\dfrac{\partial f}{\partial x}=af,\\[4pt]\dfrac{\partial f}{\partial y}=bf\end{cases}</span> 的二元可微函数 <span class="tex-math">f(x,y)</span>，其中 <span class="tex-math">a,b</span> 是常数。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">g(x,y)=e^{-ax-by}f(x,y)</span>，由方程得 <span class="tex-math">g_x=g_y=0</span>。沿坐标线用一元中值定理，可知 <span class="tex-math">g</span> 在全平面恒为常数。因此全部解是 <span class="tex-math">f=Ce^{ax+by}</span>。直接求偏导验证任意 <span class="tex-math">C</span> 均可。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">z=z(x,y)</span> 是由方程 <span class="tex-math">ax+by+cz=\varphi(x^2+y^2+z^2)</span> 所确定的隐函数，其中 <span class="tex-math">\varphi</span> 是一个可微的一元函数，<span class="tex-math">a,b,c</span> 是常数。求证： <span class="tex-math tex-display">(cy-bz)\frac{\partial z}{\partial x}+(az-cx)\frac{\partial z}{\partial y}=bx-ay.</span></p>
<p><strong>【解答】</strong> 在隐函数可微的点，记 <span class="tex-math">\Phi=\varphi'(x^2+y^2+z^2)</span>、<span class="tex-math">D=c-2z\Phi</span>。对原方程求导得 <span class="tex-math tex-display">Dz_x=2x\Phi-a,\qquad Dz_y=2y\Phi-b.</span> 若 <span class="tex-math">D\ne0</span>，则 <span class="tex-math tex-display">\begin{aligned}
D[(cy-bz)z_x+(az-cx)z_y]
&amp;=(cy-bz)(2x\Phi-a)+(az-cx)(2y\Phi-b)\\
&amp;=(c-2z\Phi)(bx-ay)=D(bx-ay).
\end{aligned}</span> 约去 <span class="tex-math">D</span> 即得结论。若 <span class="tex-math">D=0</span>，前两式给出 <span class="tex-math">a=2x\Phi,\ b=2y\Phi</span>，而 <span class="tex-math">c=2z\Phi</span>。于是 <span class="tex-math">cy-bz=az-cx=bx-ay=0</span>，所证等式仍成立。</p>
</dd>
</dl>
</div>
