---
title: "2022 年春季学期数学分析 A2 第二次单元测试试卷及参考解答"
---

# 2022 年春季学期数学分析 A2 第二次单元测试试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2022-spring-test2) / [答案](/math/mathematical-analysis-a2/2022-spring-test2-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2022-spring-test2-with-answers.pdf) · [⬇️ 下载 PDF（88 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2022-spring-test2-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2022-spring-test2/2022-spring-test2.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2022-spring-test2.pdf)

</div>

## 一、改换累次积分的次序（每小题 10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_0^{2a}\,\mathrm{d}x\int_{\sqrt{2ax}}^{\sqrt{2ax-x^2}}f(x,y)\,\mathrm{d}y\ (a&gt;0)</span>.</p>
<p><strong>【解答】</strong> 原内层下限不小于上限，因此原积分是区域 <span class="tex-math tex-display">E=\{0\le x\le2a,\ \sqrt{2ax-x^2}\le y\le\sqrt{2ax}\}</span> 上积分的相反数。水平截线满足 <span class="tex-math">x\ge y^2/(2a)</span> 及 <span class="tex-math">(x-a)^2+y^2\ge a^2</span>。当 <span class="tex-math">0\le y\le a</span> 时， <span class="tex-math tex-display">\frac{y^2}{2a}\le a-\sqrt{a^2-y^2},</span> 因为 <span class="tex-math">a-\sqrt{a^2-y^2}=y^2/(a+\sqrt{a^2-y^2})</span>。所以 <span class="tex-math tex-display">\boxed{\begin{aligned}
I={}&amp;-\int_0^a\,\mathrm{d}y\int_{y^2/(2a)}^{a-\sqrt{a^2-y^2}}f(x,y)\,\,\mathrm{d}x\\
&amp;-\int_0^a\,\mathrm{d}y\int_{a+\sqrt{a^2-y^2}}^{2a}f(x,y)\,\,\mathrm{d}x\\
&amp;-\int_a^{2a}\,\mathrm{d}y\int_{y^2/(2a)}^{2a}f(x,y)\,\,\mathrm{d}x.
\end{aligned}}</span> 此处按题面给出的有向上下限计算。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\int_{-1}^1\,\mathrm{d}x\int_{-\sqrt{1-x^2}}^{\sqrt{1-x^2}}\,\mathrm{d}y\int_{\sqrt{x^2+y^2}}^1f(x,y,z)\,\mathrm{d}z</span> 将其积分次序 <span class="tex-math">z\to y\to x</span> 改变为 <span class="tex-math">x\to y\to z</span>.</p>
<p><strong>【解答】</strong> 原区域等价于 <span class="tex-math tex-display">0\le z\le1,\qquad x^2+y^2\le z^2,</span> 因为这些条件也蕴含 <span class="tex-math">x^2+y^2\le1</span>。固定 <span class="tex-math">z</span> 后截面为半径 <span class="tex-math">z</span> 的圆盘，故所求次序为 <span class="tex-math tex-display">\boxed{\int_0^1\,\mathrm{d}z\int_{-z}^{z}\,\mathrm{d}y
\int_{-\sqrt{z^2-y^2}}^{\sqrt{z^2-y^2}}f(x,y,z)\,\,\mathrm{d}x}.</span></p>
</dd>
</dl>
</div>

## 二、（10 分）

<div class="exam-body" v-pre>
<p>举例说明存在 <span class="tex-math">\mathbf R^2</span> 上的一个点集，它是零测集但不是零面积集。</p>
<p><strong>【解答】</strong> 取 <span class="tex-math">S=\mathbb Q^2\cap[0,1]^2</span>。它可数，故为二维 Lebesgue 零测集。若有限个矩形覆盖 <span class="tex-math">S</span>，取各矩形的闭包不会改变面积；其有限并是闭集，必覆盖 <span class="tex-math">\overline S=[0,1]^2</span>。所以这些矩形面积之和至少为 <span class="tex-math">1</span>，不能任意小。故 <span class="tex-math">S</span> 不是零面积集（这里零面积指 Jordan 外面积为零）。</p>
</div>

## 三、（10 分）

