---
title: "2022 年秋季学期电磁学（C）期末试卷及参考解答"
---

# 2022 年秋季学期电磁学（C）期末试卷及参考解答

<div class="exam-links">

[试题](/physics/electromagnetism/2022-fall-final-c) / [答案](/physics/electromagnetism/2022-fall-final-c-answers) / **试题+答案** · [下载 PDF（111 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electromagnetism/pdf/2022-fall-final-c-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electromagnetism/latex/2022-fall-final-c/2022-fall-final-c.tex)

</div>

## 一、【共 10 分】

<div class="exam-body" v-pre>
<p>默写 Maxwell 方程组，并且证明它同时应证了电荷守恒定律。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{cases}
\operatorname{div}\mathbf{D}=\rho, &amp; (1)\\
\operatorname{div}\mathbf{B}\equiv 0, &amp; (2)\\
\operatorname{curl}\mathbf{E}=-\dfrac{\partial\mathbf{B}}{\partial t}, &amp; (3)\\
\operatorname{curl}\mathbf{H}=\mathbf{J}+\dfrac{\partial\mathbf{D}}{\partial t}, &amp; (4)
\end{cases}</span> 「如果没有明确说明，最好写上电磁介质中的 Maxwell 方程组」</p>
<p>因为 <span class="tex-math">\operatorname{div}\circ\operatorname{curl}\equiv 0</span>，对 (4) 的两边求散度可得 <span class="tex-math tex-display">0=\operatorname{div}\left(\mathbf{J}+\frac{\partial\mathbf{D}}{\partial t}\right)=\operatorname{div}\mathbf{J}+\frac{\partial(\operatorname{div}\mathbf{D})}{\partial t},</span> 根据 (1) 可得 <span class="tex-math tex-display">\operatorname{div}\mathbf{J}+\frac{\partial\rho}{\partial t}=0,</span> 应证了电荷守恒定律。</p>
</div>

## 二、【共 15 分】

<div class="exam-body" v-pre>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2022-fall-final-c-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/physics/electromagnetism/2022-fall-final-c-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/physics/electromagnetism/2022-fall-final-c-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></p>
</div>
<p>如左边的图所示，电子做圆周运动，其角速度为 <span class="tex-math">\omega</span>，半径为 <span class="tex-math">R</span>，电子的电荷量为 <span class="tex-math">-e</span>。</p>
<p>(1) 求在轴线上，距离圆心为 <span class="tex-math">r</span> 处的磁感应强度。</p>
<p>(2) 求电子做圆周运动对应的磁矩 <span class="tex-math">\mathbf{m}</span>。</p>
<p>(3) 令电子做圆周运动对应的角动量「以圆心为参考点」为 <span class="tex-math">\mathbf{L}</span>，证明 <span class="tex-math">\mathbf{m}=-\dfrac{e}{2m_e}\mathbf{L}</span>，其中 <span class="tex-math">m_e</span> 是电子的质量。</p>
<p><strong>【解答】</strong> (1) 电子运动等效的电流强度为 <span class="tex-math tex-display">I=\frac{-e}{T}=-\frac{e}{2\pi/\omega}=-\frac{e\omega}{2\pi},</span> 因此，在轴线上，距离圆心为 <span class="tex-math">r</span> 处的磁感应强度为 <span class="tex-math tex-display">B=\frac{\mu_0IR^2}{2(R^2+r^2)^{3/2}}=-\frac{\mu_0e\omega R^2}{4\pi(R^2+r^2)^{3/2}}.</span></p>
<p>(2) 电子做圆周运动对应的磁矩为 <span class="tex-math tex-display">m=I\pi R^2=-\frac12 e\omega R^2.</span></p>
<p>(3) 电子做圆周运动对应的角动量「以圆心为参考点」为 <span class="tex-math tex-display">L=m_e\omega R^2,</span> 因此 <span class="tex-math tex-display">\mathbf{m}=-\frac{e}{2m_e}\mathbf{L}.</span></p>
</div>

## 三、【共 15 分】

