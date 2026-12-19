---
title: "2026 年秋季学期力学（H）期中试卷（回忆版）及参考解答"
---

# 2026 年秋季学期力学（H）期中试卷（回忆版）及参考解答

<div class="exam-links">

[试题](/physics/mechanics/2026-fall-midterm-h) / [答案](/physics/mechanics/2026-fall-midterm-h-answers) / **试题+答案** · [下载 PDF（164 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/mechanics/pdf/2026-fall-midterm-h-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/mechanics/latex/2026-fall-midterm-h/2026-fall-midterm-h.tex)

</div>

<div class="exam-body" v-pre>
<p><span class="exam-recall-note">（回忆版注：该试题为回忆版本，题解非评分标准和标答，仅供参考。）</span></p>
<dl class="exam-list">
<dt><span>第 1 题</span></dt>
<dd>
<p>（5, 5 分）</p>
<p>(a) 杯子盛水后的总质量为 <span class="tex-math">m_1</span>，质量为 <span class="tex-math">m_2</span> 的木块浮在水面上，木块对水的作用力等于木块重力 <span class="tex-math">m_2g</span>，因而这时桌面对杯底的支承力为 <span class="tex-math">(m_1+m_2)g</span>。若让木块从杯底自由释放，其将加速上浮，有人说这时桌面的支承力大于 <span class="tex-math">(m_1+m_2)g</span>，因为这时水对木块的浮力大于木块重力，由牛顿第三定律，木块对水的作用力也大于木块重力。你认为对吗？试说明之。</p>
<p>(b) 天文学观测发现，许多星系外围的恒星绕星系中心旋转时，其轨道速度并没有随着距离增大而明显减小，而是近似保持恒定。假设恒星绕星系中心作圆周运动，且星系的质量分布均匀。根据牛顿力学，外围恒星的轨道速度应如何随距离变化？观测结果与这一预测不符，是否需要修改引力理论？</p>
<p><strong>【解答】</strong> (a) 该说法不对。木块加速上浮时，木块有向上的加速度，但是会有等体积的水向下加速运动填补木块的位置，整体质心是向下加速的，故桌面对杯底的支持力小于 <span class="tex-math">(m_1+m_2)g</span>。此外，也不能直接使用阿基米德公式定量计算出结果，因为浮力公式仅适用于静流体。</p>
<p>(b) 万有引力提供圆周运动向心力 <span class="tex-math tex-display">\begin{equation}
G\frac{M(r)m}{r^2} = m\frac{v^2}{r} \tag{1}
\end{equation}</span> 均匀分布下 <span class="tex-math">M(r) = \dfrac43\pi\rho r^3</span>，代入得到 <span class="tex-math tex-display">\begin{equation}
v = \sqrt{\frac{4\pi G\rho}{3}}\,r \tag{2}
\end{equation}</span> 牛顿力学预测轨道速度随距离 <span class="tex-math">r</span> 线性增大。观测和该预测不符，不一定需要修改引力理论；主流解释是星系中存在暗物质，使得引力质量随半径的变化规律改变，从而恒星轨道速率近似不变。</p>
</dd>
<dt><span>第 2 题</span></dt>
<dd>
<p>（10 分）</p>
<p>一架无人机 <span class="tex-math">P</span> 在水平面内飞行。雷达站位于同一水平面内的 <span class="tex-math">O</span> 点。无人机飞行过程中，雷达测得其径向速度恒为 <span class="tex-math">u &gt; 0</span>（即无人机与雷达的距离以恒定速率增加），同时无人机自身始终以恒定速率 <span class="tex-math">v_0</span> 飞行，显然 <span class="tex-math">v_0 &gt; u</span>。取 <span class="tex-math">O</span> 为原点建立极坐标系 <span class="tex-math">(r,\theta)</span>。初始时无人机距雷达为 <span class="tex-math">R</span>，其极角为 <span class="tex-math">\theta = 0</span>。</p>
<p>（1）求无人机的运动学参量 <span class="tex-math">v_r, v_\theta, a_r, a_\theta</span>；</p>
<p>（2）求无人机的轨迹方程 <span class="tex-math">r = r(\theta)</span>；</p>
<p>（3）求无人机运动的切向加速度 <span class="tex-math">a_\tau</span>、法向加速度 <span class="tex-math">a_n</span>，并求曲率半径 <span class="tex-math">\rho</span>。</p>
<p><strong>【解答】</strong> 极坐标下速度分量为 <span class="tex-math tex-display">\begin{equation}
v_r = \dot r,\quad v_\theta = r\dot\theta \tag{3}
\end{equation}</span> 题设径向速度恒定 <span class="tex-math">v_r = u</span>，速率满足 <span class="tex-math tex-display">\begin{equation}
v_0^2 = v_r^2 + v_\theta^2 \tag{4}
\end{equation}</span> 代入 <span class="tex-math">v_r = u</span> 解得角向速度 <span class="tex-math tex-display">v_\theta = \sqrt{v_0^2 - u^2}</span> 于是 <span class="tex-math tex-display">\boxed{v_r = u,\quad v_\theta = \sqrt{v_0^2 - u^2}}</span> 由 <span class="tex-math">\dot r = u</span>，<span class="tex-math">r\dot\theta = \sqrt{v_0^2-u^2}</span>，两式相除得到轨迹微分关系 <span class="tex-math tex-display">\begin{equation}
\frac{\mathrm dr}{\mathrm d\theta} = \frac{\dot r}{\dot\theta} = \frac{ru}{\sqrt{v_0^2-u^2}} \tag{5}
\end{equation}</span> 令 <span class="tex-math">k = \dfrac{u}{\sqrt{v_0^2-u^2}}</span>，分离变量积分 <span class="tex-math tex-display">\int_R^r \frac{\mathrm dr'}{r'} = k\int_0^\theta \mathrm d\theta', \qquad \ln\frac rR = k\theta</span> 得到轨迹方程 <span class="tex-math tex-display">\boxed{r(\theta) = R\exp\left(\frac{u}{\sqrt{v_0^2-u^2}}\theta\right)}</span> 极坐标加速度分量 <span class="tex-math tex-display">\begin{equation}
a_r = \ddot r - r\dot\theta^2,\quad a_\theta = r\ddot\theta + 2\dot r\dot\theta \tag{6}
\end{equation}</span> <span class="tex-math">\dot r = u = \text{常数} \implies \ddot r = 0</span>；由 <span class="tex-math">r\dot\theta = \sqrt{v_0^2-u^2}</span> 则 <span class="tex-math">\dot\theta = \dfrac{\sqrt{v_0^2-u^2}}{r}</span>。对时间求导： <span class="tex-math tex-display">\ddot\theta = -\frac{u\sqrt{v_0^2-u^2}}{r^2}</span> 将 <span class="tex-math">\ddot r = 0</span>，<span class="tex-math">\dot\theta = \dfrac{\sqrt{v_0^2-u^2}}{r}</span>，<span class="tex-math">\ddot\theta = -\dfrac{u\sqrt{v_0^2-u^2}}{r^2}</span> 代入 (6) 算出 <span class="tex-math tex-display">\boxed{a_r = -\frac{v_0^2-u^2}{r},\quad a_\theta = \frac{u\sqrt{v_0^2-u^2}}{r}}</span> 等角螺线的速度方向与径向夹角 <span class="tex-math">\alpha</span> 恒定：<span class="tex-math">\tan\alpha = \dfrac{v_\theta}{v_r} = \dfrac{\sqrt{v_0^2-u^2}}{u}</span>。无人机速率 <span class="tex-math">v_0</span> 不变，切向加速度 <span class="tex-math tex-display">\boxed{a_\tau = 0}</span> 加速度全部为法向分量，<span class="tex-math">a_n = \sqrt{a_r^2 + a_\theta^2}</span> <span class="tex-math tex-display">\boxed{a_n = \frac{v_0\sqrt{v_0^2-u^2}}{r}}</span> 由法向加速度公式 <span class="tex-math">a_n = \dfrac{v_0^2}{\rho}</span> 得 <span class="tex-math tex-display">\boxed{\rho = \frac{v_0r}{\sqrt{v_0^2-u^2}}}</span></p>
</dd>
<dt><span>第 3 题</span></dt>
<dd>
<p>（10 分）</p>
<p>在北半球纬度为 <span class="tex-math">\lambda</span> 的某处，一座喷泉将水以相对于地面大小为 <span class="tex-math">v_0</span> 的速度沿当地竖直向上喷出。假设水滴离开喷口后不再与其他水滴相互作用。忽略空气阻力，且喷泉最大高度远小于地球半径，并以当地重力加速度 <span class="tex-math">g</span> 为常量。在地球自转角速度 <span class="tex-math">\omega</span> 的一阶近似下，求水滴返回喷口高度时的水平偏移。</p>
<p><strong>【解答】</strong> 取随地球自转的坐标系，原点位于喷口，<span class="tex-math">x</span> 轴沿地平面指向南，<span class="tex-math">y</span> 轴沿地平面指向东，<span class="tex-math">z</span> 轴沿当地竖直向上。纬度 <span class="tex-math">\lambda</span> 从赤道起算，则地球自转角速度在该坐标系中的分解为地轴单位矢量 <span class="tex-math">\hat{\bm\omega}</span> 的分解，其水平分量指向北，即沿 <span class="tex-math">-x</span> 方向，故有 <span class="tex-math tex-display">\begin{equation}
\bm\omega = -\omega\cos\lambda\,\hat{\bm x} + \omega\sin\lambda\,\hat{\bm z} \tag{7}
\end{equation}</span> 水滴的初速度为 <span class="tex-math tex-display">\begin{equation}
\bm v(0) = v_0\,\hat{\bm z} \tag{8}
\end{equation}</span> 在转动坐标系中，运动方程为 <span class="tex-math tex-display">\begin{equation}
\ddot{\bm r} = -g\,\hat{\bm z} - 2\bm\omega\times\dot{\bm r} \tag{9}
\end{equation}</span> 此方程中科里奥利项本身含 <span class="tex-math">\omega</span>，在小量 <span class="tex-math">\omega</span> 的一阶近似下，只需把零阶（即 <span class="tex-math">\omega = 0</span>）的运动代入该项右端，用近似解 <span class="tex-math">t</span> 时刻位置中的 <span class="tex-math">\omega</span> 更高阶部分去求下一阶非零修正。零阶运动由 <span class="tex-math">g</span> 为常量、竖直上抛给出 <span class="tex-math tex-display">\begin{equation}
\bm r^{(0)}(t) = \Bigl(v_0t - \frac12gt^2\Bigr)\hat{\bm z} \tag{10}
\end{equation}</span> 相应地零阶速度为 <span class="tex-math tex-display">\begin{equation}
\dot{\bm r}^{(0)}(t) = (v_0 - gt)\hat{\bm z} \tag{11}
\end{equation}</span> 将式 (7) 与式 (11) 代入式 (9) 右端，计算叉积 <span class="tex-math tex-display">\begin{equation}
\bm\omega\times\dot{\bm r}^{(0)} = (-\omega\cos\lambda\,\hat{\bm x} + \omega\sin\lambda\,\hat{\bm z})\times(v_0 - gt)\hat{\bm z} \tag{12}
\end{equation}</span> 于是三个分量的运动方程化为 <span class="tex-math tex-display">\begin{equation}
\ddot x = 0\,,\qquad \ddot y = -2\omega(v_0 - gt)\cos\lambda\,,\qquad \ddot z = -g \tag{13}
\end{equation}</span> 对 <span class="tex-math">x</span> 方向积分得 <span class="tex-math tex-display">\begin{equation}
x(t) = 0 \tag{14}
\end{equation}</span> 对 <span class="tex-math">y</span> 方向积分一次与两次分别得 <span class="tex-math tex-display">\begin{gather}
\dot y(t) = -2\omega\cos\lambda\Bigl(v_0t - \frac12gt^2\Bigr) \qquad\text{(15)}\\
y(t) = -2\omega\cos\lambda\Bigl(\frac12v_0t^2 - \frac16gt^3\Bigr) \qquad\text{(16)}
\end{gather}</span> 对 <span class="tex-math">z</span> 方向积分发现与式 (10) 一致，即无一阶 <span class="tex-math">z</span> 方向修正。水滴返回喷口高度即 <span class="tex-math">z = 0</span> 的时刻，由 <span class="tex-math">v_0t - \frac12gt^2 = 0</span> 给出 <span class="tex-math tex-display">\begin{equation}
T = \frac{2v_0}{g} \tag{17}
\end{equation}</span> 将式 (17) 代入式 (16) <span class="tex-math tex-display">\begin{equation}
y(T) = -2\omega\cos\lambda\left(\frac12v_0\frac{4v_0^2}{g^2} - \frac16g\frac{8v_0^3}{g^3}\right) = -2\omega\cos\lambda\cdot\frac{2v_0^3}{3g^2} = -\frac{4\omega v_0^3\cos\lambda}{3g^2} \tag{18}
\end{equation}</span> 综上水滴返回喷口高度时的水平偏移为 <span class="tex-math tex-display">\begin{equation}
\Delta x = 0\,,\qquad \Delta y = -\frac{4\omega v_0^3\cos\lambda}{3g^2} \tag{19}
\end{equation}</span> 偏移大小 <span class="tex-math">d = \frac{4\omega v_0^3}{3g^2}\cos\lambda</span>，由于 <span class="tex-math">y</span> 轴指向东，<span class="tex-math">\Delta y &lt; 0</span> 表明水滴落在喷口的正西侧。上述结果只保留 <span class="tex-math">\omega</span> 的一阶项，它的量级为 <span class="tex-math">\omega v_0T^2 \sim \omega T\cdot d_0</span>，其中 <span class="tex-math">d_0 \sim gT^2</span> 为运动尺度，下一阶修正为 <span class="tex-math">\omega^2</span> 阶的 <span class="tex-math">x</span> 向（即南北向）偏移，在本近似下不予计入，这与竖直速度在上升段较大、上升段向西偏转占优的物理图像一致。</p>
<p>若为从高空下落的自由落体运动，<span class="tex-math">v_0 = 0</span>，<span class="tex-math">T = v_0/g</span>，据 (16) 知 <span class="tex-math">\Delta y &gt; 0</span> 即落体偏东。</p>
</dd>
<dt><span>第 4 题</span></dt>
<dd>
<p>（4, 5, 5, 4 分）</p>
<p>一车厢以水平加速度 <span class="tex-math">a</span> 前进。车厢内一质量为 <span class="tex-math">m</span> 的小球用一根长为 <span class="tex-math">l</span>、无质量的刚性轻杆系于车厢顶端，可在竖直面内绕悬挂点无摩擦地转动（取车厢为参考系）。</p>
<p>(a) 小球在车内静止时处于平衡，求平衡时杆相对竖直方向的偏角 <span class="tex-math">\theta_0</span>。</p>
<p>(b) 写出小球在任意角位置 <span class="tex-math">\theta</span>（相对竖直方向，逆时针为正）的切向动力学方程。</p>
<p>(c) 若小球恰好能完成整圈转动，求它经过平衡点时所需的最小速率。</p>
<p>(d) 若改用一根不可伸长的柔绳，重新讨论小球经过平衡点时所需的最小速率。</p>
<p><strong>【解答】</strong> 首先约定 <span class="tex-math">\theta</span> 正方向为从杆竖直向下开始，顺时针旋转。</p>
<p>(a) 车厢为非惯性系，小球受到重力 <span class="tex-math">mg</span>、惯性力 <span class="tex-math">ma</span>、杆的作用力。平衡时合力为零，切向合力为 0。 <span class="tex-math tex-display">\begin{equation}
mg\sin\theta_0 = ma\cos\theta_0 \tag{20}
\end{equation}</span> 整理得 <span class="tex-math tex-display">\begin{equation}
\tan\theta_0 = \frac ag \implies \theta_0 = \arctan\frac ag \tag{21}
\end{equation}</span></p>
<p>(b) 等效重力加速度大小 <span class="tex-math">g_{\text{eq}} = \sqrt{g^2+a^2}</span>，等效重力方向沿平衡位置。对任意角度 <span class="tex-math">\theta</span>，切向合力提供切向加速度，切向加速度 <span class="tex-math">a_t = l\ddot\theta</span>。 <span class="tex-math tex-display">\begin{equation}
-mg\sin\theta + ma\cos\theta = ml\ddot\theta \tag{22}
\end{equation}</span></p>
<p>(c) 刚性杆，恰好完成整圈转动的临界条件：在等效重力场的最高点（与平衡点相差 <span class="tex-math">\pi</span>），小球速度为 0。平衡点的动能完全转化为等效重力势能： <span class="tex-math tex-display">\begin{equation}
\frac12mv_0^2 = mg_{\text{eq}}\cdot2l \tag{23}
\end{equation}</span> 代入 <span class="tex-math">g_{\text{eq}} = \sqrt{g^2+a^2}</span> <span class="tex-math tex-display">\begin{equation}
v_0 = \sqrt{4l\sqrt{g^2+a^2}} \tag{24}
\end{equation}</span></p>
<p>(d) 柔绳，绳只能提供拉力，临界条件：在等效重力场最高点，绳拉力为 0，等效重力提供向心力。设最高点速度为 <span class="tex-math">v_{\text{top}}</span> <span class="tex-math tex-display">\begin{equation}
mg_{\text{eq}} = m\frac{v_{\text{top}}^2}{l} \tag{25}
\end{equation}</span> 由机械能守恒，平衡点到最高点势能增加 <span class="tex-math">2mg_{\text{eq}}l</span> <span class="tex-math tex-display">\begin{equation}
\frac12mv_0^2 = \frac12mv_{\text{top}}^2 + 2mg_{\text{eq}}l \tag{26}
\end{equation}</span> 联立解得 <span class="tex-math tex-display">\begin{equation}
v_0 = \sqrt{5l\sqrt{g^2+a^2}} \tag{27}
\end{equation}</span></p>
</dd>
<dt><span>第 5 题</span></dt>
<dd>
<p>（15 分）</p>
<p>质量为 <span class="tex-math">m</span> 的质点在光滑水平面上运动，受到固定力心 <span class="tex-math">O</span> 的中心力 <span class="tex-math">\bm F = -k\bm r</span>，<span class="tex-math">k &gt; 0</span>。初始位置 <span class="tex-math">(x_0,y_0) = (l,0)</span>，初速度 <span class="tex-math">(v_{x0},v_{y0}) = (0,v_0)</span>，其中 <span class="tex-math">l &gt; 0</span>，<span class="tex-math">v_0 &gt; 0</span>。</p>
<p>（1）求质点与 <span class="tex-math">O</span> 的最大、最小距离。</p>
<p>（2）写出质点径向运动的有效势能 <span class="tex-math">U_{\text{eff}}(r)</span>，并画出其随 <span class="tex-math">r</span> 变化的示意曲线。</p>
<p>（3）求轨道方程，及做圆周运动的条件。</p>
<p><strong>【解答】</strong> 首先写出 <span class="tex-math">x</span>、<span class="tex-math">y</span> 方向的运动微分方程： <span class="tex-math tex-display">\begin{equation}
m\ddot x = -kx,\quad m\ddot y = -ky \tag{28}
\end{equation}</span> 令 <span class="tex-math">\omega = \sqrt{\dfrac km}</span>，方程化为 <span class="tex-math">\ddot x + \omega^2x = 0</span>，<span class="tex-math">\ddot y + \omega^2y = 0</span>，简谐振动。结合初始条件 <span class="tex-math">t = 0</span> 时 <span class="tex-math">x = l</span>，<span class="tex-math">\dot x = 0</span>；<span class="tex-math">y = 0</span>，<span class="tex-math">\dot y = v_0</span>，直接猜出解： <span class="tex-math tex-display">\begin{equation}
x(t) = l\cos\omega t,\quad y(t) = \frac{v_0}{\omega}\sin\omega t \tag{29}
\end{equation}</span> 以原点为参考点，角动量守恒： <span class="tex-math tex-display">\begin{equation}
L = m(x\dot y - y\dot x) = mlv_0 \tag{30}
\end{equation}</span> 系统总机械能（动能加弹性势能）守恒： <span class="tex-math tex-display">\begin{equation}
E = \frac12mv_0^2 + \frac12kl^2 \tag{31}
\end{equation}</span></p>
<p>（1）根据 (29) 得知轨迹为以 <span class="tex-math">O</span> 为中心的椭圆，所以质点与 <span class="tex-math">O</span> 的最大、最小距离为半长轴、半短轴 <span class="tex-math tex-display">r_{\max} = \max\left(l,\frac{v_0}{\omega}\right),\quad r_{\min} = \min\left(l,\frac{v_0}{\omega}\right)</span> 其中 <span class="tex-math">\omega = \sqrt{k/m}</span>。</p>
<p>（2）中心力场径向有效势能定义为离心势能加上中心势能： <span class="tex-math tex-display">\begin{equation}
U_{\text{eff}}(r) = \frac{L^2}{2mr^2} + \frac12kr^2 \tag{32}
\end{equation}</span> 代入 <span class="tex-math">L = mlv_0</span> <span class="tex-math tex-display">U_{\text{eff}}(r) = \frac{m^2l^2v_0^2}{2mr^2} + \frac12kr^2 = \frac{ml^2v_0^2}{2r^2} + \frac12kr^2</span> <span class="tex-math">U_{\text{eff}}(r)</span> 在 <span class="tex-math">r &gt; 0</span> 上，<span class="tex-math">r \to 0^+</span> 时 <span class="tex-math">U_{\text{eff}} \to +\infty</span>；<span class="tex-math">r \to +\infty</span> 时 <span class="tex-math">U_{\text{eff}} \to +\infty</span>；求导取极小：<span class="tex-math">\dfrac{\mathrm dU_{\text{eff}}}{\mathrm dr} = -\dfrac{ml^2v_0^2}{r^3} + kr = 0</span>，极小点 <span class="tex-math">r_0 = \sqrt{\dfrac{mlv_0}{\sqrt k}}</span>，曲线是先减后增的 U 型。<span class="exam-errata">（勘误：由 <span class="tex-math">r_0^4 = ml^2v_0^2/k</span>，疑为 <span class="tex-math">r_0 = \sqrt{\sqrt m\,lv_0/\sqrt k}</span>）</span></p>
<p>（3）轨道方程，由参数解 <span class="tex-math">\dfrac xl = \cos\omega t</span>，<span class="tex-math">\dfrac{\omega y}{v_0} = \sin\omega t</span>，平方相加： <span class="tex-math tex-display">\begin{equation}
\frac{x^2}{l^2} + \frac{y^2}{(v_0/\omega)^2} = 1 \tag{33}
\end{equation}</span> 这是椭圆轨道。圆周运动条件：椭圆长短半轴相等，<span class="tex-math">l = \dfrac{v_0}{\omega}</span>，即 <span class="tex-math">v_0 = l\sqrt{\dfrac km}</span>。</p>
</dd>
<dt><span>第 6 题</span></dt>
<dd>
<p>（15 分）</p>
<p>一个半径为 <span class="tex-math">R</span> 的水平圆盘绕通过圆心的竖直轴以恒定角速度 <span class="tex-math">\omega</span> 转动。圆盘上放置一根长度为 <span class="tex-math">L</span>、质量为 <span class="tex-math">M</span> 的均匀柔软细链，满足 <span class="tex-math">L &lt; R</span>。细链沿圆盘的一条半径放置，其内端固定在距离转轴为 <span class="tex-math">r_0</span> 的位置，外端自由，其中 <span class="tex-math">r_0 + L &lt; R</span>。细链与圆盘之间的静摩擦系数为 <span class="tex-math">\mu</span>，重力加速度为 <span class="tex-math">g</span>。假设细链随圆盘一起转动，并始终保持径向伸直。求：</p>
<p>(1) 若忽略摩擦力，求细链各处的张力分布 <span class="tex-math">T(r)</span>，并指出张力最大的位置。</p>
<p>(2) 假设静摩擦力在整根细链上均达到最大值，且方向均指向圆心，求张力分布，并由此讨论这一假设成立的条件。</p>
<p>(3) 若细链内端突然断开，讨论细链是否会立即沿径向向外滑动，并说明理由。</p>
<p><strong>【解答】</strong> (1) 取随圆盘一起转动的参考系，设细链内端位于 <span class="tex-math">r_0</span>，外端位于 <span class="tex-math">r_1 = r_0 + L</span>，记 <span class="tex-math">x = r_1 - r</span> 为截面 <span class="tex-math">r</span> 到外端的距离。细链沿径向均匀分布，线密度为 <span class="tex-math">M/L</span>。以从截面 <span class="tex-math">r</span> 到外端 <span class="tex-math">r_1</span> 的这一段为研究对象，其质量为 <span class="tex-math">m = \dfrac ML(r_1 - r)</span>，质心距轴心为 <span class="tex-math tex-display">\begin{equation}
r_c = \frac{1}{r_1 - r}\int_r^{r_1} r'\,\mathrm dr' = \frac{r + r_1}{2} \tag{34}
\end{equation}</span> 忽略摩擦力时，这一段只受截面 <span class="tex-math">r</span> 处内端一侧对它的张力 <span class="tex-math">T(r)</span>（指向圆心），外端自由，<span class="tex-math">T(r_1) = 0</span>。细链随盘做圆周运动，所需的向心力全部由张力提供，对这一段应用径向的牛顿第二定律得 <span class="tex-math tex-display">\begin{equation}
T(r) = mr_c\omega^2 = \frac ML(r_1 - r)\cdot\frac{r + r_1}{2}\,\omega^2 = \frac{M\omega^2}{2L}\left(r_1^2 - r^2\right),\quad r_0 \le r \le r_1 \tag{35}
\end{equation}</span> 由式 (35) 知 <span class="tex-math">T(r)</span> 随 <span class="tex-math">r</span> 增大而线性减小，故张力最大的位置在内端 <span class="tex-math">r = r_0</span> 处，最大张力为 <span class="tex-math tex-display">\begin{equation}
T_{\max} = T(r_0) = \frac{M\omega^2}{2L}\left[(r_0 + L)^2 - r_0^2\right] = \frac{M\omega^2}{2}(2r_0 + L) \tag{36}
\end{equation}</span> 外端 <span class="tex-math">r = r_1</span> 处 <span class="tex-math">T = 0</span>。</p>
<p>(2) 设静摩擦力在整根细链上处处达到最大值且指向圆心，则单位长度细链受最大静摩擦力 <span class="tex-math">f_{\max} = \mu gM/L</span>。仍取 <span class="tex-math">r</span> 到 <span class="tex-math">r_1</span> 的一段：它受截面 <span class="tex-math">r</span> 处的张力 <span class="tex-math">T(r)</span>（指向圆心）以及指向圆心、均匀分布的静摩擦力 <span class="tex-math">f_{\max}(r_1 - r)</span>，对其应用径向的牛顿第二定律得 <span class="tex-math tex-display">\begin{equation}
T(r) + \frac{\mu gM}{L}(r_1 - r) = \frac ML(r_1 - r)\cdot\frac{r + r_1}{2}\,\omega^2 \tag{37}
\end{equation}</span> 解得 <span class="tex-math tex-display">\begin{equation}
T(r) = \frac{M\omega^2}{2L}\left(r_1^2 - r^2\right) - \frac{\mu gM}{L}(r_1 - r),\quad r_0 \le r \le r_1 \tag{38}
\end{equation}</span> 由 <span class="tex-math">T'(r) = 0</span> 可得张力极大值位置（二次函数顶点） <span class="tex-math tex-display">\begin{equation}
r^* = \frac{\mu g}{\omega^2} \tag{39}
\end{equation}</span></p>
<p><strong>分类讨论</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>当 <span class="tex-math">\dfrac{2\mu g}{2r_0 + L} &lt; \omega^2 &lt; \dfrac{2\mu g}{r_0 + L}</span></p>
<p>若仍让摩擦力在内端取最大值，则由式 (38) 得到 <span class="tex-math">T(r_0) &lt; 0</span>，即内端附近所需的向心力连静摩擦上限都用不满，那里的实际静摩擦力不可能达到最大值，多余部分对应的 <span class="tex-math">T(r)</span> 应截断为零。具体地说，记实际静摩擦力未用满的位置为 <span class="tex-math">r_{\mathrm b}</span>，则当 <span class="tex-math">r \ge r_{\mathrm b}</span> 时静摩擦取满、<span class="tex-math">T(r)</span> 由式 (38) 描述；当 <span class="tex-math">r_0 \le r \le r_{\mathrm b}</span> 时静摩擦未用满、<span class="tex-math">T(r) = 0</span>。其中 <span class="tex-math">r_{\mathrm b}</span> 由“外段所需向心力恰等于外段静摩擦上限”确定 <span class="tex-math tex-display">\begin{equation}
\int_{r_{\mathrm b}}^{r_1}\frac ML\omega^2r'\,\mathrm dr' = \mu g\frac ML(r_1 - r_{\mathrm b}) \Longrightarrow r_{\mathrm b} = \frac{2\mu g}{\omega^2} - r_1 \tag{40}
\end{equation}</span> 分类讨论条件保证了 <span class="tex-math">r_0 &lt; r_{\mathrm b} &lt; r_0 + L</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>当 <span class="tex-math">\dfrac{2\mu g}{2r_0 + L} &lt; \omega^2</span></p>
<p>绳上处处有 <span class="tex-math">T(r) &gt; 0</span>，此时对应角速度充分大以至于全体静摩擦力都不足以提供向心力，需要固定端提供额外拉力，即第二问所述情形。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>当 <span class="tex-math">\omega^2 &lt; \dfrac{\mu g}{r_0 + L}</span></p>
<p>绳上处处有 <span class="tex-math">T(r) &lt; 0</span>，此时对应角速度过小以至于静摩擦力足以提供向心力，不需要固定端提供额外拉力。</p>
</dd>
</dl>
<p>(3) 内端断开后，仅当角速度满足上述第二类情况时，细链立即沿径向向外滑动，否则细链（在整体仍随盘一起转动的前提下）不滑动。</p>
</dd>
<dt><span>第 7 题</span></dt>
<dd>
<p>（10 分）</p>
<p>在光滑水平面上，质量均为 <span class="tex-math">m</span> 的两小球 A、B 由一长为 <span class="tex-math">l</span> 的轻杆相连，另一质量也为 <span class="tex-math">m</span> 的小球 C 以速率 <span class="tex-math">v_0</span> 向着与杆成 <span class="tex-math">\theta = 45^\circ</span> 角的方向运动，与杆上 A 球发生弹性碰撞后，即沿垂直于原速度方向运动，试求碰后 A、B、C 各自的运动状态。</p>
<p><strong>【解答】</strong> 约定坐标系：<span class="tex-math">A</span> 指向 <span class="tex-math">B</span> 的方向与 <span class="tex-math">x</span> 正轴夹角为 <span class="tex-math">\theta</span>，<span class="tex-math">C</span> 初速度沿 <span class="tex-math">x</span> 正方向，碰撞后 <span class="tex-math">C</span> 沿 <span class="tex-math">y</span> 负方向运动，碰后 <span class="tex-math">C</span> 的速率记为 <span class="tex-math">v</span>；<span class="tex-math">AB</span> 系统质心速度为 <span class="tex-math">\bm v_{\mathrm{cm}} = (v_\parallel, v_\perp)</span>，<span class="tex-math">AB</span> 系统绕自身质心的角速度为 <span class="tex-math">\omega</span>，正方向垂直纸面向外。<span class="tex-math">AB</span> 总质量 <span class="tex-math">2m</span>，<span class="tex-math">AB</span> 绕质心转动惯量 <span class="tex-math">I = 2m\left(\frac l2\right)^2 = \frac12ml^2</span>。由系统动量守恒： <span class="tex-math tex-display">\begin{equation}
mv_0 = 2mv_\parallel,\quad 0 = -mv + 2mv_\perp \tag{41}
\end{equation}</span> 弹性碰撞能量守恒： <span class="tex-math tex-display">\begin{equation}
\frac12mv_0^2 = \frac12mv^2 + \frac12(2m)\left(v_\parallel^2 + v_\perp^2\right) + \frac12I\omega^2 \tag{42}
\end{equation}</span> 取碰撞瞬间 <span class="tex-math">A</span> 点下方地面上的点为角动量参考点，<span class="tex-math">C</span> 碰撞前后对 <span class="tex-math">A</span> 点角动量均为 0，故 <span class="tex-math">AB</span> 系统碰撞后对 <span class="tex-math">A</span> 点总角动量为 0。<span class="tex-math">AB</span> 质心相对 <span class="tex-math">A</span> 的位矢为 <span class="tex-math">\dfrac l2(\cos\theta,\sin\theta)</span>，对 <span class="tex-math">A</span> 点角动量等于质心平动角动量加上绕质心转动角动量： <span class="tex-math tex-display">\begin{equation}
2m\left(\frac l2\cos\theta\cdot v_\perp - \frac l2\sin\theta\cdot v_\parallel\right) + I\omega = 0 \tag{43}
\end{equation}</span> 联立以上三式，适当消元可化为关于 <span class="tex-math">v</span> 的一元二次方程： <span class="tex-math tex-display">\left(3 + \cos^2\theta\right)v^2 - v_0\sin2\theta\cdot v - v_0^2\cos^2\theta = 0</span> 以及 <span class="tex-math tex-display">\omega l = v_0\sin\theta - v\cos\theta</span> 用求根公式，取 <span class="tex-math">v &gt; 0</span> 的根（如果允许负根，则后续 <span class="tex-math">\theta</span> 只需代入 <span class="tex-math">45^\circ</span>、<span class="tex-math">135^\circ</span>，这题一共是四种物理图像）： <span class="tex-math tex-display">v = v_0\cdot\frac{\sin2\theta + \sqrt{\sin^22\theta + 4(3 + \cos^2\theta)\cos^2\theta}}{2\left(3 + \cos^2\theta\right)}</span> <span class="tex-math">A</span> 球速度等于质心速度加上绕质心转动的速度，<span class="tex-math">A</span> 相对质心位矢 <span class="tex-math">-\dfrac l2(\cos\theta,\sin\theta)</span>，转动速度 <span class="tex-math">\omega\times\bm r</span>： <span class="tex-math tex-display">v_{Ax} = v_\parallel + \omega\cdot\frac l2\sin\theta,\quad v_{Ay} = v_\perp - \omega\cdot\frac l2\cos\theta</span> <span class="tex-math">B</span> 球相对质心位矢 <span class="tex-math">+\dfrac l2(\cos\theta,\sin\theta)</span>： <span class="tex-math tex-display">v_{Bx} = v_\parallel - \omega\cdot\frac l2\sin\theta,\quad v_{By} = v_\perp + \omega\cdot\frac l2\cos\theta</span></p>
<div class="center">
<p>表 1：四种角度下碰后各小球速度（<span class="tex-math">C</span> 沿 <span class="tex-math">-y</span> 方向，<span class="tex-math">v_C = v</span>）</p>
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">\theta</span></th>
<th style="text-align: center;"><span class="tex-math">C</span> 速度</th>
<th style="text-align: center;"><span class="tex-math">A</span> 速度</th>
<th style="text-align: center;"><span class="tex-math">B</span> 速度</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">45^\circ</span></td>
<td style="text-align: center;"><span class="tex-math">\dfrac{1+2\sqrt2}{7}v_0\,(-\hat{\bm y})</span></td>
<td style="text-align: center;"><span class="tex-math">\left(\dfrac{10-\sqrt2}{14}v_0, \dfrac{3\sqrt2-2}{14}v_0\right)</span></td>
<td style="text-align: center;"><span class="tex-math">\left(\dfrac{4+\sqrt2}{14}v_0, \dfrac{4+\sqrt2}{14}v_0\right)</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">135^\circ</span></td>
<td style="text-align: center;"><span class="tex-math">\dfrac{2\sqrt2-1}{7}v_0\,(-\hat{\bm y})</span></td>
<td style="text-align: center;"><span class="tex-math">\left(\dfrac{10+\sqrt2}{14}v_0, \dfrac{-3\sqrt2-2}{14}v_0\right)</span></td>
<td style="text-align: center;"><span class="tex-math">\left(\dfrac{4-\sqrt2}{14}v_0, \dfrac{4-\sqrt2}{14}v_0\right)</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">225^\circ</span></td>
<td style="text-align: center;"><span class="tex-math">\dfrac{1+2\sqrt2}{7}v_0\,(-\hat{\bm y})</span></td>
<td style="text-align: center;"><span class="tex-math">\left(\dfrac{10-\sqrt2}{14}v_0, \dfrac{3\sqrt2-2}{14}v_0\right)</span></td>
<td style="text-align: center;"><span class="tex-math">\left(\dfrac{4+\sqrt2}{14}v_0, \dfrac{4+\sqrt2}{14}v_0\right)</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">315^\circ</span></td>
<td style="text-align: center;"><span class="tex-math">\dfrac{2\sqrt2-1}{7}v_0\,(-\hat{\bm y})</span></td>
<td style="text-align: center;"><span class="tex-math">\left(\dfrac{10+\sqrt2}{14}v_0, \dfrac{-3\sqrt2-2}{14}v_0\right)</span></td>
<td style="text-align: center;"><span class="tex-math">\left(\dfrac{4-\sqrt2}{14}v_0, \dfrac{4-\sqrt2}{14}v_0\right)</span></td>
</tr>
</tbody>
</table>
</div>
</dd>
<dt><span>第 8 题</span></dt>
<dd>
<p>（4, 4, 4 分）</p>
<p>一航天器在质量为 <span class="tex-math">M</span> 的行星周围运动。它要从半径 <span class="tex-math">r_1</span> 的圆轨道转移到半径 <span class="tex-math">r_2 &gt; r_1</span> 的圆轨道，采用 Hohmann 椭圆转移轨道：转移椭圆轨道的近点、远点到行星 <span class="tex-math">M</span> 中心的距离分别为 <span class="tex-math">r_1</span>、<span class="tex-math">r_2</span>。</p>
<p>(a) 写出半径为 <span class="tex-math">r</span> 的圆周轨道上的速率公式，以及椭圆轨道在近点、远点的速率公式（用 <span class="tex-math">GM</span>、<span class="tex-math">r_1</span>、<span class="tex-math">r_2</span> 表示）。</p>
<p>(b) 求第一次点火（从 <span class="tex-math">r_1</span> 圆轨道加速到转移椭圆近点）所需速度增量 <span class="tex-math">\Delta v_1</span>，以及第二次点火（在转移椭圆远点加速到 <span class="tex-math">r_2</span> 圆轨道）所需速度增量 <span class="tex-math">\Delta v_2</span>。</p>
<p>(c) 求转移时间 <span class="tex-math">t_{\text{trans}}</span>（转移椭圆轨道半周期），并检验当 <span class="tex-math">r_2 \to r_1</span> 时 <span class="tex-math">\Delta v_1 + \Delta v_2 \to 0</span>。</p>
<p><strong>【解答】</strong> (a) 对半径为 <span class="tex-math">r</span> 的圆轨道，万有引力提供向心力 <span class="tex-math tex-display">\begin{equation}
G\frac{Mm}{r^2} = m\frac{v_c^2}{r} \tag{44}
\end{equation}</span> <span class="tex-math tex-display">v_c = \sqrt{\frac{GM}{r}}</span> 霍曼转移椭圆的半长轴 <span class="tex-math">a = \dfrac{r_1 + r_2}{2}</span>。椭圆轨道总机械能 <span class="tex-math">E = -\dfrac{GMm}{2a}</span>。在近点 <span class="tex-math">r = r_1</span>，机械能等于动能加引力势能 <span class="tex-math tex-display">\begin{equation}
\frac12mv_p^2 - \frac{GMm}{r_1} = -\frac{GMm}{2a} \tag{45}
\end{equation}</span> 解得 <span class="tex-math tex-display">\begin{equation}
v_p = \sqrt{\frac{2GMr_2}{r_1(r_1 + r_2)}} \tag{46}
\end{equation}</span> 同理，远点 <span class="tex-math tex-display">\begin{equation}
v_a = \sqrt{\frac{2GM}{r_2} - \frac{GM}{a}} = \sqrt{\frac{2GMr_1}{r_2(r_1 + r_2)}} \tag{47}
\end{equation}</span></p>
<p>(b) 内圆轨道速度 <span class="tex-math">v_{c1} = \sqrt{\dfrac{GM}{r_1}}</span>，外圆轨道速度 <span class="tex-math">v_{c2} = \sqrt{\dfrac{GM}{r_2}}</span>。第一次点火在近点，速度增量 <span class="tex-math tex-display">\begin{equation}
\Delta v_1 = v_p - v_{c1} = \sqrt{\frac{2GMr_2}{r_1(r_1 + r_2)}} - \sqrt{\frac{GM}{r_1}} \tag{48}
\end{equation}</span> 第二次点火在远点，速度增量 <span class="tex-math tex-display">\begin{equation}
\Delta v_2 = v_{c2} - v_a = \sqrt{\frac{GM}{r_2}} - \sqrt{\frac{2GMr_1}{r_2(r_1 + r_2)}} \tag{49}
\end{equation}</span></p>
<p>(c) 由开普勒第三定律 <span class="tex-math">T^2 = \dfrac{4\pi^2}{GM}a^3</span>，转移时间为椭圆轨道半周期 <span class="tex-math tex-display">\begin{equation}
t_{\text{trans}} = \frac T2 = \pi\sqrt{\frac{a^3}{GM}} = \pi\sqrt{\frac{(r_1 + r_2)^3}{8GM}} \tag{50}
\end{equation}</span> 取极限 <span class="tex-math">r_2 \to r_1 = r</span>，代入得 <span class="tex-math">\Delta v_1 \to \sqrt{\dfrac{GM}{r}} - \sqrt{\dfrac{GM}{r}} = 0</span>，<span class="tex-math">\Delta v_2 \to \sqrt{\dfrac{GM}{r}} - \sqrt{\dfrac{GM}{r}} = 0</span>，因此 <span class="tex-math">\Delta v_1 + \Delta v_2 \to 0</span>。</p>
</dd>
</dl>
</div>
