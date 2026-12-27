---
pageClass: material-page
title: "电磁学 C 期末复习提纲"
---

# 电磁学 C 期末复习提纲

<div class="exam-links">

[全部资料](/materials/) · [电磁学（A/B/C/H）](/physics/electromagnetism/) · [下载 PDF（149 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/physics-review/pdf/electromagnetism-c-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/physics-review/electromagnetism-c-final.tex)

</div>

> **复习提纲**　梳理磁场、电磁感应、暂态电路、麦克斯韦方程和电磁波，附教材习题定位。 据阿笠博士的电磁学 C 期末知识总结改写，保留《电磁学与电动力学（上册）》题号，补充条件与推导。

<div class="exam-body" v-pre>
<p>据阿笠博士的电磁学 C 期末复习材料重整，保留原来的 18 个主题。习题编号均指原材料所用的《电磁学与电动力学（上册）》。习题号供定位，具体课程进度以授课安排为准。</p>
</div>

## 一、常用电流分布的磁场

<div class="exam-body" v-pre>
<p>以下各式先按真空求解，方向由右手定则确定。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><strong>直导线（5.2）</strong>场点到直线的垂距为 <span class="tex-math">r_0</span>。沿电流从端点 1 到端点 2，记各端点到场点的矢量与电流方向的夹角为 <span class="tex-math">\theta_1,\theta_2</span>。则 <span class="tex-math tex-display">B=\frac{\mu_0 I}{4\pi r_0}(\cos\theta_1-\cos\theta_2).</span> 无限长时取 <span class="tex-math">0,\pi</span>，得到 <span class="tex-math">B=\mu_0I/(2\pi r_0)</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>圆环（5.5）</strong>半径 <span class="tex-math">R</span> 的单匝圆环在轴上 <span class="tex-math">z</span> 处有 <span class="tex-math">B_z=\mu_0IR^2/[2(R^2+z^2)^{3/2}]</span>，轴正向按电流定向。中心场为 <span class="tex-math">\mu_0I/(2R)</span>，远处场按 <span class="tex-math">|z|^{-3}</span> 衰减。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>长螺线管（5.7）</strong>无限长密绕线圈每单位长度 <span class="tex-math">n</span> 匝，等效面电流密度 <span class="tex-math">K=nI</span>，内部 <span class="tex-math">B=\mu_0 nI=\mu_0K</span>，外部为零。有限长线圈在端部会偏离这一近似。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>磁偶极子（5.6）</strong>小线圈的磁矩 <span class="tex-math">\bm m=NI A\bm n</span>。当 <span class="tex-math">r</span> 远大于线圈尺度时， <span class="tex-math tex-display">\bm B(\bm r)\simeq\frac{\mu_0}{4\pi r^3}
[3(\bm m\cdot\hat{\bm r})\hat{\bm r}-\bm m].</span> 同一距离处，轴线上场强是赤道面上场强的两倍，方向相反。</p>
</dd>
</dl>
</div>

## 二、通量和环量（5.12）

<div class="exam-body" v-pre>
<p>真空稳恒电流产生的磁场满足 <span class="tex-math tex-display">\oiint_{\partial\Omega}\bm B\cdot\mathrm d\bm A=0,\qquad
\oint_{\partial S}\bm B\cdot\mathrm d\bm l=\mu_0 I_{\rm enc}.</span> 第一式对应 <span class="tex-math">\nabla\cdot\bm B=0</span>，第二式对应 <span class="tex-math">\nabla\times\bm B=\mu_0\bm J</span>。选择与对称性匹配的环路，使 <span class="tex-math">\bm B</span> 在各段上与切向平行且等大小，或垂直而不贡献环量。</p>
<p><strong>例</strong>半径 <span class="tex-math">a</span> 的无限长实心圆导线中电流均匀分布。<span class="tex-math">r&lt;a</span> 时穿过环路的电流为 <span class="tex-math">Ir^2/a^2</span>，故 <span class="tex-math">B_\phi=\mu_0Ir/(2\pi a^2)</span>。<span class="tex-math">r&gt;a</span> 时 <span class="tex-math">B_\phi=\mu_0I/(2\pi r)</span>。两式在 <span class="tex-math">a</span> 处连续。</p>
</div>