<div class="exam-body" v-pre>
<p>如中间的图所示，环形螺线管的高度为 <span class="tex-math">h</span>，内半径与外半径分别为 <span class="tex-math">r_1,r_2</span>，上面绕有 <span class="tex-math">N</span> 匝线圈「图中未画出」。环形螺线管的轴线处有一根无限长直导线，通过的电流强度为 <span class="tex-math">I</span>。</p>
<p>(1) 求环形螺线管内部的磁感应强度。</p>
<p>(2) 求环形螺线管与无限长直导线之间的互感系数。</p>
<p>(3) 求环形螺线管内部的磁场能量。</p>
<p><strong>【解答】</strong> (1) 选取半径为 <span class="tex-math">r\ (r_1&lt;r&lt;r_2)</span> 的环路，根据磁场的环路定理可得 <span class="tex-math tex-display">B(r)2\pi r=\mu_0I,</span> 因此 <span class="tex-math tex-display">B(r)=\frac{\mu_0I}{2\pi r}.</span></p>
<p>(2) 环形螺线管横截面的磁通量为 <span class="tex-math tex-display">\Phi=\int_{r_1}^{r_2}B(r)h\,\mathrm{d}r=\frac{\mu_0Ih}{2\pi}\log\frac{r_2}{r_1},</span> 互感系数为 <span class="tex-math tex-display">M=\frac{N\Phi}{I}=\frac{\mu_0Nh}{2\pi}\log\frac{r_2}{r_1}.</span></p>
<p>(3) 环形螺线管内部的磁能密度为 <span class="tex-math tex-display">u_m(r)=\frac{B(r)^2}{2\mu_0}=\frac{\mu_0I^2}{8\pi^2r^2},</span> 环形螺线管内部的磁场能量为 <span class="tex-math tex-display">W=\int_{r_1}^{r_2}u_m(r)2\pi rh\,\mathrm{d}r=\frac{\mu_0I^2h}{4\pi}\log\frac{r_2}{r_1}.</span></p>
</div>

## 四、【共 15 分】

<div class="exam-body" v-pre>
<p>如右边的图所示，电容器由两块圆形导体板构成，两块导体板的面积均为 <span class="tex-math">A</span>，它们之间的距离为 <span class="tex-math">d</span>，现在让左边的导体板带上 <span class="tex-math">q=q_0\sin\omega t</span> 的电荷量，其中 <span class="tex-math">q_0,\omega</span> 是常数。</p>
<p>(1) 求两块导体板之间的位移电流 <span class="tex-math">\mathbf{J}_D</span>。</p>
<p>(2) 求两块导体板之间的磁感应强度。</p>
<p>(3) 求流入电容器的功率。</p>
<p><strong>【解答】</strong> (1) 电容器内部的电场强度为 <span class="tex-math tex-display">E=\frac{q}{\epsilon_0A}=\frac{q_0}{\epsilon_0A}\sin\omega t,</span> 位移电流为 <span class="tex-math tex-display">J_D=\epsilon_0\frac{\partial E}{\partial t}=\frac{q_0\omega}{A}\cos\omega t.</span></p>
<p>(2) 选取半径为 <span class="tex-math">r\ (r&lt;\sqrt{A/\pi})</span> 的环路，根据 Maxwell 方程组可得 <span class="tex-math tex-display">B(r)2\pi r=\mu_0J_D\pi r^2,</span> 因此 <span class="tex-math tex-display">B(r)=\frac12\mu_0J_Dr=\frac{\mu_0q_0\omega r}{2A}\cos\omega t,</span></p>
<p>(3) 电容器的电容为 <span class="tex-math tex-display">C=\frac{\epsilon_0A}{d},</span> 电容器储存的能量为 <span class="tex-math tex-display">W=\frac{q^2}{2C}=\frac{q_0^2d}{2\epsilon_0A}\sin^2\omega t,</span> 流入电容器的功率为 <span class="tex-math tex-display">P=\frac{\mathrm{d}W}{\mathrm{d}t}=\frac{q_0^2d\omega}{2\epsilon_0A}\sin 2\omega t.</span></p>
</div>

