---
title: "2024 年春季学期计算机原理与嵌入式系统期末题型示意卷"
---

# 2024 年春季学期计算机原理与嵌入式系统期末题型示意卷

<div class="exam-links">

[下载 PDF（443 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/microcomputer-embedded/pdf/2024-spring-sample-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/microcomputer-embedded/latex/2024-spring-sample-final/2024-spring-sample-final.tex)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>课程编号：EE2003开课院系：信息科学技术学院考试形式：半开卷</p>
</div>
<p><strong>题型示意卷说明：</strong></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>各题型占比非最终考题占比，仅用于题型示意。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>最终考题题型不超越本卷范围。</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>各章节知识点分值占比非最终考题分值占比。</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>各小题分值非最终考题分值。</p>
</dd>
<dt><span>（5）</span></dt>
<dd>
<p>样卷不提供参考答案。</p>
</dd>
</dl>
</div>

## 一、填空题（10 分，请直接在试卷上答题）

<div class="exam-body" v-pre>
<p><strong>请将学号前 2 个字符替换为“PB”，然后把中间 8 个字符左右反转后作为 16 进制的数位。如学号 PB22012345，得到 16 进制数 0x4321022B；再如，学号 IJ23061374，则得到 16 进制数 0x7316032B。回答问题 1~5。</strong></p>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>若该 16 进制数为原码表示的数值。把这个数表示为补码后的二进制比特串为<br />
<span class="blank"></span>。</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>若该 16 进制数为补码表示的数值。则这个数原码对应的二进制比特串为<br />
<span class="blank"></span>。</p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>若该 16 进制数表示的是定点小数，且小数点在最低比特的左边。则这种定点小数表示法可以表示的数值范围为<span class="blank"></span>。</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>若该 16 进制数对应的是 C 程序中 float 类型变量 <span class="tex-math">x</span>，则 <span class="tex-math">x</span> 所表达的数值为<br />
<span class="blank"></span>（给出表达式即可）。</p>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>现将该 16 进制数存储在计算机的主存储器中，存放地址为 0x0001 0100 ~ 0x0001 0104。在下面 2 张表中分别填写大端格式和小端格式时各地址对应存储单元的内容（填写 16 进制格式）。</p>
<div class="center">
<div class="tabular">
<p><span>|c|l|</span><br />
0x0001 0103 &amp;<br />
0x0001 0102 &amp;<br />
0x0001 0101 &amp;<br />
0x0001 0100 &amp;<br />
</p>
</div>
<div class="tabular">
<p><span>|c|l|</span><br />
0x0001 0103 &amp;<br />
0x0001 0102 &amp;<br />
0x0001 0101 &amp;<br />
0x0001 0100 &amp;<br />
</p>
</div>
</div>
</dd>
<dt><span>6、</span></dt>
<dd>
<p><span class="blank"></span>、<span class="blank"></span>和控制相关冲突会导致指令流水线出现断流。</p>
</dd>
<dt><span>7、</span></dt>
<dd>
<p>常见存储器类型有<span class="blank"></span>、<span class="blank"></span>和光存储器等。</p>
</dd>
<dt><span>8、</span></dt>
<dd>
<p>主存块到 Cache 块的地址映射包括直接相联映射、<span class="blank"></span>、<span class="blank"></span>三种地址映射方案。</p>
</dd>
<dt><span>9、</span></dt>
<dd>
<p>Cortex-M3/M4 中断向量表中保存的是<span class="blank"></span>。</p>
</dd>
<dt><span>10、</span></dt>
<dd>
<p>Cortex-M3 内部的 NVIC 支持<span class="blank"></span>个外部中断的管理。</p>
</dd>
</dl>
</div>

