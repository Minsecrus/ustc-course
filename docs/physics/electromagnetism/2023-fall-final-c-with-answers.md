---
title: "2023 年秋季学期电磁学（C）期末试卷及参考解答"
---

# 2023 年秋季学期电磁学（C）期末试卷及参考解答

<div class="exam-links">

[试题](/physics/electromagnetism/2023-fall-final-c) / [答案](/physics/electromagnetism/2023-fall-final-c-answers) / **试题+答案** · [下载 PDF（120 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electromagnetism/pdf/2023-fall-final-c-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electromagnetism/latex/2023-fall-final-c/2023-fall-final-c.tex)

</div>

## 一、【18 分】

<div class="exam-body" v-pre>
<p>一个理想螺线管 A，管长为 <span class="tex-math">l</span>，半径为 <span class="tex-math">R_1</span>，绕有线圈 <span class="tex-math">n_1</span> 匝，载有电流 <span class="tex-math">I_1</span>，其中铁芯的相对磁导率为 <span class="tex-math">\mu_r</span>。</p>
<p>1. 计算螺线管 A 的自感系数。</p>
<p>2. 计算螺线管 A 的磁能密度。</p>
<p>3. 假设螺线管 A 连接一个电阻 <span class="tex-math">R</span> 放电（电流由 <span class="tex-math">I_1</span> 衰减到 <span class="tex-math">0</span>），求能流密度与放电时的输出功率。</p>
<p>4. 假设螺线管 A 外套有共轴螺线管 B，半径为 <span class="tex-math">R_2\ (R_2&gt;R_1)</span>，B 绕有线圈 <span class="tex-math">n_2</span> 匝，A, B 分别载有电流 <span class="tex-math">I_1,I_2</span>，两个螺线管完全耦合，并且磁通互相增强。计算两个螺线管储存的总磁能。</p>
<p><strong>【解答】</strong> 1. 一匝圆环产生的磁感应强度为 <span class="tex-math tex-display">B_0=\frac{\mu_r\mu_0}{4\pi}\frac{I_1(2\pi R_1)}{R_1^2}=\frac{\mu_r\mu_0I_1}{2R_1},</span> 因此，铁芯内部的磁感应强度为 <span class="tex-math tex-display">B=n_1B_0=\frac{\mu_r\mu_0n_1I_1}{2R_1}.</span> 磁通量为 <span class="tex-math tex-display">\Phi=n_1B\left(\pi R_1^2\right)=\frac{\pi\mu_r\mu_0n_1^2R_1I_1}{2},</span> 自感系数为 <span class="tex-math tex-display">L=\frac{\Phi}{I_1}=\frac{\pi\mu_r\mu_0n_1^2R_1}{2}.</span></p>
<p>2. 磁能密度为 <span class="tex-math tex-display">u_m=\frac12BH=\frac{B^2}{2\mu_r\mu_0}=\frac{\mu_r\mu_0n_1^2I_1^2}{8R_1^2}.</span></p>
<p>3. RL 电路满足常微分方程 <span class="tex-math tex-display">0=RI+L\frac{\mathrm{d}I}{\mathrm{d}t},</span> 因此 <span class="tex-math tex-display">\frac{\mathrm{d}I}{I}=-\frac RL\,\mathrm{d}t,</span> 根据初始条件 <span class="tex-math">I\big|_{t=0}=I_1</span> 可得 <span class="tex-math tex-display">I=I_1\mathrm{e}^{-Rt/L}.</span> 根据第 1 题，铁芯内部的磁感应强度为 <span class="tex-math tex-display">B=\frac{\mu_r\mu_0n_1I_1\mathrm{e}^{-Rt/L}}{2R_1},</span> 根据法拉第电磁感应定律可得，距离铁芯中轴线 <span class="tex-math">r</span> 处的电场强度为 <span class="tex-math tex-display">E=-\frac{1}{2\pi r}\frac{\partial B}{\partial t}=\frac{\mu_r\mu_0n_1I_1\mathrm{e}^{-Rt/L}R}{4\pi rR_1L}.</span> <span class="exam-errata">（勘误：此式量纲不符；由 <span class="tex-math">E\cdot 2\pi r=-\pi r^2\,\partial B/\partial t</span> 应为 <span class="tex-math">E=-\frac r2\frac{\partial B}{\partial t}</span>（<span class="tex-math">r&lt;R_1</span>），以下能流密度与功率随之受影响）</span></p>
<p>因此，能流密度为 <span class="tex-math tex-display">S=EH=\frac{EB}{\mu_r\mu_0}=\frac{\mu_r\mu_0n_1^2I_1^2\mathrm{e}^{-2Rt/L}R}{8\pi rR_1^2L}.</span> 输出功率为 <span class="tex-math tex-display">\text{Power}=\int_0^{R_1}S(2\pi r)\,\mathrm{d}r=\frac{\mu_r\mu_0n_1^2I_1^2\mathrm{e}^{-2Rt/L}R}{4R_1L}.</span></p>
<p>4. 总磁能为 <span class="tex-math tex-display">\text{Energy}=\frac12LI_1^2+\frac12L'I_2^2+\sqrt{LL'}I_1I_2=\frac14\pi\mu_r\mu_0\left(n_1\sqrt{R_1}I_1+n_2\sqrt{R_2}I_2\right)^2.</span></p>
</div>

