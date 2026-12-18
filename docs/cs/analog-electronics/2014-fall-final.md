---
title: "2014 年秋季学期线性电子线路期末试卷（A 卷）"
---

# 2014 年秋季学期线性电子线路期末试卷（A 卷）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/2014-fall-final.pdf) · [⬇️ 下载 PDF（96 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/2014-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/2014-fall-final/2014-fall-final.tex) · [🗂️ 原合集（第 1-2 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/linear-electronics-collection-2014-2016.pdf)

</div>

## 一、填空题（每空 1 分，共 14 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已知某线性电路的系统函数为 <span class="tex-math">A(s) = \dfrac{10s}{(s+10)(s+500)}</span>，则该电路的中频增益为<span class="blank"></span>，其 <span class="tex-math">3\,\mathrm{dB}</span> 下截止频率为<span class="blank"></span><span class="tex-math">\mathrm{rad/s}</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>用砷原子（元素周期表中第 V 族元素）对硅材料掺杂，可形成<span class="blank"></span>型半导体，该材料中多数载流子为<span class="blank"></span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>某放大电路选用的晶体管参数为 <span class="tex-math">\beta_0 = 50</span>，<span class="tex-math">C_c = 0.2\,\mathrm{pF}</span>，<span class="tex-math">f_T = 200\,\mathrm{MHz}</span>，在室温下测得该管的发射极静态电流 <span class="tex-math">I_{EQ} = 2\,\mathrm{mA}</span>，则 <span class="tex-math">f_\beta =</span><span class="blank"></span><span class="tex-math">\mathrm{MHz}</span>，电容 <span class="tex-math">C_\pi =</span><span class="blank"></span><span class="tex-math">\mathrm{pF}</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>N 沟道耗尽型 MOSFET 的参数为 <span class="tex-math">V_{PG} = 2\,\mathrm{V}</span>，<span class="tex-math">K_n = 1.5\,\mathrm{mA/V^2}</span>，若测得当 <span class="tex-math">V_{GS} = 0</span> 时 <span class="tex-math">V_{DS} = 3.6\,\mathrm{V}</span>，则该晶体管偏置在<span class="blank"></span>区，此时漏极电流 <span class="tex-math">I_D =</span><span class="blank"></span><span class="tex-math">\mathrm{mA}</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>具有 <span class="tex-math">20\,\mathrm{dB}</span> 共模抑制比的某射级耦合差分放大器，已知 <span class="tex-math">A_d = -200</span>，输入 <span class="tex-math">V_1 = 20\,\mathrm{mV}</span>，<span class="tex-math">V_2 = 10\,\mathrm{mV}</span>，则等效共模输入电压为<span class="blank"></span><span class="tex-math">\mathrm{mV}</span>，反相端输出电压 <span class="tex-math">V_o =</span><span class="blank"></span><span class="tex-math">\mathrm{mV}</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>由电流串联负反馈放大器驱动一纯阻负载 <span class="tex-math">R_L = 2\,\mathrm{K}\Omega</span>，已知其闭环电压增益 <span class="tex-math">A_{Vf} = 120</span>，若放大器开环增益 <span class="tex-math">A_g = 2000\,\mathrm{mS}</span>，则反馈函数 <span class="tex-math">F_r =</span><span class="blank"></span><span class="tex-math">\Omega</span>，反馈深度为<span class="blank"></span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>某反相运放基本电路的电压增益为 <span class="tex-math">-50</span>，所用运放的输入失调电压为 <span class="tex-math">2.5\,\mathrm{mV}</span>，其他参数均为理想值，若使输出电压为零，则输入信号应为<span class="blank"></span><span class="tex-math">\mathrm{mV}</span>，而当输入 <span class="tex-math">20\,\mathrm{mV}</span> 电压信号时，输出电压为<span class="blank"></span><span class="tex-math">\mathrm{mV}</span>。</p>
</dd>
</dl>
</div>

