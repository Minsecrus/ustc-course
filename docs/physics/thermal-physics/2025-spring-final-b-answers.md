---
title: "2025 年春季学期热学（B）期末试卷参考解答"
---

# 2025 年春季学期热学（B）期末试卷参考解答

<div class="exam-links">

[试题](/physics/thermal-physics/2025-spring-final-b) / **答案** / [试题+答案](/physics/thermal-physics/2025-spring-final-b-with-answers) · [下载 PDF（111 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermal-physics/pdf/2025-spring-final-b-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermal-physics/latex/2025-spring-final-b/2025-spring-final-b.tex)

</div>

<div class="exam-body" v-pre>
<p>可能用到的常数：<span class="tex-math">R=8.31\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}</span>；<span class="tex-math">N_A=6.02\times10^{23}\ \mathrm{mol^{-1}}</span>；<span class="tex-math">1\ \mathrm{atm}=1.01\times10^{5}\ \mathrm{Pa}</span>；单原子分子 <span class="tex-math">C_{V,m}=\frac{3}{2}R</span>；双原子分子 <span class="tex-math">C_{V,m}=\frac{5}{2}R</span>。</p>
</div>

## 一、选择题（共 15 分，每题 3 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>A</p>
</dd>
</dl>
</div>

## 二、简答题（共 15 分，每题 5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>系统吸热和熵变关系：<span class="tex-math">\mathrm{d}S=\text{\dj}Q/T</span> 仅对（理想的）可逆热力学过程成立，此时系统若经绝热过程（<span class="tex-math">\text{\dj}Q=0</span>）演化则熵不变（2 分）。</p>
<p>实际发生的热力学过程均为不可逆过程，对不可逆过程热力学第二定律的推论告诉我们此时有 <span class="tex-math">\mathrm{d}S&gt;\text{\dj}Q/T</span>，系统若经绝热过程（<span class="tex-math">\text{\dj}Q=0</span>）演化则熵增加，气体的绝热自由膨胀就是一个例子（3 分）。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>压缩机由外界做功将制冷剂（或称制冷气体）压缩成高温高压的气体（1 分）；冷凝器将高温高压的气体变为中温高压的液态制冷剂（1 分）；制冷剂通过节流阀，经过绝热节流膨胀变为低温低压的液体（2 分）；最后蒸发器让低温低压的制冷剂液体吸热，达到制冷效果（1 分）。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>气体由大量做无规则热运动的分子构成（2 分），实际气体分子之间存在着相互作用的引力和斥力，而理想气体模型忽略了气体分子之间的作用力以及分子本身的体积，因此在宏观性质上，它们存在差别（3 分）。</p>
</dd>
</dl>
</div>

