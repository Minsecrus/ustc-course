---
title: "2020 年春季学期电动力学期末试卷（杨焕雄班）及参考解答"
---

# 2020 年春季学期电动力学期末试卷（杨焕雄班）及参考解答

<div class="exam-links">

阅读：[试题](/physics/electrodynamics/2020-spring-final-yhx) / [答案](/physics/electrodynamics/2020-spring-final-yhx-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/pdf/2020-spring-final-yhx-with-answers.pdf) · [⬇️ 下载 PDF（120 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electrodynamics/pdf/2020-spring-final-yhx-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/latex/2020-spring-final-yhx/2020-spring-final-yhx.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/raw/2020-spring-final-yhx.pdf)

</div>

<div class="exam-body" v-pre>
<p><strong>共 5 题，每题 20 分（满分 100）：</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>考虑由一个点电荷 <span class="tex-math">Q</span> 与一个电中性的、半径为 <span class="tex-math">R</span> 的实心导体球构成的电荷体系。<span class="tex-math">Q</span> 与导体球球心 <span class="tex-math">O</span> 之间的距离为 <span class="tex-math">a</span> <span class="tex-math">(a&gt;R)</span>，二者绝缘隔离。整个体系置于场强为 <span class="tex-math">\bm{E}_0</span>（设其方向沿 <span class="tex-math">OQ</span> 连线，从 <span class="tex-math">O</span> 指向 <span class="tex-math">Q</span>）的匀强外静电场中。静电平衡状态达成后，假设导体球的电势为 <span class="tex-math">V_0</span>。试求：(1) 导体球外部空间中的电场强度分布（10 分）；(2) 导体球表面上的感应电荷面密度（10 分）。</p>
<p><strong>【解答】</strong> 以导体球球心 <span class="tex-math">O</span> 为原点建立辅助的笛卡尔直角坐标系，使 <span class="tex-math">OQ</span> 连线沿 <span class="tex-math">z</span> 轴正方向。按照电像法，球外空间中位置矢量为 <span class="tex-math">\vec r</span> 的场点 <span class="tex-math">P</span> 处的静电势具有形式： <span class="tex-math tex-display">\begin{equation}
\begin{aligned}
\varphi(\vec r)={}&amp;\left(V_0-\frac{Q/a}{4\pi\epsilon_0}\right)+\frac{1}{4\pi\epsilon_0}\left[\frac{Q}{|\vec r-a\vec e_3|}-\frac{RQ/a}{|\vec r-R^2\vec e_3/a|}+\frac{RQ/a}{r}\right]\\
&amp;-\vec E_0\cdot\vec r\left(1-\frac{R^3}{r^3}\right)
\end{aligned}
\tag{1}
\end{equation}</span> 在写(1)式时，我们已经使用了球形界面情形下匀强电场与位于球心的电偶极子互为镜像的常识（课堂上讲到过）。若假设 <span class="tex-math">P</span> 点的极角为 <span class="tex-math">\theta</span>，又可把(1)式在球坐标系中表为： <span class="tex-math tex-display">\begin{equation}
\begin{aligned}
\varphi(r,\theta)={}&amp;V_0-\frac{Q}{4\pi\epsilon_0 a}+\frac{1}{4\pi\epsilon_0}\Biggl[\frac{Q}{\sqrt{r^2+a^2-2ar\cos\theta}}\\
&amp;-\frac{RQ/a}{\sqrt{r^2+(R^2/a)^2-2(R^2/a)r\cos\theta}}\Biggr]\\
&amp;+\frac{RQ/a}{4\pi\epsilon_0 r}-E_0r\cos\theta\left(1-\frac{R^3}{r^3}\right)
\end{aligned}
\tag{2}
\end{equation}</span> 求其负梯度，知： <span class="tex-math tex-display">\begin{equation}
\begin{aligned}
\vec E(\vec r)={}&amp;\frac{1}{4\pi\epsilon_0}\left[\frac{Q(\vec r-a\vec e_3)}{|\vec r-a\vec e_3|^3}-\frac{(RQ/a)(\vec r-R^2\vec e_3/a)}{|\vec r-R^2\vec e_3/a|^3}\right]\\
&amp;+\frac{(RQ/a)\vec r}{4\pi\epsilon_0r^3}+\vec E_0+\frac{R^3}{r^5}\left[3(\vec E_0\cdot\vec r)\vec r-r^2\vec E_0\right]
\end{aligned}
\tag{3}
\end{equation}</span> (3)式就是导体球外部空间的电场强度分布。在球坐标系中，也可以把(3)式等价地表为： <span class="tex-math tex-display">\begin{equation}
\begin{aligned}
\vec E(r,\theta)={}&amp;\frac{Q}{4\pi\epsilon_0}\Biggl\{\frac{(r-a\cos\theta)\vec e_r+a\sin\theta\,\vec e_\theta}{(r^2+a^2-2ar\cos\theta)^{3/2}}\\
&amp;-\frac{R}{a}\frac{\left[\left(r-\frac{R^2}{a}\cos\theta\right)\vec e_r+\frac{R^2}{a}\sin\theta\,\vec e_\theta\right]}{\left[r^2+\left(\frac{R^2}{a}\right)^2-2\left(\frac{R^2}{a}\right)r\cos\theta\right]^{3/2}}\Biggr\}\\
&amp;+E_0\cos\theta\,\vec e_r\left(1+2\frac{R^3}{r^3}\right)-E_0\sin\theta\,\vec e_\theta\left(1-\frac{R^3}{r^3}\right)\\
&amp;+\frac{(RQ/a)\vec e_r}{4\pi\epsilon_0r^2}
\end{aligned}
\tag{4}
\end{equation}</span> 按照(4)式，导体球表面外侧电场强度的径向分量是： <span class="tex-math tex-display">\begin{equation}
E_r(R,\theta)=-\frac{Q}{4\pi\epsilon_0R}\frac{(a^2-R^2)}{(R^2+a^2-2aR\cos\theta)^{3/2}}+3E_0\cos\theta+\frac{Q}{4\pi\epsilon_0aR}
\tag{5}
\end{equation}</span> 注意到导体球体内场强为零，故由电场强度分布满足的边界条件知导体球表面上的感应电荷面密度为： <span class="tex-math tex-display">\begin{equation}
\sigma=\epsilon_0E_r(R,\theta)=-\frac{Q}{4\pi R}\frac{(a^2-R^2)}{(R^2+a^2-2aR\cos\theta)^{3/2}}+3\epsilon_0E_0\cos\theta+\frac{Q}{4\pi aR}
\tag{6}
\end{equation}</span> 容易验证（考试不做要求），导体球表面上的感应电荷总量为零： <span class="tex-math tex-display">\begin{equation}
\int_S\sigma R^2\sin\theta\,d\theta\,d\phi=0
\tag{7}
\end{equation}</span></p>
<p><strong>评分规则：</strong>写出电势表达式(1)或者(2)可得 5 分，接下来求出场强(3)或者(4)再得 5 分；求出感应电荷面密度(6)式得 10 分。按错误公式 <span class="tex-math">\bm{E}=\nabla\varphi</span> 求场强扣 2 分；求极化电荷面密度 <span class="tex-math">\sigma_P</span> 不得分。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>请分别在笛卡尔直角坐标系、球坐标系和圆柱坐标系中找出均匀静磁场 <span class="tex-math">\bm{B}=B\bm{e}_3</span>（这里 <span class="tex-math">\bm{e}_3</span> 为笛卡尔直角坐标系 <span class="tex-math">z</span> 轴方向单位矢量）的一个矢量势（15 分），并指明相应矢势所在的规范（5 分）。</p>
<p><strong>【解答】</strong> 首先在笛卡尔直角坐标系中讨论。直角坐标系的基矢 <span class="tex-math">\bm{e}_1</span>，<span class="tex-math">\bm{e}_2</span> 和 <span class="tex-math">\bm{e}_3</span> 均为常矢量，且符合右手法则。注意到： <span class="tex-math tex-display">\begin{equation}
\nabla=\bm{e}_1\frac{\partial}{\partial x}+\bm{e}_2\frac{\partial}{\partial y}+\bm{e}_3\frac{\partial}{\partial z}
\tag{8}
\end{equation}</span> 我们有 <span class="tex-math">\nabla x=\bm{e}_1</span>。所以， <span class="tex-math tex-display">\begin{equation}
\bm{B}=B\bm{e}_3=B\bm{e}_1\times\bm{e}_2=B\nabla x\times\bm{e}_2=\nabla\times(Bx\bm{e}_2)
\tag{9}
\end{equation}</span> (9)式意味着我们可以把此均匀静磁场的矢势取作： <span class="tex-math tex-display">\begin{equation}
\bm{A}=Bx\bm{e}_2
\tag{10}
\end{equation}</span> 矢势所在的规范是库仑规范： <span class="tex-math tex-display">\begin{equation}
\nabla\cdot\bm{A}=\frac{\partial(Bx)}{\partial y}=0
\tag{11}
\end{equation}</span> 接下来我们在圆柱坐标系中讨论。圆柱坐标系的基矢分别为 <span class="tex-math">\bm{e}_\rho</span>，<span class="tex-math">\bm{e}_\phi</span> 和 <span class="tex-math">\bm{e}_3</span>，它们也形成右旋坐标系。梯度算符在圆柱坐标系中的表达式是： <span class="tex-math tex-display">\begin{equation}
\nabla=\bm{e}_\rho\frac{\partial}{\partial\rho}+\frac{\bm{e}_\phi}{\rho}\frac{\partial}{\partial\phi}+\bm{e}_3\frac{\partial}{\partial z}
\tag{12}
\end{equation}</span> 由此知 <span class="tex-math">\nabla\rho=\bm{e}_\rho</span> 及 <span class="tex-math">\nabla\phi=\bm{e}_\phi/\rho</span>。所以， <span class="tex-math tex-display">\begin{equation}
\begin{aligned}
\bm{B}&amp;=B\bm{e}_3=B\bm{e}_\rho\times\bm{e}_\phi=B\nabla\rho\times\rho\nabla\phi=\frac{1}{2}B\nabla\rho^2\times\nabla\phi\\
&amp;=\nabla\times\left[\frac{1}{2}B\rho^2\nabla\phi\right]=\nabla\times\left[\frac{1}{2}B\rho\,\bm{e}_\phi\right]
\end{aligned}
\tag{13}
\end{equation}</span> 即可把此均匀静磁场的矢势取作： <span class="tex-math tex-display">\begin{equation}
\bm{A}=\frac{1}{2}B\rho\,\bm{e}_\phi
\tag{14}
\end{equation}</span> 其所在的规范也是库仑规范： <span class="tex-math tex-display">\begin{equation}
\nabla\cdot\bm{A}=\frac{1}{2}B\nabla\rho\cdot\bm{e}_\phi=\frac{1}{2}B\bm{e}_\rho\cdot\bm{e}_\phi=0
\tag{15}
\end{equation}</span> 最后考虑球坐标系。球坐标系的基矢分别是 <span class="tex-math">\bm{e}_r</span>，<span class="tex-math">\bm{e}_\theta</span> 和 <span class="tex-math">\bm{e}_\phi</span>，梯度算符表达为： <span class="tex-math tex-display">\begin{equation}
\nabla=\bm{e}_r\frac{\partial}{\partial r}+\frac{\bm{e}_\theta}{r}\frac{\partial}{\partial\theta}+\frac{\bm{e}_\phi}{r\sin\theta}\frac{\partial}{\partial\phi}
\tag{16}
\end{equation}</span> 球坐标系与直角坐标系基矢之间存在关系 <span class="tex-math">\bm{e}_3=\cos\theta\,\bm{e}_r-\sin\theta\,\bm{e}_\theta</span>，见第 4 题提示。我们有： <span class="tex-math tex-display">\begin{equation}
\begin{aligned}
\bm{B}&amp;=B\bm{e}_3=B\cos\theta\,\bm{e}_r-B\sin\theta\,\bm{e}_\theta=B(\cos\theta\,\bm{e}_\theta+\sin\theta\,\bm{e}_r)\times\bm{e}_\phi\\
&amp;=B(r\cos\theta\nabla\theta+\sin\theta\nabla r)\times\bm{e}_\phi=B\nabla(r\sin\theta)\times(r\sin\theta\nabla\phi)\\
&amp;=\frac{1}{2}B\nabla(r^2\sin^2\theta)\times\nabla\phi=\nabla\times\left[\frac{1}{2}Br^2\sin^2\theta\nabla\phi\right]\\
&amp;=\nabla\times\left[\frac{1}{2}Br\sin\theta\,\bm{e}_\phi\right]
\end{aligned}
\tag{17}
\end{equation}</span> 此均匀静磁场的矢势在球坐标系中可取为： <span class="tex-math tex-display">\begin{equation}
\bm{A}=\frac{1}{2}Br\sin\theta\,\bm{e}_\phi
\tag{18}
\end{equation}</span> 当然，若使用球坐标与圆柱坐标之间的关系，<span class="tex-math">\rho=r\sin\theta</span>，也可由(14)式直接写出矢势(18)。其所在的规范也是库仑规范： <span class="tex-math tex-display">\begin{equation}
\nabla\cdot\bm{A}=\frac{1}{2}B\nabla(r^2\sin\theta)\cdot\frac{\bm{e}_\phi}{r}=0
\tag{19}
\end{equation}</span></p>
<p><strong>评分规则：</strong>每写出矢势的一个正确表达式均得 5 分，规范全写对得 5 分。写错一个矢势扣 5 分，写错一个规范扣 1 分。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>一谐振腔的几何尺寸为 <span class="tex-math">a\times a\times 2a</span>，腔壁为理想导体，腔内电磁场的电场强度分布是： <span class="tex-math tex-display">E_x=E_0\sin\left(\frac{\pi y}{a}\right)\sin\left(\frac{\pi z}{a}\right)\exp(-i\omega t),\qquad E_y=E_z=0</span> 式中 <span class="tex-math">\omega=\gamma\pi c/a</span> 为谐振频率，<span class="tex-math">c</span> 为真空中的光速，<span class="tex-math">\gamma</span> 因子的取值待定。请计算腔内电磁场的磁感应强度分布 <span class="tex-math">\bm{B}</span>（15 分）以及 <span class="tex-math">\gamma</span> 因子（5 分）。</p>
<p><strong>【解答】</strong> 把题设电场强度分布与谐振腔内模式电磁波的标准形式 <span class="tex-math tex-display">\begin{equation}
E_x=A_1\cos\left(\frac{m\pi x}{a}\right)\sin\left(\frac{n\pi y}{a}\right)\sin\left(\frac{p\pi z}{2a}\right)\exp(-i\omega_{mnp}t)
\tag{20}
\end{equation}</span> 作比较，可知 <span class="tex-math">A_1=E_0</span>，<span class="tex-math">m=0</span>，<span class="tex-math">n=1</span> 且 <span class="tex-math">p=2</span>。如此，谐振频率是： <span class="tex-math tex-display">\begin{equation}
\omega_{012}=\pi c\sqrt{\left(\frac{1}{a}\right)^2+\left(\frac{2}{2a}\right)^2}=\frac{\pi c}{a}\sqrt{2}
\tag{21}
\end{equation}</span> 即 <span class="tex-math">\gamma=\sqrt{2}</span>。腔内电磁场的磁感应强度分布由法拉第电磁感应定律确定： <span class="tex-math tex-display">\begin{equation}
\bm{B}=-\frac{i}{\omega_{012}}\nabla\times\bm{E}=-\frac{ia}{\sqrt{2}\pi c}\left(\bm{e}_2\frac{\partial E_x}{\partial z}-\bm{e}_3\frac{\partial E_x}{\partial y}\right)
\tag{22}
\end{equation}</span> 换言之， <span class="tex-math tex-display">\begin{equation}
\begin{aligned}
&amp;B_x=0\\
&amp;B_y=-\frac{iE_0}{\sqrt{2}c}\sin\left(\frac{\pi y}{a}\right)\cos\left(\frac{\pi z}{a}\right)\exp\left(-i\sqrt{2}\pi ct/a\right)\\
&amp;B_z=\frac{iE_0}{\sqrt{2}c}\cos\left(\frac{\pi y}{a}\right)\sin\left(\frac{\pi z}{a}\right)\exp\left(-i\sqrt{2}\pi ct/a\right)
\end{aligned}
\tag{23}
\end{equation}</span></p>
<p><strong>评分规则：</strong>写出 <span class="tex-math">\gamma</span> 因子的正确取值得 5 分；写对磁感应强度的每一直角分量得 5 分，写错或者漏写不得分。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>空间中存在着两个紧靠在一起的、以相同角频率 <span class="tex-math">\omega</span> 振动的电偶极子。设电偶极矩之间的相位差为 <span class="tex-math">\pi/2</span>，振幅的大小均为 <span class="tex-math">p_0</span>，但方向互成 <span class="tex-math">\alpha</span> 角。(1) 假设二偶极子的电偶极矩形成 <span class="tex-math">xy</span> 平面，其中一个偶极子的电偶极矩沿着 <span class="tex-math">x</span> 轴方向振荡，请写出二偶极子构成体系的、复数化的总电偶极矩矢量（5 分）；(2) 采取球坐标系计算电偶极辐射场的场强分布（10 分）和平均能流密度矢量的角分布（5 分）。</p>
<p><strong>Hint：</strong>笛卡尔直角坐标系与球坐标系基矢之间的关系是， <span class="tex-math tex-display">\begin{aligned}
&amp;\bm{e}_x=\sin\theta\cos\phi\,\bm{e}_r+\cos\theta\cos\phi\,\bm{e}_\theta-\sin\phi\,\bm{e}_\phi,\qquad
\bm{e}_y=\sin\theta\sin\phi\,\bm{e}_r+\cos\theta\sin\phi\,\bm{e}_\theta+\cos\phi\,\bm{e}_\phi,\\
&amp;\bm{e}_z=\cos\theta\,\bm{e}_r-\sin\theta\,\bm{e}_\theta.
\end{aligned}</span></p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\bm{p}_1=p_0\bm{e}_x\exp(-i\omega t)</span>，则： <span class="tex-math tex-display">\bm{p}_2=p_0(\cos\alpha\,\bm{e}_x+\sin\alpha\,\bm{e}_y)\exp\left(-i\omega t+i\frac{\pi}{2}\right)=ip_0(\cos\alpha\,\bm{e}_x+\sin\alpha\,\bm{e}_y)\exp(-i\omega t)</span> 式中 <span class="tex-math">\bm{e}_x</span> 和 <span class="tex-math">\bm{e}_y</span> 分别是 <span class="tex-math">x</span> 轴与 <span class="tex-math">y</span> 轴的单位矢量。因此，体系的总电偶极矩矢量为： <span class="tex-math tex-display">\begin{equation}
\bm{p}=\bm{p}_1+\bm{p}_2=p_0[(1+i\cos\alpha)\bm{e}_x+i\sin\alpha\,\bm{e}_y]\exp(-i\omega t)
\tag{24}
\end{equation}</span> 或者采取球坐标系， <span class="tex-math tex-display">\begin{equation}
\bm{p}=p_0\left\{
\begin{aligned}
&amp;[\cos\phi+i\cos(\phi-\alpha)](\sin\theta\,\bm{e}_r+\cos\theta\,\bm{e}_\theta)\\
&amp;\quad-[\sin\phi+i\sin(\phi-\alpha)]\bm{e}_\phi
\end{aligned}
\right\}\exp(-i\omega t)
\tag{25}
\end{equation}</span> 电偶极辐射的推迟矢势为： <span class="tex-math tex-display">\begin{equation}
\bm{A}=\frac{\mu_0e^{ikr}}{4\pi r}\dot{\bm{p}}=-i\omega\frac{\mu_0e^{ikr}}{4\pi r}\bm{p},\qquad k=\frac{\omega}{c}
\tag{26}
\end{equation}</span> 辐射电磁场的场强 <span class="tex-math tex-display">\begin{equation}
\begin{aligned}
\bm{B}&amp;=ik\bm{e}_r\times\bm{A}=\frac{\mu_0\omega^2e^{ikr}}{4\pi cr}\bm{e}_r\times\bm{p}\\
&amp;=\frac{\mu_0\omega^2p_0}{4\pi c}\frac{\exp[i(kr-\omega t)]}{r}\bigl\{[\sin\phi+i\sin(\phi-\alpha)]\bm{e}_\theta+\cos\theta[\cos\phi+i\cos(\phi-\alpha)]\bm{e}_\phi\bigr\}
\end{aligned}
\tag{27}
\end{equation}</span> <span class="tex-math tex-display">\begin{equation}
\begin{aligned}
\bm{E}&amp;=c\bm{B}\times\bm{e}_r\\
&amp;=\frac{\omega^2p_0}{4\pi\epsilon_0c^2}\frac{\exp[i(kr-\omega t)]}{r}\bigl\{-[\sin\phi+i\sin(\phi-\alpha)]\bm{e}_\phi+\cos\theta[\cos\phi+i\cos(\phi-\alpha)]\bm{e}_\theta\bigr\}
\end{aligned}
\tag{28}
\end{equation}</span> 平均能流密度矢量为： <span class="tex-math tex-display">\begin{equation}
\langle\bm{S}\rangle=\frac{1}{2\mu_0}\Re(\bm{E}^*\times\bm{B})=\frac{1}{2\mu_0}\Re[(c\bm{B}^*\times\bm{e}_r)\times\bm{B}]=\frac{c}{2\mu_0}|\bm{B}|^2\bm{e}_r
\tag{29}
\end{equation}</span> 其角分布是： <span class="tex-math tex-display">\begin{equation}
f(\theta,\phi)=\sin^2\phi+\sin^2(\phi-\alpha)+\cos^2\theta[\cos^2\phi+\cos^2(\phi-\alpha)]
\tag{30}
\end{equation}</span></p>
<p><strong>评分规则：</strong>写出复数化电偶极矩(24)或者(25)得 5 分，写错不得分；写出场强分布的表达式(27)和(28)各得 5 分，漏写或者写错不得分；求出角分布(30)得 5 分，写错不得分。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>某磁偶极子以速度 <span class="tex-math">\bm{v}=c\bm{\beta}</span> 在实验室参考系 <span class="tex-math">S</span> 中作匀速直线运动，其磁偶极矩在自身系 <span class="tex-math">S'</span> 和实验室系 <span class="tex-math">S</span> 中分别是 <span class="tex-math">\bm{m}'</span> 与 <span class="tex-math">\bm{m}</span>. 已知： <span class="tex-math tex-display">\bm{m}=\bm{m}'-\frac{(\gamma-1)}{\gamma\beta^2}\bm{\beta}(\bm{\beta}\cdot\bm{m}')</span> 式中 <span class="tex-math">\gamma=1/\sqrt{1-\beta^2}</span>，且磁偶极子激发的电磁势在 <span class="tex-math">S'</span> 系中表达为： <span class="tex-math tex-display">\bm{A}'=\frac{\mu_0}{4\pi}\frac{\bm{m}'\times\bm{r}'}{r'^3},\qquad\varphi'=0</span> 这里 <span class="tex-math">\bm{r}'</span> 是场点在自身系 <span class="tex-math">S'</span> 中相对于磁偶极子的位置矢量，<span class="tex-math">r'</span> 是其大小。(1) 请采取 Lorenz 规范，写出 <span class="tex-math">S</span> 系中电磁势的表达式（16 分，矢势与标势各 8 分）；(2) 在非相对论极限下，<span class="tex-math">S</span> 系中的电磁标势等同于一个坐落在磁偶极子占据点的电偶极子所激发的静电势。请写出这个等价电偶极子的电偶极矩 <span class="tex-math">\bm{p}</span>（4 分）。</p>
<p><strong>Requirement：</strong>要求用实验室参考系 <span class="tex-math">S</span> 中的物理量，例如磁偶极矩 <span class="tex-math">\bm{m}</span> 和场点的位置矢径 <span class="tex-math">\bm{r}</span> 表达出 <span class="tex-math">S</span> 系中的电磁势，否则不算完整的解答。</p>
<p><strong>【解答】</strong> Lorenz 规范中的电磁势 <span class="tex-math">A_\mu=(\bm{A},\ i\varphi/c)</span> 形成 Minkowski 空间中的 4-矢量，<span class="tex-math">A_\mu=a_{\nu\mu}A'_\nu</span>。所以，磁偶极子在 <span class="tex-math">S</span> 系中激发的电磁势为： <span class="tex-math tex-display">\begin{equation}
\bm{A}=\bm{A}'+\frac{\gamma^2}{\gamma+1}(\bm{\beta}\cdot\bm{A}')\bm{\beta},\qquad\varphi=\gamma c(\bm{\beta}\cdot\bm{A}')
\tag{31}
\end{equation}</span> 式中， <span class="tex-math tex-display">\begin{equation}
\bm{A}'=\frac{\mu_0}{4\pi}\frac{\bm{m}'\times\bm{r}'}{r'^3}
\tag{32}
\end{equation}</span> 根据 Lorentz 变换并在 <span class="tex-math">S</span> 系中取观测时刻为 <span class="tex-math">t=0</span>，我们有： <span class="tex-math tex-display">\begin{equation}
\bm{r}'=\bm{r}+\frac{\gamma^2}{\gamma+1}(\bm{\beta}\cdot\bm{r})\bm{\beta}
\tag{33}
\end{equation}</span> 其大小为： <span class="tex-math tex-display">\begin{equation}
r'=\sqrt{r^2+\gamma^2(\bm{\beta}\cdot\bm{r})^2}
\tag{34}
\end{equation}</span> 此外，按题目给出的信息知： <span class="tex-math tex-display">\begin{equation}
\bm{m}\cdot\bm{\beta}=\frac{1}{\gamma}\bm{m}'\cdot\bm{\beta}
\tag{35}
\end{equation}</span> 换言之， <span class="tex-math tex-display">\begin{equation}
\bm{m}'=\bm{m}+\frac{(\gamma-1)}{\beta^2}(\bm{m}\cdot\bm{\beta})\bm{\beta}=\bm{m}+\frac{\gamma^2}{\gamma+1}(\bm{m}\cdot\bm{\beta})\bm{\beta}
\tag{36}
\end{equation}</span> 利用(33)式与(36)式可知： <span class="tex-math tex-display">\begin{equation}
\bm{m}'\times\bm{r}'=\bm{m}\times\bm{r}+\frac{\gamma^2}{\gamma+1}[(\bm{r}\cdot\bm{\beta})(\bm{m}\times\bm{\beta})-(\bm{m}\cdot\bm{\beta})(\bm{r}\times\bm{\beta})]
\tag{37}
\end{equation}</span> 结合(32)、(34)和(37)式，可以把 <span class="tex-math">\bm{A}'</span> 用 <span class="tex-math">S</span> 系中的物理量表达为： <span class="tex-math tex-display">\begin{equation}
\bm{A}'=\frac{\mu_0}{4\pi}\frac{\bm{m}\times\bm{r}+\frac{\gamma^2}{\gamma+1}[(\bm{r}\cdot\bm{\beta})(\bm{m}\times\bm{\beta})-(\bm{m}\cdot\bm{\beta})(\bm{r}\times\bm{\beta})]}{[r^2+\gamma^2(\bm{r}\cdot\bm{\beta})^2]^{3/2}}
\tag{38}
\end{equation}</span> 于是， <span class="tex-math tex-display">\begin{equation}
\bm{A}'\cdot\bm{\beta}=\frac{\mu_0}{4\pi}\frac{(\bm{m}\times\bm{r})\cdot\bm{\beta}}{[r^2+\gamma^2(\bm{r}\cdot\bm{\beta})^2]^{3/2}}
\tag{39}
\end{equation}</span> 把(38)与(39)式代回到(31)中，即得磁偶极子在 <span class="tex-math">S</span> 系中激发的电磁势的最终表达式： <span class="tex-math tex-display">\begin{equation}
\begin{aligned}
\bm{A}={}&amp;\frac{\mu_0}{4\pi}\frac{\bm{m}\times\bm{r}+\frac{\gamma^2}{\gamma+1}[(\bm{r}\cdot\bm{\beta})(\bm{m}\times\bm{\beta})-(\bm{m}\cdot\bm{\beta})(\bm{r}\times\bm{\beta})]}{[r^2+\gamma^2(\bm{r}\cdot\bm{\beta})^2]^{3/2}}\\
&amp;+\frac{\mu_0}{4\pi}\frac{\gamma^2}{\gamma+1}\frac{[(\bm{m}\times\bm{r})\cdot\bm{\beta}]\bm{\beta}}{[r^2+\gamma^2(\bm{r}\cdot\bm{\beta})^2]^{3/2}}
\end{aligned}
\tag{40}
\end{equation}</span> <span class="tex-math tex-display">\begin{equation}
\varphi=\gamma c\frac{\mu_0}{4\pi}\frac{(\bm{m}\times\bm{r})\cdot\bm{\beta}}{[r^2+\gamma^2(\bm{r}\cdot\bm{\beta})^2]^{3/2}}
\tag{41}
\end{equation}</span> 在非相对论极限下，<span class="tex-math">\beta\ll1</span>，<span class="tex-math">\gamma\sim1</span>，在(41)式中略去 <span class="tex-math">\mathcal{O}(\beta^2)</span>，可得： <span class="tex-math tex-display">\begin{equation}
\varphi\approx\frac{\bm{r}\cdot(\bm{v}\times\bm{m})}{4\pi\epsilon_0c^2r^3}=\frac{1}{4\pi\epsilon_0}\frac{\bm{p}\cdot\bm{r}}{r^3}
\tag{42}
\end{equation}</span> 式中， <span class="tex-math tex-display">\begin{equation}
\bm{p}=\frac{\bm{v}\times\bm{m}}{c^2}
\tag{43}
\end{equation}</span></p>
<p><strong>评分规则：</strong>求出电磁势的正确表达式(40)和(41)各得 8 分，求出等效电偶极矩(43)得 4 分；电磁势的变换法则(31)写错扣 5 分；把 <span class="tex-math">\bm{m}'</span> 用 <span class="tex-math">\bm{m}</span> 表达的公式(36)若写错扣 4 分；若等效电偶极矩(43)出现符号错误则扣 1 分。</p>
</dd>
</dl>
</div>