## 二、计算题（86 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）图 1 所示电路用来为汽车收音机提供 <span class="tex-math">V_Z = 9\,\mathrm{V}</span> 的稳定电压，已知汽车电池的电压 <span class="tex-math">V_{DD}</span> 在 <span class="tex-math">11\sim 13.6\,\mathrm{V}</span> 之间波动，收音机中的电流可变范围为 <span class="tex-math">0\sim 100\,\mathrm{mA}</span>，且稳压二极管 <span class="tex-math">\mathrm{D_Z}</span> 允许的最大额定电流与最小额定电流之间满足 <span class="tex-math">I_{Z\max} = 0.1 I_{Z\min}</span>。试分别计算 <span class="tex-math">\mathrm{D_Z}</span> 上和限流电阻 R 上允许消耗的最大功率。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p><span>图 1</span></p>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（12 分）观察图 2 所示电路，已知晶体管 T 的参数 <span class="tex-math">\beta = 100</span>，发射结导通电压 <span class="tex-math">V_{BEON} = 0.7\,\mathrm{V}</span>，饱和压降 <span class="tex-math">V_{CES} = 0.3\,\mathrm{V}</span>，<span class="tex-math">r_b = 0</span>，<span class="tex-math">r_c' = \infty</span>，其它参数如图所示。测得电路中的静态电流 <span class="tex-math">I_{CQ} = 0.25\,\mathrm{mA}</span>，<span class="tex-math">V_{CEQ} = 3\,\mathrm{V}</span>。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>试判断晶体管工作状态，并计算电阻 <span class="tex-math">R_C</span> 和 <span class="tex-math">R_E</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>画出中频交流等效电路，分析该电路的中频电压增益 <span class="tex-math">A_V</span>。</p>
</dd>
</dl>
<div class="center">
<p><span>图 2</span></p>
</div>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（14 分）图 3 所示电路中，<span class="tex-math">\mathrm{A_1}</span> 和 <span class="tex-math">\mathrm{A_2}</span> 均为理想运算放大器。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>请推导该电路输出电压 <span class="tex-math">V_o</span> 与输入电压 <span class="tex-math">V_1</span> 和 <span class="tex-math">V_2</span> 之间的关系；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>试分析该电路的共模抑制比，并指出使共模抑制比无穷大的条件。</p>
</dd>
</dl>
<div class="center">
<p><span>图 3</span></p>
</div>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（16 分）图 4 为恒流源偏置的场效应管放大电路，已知 <span class="tex-math">I_{DQ} = 1\,\mathrm{mA}</span>，<span class="tex-math">R_G = 500\,\mathrm{K}\Omega</span>，绝缘栅型场效应管 T 的参数为 <span class="tex-math">V_T = 2\,\mathrm{V}</span>，<span class="tex-math">I_{D0} = 1\,\mathrm{mA}</span>，<span class="tex-math">r_{ds} = 100\,\mathrm{K}\Omega</span>。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>请计算静态工作点 <span class="tex-math">I_{DQ}</span> 和 <span class="tex-math">V_{DSQ}</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>试求输出阻抗 <span class="tex-math">R_o</span>；</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>若要求产生的中频电压增益为负载开路时的一半，计算所需的负载阻值。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<p><span>图 4</span></p>
</div>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（16 分）室温下，由电流源偏置的差动放大电路如图 5 所示，已知晶体管 <span class="tex-math">\mathrm{T_1}</span> 与 <span class="tex-math">\mathrm{T_2}</span> 参数完全相同：<span class="tex-math">\beta = 60</span>，<span class="tex-math">r_b = 100\,\Omega</span>，<span class="tex-math">r_c' = \infty</span>。电流源交流内阻为 <span class="tex-math">r_o</span>，<span class="tex-math">R = 1\,\mathrm{K}\Omega</span>，<span class="tex-math">R_C = 5\,\mathrm{K}\Omega</span>。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>若该电流源的交流内阻 <span class="tex-math">r_o = 20\,\mathrm{K}\Omega</span>，请分别计算该电路的差模增益和共模增益；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>若为理想电流源（<span class="tex-math">r_o = \infty</span>），试求当 <span class="tex-math">V_1 = 15\,\mathrm{mV}</span>，<span class="tex-math">V_2 = -5\,\mathrm{mV}</span> 时电路的输出电压 <span class="tex-math">V_o</span>。</p>
</dd>
</dl>
<div class="center">
<p><span>图 5</span></p>
</div>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（18 分）某放大器 A 的开环增益函数 <span class="tex-math">A(s) = \dfrac{10^{23}}{(s+10^5)(s+10^6)(s+10^7)}</span>，由其构成的深度负反馈电路如图 6 所示。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>请画出反馈网络，并判断该电路的反馈类型；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>若 <span class="tex-math">R_2 = 100\,\Omega</span>，试求该电路的闭环中频电压增益 <span class="tex-math">A_{Vf}</span>；</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>若 <span class="tex-math">R_2</span> 阻值可调，求使该电路稳定工作的最小 <span class="tex-math">R_2</span>。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
<p><span>图 6</span></p>
</div>
</dd>
</dl>
</div>
