---
title: "2022 年春季学期热学（A）期末试卷参考解答"
---

# 2022 年春季学期热学（A）期末试卷参考解答

<div class="exam-links">

[试题](/physics/thermal-physics/2022-spring-final-a) / **答案** / [试题+答案](/physics/thermal-physics/2022-spring-final-a-with-answers) · [下载 PDF（108 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermal-physics/pdf/2022-spring-final-a-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermal-physics/latex/2022-spring-final-a/2022-spring-final-a.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（10 分）</p>
<p><span class="tex-math">10^{-2}\,\mathrm{eV}</span>，<span class="tex-math">1\,\mathrm{eV}-10^{-1}\,\mathrm{eV}</span>，<span class="tex-math">10^{1}\,\mathrm{pN}</span>，<span class="tex-math">10^{-12}\,\mathrm{pN}</span>，<span class="tex-math">10^{-2}\,\mathrm{N/m}</span>，<span class="tex-math">10^{1}\,\mathrm{kJ/mol}</span>，<span class="tex-math">10^{2}\,\mathrm{kJ/mol}</span>，十，十.</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（14 分）</p>
<p>两部分按理想气体处理，则摩尔数分别是 <span class="tex-math tex-display">\gamma_A=\frac{p_AV_A}{RT_A},\quad \gamma_B=\frac{p_BV_B}{RT_B}.</span> <span class="exam-note">（注：原解答以 <span class="tex-math">\gamma</span> 表示摩尔数.）</span></p>
<p>容器、细管都视为刚性绝热的，则平衡前后总内能不变，即 <span class="tex-math tex-display">\Delta U=\gamma_Ac_V(T-T_A)+\gamma_Bc_V(T-T_B)</span> 将两摩尔数代入后可解得 <span class="tex-math tex-display">T=\frac{p_AV_A+p_BV_B}{\dfrac{p_AV_A}{T_A}+\dfrac{p_BV_B}{T_B}}</span> 再根据混合气体平衡态的理想气体方程 <span class="tex-math tex-display">p(V_A+V_B)=(\gamma_A+\gamma_B)RT</span> 求得 <span class="tex-math tex-display">p=\frac{p_AV_A+p_BV_B}{V_A+V_B}</span> 代入数值后的计算结果是 <span class="tex-math">p=246\,\mathrm{mmHg}</span> 和 <span class="tex-math">T=317\,\mathrm{K}</span> 即 <span class="tex-math">44\,{}^\circ\mathrm{C}</span>.</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（10 分）</p>
<p>由系统内能 <span class="tex-math">U=AP^2V</span>，微分可得 <span class="tex-math">U=AP^2\,\mathrm{d}V+2APV\,\mathrm{d}P</span><span class="exam-errata">（勘误：左边应为 <span class="tex-math">\mathrm{d}U</span>）</span>.</p>
<p>对于绝热过程，由热一律有 <span class="tex-math tex-display">\mathrm{d}Q=\mathrm{d}U+P\,\mathrm{d}V=P(1+AP)\,\mathrm{d}V+2APV\,\mathrm{d}P=0.</span> 变换后 <span class="tex-math tex-display">\frac{\mathrm{d}P}{AP+1}=-\frac{\mathrm{d}V}{2AV}</span> 积分可知 <span class="tex-math tex-display">\left(P+\frac1A\right)V^{1/2}=\text{const}.</span> 对于等温过程，其过程曲线在 <span class="tex-math">P-V</span> 图上的斜率 <span class="tex-math tex-display">\left(\frac{\mathrm{d}P}{\mathrm{d}V}\right)_{\text{isothermal}}=\left(\frac{\partial P}{\partial V}\right)_T=-\frac{1}{\kappa_TV}</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（12 分）</p>
<p>这里混合气体的比热比不同，无法利用准静态绝热过程方程.</p>
<p>现立足于整个系统在该过程中的总熵变为零，<span class="tex-math">\Delta S=0</span>.</p>
<p>其中两部分气体的熵变各是 <span class="tex-math tex-display">\Delta S_{He}=\gamma_{He}c_{vHe}\ln\frac{T_f}{T_0}+\gamma_{He}R\ln\frac{V_f}{V_0}</span> 和 <span class="tex-math tex-display">\Delta S_N=\gamma_Nc_{vN}\ln\frac{T_f}{T_0}+\gamma_NR\ln\frac{V_f}{V_0}</span> 总熵变为零可改为 <span class="tex-math tex-display">\frac32\ln\frac{T_f}{T_0}+\ln\frac{V_f}{V_0}+2\times\frac52\ln\frac{T_f}{T_0}+2\ln\frac{V_f}{V_0}=0</span> 即 <span class="tex-math tex-display">\left(\frac{T_f}{T_0}\right)^{\frac{13}{2}}\left(\frac{V_f}{V_0}\right)^3=1</span> 解得 <span class="tex-math">T=413\,\mathrm{K}</span>.</p>
<p>两部分熵变 <span class="tex-math">\Delta S_{He}=-0.021R</span>，<span class="tex-math">\Delta S_N=0.021R</span>.</p>
<p>其中氦气部分的熵值减小. 这是因为氮气分子的自由度更大，热运动速度（动能）的分布更宽，在升温相同的情况下其熵增会更大. 本例情况下，由于总熵变为零，只能是氮气熵增氦气熵减.</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（12 分）</p>
<p>这是房间供、漏热相等的恒流问题.</p>
<p>(1) 供热方面：制冷系数 <span class="tex-math tex-display">\varepsilon=\frac{T}{T_i-T}</span> 单位时间供热量是 <span class="tex-math tex-display">(1+\varepsilon)P=\frac{T_i}{T_i-T}P</span> 单位时间漏热量是 <span class="tex-math">\alpha(T_i-T)</span>，正常采暖要求供热不小于漏热，即 <span class="tex-math tex-display">\frac{T_i}{T_i-T}P\ge\alpha(T_i-T)</span> 解得 <span class="tex-math tex-display">T\ge T_i-\sqrt{\frac{P}{\alpha}T_i}</span> (2) 傅里叶公式 <span class="tex-math tex-display">\mathrm{d}Q=-\kappa\frac{\mathrm{d}T}{\mathrm{d}z}\Delta S\,\mathrm{d}t</span> 所以单位时间漏热量 <span class="tex-math tex-display">\alpha(T_i-T)=\kappa\frac{T_i-T}{d}\Delta S</span> 即 <span class="tex-math tex-display">\alpha=\kappa\frac{\Delta S}{d}</span> 其中 <span class="tex-math">\Delta S</span> 是房间表面积，<span class="tex-math">d</span> 是墙壁厚度，<span class="tex-math">\kappa</span> 是墙壁热导率.</p>
<p>(3) 热导率公式 <span class="tex-math tex-display">\kappa=\frac13c_vv_s\bar\lambda</span> 水泥墙壁是典型的绝缘体，依靠声子传热. 常温常压下近似地比热约 <span class="tex-math">3R</span>（杜隆–帕蒂律）、声速 <span class="tex-math">10^2\,\mathrm{m/s}</span> 和声子自由程 <span class="tex-math">10\times10^1\,\mathrm{nm}</span>. 其中要把 <span class="tex-math">c_{mol}=3R</span> 转换成单位体积比热 <span class="tex-math">c_v</span> <span class="tex-math tex-display">c_v=\frac{c_{mol}}{10\times10^{-6}}\,\mathrm{J/(K\cdot m^3)}</span> 即 <span class="tex-math">\kappa\sim10^0\,\mathrm{J/(K\cdot m)}</span>.</p>
<p>(4) 10 平米的房间，墙壁总面积取约 50 平米，墙壁厚度取约 20 厘米. 得到 <span class="tex-math">\alpha</span> 的数量级是 <span class="tex-math">10^0\,\mathrm{W/K}</span><span class="exam-errata">（勘误：疑为 <span class="tex-math">10^2\,\mathrm{W/K}</span>，方与后文结果 245 K 相符）</span>. 功率 1.5 匹约等于 <span class="tex-math">1\,\mathrm{kW}</span>，由 (1) 式得到 <span class="tex-math tex-display">T\ge T_i-\sqrt{\frac{P}{\alpha}T_i}=245\,\mathrm{K}</span> 即 <span class="tex-math">-28\,{}^\circ\mathrm{C}</span>.</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（12 分）</p>
<p>不妨设 <span class="tex-math">T_1&lt;T_2</span>. 物体升温的熵变是 <span class="tex-math tex-display">\Delta S_1=\int_{T_1}^{T_2}\frac{\mathrm{d}Q}{T}=C_p\ln\frac{T_2}{T_1}</span> 吸热 <span class="tex-math tex-display">Q_1=C_p(T_2-T_1)</span> 热源的放热量相等不过是负值，熵变是 <span class="tex-math tex-display">\Delta S_2=-\frac{C_p(T_2-T_1)}{T_2}</span> 总熵变 <span class="tex-math tex-display">\Delta S=\Delta S_1+\Delta S_2=C_p\ln\frac{T_2}{T_1}-\frac{C_p(T_2-T_1)}{T_2}</span> 设 <span class="tex-math">x=\dfrac{T_2}{T_1}</span>，则总熵变可以写成 <span class="tex-math">\Delta S\propto\ln x-\left(1-\dfrac1x\right)</span>，第一、二项的斜率分别是 <span class="tex-math">\dfrac1x</span> 和 <span class="tex-math">\dfrac{1}{x^2}</span>. <span class="tex-math">T_1</span>、<span class="tex-math">T_2</span> 相等时 <span class="tex-math">x=1</span>，前后两项都等于零；<span class="tex-math">T_1&lt;T_2</span> 时，<span class="tex-math">x&gt;1</span>，两项都大于零，但第一项的斜率大于第二项，前者更大，所以差值 <span class="tex-math">\Delta S&gt;0</span>；<span class="tex-math">T_1&gt;T_2</span> 时，<span class="tex-math">x&lt;1</span>，两项都小于零，但第二项的斜率大于第一项，所以比第一项更小于零，即绝对值大于第一项，因此差值 <span class="tex-math">\Delta S&gt;0</span>. 即无论二温度高低，都是熵增过程.</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（8 分）</p>
<p>显然这个平均速度只有 <span class="tex-math">x</span> 方向的分量，另两个方向的被抵消了.</p>
<p><span class="tex-math">x</span> 方向速度分量的权重是 <span class="tex-math">\mathrm{e}^{-\frac12mv_x^2/k_BT}</span>，该平均值为 <span class="tex-math tex-display">\langle v_x\rangle_{half}=\frac{\displaystyle\int_0^\infty v_x\mathrm{e}^{-\frac12mv_x^2/k_BT}\,\mathrm{d}v_x}{\displaystyle\int_0^\infty \mathrm{e}^{-\frac12mv_x^2/k_BT}\,\mathrm{d}v_x}=\sqrt{\frac{2k_BT}{\pi m}}</span> 关于平均速率. <span class="tex-math">x</span> 方向正负两半分子的平均速率显然是相等的，设等于 <span class="tex-math">v_{half}</span>. 若总分子数是 <span class="tex-math">N</span>，根据平均值的定义，总平均速率 <span class="tex-math tex-display">\bar v=\frac{\Sigma v_i}{N}=\frac{\frac N2v_{half}+\frac N2v_{half}}{N}=v_{half}</span> 所以一半分子的平均速率和总平均速率相等，为 <span class="tex-math">\sqrt{\dfrac{8k_BT}{\pi m}}</span>.</p>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>（10 分）</p>
<p>热容量 <span class="tex-math">C=Mc</span>.</p>
<p>油滴半径 <span class="tex-math">r</span>，体积为 <span class="tex-math">\frac43\pi r^3</span>，喷入的 <span class="tex-math">N</span> 个油滴总体积为 <span class="tex-math">V=\frac43\pi r^3N</span>，<span class="tex-math">N</span> 个油滴表面积 <span class="tex-math">4\pi r^2N</span>.</p>
<p>汇入平液面后，表面积减小，释放的能量 <span class="tex-math tex-display">\Delta U=4\pi r^2N\sigma=\frac{3\sigma V}{r}</span> 产生热量 <span class="tex-math tex-display">Q=\Delta U=\frac{3\sigma V}{r}=2Mc\Delta T</span> 温度变化为 <span class="tex-math tex-display">\Delta T=\frac{3\sigma V}{r}\frac{1}{2Mc}=T_f-T</span> 得到 <span class="tex-math tex-display">T_f=T+\frac{3\sigma V}{2Mcr}</span> 由 <span class="tex-math tex-display">\Delta T=\frac{3\sigma V}{r}\frac{1}{2Mc}=\frac{3\sigma}{2\rho cr}</span> 油的密度 <span class="tex-math">\rho\sim10^3\,\mathrm{kg/m^3}</span>，比热 <span class="tex-math">c\sim10^3\,\mathrm{J/(kg\cdot K)}</span>，<span class="tex-math">\sigma\sim10^{-1}\,\mathrm{J/m^2}</span>，如果 <span class="tex-math">r</span> 取 <span class="tex-math">10^{-6}\,\mathrm{m}</span> 的话，升温零点几 K.</p>
</dd>
<dt><span>九、</span></dt>
<dd>
<p>（12 分）</p>
<p>设气体总摩尔数 <span class="tex-math">\nu</span>，初始时左、右腔室气体分别为 <span class="tex-math">\nu_1</span> 和 <span class="tex-math">\nu_2</span>，最终平衡时则为 <span class="tex-math">\nu_1'</span> 和 <span class="tex-math">\nu_2'</span>，且 <span class="tex-math tex-display">\nu_1+\nu_2=\nu_1'+\nu_2' \tag{1}</span> 开始时左、右腔室内气体分别达到热力学平衡，并通过弯管达到压强平衡，即 <span class="tex-math">P_1=P_2</span>，由于 <span class="tex-math">V_1=V_2</span>，由理想气体状态方程 <span class="tex-math">PV=\nu RT</span>，知 <span class="tex-math tex-display">\nu_1T_1=\nu_2T_2 \tag{2}</span> 联立 (1)、(2) 式可得 <span class="tex-math tex-display">\nu_1=\frac{T_2}{T_1+T_2}\nu,\quad \nu_2=\frac{T_1}{T_1+T_2}\nu</span> 因 <span class="tex-math">d</span> 在宏观上足够小，最终左、右腔室将分别处于平衡态，但系统整体不平衡. 当孔径 <span class="tex-math">d</span> 小于任一腔室气体的平均自由程时，运动到小孔内的分子和其他分子不发生碰撞，直接以泄流方式通过小孔. 隔板两侧气体在 <span class="tex-math">\mathrm{d}t</span> 时间内泄流分子数分别为 <span class="tex-math">\Delta N_1=\dfrac{n_1\bar v_1}{4}\dfrac{\pi d^2}{4}\,\mathrm{d}t</span>（由左向右），和 <span class="tex-math">\Delta N_2=\dfrac{n_2\bar v_2}{4}\dfrac{\pi d^2}{4}\,\mathrm{d}t</span>（由右向左）.</p>
<p>由两侧分子数密度（或压强）恒定，此时有 <span class="tex-math tex-display">\Delta N_1=\Delta N_2</span> 由 <span class="tex-math">\Delta N_1=\Delta N_2</span> 可知 <span class="tex-math tex-display">\frac{n_1}{n_2}=\frac{\bar v_2}{\bar v_1}</span> 由分子平均运行速率 <span class="tex-math">\bar v=\sqrt{\dfrac{8k_BT}{\pi m}}</span>，有 <span class="tex-math tex-display">\frac{n_1}{n_2}=\sqrt{\frac{T_2}{T_1}}</span> <span class="tex-math tex-display">\nu_1'\sqrt{T_1}=\nu_2'\sqrt{T_2} \tag{3}</span> 联立 (1)、(3) 式解得 <span class="tex-math tex-display">\nu_1'=\frac{\sqrt{T_2}}{\sqrt{T_1}+\sqrt{T_2}}\nu,\quad \nu_2'=\frac{\sqrt{T_1}}{\sqrt{T_1}+\sqrt{T_2}}\nu</span> 则从初态和末态平衡过程中，在不同腔室间转移的气体分子数为 <span class="tex-math tex-display">|\nu_1'-\nu_1|=|\nu_2'-\nu_2|=\frac{\sqrt{T_1T_2}}{T_1+T_2}\,\frac{\sqrt{T_2}-\sqrt{T_1}}{\sqrt{T_2}+\sqrt{T_1}}\nu</span> 乘以分子质量即得所需证明结果.</p>
</dd>
</dl>
</div>