## 五、【共 15 分】

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：整理者注：原题目有表述问题，无法作答，整理者修改了一下题目）</span></p>
<p>在真空中，可能存在磁场满足 <span class="tex-math">\operatorname{curl}\mathbf{B}(x,y,z,t)=a\mathbf{B}(x,y,z,t)</span>，<span class="tex-math">\mathbf{B}(x,y,z,t)</span> 是在时刻 <span class="tex-math">t</span> 时 <span class="tex-math">\mathbf{r}=(x,y,z)</span> 处的磁感应强度，<span class="tex-math">a&gt;0</span>。</p>
<p>(1) 证明这样的磁场满足 Maxwell 方程组。</p>
<p>(2) 「无法作答」请在平面直角坐标系中，构建出一种满足题目情况的磁场。</p>
<p><strong>【解答】</strong> (1) 因为 <span class="tex-math">\operatorname{div}\circ\operatorname{curl}\equiv 0</span>，对 <span class="tex-math">\operatorname{curl}\mathbf{B}=a\mathbf{B}</span> 的两边求散度可得 <span class="tex-math tex-display">a\operatorname{div}\mathbf{B}=0,</span> 因此 <span class="tex-math tex-display">\operatorname{div}\mathbf{B}=0.</span></p>
<p>(2) 根据 Maxwell 方程组 <span class="tex-math tex-display">\operatorname{curl}\mathbf{B}=\frac{1}{c^2}\frac{\partial\mathbf{E}}{\partial t},\qquad
\operatorname{curl}\mathbf{E}=-\frac{\partial\mathbf{B}}{\partial t},</span> 「在真空中，电流密度 <span class="tex-math">\mathbf{J}\equiv 0</span>」</p>
<p>因此 <span class="tex-math tex-display">a\mathbf{B}=\frac{1}{c^2}\frac{\partial\mathbf{E}}{\partial t},</span> 两边求旋度得 <span class="tex-math tex-display">a\operatorname{curl}\mathbf{B}=\frac{1}{c^2}\operatorname{curl}\left(\frac{\partial\mathbf{E}}{\partial t}\right)=\frac{1}{c^2}\frac{\partial(\operatorname{curl}\mathbf{E})}{\partial t}=-\frac{1}{c^2}\frac{\partial^2\mathbf{B}}{\partial t^2},</span> 因此 <span class="tex-math tex-display">a^2\mathbf{B}=-\frac{1}{c^2}\frac{\partial^2\mathbf{B}}{\partial t^2},</span> 令 <span class="tex-math">\mathbf{B}(x,y,z,t)=\mathbf{F}(x,y,z)g(t)</span>，其中 <span class="tex-math">\mathbf{F}(x,y,z)\neq 0</span>，可得 <span class="tex-math tex-display">a^2\mathbf{F}(x,y,z)g(t)=-\frac{1}{c^2}\mathbf{F}(x,y,z)g''(t),</span> <span class="tex-math tex-display">g''(t)+(ac)^2g(t)=0,</span> <span class="tex-math tex-display">g(t)=C_1\mathrm{e}^{\mathrm{i}act}+C_2\mathrm{e}^{-\mathrm{i}act},</span> 其中 <span class="tex-math">C_1,C_2</span> 均为常数。</p>
<p>令 <span class="tex-math tex-display">g(t)=\mathrm{e}^{-\mathrm{i}act},</span> 因为 <span class="tex-math">\operatorname{curl}\mathbf{B}=a\mathbf{B}</span>，<span class="tex-math">\operatorname{div}\mathbf{B}=0</span>，所以 <span class="tex-math tex-display">\operatorname{curl}\mathbf{F}=a\mathbf{F},\qquad \operatorname{div}\mathbf{F}=0,</span> 而 <span class="tex-math">\operatorname{curl}\circ\operatorname{curl}=\operatorname{grad}\circ\operatorname{div}-\Delta</span>，对 <span class="tex-math">\operatorname{curl}\mathbf{F}=a\mathbf{F}</span> 的两边求旋度可得 <span class="tex-math tex-display">\operatorname{grad}\circ\operatorname{div}\mathbf{F}-\Delta\mathbf{F}=a\operatorname{curl}\mathbf{F},</span> 因此 <span class="tex-math tex-display">-\Delta\mathbf{F}=a\operatorname{curl}\mathbf{F}=a^2\mathbf{F},\qquad \Delta\mathbf{F}+a^2\mathbf{F}=0,</span> 令 <span class="tex-math">\mathbf{F}=(F_1,F_2,F_3)</span>，可得 <span class="tex-math tex-display">\begin{cases}
\Delta F_1+a^2F_1=0,\\
\Delta F_2+a^2F_2=0,\\
\Delta F_3+a^2F_3=0,
\end{cases}</span> 可得 <span class="tex-math tex-display">\begin{cases}
F_1=F_{10}\mathrm{e}^{\mathrm{i}a_{11}x}\mathrm{e}^{\mathrm{i}a_{12}y}\mathrm{e}^{\mathrm{i}a_{13}z},\\
F_2=F_{20}\mathrm{e}^{\mathrm{i}a_{21}x}\mathrm{e}^{\mathrm{i}a_{22}y}\mathrm{e}^{\mathrm{i}a_{23}z},\\
F_3=F_{30}\mathrm{e}^{\mathrm{i}a_{31}x}\mathrm{e}^{\mathrm{i}a_{32}y}\mathrm{e}^{\mathrm{i}a_{33}z},
\end{cases}</span> 其中 <span class="tex-math">F_{10},F_{20},F_{30},a_{11},\dots,a_{33}</span> 均为常数，并且满足 <span class="tex-math tex-display">\begin{cases}
a_{11}^2+a_{12}^2+a_{13}^2=a^2,\\
a_{21}^2+a_{22}^2+a_{23}^2=a^2,\\
a_{31}^2+a_{32}^2+a_{33}^2=a^2,
\end{cases}</span> 代入 <span class="tex-math">\operatorname{curl}\mathbf{F}=a\mathbf{F}</span>，可得 <span class="tex-math tex-display">\begin{cases}
a_{11}=a_{21}=a_{31},\\
a_{12}=a_{22}=a_{32},\\
a_{13}=a_{23}=a_{33},
\end{cases}</span> 否则指数项无法抵消。令这三行分别等于 <span class="tex-math">a_1,a_2,a_3</span>，因此 <span class="tex-math tex-display">a_1^2+a_2^2+a_3^2=a^2,</span> <span class="tex-math">F_1,F_2,F_3</span> 可以化为 <span class="tex-math tex-display">\begin{cases}
F_1=F_{10}\mathrm{e}^{\mathrm{i}a_1x}\mathrm{e}^{\mathrm{i}a_2y}\mathrm{e}^{\mathrm{i}a_3z},\\
F_2=F_{20}\mathrm{e}^{\mathrm{i}a_1x}\mathrm{e}^{\mathrm{i}a_2y}\mathrm{e}^{\mathrm{i}a_3z},\\
F_3=F_{30}\mathrm{e}^{\mathrm{i}a_1x}\mathrm{e}^{\mathrm{i}a_2y}\mathrm{e}^{\mathrm{i}a_3z},
\end{cases}</span> 代入 <span class="tex-math">\operatorname{curl}\mathbf{F}=a\mathbf{F}</span>，可得 <span class="tex-math tex-display">\begin{cases}
\mathrm{i}(a_2F_{30}-a_3F_{20})=aF_{10},\\
\mathrm{i}(a_3F_{10}-a_1F_{30})=aF_{20},\\
\mathrm{i}(a_1F_{20}-a_2F_{10})=aF_{30},
\end{cases}</span> 为了简化计算，令 <span class="tex-math tex-display">a_1=a_2=a_3=\frac{a}{\sqrt3},</span> 可得 <span class="tex-math tex-display">\begin{cases}
\mathrm{i}(F_{30}-F_{20})=\sqrt3F_{10},\\
\mathrm{i}(F_{10}-F_{30})=\sqrt3F_{20},\\
\mathrm{i}(F_{20}-F_{10})=\sqrt3F_{30},
\end{cases}</span> 可得 <span class="tex-math tex-display">\begin{cases}
F_{10}=A,\\
F_{20}=A\mathrm{e}^{2\pi\mathrm{i}/3},\\
F_{30}=A\mathrm{e}^{4\pi\mathrm{i}/3},
\end{cases}</span> 其中 <span class="tex-math">A</span> 是一个常数。因此 <span class="tex-math tex-display">\begin{cases}
F_1=A\mathrm{e}^{\mathrm{i}a(x+y+z)/\sqrt3},\\
F_2=A\mathrm{e}^{2\pi\mathrm{i}/3}\mathrm{e}^{\mathrm{i}a(x+y+z)/\sqrt3},\\
F_3=A\mathrm{e}^{4\pi\mathrm{i}/3}\mathrm{e}^{\mathrm{i}a(x+y+z)/\sqrt3},
\end{cases}</span> 代入 <span class="tex-math">\mathbf{B}(x,y,z,t)=\mathbf{F}(x,y,z)g(t)</span>，可得 <span class="tex-math tex-display">\begin{cases}
B_1=A\mathrm{e}^{\mathrm{i}a((x+y+z)/\sqrt3-ct)},\\
B_2=A\mathrm{e}^{2\pi\mathrm{i}/3}\mathrm{e}^{\mathrm{i}a((x+y+z)/\sqrt3-ct)},\\
B_3=A\mathrm{e}^{4\pi\mathrm{i}/3}\mathrm{e}^{\mathrm{i}a((x+y+z)/\sqrt3-ct)},
\end{cases}</span> 这个是方程 <span class="tex-math">\operatorname{curl}\mathbf{B}=a\mathbf{B}</span> 其中一个解。</p>
</div>