## 二、单项选择题（30 分，请试卷首页答题卡上答题）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>11、</span></dt>
<dd>
<p>已知带符号整数用补码表示。变量 X，Y，Z 的机器数分别为 FFFDH，FFDFH，7FFCH，下列结论中，正确的是（）</p>
<dl class="exam-list">
<dt><span>A)</span></dt>
<dd>
<p>若 X，Y，Z 为无符号整数，则 Z&lt;X&lt;Y</p>
</dd>
<dt><span>B)</span></dt>
<dd>
<p>若 X，Y，Z 为无符号整数，则 X&lt;Y&lt;Z</p>
</dd>
<dt><span>C)</span></dt>
<dd>
<p>若 X，Y，Z 为带符号整数，则 X&lt;Y&lt;Z</p>
</dd>
<dt><span>D)</span></dt>
<dd>
<p>若 X，Y，Z 为带符号整数，则 Y&lt;X&lt;Z</p>
</dd>
</dl>
</dd>
<dt><span>12、</span></dt>
<dd>
<p>理想情况下下列处理器类型中，CPI（Cycle Per Instruction）为 1 的是（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>单周期 CPU（指令周期等于 T 周期）</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>多周期 CPU（指令周期对应多个 T 周期）</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>基本流水线 CPU</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>超标量流水线 CPU</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) 仅 I、II</td>
<td style="text-align: left;">C) 仅 II、IV</td>
</tr>
<tr>
<td style="text-align: left;">B) 仅 I、III</td>
<td style="text-align: left;">D) 仅 III、IV</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>13、</span></dt>
<dd>
<p>2016 年 6 月，由国家并行计算机工程技术研究中心研制的“神威<span class="tex-math">\cdot</span>太湖之光”在全球超级计算机 TOP500 榜单上排名第一。其浮点运算速度为 93.0146 PFLOPS，这说明该计算机每秒完成的浮点数操作次数为（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) <span class="tex-math">9.3\times10^{13}</span> 次</td>
<td style="text-align: left;">C) 9.3 千万亿次</td>
</tr>
<tr>
<td style="text-align: left;">B) <span class="tex-math">9.3\times10^{15}</span> 次</td>
<td style="text-align: left;">D) 9.3 亿亿次</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>14、</span></dt>
<dd>
<p>以下关于微程序控制器中机器指令、微指令、微操作描述正确的是（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>每一条机器指令分解为若干条微指令</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>每一条机器指令对应一条微指令来执行</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>每一条微指令对应一个微操作</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>每一条微指令对应若干个微操作</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>每一条微指令对应若干条机器指令</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、II</td>
<td style="text-align: left;">C) II、III</td>
<td style="text-align: left;">E) IV、V</td>
</tr>
<tr>
<td style="text-align: left;">B) I、III</td>
<td style="text-align: left;">D) III、IV</td>
<td style="text-align: left;">F) A~E 均不合题意</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>15、</span></dt>
<dd>
<p>以下关于典型 ROM 说法正确的是（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>Mask ROM（掩模 ROM）中的数据用户不能修改</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>ROM 芯片中字线用来选中存储单元，而位线用于数据的输入和输出</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>PROM (Programmable ROM) 可以利用外围电路实现数据的多次写入</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>EPROM (Erasable PROM) 可以利用外围电路实现数据的多次修改</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>EEPROM (Electrically EPROM) 可以利用外围电路实现数据的多次修改</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>Flash 和 E<span class="tex-math">^2</span>PROM 都基于浮置栅中是否存有电荷来实现“0”或“1”的逻辑状态存储</p>
</dd>
<dt><span>VII.</span></dt>
<dd>
<p>NAND Flash 比 NOR Flash 存储密度更高是因为少一个选通管</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、II、III</td>
<td style="text-align: left;">C) I、II、V</td>
<td style="text-align: left;">E) IV、V、VII</td>
</tr>
<tr>
<td style="text-align: left;">B) II、III、IV</td>
<td style="text-align: left;">D) V、VI、VII</td>
<td style="text-align: left;">F) A~E 均不合题意</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>16、</span></dt>
<dd>
<p>以下关于 Cache 说法正确的是（）</p>
<dl class="exam-list">
<dt><span>A)</span></dt>
<dd>
<p>贯穿读出（Look Through）方式下，CPU 得到的所有数据均从 Cache 中读出的</p>
</dd>
<dt><span>B)</span></dt>
<dd>
<p>旁路读出（Look Aside）方式下，CPU 得到的所有数据均从 Cache 中读出的</p>
</dd>
<dt><span>C)</span></dt>
<dd>
<p>写通方式（Write Through）方式下，CPU 写入存储器的数据可能不经过 Cache</p>
</dd>
<dt><span>D)</span></dt>
<dd>
<p>写回方式（Write Back）方式下，CPU 写入存储器的数据可能不经过 Cache</p>
</dd>
</dl>
</dd>
<dt><span>17、</span></dt>
<dd>
<p>以下关于总线时序说法正确的是（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>AHB Lite 支持多主控设备</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>AHB 的突发传输不仅支持单个数据的传输，也支持数据块的传输</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>AHB 的突发传输在传输开始前必须指定传输数据的长度</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>AHB 所传输的数据本身和数据的地址需要在同一个时钟周期推送到总线上</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>AHB 所传输的数据本身和数据的地址必须在<u>不</u>同的时钟周期推送到总线上</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>AHB 的 Split 功能提供了灵活性，但不利于提高总线利用率</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、IV</td>
<td style="text-align: left;">C) II、V</td>
<td style="text-align: left;">E) II、VI</td>
</tr>
<tr>
<td style="text-align: left;">B) II、IV</td>
<td style="text-align: left;">D) III、V</td>
<td style="text-align: left;">F) A~E 均不合题意</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>18、</span></dt>
<dd>
<p>以下关于 AHB 说法正确的是（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>AHB Lite 支持多主控设备</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>AHB 的突发传输不仅支持单个数据的传输，也支持数据块的传输</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>AHB 的突发传输在传输开始前必须指定传输数据的长度</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>AHB 所传输的数据本身和数据的地址需要在同一个时钟周期推送到总线上</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>AHB 所传输的数据本身和数据的地址必须在<u>不</u>同的时钟周期推送到总线上</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>AHB 的 Split 功能提供了灵活性，但不利于提高总线利用率</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、IV</td>
<td style="text-align: left;">C) II、V</td>
<td style="text-align: left;">E) II、VI</td>
</tr>
<tr>
<td style="text-align: left;">B) II、IV</td>
<td style="text-align: left;">D) III、V</td>
<td style="text-align: left;">F) A~E 均不合题意</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>19、</span></dt>
<dd>
<p>以下关于“I/O 端口”说法正确的是（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>一个 I/O 接口只能有一个 I/O 端口</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>I/O 端口本质上是具备存储能力的电路单元</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>一般的 I/O 接口电路中常包括控制端口、数据端口、状态端口</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>I/O 端口的地址可以和主存中存储单元地址统一编址</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>I/O 端口的地址必须位于独立于主存的地址空间</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>I/O 端口统一编址情形，I/O 端口的地址必须位于高位地址段</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、II、III<br />
B) II、III、IV</td>
<td style="text-align: left;">D) IV、V、VI</td>
</tr>
<tr>
<td style="text-align: left;">C) III、IV、V</td>
<td style="text-align: left;">E) A~E 均不合题意<span class="exam-errata">（勘误：选项自身在 A~E 之内，疑为“A~D”）</span></td>
</tr>
</tbody>
</table>
</dd>
<dt><span>20、</span></dt>
<dd>
<p>以下关于 SPI 总线说法正确的是（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>SPI 是全双工通信总线，即主设备读从设备、主设备写从设备可同时进行</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>采用 SPI 通信时，主设备和从设备是共用时钟信号的</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>SPI 主设备通过 CS# 信号指示从设备数据传输的开始与结束</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>SPI 是同步通信总线</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>SPI 总线是串行通信总线</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>从设备向主设备发送数据既可以在时钟上升沿，也可以在时钟的下降沿</p>
</dd>
<dt><span>VII.</span></dt>
<dd>
<p>接收设备采样数据线的时间总是滞后发送设备推送数据半个周期</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) 仅 I、II、III、IV<br />
B) 仅 II、III、IV、V</td>
<td style="text-align: left;">D) 仅 IV、V、VI、VII</td>
</tr>
<tr>
<td style="text-align: left;">C) 仅 III、IV、V、VI</td>
<td style="text-align: left;">E) A~D 均不合题意</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>21、</span></dt>
<dd>
<p>以下关于 Cortex-M3/M4 操作状态与操作模式说法正确的是（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>特权线程模式下可以通过置位 CONTROL 寄存器 nPRIV 位进入非特权模式</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>非特权线程模式下可以通过置零 CONTROL 寄存器 nPRIV 位进入特权模式</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>处理模式下可以通过置零 CONTROL 寄存器 nPRIV 位进入特权线程模式</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>非特权模式下访问 CONTROL 寄存器会触发 Usage Fault 异常</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>非特权线程模式下访问存储器可能会触发 MemManage Fault 异常</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>处理模式下可以通过置零 CONTROL 寄存器 nPRIV 位进入特权线程模式</p>
</dd>
<dt><span>VII.</span></dt>
<dd>
<p>处理模式下只能使用 MSP 而不能使用 PSP</p>
</dd>
<dt><span>VIII.</span></dt>
<dd>
<p>线程模式下只能使用 PSP 而不能使用 MSP</p>
</dd>
</dl>
<p><span class="exam-note">（注：原卷 III 与 VI 两条内容相同，照录。）</span></p>
<dl class="exam-list">
<dt><span>A)</span></dt>
<dd>
<p>I、II、III、IV、V</p>
</dd>
<dt><span>B)</span></dt>
<dd>
<p>II、III、IV、V、VI</p>
</dd>
<dt><span>C)</span></dt>
<dd>
<p>III、IV、V、VI、VII</p>
</dd>
<dt><span>D)</span></dt>
<dd>
<p>IV、V、VI、VII、VIII</p>
</dd>
<dt><span>E)</span></dt>
<dd>
<p>A~E 均不合题意<span class="exam-errata">（勘误：选项自身在 A~E 之内，疑为“A~D”）</span></p>
</dd>
</dl>
</dd>
<dt><span>22、</span></dt>
<dd>
<p>Cortex-M3 采用的是以下哪种堆栈（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) Full Ascending Stack</td>
<td style="text-align: left;">C) Empty Ascending Stack</td>
</tr>
<tr>
<td style="text-align: left;">B) Full Descending Stack</td>
<td style="text-align: left;">D) Empty Descending Stack</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>23、</span></dt>
<dd>
<p>以下关于 Cortex-M3/M4 存储器子系统说法正确的是（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>4GB 的存储器映射关系是固定不变的</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>既可以配置为大端模式，也可以配置为小端模式</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>所有 Cortex-M3/M4 的存储器访问指令都支持非对齐的数据传输</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>4GB 空间所有区域均可以采用位段（Bit-Band）操作方式来访问</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>位段操作能保障“读<span class="tex-math">\to</span>修改<span class="tex-math">\to</span>写”的流程不被其他操作打断</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>处理器读存储器时，存储器系统会检查所访问区域的存储器访问属性</p>
</dd>
<dt><span>VII.</span></dt>
<dd>
<p>非特权线程访问内核私有区域可能会触发 MemManage Fault 异常</p>
</dd>
<dt><span>VIII.</span></dt>
<dd>
<p>处理器不会改变代码的执行顺序，因而不需要存储器屏障指令</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、II、III、IV</td>
<td style="text-align: left;">C) III、IV、V、VI</td>
<td style="text-align: left;">E) V、VI、VII、VIII</td>
</tr>
<tr>
<td style="text-align: left;">B) II、III、IV、V</td>
<td style="text-align: left;">D) IV、V、VI、VII</td>
<td style="text-align: left;">F) A~E 均不合题意</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>24、</span></dt>
<dd>
<p>以下关于 Cortex-M3/M4 中断/异常机制说法正确的是（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>特殊寄存器 PRIMASK 和 FAULTMASK 均用于中断屏蔽</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>与 PRIMASK 不同的是，FAULTMASK 无需清理，当负责错误处理的异常处理程序返回时，会自动复位 FAULTMASK</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>特殊寄存器 BASEPRI 采用了可伸缩的设计</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>每个异常都会处于激活、非激活、挂起、激活并挂起之一的某一个状态</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>每个异常都有一个独立的优先级寄存器</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>异常的优先级寄存器只能由特权访问等级代码访问</p>
</dd>
<dt><span>VII.</span></dt>
<dd>
<p>中断优先级寄存器中数值越小，表示对应中断源的优先级越高</p>
</dd>
<dt><span>VIII.</span></dt>
<dd>
<p>多个相同优先级的异常同时发生时，处理器会先处理异常类型号低的异常</p>
</dd>
<dt><span>IX.</span></dt>
<dd>
<p>中断使能、中断禁止采用了 2 个独立的寄存器</p>
</dd>
<dt><span>X.</span></dt>
<dd>
<p>特定中断源的中断使能或禁止用寄存器中的 1 位来实现</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、II、III、IV、V<br />
B) II、III、IV、V、VI</td>
<td style="text-align: left;">E) V、VI、VII、VIII、IX<br />
F) VI、VII、VIII、IX、X</td>
</tr>
<tr>
<td style="text-align: left;">C) III、IV、V、VI、VII<br />
D) IV、V、VI、VII、VIII</td>
<td style="text-align: left;">G) A~F 均不合题意</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>25、</span></dt>
<dd>
<p>以下关于 STM32F103 说法正确的是（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>最小硬件系统至少应包含电源、时钟、复位电路模块</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>其中断向量表存放的起始地址可以由用户随意指定</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>其 SysTick 计数时钟来源可以配置</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>各个 GPIO、TIM 等模块可以由用户指定连接在 APB1 或 APB2 上</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>既支持大端模式也支持小端模式</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>其多数引脚支持引脚功能复用</p>
</dd>
<dt><span>VII.</span></dt>
<dd>
<p>其各定时器模块只能对 SysTick 进行计数</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、II、III</td>
<td style="text-align: left;">C) III、V、VI</td>
<td style="text-align: left;">E) V、VI、VII</td>
</tr>
<tr>
<td style="text-align: left;">B) II、III、IV</td>
<td style="text-align: left;">D) IV、V、VI</td>
<td style="text-align: left;">F) A~E 均不合题意</td>
</tr>
</tbody>
</table>
</dd>
</dl>
<h2 class="unnumbered" id="三判断题11-分打-checkmark-或-times请试卷首页答题卡上答题">三、判断题（11 分，打 <span class="tex-math">\checkmark</span> 或 <span class="tex-math">\times</span>，请试卷首页答题卡上答题）</h2>
<dl class="exam-list">
<dt><span>26、</span></dt>
<dd>
<p>Cortex-M3 处理器内核采用了冯诺依曼结构的三级流水线。（）</p>
</dd>
<dt><span>27、</span></dt>
<dd>
<p>Cortex-M3 处理器工作在线程模式下时，代码一定是非特权的。（）</p>
</dd>
<dt><span>28、</span></dt>
<dd>
<p>Cortex-M3 中某些特殊寄存器只有特权访问等级才能执行。（）</p>
</dd>
<dt><span>29、</span></dt>
<dd>
<p>在单主控设备、多从控设备的情形下是不需要总线仲裁的。（）</p>
</dd>
<dt><span>30、</span></dt>
<dd>
<p>AHB 所传输的数据及其地址必须在同一个时钟周期推送到总线上。（）</p>
</dd>
<dt><span>31、</span></dt>
<dd>
<p>冯<span class="tex-math">\cdot</span>诺依曼结构和哈佛结构是两种不同的 ISA。（）</p>
</dd>
<dt><span>32、</span></dt>
<dd>
<p>Cortex-M3 系列处理器支持 Thumb-2 指令集。（）</p>
</dd>
<dt><span>33、</span></dt>
<dd>
<p>Cortex-M3 中 MOV 指令可将数据从一个寄存器送到存储器的特定位置。（）</p>
</dd>
<dt><span>34、</span></dt>
<dd>
<p>Cortex-M3 中异常的类型号越小，该异常所对应的优先级就越高。（）</p>
</dd>
<dt><span>35、</span></dt>
<dd>
<p>存储器字扩展时，各芯片不同位数据线分别与数据总线 <span class="tex-math">\mathrm{D}_7</span>~<span class="tex-math">\mathrm{D}_0</span> 位并联。（）</p>
</dd>
<dt><span>36、</span></dt>
<dd>
<p>非特权线程试图访问内核私有区域，将导致 MemUsage 类异常。（）</p>
</dd>
</dl>
<h2 class="unnumbered" id="四简答题9-分每题-3-分5-题选做-3-题在稿纸上答题">四、简答题（9 分，每题 3 分，<u>5 题选做 3 题</u>，在稿纸上答题）</h2>
<dl class="exam-list">
<dt><span>37、</span></dt>
<dd>
<p>简述 MIPS 作为计算机性能评价指标的优缺点。</p>
</dd>
<dt><span>38、</span></dt>
<dd>
<p>简要对比 SRAM 和 DRAM。</p>
</dd>
<dt><span>39、</span></dt>
<dd>
<p>简述 TCM 与高速缓存 Cache 的异同。</p>
</dd>
<dt><span>40、</span></dt>
<dd>
<p>简述 Cortex-M3 与 Cortex-M4 使用两个堆栈的优点。</p>
</dd>
<dt><span>41、</span></dt>
<dd>
<p>简述 Cortex-M 处理器的中断优先级分组机制。</p>
</dd>
</dl>
<h2 class="unnumbered" id="五设计及综合题40-分每题-10-分6-题选做-4-题在稿纸上答题">五、设计及综合题（40 分，每题 10 分，<u>6 题选做 4 题</u>，在稿纸上答题）</h2>
<dl class="exam-list">
<dt><span>42、</span></dt>
<dd>
<p>某计算机寄存器宽度是 32 位，主存地址为 32 位，按字节编址（即每存储单元 1B），使用大端模式（低字节存放在地址最大的单元），<u>未</u>使用虚拟存储器技术。数据 Cache 与主存之间均采用组相联映射方式，Cache line 中数据字段大小为 16B，数据 Cache 容量为 16KB，代码运行前数据 Cache 为空。有如下 C 语言程序段：</p>
<div class="center">
<p><code>for(int k=8191; k&gt;=0; k=k-1)s[k]=0x0800 0000 + k;</code></p>
</div>
<p>若数组 s 及变量 k 均为 int 型，int 型数据占 4B；变量 k 分配在寄存器中，数组 s 在主存中的起始地址为 0800 0000H。请回答下列问题。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>已知该计算机采用补码表示法，写出 s[6] 的真值（写出表达式即可）。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>列出 s[6] 所占用的 4 个存储单元的地址。</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>写出 s[6] 所占用的 4B 中最高地址所对应字节的二进制值。</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>列出 s[6] 载入 Cache 后，其 4B 各自对应的 Cache 地址。</p>
</dd>
<dt><span>（5）</span></dt>
<dd>
<p>代码执行过程中，访问数组 s 的数据 Cache 缺失次数是多少？</p>
</dd>
</dl>
</dd>
<dt><span>43、</span></dt>
<dd>
<p>某系统采用 STM32F407 处理器（Cortex-M4，32 根地址线，32 根数据线），存储器按字节编址。根据图 1 信息，回答下列问题。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>该系统（芯）片内 SRAM 容量为多少 KB？</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>该系统（芯）片内 Flash 容量为多少 KB？</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>该系统（芯）片外存储的容量和有效地址范围是？</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>若采用规格为 128K <span class="tex-math">\times</span> 8-bit 的 SRAM 芯片实现（3）中的片外存储，给出片外扩展 SRAM 存储器子系统与 CPU 的连接示意图（要求体现地址线连接关系）。</p>
</dd>
</dl>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/microcomputer-embedded/2024-spring-sample-final-img-03.png" alt="图 3" loading="lazy" /></span><br />
<span>图 1某 STM32 系统的片内存储器</span></p>
</div>
</dd>
<dt><span>44、</span></dt>
<dd>
<p>参考附录 3，分析图 2 中总线操作时序。回答下列问题。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>HTRANS[1:0] 信号“???”应该为什么取值？</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>HADDR[31:0] 信号“地址 A”和“地址 B”应该为什么取值？</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>HRDATA[31:0] 中数据 1、数据 2、数据 3、数据 4 对应的地址分别是什么？</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>HRDATA[31:0] 中数据 1、数据 2、数据 3、数据 4 的含义分别是什么？</p>
</dd>
<dt><span>（5）</span></dt>
<dd>
<p>若数据 1 的传输是由指令“LDR R1, [R0]”引起的，该指令执行后 R0 和 R1 中保存的值是什么？</p>
</dd>
</dl>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/microcomputer-embedded/2024-spring-sample-final-fig-01.svg" alt="图 1" loading="lazy" /></span><br />
<span>图 2某 STM32 系统的总线操作示意图</span></p>
</div>
</dd>
<dt><span>45、</span></dt>
<dd>
<p>在一个 STM32 点亮 LED 的应用中，部分程序代码如附录 1 所示。请回答以下问题。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>简述 GPIO_Configuration 函数对 IO 接口配置的步骤。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>分析该程序，LED 分别连接在哪些 IO 引脚上？请画出一个简明硬件连线图；根据此连线图，当引脚输出高电平时，是点亮还是熄灭 LED？</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>分析循环点亮 LED 代码，补充相应的注释①②。</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>可以用定时器实现精确循环（点亮）功能。已知系统时钟为 72MHz，采用定时器 TIM2 产生周期为 500ms 的定时时间间隔（控制 LED 的亮灭）。请简述定时器配置的主要步骤，并补充完整定时函数的空余部分③④。</p>
</dd>
</dl>
</dd>
<dt><span>46、</span></dt>
<dd>
<p>在实验所用 STM32F407 实验箱上用拨动开关 DIP0/DIP1 控制 LED0/LED1 亮灭。硬件连接如图 3 所示。拟设计的程序功能为：拨动开关 DIP0/DIP1 由不接地（PE4==1/PE5==1）拨动至接地（PE4==0/PE5==0）时，触发中断来实现 LED0 和 LED1 亮灭切换。部分代码如附录 2 所示。请结合课程知识，分析附录 1 代码，回答以下问题。</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/microcomputer-embedded/2024-spring-sample-final-fig-02.svg" alt="图 2" loading="lazy" /></span><br />
<span>图 3实验箱的 I/O 引脚连接示意图</span></p>
</div>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>根据附录 3 表 1 关于 GPIO 寄存器的描述，解释代码行①和②的含义。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>简要说明 main() 函数所实现的功能。</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>根据附录 3 信息，写出 EXTI9_5_IRQHandler() 函数的入口地址。</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>修改 EXTI9_5_IRQHandler() 函数代码，实现如下功能：在 DIP0 接地（PE4==0）时保持原有功能，而 DIP0 不接地时点亮 LED0 并熄灭 LED1。</p>
</dd>
</dl>
</dd>
</dl>
</div>

