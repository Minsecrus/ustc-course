---
title: "2026 年春季学期热学（A）期末试卷（回忆版）及参考解答"
---

# 2026 年春季学期热学（A）期末试卷（回忆版）及参考解答

<div class="exam-links">

[试题](/physics/thermal-physics/2026-spring-final-a) / [答案](/physics/thermal-physics/2026-spring-final-a-answers) / **试题+答案** · [下载 PDF（135 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermal-physics/pdf/2026-spring-final-a-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermal-physics/latex/2026-spring-final-a/2026-spring-final-a.tex)

</div>

<div class="exam-body" v-pre>
<p><strong>说明：</strong>本试卷为回忆版，表述和原题可能有出入，仅供复习参考。</p>
</div>

## 一、单选题（每题 3 分，共 15 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>1 mol 理想气体，从 1 L 绝热自由扩散到 4 L，求熵变。（）</p>
<p>A. <span class="tex-math">R\ln 2</span>B. <span class="tex-math">k\ln 4</span>C. <span class="tex-math">R\ln 4</span>D. <span class="tex-math">0</span></p>
<p><strong>【解答】</strong> 绝热自由扩散过程中气体对外不做功，<span class="tex-math">Q=0</span>，内能不变（理想气体内能只与温度有关），故温度不变。熵变可用等温可逆过程计算： <span class="tex-math tex-display">\Delta S=nR\ln\frac{V_2}{V_1}=1\cdot R\ln\frac{4}{1}=R\ln 4</span> 故选 ［C］。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>两相同物体，热容为 <span class="tex-math">C</span>，初始温度分别为 <span class="tex-math">T_1</span>、<span class="tex-math">T_2</span>（<span class="tex-math">T_1&gt;T_2</span>）。现有一卡诺热机在两物体之间工作，当两个物体共温时，求热机输出的功。（）</p>
<p>A. <span class="tex-math">C(T_1-T_2)</span>B. <span class="tex-math">C(T_1+T_2)/2</span>C. <span class="tex-math">C(T_1+T_2)</span>D. <span class="tex-math">C(\sqrt{T_1}-\sqrt{T_2})^2</span></p>
<p><strong>【解答】</strong> 设最终共同温度为 <span class="tex-math">T_f</span>。卡诺热机可逆运行，总熵变为零： <span class="tex-math tex-display">\Delta S_1+\Delta S_2=C\ln\frac{T_f}{T_1}+C\ln\frac{T_f}{T_2}=0\implies \ln\frac{T_f^2}{T_1T_2}=0\implies T_f=\sqrt{T_1T_2}</span> 热机输出功等于两物体内能减少量： <span class="tex-math tex-display">W=C(T_1-T_f)+C(T_2-T_f)=C\bigl(T_1+T_2-2\sqrt{T_1T_2}\bigr)=C(\sqrt{T_1}-\sqrt{T_2})^2</span> 故选 ［D］。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>根据热力学第二定律，下列说法正确的是：（）</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p>热量只能从高温物体传给低温物体，不能从低温物体传给高温物体。</p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p>功可以全部转化成热，热不能全部转化成功。</p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p>气体只能自由膨胀，不能自动收缩。</p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p>有规则运动的能量能转化成无规则运动的能量，无规则运动的能量不能转化成有规则运动的能量。</p>
</dd>
</dl>
<p><strong>【解答】</strong> A 错：热量可以从低温传向高温，但需要外界做功（如制冷机）。</p>
<p>B 错：热可以全部转化为功，但需伴随其他变化（如等温膨胀）。</p>
<p>C 正确：自由膨胀是自发过程，自动收缩违背第二定律。</p>
<p>D 错：无规则运动（热能）可通过热机部分转化为有规则运动（功），只是不能全部转化。</p>
<p>故选 ［C］。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>一个分子由四个原子构成，四个原子按照正四面体排列，求出其等体摩尔热容。（）</p>
<p>A. <span class="tex-math">6R</span>B. <span class="tex-math">7R</span>C. <span class="tex-math">9R</span>D. <span class="tex-math">12R</span></p>
<p><strong>【解答】</strong> 正四面体分子是非线性多原子分子，原子数 <span class="tex-math">N=4</span>。</p>
<p>平动自由度 3，转动自由度 3，振动自由度 <span class="tex-math">=3N-6=6</span>。</p>
<p>每个振动自由度贡献 <span class="tex-math">R</span>（对 <span class="tex-math">C_{V,m}</span>），故 <span class="tex-math tex-display">C_{V,m}=\frac{3}{2}R+\frac{3}{2}R+6R=9R</span> 故选 ［C］。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>如图为某种物质的三相图，记 <span class="tex-math">T_r</span> 为三相点，<span class="tex-math">C</span> 为临界点。（）<span class="exam-note">（注：回忆版原文未附图）</span></p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p>当 <span class="tex-math">T&lt;T_r</span> 时，物质可以发生升华现象。</p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p>当 <span class="tex-math">p&gt;p_c</span> 时，物质一定是液体。</p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p>当 <span class="tex-math">T&gt;T_c</span> 时，物质可以沸腾。</p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p>以上说法均不正确。</p>
</dd>
</dl>
<p><strong>【解答】</strong> ［D］</p>
</dd>
</dl>
</div>