## 二、【10 分】

<div class="exam-body" v-pre>
<p>如图所示，三根无限长导线平行排布，设导线的半径为 <span class="tex-math">R</span>，每两根导线的距离都是 <span class="tex-math">a\ (R\ll a)</span>。三根导线通有电流 <span class="tex-math">I=I_0\sin\omega t</span>，求</p>
<p>1. <span class="tex-math">I_1</span> 处的磁感应强度 <span class="tex-math">\mathbf{B}</span>。</p>
<p>2. <span class="tex-math">I_1</span> 上单位长度导线长时间平均受力 <span class="tex-math">\langle\mathbf{F}\rangle</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2023-fall-final-c-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 1. 磁感应强度大小为 <span class="tex-math tex-display">B=\frac{\sqrt3\mu_0I}{2\pi a},</span> 方向向左，因此磁感应强度为 <span class="tex-math tex-display">\mathbf{B}=-\frac{\sqrt3\mu_0I}{2\pi a}\mathbf{i}=-\frac{\sqrt3\mu_0I_0\sin\omega t}{2\pi a}\mathbf{i}.</span></p>
<p>2. 单位长度导线受力为 <span class="tex-math tex-display">\mathbf{F}=I\mathbf{k}\times\mathbf{B}=-\frac{\sqrt3\mu_0I_0^2\sin^2\omega t}{2\pi a}\mathbf{j}=-\frac{\sqrt3\mu_0I_0^2(1-\cos2\omega t)}{4\pi a}\mathbf{j},</span> 因此 <span class="tex-math tex-display">\langle\mathbf{F}\rangle=-\frac{\sqrt3\mu_0I_0^2}{4\pi a}\mathbf{j}.</span></p>
</div>

## 三、【10 分】