## 六、【共 15 分】

<div class="exam-body" v-pre>
<p>如图所示，导体球壳的半径为 <span class="tex-math">R</span>，北极点与南极点均连接一根无限长直导线，电流从南极点连接的无限长直导线流入，从北极点连接的无限长直导线流出。</p>
<p>(1) 求球壳上任意一点的电流密度。</p>
<p>(2) 求赤道面上任意一点附近的磁感应强度。</p>
<p>(3) 已知球内部的磁感应强度处处为 <span class="tex-math">0</span>。根据边界条件，求球面上任意一点附近的磁感应强度。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2022-fall-final-c-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 令 <span class="tex-math">U=(0,\pi)\times(0,2\pi)\subseteq\mathbb{R}^2</span>，定义映射 <span class="tex-math">X:U\to\mathbb{R}^3</span> 满足 <span class="tex-math tex-display">X(\phi,\theta)=R(\sin\phi\cos\theta,\sin\phi\sin\theta,\cos\phi),</span> <span class="tex-math">X</span> 是浸入。因此，球上的任意一点都可以用两个变量 <span class="tex-math">(\phi,\theta)</span> 表示，如图所示。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2022-fall-final-c-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
<p>(1) 选取区域 <span class="tex-math tex-display">A=\{(\phi,\theta):\phi\equiv\phi_0,\ \theta\in(0,2\pi)\}\subseteq U,</span> <span class="tex-math">X(A)</span> 的长度为 <span class="tex-math tex-display">L(A)=2\pi R\sin\phi_0,</span> 因此，<span class="tex-math">X(\phi_0,\theta)</span> 的电流密度为 <span class="tex-math tex-display">J(\phi_0,\theta)=\frac{I}{L(A)}=\frac{I}{2\pi R\sin\phi_0}.</span></p>
<p>(2) 原解答直接认为赤道面附近的磁感应强度没有 <span class="tex-math">z</span> 方向分量，根据环路定理 <span class="tex-math tex-display">B\,2\pi R=\mu_0I,\qquad B=\frac{\mu_0I}{2\pi R}.</span></p>
<p>(3) 定义 <span class="tex-math">\hat\phi</span> 方向为 <span class="tex-math">\phi</span> 增大的方向，<span class="tex-math">\hat\theta</span> 方向为 <span class="tex-math">\theta</span> 增大的方向，1 记为导体外部，2 记为导体内部。</p>
<p>因为 <span class="tex-math">\operatorname{div}\mathbf{B}\equiv 0</span>，所以在边界两侧，<span class="tex-math">B_1^\perp=B_2^\perp</span>，所以 <span class="tex-math">B_1^\perp\equiv 0</span>，只需要考虑平行于球面的分量。</p>
<p>因为 <span class="tex-math">\operatorname{curl}\mathbf{B}=\mu_0\mathbf{J}</span>「此题与位移电流无关」，所以在边界两侧，<span class="tex-math">B_1^\top-B_2^\top=\mu_0J</span>，其中 <span class="tex-math">J</span> 是面电流密度垂直于纸面的分量，所以 <span class="tex-math">B_1^\top=\mu_0J</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2022-fall-final-c-with-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
<p><span class="exam-note">（注：原解答注：图片标注有误，应该是“球壳外部”“球壳内部”）</span></p>
<p>如左图所示，因为面电流密度垂直于纸面的分量为 <span class="tex-math">0</span>，可以得出在导体外部，磁感应强度在 <span class="tex-math">\hat\phi</span> 方向的分量为 <span class="tex-math">0</span>，即 <span class="tex-math tex-display">B_1^\phi\equiv 0,</span> 如右图所示，因为面电流密度垂直于纸面的分量为 <span class="tex-math">J=\dfrac{I}{2\pi R\sin\phi}</span>，可以得出在导体外部，磁感应强度在 <span class="tex-math">\hat\theta</span> 方向的分量为 <span class="tex-math">\mu_0J</span>，即 <span class="tex-math tex-display">B_1^\theta=\mu_0J=\frac{\mu_0I}{2\pi R\sin\phi},</span> 因此，<span class="tex-math">X(\phi,\theta)</span> 附近的磁感应强度为 <span class="tex-math tex-display">B(\phi,\theta)=\sqrt{(B_1^\phi)^2+(B_1^\theta)^2}=\frac{\mu_0I}{2\pi R\sin\phi}.</span></p>
</div>