## 二、简答题（共 10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>（5 分）</strong>氢气球体积随外界气压变化而变化。不考虑空气的温度以及平均分子质量变化，忽略气球表面张力产生的附加压强，请你求出浮力随高度的变化关系。</p>
<p><strong>【解答】</strong> 浮力公式 <span class="tex-math">F=\rho_{\text{空气}}Vg</span>，其中 <span class="tex-math">V</span> 为气球体积。</p>
<p>气球内气体物质的量 <span class="tex-math">n</span> 恒定，内部压强始终等于外界大气压 <span class="tex-math">p</span>（忽略张力），由理想气体状态方程 <span class="tex-math tex-display">pV=nRT\quad\Longrightarrow\quad V=\frac{nRT}{p}</span> 空气密度 <span class="tex-math tex-display">\rho_{\text{空气}}=\frac{pM}{RT}</span> （<span class="tex-math">M</span> 为空气摩尔质量）。代入浮力 <span class="tex-math tex-display">F=\frac{pM}{RT}\cdot\frac{nRT}{p}\cdot g=nMg</span> 与高度无关，浮力恒为常数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>（5 分）</strong>两相共存的时候，物质的等压摩尔热容、等温压缩系数、等压膨胀系数趋于无穷，请你简要解释。</p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><strong>等压摩尔热容</strong> <span class="tex-math">C_p=T\bigl(\frac{\partial S}{\partial T}\bigr)_p</span>：两相共存时，等压加热不改变温度，全部热量用于相变（潜热），故 <span class="tex-math">dT=0</span> 时 <span class="tex-math">dS\neq 0</span>，导数发散。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>等温压缩系数</strong> <span class="tex-math">\kappa_T=-\frac{1}{V}\bigl(\frac{\partial V}{\partial p}\bigr)_T</span>：等温压缩时，压强不变而体积因相变发生突变，导数发散。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>等压膨胀系数</strong> <span class="tex-math">\alpha=\frac{1}{V}\bigl(\frac{\partial V}{\partial T}\bigr)_p</span>：等压加热时，温度不变而体积因相变突变，导数发散。</p>
</dd>
</dl>
</dd>
</dl>
</div>

