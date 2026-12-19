---
title: "2020 年春季学期力学（B）期末试卷（A 卷）及参考解答"
---

# 2020 年春季学期力学（B）期末试卷（A 卷）及参考解答

<div class="exam-links">

[试题](/physics/mechanics/2020-spring-final-b) / [答案](/physics/mechanics/2020-spring-final-b-answers) / **试题+答案** · [下载 PDF（138 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/mechanics/pdf/2020-spring-final-b-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/mechanics/latex/2020-spring-final-b/2020-spring-final-b.tex)

</div>

<div class="exam-body" v-pre>
<p>可能用到的物理常数：<span class="tex-math">g=9.8\,\mathrm{m\cdot s^{-2}}</span>；<span class="tex-math">G=6.754\times10^{-11}\,\mathrm{m^{-3}\cdot kg^{-1}\cdot s^{-1}}</span><span class="exam-errata">（勘误：<span class="tex-math">G</span> 通常取 <span class="tex-math">6.674\times10^{-11}</span>，单位应为 <span class="tex-math">\mathrm{m^{3}\cdot kg^{-1}\cdot s^{-2}}</span>）</span>；<span class="tex-math">c=3.0\times10^{8}\,\mathrm{m\cdot s^{-1}}</span>；<span class="tex-math">R_{\mathrm e}=6.4\times10^{6}\,\mathrm{m}</span>。</p>
</div>

## 一、填空题（18 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（6 分）如图所示在地球上以很大的初速度 <span class="tex-math">\vec v_0</span>，沿水平方向成 <span class="tex-math">\alpha</span> 角发射一枚炮弹 <span class="tex-math">m_0</span>。则炮弹所能达到最大高度为（<span class="blank"></span>）及达到最大高度时速度为（<span class="blank"></span>）？</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/mechanics/2020-spring-final-b-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{gather*}
r=\frac{Gm_0+\sqrt{G^2m_0^{\,2}-(2Gm_0-v_0^2R)Rv_0^2\cos^2\alpha}}{2Gm_0/R-v_0^2},\\
v=\frac{Gm_0\mp\sqrt{G^2m_0^{\,2}-(2Gm_0-v_0^2R)Rv_0^2\cos^2\alpha}}{Rv_0\cos\alpha}
\end{gather*}</span> <span class="exam-errata">（勘误：式中 <span class="tex-math">Gm_0</span> 的 <span class="tex-math">m_0</span> 应为地球质量（题干中 <span class="tex-math">m_0</span> 为炮弹质量））</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（6 分）如图所示质量为 <span class="tex-math">m_0</span> 人站在轨道上的小车上（人的两脚连线沿小车运动的半径方向），小车以速度 <span class="tex-math">\vec v</span> 沿无倾斜的半径为 <span class="tex-math">R</span> 的圆轨道运动。质心高度距脚底距离为 <span class="tex-math">L</span>，两脚间距为 <span class="tex-math">d</span>。求人的两只脚与车面之间的总摩擦力（<span class="blank"></span>）以及每只脚对车的压力（<span class="blank"></span>）（<span class="blank"></span>）。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/mechanics/2020-spring-final-b-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> <span class="tex-math tex-display">F_{\mathrm f}=m_0\frac{v^2}{R},\qquad
F_{\mathrm{N1}}=\frac12m_0g-\frac{m_0v^2L}{Rd},\qquad
F_{\mathrm{N2}}=\frac12m_0g+\frac{m_0v^2L}{Rd}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（3 分）一鸟类学家在野外观察一只希见的大鸟落在树枝上，他测得 4(s) 内树枝来回摆了 6 次，等该大鸟飞走后，他用 1(kg) 的砝码系在细绳上，测出树枝弯下 12(cm)。于是他很快算出该大鸟的质量为（<span class="blank"></span>）。</p>
<p><strong>【解答】</strong> 920(g)</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（3 分）A、B 为两个汽笛，其频率均为 500(Hz)。A 是静止的，B 以 <span class="tex-math">60(\mathrm{m\cdot s^{-1}})</span> 的速率向右运动。在两个汽笛之间有一观察者 <span class="tex-math">O</span>，以 <span class="tex-math">30(\mathrm{m\cdot s^{-1}})</span> 的速率也向右运动。已知空气中的声速为 <span class="tex-math">330(\mathrm{m\cdot s^{-1}})</span>。则观察者听到的拍频（<span class="blank"></span>）。</p>
<p><strong>【解答】</strong> 7 Hz</p>
</dd>
</dl>
</div>

