---
title: "2024 年春季学期数学分析 A2 期末试卷及参考解答"
---

# 2024 年春季学期数学分析 A2 期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a2/2024-spring-final) / [答案](/math/mathematical-analysis-a2/2024-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/pdf/2024-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a2/pdf/2024-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/latex/2024-spring-final/2024-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a2/raw/2024-spring-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（20 分）设函数 <span class="tex-math tex-display">f(x,y)=\begin{cases}
x^2\arctan\dfrac yx-y^2\arctan\dfrac xy,&amp;xy\ne0,\\[2mm]
0,&amp;xy=0.
\end{cases}</span> 求 <span class="tex-math">f'_x(x,y),\ f''_{xy}(x,y)</span>。</p>
<p><strong>【解答】</strong> 结果： <span class="tex-math tex-display">f'_x(x,y)=\begin{cases}
2x\arctan\dfrac yx-y,&amp;xy\ne0,\quad\text{（6 分）}\\[2mm]
-y,&amp;x=0,\ y\ne0,\quad\text{（2 分）}\\
0,&amp;y=0.\quad\text{（2 分）}
\end{cases}</span> <span class="tex-math tex-display">f''_{xy}(x,y)=\begin{cases}
\dfrac{x^2-y^2}{x^2+y^2},&amp;(x,y)\ne(0,0),\quad\text{（6 分）}\\[2mm]
-1,&amp;(x,y)=(0,0).\quad\text{（4 分）}
\end{cases}</span> 等价地， <span class="tex-math tex-display">f''_{xy}(x,y)=\begin{cases}
\dfrac{x^2-y^2}{x^2+y^2},&amp;xy\ne0,\quad\text{（6 分）}\\[2mm]
-1,&amp;x=0\ (y\ne0\ \text{或}\ y=0),\quad\text{（2 分）}\\
1,&amp;x\ne0,\ y=0.\quad\text{（2 分）}
\end{cases}</span></p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（20 分）设 <span class="tex-math">a&gt;b&gt;0&gt;c</span>，求函数 <span class="tex-math">f(x,y)=(ax^2+by^2+cz^2)\mathrm{e}^{-x^2-y^2-z^2}</span> 的全部极值。（原文如此，<span class="tex-math">f(x,y)</span> 应为 <span class="tex-math">f(x,y,z)</span>）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{aligned}
\frac{\partial f}{\partial x}&amp;=2x\exp(-x^2-y^2-z^2)\bigl(a-(ax^2+by^2+cz^2)\bigr),\\
\frac{\partial f}{\partial y}&amp;=2y\exp(-x^2-y^2-z^2)\bigl(b-(ax^2+by^2+cz^2)\bigr),\\
\frac{\partial f}{\partial z}&amp;=2z\exp(-x^2-y^2-z^2)\bigl(c-(ax^2+by^2+cz^2)\bigr).
\end{aligned}</span> 令 <span class="tex-math">\dfrac{\partial f}{\partial x}=0,\ \dfrac{\partial f}{\partial y}=0,\ \dfrac{\partial f}{\partial z}=0</span>，得 <span class="tex-math tex-display">\begin{cases}
x=0\ \text{或}\ a=ax^2+by^2+cz^2,\\
y=0\ \text{或}\ b=ax^2+by^2+cz^2,\\
z=0\ \text{或}\ c=ax^2+by^2+cz^2,
\end{cases}</span> 所以 <span class="tex-math">(x,y,z)=(0,0,0)</span> 或 <span class="tex-math">(\pm1,0,0)</span> 或 <span class="tex-math">(0,\pm1,0)</span> 或 <span class="tex-math">(0,0,\pm1)</span>。（以上共 10 分）</p>
<p>（以下各点：Hesse 阵 2 分，结论 1 分。）</p>
<p>在 <span class="tex-math">(\pm1,0,0)</span> 处： <span class="tex-math tex-display">\mathrm{Hesse}=\begin{pmatrix}
-4a\mathrm{e}^{-1}&amp;0&amp;0\\0&amp;2(b-a)\mathrm{e}^{-1}&amp;0\\0&amp;0&amp;2(c-a)\mathrm{e}^{-1}
\end{pmatrix},</span> 负定，为极大值点，且极大值为 <span class="tex-math">a/\mathrm{e}</span>。（3 分）</p>
<p>在 <span class="tex-math">(0,\pm1,0)</span> 处： <span class="tex-math tex-display">\mathrm{Hesse}=\begin{pmatrix}
2(a-b)\mathrm{e}^{-1}&amp;0&amp;0\\0&amp;-4b\mathrm{e}^{-1}&amp;0\\0&amp;0&amp;2(c-b)\mathrm{e}^{-1}
\end{pmatrix},</span> 正、负、负，不是极值点。（2 分）</p>
<p>在 <span class="tex-math">(0,0,\pm1)</span> 处： <span class="tex-math tex-display">\mathrm{Hesse}=\begin{pmatrix}
2(a-c)\mathrm{e}^{-1}&amp;0&amp;0\\0&amp;2(b-c)\mathrm{e}^{-1}&amp;0\\0&amp;0&amp;-4c\mathrm{e}^{-1}
\end{pmatrix},</span> 正、正、正，正定（2 分），为极小值点，且极小值为 <span class="tex-math">c/\mathrm{e}</span>（1 分）。</p>
<p>在 <span class="tex-math">(0,0,0)</span> 处：对 <span class="tex-math">t\ne0</span>， <span class="tex-math tex-display">f(0,t,0)&gt;f(0,0,0)=0&gt;f(0,0,t),</span> 故 <span class="tex-math">(0,0,0)</span> 不是极值点。（2 分）</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（10 分）设函数 <span class="tex-math">f(u,v)</span> 可微，函数 <span class="tex-math">z=z(x,y)</span> 是由 <span class="tex-math">(x+1)z-y^2=x^2f(x-z,y)</span> 确定的隐函数，求 <span class="tex-math">\,\mathrm{d}z|_{(0,1)}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\mathrm dz=\left(\frac{\partial z}{\partial x},\frac{\partial z}{\partial y}\right)\begin{pmatrix}\mathrm dx\\\mathrm dy\end{pmatrix},\qquad
F=x^2f(x-z,y)+y^2-(x+1)z.</span> 由隐函数定理 <span class="tex-math">\dfrac{\partial z}{\partial x}=-\dfrac{\partial F/\partial x}{\partial F/\partial z}</span>， <span class="tex-math tex-display">\begin{aligned}
\frac{\partial F}{\partial x}&amp;=-z+2xf(x-z,y)+x^2\frac{\partial f}{\partial u}(x-z,y),\\
\frac{\partial F}{\partial z}&amp;=-x^2\frac{\partial f}{\partial u}(x-z,y)-(x+1),\\
\frac{\partial F}{\partial y}&amp;=x^2\frac{\partial f}{\partial v}(x-z,y)+2y.\qquad\text{（以上共 5 分）}
\end{aligned}</span> 于是 <span class="tex-math tex-display">\frac{\partial z}{\partial x}=
\frac{z-2xf(x-z,y)-x^2f'_u(x-z,y)}{-x^2f'_u(x-z,y)-(x+1)},\qquad\text{（2 分）}</span> <span class="tex-math tex-display">\left.\frac{\partial z}{\partial x}\right|_{(0,1)}=-z,\qquad
\frac{\partial z}{\partial y}=
\frac{x^2f'_v(x-z,y)+2y}{x^2f'_u(x-z,y)+(x+1)},\qquad
\left.\frac{\partial z}{\partial y}\right|_{(0,1)}=2.</span> <span class="tex-math tex-display">\left.\mathrm dz\right|_{(0,1)}=-z\,\mathrm{d}x+2\,\mathrm{d}y,
\qquad x=0,\ y=1\ \Longrightarrow\ z=1,</span> <span class="tex-math tex-display">\left.\mathrm dz\right|_{(0,1)}=-\,\mathrm{d}x+2\,\mathrm{d}y.\qquad\text{（后半部分共 5 分）}</span> <strong>评分说明：</strong>直接两边求导后算错了，给 4 分；结果中 <span class="tex-math">z</span> 未代入，扣 1 分。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（10 分）求第二型曲线积分 <span class="tex-math tex-display">\int_{L^+}(y^2+z)\,\mathrm{d}x+(z^2+x)\,\mathrm{d}y+(x^2+y)\,\mathrm{d}z,</span> 其中 <span class="tex-math">L^+</span> 为球面 <span class="tex-math">x^2+y^2+z^2=1</span> 与平面 <span class="tex-math">x+y+z=1</span> 的交线，方向为从点 <span class="tex-math">(1,0,0)\to(0,1,0)\to(0,0,1)\to(1,0,0)</span>。</p>
<p><strong>【解答】</strong> 由 Stokes 公式， <span class="tex-math tex-display">\begin{aligned}
&amp;\int_{L^+}(y^2+z)\,\mathrm{d}x+(z^2+x)\,\mathrm{d}y+(x^2+y)\,\mathrm{d}z\\
&amp;\qquad=\iint_\Sigma(1-2z)\,\mathrm{d}y\,\mathrm{d}z+(1-2x)\,\mathrm{d}z\,\mathrm{d}x+(1-2y)\,\mathrm{d}x\,\mathrm{d}y,\qquad\text{（4 分）}
\end{aligned}</span> 其中 <span class="tex-math">\Sigma:\ x+y+z=1,\ x^2+y^2+z^2\le1</span>，法向量 <span class="tex-math">\frac1{\sqrt3}(1,1,1)</span>。（2 分） <span class="tex-math tex-display">\text{原式}=\iint_\Sigma\frac1{\sqrt3}(3-2x-2y-2z)\,\mathrm{d}\sigma
=\frac1{\sqrt3}\sigma(\Sigma).\qquad\text{（2 分）}</span> <span class="tex-math tex-display">\sigma(\Sigma)=\pi r^2,\quad r^2+\frac13=1,
\qquad\sigma(\Sigma)=\frac23\pi,</span> <span class="tex-math tex-display">\text{原式}=\frac{2\sqrt3}{9}\pi.\qquad\text{（2 分；后两步共 4 分）}</span> <strong>评分说明：</strong>用换元换坐标的，结果不对，0 分。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（10 分）求第二型曲面积分 <span class="tex-math tex-display">\iint_{\Sigma^+}\frac{x\,\mathrm{d}y\,\mathrm{d}z+y\,\mathrm{d}z\,\mathrm{d}x+z\,\mathrm{d}x\,\mathrm{d}y}{(x^2+y^2+z^2)^{3/2}},</span> 其中 <span class="tex-math">\Sigma^+</span> 是曲面 <span class="tex-math">1-\dfrac z7=\dfrac{(x-2)^2}{25}+\dfrac{(y-1)^2}{16}\ (z\ge0)</span> 的<u>上半部分</u>，法方向朝上。</p>
<p><strong>【解答】</strong> 记曲面 <span class="tex-math">S^+</span> 为上半单位球面，法方向朝下；<span class="tex-math">\Sigma_0</span> 为 <span class="tex-math">xOy</span> 平面上 <span class="tex-math tex-display">\begin{cases}
\dfrac{(x-2)^2}{25}+\dfrac{(y-1)^2}{16}\le1,\\[2mm]
x^2+y^2\ge1
\end{cases}</span> 围成的区域，法方向朝下。记 <span class="tex-math">\Omega</span> 为由 <span class="tex-math">\Sigma^+,S^+,\Sigma_0</span> 围出来的区域，则 <span class="tex-math tex-display">\text{原式}=\underbrace{\oiint_{\Sigma^+\cup S^+\cup\Sigma_0}*}_{\text{\textcircled{1}}}
-\underbrace{\iint_{S^+}*}_{\text{\textcircled{2}}}
-\underbrace{\iint_{\Sigma_0}*}_{\text{\textcircled{3}}},</span> 其中 <span class="tex-math">*</span> 表示被积函数式。（5 分）</p>
<p>①：用 Gauss 公式， <span class="tex-math tex-display">\text{\textcircled{1}}=\iiint_\Omega
\frac{(-2x^2+y^2+z^2)+(x^2-2y^2+z^2)+(x^2+y^2-2z^2)}{(x^2+y^2+z^2)^{5/2}}
\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z=0.\qquad\text{（7 分）}</span> ②：<span class="tex-math">(x,y,z)=(\cos\theta\cos\varphi,\cos\theta\sin\varphi,\sin\theta)</span>，<span class="tex-math">0\le\theta\le\pi</span>（原文如此，上半球面应为 <span class="tex-math">0\le\theta\le\frac\pi2</span>），<span class="tex-math">0\le\varphi\le2\pi</span>， <span class="tex-math tex-display">\vec n=(-\cos\theta\cos\varphi,-\cos\theta\sin\varphi,-\sin\theta),</span> <span class="tex-math tex-display">\text{\textcircled{2}}=\iint_{S^+}(-\cos^2\theta\cos^2\varphi-\cos^2\theta\sin^2\varphi-\sin^2\theta)\,\mathrm{d}\sigma
=-\iint_{S^+}\,\mathrm{d}\sigma=-2\pi.\qquad\text{（9 分）}</span> ③：<span class="tex-math">\vec n=(0,0,-1)</span>，则 <span class="tex-math tex-display">\text{\textcircled{3}}=\iint_{\Sigma_0}(P,Q,0)\cdot(0,0,-1)\,\mathrm{d}\sigma=0.</span> 综上，原积分值为 <span class="tex-math">2\pi</span>。（10 分）</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（10 分）设函数 <span class="tex-math">f(x),\ g(x)</span> 均为 <span class="tex-math">[a,b]</span> 上的单调增的连续函数，证明： <span class="tex-math tex-display">\int_a^b f(x)\,\mathrm{d}x\int_a^b g(x)\,\mathrm{d}x\le(b-a)\int_a^b f(x)g(x)\,\mathrm{d}x.</span></p>
<p><strong>【解答】</strong> 由条件，<span class="tex-math">(f(x)-f(y))(g(x)-g(y))\ge0</span> 总成立。（4 分）</p>
<p>在 <span class="tex-math">[a,b]^2</span> 上积分得： <span class="tex-math tex-display">\begin{aligned}
&amp;\iint_{[a,b]^2}f(x)g(x)\,\mathrm{d}x\,\mathrm{d}y+\iint_{[a,b]^2}f(y)g(y)\,\mathrm{d}x\,\mathrm{d}y\\
&amp;\qquad\ge\iint_{[a,b]^2}f(x)g(y)\,\mathrm{d}x\,\mathrm{d}y+\iint_{[a,b]^2}f(y)g(x)\,\mathrm{d}x\,\mathrm{d}y.\qquad\text{（8 分）}
\end{aligned}</span> <span class="tex-math">\mathrm{LHS}=2\int_a^b f(x)g(x)\,\mathrm{d}x</span>（原文如此，应为 <span class="tex-math">2(b-a)\int_a^b f(x)g(x)\,\mathrm{d}x</span>），<span class="tex-math">\mathrm{RHS}=2\int_a^b f(x)\,\mathrm{d}x\int_a^b g(x)\,\mathrm{d}x</span>，证毕。（10 分）</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（10 分）设函数 <span class="tex-math">f(x,y)</span> 在 <span class="tex-math">\mathbb{R}^2</span> 上有一阶连续偏导数，令 <span class="tex-math">r=\sqrt{x^2+y^2}</span>，满足 <span class="tex-math">\lim\limits_{r\to+\infty}(xf'_x+yf'_y)=a&gt;0</span>，证明：函数 <span class="tex-math">f(x,y)</span> 在 <span class="tex-math">\mathbb{R}^2</span> 上有最小值。</p>
<p><strong>【解答】</strong> 考虑极坐标变换 <span class="tex-math">(x,y)\to(r,\theta)</span>，则 <span class="tex-math">f'_r=f'_x\cos\theta+f'_y\sin\theta</span>。（1 分）</p>
<p>于是，<span class="tex-math">xf'_x+yf'_y=rf'_r</span>。（3 分）</p>
<p>由题目条件，<span class="tex-math">\exists R&gt;0</span>，s.t. <span class="tex-math">r&gt;R</span> 时，总有 <span class="tex-math">rf'_r&gt;\dfrac a2&gt;0\Rightarrow f'_r&gt;0</span>。（5 分）</p>
<p>考虑区域 <span class="tex-math">\overline{B_R(0)}</span>，<span class="tex-math">f</span> 在 <span class="tex-math">\overline{B_R(0)}</span> 上连续，则在其上存在最小值点 <span class="tex-math">(x_0,y_0)\in\overline{B_R(0)}</span>，记 <span class="tex-math">f(x_0,y_0)=m</span>。（7 分）</p>
<p>任取 <span class="tex-math">(x,y)\in\mathbb{R}^2</span>，分两种情形讨论：</p>
<p>① 若 <span class="tex-math">(x,y)\in\overline{B_R(0)}</span>，则 <span class="tex-math">f(x,y)\ge m</span>，已成立。（8 分）</p>
<p>② 若 <span class="tex-math">(x,y)\in\bigl(\overline{B_R(0)}\bigr)^c</span>，则考虑 <span class="tex-math">(x,y)</span> 与 <span class="tex-math">(0,0)</span> 连接的一条直线段，其与 <span class="tex-math">\partial B_R(0)</span> 交于一点 <span class="tex-math">(x_1,y_1)</span>，则 <span class="tex-math">f(x_1,y_1)\ge m</span>。又由于 <span class="tex-math">r&gt;R</span> 时 <span class="tex-math">f'_r&gt;0</span>，则 <span class="tex-math">f(x,y)&gt;f(x_1,y_1)\ge m</span>。（10 分）</p>
<p>综上可知，<span class="tex-math">f(x,y)</span> 在 <span class="tex-math">\mathbb{R}^2</span> 上于 <span class="tex-math">(x_0,y_0)\ (\in\overline{B_R(0)})</span> 处取最小值 <span class="tex-math">m</span>。</p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>（10 分）设 <span class="tex-math">D</span> 是 <span class="tex-math">\mathbb{R}^2</span> 上的<u>有界单连通域</u>，且原点 <span class="tex-math">(0,0)\in D</span>，函数 <span class="tex-math">f(x,y)</span> 在 <span class="tex-math">D</span> 上有连续的一阶偏导数，且在 <span class="tex-math">D</span> 的边界上，<span class="tex-math">f(x,y)\equiv0</span>，计算 <span class="tex-math tex-display">\lim_{\varepsilon\to0^+}\iint_{D_\varepsilon}\frac{xf'_x+yf'_y}{x^2+y^2}\,\mathrm{d}x\,\mathrm{d}y,</span> 其中 <span class="tex-math">D_\varepsilon=D\setminus B_\varepsilon((0,0))</span>。</p>
<p><strong>【解答】</strong> 区域 <span class="tex-math">D_\varepsilon</span> 及其边界定向如图：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/mathematical-analysis-a2/2024-spring-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>通过配凑 Green 公式，得到 <span class="tex-math tex-display">\begin{aligned}
\iint_{D_\varepsilon}\frac{xf'_x+yf'_y}{x^2+y^2}\,\mathrm{d}x\,\mathrm{d}y
&amp;=\int_{\partial D_\varepsilon}\frac{f(x,y)}{x^2+y^2}(x\,\mathrm{d}y-y\,\mathrm{d}x)\qquad\text{（4 分）}\\
&amp;=\int_{\partial D^+}\frac{f(x,y)}{x^2+y^2}(x\,\mathrm{d}y-y\,\mathrm{d}x)
+\int_{\partial B_\varepsilon^-}\frac{f(x,y)}{x^2+y^2}(x\,\mathrm{d}y-y\,\mathrm{d}x)\\
&amp;=-\int_{\partial B_\varepsilon^+}\frac{f(x,y)}{x^2+y^2}(x\,\mathrm{d}y-y\,\mathrm{d}x).\qquad(*)\quad\text{（6 分）}
\end{aligned}</span> 考虑极坐标变换 <span class="tex-math">x=\varepsilon\cos\theta,\ y=\varepsilon\sin\theta</span>，则有 <span class="tex-math tex-display">\begin{aligned}
(*)&amp;=-\int_0^{2\pi}\frac{f(\varepsilon\cos\theta,\varepsilon\sin\theta)}{\varepsilon^2}
(\varepsilon^2\cos^2\theta+\varepsilon^2\sin^2\theta)\,\mathrm{d}\theta\\
&amp;=-\int_0^{2\pi}f(\varepsilon\cos\theta,\varepsilon\sin\theta)\,\mathrm{d}\theta.\qquad\text{（8 分）}
\end{aligned}</span> 由 <span class="tex-math">f</span> 的连续性，可知 <span class="tex-math tex-display">\begin{aligned}
\lim_{\varepsilon\to0^+}\iint_{D_\varepsilon}\frac{xf'_x+yf'_y}{x^2+y^2}\,\mathrm{d}x\,\mathrm{d}y
&amp;=-\lim_{\varepsilon\to0^+}\int_0^{2\pi}f(\varepsilon\cos\theta,\varepsilon\sin\theta)\,\mathrm{d}\theta\\
&amp;=-\int_0^{2\pi}\left(\lim_{\varepsilon\to0^+}f(\varepsilon\cos\theta,\varepsilon\sin\theta)\right)\,\mathrm{d}\theta
=-2\pi f(0,0).
\end{aligned}</span> （这里也可换用积分平均值公式写。）（10 分）</p>
</dd>
</dl>
</div>