## 三、计算题（共 75 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>（10 分）</strong>已知气体的物态方程为 <span class="tex-math">pV=f(T)</span>，且 <span class="tex-math">\bigl(\frac{\partial U}{\partial V}\bigr)_T=bp</span>，请你求出 <span class="tex-math">f(T)</span> 的具体表达式。</p>
<p><strong>【解答】</strong> 由热力学基本方程 <span class="tex-math">dU=TdS-pdV</span>，得 <span class="tex-math tex-display">\left(\frac{\partial U}{\partial V}\right)_T=T\left(\frac{\partial S}{\partial V}\right)_T-p</span> 利用麦克斯韦关系 <span class="tex-math">\bigl(\frac{\partial S}{\partial V}\bigr)_T=\bigl(\frac{\partial p}{\partial T}\bigr)_V</span>，故 <span class="tex-math tex-display">\left(\frac{\partial U}{\partial V}\right)_T=T\left(\frac{\partial p}{\partial T}\right)_V-p</span> 已知物态方程 <span class="tex-math">p=\dfrac{f(T)}{V}</span>，则 <span class="tex-math tex-display">\left(\frac{\partial p}{\partial T}\right)_V=\frac{f'(T)}{V}</span> 代入上式： <span class="tex-math tex-display">bp=T\cdot\frac{f'(T)}{V}-p=\frac{Tf'(T)}{V}-\frac{f(T)}{V}</span> 两边乘以 <span class="tex-math">V</span>： <span class="tex-math tex-display">bf(T)=Tf'(T)-f(T)\quad\Longrightarrow\quad Tf'(T)=(b+1)f(T)</span> 分离变量： <span class="tex-math tex-display">\frac{df}{f}=\frac{b+1}{T}\,dT\quad\Longrightarrow\quad \ln f=(b+1)\ln T+C</span> 得 <span class="tex-math tex-display">\boxed{f(T)=C\,T^{b+1}}</span> <span class="tex-math">C</span> 为积分常数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>（15 分）</strong>对于 1 mol 范德瓦尔斯气体，请你证明，在经历多方过程的时候，状态方程可以写为 <span class="tex-math tex-display">T^{C_{V,m}-C_{n,m}}(V-b)^R=\text{const}</span></p>
<p><strong>【解答】</strong> 多方过程定义 <span class="tex-math">dQ=C_{n,m}dT</span>（1 mol）。</p>
<p>热力学第一定律 <span class="tex-math">dU=dQ-pdV=C_{n,m}dT-pdV</span>。</p>
<p>又 <span class="tex-math">dU=C_{V,m}dT+\dfrac{a}{V^2}\,dV</span>，故 <span class="tex-math tex-display">(C_{V,m}-C_{n,m})dT=-pdV</span> <span class="exam-errata">（勘误：计入 <span class="tex-math">dU</span> 中的 <span class="tex-math">\frac{a}{V^2}dV</span> 项，此式应为 <span class="tex-math">(C_{V,m}-C_{n,m})dT=-\bigl(p+\frac{a}{V^2}\bigr)dV</span>，下文代入后的结果与此一致）</span></p>
<p>范德瓦尔斯方程 <span class="tex-math">\bigl(p+\frac{a}{V^2}\bigr)(V-b)=RT</span>，解得 <span class="tex-math tex-display">p=\frac{RT}{V-b}-\frac{a}{V^2}</span> 代入上式： <span class="tex-math tex-display">(C_{V,m}-C_{n,m})dT+\frac{RT}{V-b}\,dV=0</span> 整理： <span class="tex-math tex-display">\frac{C_{V,m}-C_{n,m}}{T}\,dT+\frac{R}{V-b}\,dV=0</span> 积分得 <span class="tex-math tex-display">\boxed{T^{C_{V,m}-C_{n,m}}(V-b)^R=\text{const}}</span> 证毕。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>（14 分）</strong>我们认为范德瓦尔斯状态方程可用于描述物体的相变过程。对于 1 mol 范德瓦尔斯气体，沿着一条等温线 <span class="tex-math">T=T_1</span>（<span class="tex-math">T_1&lt;T_c</span>），被外界压缩进行相变。初始体积为 <span class="tex-math">v_0</span>（不饱和蒸汽），最终完全变为液态，体积为 <span class="tex-math">v_l</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>请你求出整个过程中的熵变。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若已知气体变为饱和蒸汽时的体积为 <span class="tex-math">v_g</span>，求出温度 <span class="tex-math">T_1</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求出整个过程中的外界做功以及气体内能变化。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 熵变沿范氏方程的 <span class="tex-math">p</span>-<span class="tex-math">V</span> 图计算： <span class="tex-math tex-display">\Delta S=\int_{v_0}^{v_l}\left(\frac{\partial S}{\partial V}\right)_T dV=\int_{v_0}^{v_l}\frac{R}{V-b}\,dV=\boxed{R\ln\frac{v_l-b}{v_0-b}}</span> (2) 液化时的压强满足： <span class="tex-math tex-display">p=\frac{RT_1}{v_g-b}-\frac{a}{v_g^2}=\frac{RT_1}{v_l-b}-\frac{a}{v_l^2}</span> 解得： <span class="tex-math tex-display">\boxed{T_1=\frac{a\left(\dfrac{1}{v_l^2}-\dfrac{1}{v_g^2}\right)}{R\left(\dfrac{1}{v_l-b}-\dfrac{1}{v_g-b}\right)}}</span> (3) 外界做功： <span class="tex-math tex-display">W=-\int_{v_0}^{v_l}\left(\frac{RT_1}{V-b}-\frac{a}{V^2}\right)dV=\boxed{RT_1\ln\left(\frac{v_0-b}{v_l-b}\right)-a\left(\frac{1}{v_l}-\frac{1}{v_0}\right)}</span> 内能变化： <span class="tex-math tex-display">\Delta U=\int_{v_0}^{v_l}\left(\frac{\partial U}{\partial V}\right)_T dV=\int_{v_0}^{v_l}\frac{a}{V^2}\,dV=\boxed{-a\left(\frac{1}{v_l}-\frac{1}{v_0}\right)}</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>（12 分）</strong>当不考虑玻尔兹曼分布的时候，在高为 <span class="tex-math">L</span> 的容器里面分子的平均势能为 <span class="tex-math">\frac{1}{2}mgL</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>现在考虑玻尔兹曼分布，从而得到一个修正的平均势能 <span class="tex-math">\varepsilon=\frac{1}{2}mgL(1-\delta)</span>，请你求出这个 <span class="tex-math">\delta</span> 与 <span class="tex-math">mgL</span>、<span class="tex-math">kT</span> 的关系，并估计其大小。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>如果我们拿另一个相同容器，注入前一个容器一半的气体，并将这个容器叠放到前一个容器的上面，请你求出现在整个系统的平均势能。</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 考虑玻尔兹曼分布，分子数密度 <span class="tex-math">n(h)\propto \mathrm{e}^{-mgh/kT}</span>。令 <span class="tex-math">\alpha=\dfrac{mgL}{kT}</span>，平均高度： <span class="tex-math tex-display">\bar h=\frac{\int_0^L h\,\mathrm{e}^{-\alpha h/L}\,dh}{\int_0^L \mathrm{e}^{-\alpha h/L}\,dh}=\frac{L}{\alpha}-\frac{L}{\mathrm{e}^{\alpha}-1}</span> 当 <span class="tex-math">\alpha\ll 1</span> 时，展开到一阶： <span class="tex-math tex-display">\bar h=\frac{L}{2}\left(1-\frac{1}{6}\alpha+\cdots\right)</span> 平均势能 <span class="tex-math">\varepsilon=mg\bar h=\dfrac{1}{2}mgL\left(1-\dfrac{mgL}{6kT}\right)</span>，故 <span class="tex-math tex-display">\boxed{\delta=\frac{mgL}{6kT}}</span> 常温下 <span class="tex-math">mgL\ll kT</span>，<span class="tex-math">\delta</span> 很小。</p>
<p>(2) 下方容器（底面在 <span class="tex-math">z=0</span>）：分子数 <span class="tex-math">N/2</span>，平均高度 <span class="tex-math">\bar h</span>，绝对平均势能 <span class="tex-math">\frac{1}{2}mgL(1-\delta)</span>。</p>
<p>上方容器（底面在 <span class="tex-math">z=L</span>）：分子数 <span class="tex-math">N/2</span>，绝对平均高度： <span class="tex-math tex-display">L+\bar h=L+\frac{L}{2}(1-\delta)=\frac{L}{2}(3-\delta)</span> 绝对平均势能 <span class="tex-math">\frac{1}{2}mgL(3-\delta)</span>。</p>
<p>总平均势能（对 <span class="tex-math">N</span> 个分子平均）： <span class="tex-math tex-display">\bar E=\frac{1}{2}\left[\frac{1}{2}mgL(1-\delta)+\frac{1}{2}mgL(3-\delta)\right]=\frac{1}{2}mgL(2-\delta)=mgL\left(1-\frac{\delta}{2}\right)</span> 代入 <span class="tex-math">\delta</span>： <span class="tex-math tex-display">\boxed{\bar E=mgL\left(1-\frac{mgL}{12kT}\right)}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>（10 分）</strong>压强为 <span class="tex-math">p</span>，温度为 <span class="tex-math">T</span>，摩尔质量为 <span class="tex-math">M</span> 的稀薄气体中有两块以 <span class="tex-math">u_a</span>、<span class="tex-math">u_b</span> 速度平行运动的板，可以认为平行板无限大。请求出单位面积受到的粘滞力。</p>
<p><strong>【解答】</strong> 稀薄气体（<span class="tex-math">\lambda\gg d</span>），分子直接从一板飞到另一板，无碰撞。单位时间撞击单位面积板面的分子数为 <span class="tex-math">\frac{1}{4}n\bar v</span>，其中 <span class="tex-math tex-display">n=\frac{p}{kT},\qquad \bar v=\sqrt{\frac{8kT}{\pi m}}=\sqrt{\frac{8RT}{\pi M}}</span> 每个分子撞击板面时水平动量变化为 <span class="tex-math">m(u_b-u_a)</span>（从下板角度），故单位面积粘滞力 <span class="tex-math tex-display">\tau=\frac{1}{4}n\bar v\cdot m(u_b-u_a)=\frac{1}{4}\rho\bar v(u_b-u_a)</span> 其中 <span class="tex-math">\rho=nm=\dfrac{pM}{RT}</span>，代入得 <span class="tex-math tex-display">\boxed{\tau=\frac{1}{4}\cdot\frac{pM}{RT}\cdot\sqrt{\frac{8RT}{\pi M}}\cdot(u_b-u_a)=p\sqrt{\frac{M}{2\pi RT}}\,(u_b-u_a)}</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><strong>（14 分）</strong>初始状态：冰、水、水蒸气各 1 g，密封在容器内。初始状态为三相点（4.58 mmHg，0.01 ℃）。现在往里面加入热量 150 cal，系统经过一段时间之后达到新的平衡态，请你求出新的平衡态时，冰、水、水蒸气的质量，系统的温度以及压强。（冰的升华热为 676 cal/g，水的气化热为 596 cal/g。）</p>
<p><strong>【解答】</strong> 初始三相共存，温度 <span class="tex-math">T_0=273.16</span> K（0.01 ℃），压强 <span class="tex-math">P_0=4.58</span> mmHg。加入热量后，系统经历两个阶段。</p>
<p><strong>第一阶段：冰完全熔化</strong></p>
<p>冰的熔化潜热 <span class="tex-math">L_f</span> 由升华热与气化热的差值计算： <span class="tex-math tex-display">L_f=676-596=80\ \text{cal/g}</span> 1 g 冰完全熔化成水需吸收热量： <span class="tex-math tex-display">Q_1=m_i\times L_f=1\times 80=80\ \text{cal}</span> 阶段末状态：冰 0 g，水 2 g，水蒸气 1 g。</p>
<p>剩余热量 <span class="tex-math tex-display">Q_2=150-80=70\ \text{cal}</span></p>
<p><strong>第二阶段：液-汽两相等容升温</strong></p>
<p>设水蒸气质量为 <span class="tex-math">m_v</span>，水质量为 <span class="tex-math">m_w</span>，总质量 <span class="tex-math">M=3</span> g。</p>
<p>等容条件下，汽化速率近似满足 <span class="tex-math tex-display">\frac{dm_v}{dT}\approx m_v\left(\frac{L_v\mu}{RT^2}-\frac{1}{T}\right)</span> 其中 <span class="tex-math">\mu=18</span> g/mol 为水的摩尔质量，<span class="tex-math">R=1.987\ \text{cal/(mol}\cdot\text{K)}</span>，<span class="tex-math">L_v=596</span> cal/g。代入 <span class="tex-math">T_0=273.16</span> K，<span class="tex-math">m_v=1</span> g 得 <span class="tex-math tex-display">\frac{dm_v}{dT}\approx 0.0689\ \text{g/K}</span> 系统等效热容（考虑汽化吸热和水蒸气内能变化）： <span class="tex-math tex-display">C_V=Mc_w-m_v\frac{R}{\mu}+\left(L_v-\frac{RT}{\mu}\right)\frac{dm_v}{dT}</span> 取水的比热 <span class="tex-math">c_w=1\ \text{cal/(g}\cdot\text{K)}</span>，<span class="tex-math">R/\mu\approx 0.110\ \text{cal/(g}\cdot\text{K)}</span>，代入得 <span class="tex-math tex-display">C_V=3\times 1-0.11+(596-0.11\times 273.16)\times 0.0689\approx 41.88\ \text{cal/K}</span> 温度升高： <span class="tex-math tex-display">\Delta T=\frac{Q_2}{C_V}=\frac{70}{41.88}\approx 1.67\ \text{K}</span> 最终温度： <span class="tex-math tex-display">T_f=273.16+1.67=274.83\ \text{K}\quad(\text{约 }1.68\ {}^\circ\mathrm{C})</span> 水蒸气质量增加 <span class="tex-math">\Delta m_v=0.0689\times 1.67\approx 0.115</span> g，因此 <span class="tex-math tex-display">\begin{align*}
m_v&amp;=1+0.115=1.115\ \text{g},\\
m_w&amp;=3-1.115=1.885\ \text{g},\\
m_i&amp;=0\ \text{g}.
\end{align*}</span> 利用克劳修斯-克拉佩龙方程的积分形式： <span class="tex-math tex-display">\ln\frac{P_f}{P_0}\approx\frac{L_v\mu}{RT_0^2}\,\Delta T</span> 代入数值： <span class="tex-math tex-display">\ln\frac{P_f}{4.58}=\frac{596\times 18}{1.987\times(273.16)^2}\times 1.67\approx 0.122</span> 故最终压强： <span class="tex-math tex-display">\boxed{P_f=4.58\times \mathrm{e}^{0.122}\approx 5.17\ \text{mmHg}}</span> <strong>最终结果：</strong> <span class="tex-math tex-display">\boxed{\text{冰 }0\ \text{g},\quad \text{水 }1.885\ \text{g},\quad \text{水蒸气 }1.115\ \text{g},\quad T_f\approx 1.68\ {}^\circ\mathrm{C},\quad P_f\approx 5.17\ \text{mmHg}}</span></p>
</dd>
</dl>
</div>
