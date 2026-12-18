---
title: "2019 年春季学期数学分析 B2 期中试卷及参考解答"
---

# 2019 年春季学期数学分析 B2 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b2/2019-spring-midterm) / [答案](/math/mathematical-analysis-b2/2019-spring-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/pdf/2019-spring-midterm-with-answers.pdf) · [⬇️ 下载 PDF（86 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b2/pdf/2019-spring-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/latex/2019-spring-midterm/2019-spring-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/2019-spring-midterm.pdf) · [🗂️ 原合集（第 9-10 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b2/raw/mathematical-analysis-b2-sxl-handwritten-solutions.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10分）设有空间直线 <span class="tex-math">L_1</span> 与 <span class="tex-math">L_2</span> 分别由如下的方程组定义： <span class="tex-math tex-display">L_1:\begin{cases}x=y\\x+y+z=1\end{cases}\qquad
L_2:\begin{cases}2x+y=1\\x+z=0.\end{cases}</span> 求一个平面与它们平行而且到它们的距离相等。</p>
<p><strong>【解答】</strong> <span class="tex-math">L_1</span> 的切方向 <span class="tex-math tex-display">v_1=(1,-1,0)\times(1,1,1)=(-1,-1,2).</span> <span class="tex-math">L_2</span> 的切方向 <span class="tex-math tex-display">v_2=(2,1,0)\times(1,0,1)=(1,-2,-1).</span> 所求平面的法方向 <span class="tex-math tex-display">n=v_1\times v_2=(-1,-1,2)\times(1,-2,-1)=(5,1,3).</span> 所求平面方程一定是形如 <span class="tex-math">5x+y+3z=\ ?</span> 的形式。</p>
<p>在 <span class="tex-math">L_1</span> 上取一点 <span class="tex-math">(1,1,-1)</span>，代入得 <span class="tex-math">?=3</span>；在 <span class="tex-math">L_2</span> 上取一点 <span class="tex-math">(1,-1,-1)</span>，代入得 <span class="tex-math">?=1</span>。</p>
<p>则所求平面为 <span class="tex-math">5x+y+3z=2</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10分）设有一条曲线由如下方程组定义： <span class="tex-math tex-display">\begin{cases}x=yz\\x^2+y^2+z^2=2.\end{cases}</span> 请判断这条曲线在不在一个平面上，并给出理由。</p>
<p><strong>【解答】</strong> 不在一个平面上。直接在曲线上找到 4 个点，证明这 4 个点不在一个平面上即可。</p>
<p>考虑一个旋转 <span class="tex-math">y=\frac1{\sqrt2}(u+v)</span> 和 <span class="tex-math">z=\frac1{\sqrt2}(u-v)</span>。则 <span class="tex-math">y^2+z^2=u^2+v^2</span>。原方程变为 <span class="tex-math tex-display">\begin{cases}x=\frac12(u^2-v^2)\\x^2+u^2+v^2=2.\end{cases}</span> 将 <span class="tex-math">v=0</span> 代入，得 <span class="tex-math">2x=u^2</span> 和 <span class="tex-math">x^2+u^2=2</span>，解 <span class="tex-math">x^2+2x+1=3</span> 得 <span class="tex-math tex-display">x=-1\pm\sqrt3.</span> 舍去负值。得两个点 <span class="tex-math tex-display">(x,u,v)=\big(1+\sqrt3,\pm\sqrt{2\sqrt3-2},0\big).</span> （原文如此，<span class="tex-math">x</span> 坐标应为 <span class="tex-math">-1+\sqrt3</span>。）</p>
<p>类似的，将 <span class="tex-math">u=0</span> 代入。找到另外两个点， <span class="tex-math tex-display">(x,u,v)=\big(1-\sqrt3,0,\pm\sqrt{2\sqrt3-2}\big).</span> 可以直接验证它们是不共面的。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10分）设方程 <span class="tex-math">y=2x\arctan\frac yx</span> 决定了光滑的隐式函数 <span class="tex-math">y(x)</span>。求：<span class="tex-math">\frac{\,\mathrm{d}^2y}{\,\mathrm{d}x^2}</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">u=y/x</span>，得 <span class="tex-math tex-display">u=2\arctan u.</span> 分析函数的单调性不难得到，满足条件的 <span class="tex-math">u</span> 只有三种可能的取值 <span class="tex-math">0,c,-c</span>。（其中 <span class="tex-math">c</span> 是某正数。）</p>
<p>由光滑性的假设，<span class="tex-math">y/x</span> 必然是常值。所以 <span class="tex-math">\frac{\,\mathrm{d}^2y}{\,\mathrm{d}x^2}=0</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15分）求函数 <span class="tex-math">f(x,y)=x^2+xy^2-x</span> 在区域 <span class="tex-math tex-display">D=\left\{(x,y)\,\middle|\,x^2+y^2\le2\right\}</span> 上的最大最小值。</p>
<p><strong>【解答】</strong> 计算得 <span class="tex-math tex-display">\begin{cases}\dfrac{\partial f}{\partial x}=2x+y^2+1\\[2mm]\dfrac{\partial f}{\partial y}=2xy.\end{cases}</span> （原文如此，应为 <span class="tex-math">\frac{\partial f}{\partial x}=2x+y^2-1</span>。）求解得到区域中的驻点三个：</p>
<p>点 <span class="tex-math">(0,\pm1)</span>，对应函数值 <span class="tex-math">f(0,\pm1)=0</span>；</p>
<p>点 <span class="tex-math">(1/2,0)</span>，对应函数值 <span class="tex-math">f(1/2,0)=-1/4</span>。</p>
<p>研究边界。将 <span class="tex-math">y^2=2-x^2</span> 代入，可得一元函数（定义在 <span class="tex-math">[-2,2]</span>） <span class="tex-math tex-display">\varphi(x)=-x^3+x^2+x.</span> 解 <span class="tex-math">\varphi'(x)=-3x^2+2x+1=0</span> 得 <span class="tex-math">x=1</span> 或 <span class="tex-math">x=-1/3</span>。</p>
<p>对应 <span class="tex-math">\varphi(1)=-1+1+1=1</span> 和 <span class="tex-math">\varphi(-1/3)=\frac1{27}+\frac19-\frac13=-\frac5{27}</span>。</p>
<p>再加上区间端点对应的 <span class="tex-math">\varphi(2)=-8+4+2=-2</span>，和 <span class="tex-math">\varphi(-2)=8+4-2=10</span>。</p>
<p>综上所述，最大值为 <span class="tex-math">10</span>，最小值为 <span class="tex-math">-2</span>。</p>
<p><strong>更正</strong>原解答此处有误：边界上 <span class="tex-math">x</span> 的取值范围应为 <span class="tex-math">[-\sqrt2,\sqrt2]</span>，区间端点值为 <span class="tex-math">\varphi(-\sqrt2)=2+\sqrt2</span>，<span class="tex-math">\varphi(\sqrt2)=2-\sqrt2</span>。与驻点值 <span class="tex-math">0,-\frac14</span> 及 <span class="tex-math">\varphi(1)=1</span>，<span class="tex-math">\varphi(-\frac13)=-\frac5{27}</span> 比较，最大值为 <span class="tex-math">2+\sqrt2</span>（在 <span class="tex-math">(-\sqrt2,0)</span> 取得），最小值为 <span class="tex-math">-\frac14</span>（在 <span class="tex-math">(\frac12,0)</span> 取得）。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15分）设 <span class="tex-math">C&gt;0</span> 是一个常数，又设函数 <span class="tex-math">f(x,y)</span> 满足：对于任何平面上的点 <span class="tex-math">(x,y)</span>，存在 <span class="tex-math">a(x,y),b(x,y)</span> 使得对于任何实数 <span class="tex-math">h,k</span> 满足 <span class="tex-math">|h|+|k|\le1</span>，有 <span class="tex-math tex-display">|f(x+h,y+k)-f(x,y)-a(x,y)h-b(x,y)k|\le C(|h|+|k|)^{3/2}.</span> 求证：<span class="tex-math">f</span> 有一致连续的偏导数。</p>
<p><strong>【解答】</strong> 有条件易见 <span class="tex-math">a(x,y)</span> 和 <span class="tex-math">b(x,y)</span> 就是两个偏导数，只需要证明他们是一致连续的。事实上，我们证明它们是 Hölder 连续的。以 <span class="tex-math">a(x,y)</span> 为例，由条件 <span class="tex-math tex-display">\begin{align*}
f(x+2h,y)&amp;=f(x,y)+a(x,y)2h+O(h^{3/2})\\
f(x+2h,y)&amp;=f(x+h,y)+a(x+h,y)h+O(h^{3/2})\\
f(x+h,y)&amp;=f(x,y)+a(x,y)h+O(h^{3/2}).
\end{align*}</span> 由此， <span class="tex-math tex-display">a(x+h,y)=a(x,y)+O(h^{1/2}).\tag{1}</span> 注意上面写 <span class="tex-math">O(h^\alpha)</span> 时，涉及到定义中的常数都是一致的。为简洁，采用 <span class="tex-math">O</span> 记号。</p>
<p>类似的， <span class="tex-math tex-display">\begin{align*}
f(x+h,y+h)&amp;=f(x,y+h)+a(x,y+h)h+O(h^{3/2})\\
f(x+h,y+h)&amp;=f(x,y)+a(x,y)h+b(x,y)h+O(h^{3/2})\\
f(x,y+h)&amp;=f(x,y)+b(x,y)h+O(h^{3/2}).
\end{align*}</span> 可得 <span class="tex-math tex-display">a(x,y+h)=a(x,y)+O(h^{1/2}).\tag{2}</span> 由 (1) 和 (2)，可知 <span class="tex-math">a</span> 是 Hölder 连续的。</p>
<p><strong>补充说明</strong>上面的 <span class="tex-math">h</span> 可取 <span class="tex-math">0&lt;|h|\le\frac12</span>（保证 <span class="tex-math">|2h|\le1</span>），<span class="tex-math">O(h^{\alpha})</span> 理解为 <span class="tex-math">O(|h|^{\alpha})</span>。由 (1)(2)，对 <span class="tex-math">|h|,|k|\le\frac12</span> 有 <span class="tex-math">|a(x+h,y+k)-a(x,y)|\le C_0\big(\sqrt{|h|}+\sqrt{|k|}\big)</span>，其中 <span class="tex-math">C_0</span> 与基点无关，故 <span class="tex-math">a</span> 一致连续；<span class="tex-math">b</span> 同理。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（15分）求椭球 <span class="tex-math tex-display">\frac{x^2}2+\frac{y^2}3+\frac{z^2}4=1</span> 被平面 <span class="tex-math">x+y+z=1</span> 分割得到的两块中，体积较小的那一块的体积。</p>
<p><strong>【解答】</strong> 考虑线性变换 <span class="tex-math">x=\sqrt2u</span>，<span class="tex-math">y=\sqrt3v</span>，<span class="tex-math">z=2w</span>。问题变成求单位球，被平面 <span class="tex-math tex-display">\sqrt2u+\sqrt3v+2w=1</span> 分割得到的两块中体积较小的一块的体积。然后乘以倍数 <span class="tex-math">2\sqrt6</span>。</p>
<p>求原点到上述平面的距离，由公式得 <span class="tex-math tex-display">d=\frac1{\sqrt{2+3+4}}=\frac13.</span> 较小的一块是半径为 1，高为 <span class="tex-math">2/3</span> 的球缺。直接用体积公式 <span class="tex-math tex-display">\widetilde V=\pi H^2(R-H/3)=\pi\frac49\left(1-\frac29\right)=\frac{28}{81}\pi.</span> 最终答案 <span class="tex-math tex-display">V=\frac{56}{81}\sqrt6.</span> （原文如此，漏写因子 <span class="tex-math">\pi</span>，应为 <span class="tex-math">V=\frac{56}{81}\sqrt6\,\pi</span>。）</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">m</span> 是自然数。求积分 <span class="tex-math tex-display">\iint_{|x|+|y|\le1}(x^2-y^2)^m\,\mathrm{d}x\,\mathrm{d}y.</span></p>
<p><strong>【解答】</strong> 做变量代换 <span class="tex-math">u=x+y</span> 和 <span class="tex-math">v=x-y</span>。积分区域变成 <span class="tex-math">[-1,1]^2</span>，而且 <span class="tex-math tex-display">\,\mathrm{d}u\,\mathrm{d}v=2\,\mathrm{d}x\,\mathrm{d}y.</span> 直接计算 <span class="tex-math tex-display">\begin{align*}
\text{原式}&amp;=\int_{-1}^1\int_{-1}^1u^mv^m\frac12\,\mathrm{d}u\,\mathrm{d}v\\
&amp;=\frac12\left(\int_{-1}^1u^m\,\mathrm{d}u\right)\left(\int_{-1}^1v^m\,\mathrm{d}v\right).
\end{align*}</span> 若 <span class="tex-math">m</span> 是奇数，则原式为 <span class="tex-math">0</span>；若 <span class="tex-math">m</span> 是偶数，则 <span class="tex-math tex-display">\text{原式}=\frac12\left(\frac2{m+1}\right)^2.</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（15分）设 <span class="tex-math">D=\{(x,y,z)\mid x,y,z\in[0,1]\}</span> 和 <span class="tex-math">E=\left\{(x,y,z)\,\middle|\,x^2+y^2+z^2\le a\right\}</span>。若 <span class="tex-math">a\in(1,2)</span>，求 <span class="tex-math">D\cap E</span> 的体积。</p>
<p><strong>【解答】</strong> 由对称性， <span class="tex-math tex-display">\text{所求体积}=\frac18\left|E\cap[-1,1]^3\right|.</span> 而 <span class="tex-math">E\cap[-1,1]^3</span> 为球体减去 6 个球缺。每个球缺的半径为 <span class="tex-math">\sqrt a</span>，高为 <span class="tex-math">\sqrt a-1</span>。</p>
<p>由球缺的体积公式 <span class="tex-math tex-display">\begin{align*}
\text{球缺体积}&amp;=\pi H^2(R-H/3)\\
&amp;=\pi(\sqrt a-1)^2\left(\sqrt a-\frac{\sqrt a-1}3\right)\\
&amp;=\frac\pi3(\sqrt a-1)^2(2\sqrt a+1).
\end{align*}</span> 所以， <span class="tex-math tex-display">\begin{align*}
\text{原式}&amp;=\frac18\left(\frac43\pi a^{3/2}-2\pi(\sqrt a-1)^2(2\sqrt a+1)\right)\\
&amp;=\pi\left(-\frac13a^{3/2}+\frac34a-\frac14\right).
\end{align*}</span></p>
<p><strong>补充说明</strong>因 <span class="tex-math">a&lt;2</span>，若某点有两个坐标的绝对值都大于 1，则 <span class="tex-math">x^2+y^2+z^2&gt;2&gt;a</span>，故六个球缺互不相交，可直接相减。</p>
</dd>
</dl>
</div>