## 三、计算题与证明题（共 70 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>底面积为 <span class="tex-math">A</span>、高度在 <span class="tex-math">z</span> 至 <span class="tex-math">z+\Delta z</span> 处的潮湿空气力学平衡方程为： <span class="tex-math tex-display">\bigl(p(z)-p(z+\Delta z)\bigr)A=\nu mg\Longrightarrow\frac{\mathrm{d}p}{\mathrm{d}z}A\Delta z=-\nu mg \tag*{（3 分）}</span> 于是有： <span class="tex-math tex-display">\frac{\mathrm{d}p}{\mathrm{d}z}=-\frac{\nu}{A\Delta z}mg=-\frac{p}{RT}mg\Longrightarrow\frac{\mathrm{d}p}{p}=-\frac{mg}{RT}\mathrm{d}z \tag*{（2 分）}</span> 对绝热过程有： <span class="tex-math tex-display">p^{1-\gamma}T^{\gamma}\equiv\mathrm{Const.} \tag*{（2 分）}</span> 则有： <span class="tex-math tex-display">\begin{gather*}
(1-\gamma)p^{-\gamma}T^{\gamma}\mathrm{d}p+\gamma p^{1-\gamma}T^{\gamma-1}\mathrm{d}T=0\\
\Longrightarrow(\gamma-1)\frac{\mathrm{d}p}{p}=\gamma\frac{\mathrm{d}T}{T}\\
\Longrightarrow-\frac{mg}{RT}\mathrm{d}z=\frac{\gamma}{\gamma-1}\frac{\mathrm{d}T}{T}\\
\Longrightarrow\mathrm{d}T=-\frac{(\gamma-1)mg}{\gamma R}\mathrm{d}z
\end{gather*}</span> 两边积分可得： <span class="tex-math tex-display">T(z)=T_0-\frac{(1-\gamma^{-1})mg}{R}z \tag*{（4 分）}</span> 代入到上面关于压强的公式，有： <span class="tex-math tex-display">\frac{\mathrm{d}p}{p}=-\frac{mg}{RT_0-(1-\gamma^{-1})mgz}\mathrm{d}z=-\frac{1}{f-(1-\gamma^{-1})z}\mathrm{d}z=\frac{\mathrm{d}\ln\bigl(f-(1-\gamma^{-1})z\bigr)}{(1-\gamma^{-1})} \tag*{（2 分）}</span> 其中 <span class="tex-math">f=RT_0/mg</span>。两边积分可得： <span class="tex-math tex-display">\ln\frac{p}{p_0}=\frac{1}{(1-\gamma^{-1})}\ln\frac{f-(1-\gamma^{-1})z}{f}=\frac{1}{(1-\gamma^{-1})}\ln\left(1-\frac{(1-\gamma^{-1})mgz}{RT_0}\right)</span> 即： <span class="tex-math tex-display">p=p_0\left(1-\frac{(1-\gamma^{-1})mgz}{RT_0}\right)^{\frac{1}{1-\gamma^{-1}}} \tag*{（2 分）}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(1) 自由膨胀气体对外不做功，绝热过程与外界也没有热量交换。所以，自由膨胀气体的内能变化为零。（3分）</p>
<p>(2) 根据内能表达式有： <span class="tex-math tex-display">\mathrm{d}U=C_V\mathrm{d}T+\left(\frac{\partial U}{\partial V}\right)_T\mathrm{d}V=C_V\mathrm{d}T+T\left(\frac{\partial P}{\partial T}\right)_V\mathrm{d}V-P\mathrm{d}V \tag*{（2 分）}</span> 代入范德瓦尔斯气体表达式，有： <span class="tex-math tex-display">C_V\mathrm{d}T=-T\left(\frac{\partial P}{\partial T}\right)_V\mathrm{d}V+P\mathrm{d}V</span> 对上式积分有：<span class="tex-math">\Delta T=-\dfrac{a}{C_VV}</span>（2分）</p>
<p>自由膨胀气体分子间距变大，分子的引力势能变大。这样，为了保持内能不变，动能要减小，所以温度降低。（2分）</p>
<p>(3) 气体熵变表达式为： <span class="tex-math tex-display">T\mathrm{d}S=\mathrm{d}U+P\mathrm{d}V=C_V\mathrm{d}T+T\left(\frac{\partial P}{\partial T}\right)_V\mathrm{d}V=C_V\mathrm{d}T+\frac{RT}{V-b}\mathrm{d}V \tag*{（3 分）}</span> 对上式积分有：<span class="tex-math">S=C_V\ln\dfrac{T-\frac{a}{C_VV}}{T}+R\ln\dfrac{V-b}{V/2-b}</span>（2分）</p>
<p><span class="exam-note">（注：题干未直接给出范德瓦尔斯修正系数 <span class="tex-math">a,b</span>，按往年题经验，修正系数 <span class="tex-math">a,b</span> 默认可以直接假设并在最终答案中使用。）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>由题意有 <span class="tex-math">T_1=600\ \mathrm{K}</span>，<span class="tex-math">T_2=330\ \mathrm{K}</span>，<span class="tex-math">T_3=290\ \mathrm{K}</span>。</p>
<p>燃烧 <span class="tex-math">1\ \mathrm{kg}</span> 煤可以给热机提供 <span class="tex-math">Q_1=3.34\times10^{7}\ \mathrm{J}</span> 热量。</p>
<p>热机效率为： <span class="tex-math tex-display">\eta=1-\frac{T_2}{T_1} \tag*{（2 分）}</span> 则热机对外做功： <span class="tex-math tex-display">W=\eta Q_1 \tag*{（2 分）}</span> 热机对低温热源（暖气系统中的水）放热： <span class="tex-math tex-display">Q_2=Q_1-W=\frac{T_2}{T_1}Q_1 \tag*{（2 分）}</span> 制冷机的制冷系数为： <span class="tex-math tex-display">\varepsilon=\frac{T_3}{T_2-T_3} \tag*{（2 分）}</span> 用热机输出的功驱动制冷机，则制冷机对暖气中的水提供热量： <span class="tex-math tex-display">Q_1'=Q_2'+W=(1+\varepsilon)W=\frac{(T_1-T_2)T_2}{T_1(T_2-T_3)} \tag*{（2 分）}</span> <span class="exam-errata">（勘误：最右端漏乘 <span class="tex-math">Q_1</span>）</span></p>
<p><span class="exam-note">（注：<span class="tex-math">Q_2'</span> 指河水向热机输入的热量。）</span></p>
<p>则暖气系统中的水得到的总热量为： <span class="tex-math tex-display">Q=Q_2+Q_1'=\left(\frac{T_2}{T_1}+\frac{(T_1-T_2)T_2}{T_1(T_2-T_3)}\right)Q_1=1.42\times10^{8}\ \mathrm{J} \tag*{（2 分）}</span> 这一热量是 <span class="tex-math">1\ \mathrm{kg}</span> 煤燃烧释放热量的 <span class="tex-math">\dfrac{1.42\times10^{8}}{3.34\times10^{7}}=4.25</span> 倍。（2分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(1) 对于多方过程： <span class="tex-math tex-display">p_1V_1^n=p_2V_2^n=C \tag*{（2 分）}</span> 两边取对数： <span class="tex-math tex-display">\ln p_1+n\ln V_1=\ln p_2+n\ln V_2 \tag*{（1 分）}</span> <span class="tex-math tex-display">n=\frac{\ln p_2-\ln p_1}{\ln V_1-\ln V_2}=\frac{\ln\frac{p_2}{p_1}}{\ln\frac{V_1}{V_2}}=\frac{\ln0.5}{\ln\frac{2.5}{3.5}}=2.06 \tag*{（1 分）}</span></p>
<p>(2) 理想气体内能只与温度有关： <span class="tex-math tex-display">\mathrm{d}U=C_V\mathrm{d}T=\nu C_{V,m}\mathrm{d}T \tag*{（1 分）}</span> <span class="tex-math tex-display">\Delta U=\nu C_{V,m}(T_2-T_1)</span> 室温下双原子分子 <span class="tex-math">C_{V,m}=\frac{5}{2}R</span>， <span class="tex-math tex-display">\begin{align*}
\Delta U&amp;=\frac{5}{2}\nu R(T_2-T_1)=\frac{5}{2}(p_2V_2-p_1V_1)\\
&amp;=\frac{5}{2}\times(0.5\ \mathrm{atm}\times3.5\ \mathrm{L}-1\ \mathrm{atm}\times2.5\ \mathrm{L})\times1.01325\times10^{5}\ \mathrm{Pa\cdot atm^{-1}}\,10^{-3}\,\mathrm{m^3\cdot L^{-1}}\\
&amp;=-80.5\ \mathrm{J}\quad\text{{\color{#000}（注：答案有误，应为 $-189.4$ J。）}} \tag*{（2 分）}
\end{align*}</span></p>
<p>(3) 设此多方过程的热容量为 <span class="tex-math">C</span>， <span class="tex-math tex-display">C=\left(\frac{\delta Q}{\mathrm{d}T}\right)_n=\frac{\mathrm{d}U+p\mathrm{d}V}{\mathrm{d}T}=\frac{\mathrm{d}U}{\mathrm{d}T}+\frac{p\mathrm{d}V}{\mathrm{d}T}=C_V+\frac{p\mathrm{d}V}{\mathrm{d}T} \tag*{（2 分）}</span> 由多方过程： <span class="tex-math tex-display">pV^n=\mathrm{Const.}\Longrightarrow V^n\mathrm{d}p+pnV^{n-1}\mathrm{d}V=0</span> <span class="tex-math tex-display">\Longrightarrow\frac{\mathrm{d}p}{p}=-\frac{n}{V}\mathrm{d}V \tag*{（2 分）}</span> 由理想气体状态方程： <span class="tex-math tex-display">pV=\nu RT\Longrightarrow V\mathrm{d}p+p\mathrm{d}V=\nu R\mathrm{d}T</span> 同除以状态方程，得： <span class="tex-math tex-display">\frac{\mathrm{d}p}{p}+\frac{\mathrm{d}V}{V}=\frac{\mathrm{d}T}{T}\Longrightarrow\frac{(1-n)\mathrm{d}V}{V}=\frac{\mathrm{d}T}{T}\Longrightarrow\frac{p\mathrm{d}V}{\mathrm{d}T}=\frac{pV}{T(1-n)}=\frac{\nu R}{1-n} \tag*{（2 分）}</span> 气体在此多方过程中吸热： <span class="tex-math tex-display">\begin{align*}
Q&amp;=C\Delta T=\left(C_V+\frac{\nu R}{1-n}\right)(T_2-T_1)=\left(\frac{5}{2}\nu R+\frac{\nu R}{1-n}\right)(T_2-T_1)\\
&amp;=\left(2.5+\frac{1}{1-2.06}\right)(p_2V_2-p_1V_1)=-118.3\ \mathrm{J} \tag*{（1 分）}
\end{align*}</span> 系统放热。</p>
<p>(4) 外界对气体做功： <span class="tex-math tex-display">W=\Delta Q-U=37.8\ \mathrm{J}\quad\text{{\color{#000}（注：答案有误，应为 $71.1$ J。）}} \tag*{（1 分）}</span> <span class="exam-note">（注：此题第 (3)(4) 问解法很绕。简单得多也是更常见的解法是先对 <span class="tex-math">W=-p\mathrm{d}V</span> 积分求出做功 <span class="tex-math">W</span>，再通过 <span class="tex-math">W=\Delta Q-U</span> 求出吸热 <span class="tex-math">Q</span>。）</span></p>
<p><span class="exam-note">（注：此题的标准答案求解过程仅适用于可逆过程，但理想气体多方过程不一定可逆，且题干没有说明该过程是可逆的。若不可逆，题干给出的条件则不足以求解，因而为应试只能视之为可逆过程。）</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(1) 理想气体的麦克斯韦速率分布律为： <span class="tex-math tex-display">f(v)=4\pi\left(\frac{m}{2\pi kT}\right)^{3/2}v^2e^{-\frac{mv^2}{2kT}} \tag*{（2 分）}</span> 其物理意义为处于平衡态的理想气体中速率在 <span class="tex-math">v</span> 附近单位速率间隔内的分子数占总的分子数比例。（2分）</p>
<p>(2) 由 <span class="tex-math">\dfrac{\mathrm{d}N}{N}=f(v)\mathrm{d}v=h(\varepsilon_k)\mathrm{d}\varepsilon_k</span> 可得：（2分） <span class="tex-math tex-display">\begin{align*}
h(\varepsilon_k)&amp;=f(v)\frac{\mathrm{d}v}{\mathrm{d}\varepsilon_k}=4\pi\left(\frac{m}{2\pi kT}\right)^{3/2}v^2e^{-\frac{mv^2}{2kT}}\frac{\mathrm{d}\sqrt{\frac{2\varepsilon_k}{m}}}{\mathrm{d}\varepsilon_k}\\
&amp;=4\pi\left(\frac{m}{2\pi kT}\right)^{3/2}e^{-\frac{\varepsilon_k}{kT}}\frac{2\varepsilon_k}{m}\frac{1}{\sqrt{2m\varepsilon_k}}\\
&amp;=\frac{2}{\sqrt{\pi}}\left(\frac{1}{kT}\right)^{\frac{3}{2}}\sqrt{\varepsilon_k}\,e^{-\frac{\varepsilon_k}{kT}} \tag*{（2 分）}
\end{align*}</span></p>
<p>(3) 由 <span class="tex-math">\dfrac{\mathrm{d}h(\varepsilon_k)}{\mathrm{d}\varepsilon_k}=0</span> 可得：（2分） <span class="tex-math tex-display">\frac{1}{2}\varepsilon_k^{-\frac{1}{2}}e^{-\frac{\varepsilon_k}{kT}}-\frac{1}{kT}e^{-\frac{\varepsilon_k}{kT}}\varepsilon_k^{\frac{1}{2}}=0 \tag*{（1 分）}</span> 可得平动动能的最概然值 <span class="tex-math">\varepsilon_{kp}</span>： <span class="tex-math tex-display">\varepsilon_{kp}=\frac{1}{2}kT \tag*{（1 分）}</span></p>
</dd>
</dl>
</div>
