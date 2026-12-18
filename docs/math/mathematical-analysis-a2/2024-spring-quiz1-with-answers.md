---
title: "2024 年春季学期数学分析 A2 第一次小测试卷及参考解答"
---

# 2024 年春季学期数学分析 A2 第一次小测试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2024-spring-quiz1) / [答案](/math/mathematical-analysis-a2/2024-spring-quiz1-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2024-spring-quiz1-with-answers.pdf) · [⬇️ 下载 PDF（79 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2024-spring-quiz1-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2024-spring-quiz1/2024-spring-quiz1.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2024-spring-quiz1.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求函数 <span class="tex-math">f(x,y)=\ln(1+x+y)</span> 在 <span class="tex-math">(0,0)</span> 处的三阶带 Peano 余项的 Taylor 公式，并求极限 <span class="tex-math tex-display">\lim_{(x,y)\to(0,0)}\frac{\ln(1+x+y)+xy-x-y}{x^2+y^2}.</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\ln(1+x+y)=(x+y)-\frac12(x+y)^2+\frac13(x+y)^3+o\bigl((x^2+y^2)^{3/2}\bigr).</span> 当 <span class="tex-math">(x,y)\to(0,0)</span> 时，我们有： <span class="tex-math tex-display">\begin{aligned}
\lim_{(x,y)\to(0,0)}\frac{\ln(1+x+y)+xy-x-y}{x^2+y^2}
&amp;=\lim_{(x,y)\to(0,0)}\frac{-\frac12(x+y)^2+xy+o(x^2+y^2)}{x^2+y^2}\\
&amp;=\lim_{(x,y)\to(0,0)}\frac{-\frac12x^2-\frac12y^2+o(x^2+y^2)}{x^2+y^2}=-\frac12.
\end{aligned}</span> <strong>注：</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>Taylor 展开 10 分。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>写对一元函数展开 5 分，写错本题完全酌情给分。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>Peano 余项没写，展开阶数不对，第三次方有错，扣 3 分。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>用多元函数办法计算正确得满分，错误酌情给分。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设函数 <span class="tex-math">u(x,y)</span> 有连续的二阶偏导数，算子 <span class="tex-math">\boldsymbol A(u)=x\dfrac{\partial u}{\partial x}+y\dfrac{\partial u}{\partial y}</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\boldsymbol A(u-\boldsymbol A(u))</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用结论 (1)，以 <span class="tex-math">\xi=\dfrac yx,\ \eta=x-y</span> 为新的自变量改变如下方程式 <span class="tex-math tex-display">x^2\frac{\partial^2u}{\partial x^2}+2xy\frac{\partial^2u}{\partial x\partial y}+y^2\frac{\partial^2u}{\partial y^2}=0.</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) <span class="tex-math tex-display">\begin{aligned}
\boldsymbol A(u-\boldsymbol A(u))
&amp;=x\frac\partial{\partial x}\left(u-\left(x\frac{\partial u}{\partial x}+y\frac{\partial u}{\partial y}\right)\right)
+y\frac\partial{\partial y}\left(u-\left(x\frac{\partial u}{\partial x}+y\frac{\partial u}{\partial y}\right)\right)\\
&amp;=-\left(x^2\frac{\partial^2u}{\partial x^2}+2xy\frac{\partial^2u}{\partial x\partial y}+y^2\frac{\partial^2u}{\partial y^2}\right).
\end{aligned}</span></p>
<p>(2) 以下在 <span class="tex-math">x\ne0</span> 且 <span class="tex-math">x\ne y</span> 的局部可逆坐标区域内使用该换元。 <span class="tex-math tex-display">\frac{\partial u}{\partial x}=\frac{\partial u}{\partial\xi}\left(-\frac y{x^2}\right)+\frac{\partial u}{\partial\eta},\tag{1}</span> <span class="tex-math tex-display">\frac{\partial u}{\partial y}=\frac{\partial u}{\partial\xi}\cdot\frac1x-\frac{\partial u}{\partial\eta}.\tag{2}</span> (1)<span class="tex-math">\times x+</span>(2)<span class="tex-math">\times y</span> 可得 <span class="tex-math tex-display">x\frac{\partial u}{\partial x}+y\frac{\partial u}{\partial y}=(x-y)\frac{\partial u}{\partial\eta}=\eta\frac{\partial u}{\partial\eta},</span> 即 <span class="tex-math">\boldsymbol A(u)=\eta\dfrac{\partial u}{\partial\eta}</span>。于是 <span class="tex-math tex-display">\begin{aligned}
x^2\frac{\partial^2u}{\partial x^2}+2xy\frac{\partial^2u}{\partial x\partial y}+y^2\frac{\partial^2u}{\partial y^2}
&amp;=-\boldsymbol A(u-\boldsymbol A(u))\\
&amp;=-\eta\frac\partial{\partial\eta}\left(u-\eta\frac{\partial u}{\partial\eta}\right)
=\eta^2\frac{\partial^2u}{\partial\eta^2}.
\end{aligned}</span> 故方程改写为 <span class="tex-math">\eta^2\dfrac{\partial^2u}{\partial\eta^2}=0</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>已知函数 <span class="tex-math">z=z(x,y)</span> 由方程 <span class="tex-math">(x^2+y^2)z+\ln z+2(x+y+1)=0</span> 确定的隐函数，求 <span class="tex-math">z=z(x,y)</span> 的极值。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">(x^2+y^2)z+\ln z+2(x+y+1)=0.</span> 方程两边同时对 <span class="tex-math">x,y</span> 求偏导可以得到（3 分 <span class="tex-math">\times2</span>） <span class="tex-math tex-display">2xz+(x^2+y^2)\frac{\partial z}{\partial x}+\frac1z\frac{\partial z}{\partial x}+2=0,\tag{3}</span> <span class="tex-math tex-display">2yz+(x^2+y^2)\frac{\partial z}{\partial y}+\frac1z\frac{\partial z}{\partial y}+2=0.\tag{4}</span> 令 <span class="tex-math">\dfrac{\partial z}{\partial x}=\dfrac{\partial z}{\partial y}=0</span>，则得到驻点方程（2 分） <span class="tex-math tex-display">xz+1=0,\qquad yz+1=0.</span> 可解得 <span class="tex-math">y=x=-\dfrac1z</span>。将该表达式代入原方程可以解得 <span class="tex-math">x=-1,\ y=-1,\ z=1</span>。（2 分）</p>
<p>下面考虑 Hesse 矩阵的计算，对 (3) 两边对 <span class="tex-math">x,y</span> 求导（2 分 <span class="tex-math">\times2</span>）： <span class="tex-math tex-display">2z+2x z_x+2x z_x+(x^2+y^2)z_{xx}-\frac1{z^2}(z_x)^2+\frac1z z_{xx}=0,\tag{5}</span> <span class="tex-math tex-display">2xz_y+2yz_x+(x^2+y^2)z_{xy}-\frac1{z^2}z_xz_y+\frac1z z_{xy}=0.\tag{6}</span> 对 (4) 两边对 <span class="tex-math">y</span> 求导（2 分）： <span class="tex-math tex-display">2z+2yz_y+2yz_y+(x^2+y^2)z_{yy}-\frac1{z^2}(z_y)^2+\frac1z z_{yy}=0.\tag{7}</span> 将 <span class="tex-math">x=-1,y=-1,z=1</span> 代入可得（2 分） <span class="tex-math tex-display">H=\begin{pmatrix}-\frac23&amp;0\\0&amp;-\frac23\end{pmatrix}.</span> 因此 <span class="tex-math">z=1</span> 为极大值（在 <span class="tex-math">(-1,-1)</span> 处取得）。（2 分）</p>
<p><strong>注：</strong>基本上算对 <span class="tex-math">(-1,-1,1)</span> 这个题得分都在 12 分前后，剩下的二阶导数算对得 2 分，全部完整得满分。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>已知曲面 <span class="tex-math">\mathrm{e}^{2x-z}=f(\pi y-\sqrt2z)</span>，且 <span class="tex-math">f</span> 可微，证明该曲面为柱面。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">F(x,y,z)=\mathrm{e}^{2x-z}-f(\pi y-\sqrt2z)</span>，则 <span class="tex-math tex-display">F_x=2\mathrm{e}^{2x-z},\quad F_y=-\pi f'(\pi y-\sqrt2z),\quad F_z=-\mathrm{e}^{2x-z}+\sqrt2f'(\pi y-\sqrt2z).</span> 故曲面法向量为 <span class="tex-math tex-display">\boldsymbol n=\bigl(2\mathrm{e}^{2x-z},\,-\pi f'(\pi y-\sqrt2z),\,-\mathrm{e}^{2x-z}+\sqrt2f'(\pi y-\sqrt2z)\bigr).</span> 下证明该法向量与一常向量 <span class="tex-math">(a,b,c)</span> 垂直。故有 <span class="tex-math">2a=c,\ \pi b=\sqrt2c</span>。不妨令 <span class="tex-math">c=2</span>，则该常向量为 <span class="tex-math">\bigl(1,\frac{2\sqrt2}\pi,2\bigr)</span>，这样该曲面的每一点的法向量 <span class="tex-math">\boldsymbol n</span> 都与一定向量垂直，即为柱面。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设函数 <span class="tex-math">f(x,y)</span> 的两个偏导数 <span class="tex-math">f_x'(x,y),\ f_y'(x,y)</span> 在 <span class="tex-math">(x_0,y_0)</span> 的某个邻域内存在且有界，证明 <span class="tex-math">f(x,y)</span> 在点 <span class="tex-math">(x_0,y_0)</span> 处连续。</p>
<p><strong>【解答】</strong> 取 <span class="tex-math">|f_x'(x,y)|,\ |f_y'(x,y)|</span> 的共同上界为 <span class="tex-math">M</span>。考虑以下的估计 <span class="tex-math tex-display">\begin{aligned}
&amp;|f(x_0+\delta x,y_0+\delta y)-f(x_0,y_0)|\\
&amp;=|f(x_0+\delta x,y_0+\delta y)-f(x_0,y_0+\delta y)+f(x_0,y_0+\delta y)-f(x_0,y_0)|\\
&amp;\le|f(x_0+\delta x,y_0+\delta y)-f(x_0,y_0+\delta y)|+|f(x_0,y_0+\delta y)-f(x_0,y_0)|\\
&amp;=|f_x'(x_0+\theta_1\delta x,y_0+\delta y)||\delta x|+|f_y'(x_0,y_0+\theta_2\delta y)||\delta y|\\
&amp;\le M(|\delta x|+|\delta y|).
\end{aligned}</span> 令 <span class="tex-math">\delta x\to0,\ \delta y\to0</span> 即知连续性的成立。</p>
<p><strong>注：</strong>这个题直接利用连续性和可微性一般得分不高，直接使用拟微分中值定理也不行，由于需要可微的条件。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设二元函数 <span class="tex-math">f(x,y)=|x-y|\varphi(x,y)</span>，其中 <span class="tex-math">\varphi(x,y)</span> 在点 <span class="tex-math">(0,0)</span> 的一个邻域内连续，证明：<span class="tex-math">\varphi(x,y)</span> 在点 <span class="tex-math">(0,0)</span> 处可微的充分必要条件是 <span class="tex-math">\varphi(0,0)=0</span>。</p>
<p><strong>【解答】</strong> <strong>说明：</strong>按字面，原命题的两个方向都不成立：取 <span class="tex-math">\varphi\equiv1</span>，它在原点可微而值不为零；取 <span class="tex-math">\varphi(x,y)=|x|</span>，它在原点取零值而不可微。原参考解答所证的是：<span class="tex-math">f</span> 在原点可微当且仅当 <span class="tex-math">\varphi(0,0)=0</span>。其证明如下。</p>
<p>必要性：设函数 <span class="tex-math">f(x,y)</span> 可微，则 <span class="tex-math">f_x,f_y</span> 存在。 <span class="tex-math tex-display">f_x(0,0)=\lim_{x\to0}\frac{f(x,0)-f(0,0)}x=\lim_{x\to0}\frac{|x|\varphi(x,0)}x.</span> 该极限存在并且 <span class="tex-math">\varphi(x,y)</span> 在点 <span class="tex-math">(0,0)</span> 的一个邻域内连续，则只能要求 <span class="tex-math">\varphi(0,0)=0</span>。</p>
<p>充分性：<span class="tex-math">\varphi(0,0)=0</span>，则 <span class="tex-math">f_x(0,0)=0,\ f_y(0,0)=0</span>。 <span class="tex-math tex-display">\left|\frac{f(x,y)-f(0,0)-xf_x(0,0)-yf_y(0,0)}{\sqrt{x^2+y^2}}\right|
=\frac{|x-y||\varphi(x,y)|}{\sqrt{x^2+y^2}}\le2|\varphi(x,y)|.</span> 故 <span class="tex-math">\displaystyle\lim_{x\to0,y\to0}\frac{f(x,y)-f(0,0)-xf_x(0,0)-yf_y(0,0)}{\sqrt{x^2+y^2}}=0</span>，即可微。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设 <span class="tex-math">D=\{(x,y)\in\mathbb{R}^2:x^2+y^2&lt;1\}</span>，函数 <span class="tex-math">f(x,y)</span> 在 <span class="tex-math">D</span> 内连续，函数 <span class="tex-math">g(x,y)</span> 在 <span class="tex-math">D</span> 内连续有界，且满足条件：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>当 <span class="tex-math">x^2+y^2\to1</span> 时，<span class="tex-math">f(x,y)\to+\infty</span>；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在 <span class="tex-math">D</span> 内 <span class="tex-math">f(x,y)</span> 与 <span class="tex-math">g(x,y)</span> 有二阶偏导数，<span class="tex-math">\Delta f=\mathrm{e}^f,\ \Delta g\ge \mathrm{e}^g</span>。</p>
</dd>
</dl>
<p>证明：<span class="tex-math">f(x,y)\ge g(x,y)</span> 在 <span class="tex-math">D</span> 内处处成立。</p>
<p><strong>【解答】</strong> 定义 <span class="tex-math">F(x,y)=f(x,y)-g(x,y)</span>。当 <span class="tex-math">x^2+y^2\to1</span> 时，<span class="tex-math">f(x,y)\to+\infty</span>，则 <span class="tex-math">F(x,y)</span> 在 <span class="tex-math">D</span> 内必然存在极小值，设该点为 <span class="tex-math">(x_0,y_0)</span>。若待证明不成立，则 <span class="tex-math">F(x_0,y_0)&lt;0</span>。此时 <span class="tex-math tex-display">\Delta F|_{(x_0,y_0)}=\Delta f-\Delta g\le \bigl(\mathrm{e}^f-\mathrm{e}^g\bigr)\big|_{(x_0,y_0)}&lt;0.</span> 与极小值点矛盾。</p>
<p><strong>注：</strong>这是一个简略的过程，得分在 6 分以上一般是因为个别问题没有说明白，1–4 分为根据思路的同情分。</p>
</dd>
</dl>
</div>