<div class="exam-body" v-pre>
<p>如图所示，两个同轴圆柱面通有相反电流 <span class="tex-math">I</span>，内外半径分别为 <span class="tex-math">R_1,R_2</span>，两柱面之间充满绝对磁导率为 <span class="tex-math">\mu_1,\mu_2,\mu_3</span> 的三种磁介质，且三种介质各占 <span class="tex-math">1/3</span> 空间。求</p>
<p>1. 空间磁感应强度，磁场强度分布。</p>
<p>2. 介质 1 内部及其界面上的磁化电流密度。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2023-fall-final-c-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 1. 磁感应强度与磁场强度关系为 <span class="tex-math tex-display">B_i=\mu_iH_1,\qquad i=1,\,2,\,3.</span> <span class="exam-errata">（勘误：疑为 <span class="tex-math">B_i=\mu_iH_i</span>）</span></p>
<p>选取半径为 <span class="tex-math">r</span> 的环路，因为环路在边界的切向量与边界垂直，所以根据边界条件， <span class="tex-math tex-display">B_1=B_2=B_3.</span> 因为 <span class="tex-math">H_1,H_2,H_3</span> 在平行于边界的分量为 <span class="tex-math">0</span>，所以也满足边界条件。</p>
<p>根据 <span class="tex-math">\displaystyle\int_{\partial S}\mathbf{H}\cdot\mathrm{d}\mathbf{s}=\int_S\mathbf{J}\cdot\mathrm{d}\mathbf{A}</span> 可得 <span class="tex-math tex-display">\frac23\pi rH_1+\frac23\pi rH_2+\frac23\pi rH_3=I,</span> 因此 <span class="tex-math tex-display">B_1=B_2=B_3=\frac{3I}{2\pi r\left(\frac1{\mu_1}+\frac1{\mu_2}+\frac1{\mu_3}\right)},</span> <span class="tex-math tex-display">H_1=\frac{3I}{2\pi r\mu_1\left(\frac1{\mu_1}+\frac1{\mu_2}+\frac1{\mu_3}\right)},\quad
H_2=\frac{3I}{2\pi r\mu_2\left(\frac1{\mu_1}+\frac1{\mu_2}+\frac1{\mu_3}\right)},\quad
H_3=\frac{3I}{2\pi r\mu_3\left(\frac1{\mu_1}+\frac1{\mu_2}+\frac1{\mu_3}\right)}.</span></p>
<p>2. 因为 <span class="tex-math">\operatorname{curl}\left(\dfrac1r\hat\theta\right)=0</span>，所以介质内部没有磁化电流。</p>
<p>因为磁化强度与左表面、右表面均是垂直的「磁化强度 <span class="tex-math">\mathbf{M}</span> 是磁场强度 <span class="tex-math">\mathbf{H}</span>、磁感应强度 <span class="tex-math">\mathbf{B}</span> 的线性组合」，所以介质左表面、右表面没有磁化电流。</p>
<p>对于介质上表面、下表面，情况就不同了。上表面外部磁化强度为零，因为外部没有磁介质，所以磁化电流密度为 <span class="tex-math tex-display">0-\left(\lim_{r\nearrow R_2}\frac{B_1}{\mu_0}-H_1\right)=-\frac{3I}{2\pi R_2\left(\frac1{\mu_1}+\frac1{\mu_2}+\frac1{\mu_3}\right)}\left(\frac1{\mu_0}-\frac1{\mu_1}\right).</span> 负号表示方向纸面向内。</p>
<p>下表面外部磁化强度同样为零，因为外部没有磁介质，所以磁化电流密度为 <span class="tex-math tex-display">\left(\lim_{r\searrow R_2}\frac{B_1}{\mu_0}-H_1\right)-0=\frac{3I}{2\pi R_1\left(\frac1{\mu_1}+\frac1{\mu_2}+\frac1{\mu_3}\right)}\left(\frac1{\mu_0}-\frac1{\mu_1}\right).</span> <span class="exam-errata">（勘误：此处极限下标疑为 <span class="tex-math">r\searrow R_1</span>）</span></p>
<p>正号表示方向纸面向外。</p>
</div>

## 四、【15 分】

