---
title: "热学期末试卷（第二套）及参考解答"
---

# 热学期末试卷（第二套）及参考解答

<div class="exam-links">

[试题](/physics/thermal-physics/undated-final-set2) / [答案](/physics/thermal-physics/undated-final-set2-answers) / **试题+答案** · [下载 PDF（113 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermal-physics/pdf/undated-final-set2-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermal-physics/latex/undated-final-set2/undated-final-set2.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>（一）</span></dt>
<dd>
<p>证明若1 mol理想气体按<span class="tex-math">V=\dfrac{a_0}{\sqrt{p}}</span>的规律膨胀，则气体在该过程中的热容可由下式表示 <span class="tex-math tex-display">C_m=C_{V,m}-\frac{a_0^2}{TV}\text{。}</span></p>
<p><strong>【解答】</strong> 解法1：因为<span class="tex-math">V=V_m=\dfrac{a_0}{\sqrt{p}}</span>，即<span class="tex-math">pV_m^2=a_0^2=</span>常数。说明该理想气体的变化过程为<span class="tex-math">n=2</span>的多方过程。另外，理想气体有<span class="tex-math">pV_m=RT</span>，把它与<span class="tex-math">V_m=\dfrac{a_0}{\sqrt{p}}</span>联立，可以得到如下关系： <span class="tex-math tex-display">\begin{equation*}
\frac{a_0^2}{V_mT}=R \tag{1}
\end{equation*}</span> 利用多方过程热容公式 <span class="tex-math tex-display">\begin{equation*}
C_{n,m}=C_{V,m}\cdot\frac{\gamma-n}{1-n}=C_{V,m}-\frac{R}{n-1} \tag{2}
\end{equation*}</span> 所以气体在该过程中的热容为 <span class="tex-math tex-display">\begin{equation*}
C_m=C_{V,m}-\frac{R}{n-1}=C_{V,m}-R=C_{V,m}-\frac{a_0^2}{VT} \tag{3}
\end{equation*}</span> 解法2：沿某一路径<span class="tex-math">l</span>的热容可表示为 <span class="tex-math tex-display">\begin{equation*}
C_{l,m}=\left(\frac{\mathrm{d}Q}{\mathrm{d}T}\right)_l=\left(\frac{\mathrm{d}U_m+p\,\mathrm{d}V_m}{\mathrm{d}T}\right)_l=\left(\frac{\partial U_m}{\partial T}\right)_l+p\left(\frac{\partial V_m}{\partial T}\right)_l \tag{4}
\end{equation*}</span> 由于理想气体只是温度的函数<span class="exam-errata">（勘误：缺“内能”，应为“由于理想气体的内能只是温度的函数”）</span>，所以上式第一项就是<span class="tex-math">C_{V,m}</span>，而第二项中的偏微商可由多方过程方程求出。把(1)式写为<span class="tex-math">V_m=\dfrac{a_0^2}{RT}</span>，可以得到 <span class="tex-math tex-display">\begin{equation*}
\left(\frac{\partial V_m}{\partial T}\right)_l=-\frac{a_0^2}{RT^2} \tag{5}
\end{equation*}</span> 由于上式是对路径<span class="tex-math">l</span>的多方过程方程作的偏微商，所以其下标以<span class="tex-math">l</span>表示。将(5)式代入(4)式，同样可以得到 <span class="tex-math tex-display">C_m=C_{V,m}-\frac{a_0^2}{V_mT}</span></p>
</dd>
<dt><span>（二）</span></dt>
<dd>
<p>理想气体经历一卡诺循环，当热源温度为100 ℃、冷却器温度为0 ℃时，作净功800 J。今若维持冷却器温度不变，提高热源温度，使净功增为<span class="tex-math">1.60\times10^3</span> J，则这时(1)热源的温度为多少？(2)效率增大到多少？设这两个循环都工作于相同的两绝热线之间。</p>
<p><strong>【解答】</strong> 解：(1) 设开始时热源的温度为<span class="tex-math">T_1</span>，冷却器的温度为<span class="tex-math">T_2</span>，作功为<span class="tex-math">W</span>，效率为<span class="tex-math">\eta</span>，气体从热源吸收热量为<span class="tex-math">Q_1</span>，向冷却器放出热量为<span class="tex-math">Q_2</span>；后来的热源温度为<span class="tex-math">T_1'</span>，作功为<span class="tex-math">W'</span>，效率为<span class="tex-math">\eta'</span>，气体从热源吸收热量为<span class="tex-math">Q_1'</span>，向冷却器放出热量为<span class="tex-math">Q_2'</span>。</p>
<p>卡诺循环的效率 <span class="tex-math tex-display">\eta=\frac{W}{Q_1}=1-\frac{Q_2}{Q_1}=1-\frac{T_2}{T_1}</span> 所以 <span class="tex-math tex-display">Q_2=Q_1-W=\frac{W}{\eta}-W=\frac{T_2W}{T_1-T_2}</span> 同理得 <span class="tex-math tex-display">Q_2'=Q_1'-W'=\frac{W'}{\eta'}-W'=\frac{T_2W'}{T_1'-T_2}</span> 又这两个循环都工作于相同的两绝热线之间，因为这两个卡诺循环的<span class="tex-math">T_2</span>温度是相同的，所以两个循环向<span class="tex-math">T_2</span>温度热源放的热量应该相同，<span class="tex-math">Q_2'=Q_2</span>，因而 <span class="tex-math tex-display">\frac{T_2W}{T_1-T_2}=\frac{T_2W'}{T_1'-T_2}</span> 所以 <span class="tex-math tex-display">T_1'=\frac{W'}{W}(T_1-T_2)+T_2=\frac{1600}{800}(373-273)+273=473\,\mathrm{K}</span> (2) 后一热机的效率为 <span class="tex-math tex-display">\eta'=1-\frac{T_2}{T_1'}=1-\frac{273}{473}=42.3\%</span></p>
</dd>
<dt><span>（三）</span></dt>
<dd>
<p>将一电池与一浸在水中的电阻器联接后放电，试问在下列情况下的热量、功及内能的变化分别是怎样的？(1)以水及电阻丝为系统；(2)以水为系统；(3)以电池为系统；(4)以电池、电阻丝、水为系统。</p>
<p><strong>【解答】</strong> 答：(1) 以水及电阻丝为系统，这是一个绝热系统。在过程中电池对系统作功，系统内能增加。系统与外界没有热量的吸收与释放。(2) 以水为系统；水是吸热的，所以内能增加。水的体积可以认为不变，所以水不作功。(3) 以电池为系统；电池对外作功，内能减少。一般说来电池有内阻，电池克服内阻作的功变为热量向外释放。(4) 以电池、电阻丝、水为系统。外界对系统既无功的交往，也无热量吸放，总内能不变。</p>
</dd>
<dt><span>（四）</span></dt>
<dd>
<p>有人说，准静态绝热膨胀与向真空自由膨胀及焦耳—汤姆孙膨胀即节流膨胀都是绝热的。同样是绝热膨胀，怎么会出现三种截然不同的过程？它们对外作功的情况分别是怎样的？</p>
<p><strong>【解答】</strong> 答：因为对于体积可以变化的系统，它的独立变量是两个。仅仅附加上一个条件“绝热膨胀”并不能确定它的末态，必须再加上另一个条件。例如准静态的绝热膨胀、等内能的（自由）膨胀、等焓的（节流）膨胀即焦耳-汤姆孙效应。在准静态绝热膨胀中，系统对外作的功等于系统内能的减少；在向真空自由膨胀中不作功；在节流膨胀中系统对外作的功等于<span class="tex-math">p_2V_2-p_1V_1</span>；其中<span class="tex-math">p_2</span>，<span class="tex-math">V_2</span>，<span class="tex-math">p_1</span>，<span class="tex-math">V_1</span>分别为末态与初态的压强与体积。</p>
</dd>
<dt><span>（五）</span></dt>
<dd>
<p>17<span class="exam-note">（注：原卷此处保留题号 17）</span>试判断下列结论是否正确？为什么？(1)不可逆过程一定是自发的而自发过程一定是不可逆的；(2)自发过程的熵总是增加的；(3)在绝热过程中<span class="tex-math">\mathrm{d}Q=0</span>，所以<span class="tex-math">\mathrm{d}S=0</span>。(4)为了计算从初态出发经绝热不可逆过程达到终态的熵变，可设计一个联接初末态的某<span style="color: red">[据上下文补]</span>一绝热可逆过程进行计算。</p>
<p><strong>【解答】</strong> (1) 不可逆过程不一定是自发的。因为只有无耗散的准静态过程才是可逆过程，由此归纳出四种不可逆因素，即力学不可逆因素（例如自由膨胀，或气体自发地从高压流向低压）、热学不可逆因素（即热量自发地从高温流向低温）、化学不可逆因素（例如扩散）、耗散不可逆因素（例如摩擦生热）。上述这些现象都是自发的。可以认为只要包含上述四种不可逆因素中的任何一种的过程就是不可逆过程。也就是说，只要在任何的可逆过程中再附加上任何一种不可逆因素，它就是不可逆过程。例如在可逆卡诺循环中附加上有摩擦的情况，这就是不可逆的卡诺循环。而循环过程并不是自发的。</p>
<p>自发过程不一定是不可逆的。只有与热相联系的自发过程才是不可逆的。例如地球围绕了太阳转动，这是力学中的自发过程，但是它没有与热相联系，因而是可逆的。</p>
<p>(2) “自发过程的熵总是增加的”是错误的。按照熵增加原理，绝热的不可逆过程的熵是增加的，所以与热相联系的绝热的自发过程的熵一定是增加的，而不与热相联系的自发过程的熵是不变的；</p>
<p>(3) 在绝热过程中，<span class="tex-math">\mathrm{d}Q=0</span>，<span class="tex-math">\mathrm{d}S</span>不一定等于零。只有可逆的绝热过程的<span class="tex-math">\mathrm{d}S</span>才等于零。</p>
<p>(4) 为了计算从初态出发经绝热不可逆过程达到终态的熵变，设计不出一个联接初末态的某一绝热可逆过程。可以设计出一个可逆过程，但是它肯定不是绝热过程。也可以设计出一个绝热过程，但是它肯定不是可逆过程。因为熵是态函数，从初态出发经绝热不可逆过程达到的终态的熵必然大于初态的熵。从初态出发经绝热可逆过程达到的终态的熵必然与初态的熵相等。所以肯定设计不出一个联接初末态的一个绝热的可逆过程。</p>
</dd>
<dt><span>（六）</span></dt>
<dd>
<p>将一充满水银的气压计下端浸在一个广阔的盛水银的容器中，其读数为<span class="tex-math">p=0.950\times10^5\,\mathrm{N\cdot m^{-2}}</span>。(1)求水银柱的高度<span class="tex-math">h</span>。(2)考虑到毛细现象后，真正的大气压强<span class="tex-math">p_0</span>多大？已知毛细管的直径<span class="tex-math">d=2.0\times10^{-3}\,\mathrm{m}</span>，接触角<span class="tex-math">\theta=\pi</span>，水银的表面张力系数<span class="tex-math">\sigma=0.49\,\mathrm{N\cdot m^{-1}}</span>。(3)若允许误差0.1%，试求毛细管直径所能允许的最小值。</p>
<p><strong>【解答】</strong> [解]：(1) 气压计可以简单地用题图表示。由于在毛细管中凸液面上面的压强为零，所以在不考虑弯曲液面附加压强情况下<span class="tex-math">p=\rho gh</span>。所以毛细液面高度 <span class="tex-math tex-display">h=\frac{p}{\rho g}=71.3\,\mathrm{cm}</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/thermal-physics/undated-final-set2-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p>题图</p>
</div>
<p>(2) 实际上毛细管有附加压强存在，设毛细管的半径为<span class="tex-math">r</span>，则附加压强为<span class="tex-math">p_{\text{附}}=2\sigma/r</span>，也就是说在毛细管中凸液面内部的压强为<span class="tex-math">2\sigma/r</span>，显然 <span class="tex-math tex-display">p_{\text{附}}=2\sigma/r=2\times0.49/1.0\times10^{-3}=980\,\mathrm{Pa}</span> 而水银容器的平液面处的压强应该是<span class="tex-math">2\sigma/r</span>和<span style="color: red">[据上下文补]</span><span class="tex-math">\rho gh</span>之和，而它就等于大气压强<span class="tex-math">p_0</span>，所以 <span class="tex-math tex-display">p_0=p+\frac{2\sigma\,\text{\textcolor{#c00}{[据上下文补]}}}{r}=(9.5\times10^4+980)\,\mathrm{Pa}=9.6\times10^4\,\mathrm{Pa}</span> (3) 这气压计由于表面效应所产生的误差是 <span class="tex-math tex-display">\frac{4\sigma/d}{\rho gh+4\sigma/d}\approx\frac{4\sigma}{\rho ghd}</span> 当<span class="tex-math">\rho gh</span>（即气压计以Pa为单位的读数）为<span class="tex-math">9.50\times10^4</span> Pa时，若令这时的相对误差<span class="tex-math">\le0.1\%</span>，则应该有 <span class="tex-math tex-display">d\ge\frac{4\times0.49}{9.5\times10^4\times0.1\%}=2.06\times10^{-2}\,\mathrm{m}</span> 这就是允许误差0.1%时，毛细管直径所能允许的最小值。</p>
</dd>
<dt><span>（七）</span></dt>
<dd>
<p>(1)一种液体放在密闭容器中，对液体不停地加热，并保持容器中压强不变，例如容器为带有活塞的气缸。试问会发生什么情况？(2)在相变过程中，固定容器体积继续加热，试问在<span class="tex-math">p</span>—<span class="tex-math">V</span>图及<span class="tex-math">p</span>—<span class="tex-math">T</span>图上此过程沿什么路径变化？</p>
<p><strong>【解答】</strong> [解]：(1) 保持容器中压强不变情况下对液体不停地加热，其变化过程如题图的<span class="tex-math">p</span>—<span class="tex-math">V</span>图中的‘<span class="tex-math">-a-b-c-f-</span>(1)’所示。其中箭头表示变化趋向。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/thermal-physics/undated-final-set2-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<p>题图</p>
</div>
<p>在<span class="tex-math">p</span>—<span class="tex-math">T</span>图中如直线(1)所示。</p>
<p>(2) 在相变过程中，系统应该处于气-液共存区，这时如固定容器体积继续加热，则在<span class="tex-math">p</span>—<span class="tex-math">V</span>图上是按照一条竖直向上的直线变化。在就要看起始点在什么位置<span class="exam-errata">（勘误：疑为“这”）</span>。设临界体积为<span class="tex-math">V_c</span>，则当系统从<span class="tex-math">V=V_1&lt;V_c</span>的<span class="tex-math">b</span>点出发开始等体加热时，其变化过程如<span class="tex-math">p</span>—<span class="tex-math">V</span>图中直线(2)所示。当系统从<span class="tex-math">V=V_1&gt;V_c</span><span class="exam-errata">（勘误：图中 <span class="tex-math">c</span> 点对应 <span class="tex-math">V_2</span>，应为 <span class="tex-math">V=V_2&gt;V_c</span>）</span>的<span class="tex-math">c</span>点出发开始等体加热时，其变化过程如<span class="tex-math">p</span>—<span class="tex-math">V</span>图中直线(3)所示。注意到在<span class="tex-math">p</span>—<span class="tex-math">T</span>图上的直线(1)和饱和蒸汽压曲线的交点<span class="tex-math">f</span>点对应于<span class="tex-math">p</span>—<span class="tex-math">V</span>图上的通过<span class="tex-math">b</span>点到达<span class="tex-math">f</span>点的直线线段。所以<span class="tex-math">p</span>—<span class="tex-math">V</span>图上的直线(2)在<span class="tex-math">p</span>—<span class="tex-math">T</span>图上可以以<span class="tex-math">a-d\to(2)</span>表示。而<span class="tex-math">p</span>—<span class="tex-math">V</span>图上的直线(1)<span class="exam-errata">（勘误：应为直线(3)）</span>在<span class="tex-math">p</span>—<span class="tex-math">T</span>图可以以<span class="tex-math">a-e\to(3)</span>表示。</p>
</dd>
</dl>
</div>
