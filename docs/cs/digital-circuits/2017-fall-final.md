---
title: "2017 年秋季学期数字逻辑电路期末试卷"
---

# 2017 年秋季学期数字逻辑电路期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/pdf/2017-fall-final.pdf) · [⬇️ 下载 PDF（94 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/digital-circuits/pdf/2017-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/latex/2017-fall-final/2017-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/raw/2017-fall-final.pdf)

</div>

## 一、简答题（每题 8 分，共 40 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>用卡诺图求逻辑函数 <span class="tex-math">Y(A,B,C,D)=\Sigma m(2,3,4,5,6,7,12,13)+d(10,14,15)</span> 的最简与或式和最简与或非式。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>电路如图 1-1(a) 所示。试对应图 1-1(b) 所示时钟信号 <span class="tex-math">CLK</span> 和输入 <span class="tex-math">A</span> 的波形，画出 <span class="tex-math">Q_1</span>、<span class="tex-math">Q_2</span> 和输出 <span class="tex-math">Y</span> 的波形，设触发器的初始状态均为 0。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2017-fall-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p>图 1-1 (a)</p>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2017-fall-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<p>图 1-1 (b)</p>
</div>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>图 1-2 中门电路均为 CMOS 逻辑门，分别写出输出 <span class="tex-math">Y_1</span> 和 <span class="tex-math">Y_2</span> 的逻辑函数式。</p>
<div class="center">
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2017-fall-final-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
<p>图 1-2 (a)</p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2017-fall-final-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
<p>图 1-2 (b)</p>
</div>
</div>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>74HC191 是同步十六进制加/减计数器，将 74HC191 设计成十二进制减法计数器，标出借位输出端。74HC191 的功能表和框图见表 1-1 和图 1-3。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">\bm{CLK}</span></th>
<th style="text-align: center;"><span class="tex-math">S'</span></th>
<th style="text-align: center;"><span class="tex-math">LD'</span></th>
<th style="text-align: center;"><span class="tex-math">U'/D</span></th>
<th style="text-align: center;">工作状态</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;">保持</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;">预置数（异步）</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\uparrow</span></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">加法计数</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\uparrow</span></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">减法计数</td>
</tr>
</tbody>
</table>
<p>表 1-1</p>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2017-fall-final-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
<p>图 1-3</p>
</div>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>图 1-4 是某 PROM 电路编程后的点阵图。（1）列出数据表；（2）若把地址 <span class="tex-math">A_1,A_0</span> 看作输入，数据 <span class="tex-math">D_3,D_2,D_1,D_0</span> 作为输出，分别写出 <span class="tex-math">D_3,D_2,D_1,D_0</span> 的表达式。</p>
<div class="center">
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2017-fall-final-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
<p>图 1-4</p>
</div>
</div>
</dd>
</dl>
</div>

## 二、组合电路分析与设计（每题 10 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>电路如图 2-1 所示，（1）写出输出的逻辑函数式；（2）列出真值表，说明电路的逻辑功能。</p>
<div class="center">
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2017-fall-final-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
<p>图 2-1</p>
</div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>用 4 选 1 数据选择器设计一个组合电路。输入 <span class="tex-math">ABC</span> 为 3 位二进制数，当输入能被 3 整除时输出 <span class="tex-math">Z=1</span>，否则 <span class="tex-math">Z=0</span>。数据选择器的功能表和框图见表 2-1 和图 2-2。（注：0 可被任何数整除）</p>
<div class="center">
<div class="minipage">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">S'</span></th>
<th style="text-align: center;"><span class="tex-math">A_1</span></th>
<th style="text-align: center;"><span class="tex-math">A_0</span></th>
<th style="text-align: center;"><span class="tex-math">Y</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">D_0</span></td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;"><span class="tex-math">D_1</span></td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">D_2</span></td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;"><span class="tex-math">D_3</span></td>
</tr>
</tbody>
</table>
<p>表 2-1</p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2017-fall-final-fig-08.svg" alt="图 8" loading="lazy" /></span></div>
<p>图 2-2</p>
</div>
</div>
</dd>
</dl>
</div>

## 三、时序电路分析与设计（每题 15 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>分析图 3-1 所示时序逻辑电路，写出电路的驱动方程和状态方程，列出状态转换表，画出状态转换图，检查电路能否自启动，说明电路的功能。</p>
<div class="center">
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2017-fall-final-fig-09.svg" alt="图 9" loading="lazy" /></span></div>
<p>图 3-1</p>
</div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>用上升沿触发的 <span class="tex-math">D</span> 触发器和门电路设计一个可控计数器，<span class="tex-math">A</span> 是控制端，<span class="tex-math">Y</span> 是输出端。当 <span class="tex-math">A=0</span> 时状态转换图如图 3-2(a) 所示，当 <span class="tex-math">A=1</span> 时状态转换图如图 3-2(b) 所示。（1）求电路的状态方程、输出方程和驱动方程；（2）画出逻辑图。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2017-fall-final-fig-10.svg" alt="图 10" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>

## 四、脉冲电路分析（10 分）

<div class="exam-body" v-pre>
<p>电路如图 4-1(a) 所示，（1）已知 <span class="tex-math">v_I</span> 的波形如图 4-1(b) 所示，求 <span class="tex-math">v_{O1}</span> 输出脉冲的宽度并画出 <span class="tex-math">v_{O1}</span> 的波形；（2）若 555 定时器输出的高电平为 14 V，输出电阻可忽略不计，求 <span class="tex-math">v_{O1}</span> 为高电平时 <span class="tex-math">v_{O2}</span> 输出波形的周期。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2017-fall-final-fig-11.svg" alt="图 11" loading="lazy" /></span></div>
<p>图 4-1(a)</p>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2017-fall-final-fig-12.svg" alt="图 12" loading="lazy" /></span></div>
<p>图 4-1(b)</p>
</div>
</div>
