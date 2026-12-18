---
title: "2019 年春季学期数学分析 A2 期中试卷及参考解答"
---

# 2019 年春季学期数学分析 A2 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2019-spring-midterm) / [答案](/math/mathematical-analysis-a2/2019-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2019-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2019-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2019-spring-midterm/2019-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2019-spring-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（每小题 10 分）计算题（给出必要的计算步骤）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求曲面 <span class="tex-math">\mathbf r=(u\cos v,u\sin v,v)</span> 在点 <span class="tex-math">\left(\sqrt2,\sqrt2,\dfrac\pi4\right)</span> 处的切平面和法线方程。</p>
<p><strong>【解答】</strong> 给定点对应 <span class="tex-math">u=2,v=\pi/4</span>。在该处 <span class="tex-math tex-display">\mathbf r_u=(\sqrt2/2,\sqrt2/2,0),\qquad
\mathbf r_v=(-\sqrt2,\sqrt2,1),</span> 故非零法向量 <span class="tex-math">\mathbf n=\mathbf r_u\times\mathbf r_v=(\sqrt2/2,-\sqrt2/2,2)</span>。切平面为 <span class="tex-math tex-display">\boxed{\sqrt2(x-y)+4z-\pi=0}.</span> 法线为 <span class="tex-math">\displaystyle (x,y,z)=(\sqrt2,\sqrt2,\pi/4)+t(\sqrt2/2,-\sqrt2/2,2)</span>，<span class="tex-math">t\in\mathbb R</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>计算映射 <span class="tex-math">\mathbf f=(\cos(x^2+y^2),\sin(xy))^T</span> 在点 <span class="tex-math">(1,1)</span> 处的 Jacobi 矩阵。</p>
<p><strong>【解答】</strong> 对两个分量逐个求偏导： <span class="tex-math tex-display">J\mathbf f(x,y)=\begin{pmatrix}
-2x\sin(x^2+y^2)&amp;-2y\sin(x^2+y^2)\\
y\cos(xy)&amp;x\cos(xy)
\end{pmatrix}.</span> 故 <span class="tex-math">\displaystyle J\mathbf f(1,1)=
\begin{pmatrix}-2\sin2&amp;-2\sin2\\\cos1&amp;\cos1\end{pmatrix}</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>将函数 <span class="tex-math">f(x,y)=e^{x^2+y^2}\sin(x^2+y^2)</span> 在点 <span class="tex-math">(1,1)</span> 处泰勒展开到二次项。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">h=x-1,k=y-1</span>，<span class="tex-math">r=\sqrt{h^2+k^2}</span>，<span class="tex-math">\rho=2(h+k)+h^2+k^2</span>，并设 <span class="tex-math">g(s)=e^s\sin s</span>。则 <span class="tex-math tex-display">g'(2)=e^2(\sin2+\cos2),\qquad g''(2)=2e^2\cos2.</span> 因 <span class="tex-math">\rho=O(r)</span>，<span class="tex-math">\rho^2=4(h+k)^2+O(r^3)</span>，一元 Taylor 公式给出 <span class="tex-math tex-display">\begin{aligned}
f(x,y)={}&amp;e^2\sin2+2e^2(\sin2+\cos2)(h+k)\\
&amp;+e^2(\sin2+\cos2)(h^2+k^2)
+4e^2\cos2\,(h+k)^2+o(h^2+k^2).
\end{aligned}</span></p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（12 分） 设函数 <span class="tex-math">y=y(x)</span> 是由方程 <span class="tex-math">F(x,y)=0</span> 所确定的隐函数。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>计算 <span class="tex-math">\dfrac{\mathrm d^2y}{\mathrm dx^2}</span>。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">F</span> 二阶连续可微且 <span class="tex-math">F_y\ne0</span>。从 <span class="tex-math">F_x+F_y y'=0</span> 得 <span class="tex-math">y'=-F_x/F_y</span>，再求导得 <span class="tex-math">F_{xx}+2F_{xy}y'+F_{yy}(y')^2+F_y y''=0</span>，故 <span class="tex-math tex-display">y''=-\frac{F_{xx}F_y^2-2F_{xy}F_xF_y+F_{yy}F_x^2}{F_y^3}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求出曲线 <span class="tex-math">F(x,y)=0</span> 是直线的充要条件（需说明理由）。</p>
<p><strong>【解答】</strong> 沿所选分支 <span class="tex-math">F_{xx}F_y^2-2F_{xy}F_xF_y+F_{yy}F_x^2\equiv0</span> 即为所求充要条件：它等价于 <span class="tex-math">y''\equiv0</span>，在连通区间上又等价于 <span class="tex-math">y(x)=mx+b</span>，常值分支也包括在内。</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（18 分） 设 <span class="tex-math">\alpha</span> 是实数， <span class="tex-math tex-display">f(x,y)=\begin{cases}\dfrac{|xy|^\alpha}{x^2+y^2}, &amp; (x,y)\ne(0,0),\\[2mm] 0, &amp; (x,y)=(0,0),\end{cases}</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：当且仅当 <span class="tex-math">\alpha&gt;1</span> 时，<span class="tex-math">f(x,y)</span> 在 <span class="tex-math">(0,0)</span> 处连续。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">r=\sqrt{x^2+y^2}</span>。当 <span class="tex-math">\alpha&gt;0</span> 时，由 <span class="tex-math">|xy|\le r^2/2</span> 得 <span class="tex-math">|f|\le2^{-\alpha}r^{2\alpha-2}</span>，故 <span class="tex-math">\alpha&gt;1</span> 时 <span class="tex-math">f</span> 在原点连续。沿 <span class="tex-math">x=y=t\ne0</span>，<span class="tex-math">f(t,t)=|t|^{2\alpha-2}/2</span>，当 <span class="tex-math">\alpha\le1</span> 时它不趋于 <span class="tex-math">0</span>，故不可能连续。（<span class="tex-math">\alpha\le0</span> 时轴上的零幂或负幂不能一律按通常规则定义；上述对角线检验表明，任意补定义这些轴值也不可能使它在原点连续。）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>问当且仅当 <span class="tex-math">\alpha</span> 取何值时，<span class="tex-math">f(x,y)</span> 在 <span class="tex-math">(0,0)</span> 处可微（需说明理由）？</p>
<p><strong>【解答】</strong> 可微必先连续，故只需考虑 <span class="tex-math">\alpha&gt;1</span>。此时坐标轴上 <span class="tex-math">f=0</span>，原点两偏导均为零。由 <span class="tex-math">|f|\le2^{-\alpha}r^{2\alpha-2}</span>，当 <span class="tex-math">\alpha&gt;3/2</span> 时 <span class="tex-math">f=o(r)</span>，可微。当 <span class="tex-math">1&lt;\alpha\le3/2</span> 时，<span class="tex-math">f(t,t)/(\sqrt2|t|)=|t|^{2\alpha-3}/(2\sqrt2)</span> 不趋于零，故不可微。所以当且仅当 <span class="tex-math">\alpha&gt;3/2</span> 时 <span class="tex-math">f</span> 在 <span class="tex-math">(0,0)</span> 处可微。</p>
</dd>
</dl>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（10 分）设函数 <span class="tex-math">u=u(x,y,z)</span> 是由方程 <span class="tex-math tex-display">\frac{x^2}{a^2+u}+\frac{y^2}{b^2+u}+\frac{z^2}{c^2+u}=1</span> 所确定的隐函数，其中 <span class="tex-math">a,b,c</span> 是实常数。证明：<span class="tex-math">|\operatorname{grad}u|^2=2\mathbf r\cdot\operatorname{grad}u</span>，其中 <span class="tex-math">\operatorname{grad}u=\left(\dfrac{\partial u}{\partial x},\dfrac{\partial u}{\partial y},\dfrac{\partial u}{\partial z}\right)</span>，<span class="tex-math">\mathbf r=(x,y,z)</span>。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math tex-display">S=\frac{x^2}{(a^2+u)^2}+\frac{y^2}{(b^2+u)^2}+\frac{z^2}{(c^2+u)^2}.</span> 在题设方程有意义的点，三个分母非零，且 <span class="tex-math">(x,y,z)\ne0</span>（否则左边为零），故 <span class="tex-math">S&gt;0</span>。方程左边减 <span class="tex-math">1</span> 对 <span class="tex-math">u</span> 的偏导为 <span class="tex-math">-S\ne0</span>，可应用隐函数定理。逐项求导得 <span class="tex-math tex-display">\nabla u=\frac2S\left(\frac{x}{a^2+u},\frac{y}{b^2+u},\frac{z}{c^2+u}\right).</span> 因此 <span class="tex-math tex-display">|\nabla u|^2=\frac4S,\qquad
\mathbf r\cdot\nabla u
=\frac2S\left(\frac{x^2}{a^2+u}+\frac{y^2}{b^2+u}+\frac{z^2}{c^2+u}\right)=\frac2S.</span> 从而 <span class="tex-math">|\nabla u|^2=2\mathbf r\cdot\nabla u</span>。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（10 分）在区间 <span class="tex-math">[0,1]</span> 内用线性函数 <span class="tex-math">ax+b</span> 近似代替函数 <span class="tex-math">x^2</span>，使得平方误差 <span class="tex-math">\displaystyle\int_0^1|x^2-(ax+b)|^2\,\mathrm{d}x</span> 最小，试确定函数 <span class="tex-math">ax+b</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">E(a,b)=\int_0^1(x^2-ax-b)^2\,\,\mathrm{d}x</span>。对任意非零 <span class="tex-math">(s,t)</span>，<span class="tex-math">\int_0^1(sx+t)^2\,\,\mathrm{d}x&gt;0</span>，故 <span class="tex-math">E</span> 为严格凸二次函数，其驻点必为唯一全局最小点。求偏导得到 <span class="tex-math tex-display">\frac a3+\frac b2=\frac14,\qquad \frac a2+b=\frac13.</span> 联立解得 <span class="tex-math">a=1,b=-1/6</span>，故所求函数是 <span class="tex-math">\boxed{x-\frac16}</span>。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（10 分）设光滑封闭曲面 <span class="tex-math">S</span> 的方程为 <span class="tex-math">F(x,y,z)=0</span>，证明：<span class="tex-math">S</span> 上任何两个相距最远点处的切平面互相平行，且垂直于这两点的连线。</p>
<p><strong>【解答】</strong> 光滑封闭曲面 <span class="tex-math">S</span> 是紧致无边曲面，故距离平方在 <span class="tex-math">S\times S</span> 上取得最大值。设最远点为 <span class="tex-math">p,q</span>，则 <span class="tex-math">p\ne q</span>。 在 <span class="tex-math">p</span> 附近，光滑曲面可用一个局部正则方程 <span class="tex-math">G=0</span> 表示，<span class="tex-math">\nabla G(p)\ne0</span>；即使原写出的 <span class="tex-math">F</span> 梯度退化，也可选取这样的 <span class="tex-math">G</span>。固定 <span class="tex-math">q</span>，在 <span class="tex-math">G=0</span> 上对 <span class="tex-math">|x-q|^2</span> 应用 Lagrange 乘数法，得到 <span class="tex-math tex-display">2(p-q)=\lambda\nabla G(p).</span> 所以 <span class="tex-math">p-q</span> 是 <span class="tex-math">S</span> 在 <span class="tex-math">p</span> 处的法向量。同理在 <span class="tex-math">q</span> 附近取局部正则方程 <span class="tex-math">H=0</span>，得到 <span class="tex-math">2(q-p)=\mu\nabla H(q)</span>。两处法向量均平行于连线 <span class="tex-math">pq</span>，因此两切平面互相平行，且都垂直于该连线。</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">D</span> 是 <span class="tex-math">n</span> 维欧氏空间 <span class="tex-math">\mathbf R^n</span> 中的有界闭集，映射 <span class="tex-math">\mathbf f:D\to D</span>，且映射 <span class="tex-math">\mathbf f</span> 满足：对任意 <span class="tex-math">\mathbf x,\mathbf y\in D</span>，有 <span class="tex-math">\|\mathbf f(\mathbf x)-\mathbf f(\mathbf y)\|=\|\mathbf x-\mathbf y\|</span>。证明：<span class="tex-math">\mathbf f(D)=D</span>。</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">D=\varnothing</span>，结论显然。否则等距条件保证 <span class="tex-math">\mathbf f</span> 连续，故 <span class="tex-math">\mathbf f(D)</span> 是非空紧集。若存在 <span class="tex-math">p\in D\setminus\mathbf f(D)</span>，则 <span class="tex-math tex-display">\delta=\operatorname{dist}(p,\mathbf f(D))&gt;0.</span> 令 <span class="tex-math">x_k=\mathbf f^k(p)\in D</span>。对 <span class="tex-math">m&gt;n\ge0</span>，由迭代保持距离， <span class="tex-math tex-display">\|x_m-x_n\|=\|\mathbf f^{m-n}(p)-p\|\ge\delta,</span> 因为 <span class="tex-math">\mathbf f^{m-n}(p)\in\mathbf f(D)</span>。但紧集中的点列有收敛子列，该子列应为 Cauchy 列，与任意两项距离至少为 <span class="tex-math">\delta</span> 矛盾。故 <span class="tex-math">\mathbf f(D)=D</span>。</p>
</dd>
</dl>
</div>
