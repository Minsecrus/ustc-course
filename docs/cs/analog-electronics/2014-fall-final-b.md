---
title: "2014 年秋季学期线性电子线路（B）期末试卷（A 卷）"
---

# 2014 年秋季学期线性电子线路（B）期末试卷（A 卷）

<div class="exam-links">

阅读：**试题** / [答案](/cs/analog-electronics/2014-fall-final-b-answers) / [试题+答案](/cs/analog-electronics/2014-fall-final-b-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/2014-fall-final-b.pdf) · [⬇️ 下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/2014-fall-final-b.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/2014-fall-final-b/2014-fall-final-b.tex) · [🗂️ 原合集（第 3-8 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/linear-electronics-collection-2014-2016.pdf)

</div>

## 一、选择填空（每空 2 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>室温下，当温度升高时，P 型半导体中自由电子浓度将<span class="blank"></span>（增加，减少，基本不变）。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>工作在放大状态的 PNP 型晶体管，各电极电位关系为<span class="blank"></span>（<span class="tex-math">V_C &lt; V_B &lt; V_E</span>，<span class="tex-math">V_C &gt; V_B &gt; V_E</span>，<span class="tex-math">V_C &lt; V_E &lt; V_B</span>，<span class="tex-math">V_C &gt; V_E &gt; V_B</span>）。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>当某放大电路负载变化很大时，输出电压基本不变，说明该电路<span class="blank"></span>（电压增益很大，电压增益很小，输出电阻很大，输出电阻很小）。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>一个双极型晶体管构成的单极共射放大电路，若负载电阻 <span class="tex-math">R_L</span> 变大，则电压增益的大小 <span class="tex-math">|A_V|</span> 将<span class="blank"></span>（增加，减小，不变），带宽将<span class="blank"></span>（增加，减小，不变）。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>P 沟道增强型 MOSFET 开启电压为 <span class="tex-math">-1\,\mathrm{V}</span>，若工作在饱和区，则要求 <span class="tex-math">V_{GS}</span> 与 <span class="tex-math">V_{DS}</span> 电压范围各为<span class="blank"></span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>两级放大器级联，已知每级放大器 <span class="tex-math">3\,\mathrm{dB}</span> 下截止频率 <span class="tex-math">\omega_{L1} = \omega_{L2} = 100\,\mathrm{Hz}</span>，则整个放大器的 <span class="tex-math">3\,\mathrm{dB}</span> 下截止频率 <span class="tex-math">=</span><span class="blank"></span>。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>单端输出的差动放大器如图所示，当 <span class="tex-math">V_1</span> 加 <span class="tex-math">10\,\mathrm{mV}</span> 直流信号、<span class="tex-math">V_2</span> 接地时的输出为 <span class="tex-math">5\,\mathrm{V}</span>；当 <span class="tex-math">V_1</span> 接地、<span class="tex-math">V_2</span> 加 <span class="tex-math">15\,\mathrm{mV}</span> 直流信号时输出为 <span class="tex-math">-7\,\mathrm{V}</span>，则差动放大器差模电压增益 <span class="tex-math">=</span><span class="blank"></span>，共模抑制比 <span class="tex-math">=</span><span class="blank"></span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>集成运算放大器第一级一般采用差分放大电路是因为<span class="blank"></span>。</p>
</dd>
</dl>
</div>

## 二、（12 分）

<div class="exam-body" v-pre>
<p>观察图示电路，已知晶体管 T 的参数 <span class="tex-math">\beta = 100</span>，发射结导通电压 <span class="tex-math">V_{BE(\mathrm{on})} = 0.7\,\mathrm{V}</span>，饱和压降 <span class="tex-math">V_{CES} = 0.3\,\mathrm{V}</span>，<span class="tex-math">r_b = 0\,\Omega</span>，<span class="tex-math">r_c' = \infty</span>，其它参数如图所示。测得电路中的静态电流 <span class="tex-math">I_{CQ} = 0.25\,\mathrm{mA}</span>，<span class="tex-math">V_{CEQ} = 3\,\mathrm{V}</span>。</p>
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
</div>
</div>

## 三、（12 分）

<div class="exam-body" v-pre>
<p>由三极管和理想运放组成的反馈放大器如图所示，</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>指出其中的反馈支路，并判断反馈类型（即输出端是电压采样还是电流采样，输入端是并联反馈还是串联反馈）；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>在深度负反馈的假定下，求放大器的电压增益。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</div>

## 四、（14 分）

<div class="exam-body" v-pre>
<p>两级放大电路如图所示。已知 T1 管为 N 沟道增强型 MOS 管，其 <span class="tex-math">g_m = 1\,\mathrm{mA/V}</span>，<span class="tex-math">r_{ds} = \infty</span>；T2 管的 <span class="tex-math">h_{ie} = 1.2\,\mathrm{k}\Omega</span>，<span class="tex-math">\beta = 100</span>，<span class="tex-math">r_c' = \infty</span>；电路中 <span class="tex-math">C_1</span>、<span class="tex-math">C_2</span>、<span class="tex-math">C_3</span>、<span class="tex-math">C_4</span> 容量足够大，可视为交流短路。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>画出电路的交流小信号等效电路；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>求电路的输入电阻、输出电阻及电压增益。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-fall-final-b-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
</div>

## 五、（14 分）

<div class="exam-body" v-pre>
<p>室温下，由电流源偏置的差动放大电路如下图所示，已知晶体管 T1 与 T2 参数完全相同：<span class="tex-math">\beta = 60</span>，<span class="tex-math">r_b = 100\,\Omega</span>，<span class="tex-math">r_c' = \infty</span>。电流源交流内阻为 <span class="tex-math">r_o</span>，<span class="tex-math">R = 1\,\mathrm{K}\Omega</span>，<span class="tex-math">R_c = 5\,\mathrm{K}\Omega</span>。</p>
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
</div>
</div>

## 六、（12 分）

<div class="exam-body" v-pre>
<p>图示电路中，A1 和 A2 均为理想运算放大器。</p>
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
</div>
</div>

## 七、（16 分）

<div class="exam-body" v-pre>
<p>一个三级负反馈放大电路的基本放大电路，其电压放大倍数表达式为 <span class="tex-math tex-display">A_v(f) = \frac{10^4}{\left(1 + \mathrm{j}\dfrac{f}{2 \times 10^6}\right)^3}</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>试画出 <span class="tex-math">A_v(f)</span> 的幅频波特图与相频波特图；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>求电路闭环时能稳定工作的最大反馈系数 <span class="tex-math">F_{\max}</span> 值；</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>若将其中一个转折频率移到 <span class="tex-math">f_1 = 100\,\mathrm{kHz}</span>，若 <span class="tex-math">F_v</span> 仍为前面算出的最大反馈系数 <span class="tex-math">F_{\max}</span>，试求此时增益裕量为多少？</p>
</dd>
</dl>
</div>