<div class="exam-body" v-pre>
<p>一根直导线通有稳恒电流 <span class="tex-math">I_0</span>，旁边有一个长方形的导线框架，边长分别为 <span class="tex-math">a,b</span>，质量为 <span class="tex-math">m</span>，总电阻为 <span class="tex-math">R</span>，初始静止在距离直导线为 <span class="tex-math">l</span> 处，如图所示。若直导线上由于开关断开使其电流 <span class="tex-math">I_0</span> 变为 <span class="tex-math">0</span>，求此时线圈的运动速度（不考虑重力）。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2023-fall-final-c-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 当直导线电流为 <span class="tex-math">I</span> 时，导线框架的磁通量为 <span class="tex-math tex-display">\Phi=\int_l^{l+a}\frac{\mu_0I}{2\pi r}b\,\mathrm{d}r=\frac{\mu_0Ib}{2\pi}\log\frac{l+a}{l}.</span> 导线框架的感应电流为 <span class="tex-math tex-display">i=-\frac1R\frac{\mathrm{d}\Phi}{\mathrm{d}t}=-\frac{\mu_0b}{2\pi R}\frac{\mathrm{d}I}{\mathrm{d}t}\log\frac{l+a}{l}.</span> 导线框架受到的作用力为 <span class="tex-math tex-display">F=-\frac{\mu_0I}{2\pi l}ib+\frac{\mu_0I}{2\pi(l+a)}ib=\frac{\mu_0^2ab^2}{4\pi^2l(l+a)R}\,I\frac{\mathrm{d}I}{\mathrm{d}t}\log\frac{l+a}{l}.</span> 因此，当 <span class="tex-math">I</span> 从 <span class="tex-math">I_0</span> 变为 <span class="tex-math">0</span> 后，导线框架的运动速度为 <span class="tex-math tex-display">v=\int_0^\infty\frac Fm\,\mathrm{d}t=\frac{\mu_0^2ab^2}{4\pi^2l(l+a)Rm}\log\frac{l+a}{l}\int_{I_0}^0I\,\mathrm{d}I=-\frac{\mu_0^2ab^2I_0^2}{8\pi^2l(l+a)Rm}\log\frac{l+a}{l}.</span></p>
</div>

## 五、【15 分】

<div class="exam-body" v-pre>
<p>1. 计算一个磁化强度为 <span class="tex-math">\mathbf{M}</span> 的均匀磁化球球内任意一点的磁感应强度（因为一个均匀磁化球的磁化电流在球内各处的磁感应强度处处相等，因此只需计算其在球心处所产生的磁感应强度）。</p>
<p>2. 一个相对磁导率为 <span class="tex-math">\mu_r</span> 的顺磁性介质球，半径为 <span class="tex-math">R</span>，放置在均匀外磁场 <span class="tex-math">\mathbf{B}_0</span> 中，外磁场方向沿 <span class="tex-math">z</span> 轴，磁介质球被均匀磁化，求该磁介质球的磁化强度 <span class="tex-math">\mathbf{M}</span>。</p>
<p><strong>【解答】</strong> 1. 根据题目提示，球内部的磁感应强度是均匀的。假设球内部的磁感应强度与磁场强度为 <span class="tex-math">\mathbf{B}_1</span>。关于球外部的磁感应强度计算，可以将球视为位于球心的磁矩。这个磁矩为 <span class="tex-math tex-display">\mathbf{m}=\frac43\pi R^3\mathbf{M},</span> 因此，在球外部，靠近球面的磁感应强度为 <span class="tex-math tex-display">\mathbf{B}_2=\frac{\mu_0}{4\pi}\left(-\frac{\mathbf{m}}{R^3}+\frac{3(\mathbf{m}\cdot\mathbf{r})\mathbf{r}}{R^5}\right)=\frac{\mu_0}{3}\left(-\mathbf{M}+3(\mathbf{M}\cdot\hat r)\hat r\right).</span> 根据边界条件 <span class="tex-math tex-display">\mathbf{B}_1\cdot\hat r=\mathbf{B}_2\cdot\hat r,</span> 可得 <span class="tex-math tex-display">\mathbf{B}_1\cdot\hat r=\frac23\mu_0\mathbf{M}\cdot\hat r,</span> 根据 <span class="tex-math">\hat r</span> 的任意性可得 <span class="tex-math tex-display">\mathbf{B}_1=\frac23\mu_0\mathbf{M}.</span></p>
<p>2. 根据第 1 题，球内部的磁感应强度为 <span class="tex-math tex-display">\mathbf{B}_1=\mathbf{B}_0+\frac23\mu_0\mathbf{M}.</span> 在球外部，靠近球面的磁感应强度为 <span class="tex-math tex-display">\mathbf{B}_2=\mathbf{B}_0+\frac{\mu_0}{3}\left(-\mathbf{M}+3(\mathbf{M}\cdot\hat r)\hat r\right).</span> 容易验证，在垂直于球面方向的分量，二者磁感应强度是相等的。在球面切平面的投影分量，二者磁场强度分别为 <span class="tex-math tex-display">\begin{aligned}
\mathbf{H}_1^\top&amp;=\frac{1}{\mu_0\mu_r}\left(\mathbf{B}_1-(\mathbf{B}_1\cdot\hat r)\hat r\right)=\frac{1}{\mu_0\mu_r}\left(\mathbf{B}_0+\frac23\mu_0\mathbf{M}-\left(\left(\mathbf{B}_0+\frac23\mu_0\mathbf{M}\right)\cdot\hat r\right)\hat r\right),\\
\mathbf{H}_2^\top&amp;=\frac{1}{\mu_0}\left(\mathbf{B}_2-(\mathbf{B}_2\cdot\hat r)\hat r\right)=\frac{1}{\mu_0}\left(\mathbf{B}_0-\frac13\mu_0\mathbf{M}-\left(\left(\mathbf{B}_0-\frac13\mu_0\mathbf{M}\right)\cdot\hat r\right)\hat r\right).
\end{aligned}</span> 根据边界条件 <span class="tex-math">\mathbf{H}_1^\top=\mathbf{H}_2^\top</span> 可得 <span class="tex-math tex-display">\mathbf{B}_0+\frac23\mu_0\mathbf{M}=\mu_r\left(\mathbf{B}_0-\frac13\mu_0\mathbf{M}\right),</span> 因此 <span class="tex-math tex-display">\mathbf{M}=\frac{3(\mu_r-1)}{2+\mu_r}\frac{\mathbf{B}_0}{\mu_0}.</span></p>
</div>

