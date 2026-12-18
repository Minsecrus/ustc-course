---
title: "电子电路期末试卷（年份不详）"
---

# 电子电路期末试卷（年份不详）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/undated-final-elec.pdf) · [⬇️ 下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/undated-final-elec.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/undated-final-elec/undated-final-elec.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/undated-final-elec.pdf)

</div>

## 一、选择填空（每空 2 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>N 型半导体中，空穴浓度随温度上升而<span class="blank"></span>（迅速增加，迅速降低，基本不变），自由电子浓度随温度上升而<span class="blank"></span>（迅速增加，迅速降低，基本不变）。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>由双极型晶体管组成的共发、共集、共基三种基本放大电路，一般来说，输入电阻最小的是<span class="blank"></span>电路，不具备电流放大能力的是<span class="blank"></span>电路。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>集成运放输入级采用差分放大电路的原因是<span class="blank"></span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>P 沟道增强型 MOSFET 开启电压 <span class="tex-math">V_{\mathrm{T}} = -1\,\mathrm{V}</span>，若工作在饱和区，则 <span class="tex-math">V_{\mathrm{GS}}</span> 应在<span class="blank"></span>范围内，<span class="tex-math">V_{\mathrm{DS}}</span> 应在<span class="blank"></span>范围内。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>为了同时提高某放大器的输入阻抗和输出阻抗，应给该放大器引入的反馈类型为<span class="blank"></span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>两级放大器级联，已知每级放大器的 3 dB 下截止频率 <span class="tex-math">\omega_{L1} = \omega_{L2} = 100\,\mathrm{Hz}</span>，则整个放大器的 3 dB 下截止频率等于<span class="blank"></span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>集成放大电路中最常见的耦合方式是<span class="blank"></span>（电容耦合、直接耦合、变压器耦合）。</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span><strong>二、</strong></span></dt>
<dd>
<p>（10 分）电路如右图所示，</p>
<dl class="exam-list">
<dt><span>1）</span></dt>
<dd>
<p>求电流 <span class="tex-math">i_1</span>、<span class="tex-math">v_x</span>；</p>
</dd>
<dt><span>2）</span></dt>
<dd>
<p>求图中受控电流源提供的功率。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-elec-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span><strong>三、</strong></span></dt>
<dd>
<p>（12 分）晶体管放大器如下图所示，已知 <span class="tex-math">\beta = 100</span>，<span class="tex-math">V_{BE(\mathrm{on})} = 0.7\,\mathrm{V}</span>。</p>
<dl class="exam-list">
<dt><span>1）</span></dt>
<dd>
<p>若要求 <span class="tex-math">I_{CQ} = 0.25\,\mathrm{mA}</span>，<span class="tex-math">V_{CEQ} = 3\,\mathrm{V}</span>，则 <span class="tex-math">R_C</span> 和 <span class="tex-math">R_E</span> 分别应为多大？</p>
</dd>
<dt><span>2）</span></dt>
<dd>
<p>画出交流小信号等效电路（<span class="tex-math">C_1</span>、<span class="tex-math">C_2</span> 可视为交流短路），并求电源增益 <span class="tex-math">A_v = V_o/V_i</span>。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-elec-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
<dt><span><strong>四、</strong></span></dt>
<dd>
<p>（12 分）电路如图，已知 N 沟道增强型 MOS 管参数 <span class="tex-math">V_T = 1.2\,\mathrm{V}</span>，<span class="tex-math">K_n = 1\,\mathrm{mA/V^2}</span>。<span class="tex-math">C_1</span>、<span class="tex-math">C_2</span> 为耦合电容，求电路中频电压增益 <span class="tex-math">A_V = V_o/V_i</span>，及输入电阻和输出电阻。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-elec-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
</dd>
<dt><span><strong>五、</strong></span></dt>
<dd>
<p>（12 分）由差动放大器和运算放大器组成的反馈放大电路如图所示，开关 S 应置于 a 还是置于 b，才能使引入的反馈为负反馈？这个负反馈属于哪种组态？如果满足深度负反馈条件，计算整个电路的电压增益 <span class="tex-math">A_{vf} = V_o/V_i</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-elec-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
</dd>
<dt><span><strong>六、</strong></span></dt>
<dd>
<p>（12 分）找出下图所示电路中，输出电压与各输入电压的运算关系式。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-elec-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
</dd>
<dt><span><strong>七、</strong></span></dt>
<dd>
<p>（12 分）一个由运放构成的滤波器电路如图所示，</p>
<dl class="exam-list">
<dt><span>1）</span></dt>
<dd>
<p>试推导其电压传递函数 <span class="tex-math">A_v(s) = V_o(s)/V_i(s)</span>，并指出滤波器类型（低通、高通、带通还是带阻）。</p>
</dd>
<dt><span>2）</span></dt>
<dd>
<p>当 <span class="tex-math">C = 10\,\mu\mathrm{F}</span>，<span class="tex-math">R = 20\,\mathrm{k}\Omega</span>，<span class="tex-math">k = 1</span> 时，求电路中频增益及 3 dB 下截止频率 <span class="tex-math">f_L</span>。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-elec-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
</dd>
<dt><span><strong>八、</strong></span></dt>
<dd>
<p>（10 分）下图所示电路中，设运算放大器为理想运放，二极管 <span class="tex-math">\mathrm{D}_1</span>、<span class="tex-math">\mathrm{D}_2</span> 均为理想二极管。已知 <span class="tex-math">R_1 = 10\,\mathrm{k}\Omega</span>，<span class="tex-math">R_2 = 20\,\mathrm{k}\Omega</span>，<span class="tex-math">C = 2\,\mathrm{pF}</span>，运放的最大输出电压幅度为 <span class="tex-math">\pm 5\,\mathrm{V}</span>。</p>
<dl class="exam-list">
<dt><span>1）</span></dt>
<dd>
<p>求出电路的振荡周期；</p>
</dd>
<dt><span>2）</span></dt>
<dd>
<p>画出输出 <span class="tex-math">V_o</span> 和电容两端电压 <span class="tex-math">V_c</span> 的波形。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-elec-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>
