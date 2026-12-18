---
title: "2023 年春季学期数学分析 A2 第二次单元测试试卷参考解答"
---

# 2023 年春季学期数学分析 A2 第二次单元测试试卷参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2023-spring-test2) / **答案** / [试题+答案](/math/mathematical-analysis-a2/2023-spring-test2-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2023-spring-test2-answers.pdf) · [⬇️ 下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2023-spring-test2-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2023-spring-test2/2023-spring-test2.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2023-spring-test2.pdf)

</div>

## 一、计算累次积分（每小题 15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>积分域等价于 <span class="tex-math">0\le y\le\pi,\ 0\le x\le2y</span>。由连续性可交换积分次序： <span class="tex-math tex-display">I=\int_0^\pi e^{y^2}\left[\frac{x^3}{3}-x\right]_0^{2y}\,\mathrm{d}y
=\int_0^\pi e^{y^2}\left(\frac83y^3-2y\right)\,\mathrm{d}y.</span> 直接求导可知其原函数为 <span class="tex-math">e^{y^2}\left(\dfrac{4y^2}3-\dfrac73\right)</span>，故 <span class="tex-math tex-display">\boxed{I=\frac{(4\pi^2-7)e^{\pi^2}+7}{3}}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>积分域为 <span class="tex-math">x,y,z\ge0,\ x+y+z\le1</span>。先对 <span class="tex-math">x</span> 积分（<span class="tex-math">0\le x\le1-y-z</span>），再令 <span class="tex-math">s=1-y-z</span>，则范围为 <span class="tex-math">0\le y\le1,\ 0\le s\le1-y</span>。于是 <span class="tex-math tex-display">I=\int_0^1(1-y)\int_0^{1-y}s e^{-s^2}\,\,\mathrm{d}s\,\mathrm{d}y
=\frac12\int_0^1(1-y)\left(1-e^{-(1-y)^2}\right)\,\mathrm{d}y.</span> 令 <span class="tex-math">t=1-y</span>， <span class="tex-math tex-display">I=\frac12\int_0^1t(1-e^{-t^2})\,\,\mathrm{d}t
=\frac12\left[\frac{t^2}{2}+\frac{e^{-t^2}}2\right]_0^1
=\boxed{\frac1{4e}}.</span></p>
</dd>
</dl>
</div>

## 二、（10 分）

<div class="exam-body" v-pre>
<p>若 <span class="tex-math">\lambda=0</span>，则 <span class="tex-math">\lambda B</span> 为空集或单点，显然是零面积集。设 <span class="tex-math">\lambda\ne0</span>。任给 <span class="tex-math">\varepsilon&gt;0</span>，取有限个矩形覆盖 <span class="tex-math">B\subset\bigcup_{j=1}^NR_j</span>，使 <span class="tex-math">\sum_j|R_j|&lt;\varepsilon/\lambda^2</span>。则 <span class="tex-math">\lambda R_j</span> 仍为矩形且覆盖 <span class="tex-math">\lambda B</span>，且 <span class="tex-math tex-display">\sum_j|\lambda R_j|=\lambda^2\sum_j|R_j|&lt;\varepsilon.</span> 因此 <span class="tex-math">\lambda B</span> 为零面积集。</p>
</div>

## 三、（10 分）