<div class="exam-body" v-pre>
<p>计算积分 <span class="tex-math">\displaystyle\iint\limits_D\sqrt{\frac{x^2}{a^2}+\frac{y^2}{b^2}}\,\mathrm{d}x\,\mathrm{d}y</span>，其中 <span class="tex-math">D=\{(x,y):x,y\ge0,\ \frac{x^2}{a^2}+\frac{y^2}{b^2}\le1\}</span>.</p>
<p><strong>【解答】</strong> 分母要求 <span class="tex-math">a,b\ne0</span>。取 <span class="tex-math">x=|a|r\cos\theta,\ y=|b|r\sin\theta</span>，其中 <span class="tex-math">0\le r\le1,\ 0\le\theta\le\pi/2</span>。雅可比绝对值为 <span class="tex-math">|ab|r</span>，被积函数为 <span class="tex-math">r</span>，故原积分为 <span class="tex-math tex-display">|ab|\cdot\frac{\pi}{2}\int_0^1r^2\,\,\mathrm{d}r=\boxed{\frac{\pi|ab|}{6}}.</span></p>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p>设单变量函数 <span class="tex-math">f</span> 在 <span class="tex-math">[0,1]</span> 上连续，且 <span class="tex-math">f(0)=0</span>，<span class="tex-math">f'(0)=1</span>，求极限 <span class="tex-math tex-display">\lim_{r\to0^+}\frac1{r^3}\iint\limits_{x^2+y^2\le r^2}f(\sqrt{x^2+y^2})\,\mathrm{d}x\,\mathrm{d}y.</span></p>
<p><strong>【解答】</strong> 由右端导数条件 <span class="tex-math">f'(0)=1,\ f(0)=0</span>，有 <span class="tex-math">f(\rho)=\rho+\rho\eta(\rho)</span>，其中 <span class="tex-math">\eta(\rho)\to0</span>。对 <span class="tex-math">0&lt;r\le1</span> 用极坐标： <span class="tex-math tex-display">\iint_{x^2+y^2\le r^2}f(\sqrt{x^2+y^2})\,\,\mathrm{d}x\,\mathrm{d}y
=2\pi\int_0^rf(\rho)\rho\,\,\mathrm{d}\rho.</span> 令 <span class="tex-math">\varepsilon(r)=\sup_{0&lt;\rho\le r}|\eta(\rho)|\to0</span>，则 <span class="tex-math tex-display">\left|\int_0^rf(\rho)\rho\,\,\mathrm{d}\rho-\frac{r^3}{3}\right|
\le\varepsilon(r)\frac{r^3}{3}.</span> 因此所求极限为 <span class="tex-math">\boxed{2\pi/3}</span>。</p>
</div>

## 五、（10 分）

<div class="exam-body" v-pre>
<p>求曲面 <span class="tex-math">\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}=1</span> 和 <span class="tex-math">\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=\dfrac{z^2}{c^2}\ (z\ge0,\ a,b,c&gt;0)</span> 所围成立体的体积。</p>
<p><strong>【解答】</strong> 取 <span class="tex-math">(x,y,z)=(a r\sin\theta\cos\varphi,\ b r\sin\theta\sin\varphi,\ c r\cos\theta)</span>，雅可比行列式为 <span class="tex-math">abc\,r^2\sin\theta</span>。题给上叶锥面与椭球上部围成的区域对应 <span class="tex-math">0\le r\le1,\ 0\le\theta\le\pi/4,\ 0\le\varphi\le2\pi</span>。体积为 <span class="tex-math tex-display">2\pi abc\int_0^1 r^2\,\,\mathrm{d}r\int_0^{\pi/4}\sin\theta\,\,\mathrm{d}\theta
=\boxed{\frac{\pi abc}{3}(2-\sqrt2)}.</span> 若取椭球内该上锥以外的另一部分，则由椭球总体积相减得 <span class="tex-math">\pi abc(2+\sqrt2)/3</span>；若还取 <span class="tex-math">z\ge0</span> 截断锥外部分，则为 <span class="tex-math">\sqrt2\pi abc/3</span>，并多出赤道平面的边界。</p>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">\Omega</span> 为三个坐标平面与平面 <span class="tex-math">x+y+2z=1</span>，<span class="tex-math">x+y+2z=2</span> 所围成的闭区域。计算 <span class="tex-math tex-display">\iiint\limits_\Omega\frac1{(x+y+2z)^2}\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z.</span></p>
<p><strong>【解答】</strong> 该有界区域为 <span class="tex-math">x,y,z\ge0</span>、<span class="tex-math">1\le x+y+2z\le2</span>。在其内部作变量替换 <span class="tex-math">(x,y,z)\mapsto(x,y,t)</span>，其中 <span class="tex-math">t=x+y+2z</span>，体积元为 <span class="tex-math">\frac12\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}t</span>。对固定 <span class="tex-math">t\in[1,2]</span>，投影为 <span class="tex-math">x,y\ge0</span>、<span class="tex-math">x+y\le t</span> 的直角三角形，面积 <span class="tex-math">t^2/2</span>。因此 <span class="tex-math tex-display">\iiint_\Omega\frac{\,\mathrm{d}V}{(x+y+2z)^2}
=\frac12\int_1^2\frac{t^2/2}{t^2}\,\,\mathrm{d}t
=\boxed{\frac14}.</span></p>
</div>

