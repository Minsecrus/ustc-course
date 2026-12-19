---
title: "2022 年春季学期力学（B）期末试卷（A 卷）及参考解答"
---

# 2022 年春季学期力学（B）期末试卷（A 卷）及参考解答

<div class="exam-links">

[试题](/physics/mechanics/2022-spring-final-b) / [答案](/physics/mechanics/2022-spring-final-b-answers) / **试题+答案** · [下载 PDF（138 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/mechanics/pdf/2022-spring-final-b-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/mechanics/latex/2022-spring-final-b/2022-spring-final-b.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>说明：</strong>共八道大题。本次考试允许携带一张写满笔记的 A4 纸。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>在地球上纬度为 <span class="tex-math">\varphi</span> 的实验室中做傅科摆实验。单摆的振动角频率为 <span class="tex-math">\omega</span>，地球自西向东转动的角频率为 <span class="tex-math">\Omega</span>（<span class="tex-math">\Omega\ll\omega</span>）。如图取实验室参考系里北方向（N）为 <span class="tex-math">y</span> 方向，东方向为 <span class="tex-math">x</span> 方向。</p>
<dl class="exam-list">
<dt><span>（a）</span></dt>
<dd>
<p>（7 分）并简要分析 <span class="tex-math">x</span> 和 <span class="tex-math">y</span> 方向傅科摆的受力情况。</p>
</dd>
<dt><span>（b）</span></dt>
<dd>
<p>（5 分）简述傅科摆的实验现象。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/mechanics/2022-spring-final-b-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> （a）科里奥利力：<span class="tex-math">F_c=2m\dot{\vec x}\times\vec\Omega+2m\dot{\vec y}\times\vec\Omega</span>。</p>
<p>其在 <span class="tex-math">xy</span> 平面的分量为：<span class="tex-math">F_{c,xy}=2m\vec\Omega\dot y\sin\varphi\,\hat x-2m\vec\Omega\dot x\sin\varphi\,\hat y</span>。（3 分）</p>
<p>单摆回复力为：<span class="tex-math">F_0=-m\omega^2x\hat x-m\omega^2y\hat y</span>。（3 分）</p>
<p>合力为：<span class="tex-math">F_x=\bigl(2m\vec\Omega\dot y\sin\varphi-m\omega^2x\bigr)\hat x-\bigl(2m\vec\Omega\dot x\sin\varphi+m\omega^2y\bigr)\hat y</span>。（1 分）</p>
<p>（b）在这个力的作用下，单摆的振动平面会在 <span class="tex-math">xy</span> 平面发生转动。（3 分）其转动角速度为 <span class="tex-math">\Omega\sin\varphi</span>。（2 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10 分）螺线划规，如图所示，杆 <span class="tex-math">AC</span> 和曲柄 <span class="tex-math">DF</span> 铰接，并穿过固定于点 <span class="tex-math">B</span> 的套筒。取点 <span class="tex-math">B</span> 为极坐标的极点，直线 <span class="tex-math">BF</span> 为极轴，已知极角 <span class="tex-math">\theta=kt</span>（<span class="tex-math">k</span> 为常数），<span class="tex-math">BF=DF=a</span>，<span class="tex-math">DE=b</span>。试求点 <span class="tex-math">E</span> 的极坐标形式的运动方程，轨迹方程，以及速度和加速度的大小。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/mechanics/2022-spring-final-b-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 点 <span class="tex-math">E</span> 的运动方程为 <span class="tex-math tex-display">\begin{align*}
\theta&amp;=kt,\\
r&amp;=BD+DE=2a\cos\theta+b=2a\cos kt+b \tag*{（2 分）}
\end{align*}</span> 轨迹方程 <span class="tex-math tex-display">r=2a\cos\theta+b \tag*{（2 分）}</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/mechanics/2022-spring-final-b-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p>速度 <span class="tex-math tex-display">\begin{align*}
v_r&amp;=\dot r=-2ak\sin kt,\\
v_\theta&amp;=r\dot\theta=k(2a\cos kt+b),\\
v&amp;=\sqrt{v_r^2+v_\theta^2}=k\sqrt{4a^2+b^2+4ab\cos kt} \tag*{（3 分）}
\end{align*}</span> 加速度 <span class="tex-math tex-display">\begin{align*}
a_r&amp;=\ddot r-r\dot\theta^2=-2ak^2\cos kt-k^2(2a\cos kt+b)=-4ak^2\cos kt-k^2b,\\
a_\theta&amp;=2\dot r\dot\theta+r\ddot\theta=2k\dot r=-4ak^2\sin kt,\\
a&amp;=\sqrt{a_r^2+a_\theta^2}=k^2\sqrt{16a^2+b^2+8ab\cos kt} \tag*{（3 分）}
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10 分）（1）一个球形物体以角速度 <span class="tex-math">\omega</span> 转动，如果仅有引力阻碍球的离心分解，此物体的最小密度是多少？由此估算巨蟹座中转数为每秒 30 转的脉冲星的最小密度。这脉冲星是我国在 1054 年就观察到的超新星爆的结果。（2）如果脉冲星的质量与太阳的质量相当（<span class="tex-math">\approx2\times10^{30}\,\mathrm{kg}</span> 或 <span class="tex-math">3\times10^5M_e</span>，<span class="tex-math">M_e</span> 为地球质量），此脉冲星的最大可能半径是多少？（3）若脉冲星的密度与核物质相当，它的半径是多少？核物质密度约为 <span class="tex-math">1.2\times10^{17}\,\mathrm{kg/m^3}</span>。</p>
<p><strong>【解答】</strong> （1）设此球体半径为 <span class="tex-math">R</span>，质量为 <span class="tex-math">m</span>。考虑球体赤道上的质元 <span class="tex-math">\Delta m</span>，它所受到的离心惯性力最大 <span class="tex-math">f^*=\Delta m\omega^2R</span>，若不被分解，它所受到的引力至少等于离心惯性力，即 <span class="tex-math tex-display">\begin{align*}
&amp;Gm\Delta m/R^2=\Delta m\omega^2R \qquad\text{（2 分）}\\
&amp;\therefore\ m=\omega^2R^3/G \qquad\text{（1 分）}
\end{align*}</span> 而 <span class="tex-math">m=4\pi R^3\rho/3</span>，代入上式，可求得， <span class="tex-math tex-display">\rho=\frac{3\omega^2}{4\pi G} \tag*{（1 分）}</span> 脉冲星的最小密度 <span class="tex-math tex-display">\rho=\frac{3\times(30\times2\pi)^2}{4\pi\times6.51\times10^{-11}}\approx1.3\times10^{14}\,\mathrm{kg/m^3} \tag*{（2 分）}</span> <span class="exam-errata">（勘误：原文引力常量写作 <span class="tex-math">6.51\times10^{-11}</span>，通常取 <span class="tex-math">G=6.67\times10^{-11}\,\mathrm{N\cdot m^2/kg^2}</span>，结果约为 <span class="tex-math">1.27\times10^{14}\,\mathrm{kg/m^3}</span>）</span></p>
<p>（2）据密度公式，<span class="tex-math">m=\rho V=4\pi R^3\rho/3</span>，<span class="tex-math">\therefore R^3=3m/(4\pi\rho)</span>， <span class="tex-math tex-display">R=\sqrt[3]{3\times2\times10^{30}/(4\times3.14\times1.3\times10^{14})}=1.5\times10^2\,\mathrm{km} \tag*{（2 分）}</span> （3） <span class="tex-math tex-display">R=\sqrt[3]{3\times2\times10^{30}/(4\times3.14\times1.2\times10^{17})}=16\,\mathrm{km} \tag*{（2 分）}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（18 分）在固定斜面的 <span class="tex-math">O</span> 点上方 <span class="tex-math">h=1.60\,\mathrm{m}</span> 处有一小球从静止自由落下。已知斜面是光滑的，倾角为 <span class="tex-math">\theta=15^\circ</span>，小球与斜面法向碰撞恢复系数为 <span class="tex-math">e=0.60</span>，忽略空气阻力。试求：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>小球碰后达到的最高点与 <span class="tex-math">O</span> 点的高度差 <span class="tex-math">h_{\max}</span>。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>设小球碰后落在斜面上 <span class="tex-math">P</span> 点，则 <span class="tex-math">O</span> 点与 <span class="tex-math">P</span> 点的距离 <span class="tex-math">S</span> 是多少？</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>小球与斜面碰撞后，其机械能损失的百分数是多少？</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/mechanics/2022-spring-final-b-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> （1）如图，取直角坐标 <span class="tex-math">Oxy</span> 及 <span class="tex-math">Ox'y'</span>，<span class="tex-math">x</span> 轴沿斜面切向，<span class="tex-math">y</span> 轴沿斜面法向，<span class="tex-math">x'</span> 轴为水平方向，<span class="tex-math">y'</span> 轴为竖直方向，原点 <span class="tex-math">O</span> 为碰撞点。设碰前小球速度为 <span class="tex-math">v_1</span>，碰后为 <span class="tex-math">v_2</span>，设 <span class="tex-math">v_2</span> 与 <span class="tex-math">y</span> 轴夹角为 <span class="tex-math">\theta'</span>，<span class="tex-math">v_2</span> 与 <span class="tex-math">x'</span> 轴夹角为 <span class="tex-math">\alpha</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/mechanics/2022-spring-final-b-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
<p>小球碰前速度为 <span class="tex-math tex-display">v_1=\sqrt{2gh} \tag*{（1 分）}</span> <span class="tex-math">v_1</span> 的两个分量为 <span class="tex-math tex-display">\begin{cases}v_{1x}=v_1\sin\theta\\ v_{1y}=-v_1\cos\theta\end{cases} \tag*{（2 分）}</span> 因斜面光滑，故碰撞前、后小球的速度沿斜面切向（即沿 <span class="tex-math">x</span> 轴）的分量不变，有 <span class="tex-math tex-display">v_{2x}=v_{1x}=v_1\sin\theta \tag*{（1 分）}</span> 由小球与斜面法向恢复系数的定义为 <span class="tex-math tex-display">e=\frac{v_{2y}}{-v_{1y}} \tag*{（1 分）}</span> 可得 <span class="tex-math tex-display">v_{2y}=-ev_{1y}=ev_1\cos\theta \tag*{（1 分）}</span> 所以碰后小球的速度为 <span class="tex-math tex-display">v_2=\sqrt{v_{2x}^2+v_{2y}^2}=\sqrt{\sin^2\theta+e^2\cos^2\theta}\,\sqrt{2gh}=3.55\,\mathrm{m/s} \tag*{（1 分）}</span> 碰后 <span class="tex-math">v_2</span> 的方向用 <span class="tex-math">\theta'</span> 表示（见图），为 <span class="tex-math tex-display">\begin{align*}
&amp;\tan\theta'=\frac{v_{2x}}{v_{2y}}=\frac1e\tan\theta,\\
&amp;\theta'=24.06^\circ \tag*{（1 分）}
\end{align*}</span> 小球碰后做斜抛运动的射高 <span class="tex-math">h_{\max}</span> 为 <span class="tex-math tex-display">h_{\max}=\frac{v_2^2\sin^2\alpha}{2g}=0.39\,\mathrm{m} \tag*{（1 分）}</span> （用到 <span class="tex-math">\alpha=\frac{\pi}{2}-\theta-\theta'=50.94^\circ</span>）</p>
<p>（2）在 <span class="tex-math">Ox'y'</span> 坐标系中，小球做斜抛运动的轨迹方程为 <span class="tex-math tex-display">y'=x'\tan\alpha-\frac{g}{2v_2^2\cos^2\alpha}x'^2 \tag*{（2 分）}</span> 斜面方程为 <span class="tex-math tex-display">y'=-x'\tan\theta' \tag*{（1 分）}</span> <span class="exam-errata">（勘误：斜面方程应为 <span class="tex-math">y'=-x'\tan\theta</span>，下面的结果按此得出）</span></p>
<p>由以上两式，解出小球落在斜面上的 <span class="tex-math">P</span> 点的 <span class="tex-math">x'</span> 坐标为 <span class="tex-math tex-display">x'=\frac{2v_2^2\sin^2(\theta+\theta')}{g}\bigl[\cot(\theta+\theta')+\tan\theta\bigr] \tag*{（1 分）}</span> <span class="tex-math">O</span> 点与 <span class="tex-math">P</span> 点的距离 <span class="tex-math">S</span> 为： <span class="tex-math tex-display">S=\frac{x'}{\cos\theta}=\frac{2v_2^2\sin^2(\theta+\theta')}{g\cos\theta}\bigl[\cot(\theta+\theta')+\tan\theta\bigr]=1.59\,\mathrm{m} \tag*{（2 分）}</span> （3）小球因碰撞损失的机械能为 <span class="tex-math tex-display">\Delta E=\frac12 mv_1^2-\frac12 mv_2^2 \tag*{（1 分）}</span> 则损失的百分数为 <span class="tex-math tex-display">\frac{\Delta E}{E}=\frac{\frac12 mv_1^2-\frac12 mv_2^2}{\frac12 mv_1^2}=1-\Bigl(\frac{v_2}{v_1}\Bigr)^2=1-(\sin^2\theta+e^2\cos^2\theta)=60\% \tag*{（2 分）}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>考虑质量为 <span class="tex-math">m</span> 的飞船绕质量为 <span class="tex-math">M</span> 的星球 <span class="tex-math">O</span> 飞行，设 <span class="tex-math">m</span> 相对于 <span class="tex-math">M</span> 的位置矢量为 <span class="tex-math">\mathbf r</span>，运动速度为 <span class="tex-math">\mathbf v</span>，角动量为 <span class="tex-math">\mathbf L</span>。</p>
<dl class="exam-list">
<dt><span>（a）</span></dt>
<dd>
<p>（5 分）求证 Runge-Lenz 矢量 <span class="tex-math">\mathbf B=\mathbf v\times\mathbf L-GMm\mathbf r/r</span> 是守恒量。</p>
</dd>
<dt><span>（b）</span></dt>
<dd>
<p>（7 分）在飞船轨迹为椭圆时，求飞船轨迹半长轴与飞船机械能 <span class="tex-math">E</span> 的关系。</p>
</dd>
<dt><span>（c）</span></dt>
<dd>
<p>（6 分）如图所示，若初始时刻飞船绕星球作圆周运动。在 <span class="tex-math">A</span> 点（<span class="tex-math">\theta=45^\circ</span>）时，飞船开始加速，速度增加的方向径向，达到新的椭圆轨道。求变速后新轨道的长轴的指向。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/mechanics/2022-spring-final-b-with-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> （a）因为 <span class="tex-math">\bm L</span> 是守恒量，所以有： <span class="tex-math tex-display">\frac{\mathrm d}{\mathrm dt}(\bm v\times\bm L)=\frac{\mathrm d\bm v}{\mathrm dt}\times\bm L=m\frac{\mathrm d\bm v}{\mathrm dt}\times(\bm r\times\bm v)=-\frac{GMm}{r^3}\bm r\times(\bm r\times\bm v) \tag*{（2 分）}</span> 对最后的式子中的叉乘展开有： <span class="tex-math tex-display">\begin{align*}
\frac{\mathrm d}{\mathrm dt}(\bm v\times\bm L)&amp;=-\frac{GMm}{r^3}\bigl[\bm r(\bm v\cdot\bm r)-r^2\bm v\bigr]=-GMm\Bigl[\frac{\bm r}{r^2}\frac{\mathrm dr}{\mathrm dt}-\frac1r\frac{\mathrm d\bm r}{\mathrm dt}\Bigr]\\
&amp;=GMm\Bigl[\bm r\frac{\mathrm d}{\mathrm dt}\Bigl(\frac1r\Bigr)+\frac1r\frac{\mathrm d\bm r}{\mathrm dt}\Bigr]=GMm\frac{\mathrm d}{\mathrm dt}\Bigl(\frac{\bm r}{r}\Bigr) \tag*{（3 分）}
\end{align*}</span> 从而有：<span class="tex-math">\dfrac{\mathrm d}{\mathrm dt}\Bigl(\bm v\times\bm L-GMm\dfrac{\bm r}{r}\Bigr)=0</span>。</p>
<p>（b）飞船机械能的表达式为：<span class="tex-math">E=\frac12 m\dot r^2+\frac12 m\omega^2r-\frac{GMm}{r}</span>。<span class="exam-errata">（勘误：第二项应为 <span class="tex-math">\frac12 m\omega^2r^2</span>）</span></p>
<p>考虑到 <span class="tex-math">\bm L=m\bm r\times\bm v=m\bm r\times(\bm\omega\times\bm r)=mr^2\bm\omega</span>，从而有 <span class="tex-math tex-display">E=\frac12 m\dot r^2+\frac12\frac{L^2}{mr^2}-\frac{GMm}{r} \tag*{（2 分）}</span> 在椭圆轨道时，<span class="tex-math">E&lt;0</span>。在椭圆轨道长轴的两个端点有：<span class="tex-math">\dot r=0</span>。从而有两个端点的方程满足： <span class="tex-math tex-display">r^2+\frac{GMm}{E}r-\frac{L^2}{2mE}=0 \tag*{（2 分）}</span> 这样椭圆两个端点到星球的距离为： <span class="tex-math tex-display">r_\pm=-\frac{GMm}{2E}\pm\sqrt{\Bigl(\frac{GMm}{2E}\Bigr)^2+\frac{L^2}{2mE}} \tag*{（2 分）}</span> 这样，半长轴为： <span class="tex-math tex-display">a=\frac{r_++r_-}{2}=-\frac{GMm}{2E} \tag*{（1 分）}</span> （c）在圆周运动时，Runge-Lenz 矢量为零。（2 分）</p>
<p>由于变速沿径向方向，变速后飞船角动量不变。（1 分）</p>
<p>这样，在 <span class="tex-math">A</span> 点，变速后的 Runge-Lenz 矢量为：<span class="tex-math">\mathbf B=\Delta\mathbf v_r\times\mathbf L</span>，其方向是沿着 <span class="tex-math">\theta=135^\circ</span> 的方向，这也是椭圆的长轴方向。（3 分）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（12 分）长为 <span class="tex-math">R</span>，质量分布不均匀的细杆，线密度为 <span class="tex-math">\lambda=\lambda_0\sqrt{r/R}</span>。离 <span class="tex-math">O</span> 点越远密度越大。细杆可绕 <span class="tex-math">O</span> 轴在铅直平面转动。如图所示。忽略一切摩擦，将杆从水平位置释放。求</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>杆关于 <span class="tex-math">O</span> 轴的转动惯量 <span class="tex-math">I_0</span>；</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>杆的质心位置；</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>杆转到铅直位置时，杆具有的角速度 <span class="tex-math">\omega</span>。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/mechanics/2022-spring-final-b-with-answers-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> （1）关于 <span class="tex-math">O</span> 点的转动惯量 <span class="tex-math tex-display">I_0=\int r^2\,\mathrm dm=\int_0^R r^2\lambda_0\sqrt{\frac rR}\,\mathrm dr=\frac{\lambda_0}{\sqrt R}\int_0^R r^{\frac52}\,\mathrm dr=\frac27\lambda_0R^3 \tag*{（3 分）}</span> （2）杆的质量为 <span class="tex-math tex-display">m=\int\mathrm dm=\int_0^R\lambda_0\sqrt{\frac rR}\,\mathrm dr=\frac{\lambda_0}{\sqrt R}\int_0^R r^{\frac12}\,\mathrm dr=\frac{\lambda_0}{\sqrt R}\frac23R^{\frac32}=\frac23\lambda_0R \tag*{（2 分）}</span> 杆的质心位置为 <span class="tex-math tex-display">r_c=\frac{\int r\,\mathrm dm}{m}=\frac{\int_0^R r\lambda_0\sqrt{\frac rR}\,\mathrm dr}{\frac23\lambda_0R}=\frac{\frac{\lambda_0}{\sqrt R}\int_0^R r^{\frac32}\,\mathrm dr}{\frac23\lambda_0R}=\frac{\frac{\lambda_0}{\sqrt R}\frac25R^{\frac52}}{\frac23\lambda_0R}=\frac35R \tag*{（3 分）}</span> （3）由机械能守恒，并设水平位置为重力 0 势能点 <span class="tex-math tex-display">0=\frac12I_0\omega^2-mgr_c \tag*{（2 分）}</span> 则 <span class="tex-math tex-display">\omega=\sqrt{\frac{2mgr_c}{I_0}}=\sqrt{\frac{2\times\frac23\lambda_0Rg\times\frac35R}{\frac27\lambda_0R^3}}=\sqrt{\frac{14g}{5R}} \tag*{（2 分）}</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（10 分）如图所示，一个半径为 <span class="tex-math">R</span> 的匀质细圆环被截断一段圆弧之后的质量为 <span class="tex-math">m</span>，<span class="tex-math">O'</span> 点为新圆环上的对称点。将该圆环以 <span class="tex-math">O'</span> 点固定在墙面上，则它可以作为一个复摆运动。求其运动周期。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/mechanics/2022-spring-final-b-with-answers-fig-08.svg" alt="图 8" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 如下图所示，设圆环的质心在 <span class="tex-math">C</span> 点，其与 <span class="tex-math">O'</span> 的距离为 <span class="tex-math">r_c</span>，则由复摆的周期公式可得： <span class="tex-math tex-display">T=2\pi\sqrt{\frac{I_{o'}}{mgr_c}}\quad\text{（3 分）（可直接引用，也可推导出来）}</span> 已知绕圆环中心 <span class="tex-math">O</span> 点的转动惯量为 <span class="tex-math">I_o=mR^2</span>。（2 分）</p>
<p>则根据平行轴定理可知，<span class="tex-math">I_o=I_c+m(R-r_c)^2</span>，<span class="tex-math">I_{o'}=I_c+mr_c^2</span>。（2 分）</p>
<p>合并可得 <span class="tex-math">I_{o'}=2mRr_c</span>。（1 分）</p>
<p>从而有 <span class="tex-math">T=2\pi\sqrt{\dfrac{2R}{g}}</span>。（2 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/mechanics/2022-spring-final-b-with-answers-fig-09.svg" alt="图 9" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（10 分）在同一直线上相向传播的两列同频率同振幅的简谐波，甲波在 <span class="tex-math">A</span> 点是波峰时乙波在 <span class="tex-math">B</span> 点是波谷，<span class="tex-math">A</span>、<span class="tex-math">B</span> 两点相距 <span class="tex-math">20.0\,\mathrm m</span>。已知两波的频率为 <span class="tex-math">100\,\mathrm{Hz}</span>，波速为 <span class="tex-math">200\,\mathrm{m/s}</span>。求 <span class="tex-math">AB</span> 连线上静止不动点的位置。</p>
<p><strong>【解答】</strong> 波长 <span class="tex-math">\lambda=\dfrac vf=\dfrac{200\,\mathrm{m/s}}{100\,\mathrm{Hz}}=2.00\,\mathrm m</span>，得 <span class="tex-math">\overline{AB}=20.0\,\mathrm m=10\lambda</span>。（1 分）</p>
<p>以 <span class="tex-math">A</span> 点为原点，由 <span class="tex-math">A</span> 指向 <span class="tex-math">B</span> 为坐标轴。 <span class="tex-math tex-display">\begin{align*}
u_{\text{甲}}(x,t)&amp;=A\cos\Bigl[2\pi\Bigl(\frac tT-\frac x\lambda\Bigr)+\varphi_{\text{甲}}\Bigr] \qquad\text{（2 分）}\\
u_{\text{乙}}(x,t)&amp;=A\cos\Bigl[2\pi\Bigl(\frac tT+\frac x\lambda\Bigr)+\varphi_{\text{乙}}\Bigr] \qquad\text{（2 分）}
\end{align*}</span> 当甲波在 <span class="tex-math">A</span> 点是波峰时，<span class="tex-math">t=0</span>。有： <span class="tex-math tex-display">\begin{gather*}
u_{\text{甲}}(0,0)=A\cos\varphi_{\text{甲}}=A,\\
u_{\text{乙}}(10\lambda,0)=A\cos(20\pi+\varphi_{\text{乙}})=-A,
\end{gather*}</span> 由此得：<span class="tex-math">\varphi_{\text{甲}}=0</span>，<span class="tex-math">\varphi_{\text{乙}}=\pi</span>。（2 分）</p>
<p>所以合成波（驻波）为 <span class="tex-math tex-display">U=u_{\text{甲}}(x,t)+u_{\text{乙}}(x,t)=2A\sin\frac{2\pi t}{T}\sin\frac{2\pi x}{\lambda} \tag*{（2 分）}</span> 在 <span class="tex-math">AB</span> 连线上的波节为从 <span class="tex-math">A</span> 点往 <span class="tex-math">B</span> 点 <span class="tex-math">1.0\,\mathrm m</span> 处起，其间每隔半波长 <span class="tex-math">1.0\,\mathrm m</span> 有一个，共 19 个（注：考虑 A、B 两点也是节点，所以 21 个也算正确）。（1 分）</p>
</dd>
</dl>
</div>