<div class="exam-body" v-pre>
<p>对 <span class="tex-math">-1\le x\le1</span>，令 <span class="tex-math">a=x^2\in[0,1]</span>，则 <span class="tex-math tex-display">\int_0^1|x^2-y|\,\,\mathrm{d}y=\frac{a^2+(1-a)^2}{2}=x^4-x^2+\frac12.</span> 再对 <span class="tex-math">x</span> 积分得 <span class="tex-math tex-display">\boxed{\iint_{[-1,1]\times[0,1]}|x^2-y|\,\mathrm{d}x\,\mathrm{d}y=2\left(\frac15-\frac13+\frac12\right)=\frac{11}{15}}.</span></p>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p>题式中 <span class="tex-math">a,b\ne0</span>。对 <span class="tex-math">0&lt;t\le1</span>，令 <span class="tex-math">x=au,\ y=bv</span>，再在 <span class="tex-math">uv</span> 平面用极坐标，得到 <span class="tex-math tex-display">F(t)=2\pi|ab|\int_0^t f(r^2)r\,\,\mathrm{d}r
=\pi|ab|\int_0^{t^2} f(s)\,\,\mathrm{d}s.</span> 由 <span class="tex-math">f</span> 的连续性（<span class="tex-math">t=1</span> 处按闭区间端点取左导数）， <span class="tex-math tex-display">F'(t)=2\pi|ab|\,t\,f(t^2),\qquad
\boxed{F'(1)=2\pi|ab|\,f(1)=2\pi|ab|}.</span> （当 <span class="tex-math">a,b&gt;0</span> 时即 <span class="tex-math">F'(1)=2\pi ab</span>。）</p>
</div>

## 五、（10 分）

<div class="exam-body" v-pre>
<p>用球坐标 <span class="tex-math">x=\rho\sin\varphi\cos\theta,\ y=\rho\sin\varphi\sin\theta,\ z=\rho\cos\varphi</span>，曲面为 <span class="tex-math">\rho^4=a^3\rho^3\cos^3\varphi</span>。由 <span class="tex-math">z^3\ge0</span> 知立体位于上半空间，<span class="tex-math">0\le\varphi\le\pi/2</span>，径向上界为 <span class="tex-math">\rho=a^3\cos^3\varphi</span>。体积为 <span class="tex-math tex-display">V=\int_0^{2\pi}\!\,\mathrm{d}\theta\int_0^{\pi/2}\frac{a^9\cos^9\varphi}{3}\sin\varphi\,\,\mathrm{d}\varphi
=\frac{2\pi a^9}{3}\cdot\frac1{10}
=\boxed{\frac{\pi a^9}{15}}.</span></p>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p>令 <span class="tex-math">u=x/z,\ v=y/z,\ w=xyz</span>。所围区域对应 <span class="tex-math tex-display">\frac14\le u,v\le1,\qquad1\le w\le4.</span> 由 <span class="tex-math">w=uvz^3&gt;0</span> 知 <span class="tex-math">z&gt;0</span>，且逆变换为 <span class="tex-math">z=(w/(uv))^{1/3},\ x=uz,\ y=vz</span>，故变换一一对应。计算 <span class="tex-math tex-display">\frac{\partial(u,v,w)}{\partial(x,y,z)}
=\begin{vmatrix}1/z&amp;0&amp;-x/z^2\\0&amp;1/z&amp;-y/z^2\\yz&amp;xz&amp;xy\end{vmatrix}
=\frac{3xy}{z^2}=3uv.</span> 因此 <span class="tex-math tex-display">\begin{aligned}
I&amp;=\int_{1/4}^1\int_{1/4}^1\int_1^4
\frac{uf'(u)+vf'(v)}{3uv}\,\,\mathrm{d}w\,\mathrm{d}v\,\mathrm{d}u
=\int_{1/4}^1\int_{1/4}^1
\left(\frac{f'(u)}v+\frac{f'(v)}u\right)\,\mathrm{d}v\,\mathrm{d}u\\
&amp;=2\Bigl(f(1)-f\bigl(\tfrac14\bigr)\Bigr)\ln4
=\boxed{8\ln2}.
\end{aligned}</span></p>
</div>

## 七、（10 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\Delta=\{0\le x_n\le\cdots\le x_1\le1\}</span>，左端即为 <span class="tex-math">\Delta</span> 上的 <span class="tex-math">n</span> 重积分。立方体 <span class="tex-math">[0,1]^n</span> 按坐标大小的 <span class="tex-math">n!</span> 种排列分成 <span class="tex-math">n!</span> 个有序单纯形，其交叠部分位于有限个超平面 <span class="tex-math">x_i=x_j</span> 上，体积为零。被积函数 <span class="tex-math">\prod_{j=1}^nf(x_j)</span> 在任意坐标置换下不变，置换的雅可比行列式绝对值为 <span class="tex-math">1</span>，故各部分上的积分相等。于是 <span class="tex-math tex-display">n!\int_\Delta\prod_{j=1}^nf(x_j)\,\,\mathrm{d}x_1\cdots\,\mathrm{d}x_n
=\int_{[0,1]^n}\prod_{j=1}^nf(x_j)\,\,\mathrm{d}x_1\cdots\,\mathrm{d}x_n
=\left(\int_0^1f(t)\,\,\mathrm{d}t\right)^n.</span> 两边除以 <span class="tex-math">n!</span> 即得结论。</p>
</div>

## 八、（10 分）

<div class="exam-body" v-pre>
<p>对固定 <span class="tex-math">x</span>，由 <span class="tex-math">f(x,c)=0</span> 及 <span class="tex-math">f_y</span> 连续， <span class="tex-math tex-display">f(x,y)=\int_c^yf_y(x,s)\,\,\mathrm{d}s.</span> 由 Cauchy–Schwarz 不等式， <span class="tex-math tex-display">f^2(x,y)\le(y-c)\int_c^yf_y^2(x,s)\,\,\mathrm{d}s
\le(y-c)\int_c^df_y^2(x,s)\,\,\mathrm{d}s.</span> 先对 <span class="tex-math">y</span> 积分，<span class="tex-math">\int_c^d(y-c)\,\,\mathrm{d}y=(d-c)^2/2</span>，再对 <span class="tex-math">x</span> 积分，得到 <span class="tex-math tex-display">\iint_If^2\,\,\mathrm{d}x\,\mathrm{d}y\le
\frac{(d-c)^2}{2}\iint_If_y^2\,\,\mathrm{d}x\,\mathrm{d}y.</span></p>
</div>
