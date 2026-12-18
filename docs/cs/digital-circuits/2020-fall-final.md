---
title: "2020 年秋季学期数字逻辑电路期末试卷"
---

# 2020 年秋季学期数字逻辑电路期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/pdf/2020-fall-final.pdf) · [⬇️ 下载 PDF（139 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/digital-circuits/pdf/2020-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/latex/2020-fall-final/2020-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/raw/2020-fall-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>（6 分）试用公式法将逻辑函数式 <span class="tex-math">Y=AC+B'C+BD'+CD'+AB+A'BCD'+AC'</span> 化简成最简与或式，并将最简与或式转换为“或非-或非”形式。</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>（6 分）试用卡诺图化简法对一组逻辑函数进行化简，函数式如下： <span class="tex-math tex-display">\left\{
\begin{aligned}
&amp;Y_1(A,B,C,D)=\sum(3,4,5,6,7,8,9,12,13,14,15)\\
&amp;Y_2(A,B,C,D)=\sum(2,3,4,6,7,12,14)\\
&amp;Y_3(A,B,C,D)=\sum(2,6,8,9)
\end{aligned}
\right.</span></p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>（6 分）试给出下图所示电路的真值表与标准与或式。注：图中门电路均为 CMOS 器件。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2020-fall-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>（6 分）试用 2 片 3 线-8 线译码器（74HC138）扩展成 4 线-16 线译码器，将输入的 4 位二进制代码 <span class="tex-math">D_3D_2D_1D_0</span> 译成低电平信号 <span class="tex-math">Z_0'\sim Z_{15}'</span>，74HC138 功能表与框图如下。</p>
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
</div>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2020-fall-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>（6 分）试用双 4 选 1 的器件 74HC153 实现逻辑函数 <span class="tex-math">Y=AC'D+A'B'CD+BC+A'B'C</span>，在下图器件上画出完整的电路图。4 选 1 数据选择器功能表及双 4 选 1 器件框图如下。</p>
<div class="center">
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
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2020-fall-final-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>6、</span></dt>
<dd>
<p>（6 分）主从电路结构、正脉冲触发的 <span class="tex-math">JK</span> 触发器的 <span class="tex-math">J</span>、<span class="tex-math">K</span> 端输入波形如下图所示，试画出 <span class="tex-math">Q</span> 端对应的波形，设 <span class="tex-math">Q</span> 的初始状态为 0。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2020-fall-final-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>7、</span></dt>
<dd>
<p>（6 分）二进制计数器 74161 的功能表如下所示，试给出下图电路的状态转换图，并说明该电路实现的具体功能。</p>
<div class="center">
<div class="minipage">
<table>
<thead>
<tr>
<th style="text-align: center;"><strong><em>CLK</em></strong></th>
<th style="text-align: center;"><span class="tex-math">R_D'</span></th>
<th style="text-align: center;"><span class="tex-math">LD'</span></th>
<th style="text-align: center;"><strong><em>EP</em></strong></th>
<th style="text-align: center;"><strong><em>ET</em></strong></th>
<th style="text-align: left;">工作状态</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: left;">置零</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\uparrow</span></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: left;">预置数</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: left;">保持</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;">0</td>
<td style="text-align: left;">保持，<span class="tex-math">C=0</span></td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\uparrow</span></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: left;">计数</td>
</tr>
</tbody>
</table>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2020-fall-final-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
</div>
</dd>
<dt><span>8、</span></dt>
<dd>
<p>（6 分）试分析下图电路，写出逻辑函数式并给出该电路的逻辑功能。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2020-fall-final-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>9、</span></dt>
<dd>
<p>（6 分）下图为一移位反馈寄存器型的计数器电路，试写出该电路的驱动方程和状态方程，画出状态转换图，分析该电路的循环长度是多少，并说明电路能否自启动。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2020-fall-final-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>10、</span></dt>
<dd>
<p>（6 分）倒 T 型电阻网络 DAC 如下图所示，试回答：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>为保证 <span class="tex-math">V_{REF}</span> 偏离标准值引起的误差小于 <span class="tex-math">\dfrac{1}{2}LSB</span>，计算 <span class="tex-math">V_{REF}</span> 的相对稳定度 <span class="tex-math">\dfrac{\Delta V_{REF}}{V_{REF}}</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>说明 <span class="tex-math">v_O</span> 端出现以下两种误差的原因：</p>
<p>① 误差值与输入二进制数无关，在一定温度下为一常数；</p>
<p>② 随着输入二进制数的变化，误差无规律变化。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2020-fall-final-fig-08.svg" alt="图 8" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>11、</span></dt>
<dd>
<p>（6 分）试分析下图所示的逐次逼近 ADC 在开始工作后第 2 个时钟上升沿到达后的 <span class="tex-math">Q_AQ_BQ_C</span> 的值，并给出完成一次模数转换需要多少时钟周期。设 <span class="tex-math">V_I=3.7</span> V，DAC 的参考电压 <span class="tex-math">V_{\mathrm{REF}}=-8</span> V，<span class="tex-math">\Delta</span> 是 1 LSB 对应的电压值，初始时 <span class="tex-math">Q_1Q_2Q_3Q_4Q_5=10000</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2020-fall-final-fig-09.svg" alt="图 9" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>12、</span></dt>
<dd>
<p>（10 分）已知 555 定时器的电路结构如图 12-1 所示，555 定时器组成的脉冲电路如图 12-2 所示，图中 <span class="tex-math">R_1=51k\Omega</span>，<span class="tex-math">R_2=47k\Omega</span>，<span class="tex-math">C=0.01\,\mu\mathrm{F}</span>。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>第一片 555 接成了什么电路，求出该电路的关键参数；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>第二片 555 接成了什么电路，求出该电路的关键参数；</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>已知输入 <span class="tex-math">v_I</span> 的波形如图 12-3 所示，画出图中输出电压 <span class="tex-math">v_{O1}</span> 和 <span class="tex-math">v_{O2}</span> 的波形。</p>
</dd>
</dl>
<div class="center">
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2020-fall-final-fig-10.svg" alt="图 10" loading="lazy" /></span></div>
<p>图 12-1</p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2020-fall-final-fig-11.svg" alt="图 11" loading="lazy" /></span></div>
<p>图 12-2</p>
</div>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2020-fall-final-fig-12.svg" alt="图 12" loading="lazy" /></span></div>
<p>图 12-3</p>
</div>
</dd>
<dt><span>13、</span></dt>
<dd>
<p>（8 分）某体育学校男生体能测试规定，3000 米跑必须达标（10 分钟以内），同时以下三项至少两项达标：引体向上 20 个、立定跳远 2.5 米、100 米短跑 12 秒。针对该规则试对问题进行逻辑抽象并设计体测合格判定电路，给出：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>真值表；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>逻辑函数式（最简与或式）；</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>以与非门画出该逻辑电路图。</p>
</dd>
</dl>
</dd>
<dt><span>14、</span></dt>
<dd>
<p>（16 分）试使用上升沿触发的 T 触发器设计一同步时序逻辑电路，要求：该电路可实现带进位输出的 10 进制计数器功能，状态编码采用 4 位格雷码（限定选取从 0000 起始的连续的 10 个代码），4 位码统一用 <span class="tex-math">Q_3Q_2Q_1Q_0</span> 表示，其中 <span class="tex-math">Q_3</span> 为最高位。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>列出状态转换表；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>写出满足自启动要求的驱动方程、状态方程和输出方程；</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>画出完整电路图。</p>
</dd>
</dl>
</dd>
</dl>
</div>