## 附录 1：STM32 点亮 LED 的主程序代码片段

<div class="exam-body" v-pre>
<pre><code>void GPIO_Configuration(void)
{
  GPIO_InitTypeDef GPIO_InitStructure;
  GPIO_InitStructure.GPIO_Pin = GPIO_Pin_2|GPIO_Pin_3;
  GPIO_InitStructure.GPIO_Speed = GPIO_Speed_50MHz;
  GPIO_InitStructure.GPIO_Mode = GPIO_Mode_Out_PP;
  GPIO_Init(GPIOA, &amp;GPIO_InitStructure);
}
//(*\ldots*)
while (1)
  {
  /*(*循环点亮*) LED*/
  GPIO_WriteBit(GPIOA, GPIO_Pin_2, (BitAction)0x01);   //(*\cc{1}*)
  Delay(0XFFFFF);
  GPIO_WriteBit(GPIOA, GPIO_Pin_2, (BitAction)0x00);   //(*\cc{2}*)
  Delay(0XFFFFF);
  GPIO_WriteBit(GPIOA, GPIO_Pin_3, (BitAction)0x01);
  Delay(0XFFFFF);
  GPIO_WriteBit(GPIOA, GPIO_Pin_3, (BitAction)0x00);
  Delay(0XFFFFF);
  }
