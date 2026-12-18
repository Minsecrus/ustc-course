---
title: "2021 年秋季学期理论力学第二次期中试卷（袁业飞班）及参考解答"
---

# 2021 年秋季学期理论力学第二次期中试卷（袁业飞班）及参考解答

<div class="exam-links">

阅读：[试题](/physics/theoretical-mechanics/2021-fall-midterm2-yyf) / [答案](/physics/theoretical-mechanics/2021-fall-midterm2-yyf-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2021-fall-midterm2-yyf-with-answers.pdf) · [⬇️ 下载 PDF（113 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2021-fall-midterm2-yyf-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2021-fall-midterm2-yyf/2021-fall-midterm2-yyf.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2021-fall-midterm2-yyf-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2021-fall-midterm2-yyf-2.pdf)

</div>

<div class="exam-body" v-pre>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2021-fall-midterm2-yyf-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p><span>图 1：第 3 题：粒子分别入射到半无限大平面吸引势场以及球形吸引势场中。第 4 题：耦合双单摆。</span></p>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>诺特（Noether）定理（20 分）</strong>。质量为 <span class="tex-math">m</span>，带电量为 <span class="tex-math">e</span> 的电荷在均匀磁场中运动，磁场方向为 <span class="tex-math">z</span> 方向，磁场强度为 <span class="tex-math">B</span>，则该电荷的拉格朗日量为： <span class="tex-math tex-display">L=\frac12 m\left(\dot x^2+\dot y^2+\dot z^2\right)+\frac{eB}{2c}\left(x\dot y-y\dot x\right).</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>说明该系统沿着任一方向平行移动都保持不变，并找到相应的运动积分；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>说明该系统存在沿着 <span class="tex-math">z</span> 轴转动的对称性，并找到相应的运动积分。</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="tex-math tex-display">p_x=\frac{\partial L}{\partial\dot x}=m\dot x-\frac{eB}{2c}y,\quad
p_y=\frac{\partial L}{\partial\dot y}=m\dot y+\frac{eB}{2c}x,\quad
p_z=\frac{\partial L}{\partial\dot z}=m\dot z</span> (a) 作如下操作：沿着任一方向 <span class="tex-math">(\alpha,\beta,\gamma)</span> 平行移动，即： <span class="tex-math tex-display">x_\epsilon=x+\alpha\epsilon,\quad y_\epsilon=y+\beta\epsilon,\quad z_\epsilon=z+\gamma\epsilon</span> 因此： <span class="tex-math tex-display">\delta x=\alpha,\quad \delta y=\beta,\quad \delta z=\gamma,\quad \delta\dot x=\delta\dot y=\delta\dot z=0</span> 在此平行移动操作下， <span class="tex-math tex-display">\delta L=\frac{d}{dt}\frac{eB}{2c}\left(\alpha y-\beta x\right)\equiv\frac{d}{dt}l</span> 最终 Noether 荷为： <span class="tex-math tex-display">Q=p_x\delta x+p_y\delta y+p_z\delta z-l=\left(m\dot x-\frac{eB}{c}y\right)\alpha+\left(m\dot y+\frac{eB}{c}x\right)\beta+m\dot z\gamma</span> 因为 <span class="tex-math">(\alpha,\beta,\gamma)</span> 任意，因此： <span class="tex-math tex-display">m\dot x-\frac{eB}{c}y=const.,\quad m\dot y+\frac{eB}{c}x=const.,\quad m\dot z=const.</span> (b) 绕 <span class="tex-math">z</span> 轴作转动操作，即： <span class="tex-math tex-display">x_\epsilon=x\cos\epsilon+y\sin\epsilon,\quad y_\epsilon=-x\sin\epsilon+y\cos\epsilon,\quad z_\epsilon=z</span> 则： <span class="tex-math tex-display">\delta x=y,\quad\delta y=-x,\quad\delta z=0;\quad \delta\dot x=\dot y,\quad\delta\dot y=-\dot x,\quad\delta\dot z=0.</span> 易证，在此转动操作下， <span class="tex-math tex-display">\delta L=m(\dot x\delta\dot x+\dot y\delta\dot y+\dot z\delta\dot z)+\frac{eB}{2c}\left(\delta x\dot y+x\delta\dot y-\delta y\dot x-y\delta\dot x\right)=0</span> 最终 Noether 荷为： <span class="tex-math tex-display">Q=p_x\delta x+p_y\delta y+p_z\delta z=m(x\dot y-x\dot y)-\frac{eB}{2c}(x^2+y^2)</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>有心力场中的运动（20 分）</strong>。讨论质量为 <span class="tex-math">m</span> 的检验粒子在三维的谐振子势场中运动。势能函数为： <span class="tex-math tex-display">V(r)=\frac12 m\omega^2r^2</span> 根据系统的对称性，请采用球坐标求解如下的问题。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>试通过积分形式的轨道方程，得到粒子的轨道方程为： <span class="tex-math tex-display">\frac{L^2}{mE}\frac{1}{r^2}=1+\sqrt{1-\frac{\omega^2L^2}{E^2}}\cos 2\left(\theta-\theta_0\right)</span> 其中 <span class="tex-math">E,L</span> 为能量和角动量。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>试说明该轨道为几何中心为力心 <span class="tex-math">(r=0)</span> 的椭圆轨道，并证明： <span class="tex-math tex-display">E=\frac12 m\omega^2(a^2+b^2),\quad L=m\omega ab</span> 其中 <span class="tex-math">a,b</span> 为椭圆的半长轴和半短轴。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>证明轨道周期为：<span class="tex-math">T=2\pi/\omega</span>，并通过积分轨道公式，得到 <span class="tex-math">r=r(t)</span> 的表达式如下： <span class="tex-math tex-display">r^2=\frac{E}{m\omega^2}\left[1-\sqrt{1-\frac{\omega^2L^2}{E^2}}\cos 2\omega\left(t-t_0\right)\right]</span></p>
</dd>
</dl>
<p><strong>附：可能用到的积分：</strong><span class="tex-math">\displaystyle\int^x\frac{dx'}{\sqrt{a^2-x'^2}}=-\cos^{-1}\left(\frac{x}{a}\right)</span><strong>。令 <span class="tex-math">x'=a\cos\Theta</span>，很容易得到该积分。</strong></p>
<p><strong>【解答】</strong> (a) <span class="tex-math tex-display">\theta-\theta_0=\int_{r_0}^{r}\frac{dr}{r^2\sqrt{\frac{2mE}{L^2}-\frac{1}{r^2}-\frac{2mV(r)}{L^2}}}
=\int_{r_0}^{r}\frac{dr}{r^2\sqrt{\frac{2mE}{L^2}-\frac{1}{r^2}-\frac{m^2\omega^2r^2}{L^2}}}</span> 令：<span class="tex-math">u=1/r</span>， <span class="tex-math tex-display">\begin{aligned}
\theta-\theta_0&amp;=-\int_{u_0}^{u}\frac{u\,du}{\sqrt{\frac{2mE}{L^2}u^2-u^4-\frac{m^2\omega^2}{L^2}}}\\
&amp;=-\int_{u_0}^{u}\frac{u\,du}{\sqrt{\frac{m^2E^2}{L^4}\left(1-\frac{\omega^2L^2}{E^2}\right)-\left(u^2-\frac{mE}{L^2}\right)^2}}
\end{aligned}</span> 令： <span class="tex-math tex-display">u^2-\frac{mE}{L^2}=\frac{mE}{L^2}\sqrt{1-\frac{\omega^2L^2}{E^2}}\cos\Theta</span> 易得： <span class="tex-math tex-display">\theta-\theta_0=\frac12(\Theta-\Theta_0)</span> 因此： <span class="tex-math tex-display">u^2-\frac{mE}{L^2}=\frac{mE}{L^2}\sqrt{1-\frac{\omega^2L^2}{E^2}}\cos 2(\theta-\theta_0)</span> 注意，其中 <span class="tex-math">\Theta_0</span> 已经吸收到 <span class="tex-math">\theta_0</span> 中去了。进一步整理得： <span class="tex-math tex-display">\frac{L^2}{mE}\frac{1}{r^2}=1+\sqrt{1-\frac{\omega^2L^2}{E^2}}\cos 2(\theta-\theta_0)</span> (b) 在上式中，令： <span class="tex-math tex-display">x=r\cos(\theta-\theta_0),\quad y=r\sin(\theta-\theta_0)</span> 则轨道方程改写为： <span class="tex-math tex-display">\frac{L^2}{mE}=\left[1+\sqrt{1-\frac{\omega^2L^2}{E^2}}\right]x^2+\left[1-\sqrt{1-\frac{\omega^2L^2}{E^2}}\right]y^2</span> 显然，该方程为椭圆方程，椭圆的半长轴和半短轴分别为： <span class="tex-math tex-display">a^2=\frac{L^2/mE}{1-\sqrt{1-\omega^2L^2/E^2}},\quad
b^2=\frac{L^2/mE}{1+\sqrt{1-\omega^2L^2/E^2}}</span> 易得： <span class="tex-math tex-display">a^2b^2=\frac{L^2}{m^2\omega^2},\quad \frac{1}{a^2}+\frac{1}{b^2}=\frac{2mE}{L^2}</span> 因此： <span class="tex-math tex-display">E=\frac12 m\omega^2(a^2+b^2),\quad L=m\omega ab</span> (c) 根据开普勒第二定律，即角动量守恒定律有（<span class="tex-math">T</span> 为轨道周期）： <span class="tex-math tex-display">\frac{\pi ab}{T}=\frac{L}{2m}=\frac{m\omega ab}{2m}=\frac{\omega ab}{2}</span> 因此： <span class="tex-math tex-display">T=\frac{2\pi}{\omega}</span> <span class="tex-math tex-display">t-t_0=\int_{r_0}^{r}\frac{dr}{v}=\int_{r_0}^{r}\frac{dr}{\sqrt{\frac{2E}{m}-\frac{L^2}{m^2r^2}-\omega^2r^2}}</span> 无量纲化，即： <span class="tex-math tex-display">2\omega(t-t_0)=\int_{r_0}^{r}\frac{dr}{\sqrt{\frac{2E}{m\omega^2}-\frac{L^2}{m^2\omega^2r^2}-r^2}}
=\int_{r_0}^{r}\frac{dr}{\sqrt{(a^2+b^2)^2-\frac{a^2b^2}{r^2}-r^2}}</span> 令：<span class="tex-math">s=r^2</span>，整理得： <span class="tex-math tex-display">2\omega(t-t_0)=\int_{s_0}^{s}\frac{ds}{\sqrt{\frac14(a^2-b^2)^2-[s-\frac12(a^2+b^2)]^2}}</span> 令： <span class="tex-math tex-display">s-\frac12(a^2+b^2)=-\frac12\cos\Theta</span> 积分上式得到： <span class="tex-math tex-display">2\omega(t-t_0)=\Theta-\Theta_0</span> 因此，得到（<span class="tex-math">\Theta_0</span> 已吸收到 <span class="tex-math">t_0</span> 中）： <span class="tex-math tex-display">\begin{aligned}
r^2&amp;=\frac12(a^2+b^2)-\frac12\cos 2\omega(t-t_0)\\
&amp;=\frac{E}{m\omega^2}\left[1-\sqrt{1-\frac{\omega^2L^2}{E^2}}\cos 2\omega\left(t-t_0\right)\right]
\end{aligned}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>弹性碰撞（20 分）</strong>。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>考虑一个能量为 <span class="tex-math">E</span> 的粒子从势能为零的上半平面入射到势能为 <span class="tex-math">-V_1</span>（吸引势）的下半平面。试证明粒子的折射规律类似光的折射定律，满足： <span class="tex-math tex-display">\sin\theta_0=n\sin\theta_1</span> 其中 <span class="tex-math">\theta_0,\theta_1</span> 分别为入射角和折射角，<span class="tex-math">n=\sqrt{1+V_1/E}</span> 为等效的折射率（提示：从水平和垂直两个方向的能量和动量守恒考虑）。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>考虑粒子入射到一个球形的吸引势场（对 <span class="tex-math">r\le a</span>，<span class="tex-math">V(r)=-V_1</span>；<span class="tex-math">r&gt;a</span>，<span class="tex-math">V(r)=0</span>；）中。如果入射粒子的碰撞参数为 <span class="tex-math">b</span>，证明散射角 <span class="tex-math">\Theta</span> 与碰撞参数 <span class="tex-math">b</span> 满足如下的关系： <span class="tex-math tex-display">\frac{b^2}{a^2}=\frac{n^2\sin^2\Theta/2}{n^2+1-2n\cos\Theta/2}</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>计算粒子入射到球形吸引势场中的微分散射截面 <span class="tex-math">d\sigma/d\Omega</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (a) 水平方向的动量守恒给出： <span class="tex-math tex-display">v_0\sin\theta_0=v_1\sin\theta_1</span> 垂直方向的能量守恒给出： <span class="tex-math tex-display">E=\frac12 mv_0^2=\frac12 mv_1^2-V_1</span> 根据上两式，易得： <span class="tex-math tex-display">\frac{\sin\theta_0}{\sin\theta_1}=\frac{v_1}{v_0}=\sqrt{1+\frac{V_1}{E}}\equiv n</span> (b) 根据“折射定律”有： <span class="tex-math tex-display">\sin\theta_0=\frac{b}{a},\quad \sin\theta_1=\frac1n\sin\theta_0=\frac{b}{na}</span> 散射角 <span class="tex-math">\Theta</span> 为： <span class="tex-math tex-display">\Theta=2(\theta_0-\theta_1)</span> 即： <span class="tex-math tex-display">\begin{aligned}
\cos(\Theta/2)&amp;=\cos\theta_0\cos\theta_1+\sin\theta_0\sin\theta_1\\
&amp;-\sqrt{1-\frac{b^2}{a^2}}\sqrt{1-\frac{b^2}{n^2a^2}}+\frac{b^2}{na^2}.
\end{aligned}</span> 根据上式，整理得到： <span class="tex-math tex-display">\frac{b^2}{a^2}=\frac{n^2\sin^2\Theta/2}{n^2+1-2n\cos\Theta/2}</span> (c) 微分散射截面的定义为： <span class="tex-math tex-display">\frac{d\sigma}{d\Omega}=\frac{b}{\sin\Theta}\left|\frac{db}{d\Theta}\right|</span> 最终得到： <span class="tex-math tex-display">\frac{d\sigma}{d\Omega}=\frac{n^2a^2}{4\cos(\Theta/2)}\frac{(n\cos(\Theta/2)-1)(n-\cos(\Theta/2))}{\left(n^2+1-2n\cos(\Theta/2)\right)^2}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>微振动（20 分）</strong>。两个全同的单摆通过一个弹簧耦合在一起。单摆的摆长为 <span class="tex-math">l</span>，质量为 <span class="tex-math">m</span>。弹簧的倔强系数为 <span class="tex-math">k</span>，弹簧的原长等于两个单摆之间的距离，也就是说，两个单摆处在铅垂线方向时，就是系统的平衡位置。试求该系统微振动的频率，以及相应的简正坐标。</p>
<p><strong>【解答】</strong> 如图所示，选用 <span class="tex-math">(\theta_1,\theta_2)</span> 为广义坐标，则近似到二阶小量，系统的动能和势能分别为： <span class="tex-math tex-display">\begin{aligned}
T&amp;=\frac12 ml^2(\dot\theta_1^{\,2}+\dot\theta_2^{\,2})\\
V&amp;=\frac12 mgl(\theta_1^2+\theta_2^2)+\frac12 kl^2(\theta_1-\theta_2)^2
\end{aligned}</span> 动力学方程为： <span class="tex-math tex-display">\begin{bmatrix} ml^2 &amp; 0\\ 0 &amp; ml^2\end{bmatrix}
\begin{bmatrix}\ddot\theta_1\\ \ddot\theta_2\end{bmatrix}
+\begin{bmatrix} mgl+kl^2 &amp; -kl^2\\ -kl^2 &amp; mgl+kl^2\end{bmatrix}
\begin{bmatrix}\theta_1\\ \theta_2\end{bmatrix}=0</span> 假设试探解的形式为： <span class="tex-math tex-display">\begin{bmatrix}\theta_1\\ \theta_2\end{bmatrix}=\begin{bmatrix}c_1\\ c_2\end{bmatrix}\cos(\omega t+\varphi)</span> 代入到动力学方程中，得到本征的振动频率为： <span class="tex-math tex-display">\omega_1=\sqrt{\frac{g}{l}},\quad \omega_2=\sqrt{\frac{g}{l}+\frac{2k}{m}}</span> 以及最终的振动解为： <span class="tex-math tex-display">\begin{aligned}
\theta_1(t)&amp;=a\cos\left(\omega_1t+\varphi_1\right)+b\cos\left(\omega_2t+\varphi_2\right)\\
\theta_2(t)&amp;=a\cos\left(\omega_1t+\varphi_1\right)-b\cos\left(\omega_2t+\varphi_2\right)
\end{aligned}</span> 进一步得到简正坐标： <span class="tex-math tex-display">\begin{aligned}
a\cos\left(\omega_1t+\varphi_1\right)&amp;=\frac12\left(\theta_1+\theta_2\right)\equiv\xi_1(t)\\
b\cos\left(\omega_2t+\varphi_2\right)&amp;=\frac12\left(\theta_1-\theta_2\right)\equiv\xi_2(t)
\end{aligned}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>哈密顿力学（20 分）</strong>。在无摩擦的光滑水平面内有一半径为 <span class="tex-math">R</span>、圆心固定的圆盘，以角速度 <span class="tex-math">\omega</span> 绕圆心转动，在转盘边缘挂了一长度为 <span class="tex-math">l</span>、质量可以忽略的轻杆，杆的末端挂了一质量为 <span class="tex-math">m</span> 的小球（像个单摆）。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>写出小球 <span class="tex-math">m</span> 的哈密顿量（哈密顿函数）<span class="tex-math">H</span>；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>通过哈密顿正则方程，讨论在随着圆盘一起转动的参考系中，该小球的运动可以等价于在加速度为 <span class="tex-math">g=\omega^2R</span> 的引力场中的运动（等效原理！）。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 第一次期中考试的时候，我们得到粒子的动能： <span class="tex-math tex-display">L=T=\frac12 m\left(\dot x^2+\dot y^2\right)=\frac12 m\left[R^2\omega^2+2R\ell\omega(\omega+\dot\theta)\cos\theta+\ell^2(\omega+\dot\theta)^2\right]</span> 正则动量为： <span class="tex-math tex-display">p_\theta=\frac{\partial L}{\partial\dot\theta}=mR\ell\omega\cos\theta+m\ell^2(\omega+\dot\theta)</span> 反解得： <span class="tex-math tex-display">\dot\theta=\frac{p_\theta}{ml^2}-\left(\frac{R}{l}\cos\theta+1\right)\omega</span> 经过勒让德变换，得到系统的哈密顿量： <span class="tex-math tex-display">H=P_\theta\dot\theta-L=\frac{P_\theta^2}{2ml}-\left(\frac{R}{l}\cos\theta+1\right)\omega P_\theta+\frac12 m\omega^2R^2(\cos^2\theta-1)</span> 代入哈密顿正则方程，得到： <span class="tex-math tex-display">\begin{aligned}
\dot\theta&amp;=\frac{\partial H}{\partial p_\theta}=\frac{p_\theta}{ml^2}-\left(\frac{R}{l}\cos\theta+1\right)\omega\\
\dot p_\theta&amp;=-\frac{\partial H}{\partial\theta}=-mR\omega^2l\sin\theta-mR\omega l\sin\theta\,\dot\theta
\end{aligned}</span> 两式联立得： <span class="tex-math tex-display">ml^2\ddot\theta=-mR\omega^2l\sin\theta</span> 次方程与单摆运动方程一致，等价的重力加速度为： <span class="tex-math tex-display">g=R\omega^2</span></p>
</dd>
</dl>
</div>