## 二、讨论题（每题 8 分，共 16 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>若物体相对于一个参考系的运动速度 <span class="tex-math">|u|&lt;c</span>，则对任意参考系亦有 <span class="tex-math">|u'|&lt;c</span>。</p>
<p><strong>【解答】</strong> 设物体在时间 <span class="tex-math">\mathrm dt</span> 内的位移为 <span class="tex-math">\mathrm dx</span>，由间隔不变性有： <span class="tex-math tex-display">c^2\mathrm dt^2-(\mathrm dx^2+\mathrm dy^2+\mathrm dz^2)=c^2\mathrm dt'^2-(\mathrm dx'^2+\mathrm dy'^2+\mathrm dz'^2)</span> 因为 <span class="tex-math">\begin{cases}\dfrac{\mathrm dx}{\mathrm dt}=u\\[2mm] \dfrac{\mathrm dx'}{\mathrm dt'}=u'\end{cases}</span>，则有 <span class="tex-math">(c^2-u^2)\mathrm dt^2=(c^2-u'^2)\mathrm dt'^2</span>。</p>
<p>由于 <span class="tex-math">|u|&lt;c</span>，于是得：<span class="tex-math">c^2-u^2&gt;0</span>，则 <span class="tex-math">c^2-u'^2&gt;0</span>，所以 <span class="tex-math">|u'|&lt;c</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>势函数与力是何关系？试讨论对于保守力可引入势函数描述该力场。</p>
<p><strong>【解答】</strong> 若力 <span class="tex-math">\vec F</span> 为保守力，则总可以找到一个标量函数 <span class="tex-math">U</span>，使得 <span class="tex-math">\vec F=-\nabla U</span>，其中 <span class="tex-math">U</span> 就是“势函数”。</p>
<p>根据保守力的定义，可知在某一确定的保守力场中，任取一个标准点“P”，则从 P 点到空间中的一个特定点，此保守力所做的功必定是该点空间位置的函数。设这个位置函数为 <span class="tex-math">-U(x,y,z)</span>，某点 M 的位置函数为 <span class="tex-math">-U(M)</span>，点 N 的势函数为 <span class="tex-math">-U(N)</span>，则 <span class="tex-math tex-display">\int_M^N\vec F\cdot\mathrm d\vec r=\int_M^P\vec F\cdot\mathrm d\vec r+\int_P^N\vec F\cdot\mathrm d\vec r</span> 其中 <span class="tex-math">\displaystyle\int_P^N\vec F\cdot\mathrm d\vec r=-U(N)</span>，<span class="tex-math">\displaystyle\int_M^P\vec F\cdot\mathrm d\vec r=-[-U(M)]</span>，所以 <span class="tex-math tex-display">\int_M^N\vec F\cdot\mathrm d\vec r=U(M)-U(N)</span> 故此位置函数即“位函数”或“势函数”就可描述该力场了，且有 <span class="tex-math">\vec F=-\nabla U</span>。</p>
</dd>
</dl>
</div>