//(*\ldots*)
void TIM2_Delay500MS ( )
{
  TIM_TimeBaseInitTypeDef TIM_TimeBaseStructure ;
  RCC_APB1PeriphClockCmd (RCC_APB1Periph_TIM2, ENABLE) ;
  TIM_TimeBaseStructure.TIM_Prescaler=  (*\cc{3}*) ;
  TIM_TimeBaseStructure.TIM_Period=  (*\cc{4}*) ;
  TIM_TimeBaseStructure.TIM_CounterMode= TIM_CounterMode_Up ;
  TIM_TimeBaseInit (TIM2, &amp;TIM_TimeBaseStructure) ;
  TIM_ClearFlag ( TIM2 , TIM_FLAG_Update ) ;
  TIM_Cmd (TIM2, ENABLE) ;
  while (TIM_GetFlagStatus (TIM2, TIM_FLAG_Update) ==RESET) ;
}</code></pre>
</div>

## 附录 2：中断相关代码（main.c）

<div class="exam-body" v-pre>
<pre><code>//(*此处略去头文件信息*)
#define LED0_IsOn()     GPIO_ReadInputDataBit (GPIOG,GPIO_Pin_10)//(*读取*)PG10
​
void LED0_Config (void) ;
void KEY0_Config(void) ;
void EXTI_Config (void) ;
void NVIC_Config (void) ;
​
int main (void)
{
    LED0_Config ( ) ;//
    KEY0_Config ( ) ;//
    EXTI_Config ( ) ;//
    NVIC_Config ( ) ;//
    while (1) ;
}
​
void EXTI_Config (void)
{
    EXTI_InitTypeDef EXTI_InitStructure;
    RCC_APB2PeriphClockCmd(RCC_APB2Periph_SYSCFG, ENABLE);
    SYSCFG_EXTILineConfig(EXTI_PortSourceGPIOE, GPIO_PinSource5);
    EXTI_InitStructure.EXTI_Line= EXTI_Line5;
    EXTI_InitStructure.EXTI_Mode= EXTI_Mode_Interrupt;
    EXTI_InitStructure.EXTI_Trigger=EXTI_Trigger_Falling;
    EXTI_InitStructure.EXTI_LineCmd= ENABLE;
    EXTI_Init(&amp;EXTI_InitStructure) ;
}
​
void NVIC_Config (void)
{
    NVIC_InitTypeDef NVIC_InitStructure;
    NVIC_PriorityGroupConfig (NVIC_PriorityGroup_1) ;
    NVIC_InitStructure.NVIC_IRQChannel= EXTI9_5_IRQn;
    NVIC_InitStructure.NVIC_IRQChannelPreemptionPriority= 0;
    NVIC_InitStructure.NVIC_IRQChannelSubPriority= 1;
    NVIC_InitStructure.NVIC_IRQChannelCmd= ENABLE;
    NVIC_Init ( &amp;NVIC_InitStructure) ;
}
void LED0_Config (void)
{
    GPIO_InitTypeDef GPIO_InitStructure;
    RCC_AHB1PeriphClockCmd(RCC_AHB1Periph_GPIOE | RCC_AHB1Periph_GPIOG, ENABLE);
    GPIO_InitStructure.GPIO_Pin = GPIO_Pin_11 | GPIO_Pin_10;
    GPIO_InitStructure.GPIO_Mode = GPIO_Mode_OUT;
    GPIO_InitStructure.GPIO_OType = GPIO_OType_PP;
    GPIO_InitStructure.GPIO_Speed = GPIO_Speed_50MHz;
    GPIO_InitStructure.GPIO_PuPd = GPIO_PuPd_UP;
    GPIO_Init(GPIOG, &amp;GPIO_InitStructure);
}
void KEY0_Config (void)
{
    GPIO_InitTypeDef GPIO_InitStructure;
    RCC_AHB1PeriphClockCmd(RCC_AHB1Periph_GPIOE, ENABLE);
    GPIO_InitStructure.GPIO_Pin  = GPIO_Pin_4 | GPIO_Pin_5;
    GPIO_InitStructure.GPIO_Mode = GPIO_Mode_IN;
    GPIO_InitStructure.GPIO_Speed = GPIO_Speed_100MHz;
    GPIO_InitStructure.GPIO_PuPd = GPIO_PuPd_UP;
    GPIO_Init (GPIOE, &amp;GPIO_InitStructure) ;
}
​
void EXTI9_5_IRQHandler (void)
{
    if (EXTI_GetITStatus (EXTI_Line5) != RESET)
        {
            if (LED0_IsOn())
                GPIOG-&gt;BSRR = 0x0C000000     //(*\cc{1}*)
            else
                GPIOG-&gt;BSRR = 0x00000C00;    //(*\cc{2}*)
            EXTI_ClearITPendingBit (EXTI_Line5) ;
        }
}
​
void EXTI4_IRQHandler (void) { }</code></pre>
<p><span class="exam-errata">（勘误：代码行①原卷行末缺分号）</span></p>
</div>