## 六、【20 分】

<div class="exam-body" v-pre>
<p>考虑一个无限长的圆柱形离子云（等离子体），半径为 <span class="tex-math">R</span>，离子数密度均匀且大小为 <span class="tex-math">n_0</span>，每个离子的电荷量为 <span class="tex-math">+e</span>，质量为 <span class="tex-math">m</span>。离子云由真空包围，离子云绕中心轴（<span class="tex-math">z</span> 轴）以匀角速度 <span class="tex-math">\omega</span> 转动，假设转动是非相对论的。求</p>
<p>1. 半径为 <span class="tex-math">r\ (r&lt;R)</span> 的电场强度和磁感应强度。</p>
<p>2. 半径为 <span class="tex-math">r\ (r&lt;R)</span> 的一个离子受到的总作用力，并求电场力和磁场力的比值。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2023-fall-final-c-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 1. 选取半径为 <span class="tex-math">r'</span>、高度为 <span class="tex-math">h</span> 的闭合圆柱面「图中未画出」，根据高斯定理可得 <span class="tex-math tex-display">E(2\pi r'h)=\frac{\pi(r')^2hn_0e}{\epsilon_0},\qquad E=\frac{r'n_0e}{2\epsilon_0}.</span> 选取内侧距离中轴线为 <span class="tex-math">r''</span>，长度为 <span class="tex-math">l</span> 的环路，如图所示。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2023-fall-final-c-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
<p>因为 <span class="tex-math">r</span> 处的电流密度为 <span class="tex-math tex-display">J=n_0e\omega r,</span> 所以根据环路定理可得 <span class="tex-math tex-display">Bl=\mu_0\int_{r''}^RJl\,\mathrm{d}r=\frac12\mu_0n_0e\omega l\left(R^2-(r'')^2\right),</span> <span class="tex-math tex-display">B=\frac12\mu_0n_0e\omega\left(R^2-(r'')^2\right).</span></p>
<p>2. 电场力为 <span class="tex-math tex-display">F_e=eE=\frac{rn_0e^2}{2\epsilon_0}.</span> 磁场力为 <span class="tex-math tex-display">F_m=e\omega rB=\frac12\mu_0n_0e^2\omega^2r\left(R^2-r^2\right).</span> 总作用力为 <span class="tex-math">F_e+F_m</span>。</p>
<p>这两者的比值为 <span class="tex-math tex-display">\frac{F_e}{F_m}=\frac{c^2}{\omega^2\left(R^2-r^2\right)}.</span> 因此，电场力是远大于磁场力的。</p>
</div>

## 七、【12 分】

<div class="exam-body" v-pre>
<p>1. 写出麦克斯韦方程组的积分形式。</p>
<p>2. 真空中沿 <span class="tex-math">x</span> 轴正向传播的平面电磁波，磁场分量平行于 <span class="tex-math">z</span> 轴，其波动表达式为 <span class="tex-math">H=H_0\cos(kx-\omega t+\phi_0)</span>，其中频率为 <span class="tex-math">\omega</span>，波数为 <span class="tex-math">k</span>，幅值为 <span class="tex-math">H_0</span>，初相位为 <span class="tex-math">\phi_0</span>，在 <span class="tex-math">t=0</span> 时波形如图，求电场振幅 <span class="tex-math">E_0</span>，并尝试在图中定性画出电场 <span class="tex-math">t=0</span> 时的波形。</p>
<p>3. 求 <span class="tex-math">t_1</span> 时间内该电磁波辐射到垂直于 <span class="tex-math">x</span> 轴的平面上单位面积的平均能量。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2023-fall-final-c-with-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 1. 「这用得着写吗」<span class="exam-note">（注：原解答未给出本小问的具体内容）</span></p>
<p>2. 波形如图所示。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/electromagnetism/2023-fall-final-c-with-answers-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
<p>磁感应强度的振幅为 <span class="tex-math tex-display">B_0=\mu_0H_0,</span> 因此，电场强度的振幅为 <span class="tex-math tex-display">E_0=cB_0=c\mu_0H_0.</span></p>
<p>3. 根据图片，当 <span class="tex-math">x=0,\ t=0</span> 时，<span class="tex-math">H=-H_0/2</span>。因此 <span class="tex-math tex-display">\cos\phi_0=-\frac12,\qquad \phi_0=\frac{2\pi}{3},\ \frac{4\pi}{3}.</span> 并且 <span class="tex-math tex-display">\left.\frac{\partial H}{\partial x}\right|_{x=0,\ t=0}=-kH_0\sin\phi_0&gt;0,</span> 这表明 <span class="tex-math tex-display">\sin\phi_0&lt;0,</span> 因此 <span class="tex-math tex-display">\phi_0=\frac{4\pi}{3}.</span> 能流密度为 <span class="tex-math tex-display">\begin{aligned}
S=EH&amp;=E_0H_0\cos^2\left(kx-\omega t+\frac{4\pi}{3}\right)\\
&amp;=c\mu_0H_0^2\cos^2\left(kx-\omega t+\frac{4\pi}{3}\right)\\
&amp;=\frac12c\mu_0H_0^2+\frac12c\mu_0H_0^2\cos\left(2kx-2\omega t+\frac{2\pi}{3}\right).
\end{aligned}</span> 因此，在 <span class="tex-math">(0,t_1)</span> 辐射的单位面积平均能量为 <span class="tex-math tex-display">\frac{\text{the average of energy}}{\text{area}}=\frac1{t_1}\int_0^{t_1}S\,\mathrm{d}t=\frac12c\mu_0H_0^2-\frac12c\mu_0H_0^2\frac{\sin\omega t_1}{\omega t_1}\sin\left(2kx-\omega t_1+\frac{\pi}{6}\right).</span></p>
</div>
