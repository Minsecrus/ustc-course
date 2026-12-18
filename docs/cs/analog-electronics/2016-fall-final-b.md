---
title: "2016 年秋季学期线性电子线路（B）期末试卷（A 卷）"
---

# 2016 年秋季学期线性电子线路（B）期末试卷（A 卷）

<div class="exam-links">

阅读：**试题** / [答案](/cs/analog-electronics/2016-fall-final-b-answers) / [试题+答案](/cs/analog-electronics/2016-fall-final-b-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/2016-fall-final-b.pdf) · [⬇️ 下载 PDF（89 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/2016-fall-final-b.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/2016-fall-final-b/2016-fall-final-b.tex) · [🗂️ 原合集（第 9-12 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/linear-electronics-collection-2014-2016.pdf)

</div>

## 一、选择填空（每空 2 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>N 型半导体中，空穴浓度随温度上升而<span class="blank"></span>（增加，降低，基本不变），自由电子浓度随温度上升而<span class="blank"></span>（增加，降低，基本不变）。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>二极管伏安特性可分为正向导通及<span class="blank"></span>等三个工作区间；稳压二极管正常工作时，工作于<span class="blank"></span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>由双极型晶体管组成的共发、共集、共基三种基本放大电路，一般来说，输入电阻最小的是<span class="blank"></span>电路，不具备电流放大能力的是<span class="blank"></span>电路。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>图 1-1 所示放大电路中，电容<span class="blank"></span>（<span class="tex-math">C_1</span>、<span class="tex-math">C_2</span>、<span class="tex-math">C_e</span>）对电路 <span class="tex-math">3\,\mathrm{dB}</span> 下截止频率 <span class="tex-math">\omega_L</span> 影响最大；当负载 <span class="tex-math">R_L</span> 阻值降低时，电路的 <span class="tex-math">3\,\mathrm{dB}</span> 上截止频率 <span class="tex-math">\omega_h</span> 一般会<span class="blank"></span>（增加，降低，基本不变）。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p><span>图 1-1</span></p>
</div>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>图 1-2 所示的基本反相放大电路中，电阻 <span class="tex-math">R_p</span> 取值一般等于<span class="blank"></span>，目的是为了<span class="blank"></span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<p><span>图 1-2</span></p>
</div>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>图 1-3 所示电路中，若运放是理想运放，则输出电压 <span class="tex-math">V_o</span> 和输入电压 <span class="tex-math">V_{i1}</span>、<span class="tex-math">V_{i2}</span> 的关系是<span class="blank"></span>；若运放共模抑制比为 <span class="tex-math">\mathrm{CM1}</span>，则整个电路的共模抑制比 <span class="tex-math">=</span><span class="blank"></span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
<p><span>图 1-3</span></p>
</div>
</dd>
</dl>
</div>

## 二、分析与计算

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>（12 分）图 2-1 电路中，二极管 <span class="tex-math">\mathrm{D1}</span>、<span class="tex-math">\mathrm{D2}</span>、<span class="tex-math">\mathrm{D3}</span> 为理想二极管。试求 <span class="tex-math">\mathrm{A}</span> 点、<span class="tex-math">\mathrm{B}</span> 点、<span class="tex-math">\mathrm{C}</span> 点的电压，以及二极管 <span class="tex-math">\mathrm{D1}</span>、<span class="tex-math">\mathrm{D2}</span> 承受的最大反向电压值。其中变压器次级所标为峰值电压，稳压二级管 <span class="tex-math">V_Z = 6\,\mathrm{V}</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
<p><span>图 2-1</span></p>
</div>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>（12 分）镜像电流源电路如图 2-2，<span class="tex-math">\mathrm{T1}</span>、<span class="tex-math">\mathrm{T2}</span> 为 P 沟道增强型 MOS 管，两管参数匹配，开启电压 <span class="tex-math">V_T = -0.7\,\mathrm{V}</span>，<span class="tex-math">K = 1\,\mathrm{mA/V^2}</span>，<span class="tex-math">r_{ds} = \infty</span>。</p>
<dl class="exam-list">
<dt><span>1）</span></dt>
<dd>
<p>叙述 MOS 管工作于饱和区的条件，并证明 <span class="tex-math">\mathrm{T1}</span> 管工作于饱和区。</p>
</dd>
<dt><span>2）</span></dt>
<dd>
<p>若要 <span class="tex-math">I_R = 100\,\mu\mathrm{A}</span>，电阻 <span class="tex-math">R</span> 应取多大？</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
<p><span>图 2-2</span></p>
</div>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>（12 分）两级晶体管放大电路如图 2-3 所示，两管 <span class="tex-math">\beta</span> 值均为 <span class="tex-math">200</span>，<span class="tex-math">r_b = 0\,\Omega</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>指出 <span class="tex-math">\mathrm{T1}</span>、<span class="tex-math">\mathrm{T2}</span> 管分别是三种基本放大电路组态（CE、CC、CB）的哪种组态；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>已知两管均工作于放大状态，且 <span class="tex-math">I_{CQ1} = 3.8\,\mathrm{mA}</span>，画出交流小信号等效电路，并计算空载时中频电压增益、输入电阻和输出电阻。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
<p><span>图 2-3</span></p>
</div>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>（14 分）电路如图 2-4 所示，已知晶体管 <span class="tex-math">\mathrm{T1}\sim\mathrm{T5}</span> 均工作于线性放大区；</p>
<dl class="exam-list">
<dt><span>1）</span></dt>
<dd>
<p>简述各管在电路中的作用；</p>
</dd>
<dt><span>2）</span></dt>
<dd>
<p>找出级间反馈支路，利用瞬时极性法证明反馈为负反馈；</p>
</dd>
<dt><span>3）</span></dt>
<dd>
<p>在深度负反馈条件下，计算电路的源电压增益 <span class="tex-math">A_{vsf} = \dfrac{V_o}{V_s}</span>。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2016-fall-final-b-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
<p><span>图 2-4</span></p>
</div>
</dd>
</dl>
</div>
