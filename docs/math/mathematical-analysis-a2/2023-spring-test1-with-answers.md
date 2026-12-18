---
title: "2023 年春季学期数学分析 A2 第一次单元测试试卷及参考解答"
---

# 2023 年春季学期数学分析 A2 第一次单元测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2023-spring-test1) / [答案](/math/mathematical-analysis-a2/2023-spring-test1-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2023-spring-test1-with-answers.pdf) · [⬇️ 下载 PDF（79 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2023-spring-test1-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2023-spring-test1/2023-spring-test1.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2023-spring-test1.pdf)

</div>

## 一、（20 分）

<div class="exam-body" v-pre>
<p>研究函数 <span class="tex-math tex-display">f(x,y)=\begin{cases}xy\sin\dfrac1{\sqrt{x^2+y^2}},&amp;(x,y)\ne(0,0),\\[2mm]0,&amp;(x,y)=(0,0)\end{cases}</span> 在 <span class="tex-math">(0,0)</span> 处的连续性，一阶偏导数的存在性和连续性，函数的可微性。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">r=\sqrt{x^2+y^2}</span>。</p>
<p><strong>连续性</strong>：<span class="tex-math">|f(x,y)|\le|xy|\le r^2/2\to0=f(0,0)</span>，所以 <span class="tex-math">f</span> 在原点连续。</p>
<p><strong>偏导数存在性</strong>：因 <span class="tex-math">f(h,0)=f(0,h)=0</span>，有 <span class="tex-math">f_x(0,0)=f_y(0,0)=0</span>。在 <span class="tex-math">r&gt;0</span> 时， <span class="tex-math tex-display">f_x=y\sin\frac1r-\frac{x^2y}{r^3}\cos\frac1r,\qquad
f_y=x\sin\frac1r-\frac{xy^2}{r^3}\cos\frac1r.</span> 故两个一阶偏导数在每一点均存在。</p>
<p><strong>偏导数连续性</strong>：取 <span class="tex-math">x=y=t_n=\dfrac1{2\sqrt2\pi n}</span>，则 <span class="tex-math">r_n=\dfrac1{2\pi n}</span>，<span class="tex-math">\sin\dfrac1{r_n}=0</span>，<span class="tex-math">\cos\dfrac1{r_n}=1</span>，代入得 <span class="tex-math tex-display">f_x(t_n,t_n)=f_y(t_n,t_n)=-\frac{t_n^3}{r_n^3}=-\frac1{2\sqrt2}\not\to0,</span> 故两个偏导数在原点均不连续（在原点外显然连续）。</p>
<p><strong>可微性</strong>：原点两个偏导均为零。对 <span class="tex-math">(h,k)\ne(0,0)</span>， <span class="tex-math tex-display">\frac{|f(h,k)-f(0,0)|}{\sqrt{h^2+k^2}}
\le\frac{|hk|}{\sqrt{h^2+k^2}}
\le\frac12\sqrt{h^2+k^2}\longrightarrow0.</span> 故 <span class="tex-math">f</span> 在原点可微，<span class="tex-math">\,\mathrm{d}f(0,0)=0</span>；原点外 <span class="tex-math">f</span> 光滑，亦可微。</p>
</div>