## 七、【共 15 分】

<div class="exam-body" v-pre>
<p>圆盘的半径为 <span class="tex-math">a</span>，厚度为 <span class="tex-math">d</span>。部分区域有磁场分布，方向垂直于圆盘，大小为 <span class="tex-math tex-display">B=\begin{cases}
B_0+\lambda t, &amp; 0\le r&lt;R,\\
0, &amp; R\le r\le a,
\end{cases}</span> 其中 <span class="tex-math">r</span> 是圆盘上的任意一点与圆心之间的距离，<span class="tex-math">R</span> 是常数，<span class="tex-math">R&lt;a</span>。</p>
<p>(1) 如果圆盘是导体，求圆盘上任意一点的电场强度。</p>
<p>(2) 如果圆盘是导体，电导率为 <span class="tex-math">\sigma</span>，求圆盘耗散的焦耳热总功率。</p>
<p>(3) 如果圆盘是绝缘体，并均匀分布电荷，其中电荷密度为 <span class="tex-math">\rho</span>，圆盘的质量为 <span class="tex-math">m</span>，求圆盘在任意时刻 <span class="tex-math">t_0</span> 的角速度。</p>
<p><strong>【解答】</strong> (1) 根据电磁感应定律可得</p>
<p>I. 当 <span class="tex-math">0\le r&lt;R</span> 时 <span class="tex-math tex-display">E(r)2\pi r=-\frac{\partial B}{\partial t}\pi r^2,\qquad E(r)=-\frac r2\lambda,</span></p>
<p>II. 当 <span class="tex-math">R\le r\le a</span> 时 <span class="tex-math tex-display">E(r)2\pi r=-\frac{\partial B}{\partial t}\pi R^2,\qquad E(r)=-\frac{R^2}{2r}\lambda.</span></p>
<p>(2) 焦耳热功率密度为 <span class="tex-math tex-display">p=\frac{J^2}{\sigma}=\sigma E^2,</span> 圆盘耗散的焦耳热总功率为 <span class="tex-math tex-display">\begin{aligned}
P&amp;=\int_0^a p(2\pi rd)\,\mathrm{d}r=2\pi\lambda^2\sigma d\left(\int_0^R\left(-\frac r2\right)^2r\,\mathrm{d}r+\int_R^a\left(-\frac{R^2}{2r}\right)^2r\,\mathrm{d}r\right)\\
&amp;=\frac18\pi\lambda^2\sigma R^4d\left(1+4\log\frac aR\right).
\end{aligned}</span></p>
<p>(3) 内半径与外半径分别为 <span class="tex-math">r,r+\mathrm{d}r</span> 的圆环带电量为 <span class="tex-math tex-display">\mathrm{d}q=\rho(2\pi rd)\,\mathrm{d}r,</span> 受到的电场力力矩为 <span class="tex-math tex-display">\mathrm{d}\tau=rE\,\mathrm{d}q=\begin{cases}
-(\pi\rho\lambda d)r^3\,\mathrm{d}r, &amp; 0\le r&lt;R,\\
-(\pi\rho\lambda R^2d)r\,\mathrm{d}r, &amp; R\le r\le a,
\end{cases}</span> 圆盘受到的总力矩为 <span class="tex-math tex-display">\tau=\int_0^R-(\pi\rho\lambda d)r^3\,\mathrm{d}r+\int_R^a-(\pi\rho\lambda dR^2)r\,\mathrm{d}r=-\frac14\pi\rho\lambda R^2d(2a^2-R^2),</span> 圆盘的转动惯量为 <span class="tex-math tex-display">I=\frac12ma^2,</span> 因此，圆盘的角加速度为 <span class="tex-math tex-display">\dot\omega=\frac{\tau}{I}=\left(\frac{R^2}{2a^2}-1\right)\frac{\pi\rho\lambda R^2d}{m},</span> 圆盘在任意时刻 <span class="tex-math">t_0</span> 的角速度为 <span class="tex-math tex-display">\omega=\dot\omega t_0=\left(\frac{R^2}{2a^2}-1\right)\frac{\pi\rho\lambda R^2dt_0}{m}.</span></p>
</div>