## 三、证明题（每题 8 分，共 16 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>某个在平面上运动的质点，其速度的 <span class="tex-math">x</span> 分量 <span class="tex-math">\dot x\approx c</span> 为常量。试证：其加速度值 <span class="tex-math">a=\dfrac{v^3}{c\rho}</span>，式中 <span class="tex-math">v</span> 为速率，<span class="tex-math">\rho</span> 为曲率半径。</p>
<p><strong>【解答】</strong> <span class="exam-note">（注：原参考解答此题给出的是开普勒第二定律的证明，与本题（证明 <span class="tex-math">a=v^3/(c\rho)</span>）不对应，本题实际暂无对应解答。以下照录原参考解答该题位置的内容。）</span></p>
<p>证：设在 <span class="tex-math">\mathrm dt</span> 时间内，行星相对太阳扫过的角度为 <span class="tex-math">\mathrm d\theta</span>。行星在 <span class="tex-math">\mathrm dt</span> 时间内扫过的面积则可以表示为： <span class="tex-math">\mathrm dA=\frac12(r+\mathrm dr)r\,\mathrm d\theta\approx\frac12r^2\,\mathrm d\theta</span>。</p>
<p>单位时间内扫过的面积则可以表示为：<span class="tex-math">\dfrac{\mathrm dA}{\mathrm dt}=\dfrac12r^2\dfrac{\mathrm d\theta}{\mathrm dt}=\dfrac12rv_\theta</span>。</p>
<p>以行星为研究对象，以太阳处 O 点为参考点，角动量守恒： <span class="tex-math tex-display">\vec L=\vec r\times m\vec v=r\vec e_r\times m(v_r\vec e_r+\vec e_\theta)=rmv_\theta\vec k=\vec C</span> 大小：<span class="tex-math">L=rmv_\theta=C</span>，得证开普勒第二定律：<span class="tex-math">\dfrac{\mathrm dA}{\mathrm dt}=\dfrac12r^2\dfrac{\mathrm d\theta}{\mathrm dt}=\dfrac12rv_\theta=\dfrac{C}{2m}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">O'x'y'</span> 与 <span class="tex-math">Oxy</span> 坐标系各对应轴平行，<span class="tex-math">O'</span> 相对于 <span class="tex-math">O</span> 沿 <span class="tex-math">x</span> 轴以 <span class="tex-math">v_0</span> 作匀速直线运动，对于 <span class="tex-math">O</span> 系质点动能定理为 <span class="tex-math">F\Delta x=\frac12mv_2^2-\frac12mv_1^2</span>，<span class="tex-math">\vec v_1</span>，<span class="tex-math">\vec v_2</span> 沿 <span class="tex-math">x</span> 轴。由伽利略变换可证：相对于 <span class="tex-math">O'</span> 系，动能定理也取这种形式。</p>
<p><strong>【解答】</strong> 证明：根据伽利略变换和题意</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/mechanics/2020-spring-final-b-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p><span class="tex-math tex-display">\begin{cases}x=x'+v_0t\\ y=y'\\ z=z'\\ t=t'\end{cases}
\ \Longrightarrow\
\begin{cases}\dfrac{\mathrm dx_1}{\mathrm dt}=\dfrac{\mathrm dx_1'}{\mathrm dt}+v_0\\[2mm]
\dfrac{\mathrm dx_2}{\mathrm dt}=\dfrac{\mathrm dx_2'}{\mathrm dt}+v_0\\[2mm]
\Delta x=\Delta x'+v_0\Delta t\end{cases}</span> 于是 <span class="tex-math">F\Delta x=F\Delta x'+Fv_0\Delta t</span>， <span class="tex-math tex-display">\begin{align*}
F\Delta x&amp;=\frac12mv_2^2-\frac12mv_1^2=\frac12m(v_2'+v_0)^2-\frac12m(v_1'+v_0)^2\\
&amp;=\frac12mv_2'^2-\frac12mv_1'^2+(mv_2'-mv_1')v_0
\end{align*}</span> 又由于 <span class="tex-math">F\Delta t=mv_2'-mv_1'</span>，所以 <span class="tex-math">F\Delta x'=\frac12mv_2'^2-\frac12mv_1'^2</span>。</p>
</dd>
</dl>
</div>

## 四、计算题（共 50 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（8 分）某质量为 <span class="tex-math">m</span>(kg) 的质点受到两个力的作用：一个是有心力 <span class="tex-math">\vec f_1=f(r)\dfrac{\vec r}{r}</span>(N)。另一个是摩擦力 <span class="tex-math">\vec f_2=-\lambda\vec V</span>(N)（其中 <span class="tex-math">\lambda&gt;0</span>），其中 <span class="tex-math">\vec V(\mathrm{m\cdot s^{-1}})</span> 是质点的速度。若该质点初始时对 <span class="tex-math">r=0</span>(m) 点的角动量是 <span class="tex-math">\vec L_0(\mathrm{kg\cdot m^2\cdot s^{-1}})</span>。求以其后时刻它的角动量。</p>
<p><strong>【解答】</strong> 按极坐标列出方程 <span class="tex-math tex-display">\begin{align*}
m(\ddot r-r\dot\theta^2)&amp;=f(r)-\lambda\dot r &amp;&amp;\text{2 分}\\
m(2\dot r\dot\theta+r\ddot\theta)&amp;=-\lambda r\dot\theta &amp;&amp;\text{2 分}
\end{align*}</span> 第二式可以改写成 <span class="tex-math tex-display">\frac1r\frac{d}{dt}(mr^2\dot\theta)=-\lambda r\dot\theta</span> 若令 <span class="tex-math">L=mr^2\dot\theta</span>，则 <span class="tex-math tex-display">\frac{dL}{dt}=-\frac{\lambda}{m}L \tag*{2 分}</span> 所以 <span class="tex-math tex-display">L=L_0e^{-\frac{\lambda}{m}t} \tag*{2 分}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（12 分）如图所示一飞船从地球发射到达火星。已知地球到太阳的平均距离为 1(A.U.)，火星到太阳的平均距离为 1.5(A.U.)。假定飞船被发射到一个围绕太阳的椭圆轨道上，以地球轨道为近日点而以火星轨道为远日点。（1）求轨道方程 <span class="tex-math">r=\dfrac{\lambda(1+\varepsilon)}{1+\varepsilon\cos\theta}</span> 的参数 <span class="tex-math">\lambda</span> 和 <span class="tex-math">\varepsilon</span>；（2）利用开普勒第三定律计算沿此轨道到达火星所需要的时间；（3）为了最节约燃料，从地球上应向什么方向发射飞船？</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/mechanics/2020-spring-final-b-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> （1）记 <span class="tex-math">R_1</span> 为日地距离，<span class="tex-math">R_2</span> 为火星至太阳的距离，有 <span class="tex-math tex-display">R_1=\frac{\lambda(1+\varepsilon)}{1+\varepsilon}=\lambda,\qquad R_2=\frac{\lambda(1+\varepsilon)}{1-\varepsilon} \tag*{2 分}</span> 上两式可求出：<span class="tex-math">\lambda=1\,\mathrm{A.U.}</span>，<span class="tex-math">\varepsilon=0.2</span>。 2 分</p>
<p>（2）由开普勒第三定律，<span class="tex-math">\dfrac{T^2}{a^3}=C</span>。地球公转周期为 <span class="tex-math">T_1</span>，飞船的公转周期为 <span class="tex-math">T</span>，有 1 分 <span class="tex-math tex-display">T^2=\left(\frac{R_1+R_2}{2R_1}\right)^3T_1^2=1.25^3T_1^2 \tag*{2 分}</span> 所以： <span class="tex-math tex-display">T=1.25^{3/2}T_1=1.4\text{（年）} \tag*{1 分}</span> 因此，飞船需要 0.7 年沿着此轨道运行到火星。 1 分</p>
<p>（3）为了节省燃料，火箭应沿地球公转轨道的切线方向发射，并注意它同地球自转方向同一方向。 3 分</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（12 分）设某人进行高台跳水，跳台高 10(m)。分别就以下两种情况估算在某人在落水前能完成多少个空中 360 度转体。(1) 某人身体保持直线向前自然倒下进行“直身前空翻”（设重心与跳台等高时，脚才与跳台脱离）；(2) 某人向前自然倒下，当重心与跳台等高时，身体立刻抱成球形，进行“团身前空翻”。（提示：细棒关于中心的转动惯量为 <span class="tex-math">\frac1{12}ml^2</span>，圆球关于直径的转动惯量为 <span class="tex-math">\frac25mR^2</span>）</p>
<p><strong>【解答】</strong> （1）<u>方法一：</u>设人身高为 <span class="tex-math">h</span>，由能量守恒方程 <span class="tex-math tex-display">\begin{align*}
\tfrac12mgh&amp;=\tfrac12I\omega^2+\tfrac12mV_c^2 \qquad\text{(1)\quad 2 分}\\
V_c&amp;=\tfrac12h\omega \qquad\text{(2)\quad 1 分}
\end{align*}</span> 得到 <span class="tex-math">\omega=\sqrt{\dfrac{3g}{h}}</span>。下落时间由 <span class="tex-math">V_ct+\frac12gt^2=H</span> 算出，圈数由 <span class="tex-math">n=\dfrac{\omega t}{2\pi}</span> 算出。</p>
<p>设 <span class="tex-math">h=1.8</span> m，算得 <span class="tex-math">\omega=4.04</span> rad/s，<span class="tex-math">V_c=3.64</span> m/s，<span class="tex-math">t=1.1</span> s， <span class="tex-math tex-display">n=0.71 \tag*{3 分}</span> （注：由设定不同，前面 <span class="tex-math">\omega</span>，<span class="tex-math">V_c</span>，<span class="tex-math">t</span> 结果可以不同，但 <span class="tex-math">n</span> 应小于 1）</p>
<p><u>方法二：</u>如不用能量守恒，用以脚为转轴的重力矩作用下的转动方程解出 <span class="tex-math">\omega</span> 亦可，前面 (1)，(2) 变为 (5)，(6)，其他不变： <span class="tex-math tex-display">I\ddot\varphi=-\frac{mgh}{2}\cos\varphi\qquad\text{积分限从 }\pi/2\text{ 到 }0 \tag*{(5)\quad 2 分}</span> <span class="tex-math">\varphi</span> 的正负和积分限可以与上面不同，结果正确即可。这里的 <span class="tex-math">I</span> 值应取 <span class="tex-math">mh^2/3</span>。 (6) 分</p>
<p>写出 <span class="tex-math">\omega</span> 后，下面过程同上。</p>
<p>（2）由直身变团身为角动量守恒 <span class="tex-math tex-display">\begin{align*}
I_1\omega_1&amp;=I_2\omega_2 \qquad\text{(7)\quad 2 分}\\
mh^2\omega_1&amp;=2/5R^2\omega_2 \qquad\text{(8)\quad 1 分}
\end{align*}</span> <span class="exam-errata">（勘误：按后文 <span class="tex-math">\omega_2=33.1</span> rad/s 的数值，(8) 式应为 <span class="tex-math">\frac1{12}mh^2\omega_1=\frac25mR^2\omega_2</span>）</span></p>
<p>其中 <span class="tex-math">R</span> 由 <span class="tex-math">2\pi R=h</span> 近似估算。将前面设定值带入，<span class="tex-math">R=0.287</span> m，<span class="tex-math">\omega_1</span>，<span class="tex-math">V_c</span>，<span class="tex-math">t</span> 同前， <span class="tex-math tex-display">\omega_2=33.1\ \mathrm{rad/s},\qquad n=5.79 \tag*{3 分}</span> （注：<span class="tex-math">R</span> 值不做计算，直接估算也可，不应小于上面结果；<span class="tex-math">\omega_2</span> 值由 <span class="tex-math">R</span> 不同，应小于上面结果；圈数可以由 <span class="tex-math">R</span> 估值不同，在 2 到 6 间变动，不应超过 6 圈）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（18 分）在弦线上传播的波，其表达式为 <span class="tex-math">y=3\cos\left[2\pi\left(\dfrac{t}{0.1}-\dfrac{x}{10}\right)-\dfrac{\pi}{2}\right]</span>(m)，在弦线上形成驻波，在 <span class="tex-math">x=1</span>(m) 处为波节。试求：(1) 此叠加的波的表达式；(2) 其应形成驻波的表达式；(3) 若弦线的线密度为 <span class="tex-math">1.0\times10^2(\mathrm{g\cdot m^{-1}})</span>，则相邻两波节之间的总能量。</p>
<p><strong>【解答】</strong> （1）要形成驻波，叠加的波的表达式为 <span class="tex-math">y'=3\cos\left[2\pi\left(\dfrac{t}{0.1}+\dfrac{x}{10}\right)+\varphi\right]</span>，其中 <span class="tex-math">\varphi</span> 待定。 2 分</p>
<p>在 <span class="tex-math">x=1</span>(m) 处为波节，两波在此振动相位相反，即 <span class="tex-math tex-display">2\pi\cdot\frac1{10}+\varphi-\left(-2\pi\cdot\frac1{10}-\frac{\pi}{2}\right)=(2n+1)\pi</span> 则 <span class="tex-math tex-display">\varphi=(2n+1)\pi-2\pi\cdot\frac1{10}-\frac{\pi}{2}=\frac1{10}\pi\quad(\text{取 }n=0) \tag*{3 分}</span> <span class="exam-errata">（勘误：中间一步应为 <span class="tex-math">(2n+1)\pi-2\times2\pi\cdot\frac1{10}-\frac{\pi}{2}</span>，结果 <span class="tex-math">\frac1{10}\pi</span> 正确）</span></p>
<p>所以 <span class="tex-math tex-display">y'=3\cos\left[2\pi\left(\frac{t}{0.1}+\frac{x}{10}\right)+\frac1{10}\pi\right]\text{(m)} \tag*{2 分}</span></p>
<p>（2） <span class="tex-math tex-display">\begin{align*}
y+y'&amp;=3\cos\left[2\pi\left(\frac{t}{0.1}-\frac{x}{10}\right)-\frac{\pi}{2}\right]+3\cos\left[2\pi\left(\frac{t}{0.1}+\frac{x}{10}\right)+\frac1{10}\pi\right]\\
&amp;=6\cos\left(\frac{\pi}{5}x+\frac{3}{10}\pi\right)\cos\left(20\pi t-\frac15\pi\right)\text{(m)} \tag*{3 分}
\end{align*}</span></p>
<p>（3）由所给的波的表达式可知波长 <span class="tex-math">\lambda=10</span> m，相邻两个波节之间的距离为 <span class="tex-math">\frac12\lambda=5</span> m，今 <span class="tex-math">x=1</span> m 为波节，<span class="tex-math">x=6</span> m 处是相邻的波节。在相邻的波节间驻波的总能量保持不变。当弦线各点处于平衡位置时，势能为 0，各点速度的大小达到它的最大值。相邻两波节间的总能量等于这时这段弦线的总动能。 3 分</p>
<p><span class="tex-math">x</span> 处质元的最大速率为 <span class="tex-math tex-display">\left[\frac{\partial(y+y')}{\partial t}\right]_{\max}=6\times20\pi\cos\left(\frac{\pi}{5}x+\frac{3}{10}\pi\right) \tag*{2 分}</span> <span class="tex-math tex-display">\begin{align*}
E&amp;=\int_1^6\frac12\eta\left[\frac{\partial(y+y')}{\partial t}\right]_{\max}^2\mathrm dx=\frac12\,\frac{1.0\times10^{-3}}{10^{-2}}(6\times20\pi)^2\int_1^6\cos^2\left(\frac{\pi}{5}x+\frac{3}{10}\pi\right)\mathrm dx\\
&amp;=\frac12\times10^{-1}\times36\times400\pi^2\times\frac12\times5=1.78\times10^4\text{(J)} \tag*{3 分}
\end{align*}</span></p>
</dd>
</dl>
</div>