## 附录 3：STM32F407 系列 MCU 相关信息

<div class="exam-body" v-pre>
<div class="center">
<p>表 1STM32F407 的 GPIO_BSRR 寄存器位定义<br />
</p>
<div class="tabular">
<p><span>cccccccccccccccc</span> 31&amp;30&amp;29&amp;28&amp;27&amp;26&amp;25&amp;24&amp;23&amp;22&amp;21&amp;20&amp;19&amp;18&amp;17&amp;16<br />
&amp;&amp;&amp;&amp;&amp;&amp;&amp;&amp;&amp;&amp;&amp;&amp;&amp;&amp;&amp;<br />
&amp;14&amp;13&amp;12&amp;11&amp;10&amp;9&amp;8&amp;7&amp;6&amp;5&amp;4&amp;3&amp;2&amp;1&amp;0<br />
&amp;&amp;&amp;&amp;&amp;&amp;&amp;&amp;&amp;&amp;&amp;&amp;&amp;&amp;&amp;<br />
</p>
</div>
</div>
<p>GPIO_BSRR[31:16]BRy: Port x reset bit y (y=0..15)<br />
BRy 为 1，表示 Port x 的输出数据寄存器（ODRx）的 y 位置 0，即 Port x 的 y 位输出 0<br />
GPIO_BSRR[15:0]BSy: Port x set bit y (y=0..15)<br />
BSy 为 1，表示 Port x 的输出数据寄存器（ODRx）的 y 位置 1，即 Port x 的 y 位输出 1</p>
<div class="center">
<p>表 2STM32F407 系列 MCU 的中断向量表（部分）<br />
</p>
<table>
<thead>
<tr>
<th style="text-align: left;"><strong>Position</strong></th>
<th style="text-align: left;"><strong>Priority</strong></th>
<th style="text-align: left;"><strong>Type of priority</strong></th>
<th style="text-align: left;"><strong>Acronym</strong></th>
<th style="text-align: left;"><strong>Description</strong></th>
<th style="text-align: left;"><strong>Address</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">-</td>
<td style="text-align: left;">-</td>
<td style="text-align: left;">-</td>
<td style="text-align: left;">-</td>
<td style="text-align: left;">Reserved</td>
<td style="text-align: left;">0x0000_0000</td>
</tr>
<tr>
<td style="text-align: left;">-</td>
<td style="text-align: left;">-3</td>
<td style="text-align: left;">fixed</td>
<td style="text-align: left;">Reset</td>
<td style="text-align: left;">Reset</td>
<td style="text-align: left;">0x0000_0004</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">-</td>
<td style="text-align: left;">4</td>
<td style="text-align: left;">settable</td>
<td style="text-align: left;">Debug Monitor</td>
<td style="text-align: left;">Debug Monitor</td>
<td style="text-align: left;">0x0000 0030</td>
</tr>
<tr>
<td style="text-align: left;">-</td>
<td style="text-align: left;">-</td>
<td style="text-align: left;">-</td>
<td style="text-align: left;">-</td>
<td style="text-align: left;">Reserved</td>
<td style="text-align: left;">0x0000 0034</td>
</tr>
<tr>
<td style="text-align: left;">-</td>
<td style="text-align: left;">5</td>
<td style="text-align: left;">settable</td>
<td style="text-align: left;">PendSV</td>
<td style="text-align: left;">Pendable request for system service</td>
<td style="text-align: left;">0x0000 0038</td>
</tr>
<tr>
<td style="text-align: left;">-</td>
<td style="text-align: left;">6</td>
<td style="text-align: left;">settable</td>
<td style="text-align: left;">SysTick</td>
<td style="text-align: left;">System tick timer</td>
<td style="text-align: left;">0x0000_003C</td>
</tr>
<tr>
<td style="text-align: left;">0</td>
<td style="text-align: left;">7</td>
<td style="text-align: left;">settable</td>
<td style="text-align: left;">WWDG</td>
<td style="text-align: left;">Window Watchdog interrupt</td>
<td style="text-align: left;">0x0000_0040</td>
</tr>
<tr>
<td style="text-align: left;">1</td>
<td style="text-align: left;">8</td>
<td style="text-align: left;">settable</td>
<td style="text-align: left;">PVG</td>
<td style="text-align: left;">PVD through EXTI line detection interrupt</td>
<td style="text-align: left;">0x0000_0040</td>
</tr>
<tr>
<td style="text-align: left;">10</td>
<td style="text-align: left;">17</td>
<td style="text-align: left;">settable</td>
<td style="text-align: left;">EXTI4</td>
<td style="text-align: left;">EXTI Line0 interrupt</td>
<td style="text-align: left;">0x0000_0068</td>
</tr>
<tr>
<td style="text-align: left;">23</td>
<td style="text-align: left;">30</td>
<td style="text-align: left;">settable</td>
<td style="text-align: left;">EXTI9_5</td>
<td style="text-align: left;">EXTI Line[9:5] interrupts</td>
<td style="text-align: left;">0x0000_009C</td>
</tr>
<tr>
<td style="text-align: left;">28</td>
<td style="text-align: left;">35</td>
<td style="text-align: left;">settable</td>
<td style="text-align: left;">TIM2</td>
<td style="text-align: left;">TIM2 global interrupt</td>
<td style="text-align: left;">0x0000_00B0</td>
</tr>
<tr>
<td style="text-align: left;">37</td>
<td style="text-align: left;">44</td>
<td style="text-align: left;">settable</td>
<td style="text-align: left;">USART1</td>
<td style="text-align: left;">USART1 global interrupt</td>
<td style="text-align: left;">0x0000_00D4</td>
</tr>
<tr>
<td style="text-align: left;">38</td>
<td style="text-align: left;">45</td>
<td style="text-align: left;">settable</td>
<td style="text-align: left;">USART2</td>
<td style="text-align: left;">USART2 global interrupt</td>
<td style="text-align: left;">0x0000_00D8</td>
</tr>
<tr>
<td style="text-align: left;">39</td>
<td style="text-align: left;">46</td>
<td style="text-align: left;">settable</td>
<td style="text-align: left;">USART3</td>
<td style="text-align: left;">USART3 global interrupt</td>
<td style="text-align: left;">0x0000_00DC</td>
</tr>
</tbody>
</table>
</div>
<p><span class="exam-note">（注：表 2 照录原卷，其中 PVD 一行地址与 WWDG 行相同、EXTI4 一行描述为“EXTI Line0 interrupt”，均为原文如此。）</span></p>
</div>

## 附录 4：ARM 汇编指令相关信息

<div class="exam-body" v-pre>
<p><strong>ADD 指令</strong><br />
加法指令，典型语法是“<strong>ADD Rd, Rn, Rm</strong>”，该指令将 Rn+Rm 的结果存入 Rd。</p>
<p><strong>LDR 指令</strong><br />
从存储器读取字数据至寄存器。典型语法为“<strong>LDR Rd, [Rn, #offset]</strong>”，该指令从存储器位置 Rn+offset 读取一个字存入寄存器 Rd。若指定操作数选址方式为前变址寻址（从位置 Rn+offset 读取一个字，更新 Rn 为 Rn+offset），其典型语法为“<strong>LDR Rd, [Rn, #offset]!</strong>”。若指定操作数选址方式为后变址寻址（从位置 Rn 读取一个字，更新 Rn 为 Rn+offset），其典型语法为“<strong>LDR Rd, [Rn], #offset</strong>”。</p>
</div>