## 七、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f</span> 是单变量连续函数，计算 <span class="tex-math">n</span> 重累次积分 <span class="tex-math">\displaystyle\int_0^1\,\mathrm{d}x_1\int_0^{x_1}\,\mathrm{d}x_2\cdots\int_0^{x_{n-1}}f(x_n)\,\mathrm{d}x_n</span>.</p>
<p><strong>【解答】</strong> 原积分域为 <span class="tex-math">0\le x_n\le x_{n-1}\le\cdots\le x_1\le1</span>。固定 <span class="tex-math">x_n=t</span>，其余变量位于 <span class="tex-math">[t,1]^{n-1}</span> 的一个有序部分。立方体按各坐标排列分成 <span class="tex-math">(n-1)!</span> 个体积相等的部分，重合边界零测，所以截体积为 <span class="tex-math">(1-t)^{n-1}/(n-1)!</span>。由连续性可交换积分次序，得到 <span class="tex-math tex-display">\boxed{I_n=\frac1{(n-1)!}\int_0^1f(t)(1-t)^{n-1}\,\,\mathrm{d}t}.</span> <span class="tex-math">n=1</span> 时该式同样成立。</p>
</div>

## 八、（12 分）

<div class="exam-body" v-pre>
<p>计算 <span class="tex-math">\displaystyle\iint\limits_{x^2+y^2\le1}|x^2+y^2-x-y|\,\mathrm{d}x\,\mathrm{d}y</span>.</p>
<p><strong>【解答】</strong> 取极坐标，记 <span class="tex-math">c=\cos\theta+\sin\theta</span>。则 <span class="tex-math tex-display">I=\int_{-\pi/4}^{7\pi/4}A(c(\theta))\,\,\mathrm{d}\theta,\qquad
A(c)=\int_0^1r^2|r-c|\,\,\mathrm{d}r
=\begin{cases}
1/4-c/3,&amp;c\le0,\\
1/4-c/3+c^4/6,&amp;0\le c\le1,\\
c/3-1/4,&amp;c\ge1.
\end{cases}</span> <span class="tex-math">c\ge1</span> 的区间为 <span class="tex-math">[0,\pi/2]</span>，贡献 <span class="tex-math">2/3-\pi/8</span>； <span class="tex-math">c\le0</span> 的区间为 <span class="tex-math">[3\pi/4,7\pi/4]</span>，贡献 <span class="tex-math">\pi/4+2\sqrt2/3</span>。 其余两个区间对称，均可令 <span class="tex-math">c=\cos t-\sin t</span>，<span class="tex-math">0\le t\le\pi/4</span>。其中 <span class="tex-math tex-display">\int_0^{\pi/4}c\,\,\mathrm{d}t=\sqrt2-1,\qquad
\int_0^{\pi/4}c^4\,\,\mathrm{d}t=\int_0^{\pi/4}(1-\sin2t)^2\,\,\mathrm{d}t
=\frac{3\pi}{8}-1.</span> 两侧贡献合计 <span class="tex-math tex-display">2\left[\frac{\pi}{16}-\frac{\sqrt2-1}{3}
+\frac16\left(\frac{3\pi}{8}-1\right)\right]
=\frac\pi4+\frac13-\frac{2\sqrt2}{3}.</span> 相加得 <span class="tex-math">\boxed{I=1+3\pi/8}</span>。</p>
</div>

## 九、（8 分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(t)</span> 是实数域 <span class="tex-math">\mathbf R</span> 上严格递增且连续的奇函数，<span class="tex-math">\displaystyle I=\iiint\limits_\Omega f(x-y+z)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z</span>，<span class="tex-math">\Omega</span> 是由平面 <span class="tex-math">z=0</span>，球面 <span class="tex-math">x^2+y^2+z^2=a^2\ (a&gt;0)</span> 所围成的上半球体。试判断 <span class="tex-math">I</span> 的值是大于 <span class="tex-math">0</span>，小于 <span class="tex-math">0</span> 或者等于 <span class="tex-math">0</span>，请给出理由。</p>
<p><strong>【解答】</strong> 交换 <span class="tex-math">x,y</span> 保持区域与体积不变。由奇性， <span class="tex-math tex-display">2I=\iiint_\Omega [f(x-y+z)+f(y-x+z)]\,\,\mathrm{d}V
=\iiint_\Omega [f(x-y+z)-f(x-y-z)]\,\,\mathrm{d}V.</span> 由 <span class="tex-math">f</span> 严格递增，差在 <span class="tex-math">z\ge0</span> 上非负，在 <span class="tex-math">z&gt;0</span> 的非空内部严格正。由于被积函数连续，故 <span class="tex-math">\boxed{I&gt;0}</span>。</p>
</div>