## 三、毕奥–萨伐尔定律

<div class="exam-body" v-pre>
<p>对电流元处的位置 <span class="tex-math">\bm r'</span> 和观察点 <span class="tex-math">\bm r</span>，令 <span class="tex-math">\bm R=\bm r-\bm r'</span>， <span class="tex-math tex-display">\bm B(\bm r)=\frac{\mu_0I}{4\pi}
\int_C\frac{\mathrm d\bm l'\times\bm R}{R^3}.</span> 半径 <span class="tex-math">a</span>、圆心角 <span class="tex-math">\alpha</span> 的圆弧对圆心的贡献为 <span class="tex-math">\mu_0I\alpha/(4\pi a)</span>，<span class="tex-math">\alpha</span> 以弧度计。过圆心的径向引线贡献为零。对有多个弧段的图形，为各段先定正负方向再求和。</p>
</div>

## 四、磁化、磁化电流与磁矩（6.10、6.11）

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\bm B=\mu_0(\bm H+\bm M),\qquad
\nabla\times\bm H=\bm J_{\rm f}\quad\text{（稳恒时）}.</span> 线性各向同性介质中 <span class="tex-math">\bm M=\chi_m\bm H</span>，<span class="tex-math">\mu_r=1+\chi_m</span>，<span class="tex-math">\mu=\mu_0\mu_r</span>，故 <span class="tex-math">\bm B=\mu\bm H</span>。体磁化电流密度为 <span class="tex-math">\bm J_{\rm b}=\nabla\times\bm M</span>。设 <span class="tex-math">\bm n</span> 从介质 1 指向 2，界面磁化电流密度为 <span class="tex-math tex-display">\bm K_{\rm b}=(\bm M_1-\bm M_2)\times\bm n .</span> 均匀磁化的有限柱体内部 <span class="tex-math">\bm J_{\rm b}=0</span>，侧壁仍可有环流。对区域 <span class="tex-math">\Omega</span>，总磁矩 <span class="tex-math">\bm m=\int_\Omega\bm M\,\mathrm{d}^3r</span>。固定磁矩的小磁体在缓变外场中有 <span class="tex-math tex-display">U=-\bm m\cdot\bm B_{\rm ext},\quad
\bm F=\nabla(\bm m\cdot\bm B_{\rm ext}),\quad
\bm\tau=\bm m\times\bm B_{\rm ext}.</span> 均匀外场中合力为零，力矩仍可使磁体转动。</p>
</div>

## 五、磁场边界条件

<div class="exam-body" v-pre>
<p>沿用从 1 指向 2 的法向。跨界取扁圆柱和窄矩形，分别用磁通量和 <span class="tex-math">\bm H</span> 的环量得到 <span class="tex-math tex-display">\bm n\cdot(\bm B_2-\bm B_1)=0,\qquad
\bm n\times(\bm H_2-\bm H_1)=\bm K_{\rm f}.</span> 没有自由面电流时 <span class="tex-math">H_t</span> 连续。已用 <span class="tex-math">\bm H</span> 吸收磁化效应，右侧只计自由面电流。</p>
</div>

## 六、分区磁介质中的场

<div class="exam-body" v-pre>
<p>无限长直电流 <span class="tex-math">I</span> 垂直纸面向外，周围空间由过轴的半平面等分为三块，磁导率分别为 <span class="tex-math">\mu_1,\mu_2,\mu_3</span>。各扇区取环向场，在径向界面上环向场恰沿法向，所以 <span class="tex-math">B</span> 连续，各段的 <span class="tex-math">H_i=B/\mu_i</span> 可不同。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/electromagnetism-c-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>半径 <span class="tex-math">r</span> 的圆周上有 <span class="tex-math tex-display">\frac{2\pi r}3\sum_{i=1}^3H_i=I,\qquad
B=\frac{3I}{2\pi r\,(1/\mu_1+1/\mu_2+1/\mu_3)} .</span> 若第 <span class="tex-math">i</span> 块张角为 <span class="tex-math">\alpha_i</span>，把每段弧长换为 <span class="tex-math">r\alpha_i</span>，可得 <span class="tex-math">B=I/(r\sum_i\alpha_i/\mu_i)</span>。当三块材料相同时应还原均匀介质结果。</p>
</div>

## 七、磁路（6.19）

<div class="exam-body" v-pre>
<p>忽略漏磁和边缘效应，长度 <span class="tex-math">l</span>、截面积 <span class="tex-math">A</span> 的均匀一段磁路有磁阻 <span class="tex-math">\mathcal R=l/(\mu A)</span>。线圈提供磁动势 <span class="tex-math">NI</span>，各段串联时磁通 <span class="tex-math">\Phi=NI/\sum_i\mathcal R_i</span>，<span class="tex-math">B_i=\Phi/A_i</span>。并联支路共享磁势差，总磁通为支路磁通之和。</p>
<p>例如等截面铁芯长 <span class="tex-math">l</span>，相对磁导率 <span class="tex-math">\mu_r</span>，另有气隙 <span class="tex-math">d</span>，则 <span class="tex-math">B=\mu_0NI/(d+l/\mu_r)</span>。即使气隙很窄，当 <span class="tex-math">d\gg l/\mu_r</span> 时也会主导总磁阻。</p>
</div>

## 八、磁能（8.2）

<div class="exam-body" v-pre>
<p>线性、无磁滞介质有 <span class="tex-math">u_m=\bm B\cdot\bm H/2</span>，各向同性时等于 <span class="tex-math">B^2/(2\mu)</span>。磁能 <span class="tex-math">W_m=\int_\Omega u_m\,\mathrm{d}^3r</span>。真空取 <span class="tex-math">\mu_0</span>。例如同轴电缆两导体间 <span class="tex-math">a&lt;r&lt;b</span> 的磁场为 <span class="tex-math">B_\phi=\mu I/(2\pi r)</span>，介质区每单位长度储能 <span class="tex-math tex-display">W'_m=\int_a^b\frac{B^2}{2\mu}2\pi r\,\mathrm{d}r
=\frac{\mu I^2}{4\pi}\ln\frac ba .</span> 与 <span class="tex-math">L'I^2/2</span> 比较得到这部分的单位长度电感 <span class="tex-math">L'=\mu\ln(b/a)/(2\pi)</span>。</p>
</div>

## 九、粒子、导线与界面受力（6.3）

<div class="exam-body" v-pre>
<p>点电荷受磁力 <span class="tex-math">\bm F=q\bm v\times\bm B</span>，该力与速度垂直。导线受力为 <span class="tex-math">\bm F=I\int_A^B\mathrm d\bm l\times\bm B</span>。匀强场中可化为 <span class="tex-math">I(\bm r_B-\bm r_A)\times\bm B</span>，闭合回路的合力为零。</p>
<p>对真空中的带电薄层或面电流，可取两侧场的平均值计算面力，避免把薄层自身的奇异场重复算入。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>半径 <span class="tex-math">R</span> 的均匀带电球壳，外侧法向场 <span class="tex-math">E_+=Q/(4\pi\varepsilon_0R^2)</span>，内侧为零。向外的压强为 <span class="tex-math">p_e=[Q/(4\pi R^2)]E_+/2=Q^2/(32\pi^2\varepsilon_0R^4)</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>半径 <span class="tex-math">R</span> 的无限长薄圆柱壳沿轴向均匀通电，<span class="tex-math">K=I/(2\pi R)</span>，外侧环向场 <span class="tex-math">B_+=\mu_0K</span>，内侧为零。由 <span class="tex-math">\bm K\times\bm B_{\rm avg}</span> 得向内的压强 <span class="tex-math">p_m=\mu_0I^2/(8\pi^2R^2)</span>。</p>
</dd>
</dl>
<p>两个例子分别是纯法向电场和纯切向磁场。一般界面要分别考虑法向和切向分量，不能只比较能量密度的大小。</p>
</div>

## 十、动生与感生电动势（7.2、7.7）

<div class="exam-body" v-pre>
<p>对于速度为 <span class="tex-math">\bm v</span> 的一段导线，沿 <span class="tex-math">A\to B</span> 的动生电动势为 <span class="tex-math">\int_A^B(\bm v\times\bm B)\cdot\mathrm d\bm l</span>。对随导线运动的闭合回路，沿右手定向有 <span class="tex-math tex-display">\mathcal E=\oint_{\partial S(t)}(\bm v\times\bm B)\cdot\mathrm d\bm l
-\int_{S(t)}\frac{\partial\bm B}{\partial t}\cdot\mathrm d\bm A
=-\frac{\mathrm d}{\mathrm dt}\int_{S(t)}\bm B\cdot\mathrm d\bm A .</span></p>
<p><strong>例</strong>规定纸面向外为正法向，逆时针为回路正向。环半径 <span class="tex-math">r=r_0+vt</span>，外场 <span class="tex-math">B=B_0+\lambda t</span> 沿正法向。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/materials/electromagnetism-c-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p>环元的 <span class="tex-math">\bm v\times\bm B</span> 沿负切向，故 <span class="tex-math">\mathcal E_{\rm mot}=-2\pi rvB</span>，感生部分 <span class="tex-math">\mathcal E_{\rm ind}=-\pi r^2\lambda</span>。两项相加恰为 <span class="tex-math">-\mathrm d(\pi r^2B)/\mathrm dt</span>。若已经对总磁通求导，就无需再加动生部分。</p>
</div>

## 十一、涡旋电场（7.6）

<div class="exam-body" v-pre>
<p>固定回路满足 <span class="tex-math">\oint\bm E\cdot\mathrm d\bm l=-\int_S\partial_t\bm B\cdot\mathrm d\bm A</span>。例如轴向磁场仅存在于半径 <span class="tex-math">a</span> 内，内部均匀且随时间改变。取圆环正向与轴向成右手关系，由环量求得感应场 <span class="tex-math tex-display">E_\phi(r)=
\begin{cases}
-r\dot B/2,&amp;r\le a,\\
-a^2\dot B/(2r),&amp;r&gt;a.
\end{cases}</span> 外部即使局部 <span class="tex-math">\partial_t\bm B=0</span>，环路围住的磁通仍在变化。两式在 <span class="tex-math">r=a</span> 连续。</p>
</div>

## 十二、自感与互感（8.4、7.8）

<div class="exam-body" v-pre>
<p>多匝线圈用磁链 <span class="tex-math">\Psi=\sum_k\Phi_k</span>，各匝磁通相同才可写成 <span class="tex-math">N\Phi</span>。固定几何、线性互易介质中，选定两绕组的正方向后，取带符号的互感 <span class="tex-math">M</span>， <span class="tex-math tex-display">\Psi_1=L_1I_1+MI_2,\qquad \Psi_2=MI_1+L_2I_2,\qquad
\mathcal E_i=-\frac{\mathrm d\Psi_i}{\mathrm dt}.</span> 只给线圈 1 通电时 <span class="tex-math">\mathcal E_2=-M\dot I_1</span>。若两线圈相对移动，还要保留 <span class="tex-math">-I_1\dot M</span> 一项。反转一个线圈的参考方向会改变 <span class="tex-math">M</span> 的符号。</p>
</div>

## 十三、线圈储能（8.1、8.3）

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">W=\tfrac12L_1I_1^2+\tfrac12L_2I_2^2+MI_1I_2 .</span> 这里 <span class="tex-math">M</span> 已带方向约定。磁通相助时交叉项为正，相消时为负。能量非负要求 <span class="tex-math">M^2\le L_1L_2</span>。两线圈串联时令 <span class="tex-math">I_1=I_2=I</span>，得 <span class="tex-math">L_{\rm eq}=L_1+L_2+2M</span>，反接其中一个则将 <span class="tex-math">M</span> 换为 <span class="tex-math">-M</span>。</p>
</div>

## 十四、暂态电路

<div class="exam-body" v-pre>
<p>电容电压和电感电流在没有冲激电流、冲激电压时连续。先求 <span class="tex-math">0^-</span>，再将连续的量带入 <span class="tex-math">0^+</span> 的回路方程。下面以恒定电压 <span class="tex-math">\mathcal E_0</span> 在 <span class="tex-math">t=0</span> 接通、初始电荷和电流均为零为例。</p>
<p><strong>串联 <span class="tex-math">RC</span></strong><span class="tex-math">R\dot Q+Q/C=\mathcal E_0</span>，时间常数 <span class="tex-math">\tau=RC</span>。 <span class="tex-math tex-display">Q=C\mathcal E_0(1-\mathrm{e}^{-t/\tau}),\qquad
I=\frac{\mathcal E_0}R\mathrm{e}^{-t/\tau}.</span> 初始电流由 <span class="tex-math">R</span> 限制，最终电容电压为 <span class="tex-math">\mathcal E_0</span>。</p>
<p><strong>串联 <span class="tex-math">RL</span></strong><span class="tex-math">L\dot I+RI=\mathcal E_0</span>，时间常数 <span class="tex-math">\tau=L/R</span>。 <span class="tex-math tex-display">I=\frac{\mathcal E_0}R(1-\mathrm{e}^{-t/\tau}),\qquad
U_L=\mathcal E_0\mathrm{e}^{-t/\tau}.</span> 若起初已有储能，单一时间常数的电路可写为 <span class="tex-math">x(t)=x(\infty)+[x(0^+)-x(\infty)]\mathrm{e}^{-t/\tau}</span>，<span class="tex-math">x</span> 取电容电压或电感电流。</p>
<p><strong>理想串联 <span class="tex-math">LC</span></strong><span class="tex-math">L\ddot Q+Q/C=\mathcal E_0</span>，固有角频率为 <span class="tex-math">\omega_0=1/\sqrt{LC}</span>。把 <span class="tex-math">Q-C\mathcal E_0</span> 当作振子坐标，得到 <span class="tex-math tex-display">Q=C\mathcal E_0(1-\cos\omega_0t),\qquad
I=\frac{\mathcal E_0}{\omega_0L}\sin\omega_0t .</span> 无电阻时振荡持续。检验 <span class="tex-math">I(0)=0</span> 且 <span class="tex-math">\dot I(0)=\mathcal E_0/L</span>。</p>
</div>

## 十五、麦克斯韦方程组

<div class="exam-body" v-pre>
<p>宏观介质中，下标 <span class="tex-math">\rm f</span> 表示自由源， <span class="tex-math tex-display">\begin{aligned}
\nabla\cdot\bm D&amp;=\rho_{\rm f},&amp;
\nabla\times\bm E&amp;=-\partial_t\bm B,\\
\nabla\cdot\bm B&amp;=0,&amp;
\nabla\times\bm H&amp;=\bm J_{\rm f}+\partial_t\bm D .
\end{aligned}</span> 对固定曲面及其定向边界写成积分形式， <span class="tex-math tex-display">\begin{aligned}
\oiint_{\partial\Omega}\bm D\cdot\mathrm d\bm A &amp;= Q_{{\rm f},{\rm in}},&amp;
\oint_{\partial S}\bm E\cdot\mathrm d\bm l
&amp;=-\frac{\mathrm d}{\mathrm dt}\int_S\bm B\cdot\mathrm d\bm A,\\
\oiint_{\partial\Omega}\bm B\cdot\mathrm d\bm A&amp;=0,&amp;
\oint_{\partial S}\bm H\cdot\mathrm d\bm l
&amp;=I_{\rm f}+\frac{\mathrm d}{\mathrm dt}\int_S\bm D\cdot\mathrm d\bm A .
\end{aligned}</span> 真空取 <span class="tex-math">\bm D=\varepsilon_0\bm E,\ \bm H=\bm B/\mu_0</span>。若题目还说明无源，才令 <span class="tex-math">\rho_{\rm f}=0,\bm J_{\rm f}=0</span>。</p>
</div>

## 十六、位移电流与电荷守恒（10.1 至 10.3）

<div class="exam-body" v-pre>
<p><span class="tex-math">\bm J_D=\partial_t\bm D</span> 的量纲为电流密度。对安培–麦克斯韦方程取散度， <span class="tex-math tex-display">0=\nabla\cdot(\nabla\times\bm H)
=\nabla\cdot\bm J_{\rm f}+\partial_t(\nabla\cdot\bm D)
=\nabla\cdot\bm J_{\rm f}+\partial_t\rho_{\rm f}.</span> 给平行板电容器充电时，同一环路的一张曲面截断导线，另一张曲面穿过板间隙。忽略边缘时，板间 <span class="tex-math">D=Q/A</span>，所以位移电流为 <span class="tex-math">A\dot D=\dot Q=I</span>。选哪一张面都给出相同环量。</p>
</div>

## 十七、场的能量、动量和角动量

<div class="exam-body" v-pre>
<p>对静止、线性且无色散的简单介质， <span class="tex-math tex-display">u=\tfrac12(\bm D\cdot\bm E+\bm B\cdot\bm H),\qquad
\bm S=\bm E\times\bm H .</span> 坡印廷矢量穿过曲面的通量为有向功率（10.7）。固定区域 <span class="tex-math">\Omega</span> 的能量平衡为 <span class="tex-math tex-display">-\frac{\mathrm d}{\mathrm dt}\int_\Omega u\,\mathrm{d}^3r
=\oiint_{\partial\Omega}\bm S\cdot\mathrm d\bm A+
\int_\Omega\bm J_{\rm f}\cdot\bm E\,\mathrm{d}^3r .</span> 若区域内有欧姆损耗，场能的减少还要计入焦耳热。稳恒通电的圆柱电阻中，轴向电场与环向磁场给出向内的能流，输入功率为 <span class="tex-math">UI</span>。</p>
<p>真空中 <span class="tex-math">\bm g=\bm S/c^2</span>。介质中沿用原资料的闵可夫斯基动量密度 <span class="tex-math">\bm g=\bm D\times\bm B</span>（10.9），线性各向同性时等于 <span class="tex-math">\varepsilon_r\mu_r\bm S/c^2</span>。讨论物质所受冲量需说明场和介质的动量如何划分。相对参考点 <span class="tex-math">\bm r_0</span>， <span class="tex-math tex-display">\bm p=\int_\Omega\bm g\,\mathrm{d}^3r,\qquad
\bm L=\int_\Omega(\bm r-\bm r_0)\times\bm g\,\mathrm{d}^3r
\quad\text{（10.10）}.</span></p>
</div>

## 十八、真空平面电磁波（10.5、10.6、10.8）

<div class="exam-body" v-pre>
<p>取线偏振单色平面波，令 <span class="tex-math">\phi=\bm k\cdot\bm r-\omega t</span>，<span class="tex-math">\hat{\bm k}=\bm k/|\bm k|</span>。无源真空中的场满足 <span class="tex-math tex-display">\bm E=\bm E_0\cos\phi,\qquad
\bm k\cdot\bm E_0=0,\qquad
\bm B=\frac{\hat{\bm k}\times\bm E}{c},\qquad
c=\frac{\omega}{k}=\frac1{\sqrt{\mu_0\varepsilon_0}}.</span> <span class="tex-math">k=2\pi/\lambda</span>、<span class="tex-math">f=\omega/(2\pi)</span>、<span class="tex-math">c=\lambda f</span>。电场和磁场同相，电能与磁能瞬时相等，因此 <span class="tex-math tex-display">u=\varepsilon_0 E_0^2\cos^2\phi,\qquad
\bm S=cu\hat{\bm k},\qquad
\bm g=\frac uc\hat{\bm k}.</span> 对一个周期平均，<span class="tex-math">\langle\cos^2\phi\rangle=1/2</span>。若 <span class="tex-math">E_0</span> 为峰值，平均强度 <span class="tex-math">I=c\varepsilon_0 E_0^2/2</span>，平均能量密度 <span class="tex-math">I/c</span>，平均动量密度大小 <span class="tex-math">I/c^2</span>。若给的是有效值 <span class="tex-math">E_{\rm rms}</span>，则直接用 <span class="tex-math">I=c\varepsilon_0E_{\rm rms}^2</span>。</p>
</div>
