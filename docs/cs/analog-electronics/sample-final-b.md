---
title: "线性电子线路（B）期末样卷（A 卷）"
---

# 线性电子线路（B）期末样卷（A 卷）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/sample-final-b.pdf) · [⬇️ 下载 PDF（86 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/sample-final-b.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/sample-final-b/sample-final-b.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/sample-final-b.pdf)

</div>

## 一、填空题（每空 2 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>本征半导体受热激发成对产生<span class="blank"></span>和<span class="blank"></span>的过程称为本征激发，其产生的载流子数目与温度有关。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>由双极型晶体管构成的三种组态基本放大器中，<span class="blank"></span>放大器具有最低的输入阻抗，<span class="blank"></span>放大器又被称为射极跟随器。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>集成运算放大器 <span class="tex-math">\mu</span>A741 在其内部使用的级间耦合方式为<span class="blank"></span>，且输入级常采用电路参数相互补偿的原理来抑制<span class="blank"></span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>为了同时提高某放大器的输入阻抗和输出阻抗，应给该放大器引入的反馈类型为<span class="blank"></span>，此时该反馈函数的类型为<span class="blank"></span>传递函数。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>某恒流源电路由 N 沟道 JFET 构成，其参数为 <span class="tex-math">V_{P0} = 2\,\mathrm{V}</span>，<span class="tex-math">I_{DSS} = 8\,\mathrm{mA}</span>，当施加电压 <span class="tex-math">V_{GS} = -1\,\mathrm{V}</span> 时测得 <span class="tex-math">V_{DS} = 2.8\,\mathrm{V}</span>，则此时该管被偏置在<span class="blank"></span>区，消耗在该管上的功率为<span class="blank"></span>mW。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>一个 2N2222A 双极型晶体管工作于放大状态，已知该管的特征频率 <span class="tex-math">f_T = 260\,\mathrm{MHz}</span>，若测得该管基极电流 <span class="tex-math">I_B = 15\,\mu\mathrm{A}</span>，发射极电流 <span class="tex-math">I_E = 1.29\,\mathrm{mA}</span>，则该管的共发电流放大系数 <span class="tex-math">\beta =</span><span class="blank"></span>，其共发截止频率 <span class="tex-math">f_\beta</span> 约为<span class="blank"></span>MHz。</p>
</dd>
</dl>
</div>

## 二、计算题（共 76 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）两枚相同的二极管 <span class="tex-math">\mathrm{D}_1</span> 和 <span class="tex-math">\mathrm{D}_2</span> 构成图示电路。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>假设 <span class="tex-math">I_S</span> 已知，请写出 <span class="tex-math">V_X</span> 关于 <span class="tex-math">I_X</span> 的关系式；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>若使用恒压模型替代二极管，假设 <span class="tex-math">V_{Don}</span> 已知，请重新表达 <span class="tex-math">V_X</span> 与 <span class="tex-math">I_X</span> 的关系。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/sample-final-b-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10 分）某负反馈放大器的开环增益函数 <span class="tex-math tex-display">A(s) = \frac{10^{18}}{\left(s+10^{3}\right)\left(s+5\times 10^{4}\right)\left(s+10^{6}\right)},</span> 其反馈网络完全由电阻构成，试分析产生 <span class="tex-math">60^{\circ}</span> 相位裕量所需要的反馈系数 <span class="tex-math">F_0</span>，并计算该放大器的低频闭环增益。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（12 分）观察右图所示放大电路，已知晶体管 T 的共基电流增益 <span class="tex-math">\alpha = 0.99</span>，<span class="tex-math">V_{BEon} = 0.7\,\mathrm{V}</span>，<span class="tex-math">V_{CEsat} = 0.3\,\mathrm{V}</span>。电容 <span class="tex-math">C_1 = 10\,\mu\mathrm{F}</span>，其他参数已经在图中标出。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>请设计电阻 <span class="tex-math">R_E</span> 和 <span class="tex-math">R_C</span>，使得晶体管 T 的直流工作点满足 <span class="tex-math">I_{CQ} = 5\,\mathrm{mA}</span>，<span class="tex-math">V_{CEQ} = 5\,\mathrm{V}</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>忽略晶体管 T 的 <span class="tex-math">r_b</span> 和 <span class="tex-math">r_c'</span>，请在室温下计算该电路的中频输入阻抗。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/sample-final-b-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（12 分）某单端输出差分放大电路如图所示，其中晶体管 <span class="tex-math">\mathrm{T}_1</span> 和 <span class="tex-math">\mathrm{T}_2</span> 参数均相同：<span class="tex-math">\beta = 50</span>，<span class="tex-math">V_{BEON} = 0.7\,\mathrm{V}</span>，<span class="tex-math">V_{CEsat} = 0.3\,\mathrm{V}</span>。已知 <span class="tex-math">R_C = 5\,\mathrm{K}\Omega</span>，<span class="tex-math">R_E = 1\,\mathrm{K}\Omega</span>，<span class="tex-math">R_S = 4.7\,\mathrm{K}\Omega</span>。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>忽略各晶体管的 <span class="tex-math">r_b</span> 和 <span class="tex-math">r_c'</span>，请在室温下下计算该电路的差模电压增益；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>请给出该电路的共模电压增益和共模抑制比。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/sample-final-b-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（16 分）由理想运算放大器 A 构成的应用电路如下图所示，已知 <span class="tex-math">R_1 = 1\,\mathrm{K}\Omega</span>，<span class="tex-math">C_1 = 1\,\mu\mathrm{F}</span>，<span class="tex-math">R_2 = R_P = 200\,\Omega</span>，<span class="tex-math">C_2 = 0.1\,\mu\mathrm{F}</span>。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>请判断反馈类型及运放的工作状态；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>试计算电压传递函数 <span class="tex-math">A_V(s)</span>；</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>绘制 <span class="tex-math">A_V(s)</span> 的幅频波特图；</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>求中频电压增益和 3 dB 截止频率。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/sample-final-b-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（16 分）观察图示两级放大器，其中增强型 MOS 管 <span class="tex-math">\mathrm{T}_1</span> 和 <span class="tex-math">\mathrm{T}_2</span> 的参数完全一致：<span class="tex-math">K_n = 2\,\mathrm{mA/V^2}</span>，<span class="tex-math">V_T = 1\,\mathrm{V}</span>，<span class="tex-math">r_{ds}</span> 可忽略，且 <span class="tex-math">C_1</span>、<span class="tex-math">C_2</span> 和 <span class="tex-math">C_3</span> 为大电容。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求 <span class="tex-math">I_{DQ1}</span>、<span class="tex-math">I_{DQ2}</span>、<span class="tex-math">V_{DSQ1}</span> 和 <span class="tex-math">V_{DSQ2}</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>求 <span class="tex-math">g_{m1}</span> 和 <span class="tex-math">g_{m2}</span>；</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>求两级放大器的中频电压增益 <span class="tex-math">A_V = V_o/V_i</span>。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/sample-final-b-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>
