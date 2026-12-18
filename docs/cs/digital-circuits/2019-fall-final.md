---
title: "2019 年秋季学期数字逻辑电路期末试卷"
---

# 2019 年秋季学期数字逻辑电路期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/pdf/2019-fall-final.pdf) · [⬇️ 下载 PDF（98 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/digital-circuits/pdf/2019-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/latex/2019-fall-final/2019-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/raw/2019-fall-final.pdf)

</div>

## 一、简答题（每题 8 分，共 40 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求逻辑函数式 <span class="tex-math">Y=(A+B+C)(A'+B+C')(A+C'+D')(A'+D)(B+C+D')</span> 的最简与或式。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>电路如图 1(a) 所示。试对应图 1(b) 所示时钟信号 <span class="tex-math">CLK_1</span> 和 <span class="tex-math">CLK_2</span> 的波形，画出输出 <span class="tex-math">Q_0</span>、<span class="tex-math">Q_1</span>、<span class="tex-math">Q_2</span> 和 <span class="tex-math">Y</span> 的波形，设触发器的初始状态均为 0。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2019-fall-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p><span>图 1(a)</span></p>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2019-fall-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<p><span>图 1(b)</span></p>
</div>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>图 2 中门电路均为 CMOS 逻辑门，（1）求输出 <span class="tex-math">F</span> 的逻辑函数式；（2）用与非门实现该逻辑电路。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2019-fall-final-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
<p><span>图 2</span></p>
</div>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>电路如图 3(a) 所示，集成电路 74121 是不可重复触发型的单稳态电路，内置电阻 <span class="tex-math">R_{\mathrm{int}}=1.8\,k\Omega</span>。已知 <span class="tex-math">C_1=0.8\,\mu\mathrm{F}</span>，<span class="tex-math">C_2=0.1\,\mu\mathrm{F}</span>，<span class="tex-math">R_2=29\,k\Omega</span>。(1) 计算在触发信号作用下两芯片输出脉冲的宽度；(2) 已知 <span class="tex-math">v_I</span> 的波形如图 3(b) 所示，画出 <span class="tex-math">v_{O1}</span> 和 <span class="tex-math">v_{O2}</span> 的波形。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2019-fall-final-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
<p><span>图 3(a)</span></p>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2019-fall-final-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
<p><span>图 3(b)</span></p>
</div>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>双积分型 A/D 转换器电路框图如图 4 所示，求：（1）衡量该电路性能的最重要两个指标是什么？（2）根据电路工作原理，推导数字量输出 <span class="tex-math">D</span> 与模拟输入 <span class="tex-math">v_I</span> 的关系式（注：第一次积分时间为 <span class="tex-math">T_1</span>，时钟脉冲源的周期为 <span class="tex-math">T_C</span>）；（3）若计数器为 8 位二进制，时钟脉冲源频率为 20 kHz，计算转换器的最大转换时间是多少？</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2019-fall-final-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
<p><span>图 4</span></p>
</div>
</dd>
</dl>
</div>

## 二（14 分）