## 二、（20 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">u=f(x,y,z)</span> 有连续的二阶偏导数，又函数 <span class="tex-math">y=y(x),\ z=z(x)</span> 由下列二方程确定：<span class="tex-math">e^{xy}-xy=2</span>，<span class="tex-math">e^x=\displaystyle\int_0^{x-z}\frac{\sin t}{t}\,\mathrm{d}t</span>，求 <span class="tex-math">\dfrac{\,\mathrm{d}u}{\,\mathrm{d}x}</span> 和 <span class="tex-math">\dfrac{\,\mathrm{d}^2u}{\,\mathrm{d}x^2}</span>。</p>
<p><strong>【解答】</strong> 把 <span class="tex-math">\sin t/t</span> 在 <span class="tex-math">t=0</span> 处连续补为 <span class="tex-math">1</span>。</p>
<p><strong>一阶导数</strong>：令 <span class="tex-math">w=xy</span>。由 <span class="tex-math">e^w-w=2</span> 可知 <span class="tex-math">w\ne0</span>，故 <span class="tex-math">x\ne0</span> 且 <span class="tex-math">e^w-1\ne0</span>。求导得 <span class="tex-math tex-display">(e^w-1)(y+xy')=0,\qquad y'=-\frac yx.</span> 令 <span class="tex-math">q=x-z</span>。第二个方程保证 <span class="tex-math">q\ne0</span>，求导得 <span class="tex-math tex-display">e^x=\frac{\sin q}{q}(1-z').</span> 左端非零，所以 <span class="tex-math">\sin q\ne0</span>。记 <span class="tex-math tex-display">A=z'=1-e^x\frac q{\sin q}.</span> 于是 <span class="tex-math tex-display">\boxed{\frac{\,\mathrm{d}u}{\,\mathrm{d}x}=f_x-\frac yx f_y+Af_z},</span> 偏导均在 <span class="tex-math">(x,y(x),z(x))</span> 处取值。</p>
<p><strong>二阶导数</strong>：由 <span class="tex-math">y'=-y/x</span> 得 <span class="tex-math">y''=\dfrac{2y}{x^2}</span>。由 <span class="tex-math">q'=1-z'=e^xq/\sin q</span>，有 <span class="tex-math tex-display">B:=z''=-q''=-e^x\frac q{\sin q}
-e^{2x}\frac{q(\sin q-q\cos q)}{\sin^3q}.</span> 两次使用链式法则，并用 <span class="tex-math">f\in C^2</span> 合并混合偏导， <span class="tex-math tex-display">\boxed{\begin{aligned}
\frac{\,\mathrm{d}^2u}{\,\mathrm{d}x^2}={}&amp;f_{xx}-\frac{2y}{x}f_{xy}+2Af_{xz}
+\frac{y^2}{x^2}f_{yy}-\frac{2yA}{x}f_{yz}+A^2f_{zz}\\
&amp;+\frac{2y}{x^2}f_y+Bf_z,
\end{aligned}}</span> 所有偏导仍在 <span class="tex-math">(x,y(x),z(x))</span> 处计算。</p>
</div>

## 三、（20 分）

<div class="exam-body" v-pre>
<p>设二元函数 <span class="tex-math">f(x,y)</span> 在点 <span class="tex-math">(0,0)</span> 的某个邻域内有二阶连续偏导数，且 <span class="tex-math tex-display">\lim_{(x,y)\to(0,0)}\frac{f(x,y)-xy}{(x^2+y^2)^2}=1,</span> 求 <span class="tex-math">f(0,0)</span> 及 <span class="tex-math">f(x,y)</span> 在点 <span class="tex-math">(0,0)</span> 处的一阶和二阶偏导数的值。</p>
<p><strong>【解答】</strong> 题设给出 <span class="tex-math tex-display">f(x,y)=xy+(x^2+y^2)^2(1+o(1)).</span> <strong>函数值</strong>：<span class="tex-math">f(x,y)\to0</span>，由 <span class="tex-math">f</span> 在原点连续，<span class="tex-math">\boxed{f(0,0)=0}</span>。</p>
<p><strong>一阶偏导</strong>：沿两坐标轴，<span class="tex-math">f(h,0)=h^4+o(h^4)</span>，<span class="tex-math">f(0,h)=h^4+o(h^4)</span>。又 <span class="tex-math">f(0,0)=0</span>，故 <span class="tex-math tex-display">\boxed{f_x(0,0)=f_y(0,0)=0}.</span> <strong>二阶偏导</strong>：由已求的函数值及一阶偏导，二阶 Taylor 公式为 <span class="tex-math tex-display">f(x,y)=\tfrac12 f_{xx}(0,0)x^2+f_{xy}(0,0)xy+
\tfrac12f_{yy}(0,0)y^2+o(x^2+y^2).</span> 题设也给出 <span class="tex-math">f(x,y)=xy+o(x^2+y^2)</span>。由二次 Taylor 多项式的唯一性， <span class="tex-math tex-display">\boxed{f_{xx}(0,0)=f_{yy}(0,0)=0,\qquad
f_{xy}(0,0)=f_{yx}(0,0)=1}.</span> 最后一个相等由二阶偏导连续保证。</p>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p>证明曲面 <span class="tex-math">z+\sqrt{x^2+y^2+z^2}=x^3f\left(\dfrac yx\right)</span>（<span class="tex-math">f</span> 可微）上任意点处的切平面在 <span class="tex-math">oz</span> 轴上的截距与切点到坐标原点的距离之比为常数，并求此常数。</p>
<p><strong>【解答】</strong> 设切点为 <span class="tex-math">P=(x,y,z)</span>，<span class="tex-math">r=\sqrt{x^2+y^2+z^2}</span>。因 <span class="tex-math">x\ne0</span>，有 <span class="tex-math">r&gt;|z|</span>，所以 <span class="tex-math">x^3f(y/x)=r+z&gt;0</span>。令 <span class="tex-math">H=z+r-x^3f(y/x)</span>，则 <span class="tex-math tex-display">H_z=\frac{r+z}{r}&gt;0,\qquad
xH_x+yH_y=\frac{x^2+y^2}{r}-3x^3f\left(\frac yx\right)
=\frac{r^2-z^2}{r}-3(r+z).</span> 切平面 <span class="tex-math">H_x(X-x)+H_y(Y-y)+H_z(Z-z)=0</span> 与 <span class="tex-math">Oz</span> 轴的交点满足 <span class="tex-math tex-display">Z=z+\frac{xH_x+yH_y}{H_z}
=z+(r-z)-3r=-2r.</span> 故（有向）截距与距离之比为常数 <span class="tex-math">\boxed{-2}</span>；若取截距的长度，其比为 <span class="tex-math">2</span>。</p>
</div>

## 五、（10 分）

<div class="exam-body" v-pre>
<p>已知曲面 <span class="tex-math">4x^2+4y^2-z^2=1</span> 与平面 <span class="tex-math">x+y-z=0</span> 的交线在 Oxy 平面上的投影为一椭圆，求此椭圆的面积。</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">z=x+y</span> 消去 <span class="tex-math">z</span>，投影方程为 <span class="tex-math tex-display">3x^2-2xy+3y^2=1.</span> 其二次型矩阵 <span class="tex-math">\begin{pmatrix}3&amp;-1\\-1&amp;3\end{pmatrix}</span> 的特征值为 <span class="tex-math">2,4</span>。正交变换不改变面积，在新坐标下椭圆为 <span class="tex-math">2X^2+4Y^2=1</span>，半轴为 <span class="tex-math">1/\sqrt2,\ 1/2</span>，故 <span class="tex-math tex-display">\boxed{S=\frac{\pi}{2\sqrt2}}.</span></p>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p>设可微函数 <span class="tex-math">F(x,y)</span> 可写成 <span class="tex-math">F(x,y)=f(x)+g(y)</span>，又令 <span class="tex-math">x=r\cos\theta,\ y=r\sin\theta</span> 时，有 <span class="tex-math">F(r\cos\theta,r\sin\theta)=S(r)</span>，试求 <span class="tex-math">F(x,y)</span> 的表达式。</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">F(x,0)=f(x)+g(0)</span>、<span class="tex-math">F(0,y)=f(0)+g(y)</span> 可知 <span class="tex-math">f,g</span> 可微。固定 <span class="tex-math">r&gt;0</span>，对 <span class="tex-math">\theta</span> 求导，得 <span class="tex-math tex-display">-yf'(x)+xg'(y)=0</span> 对所有 <span class="tex-math">(x,y)\ne(0,0)</span> 成立。取 <span class="tex-math">y=1</span>，得 <span class="tex-math">f'(x)=cx</span>，<span class="tex-math">c=g'(1)</span>；取 <span class="tex-math">x=1</span>，并用 <span class="tex-math">f'(1)=c</span>，得 <span class="tex-math">g'(y)=cy</span>。因此 <span class="tex-math tex-display">F(x,y)=\frac c2(x^2+y^2)+C.</span> 反之此形式显然满足可分离及径向条件，故全部解为 <span class="tex-math">\boxed{F(x,y)=A(x^2+y^2)+B}</span>（<span class="tex-math">A,B</span> 为常数）。</p>
</div>

## 七、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">B=\{(x_1,x_2)\in\mathbb R^2:x_1^2+x_2^2&lt;1\}</span> 是 <span class="tex-math">\mathbb R^2</span> 中的单位开球，函数 <span class="tex-math">u,v</span> 在 <span class="tex-math">\overline B</span> 上连续，在 <span class="tex-math">B</span> 内二阶连续可导，满足 <span class="tex-math tex-display">\begin{cases}-\Delta u(x)-(1-u^2(x)-v^2(x))u(x)=0,&amp;x\in B,\\-\Delta v(x)-(1-u^2(x)-v^2(x))v(x)=0,&amp;x\in B,\\u(x)=v(x)=0,&amp;x\in\partial B.\end{cases}</span> 其中 <span class="tex-math">x=(x_1,x_2)</span>，<span class="tex-math">\Delta u(x)=\dfrac{\partial^2u(x)}{\partial x_1^2}+\dfrac{\partial^2u(x)}{\partial x_2^2}</span>。</p>
<p>证明：<span class="tex-math">u^2(x)+v^2(x)\le1\ (\forall x\in\overline B)</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">q=u^2+v^2\in C(\overline B)\cap C^2(B)</span>。它在边界为零，并在紧集 <span class="tex-math">\overline B</span> 上取得最大值。若最大值大于 <span class="tex-math">1</span>，则在某内点 <span class="tex-math">p</span> 取得，故 <span class="tex-math">\Delta q(p)\le0</span>。但方程给出 <span class="tex-math tex-display">\Delta u=(q-1)u,\qquad \Delta v=(q-1)v,</span> 从而 <span class="tex-math tex-display">\Delta q=2q(q-1)+2|\nabla u|^2+2|\nabla v|^2.</span> 在 <span class="tex-math">p</span> 处右边严格为正，矛盾。因此 <span class="tex-math">\boxed{u^2+v^2\le1\text{ 于 }\overline B}</span>。</p>
</div>
