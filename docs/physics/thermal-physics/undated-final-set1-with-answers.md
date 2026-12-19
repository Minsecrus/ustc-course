---
title: "热学期末试卷（第一套）及参考解答"
---

# 热学期末试卷（第一套）及参考解答

<div class="exam-links">

[试题](/physics/thermal-physics/undated-final-set1) / [答案](/physics/thermal-physics/undated-final-set1-answers) / **试题+答案** · [下载 PDF（94 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermal-physics/pdf/undated-final-set1-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermal-physics/latex/undated-final-set1/undated-final-set1.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>（一）</span></dt>
<dd>
<p>将质量 <span class="tex-math">1.00\,\mathrm{kg}</span>、压强为 1 个大气压、温度为 <span class="tex-math">100\,{}^\circ\mathrm{C}</span> 的水蒸汽准静态地冷凝成水，再降温到 <span class="tex-math">20\,{}^\circ\mathrm{C}</span> 时，其熵变是多少？认为水的热容与温度无关，在 1 个大气压下水的热容为 <span class="tex-math">4.18\,\mathrm{kJ/kg}</span><span class="exam-errata">（勘误：比热容单位漏写 <span class="tex-math">\mathrm{K^{-1}}</span>，应为 <span class="tex-math">\mathrm{kJ/(kg\cdot K)}</span>）</span>。汽化热为 <span class="tex-math">2250\,\mathrm{kJ/kg}</span>。（10 分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{gather*}
\Delta S=\Delta S_1+\Delta S_2\\
\Delta S_1=\frac{ml_v}{T_1}=-\frac{1.00\times2.25\times10^6}{373}=-6.0\times10^3\,\mathrm{J\cdot K^{-1}}\\
\Delta S_2=\int_{T_1}^{T_2}\frac{mc_p}{T}\mathrm{d}T=mc_p\ln\frac{T_1}{T_2}=1.0\times4.18\times10^3\ln\frac{293}{373}=-1.0\times10^3\,\mathrm{J\cdot K^{-1}}
\end{gather*}</span> <span class="exam-errata">（勘误：第三行 <span class="tex-math">\ln\frac{T_1}{T_2}</span> 应为 <span class="tex-math">\ln\frac{T_2}{T_1}</span>）</span> 所以 <span class="tex-math tex-display">\begin{equation*}
\Delta S=-7.0\times10^3\,\mathrm{J\cdot K}
\end{equation*}</span> <span class="exam-errata">（勘误：单位应为 <span class="tex-math">\mathrm{J\cdot K^{-1}}</span>）</span></p>
</dd>
<dt><span>（二）</span></dt>
<dd>
<p>在水槽中插入内径相同的毛细管 A、B、C 如图所示，A 管中液柱高度为 <span class="tex-math">h_0</span>。B、C 管中充满液体，试问：(1) B 管中液面是向外凸的还是向液体内部凹的，若该液面距水槽面距离为 <span class="tex-math">h</span>，则液面曲率半径是多少？(2) C 管液面与水槽面相距 <span class="tex-math">h''</span>（在水槽面下方），这时恰好有水从管口滴出，试问 <span class="tex-math">h''</span> 是多大？设：毛细管均能完全润湿水，水的密度为 <span class="tex-math">\rho</span>、表面张力系数为 <span class="tex-math">\sigma</span>。（10 分）</p>
<p><span style="color: red">（原卷此处未附图）</span></p>
</dd>
<dt><span>（三）</span></dt>
<dd>
<p>在蒸气压缩式制冷机中，从冷凝器流出的液体经节流后温度降低，同时会使部分液体蒸发，既然温度降低，液体应更冷，怎么会气化呢？说明理由。（10 分）</p>
<p><strong>【解答】</strong> 因为节流过程是等焓过程，即 <span class="tex-math">U_1+p_1V_1=U_2+p_2V_2</span>，其中下标“1”表示初态，下标“2”表示末态。已经知道液体经过节流以后温度降低，因而内能减小。而节流膨胀以后压强显著减小，要维持焓的不变只能显著地增加体积，部份液体的气化能显著增加体积，以维持焓的不变。</p>
</dd>
<dt><span>（四）</span></dt>
<dd>
<p>固态物质的物态方程为 <span class="tex-math">V=V_0-Ap+BT</span>，内能 <span class="tex-math">U=CT-BpT+\left(\dfrac12\right)Ap^2</span>，其中 <span class="tex-math">A</span>, <span class="tex-math">B</span>, <span class="tex-math">C</span> 及 <span class="tex-math">V_0</span> 均为常数。试求其定体热容 <span class="tex-math">C_V</span> 及定压热容 <span class="tex-math">C_p</span>。（16 分）</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{equation*}
C_V=\left[\frac{\partial U}{\partial T}\right]_V=\left[\frac{\partial(CT-BpT+Ap^2/2)}{\partial T}\right]_V \tag{1}
\end{equation*}</span> 因为 <span class="tex-math tex-display">\begin{equation*}
p=-\frac{V-V_0-BT}{A} \tag{2}
\end{equation*}</span> 将 (2) 代入 (1)，可以得到 <span class="tex-math tex-display">\begin{gather*}
C_V=C-\frac{B^2}{A}T \qquad\text{(3)}\\
C_p=\left[\frac{\partial H}{\partial T}\right]_p \qquad\text{(4)}\\
H=U+pV \qquad\text{(5)}
\end{gather*}</span> 将 <span class="tex-math">U</span> 的表达式和 (2) 式代入 (4)、(5) 式，可以得到 <span class="tex-math">C_p=C</span>。</p>
</dd>
<dt><span>（五）</span></dt>
<dd>
<p>试在 <span class="tex-math">T</span>-<span class="tex-math">V</span> 图、<span class="tex-math">T</span>-<span class="tex-math">U</span> 图、<span class="tex-math">U</span>-<span class="tex-math">V</span> 图、<span class="tex-math">H</span>-<span class="tex-math">p</span> 图上定性地画出理想气体的可逆卡诺热机循环图线。（16 分）</p>
</dd>
<dt><span>（六）</span></dt>
<dd>
<p>试判断下列说法是否正确，并说明理由：</p>
<p>(a) <span class="tex-math">\displaystyle\Delta Q=\int_{Q_1}^{Q_2}\mathrm{d}Q=Q_2-Q_1</span></p>
<p>(b) 为了计算从初态出发经绝热不可逆过程到达终态的熵变，可设计一个联接相同初末态的某一绝热可逆过程进行计算。（10 分）</p>
<p><strong>【解答】</strong> (a) 不能如此求热量，因为热量不是状态函数，它是过程的改变量。<span class="tex-math">\mathrm{d}Q</span> 仅表示吸、放的微小热量，它不是全微分。既然 <span class="tex-math">Q</span> 不是状态的函数，则 <span class="tex-math">Q</span> 不能写在积分号的上、下限上。或者说不能对 <span class="tex-math">\mathrm{d}Q</span> 积分。</p>
<p>(b) 为了计算从初态出发经绝热不可逆过程达到终态的熵变，设计不出一个联接初末态的某一绝热可逆过程。可以设计出一个可逆过程，但是它肯定不是绝热过程。也可以设计出一个绝热过程，但是它肯定不是可逆过程。因为熵是态函数，从初态出发经绝热不可逆过程达到的终态的熵必然大于初态的熵。从初态出发经绝热可逆过程达到的终态的熵必然与初态的熵相等。所以肯定设计不出一个联接初末态的一个绝热的可逆过程。</p>
</dd>
<dt><span>（七）</span></dt>
<dd>
<p>1 mol 双原子理想气体（<span class="tex-math">C_{V,m}=5R/2</span>）经历了 a—b—c—d<span class="exam-errata">（勘误：应为循环 a—b—c—a）</span>的准静态过程，其中 a—b 为绝热过程，b—c 为等容过程，其体积为 <span class="tex-math">2V_0</span>。c—a 为多方指数为 2 的多方过程。已知 a 点的压强、体积分别为 <span class="tex-math">p_0</span> 和 <span class="tex-math">V_0</span>，试问：(1) b 点与 c 点的温度分别是多少（以 <span class="tex-math">p_0</span>、<span class="tex-math">V_0</span>、<span class="tex-math">R</span> 表示），并判断那点温度高。(2) 在 <span class="tex-math">p</span>-<span class="tex-math">V</span> 图上画出这一循环，并判断这是热机还是制冷机。(3) c—a 是吸热还是放热？吸（放）热量是多少？(4) 求出热机效率（或制冷机的制冷系数）。（16 分）</p>
</dd>
<dt><span>（八）</span></dt>
<dd>
<p>在一绝热汽缸内密封有处于三相点的水汽、水与冰，且冰很少，其状态在 <span class="tex-math">p</span>-<span class="tex-math">V</span> 图上如 A 点所示（其压强为 <span class="tex-math">p</span>，总体积为 <span class="tex-math">V</span>），现对系统进行压缩，已知在 B 点冰消失，从 C 点开始只存在一相，最后压缩到 D 点，试在 <span class="tex-math">p</span>-<span class="tex-math">V</span> 图及 <span class="tex-math">p</span>-<span class="tex-math">T</span> 图上分别表示全过程（即标出 B、C、D 点，画出变化曲线），并说明理由。（12 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/thermal-physics/undated-final-set1-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> （原卷解答仅给出下列两图）</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/physics/thermal-physics/undated-final-set1-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/physics/thermal-physics/undated-final-set1-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></p>
</div>
</dd>
</dl>
</div>