<div class="exam-body" v-pre>
<p>某实验室用两个灯显示三台设备（A、B、C）的故障情况，当一台设备有故障时黄灯（<span class="tex-math">Z_1</span>）亮，两台设备有故障时红灯（<span class="tex-math">Z_2</span>）亮，三台设备同时有故障时黄、红灯都亮。设计一逻辑电路实现以上功能。（注：设备有故障用“1”表示，无故障用“0”表示；灯亮用“1”表示，灯灭用“0”表示）</p>
<p>（1）列出真值表，求输出的逻辑函数式；（2）用 3 线-8 线译码器 74HC138 和门电路实现该逻辑电路。74HC138 的功能如表 1 所示，图 5 为 74HC138 的框图。</p>
<div class="center">
<table>
<thead>
<tr>
<th colspan="5" style="text-align: center;">输入</th>
<th colspan="8" style="text-align: center;">输出</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">S_1</span></td>
<td style="text-align: center;"><span class="tex-math">S_2'+S_3'</span></td>
<td style="text-align: center;"><span class="tex-math">A_2</span></td>
<td style="text-align: center;"><span class="tex-math">A_1</span></td>
<td style="text-align: center;"><span class="tex-math">A_0</span></td>
<td style="text-align: center;"><span class="tex-math">Y_0'</span></td>
<td style="text-align: center;"><span class="tex-math">Y_1'</span></td>
<td style="text-align: center;"><span class="tex-math">Y_2'</span></td>
<td style="text-align: center;"><span class="tex-math">Y_3'</span></td>
<td style="text-align: center;"><span class="tex-math">Y_4'</span></td>
<td style="text-align: center;"><span class="tex-math">Y_5'</span></td>
<td style="text-align: center;"><span class="tex-math">Y_6'</span></td>
<td style="text-align: center;"><span class="tex-math">Y_7'</span></td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">x</td>
<td style="text-align: center;">x</td>
<td style="text-align: center;">x</td>
<td style="text-align: center;">x</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">x</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">x</td>
<td style="text-align: center;">x</td>
<td style="text-align: center;">x</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
</tr>
</tbody>
</table>
<p><span><strong>表 174HC138</strong> 的功能表</span></p>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2019-fall-final-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
<p><span>图 5</span></p>
</div>
</div>

## 三（14 分）

<div class="exam-body" v-pre>
<p>电路如图 6 所示，分析由 DFF、JKFF 和 TFF 组成的时序电路。求电路的驱动方程和状态方程，列出状态转换表，画出时序图，说明电路的功能。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2019-fall-final-fig-08.svg" alt="图 8" loading="lazy" /></span></div>
<p><span>图 6</span></p>
</div>
</div>

## 四（14 分）

<div class="exam-body" v-pre>
<p>分析图 7 所示电路在 <span class="tex-math">M=0</span> 和 <span class="tex-math">M=1</span> 时各为几进制计数器，画出电路完整的状态转换图。4 位同步二进制计数器 74161 的功能如表 2 所示。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2019-fall-final-fig-09.svg" alt="图 9" loading="lazy" /></span></div>
<p><span>图 7</span></p>
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">\bm{CLK}</span></th>
<th style="text-align: center;"><span class="tex-math">R_D'</span></th>
<th style="text-align: center;"><span class="tex-math">LD'</span></th>
<th style="text-align: center;"><span class="tex-math">\bm{EP}</span></th>
<th style="text-align: center;"><span class="tex-math">\bm{ET}</span></th>
<th style="text-align: left;">工作状态</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><strong>0</strong></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: left;">置零</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\uparrow</span></td>
<td style="text-align: center;"><strong>1</strong></td>
<td style="text-align: center;"><strong>0</strong></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: left;">预置数</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><strong>1</strong></td>
<td style="text-align: center;"><strong>1</strong></td>
<td style="text-align: center;"><strong>0</strong></td>
<td style="text-align: center;"><strong>1</strong></td>
<td style="text-align: left;">保持</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><strong>1</strong></td>
<td style="text-align: center;"><strong>1</strong></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><strong>0</strong></td>
<td style="text-align: left;">保持（但 <span class="tex-math">C=0</span>）</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\uparrow</span></td>
<td style="text-align: center;"><strong>1</strong></td>
<td style="text-align: center;"><strong>1</strong></td>
<td style="text-align: center;"><strong>1</strong></td>
<td style="text-align: center;"><strong>1</strong></td>
<td style="text-align: left;">计数</td>
</tr>
</tbody>
</table>
<p><span><strong>表 274161</strong> 功能表</span></p>
</div>
</div>

## 五（18 分）

<div class="exam-body" v-pre>
<p>用 JK 触发器和门电路设计一个带有进位输出端的 5211BCD 码计数器，它的状态转换图如图 8 所示。（1）求电路的状态方程、输出方程和驱动方程；（2）画出逻辑图。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2019-fall-final-fig-10.svg" alt="图 10" loading="lazy" /></span></div>
<p><span>图 8</span></p>
</div>
</div>
