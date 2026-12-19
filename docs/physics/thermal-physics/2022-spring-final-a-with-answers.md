---
title: "2022 年春季学期热学（A）期末试卷及参考解答"
---

# 2022 年春季学期热学（A）期末试卷及参考解答

<div class="exam-links">

[试题](/physics/thermal-physics/2022-spring-final-a) / [答案](/physics/thermal-physics/2022-spring-final-a-answers) / **试题+答案** · [下载 PDF（130 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermal-physics/pdf/2022-spring-final-a-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermal-physics/latex/2022-spring-final-a/2022-spring-final-a.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（10 分） 写出以下物理量的数量级.</p>
<p>常温下微观分子的平均热运动能是 <span class="blank"></span> eV，凝聚态物质中分子之间的相互作用能在 <span class="blank"></span> 至 <span class="blank"></span> eV 范围，作用力大小约在 <span class="blank"></span> pN 左右，而分子所受重力是 <span class="blank"></span> pN. 与这些微观量相对应，宏观液体的表面张力系数约 <span class="blank"></span> N/m，水和液态铁的汽化热分别为约 <span class="blank"></span> kJ/mol 和 <span class="blank"></span> kJ/mol，这两个汽化热中体积膨胀部分的占比分别是 <span class="blank"></span> 分之几和 <span class="blank"></span> 分之几.（最后两空选十百千三字之一填入）</p>
<p><strong>【解答】</strong> <span class="tex-math">10^{-2}\,\mathrm{eV}</span>，<span class="tex-math">1\,\mathrm{eV}-10^{-1}\,\mathrm{eV}</span>，<span class="tex-math">10^{1}\,\mathrm{pN}</span>，<span class="tex-math">10^{-12}\,\mathrm{pN}</span>，<span class="tex-math">10^{-2}\,\mathrm{N/m}</span>，<span class="tex-math">10^{1}\,\mathrm{kJ/mol}</span>，<span class="tex-math">10^{2}\,\mathrm{kJ/mol}</span>，十，十.</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（14 分） 容器 <span class="tex-math">A</span> 的容积为 <span class="tex-math">V_A=250\,\mathrm{cm^3}</span>，里面贮有空气，压强为 <span class="tex-math">p_A=400\,\mathrm{mmHg}</span>，温度为 <span class="tex-math">t_A=100\,{}^\circ\mathrm{C}</span>. 容器 <span class="tex-math">B</span> 的容积为 <span class="tex-math">V_B=400\,\mathrm{cm^3}</span>，里面的空气压强为 <span class="tex-math">p_B=150\,\mathrm{mmHg}</span>，温度为 <span class="tex-math">t_B=-20\,{}^\circ\mathrm{C}</span>. <span class="tex-math">A</span>、<span class="tex-math">B</span> 之间由带活塞的细管相连. 问当连通 <span class="tex-math">A</span>、<span class="tex-math">B</span> 之间的活塞打开后，两容器中空气的平衡压强和温度各是多少？</p>
<p><strong>【解答】</strong> 两部分按理想气体处理，则摩尔数分别是 <span class="tex-math tex-display">\gamma_A=\frac{p_AV_A}{RT_A},\quad \gamma_B=\frac{p_BV_B}{RT_B}.</span> <span class="exam-note">（注：原解答以 <span class="tex-math">\gamma</span> 表示摩尔数.）</span></p>
<p>容器、细管都视为刚性绝热的，则平衡前后总内能不变，即 <span class="tex-math tex-display">\Delta U=\gamma_Ac_V(T-T_A)+\gamma_Bc_V(T-T_B)</span> 将两摩尔数代入后可解得 <span class="tex-math tex-display">T=\frac{p_AV_A+p_BV_B}{\dfrac{p_AV_A}{T_A}+\dfrac{p_BV_B}{T_B}}</span> 再根据混合气体平衡态的理想气体方程 <span class="tex-math tex-display">p(V_A+V_B)=(\gamma_A+\gamma_B)RT</span> 求得 <span class="tex-math tex-display">p=\frac{p_AV_A+p_BV_B}{V_A+V_B}</span> 代入数值后的计算结果是 <span class="tex-math">p=246\,\mathrm{mmHg}</span> 和 <span class="tex-math">T=317\,\mathrm{K}</span> 即 <span class="tex-math">44\,{}^\circ\mathrm{C}</span>.</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（10 分） 已知某 <span class="tex-math">PV</span> 系统的内能为 <span class="tex-math">U=AP^2V</span>，式中 <span class="tex-math">A</span> 为常数.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>试求该系统在 <span class="tex-math">P-V</span> 图上绝热过程的曲线方程；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>若该系统等温压缩系数 <span class="tex-math">\kappa_T=-\dfrac{1}{V}\left(\dfrac{\partial V}{\partial p}\right)_T</span> 为已知，试求该系统在 <span class="tex-math">P-V</span> 图上等温过程曲线的斜率.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 由系统内能 <span class="tex-math">U=AP^2V</span>，微分可得 <span class="tex-math">U=AP^2\,\mathrm{d}V+2APV\,\mathrm{d}P</span><span class="exam-errata">（勘误：左边应为 <span class="tex-math">\mathrm{d}U</span>）</span>.</p>
<p>对于绝热过程，由热一律有 <span class="tex-math tex-display">\mathrm{d}Q=\mathrm{d}U+P\,\mathrm{d}V=P(1+AP)\,\mathrm{d}V+2APV\,\mathrm{d}P=0.</span> 变换后 <span class="tex-math tex-display">\frac{\mathrm{d}P}{AP+1}=-\frac{\mathrm{d}V}{2AV}</span> 积分可知 <span class="tex-math tex-display">\left(P+\frac1A\right)V^{1/2}=\text{const}.</span> 对于等温过程，其过程曲线在 <span class="tex-math">P-V</span> 图上的斜率 <span class="tex-math tex-display">\left(\frac{\mathrm{d}P}{\mathrm{d}V}\right)_{\text{isothermal}}=\left(\frac{\partial P}{\partial V}\right)_T=-\frac{1}{\kappa_TV}</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（12 分） 0.1 mole 氦气和 0.2 mole 氮气（视其为刚性双原子分子）的混合理想气体，初始平衡温度 <span class="tex-math">T_0=300\,\mathrm{K}</span>，体积 <span class="tex-math">V_0=4\,\mathrm{L}</span>. 将其准静态绝热压缩至终了体积 <span class="tex-math">V_f=2\,\mathrm{L}</span>. 求系统的终了平衡温度 <span class="tex-math">T</span> 和两部分气体各自的熵变，为何其中之一呈现“异常”的熵变？</p>
<p><strong>【解答】</strong> 这里混合气体的比热比不同，无法利用准静态绝热过程方程.</p>
<p>现立足于整个系统在该过程中的总熵变为零，<span class="tex-math">\Delta S=0</span>.</p>
<p>其中两部分气体的熵变各是 <span class="tex-math tex-display">\Delta S_{He}=\gamma_{He}c_{vHe}\ln\frac{T_f}{T_0}+\gamma_{He}R\ln\frac{V_f}{V_0}</span> 和 <span class="tex-math tex-display">\Delta S_N=\gamma_Nc_{vN}\ln\frac{T_f}{T_0}+\gamma_NR\ln\frac{V_f}{V_0}</span> 总熵变为零可改为 <span class="tex-math tex-display">\frac32\ln\frac{T_f}{T_0}+\ln\frac{V_f}{V_0}+2\times\frac52\ln\frac{T_f}{T_0}+2\ln\frac{V_f}{V_0}=0</span> 即 <span class="tex-math tex-display">\left(\frac{T_f}{T_0}\right)^{\frac{13}{2}}\left(\frac{V_f}{V_0}\right)^3=1</span> 解得 <span class="tex-math">T=413\,\mathrm{K}</span>.</p>
<p>两部分熵变 <span class="tex-math">\Delta S_{He}=-0.021R</span>，<span class="tex-math">\Delta S_N=0.021R</span>.</p>
<p>其中氦气部分的熵值减小. 这是因为氮气分子的自由度更大，热运动速度（动能）的分布更宽，在升温相同的情况下其熵增会更大. 本例情况下，由于总熵变为零，只能是氮气熵增氦气熵减.</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（12 分） 1.5 匹功率 <span class="tex-math">P</span> 的空调机在冬季给约 10 平方米的房屋作热泵供暖. 室内温度设定在 <span class="tex-math">T_i</span>（<span class="tex-math">\sim 27\,{}^\circ\mathrm{C}</span> 即 <span class="tex-math">300\,\mathrm{K}</span> 左右），室外温度是 <span class="tex-math">T</span>，这时室内向室外单位时间漏热量是 <span class="tex-math">\alpha(T_i-T)</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求当室外温度 <span class="tex-math">T</span> 低至何值时，空调功率全开也无法维持室温 <span class="tex-math">T_i</span>？用 <span class="tex-math">P</span>、<span class="tex-math">T_i</span> 和 <span class="tex-math">\alpha</span> 表示；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>由热传导傅里叶定律写出 <span class="tex-math">\alpha</span> 与墙壁热导率的关系，可自行添加相关参量；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>根据热导率的微观理论公式，估算墙壁热导率的数量级；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>再由对墙壁面积、厚度等的日常经验值估算最低室外温度的数值.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 这是房间供、漏热相等的恒流问题.</p>
<p>(1) 供热方面：制冷系数 <span class="tex-math tex-display">\varepsilon=\frac{T}{T_i-T}</span> 单位时间供热量是 <span class="tex-math tex-display">(1+\varepsilon)P=\frac{T_i}{T_i-T}P</span> 单位时间漏热量是 <span class="tex-math">\alpha(T_i-T)</span>，正常采暖要求供热不小于漏热，即 <span class="tex-math tex-display">\frac{T_i}{T_i-T}P\ge\alpha(T_i-T)</span> 解得 <span class="tex-math tex-display">T\ge T_i-\sqrt{\frac{P}{\alpha}T_i}</span> (2) 傅里叶公式 <span class="tex-math tex-display">\mathrm{d}Q=-\kappa\frac{\mathrm{d}T}{\mathrm{d}z}\Delta S\,\mathrm{d}t</span> 所以单位时间漏热量 <span class="tex-math tex-display">\alpha(T_i-T)=\kappa\frac{T_i-T}{d}\Delta S</span> 即 <span class="tex-math tex-display">\alpha=\kappa\frac{\Delta S}{d}</span> 其中 <span class="tex-math">\Delta S</span> 是房间表面积，<span class="tex-math">d</span> 是墙壁厚度，<span class="tex-math">\kappa</span> 是墙壁热导率.</p>
<p>(3) 热导率公式 <span class="tex-math tex-display">\kappa=\frac13c_vv_s\bar\lambda</span> 水泥墙壁是典型的绝缘体，依靠声子传热. 常温常压下近似地比热约 <span class="tex-math">3R</span>（杜隆–帕蒂律）、声速 <span class="tex-math">10^2\,\mathrm{m/s}</span> 和声子自由程 <span class="tex-math">10\times10^1\,\mathrm{nm}</span>. 其中要把 <span class="tex-math">c_{mol}=3R</span> 转换成单位体积比热 <span class="tex-math">c_v</span> <span class="tex-math tex-display">c_v=\frac{c_{mol}}{10\times10^{-6}}\,\mathrm{J/(K\cdot m^3)}</span> 即 <span class="tex-math">\kappa\sim10^0\,\mathrm{J/(K\cdot m)}</span>.</p>
<p>(4) 10 平米的房间，墙壁总面积取约 50 平米，墙壁厚度取约 20 厘米. 得到 <span class="tex-math">\alpha</span> 的数量级是 <span class="tex-math">10^0\,\mathrm{W/K}</span><span class="exam-errata">（勘误：疑为 <span class="tex-math">10^2\,\mathrm{W/K}</span>，方与后文结果 245 K 相符）</span>. 功率 1.5 匹约等于 <span class="tex-math">1\,\mathrm{kW}</span>，由 (1) 式得到 <span class="tex-math tex-display">T\ge T_i-\sqrt{\frac{P}{\alpha}T_i}=245\,\mathrm{K}</span> 即 <span class="tex-math">-28\,{}^\circ\mathrm{C}</span>.</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（12 分） 某物体的定压热容 <span class="tex-math">C_p</span> 可以视作常数，初始温度为 <span class="tex-math">T_1</span>. 将其与温度为 <span class="tex-math">T_2</span> 的无穷大热源热接触，最后达到热平衡，过程中压强保持不变.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>分别求出该过程中物体和热源的熵变，以及总熵变；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明无论 <span class="tex-math">T_1</span> 和 <span class="tex-math">T_2</span> 的高低，总熵变都是正值.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 不妨设 <span class="tex-math">T_1&lt;T_2</span>. 物体升温的熵变是 <span class="tex-math tex-display">\Delta S_1=\int_{T_1}^{T_2}\frac{\mathrm{d}Q}{T}=C_p\ln\frac{T_2}{T_1}</span> 吸热 <span class="tex-math tex-display">Q_1=C_p(T_2-T_1)</span> 热源的放热量相等不过是负值，熵变是 <span class="tex-math tex-display">\Delta S_2=-\frac{C_p(T_2-T_1)}{T_2}</span> 总熵变 <span class="tex-math tex-display">\Delta S=\Delta S_1+\Delta S_2=C_p\ln\frac{T_2}{T_1}-\frac{C_p(T_2-T_1)}{T_2}</span> 设 <span class="tex-math">x=\dfrac{T_2}{T_1}</span>，则总熵变可以写成 <span class="tex-math">\Delta S\propto\ln x-\left(1-\dfrac1x\right)</span>，第一、二项的斜率分别是 <span class="tex-math">\dfrac1x</span> 和 <span class="tex-math">\dfrac{1}{x^2}</span>. <span class="tex-math">T_1</span>、<span class="tex-math">T_2</span> 相等时 <span class="tex-math">x=1</span>，前后两项都等于零；<span class="tex-math">T_1&lt;T_2</span> 时，<span class="tex-math">x&gt;1</span>，两项都大于零，但第一项的斜率大于第二项，前者更大，所以差值 <span class="tex-math">\Delta S&gt;0</span>；<span class="tex-math">T_1&gt;T_2</span> 时，<span class="tex-math">x&lt;1</span>，两项都小于零，但第二项的斜率大于第一项，所以比第一项更小于零，即绝对值大于第一项，因此差值 <span class="tex-math">\Delta S&gt;0</span>. 即无论二温度高低，都是熵增过程.</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（8 分） 求理想气体中 <span class="tex-math">x</span> 方向速度分量 <span class="tex-math">v_x\ge0</span> 的分子的平均速度和平均速率. 气体温度为 <span class="tex-math">T</span>，分子质量为 <span class="tex-math">m</span>.</p>
<p><strong>【解答】</strong> 显然这个平均速度只有 <span class="tex-math">x</span> 方向的分量，另两个方向的被抵消了.</p>
<p><span class="tex-math">x</span> 方向速度分量的权重是 <span class="tex-math">\mathrm{e}^{-\frac12mv_x^2/k_BT}</span>，该平均值为 <span class="tex-math tex-display">\langle v_x\rangle_{half}=\frac{\displaystyle\int_0^\infty v_x\mathrm{e}^{-\frac12mv_x^2/k_BT}\,\mathrm{d}v_x}{\displaystyle\int_0^\infty \mathrm{e}^{-\frac12mv_x^2/k_BT}\,\mathrm{d}v_x}=\sqrt{\frac{2k_BT}{\pi m}}</span> 关于平均速率. <span class="tex-math">x</span> 方向正负两半分子的平均速率显然是相等的，设等于 <span class="tex-math">v_{half}</span>. 若总分子数是 <span class="tex-math">N</span>，根据平均值的定义，总平均速率 <span class="tex-math tex-display">\bar v=\frac{\Sigma v_i}{N}=\frac{\frac N2v_{half}+\frac N2v_{half}}{N}=v_{half}</span> 所以一半分子的平均速率和总平均速率相等，为 <span class="tex-math">\sqrt{\dfrac{8k_BT}{\pi m}}</span>.</p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>（10 分） 绝热容器内原存有一定量的橄榄油，其质量为 <span class="tex-math">M</span>，比热为 <span class="tex-math">c</span>，体积为 <span class="tex-math">V</span>，温度为 <span class="tex-math">T_i</span>. 现通过容器顶部小孔喷入总质量、比热、总体积、温度都相同的橄榄油滴，假设这些小油滴的半径均为 <span class="tex-math">r</span>，表面张力系数 <span class="tex-math">\sigma</span> 为常数. 油滴溶入原先的液面时，释放的能量全部转换为热量，使油温升高至 <span class="tex-math">T_f</span>. 推导 <span class="tex-math">T_f</span> 的表达式，并做出合理估值.</p>
<p><strong>【解答】</strong> 热容量 <span class="tex-math">C=Mc</span>.</p>
<p>油滴半径 <span class="tex-math">r</span>，体积为 <span class="tex-math">\frac43\pi r^3</span>，喷入的 <span class="tex-math">N</span> 个油滴总体积为 <span class="tex-math">V=\frac43\pi r^3N</span>，<span class="tex-math">N</span> 个油滴表面积 <span class="tex-math">4\pi r^2N</span>.</p>
<p>汇入平液面后，表面积减小，释放的能量 <span class="tex-math tex-display">\Delta U=4\pi r^2N\sigma=\frac{3\sigma V}{r}</span> 产生热量 <span class="tex-math tex-display">Q=\Delta U=\frac{3\sigma V}{r}=2Mc\Delta T</span> 温度变化为 <span class="tex-math tex-display">\Delta T=\frac{3\sigma V}{r}\frac{1}{2Mc}=T_f-T</span> 得到 <span class="tex-math tex-display">T_f=T+\frac{3\sigma V}{2Mcr}</span> 由 <span class="tex-math tex-display">\Delta T=\frac{3\sigma V}{r}\frac{1}{2Mc}=\frac{3\sigma}{2\rho cr}</span> 油的密度 <span class="tex-math">\rho\sim10^3\,\mathrm{kg/m^3}</span>，比热 <span class="tex-math">c\sim10^3\,\mathrm{J/(kg\cdot K)}</span>，<span class="tex-math">\sigma\sim10^{-1}\,\mathrm{J/m^2}</span>，如果 <span class="tex-math">r</span> 取 <span class="tex-math">10^{-6}\,\mathrm{m}</span> 的话，升温零点几 K.</p>
</dd>
<dt><span>九、</span></dt>
<dd>
<p>（12 分） 如图所示，两个等体积的腔室由绝热壁隔开，内含同种理想气体，但处于不同温度 <span class="tex-math">T_1</span> 和 <span class="tex-math">T_2</span>（可假设 <span class="tex-math">T_1&lt;T_2</span>）. 最初这两个腔室由一根可忽略体积的细弯管连接，其直径远大于两侧气体的平均自由程，并建立了平衡（同时保持 <span class="tex-math">T_1</span> 和 <span class="tex-math">T_2</span>）. 然后将弯管移除，密封腔室，但在中间的绝热壁上打开一个小孔，其直径 <span class="tex-math">d</span> 小于任一腔室气体的平均自由程. 如果两个室中气体的总质量为 <span class="tex-math">M</span>，证明在建立新的平衡之前，通过小孔从一室转移到另一室的质量 <span class="tex-math tex-display">\Delta M=\frac{\sqrt{T_1T_2}}{T_1+T_2}\,\frac{\sqrt{T_2}-\sqrt{T_1}}{\sqrt{T_2}+\sqrt{T_1}}M.</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/thermal-physics/2022-spring-final-a-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 设气体总摩尔数 <span class="tex-math">\nu</span>，初始时左、右腔室气体分别为 <span class="tex-math">\nu_1</span> 和 <span class="tex-math">\nu_2</span>，最终平衡时则为 <span class="tex-math">\nu_1'</span> 和 <span class="tex-math">\nu_2'</span>，且 <span class="tex-math tex-display">\nu_1+\nu_2=\nu_1'+\nu_2' \tag{1}</span> 开始时左、右腔室内气体分别达到热力学平衡，并通过弯管达到压强平衡，即 <span class="tex-math">P_1=P_2</span>，由于 <span class="tex-math">V_1=V_2</span>，由理想气体状态方程 <span class="tex-math">PV=\nu RT</span>，知 <span class="tex-math tex-display">\nu_1T_1=\nu_2T_2 \tag{2}</span> 联立 (1)、(2) 式可得 <span class="tex-math tex-display">\nu_1=\frac{T_2}{T_1+T_2}\nu,\quad \nu_2=\frac{T_1}{T_1+T_2}\nu</span> 因 <span class="tex-math">d</span> 在宏观上足够小，最终左、右腔室将分别处于平衡态，但系统整体不平衡. 当孔径 <span class="tex-math">d</span> 小于任一腔室气体的平均自由程时，运动到小孔内的分子和其他分子不发生碰撞，直接以泄流方式通过小孔. 隔板两侧气体在 <span class="tex-math">\mathrm{d}t</span> 时间内泄流分子数分别为 <span class="tex-math">\Delta N_1=\dfrac{n_1\bar v_1}{4}\dfrac{\pi d^2}{4}\,\mathrm{d}t</span>（由左向右），和 <span class="tex-math">\Delta N_2=\dfrac{n_2\bar v_2}{4}\dfrac{\pi d^2}{4}\,\mathrm{d}t</span>（由右向左）.</p>
<p>由两侧分子数密度（或压强）恒定，此时有 <span class="tex-math tex-display">\Delta N_1=\Delta N_2</span> 由 <span class="tex-math">\Delta N_1=\Delta N_2</span> 可知 <span class="tex-math tex-display">\frac{n_1}{n_2}=\frac{\bar v_2}{\bar v_1}</span> 由分子平均运行速率 <span class="tex-math">\bar v=\sqrt{\dfrac{8k_BT}{\pi m}}</span>，有 <span class="tex-math tex-display">\frac{n_1}{n_2}=\sqrt{\frac{T_2}{T_1}}</span> <span class="tex-math tex-display">\nu_1'\sqrt{T_1}=\nu_2'\sqrt{T_2} \tag{3}</span> 联立 (1)、(3) 式解得 <span class="tex-math tex-display">\nu_1'=\frac{\sqrt{T_2}}{\sqrt{T_1}+\sqrt{T_2}}\nu,\quad \nu_2'=\frac{\sqrt{T_1}}{\sqrt{T_1}+\sqrt{T_2}}\nu</span> 则从初态和末态平衡过程中，在不同腔室间转移的气体分子数为 <span class="tex-math tex-display">|\nu_1'-\nu_1|=|\nu_2'-\nu_2|=\frac{\sqrt{T_1T_2}}{T_1+T_2}\,\frac{\sqrt{T_2}-\sqrt{T_1}}{\sqrt{T_2}+\sqrt{T_1}}\nu</span> 乘以分子质量即得所需证明结果.</p>
</dd>
</dl>
</div>
